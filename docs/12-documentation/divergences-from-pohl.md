# Divergences from Pohl

Every place the group's goals, scenarios and requirements depart from Klaus Pohl, *Requirements Engineering* (2010), with the page it departs from ([ADR-0003](../adr/0003-follow-pohl-where-the-course-is-silent.md)). Page numbers are the book's own. Terms follow [GLOSSARY.md](../../GLOSSARY.md).

Add an entry whenever a skill raises a template suggestion, and record its outcome once the team decides. Add one too whenever another departure from Pohl is decided.

## Template suggestions

Each suggestion is a `type:change` issue with the Pohl passage and page, what our template lacks, and the proposed field ([ADR-0006](../adr/0006-pohl-skills-work-on-the-issues.md)). Nobody edits `.github/ISSUE_TEMPLATE/` because of a suggestion alone.

For each one, write:

- **Pohl:** the passage, with its section and page.
- **Template:** the template and field, and what it lacks or defines differently.
- **Suggestion:** the issue number and the proposed field.
- **Outcome:** open, accepted (with the PR that changed the template) or rejected (with the reason).

### Goal level, and a stakeholder's concrete need as a usage-level goal

- **Pohl:** §7.2, p. 107: "The successive decomposition (also called refinement) of these high-level goals into sub-goals (see Section 7.3) performed during the requirements engineering process results in more concrete goals which define the stakeholders' intention with regard to the use of the system and specific system properties"; Tab. 8-1, p. 115: "11 | Goal level | Identifier for the abstraction level at which the goal is defined".
- **Template:** `goal.yaml` has no Goal level field; `requirement.yaml`, Type "stakeholder", documents a stakeholder's concrete need as a requirement (REQ-STK), where Pohl has a usage-level goal.
- **Suggestion:** #145: a "Goal level" dropdown (product, system, usage) on `goal.yaml`.
- **Outcome:** rejected: closed as not planned on 2026-12-23, with no reason recorded.

### Goal dependencies other than decomposition

- **Pohl:** §7.4, p. 108: "In addition to the AND-decomposition and OR-decomposition we define the following types of goal dependencies", namely requires, support, obstruction, conflict and equivalence; Tab. 8-1, p. 115: "15 | Other goal dependencies | Further dependencies with other goals such as “requires”, “conflict”, etc.".
- **Template:** `goal.yaml` holds only the AND/OR decomposition (Refinement, Refined by); it has no field for a goal's other dependencies. `requirement.yaml` holds them for a REQ-STK in "Dependencies / Related Links".
- **Suggestion:** #149: an "Other goal dependencies" textarea on `goal.yaml`, after "Refined by", one dependency per line read from the goal's side.
- **Outcome:** rejected: closed as not planned on 2026-12-23, with no reason recorded.

### Scenario Kind: goal satisfaction, variant and exception

- **Pohl:** ch. 10 intro, p. 148: "the presented scenario types are not mutually exclusive"; §10.2, Definitions 10-1 and 10-2, p. 150 (positive; negative, allowed or forbidden); §10.3, Definition 10-3, p. 152 (misuse); §10.7, p. 162: "An exception scenario documents how the system shall react to an exceptional event which occurs in some interaction step during the execution of another scenario. ... However, by executing the exception scenario, the system tries to satisfy the goals associated with the scenario to the extent that is achievable after the exceptional event has occured."
- **Template:** `scenario.yaml`, field "Kind", folds goal satisfaction (`negative`, `misuse`, omitting `positive` and the `allowed`/`forbidden` distinction) and variant (`main`, `alternative`, `exception`) into one dropdown, and defines `exception` as "a special event makes the goal fail".
- **Suggestion:** #152: replace `Kind` with two required dropdowns on `scenario.yaml`, "Goal satisfaction" (`positive`, `negative (allowed)`, `negative (forbidden)`, `misuse`) and "Variant" (`main`, `alternative`, `exception`, aligned with Pohl's definition).
- **Outcome:** open.

## Other departures

Decided on 2026-11-21 for the file track ([ADR-0004](../adr/0004-requirements-files-are-a-parallel-track.md), since superseded by [ADR-0006](../adr/0006-pohl-skills-work-on-the-issues.md)). Each one holds for the issue templates too, unless a template suggestion changes it.

### No category in the identifier

- **Pohl:** Tab. 18-1, p. 341: `Identifier = [G|S|R] "-" Category "-" Number`, where "*Category* ≡ Section where the artefact is defined".
- **We do:** IDs carry no category for the section where the artefact is defined, and are never reused. The issues use `G-<n>`, `SCN-<n>` and `REQ-STK-<n>`, `REQ-SYS-<n>` or `REQ-QLT-<n>`, where the middle part is the requirement's type, not a section.
- **Why:** our only candidate for a category, the area, is a tag, and an artefact can have several areas.
- **Decided in:** decisions 2, 14 and 15 of [the 2026-11-21 grilling](../grilling/2026-11-21-documenting-with-pohl.md).

### No Version attribute

- **Pohl:** Tab. 8-1, p. 115: "4 | Version | Current version number of the documentation of the goal"; also Tab. 11-2, p. 171: "4 | Version | Current version number of the scenario", and Tab. 18-8, p. 348.
- **We do:** no Version attribute.
- **Why:** the Changelog table (Version | Date | Change | Author) already records each version, so a separate attribute would duplicate its last row.
- **Decided in:** decisions 2, 16 and 20 of [the 2026-11-21 grilling](../grilling/2026-11-21-documenting-with-pohl.md).

### No documentation or content-status attributes

- **Pohl:** §18.3.3, pp. 342–343: "The third category comprises attributes for capturing information related to the documentation of the requirement. This includes the documentation and specification formats to be used for documenting the requirement, the documentation and specification rules to be considered as well as the status of validation of the documentation and specification aspects of the requirement" (Tab. 18-3); Tab. 18-4, p. 344: "Status of the content | Describes the completenes of the requirement content"; and the validation attributes of Tab. 18-6, p. 346 (see the next entry).
- **We do:** left out.
- **Why:** the template settles the format and rules. Pohl's own two-step hint (basic, then detailed documentation, §18.4.1, p. 350) and the Changelog cover content status. Validation is deferred.
- **Decided in:** decisions 2, 3 and 13 of [the 2026-11-21 grilling](../grilling/2026-11-21-documenting-with-pohl.md).

### Requirements models and validation deferred

- **Pohl:** §13.1, p. 215: "Over the years, modelling languages have been developed to support the documentation of solution-oriented requirements within each perspective. We present some well-established modelling techniques for solution-oriented requirements in Chapter 14."; Tab. 18-6, p. 346: "Overall validation status | Denominates the current overall status of validation, determined based on the three validation states concerning documentation, content, and agreement".
- **We do:** deferred. Requirements are natural language only, and no validation technique is applied yet. The quality check names the criteria it can't check, such as whether an artefact is correct or agreed.
- **Why:** scope: the work first covers context, goals, scenarios and natural-language requirements.
- **Decided in:** decisions 2 and 3 of [the 2026-11-21 grilling](../grilling/2026-11-21-documenting-with-pohl.md).
