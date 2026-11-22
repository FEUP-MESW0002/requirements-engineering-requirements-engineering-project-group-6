// DOM and Cytoscape wiring. Logic lives in graph.js, sections.js and github.js.
import { createClient } from './github.js';
import { buildGraph } from './graph.js';
import { filterFacets, visibleGraph } from './filters.js';
import { readOnlyItems } from './readonly.js';
import { traceGaps, isShown } from './gaps.js';
import { parseSections } from './sections.js';
import { parseTemplate } from './template.js';
import { showEditor, showCreator } from './edit-panel.js';
import { nextId, kindEntry, newLabels, newBody, planCreate, creatableRules } from './create.js';
import { planChange, MODEL_PATH } from './model-edit.js';
import { allowedLinkKinds, planLink, planUnlink, applyWrites } from './links.js';
import { planBulk, runBulk } from './bulk.js';

const TEMPLATE_DIR = '.github/ISSUE_TEMPLATE';

const REPO = 'FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6';
// ?branch=<name> tests a branch before merging; issues are shared by every branch.
const BRANCH = new URLSearchParams(location.search).get('branch') ?? 'main';
const TOKEN_KEY = 'requirements-graph-token';

const $ = (id) => document.getElementById(id);
let github, model, issuesById; // set by start(); used by the editor
let shownGraph, linking; // the rendered graph; the node a "Link to…" started from
let cy; // the Cytoscape instance, replaced on every render
let hidden, selected; // filter state, kept across re-renders

const el = (tag, text) => Object.assign(document.createElement(tag), { textContent: text });

function showSignin(message = '') {
  $('signin-error').textContent = message;
  $('signin').hidden = false;
  $('graph').hidden = $('panel').hidden = true;
}

async function start(token) {
  github = createClient({ repo: REPO, token, branch: BRANCH });
  try {
    // The model is read from BRANCH through the API, so Pages and local copies see the same file.
    let issues;
    [model, issues] = await Promise.all([github.readFile(MODEL_PATH).then(JSON.parse), github.listIssues()]);
    issuesById = new Map(issues.map((i) => [i.number, i]));
    const paths = model.itemKinds.flatMap((k) => k.definedIn ?? []);
    const docs = Object.fromEntries(await Promise.all(paths.map(async (p) => [p, await github.readFile(p)])));
    render(model, buildGraph(model, issues, readOnlyItems(model, docs, `https://github.com/${REPO}/blob/${BRANCH}/`)));
  } catch (err) {
    if (/GitHub 401/.test(err.message)) localStorage.removeItem(TOKEN_KEY);
    showSignin(`Could not load the graph: ${err.message}`);
  }
}

function render(model, { nodes, edges }) {
  const gaps = traceGaps(model, { nodes, edges });
  $('signin').hidden = true;
  $('graph').hidden = $('panel').hidden = false;
  $('legend').replaceChildren(
    ...model.itemKinds.map((k) => {
      const item = el('span', k.name);
      const dot = el('i');
      dot.style.background = k.colour;
      item.prepend(dot);
      return item;
    }),
  );
  const byId = new Map(nodes.map((n) => [String(n.id), n]));
  cy?.destroy();
  cy = cytoscape({
    container: $('graph'),
    elements: [
      ...nodes.map((n) => ({ data: { id: String(n.id), label: n.title, colour: n.colour }, classes: gaps.has(n.id) ? 'gap' : '' })),
      ...edges.map((e) => ({ data: { source: String(e.source), target: String(e.target), linkKind: e.linkKind } })),
    ],
    style: [
      { selector: 'node', style: { 'background-color': 'data(colour)', label: 'data(label)', 'font-size': 8, 'text-wrap': 'ellipsis', 'text-max-width': 120 } },
      { selector: 'node.gap', style: { 'border-width': 3, 'border-color': '#d62728' } },
      { selector: 'node:selected', style: { 'border-width': 3, 'border-color': '#000' } },
      { selector: 'edge', style: { width: 1, 'curve-style': 'bezier', 'target-arrow-shape': 'triangle', 'line-color': '#aaa', 'target-arrow-color': '#aaa' } },
    ],
    layout: { name: 'cose', animate: false },
  });
  shownGraph = { nodes, edges };
  cy.on('tap', 'node', (evt) => (linking ? linkTo(byId.get(evt.target.id())) : showDetails(byId.get(evt.target.id()))));
  cy.on('tap', 'edge', (evt) => {
    const d = evt.target.data();
    showEdge(edges.find((e) => String(e.source) === d.source && String(e.target) === d.target && e.linkKind === d.linkKind));
  });
  setupFilters(model, { nodes, edges }, cy, byId, gaps);
}

