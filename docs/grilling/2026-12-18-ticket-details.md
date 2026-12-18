# Grilling record: ticket details on the local tickets board

2026-12-18. Follows the [visualizing local tickets record](2026-12-18-visualize-local-tickets.md).

**Problem:** The board in `scripts/tickets-board.py` shows each ticket's number, title and blockers only. Alef wants to read a ticket's details on the board.

## Facts found

- In `--serve` mode the page reloads itself every 5 seconds with a `<meta http-equiv="refresh">` tag. A reload closes anything opened on the page and resets the scroll position.
- The script uses only the Python standard library. The `markdown`, `mistune` and `markdown-it` packages are not installed.
- pandoc is already a repo dependency: `scripts/build-report.sh` and `.github/workflows/report.yml` use it. `pandoc -f gfm -t html` takes about 40 ms per ticket. No CI workflow runs `test-tickets-board.py`.
- `docs/agents/issue-tracker.md` says a skill is passed a ticket as `<feature-slug>/<NN>`. So a ticket's implement command is `/implement <feature-slug>/<NN>`.
- No `spec.md` exists under `.scratch/` yet.

## Decisions

1. **The details are the whole ticket file**, together with its path and its `/implement <feature-slug>/<NN>` command.
2. **Each card is a `<details>` block that expands in place.** This works the same way in the served board and in the static snapshot.
3. **Specs stay off the board until a `spec.md` exists.** This narrows decision 2 of the visualizing record for now.
4. **Frontier entries link to their card.** Following the link scrolls to the card and opens it.
5. **The served board keeps its state across reloads.** A short inline script replaces the meta refresh. Every 5 seconds it saves the open cards and the scroll position to `sessionStorage`, then reloads the page, which restores them. A brief flash on reload is accepted. Fetching the page and swapping in only the changed parts was rejected, because it needs more code to remove the flash.
6. **Ticket Markdown is rendered with `pandoc -f gfm -t html`.** The output is cached by file path and modification time, so a reload re-renders only the tickets that changed. A missing pandoc gives a clear error. Raw text was rejected because it is hard to read. A hand-written converter was rejected because it is code to maintain. A vendored JS library was rejected because it adds about 40 KB to every page.
7. **An open ticket shows its implement command as code with a Copy button.** A ticket is open unless its status is `done`, `resolved` or `wontfix`.
