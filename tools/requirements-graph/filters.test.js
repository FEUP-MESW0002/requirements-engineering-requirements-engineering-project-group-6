import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { filterFacets, visibleGraph } from './filters.js';

const model = JSON.parse(readFileSync(new URL('../../requirements-model.json', import.meta.url)));

const node = (id, kind, subkind, areas = []) => ({ id, kind, subkind, areas });
// G1 <-Refines- S2 <-Derives from- Y3 ; C4 -Satisfies-> G1 ; C4 -Traces to-> S2
const graph = {
  nodes: [
    node(1, 'goal', undefined, ['map']),
    node(2, 'requirement', 'stakeholder', ['map']),
    node(3, 'requirement', 'system', ['alerts']),
    node(4, 'scenario'),
    node(5, 'goal'),
  ],
  edges: [
    { source: 2, target: 1, linkKind: 'Refines' },
    { source: 3, target: 2, linkKind: 'Derives from' },
    { source: 4, target: 1, linkKind: 'Satisfies' },
    { source: 4, target: 2, linkKind: 'Traces to' },
  ],
};
const ids = (v) => [...v.nodes].sort();
const links = (v) => v.edges.map((e) => `${e.source}-${e.target}`);

test('filterFacets lists the kinds, subkinds and link kinds of the model and the areas on the nodes', () => {
  assert.deepEqual(filterFacets(model, graph.nodes), [
    { name: 'kind', title: 'Kinds', values: ['goal', 'requirement', 'scenario', 'belief', 'finding'] },
    {
      name: 'subkind',
      title: 'Subkinds',
      values: ['requirement/stakeholder', 'requirement/system', 'requirement/quality', 'requirement/functional'],
    },
    { name: 'area', title: 'Areas', values: ['alerts', 'map'] },
    { name: 'linkKind', title: 'Links', values: ['Refines', 'Derives from', 'Satisfies', 'Traces to', 'Comes from'] },
  ]);
});

test('with nothing hidden, the whole graph is visible', () => {
  const v = visibleGraph(graph, {});
  assert.deepEqual(ids(v), [1, 2, 3, 4, 5]);
  assert.equal(v.edges.length, 4);
});

test('hiding a kind hides its nodes and their edges', () => {
  const v = visibleGraph(graph, { kind: new Set(['scenario']) });
  assert.deepEqual(ids(v), [1, 2, 3, 5]);
  assert.deepEqual(links(v), ['2-1', '3-2']);
});

test('filters combine: a hidden subkind and a hidden area both hide nodes', () => {
  const v = visibleGraph(graph, { subkind: new Set(['requirement/system']), area: new Set(['map']) });
  assert.deepEqual(ids(v), [4, 5]);
  assert.deepEqual(links(v), []);
});

test('the local graph shows the selected item and its neighbours to the chosen depth, both directions', () => {
  const one = visibleGraph(graph, {}, { id: 2, depth: 1 });
  assert.deepEqual(ids(one), [1, 2, 3, 4]);
  assert.deepEqual(links(one), ['2-1', '3-2', '4-1', '4-2']);
  const fromLeaf = visibleGraph(graph, {}, { id: 3, depth: 1 });
  assert.deepEqual(ids(fromLeaf), [2, 3]);
  assert.deepEqual(links(fromLeaf), ['3-2']);
  assert.deepEqual(ids(visibleGraph(graph, {}, { id: 3, depth: 2 })), [1, 2, 3, 4]);
});

test('the local graph follows only the links the filters show', () => {
  const v = visibleGraph(graph, { kind: new Set(['requirement']) }, { id: 1, depth: 2 });
  assert.deepEqual(ids(v), [1, 4]);
});

test('showing one link kind shows that hierarchy on its own', () => {
  const v = visibleGraph(graph, { linkKind: new Set(['Derives from', 'Satisfies', 'Traces to', 'Comes from']) });
  assert.deepEqual(ids(v), [1, 2]);
  assert.deepEqual(links(v), ['2-1']);
});

test('read-only nodes without areas are filtered without error and add no area', () => {
  const g = { nodes: [...graph.nodes, { id: 'B1', kind: 'belief', readOnly: true }], edges: graph.edges };
  assert.deepEqual(filterFacets(model, g.nodes)[2].values, ['alerts', 'map']);
  assert.ok(visibleGraph(g, { area: new Set(['map']) }).nodes.has('B1'));
});
