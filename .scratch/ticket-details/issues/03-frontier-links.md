# 03: Frontier entries link to their card

**What to build:** Alef goes from the frontier straight to a ticket's details. Each frontier entry is a link to its card. Following it scrolls to the card and opens it. Source: [grilling record 2026-12-18-ticket-details](../../../docs/grilling/2026-12-18-ticket-details.md), decision 4.

**Blocked by:** 01 (Expandable ticket cards with rendered details)

**Status:** ready-for-agent

- [ ] Each card has a stable anchor built from its feature and number.
- [ ] Each frontier entry links to that anchor.
- [ ] Following the link scrolls to the card and opens it, in the snapshot and in the served board.
- [ ] `test-tickets-board.py` checks that every frontier link points at an existing card.
