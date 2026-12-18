# 03: Live board with `--serve`

**What to build:** Alef keeps a live board open in a T3 Code preview tab. `tickets-board.py --serve` serves the snapshot page on `localhost`. It re-parses `.scratch/` on every request, and the page re-fetches itself every few seconds, so an edit to a ticket's `**Status:**` line shows up without a restart. It reuses the snapshot ticket's parser and renderer. A file watcher with server-sent events was rejected. The board shows the checkout it runs from, so Alef starts it from the main checkout, and worktree edits appear once they're merged and pulled. Source: [grilling record 2026-12-18-visualize-local-tickets](../../../docs/grilling/2026-12-18-visualize-local-tickets.md), decisions 6 and 8.

**Blocked by:** 02 (Static board snapshot of the local tickets)

**Status:** ready-for-agent

- [ ] `--serve` starts a standard-library HTTP server bound to `localhost` and prints its URL.
- [ ] Every request re-parses `.scratch/`. A changed `**Status:**` line appears on the next refresh.
- [ ] The served page re-fetches every few seconds with no user action.
- [ ] Serving and the snapshot share one parser and one renderer. Nothing is duplicated.
- [ ] The scripts README says to start the board from the main checkout, and that worktree edits appear after merge and pull.
