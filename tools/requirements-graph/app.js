// DOM and Cytoscape wiring. Logic lives in graph.js, sections.js and github.js.
import { createClient } from './github.js';
import { buildGraph } from './graph.js';
import { planChange } from './model-edit.js';

const TEMPLATE_DIR = '.github/ISSUE_TEMPLATE';
let loaded; // { github, token } of the last successful load

const REPO = 'FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6';
const MODEL_PATH = 'requirements-model.json';
const TOKEN_KEY = 'requirements-graph-token';

const $ = (id) => document.getElementById(id);
const el = (tag, text) => Object.assign(document.createElement(tag), { textContent: text });

function showSignin(message = '') {
  $('signin-error').textContent = message;
  $('signin').hidden = false;
  $('graph').hidden = $('panel').hidden = true;
}

async function start(token) {
  const github = createClient({ repo: REPO, token });
  try {
    // The model is read from the repo's default branch through the API, so Pages and local copies see the same file.
    const [model, issues] = await Promise.all([github.readFile(MODEL_PATH).then(JSON.parse), github.listIssues()]);
    loaded = { github, token };
    render(model, buildGraph(model, issues));
  } catch (err) {
    if (/GitHub 401/.test(err.message)) localStorage.removeItem(TOKEN_KEY);
    showSignin(`Could not load the graph: ${err.message}`);
  }
}

function render(model, { nodes, edges }) {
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
  const cy = cytoscape({
    container: $('graph'),
    elements: [
      ...nodes.map((n) => ({ data: { id: String(n.id), label: n.title, colour: n.colour } })),
      ...edges.map((e) => ({ data: { source: String(e.source), target: String(e.target), linkKind: e.linkKind } })),
    ],
    style: [
      { selector: 'node', style: { 'background-color': 'data(colour)', label: 'data(label)', 'font-size': 8, 'text-wrap': 'ellipsis', 'text-max-width': 120 } },
      { selector: 'node:selected', style: { 'border-width': 3, 'border-color': '#000' } },
      { selector: 'edge', style: { width: 1, 'curve-style': 'bezier', 'target-arrow-shape': 'triangle', 'line-color': '#aaa', 'target-arrow-color': '#aaa' } },
    ],
    layout: { name: 'cose', animate: false },
  });
  cy.on('tap', 'node', (evt) => showDetails(byId.get(evt.target.id())));
}

function showDetails(node) {
  const link = el('a', `Open #${node.id} on GitHub`);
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
  const { github, token } = loaded;
  try {
    const change = formChange(evt.target);
    status.textContent = 'Committing…';
    const model = JSON.parse(await github.readFile(MODEL_PATH)); // fresh, so another editor's change isn't reverted
    const paths = (await github.listFiles(TEMPLATE_DIR)).filter((p) => /\.ya?ml$/.test(p));
    const templates = Object.fromEntries(await Promise.all(paths.map(async (p) => [p, await github.readFile(p)])));
    const plan = planChange(model, templates, change);
    for (const label of plan.labels) await github.createLabel(label);
    await github.commitFiles(`feat(model): add ${change.type} ${change.name}`, plan.files);
    status.textContent = `Committed: added ${change.type} ${change.name}.`;
    start(token);
  } catch (err) {
    status.textContent = `Not committed: ${err.message}`;
  }
});

$('signout').addEventListener('click', () => {
  localStorage.removeItem(TOKEN_KEY);
  location.reload();
});

const saved = localStorage.getItem(TOKEN_KEY);
if (saved) start(saved);
else showSignin();
