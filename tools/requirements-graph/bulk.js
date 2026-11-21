// Bulk edits of the requirements model (#52). planBulk is pure: from live data it computes the new
// model, the template files and the issue rewrites. runBulk rewrites the issues first and commits last.
import { MODEL_PATH, splitItems, hasLabel, checkName, yamlList, findKind } from './model-edit.js';
import { buildGraph, ruleMatches, readOnlyIdPattern } from './graph.js';
import { issueRefs, escapeRegExp as esc, labelNames } from './sections.js';
import { replaceSections } from './edit.js';

const q = JSON.stringify;

const renameHeading = (body, from, to) => body.replace(new RegExp(`^### ${esc(from)}[ \\t]*(?=\\r?$)`, 'gm'), `### ${to}`);
// Drops the `### name` section up to the next heading; a last section also takes the blank lines before it.
const removeSection = (body, name) =>
  body.replace(new RegExp(`^### ${esc(name)}[ \\t]*\\r?$[\\s\\S]*?(?=^### )|\\s*^### ${esc(name)}[ \\t]*\\r?$(?![\\s\\S]*^### )[\\s\\S]*`, 'm'), '');
const removeTemplateItem = (text, label) => splitItems(text).filter((it) => !hasLabel(it, label)).join('');
const renameFieldLabel = (text, from, to) => text.replace(new RegExp(`^( {6}label: )"?${esc(from)}"?$`, 'gm'), `$1${q(to)}`);

// A refused edit throws with the offending items, so the preview can list them.
function refuse(message, nodes) {
  if (nodes.length) throw Object.assign(new Error(message), { items: nodes.map((n) => ({ number: n.id, title: n.title })) });
}

function findLink(model, name) {
  const link = model.linkKinds.find((l) => l.name === name);
  if (!link) throw new Error(`No link kind ${name}`);
  return link;
}

// The kind or subkind a rule names that owns an ID prefix.
function prefixOwner(model, rule) {
  const [kindName, subName] = rule.split('/');
  const kind = findKind(model, kindName);
  const owner = subName ? kind.subkinds?.find((s) => s.name === subName) : kind;
  if (!owner?.idPrefix) throw new Error(`${rule} has no ID prefix`);
  return owner;
}

// Swaps the ID prefix in an item's title and ID field, keeping the number.
function setPrefix(edit, node, from, to) {
  const swap = (s) => s.replace(new RegExp(`^${esc(from)}-(?=\\d)`), `${to}-`);
  edit.title = swap(edit.title);
  const id = node.sections.find((s) => s.name === 'ID')?.text;
  if (id && swap(id) !== id) edit.body = replaceSections(edit.body, { ID: swap(id) });
}

