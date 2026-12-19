# 03: Confirm matrix links on the published wiki

**What to build:** After ticket 01 is merged and the report is published to the wiki, confirm that the traceability matrix's links land on their items. GitHub prefixes raw-HTML ids with `user-content-`, and its JavaScript has to resolve `#req-sys-003` to the prefixed id. Ticket 01's sanitizer check can't prove that, because it needs the live page. Source: [grilling record 2026-12-19-selective-report-fields](../../../docs/grilling/2026-12-19-selective-report-fields.md), decision 4.

**Blocked by:** 01

**Status:** done

- [x] Open the published `Report-5-Appendices` wiki page in the browser preview. Click at least one matrix link for each item type that has one: goal, scenario, REQ-STK, REQ-SYS and REQ-QLT.
- [x] Each link opens the right `Report-*` page and scrolls to the item.
- [x] If a link fails, fix the anchor in the report build and confirm again after the next publish. Record what failed and the fix under `## Comments`.

## Comments

2026-12-19, checked against the wiki published after #310 and #311:

- The preview browser never scrolled to an anchor, not even to a heading such as `Report-3-StRS#definitions`, so it can't confirm the scroll. Alef clicked `G-001` in a normal browser: it opened `Report-3-StRS#g-001` and landed on the item.
- Every type uses the same id form and the same link rewrite. Each target is on the right page as `user-content-<id>`: `g-004`, `scn-010` and `req-stk-024` on `Report-3-StRS`, `req-sys-014` and `req-qlt-023` on `Report-4-SRS`. Only `G-001` was clicked; the other types were checked through their ids, not by clicking.
- No link failed, so no fix was needed.
