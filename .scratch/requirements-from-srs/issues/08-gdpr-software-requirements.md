# 08: Requirements: four GDPR software requirements (Art. 13, 5(1)(e), 15, 17)

Was: #270

**What to build:** Transform the personal-data stakeholder requirement from ticket 06 (was #268) into exactly four software requirements:

- Art. 13: tell students at sign-up what is collected and why;
- Art. 5(1)(e): a stated retention limit for task history and feedback (also fills §9.6.15 Logical database);
- Art. 15: give a student access to their data;
- Art. 17: erase a student's personal data on request.

Each Source cites its article. 29148 §6.4 transforms stakeholder requirements into system/software requirements and traces each back (§6.4.2 f), p. 35). Choose the §9.6 section from what the requirement says.

Decisions: [grilling record 2026-12-16](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/grilling/2026-12-16-requirements-from-srs.md), [ADR 0002](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/adr/0002-29148-over-team-conventions.md).

**Blocked by:** 06 (it transforms the stakeholder requirement that 06 adds)

**Status:** ready-for-agent

- [ ] Four software requirements trace to the personal-data stakeholder requirement, each citing its article.
- [ ] The retention requirement states a concrete limit.
- [ ] Each new requirement states its Source and Rationale (§6.4.3.3, p. 38), is verifiable, and traces to its parent (§6.4.3.5, pp. 40–41).
- [ ] The built report shows each new requirement in its 29148 section, and the traceability matrix shows its parent. How to file and place it: see `docs/agents/issue-tracker.md`.
