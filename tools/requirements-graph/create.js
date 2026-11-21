// Pure helpers for creating an item: its ID, its labels, and the link writes that place it in the graph.
import { planLink } from './links.js';
import { ruleMatches } from './graph.js';
import { escapeRegExp } from './sections.js';

// The next free ID for `prefix` in an ID block (block 3 = numbers 300-399), from the issues' titles.
// Pass closed issues too: IDs are never reused.
export function nextId(prefix, block, issues) {
  const pattern = new RegExp(`^${escapeRegExp(prefix)}-(\\d+)(?!\\d)`);
  const used = issues.map((i) => Number(pattern.exec(i.title)?.[1])).filter((n) => Math.floor(n / 100) === block);
  const n = used.length ? Math.max(...used) + 1 : block * 100 + 1;
  if (Math.floor(n / 100) !== block) throw new Error(`ID block ${block} is full for ${prefix}`);
  return `${prefix}-${n}`;
}

// The model entry carrying the label and ID prefix for a rule: "goal" (a kind) or "requirement/system" (a subkind).
export function kindEntry(model, rule) {
  const [kind, sub] = rule.split('/');
  const entry = model.itemKinds.find((k) => k.name === kind);
  return sub ? entry?.subkinds?.find((s) => s.name === sub) : entry;
}

// The rules a new item can be created as: each subkind, and a kind itself when it has its own label.
export const creatableRules = (model) =>
  model.itemKinds.filter((k) => k.template).flatMap((k) => [...(k.label ? [k.name] : []), ...(k.subkinds ?? []).map((s) => `${k.name}/${s.name}`)]);

// Labels for a new item: its kind or subkind label, the template's default labels, and `area:` ones.
export const newLabels = (model, rule, template, areas) => [
  ...new Set([kindEntry(model, rule).label, ...template.labels, ...areas.map((a) => `area:${a}`)]),
];

// Issue body with a `### <Field>` section per template field, in order; empty ones `_No response_` as GitHub writes them.
export const newBody = (template, values) =>
  template.fields.map((f) => `### ${f.label}\n\n${values[f.label]?.trim() || '_No response_'}`).join('\n\n') + '\n';

// Links a just-created item (`created`: { id: its issue number, kind, subkind, sections }) to the selected one.
// role 'child': created -> selected; 'parent': selected -> created. Returns planLink's { writes, moves, askRefinement }.
export function planCreate(graph, created, selected, role, linkKind) {
  const g = { nodes: [...graph.nodes, created], edges: graph.edges };
  if (role === 'child') return planLink(g, created, selected, linkKind);
  const up = planLink(g, selected, created, linkKind);
  const old = up.moves.length === 1 && g.nodes.find((n) => n.id === up.moves[0]);
  if (!old) return up; // no parent, or one outside the graph (closed): plain move, caller confirms
  // Decision 22: insert between. The new item takes the old parent with the same link kind.
  if (!linkKind.from.some((r) => ruleMatches(r, created)) || !linkKind.to.some((r) => ruleMatches(r, old))) {
    throw new Error(`the new item cannot take #${old.id} as its parent: ${linkKind.name} does not go from ${created.kind} to ${old.kind}`);
  }
  const edges = [...g.edges.filter((e) => !(e.source === selected.id && e.linkKind === linkKind.name)), { source: selected.id, target: created.id, linkKind: linkKind.name }];
  const down = planLink({ nodes: g.nodes, edges }, created, old, linkKind);
  // `down` re-decides the old parent's Refinement against the final edges, so the first plan's call on it is dropped.
  return {
    writes: [...up.writes.filter((w) => w.id !== old.id), ...down.writes],
    moves: [],
    askRefinement: [...up.askRefinement.filter((id) => id !== old.id), ...down.askRefinement],
  };
}
