# 06: Check skills read drafts; `quality-check` runs the validator first

**What to build:** The check skills treat drafts as artefacts alongside the issues. Alef can check one draft by ID or path, and whole-set checks cover drafts and issues together. `quality-check` starts with the structural validator, and Pohl's quality rules stay in `check-artefact` (grilling record 2026-12-18, decisions 12 and 19).

**Blocked by:** 02, 03

**Status:** ready-for-agent

- [ ] `check-artefact`, `quality-check`, `check-consistency` and `check-traceability` accept a draft ID or draft path wherever they accept an issue number.
- [ ] Whole-set checks include every draft. Their findings say whether an item is a draft or an issue.
- [ ] Traceability resolves `Derives from` links between drafts and issues in both directions.
- [ ] `quality-check` runs the validator as its first step and reports its findings separately from the Pohl findings.
- [ ] No check skill writes to GitHub because of a draft.
