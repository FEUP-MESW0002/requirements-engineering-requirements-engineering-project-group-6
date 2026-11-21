// Filters and the local graph: which nodes and edges of a built graph are shown.

// Node facets: `values` lists the choices, `of(node)` the node's own values.
// A node is hidden when it has values for a facet and all of them are hidden.
const NODE_FACETS = [
  { name: 'kind', title: 'Kinds', values: (model) => model.itemKinds.map((k) => k.name), of: (n) => [n.kind] },
  {
    name: 'subkind',
    title: 'Subkinds',
    values: (model) => model.itemKinds.flatMap((k) => (k.subkinds ?? []).map((s) => `${k.name}/${s.name}`)),
    of: (n) => (n.subkind ? [`${n.kind}/${n.subkind}`] : []),
  },
  { name: 'area', title: 'Areas', values: (model, nodes) => [...new Set(nodes.flatMap((n) => n.areas ?? []))].sort(), of: (n) => n.areas ?? [] },
];

// [{ name, title, values }] for every facet, link kinds last.
export function filterFacets(model, nodes) {
  return [
    ...NODE_FACETS.map(({ name, title, values }) => ({ name, title, values: values(model, nodes) })),
    { name: 'linkKind', title: 'Links', values: model.linkKinds.map((l) => l.name) },
  ];
}

// hidden: { [facet]: Set of hidden values }.
// local: optional { id, depth }, keeps only that node and its neighbours up to depth links away, either direction.
// Returns { nodes: Set of visible ids, edges: visible edges }.
export function visibleGraph(graph, hidden, local) {
  const shown = (facet, values) => !values.length || values.some((v) => !hidden[facet]?.has(v));
  let nodes = new Set(graph.nodes.filter((n) => NODE_FACETS.every((f) => shown(f.name, f.of(n)))).map((n) => n.id));
  let edges = graph.edges.filter((e) => shown('linkKind', [e.linkKind]) && nodes.has(e.source) && nodes.has(e.target));
  // With a link kind hidden, only nodes in the shown hierarchies stay.
  if (hidden.linkKind?.size) nodes = new Set(edges.flatMap((e) => [e.source, e.target]));
  if (local) {
    nodes = new Set([local.id]);
    for (let d = 0; d < local.depth; d++) {
      for (const e of edges.filter((e) => nodes.has(e.source) || nodes.has(e.target))) nodes.add(e.source).add(e.target);
    }
    edges = edges.filter((e) => nodes.has(e.source) && nodes.has(e.target));
  }
  return { nodes, edges };
}
