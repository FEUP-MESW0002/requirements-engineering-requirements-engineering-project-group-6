# 01: One-line item layout from a `PARTS` table

**What to build:** Every bare `<!-- items: … -->` marker renders each item in a single layout with no per-item heading: a lead paragraph with the bold ID linked to its issue, then its statement, in the style `**[REQ-SYS-003](url)** The system shall …`. The trailing `[#N](url)` goes away. A `PARTS` table in `scripts/report-items.py` replaces `FIELDS` and `REQUIREMENT`. For each key (`title`, `status`, `statement`, `criteria`, `rationale`, `source`, `narrative`, `conditions`, `steps`, `goal`), it holds a description and, per type, the source heading and report label. The renderer takes a set of parts and renders them in `PARTS` order: the italic title and the statement in the lead paragraph, `status` as `**Status:** <status>`, and every other part as a labelled block. Markers can't choose parts yet (ticket 02), so they all show `statement`. The traceability matrix links to an id on the ID link, `[REQ-SYS-003](url){#req-sys-003}`, which is the lowercased ID. Source: [grilling record 2026-12-19-selective-report-fields](../../../docs/grilling/2026-12-19-selective-report-fields.md), decisions 3, 4, 5, 6, 8 (default only) and 9.

**Blocked by:** None (can start immediately)

**Status:** done

- [x] `PARTS` replaces `FIELDS` and `REQUIREMENT`, and one key covers the equivalent fields across types: `criteria` is a goal's `Success Criteria / KPIs` and a requirement's `Acceptance Criteria`, `statement` is a requirement's `Statement`, a goal's `Goal Statement` and a scenario's title, and `conditions` is a scenario's pre- and post-conditions.
- [x] A bare marker renders each item as one paragraph: the bold ID linked to the issue, then the statement. Items have no heading and no trailing `[#N](url)`.
- [x] Tests render every part for each type, in `PARTS` order. A part an item's type lacks, or whose field is empty, is left out.
- [x] The ID link carries `{#<lowercased id>}`, and the matrix links to it. The PDF build resolves every matrix link.
- [x] The `build-report.sh` wiki link rewrite still points matrix links at the right wiki page.
- [x] Sanitizer check: a wiki page built by `build-report.sh`, sent through `gh api markdown -f mode=gfm`, still has each item's id (as `user-content-<id>`), on or next to the ID link. If pandoc's gfm writer drops the id, find a form that keeps it.
- [x] The existing markers in `3-StRS.md` and `4-SRS.md` stay bare.

## Comments

- 2026-12-19, implementing agent: a scenario has no `title` part in `PARTS`, since its `statement` is already its title; showing both would print the title twice. Verified with a real build: all 56 matrix links resolve to a `\label` in the LaTeX, every wiki matrix link names the page holding its id, and `gh api markdown -f mode=gfm` keeps all 56 ids as `user-content-<id>` on the ID link itself.
