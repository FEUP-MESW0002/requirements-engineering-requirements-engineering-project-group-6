# Process {#process}

The requirements came out of three steps: interviews with simulated stakeholders, an elicitation workshop (Workshop 1) and a validation workshop (Workshop 2). Each step's findings carry a stable ID, such as `B3` for a belief, `F-I12-02` for an interview finding or `W-04` for a workshop finding, and the goals and requirements cite those IDs as their source. The full elicitation work is in the repository's [elicitation docs](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/tree/main/docs/11-requirements-elicitation), and the workshops are on the wiki's Workshop pages.

## Elicitation

### Framing the problem

We first framed the problem for FEUP, the faculty we study at; the platform now serves every UPorto student. As we first saw it, students at FEUP often have practical everyday tasks, such as moving furniture, grocery runs or pet sitting, that are hard to fit around classes, assignments and internships, and they seem to arrange help informally through friends and messaging groups. We wrote down five beliefs about it, all assumed, none supported by evidence:

- **B1.** Enough students need help.
- **B2.** Enough of them would use a software application to get it.
- **B3.** Enough peers would offer the help as favours.
- **B4.** Enough of the peers who would help would use a software application to do it.
- **B5.** Enough peers would offer the help for small fees.

The first learning goal was to find out whether these beliefs hold.

### Stakeholders

We mapped four stakeholder groups: the student seeking help, the student providing help, the FEUP student association (AEFEUP), and local providers of moving, grocery delivery or pet-sitting services. We interviewed the two sides of a task, the student seeking help and the student providing help. We also interviewed a *FEUP student (generic)*, an elicitation-session role rather than a stakeholder: a student taking part as themselves, so that one interview didn't assume the student already seeks or provides help. At this stage the two sides were separate stakeholders; after Workshop 2 the generic student replaced them.

### Interviews

We ran three interviews, I1 to I3. Each interviewee was simulated: a chatbot playing a persona from a setup prompt we wrote. Their answers are therefore hypotheses to test with real students, not evidence, and no belief moved from assumed to supported.

| ID | Stakeholder | How it ran |
|---|---|---|
| I1 | Student seeking help | A fresh ChatGPT chat, following an interview guide of open questions. |
| I2 | Student providing help | A fresh ChatGPT chat, following a list of topics. The prompt and the opening question were made neutral after the I1 debrief. |
| I3 | FEUP student (generic): Tiago Moreira | 31 Oct 2026. An AI agent asked the questions from our interview plan, and another filled in the observer's record afterwards. |

Every interview set the same practice targets: at least two feedback loops (paraphrase an answer and ask for confirmation), one concrete recent event including an exception, at least two follow-up questions prompted by answers, and no leading or compound questions or early feature proposals. Each transcript has an observer's record of where we met these targets and where we missed them, and I1 and I3 have a debrief. The I1 debrief changed how we ran I2: our first question had listed our own task types, and our prompt had described the platform, which may have led the persona to ask for a "university profile" and reviews.

The transcripts and observer's records are in the appendix, under [Interview records](#interview-records).

### Synthesis

We classified each finding as a need, a requested solution, a constraint, a conflict or an open question, and linked it to the beliefs it bears on and the messages it rests on. Findings `F-I12-01` to `F-I12-06` come from I1 and I2, and `F-I3-01` to `F-I3-05` from I3. The main ones:

- Help was given as a favour, or for reimbursement, never for a fee, in all three interviews (`F-I12-01`, `F-I3-01`). B3 held inside the personas' circles; B5 found no support.
- A vague scope when help is asked for wastes the helper's time (`F-I12-02`), and helpers' variable availability makes same-day help unreliable (`F-I12-03`).
- Trust depends on knowing the person and on the risk of the task: buying groceries is not handing over your keys (`F-I12-04`).
- Students already arrange help through WhatsApp, where everyone is, and open posts get buried (`F-I12-05`, `F-I3-02`).
- The need may be concentrated in students away from their family, such as renters and newcomers (`F-I12-06`, `F-I3-04`).

The revised problem statement: students who need or offer practical help with everyday tasks waste time and meet unreliable availability and mismatched expectations when help is arranged informally and its scope, timing or availability are unclear. Any solution must live with trust that varies with the task's risk, helpers' limited availability, help exchanged mostly as favours, and a free channel everyone already uses.

## Workshop 1

