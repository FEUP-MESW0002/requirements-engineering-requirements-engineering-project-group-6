# Grilling record: new requirements from the SRS outline

2026-12-16.

**Problem:** Part II of the report (`report/4-SRS.md`) follows the ISO/IEC/IEEE 29148:2018 §9.6 outline, and many of its sections have no items on Project 24. We wanted to add requirements for what we are missing without repeating the failure that rejected #176 REQ-STK-013, #185 REQ-STK-014, #190 REQ-STK-018, #191 REQ-STK-015 and their subtrees, whose Source named only catalogs (arc42, OWASP ASVS).

Terms follow [GLOSSARY.md](../../GLOSSARY.md). Clause references were read in `docs/books/iso-29148-md` and checked against the PDF for #261: §5.2.2 (p. 10) and §6.4.3.5 (pp. 40–41) are correct; §6.4.3.3 is on p. 37, corrected from p. 38.

## Gaps found (Project 24, 2026-12-16)

- **SRS sections with no active item:** Interface requirements, Design constraints, Standards compliance, Reliability, Service availability, Maintainability, Portability, Other attributes.
- **StRS sections with no active item:** Operational constraints, Operational quality.
- **Stakeholder requirements with no system requirement:** #75 REQ-STK-008, #35 REQ-STK-025, #38 REQ-STK-026, #17 REQ-STK-027.

## Decisions

### Approach

1. **"The SRS" means the §9.6 outline in Part II.** We use it as a checklist of questions ("do we know anything about interfaces?"), with no quota per section.
2. **29148 decides over our own conventions** ([ADR 0002](../adr/0002-29148-over-team-conventions.md)). Classify against the standard, not against the current templates and board rules:
   - A requirement may trace to more than one parent, or straight to a stakeholder need (§6.4.3.5, pp. 40–41: "…system requirement(s)…", "…or to the stakeholder needs from which it was transformed").
   - A stakeholder requirement need not sit under a goal.
   - A regulator is a stakeholder (§5.2.2, p. 10), so a law is a valid Source.
3. **Requirements without evidence are allowed, labelled honestly.** Their Source says "Team analysis, no elicitation evidence" and they must give a Rationale (§6.4.3.3, p. 37: "both the source and rationale for each requirement need to be captured"). Review approves or rejects them. A goal may be created only when it has its own Source; no goal exists just to give requirements a parent.
4. **A section with nothing to propose says "No requirements identified" and why**, instead of being filled.
5. **No new stakeholder requirement from elicitation without a finding.** No new elicitation session is planned, so StRS Operational constraints and Operational quality stay empty unless an existing finding supports an item. The GDPR stakeholder requirement (decision 9) is the exception, because its source is the law.
6. **Rejected issues stay rejected; new items start from zero.** None gained a source since rejection. A new item covering similar ground notes "Related: #N (rejected)". The OWASP session and password items (#177, #197–#201 and siblings) stay dead: UPorto single sign-on covers sessions and passwords.

### What to add, in order

7. **Vertical gaps first.** Refine the four stakeholder requirements without children:
   - #75 REQ-STK-008 (assess a peer's reliability) and #17 REQ-STK-027 (review a peer's task history and feedback) share one set of system requirements, each tracing to both (allowed by decision 2). Example: show a peer's completed and cancelled task counts and feedback.
   - #35 REQ-STK-025 (share feedback) and #38 REQ-STK-026 (report content) each get their own.
   - Exact wording is drafted in the ticket sessions.
8. **Then horizontal gaps implied by existing items.** Interface requirements for:
   - UPorto single sign-on (from #196 REQ-SYS-025);
   - the source of enrolment status (from #115 REQ-SYS-028).

   The notification channel stays open: its evidence (F-I12-05, an open question) points to WhatsApp, which we cannot promise to integrate with. The Interface section lists it as an open issue.
9. **Personal data (GDPR).**
   - New goal: **"Students control what personal data the platform keeps about them"**, beside G-005, not under it. Source: F-I12-04 (trust depends on knowing the person and the task's risk), the GDPR, and team analysis. Why it matters to students: availability slots, the "New to UPorto" flag, task history and feedback together tell strangers who is new, alone and free, and when.
   - New stakeholder: **Data protection authority** (CNPD), in the StRS Stakeholders section.
   - One REQ-STK under §9.4.11 *Operational policies and rules* refining the goal, Source citing the GDPR articles, verified by inspection against the law.
   - Four system requirements under it, no more:
     - Art. 13: tell students at sign-up what is collected and why;
     - Art. 5(1)(e): stated retention limit for task history and feedback (also fills Logical database);
     - Art. 15: give a student access to their data;
     - Art. 17: erase a student's personal data on request.
   - Out of scope: data portability, consent mechanics, Art. 32 security measures (too vague to verify without catalogs), new visibility rules (#74 REQ-SYS-014 needs helpers to see the flag).
10. **Proposals without evidence (decision 3) for three empty sections:**
    - **Portability:** works in current mobile browsers (weak link: F-I12-05, students arrange help from their phones);
    - **Service availability:** a team-chosen target, such as up during the academic term;
    - **Usability:** accessibility to WCAG 2.1 AA, without #190's claim that Decreto-Lei n.º 83/2018 applies. Related: #190 (rejected).

    Reliability, Maintainability, Design constraints (beyond SSO) and Other attributes say "No requirements identified" with the reason.

### Evidence

11. *Superseded by the [evidence grilling record](2026-12-16-evidence-redesign.md): Evidence is now an Origin and a Certainty, graded from where each cited ID is defined.* **Grade each requirement's Evidence, calculated, not typed.** `scripts/report-items.py` derives it from the IDs in Source and prints it as a column in the report's traceability matrix. No board field: nothing to backfill and nothing to drift. Values, strongest first; the strongest one present wins, and an item citing only its parent takes the parent's value:
    - `Stakeholder statement`: `R…`, `I…-M…`, `Obs`, or a finding `F-…` built on them;
    - `Regulation`: a law;
    - `Unconfirmed`: only beliefs `B…` or workshop open questions (`W-…` marked "open question");
    - `Team analysis`: nothing outside the team.

    The script flags a `Team analysis` item with an empty Rationale. Prompted by the data: many active items (for example REQ-SYS-006, 009, 027) cite only open questions, which a plain "Elicitation" value would hide.

## Open points for the tickets

- Verify the GDPR article numbers against Regulation (EU) 2016/679, and whether to name the CNPD or "the supervisory authority".
- ~~Verify the 29148 quotations above against the PDF.~~ Done in #261; one page corrected.

## Glossary and ADR

- Added **Data protection authority** (Stakeholders) and **Evidence (of a requirement)** (Requirements) to `GLOSSARY.md`.
- Added [ADR 0002](../adr/0002-29148-over-team-conventions.md): 29148 decides over our requirement conventions.

## Proposed changes for the closing round

- `.github/ISSUE_TEMPLATE/requirement.yaml` and `goal.yaml`: Source description accepts a regulation citation or "Team analysis, no elicitation evidence"; Rationale required when Source is team analysis; "Derives from" accepts several parents.
- `docs/agents/issue-tracker.md`: drop the one-parent and goal-required rules; describe Evidence.
- `scripts/report-items.py` and `scripts/test-report-items.py`: the Evidence column and the missing-Rationale flag.
- `report/3-StRS.md`: Data protection authority in Stakeholders. `report/4-SRS.md`: "No requirements identified" text for the sections in decision 10, and the notification-channel open issue under Interface requirements.

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.
