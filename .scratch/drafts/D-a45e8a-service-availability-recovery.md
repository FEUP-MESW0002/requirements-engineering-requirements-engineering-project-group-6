---
id: D-a45e8a
title: "Restore service from backup within the recovery time limit"
derives_from: "D-71daa0"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Software system attributes / Service availability"
board_source: Team analysis
verification_method: [test]
risk: "medium, inherited from D-71daa0: its check uses the availability checks defined there, which need UPorto test accounts [@iso29148, sec. 5.2.8.2, p. 15]."
difficulty: nominal
---

### ID

D-a45e8a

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

After a failure that loses the running system or its stored data during the UPorto academic term, the system shall be restored from the latest backup and be available again within the recovery time limit. The recovery time limit is 4 hours.

### Rationale

ISO/IEC/IEEE 29148:2018 §9.6.18b, Availability: "specify the factors required to guarantee a defined availability level for the entire system such as checkpoint, recovery and restart" [@iso29148, sec. 9.6.18, p. 73]. Recovery is the second factor the clause names. The recovery time limit keeps one total loss within the monthly downtime the level allows (about 7 hours). It guarantees the service availability level in D-71daa0. Split from D-71daa0 so each requirement states a single quality factor (Singular [@iso29148, sec. 5.2.5, p. 12]). No stakeholder named this factor or its value: this is a team proposal (grilling decision 10, 2026-12-16), and review approves or rejects it.

### Acceptance Criteria

- **Test** [@iso29148, sec. 6.5.2.2, p. 43]: in a recovery drill, the hosting is wiped and the system is restored from the latest backup; availability checks (as defined in D-71daa0) succeed again within the recovery time limit, and the help requests stored before that backup are present.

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
| v0.2 | 2026-12-19 | Citations in Pandoc form; verification method, risk and difficulty added to the front matter (29148-only-requirements/06) | Alef Keuffer |
