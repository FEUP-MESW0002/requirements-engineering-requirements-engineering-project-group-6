// Builds the requirements graph from the requirements model and the repo's issues.
import { parseSections, issueRefs, labelNames } from './sections.js';

// The kind (and subkind) an issue belongs to, from its `type:` label, or undefined.
// A subkind label wins: items of a subkind added to a labelled kind (e.g. goal) carry both labels.
function kindOf(model, issue) {
  const labels = new Set(labelNames(issue.labels));
  for (const kind of model.itemKinds) {
    const sub = kind.subkinds?.find((s) => labels.has(s.label));
    if (sub) return { kind: kind.name, subkind: sub.name, colour: kind.colour };
  }
  const kind = model.itemKinds.find((k) => k.label && labels.has(k.label));
  if (kind) return { kind: kind.name, colour: kind.colour };
}

// The names after `area:` in the issue's labels.
const areasOf = (issue) =>
  labelNames(issue.labels).filter((l) => l.startsWith('area:')).map((l) => l.slice(5));

// A link rule names a kind ("requirement", any subkind) or one subkind ("requirement/system").
// Matches the IDs of read-only items (e.g. B1) anywhere in a text.
export const readOnlyIdPattern = (model) =>
  new RegExp(`\\b(?:${model.itemKinds.filter((k) => k.readOnly).map((k) => k.idPattern).join('|') || '(?!)'})\\b`, 'g');

export const ruleMatches = (rule, node) => rule === node.kind || rule === `${node.kind}/${node.subkind}`;

// nodes: [{ id, title, url, kind, subkind, colour, sections }]
// edges: [{ source, target, linkKind }], one per #NN or read-only ID (e.g. B1) in a link section, kept only if the target is a node.
// readOnly: belief and finding nodes from readOnlyItems, added as they are.
export function buildGraph(model, issues, readOnly = []) {
  const nodes = [];
  for (const issue of issues) {
    const kind = kindOf(model, issue);
    if (kind) nodes.push({ id: issue.number, title: issue.title, url: issue.html_url, ...kind, sections: parseSections(issue.body), areas: areasOf(issue) });
  }
  nodes.push(...readOnly);
  const ids = new Set(nodes.map((n) => n.id));
  const readOnlyId = readOnlyIdPattern(model);
  const edges = [];
  for (const node of nodes) {
    for (const linkKind of model.linkKinds) {
      if (!linkKind.from.some((rule) => ruleMatches(rule, node))) continue;
      const section = node.sections.find((s) => s.name === linkKind.name);
      const text = section?.text ?? '';
      for (const target of new Set([...issueRefs(text), ...(text.match(readOnlyId) ?? [])])) {
        if (ids.has(target)) edges.push({ source: node.id, target, linkKind: linkKind.name });
      }
    }
  }
  return { nodes, edges };
}
