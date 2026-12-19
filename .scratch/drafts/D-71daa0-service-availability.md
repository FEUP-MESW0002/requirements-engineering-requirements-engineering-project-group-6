---
id: D-71daa0
title: "Service availability in term, with checkpoint, recovery and restart"
derives_from: "#9, #31"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Software system attributes / Service availability"
board_source: Team analysis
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

During the UPorto academic term, the system shall be available for at least the service availability target in each calendar month, and shall guarantee that level with these factors:

- **Checkpoint:** the system shall back up all stored data at least once every checkpoint interval.
- **Recovery:** after a failure that loses the running service or its data, the system shall be restored from the latest backup and available again within the recovery time limit.
- **Restart:** after a process of the system fails, the system shall restart it automatically and be available again within the restart time limit.

The system is available in a minute when a student can sign in, publish a help request, and another student can find it among the open help requests and offer to help, during that minute. The service availability target is 99% of the minutes in each calendar month of the term. The checkpoint interval is 24 hours, the recovery time limit is 4 hours and the restart time limit is 5 minutes.

### Rationale

ISO/IEC/IEEE 29148:2018 §9.6.18b, Availability: "specify the factors required to guarantee a defined availability level for the entire system such as checkpoint, recovery and restart" (printed p. 73). The level is the service availability target; the three factors are the ones the clause names. No stakeholder named a level or a factor: this is a team proposal (grilling decision 10, 2026-12-16), and review approves or rejects it. A student who asks for help needs to hear in time when nobody offered (#9 REQ-STK-001) and needs the request to reach helpers free at that time (#31 REQ-STK-003); neither works while the platform is down, and the time limits in #10 REQ-SYS-001 and #223 REQ-QLT-022 assume it is up. The term (lecture and exam periods of the UPorto academic calendar) is when students are on campus and ask for help; outside it the level does not apply, which leaves room for maintenance. Availability is measured as students experience it: the scripted journey covers sign-in, writing and reading stored data, and matching, so a platform whose home page loads but whose help requests do not still counts as down. 99% of the minutes allows about 7 hours of downtime a month; a 24-hour checkpoint interval loses at most a day of help requests, offers and feedback.

### Acceptance Criteria

- An availability check is a scripted journey run once a minute from each of two locations outside the hosting network, in two different networks. A test student signs in through UPorto single sign-on, publishes a help request, and a second test student finds it among the open help requests and offers to help; the check then deletes the request. It succeeds when every step finishes without error within 30 seconds.
- A minute counts as available only when the checks from both locations succeed in it. A failed, late or missing check counts as unavailable, whatever the cause, including UPorto single sign-on, the hosting provider and planned maintenance.
- For each calendar month of the academic term, the share of available minutes is at least the service availability target.
- Over any 7 days of the term, the backup log shows a completed backup of all stored data in every checkpoint interval.
- In a recovery drill, the hosting is wiped and the system is restored from the latest backup; availability checks succeed again within the recovery time limit, and the help requests stored before that backup are present.
- In a restart test, the system's main process is killed; availability checks succeed again within the restart time limit, with no manual action.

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
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for the empty §9.6.18b Availability section (grilling decision 10, 2026-12-16), with the checkpoint, recovery and restart factors the clause asks for | Alef Keuffer |
