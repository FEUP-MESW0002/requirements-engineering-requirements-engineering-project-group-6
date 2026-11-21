import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { buildGraph } from './graph.js';
import { allowedLinkKinds, addRef, removeRef, planLink, planUnlink, applyWrites } from './links.js';

const model = JSON.parse(readFileSync(new URL('../../requirements-model.json', import.meta.url)));
const issue = (number, label, body) => ({ number, title: `#${number}`, html_url: '', labels: [label], body });
const belief = { id: 'B1', title: 'B1', kind: 'belief', readOnly: true, sections: [] };
const graph = () =>
  buildGraph(
    model,
    [
      issue(1, 'type:goal', '### Refinement\n\nAND\n\n### Refines\n\n_No response_'),
      issue(2, 'type:goal', '### Refinement\n\nleaf\n\n### Refines\n\n#1\n\n### Comes from\n\nB1'),
      issue(3, 'type:goal', '### Refinement\n\nleaf\n\n### Refines\n\n_No response_'),
      issue(4, 'type:req-stakeholder', '### Refines\n\n#3'),
      issue(5, 'type:scenario', '### Satisfies\n\n#1\n\n### Traces to\n\n- #4'),
      issue(6, 'type:req-system', '### Derives from\n\n_No response_'),
    ],
    [belief],
  );
const node = (g, id) => g.nodes.find((n) => n.id === id);
const names = (kinds) => kinds.map((k) => k.name);

test('allowedLinkKinds infers the link kinds the model allows from one item to another', () => {
  const g = graph();
  assert.deepEqual(names(allowedLinkKinds(model, node(g, 4), node(g, 1))), ['Refines']);
  assert.deepEqual(names(allowedLinkKinds(model, node(g, 6), node(g, 4))), ['Derives from']);
  assert.deepEqual(names(allowedLinkKinds(model, node(g, 2), node(g, 'B1'))), ['Comes from']);
  assert.deepEqual(names(allowedLinkKinds(model, node(g, 1), node(g, 4))), []);
  assert.deepEqual(names(allowedLinkKinds(model, node(g, 'B1'), node(g, 1))), []);
  assert.deepEqual(names(allowedLinkKinds(model, node(g, 1), node(g, 1))), []);
});

test('allowedLinkKinds returns every fitting kind when more than one does', () => {
  const g = graph();
  const both = { ...model, linkKinds: [...model.linkKinds, { name: 'Conflicts with', from: ['goal'], to: ['goal'], targets: 'many', required: false }] };
  assert.deepEqual(names(allowedLinkKinds(both, node(g, 3), node(g, 1))), ['Refines', 'Conflicts with']);
});

test('addRef adds a reference in the section style: alone, as a list item, or after a comma', () => {
  assert.equal(addRef('', 42), '#42');
  assert.equal(addRef('- #9\n- #28', 42), '- #9\n- #28\n- #42');
  assert.equal(addRef('B1, F-I12-04', 'W-16'), 'B1, F-I12-04, W-16');
  assert.equal(addRef('- #9', 9), '- #9');
  assert.equal(addRef('B12', 'B1'), 'B12, B1');
});

test('removeRef removes the reference and any list item it leaves empty', () => {
  assert.equal(removeRef('#42', 42), '');
  assert.equal(removeRef('- #9\n- #28\n- #42', 28), '- #9\n- #42');
  assert.equal(removeRef('B1, F-I12-04, W-16', 'F-I12-04'), 'B1, W-16');
  assert.equal(removeRef('B1, B12', 'B1'), 'B12');
  assert.equal(removeRef('#420 and #42 (parent)', 42), '#420 and (parent)');
});

const kind = (name) => model.linkKinds.find((k) => k.name === name);

test('planLink writes the reference to the from item\'s section', () => {
  const g = graph();
  assert.deepEqual(planLink(g, node(g, 5), node(g, 6), kind('Traces to')), {
    writes: [{ id: 5, sections: { 'Traces to': '- #4\n- #6' } }],
    moves: [],
    askRefinement: [],
  });
  assert.throws(() => planLink(g, node(g, 5), node(g, 4), kind('Traces to')), /already/);
});

test('planLink on a one-target link kind that has a target moves the item', () => {
  const g = graph();
  const plan = planLink(g, node(g, 4), node(g, 1), kind('Refines'));
  assert.deepEqual(plan.moves, [3]);
  assert.deepEqual(plan.writes, [{ id: 4, sections: { Refines: '#1' } }]);
});

test('a leaf goal getting its first sub-goal asks AND or OR; requirements do not count', () => {
  const g = graph();
  assert.deepEqual(planLink(g, node(g, 1), node(g, 3), kind('Refines')).askRefinement, [3]);
  assert.deepEqual(planLink(g, node(g, 3), node(g, 1), kind('Refines')).askRefinement, []); // #1 is already AND
});

test('a goal losing its last sub-goal goes back to leaf, by unlinking or by moving', () => {
  const g = graph();
  const unlink = planUnlink(g, { source: 2, target: 1, linkKind: 'Refines' });
  assert.deepEqual(unlink.writes, [
    { id: 2, sections: { Refines: '' } },
    { id: 1, sections: { Refinement: 'leaf' } },
  ]);
  const move = planLink(g, node(g, 2), node(g, 3), kind('Refines'));
  assert.deepEqual(move, {
    writes: [
      { id: 2, sections: { Refines: '#3' } },
      { id: 1, sections: { Refinement: 'leaf' } },
    ],
    moves: [1],
    askRefinement: [3],
  });
  assert.deepEqual(planUnlink(g, { source: 4, target: 3, linkKind: 'Refines' }).writes, [{ id: 4, sections: { Refines: '' } }]);
});

test('applyWrites patches each issue body with the conflict check, and returns the updated issues', async () => {
  const calls = [];
  const github = { updateIssue: async (n, at, patch) => (calls.push([n, at, patch]), { number: n, body: patch.body, updated_at: 'new' }) };
  const issues = new Map([[2, { number: 2, body: '### Refinement\n\nleaf\n\n### Refines\n\n#1\n', updated_at: 't2' }]]);
  const updated = await applyWrites(github, issues, [{ id: 2, sections: { Refines: '#3' } }]);
  assert.deepEqual(calls, [[2, 't2', { body: '### Refinement\n\nleaf\n\n### Refines\n\n#3\n' }]]);
  assert.deepEqual(updated, [{ number: 2, body: '### Refinement\n\nleaf\n\n### Refines\n\n#3\n', updated_at: 'new' }]);
});

test('applyWrites builds a second write to the same issue on the first one', async () => {
  const calls = [];
  const github = { updateIssue: async (n, at, patch) => (calls.push([n, at, patch.body]), { number: n, body: patch.body, updated_at: `${at}+` }) };
  const issues = new Map([[2, { number: 2, body: '### Refinement\n\nleaf\n\n### Refines\n\n#1\n', updated_at: 't2' }]]);
  await applyWrites(github, issues, [{ id: 2, sections: { Refines: '#3' } }, { id: 2, sections: { Refinement: 'AND' } }]);
  assert.deepEqual(calls.at(-1), [2, 't2+', '### Refinement\n\nAND\n\n### Refines\n\n#3\n']);
});
