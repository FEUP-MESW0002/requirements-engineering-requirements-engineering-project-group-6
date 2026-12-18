# 02: Implement command with a Copy button

**What to build:** Alef starts work on a ticket from the board. An open ticket's card shows its implement command, `/implement <feature-slug>/<NN>`, as code with a Copy button that copies it to the clipboard. A ticket is open unless its status is `done`, `resolved` or `wontfix`. The command format comes from `docs/agents/issue-tracker.md`, which says a skill is passed a ticket as `<feature-slug>/<NN>`. Source: [grilling record 2026-12-18-ticket-details](../../../docs/grilling/2026-12-18-ticket-details.md), decisions 1 and 7.

**Blocked by:** 01 (Expandable ticket cards with rendered details)

**Status:** ready-for-agent

- [ ] An opened card of an open ticket shows `/implement <feature-slug>/<NN>` as code.
- [ ] Its Copy button puts that command on the clipboard, in the snapshot and in the served board.
- [ ] A card whose status is `done`, `resolved` or `wontfix` shows no command and no button.
- [ ] `test-tickets-board.py` checks that open tickets get the command and closed tickets don't.
