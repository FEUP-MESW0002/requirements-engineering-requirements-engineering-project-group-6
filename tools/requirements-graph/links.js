// Pure helpers for editing trace links: which link kinds fit, and the section writes a link change needs.
import { ruleMatches } from './graph.js';
import { issueRefs } from './sections.js';
import { replaceSections } from './edit.js';

// The link kinds the model allows from one node to another. Read-only items have no body to write to.
export const allowedLinkKinds = (model, from, to) =>
  from.readOnly || from.id === to.id
    ? []
    : model.linkKinds.filter((k) => k.from.some((r) => ruleMatches(r, from)) && k.to.some((r) => ruleMatches(r, to)));

// A reference as written in a section: `#42` for an issue, the ID itself (`B1`) for a read-only item.
const refText = (ref) => (typeof ref === 'number' ? `#${ref}` : ref);
const refPattern = (ref) =>
  typeof ref === 'number' ? `(?<![\\w&])#${ref}\\b` : `\\b${ref.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`;

// Section text with the reference added, in the style already there: a list item, or after a comma.
export function addRef(text, ref) {
  if (new RegExp(refPattern(ref)).test(text)) return text;
  if (!text.trim()) return refText(ref);
  if (/^\s*[-*+] /m.test(text)) return `${text}\n- ${refText(ref)}`;
  return text.includes('\n') ? `${text}\n${refText(ref)}` : `${text}, ${refText(ref)}`;
}

// Section text with the reference removed, with its comma; a line left with only a bullet goes too.
export function removeRef(text, ref) {
  const pat = refPattern(ref);
  const token = new RegExp(`${pat}\\s*,\\s*|,?\\s*${pat}`, 'g');
  return text
    .split('\n')
    .flatMap((line) => {
      const rest = line.replace(token, '');
      return rest !== line && /^\s*([-*+]\s*)?$/.test(rest) ? [] : [rest];
    })
    .join('\n');
}

// Decision 23: a goal's Refinement is `leaf` exactly when no goal refines it (requirements don't count).
const REFINES = 'Refines';
const sectionText = (node, name) => node.sections.find((s) => s.name === name)?.text ?? '';

// Writes setting emptied goals back to leaf, and the goals that need AND or OR asked, once `edges` is the graph's.
function refinement(graph, edges, goalIds) {
  const byId = new Map(graph.nodes.map((n) => [n.id, n]));
  const writes = [];
  const ask = [];
  for (const id of goalIds) {
    if (byId.get(id)?.kind !== 'goal') continue;
    const subGoals = edges.filter((e) => e.linkKind === REFINES && e.target === id && byId.get(e.source)?.kind === 'goal').length;
    const leaf = (sectionText(byId.get(id), 'Refinement') || 'leaf') === 'leaf';
    if (!subGoals && !leaf) writes.push({ id, sections: { Refinement: 'leaf' } });
    if (subGoals && leaf) ask.push(id);
  }
  return { writes, ask };
}

// Link from -> to of linkKind. For a one-target kind, `moves` lists the targets it replaces (confirm first).
// Returns { writes: [{ id, sections: { Field: text } }], moves, askRefinement: [goal ids to set to AND or OR] }.
export function planLink(graph, from, to, linkKind) {
  const name = linkKind.name;
  const own = graph.edges.filter((e) => e.source === from.id && e.linkKind === name);
  if (own.some((e) => e.target === to.id)) throw new Error(`${from.id} already ${name} ${to.id}`);
  let text = sectionText(from, name);
  // Refs to items outside the graph (closed issues) are replaced too.
  const moves = linkKind.targets === 'one' ? [...new Set([...own.map((e) => e.target), ...issueRefs(text)])] : [];
  for (const ref of moves) text = removeRef(text, ref);
  const edges = [...graph.edges.filter((e) => !own.includes(e) || !moves.includes(e.target)), { source: from.id, target: to.id, linkKind: name }];
  const goals = name === REFINES && from.kind === 'goal' ? [...moves, to.id] : [];
  const r = refinement(graph, edges, goals);
  return { writes: [{ id: from.id, sections: { [name]: addRef(text, to.id) } }, ...r.writes], moves, askRefinement: r.ask };
}

// Removes the edge's reference from its source's section. Returns { writes }.
export function planUnlink(graph, edge) {
  const from = graph.nodes.find((n) => n.id === edge.source);
  const edges = graph.edges.filter((e) => !(e.source === edge.source && e.target === edge.target && e.linkKind === edge.linkKind));
  const r = refinement(graph, edges, edge.linkKind === REFINES && from.kind === 'goal' ? [edge.target] : []);
  return { writes: [{ id: from.id, sections: { [edge.linkKind]: removeRef(sectionText(from, edge.linkKind), edge.target) } }, ...r.writes] };
}

// Writes each plan entry to its issue, in order; updateIssue's conflict error stops at the first changed issue.
// shortcut: not atomic, earlier writes stay if a later one conflicts; the reloaded graph shows what landed.
export async function applyWrites(github, issuesById, writes) {
  const updated = [];
  const latest = new Map(); // a second write to an issue starts from the first one's result
  for (const { id, sections } of writes) {
    const issue = latest.get(id) ?? issuesById.get(id);
    latest.set(id, await github.updateIssue(id, issue.updated_at, { body: replaceSections(issue.body, sections) }));
    updated.push(latest.get(id));
  }
  return updated;
}
