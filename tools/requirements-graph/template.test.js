import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parseTemplate } from './template.js';

const read = (name) => readFileSync(new URL(`../../.github/ISSUE_TEMPLATE/${name}`, import.meta.url), 'utf8');

test('parseTemplate reads the requirement template fields in order, with dropdown options', () => {
  const t = parseTemplate(read('requirement.yaml'));
  assert.equal(t.name, 'Requirement');
  assert.deepEqual(t.labels, ['status:proposed']);
  assert.deepEqual(t.fields.map((f) => f.label), [
    'ID', 'Type', 'Refines', 'Derives from', 'Comes from', 'Author / Responsible', 'Statement',
    'Rationale', 'Acceptance Criteria', 'Dependencies / Related Links', 'Wiki Link', 'Priority', 'Changelog',
  ]);
  const type = t.fields[1];
  assert.equal(type.type, 'dropdown');
  assert.deepEqual(type.options, ['stakeholder', 'system', 'quality']);
  assert.match(type.description, /^stakeholder: a concrete need of a stakeholder, in their terms \("A student needs \.\.\."\)/);
  assert.equal(t.fields[4].required, true);
  assert.equal(t.fields[0].required, false);
  assert.equal(t.fields[0].type, 'input');
  assert.equal(t.fields.at(-1).value, '| Version | Date | Change | Author |\n|---|---|---|---|\n| v0.1 | YYYY-MM-DD | Created | |\n');
});

test('parseTemplate reads a dropdown default and every repo template', () => {
  const goal = parseTemplate(read('goal.yaml'));
  assert.deepEqual(goal.labels, ['type:goal', 'status:proposed']);
  assert.equal(goal.fields.find((f) => f.label === 'Refinement').default, 0);
  for (const name of ['scenario.yaml', 'task.yaml', 'baseline.yaml']) {
    const t = parseTemplate(read(name));
    assert.ok(t.fields.length > 2 && t.fields.every((f) => f.label && f.type), name);
  }
});

test('parseTemplate skips markdown blocks, which have no section in the body', () => {
  const t = parseTemplate(`name: X
body:
  - type: markdown
    attributes:
      value: "Thanks!"
  - type: input
    id: who
    attributes:
      label: Who
      placeholder: 'it''s you'
`);
  assert.deepEqual(t.fields, [{ type: 'input', id: 'who', label: 'Who', placeholder: "it's you", required: false }]);
});
