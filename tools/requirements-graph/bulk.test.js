import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { planBulk, runBulk } from './bulk.js';

const read = (p) => readFileSync(new URL(`../../${p}`, import.meta.url), 'utf8');
const model = JSON.parse(read('requirements-model.json'));
const templates = Object.fromEntries(
  ['goal', 'requirement', 'scenario'].map((k) => [`.github/ISSUE_TEMPLATE/${k}.yaml`, read(`.github/ISSUE_TEMPLATE/${k}.yaml`)]),
);
const issue = (number, label, title, body) => ({ number, title, labels: [{ name: label }], body, updated_at: `t${number}` });
const issues = [
  issue(1, 'type:goal', 'G-001: Learn', '### ID\n\nG-001\n\n### Refines\n\n_No response_\n\n### Comes from\n\nB1'),
  issue(2, 'type:req-stakeholder', 'REQ-STK-001: Need', '### ID\n\nREQ-STK-001\n\n### Type\n\nstakeholder\n\n### Refines\n\n#1\n\n### Statement\n\nA student needs'),
  issue(3, 'type:req-system', 'REQ-SYS-001: Shall', '### ID\n\nREQ-SYS-001\n\n### Type\n\nsystem\n\n### Derives from\n\n#2'),
  issue(4, 'type:scenario', 'SCN-001: Story', '### ID\n\nSCN-001\n\n### Satisfies\n\n#1\n\n### Traces to\n\n#2\n#3'),
];

test('renaming a link kind renames it in the model, its templates and every issue section, keeping the links', () => {
  const plan = planBulk(model, templates, issues, { type: 'renameLinkKind', name: 'Refines', to: 'Parent' });
  assert.equal(plan.model.linkKinds[0].name, 'Parent');
  assert.deepEqual(plan.issues.map((i) => i.number), [1, 2]);
  assert.deepEqual(plan.issues[1], {
    number: 2, title: 'REQ-STK-001: Need', updated_at: 't2',
    patch: { body: '### ID\n\nREQ-STK-001\n\n### Type\n\nstakeholder\n\n### Parent\n\n#1\n\n### Statement\n\nA student needs' },
  });
  for (const k of ['goal', 'requirement']) {
    const text = plan.files[`.github/ISSUE_TEMPLATE/${k}.yaml`];
    assert.match(text, /^ {6}label: "Parent"$/m);
    assert.doesNotMatch(text, /label: "?Refines"?$/m);
  }
  assert.equal('.github/ISSUE_TEMPLATE/scenario.yaml' in plan.files, false);
  assert.deepEqual(JSON.parse(plan.files['requirements-model.json']), plan.model);
  assert.equal(model.linkKinds[0].name, 'Refines', 'input model is not mutated');
});

test('deleting an item kind that has items is refused and lists them', () => {
  assert.throws(() => planBulk(model, templates, issues, { type: 'deleteItemKind', name: 'scenario' }), (err) => {
    assert.deepEqual(err.items, [{ number: 4, title: 'SCN-001: Story' }]);
    return true;
  });
});

test('deleting an item kind with no items removes it and its template; one a link kind uses is refused', () => {
  assert.throws(() => planBulk(model, templates, issues.slice(0, 3), { type: 'deleteItemKind', name: 'scenario' }), /Satisfies, Traces to/);
  const noLinks = { ...model, linkKinds: model.linkKinds.filter((l) => !l.from.includes('scenario')) };
  const plan = planBulk(noLinks, templates, issues.slice(0, 3), { type: 'deleteItemKind', name: 'scenario' });
  assert.equal(plan.model.itemKinds.some((k) => k.name === 'scenario'), false);
  assert.equal(plan.files['.github/ISSUE_TEMPLATE/scenario.yaml'], null);
  assert.deepEqual(plan.issues, []);
});

test('changing a link kind to one target is refused while an item has several, and lists them', () => {
  assert.throws(() => planBulk(model, templates, issues, { type: 'linkTargets', name: 'Traces to', targets: 'one' }), (err) => {
    assert.deepEqual(err.items, [{ number: 4, title: 'SCN-001: Story' }]);
    return true;
  });
  const fixed = issues.map((i) => (i.number === 4 ? { ...i, body: i.body.replace('\n#3', '') } : i));
  const plan = planBulk(model, templates, fixed, { type: 'linkTargets', name: 'Traces to', targets: 'one' });
  assert.equal(plan.model.linkKinds.find((l) => l.name === 'Traces to').targets, 'one');
  assert.deepEqual(Object.keys(plan.files), ['requirements-model.json']);
});

test('deleting a link kind removes it from the model, its templates and the issue sections', () => {
  const plan = planBulk(model, templates, issues, { type: 'deleteLinkKind', name: 'Refines' });
  assert.equal(plan.model.linkKinds.some((l) => l.name === 'Refines'), false);
  assert.deepEqual(plan.issues.map((i) => [i.number, i.patch.body]), [
    [1, '### ID\n\nG-001\n\n### Comes from\n\nB1'],
    [2, '### ID\n\nREQ-STK-001\n\n### Type\n\nstakeholder\n\n### Statement\n\nA student needs'],
  ]);
  assert.doesNotMatch(plan.files['.github/ISSUE_TEMPLATE/requirement.yaml'], /label: Refines/);
  assert.match(plan.files['.github/ISSUE_TEMPLATE/requirement.yaml'], /label: Derives from/);
});