The elicitation workshop took place on 6 Nov 2026 and was planned to last 35 minutes. Students from other groups played our stakeholders: the student seeking help, the student providing help and AEFEUP played those roles from their own experience as students, and a FEUP student (generic) answered as themselves. Because they were playing roles, their findings were candidates until validated.

**Focus.** How a student who needs help and a peer who could help agree on the task: what it involves, when it happens, what happens if plans change, and what, if anything, is given in return. This joined the three most connected interview findings (`F-I12-01`, `F-I12-02`, `F-I12-03`). User interface design, payment processing, identity verification, marketing, liability and tasks outside everyday errands, such as tutoring, were out of scope.

**Roles.** Pedro Monteiro facilitated, Alef Keuffer was the requirements analyst, Nádia Silva and Daniel Marques recorded, and João Cordeiro observed.

**Agenda.** After a short opening, three blocks of questions for each stakeholder, on agreeing a task's scope and timing, on cancellations and exceptions, and on compensation and favours, then a read-back in which the stakeholders confirmed, corrected or rejected each finding.

**Results.** The recorders wrote an elicitation record of twelve points (`R1` to `R12`) and the observer an observer's record. From both we drew sixteen candidate findings, `W-01` to `W-16`, each with a type and a validation status. Among them:

- Students find help through friends, and struggled to recall recent help, which questions B1 and B3 (`W-01`, an assumption).
- For tasks in someone's home or with their belongings, the seeker needs to judge whether a helper is reliable (`W-02`, a requirement). Reviews and ratings for both sides were requested as the solution (`W-03`).
- Whether a favour should be rated stayed open: the provider found ratings fitting for paid help, not for favours (`W-04`). So did whether help should be a favour, paid or earned as points (`W-05`).
- Filters against illegal or inappropriate requests, with moderation by the FEUP community (`W-07`), and priority for asking for help over advertising it (`W-08`), were requested.
- Transport to FEUP and promoting tutoring were out of scope (`W-13`, `W-14`). Six questions, such as how a helper shows when they are free (`W-09`), were left open because the read-back ran out of time.

**What we learned.** Giving each stakeholder time to think, and putting one stakeholder's concern to another, worked: it surfaced the open question of whether favours should be rated (`W-04`). Introducing the topic to each stakeholder in turn took about half the session, so cancellations and compensation got less time than planned. Examples we gave in questions (groceries, pet sitting) may have shaped the answers, and vague words such as "safety" and "high price" went unexplored. The workshop's findings became the source of the first goals, requirements and scenarios, baseline v0.1.

## Workshop 2

The validation workshop put our candidate goals and stakeholder requirements to the same four stakeholder roles, again played by students from other groups. Its focus was the open questions and conflicts from Workshop 1: a task's scope and clarity, mutual expectations, trust and ratings, and favours versus paid help. Each item was accepted, modified or rejected, with a reason.

| Item | Statement | Outcome |
|---|---|---|
| `G-002` | Students can request help in exchange for compensation | Rejected: it moves the focus away from voluntary peer solidarity |
| `G-003` | Students get timely help from a helper who is free at that time | Accepted |
| `G-005` | Students can trust peers and interact in a safe, appropriate task environment | Accepted |
| `REQ-STK-001` | A student who asks for help needs to know in time when nobody has offered to help | Accepted |
| `REQ-STK-002` | Seeker and helper need to know what a task involves and when before committing | Accepted |
| `REQ-STK-004` | Students need to agree on compensation before accepting help | Rejected, with `G-002` |
| `REQ-STK-008` | Students need to assess a peer's reliability before committing to a task | Accepted |

The outcomes changed the stakeholder model and the scope:

- The **generic student**, one student who both asks for and offers voluntary help, replaced the student seeking help and the student providing help as stakeholders. Inside a single task, those names now only say which side a student is on.
- The **student academic association**, such as AEFEUP, promotes voluntary peer solidarity and supports student integration. It does not moderate tasks.
- **Moderator / admin** was added as a stakeholder who enforces safety, handles inappropriate requests and behaviour, and keeps the task environment trustworthy (`G-005`, `G-008`).
- Compensation was dropped: the platform supports voluntary help only, so it neither negotiates fees nor needs separate rating rules for paid tasks.

A workshop outcome is not an approval. Each item's status is kept on its issue, as described next, and Parts I and II show it.

## Requirements management

We manage the requirements with GitHub, following the course's guide to lean requirements management [@leanrmgithub].

### Issues

