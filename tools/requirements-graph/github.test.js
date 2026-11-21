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
