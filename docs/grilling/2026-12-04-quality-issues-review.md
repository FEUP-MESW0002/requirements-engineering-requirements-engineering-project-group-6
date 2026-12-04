# Review record: catalog-derived quality requirements

2026-12-04.

**Problem:** on 4 Dec, 18 goal and requirement issues were added from two catalogs rather than from elicitation: the arc42 Quality Model (usability, accessibility, multilinguality, fast deployment) and OWASP ASVS 5.0.0 (web and session security). A review found that none of them rests on a belief, finding, workshop record or stakeholder statement, while the requirement template asks for a Source of "findings, beliefs or stakeholders" and for each `REQ-STK` to be "a concrete need of a stakeholder, in their terms … validated with them".

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Decisions

1. **Reject every requirement that comes only from a catalog.** Following `docs/agents/issue-tracker.md` and the `#179`–`#183` precedent, each issue stays **open**, moves to `status:rejected` (Project 24 Status `Rejected`), gets a `v0.2` Changelog row and a comment giving its reasons, and keeps its ID retired:
   - arc42 Quality Model: `#209 G-009`, `#185 REQ-STK-014`, `#186 REQ-QLT-011`, `#190 REQ-STK-018`, `#191 REQ-STK-015`, `#192 REQ-QLT-014`, `#193 REQ-QLT-016`, `#194 REQ-QLT-015`, `#195 REQ-QLT-012`.
   - OWASP ASVS 5.0.0: `#176 REQ-STK-013`, `#177 REQ-QLT-003`, `#178 REQ-QLT-004`, `#184 REQ-QLT-010`, `#197 REQ-QLT-017` to `#201 REQ-QLT-021`.
2. **This reverses decisions 3 and 4 of [the UPorto sign-in record](2026-12-04-uporto-signin-and-password-requirements.md).** `#184` and the session requirements `#197`–`#201` that replaced the password requirements are rejected too. `#196 REQ-SYS-025` (UPorto single sign-on), `#114 REQ-STK-011` and `#115 REQ-QLT-001` stay: they rest on G-001, W-02, W-07 and F-I12-04.
3. **Service availability stays an open question.** `#209`, `#191` and `#195` contradicted the open question in [the capability and constraint record](2026-11-26-capability-and-constraint-requirements.md) ("Service availability: no evidence"), and the Platform maintainer stakeholder they rely on is not in the stakeholder map.
4. **`#15 G-005` drops `#176`.** Its Refined by marks `#176` and its quality requirements rejected, and its success criteria no longer cite `#176`.
5. **Missing Changelog rows added** to the already rejected `#188 REQ-QLT-013` and `#189 REQ-STK-019`.

Besides the missing evidence, each issue's rejection comment lists the defects found in it, such as more than one requirement per issue, numbers with no source, circular acceptance criteria, an unverified legal claim (Decreto-Lei n.º 83/2018), and a self-contradiction in `#192`.

## Open questions

Not requirements yet; for later elicitation.

- **Security, accessibility, multilinguality, onboarding and deployment** may still matter. To add one, first find evidence for it with stakeholders, then write the `REQ-STK` in their terms, and only then use a catalog to word its quality requirements.
- **Platform maintainer** is in `GLOSSARY.md` but not in `docs/11-requirements-elicitation/02-stakeholders.md`. Decide whether to keep it.