test('renaming a field renames its template label and its heading in the kind\'s issues only', () => {
  const plan = planBulk(model, templates, issues, { type: 'renameField', kind: 'requirement', name: 'Statement', to: 'Need' });
  assert.deepEqual(Object.keys(plan.files), ['.github/ISSUE_TEMPLATE/requirement.yaml']);
  assert.match(plan.files['.github/ISSUE_TEMPLATE/requirement.yaml'], /^ {6}label: "Need"$/m);
  assert.deepEqual(plan.issues.map((i) => i.number), [2]);
  assert.match(plan.issues[0].patch.body, /### Need\n\nA student needs$/);
  assert.throws(() => planBulk(model, templates, issues, { type: 'renameField', kind: 'requirement', name: 'Nope', to: 'X' }), /No field Nope/);
  assert.throws(() => planBulk(model, templates, issues, { type: 'renameLinkKind', name: 'Refines', to: 'Satisfies' }), /already exists/);
});

test('renaming an item kind renames its type: label (issues keep it), its link rules and its template labels', () => {
  const plan = planBulk(model, templates, issues, { type: 'renameItemKind', name: 'goal', to: 'objective' });
  assert.deepEqual(plan.model.itemKinds[0], { ...model.itemKinds[0], name: 'objective', label: 'type:objective' });
  assert.deepEqual(plan.model.linkKinds[0].from, ['objective', 'requirement/stakeholder', 'requirement/functional']);
  assert.deepEqual(plan.model.linkKinds[2].to, ['objective']);
  assert.deepEqual(plan.labels, [{ from: 'type:goal', to: 'type:objective', issues: [1] }]);
  assert.deepEqual(plan.issues, []);
  assert.match(plan.files['.github/ISSUE_TEMPLATE/goal.yaml'], /^labels: \["type:objective", "status:proposed"\]$/m);
  const req = planBulk(model, templates, issues, { type: 'renameItemKind', name: 'requirement', to: 'req' });
  assert.deepEqual(req.model.linkKinds[0].required, ['req/stakeholder']);
  assert.deepEqual(req.labels, [], 'subkind labels not named after the kind stay');
  assert.throws(() => planBulk(model, templates, issues, { type: 'renameItemKind', name: 'goal', to: 'scenario' }), /already exists/);
});

test('renaming a subkind renames its label, its rules, the Type option and the Type field of its issues', () => {
  const plan = planBulk(model, templates, issues, { type: 'renameSubkind', kind: 'requirement', name: 'system', to: 'platform' });
  assert.deepEqual(plan.model.itemKinds[1].subkinds[1], { name: 'platform', idPrefix: 'REQ-SYS', label: 'type:req-platform' });
  assert.deepEqual(plan.model.linkKinds[1].from, ['requirement/platform', 'requirement/quality']);
  assert.deepEqual(plan.labels, [{ from: 'type:req-system', to: 'type:req-platform', issues: [3] }]);
  const yaml = plan.files['.github/ISSUE_TEMPLATE/requirement.yaml'];
  assert.match(yaml, /options: \["stakeholder", "platform", "quality"\]/);
  assert.match(yaml, /type:req-platform or type:req-quality/);
  assert.deepEqual(plan.issues.map((i) => [i.number, i.patch.body]), [[3, '### ID\n\nREQ-SYS-001\n\n### Type\n\nplatform\n\n### Derives from\n\n#2']]);
});

test('renaming an ID prefix rewrites the titles and ID fields of its items and the template', () => {
  const plan = planBulk(model, templates, issues, { type: 'renameIdPrefix', kind: 'requirement/system', to: 'REQ-PLT' });
  assert.equal(plan.model.itemKinds[1].subkinds[1].idPrefix, 'REQ-PLT');
  assert.deepEqual(plan.issues, [{
    number: 3, title: 'REQ-SYS-001: Shall', updated_at: 't3',
    patch: { title: 'REQ-PLT-001: Shall', body: '### ID\n\nREQ-PLT-001\n\n### Type\n\nsystem\n\n### Derives from\n\n#2' },
  }]);
  assert.match(plan.files['.github/ISSUE_TEMPLATE/requirement.yaml'], /REQ-PLT \(system\)/);
  const goal = planBulk(model, templates, issues, { type: 'renameIdPrefix', kind: 'goal', to: 'OBJ' });
  assert.match(goal.files['.github/ISSUE_TEMPLATE/goal.yaml'], /^title: "OBJ-<NNN>: <goal statement>"$/m);
  assert.deepEqual(goal.issues.map((i) => i.patch.title), ['OBJ-001: Learn']);
  assert.throws(() => planBulk(model, templates, issues, { type: 'renameIdPrefix', kind: 'goal', to: 'SCN' }), /already used/);
});

test('moving items swaps their type: label, ID prefix and Type field; the model is unchanged', () => {
  const withStatus = issues.map((i) => (i.number === 2 ? { ...i, labels: [...i.labels, { name: 'status:proposed' }] } : i));
  const plan = planBulk(model, templates, withStatus, { type: 'moveItems', items: [2], to: 'requirement/quality' });
  assert.deepEqual(plan.files, {});
  assert.deepEqual(plan.issues, [{
    number: 2, title: 'REQ-STK-001: Need', updated_at: 't2',
    patch: {
      title: 'REQ-QLT-001: Need',
      body: '### ID\n\nREQ-QLT-001\n\n### Type\n\nquality\n\n### Refines\n\n#1\n\n### Statement\n\nA student needs',
      labels: ['status:proposed', 'type:req-quality'],
    },
  }]);
  assert.throws(() => planBulk(model, templates, issues, { type: 'moveItems', items: [2], to: 'requirement/system' }), (err) => {
    assert.match(err.message, /already taken/);
    assert.deepEqual(err.items, [{ number: 2, title: 'REQ-STK-001: Need' }]);
    return true;
  });
});

// A fake GitHub holding live issues; `edited` issues were changed by someone else since the preview.
// `models`: the model file's text on main at each read, the unchanged model once they run out.
function fakeGithub(live, edited = new Set(), models = []) {
  const calls = [];
  return {
    calls,
    async readFile(path) {
      assert.equal(path, 'requirements-model.json');
      return models.shift() ?? JSON.stringify(model);
    },
    async updateIssue(number, expected, patch) {
      calls.push(`update #${number}`);
      const i = live.findIndex((x) => x.number === number);
      if (edited.has(number) || live[i].updated_at !== expected) throw Object.assign(new Error('changed'), { conflict: true });
      live[i] = { ...live[i], ...patch, labels: patch.labels ?? live[i].labels, updated_at: `${expected}+` };
    },
    async renameLabel(from, to) { calls.push(`label ${from} -> ${to}`); },
    async commitFiles(message, files) { calls.push(`commit ${Object.keys(files).sort().join(' ')}`); },
  };
}

test('a run with a skipped issue leaves the model unchanged, and a re-run from live data finishes it', async () => {
  const live = structuredClone(issues);
  const change = { type: 'renameLinkKind', name: 'Refines', to: 'Parent' };
  const first = fakeGithub(live, new Set([1]));
  assert.deepEqual(await runBulk(first, planBulk(model, templates, live, change), 'm'), { skipped: [1], committed: false });
  assert.deepEqual(first.calls, ['update #1', 'update #2']);

  const again = planBulk(model, templates, live, change);
  assert.deepEqual(again.issues.map((i) => i.number), [1], 'already rewritten issues drop out');
  const second = fakeGithub(live);
  assert.deepEqual(await runBulk(second, again, 'm'), { skipped: [], committed: true });
  assert.deepEqual(second.calls, [
    'update #1',
    'commit .github/ISSUE_TEMPLATE/goal.yaml .github/ISSUE_TEMPLATE/requirement.yaml requirements-model.json',
  ]);
  assert.deepEqual(planBulk(model, templates, live, change).issues, []);
});

test('a run renames labels after the issues and before the commit', async () => {
  const gh = fakeGithub(structuredClone(issues));
  await runBulk(gh, planBulk(model, templates, issues, { type: 'renameItemKind', name: 'goal', to: 'objective' }), 'm');
  assert.deepEqual(gh.calls, ['label type:goal -> type:objective', 'commit .github/ISSUE_TEMPLATE/goal.yaml requirements-model.json']);
});

test('a run refuses to write anything if the model on main changed since the preview', async () => {
  const changed = JSON.stringify({ ...model, linkKinds: model.linkKinds.slice(1) });
  const gh = fakeGithub(structuredClone(issues), new Set(), [changed]);
  const plan = planBulk(model, templates, issues, { type: 'renameLinkKind', name: 'Refines', to: 'Parent' });
  assert.deepEqual(await runBulk(gh, plan, 'm'), { skipped: [], committed: false, modelChanged: true });
  assert.deepEqual(gh.calls, []);
});

test('a run refuses the commit if the model on main changed while it rewrote the issues', async () => {
  const changed = JSON.stringify({ ...model, linkKinds: model.linkKinds.slice(1) });
  const gh = fakeGithub(structuredClone(issues), new Set(), [JSON.stringify(model), changed]);
  const plan = planBulk(model, templates, issues, { type: 'renameItemKind', name: 'goal', to: 'objective' });
  assert.deepEqual(await runBulk(gh, plan, 'm'), { skipped: [], committed: false, modelChanged: true });
  assert.ok(!gh.calls.some((c) => c.startsWith('commit') || c.startsWith('label')), 'no label rename or commit');
});
