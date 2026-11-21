import { test } from 'node:test';
import assert from 'node:assert/strict';
import { parseSections, issueRefs } from './sections.js';

const body = '### ID\n\nSCN-304\n\n### Satisfies\n\n#42\n\n### Steps (optional)\n\n_No response_\n\n### Traces to\n\n- #9\n- #28\n';

test('parseSections splits an issue body into its ### fields, in order', () => {
  assert.deepEqual(parseSections(body), [
    { name: 'ID', text: 'SCN-304' },
    { name: 'Satisfies', text: '#42' },
    { name: 'Steps (optional)', text: '' },
    { name: 'Traces to', text: '- #9\n- #28' },
  ]);
});

test('parseSections handles CRLF bodies and an empty body', () => {
  assert.deepEqual(parseSections('### ID\r\n\r\nG-1\r\n'), [{ name: 'ID', text: 'G-1' }]);
  assert.deepEqual(parseSections(null), []);
});

test('issueRefs lists the #NN references in a section', () => {
  assert.deepEqual(issueRefs('- #9\n- #28 and #9'), [9, 28]);
  assert.deepEqual(issueRefs('B1, F-I12-04'), []);
});
