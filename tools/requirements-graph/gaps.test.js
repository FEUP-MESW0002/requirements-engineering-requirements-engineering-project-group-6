import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { traceGaps, isShown } from './gaps.js';

const model = JSON.parse(readFileSync(new URL('../../requirements-model.json', import.meta.url)));

const nodes = [
  { id: 1, kind: 'goal' },
  { id: 2, kind: 'goal' },
  { id: 3, kind: 'requirement', subkind: 'stakeholder' },
  { id: 4, kind: 'requirement', subkind: 'functional' },
  { id: 5, kind: 'requirement', subkind: 'system' },
  { id: 6, kind: 'scenario' },
  { id: 'B1', kind: 'belief', readOnly: true },
];
const edges = [
  { source: 1, target: 'B1', linkKind: 'Comes from' },
  { source: 3, target: 1, linkKind: 'Refines' },
  { source: 3, target: 'B1', linkKind: 'Comes from' },
  { source: 4, target: 'B1', linkKind: 'Comes from' },
  { source: 5, target: 'B1', linkKind: 'Comes from' },
  { source: 6, target: 3, linkKind: 'Traces to' },
];

test('traceGaps lists the items missing a link kind required for their kind', () => {
  // 2: no Comes from; 5: no Derives from; 6: no Satisfies. 4 needs no Refines (required only for stakeholder).
  assert.deepEqual([...traceGaps(model, { nodes, edges })], [2, 5, 6]);
});

test('beliefs and findings are hidden by default, and "gaps only" shows exactly the gaps', () => {
  const gaps = new Set([2]);
  const shown = (filters) => nodes.filter((n) => isShown(n, filters, gaps)).map((n) => n.id);
  assert.deepEqual(shown({}), [1, 2, 3, 4, 5, 6]);
  assert.deepEqual(shown({ readOnly: true }), [1, 2, 3, 4, 5, 6, 'B1']);
  assert.deepEqual(shown({ readOnly: true, gapsOnly: true }), [2]);
});
