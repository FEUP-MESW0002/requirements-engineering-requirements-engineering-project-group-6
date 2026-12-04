---
name: ask-pohl
description: Ask which requirements-engineering skill or flow fits your situation. A router over the RE skills in this repo.
disable-model-invocation: true
---

# Ask Pohl

You don't remember every requirements-engineering skill, so ask.

Before stating what a skill does or recommending a step be skipped, read that skill's `SKILL.md`: the summaries here are for orientation only. Never recommend skipping a precondition (the Pohl book transcription or `docs/wiki/System-Context.md`).

A **flow** is a path through the skills. Most RE work travels along one **main flow** from elicitation to quality checks, with **on-ramps & guardrails** for boundary, glossary, and template issues, and **preconditions** underneath. Skills not yet merged on `t3/pohl-requirements-skills` are marked **planned** with their GitHub issue number.

## The main flow: elicitation → quality check

1. **Elicitation** (`docs/11-requirements-elicitation/`):
   - **`/elicitation-consistency`**: run after editing any elicitation doc and always before committing (`AGENTS.md`). Checks dependent prose mentions, claims vs. transcripts, `scripts/check-elicitation.py`, and an independent review.
   - **`/fix-elicitation-issues`**: full audit-and-fix loop over the elicitation docs when you want to find and resolve inconsistencies across clusters until a confirmation run comes back clean.

2. **System context & GitHub Wiki** (`docs/wiki/System-Context.md`, Pohl ch. 4–6):
   - **`/write-system-context`**: create or refine `docs/wiki/System-Context.md` (system vision, system boundary, context boundary, grey zones, illustrative irrelevant environment, four context facets × three aspect categories), align stakeholder roles with `GLOSSARY.md`, and self-check with `check-artefact`.
   - **`scripts/sync-wiki.sh`**: publish `docs/wiki/` to the repository's GitHub Wiki (`.wiki.git`) on demand. Always previews the diff (supports `--dry-run`) and requires explicit interactive confirmation (`yes`) before committing and pushing — never run a push without explicit approval.

3. **Goals** (`type:goal` and `type:req-stakeholder` issues):
   - **`/write-goal`**: draft or revise one goal or `REQ-STK` issue to Pohl's goal rules, check it against `docs/wiki/System-Context.md`, and self-check with `check-artefact`.
   - **`/decompose-goal`**: split an abstract or overloaded goal into sub-goals (AND/OR decomposition), assign goal levels, and find goal dependencies across issues. Delegates all issue writes to `write-goal` and `write-scenario`.

4. **Scenarios** (`type:scenario` issues):
   - **`/write-scenario`**: classify and draft or revise one scenario issue to Pohl's eleven scenario rules, check it against `docs/wiki/System-Context.md`, and self-check with `check-artefact`.
   - **`/elaborate-scenarios`**: start from one main scenario and find its missing alternative, exception, negative, and misuse scenarios under the same goal. Writes the ones Alef picks via `write-scenario`.

5. **Solution-oriented requirements** (`type:req-system`, `type:req-quality` issues):
   - **`write-requirement`** *(planned — #133)*: draft or revise one `REQ-SYS` or `REQ-QLT` issue against Pohl's rules and `docs/wiki/System-Context.md`.
   - **`add-requirements`** *(planned — #138)*: derive solution-oriented requirements across goals and scenarios.

6. **Quality checks** (read-only checks against Pohl, system context, and links):
   - **`/check-artefact`**: read-only quality check of one goal, `REQ-STK`, scenario, `REQ-SYS`, `REQ-QLT` issue, or `docs/wiki/System-Context.md` against Pohl's rules, system context alignment, and §16.3 criteria. Writing skills also call it as their self-check.
   - **`check-traceability`** *(planned — #134)*: full traceability check across requirements artefacts. A standalone helper script already exists at `.claude/skills/check-traceability/check-links.py` to check reciprocal `Related scenario` lines and agreement between `Refined by`/`Derives from` fields and GitHub sub-issue links.
   - **`check-consistency`** *(planned — #135)*: cross-artefact consistency check.
   - **`quality-check`** *(planned — #136 single-issue, #137 full repo & first report)*: combined quality check across artefact rules, traceability, and consistency.

## On-ramps & guardrails

Reach for these whenever a smell or friction shows up mid-flow:

- **Something feels too transactional, gig-like, or outside the system boundary** (a goal, scenario, or requirement crosses the **system boundary**, assumes a placement in the **grey zone**, or clashes with a **context facet**) → check or refine `docs/wiki/System-Context.md` via **`/write-system-context`**. When a Pohl writing skill hits this, it pauses for the 3-way decision:
  1. **Keep it outside the system boundary** and narrow or drop the artefact;
  2. **Move it inside the system boundary** and update `docs/wiki/System-Context.md` (checking impact on existing artefacts); or
  3. **Leave it in the grey zone** as an open stakeholder question.
- **A domain term or stakeholder role is fuzzy, overloaded, or missing** → update **`GLOSSARY.md`** (with Alef's OK). `write-system-context` checks stakeholder roles against `GLOSSARY.md`, and `check-artefact` flags _Avoid_ terms under §16.3 Comprehensible.
- **A GitHub issue template lacks a Pohl field or defines it differently** → raise a **template suggestion** as a `type:change` issue following `docs/agents/template-suggestions.md` and [ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md). Never silently edit `.github/ISSUE_TEMPLATE/` or add extra sections to an issue body.
- **Approval before writes**: reading is free; every GitHub write (`gh`), edit to `docs/wiki/System-Context.md` or `GLOSSARY.md`, and `scripts/sync-wiki.sh` push waits for explicit approval. Never push to git or `.wiki.git` without asking.

## Preconditions

Every Pohl writing and checking skill enforces two hard-stops:

1. **Local Pohl transcription (`docs/books/pohl-2010-md/`)**: gitignored and read through `docs/references/pohl-2010/map.md`. If required spreads are missing, skills stop and point to `docs/books/README.md`.
2. **System context (`docs/wiki/System-Context.md`)**: required before writing or checking any goal, `REQ-STK`, scenario, `REQ-SYS`, or `REQ-QLT`. If missing, skills stop and point to **`/write-system-context`**.