// Checkboxes per facet and the local-graph depth; each change re-applies visibleGraph to the Cytoscape elements.
function setupFilters(model, graph, cy, byId, gaps) {
  // Read-only kinds (beliefs, findings) start hidden.
  hidden ??= { kind: new Set(model.itemKinds.filter((k) => k.readOnly).map((k) => k.name)) };
  if (!byId.has(String(selected))) selected = undefined; // gone after a reload
  const edgeKey = (e) => `${e.source}-${e.target}-${e.linkKind}`;
  const apply = () => {
    const depth = Number($('local-depth').value);
    const v = visibleGraph(graph, hidden, depth && selected ? { id: selected, depth } : undefined);
    const edges = new Set(v.edges.map(edgeKey));
    cy.batch(() => {
      const gapsOnly = $('gaps-only').checked;
      cy.nodes().forEach((n) => {
        const node = byId.get(n.id());
        n.style('display', v.nodes.has(node.id) && isShown(node, { readOnly: true, gapsOnly }, gaps) ? 'element' : 'none');
      });
      cy.edges().forEach((e) => e.style('display', edges.has(edgeKey(e.data())) ? 'element' : 'none'));
    });
  };
  $('filters').replaceChildren(
    ...filterFacets(model, graph.nodes)
      .filter((f) => f.values.length)
      .map((f) => {
        hidden[f.name] ??= new Set();
        const set = el('fieldset');
        set.append(el('legend', f.title));
        for (const value of f.values) {
          const box = Object.assign(el('input'), { type: 'checkbox', checked: !hidden[f.name].has(value) });
          box.addEventListener('change', () => {
            hidden[f.name][box.checked ? 'delete' : 'add'](value);
            apply();
          });
          const label = el('label', ` ${value}`);
          label.prepend(box);
          set.append(label);
        }
        return set;
      }),
  );
  $('local-depth').onchange = $('gaps-only').onchange = apply; // assigned, so re-renders don't stack listeners
  cy.on('tap', 'node', (evt) => {
    selected = byId.get(evt.target.id()).id;
    apply();
  });
  apply();
}

function showDetails(node) {
  const link = el('a', `Open ${node.readOnly ? '' : '#'}${node.id} on GitHub`);
  link.href = node.url;
  link.target = '_blank';
  link.rel = 'noopener';
  const kind = node.subkind ? `${node.kind} / ${node.subkind}` : node.kind;
  $('details').replaceChildren(
    el('h2', node.title),
    el('p', kind),
    link,
    ...node.sections.flatMap((s) => [el('h3', s.name), el('pre', s.text || '—')]),
  );
  const template = model.itemKinds.find((k) => k.name === node.kind)?.template;
  if (template) {
    const edit = el('button', 'Edit');
    edit.addEventListener('click', () => openEditor(node, template).catch((err) => edit.after(el('p', `Could not open the editor: ${err.message}`))));
    $('details').append(edit);
  }
  if (!node.readOnly) {
    const linkButton = el('button', 'Link to…');
    linkButton.addEventListener('click', () => {
      linking = node;
      say(`Tap the item ${ref(node.id)} should link to.`);
    });
    $('details').append(linkButton);
  }
  for (const role of node.readOnly ? ['child'] : ['child', 'parent']) {
    const button = el('button', `New ${role}…`);
    button.addEventListener('click', () => createItem(node, role));
    $('details').append(button);
  }
}

