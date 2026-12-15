# Grilling record: StRS alongside SRS and the Spec Section board field

2026-12-15.

**Problem:** Project 24 "Group 6: requirements" has an `SRS Category` single-select field ([2026-12-13 record](2026-12-13-srs-category-field.md)) named after one specification (SRS), yet holds a `StRS / Traceability` bucket for all 18 active `REQ-STK` items while placing Goals in `Overview: Scope` and Scenarios in `Overview: Product functions`. Because stakeholder-level artifacts do not belong in full inside an SRS, we needed a clear, cohesive mental model for whether to produce an StRS alongside the SRS without duplicating content, and how to classify all board items under ISO/IEC/IEEE 29148:2018.

Terms follow [GLOSSARY.md](../../GLOSSARY.md). Decisions 5–9 below supersede decisions 2, 4, 6 (naming), and 9 of [2026-12-13-srs-category-field.md](2026-12-13-srs-category-field.md); its remaining decisions (authoritative 29148:2018 standard, numberless option names with clause descriptions, all 8 normative §9.6.11–§9.6.18 SRS Section 3 categories in Figure 8 order, team convention with no automation, and `srs-generator` alignment) stand.

## Decisions

### Specification model (StRS + SRS)

1. **Keep `REQ-STK` on Project 24.** Stakeholder requirements are the parent of every `REQ-SYS` and `REQ-QLT`, the artifacts validated with stakeholders, and the left column of the SRS traceability matrix. Removing them would break the chain from goal to stakeholder requirement to software requirement.
2. **Produce an StRS alongside the SRS.** Maintain two complementary specifications per ISO/IEC/IEEE 29148:2018 — a Stakeholder Requirements Specification (StRS, §8.3 / §9.4, validated with stakeholders) and a Software Requirements Specification (SRS, §8.5 / §9.6, verified against the software). If the course brief requires a single deliverable file, package both as StRS and SRS parts of one document (§8.3.1 NOTE 4).
3. **Skip a SyRS.** The platform is software-only (§8.5.1: *"the software may contain essentially all the functionality"*), so a System Requirements Specification would only repeat the SRS. `REQ-SYS` and `REQ-QLT` go directly into the SRS.
4. **One home per item, cited elsewhere by ID (no duplication).** Every goal, requirement, and scenario has its full specification in exactly one document; the other document cites only its ID/title or gives a short audience-appropriate summary, following 29148's cross-referencing model (§9.6.3d, §9.6.4.4b, §9.6.5):
   - SRS §1.2 *Scope* summarizes product scope consistently with, and citing, StRS Goals.
   - SRS §1.3.2 *Product functions* summarizes major software functions and cites StRS Operational scenarios.
   - SRS §5.3 *Traceability Matrix* lists `REQ-STK` IDs only (never restating their statements).
5. **Strict viewpoint boundary decides the home document.** Our templates already encode the 29148 viewpoint split:
   - **StRS** (stakeholder / problem-and-context-of-use viewpoint, validated with stakeholders): `G` (§9.4.7), `REQ-STK` (§9.4.11, §9.4.12, §9.4.14, §9.4.15), and `SCN` (§9.4.17).
   - **SRS** (software / solution viewpoint, `"The system shall …"`, verified by Inspection/Analysis/Demonstration/Test): `REQ-SYS` and `REQ-QLT` (§9.6.11–§9.6.18).
   - Every `SCN` lives in the StRS because `.github/ISSUE_TEMPLATE/scenario.yaml` ties every scenario to a `Goal satisfied` (`#G`) and narrates interactions from outside ("not each click or screen"), matching §9.4.17 and Annex A.2.7; `#REQ-SYS`/`#REQ-QLT` links inside a scenario's `Steps` serve as traceability.

### Project 24 board field (`Spec Section`)

