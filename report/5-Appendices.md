# Appendices {#appendices}

## Traceability matrix {#traceability-matrix}

Each Goal, the Goal it refines, its operational scenarios and stakeholder requirements, and the system and quality requirements derived from each stakeholder requirement. The links come from each issue's `Derives from` and `Goal satisfied` fields and each Goal's `Refined by` list. Items whose parent isn't in the report are listed last, under "—".

<!-- traceability matrix -->

## Process and use of AI {#process-and-use-of-ai}

### Process followed

We first framed the problem and wrote down our beliefs about it. We then ran three interviews with simulated stakeholders and synthesised their findings. An elicitation workshop followed, with fellow students playing our stakeholders. From the findings, each member wrote the goals, stakeholder requirements, scenarios and software requirements of one area as GitHub issues. A validation workshop accepted, changed or rejected the main goals and stakeholder requirements. We later wrote some new requirements, and reworded a few existing ones, in ISO/IEC/IEEE 29148 terms. Each requirement needs approval in an internal review against the Definition of Ready, in which each member reviews another member's area. By 23 December every goal, requirement and scenario that was not rejected had been approved, and together they form baseline v1.0 (BL-01). The [Process](#process) chapter gives the details.

### Use of AI

| Step | Tool | What the AI did |
|---|---|---|
| Interviews I1 and I2 | ChatGPT | Played the simulated stakeholders, following setup prompts written by the team. |
| Interview I3 | AI agents | One agent asked the questions from our interview plan and another filled in the observer's record. |
| Workshops 1 and 2 | None | The stakeholders were fellow students, and the team ran and recorded the sessions. |
| Writing goals, requirements and scenarios | Claude | Drafted goals, requirements and scenarios from the elicitation findings, using project skills that follow the team's templates, Pohl's rules and ISO/IEC/IEEE 29148. |
| Checking requirements | Claude | Checked artefacts for quality, consistency and traceability, and compared them with the Definition of Ready to prepare the internal reviews. |
| Report | Claude | Drafted the prose sections and wrote the scripts that build the report from the issues, publish it to the wiki and produce the PDF. |
| Repository documentation | Claude | Drafted the README, the glossary, the architecture decision records and the records of design discussions. |
| Final presentation | Claude | Drafted the slide deck from our results; the team chose the content and edited it. |

How we controlled the AI output:

- Every AI draft was reviewed and edited by a team member before it became an issue or entered the report.
- A requirement is approved only by a team member other than its author, against the Definition of Ready. By 23 December every item that was not rejected had been approved this way.
- The report build fails if a requirement cites an elicitation ID that is not defined, so the sources the AI cited can be traced.
- Answers from the AI-simulated interviews are treated as hypotheses, not evidence, and the traceability matrix grades them as "AI-simulated".

## Tasks and contributions {#tasks-and-contributions}

| Member | Tasks and responsibilities | Contribution |
|---|---|---|
| João Cordeiro | Observer in Workshop 1. Availability and task-agreement area: G-003, G-006, SCN-001, SCN-008, and the stakeholder, software and quality requirements of both goals except those on cancellation and service availability. Internal review of the needs area and of G-001. Record of the team decisions on requirement values. README, labels, wiki home page and final presentation. | 20% |
| Alef Keuffer | Requirements analyst in Workshop 1. Cancellation, enrolment and access area: REQ-STK-010 and REQ-STK-011, the requirements derived from them, and SCN-007 and SCN-009. Goals G-007 and G-008, split from G-005. Quality requirements for service availability, accessibility and mobile browsers. Report structure and the scripts that generate it and publish it to the wiki. AI skills used to write and check requirements. Splitting and rewording the sign-in and enrolment requirements in ISO/IEC/IEEE 29148 terms. Internal review of the availability and task-agreement area. | 20% |
| Daniel Marques | Recorder in Workshop 1. Compensation area (G-002 and REQ-STK-004, rejected at Workshop 2) and task completion (REQ-STK-005, REQ-SYS-010). Workshop roles and agenda, and the Workshop 2 record and results. Wiki pages of both workshops, and first project presentation. Internal review of the cancellation, enrolment and access area. | 20% |
| Pedro Monteiro | Facilitator in Workshop 1 and author of its agenda. Trust and moderation area: G-005, SCN-005, SCN-006, and the requirements under its sub-goals G-007 and G-008 except REQ-STK-005 and REQ-SYS-010. Issue templates. Internal review of Daniel's requirements. | 20% |
| Nádia Silva | Recorder in Workshop 1. Needs area: G-004, G-010, G-011, their stakeholder, software and quality requirements, and SCN-004 and SCN-010. Stakeholder Interview Lab report. Internal review of Pedro's requirements. The "Process and use of AI" and "Tasks and contributions" appendices, and the assumptions and dependencies of Part II. | 20% |

## Interview records {#interview-records}

The records of the three interviews, I1 to I3, as kept in the repository's [interview folders](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/tree/main/docs/11-requirements-elicitation/04-interviews), which also hold each interview's setup prompt and plan, and the debriefs of I1 and I3. Each record has the transcript, whose messages the findings cite (`I1-M13` is message 13 of I1, `[I3-28]` message 28 of I3), and the observer's record. All three interviewees were simulated, so their answers are hypotheses, not evidence.

<!-- interview records -->
