# Part I: Stakeholder Requirements Specification (StRS) {#part-i-stakeholder-requirements-specification-strs}

<!-- Outline: ISO/IEC/IEEE 29148:2018 Figure 6, as in the strs-generator template. Each `items:` marker is replaced at build time by the open issues whose Project 24 `Spec Section` is that option, each showing its statement; add `| show: <parts>` (or `| show: all`) to choose the parts, listed by `python3 scripts/report-items.py --parts`. See report/README.md. -->

## Introduction

### Stakeholder purpose

Students of the University of Porto (UPorto) have everyday practical tasks, such as moving furniture, a grocery run or looking after a pet, that are hard to fit around classes, assignments and internships. Today they arrange help through friends and WhatsApp groups. The [Process](#process) found three problems with that: a request's scope and timing are often unclear, a helper's availability is hard to count on, and a student without friends nearby, such as a newcomer, has nobody to ask.

The platform is meant to help the UPorto student community help itself. Students ask for and offer help with everyday tasks as voluntary peer help, with clear expectations on both sides, and students new to UPorto are not left out. The student academic associations, such as AEFEUP, want this kind of peer solidarity and integration, and the platform gives them a place to point students to their support initiatives.

### Stakeholder scope

The domain is **voluntary peer help between UPorto students with everyday practical tasks**.

It includes asking for help with a task, offering to help, agreeing what the task involves and when it happens, carrying it out and confirming it, cancelling, judging whether a peer is reliable, reporting and moderating inappropriate content, and finding student-association support initiatives.

It leaves out:

- payment of any kind, since help is voluntary (`G-002` and `REQ-STK-004` were rejected at Workshop 2, see [Process](#process));
- tutoring and other academic help, and transport to the faculty (`W-13`, `W-14`);
- paid local services, such as removal companies or pet sitters, which stay an alternative outside the platform;
- the tasks themselves, which happen in person, off the platform.

The system supports the arranging of help, not the help. It assumes that every participant is a current UPorto student, identified by the university's single sign-on, and that the task is done face to face.

### Overview

The domain has four parts:

- **Students** take both sides: in one task a student seeks help, in another the same student provides it. Only students ask for and offer help.
- **Moderators / admins** keep requests and offers legal and appropriate, acting on what the system blocks and what students report.
- **Student academic associations**, such as AEFEUP, run support and integration initiatives that the platform lists.
- **External entities:** UPorto, whose single sign-on and enrolment records decide who may take part; the messaging groups students already use, which remain an alternative; and paid local services, out of scope.

Students exchange requests, offers, agreements, cancellations and feedback through the platform. Moderators see reported and blocked content. Associations supply the initiatives students see. UPorto supplies identity and enrolment status.

### Definitions

The terms used in this report, such as *student*, *generic student*, *moderator / admin*, *capability requirement*, *constraint requirement*, *service availability* and the scenario terms (*goal satisfaction*, *variant*, *misuse scenario*), have the meanings given in the project's [glossary](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/GLOSSARY.md). The acronyms are:

| Acronym | Meaning |
|---|---|
| AEFEUP | Associação de Estudantes da Faculdade de Engenharia da Universidade do Porto, the FEUP student association |
| FEUP | Faculty of Engineering of the University of Porto |
| SRS | Software requirements specification (Part II) |
| StRS | Stakeholder requirements specification (this part) |
| SyRS | System requirements specification, not produced (see Part II) |
| UPorto | University of Porto |

### Stakeholders

| Stakeholder | Relation to the system |
|---|---|
| Generic student | Uses the system to ask for help and to offer it, on one side of each task. The core stakeholder since Workshop 2. Includes exchange students and students new to UPorto. |
| Moderator / admin | Operates the system: enforces safety, handles inappropriate requests and behaviour, and keeps the task environment trustworthy. |
| Student academic association | Promotes voluntary peer solidarity and supports student integration; its support initiatives are listed on the platform. It does not moderate tasks. |

Two groups from the first stakeholder map are not stakeholders of the system. The student seeking help and the student providing help became sides of a task within the generic student. Local service providers were mapped but never consulted, and with payment out of scope no requirement concerns them.

## References

- ISO/IEC/IEEE 29148:2018, whose example StRS outline this part follows [@iso29148, fig. 6, p. 53].
- [Part II](#part-ii-software-requirements-specification-srs), the SRS, which refines the stakeholder requirements into system and quality requirements.
- The project's [glossary](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/GLOSSARY.md) and [elicitation docs](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/tree/main/docs/11-requirements-elicitation), which hold the beliefs and findings the items cite as their source.
- The issues on the [requirements board](https://github.com/orgs/FEUP-MESW0002/projects/24), each item's single source of truth.

## Business management requirements

### Business environment

- **The university.** UPorto has many faculties, and its students include exchange students and students who enrol late. The interviews and Workshop 1 suggested that the need for help is greatest among renters and newcomers (`F-I12-06`, `F-I3-04`, `W-15`).
- **Existing channels.** Students already arrange help through WhatsApp, a free channel where everyone already is (`F-I12-05`). A new platform competes with it for attention.
- **Culture of favours.** Help is given as a favour or for reimbursement, not for a fee (`F-I12-01`, `F-I3-01`), and trust depends on knowing the person and on the risk of the task (`F-I12-04`).
- **Laws and social responsibility.** Requests and offers must stay legal and appropriate (`G-008`). The platform handles students' personal data, so EU data protection law applies; no requirement addresses it yet.
- **Technology base.** UPorto runs a single sign-on for its students, which the platform relies on to tell who is enrolled.

### Mission, goals and objectives

<!-- items: StRS: Mission, goals & objectives -->

### Business model

The platform has no business model in the commercial sense. Students give help voluntarily, and nobody pays or is paid: the platform neither sets nor negotiates fees, and has no revenue. Its users are UPorto students only, across all faculties. It reaches them through the student academic associations, which can point students to the platform and use it to list their own support initiatives. Who would fund, host and run the platform was not elicited.

### Information environment

- **Project portfolio:** no other system pursues the same goals.
- **Long-term system plan:** the platform builds on UPorto's single sign-on rather than keeping its own accounts (`REQ-SYS-025`).
- **Organization data:** a student's enrolment status comes from UPorto, and the platform must follow it, so that access ends when enrolment ends (`REQ-SYS-028`, `REQ-QLT-024`). No other shared data was identified.

## System operational requirements

### System processes

The system supports these processes. Each names the operational scenarios that show it and the policies and rules (in the next subsection) that govern it.

1. **Ask for help.** A student publishes a help request saying what the task involves, when, and for how long, in a category of everyday help (`REQ-STK-006`). Scenarios `SCN-004`, `SCN-006`.
2. **Find and offer help.** A student who is free, or willing to do that kind of task, finds the request and offers to help. Scenarios `SCN-001`, `SCN-004`, `SCN-010`.
3. **Agree the task.** The two sides agree the task's details before the helper commits. Scenario `SCN-008`.
4. **Cancel.** Either side cancels, the other is told, and a request whose helper cancelled is open again. Scenarios `SCN-007`, `SCN-009`.
5. **Complete and give feedback.** Both sides confirm the help was given, and may leave feedback that later helps others judge a peer's reliability. Scenario `SCN-005`.
6. **Moderate.** The system blocks illegal or inappropriate requests and offers, and students report what gets through (`REQ-STK-009`). Scenario `SCN-006`.
7. **Find support initiatives.** A student new to UPorto finds the active initiatives of the student associations. Scenario `SCN-010`.

Every process is open only to students currently enrolled at UPorto (`REQ-STK-011`).

### System operational policies and rules

<!-- items: StRS: Operational policies & rules -->

### System operational constraints

<!-- items: StRS: Operational constraints -->

No operational constraint was elicited beyond the policies and rules above.

### System operational modes and states

The platform has one mode of operation. No peak, degraded or maintenance mode was elicited.

Each task has a status, set out in Part II (`REQ-SYS-010`): proposed, while no helper has been accepted; in progress, once a helper is accepted; and then completed or not completed, depending on whether the help was given as agreed. A task whose helper cancels goes back to waiting for a helper (`SCN-007`).

### System operational quality

<!-- items: StRS: Operational quality -->

No stakeholder quality requirement was elicited; the quality requirements derived from the stakeholder needs are in Part II.

## User requirements

### Context of use

The users are UPorto students, arranging help around classes, assignments and internships. A task is usually small and local, such as a grocery run or moving a few boxes, needed within days and sometimes the same day, and done in person, often in the home of the student seeking help. Both sides have limited and changing availability. The two sides may not know each other, and how far they trust a stranger depends on what the task puts at risk. A student new to UPorto may have no local contacts at all. The devices and places from which students use the platform were not elicited.

<!-- items: StRS: User requirements -->

## Detailed life-cycle concepts of the proposed system

### Operational concept

- **Policies and constraints.** Only current UPorto students take part, help is voluntary, and only everyday tasks are eligible; illegal and inappropriate content is blocked or removed. These are the policies and rules above.
- **The proposed system.** A shared place where a student publishes a help request with its task, time and duration; students who are free or willing see it, offer to help, and agree the details; both sides are told of changes and cancellations; and after the task both confirm it and may leave feedback.
- **Modes of operation.** One normal mode, as described under the system operational modes and states above.
- **User classes and other personnel.** Generic students, on either side of a task; moderators / admins; and the student academic associations, which supply their initiatives.
- **Support environment.** UPorto's single sign-on and enrolment records. Who hosts and maintains the platform was not elicited.

### Operational scenarios

<!-- items: StRS: Operational scenarios -->

### Acquisition concept

The project specifies the platform but does not build it. No acquirer was identified: whether UPorto, a student association or another party would commission and build it is open.

### Deployment concept

Not elicited. Since students sign in with UPorto's single sign-on (`REQ-SYS-025`), deploying the platform needs UPorto's agreement to connect it.

### Support concept

Moderators / admins handle reported and blocked content (`G-008`). Who answers students' questions, fixes faults and keeps the list of support initiatives current was not elicited.

### Retirement concept

Not elicited. How long the platform keeps students' requests, feedback and history, and what happens to them when it is retired, is open.

## Project constraints

- **Specification only.** The project is a requirements engineering course project, so it ends with this specification; nothing is built, and no requirement is implemented or verified against running software.
- **Schedule.** The work follows the course's semester and its delivery dates; each delivery is a tagged version of this report.
- **People and cost.** A team of five students, with no budget.
- **Stakeholder access.** Stakeholders were simulated by chatbots (interviews) or played by students from other groups (workshops), so the findings are hypotheses to test with real students. Requirements are approved by an internal team review, as described in the [Process](#process).
