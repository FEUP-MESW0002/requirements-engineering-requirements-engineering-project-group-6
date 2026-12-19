# 05: `quality-check`, `check-consistency` and `add-requirements` default to 29148

**What to build:** The other skills that touch requirements follow the same frame. Quality and consistency checks on requirements use the 29148 rules by default, and `add-requirements` derives requirements through the 29148 `write-requirement`. Each reads the divergence register ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 10, 12 and 15; "Proposed changes for the closing round").

**Blocked by:** 03, 04

**Status:** ready-for-agent

- [ ] `quality-check` runs the 29148 requirement rules by default, and Pohl's only on request. Goals and scenarios keep Pohl.
- [ ] `check-consistency` compares requirements in 29148 terms (clause, derived fields, the §5.2.6 set characteristics) and doesn't report a known divergence as new.
- [ ] `add-requirements` writes its requirements through `write-requirement` in 29148 terms, and may derive a requirement straight from a goal with its own Source (decision 6).
- [ ] Each skill names every new divergence with its clause and page.
