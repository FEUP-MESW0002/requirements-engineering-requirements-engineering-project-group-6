---
status: accepted
---

# Requirement drafts are written in ISO/IEC/IEEE 29148 terms and classified by their clause, not the template type

Every new requirement draft (stakeholder, system or quality) is written and checked only in ISO/IEC/IEEE 29148:2018 terms. That covers its placement in the §9.4 or §9.6 outline, its well-formedness (§5.2.5 to §5.2.7) and its attributes (§5.2.8). Its classification is the clause it answers, such as §9.6.18e Portability, cited with the printed page. Before placing a draft, the drafter reads that clause and quotes the sentence the draft answers. If no clause's text fits, the draft records a misfit instead of being put in the nearest section. The template's Type, ID prefix and `type:req-*` label are not used while drafting. They are derived from the clause when the draft is promoted to an issue. Goals and scenarios stay with Pohl.

This amends [ADR 0006](0006-pohl-skills-work-on-the-issues.md) for requirements. There, the template decides an artefact's format and Pohl decides its quality. It sits beside [ADR 0002](0002-29148-over-team-conventions.md), which says what traceability and Source the standard allows.

We chose this because the course grades conformance to 29148, and mixing frames led to wrong drafts. Ticket `requirements-from-srs/07` forced the template's `stakeholder|system|quality` type and Pohl's rule 1. So all three of its drafts became "quality requirements", and their sections were copied from the ticket without anyone reading the clauses. Reading the clauses changed the drafts:

- §9.6.18b asks for "the factors required to guarantee a defined availability level … such as checkpoint, recovery and restart" (p. 73). The availability draft gave only the level, so it became four drafts.
- §9.6.4 Product perspective says "Describe how the software operates within" its interfaces (p. 68). §9.6.10 says "Specify the software system requirements" (p. 71). So a requirement goes in §9.6.10 to §9.6.18, and its §9.6.4.x interface description is prose in the report.

29148 does not mandate our three-way type either. §5.2.8.2 gives Type only as an example attribute for "categorizing requirements into groups" (p. 15), and §5.2.8.3 lists other example types (pp. 15–16).

## Considered Options

- **Keep Pohl's requirement types and rules, and use 29148 only for placement**: two frames would stay in one draft, and that mix caused the misplacement.
- **Classify by 29148's §5.2.8.3 example types**: they are examples for grouping, not a scheme the standard requires, and the clause already says more.
- **Apply 29148 only to proposals that fill the report's outline**: drafts from other triggers would keep the old frame, and the two kinds would drift apart.
- **Amend ADR 0002**: it is still pending the group's review and answers a different question.

## Consequences

- The skills that write and check requirement drafts change frame. Their Pohl requirement rules stop applying to requirements.
- A goal with its own Source counts as a documented stakeholder need (StRS §9.4.7). So a system or quality requirement may derive straight from it.
- The template's Type, `type:req-*` label and Spec Section are derived from the clause through one table in `docs/agents/issue-tracker.md`. They are derived again whenever the clause changes, and a clause may change at any time.
- A posted requirement's identification (§5.2.8.2, p. 14) is its GitHub issue number, which is never changed or reused. The REQ-… ID is a name tag that stays unchanged when the item is reclassified, so its prefix may no longer match the Type. The rule that the prefix must match the Type is dropped.
- Every divergence between our terms or rules and 29148 is pointed out with its clause, and kept in a register (decisions 12 and 15 of the [grilling record](../grilling/2026-12-19-29148-only-requirements.md)).