Every goal, stakeholder requirement, system requirement, quality requirement and scenario is a GitHub issue, created from an issue form for its type. As the guide recommends, the issue description is the single source of truth for the item's latest agreed content [@leanrmgithub, sec. 6], and the wiki's index pages and this report follow it.

- **IDs.** The title starts with the item's ID, as the guide recommends [@leanrmgithub, sec. 2]: `G-<NNN>` for a goal, `REQ-STK-<NNN>`, `REQ-SYS-<NNN>` and `REQ-QLT-<NNN>` for stakeholder, system and quality requirements, and `SCN-<NNN>` for a scenario. Requirements are numbered separately per type, and an ID is never reused.
- **Labels.** Each issue has a `type:*` label, a `status:*` label (`proposed`, `analyzed`, `in-validation`, `approved` or `rejected`), and, where set, a `priority:*` and an `area:*` label, from the guide's labelling scheme [@leanrmgithub, sec. 3].
- **Traceability.** A system or quality requirement names the stakeholder requirements it derives from. It may derive from several, or from none when it traces straight to the stakeholder need in its Source [@iso29148, sec. 6.4.3.5, pp. 40–41]. A stakeholder requirement names the goal it derives from, if any; it need not sit under a goal. A scenario names the goal it satisfies. Each item is a sub-issue of the first parent it lists, since GitHub gives a sub-issue only one parent. A goal refined into sub-goals lists them. The [traceability matrix](#traceability-matrix) in the appendix is generated from these links.
- **Changelog.** Each issue keeps a changelog table, one row per change, with the version of the change.
- **Rejection.** A rejected item stays open, labelled `status:rejected`, so its history and links are kept. Items are never closed to mark work done.

### The board

Every item is on the board [Group 6: requirements](https://github.com/orgs/FEUP-MESW0002/projects/24) (GitHub Project 24), whose fields are:

- **Status:** Proposed, Analyzed, In validation, Approved or Rejected, matching the `status:*` label.
- **Kind:** Goal, Requirement, Scenario or Task.
- **Source:** the elicitation IDs the item comes from, such as `W-12, F-I12-03`, the only way a stakeholder enters a Source; a regulation, such as `GDPR Art. 17`, since a regulatory authority is a stakeholder [@iso29148, sec. 5.2.2, p. 10]; a standard or catalog, such as OWASP ASVS, whose derived requirements ISO/IEC/IEEE 29148 gives a section of their own [@iso29148, sec. 9.6.17, p. 73]; or `Team analysis` for an item with no elicitation evidence. A team-analysis or standard item gives a Rationale [@iso29148, sec. 6.4.3.3, p. 37], which for a standard says why we adopt it, and review approves or rejects it.
- **Validator:** the team member who reviews the item.
- **Spec Section:** the section of Part I or Part II that is the item's home. Goals, stakeholder requirements and scenarios belong to the StRS, and system and quality requirements to the SRS.

### Baselines

Each GitHub milestone (v0.1, v0.2, …) is a baseline. An issue's milestone is the newest baseline it changed in, the version in the newest row of its changelog. The guide suggests versioning requirements by tagging baselines and linking the issues they include [@leanrmgithub, sec. 5]; milestones give us that link. Each delivered version of this report is a `delivery-*` tag of the repository, whose version the title page prints. Version v1.0, the baseline after validation (the validation workshop and the internal review), is recorded in issue [BL-01](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/344) and delivered as the `delivery-final` tag.

### Definition of Ready and Done

No further validation with stakeholders is planned, so requirements are approved by an internal team review. The team member set as the item's validator, who must not be its author or assignee, checks it against the Definition of Ready, comments on the issue, and adds the approval to its changelog. Only the validator moves an item to Approved or Rejected. The usual status flow is Proposed, In validation, Approved.

We use the guide's quality gates [@leanrmgithub, sec. 10]. A requirement is **ready** when:

- its unique ID and type are set, and its title and statement are clear;
- its acceptance criteria are present and testable;
- its rationale and source are captured;
- its upstream links (goal or scenario) are identified or justified;
- it has a priority and an owner.

A requirement is **done** when it is implemented and verified, with the test or validation evidence linked; its traceability is complete, upstream and downstream; the documentation (wiki and specifications) is updated; and it is approved by the designated stakeholders, with `status:done`. The project specifies the platform but doesn't build it, so no requirement is implemented, and the board's Status field has no Done option.
