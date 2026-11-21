// Minimal GitHub REST client for one repo, authenticated with the user's PAT.

export function createClient({ repo, token, fetch = globalThis.fetch.bind(globalThis) }) {
  const base = `https://api.github.com/repos/${repo}`;

  async function get(path, accept = 'application/vnd.github+json') {
    const res = await fetch(base + path, {
      cache: 'no-store', // GitHub sends max-age=60; a stale model would make the next edit revert the last one
      headers: { Accept: accept, Authorization: `Bearer ${token}`, 'X-GitHub-Api-Version': '2022-11-28' },
    });
    if (!res.ok) throw new Error(`GitHub ${res.status} ${res.statusText} for ${path}`);
    return res;
  }

  async function send(method, path, body) {
    return fetch(base + path, {
      method,
      body: JSON.stringify(body),
      headers: { Accept: 'application/vnd.github+json', Authorization: `Bearer ${token}`, 'X-GitHub-Api-Version': '2022-11-28' },
    });
  }

  async function sendOk(method, path, body) {
    const res = await send(method, path, body);
    if (!res.ok) throw new Error(`GitHub ${res.status} ${res.statusText} for ${method} ${path}`);
    return res.json();
  }

  return {
    // Open issues only (closed items are out of the graph); the issues endpoint also returns PRs.
    async listIssues() {
      const issues = [];
      for (let page = 1; ; page++) {
        const batch = await (await get(`/issues?state=open&per_page=100&page=${page}`)).json();
        issues.push(...batch.filter((i) => !i.pull_request));
        if (batch.length < 100) return issues;
      }
    },
    async readFile(path) {
      return (await get(`/contents/${path}`, 'application/vnd.github.raw+json')).text();
    },
    async listFiles(dir) {
      return (await (await get(`/contents/${dir}`)).json()).filter((e) => e.type === 'file').map((e) => e.path);
    },
    // One commit on main with every file in { path: text }; fails (no force) if main moved meanwhile.
    async commitFiles(message, files) {
      const parent = (await (await get('/git/ref/heads/main')).json()).object.sha;
      const baseTree = (await (await get(`/git/commits/${parent}`)).json()).tree.sha;
      const tree = Object.entries(files).map(([path, content]) => ({ path, mode: '100644', type: 'blob', content }));
      const { sha: treeSha } = await sendOk('POST', '/git/trees', { base_tree: baseTree, tree });
      const { sha } = await sendOk('POST', '/git/commits', { message, tree: treeSha, parents: [parent] });
      await sendOk('PATCH', '/git/refs/heads/main', { sha, force: false });
      return sha;
    },
    async createLabel({ name, color }) {
      const res = await send('POST', '/labels', { name, color });
      if (!res.ok && res.status !== 422) throw new Error(`GitHub ${res.status} ${res.statusText} for label ${name}`); // 422: already exists
    },
  };
}
