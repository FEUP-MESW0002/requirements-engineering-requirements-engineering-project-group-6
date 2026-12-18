# 02: Static board snapshot of the local tickets

**What to build:** Alef or an agent can see every local work ticket at a glance. A standard-library Python script, `tickets-board.py` in the repo's scripts folder, runs without flags. It reads every `.scratch/<feature-slug>/issues/NN-slug.md` file and writes one self-contained HTML file. An agent can show that file in a thread with `html_render`.

The page has two parts:

- **The board** groups tickets by feature, with one column per status. Blockers appear as badges on each card. There is no dependency graph.
- **The frontier** lists the open, unblocked tickets and highlights the next one in each feature. "Next" means the lowest number.

The view is read-only. The files are the only source, and status comes from the `**Status:**` line, not from front matter. Requirement drafts in `.scratch/drafts/` are out of scope. Source: [grilling record 2026-12-18-visualize-local-tickets](../../../docs/grilling/2026-12-18-visualize-local-tickets.md), decisions 2, 3, 4, 6 and 7.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] Running the script with no flags writes one HTML file with inline CSS and no external requests. It prints the file's path.
- [ ] The parser reads the title, `**Status:**` and `**Blocked by:**` lines that the `/to-tickets` template writes. It treats `None (can start immediately)` as no blockers.
- [ ] The board groups tickets by feature folder, with one column per status found. Each card shows its blockers as badges.
- [ ] The frontier lists tickets that are not `done` or `wontfix` and whose blockers are all `done`. The lowest-numbered ticket in each feature is highlighted.
- [ ] The script skips `.scratch/drafts/` and any folder without an `issues/` subfolder.
- [ ] The script uses only the Python standard library.
- [ ] One test, following the repo's existing `test-*.py` scripts, covers the parser and the frontier rule on fixture tickets.
- [ ] The scripts README has an entry for the script.