// Creating items (#50): pure planning in create.js; here prompts, the form and the writes.
const BLOCK_KEY = 'requirements-graph-id-block';
const stub = (rule, id = 0) => {
  const [kind, subkind] = rule.split('/');
  return { id, kind, subkind, sections: [] };
};
const pick = (what, options) => (options.length === 1 ? options[0] : options.find((o) => o === prompt(`${what}? ${options.join(', ')}`, options[0])?.trim()));

async function createItem(selected, role) {
  try {
    let block = Number(localStorage.getItem(BLOCK_KEY));
    if (!block) {
      block = Number(prompt('Your ID block: the hundreds you number your items in, e.g. 3 for 300–399.'));
      if (!Number.isInteger(block) || block < 1) return say('Not created: no ID block.');
      localStorage.setItem(BLOCK_KEY, block);
    }
    const linksFor = (rule) => (role === 'child' ? allowedLinkKinds(model, stub(rule), selected) : allowedLinkKinds(model, selected, stub(rule)));
    const rules = creatableRules(model);
    const fitting = selected ? rules.filter((r) => linksFor(r).length) : rules;
    if (!fitting.length) return say(`Not created: no kind can be a ${role} of ${ref(selected.id)}.`);
    const rule = pick('Which kind', fitting);
    if (!rule) return say('Not created: no kind chosen.');
    let linkKind, areas;
    if (selected) {
      const kinds = linksFor(rule);
      linkKind = kinds.find((k) => k.name === pick('Which link kind', kinds.map((k) => k.name)));
      if (!linkKind) return say('Not created: no link kind chosen.');
      const dry = planCreate(shownGraph, stub(rule), selected, role, linkKind); // throws if it can't go in between
      if (dry.moves.length && !confirm(`${ref(selected.id)} already ${linkKind.name} ${dry.moves.map(ref).join(', ')}. Move it to the new item?`)) return say('Not created.');
      areas = selected.areas ?? [];
    } else {
      labels ??= github.listLabels();
      const names = (await labels).map((l) => l.name).filter((n) => n.startsWith('area:')).map((n) => n.slice(5));
      const area = prompt(`Area (empty for none)? ${names.join(', ')}`, '')?.trim();
      if (area === undefined || (area && !names.includes(area))) return say('Not created: unknown area.');
      areas = area ? [area] : [];
    }
    const path = model.itemKinds.find((k) => k.name === stub(rule).kind).template;
    if (!templates.has(path)) templates.set(path, github.readFile(path).then(parseTemplate));
    const template = await templates.get(path);
    const prefix = kindEntry(model, rule).idPrefix;
    const suggested = nextId(prefix, block, await github.listIssues('all'));
    showCreator({
      container: $('details'),
      heading: `New ${rule}${selected ? `, ${role} of ${ref(selected.id)}` : ''}`,
      template,
      values: { ID: suggested, ...(stub(rule).subkind && { Type: stub(rule).subkind }) },
      async onSubmit({ title, values }) {
        // Decision 24: recomputed from live issues at save time, unless overridden.
        if (values.ID === suggested) values.ID = nextId(prefix, block, await github.listIssues('all'));
        const issue = await github.createIssue({ title: `${values.ID}: ${title}`, body: newBody(template, values), labels: newLabels(model, rule, template, areas) });
        say(`Created #${issue.number}.`);
        if (!selected) return start(localStorage.getItem(TOKEN_KEY));
        issuesById.set(issue.number, issue);
        const plan = planCreate(shownGraph, { ...stub(rule, issue.number), sections: parseSections(issue.body) }, selected, role, linkKind);
        await write(plan).catch((err) => say(`Created #${issue.number}, but not linked: ${err.message}`));
      },
    });
  } catch (err) {
    say(`Not created: ${err.message}`);
  }
}

