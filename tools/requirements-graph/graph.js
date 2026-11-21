// Builds the requirements graph from the requirements model and the repo's issues.
import { parseSections, issueRefs } from './sections.js';

// The kind (and subkind) an issue belongs to, from its `type:` label, or undefined.
function kindOf(model, issue) {
  const labels = new Set(issue.labels.map((l) => (typeof l === 'string' ? l : l.name)));
  for (const kind of model.itemKinds) {
    if (kind.label && labels.has(kind.label)) return { kind: kind.name, colour: kind.colour };
    const sub = kind.subkinds?.find((s) => labels.has(s.label));
    if (sub) return { kind: kind.name, subkind: sub.name, colour: kind.colour };
  }
}

// The names after `area:` in the issue's labels.
const areasOf = (issue) =>
  issue.labels.map((l) => (typeof l === 'string' ? l : l.name)).filter((l) => l.startsWith('area:')).map((l) => l.slice(5));

// A link rule names a kind ("requirement", any subkind) or one subkind ("requirement/system").
const ruleMatches = (rule, node) => rule === node.kind || rule === `${node.kind}/${node.subkind}`;

// nodes: [{ id, title, url, kind, subkind, colour, sections }]
// edges: [{ source, target, linkKind }], one per #NN in a link section, kept only if the target is a node.
export function buildGraph(model, issues) {
  const nodes = [];
  for (const issue of issues) {
    const kind = kindOf(model, issue);
    if (kind) nodes.push({ id: issue.number, title: issue.title, url: issue.html_url, ...kind, sections: parseSections(issue.body), areas: areasOf(issue) });
  }
  const ids = new Set(nodes.map((n) => n.id));
  const edges = [];
  for (const node of nodes) {
    for (const linkKind of model.linkKinds) {
      if (!linkKind.from.some((rule) => ruleMatches(rule, node))) continue;
      const section = node.sections.find((s) => s.name === linkKind.name);
      for (const target of issueRefs(section?.text ?? '')) {
        if (ids.has(target)) edges.push({ source: node.id, target, linkKind: linkKind.name });
      }
    }
  }
  return { nodes, edges };
}
