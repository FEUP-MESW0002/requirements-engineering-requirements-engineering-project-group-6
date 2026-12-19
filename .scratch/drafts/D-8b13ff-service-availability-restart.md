---
id: D-8b13ff
title: "Restart failed processes within the restart time limit"
derives_from: "D-71daa0"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Software system attributes / Service availability"
board_source: Team analysis
---

### ID

D-8b13ff

### Type

_No response_

### Derives from

D-71daa0

### Source

- Team analysis, no elicitation evidence
- Team decision, 2026-12-19 (value not validated with stakeholders): [Team decisions on values not validated with stakeholders](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/meetings/2026-12-16-team-decisions-on-values.md#d9-service-availability-target-and-its-factors)

### Author / Responsible

Alef Keuffer

### Statement

When a process of the system fails during the UPorto academic term, the system shall restart it without manual action and be available again within the restart time limit. The restart time limit is 5 minutes.

### Rationale

ISO/IEC/IEEE 29148:2018 §9.6.18b, Availability: "specify the factors required to guarantee a defined availability level for the entire system such as checkpoint, recovery and restart" (printed p. 73). Restart is the third factor the clause names. Automatic restart keeps an ordinary crash, which needs no data restored, from waiting for a maintainer. It guarantees the service availability level in D-71daa0. Split from D-71daa0 so each requirement states a single quality factor (§5.2.5 Singular, printed p. 12). No stakeholder named this factor or its value: this is a team proposal (grilling decision 10, 2026-12-16), and review approves or rejects it.

### Acceptance Criteria

- **Test** (§6.5.2.2, printed p. 43): each of the system's processes is killed in turn; availability checks (as defined in D-71daa0) succeed again within the restart time limit each time, with no manual action.

### Dependencies / Related Links

- Derives from: D-71daa0 (service availability level)
- No scenario: a property of the whole platform, not of one scenario's steps

### Wiki Link

_No response_

### Priority

medium

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created, split from D-71daa0 so each requirement is singular (§5.2.5) | Alef Keuffer |
