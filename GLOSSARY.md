# Requirements elicitation

Language for eliciting requirements for a platform where FEUP students help each other with everyday tasks.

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

## Session records

**Elicitation record**:
The recorders' account of what stakeholders said during a workshop, one numbered record (R1, R2, …) per point. Findings cite it as their source.
_Avoid_: Minutes, workshop notes

**Observer's record**:
The observer's notes from a session: how we asked questions, what we missed, and anything stakeholders said that the recorders didn't capture. It sits beside the transcript or elicitation record, and findings may cite it ("Obs ~09:53"); a reflection is never a source.
_Avoid_: Observer notes, observer's reflection, live notes

## Requirements model

**Goal** (G-NNN):
An objective stakeholders want the platform to achieve. Sub-goals or stakeholder requirements refine it, and sub-goals combine with AND (all must be met) or OR (any one is enough).
_Avoid_: Objective, epic

**Requirement**:
An item kind with the subkinds stakeholder, system, quality and functional requirement, which share one template.

**Stakeholder requirement** (REQ-STK-NNN):
A concrete need of a stakeholder, stated in their terms ("A student needs …") and validated with them. It refines a goal.
_Avoid_: User requirement

**System requirement** (REQ-SYS-NNN):
What the system shall do to meet a stakeholder requirement. It derives from exactly one stakeholder requirement.
_Avoid_: Feature

**Quality requirement** (REQ-QLT-NNN):
How well the system does something (performance, usability, security, …). It derives from exactly one stakeholder requirement.
_Avoid_: Non-functional requirement, NFR

**Functional requirement** (REQ-F-NNN):
A function the system shall provide.

**Scenario** (SCN-NNN):
A concrete story, seen from outside, of how a goal is or is not met. Its kind is main, alternative, exception, negative or misuse.
_Avoid_: Use case, user story

**Requirements model**:
The set of item kinds and link kinds the group has defined, and the rules for which kinds a link may join.
_Avoid_: Taxonomy, schema, ontology

**Item kind**:
A type of item in the requirements model, such as goal, stakeholder requirement or scenario. The group can define new ones.
_Avoid_: Node type, issue type

**Link kind**:
A type of trace link, with the item kinds it goes from and to and how many targets it allows. The group can define new ones.
_Avoid_: Relationship type, hierarchy

**Subkind**:
A specialisation of an item kind that shares its template and fields but has its own ID prefix. A link rule can name the kind (any of its subkinds) or one subkind.
_Avoid_: Subtype

**Trace link**:
A directed link between two items of the requirements model, of one link kind. The first link kinds are *refines*, *derives from*, *satisfies*, *traces to* and *comes from*.
_Avoid_: Dependency, relation

**Refines**:
The trace link from a sub-goal, stakeholder requirement or (older) functional requirement to the goal it makes more concrete.

**Derives from**:
The trace link from a system or quality requirement to the stakeholder requirement it meets.

**Satisfies**:
The trace link from a scenario to the one goal it shows being met, or failed or violated for exception, negative and misuse scenarios.

**Traces to**:
The trace link from a scenario to a requirement it exercises.

**Trace gap**:
An item missing a link of a link kind marked required for its kind, such as a scenario that satisfies no goal.
_Avoid_: Orphan

**Comes from**:
The trace link from a goal or requirement to the belief, finding or stakeholder it is grounded in.
_Avoid_: Source (as a link name)

**ID block**:
A range of hundreds reserved for one member to number the items they write, so members don't pick the same ID.
_Avoid_: Area (areas are themes, set by `area:` labels, and don't fix the number)
