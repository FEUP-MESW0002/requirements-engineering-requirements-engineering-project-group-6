---
id: D-71daa0
title: "Keep the platform available during the academic term"
type: quality
derives_from: "#9, #31"
priority: medium
labels: [type:req-quality, status:proposed, priority:medium, area:availability]
milestone: v0.2
spec_section: "SRS: Software system attributes / Service availability"
board_source: Team analysis
---

### ID

D-71daa0

### Type

quality

### Derives from

#9 REQ-STK-001, #31 REQ-STK-003

### Source

- Team analysis, no elicitation evidence
- Team decision, 2026-12-19 (value not validated with stakeholders): [Team decisions on values not validated with stakeholders](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/meetings/2026-12-16-team-decisions-on-values.md#d9-service-availability-target)

### Author / Responsible

Alef Keuffer

### Statement

During the UPorto academic term, the system shall be available for at least the service availability target of the time in each calendar month. The service availability target is 99%, measured as the share of availability checks that succeed.

### Rationale

Quality attribute: service availability (ISO/IEC/IEEE 29148:2018 §9.6.18b). No stakeholder named an availability target; this is a team proposal (grilling decision 10, 2026-12-16), and review approves or rejects it. A student who asks for help needs to hear in time when nobody offered (#9 REQ-STK-001) and needs the request to reach helpers free at that time (#31 REQ-STK-003); neither works while the platform is down, and the time limits in #10 REQ-SYS-001 and #223 REQ-QLT-022 assume it is up. The term (lecture and exam periods of the UPorto academic calendar) is when students are on campus and ask for help; outside it the target does not apply, which leaves room for maintenance. 99% allows about 7 hours of downtime a month.

### Acceptance Criteria

- An availability check is an HTTPS request to the platform's home page, made every 5 minutes from outside the hosting network; it succeeds when the page returns HTTP 200 within 10 seconds.
- For each calendar month of the academic term, at least 99% of the availability checks made in that month succeed, planned maintenance included.
- The service availability target is one named parameter, stated once.

### Dependencies / Related Links

- Derives from: #9 REQ-STK-001, #31 REQ-STK-003 (under #42 G-003)
- No scenario: a property of the whole platform, not of one scenario's steps
- Related: #10 REQ-SYS-001, #223 REQ-QLT-022 (their time limits assume the platform is up)
- Related: #209 G-009 (rejected), #191 REQ-STK-015 (rejected): maintainers' deployment, from a catalog only

### Wiki Link

_No response_

### Priority

medium

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for the empty Service availability section (grilling decision 10, 2026-12-16) | Alef Keuffer |
