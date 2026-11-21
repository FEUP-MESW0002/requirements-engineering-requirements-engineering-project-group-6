import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createClient } from './github.js';

// A fake fetch that records requests and answers from a table of URL -> body.
function fakeFetch(routes) {
  const calls = [];
  const fetch = async (url, init) => {
    calls.push({ url, headers: init.headers });
    if (!(url in routes)) return new Response('Not Found', { status: 404, statusText: 'Not Found' });
    const body = routes[url];
    return new Response(typeof body === 'string' ? body : JSON.stringify(body));
  };
  return { fetch, calls };
}

const api = 'https://api.github.com/repos/o/r';

test('listIssues pages through open issues and drops pull requests', async () => {
  const page1 = Array.from({ length: 100 }, (_, i) => ({ number: i + 1 }));
  const { fetch, calls } = fakeFetch({
    [`${api}/issues?state=open&per_page=100&page=1`]: page1,
    [`${api}/issues?state=open&per_page=100&page=2`]: [{ number: 101 }, { number: 102, pull_request: {} }],
  });
  const issues = await createClient({ repo: 'o/r', token: 'T', fetch }).listIssues();
  assert.equal(issues.length, 101);
  assert.equal(issues.at(-1).number, 101);
  assert.equal(calls[0].headers.Authorization, 'Bearer T');
});

test('readFile returns a repo file as text', async () => {
  const { fetch, calls } = fakeFetch({ [`${api}/contents/requirements-model.json`]: '{"itemKinds":[]}' });
  const text = await createClient({ repo: 'o/r', token: 'T', fetch }).readFile('requirements-model.json');
  assert.equal(text, '{"itemKinds":[]}');
  assert.equal(calls[0].headers.Accept, 'application/vnd.github.raw+json');
});

test('a failed request throws with the status', async () => {
  const { fetch } = fakeFetch({});
  await assert.rejects(createClient({ repo: 'o/r', token: 'bad', fetch }).readFile('x'), /404/);
});

// A fake fetch for writes: routes are keyed by "METHOD url"; JSON request bodies are recorded.
function fakeApi(routes) {
  const calls = [];
  const fetch = async (url, init = {}) => {
    const key = `${init.method ?? 'GET'} ${url}`;
    calls.push({ key, body: init.body && JSON.parse(init.body) });
    if (!(key in routes)) return new Response('Not Found', { status: 404, statusText: 'Not Found' });
    const [status, body] = routes[key];
    return new Response(JSON.stringify(body), { status });
  };
  return { fetch, calls };
}

test('commitFiles writes several files as one commit on main', async () => {
  const { fetch, calls } = fakeApi({
    [`GET ${api}/git/ref/heads/main`]: [200, { object: { sha: 'c1' } }],
    [`GET ${api}/git/commits/c1`]: [200, { tree: { sha: 't1' } }],
    [`POST ${api}/git/trees`]: [201, { sha: 't2' }],
    [`POST ${api}/git/commits`]: [201, { sha: 'c2' }],
    [`PATCH ${api}/git/refs/heads/main`]: [200, {}],
  });
  const sha = await createClient({ repo: 'o/r', token: 'T', fetch }).commitFiles('feat: add risk', { 'a.json': '{}\n', 'b/c.yaml': 'x: 1\n' });
  assert.equal(sha, 'c2');
  assert.deepEqual(calls.map((c) => c.key.split(' ')[0] + ' ' + c.key.slice(c.key.indexOf('/repos/o/r') + 10)), [
    'GET /git/ref/heads/main', 'GET /git/commits/c1', 'POST /git/trees', 'POST /git/commits', 'PATCH /git/refs/heads/main',
  ]);
  assert.deepEqual(calls[2].body, {
    base_tree: 't1',
    tree: [
      { path: 'a.json', mode: '100644', type: 'blob', content: '{}\n' },
      { path: 'b/c.yaml', mode: '100644', type: 'blob', content: 'x: 1\n' },
    ],
  });
  assert.deepEqual(calls[3].body, { message: 'feat: add risk', tree: 't2', parents: ['c1'] });
  assert.deepEqual(calls[4].body, { sha: 'c2', force: false });
});

test('createLabel creates a label and ignores one that already exists', async () => {
  const { fetch, calls } = fakeApi({ [`POST ${api}/labels`]: [201, {}] });
  await createClient({ repo: 'o/r', token: 'T', fetch }).createLabel({ name: 'type:risk', color: '17becf' });
  assert.deepEqual(calls[0].body, { name: 'type:risk', color: '17becf' });
  const exists = fakeApi({ [`POST ${api}/labels`]: [422, { errors: [{ code: 'already_exists' }] }] });
  await createClient({ repo: 'o/r', token: 'T', fetch: exists.fetch }).createLabel({ name: 'type:goal', color: '000000' });
});

test('listFiles lists the file paths in a repo folder', async () => {
  const { fetch } = fakeApi({ [`GET ${api}/contents/.github/ISSUE_TEMPLATE`]: [200, [{ path: '.github/ISSUE_TEMPLATE/goal.yaml', type: 'file' }]] });
  assert.deepEqual(await createClient({ repo: 'o/r', token: 'T', fetch }).listFiles('.github/ISSUE_TEMPLATE'), ['.github/ISSUE_TEMPLATE/goal.yaml']);
});
