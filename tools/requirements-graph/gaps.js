// Trace gaps (items missing a required link) and the read-only / gaps-only view filters.
import { ruleMatches } from './graph.js';

// A link kind's `required` is true (for every kind it goes from), false, or a list of rules it is required for.
const requiredFor = (linkKind, node) =>
  (linkKind.required === true ? linkKind.from : linkKind.required || []).some((r) => ruleMatches(r, node));

// The ids of the nodes with no edge of some link kind required for their kind, in node order.
export function traceGaps(model, { nodes, edges }) {
  const has = new Set(edges.map((e) => `${e.source} ${e.linkKind}`));
  return new Set(
    nodes.filter((n) => !n.readOnly && model.linkKinds.some((lk) => requiredFor(lk, n) && !has.has(`${n.id} ${lk.name}`))).map((n) => n.id),
  );
}

// filters: { readOnly: show beliefs and findings, gapsOnly: show only the trace gaps }.
export const isShown = (node, { readOnly = false, gapsOnly = false }, gaps) =>
  gapsOnly ? gaps.has(node.id) : readOnly || !node.readOnly;
