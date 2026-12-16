# ISO/IEC/IEEE 29148 decides over our own requirement conventions

Status: proposed, pending the group's review of the 2026-12-16 grilling record.

Where our issue templates and board conventions are stricter than ISO/IEC/IEEE 29148:2018, the standard wins. A system or quality requirement may trace to more than one parent, or straight to a stakeholder need (§6.4.3.5, pp. 40–41). A stakeholder requirement need not sit under a goal. A requirement with no elicitation evidence may be proposed if its Source says so ("Team analysis, no elicitation evidence") and it gives a Rationale (§6.4.3.3, p. 37; §5.2.8.2, p. 15); review then approves or rejects it. A regulator is a stakeholder (§5.2.2, p. 10), so a law is a valid Source. We chose this because filling the SRS's empty sections needs requirements that our conventions forbid but the standard allows, and the course grades conformance to the standard.

## Considered Options

- **Keep the conventions strict** (one REQ-STK parent, Source limited to findings, beliefs and stakeholders): the empty SRS sections stay empty, and GDPR obligations have nowhere to hang.
- **Write catalog-derived requirements, as before**: rejected on #176, #185, #190 and #191 because the Source named no stakeholder, and it would repeat that failure.

## Consequences

- Reviewers can no longer assume a requirement has elicitation evidence. The report's traceability matrix shows each item's **Evidence**, calculated from its Source, and flags a team-analysis item with no Rationale.
- Clause and page references were checked against the PDF on 2026-12-16. §6.4.3.3 is on p. 37, not p. 38 as first written; the same sentence also appears in §6.3.3.7, p. 34.
