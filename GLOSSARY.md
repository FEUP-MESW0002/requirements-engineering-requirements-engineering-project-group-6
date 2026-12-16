# Requirements elicitation

Language for eliciting requirements for a platform where University of Porto (UPorto) students help each other with everyday tasks.

## Stakeholders

**Student**:
A person currently enrolled at the University of Porto (UPorto), including exchange students. Platform requirements use "student" with this meaning unless a specific faculty is named.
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
A stakeholder requirement that limits how the problem may be solved rather than asking for a function, such as who may take part or what must stay changeable. System or quality requirements refine it.
_Avoid_: Non-functional requirement

**Evidence (of a requirement)**:
The strongest support a requirement's Source gives it, from strongest to weakest: stakeholder statement (a workshop or interview record, or a finding built on records), regulation (a law), unconfirmed (only beliefs or open questions), or team analysis (nothing outside the team). A requirement that cites only its parent takes the parent's evidence.
_Avoid_: Source type, provenance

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
