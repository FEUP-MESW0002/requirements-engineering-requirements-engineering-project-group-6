// Pure edits of the requirements model and the issue templates it implies (#51).
// planChange returns the new model, the files to commit as one commit, and the labels to create.

import { escapeRegExp } from './sections.js';

export const MODEL_PATH = 'requirements-model.json';
const q = JSON.stringify; // a JSON string is a valid YAML double-quoted scalar

const CHANGELOG = `  - type: textarea
    attributes:
      label: Changelog
      description: "One row per change to the agreed content. Version is the milestone the change belongs to (e.g. v0.1). Minor wording fixes don't need a row; the issue's edit history keeps those"
      value: |
        | Version | Date | Change | Author |
        |---|---|---|---|
        | v0.1 | YYYY-MM-DD | Created | |
`;

const textarea = (label, description, required) => `  - type: textarea
    attributes:
      label: ${q(label)}
${description ? `      description: ${q(description)}\n` : ''}${required ? '    validations:\n      required: true\n' : ''}`;

export const yamlList = (items) => `[${items.map(q).join(', ')}]`;

const typeDropdown = (names) => `  - type: dropdown
    attributes:
      label: Type
      options: ${yamlList(names)}
`;

function kindTemplate(kind, fields) {
  const cap = kind.name[0].toUpperCase() + kind.name.slice(1);
  const prefix = kind.subkinds ? `<${kind.subkinds.map((s) => s.idPrefix).join('|')}>` : kind.idPrefix;
  return `name: ${q(cap)}
description: ${q(`Create or update a ${kind.name}`)}
title: ${q(`${prefix}-<NNN>: <short title>`)}
labels: ${yamlList(kind.subkinds ? ['status:proposed'] : [kind.label, 'status:proposed'])}
body:
  - type: input
    attributes:
      label: ID
${kind.subkinds ? typeDropdown(kind.subkinds.map((s) => s.name)) : ''}${fields.map((f) => textarea(f)).join('')}${CHANGELOG}`;
}

// Kind names become file paths and labels, so keep them to plain lowercase words.
export function checkName(name) {
  if (!/^[a-z][a-z0-9-]*$/.test(name)) throw new Error(`Invalid name ${q(name)}: use lowercase letters, digits and -`);
}

function checkNew({ name, idPrefix }) {
  checkName(name);
  if (!idPrefix?.trim()) throw new Error(`Missing ID prefix for ${name}`);
}

// editable: refuse read-only kinds (beliefs, findings), which have no template to change.
export function findKind(model, name, editable = false) {
  const kind = model.itemKinds.find((k) => k.name === name);
  if (!kind || (editable && kind.readOnly)) throw new Error(`No ${editable ? 'editable ' : ''}item kind ${name}`);
  return kind;
}

function templateOf(templates, kind) {
  if (!(kind.template in templates)) throw new Error(`Template ${kind.template} not loaded`);
  return templates[kind.template];
}

// Template edits work on the text so comments, quoting and order elsewhere survive.
// A template body is a list of items each starting with "  - type: ".
export const splitItems = (text) => text.split(/(?=^ {2}- type: )/m);
export const hasLabel = (item, name) => new RegExp(`^ {6}label: "?${escapeRegExp(name)}"?$`, 'm').test(item);

function insertBeforeChangelog(text, item) {
  const items = splitItems(text);
  const i = items.findIndex((it) => hasLabel(it, 'Changelog'));
  items.splice(i >= 0 ? i : items.length, 0, item);
  return items.join('');
}

// A rule names a kind ("requirement") or one subkind ("requirement/system").
export function checkRule(model, rule) {
  const [kindName, subName] = rule.split('/');
  const kind = model.itemKinds.find((k) => k.name === kindName);
  if (!kind || (subName && !kind.subkinds?.some((s) => s.name === subName))) throw new Error(`Unknown kind ${rule}`);
}

// Appends to the existing options (they may leave out retired subkinds); adds the dropdown after ID if missing.
function addTypeOption(text, name) {
  const items = splitItems(text);
  const i = items.findIndex((it) => it.startsWith('  - type: dropdown') && hasLabel(it, 'Type'));
  if (i >= 0) items[i] = items[i].replace(/^( {6}options: )(\[.*\])$/m, (_, key, list) => key + yamlList([...JSON.parse(list), name]));
  else items.splice(items.findIndex((it) => hasLabel(it, 'ID')) + 1, 0, typeDropdown([name]));
  return items.join('');
}

export function planChange(model, templates, change) {
  const next = structuredClone(model);
  const files = {};
  const labels = [];
  const label = (name, colour) => labels.push({ name, color: colour.replace('#', '') });
  if (change.type === 'itemKind') {
    const { name, idPrefix, colour, subkinds, fields = [] } = change;
    for (const k of subkinds ?? [change]) checkNew(k);
    checkName(name);
    const template = `.github/ISSUE_TEMPLATE/${name}.yaml`;
    if (model.itemKinds.some((k) => k.name === name)) throw new Error(`Item kind ${name} already exists`);
    if (template in templates) throw new Error(`${template} already exists`);
    const kind = subkinds
      ? { name, template, colour, subkinds: subkinds.map((s) => ({ ...s, label: `type:${name}-${s.name}` })) }
      : { name, idPrefix, label: `type:${name}`, template, colour };
    next.itemKinds.push(kind);
    files[template] = kindTemplate(kind, fields);
    for (const l of kind.subkinds?.map((s) => s.label) ?? [kind.label]) label(l, colour);
  } else if (change.type === 'subkind') {
    checkNew(change);
    const kind = findKind(next, change.kind, true);
    if (kind.subkinds?.some((s) => s.name === change.name)) throw new Error(`Subkind ${change.name} already exists`);
    // Follow the siblings' label style (type:req-stakeholder -> type:req-legal).
    const base = kind.subkinds?.[0].label.replace(/[^-]+$/, '') ?? `type:${kind.name}-`;
    const sub = { name: change.name, idPrefix: change.idPrefix, label: base + change.name };
    (kind.subkinds ??= []).push(sub);
    files[kind.template] = addTypeOption(templateOf(templates, kind), sub.name);
    label(sub.label, kind.colour);
  } else if (change.type === 'linkKind') {
    const { name, from, to, targets, required } = change;
    if (model.linkKinds.some((l) => l.name === name)) throw new Error(`Link kind ${name} already exists`);
    for (const rule of [...from, ...to]) checkRule(model, rule);
    next.linkKinds.push({ name, from, to, targets, required });
    const description = targets === 'one' ? `Link to one ${to.join(' or ')}, e.g. #12` : `Links to ${to.join(' or ')}, one per line, e.g. #12`;
    // A template can't require a field for some subkinds only, so GitHub enforces it only when the whole kind must have it.
    for (const kindName of new Set(from.map((r) => r.split('/')[0]))) {
      const kind = findKind(next, kindName, true);
      const section = textarea(name, description, required === true && from.includes(kindName));
      files[kind.template] = insertBeforeChangelog(files[kind.template] ?? templateOf(templates, kind), section);
    }
  } else if (change.type === 'field') {
    // Fields live only in the kind's template, not in the model file.
    const kind = findKind(model, change.kind, true);
    const text = templateOf(templates, kind);
    if (splitItems(text).some((it) => hasLabel(it, change.name))) throw new Error(`Field ${change.name} already exists`);
    return { model, files: { [kind.template]: insertBeforeChangelog(text, textarea(change.name)) }, labels };
  } else throw new Error(`Unknown change ${change.type}`);
  files[MODEL_PATH] = JSON.stringify(next, null, 2) + '\n';
  return { model: next, files, labels };
}
