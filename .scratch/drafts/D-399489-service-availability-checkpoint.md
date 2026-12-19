---
id: D-399489
title: "Back up all stored data every checkpoint interval"
derives_from: "D-71daa0"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Software system attributes / Service availability"
board_source: Team analysis
verification_method: [inspection, test]
risk: "low. Its checks need no UPorto account and use mature backup technology [@iso29148, sec. 5.2.8.2, p. 15]."
difficulty: easy
---

### ID

D-399489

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

During the UPorto academic term, the system shall back up all stored data at least once every checkpoint interval. The checkpoint interval is 24 hours.

### Rationale

ISO/IEC/IEEE 29148:2018 §9.6.18b, Availability: "specify the factors required to guarantee a defined availability level for the entire system such as checkpoint, recovery and restart" [@iso29148, sec. 9.6.18, p. 73]. Checkpoint is the first factor the clause names. A backup bounds what a failure can lose: with the checkpoint interval, at most a day of help requests, offers and feedback. It guarantees the service availability level in D-71daa0. Split from D-71daa0 so each requirement states a single quality factor (Singular [@iso29148, sec. 5.2.5, p. 12]). No stakeholder named this factor or its value: this is a team proposal (grilling decision 10, 2026-12-16), and review approves or rejects it.

### Acceptance Criteria

- **Inspection** [@iso29148, sec. 6.5.2.2, p. 43] of the backup log over any 7 days of the term: it shows a completed backup of all stored data in every checkpoint interval.
- **Test:** a file restored from the newest backup into an empty test environment holds every help request stored before that backup was taken.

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