6. **Rename `SRS Category` to `Spec Section` (single select).** Keep one single-select field (`PVTSSF_lADOBYoX3s4BrcVIzhtsc9Q`) rather than splitting into two sparse fields or adding a redundant `Document` field. Preserves singularity (one home per item), lets grouped board views display both outlines, and stays numberless with color coding and 29148:2018 clause descriptions. Every option carries a `StRS:` or `SRS:` prefix that must match the item's type (`Goal`/`REQ-STK`/`Scenario` → `StRS:`; `REQ-SYS`/`REQ-QLT` → `SRS:`; `Task` stays blank). Set when added to the board and required before `In validation` (team convention in `docs/agents/issue-tracker.md`; no automation).
7. **Full 29148:2018 §9.4 coverage on the StRS side (6 options, Figure 6 order).** Include every requirement-bearing normative §9.4 clause rather than flattening all `REQ-STK` into one bucket:
   - `StRS: Mission, goals & objectives` (§9.4.7 — `Goal`)
   - `StRS: Operational policies & rules` (§9.4.11 — `REQ-STK`: business/community policies and rules driving functional requirements, e.g. `#21 REQ-STK-006`, `#76 REQ-STK-009`, `#114 REQ-STK-011`)
   - `StRS: Operational constraints` (§9.4.12 — `REQ-STK`: system conditions imposed in conducting the process, often driving performance; included for strict parity with Figure 6 `4.3` and with how empty normative clauses are kept on the SRS side)
   - `StRS: Operational quality` (§9.4.14 — `REQ-STK`: stakeholder-level operational quality expectations per ISO/IEC 25010; normative in §9.4 though omitted from Figure 6, parallel to §9.6.17 `Standards compliance` in Figure 8)
   - `StRS: User requirements` (§9.4.15 — `REQ-STK`: user needs, user-system interactions, and use-related quality in context of use)
   - `StRS: Operational scenarios` (§9.4.17 — `Scenario`)
   - Non-issue §9.4 prose clauses (purpose, scope, stakeholders, business environment, operational concept, etc.) come from `docs/11-requirements-elicitation/` rather than GitHub issues.
8. **Drop non-Section-3 SRS escape hatches.** Remove `Overview: Scope`, `Overview: Product functions`, `Overview: Limitations`, `Appendix: Assumptions & dependencies`, and `StRS / Traceability`. Once Goals and Scenarios move to StRS, Limitations (§9.6.7) and Assumptions & dependencies (§9.6.8) have zero board items and no issue template; they remain document prose.
9. **Keep §9.6.18 per-attribute classification with exact 29148 hierarchy (`SRS: Software system attributes / <Name>`).** Preserves per-attribute board classification matching §9.6.18 `a)–e)` and `.claude/skills/srs-generator/references/srs-template.md` §3.8 without losing the §9.6.18 parent level or introducing double colons. Uses 29148:2018's exact plural sentence-case section title (`Software system attributes`), accepts possible clipping on narrow Kanban cards in favour of exact standard terminology, and names §9.6.18b `Service availability` to honour `GLOSSARY.md` (`_Avoid_: Availability (on its own)`), citing `§9.6.18b` in the option description. `StRS: Operational quality` (§9.4.14) stays a single option.
10. **Exact 19-option `Spec Section` schema:**

