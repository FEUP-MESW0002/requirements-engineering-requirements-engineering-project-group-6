# Grilling record: UPorto sign-in, password requirements, and UPorto student scope

2026-12-04.

**Problem:** Five proposed security quality requirements under `#176 REQ-STK-013` (`#179 REQ-QLT-005` through `#183 REQ-QLT-009`, derived from OWASP ASVS 5.0.0 V6.2 Password Security) specify local password rules (minimum/maximum length, password change, `type=password` masking, unmodified password verification). Because the platform will authenticate users via UPorto single sign-on (SSO) rather than local passwords, those password requirements do not apply. Adopting UPorto sign-in also settles the authentication mechanism left open by `#115 REQ-QLT-001` and broadens the platform's target community from FEUP-only to University of Porto (UPorto) students.

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Decisions

### Authentication and password requirements

1. **Exclusive UPorto sign-in for all roles.** Every user role — students, community moderators, and any platform administrators — authenticates exclusively via UPorto single sign-on. The platform never stores or verifies local passwords.
2. **Reject `#179`–`#183` and retire their IDs.** Following `docs/agents/issue-tracker.md` ("never close a requirements artifact") and the `#53`/`#117` precedent: `#179 REQ-QLT-005` through `#183 REQ-QLT-009` stay **open**, move from `status:proposed` to `status:rejected` (with Project 24 Status set to `Rejected`), get a `v0.2` Changelog row and a comment explaining that local passwords are superseded by UPorto SSO, and their IDs (`REQ-QLT-005`–`009`) are retired (no renumbering).
3. **Keep `#184 REQ-QLT-010` active.** Disallowing or disabling default user accounts (OWASP ASVS 5.0.0 V6.3.2) remains relevant even with federated sign-in, because underlying frameworks, services, or admin tools can still ship with seeded default accounts. Its FEUP reference is broadened to UPorto. _Reversed by [the quality issues review](2026-12-04-quality-issues-review.md), decision 2._
4. **Replace `#179`–`#183` with 5 protocol-agnostic OWASP ASVS 5.0.0 V7 quality requirements under `#176 REQ-STK-013`.** Because UPorto SSO uses Shibboleth / SAML 2.0 (`wayf.up.pt`) and may or may not expose OIDC for this application, the replacement controls stay protocol-agnostic (matching the original 4×L1 + 1×L2 mix) and defer OAuth/OIDC-specific V10 controls until the integration protocol is confirmed: _Reversed by [the quality issues review](2026-12-04-quality-issues-review.md), decision 2._
   - `#197 REQ-QLT-017` — OWASP ASVS 5.0.0 V7.2.1 (L1): Perform all session token verification using a trusted backend service.
   - `#198 REQ-QLT-018` — OWASP ASVS 5.0.0 V7.2.2 (L1): Use dynamically generated self-contained or reference session tokens (no static secrets or keys).
   - `#199 REQ-QLT-019` — OWASP ASVS 5.0.0 V7.4.1 (L1): Disallow further use of a session upon logout or expiration (invalidate server-side for stateful sessions).
   - `#200 REQ-QLT-020` — OWASP ASVS 5.0.0 V7.4.2 (L1): Terminate all active sessions when an account is disabled or deleted (supports enrolment revocation and moderation suspensions).
   - `#201 REQ-QLT-021` — OWASP ASVS 5.0.0 V7.6.1 (L2): Enforce documented session lifetime and federated re-authentication between the platform (RP) and the UPorto IdP (bounds how long an active session can outlive enrolment).
5. **Record UPorto sign-in as `#196 REQ-SYS-025` (`type:req-system`).** Following `.github/ISSUE_TEMPLATE/requirement.yaml` and decision 1 of `2026-11-26-capability-and-constraint-requirements.md` (no new issue types or ID prefixes), UPorto sign-in is captured as `#196 REQ-SYS-025` under `#114 REQ-STK-011` and cross-linked to `#115 REQ-QLT-001` and `#176 REQ-STK-013`: *"The system shall authenticate all users exclusively via UPorto single sign-on and shall not store or verify local passwords."*
6. **Keep `#115 REQ-QLT-001` method-agnostic.** `#115 REQ-QLT-001` keeps the *what* (only currently enrolled UPorto students can take part, and access ends when enrolment ends) decoupled from the *how*, and adds a `Related` link to `#196 REQ-SYS-025`.
7. **Update directly touched parent issues.** `#176 REQ-STK-013` removes password-handling wording and references `#177`, `#178`, `#184`, `#197`–`#201`, and `#196 REQ-SYS-025` (noting `#179`–`#183` as rejected). `#15 G-005` updates its `Refined by` section and Changelog.
8. **No separate ADR.** The decision is recorded in `#196 REQ-SYS-025`, this grilling record, and the follow-up update to `docs/wiki/System-Context.md`.

### Scope change: "Student" means UPorto student

9. **Broaden platform scope from FEUP students to UPorto students.** Using UPorto sign-in naturally serves the broader University of Porto student community rather than FEUP alone. Requirements refer to **students**, defined in `GLOSSARY.md` as people currently enrolled at UPorto (including exchange students).
10. **Update `GLOSSARY.md` and `README.md`.** Add a canonical **`Student`** entry to `GLOSSARY.md` (with `_Avoid_: FEUP student` when referring to platform users), keep `FEUP student (generic)` marked as an elicitation-session role, and update `README.md`.
11. **Keep `docs/11-requirements-elicitation/` untouched.** The interviews and workshop were conducted with FEUP students and AEFEUP, so those files remain as the historical elicitation record.
12. **Staged issue migration.** Update the directly touched auth/enrolment issues now (`#114`, `#115`, `#176`, `#184`, plus `#196`–`#201`), and track the remaining ~25 open issues (including generalizing `#22 REQ-STK-007` and `#24 REQ-SYS-012` to UPorto student-association support initiatives, with AEFEUP as an example) and the `docs/wiki/System-Context.md` update on `t3/pohl-requirements-skills` in follow-up ticket `#202`.

## Glossary

Updated [GLOSSARY.md](../../GLOSSARY.md): added **`Student`** (person currently enrolled at the University of Porto, including exchange students; `_Avoid_: FEUP student` for platform users), updated the intro line, and clarified that **`FEUP student (generic)`** refers specifically to the FEUP elicitation sessions.
