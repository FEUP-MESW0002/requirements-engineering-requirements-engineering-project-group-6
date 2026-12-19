# 02: `show:` in the marker, and `--parts`

**What to build:** Alef picks which parts each section shows by editing its marker: `<!-- items: SRS: Functions | show: criteria, rationale -->`. CI and `build-report.sh` stay argument-free. `show:` replaces the default `statement`, and `show: all` gives every part. Parts follow `PARTS` order, not the order of the list. A key that doesn't fit an item's type is skipped for that item. `python3 scripts/report-items.py --parts` prints the key table from `PARTS`: each key, its description, and its source heading per type. An unknown key or an empty `show:` fails the build, and the unknown-key error prints the same table. Source: [grilling record 2026-12-19-selective-report-fields](../../../docs/grilling/2026-12-19-selective-report-fields.md), decisions 1, 2, 7 and 8.

**Blocked by:** 01

**Status:** ready-for-agent

- [ ] A marker with `| show: <keys>` renders exactly those parts, in `PARTS` order. Its option still has to match the Spec Section options, as today.
- [ ] `show: all` renders every part each item's type has.
- [ ] A key that doesn't fit an item's type is skipped for that item, with no error.
- [ ] An empty `show:` fails the build and names the marker.
- [ ] An unknown key fails the build, names the key and prints the key table.
- [ ] `--parts` prints the key table from `PARTS`, with no other arguments needed.
- [ ] `report/README.md` and the outline comments in `3-StRS.md` and `4-SRS.md` describe `show:` and point to `--parts` instead of listing the keys.
