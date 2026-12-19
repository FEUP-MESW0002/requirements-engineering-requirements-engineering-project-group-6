---
id: D-71daa0
title: "Service availability level during the academic term"
derives_from: "#9, #31"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Software system attributes / Service availability"
board_source: Team analysis
verification_method: [analysis]
risk: "high. Assumption, not yet checked with UPorto: UPorto issues two test student accounts on its single sign-on for the availability check. If it does not, the check cannot sign in, and the requirement cannot be verified as written, so it is neither Feasible nor Verifiable [@iso29148, sec. 5.2.5, p. 13]. This is a feasibility risk in terms of politics [@iso29148, sec. 5.2.8.2, p. 15]."
difficulty: difficult
---

### ID

D-71daa0

### Type

_No response_

### Derives from

#9 REQ-STK-001, #31 REQ-STK-003

### Source

- Team analysis, no elicitation evidence
- Team decision, 2026-12-19 (value not validated with stakeholders): [Team decisions on values not validated with stakeholders](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/meetings/2026-12-16-team-decisions-on-values.md#d9-service-availability-target-and-its-factors)

### Author / Responsible

Alef Keuffer

### Statement

During the UPorto academic term, the system shall be available for at least the service availability target in each calendar month.

The system is available in a minute when a student can sign in, publish a help request, and another student can find it among the open help requests and offer to help, during that minute. The service availability target is 99% of the minutes in each calendar month of the term.

### Rationale

ISO/IEC/IEEE 29148:2018 §9.6.18b, Availability: "specify the factors required to guarantee a defined availability level for the entire system such as checkpoint, recovery and restart" [@iso29148, sec. 9.6.18, p. 73]. This requirement defines the level; the factors that guarantee it are separate requirements, one each, so that each states a single quality factor (Singular [@iso29148, sec. 5.2.5, p. 12]). No stakeholder named a level or a factor: this is a team proposal (grilling decision 10, 2026-12-16), and review approves or rejects it. A student who asks for help needs to hear in time when nobody offered (#9 REQ-STK-001) and needs the request to reach helpers free at that time (#31 REQ-STK-003); neither works while the platform is down, and the time limits in #10 REQ-SYS-001 and #223 REQ-QLT-022 assume it is up. The term (lecture and exam periods of the UPorto academic calendar) is when students are on campus and ask for help; outside it the level does not apply, which leaves room for maintenance. Availability is measured as students experience it: the scripted journey covers sign-in, writing and reading stored data, and matching, so a platform whose home page loads but whose help requests do not still counts as down. 99% of the minutes allows about 7 hours of downtime a month. Its dependency on UPorto test accounts is recorded under risk.

### Acceptance Criteria

- **Analysis** [@iso29148, sec. 6.5.2.2, p. 43] of the availability check records of each month of the term. An availability check is a scripted journey run once a minute from each of two locations outside the hosting network, in two different networks. A test student signs in through UPorto single sign-on, publishes a help request, and a second test student finds it among the open help requests and offers to help; the check then deletes the request. It succeeds when every step finishes without error within 30 seconds.
- A minute counts as available only when the checks from both locations succeed in it. A failed, late or missing check counts as unavailable, whatever the cause, including UPorto single sign-on, the hosting provider and planned maintenance.
- For each calendar month of the academic term, the share of available minutes is at least the service availability target.

### Dependencies / Related Links

- Derives from: #9 REQ-STK-001, #31 REQ-STK-003 (under #42 G-003)
- Guaranteed by: D-399489, D-a45e8a, D-8b13ff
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
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for the empty §9.6.18b Availability section (grilling decision 10, 2026-12-16), with the checkpoint, recovery and restart factors the clause asks for |
| v0.2 | 2026-12-19 | Factors split into their own drafts (D-399489, D-a45e8a, D-8b13ff) so each requirement is singular (§5.2.5); level measured by a scripted journey; verification method named | Alef Keuffer | Alef Keuffer |
| v0.2 | 2026-12-19 | Citations in Pandoc form; verification method, risk and difficulty added to the front matter (29148-only-requirements/06) | Alef Keuffer |
