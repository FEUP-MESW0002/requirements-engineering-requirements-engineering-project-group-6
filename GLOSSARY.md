# Requirements engineering

Language for eliciting and documenting requirements for a platform where University of Porto (UPorto) students help each other with everyday tasks. Documentation terms follow Pohl, *Requirements Engineering* (2010).

## Stakeholders

**Student**:
A person currently enrolled at the University of Porto (UPorto), including exchange students. Platform requirements use "student" with this meaning unless a specific faculty is named. The primary using stakeholder: a student participates reciprocally in the peer-help community — both asking for and offering everyday help — rather than only taking help without contributing or using the platform as a gig marketplace.
_Avoid_: FEUP student (when referring to platform users in general)

**Generic student**:
The core stakeholder since the validation workshop: one student who both requests and offers voluntary help. It replaces the separate stakeholders "student seeking help" and "student providing help", and the compensation-based roles were dropped with G-002 and REQ-STK-004. Inside a single task, "student seeking help" and "student providing help" only say which side a student is on.
_Avoid_: Student seeking help, student providing help (as separate stakeholders), requester, client, worker

**Student academic association**:
A stakeholder such as AEFEUP that promotes voluntary peer solidarity and supports student integration. It does not moderate tasks.

**Moderator / admin**:
A stakeholder who enforces safety, handles inappropriate requests and behaviour, and keeps the task environment trustworthy (G-005, G-008).
_Avoid_: Platform maintainer, DevOps

**Data protection authority**:
A regulatory stakeholder: the authority that supervises how the platform processes students' personal data under the GDPR (in Portugal, the CNPD). Its requirements come from the law, not from elicitation.
_Avoid_: Regulator (on its own), GDPR (as a stakeholder)

**FEUP student (generic)**:
An elicitation-session role, not a stakeholder: a FEUP student who took part in our initial interviews or workshop as themselves, without being assigned the role of seeking or providing help, so their answers didn't assume they already do either.
_Avoid_: Unbiased student, neutral student

**Local service provider**:
A commercial provider of everyday services (such as moving, grocery delivery, or pet sitting) operating outside the platform as an alternative to peer help.

**UPorto administration**:
The university authority responsible for UPorto student enrolment records and institutional IT or authentication services, including UPorto single sign-on.
_Avoid_: FEUP administration

**Course instructor**:
The FEUP MESW0002 teaching staff member who defines course deliverables, rules, and grading criteria for the project.

## Getting help

**Help request**:
What a student seeking help posts: what the task is, when it happens and how long it is expected to take. Before any offer is accepted, the student seeking help can withdraw it.
_Avoid_: Request for help, post, task (the task is the work itself, not the post)

**Task**:
The everyday work a help request asks for, such as carrying boxes or feeding a cat. It happens in the help request's time window.
_Avoid_: Help (on its own), job, gig

**Time window**:
When the task in a help request happens: a start and an end, each with a date and a time. It is the time of the task itself, not a longer period in which the task could happen.
_Avoid_: Date (on its own), period

**Open help request**:
A published help request that the student seeking help has not withdrawn, that has no accepted offer, and whose time window has not started.

**Offer**:
A student providing help saying they will do the task in a help request. The student seeking help accepts or declines it. An offer nobody has answered yet is pending.
_Avoid_: Application, bid

**Cancellation**:
Either side pulling out after an offer has been accepted. Pulling out earlier is withdrawing a help request or not making an offer, not a cancellation.
_Avoid_: Withdrawal (for after acceptance), no-show

## Session records

**Elicitation record**:
The recorders' account of what stakeholders said during a workshop, one numbered record (R1, R2, …) per point. Findings cite it as their source.
_Avoid_: Minutes, workshop notes

**Observer's record**:
The observer's notes from a session: how we asked questions, what we missed, and anything stakeholders said that the recorders didn't capture. It sits beside the transcript or elicitation record, and findings may cite it ("Obs ~09:53"); a reflection is never a source.
_Avoid_: Observer notes, observer's reflection, live notes