export function planBulk(model, templates, issues, change) {
  const next = structuredClone(model);
  const nodes = buildGraph(model, issues).nodes;
  const files = { ...templates };
  const original = (i) => ({ title: i.title, body: i.body ?? '', labels: labelNames(i.labels) });
  const edits = new Map(issues.map((i) => [i.number, original(i)]));
  // Applies fn to the templates and issues of the kinds the rules name.
  const forKinds = (rules, onTemplate, onIssue) => {
    for (const kind of model.itemKinds.filter((k) => k.template && rules.some((r) => r.split('/')[0] === k.name))) {
      if (!(kind.template in templates)) throw new Error(`Template ${kind.template} not loaded`);
      files[kind.template] = onTemplate(files[kind.template]);
    }
    for (const node of nodes.filter((n) => rules.some((r) => ruleMatches(r, n)))) onIssue(edits.get(node.id), node);
  };

  const labels = [];
  // Renamed on GitHub (issues keep it) and in every template that mentions it.
  const renameLabel = (from, to) => {
    labels.push({ from, to, issues: issues.filter((i) => labelNames(i.labels).includes(from)).map((i) => i.number) });
    for (const path of Object.keys(templates)) files[path] = files[path].replace(new RegExp(`(?<![\\w:-])${esc(from)}(?![\\w-])`, 'g'), to);
  };
  const mapRules = (fn) => {
    for (const l of next.linkKinds) for (const key of ['from', 'to', 'required']) if (Array.isArray(l[key])) l[key] = l[key].map(fn);
  };

  if (change.type === 'renameItemKind') {
    checkName(change.to);
    if (model.itemKinds.some((k) => k.name === change.to)) throw new Error(`Item kind ${change.to} already exists`);
    const kind = findKind(next, change.name);
    kind.name = change.to;
    mapRules((r) => (r.split('/')[0] === change.name ? change.to + r.slice(change.name.length) : r));
    const rename = (owner, from, to) => {
      if (owner.label?.startsWith(from)) renameLabel(owner.label, (owner.label = to + owner.label.slice(from.length)));
    };
    if (kind.label === `type:${change.name}`) rename(kind, kind.label, `type:${change.to}`);
    for (const sub of kind.subkinds ?? []) rename(sub, `type:${change.name}-`, `type:${change.to}-`);
  } else if (change.type === 'renameSubkind') {
    checkName(change.to);
    const kind = findKind(next, change.kind);
    const sub = kind.subkinds?.find((s) => s.name === change.name);
    if (!sub) throw new Error(`No subkind ${change.kind}/${change.name}`);
    if (kind.subkinds.some((s) => s.name === change.to)) throw new Error(`Subkind ${change.to} already exists`);
    sub.name = change.to;
    mapRules((r) => (r === `${change.kind}/${change.name}` ? `${change.kind}/${change.to}` : r));
    if (sub.label.endsWith(`-${change.name}`)) renameLabel(sub.label, (sub.label = sub.label.slice(0, -change.name.length) + change.to));
    const renameOption = (item) => item.replace(/^( {6}options: )(\[.*\])$/m, (_, key, list) => key + yamlList(JSON.parse(list).map((o) => (o === change.name ? change.to : o))));
    forKinds(
      [`${change.kind}/${change.name}`],
      (t) => splitItems(t).map((it) => (it.startsWith('  - type: dropdown') && hasLabel(it, 'Type') ? renameOption(it) : it)).join(''),
      (e, node) => node.sections.some((s) => s.name === 'Type') && (e.body = replaceSections(e.body, { Type: change.to })),
    );
  } else if (change.type === 'renameIdPrefix') {
    const owner = prefixOwner(next, change.kind);
    const from = owner.idPrefix;
    if (!change.to?.trim()) throw new Error('Missing ID prefix');
    if (model.itemKinds.some((k) => [k, ...(k.subkinds ?? [])].some((o) => o.idPrefix === change.to))) throw new Error(`ID prefix ${change.to} already used`);
    owner.idPrefix = change.to;
    forKinds(
      [change.kind],
      (t) => t.replace(new RegExp(`(?<![\\w-])${esc(from)}(?!\\w)`, 'g'), change.to),
      (e, node) => setPrefix(e, node, from, change.to),
    );
  } else if (change.type === 'renameLinkKind') {
    const link = findLink(next, change.name);
    if (model.linkKinds.some((l) => l.name === change.to)) throw new Error(`Link kind ${change.to} already exists`);
    link.name = change.to;
    forKinds(link.from, (t) => renameFieldLabel(t, change.name, change.to), (e) => (e.body = renameHeading(e.body, change.name, change.to)));
  } else if (change.type === 'renameField') {
    const items = splitItems(templates[findKind(model, change.kind).template] ?? '');
    if (!items.some((it) => hasLabel(it, change.name))) throw new Error(`No field ${change.name} in ${change.kind}`);
    if (items.some((it) => hasLabel(it, change.to))) throw new Error(`Field ${change.to} already exists`);
    forKinds([change.kind], (t) => renameFieldLabel(t, change.name, change.to), (e) => (e.body = renameHeading(e.body, change.name, change.to)));
  } else if (change.type === 'deleteLinkKind') {
    const link = findLink(model, change.name);
    next.linkKinds = next.linkKinds.filter((l) => l.name !== change.name);
    forKinds(link.from, (t) => removeTemplateItem(t, change.name), (e) => (e.body = removeSection(e.body, change.name)));
  } else if (change.type === 'deleteItemKind') {
    const kind = findKind(model, change.name);
    refuse(`${change.name} still has items`, nodes.filter((n) => n.kind === change.name));
    const users = model.linkKinds.filter((l) => [...l.from, ...l.to].some((r) => r.split('/')[0] === change.name));
    if (users.length) throw new Error(`Link kinds use ${change.name}: ${users.map((l) => l.name).join(', ')}`);
    next.itemKinds = next.itemKinds.filter((k) => k.name !== change.name);
    if (kind.template) files[kind.template] = null; // deleted by commitFiles
  } else if (change.type === 'linkTargets') {
    const link = findLink(next, change.name);
    if (change.targets === 'one') {
      const readOnlyId = readOnlyIdPattern(model);
      const count = (text = '') => issueRefs(text).length + new Set(text.match(readOnlyId)).size;
      const several = nodes.filter((n) => link.from.some((r) => ruleMatches(r, n)) && count(n.sections.find((s) => s.name === link.name)?.text) > 1);
      refuse(`These items have more than one ${link.name} link`, several);
    }
    link.targets = change.targets;
  } else if (change.type === 'moveItems') {
    const target = prefixOwner(model, change.to);
    const [, subName] = change.to.split('/');
    const typeLabels = new Set(model.itemKinds.flatMap((k) => [k.label, ...(k.subkinds ?? []).map((s) => s.label)]));
    const moved = change.items.map((n) => nodes.find((node) => node.id === n));
    if (moved.includes(undefined)) throw new Error('Only open items of a kind can be moved');
    for (const node of moved) {
      const e = edits.get(node.id);
      e.labels = [...e.labels.filter((l) => !typeLabels.has(l)), target.label];
      setPrefix(e, node, prefixOwner(model, node.subkind ? `${node.kind}/${node.subkind}` : node.kind).idPrefix, target.idPrefix);
      if (subName) e.body = replaceSections(e.body, { Type: subName });
    }
    const idOf = (e) => e.title.split(':')[0];
    const taken = [...edits.values()].map(idOf);
    refuse('Their new IDs are already taken', moved.filter((n) => taken.filter((id) => id === idOf(edits.get(n.id))).length > 1));
  } else throw new Error(`Unknown bulk edit ${change.type}`);

  for (const path of Object.keys(files)) if (files[path] === templates[path]) delete files[path];
  if (q(next) !== q(model)) files[MODEL_PATH] = JSON.stringify(next, null, 2) + '\n';
  const rewrites = [];
  for (const i of issues) {
    const before = original(i);
    const patch = Object.fromEntries(Object.entries(edits.get(i.number)).filter(([k, v]) => q(v) !== q(before[k])));
    if (Object.keys(patch).length) rewrites.push({ number: i.number, title: i.title, updated_at: i.updated_at, patch });
  }
  return { base: model, model: next, files, labels, issues: rewrites };
}

// Rewrites the issues, skipping any changed since the plan; then, only if none was skipped,
// renames the labels and commits the model and templates. Re-plan from live data to finish a partial run.
// If the model on main is no longer the one planned from, stops before the issues or before the commit.
export async function runBulk(github, plan, message) {
  const modelChanged = async () => q(JSON.parse(await github.readFile(MODEL_PATH))) !== q(plan.base);
  const skipped = [];
  if (await modelChanged()) return { skipped, committed: false, modelChanged: true };
  for (const { number, updated_at, patch } of plan.issues) {
    try {
      await github.updateIssue(number, updated_at, patch);
    } catch (err) {
      if (!err.conflict) throw err;
      skipped.push(number);
    }
  }
  if (skipped.length) return { skipped, committed: false };
  if (await modelChanged()) return { skipped, committed: false, modelChanged: true };
  for (const { from, to } of plan.labels) await github.renameLabel(from, to);
  if (Object.keys(plan.files).length) await github.commitFiles(message, plan.files);
  return { skipped, committed: true };
}
