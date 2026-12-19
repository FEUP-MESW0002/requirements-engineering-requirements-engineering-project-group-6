# Pohl mode for `write-requirement`

Part of the `write-requirement` skill: read [`SKILL.md`](SKILL.md) for the steps. Use this file only when Alef asks for a Pohl draft or a Pohl check of a requirement ([ADR 0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md); decision 2 of the [grilling record](../../../docs/grilling/2026-12-19-29148-only-requirements.md)). It replaces or adds to these parts of `SKILL.md`. The rest stays: the clause, the derived fields and the Pandoc citations still apply.

A REQ-STK in Pohl mode is a usage-level goal: draft it through the `write-goal` skill, which keeps Pohl's goal rules.

## Step 1: read Pohl too

Read `.claude/skills/check-artefact/requirement-rules.md`, then the Pohl spreads `check-artefact` step 3 lists for every artefact and for REQ-SYS or REQ-QLT. Also read §13.2.2, how solution-oriented requirements are elicited from scenarios and goals (pp. 218–219, `pp-218-219`). If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Read `docs/pohl/system-context.md` in full. If it is missing, stop and point to the `write-system-context` skill (decision 10 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)).

## Step 3: Pohl's type and the system context

Pohl's Rule 1 (`requirement-rules.md`) sorts a service, a reaction to input or a behaviour from a quality property. When the need holds both, draft them as two requirements and say so (Rule 2). Pohl's type never overrides the clause: when it disagrees with the type the clause-to-type table derives, report the clash and keep the table's type.

Before writing the body, check the draft against `docs/pohl/system-context.md` (decision 9 of the system context grilling). When the draft would add behaviour outside the system boundary (Section 2.2, §5.2 pp. 66–68), assume a placement for a system/context grey-zone item (Section 3), pull an item from the irrelevant environment or the context/irrelevant-environment grey zone into the context (Sections 5–6, §5.3 pp. 69–70, Hint 5-2), or clash with a context facet (Section 7, §6.2 pp. 77–79), pause and ask Alef whether to:

1. keep it outside the system boundary, and narrow or drop the draft;
2. move it inside, and update `docs/pohl/system-context.md` through `write-system-context` (Hint 5-1, p. 68); or
3. leave it in the grey zone as an open stakeholder question.

The Statement follows Pohl's pattern `[<When>] the system shall <process> <object>` (Rules 5–7), and each Acceptance Criteria bullet is an objective test (Rule 8, §16.4, p. 302).

## Step 4: Pohl self-check

Ask `check-artefact` for a Pohl check of the draft: `requirement-rules.md`, the system context alignment and the §16.3 criteria. Run it after the 29148 check, and report both.
