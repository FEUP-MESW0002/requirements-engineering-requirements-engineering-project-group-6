# Requirements engineering

Language for eliciting and documenting requirements for a platform where FEUP students help each other with everyday tasks. Documentation terms follow Pohl, *Requirements Engineering* (2010).

## Stakeholders

**Student seeking help**:
A stakeholder role: the student who needs an everyday task done and asks a peer for it.
_Avoid_: Requester, client

**Student providing help**:
A stakeholder role: the student who does the task for a peer.
_Avoid_: Worker

**FEUP student (generic)**:
A FEUP student who takes part as themselves and is not given the role of seeking or providing help, so their answers don't assume that students already do either.
_Avoid_: Unbiased student, neutral student

## Getting help

**Help request**:
What a student seeking help posts: what the task is, when it happens and how long it is expected to take. Before any offer is accepted, the student seeking help can withdraw it.
_Avoid_: Request for help, post, task (the task is the work itself, not the post)

**Offer**:
A student providing help saying they will do the task in a help request. The student seeking help accepts or declines it.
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

**Positive scenario**:
A scenario whose interactions satisfy its goal.

**Negative scenario**:
A scenario whose interactions fail to satisfy its goal. It is allowed when the platform must still support it (nobody replies to a request in time) and forbidden when it is a failure the platform must prevent (a seeker is charged for help that never happened).

**Misuse scenario**:
A scenario in which a hostile actor uses the platform against the stakeholders' intentions.
_Avoid_: Misuse case, abuse case

**Main scenario**:
The normal way of satisfying a goal.

**Alternative scenario**:
Another way of satisfying the same goal as a main scenario.

**Exception scenario**:
How the platform reacts to an exceptional event so that it doesn't fail.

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
A concrete need of a stakeholder, in their terms ("A student needs ..."), documented as a REQ-STK issue because the requirement template has it. Pohl has no such type and treats a concrete need as a usage-level goal; that difference is a template suggestion still to be raised.

**System requirement**:
What the platform does to meet a stakeholder requirement ("The system shall ..."), documented as a REQ-SYS issue. In Pohl's terms it is usually a functional requirement.

**Solution-oriented requirement**:
A requirement that describes the platform as a solution, as opposed to a goal or scenario: a functional requirement, a quality requirement or a constraint.

**Functional requirement**:
A function the platform provides to its users.

**Quality requirement**:
A required quality property of the whole platform or of one of its parts, such as availability, usability or integrity. A REQ-QLT issue documents one.
_Avoid_: Non-functional requirement

**Constraint**:
An organisational or technological requirement that restricts how the platform is built, such as having to use FEUP's single sign-on. The requirement template has no type for it yet.

## Requirements quality

**Quality check**:
An agent's check of requirements artefacts against Pohl's documentation rules and quality criteria. It covers what can be judged from the text, and names the criteria it couldn't check, such as whether an artefact is correct or agreed. It isn't validation, which needs stakeholders.
_Avoid_: Health check, validation, audit

**Template suggestion**:
A proposed change to one of the team's issue templates, raised when Pohl needs information the template has no field for, or defines a field differently. The team decides on each one; nobody edits a template because of it alone.
_Avoid_: Template change, template fix
