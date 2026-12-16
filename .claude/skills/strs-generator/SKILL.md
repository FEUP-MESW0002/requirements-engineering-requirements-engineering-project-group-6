---
name: strs-generator
description: Generates complete Stakeholder Requirements Specification (StRS) documents aligned to ISO/IEC/IEEE 29148:2018 Figure 6 and §9.4. Use this skill whenever the user asks to create, write, generate, or document an StRS, stakeholder requirements specification, operational concept / scenarios document, or assemble stakeholder-level artifacts (Goals `G-XXX`, Stakeholder Requirements `REQ-STK-XXX`, Operational Scenarios `SCN-XXX`) alongside elicitation prose. Enforces the strict stakeholder viewpoint boundary (no duplicated SRS software requirements) and project glossary terminology, and saves the reviewed document at `docs/strs/yyyy-mm-dd-<short-description>.md`.
metadata:
  version: "1.0.0"
---

# StRS Generator

Generates Stakeholder Requirements Specification (StRS) documents in Markdown per ISO/IEC/IEEE 29148:2018 §8.3 (Figure 6, p. 53) and §9.4 (pp. 61–64). The template lives in `references/strs-template.md` — fill it, never freehand a different structure.

## Workflow

| #   | Step              | Action                                                                                       | Gate                                      |
| --- | ----------------- | -------------------------------------------------------------------------------------------- | ----------------------------------------- |
| 1   | Collect sources   | Read elicitation docs (`docs/11-requirements-elicitation/`, `GLOSSARY.md`) and `StRS:` issues | enough to fill template, gaps marked      |
| 2   | Generate          | Fill `references/strs-template.md` following the viewpoint, glossary, and §9.4 rules         | placeholders only for undefined fields    |
| 3   | Validate          | Run `python3 .claude/skills/strs-generator/scripts/validate_strs.py <path>`                  | 0 `ERROR`s; review all `WARN`s            |
| 4   | Present & save    | Show draft, highlight `⚠️ To be defined` gaps, ask for confirmation before saving            | user confirms or requests changes         |

## Source Mapping

The StRS combines **prose sections** from the repository's elicitation documentation with **requirement-bearing sections** from Project 24 (`Spec Section` options prefixed `StRS:`):

### Requirement-bearing §9.4 sections (from GitHub issues)

| StRS Section | ISO 29148:2018 Clause | `Spec Section` option | Artifact type(s) |
| --- | --- | --- | --- |
| `3.2 Mission, Goals, and Objectives` | §9.4.7 (p. 62) | `StRS: Mission, goals & objectives` | `G-XXX` (Goal) |
| `4.2 System Operational Policies and Rules` | §9.4.11 (p. 62) | `StRS: Operational policies & rules` | `REQ-STK-XXX` |
| `4.3 Operational Constraints` | §9.4.12 (p. 62) | `StRS: Operational constraints` | `REQ-STK-XXX` |
| `4.5 System Operational Quality` | §9.4.14 (p. 63) | `StRS: Operational quality` | `REQ-STK-XXX` |
| `5. User Requirements` | §9.4.15 (p. 63) | `StRS: User requirements` | `REQ-STK-XXX` |
| `6.2 Operational Scenarios` | §9.4.17 (p. 63) | `StRS: Operational scenarios` | `SCN-XXX` (Scenario) |

> **Note on §9.4.14:** `System operational quality` is normative in ISO/IEC/IEEE 29148:2018 §9.4.14 (p. 63) even though Figure 6 omits it from the example outline; the template includes it as `4.5 System Operational Quality` for full §9.4 conformance.

### Non-issue prose sections (from elicitation docs)

