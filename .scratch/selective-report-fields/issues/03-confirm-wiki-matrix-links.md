# 03: Confirm matrix links on the published wiki

**What to build:** After ticket 01 is merged and the report is published to the wiki, confirm that the traceability matrix's links land on their items. GitHub prefixes raw-HTML ids with `user-content-`, and its JavaScript has to resolve `#req-sys-003` to the prefixed id. Ticket 01's sanitizer check can't prove that, because it needs the live page. Source: [grilling record 2026-12-19-selective-report-fields](../../../docs/grilling/2026-12-19-selective-report-fields.md), decision 4.

**Blocked by:** 01

**Status:** done

- [x] Open the published `Report-5-Appendices` wiki page in the browser preview. Click at least one matrix link for each item type that has one: goal, scenario, REQ-STK, REQ-SYS and REQ-QLT.
- [x] Each link opens the right `Report-*` page and scrolls to the item.
- [x] If a link fails, fix the anchor in the report build and confirm again after the next publish. Record what failed and the fix under `## Comments`.

## Comments

2026-12-19, checked against the wiki published after #310 and #311:

- The preview browser never scrolled to an anchor, not even to a heading such as `Report-3-StRS#definitions`, so it can't confirm the scroll. Alef clicked one link of each type in a normal browser: `G-001`, then a scenario, a REQ-STK, a REQ-SYS and a REQ-QLT link. Each opened the right `Report-*` page and landed on the item.
- Every type uses the same id form and the same link rewrite. Each target is on the right page as `user-content-<id>`: `g-004`, `scn-010` and `req-stk-024` on `Report-3-StRS`, `req-sys-014` and `req-qlt-023` on `Report-4-SRS`.
- No link failed, so no fix was needed.
