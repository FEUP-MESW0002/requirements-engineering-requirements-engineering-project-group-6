import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { buildGraph } from './graph.js';
import { nextId, newLabels, newBody, planCreate, creatableRules } from './create.js';

const titled = (...titles) => titles.map((title, i) => ({ number: i + 1, title }));

test('nextId is one past the highest ID of that prefix in the ID block', () => {
  const issues = titled('G-300: a', 'G-302: b', 'G-401: other block', 'SCN-305: other kind', 'REQ-STK-309: x');
  assert.equal(nextId('G', 3, issues), 'G-303');
  assert.equal(nextId('REQ-STK', 3, issues), 'REQ-STK-310');
  assert.equal(nextId('REQ-SYS', 3, issues), 'REQ-SYS-301');
  assert.equal(nextId('REQ-F', 1, titled('REQ-F-104: a', 'REQ-FOO-150: no')), 'REQ-F-105');
});

test('nextId refuses when the ID block is full', () => {
  assert.throws(() => nextId('G', 3, titled('G-399: last')), /full/);
});

const model = JSON.parse(readFileSync(new URL('../../requirements-model.json', import.meta.url)));

test('creatableRules offers each subkind, and a kind itself only when it has its own label', () => {
  const withSub = structuredClone(model);
  withSub.itemKinds[0].subkinds = [{ name: 'soft', idPrefix: 'SG', label: 'type:goal-soft' }];
  const rules = creatableRules(withSub);
  assert.ok(rules.includes('goal') && rules.includes('goal/soft') && rules.includes('requirement/system'));
  assert.ok(!rules.includes('requirement'), 'requirement has no label of its own');
  assert.ok(!rules.includes('belief'), 'read-only kinds have no template');
});

test('newLabels are the kind or subkind label, the template defaults and the areas', () => {
  assert.deepEqual(newLabels(model, 'requirement/system', { labels: ['status:proposed'] }, ['matching']), ['type:req-system', 'status:proposed', 'area:matching']);
  assert.deepEqual(newLabels(model, 'goal', { labels: ['type:goal', 'status:proposed'] }, ['a', 'b']), ['type:goal', 'status:proposed', 'area:a', 'area:b']);
});

test('newBody writes every template field as a section, in template order, like GitHub does', () => {
  const template = { fields: [{ label: 'ID' }, { label: 'Refines' }, { label: 'Statement' }] };
  assert.equal(newBody(template, { Statement: ' S ', ID: 'G-301' }), '### ID\n\nG-301\n\n### Refines\n\n_No response_\n\n### Statement\n\nS\n');
});

const issue = (number, label, body) => ({ number, title: `#${number}`, html_url: '', labels: [label], body });
const graph = () =>
  buildGraph(model, [
    issue(1, 'type:goal', '### Refinement\n\nAND\n\n### Refines\n\n_No response_'),
    issue(2, 'type:goal', '### Refinement\n\nleaf\n\n### Refines\n\n#1'),
    issue(3, 'type:goal', '### Refinement\n\nleaf\n\n### Refines\n\n_No response_'),
    issue(4, 'type:req-stakeholder', '### Refines\n\n#3'),
    issue(6, 'type:req-system', '### Derives from\n\n#4'),
  ]);
const node = (g, id) => g.nodes.find((n) => n.id === id);
const fresh = (id, kind, subkind) => ({ id, kind, subkind, sections: [] });
const link = (name) => model.linkKinds.find((k) => k.name === name);

test('planCreate links a new child to the selected item', () => {
  const g = graph();
  assert.deepEqual(planCreate(g, fresh(10, 'requirement', 'stakeholder'), node(g, 3), 'child', link('Refines')), {
    writes: [{ id: 10, sections: { Refines: '#3' } }],
    moves: [],
    askRefinement: [],
  });
  // A leaf goal getting its first sub-goal asks AND or OR.
  assert.deepEqual(planCreate(g, fresh(10, 'goal'), node(g, 3), 'child', link('Refines')).askRefinement, [3]);
});

test('planCreate links the selected item to a new parent when it has none', () => {
  const g = graph();
  assert.deepEqual(planCreate(g, fresh(10, 'goal'), node(g, 3), 'parent', link('Refines')), {
    writes: [{ id: 3, sections: { Refines: '#10' } }],
    moves: [],
    askRefinement: [10],
  });
});

test('planCreate inserts a new parent between the item and its one-target parent', () => {
  const g = graph();
  // #4 Refines #3, a leaf goal: #4 now refines #10, which refines #3 (its first sub-goal, so ask).
  assert.deepEqual(planCreate(g, fresh(10, 'goal'), node(g, 4), 'parent', link('Refines')), {
    writes: [
      { id: 4, sections: { Refines: '#10' } },
      { id: 10, sections: { Refines: '#3' } },
    ],
    moves: [],
    askRefinement: [3],
  });
  // #2 is #1's only sub-goal: #1 keeps a sub-goal (#10), so it is not set back to leaf; #10 gets its first.
  assert.deepEqual(planCreate(g, fresh(10, 'goal'), node(g, 2), 'parent', link('Refines')), {
    writes: [
      { id: 2, sections: { Refines: '#10' } },
      { id: 10, sections: { Refines: '#1' } },
    ],
    moves: [],
    askRefinement: [10],
  });
});

test('planCreate refuses to insert a parent that cannot take the old parent', () => {
  const g = graph();
  // A stakeholder requirement cannot derive from another one.
  assert.throws(() => planCreate(g, fresh(10, 'requirement', 'stakeholder'), node(g, 6), 'parent', link('Derives from')), /#4/);
});
