---
title: "Template suggestion: requirement Derives from: allow a goal with its own Source as the parent"
labels: [type:change]
assignee: "@me"
milestone: none
---

A template suggestion from reading ISO/IEC/IEEE 29148:2018 ([ADR 0009](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)). The team decides; nobody edits the template because of this issue alone.

### 29148

A requirement should be traceable "upwards to the parent requirements from which it was derived or to the stakeholder needs from which it was transformed" [@iso29148, sec. 6.4.3.5, p. 40]. So a software requirement doesn't need a stakeholder requirement as its parent. It can trace straight to a stakeholder need.

The StRS documents the stakeholders' goals in its own section, "Mission, goals and objectives": "Describe the business results to be obtained through or by the proposed system" [@iso29148, sec. 9.4.7, p. 62]. 29148 doesn't use the word "goal" for a trace parent. We read a goal issue that has its own Source as a documented stakeholder need, because its Source holds the stakeholders' own words (ADR 0009).

### Template

`.github/ISSUE_TEMPLATE/requirement.yaml`, field "Derives from", says: "REQ-SYS and REQ-QLT: one or more REQ-STK, or blank if it traces straight to the stakeholder need in its Source (ISO/IEC/IEEE 29148 §6.4.3.5)". It doesn't mention goals. So when a software requirement serves a goal directly, the author either leaves Derives from blank and loses the link, or writes a REQ-STK only to have a parent. `docs/agents/issue-tracker.md` already says not to create artefacts just to give requirements a parent.

### Suggestion

In `requirement.yaml`, field "Derives from", replace the REQ-SYS and REQ-QLT sentence with:

"REQ-SYS and REQ-QLT: one or more REQ-STK, or a goal that has its own Source (it counts as a documented stakeholder need, ISO/IEC/IEEE 29148 §6.4.3.5 and §9.4.7), or blank if it traces straight to the stakeholder need in its own Source."

What it would change: a software requirement may list a goal in Derives from and be its sub-issue. In the report's traceability matrix it goes in the goal's row, with `—` for the stakeholder requirement (the generator on `feat/requirements-from-srs-07` already does this). A goal without its own Source still can't be a parent, since it records no stakeholder need.

### Seen on

#54 G-001: the draft requirements for supported mobile browsers (`D-28da7c`) and WCAG 2.1 AA (`D-34b908`) derive straight from it. Both are on `feat/requirements-from-srs-07` and not yet issues. Also ADR 0009, Consequences.
