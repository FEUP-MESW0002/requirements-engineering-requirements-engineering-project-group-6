import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { planChange } from './model-edit.js';

const read = (p) => readFileSync(new URL(`../../${p}`, import.meta.url), 'utf8');
const model = JSON.parse(read('requirements-model.json'));
const templates = Object.fromEntries(
  ['goal', 'requirement', 'scenario'].map((k) => [`.github/ISSUE_TEMPLATE/${k}.yaml`, read(`.github/ISSUE_TEMPLATE/${k}.yaml`)]),
);

test('a new item kind is added to the model with a template and a type: label', () => {
  const plan = planChange(model, templates, { type: 'itemKind', name: 'risk', idPrefix: 'RSK', colour: '#17becf', fields: ['Description'] });
  const kind = plan.model.itemKinds.find((k) => k.name === 'risk');
  assert.deepEqual(kind, { name: 'risk', idPrefix: 'RSK', label: 'type:risk', template: '.github/ISSUE_TEMPLATE/risk.yaml', colour: '#17becf' });
  assert.deepEqual(plan.labels, [{ name: 'type:risk', color: '17becf' }]);
  assert.deepEqual(JSON.parse(plan.files['requirements-model.json']), plan.model);
  assert.equal(
    plan.files['.github/ISSUE_TEMPLATE/risk.yaml'],
    `name: "Risk"
description: "Create or update a risk"
title: "RSK-<NNN>: <short title>"
labels: ["type:risk", "status:proposed"]
body:
  - type: input
    attributes:
      label: ID
  - type: textarea
    attributes:
      label: "Description"
  - type: textarea
    attributes:
      label: Changelog
      description: "One row per change to the agreed content. Version is the milestone the change belongs to (e.g. v0.1). Minor wording fixes don't need a row; the issue's edit history keeps those"
      value: |
        | Version | Date | Change | Author |
        |---|---|---|---|
        | v0.1 | YYYY-MM-DD | Created | |
`,
  );
  assert.equal(model.itemKinds.some((k) => k.name === 'risk'), false, 'input model is not mutated');
});

test('a new item kind with subkinds gets a Type dropdown and one label per subkind', () => {
  const plan = planChange(model, templates, {
    type: 'itemKind', name: 'risk', colour: '#17becf',
    subkinds: [{ name: 'safety', idPrefix: 'RSK-S' }, { name: 'cost', idPrefix: 'RSK-C' }],
  });
  const kind = plan.model.itemKinds.at(-1);
  assert.deepEqual(kind, {
    name: 'risk', template: '.github/ISSUE_TEMPLATE/risk.yaml', colour: '#17becf',
    subkinds: [
      { name: 'safety', idPrefix: 'RSK-S', label: 'type:risk-safety' },
      { name: 'cost', idPrefix: 'RSK-C', label: 'type:risk-cost' },
    ],
  });
  assert.deepEqual(plan.labels.map((l) => l.name), ['type:risk-safety', 'type:risk-cost']);
  const yaml = plan.files['.github/ISSUE_TEMPLATE/risk.yaml'];
  assert.match(yaml, /^title: "<RSK-S\|RSK-C>-<NNN>: <short title>"$/m);
  assert.match(yaml, /^labels: \["status:proposed"\]$/m);
  assert.match(yaml, /  - type: dropdown\n    attributes:\n      label: Type\n      options: \["safety", "cost"\]\n/);
});

test('a new subkind gets its prefix and a label like its siblings, and an option in the Type dropdown', () => {
  const plan = planChange(model, templates, { type: 'subkind', kind: 'requirement', name: 'legal', idPrefix: 'REQ-LGL' });
  const req = plan.model.itemKinds.find((k) => k.name === 'requirement');
  assert.deepEqual(req.subkinds.at(-1), { name: 'legal', idPrefix: 'REQ-LGL', label: 'type:req-legal' });
  assert.deepEqual(plan.labels, [{ name: 'type:req-legal', color: '2ca02c' }]);
  const path = '.github/ISSUE_TEMPLATE/requirement.yaml';
  assert.equal(
    plan.files[path],
    templates[path].replace('options: ["stakeholder", "system", "quality"]', 'options: ["stakeholder", "system", "quality", "legal"]'),
  );
});

