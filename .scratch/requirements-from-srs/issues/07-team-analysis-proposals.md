# 07: Requirements: team-analysis proposals for portability, service availability and WCAG 2.1 AA

Was: #269

**What to build:** Propose three requirements without elicitation evidence (grilling decision 3) for empty §9.6 sections. Each Source says "Team analysis, no elicitation evidence" and each gives a Rationale (§6.4.3.3, p. 38); review approves or rejects them.

- **Portability (§9.6.18e):** works in current mobile browsers. Weak link to note in the Rationale: F-I12-05, students arrange help from their phones.
- **Service availability (§9.6.18b):** a team-chosen target, such as up during the academic term.
- **Usability (§9.6.13):** accessibility to WCAG 2.1 AA, without claiming that Decreto-Lei n.º 83/2018 applies. Note "Related: #190 (rejected)".

Trace each to the stakeholder need or requirement it serves; create no goal just to give it a parent.

Decisions: [grilling record 2026-12-16](../../../docs/grilling/2026-12-16-requirements-from-srs.md), [ADR 0002](../../../docs/adr/0002-29148-over-team-conventions.md).

**Blocked by:** None (can start immediately)

**Status:** done

- [x] Three requirements, one per section above, each with the team-analysis Source and a non-empty Rationale.
- [x] Each is verifiable: named browsers and versions, a measurable availability target, the WCAG level.
- [x] Each new requirement states its Source and Rationale (§6.4.3.3, p. 38), is verifiable, and traces to its parent (§6.4.3.5, pp. 40–41).
- [x] The built report shows each new requirement in its 29148 section, and the traceability matrix shows its parent. How to file and place it: see `docs/agents/issue-tracker.md`.

## Comments

2026-12-19: Written as drafts, not issues (ADR 0008): `.scratch/drafts/D-71daa0-service-availability.md` (from #9 REQ-STK-001 and #31 REQ-STK-003), `D-28da7c-mobile-browsers.md` and `D-34b908-wcag-2-1-aa.md` (both straight from #54 G-001). Their values are D9 and D10 in `docs/meetings/2026-12-16-team-decisions-on-values.md`. `scripts/report-items.py` now places a system or quality requirement that derives from a goal in that goal's matrix row. The report and matrix criterion is met once the group agrees and the drafts are promoted to issues and put on the board, hence `ready-for-human`.

2026-12-19 (later): Placed by 29148 clause text, not the template's type. Availability gained the §9.6.18b checkpoint, recovery and restart factors. Browsers moved to §9.6.4.4 Software interfaces, and WCAG 2.1 AA to §9.6.4.2 User interfaces. The board's Spec Section has no §9.6.4 option, so both drafts leave `spec_section` empty until a grilling session settles the schema.

2026-12-19 (later still): §9.6.4 Product perspective describes; §9.6.10–§9.6.18 hold the binding requirements (§9.6.10, §9.6.11). So the browsers are back in §9.6.18e and WCAG 2.1 AA in §9.6.13, each pointing to its §9.6.4.4 or §9.6.4.2 description, which goes into the report on promotion. Availability is split into four singular drafts (§5.2.5): the level D-71daa0, and the checkpoint D-399489, recovery D-a45e8a and restart D-8b13ff factors. Each acceptance criterion names its verification method (§6.5.2.2).

2026-12-19: The §9.6.4.2 and §9.6.4.4 descriptions are written now as proposed report prose in `.scratch/requirements-from-srs/srs-product-perspective.md` (moved out of `.scratch/drafts/`, where the planned validator checks every file as a requirement draft), a companion to D-34b908 and D-28da7c, and go into `report/4-SRS.md` when those drafts are promoted.

2026-12-21: Daniel approved the promotion. The drafts are now #331 REQ-QLT-031 (level), #332 REQ-QLT-032 (checkpoint), #333 REQ-QLT-033 (recovery), #334 REQ-QLT-034 (restart), #335 REQ-QLT-035 (mobile browsers) and #336 REQ-QLT-036 (WCAG 2.1 AA), all `status:proposed`. The §9.6.4 prose moved to `report/4-SRS.md`, and its file here is deleted. The built report shows all six in their sections and in the matrix; the three factors are in the matrix row without a goal, like #320 REQ-SYS-030, because their parent is a software requirement. Decisions: [grilling record 2026-12-21](../../../docs/grilling/2026-12-21-promote-approved-drafts.md).
