# StRS Markdown Template

Generate the document following **exactly** this structure (aligned with ISO/IEC/IEEE 29148:2018 §8.3.2 Figure 6, p. 53, and §9.4, pp. 61–64; includes normative §9.4.14 `System operational quality` as §4.5):

```markdown
# StRS — {System Title}

**Document ID:** {document_id}
**Version:** {version}
**Status:** {status}
**Date:** {date}
**Authors:** {authors}

---

## Revision History

| Version   | Date   | Changes   |
| --------- | ------ | --------- |
| {version} | {date} | {changes} |

---

## 1. Introduction

### 1.1 Stakeholder Purpose

{ISO/IEC/IEEE 29148:2018 §9.4.2 (p. 61) — organization/community motivation and how the proposed system contributes to objectives. Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md}

### 1.2 Stakeholder Scope

{ISO/IEC/IEEE 29148:2018 §9.4.3 (p. 61) — domain name, range of included activities and out-of-scope external entities, and system scope/assumptions. Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md, 06-workshop/}

### 1.3 Overview

{ISO/IEC/IEEE 29148:2018 §9.4.4 (p. 61) — major internal divisions, external entities, and how they interrelate (diagram recommended). Source: docs/11-requirements-elicitation/01-context.md, 02-stakeholders.md}

### 1.4 Definitions

Terms follow `GLOSSARY.md`:

| Term   | Description   |
| ------ | ------------- |
| {term} | {description} |

### 1.5 Stakeholders

Per ISO/IEC/IEEE 29148:2018 §9.4.5 (p. 61). Source: `docs/11-requirements-elicitation/02-stakeholders.md` and `GLOSSARY.md` (use `Generic student`, `Student academic association`, `Moderator / admin` — never split `Generic student` into separate seeker/provider stakeholder classes):

| Stakeholder | Role & Relationship to System |
| ----------- | ----------------------------- |
| {stakeholder} | {relationship}              |

---

## 2. References

- ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*
- {companion SRS document ID and path}
- `GLOSSARY.md`
- `docs/11-requirements-elicitation/`

---

## 3. Business Management Requirements

### 3.1 Business Environment

{ISO/IEC/IEEE 29148:2018 §9.4.6 (pp. 61–62) — external and internal environmental factors (university context, social responsibilities, regulations, technology base). Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md, 06-workshop/}

### 3.2 Mission, Goals, and Objectives

Per ISO/IEC/IEEE 29148:2018 §9.4.7 (p. 62) — `Spec Section`: `StRS: Mission, goals & objectives` (`G-XXX` items in full):

#### {G-XXX} — {goal statement}

{goal description}

- **Refinement:** {leaf | AND | OR}
- **Source:** {elicitation source IDs}
- **Success Criteria / KPIs:** {success_criteria}
- **Refined by:** {sub-goal and REQ-STK IDs only}

### 3.3 Business Model

{ISO/IEC/IEEE 29148:2018 §9.4.8 (p. 62) — methods by which the mission/goals are achieved (services, locales, distribution channels, partnerships, voluntary/non-monetary model). Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md, 06-workshop/}

### 3.4 Information Environment

{ISO/IEC/IEEE 29148:2018 §9.4.9 (p. 62) — project portfolio, long-term system plan, and organization-level database configuration. Mark unknowns with > ⚠️ To be defined: ...}

---

## 4. System Operational Requirements

### 4.1 System Processes

{ISO/IEC/IEEE 29148:2018 §9.4.10 (p. 62) — how and in which context the system supports community/business activities, referencing policies/rules (§4.2) and operational scenarios (§6.2). Source: docs/11-requirements-elicitation/05-synthesis.md, 06-workshop/}

### 4.2 System Operational Policies and Rules

Per ISO/IEC/IEEE 29148:2018 §9.4.11 (p. 62) — `Spec Section`: `StRS: Operational policies & rules` (`REQ-STK-XXX` items in full):

#### {REQ-STK-XXX} — {short title}

{stakeholder requirement statement in stakeholder terms}

- **Kind:** {Capability requirement | Constraint requirement}
- **Priority:** {Critical | High | Medium | Low}
- **Derives from:** {G-XXX, or omit the line if no goal is the parent}
- **Source:** {elicitation source IDs}
- **Rationale:** {rationale}
- **Acceptance Criteria:** {stakeholder validation conditions}
- **Traced SRS IDs:** {REQ-SYS-XXX / REQ-QLT-XXX IDs only — never restate SRS statements}

### 4.3 Operational Constraints

Per ISO/IEC/IEEE 29148:2018 §9.4.12 (p. 62; Figure 6 `4.3 System operational constraints`) — `Spec Section`: `StRS: Operational constraints` (`REQ-STK-XXX` items in full; distinct from `GLOSSARY.md`'s stakeholder-level **Constraint requirement**):

{REQ-STK-XXX blocks, or state explicitly that none are currently defined / > ⚠️ To be defined: ...}

### 4.4 System Operational Modes and States

{ISO/IEC/IEEE 29148:2018 §9.4.13 (p. 62) — operational modes and states supporting system operation (normal, peak exam/move-in periods, degraded/maintenance). Source: docs/11-requirements-elicitation/ or > ⚠️ To be defined: ...}

### 4.5 System Operational Quality

Per ISO/IEC/IEEE 29148:2018 §9.4.14 (p. 63; normative in §9.4 though omitted from Figure 6) — `Spec Section`: `StRS: Operational quality` (`REQ-STK-XXX` items in full; use `Service availability` rather than bare `Availability` per `GLOSSARY.md`):

{REQ-STK-XXX blocks covering operational quality expectations per ISO/IEC 25010, or > ⚠️ To be defined: ...}

---

## 5. User Requirements

Per ISO/IEC/IEEE 29148:2018 §9.4.15 (p. 63) — `Spec Section`: `StRS: User requirements` (context of use, use-related quality/usability objectives, and `REQ-STK-XXX` items in full):

### Context of Use

{context of use under which the user requirements apply}

#### {REQ-STK-XXX} — {short title}

{stakeholder requirement statement in stakeholder terms}

- **Kind:** {Capability requirement | Constraint requirement}
- **Priority:** {Critical | High | Medium | Low}
- **Derives from:** {G-XXX, or omit the line if no goal is the parent}
- **Source:** {elicitation source IDs}
- **Rationale:** {rationale}
- **Acceptance Criteria:** {stakeholder validation conditions}
- **Traced SRS IDs:** {REQ-SYS-XXX / REQ-QLT-XXX IDs only — never restate SRS statements}

---

## 6. Detailed Life-Cycle Concepts of Proposed System

### 6.1 Operational Concept

{ISO/IEC/IEEE 29148:2018 §9.4.16 (p. 63) — high-level operational features without design details: (a) operational policies and constraints, (b) description of the proposed system, (c) modes of system operation, (d) user classes and other involved personnel, and (e) support environment. Source: docs/11-requirements-elicitation/01-context.md, 02-stakeholders.md, 05-synthesis.md, 06-workshop/}

### 6.2 Operational Scenarios

Per ISO/IEC/IEEE 29148:2018 §9.4.17 (p. 63) — `Spec Section`: `StRS: Operational scenarios` (`SCN-XXX` items in full):

#### {SCN-XXX} — {actor + goal}

{narrative — high-level story from outside the system, not individual clicks or screens}

- **Goal satisfaction:** {positive | negative (allowed) | negative (forbidden)}
- **Variant:** {main | alternative | exception | none}
- **Misuse:** {no | yes}
- **Goal satisfied:** {G-XXX}
- **Actors:** {named actors}
- **Pre-Conditions / Triggers:** {preconditions}
- **Steps:**
  1. {present-tense active-voice interaction step without modal verbs}
- **Post-Conditions:** {postconditions}
- **References:** {traced G / REQ-STK / REQ-SYS / REQ-QLT IDs only and elicitation sources}

### 6.3 Acquisition Concept

{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system is acquired or built. Mark unknowns with > ⚠️ To be defined: ...}

### 6.4 Deployment Concept

{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system is deployed into the university environment. Mark unknowns with > ⚠️ To be defined: ...}

### 6.5 Support Concept

{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system is operated, moderated, and supported. Mark unknowns with > ⚠️ To be defined: ...}

### 6.6 Retirement Concept

{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system and its data are retired. Mark unknowns with > ⚠️ To be defined: ...}

---

## 7. Project Constraints

{ISO/IEC/IEEE 29148:2018 §9.4.19 (p. 64) — cost, schedule, and course/project constraints. Source: docs/11-requirements-elicitation/01-context.md}

---

## 8. Appendix

### 8.1 Acronyms and Abbreviations

| Acronym   | Expansion   |
| --------- | ----------- |
| {acronym} | {expansion} |

### 8.2 Traceability Matrix

Cite companion SRS IDs (`REQ-SYS-XXX`, `REQ-QLT-XXX`) only; never restate software requirement statements.

| Goal      | Stakeholder Requirement | Operational Scenarios | Traced SRS IDs            |
| --------- | ----------------------- | --------------------- | ------------------------- |
| {G-XXX}   | {REQ-STK-XXX}           | {SCN-XXX}             | {REQ-SYS-XXX, REQ-QLT-XXX} |

### 8.3 Pending Items and Ambiguities

{list of open items and unresolved gaps}
```