test('a new link kind adds one section before Changelog to each from kind template', () => {
  const link = { name: 'Mitigated by', from: ['goal', 'requirement/system', 'requirement/quality'], to: ['scenario'], targets: 'many', required: true };
  const plan = planChange(model, templates, { type: 'linkKind', ...link });
  assert.deepEqual(plan.model.linkKinds.at(-1), link);
  assert.deepEqual(plan.labels, []);
  const section = `  - type: textarea
    attributes:
      label: "Mitigated by"
      description: "Links to scenario, one per line, e.g. #12"
    validations:
      required: true
  - type: textarea
    attributes:
      label: Changelog
`;
  const changelog = '  - type: textarea\n    attributes:\n      label: Changelog\n';
  const goal = '.github/ISSUE_TEMPLATE/goal.yaml';
  assert.equal(plan.files[goal], templates[goal].replace(changelog, section));
  // From some requirement subkinds only, so GitHub can't require it on every requirement.
  const req = '.github/ISSUE_TEMPLATE/requirement.yaml';
  assert.equal(plan.files[req], templates[req].replace(changelog, section.replace('    validations:\n      required: true\n', '')));
  assert.equal(Object.keys(plan.files).length, 3);
});

test('a link kind that is only required for some subkinds is not marked required in the template', () => {
  const plan = planChange(model, templates, {
    type: 'linkKind', name: 'Checked by', from: ['requirement'], to: ['scenario'], targets: 'one', required: ['requirement/system'],
  });
  assert.match(plan.files['.github/ISSUE_TEMPLATE/requirement.yaml'], /label: "Checked by"\n {6}description: "Link to one scenario, e.g. #12"\n {2}- type: textarea\n {4}attributes:\n {6}label: Changelog/);
});

test('a link kind with a taken name or an unknown kind is rejected', () => {
  const base = { type: 'linkKind', from: ['goal'], to: ['goal'], targets: 'one', required: false };
  assert.throws(() => planChange(model, templates, { ...base, name: 'Refines' }), /Refines/);
  assert.throws(() => planChange(model, templates, { ...base, name: 'X', to: ['nope'] }), /nope/);
  assert.throws(() => planChange(model, templates, { ...base, name: 'X', from: ['requirement/nope'] }), /requirement\/nope/);
});

test('a new field adds a textarea before Changelog and leaves the model file alone', () => {
  const plan = planChange(model, templates, { type: 'field', kind: 'scenario', name: 'Risks' });
  const path = '.github/ISSUE_TEMPLATE/scenario.yaml';
  assert.deepEqual(Object.keys(plan.files), [path]);
  assert.equal(
    plan.files[path],
    templates[path].replace('  - type: textarea\n    attributes:\n      label: Changelog\n', '  - type: textarea\n    attributes:\n      label: "Risks"\n  - type: textarea\n    attributes:\n      label: Changelog\n'),
  );
  assert.throws(() => planChange(model, templates, { type: 'field', kind: 'scenario', name: 'Actors' }), /Actors/);
});

test('kind and subkind names must be lowercase words and ID prefixes are required', () => {
  assert.throws(() => planChange(model, templates, { type: 'itemKind', name: '../../evil', idPrefix: 'E', colour: '#000000' }), /name/);
  assert.throws(() => planChange(model, templates, { type: 'itemKind', name: 'risk', idPrefix: '', colour: '#000000' }), /prefix/);
  assert.throws(() => planChange(model, templates, { type: 'subkind', kind: 'requirement', name: 'Le gal', idPrefix: 'REQ-L' }), /name/);
});

test('a kind whose name or template file already exists is rejected', () => {
  assert.throws(() => planChange(model, templates, { type: 'itemKind', name: 'goal', idPrefix: 'X', colour: '#000000' }), /goal/);
  const withTask = { ...templates, '.github/ISSUE_TEMPLATE/task.yaml': 'name: Task\n' };
  assert.throws(() => planChange(model, withTask, { type: 'itemKind', name: 'task', idPrefix: 'T', colour: '#000000' }), /task\.yaml/);
});