// Trace link editing (#49): pure planning in links.js; here only prompts and the writes.
const ref = (id) => (typeof id === 'number' ? `#${id}` : id);
const kindName = (n) => (n.subkind ? `${n.kind}/${n.subkind}` : n.kind);
const say = (text) => ($('link-status').textContent = text);

async function linkTo(to) {
  const from = linking;
  linking = undefined;
  const kinds = allowedLinkKinds(model, from, to);
  if (!kinds.length) return say(`Not linked: no link kind goes from ${kindName(from)} to ${kindName(to)}.`);
  let kind = kinds[0];
  if (kinds.length > 1) {
    const pick = prompt(`Which link kind? ${kinds.map((k) => k.name).join(', ')}`, kind.name);
    kind = kinds.find((k) => k.name === pick?.trim());
    if (!kind) return say('Not linked: no link kind chosen.');
  }
  try {
    const plan = planLink(shownGraph, from, to, kind);
    if (plan.moves.length && !confirm(`${ref(from.id)} already ${kind.name} ${plan.moves.map(ref).join(', ')}. Move it to ${ref(to.id)}?`)) {
      return say('Not linked.');
    }
    await write(plan);
  } catch (err) {
    say(`Not linked: ${err.message}`);
  }
}

function showEdge(edge) {
  const remove = el('button', 'Remove link');
  remove.addEventListener('click', () => write(planUnlink(shownGraph, edge)).catch((err) => say(`Not removed: ${err.message}`)));
  $('details').replaceChildren(el('h2', `${ref(edge.source)} ${edge.linkKind} ${ref(edge.target)}`), remove);
}

async function write(plan) {
  for (const id of plan.askRefinement ?? []) {
    const value = prompt(`${ref(id)} gets its first sub-goal. Refinement: AND or OR?`, 'AND')?.trim().toUpperCase();
    if (value !== 'AND' && value !== 'OR') return say('Not saved: Refinement must be AND or OR.');
    plan.writes.push({ id, sections: { Refinement: value } });
  }
  say('Saving…');
  try {
    await applyWrites(github, issuesById, plan.writes);
    say('Saved.');
  } finally {
    start(localStorage.getItem(TOKEN_KEY)); // reload: shows what landed, also after a conflict
  }
}

const templates = new Map();
let labels;
async function openEditor(node, path) {
  if (!templates.has(path)) templates.set(path, github.readFile(path).then(parseTemplate));
  labels ??= github.listLabels();
  showEditor({
    container: $('details'),
    issue: issuesById.get(node.id),
    template: await templates.get(path),
    labels: await labels,
    github,
    async onSaved() {
      await start(localStorage.getItem(TOKEN_KEY)); // reload, so edges and gaps follow the new sections
      const fresh = shownGraph.nodes.find((n) => n.id === node.id);
      if (fresh) showDetails(fresh);
    },
  });
}

$('signin').addEventListener('submit', (evt) => {
  evt.preventDefault();
  const token = $('token').value.trim();
  localStorage.setItem(TOKEN_KEY, token);
  start(token);
});

const list = (s) => s.split(',').map((x) => x.trim()).filter(Boolean);

function formChange(f) {
  const v = Object.fromEntries(new FormData(f));
  const req = v.required.trim();
  return {
    itemKind: () => ({
      type: v.type, name: v.name, colour: v.colour, fields: list(v.fields),
      ...(v.subkinds.trim()
        ? { subkinds: list(v.subkinds).map((s) => ({ name: s.split(':')[0].trim(), idPrefix: s.split(':')[1]?.trim() })) }
        : { idPrefix: v.idPrefix }),
    }),
    subkind: () => ({ type: v.type, kind: v.kind, name: v.name, idPrefix: v.idPrefix }),
    linkKind: () => ({
      type: v.type, name: v.name, from: list(v.from), to: list(v.to), targets: v.targets,
      required: req === 'yes' ? true : req === 'no' || !req ? false : list(req),
    }),
    field: () => ({ type: v.type, kind: v.kind, name: v.name }),
  }[v.type]();
}

