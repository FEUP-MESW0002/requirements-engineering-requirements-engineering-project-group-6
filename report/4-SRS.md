# Part II: Software Requirements Specification (SRS) {#part-ii-software-requirements-specification-srs}

<!-- Outline: ISO/IEC/IEEE 29148:2018 Figure 8, as in the srs-generator template. Each `items:` marker is replaced at build time by the open issues whose Project 24 `Spec Section` is that option, each showing its statement; add `| show: <parts>` (or `| show: all`) to choose the parts, listed by `python3 scripts/report-items.py --parts`. See report/README.md. -->

## Introduction

### Purpose

This part specifies the software of the Local Service & Errand Helper Network: what it must do, and how well, so that the stakeholder requirements of [Part I](#part-i-stakeholder-requirements-specification-strs) are met. It is the basis for designing and verifying the software.

There is no system requirements specification (SyRS): the standard notes one would typically state the interfaces between a larger system and its software [@iso29148, sec. 8.5.1, p. 56], but the platform is software only, so a SyRS would repeat this SRS.

### Scope

The software product is the **Local Service & Errand Helper Network**, a platform for UPorto students. It lets a student publish a help request for an everyday task, lets other students find requests that fit their availability and the kinds of task they are willing to do, and supports offering help, agreeing the task, cancelling, confirming completion and leaving feedback. It admits only students currently enrolled at UPorto, blocks illegal and inappropriate content, and lists the active support initiatives of the student associations.

Its application is voluntary peer help: students get timely help from a peer who is free (`G-003`), agree what a task involves before committing (`G-006`), can judge whether a peer is reliable (`G-007`), and deal only with legal and appropriate requests (`G-008`) in an environment they can trust (`G-005`); and students new to UPorto are not left out (`G-004`, `G-011`). Together these serve `G-001`, in Part I.

### Product overview

#### Product perspective

The platform is a new, self-contained product. It replaces no existing system; students now arrange help in WhatsApp groups, which stay available to them. It is not part of a larger system, so no system specification allocates requirements to it.

It depends on two UPorto services: the single sign-on, through which every user signs in (`REQ-SYS-025`), and the record of who is currently enrolled (`REQ-SYS-028`, `REQ-QLT-024`). It notifies students of new requests, offers, changes and cancellations; the channel for those notifications is not yet specified. The hardware and communications interfaces, the memory limits and the site adaptation are not yet specified, and no interface requirement exists yet.

**User interfaces.** Students and moderators use the platform through web pages in a browser, mostly on their phones. A student signs in on UPorto's single sign-on page and then uses the platform's pages to publish help requests, browse and filter open help requests, offer help, agree, cancel and confirm tasks, and leave feedback. Moderators use pages for blocked and reported content. The pages follow one set of rules for how they are built and operated: WCAG 2.1 Level AA, which a usability requirement makes binding (`REQ-QLT-036`). The core journeys are offered in Portuguese and English (`REQ-QLT-028`). The layout and visual style of the pages are not yet specified.

**Software interfaces.** The platform needs no software on the student's device other than a web browser. It requires the following software products, with no mnemonic or specification number:

| Name | Version | Source |
|---|---|---|
| Safari on iOS | current and previous major version | Apple |
| Chrome on Android | current and previous major version | Google |

29148 notes that it is "rarely feasible to require a specific version" of such software [@iso29148, sec. 9.6.4, p. 69], so versions are counted back from the current one. Each browser displays the platform's pages and passes the student's input back to the platform. The interface is web content (HTML, CSS and JavaScript) as each browser's maker documents it. A portability requirement makes the browsers binding (`REQ-QLT-035`).

#### Product functions

The software's major functions, with the operational scenarios of Part I that show them:

- **Help requests:** publish a request with its category, description, time window and duration, and reject one that lacks them (`SCN-004`, `SCN-008`).
- **Matching:** store each helper's weekly availability, list first the requests that fit it, filter by category or by the "New to UPorto" indicator, and notify helpers whose availability covers a new request (`SCN-001`, `SCN-004`, `SCN-010`).
- **Offers and agreement:** track each offer's state, notify the helper when it changes, and ask the helper to confirm again when an accepted request changes (`SCN-008`).
- **Cancellation:** tell the other side at once, and reopen a request whose helper cancelled (`SCN-007`, `SCN-009`).
- **Timeliness:** warn the student seeking help when a request still has no offer halfway to the task (`SCN-001`).
- **Completion:** record whether each task was completed (`SCN-005`).
- **Moderation:** block illegal or inappropriate requests and offers (`SCN-006`).
- **Access:** sign in through UPorto's single sign-on, and admit only students currently enrolled.
- **Support initiatives:** show students the student associations' active initiatives (`SCN-010`).

#### User characteristics

- **Generic students** are UPorto students of any faculty and year, including exchange students. They use the platform occasionally, around a busy timetable, and some use it for the first time with nobody to show them how; hence a usability requirement on how fast a first-time student publishes a request (`REQ-QLT-023`). Students new to UPorto may know nobody locally, hence the "New to UPorto" indicator.
- **Moderators / admins** act on blocked and reported content; their training and number were not elicited.

#### Limitations

- **Regulation:** the software handles students' personal data, so EU data protection law applies, although no requirement addresses it yet; and it must keep illegal content off the platform.
- **Interfaces to other applications:** sign-in and enrolment status depend on UPorto's services, whose protocol for this application is not yet confirmed.
- **Safety and security:** tasks happen in person, sometimes in a student's home, so whom a student meets matters; this is why only enrolled students take part and why reliability can be judged before committing.
- **Criticality:** the application is not safety-critical: when it fails, students fall back on the channels they use today.

#### Assumptions and dependencies

If any of these changes, the requirements that depend on it must be reviewed.

- UPorto agrees to connect the platform to its single sign-on (`REQ-SYS-025`).
- UPorto tells the platform who is currently enrolled and when an enrolment ends (`REQ-SYS-028`, `REQ-QLT-024`).
- Enough community moderators are available to decide on reports within the moderation time limit (`REQ-QLT-027`).
- Student associations supply their support initiatives, and a moderator keeps the active ones up to date (`REQ-SYS-012`, `REQ-QLT-030`).
- Tasks are carried out in person, outside the platform.
- The needs come from simulated and role-played stakeholders, so real students may change them.

### Definitions

The definitions and acronyms of [Part I](#part-i-stakeholder-requirements-specification-strs) apply. As there, *service availability* is the platform being up and usable when a student needs it, and *availability* alone is when a student is free to give or receive help.

## References

- ISO/IEC/IEEE 29148:2018, whose example SRS outline this part follows [@iso29148, fig. 8, p. 56].
- [Part I](#part-i-stakeholder-requirements-specification-strs), the StRS, whose stakeholder requirements each system and quality requirement derives from.
- The issues on the [requirements board](https://github.com/orgs/FEUP-MESW0002/projects/24), each item's single source of truth.

## Requirements

### Functions

<!-- items: SRS: Functions -->

### Performance requirements

<!-- items: SRS: Performance -->

### Usability requirements

<!-- items: SRS: Usability -->

### Interface requirements

<!-- items: SRS: Interface requirements -->

No interface requirement has been specified yet. The interfaces known so far are described under Product perspective.

### Logical database requirements

<!-- items: SRS: Logical database -->

### Design constraints

<!-- items: SRS: Design constraints -->

No design constraint was elicited beyond sign-in through UPorto single sign-on, which is specified under Security (`REQ-SYS-025`).

### Standards compliance

<!-- items: SRS: Standards compliance -->

The one standard made binding so far, WCAG 2.1 Level AA, is specified under Usability requirements (`REQ-QLT-036`). EU data protection law applies (see Limitations), but no requirement addresses it.

### Software system attributes

#### Reliability

<!-- items: SRS: Software system attributes / Reliability -->

No reliability requirement was elicited.

#### Service availability

<!-- items: SRS: Software system attributes / Service availability -->

#### Security

<!-- items: SRS: Software system attributes / Security -->

#### Maintainability

<!-- items: SRS: Software system attributes / Maintainability -->

No maintainability requirement was elicited.

#### Portability

<!-- items: SRS: Software system attributes / Portability -->

#### Other attributes

<!-- items: SRS: Software system attributes / Other -->

No other attribute was elicited.

### Supporting information

The background to these requirements, the problem they address and the elicitation they came from, is in the [Process](#process), in Part I and in the [interview records](#interview-records). That information explains the requirements but is not part of them; only the system and quality requirements in this part are.

## Verification

Each system and quality requirement states its acceptance criteria on its issue, and these are the conditions for verifying it. The intended method is test for functions, and measurement of the stated limit for performance and usability requirements, such as the notification delay (`REQ-QLT-022`) or a first-time student's publishing time (`REQ-QLT-023`). A requirement is done only once its verification evidence is linked, as the Definition of Done in the [Process](#process) requires. The platform is not built in this project, so no requirement has been verified yet.
