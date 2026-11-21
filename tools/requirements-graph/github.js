// Minimal GitHub REST client for one repo, authenticated with the user's PAT.

export function createClient({ repo, token, fetch = globalThis.fetch.bind(globalThis) }) {
  const base = `https://api.github.com/repos/${repo}`;

  async function get(path, accept = 'application/vnd.github+json') {
    const res = await fetch(base + path, {
      headers: { Accept: accept, Authorization: `Bearer ${token}`, 'X-GitHub-Api-Version': '2022-11-28' },
    });
    if (!res.ok) throw new Error(`GitHub ${res.status} ${res.statusText} for ${path}`);
    return res;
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
  };
}