**Role-played stakeholder**:
A person playing a stakeholder they are not, as the fellow students who played the student seeking help, the student providing help and AEFEUP in the first elicitation workshop. A person improvises the answers, but they are not the stakeholder's own.
_Avoid_: Simulated stakeholder (on its own)

**AI-simulated stakeholder**:
A chatbot persona answering as a stakeholder, as in Interviews 1 to 3. The team wrote the persona, so its answers are hypotheses.
_Avoid_: Simulated stakeholder (on its own), interviewee

**Finding**:
A conclusion drawn from a session's records, with a **Finding category**, the records it rests on, and a validation status (confirmed, rejected or open). Interview findings are cited F-…; the workshop's candidate findings are cited W-…. A corrected finding gets a new ID, and the old one is rejected.
_Avoid_: Insight, result

**Finding category**:
The kind of statement a **Finding** is, such as a need, a constraint, a requested solution, a conflict, an assumption, an open question or out of scope. An open question or an assumption sets its **Certainty**; an out-of-scope finding is not a source for requirements.
_Avoid_: Type (on its own)

Interview findings (F) and workshop candidate findings (W) share this vocabulary. The F meanings are those in [Tiago's synthesis](docs/11-requirements-elicitation/04-interviews/s3-tiago/05-synthesis.md#categories); the workshop table names its categories in the "Type" column.

| Category | Used by | Meaning | Effect on Evidence |
|---|---|---|---|
| Need | F | A problem or goal the stakeholder actually has, stated without any particular fix. | None |
| Requirement | W | The workshop's name for a need: something a stakeholder needs to achieve or avoid, stated without a particular fix, as in W-02 (judging whether a helper is reliable). | None |
| Requested solution | F, W | A specific fix the stakeholder asks for, such as reviews and ratings. We record it separately so we go back to the need behind it instead of building it as asked. | None |
| Constraint | F | A condition any answer has to live with, like a habit, rule, limit or cost. It isn't something to solve; it limits what will work. | None |
| Conflict | F | Two stakeholders, or two things one stakeholder said, pull in opposite directions and can't both be satisfied as stated. | None |
| Open question | F, W | Something the evidence touches but doesn't settle, usually because we didn't ask or didn't follow up. It needs more elicitation. | Sets **Certainty** to open question, even if the finding is marked confirmed |
| Assumption | W | A statement about the problem that the team takes as true without having checked it, such as a pattern read from the session that bears on a belief, as in W-01. | Sets **Certainty** to assumption |
| Out of scope | W | Something a stakeholder raised that lies outside the [workshop scope](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation#workshop-scope). It is recorded so it isn't lost. | Not a source: a requirement citing it gets a warning |

**Read-back**:
The end of a workshop, where the analyst reads the findings back to the stakeholders to confirm or correct them. A finding counts as confirmed by it only if the record names the read-back as its evidence.
_Avoid_: Summary, recap

## System context

**System vision**:
A short statement of the change the platform should bring about: what should change, not how, stated so that it can be checked once the platform exists.

**System context**:
The part of the platform's environment that matters for defining and understanding its requirements, sorted by the four context facets.
_Avoid_: Environment, domain

**System boundary**:
The line between what belongs to the platform, which we may change, and its context, which we can't.
_Avoid_: Scope

**Context boundary**:
The line between the system context and the irrelevant environment, the part of the world that doesn't affect the platform's requirements.

**Grey zone**:
Context aspects not yet placed on one side of the system boundary or the context boundary.

**Context facet**:
One of four views that sort the system context: subject (what the platform must hold information about), usage (who uses it and how), IT system (the technology it runs on and connects to) and development (how it is built).

## Goals

**Goal**:
A stakeholder's intention for the platform's objectives, properties or use. Goals range from high-level ones, which say why the platform exists, to concrete ones about how a stakeholder uses it.
_Avoid_: Objective, aim

**Goal level**:
How abstract a goal is: product (why the platform exists), system (what the platform achieves for its users) or usage (one concrete intention of a stakeholder using the platform). A sub-goal may stay on its super-goal's level.
_Avoid_: Goal depth

**Sub-goal**:
A goal that makes a more abstract goal, its super-goal, more concrete.
_Avoid_: Child goal

**AND-decomposition**:
Splitting a goal into sub-goals that must all be satisfied for the goal to be satisfied.
_Avoid_: AND-refinement

**OR-decomposition**:
Splitting a goal into sub-goals of which any one is enough to satisfy the goal.
_Avoid_: OR-refinement

**Goal dependency**:
A relationship between two goals other than decomposition: one requires, supports, obstructs, conflicts with, or is equivalent to the other.

## Scenarios

**Scenario**:
A concrete example of a goal being satisfied, or failing to be, told as one sequence of interactions between actors and the platform.
_Avoid_: Use case, user story

**Scenario type**:
A scenario's class on one of the ways scenarios are classified, such as positive or negative, main or exception, instance or type.

**Goal satisfaction**:
Whether a scenario's interactions satisfy the goal it is linked to: positive (they satisfy it), negative allowed (they fail it, and that may happen) or negative forbidden (they fail it, and the system must prevent that).
_Avoid_: Kind

**Variant**:
How a scenario relates to the others for the same goal: the main scenario (the most common way to satisfy it), an alternative scenario, an exception scenario, or `none` (for a negative scenario that is neither an alternative nor an exception, which §10.7 does not classify). Pohl gives this classification no name (§10.7); his own "variant" is an option of a product line's variable aspect (Definition 37-3, p. 743), which this project doesn't use.
_Avoid_: Kind

**Positive scenario**:
A scenario whose interactions satisfy its goal.

**Negative scenario**:
A scenario whose interactions fail to satisfy its goal. It is allowed when the platform must still support it (nobody replies to a request in time) and forbidden when it is a failure the platform must prevent (a seeker is charged for help that never happened).

**Misuse scenario**:
A scenario in which a hostile actor uses the system against the stakeholders' intention. It can be positive or negative, and of any variant.
_Avoid_: Misuse case, abuse case

**Main scenario**:
The normal way of satisfying a goal.

**Alternative scenario**:
A scenario that runs instead of the main scenario, differing in one or more steps or their order, and still satisfies the goal.
_Avoid_: A sequence that fails the goal (that is a negative scenario)

**Exception scenario**:
A scenario that shows how the system reacts to an exceptional event during another scenario, so that the goal is satisfied as far as is still achievable.
_Avoid_: A scenario in which the goal fails (that is a negative scenario)

**Related scenario**:
Another scenario that a scenario names as related to it, for example the main scenario an alternative or exception replaces part of. Both scenarios name each other.
_Avoid_: Branches from

## Requirements

**Requirements artefact**:
A documented goal, scenario or requirement: one of the team's issues made from the goal, scenario or requirement template.
_Avoid_: Ticket

**Area**:
A theme used to tag requirements artefacts, such as availability or payment, as an `area:` label. An artefact may have several.
_Avoid_: Category

**Responsible stakeholder**:
The team member who owns a requirements artefact and keeps it up to date: the template's Author / Responsible field.
_Avoid_: Owner, assignee

**Negotiation status**:
How far the team agrees on a requirements artefact: unknown, conflicting (someone objects to it), in agreement (agreement is still being reached) or agreed. The values are Pohl's, which is why "in agreement" doesn't yet mean settled. The templates have no field for it; an issue's `status:` label tracks its progress instead.
_Avoid_: Approval status

**Using stakeholder**:
A stakeholder role that benefits from a requirements artefact, such as the student seeking help.
_Avoid_: User, beneficiary

**Stakeholder requirement**:
A concrete need of a stakeholder, in their terms ("A student needs ..."), documented as a REQ-STK issue because the requirement template has it. Pohl has no such type and treats a concrete need as a usage-level goal; that difference was template suggestion #145, closed as not planned on 2026-12-23.

**Capability requirement**:
A stakeholder requirement for a function or operation a student needs to solve a problem or reach an objective. Numerical limits on that one function, such as how fast it responds, are part of it.
_Avoid_: Feature

**Constraint requirement**:
A stakeholder requirement that limits how the problem may be solved rather than asking for a function, such as who may take part or what must stay changeable. System or quality requirements refine it.
_Avoid_: Non-functional requirement

**Evidence (of a requirement)**:
The support a goal, scenario or requirement's Source gives it, stated as an **Origin** and a **Certainty**, as in "role-played, confirmed". It is the strongest Origin among the cited statements, then the most settled Certainty within that Origin; an item that cites only its parents takes the strongest parent's evidence. It covers the need, not a value the team chose (**Team decision**).
_Avoid_: Source type, provenance, stakeholder statement (as a grade)

**Origin**:
Who a cited statement comes from, strongest first: a real stakeholder speaking as themselves (such as the **FEUP student (generic)**), a regulation (a law, whose authority is a stakeholder), a standard (a published standard or catalog the team chose to apply, such as OWASP ASVS), a **role-played stakeholder**, an **AI-simulated stakeholder**, or the team (its own beliefs, analysis and **Team decisions**).
_Avoid_: Source (that is the issue field), provenance

**Certainty**:
How settled a cited statement is: confirmed (checked with the people it came from, with a record of the check, such as a **Read-back**), stated (said but not checked), open question (raised but not answered), assumption (taken as true without being said, such as a belief), or rejected (checked and found wrong).
_Avoid_: Status, validation status (those are the issue label and the findings' column)

**Team decision**:
A value or rule the team chose where elicitation gave the need but not the number, such as a reply limit, recorded in a grilling record, ADR or meeting note. A requirement holding one shows "value: team" beside its **Evidence**, because its evidence covers the need but not that value.
_Avoid_: Team analysis (that is a requirement with no outside support at all)

**Software requirement**:
A requirement in the software requirements specification (SRS, ISO/IEC/IEEE 29148 §9.6): what the platform shall do, or how well. It is 29148's term for every requirement this project writes below the stakeholder level. The template splits it into REQ-SYS and REQ-QLT, a split 29148 does not make.
_Avoid_: System requirement (in 29148 that is the SyRS level, which this project does not write)

**System requirement**:
What the platform does to meet a stakeholder requirement ("The system shall ..."), documented as a REQ-SYS issue. In Pohl's terms it is usually a functional requirement. It is the template's name for a software requirement. In ISO/IEC/IEEE 29148 a system requirement belongs to the SyRS, a different level.

**Solution-oriented requirement**:
A requirement that describes the platform as a solution, as opposed to a goal or scenario: a functional requirement, a quality requirement or a constraint.

**Functional requirement**:
A function the platform provides to its users.

**Quality requirement**:
A required quality property of the whole platform or of one of its parts, such as availability, usability or integrity. A REQ-QLT issue documents one. In ISO/IEC/IEEE 29148 it is a software requirement; "Quality (Non-Functional)" there is only an example type for grouping.
_Avoid_: Non-functional requirement

**Constraint**:
An organisational or technological requirement that restricts how the platform is built, such as having to use UPorto single sign-on. The requirement template has no type for it yet.

**Availability (of a student)**:
When a student is free to give or receive help, as in "fits her availability".
_Avoid_: Free time, schedule

**Clause (of a requirement)**:
The ISO/IEC/IEEE 29148 clause a requirement answers, such as §9.6.13 Usability or §9.6.18b Availability, chosen by reading the clause's text. It is how a requirement draft is classified. The template's Type is derived from it when the draft becomes an issue.
_Avoid_: Type (on its own), category, Spec Section (that is the board field)

**Clause misfit**:
A requirement draft that no 29148 clause's text fits. It is recorded as such rather than placed in the nearest section.
_Avoid_: No requirements identified (that is an outline section with nothing to propose)

**Service availability**:
The quality of the platform being up and usable when a student needs it.
_Avoid_: Availability (on its own), uptime

## Requirements quality

**Quality check**:
An agent's check of requirements artefacts against Pohl's documentation rules and quality criteria. It covers what can be judged from the text, and names the criteria it couldn't check, such as whether an artefact is correct or agreed. It isn't validation, which needs stakeholders.
_Avoid_: Health check, validation, audit

**Template suggestion**:
A proposed change to one of the team's issue templates, raised when Pohl needs information the template has no field for, or defines a field differently. The team decides on each one; nobody edits a template because of it alone.
_Avoid_: Template change, template fix
