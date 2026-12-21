# Team decisions on values not validated with stakeholders

Compiled on 2026-12-16 for #284 and extended on 2026-12-21, from the issue changelogs and review comments that first recorded each decision. Each decision keeps the date it was made. The stakeholders gave none of these values, so every issue that uses one cites it with a `Team decision` line in its Source ([conventions](../agents/issue-tracker.md)).

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## 2026-12-04

João Cordeiro reworked the availability and agreement requirements after the teacher's feedback that several system requirements were stakeholder requirements. Each value below made a requirement verifiable where the elicitation left the question open.

### D1. Reply limit

A student whose help request has no offer is told so when half of the time between publishing the request and the start of its time window has passed. W-16 (how long a student waits before giving up) stayed open.

Used by: #9 REQ-STK-001, #10 REQ-SYS-001, #42 G-003 (first success criterion).

### D2. Helpers free at the time are listed first and notified

Helpers whose availability covers a help request's time window both see it first in their list of open help requests (#33 REQ-SYS-003) and get a notification (#214 REQ-SYS-027). The team chose to do both.

Used by: #33 REQ-SYS-003, #214 REQ-SYS-027, #42 G-003 (second success criterion).

### D3. Weekly availability slots

A helper gives their availability as weekly slots, each edited on its own. W-09 (how a helper shows when they are available) stayed open.

Used by: #212 REQ-STK-021, #60 REQ-SYS-006.

### D4. Confirmation limit after a change

When an accepted help request's task description, time window or estimated duration changes, the helper confirms again within 25% of the time between the change and the start of the task.

Used by: #59 REQ-SYS-005, #141 G-006 (second success criterion).

### D5. Goal success criteria

The success criteria of #42 G-003 and #141 G-006 got measurable targets, consistent with D1, D2 and D4:

- G-003: at least 80% of help requests receive a first offer before the reply limit (D1); at least half of first offers come from helpers whose availability slots cover the time window (D2); fewer than 10% of accepted tasks are cancelled by either side less than 24 hours before the task starts.
- G-006: fewer than 10% of accepted help requests have their task description, time window or estimated duration changed after acceptance; at least 90% of those changed are confirmed again within the limit in D4.

Used by: #42 G-003, #141 G-006.

## 2026-12-08

João Cordeiro added two quality requirements, since no quality requirement came from the elicitation.

### D6. Notification delay limit

Notifications required by #10 REQ-SYS-001, #58 REQ-SYS-004 and #214 REQ-SYS-027 arrive within 1 minute of the triggering event in at least 95% of cases.

Used by: #223 REQ-QLT-022.

### D7. Publishing time limit

At least 9 out of 10 students who have not used the platform publish a help request with its task description, time window and estimated duration within 2 minutes.

Used by: #224 REQ-QLT-023.

## 2026-12-16

Pedro Monteiro's Definition of Ready review of #67 and #71 asked the team to document the closure rule. Daniel Marques applied it the same day ([#67 review](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/67), [#71 review](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/71)).

### D8. Task closure needs a recorded outcome

After an agreed task, the exchange stays open (pending confirmation) until the student seeking help records one of two outcomes: **Completed as agreed** or **Not completed as agreed**. Both students see the outcome. A cancelled task is marked cancelled and needs no outcome. Workshop 2 validated completion history as a reliability signal, but not this rule or these two states.

Used by: #67 REQ-STK-005, #71 REQ-SYS-010.

## 2026-12-19

Alef Keuffer chose the values for two of the team-analysis proposals of [grilling decision 10](../grilling/2026-12-16-requirements-from-srs.md#what-to-add-in-order), which no elicitation finding supports. Review approves or rejects them with their requirements.

### D9. Service availability target and its factors

The platform is available in at least 99% of the minutes of each calendar month of the UPorto academic term (lecture and exam periods). A minute counts as available only when a scripted sign-in, publish, find and offer journey, run once a minute from two outside locations, succeeds from both within 30 seconds. The factors that guarantee it (ISO/IEC/IEEE 29148:2018 §9.6.18b): a backup of all stored data at least every 24 hours, restore from the latest backup within 4 hours, and automatic restart after a process failure within 5 minutes.

Used by: #331 REQ-QLT-031 (level), #332 REQ-QLT-032 (checkpoint), #333 REQ-QLT-033 (recovery), #334 REQ-QLT-034 (restart).

### D10. Supported mobile browsers

Safari on iOS and Chrome on Android, each in its current and previous major version at the time of the test, at a viewport 360 CSS pixels wide.

Used by: #335 REQ-QLT-035 (mobile browsers).

## 2026-12-18

Nádia Silva added three quality requirements under #218 G-011 and #217 G-010, with values João Cordeiro proposed to the team and the team accepted. Review approves or rejects them with their requirements.

### D11. Languages of the core journeys

The core journeys (publishing a help request, finding a help request and offering help, accepting an offer, and finding an active support initiative) are available in Portuguese and English. W-15 (students who come from abroad) does not name the languages.

Used by: #327 REQ-QLT-028.

### D12. Category recognition target

In a test with at least 10 students who have not used the platform, at least 9 out of 10 tell which everyday-help category a task belongs to, or that it is excluded, for each of five sample tasks. W-11 (which tasks count as everyday help) gave no target.

Used by: #328 REQ-QLT-029.

### D13. Initiative search time limit

At least 9 out of 10 students new to UPorto find an active student-association support initiative within 1 minute, without help. W-15 gave no target.

Used by: #329 REQ-QLT-030.

## 2026-12-21

Pedro Monteiro added three quality requirements under #147 G-007 and #148 G-008, with values João Cordeiro proposed to the team and the team accepted. Review approves or rejects them with their requirements.

### D14. Moderation time limit

A designated community moderator reviews each reported request, offer or review and records a decision within 24 hours of the report. W-07 (moderation by community members) gave no time limit.

Used by: #322 REQ-QLT-027.

### D15. No contact details or home addresses in task history and feedback

A student's task history and feedback, which only signed-in UPorto students can see, never show contact details or home addresses. W-02 and W-03 asked for reliability information, not for this limit.

Used by: #323 REQ-QLT-025.

### D16. Who can leave feedback

Only tasks recorded as **Completed as agreed** (D8) can receive feedback, only from their two participating students, and at most once each. W-03 and W-04 left open how feedback works.

Used by: #324 REQ-QLT-026.
