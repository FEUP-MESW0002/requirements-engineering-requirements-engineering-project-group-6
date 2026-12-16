# Grilling record: SRS Category field on the requirements board

2026-12-13.

**Problem:** One of the project deliverables is an SRS document based on ISO/IEC/IEEE 29148:2018, but Project 24 "Group 6: requirements" had no field mapping each issue to its corresponding SRS category.

## Decisions

1. **Authoritative standard is ISO/IEC/IEEE 29148:2018.** Removed the outdated 2011 and IEEE 830 excerpts (`docs/00.01-assets/iso-iec-ieee-29148-2011 excerpts.pdf` and `docs/00.01-assets/IEEE830 excerpts.pdf`) in favour of the full ISO/IEC/IEEE 29148:2018 standard (§8.5.2 Figure 8 and §9.6).
2. **Single-select `SRS Category` field.** Projects v2 has no multi-select custom field, and issue labels cannot group board views by prefix. Single select prevents typos, enables grouping by SRS section, and enforces 29148's singularity rule (one primary SRS home per requirement).
3. **Numberless option names, color-coded with 29148:2018 clause descriptions.** Option names omit section numbers so outline renumbering never stales the board. Options are color-coded by family (gray for non-Section-3, blue/green/yellow for core Section 3, orange for constraints/compliance, purple for software system attributes) and each carries its 29148:2018 clause and criterion in its description.
4. **Prefixed non-Section-3 options so every non-Task item has a home.** Rather than leaving `Goal`, `Scenario`, and `REQ-STK` blank (where they would mix with uncategorized requirements), defaults map `Goal` → `Overview: Scope` (§9.6.3), `Scenario` → `Overview: Product functions` (§9.6.5), and `REQ-STK` → `StRS / Traceability` (§9.4 / RTM), with `Overview: Limitations` (§9.6.7) and `Appendix: Assumptions & dependencies` (§9.6.8) available as escape hatches. Defaults may be overridden when an item genuinely fits another section. Prefixing `Overview:` avoids colliding `Overview: Product functions` with Section 3 `Functions`. `Task` items stay blank.
5. **All 8 normative §9.6.11–§9.6.18 Section 3 categories, in 29148:2018 Figure 8 order.** Includes `Functions` (§9.6.12), `Performance` (§9.6.14), `Usability` (§9.6.13), `Interface requirements` (§9.6.11), `Logical database` (§9.6.15), `Design constraints` (§9.6.16), `Standards compliance` (§9.6.17 — normative in §9.6 though omitted from Figure 8), and Software system attributes (§9.6.18).
6. **Fine-grained software system attributes with `Attribute:` prefix.** Expanded §9.6.18 directly in `SRS Category` into `Attribute: Reliability`, `Attribute: Availability`, `Attribute: Security` (including data privacy), `Attribute: Maintainability`, `Attribute: Portability`, and `Attribute: Other` (catch-all for e.g. adaptability, multilinguality), avoiding a second mostly-blank column.
7. **Set on board addition, required before In validation.** Documented as a team convention in `docs/agents/issue-tracker.md` with no automation, matching `Validator`.
8. **Align `srs-generator` template and validator to 29148:2018.** Updated `.claude/skills/srs-generator/references/srs-template.md` and `.claude/skills/srs-generator/scripts/validate_srs.py` so the board field, SRS template, and validator all follow 29148:2018 Figure 8 + §9.6 (including 2018 section hierarchy/order, `Interface requirements`, `Availability` in Software System Attributes, and top-level `4. Verification` / `5. Appendices`).
9. **Agent-drafted backfill reviewed before applying.** A lighter `flash` subagent classifies the 58 active non-Task items on Project 24 into a proposed table for team review before any board items are edited.
10. **No glossary entry, no ADR.** SRS categories are 29148 documentation structure rather than product-domain terms, so they live in `docs/agents/issue-tracker.md` (with an explicit note distinguishing 29148 `Design constraints` from `GLOSSARY.md`'s stakeholder `Constraint requirement`). A board field is easy to change, so no ADR is needed.

## Follow-up

- Created `SRS Category` (`PVTSSF_lADOBYoX3s4BrcVIzhtsc9Q`) on Project 24 with the 18 options above.
- Backfill the 58 active non-Task items on Project 24 once the proposed mapping table is approved.
