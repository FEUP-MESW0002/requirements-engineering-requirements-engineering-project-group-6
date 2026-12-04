# Requirements elicitation

Language for eliciting requirements for a platform where University of Porto (UPorto) students help each other with everyday tasks.

## Stakeholders

**Student**:
A person currently enrolled at the University of Porto (UPorto), including exchange students. Platform requirements use "student" with this meaning unless a specific faculty is named.
_Avoid_: FEUP student (when referring to platform users in general)

**Student seeking help**:
A stakeholder role: the student who needs an everyday task done and asks a peer for it.
_Avoid_: Requester, client

**Student providing help**:
A stakeholder role: the student who does the task for a peer.
_Avoid_: Worker

**FEUP student (generic)**:
An elicitation-session role: a FEUP student who took part in our initial interviews or workshop as themselves, without being assigned the role of seeking or providing help, so their answers didn't assume they already do either.
_Avoid_: Unbiased student, neutral student

**Platform maintainer**:
A stakeholder role: a member of the development and operations team responsible for deploying, operating, and maintaining the platform.
_Avoid_: DevOps, admin, operator (on its own)

## Session records

**Elicitation record**:
The recorders' account of what stakeholders said during a workshop, one numbered record (R1, R2, …) per point. Findings cite it as their source.
_Avoid_: Minutes, workshop notes

**Observer's record**:
The observer's notes from a session: how we asked questions, what we missed, and anything stakeholders said that the recorders didn't capture. It sits beside the transcript or elicitation record, and findings may cite it ("Obs ~09:53"); a reflection is never a source.
_Avoid_: Observer notes, observer's reflection, live notes

## Requirements

**Capability requirement**:
A stakeholder requirement for a function or operation a student needs to solve a problem or reach an objective. Numerical limits on that one function, such as how fast it responds, are part of it.
_Avoid_: Feature

**Constraint requirement**:
A stakeholder requirement that limits how the problem may be solved rather than asking for a function, such as who may take part or what must stay changeable. Quality requirements refine it.
_Avoid_: Non-functional requirement

**Availability (of a student)**:
When a student is free to give or receive help, as in "fits her availability".
_Avoid_: Free time, schedule

**Service availability**:
The quality of the platform being up and usable when a student needs it.
_Avoid_: Availability (on its own), uptime

## Scenarios

**Goal satisfaction**:
Whether a scenario's interactions satisfy the goal it is linked to: positive (they satisfy it), negative allowed (they fail it, and that may happen) or negative forbidden (they fail it, and the system must prevent that).
_Avoid_: Kind

**Variant**:
How a scenario relates to the others for the same goal: the main scenario (the most common way to satisfy it), an alternative scenario, an exception scenario, or `none` (for a negative scenario that is neither an alternative nor an exception, which §10.7 does not classify). Pohl gives this classification no name (§10.7); his own "variant" is an option of a product line's variable aspect (Definition 37-3, p. 743), which this project doesn't use.
_Avoid_: Kind

**Alternative scenario**:
A scenario that runs instead of the main scenario, differing in one or more steps or their order, and still satisfies the goal.
_Avoid_: A sequence that fails the goal (that is a negative scenario)

**Related scenario**:
Another scenario that a scenario names as related to it, for example the main scenario an alternative or exception replaces part of. Both scenarios name each other.
_Avoid_: Branches from

**Exception scenario**:
A scenario that shows how the system reacts to an exceptional event during another scenario, so that the goal is satisfied as far as is still achievable.
_Avoid_: A scenario in which the goal fails (that is a negative scenario)

**Misuse scenario**:
A scenario in which a hostile actor uses the system against the stakeholders' intention. It can be positive or negative, and of any variant.
_Avoid_: Abuse case