$('model-edit').addEventListener('submit', async (evt) => {
  evt.preventDefault();
  const status = $('model-edit-status');
  try {
    const change = formChange(evt.target);
    status.textContent = 'Committing…';
    const latest = JSON.parse(await github.readFile(MODEL_PATH)); // fresh, so another editor's change isn't reverted
    const paths = (await github.listFiles(TEMPLATE_DIR)).filter((p) => /\.ya?ml$/.test(p));
    const texts = Object.fromEntries(await Promise.all(paths.map(async (p) => [p, await github.readFile(p)])));
    const plan = planChange(latest, texts, change);
    for (const label of plan.labels) await github.createLabel(label);
    await github.commitFiles(`feat(model): add ${change.type} ${change.name}`, plan.files);
    status.textContent = `Committed: added ${change.type} ${change.name}.`;
    templates.clear(); // the item editor must see new fields and labels
    labels = undefined;
    start(localStorage.getItem(TOKEN_KEY));
  } catch (err) {
    status.textContent = `Not committed: ${err.message}`;
  }
});

// Bulk edits (#52): Preview plans from live data; Run applies that plan.
let bulkPlan;
$('bulk-edit').addEventListener('input', () => ($('bulk-run').disabled = true));
$('bulk-edit').addEventListener('submit', async (evt) => {
  evt.preventDefault();
  const out = $('bulk-preview');
  const v = Object.fromEntries(new FormData(evt.target));
  const change = { ...v, items: list(v.items).map((n) => Number(n.replace('#', ''))) };
  $('bulk-run').disabled = true;
  try {
    if (evt.submitter.value === 'run') {
      out.textContent = 'Running…';
      const { skipped, committed, modelChanged } = await runBulk(github, bulkPlan, `refactor(model): ${change.type} ${change.name || change.kind}`);
      if (committed) {
        out.textContent = 'Done: every issue rewritten and the model committed.';
        templates.clear();
        labels = undefined;
        start(localStorage.getItem(TOKEN_KEY));
      } else if (modelChanged) out.textContent = 'The model on main changed since the preview, so it was not committed. Preview and run again.';
      else out.textContent = `Changed since the preview, so skipped: ${skipped.map((n) => `#${n}`).join(', ')}. The model is unchanged; preview and run again to finish.`;
      return;
    }
    out.textContent = 'Planning…';
    const latest = JSON.parse(await github.readFile(MODEL_PATH));
    const paths = (await github.listFiles(TEMPLATE_DIR)).filter((p) => /\.ya?ml$/.test(p));
    const texts = Object.fromEntries(await Promise.all(paths.map(async (p) => [p, await github.readFile(p)])));
    bulkPlan = planBulk(latest, texts, await github.listIssues('all'), change); // closed items too: rewritten, counted, and their IDs taken
    const ul = el('ul');
    ul.append(
      ...bulkPlan.issues.map((i) => el('li', `#${i.number} ${i.title}: ${Object.keys(i.patch).join(', ')}`)),
      ...bulkPlan.labels.map((l) => el('li', `label ${l.from} → ${l.to} (on ${l.issues.map((n) => `#${n}`).join(', ') || 'no issues'})`)),
      ...Object.keys(bulkPlan.files).map((p) => el('li', `commit ${p}`)),
    );
    out.replaceChildren(el('p', `${bulkPlan.issues.length} issues to rewrite:`), ul);
    $('bulk-run').disabled = false;
  } catch (err) {
    const ul = el('ul');
    ul.append(...(err.items ?? []).map((i) => el('li', `#${i.number} ${i.title}`)));
    out.replaceChildren(el('p', `Not run: ${err.message}`), ul);
  }
});

$('new-item').addEventListener('click', () => createItem(undefined));

$('signout').addEventListener('click', () => {
  localStorage.removeItem(TOKEN_KEY);
  location.reload();
});

const saved = localStorage.getItem(TOKEN_KEY);
if (saved) start(saved);
else showSignin();
