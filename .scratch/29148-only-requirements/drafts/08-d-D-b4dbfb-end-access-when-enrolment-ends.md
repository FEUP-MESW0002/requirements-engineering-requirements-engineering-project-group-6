---
id: D-b4dbfb
title: "End access once UPorto enrolment ends"
spec: SRS
clause: "9.6.18c"
verification_method: [test]
risk: "Feasibility in technology and politics: the platform learns that enrolment ended only if UPorto exposes the change, for example at each sign-in or through a status feed. If it learns only at sign-in, an active session outlives enrolment. The time limit within which access must end is TBD: the open decision \"Enrolment verification protocol and revocation timing\" (docs/pohl/system-context.md, Section 3) sets it. Until then the test has no pass deadline."
difficulty: Difficult
derives_from: "#114"
priority: high
milestone: v0.2
---

<!-- New issue split from #115 (29148-only-requirements/08). Name tag at posting: REQ-QLT-024 (highest REQ-QLT ID on 2026-12-19 was REQ-QLT-023). -->

### ID

D-b4dbfb

### Type

_No response_

### Derives from

#114 REQ-STK-011

### Source

- G-001 (#54): the platform is for students (University of Porto)
- F-I12-04: Trust depends on knowing the person and on the task's risk; the underlying need is confidence that a helper is reliable (Constraint, B2, B4)
- Team decision, 2026-12-04 (value not validated with stakeholders): [Grilling record: UPorto sign-in, password requirements, and UPorto student scope](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md)

### Author / Responsible

Alef Keuffer

### Statement

The system shall end a person's access to platform actions once UPorto records that the person's enrolment at the University of Porto (UPorto) has ended.

### Rationale

§9.6.18c Security: "specify the requirements to protect the software from accidental or malicious access, use modification, destruction or disclosure" [@iso29148, sec. 9.6.18, p. 73]. A person who has left UPorto and keeps using the platform is a use this clause protects against.

It was split from #115 REQ-SYS-028, which stated two requirements and so broke Singular [@iso29148, sec. 5.2.5, p. 12]. #115 keeps the check at sign-in. Students need everyone they deal with to be currently enrolled (#114 REQ-STK-011), and a check only at sign-in would let people keep taking part after they leave UPorto.

How soon access must end is still to be set, so it stays out of the Statement and the Acceptance Criteria. The criteria check now that access ends without the person signing out or signing in again, but not how fast; until the limit is set, the requirement is only partly verifiable. The open decision "Enrolment verification protocol and revocation timing" in `docs/pohl/system-context.md`, Section 3, settles it, through consultation with UPorto institutional IT and a team decision.

### Acceptance Criteria

- **Test:** a test account signs in while UPorto records it as enrolled. Then UPorto records its enrolment as ended. With no sign-out and no new sign-in, the platform ends that session's access: the account can no longer seek help, offer help or contact anyone on the platform.
- **Test:** over the same test run, a test account whose enrolment is still current keeps its session's access to seeking help, offering help and contacting other students.

### Dependencies / Related Links

- Derives from: #114 REQ-STK-011 (under #15 G-005)
- Split from: #115 REQ-SYS-028
- Related: #196 REQ-SYS-025 (UPorto single sign-on), #200 REQ-QLT-020 (rejected), #201 REQ-QLT-021 (rejected)
- No scenario: none yet describes a student leaving UPorto.
- Grilling records: `docs/grilling/2026-11-26-capability-and-constraint-requirements.md` (decision 10), `docs/grilling/2026-12-19-29148-only-requirements.md` (decision 18)

### Wiki Link

_No response_

### Priority

high

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created, split from #115 REQ-SYS-028 for §5.2.5 Singular | Alef Keuffer |
