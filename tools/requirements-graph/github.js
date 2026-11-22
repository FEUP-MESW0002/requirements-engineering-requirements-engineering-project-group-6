// Minimal GitHub REST client for one repo, authenticated with the user's PAT.

const API = 'https://api.github.com';

// branch: where files are read from and model edits are committed to.
export function createClient({ repo, token, branch = 'main', fetch = globalThis.fetch.bind(globalThis) }) {
  const base = `${API}/repos/${repo}`;
  const ref = `ref=${encodeURIComponent(branch)}`;

  // path: relative to the repo (`/issues`) or the API root (`https://...`).
  async function request(path, { method = 'GET', accept = 'application/vnd.github+json', body } = {}) {
    const res = await fetch(path.startsWith('http') ? path : base + path, {
      method,
      // GitHub sends max-age=60; a stale cached issue would defeat the conflict check.
      cache: 'no-store',
      headers: { Accept: accept, Authorization: `Bearer ${token}`, 'X-GitHub-Api-Version': '2022-11-28' },
      ...(body && { body: JSON.stringify(body) }),
    });
    if (!res.ok) throw Object.assign(new Error(`GitHub ${res.status} ${res.statusText} for ${method} ${path}`), { status: res.status });
    return res;
  }
  const json = async (path, init) => (await request(path, init)).json();

  return {
    // Open issues by default (closed items are out of the graph); 'all' for IDs. The issues endpoint also returns PRs.
    async listIssues(state = 'open') {
      const issues = [];
      for (let page = 1; ; page++) {
        const batch = await json(`/issues?state=${state}&per_page=100&page=${page}`);
        issues.push(...batch.filter((i) => !i.pull_request));
        if (batch.length < 100) return issues;
      }
    },
    async readFile(path) {
      return (await request(`/contents/${path}?${ref}`, { accept: 'application/vnd.github.raw+json' })).text();
    },
    // Re-reads the issue first; if it changed since `expectedUpdatedAt`, throws { conflict: true, latest }.
    async updateIssue(number, expectedUpdatedAt, patch) {
      const latest = await json(`/issues/${number}`);
      if (latest.updated_at !== expectedUpdatedAt) {
        throw Object.assign(new Error(`#${number} was changed on GitHub since you opened it`), { conflict: true, latest });
      }
      return json(`/issues/${number}`, { method: 'PATCH', body: patch });
    },
    createIssue: ({ title, body, labels }) => json('/issues', { method: 'POST', body: { title, body, labels } }),
    // shortcut: first 100 labels only, page if the repo ever has more.
    listLabels: () => json('/labels?per_page=100'),
    login: async () => (await json(`${API}/user`)).login,
    // The open milestone due first (the version changes belong to), or undefined.
    currentMilestone: async () => (await json('/milestones?state=open&sort=due_on&direction=asc'))[0]?.title,
    async listFiles(dir) {
      return (await json(`/contents/${dir}?${ref}`)).filter((e) => e.type === 'file').map((e) => e.path);
    },
    // One commit on the branch with every file in { path: text }; fails (no force) if the branch moved meanwhile.
    async commitFiles(message, files) {
      const parent = (await json(`/git/ref/heads/${branch}`)).object.sha;
      const baseTree = (await json(`/git/commits/${parent}`)).tree.sha;
      // content null deletes the file.
      const tree = Object.entries(files).map(([path, content]) => ({ path, mode: '100644', type: 'blob', ...(content === null ? { sha: null } : { content }) }));
      const { sha: treeSha } = await json('/git/trees', { method: 'POST', body: { base_tree: baseTree, tree } });
      const { sha } = await json('/git/commits', { method: 'POST', body: { message, tree: treeSha, parents: [parent] } });
      await json(`/git/refs/heads/${branch}`, { method: 'PATCH', body: { sha, force: false } });
      return sha;
    },
    // Renames in place, so every issue keeps the label. 404: already renamed by an earlier run.
    async renameLabel(from, to) {
      try {
        await request(`/labels/${encodeURIComponent(from)}`, { method: 'PATCH', body: { new_name: to } });
      } catch (err) {
        if (err.status !== 404) throw err;
      }
    },
    async createLabel({ name, color }) {
      try {
        await request('/labels', { method: 'POST', body: { name, color } });
      } catch (err) {
        if (err.status !== 422) throw Object.assign(err, { message: `${err.message} (label ${name})` }); // 422: already exists
      }
    },
  };
}
