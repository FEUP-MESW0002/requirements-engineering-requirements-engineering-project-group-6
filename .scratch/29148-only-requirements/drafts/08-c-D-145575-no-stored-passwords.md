---
id: D-145575
title: "Store no user passwords or password hashes"
spec: SRS
clause: "9.6.15"
verification_method: [inspection]
risk: "None known."
difficulty: Easy
derives_from: "#196"
priority: high
milestone: v0.2
---

<!-- New issue split from #196 (29148-only-requirements/08). Name tag at posting: REQ-SYS-030 (highest REQ-SYS ID on 2026-12-19 was REQ-SYS-029). -->

### ID

D-145575

### Type

_No response_

### Derives from

#196 REQ-SYS-025

### Source

- #114 REQ-STK-011 (through #196 REQ-SYS-025): A student needs everyone they deal with on the platform to be currently enrolled at UPorto
- Team decision, 2026-12-04 (value not validated with stakeholders): [Grilling record: UPorto sign-in, password requirements, and UPorto student scope](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md)

### Author / Responsible

Alef Keuffer

### Statement

The system shall exclude user passwords and password hashes from the information it places in its database.

### Rationale

§9.6.15 Logical database requirements: "Specify the logical requirements for any information that is to be placed into a database, including:" items that include "f) security; and g) data retention requirements" [@iso29148, sec. 9.6.15, p. 73]. This requirement says which information the platform never places in its database.

It was split from #196 REQ-SYS-025, which stated two requirements and so broke Singular [@iso29148, sec. 5.2.5, p. 12]. #196 keeps single sign-on, and this requirement derives from it. Single sign-on alone doesn't stop the platform from keeping a password, for example for a fallback administrator sign-in. Without this requirement, the password rules rejected on 2026-12-04 (#179 REQ-QLT-005 to #183 REQ-QLT-009) would be needed again (decision 1 of the grilling record in Source).

Local registration, password sign-in, password reset and password change each write or read a stored password or password hash, so the second acceptance criterion checks that none of them exists. That criterion moved here from #196.

Configuration, seed data and log formats are not checked here: they are not "information that is to be placed into a database", so §9.6.15 doesn't cover them. Under #196 the platform never receives a user's password, so they have none to hold.

§9.6.18c Security was read and not chosen: "specify the requirements to protect the software from accidental or malicious access, use modification, destruction or disclosure" [@iso29148, sec. 9.6.18, p. 73]. Keeping no passwords serves that purpose. But the Statement says what information is stored, which is what §9.6.15 asks for.

### Acceptance Criteria

- **Inspection:** the platform's logical data model has no attribute that holds a password or a password hash, for any role.
- **Inspection:** the platform offers no local registration, password sign-in, password reset or password change, for any role.

### Dependencies / Related Links

- Derives from: #196 REQ-SYS-025 (under #114 REQ-STK-011, under #15 G-005)
- Split from: #196 REQ-SYS-025
- Related: #176 REQ-STK-013; supersedes, with #196 REQ-SYS-025, the rejected #179 REQ-QLT-005, #180 REQ-QLT-006, #181 REQ-QLT-007, #182 REQ-QLT-008, #183 REQ-QLT-009
- No scenario: storing data has no user-visible flow.
- Grilling records: `docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md` (decision 1), `docs/grilling/2026-12-19-29148-only-requirements.md` (decision 18)

### Wiki Link

_No response_

### Priority

high

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created, split from #196 REQ-SYS-025 for §5.2.5 Singular | Alef Keuffer |
