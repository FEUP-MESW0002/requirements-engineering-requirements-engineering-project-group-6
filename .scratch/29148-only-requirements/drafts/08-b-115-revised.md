---
id: REQ-SYS-028
issue: 115
title: "Admit at sign-in only people currently enrolled at UPorto"
spec: SRS
clause: "9.6.18c"
verification_method: [test]
risk: "Feasibility in technology and politics: UPorto must release current enrolment status to the platform, for example as a single sign-on attribute, and issue test accounts that are not enrolled."
difficulty: Nominal
derives_from: "#114"
priority: high
milestone: v0.2
---

<!-- Revised body for #115 (29148-only-requirements/08). It keeps issue number 115 and name tag REQ-SYS-028. `#<D-145575>` and `#<D-b4dbfb>` stand for the new issues' numbers and are replaced at posting. -->

### ID

REQ-SYS-028

### Type

quality

### Derives from

#114 REQ-STK-011

### Source

- G-001 (#54): the platform is for students (University of Porto)
- W-02: For tasks in someone's home or with their belongings, the seeker needs to be able to judge whether a helper is reliable (damage, theft, safety) (R4, Obs ~09:53)
- W-07: Filters against illegal or inappropriate requests and offers, moderated by community members (R8, Obs ~10:03)
- F-I12-04: Trust depends on knowing the person and on the task's risk; the underlying need is confidence that a helper is reliable (Constraint, B2, B4)
- Team decision, 2026-12-04 (value not validated with stakeholders): [Grilling record: UPorto sign-in, password requirements, and UPorto student scope](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md)

### Author / Responsible

Alef Keuffer

### Statement

The system shall grant a person access to platform actions at sign-in only when UPorto records the person as currently enrolled at the University of Porto (UPorto).

### Rationale

§9.6.18c Security: "specify the requirements to protect the software from accidental or malicious access, use modification, destruction or disclosure" [@iso29148, sec. 9.6.18, p. 73]. Students need everyone they deal with on the platform to be currently enrolled at UPorto (#114 REQ-STK-011), so a person UPorto doesn't record as enrolled must not get in.

The issue used to state two requirements: admit only people currently enrolled, and stop them from taking part once their enrolment ends. That breaks Singular [@iso29148, sec. 5.2.5, p. 12]. This issue keeps the check at sign-in, and the end of access moved to #<D-b4dbfb> REQ-QLT-024.

Reclassification, 2026-12-19: no clause was named before. Reading §9.6.10 to §9.6.18 placed it in §9.6.18c Security, which the clause-to-type table in `docs/agents/issue-tracker.md` maps to Type `quality` and label `type:req-quality`. The name tag REQ-SYS-028 stays, because other issues cite it. §9.6.12 Functions was read and not chosen. It asks for "validity checks on the inputs" [@iso29148, sec. 9.6.12, p. 72], but this check is about who may use the software, not whether an input is valid.

This requirement does not set how enrolment is checked. Users sign in through UPorto single sign-on (#196 REQ-SYS-025), and the source of enrolment status is an interface that ticket `requirements-from-srs/03` describes.

### Acceptance Criteria

- **Test:** signing in with a UPorto test account that UPorto records as not currently enrolled gives no access: the person cannot seek help, offer help or contact anyone on the platform.
- **Test:** signing in with a UPorto test account of a currently enrolled exchange student gives the same access as any other student's account.
- **Test:** signing in with a UPorto test account of a currently enrolled student gives access to seeking help, offering help and contacting other students.

### Dependencies / Related Links

- Derives from: #114 REQ-STK-011 (under #15 G-005)
- Split from this issue: #<D-b4dbfb> REQ-QLT-024 (end of access when enrolment ends)
- Related: #196 REQ-SYS-025 (UPorto single sign-on), #200 REQ-QLT-020 (rejected), #201 REQ-QLT-021 (rejected)
- [Workshop scope](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation#workshop-scope) (technical identity verification excluded)
- No scenario: turning away someone who isn't enrolled has none (decision 10 of `docs/grilling/2026-11-26-capability-and-constraint-requirements.md`).
- Grilling records: `docs/grilling/2026-11-26-capability-and-constraint-requirements.md` (decision 10), `docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md` (decisions 6, 9), `docs/grilling/2026-12-19-29148-only-requirements.md` (decision 18)

### Wiki Link

_No response_

### Priority

high

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-11-26 | Created | Alef Keuffer |
| v0.2 | 2026-12-04 | Broadened enrolment scope from FEUP to UPorto and linked #196 REQ-SYS-025 (kept method-agnostic) | Alef Keuffer |
| v0.2 | 2026-12-06 | Reclassified from REQ-QLT-001 to REQ-SYS-028 (retired REQ-QLT-001) to match the requirement template's system requirement definition | Alef Keuffer |
| v0.2 | 2026-12-16 | Source: grilling record citation rewritten as a team decision line in the agreed wording; Dependencies: Workshop scope now links to the wiki's workshop scope section instead of the removed repo scope file (#284) | Alef Keuffer |
| v0.2 | 2026-12-19 | Split for §5.2.5 Singular: the end of access when enrolment ends moved to #<D-b4dbfb> REQ-QLT-024; placed in §9.6.18c Security, so Type system to quality (name tag kept); method-scope note moved from Acceptance Criteria to Rationale | Alef Keuffer |
