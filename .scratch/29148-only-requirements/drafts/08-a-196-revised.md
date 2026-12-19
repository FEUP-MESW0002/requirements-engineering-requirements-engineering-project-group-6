---
id: REQ-SYS-025
issue: 196
title: "Authenticate every user only through UPorto single sign-on"
spec: SRS
clause: "9.6.18c"
verification_method: [test]
risk: "Feasibility in technology and politics: UPorto must register the platform as a single sign-on service provider and issue test accounts of each role. The protocol (SAML 2.0 / Shibboleth or OIDC) is the open decision \"Enrolment verification protocol and revocation timing\" (docs/pohl/system-context.md, Section 3)."
difficulty: Nominal
derives_from: "#114"
priority: high
milestone: v0.2
---

<!-- Revised body for #196 (29148-only-requirements/08). It keeps issue number 196 and name tag REQ-SYS-025. `#<D-145575>` and `#<D-b4dbfb>` stand for the new issues' numbers and are replaced at posting. -->

### ID

REQ-SYS-025

### Type

quality

### Derives from

#114 REQ-STK-011

### Source

- #114 REQ-STK-011: A student needs everyone they deal with on the platform to be currently enrolled at UPorto
- Team decision, 2026-12-04 (value not validated with stakeholders): [Grilling record: UPorto sign-in, password requirements, and UPorto student scope](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md)

### Author / Responsible

Alef Keuffer

### Statement

The system shall authenticate each user, in each role (student, community moderator and administrator), only through University of Porto (UPorto) single sign-on.

### Rationale

§9.6.18c Security: "specify the requirements to protect the software from accidental or malicious access, use modification, destruction or disclosure" [@iso29148, sec. 9.6.18, p. 73]. Authenticating each user through UPorto protects the platform from access by people UPorto doesn't know. It gives the institutional identity that the enrolment check (#115 REQ-SYS-028) and the end of access (#<D-b4dbfb> REQ-QLT-024) rely on, without the platform managing its own credentials.

The issue used to state two requirements: single sign-on, and no local passwords. That breaks Singular [@iso29148, sec. 5.2.5, p. 12], so the second one moved to #<D-145575> REQ-SYS-030, which derives from this issue. The acceptance criterion that banned local registration, password sign-in, password reset and password change moved with it.

Reclassification, 2026-12-19: no clause was named before. Reading §9.6.10 to §9.6.18 placed it in §9.6.18c Security, which the clause-to-type table in `docs/agents/issue-tracker.md` maps to Type `quality` and label `type:req-quality`. The name tag REQ-SYS-025 stays, because other issues cite it. Two clauses were read and not chosen:

- §9.6.16 Design constraints: "Specify constraints on the system design imposed by external standards, regulatory requirements or project limitations" [@iso29148, sec. 9.6.16, p. 73]. The Statement names a mechanism, but no external standard, regulation or project limitation imposes it: the team chose it.
- §9.6.11 External interfaces: "Define all inputs into and outputs from the software system" [@iso29148, sec. 9.6.11, p. 71]. The single sign-on interface itself is described there, by ticket `requirements-from-srs/03`, not by this requirement.

Assumptions: UPorto lets the platform use its single sign-on (Risk in the draft). Which protocol the integration uses, SAML 2.0 / Shibboleth or OIDC, is still the open decision "Enrolment verification protocol and revocation timing" in `docs/pohl/system-context.md`, Section 3, settled through consultation with UPorto institutional IT and a team decision. The Statement and the Acceptance Criteria hold for either protocol.

### Acceptance Criteria

- **Test:** a request for a platform action that needs a signed-in user, sent without a session, is redirected to UPorto single sign-on, and no platform session exists until UPorto single sign-on has confirmed the user's identity to the platform.
- **Test:** signing in with a UPorto test account of each role (student, community moderator, administrator) succeeds through UPorto single sign-on.

### Dependencies / Related Links

- Derives from: #114 REQ-STK-011 (under #15 G-005)
- Refined by: #<D-145575> REQ-SYS-030 (no stored passwords), split from this issue
- Related: #115 REQ-SYS-028, #<D-b4dbfb> REQ-QLT-024, #176 REQ-STK-013, #184 REQ-QLT-010
- Supersedes, with #<D-145575> REQ-SYS-030, the local password requirements: #179 REQ-QLT-005, #180 REQ-QLT-006, #181 REQ-QLT-007, #182 REQ-QLT-008, #183 REQ-QLT-009
- No scenario: none yet describes signing in.
- Grilling records: `docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md`, `docs/grilling/2026-12-19-29148-only-requirements.md` (decision 18)

### Wiki Link

_No response_

### Priority

high

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-04 | Created | Alef Keuffer |
| v0.2 | 2026-12-19 | Split for §5.2.5 Singular: "no local passwords", with the criterion banning local registration and password sign-in, reset and change, moved to #<D-145575> REQ-SYS-030, which derives from this issue; the protocol's open decision named and the sign-on criterion made protocol-neutral; placed in §9.6.18c Security, so Type system to quality (name tag kept); Source's grilling record rewritten as a team decision line and #115 moved to Related | Alef Keuffer |