| StRS Section | ISO 29148:2018 Clause | Primary repository source(s) |
| --- | --- | --- |
| `1.1 Stakeholder Purpose` | §9.4.2 (p. 61) | `docs/11-requirements-elicitation/01-context.md`, `05-synthesis.md` |
| `1.2 Stakeholder Scope` | §9.4.3 (p. 61) | `docs/11-requirements-elicitation/01-context.md`, `05-synthesis.md`, `06-workshop/` |
| `1.3 Overview` | §9.4.4 (p. 61) | `docs/11-requirements-elicitation/01-context.md`, `02-stakeholders.md` |
| `1.4 Definitions` | Figure 6 `1.4` | `GLOSSARY.md` |
| `1.5 Stakeholders` | §9.4.5 (p. 61) | `docs/11-requirements-elicitation/02-stakeholders.md`, `GLOSSARY.md` |
| `3.1 Business Environment` | §9.4.6 (pp. 61–62) | `docs/11-requirements-elicitation/01-context.md`, `05-synthesis.md`, `06-workshop/` |
| `3.3 Business Model` | §9.4.8 (p. 62) | `docs/11-requirements-elicitation/01-context.md`, `05-synthesis.md`, `06-workshop/` |
| `3.4 Information Environment` | §9.4.9 (p. 62) | `docs/11-requirements-elicitation/01-context.md` (mark unknowns `To be defined`) |
| `4.1 System Processes` | §9.4.10 (p. 62) | `docs/11-requirements-elicitation/05-synthesis.md`, `06-workshop/` |
| `4.4 System Operational Modes and States` | §9.4.13 (p. 62) | `docs/11-requirements-elicitation/05-synthesis.md`, `06-workshop/` (mark unknowns `To be defined`) |
| `6.1 Operational Concept` | §9.4.16 (p. 63) | `docs/11-requirements-elicitation/01-context.md`, `02-stakeholders.md`, `05-synthesis.md`, `06-workshop/` |
| `6.3`–`6.6` Life-cycle concepts | §9.4.18 (p. 63) | Project context / mark undefined acquisition, deployment, support, retirement items `To be defined` |
| `7. Project Constraints` | §9.4.19 (p. 64) | `docs/11-requirements-elicitation/01-context.md`, course/project constraints |

Never block generation on incomplete answers — generate with what is available and mark missing information with `> ⚠️ To be defined: [what is missing]`.

## Related Skills

| Skill | When |
| --- | --- |
| `srs-generator` | Generating the companion Software Requirements Specification (SRS) for `REQ-SYS` and `REQ-QLT` items. |
| `grilling` | Input is vague or high-stakes and stakeholder scope or operational rules need to be stress-tested first. |

## Generation Rules

- **Strict stakeholder viewpoint boundary (one home per item)**:
  - The StRS is the **sole home** for `G-XXX` (Goals), `REQ-STK-XXX` (Stakeholder requirements), and `SCN-XXX` (Operational scenarios). Include their full specifications here.
  - **Never duplicate software-level requirements** (`REQ-SYS-XXX`, `REQ-QLT-XXX`, `FR-XXX`, `NFR-XXX`, etc.) from the SRS. Cite SRS IDs only in traceability fields (`Traced SRS IDs`, scenario `References`, and `§8.2 Traceability Matrix`).
  - If a single deliverable file is required, package StRS and SRS as distinct parts rather than mixing viewpoints (ISO/IEC/IEEE 29148:2018 §8.3.1, p. 53).
- **Stakeholder voice**:
  - Phrase `REQ-STK-XXX` in stakeholder terms (e.g., `"A generic student needs ..."` or `"The community requires ..."`), not software-specification phrasing (`"The system shall ..."` belongs in the SRS).
  - Write `SCN-XXX` narratives from outside the system (what happens, not each click or screen); write optional `Steps` in present tense, active voice, subject-verb-object, with no modal verbs (`shall`, `should`, `can`).
