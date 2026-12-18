# 03: Requirements: interface requirements for UPorto SSO and the enrolment-status source

Was: #265

**What to build:** Define the system's external interfaces (§6.4.2 a), p. 35; SRS §9.6.11 Interface requirements) that the specification already depends on:

- UPorto single sign-on, which #196 relies on;
- the source of enrolment status, which #115 relies on.

The notification channel stays an open issue under Interface requirements in the report, not a requirement: its evidence (F-I12-05, an open question) points to WhatsApp, which we cannot promise to integrate with.

Decisions: [grilling record 2026-12-16](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/grilling/2026-12-16-requirements-from-srs.md), [ADR 0002](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/adr/0002-29148-over-team-conventions.md).

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] One interface requirement for UPorto single sign-on and one for the enrolment-status source, each tracing to the requirement that relies on it.
- [ ] Each new requirement states its Source and Rationale (§6.4.3.3, p. 38), is verifiable, and traces to its parent (§6.4.3.5, pp. 40–41).
- [ ] The built report shows each new requirement in its 29148 section, and the traceability matrix shows its parent. How to file and place it: see `docs/agents/issue-tracker.md`.
- [ ] The notification-channel open issue appears under Interface requirements in the built report.
