# Grilling record: visualizing the local work tickets

2026-12-18. Follows [ADR 0008](../adr/0008-personal-tickets-and-drafts-live-in-files.md) and the [personal tickets and drafts record](2026-12-18-personal-tickets-and-drafts.md).

**Problem:** Alef's work tickets now live as Markdown files in `.scratch/`. Alef wants to see them at a glance in T3 Code.

## Facts found

- A ticket is `.scratch/<feature-slug>/issues/NN-slug.md` with `**Status:**` and `**Blocked by:**` lines. These come from the `/to-tickets` template. On 2026-12-18 there are 7 tickets, all `ready-for-agent`, and `.scratch/drafts/` doesn't exist yet.
- T3 Code's issue panel (`list_issues`, `link_issue`) reads only GitHub, so it can't see `.scratch/`.
- T3 Code can render HTML inline in a thread, link files, open a preview browser and publish claude.ai Artifacts.
- `docs/agents/issue-tracker.md` says a ticket is unblocked "when every ticket it lists is closed", but it doesn't say how a local ticket is closed.

## Decisions

1. **A finished local ticket gets `Status: done`.** This is a sixth status, used only by local tickets. It is set in the commit that finishes the ticket, and the `Blocked by` rule counts a `done` ticket as closed.
2. **The view shows work tickets and specs only.** Requirement drafts are added once ticket 02 of `personal-tickets-and-drafts` fixes their format.
3. **The view is a board plus the frontier.**
   - The board groups tickets by feature, with one column per status.
   - The frontier lists the open, unblocked tickets and highlights the next one in each feature.
   - Blockers appear as badges on each card. There is no full dependency graph.
4. **The view is read-only.** The files are the only source, and status changes by editing them.
5. **T3 Code feedback was sent**, asking that its issue panel read local Markdown tickets.
6. **One script, two modes.**
   - `scripts/tickets-board.py --serve` serves a live board on `localhost`. It re-parses `.scratch/` on every request, and the page re-fetches every few seconds. Alef opens it in a T3 Code preview tab.
   - Without `--serve`, the script writes a static, self-contained HTML snapshot that an agent can show in a thread with `html_render`.
   - It uses only the standard library, and one test covers the parser. A file watcher with server-sent events was rejected, because it adds code for a gain of a second or two.
7. **Status stays in the `**Status:**` line, not in YAML front matter.** The `/to-tickets` template writes the bold lines, and the skills own the ticket format (personal-tickets record, decision 8). Front matter would fork that format for a small gain in parsing.
8. **The board shows the checkout it runs from.** Alef starts it from the main checkout. Ticket edits made in a worktree show up once they're merged and pulled.
