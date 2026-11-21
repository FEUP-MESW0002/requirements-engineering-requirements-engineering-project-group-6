import { test } from 'node:test';
import assert from 'node:assert/strict';
import { replaceSections, appendChangelogRow, setScopedLabel } from './edit.js';

const body = '### ID\n\nSCN-304\n\n### Satisfies\n\n#42\n\n### Steps (optional)\n\n_No response_\n\n### Traces to\n\n- #9\n- #28\n';

test('replaceSections rewrites only the changed sections', () => {
  assert.equal(
    replaceSections(body, { ID: 'SCN-304', Satisfies: '#43', 'Steps (optional)': '1. Ask\n2. Answer', 'Traces to': '- #9\n- #28' }),
    '### ID\n\nSCN-304\n\n### Satisfies\n\n#43\n\n### Steps (optional)\n\n1. Ask\n2. Answer\n\n### Traces to\n\n- #9\n- #28\n',
  );
});

test('replaceSections leaves the body byte-identical when nothing changed', () => {
  const odd = '### ID\r\n\r\n  SCN-304  \r\n### Steps (optional)\n\n_No response_\n\n\n### Traces to\n- #9';
  assert.equal(replaceSections(odd, { ID: 'SCN-304', 'Steps (optional)': '', 'Traces to': '- #9\n' }), odd);
  const crlf = '### Traces to\r\n\r\n- #9\r\n- #28\r\n';
  assert.equal(replaceSections(crlf, { 'Traces to': '- #9\n- #28' }), crlf);
});

test('replaceSections keeps the bytes around a changed section', () => {
  const crlf = '### ID\r\n\r\nG-1\r\n\r\n### Goal Statement\r\n\r\nOld\r\n';
  assert.equal(replaceSections(crlf, { 'Goal Statement': 'New' }), '### ID\r\n\r\nG-1\r\n\r\n### Goal Statement\r\n\r\nNew\r\n');
});

test('replaceSections writes GitHub\'s placeholder for a cleared field and appends a missing section', () => {
  assert.equal(
    replaceSections('### ID\n\nG-1\n\n### Refines\n\n#4\n', { Refines: ' ', Changelog: '| a |' }),
    '### ID\n\nG-1\n\n### Refines\n\n_No response_\n\n### Changelog\n\n| a |\n',
  );
  assert.equal(replaceSections('', { ID: 'G-1' }), '### ID\n\nG-1\n');
});

test('appendChangelogRow adds a row to the Changelog table, escaping pipes', () => {
  const table = '| Version | Date | Change | Author |\n|---|---|---|---|\n| v0.1 | 2026-11-01 | Created | Ana |';
  assert.equal(
    appendChangelogRow(table, { version: 'v0.2', date: '2026-11-21', change: 'Reworded a|b', author: 'octocat' }),
    `${table}\n| v0.2 | 2026-11-21 | Reworded a\\|b | octocat |`,
  );
  assert.equal(
    appendChangelogRow('', { version: 'v0.1', date: '2026-11-21', change: 'Created', author: 'x' }),
    '| Version | Date | Change | Author |\n|---|---|---|---|\n| v0.1 | 2026-11-21 | Created | x |',
  );
});

test('setScopedLabel replaces the one label of a scope and keeps the others', () => {
  const labels = [{ name: 'type:goal' }, { name: 'status:proposed' }, 'priority:low'];
  assert.deepEqual(setScopedLabel(labels, 'status', 'approved'), ['type:goal', 'priority:low', 'status:approved']);
  assert.deepEqual(setScopedLabel(labels, 'priority', ''), ['type:goal', 'status:proposed']);
});
