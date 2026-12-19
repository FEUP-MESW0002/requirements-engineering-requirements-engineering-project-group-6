---
title: "Template suggestion: requirement: add Verification method, Risk and Difficulty fields"
labels: [type:change]
assignee: "@me"
milestone: none
---

A template suggestion from reading ISO/IEC/IEEE 29148:2018 ([ADR 0009](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)). The team decides; nobody edits the template because of this issue alone.

### 29148

**Verification method.** "There are four standard verification methods to use to obtain the objective evidence that the requirements have been fulfilled: inspection, analysis or simulation, demonstration and test" [@iso29148, sec. 6.5.2.2, p. 43]. 29148 asks for the method to be recorded with each requirement:

- "This activity is facilitated by initially associating a verification method as requirements are created. Verification methods should be documented" [@iso29148, sec. 6.5.2.2, p. 42].
- The SRS's verification section is "recommended to be given in a parallel manner with the information items in 9.6.10 to 9.6.18" [@iso29148, sec. 9.6.19, p. 74].
- A requirement should be traceable "to verification/test entities that satisfy it" [@iso29148, sec. 6.4.3.5, p. 40].

**Risk.** "A risk value assigned to each requirement based on risk factors." "Risk can also address feasibility/attainability in terms of technology, schedule, cost, politics, etc." [@iso29148, sec. 5.2.8.2, p. 15]

**Difficulty.** "The assumed difficulty for each requirement should be noted (e.g., Easy/Nominal/Difficult)." "It also helps with cost modelling." [@iso29148, sec. 5.2.8.2, p. 15]

29148 lists risk and difficulty among "Important examples of requirements attributes" [@iso29148, sec. 5.2.8.2, p. 14], so they are recommended, not mandatory. We suggest them because the review of our own drafts needed each of them.

### Template

`.github/ISSUE_TEMPLATE/requirement.yaml` has none of the three fields. Acceptance Criteria give the conditions a requirement must meet, but not the method that checks them. So a reviewer can't see at a glance whether a requirement will be inspected, analysed, demonstrated or tested. A risk or a difficulty, when someone notices one, ends up inside the Rationale, where nobody scanning the board will find it.

An example is the draft requirement for the service availability level (`D-71daa0`, §9.6.18b, on branch `feat/requirements-from-srs-07`, not yet an issue). Its check signs in two test students through UPorto single sign-on. Its Rationale ends: "Assumption, not yet checked with UPorto: UPorto issues two test student accounts on its single sign-on for the availability check. If it does not, the check cannot sign in, and the requirement cannot be verified as written". That is a risk to the whole requirement, and it sits in the last lines of a long paragraph. Its method (analysis of the check records) is also written inside the first Acceptance Criteria bullet, not in a field of its own.

### Suggestion

Add three fields to `requirement.yaml`, after Acceptance Criteria:

- **Verification method** (`dropdown`, multiple): `inspection`, `analysis or simulation`, `demonstration`, `test`. Description: "How each acceptance criterion will be checked (ISO/IEC/IEEE 29148 §6.5.2.2). Each acceptance criterion names one of these".
- **Risk** (`textarea`): description "What could stop this requirement from being met or verified: technology, schedule, cost, an outside party (ISO/IEC/IEEE 29148 §5.2.8.2). Write `none known` if there is none".
- **Difficulty** (`dropdown`): `easy`, `nominal`, `difficult`. Description: "How hard it is to meet this requirement (ISO/IEC/IEEE 29148 §5.2.8.2)".

What it would change: Rationale keeps the reason the requirement is needed, and Acceptance Criteria keep the conditions. Existing requirements would get the three fields when they are next edited. The board could show Verification method as a column, which gives §9.6.19 of the SRS its content.

### Seen on

`D-71daa0` (service availability level) on `feat/requirements-from-srs-07`; ADR 0009; decision 13 of `docs/grilling/2026-12-19-29148-only-requirements.md`.
