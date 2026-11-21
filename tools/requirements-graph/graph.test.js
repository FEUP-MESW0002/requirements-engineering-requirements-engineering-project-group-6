import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { buildGraph } from './graph.js';

const model = JSON.parse(readFileSync(new URL('../../requirements-model.json', import.meta.url)));

const issue = (number, label, body, title = `#${number}`) => ({
  number,
  title,
  html_url: `https://github.com/o/r/issues/${number}`,
  labels: [{ name: label }, { name: 'status:proposed' }],
  body,
});

const issues = [
  issue(42, 'type:goal', '### ID\n\nG-300\n\n### Refines\n\n_No response_\n\n### Comes from\n\n- W-16'),
  issue(31, 'type:req-stakeholder', '### ID\n\nREQ-STK-301\n\n### Refines\n\n#42'),
  issue(43, 'type:scenario', '### Satisfies\n\n#42\n\n### Traces to\n\n- #31\n- #999'),
  issue(7, 'type:task', '### Refines\n\n#42'),
];

test('buildGraph makes a node per item of a kind in the model, coloured by kind', () => {
  const { nodes } = buildGraph(model, issues);
  assert.deepEqual(
    nodes.map((n) => [n.id, n.kind, n.subkind, n.colour]),
    [
      [42, 'goal', undefined, '#1f77b4'],
      [31, 'requirement', 'stakeholder', '#2ca02c'],
      [43, 'scenario', undefined, '#ff7f0e'],
    ],
  );
  const goal = nodes[0];
  assert.equal(goal.url, 'https://github.com/o/r/issues/42');
  assert.equal(goal.title, '#42');
  assert.deepEqual(goal.sections[0], { name: 'ID', text: 'G-300' });
});

test('buildGraph makes an edge per #NN in a link section, only to items in the graph', () => {
  const { edges } = buildGraph(model, issues);
  assert.deepEqual(edges, [
    { source: 31, target: 42, linkKind: 'Refines' },
    { source: 43, target: 42, linkKind: 'Satisfies' },
    { source: 43, target: 31, linkKind: 'Traces to' },
  ]);
});

test('buildGraph reads link sections only on the kinds a link kind goes from', () => {
  const { edges } = buildGraph(model, [
    issue(42, 'type:goal', ''),
    issue(50, 'type:req-system', '### Refines\n\n#42'),
  ]);
  assert.deepEqual(edges, []);
});

test('a kind and link kind added to the model show up without code changes', () => {
  const extended = {
    itemKinds: [...model.itemKinds, { name: 'risk', idPrefix: 'RSK', label: 'type:risk', colour: '#d62728' }],
    linkKinds: [...model.linkKinds, { name: 'Threatens', from: ['risk'], to: ['goal'], targets: 'many', required: false }],
  };
  const { nodes, edges } = buildGraph(extended, [issue(42, 'type:goal', ''), issue(60, 'type:risk', '### Threatens\n\n#42')]);
  assert.deepEqual(nodes.map((n) => [n.id, n.kind, n.colour]), [[42, 'goal', '#1f77b4'], [60, 'risk', '#d62728']]);
  assert.deepEqual(edges, [{ source: 60, target: 42, linkKind: 'Threatens' }]);
});

test('a subkind added to a kind with its own label shows on items carrying both labels', () => {
  const withSub = structuredClone(model);
  withSub.itemKinds[0].subkinds = [{ name: 'soft', idPrefix: 'SG', label: 'type:goal-soft' }];
  const soft = { ...issue(50, 'type:goal', ''), labels: [{ name: 'type:goal' }, { name: 'type:goal-soft' }] };
  const { nodes } = buildGraph(withSub, [issue(42, 'type:goal', ''), soft]);
  assert.deepEqual(nodes.map((n) => [n.id, n.kind, n.subkind]), [[42, 'goal', undefined], [50, 'goal', 'soft']]);
});

test('buildGraph records the area: labels of each node', () => {
  const tagged = { ...issue(42, 'type:goal', ''), labels: ['type:goal', { name: 'area:alerts' }, { name: 'area:map' }] };
  const { nodes } = buildGraph(model, [tagged, issue(43, 'type:scenario', '')]);
  assert.deepEqual(nodes.map((n) => n.areas), [['alerts', 'map'], []]);
});

test('comes-from edges reach belief and finding nodes; unknown sources stay text, not nodes', () => {
  const readOnly = [
    { id: 'B1', kind: 'belief', readOnly: true },
    { id: 'W-16', kind: 'finding', readOnly: true },
  ];
  const { nodes, edges } = buildGraph(
    model,
    [issue(42, 'type:goal', '### Comes from\n\n- W-16\n- B1, B12\n- Stakeholder 2')],
    readOnly,
  );
  assert.deepEqual(nodes.map((n) => n.id), [42, 'B1', 'W-16']);
  assert.deepEqual(edges, [
    { source: 42, target: 'W-16', linkKind: 'Comes from' },
    { source: 42, target: 'B1', linkKind: 'Comes from' },
  ]);
});
