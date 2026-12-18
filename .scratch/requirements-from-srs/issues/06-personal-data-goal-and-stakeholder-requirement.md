# 06: Requirements: personal data (GDPR) goal, Data protection authority and stakeholder requirement

Was: #268

**What to build:** Add personal data (GDPR) at the stakeholder level:

- New stakeholder **Data protection authority** (see GLOSSARY.md; a regulator is a stakeholder, §5.2.2, p. 10) in the report's StRS Stakeholders section.
- New goal (§9.4.7) **"Students control what personal data the platform keeps about them"**, beside G-005, not under it. Source: F-I12-04 (trust depends on knowing the person and the task's risk), the GDPR, and team analysis. Why it matters: availability slots, the "New to UPorto" flag, task history and feedback together tell strangers who is new, alone and free, and when.
- One stakeholder requirement under Operational policies and rules (§9.4.11) refining the goal, its Source citing the GDPR articles, verified by inspection against the law.

First settle the grilling record's open points: verify the article numbers (Art. 5(1)(e), 13, 15, 17) against Regulation (EU) 2016/679, and decide whether to name the CNPD or "the supervisory authority".

Out of scope: data portability, consent mechanics, Art. 32 security measures, new visibility rules (#74 needs helpers to see the flag).

Decisions: [grilling record 2026-12-16](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/grilling/2026-12-16-requirements-from-srs.md), [ADR 0002](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/adr/0002-29148-over-team-conventions.md).

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] Article numbers verified against the Regulation's text; the naming decision recorded in the grilling record.
- [ ] The Data protection authority appears in the StRS Stakeholders section.
- [ ] The goal and the stakeholder requirement exist; the stakeholder requirement traces to the goal.
- [ ] Each new requirement states its Source and Rationale (§6.4.3.3, p. 38), is verifiable, and traces to its parent (§6.4.3.5, pp. 40–41).
- [ ] The built report shows each new requirement in its 29148 section, and the traceability matrix shows its parent. How to file and place it: see `docs/agents/issue-tracker.md`.
