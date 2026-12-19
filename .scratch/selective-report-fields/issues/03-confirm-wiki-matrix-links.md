# 03: Confirm matrix links on the published wiki

**What to build:** After ticket 01 is merged and the report is published to the wiki, confirm that the traceability matrix's links land on their items. GitHub prefixes raw-HTML ids with `user-content-`, and its JavaScript has to resolve `#req-sys-003` to the prefixed id. Ticket 01's sanitizer check can't prove that, because it needs the live page. Source: [grilling record 2026-12-19-selective-report-fields](../../../docs/grilling/2026-12-19-selective-report-fields.md), decision 4.

**Blocked by:** 01

**Status:** ready-for-agent

- [ ] Open the published `Report-5-Appendices` wiki page in the browser preview. Click at least one matrix link for each item type that has one: goal, scenario, REQ-STK, REQ-SYS and REQ-QLT.
- [ ] Each link opens the right `Report-*` page and scrolls to the item.
- [ ] If a link fails, fix the anchor in the report build and confirm again after the next publish. Record what failed and the fix under `## Comments`.
