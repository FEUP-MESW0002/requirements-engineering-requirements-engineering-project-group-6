import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { readOnlyItems } from './readonly.js';

const model = JSON.parse(readFileSync(new URL('../../requirements-model.json', import.meta.url)));
const BLOB = 'https://github.com/o/r/blob/main/';

const docs = {
  'docs/11-requirements-elicitation/01-context.md': '## Beliefs\n\n- **B1.** Many students need help (A)\n- **B2.** They would use an app, unlike B1 (A)\n',
  'docs/11-requirements-elicitation/05-synthesis.md':
    '## Findings so far\n\n| Finding | Messages |\n|---|---|\n| **F-I12-01** Help is a favour (B3) | I1-M7 |\n| Do students pay? (F-I12-01) | survey |\n',
  'docs/11-requirements-elicitation/04-interviews/s3-tiago/05-synthesis.md': '### F-I3-01\n\nHelp is a favour, see F-I12-01.\n',
  'docs/11-requirements-elicitation/06-workshop/06-findings.md': '# Workshop findings\n\n| ID | Type |\n|---|---|\n| W-01 | Assumption | Finding help is hard |\n',
};

test('readOnlyItems makes a node per belief and finding defined in its docs, linking to its section', () => {
  const nodes = readOnlyItems(model, docs, BLOB);
  assert.deepEqual(
    nodes.map((n) => [n.id, n.kind, n.readOnly, n.url]),
    [
      ['B1', 'belief', true, `${BLOB}docs/11-requirements-elicitation/01-context.md#beliefs`],
      ['B2', 'belief', true, `${BLOB}docs/11-requirements-elicitation/01-context.md#beliefs`],
      ['F-I12-01', 'finding', true, `${BLOB}docs/11-requirements-elicitation/05-synthesis.md#findings-so-far`],
      ['F-I3-01', 'finding', true, `${BLOB}docs/11-requirements-elicitation/04-interviews/s3-tiago/05-synthesis.md#f-i3-01`],
      ['W-01', 'finding', true, `${BLOB}docs/11-requirements-elicitation/06-workshop/06-findings.md#workshop-findings`],
    ],
  );
  assert.equal(nodes[0].title, 'B1. Many students need help (A)');
  assert.equal(nodes[0].colour, '#9467bd');
});
