# 01: Define `Status: done` for local tickets

**What to build:** A finished local ticket has a status that the docs define. The issue-tracker and triage-label docs add a sixth status, `done`, used only by local tickets in `.scratch/`. It is set in the commit that finishes the ticket, and the `Blocked by` rule counts a `done` ticket as closed. Today the docs say a ticket is unblocked "when every ticket it lists is closed" but never say how a local ticket is closed. Source: [grilling record 2026-12-18-visualize-local-tickets](../../../docs/grilling/2026-12-18-visualize-local-tickets.md), decision 1; [ADR 0008](../../../docs/adr/0008-personal-tickets-and-drafts-live-in-files.md).

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] The triage-label doc lists `done` as a sixth status and says only local tickets use it.
- [ ] The issue-tracker doc's **Work tickets** section says a ticket is finished by setting `Status: done` in the commit that finishes it.
- [ ] The `Blocked by` rule there says a ticket counts as closed when its status is `done`.
- [ ] GitHub issues are unaffected: no `done` label is created.