## Examples of Well-Written StRS Items

### Goal (`§3.2`)

```markdown
#### G-001 — Enable voluntary peer help across UPorto

UPorto students can give and receive voluntary help with everyday practical tasks without financial barriers.

- **Refinement:** AND
- **Source:** B1, B3, W-02
- **Success Criteria / KPIs:** At least 70% of posted requests receive a volunteer offer within 24 hours during the semester.
- **Refined by:** REQ-STK-001, REQ-STK-006
```

### Stakeholder Requirement (`§4.2` / `§4.3` / `§4.5` / `§5`)

```markdown
#### REQ-STK-006 — Restrict participation to verified UPorto students

A generic student needs assurance that every participant on the platform is a currently enrolled University of Porto student.

- **Kind:** Constraint requirement
- **Priority:** High
- **Derives from:** G-001
- **Source:** F-I12-03, W-08
- **Rationale:** Institutional membership establishes baseline trust for in-person everyday favours.
- **Acceptance Criteria:** Non-UPorto accounts cannot publish or accept help requests during stakeholder validation.
- **Traced SRS IDs:** REQ-SYS-001, REQ-QLT-004
```

### Operational Scenario (`§6.2`)

```markdown
#### SCN-001 — Generic student requests help moving a desk

Ana, a generic student living near FEUP, posts a request for help moving a desk on Saturday morning. Bruno, another generic student whose availability matches, offers to help and coordinates the handoff with Ana.

- **Goal satisfaction:** positive
- **Variant:** main
- **Misuse:** no
- **Goal satisfied:** G-001
- **Actors:** Ana (generic student seeking help in this task), Bruno (generic student providing help in this task), the platform
- **Pre-Conditions / Triggers:** Ana and Bruno hold verified UPorto student accounts.
- **Steps:**
  1. Ana publishes a help request describing the desk move and time window.
  2. Bruno browses open requests that fit his availability and offers to help.
  3. Ana accepts Bruno's offer and confirms the meeting details.
- **Post-Conditions:** Both students have an agreed time and place for the task.
- **References:** G-001, REQ-STK-001, REQ-SYS-002, W-05
```
