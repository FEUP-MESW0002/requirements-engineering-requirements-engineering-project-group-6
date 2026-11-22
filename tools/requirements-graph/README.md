# Requirements graph

A graph of the goals, requirements and scenarios kept as GitHub Issues ([ADR-0001](../../docs/adr/0001-issues-are-the-requirements-store.md)). Item kinds, colours and link kinds come from [`requirements-model.json`](../../requirements-model.json), read at startup from `main` (or `?branch=`) through the GitHub API. The page holds no data. **Edit** on a selected item opens a form generated from its issue template; saving rewrites only the changed sections and is refused if someone else changed the issue first.

## Open it

- **Online:** the repo's GitHub Pages URL, deployed by `.github/workflows/requirements-graph-pages.yml` on every push to `main` that touches this folder. Pages must be set to **Source: GitHub Actions** in the repo settings (once).
- **Locally:** browsers don't load JavaScript modules from `file://`, so serve this folder:

  ```sh
  python3 -m http.server -d tools/requirements-graph 8000
  ```

  and open <http://localhost:8000>. It reads the model from `main` on GitHub, not your local copy. To test a branch before merging, push it and open <http://localhost:8000/?branch=your-branch>: files are read from that branch and **Edit the model** commits to it, but issue edits still change the real issues.

## Make a token

GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token:

- **Resource owner:** `FEUP-MESW0002`
- **Repository access:** only this repository
- **Permissions:** Issues: Read and write; Contents: Read and write (read is enough to view; Issues write is needed to edit an item; **Edit the model** commits to `main` with Contents write and creates `type:` labels with Issues write)

Paste it into the page. It is kept in the browser's `localStorage`; **Sign out** removes it.

## Tests

```sh
node --test tools/requirements-graph/
```