- **Project glossary terminology (`GLOSSARY.md`)**:
  - Use `Generic student` for the core student stakeholder (avoid separate `Student seeking help` / `Student providing help` stakeholder classes, `requester`, `client`, `worker`).
  - Use `Moderator / admin` (avoid `Platform maintainer`, `DevOps`) and `Student academic association`.
  - Use `Capability requirement` (avoid `Feature`) and `Constraint requirement` (avoid `Non-functional requirement`). Note that `§4.3 Operational Constraints` (§9.4.12) is an ISO 29148:2018 section for conditions imposed on system operation and is distinct from `GLOSSARY.md`'s stakeholder-level **Constraint requirement**.
  - Use `Service availability` for platform uptime/usability (avoid bare `Availability` or `uptime`), reserving `Availability` strictly for a student's free time (avoid `free time`, `schedule`).
  - Use `Goal satisfaction`, `Variant`, `Alternative scenario`, `Exception scenario`, `Related scenario`, and `Misuse scenario` (avoid `Kind`, `Branches from`, `Abuse case`).
  - Use `Elicitation record` and `Observer's record` (avoid `Minutes`, `Workshop notes`, `Observer notes`).
- **Item metadata**:
  - `G-XXX`: `Refinement` (`leaf` | `AND` | `OR`), `Source`, `Success Criteria / KPIs`, `Refined by`.
  - `REQ-STK-XXX`: `Kind` (`Capability requirement` | `Constraint requirement`), `Priority` (`Critical` | `High` | `Medium` | `Low`), `Derives from` (optional: the parent goal, if any; a stakeholder requirement need not derive from a goal, per `docs/adr/0002-29148-over-team-conventions.md`), `Source`, `Rationale`, `Acceptance Criteria`, `Traced SRS IDs`.
  - `SCN-XXX`: `Goal satisfaction` (`positive` | `negative (allowed)` | `negative (forbidden)`), `Variant` (`main` | `alternative` | `exception` | `none`), `Misuse` (`no` | `yes`), `Goal satisfied`, `Actors`, `Pre-Conditions / Triggers`, `Post-Conditions`, `References` (plus optional `Steps`).
- **Gaps**: mark missing content with `> ⚠️ To be defined: [what is missing]` — never invent stakeholder evidence or operational facts.
- **Standard references**: always cite `ISO/IEC/IEEE 29148:2018` in `§2. References`.
- **Minimum completeness**: ≥1 `G-XXX` in `§3.2`, ≥1 `REQ-STK-XXX` across `§4.2`/`§4.3`/`§4.5`/`§5`, and ≥1 `SCN-XXX` in `§6.2`. If a normative §9.4 requirement-bearing section currently has no board items (e.g., `§4.3 Operational Constraints`), keep the section heading and state explicitly that none are currently defined (or add a `> ⚠️ To be defined:` marker).

## Quality Checklist (ISO/IEC/IEEE 29148:2018 §5)

Each **individual** stakeholder requirement must be: `Necessary` · `Appropriate` · `Unambiguous` · `Complete` · `Singular` (split `"and"` clauses) · `Feasible` · `Verifiable` · `Correct` · `Conforming`.

The requirement **set** must be: `Complete` · `Consistent` · `Feasible` · `Comprehensible` · `Able to be validated`.

Flag violations inline: `> ⚠️ Quality issue: [attribute] — [why]` — do not silently alter stakeholder intent.

## After Generating

1. Run `python3 .claude/skills/strs-generator/scripts/validate_strs.py <path>` — fix every `ERROR` before presenting the draft; review every `WARN` against the Quality Checklist and `GLOSSARY.md`.
2. Flag all `⚠️ To be defined` items for stakeholder or team review.
3. Ask if the user wants to review or refine sections before saving.
4. Save to `docs/strs/yyyy-mm-dd-<short-description>.md`.

## Reference files

- `references/strs-template.md` — full ISO/IEC/IEEE 29148:2018 Figure 6 / §9.4 Markdown template with example `G`, `REQ-STK`, and `SCN` blocks.
- `scripts/validate_strs.py` — deterministic pass/fail gate for §9.4 structure, viewpoint boundary, glossary terminology, placeholder/gap formatting, and quality rules (`--strict` promotes warnings to errors).
