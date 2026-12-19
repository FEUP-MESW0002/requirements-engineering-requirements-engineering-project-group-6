---
title: "Template suggestion: requirement Type: replace system and quality with one software requirement type"
labels: [type:change]
assignee: "@me"
milestone: none
---

A template suggestion from reading ISO/IEC/IEEE 29148:2018 ([ADR 0009](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)). The team decides; nobody edits the template because of this issue alone.

### 29148

29148 names one kind of requirement for each specification: "The specifications correspond to the requirements in Figure 3 as follows: BRS – Business Requirement (business management level); StRS - Stakeholder Requirement (business operational level); SyRS - System Requirements; and SRS - Software Requirements" [@iso29148, sec. 5.4, p. 19]. Every item in our SRS (`report/4-SRS.md`) is therefore a software requirement. A system requirement belongs to the SyRS, which we don't write.

29148 does give "Type" as an attribute, but only as an example: "Use of a type attribute aids in identifying relevant requirements and categorizing requirements into groups for analysis and allocation" [@iso29148, sec. 5.2.8.2, p. 15]. Its own example types begin with "Functional/Performance", "Interface" and "Process Requirements" [@iso29148, sec. 5.2.8.3, p. 15]. None of them is our system/quality split.

### Template

`.github/ISSUE_TEMPLATE/requirement.yaml`, field "Type", has the options `stakeholder`, `system` and `quality`. An SRS item is either `system` (REQ-SYS, `type:req-system`) or `quality` (REQ-QLT, `type:req-quality`). Since ADR 0009, we derive that choice from the item's SRS clause through the clause-to-type table in `docs/agents/issue-tracker.md`: §9.6.13, §9.6.14 and §9.6.18 give `quality`, the rest of §9.6.10–§9.6.18 gives `system`. So the type repeats what the Spec Section field already says, and it uses a name ("system requirement") that means something else in 29148. Both are recorded in `docs/references/29148-divergences.md`.

### Suggestion

- In `requirement.yaml`, field "Type": replace `system` and `quality` with one option, `software`, described as "an item of the Software Requirements Specification (\"The system shall ...\"). Its SRS clause goes in the board's Spec Section field". Keep `stakeholder`.
- Replace the labels `type:req-system` and `type:req-quality` with one label, `type:req-software`.
- Give new software requirements one ID prefix, for example `REQ-SW-`. The team picks the prefix.
- Existing REQ-SYS and REQ-QLT issues keep their IDs. 29148 says an identification "is never changed (even if the identified requirement changes)" [@iso29148, sec. 5.2.8.2, p. 14], and other issues cite these IDs.

What it would change: the board's Spec Section keeps the whole SRS classification, so nothing is lost. Moving an item to another SRS clause would no longer change its type or label. `GLOSSARY.md` would keep **System requirement** and **Quality requirement** only as names for the existing issues.

### Seen on

#115 REQ-SYS-028 and #196 REQ-SYS-025: both were typed `system` until 2026-12-19, though they sit in §9.6.18c Security, which the clause-to-type table maps to `quality`. On 2026-12-19, ticket 08 retyped them `quality` (`type:req-quality`) and they kept their REQ-SYS name tags. That retyping illustrates the suggestion: their ID prefix and their type now disagree. Also `docs/references/29148-divergences.md`, entries "System requirement for an SRS item" and "The REQ-SYS/REQ-QLT split".
