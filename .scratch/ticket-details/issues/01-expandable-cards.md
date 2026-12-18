# 01: Expandable ticket cards with rendered details

**What to build:** Alef reads a ticket's details on the board without opening the file. Each card becomes a `<details>` block that expands in place. Its summary keeps the number, title and blocker badges. Opened, it shows the whole ticket file rendered as HTML with `pandoc -f gfm -t html`, and the file's path. This works the same way in the static snapshot and in the served board. Rendered output is cached by file path and modification time, so a reload re-renders only the tickets that changed. Raw text, a hand-written converter and a vendored JS library were rejected. Source: [grilling record 2026-12-18-ticket-details](../../../docs/grilling/2026-12-18-ticket-details.md), decisions 1, 2 and 6.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] Every card is a `<details>` block whose summary shows the number, title and blocker badges, as today.
- [ ] An opened card shows the ticket file rendered with `pandoc -f gfm -t html`, and the ticket's path.
- [ ] The snapshot and `--serve` both show the expandable cards, from one renderer.
- [ ] Rendering is cached by path and modification time: an unchanged ticket is not passed to pandoc again.
- [ ] Without pandoc on the PATH, the script stops with a clear error that names pandoc.
- [ ] `test-tickets-board.py` covers the rendered details and the cache.
