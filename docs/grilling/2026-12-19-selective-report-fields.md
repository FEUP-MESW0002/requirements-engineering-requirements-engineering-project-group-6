# Grilling record: choosing which parts of an item the report shows

2026-12-19.

**Problem:** `scripts/report-items.py` renders every item at an `<!-- items: … -->` marker in full: a heading `ID — title`, a status line with the issue link, then every issue-form field. Alef wants to choose the parts shown, down to a single line per item in the style of a DEMO SRS: `**[DEMO-SRS-72]** The application shall …`.

## Facts found

- Item headings are `.unnumbered .unlisted`, so they never reach the table of contents.
- The traceability matrix in `5-Appendices.md` links to each item's heading anchor, made by `anchor()`.
- The wiki pages are made with `pandoc -t gfm`. `build-report.sh` rewrites every `{#id}` link target to point at its wiki page.
- The fields shown per type are hard-coded in `FIELDS` (goals and scenarios) and `REQUIREMENT` (everything else).

## Decisions

1. **The choice lives in each marker:** `<!-- items: SRS: Functions | show: criteria, rationale -->`. CI and `build-report.sh` stay argument-free.
2. **Each part toggles on its own.** The parts are `title`, `status`, `statement`, `criteria`, `rationale`, `source`, `narrative`, `conditions`, `steps` and `goal`. Presets (`full` and `title`) were rejected.
3. **Every item type uses one layout, with no per-item heading.** The lead paragraph is the bold ID linked to the issue, then the title in italics if shown, then the statement if shown. Every other shown part follows as a labelled block. `status` is the line `**Status:** <status>`. The trailing `[#N](url)` goes away. Keeping headings when more than the statement is shown was rejected, because two layouts mean twice the code and tests.
4. **The matrix anchor is an id on the ID link,** `[REQ-SYS-003](url){#req-sys-003}`, which is the lowercased ID. It still has to be confirmed on the wiki after the next publish: GitHub prefixes raw-HTML ids with `user-content-`.
5. **The keys are short words, and one key covers equivalent fields across types.** `criteria` is a goal's `Success Criteria / KPIs` and a requirement's `Acceptance Criteria`. `statement` is a requirement's `Statement`, a goal's `Goal Statement` and a scenario's title. `conditions` is a scenario's pre- and post-conditions. Using the issue-form headings verbatim was rejected because they are long and awkward to type.
6. **The key mapping lives once, as data:** a `PARTS` table in `scripts/report-items.py`. Each key holds its source heading and report label per type, plus a description. `PARTS` replaces `FIELDS` and `REQUIREMENT`. A copy in `report/README.md` was rejected because it would drift, and so were code comments.
7. **`python3 scripts/report-items.py --parts` prints the key table from `PARTS`.** `report/README.md` and the outline comments in `3-StRS.md` and `4-SRS.md` point to this command. An unknown key fails the build, and the error prints the same table.
8. **A bare marker means `show: statement`,** and `show:` replaces that default. `show: all` gives every part. An empty `show:` fails the build. A key that doesn't fit an item's type is skipped for that item. Parts follow `PARTS` order, not the order of the list.
9. **The existing markers stay bare,** so the whole report gets the one-line look without editing them.

## Not decided

- A report-wide default in `report/pandoc.yaml`, with per-marker overrides, was deferred until sections start to differ.
