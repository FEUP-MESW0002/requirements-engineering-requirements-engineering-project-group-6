// DOM and Cytoscape wiring. Logic lives in graph.js, sections.js and github.js.
import { createClient } from './github.js';
import { buildGraph } from './graph.js';
import { parseSections } from './sections.js';
import { parseTemplate } from './template.js';
import { showEditor } from './edit-panel.js';

const REPO = 'FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6';
const MODEL_PATH = 'requirements-model.json';
const TOKEN_KEY = 'requirements-graph-token';

const $ = (id) => document.getElementById(id);
let github, model, issuesById; // set by start(); used by the editor

const el = (tag, text) => Object.assign(document.createElement(tag), { textContent: text });

function showSignin(message = '') {
  $('signin-error').textContent = message;
  $('signin').hidden = false;
  $('graph').hidden = $('panel').hidden = true;
}

async function start(token) {
  github = createClient({ repo: REPO, token });
  try {
    // The model is read from the repo's default branch through the API, so Pages and local copies see the same file.
    let issues;
    [model, issues] = await Promise.all([github.readFile(MODEL_PATH).then(JSON.parse), github.listIssues()]);
    issuesById = new Map(issues.map((i) => [i.number, i]));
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
  const template = model.itemKinds.find((k) => k.name === node.kind)?.template;
  if (template) {
    const edit = el('button', 'Edit');
    edit.addEventListener('click', () => openEditor(node, template).catch((err) => edit.after(el('p', `Could not open the editor: ${err.message}`))));
    $('details').append(edit);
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
    onSaved(issue) {
      issuesById.set(issue.number, issue);
      node.sections = parseSections(issue.body);
      showDetails(node);
    },
  });
}

$('signin').addEventListener('submit', (evt) => {
  evt.preventDefault();
  const token = $('token').value.trim();
  localStorage.setItem(TOKEN_KEY, token);
  start(token);
});
$('signout').addEventListener('click', () => {
  localStorage.removeItem(TOKEN_KEY);
  location.reload();
});

const saved = localStorage.getItem(TOKEN_KEY);
if (saved) start(saved);
else showSignin();
