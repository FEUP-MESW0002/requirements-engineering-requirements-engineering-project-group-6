---
title: "Template suggestion: requirement Statement: write a stakeholder requirement with the system as subject and \"shall\""
labels: [type:change]
assignee: "@me"
milestone: none
---

A template suggestion from reading ISO/IEC/IEEE 29148:2018 ([ADR 0009](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)). The team decides; nobody edits the template because of this issue alone.

### 29148

The requirements construct applies to stakeholder requirements too: "Well-formed stakeholder requirements, system requirements and system element requirements shall be developed" [@iso29148, sec. 5.2.4, p. 10]. A well-formed requirement "defines the performance of the system when used by a specific stakeholder or the corresponding capability of the system, but not a capability of the user, operator or other stakeholder" [@iso29148, sec. 5.2.4, p. 10].

29148 also gives the parts of the statement: "A requirement shall state the subject of the requirement (e.g., the system, the software, etc.), what shall be done (e.g., operate at a power level, provide a field for) or a constraint on the system" [@iso29148, sec. 5.2.4, p. 11]. For the keyword, its "common approach" is: "Requirements are mandatory binding provisions and use 'shall'" [@iso29148, sec. 5.2.4, p. 11].

So a stakeholder requirement names the stakeholder, but its subject is the system, and it uses "shall".

### Template

`.github/ISSUE_TEMPLATE/requirement.yaml` asks for the opposite form in two places:

- field "Type", option `stakeholder`: "a concrete need of a stakeholder, in their terms (\"A student needs ...\")";
- field "Statement": "Stakeholder: \"A <stakeholder> needs ...\"".

That form makes the stakeholder the subject, and it has no "shall". It reads as a capability of the user, which §5.2.4 rules out. Our 29148 check (`check-artefact`) reports every REQ-STK written this way, and a REQ-STK written in the 29148 form breaks the template's own wording. Both are recorded in `docs/references/29148-divergences.md`.

### Suggestion

- In `requirement.yaml`, field "Statement", replace the stakeholder sentence with: "Stakeholder: \"The system shall ...\", with the stakeholder whose need it serves named in the statement (ISO/IEC/IEEE 29148 §5.2.4)".
- In field "Type", option `stakeholder`, replace `("A student needs ...")` with `("The system shall let a student ...")`. Keep "validated with them": a REQ-STK stays in the StRS and is still validated with its stakeholders.
- Existing REQ-STK issues are rewritten in the new form when they are next edited. Their IDs and titles' name tags don't change.

For example, #212 REQ-STK-021 now reads: "A student who offers to help needs to be able to say on which days of the week, and between which times, they are usually free, and to change or remove each of those times on its own." In the new form it would read: "The system shall let a student who offers to help state on which days of the week, and between which times, they are usually free, and change or remove each of those times on its own."

What it would change: a REQ-STK and a software requirement would have the same sentence shape. They still differ in viewpoint and in who validates them: a REQ-STK states what the system shall do for a named stakeholder, in the stakeholder's terms, and the stakeholder validates it. New REQ-STK drafts from `write-requirement` already use this form.

### Seen on

The REQ-STK issues (label `type:req-stakeholder`) follow the template, for example #9 REQ-STK-001 and #212 REQ-STK-021. Also `docs/references/29148-divergences.md`, entry "\"A <stakeholder> needs …\" as the REQ-STK Statement form".