| # | Option name | Color | 29148:2018 description | Allowed type(s) |
|---|---|---|---|---|
| 1 | `StRS: Mission, goals & objectives` | `GRAY` | §9.4.7 — Business/community results to be obtained through the system | `Goal` |
| 2 | `StRS: Operational policies & rules` | `PINK` | §9.4.11 — Business/community policies and rules driving functional requirements | `REQ-STK` |
| 3 | `StRS: Operational constraints` | `PINK` | §9.4.12 — System conditions imposed in conducting the process, often driving performance | `REQ-STK` |
| 4 | `StRS: Operational quality` | `PINK` | §9.4.14 — Required operational quality level (performance, reliability, security, etc.; ISO/IEC 25010) | `REQ-STK` |
| 5 | `StRS: User requirements` | `PINK` | §9.4.15 — User needs, user-system interactions, and use-related quality in context of use | `REQ-STK` |
| 6 | `StRS: Operational scenarios` | `GRAY` | §9.4.17 — How users interact with the system in important contexts of use | `Scenario` |
| 7 | `SRS: Functions` | `BLUE` | §9.6.12 — Fundamental software actions, input checks, sequences, and abnormal handling | `REQ-SYS`, `REQ-QLT` |
| 8 | `SRS: Performance` | `GREEN` | §9.6.14 — System-wide static/dynamic numerical limits (capacity, throughput, latency) | `REQ-SYS`, `REQ-QLT` |
| 9 | `SRS: Usability` | `GREEN` | §9.6.13 — Quality in use: measurable effectiveness, efficiency, satisfaction, harm avoidance | `REQ-SYS`, `REQ-QLT` |
| 10 | `SRS: Interface requirements` | `YELLOW` | §9.6.11 — External inputs/outputs, protocols, formats, and system/service interfaces | `REQ-SYS`, `REQ-QLT` |
| 11 | `SRS: Logical database` | `YELLOW` | §9.6.15 — Data entities, relationships, integrity constraints, access, and retention | `REQ-SYS`, `REQ-QLT` |
| 12 | `SRS: Design constraints` | `ORANGE` | §9.6.16 — Constraints on system design from external standards, regulations, or project limits | `REQ-SYS`, `REQ-QLT` |
| 13 | `SRS: Standards compliance` | `ORANGE` | §9.6.17 — Requirements derived from standards or regulations (formats, naming, audit tracing) | `REQ-SYS`, `REQ-QLT` |
| 14 | `SRS: Software system attributes / Reliability` | `PURPLE` | §9.6.18a — Factors establishing required software reliability at delivery | `REQ-SYS`, `REQ-QLT` |
| 15 | `SRS: Software system attributes / Service availability` | `PURPLE` | §9.6.18b — Defined system availability level (checkpoint, recovery, restart) | `REQ-SYS`, `REQ-QLT` |
| 16 | `SRS: Software system attributes / Security` | `PURPLE` | §9.6.18c — Protection from accidental/malicious access, modification, or disclosure (incl. data privacy) | `REQ-SYS`, `REQ-QLT` |
| 17 | `SRS: Software system attributes / Maintainability` | `PURPLE` | §9.6.18d — Ease of software maintenance (modularity, interfaces, complexity limits) | `REQ-SYS`, `REQ-QLT` |
| 18 | `SRS: Software system attributes / Portability` | `PURPLE` | §9.6.18e — Ease of porting software across host machines or operating systems | `REQ-SYS`, `REQ-QLT` |
| 19 | `SRS: Software system attributes / Other` | `PURPLE` | §9.6.18 — Other software system attributes (e.g. adaptability, compatibility, multilinguality) | `REQ-SYS`, `REQ-QLT` |

### Documentation, glossary, and scope

11. **Glossary and ADR.** `StRS`, `SRS`, and `Spec Section` stay out of `GLOSSARY.md` (they are 29148 documentation structure, documented in `docs/agents/issue-tracker.md`). Tightened **Constraint requirement** in `GLOSSARY.md` to *"System or quality requirements refine it."* (since `#114 REQ-STK-011` is refined by `#115 REQ-SYS-028` and `#196 REQ-SYS-025`). No ADR: the board field and documentation layout are easy to change (`docs/adr/0003`–`0006` currently exist only on unmerged Pohl branches, not on `main`).
12. **Follow-up scope.** Execution is split cleanly into two groups of tickets:
    - **Immediate (board + conventions):**
      1. Rename Project 24 field `SRS Category` (`PVTSSF_lADOBYoX3s4BrcVIzhtsc9Q`) to `Spec Section` and update its options to the 19-row schema in decision 10.
      2. Update `docs/agents/issue-tracker.md` (field name, 19 options, StRS/SRS viewpoint and prefix rules, and note distinguishing §9.6.16 `Design constraints` and §9.4.12 `Operational constraints` from `GLOSSARY.md`'s **Constraint requirement**).
      3. Draft a proposed `Spec Section` backfill table for all active non-Task items on Project 24 for team review before applying (also sync `#192 REQ-QLT-014`'s board Status from `In validation` to `Rejected` to match its `status:rejected` issue label).
    - **Deferred (separate follow-up tickets):**
      1. Update `.claude/skills/srs-generator/` (`SKILL.md`, `references/srs-template.md`, `scripts/validate_srs.py`) so §1.2 *Scope* and §1.3.2 *Product Functions* cite StRS IDs instead of restating them, and §3.8 uses `Service availability` per `GLOSSARY.md`.
      2. Create an StRS template / generator skill aligned to ISO/IEC/IEEE 29148:2018 Figure 6 and §9.4.

## Glossary

Updated `GLOSSARY.md`: **Constraint requirement** now ends with *"System or quality requirements refine it."* (previously *"Quality requirements refine it."*).

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.
