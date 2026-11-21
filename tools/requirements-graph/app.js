// DOM and Cytoscape wiring. Logic lives in graph.js, sections.js and github.js.
import { createClient } from './github.js';
import { buildGraph } from './graph.js';
import { filterFacets, visibleGraph } from './filters.js';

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
  setupFilters(model, { nodes, edges }, cy);
}

// Checkboxes per facet and the local-graph depth; each change re-applies visibleGraph to the Cytoscape elements.
function setupFilters(model, graph, cy) {
  const hidden = {};
  let selected;
  const edgeKey = (e) => `${e.source}-${e.target}-${e.linkKind}`;
  const apply = () => {
    const depth = Number($('local-depth').value);
    const v = visibleGraph(graph, hidden, depth && selected ? { id: selected, depth } : undefined);
    const edges = new Set(v.edges.map(edgeKey));
    cy.batch(() => {
      cy.nodes().forEach((n) => n.style('display', v.nodes.has(Number(n.id())) ? 'element' : 'none'));
      cy.edges().forEach((e) => e.style('display', edges.has(edgeKey(e.data())) ? 'element' : 'none'));
    });
  };
  $('filters').replaceChildren(
    ...filterFacets(model, graph.nodes)
      .filter((f) => f.values.length)
      .map((f) => {
        hidden[f.name] = new Set();
        const set = el('fieldset');
        set.append(el('legend', f.title));
        for (const value of f.values) {
          const box = Object.assign(el('input'), { type: 'checkbox', checked: true });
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
  $('local-depth').addEventListener('change', apply);
  cy.on('tap', 'node', (evt) => {
    selected = Number(evt.target.id());
    apply();
  });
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
$('signout').addEventListener('click', () => {
  localStorage.removeItem(TOKEN_KEY);
  location.reload();
});

const saved = localStorage.getItem(TOKEN_KEY);
if (saved) start(saved);
else showSignin();
