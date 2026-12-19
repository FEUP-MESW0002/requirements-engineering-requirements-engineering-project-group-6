---
name: ask-pohl
description: Ask which requirements-engineering skill or flow fits your situation. A router over the RE skills in this repo.
disable-model-invocation: true
---

# Ask Pohl

You don't remember every requirements-engineering skill, so ask.

Before stating what a skill does or recommending a step be skipped, read that skill's `SKILL.md`: the summaries here are for orientation only. Never recommend skipping a precondition (the Pohl book transcription or `docs/pohl/system-context.md`).

A **flow** is a path through the skills. Most RE work travels along one **main flow** from elicitation to quality checks, with **on-ramps & guardrails** for boundary, glossary, and template issues, and **preconditions** underneath. Skills not yet merged on `t3/pohl-requirements-skills` are marked **planned** with their GitHub issue number.

## The main flow: elicitation → quality check

1. **Elicitation** (`docs/11-requirements-elicitation/`):
   - **`/elicitation-consistency`**: run after editing any elicitation doc and always before committing (`AGENTS.md`). Checks dependent prose mentions, claims vs. transcripts, `scripts/check-elicitation.py`, and an independent review.
   - **`/fix-elicitation-issues`**: full audit-and-fix loop over the elicitation docs when you want to find and resolve inconsistencies across clusters until a confirmation run comes back clean.

2. **System context** (`docs/pohl/system-context.md`, Pohl ch. 4–6):
   - **`/write-system-context`**: create or refine `docs/pohl/system-context.md` (system vision, system boundary, context boundary, grey zones, illustrative irrelevant environment, four context facets × three aspect categories), align stakeholder roles with `GLOSSARY.md`, and self-check with `check-artefact`.

3. **Goals** (`type:goal` and `type:req-stakeholder` issues):
   - **`/add-requirements`**: the umbrella over steps 3–5. Takes one need (an elicitation finding, say), places it in the goal tree under an existing goal or as a new goal, then runs the skills below in Pohl's order: goal, scenarios, requirements. All writes go through those skills.
   - **`/write-goal`**: draft or revise one goal issue, or a `REQ-STK` in Pohl mode, to Pohl's goal rules, check it against `docs/pohl/system-context.md`, and self-check with `check-artefact`.
   - **`/decompose-goal`**: split an abstract or overloaded goal into sub-goals (AND/OR decomposition), assign goal levels, and find goal dependencies across issues. Delegates all issue writes to `write-goal` and `write-scenario`.

4. **Scenarios** (`type:scenario` issues):
   - **`/write-scenario`**: classify and draft or revise one scenario issue to Pohl's eleven scenario rules, check it against `docs/pohl/system-context.md`, and self-check with `check-artefact`.
   - **`/elaborate-scenarios`**: start from one main scenario and find its missing alternative, exception, negative, and misuse scenarios under the same goal. Writes the ones Alef picks via `write-scenario`.

5. **Solution-oriented requirements** (`type:req-system`, `type:req-quality` issues):
   - **`/write-requirement`**: draft or revise one requirement (`REQ-STK`, `REQ-SYS` or `REQ-QLT`) in ISO/IEC/IEEE 29148 terms, placed by its clause, and self-check with `check-artefact`; Pohl's frame and the system context only on request.

6. **Quality checks** (read-only; requirements against ISO/IEC/IEEE 29148 by default, goals and scenarios against Pohl and the system context, plus links):
   - **`/check-artefact`**: read-only quality check of one goal, `REQ-STK`, scenario, `REQ-SYS`, `REQ-QLT` issue, or `docs/pohl/system-context.md`. Requirements are checked against 29148 by default (Pohl only on request); goals, scenarios and the system context against Pohl's rules, system context alignment and §16.3 criteria. Writing skills also call it as their self-check.
   - **`/check-traceability`**: read-only check of the links across goal, scenario and requirement issues: the goal tree, a scenario for every goal, sources, broken or stale references, and sub-issue links that disagree with the body fields. Runs on the whole set or on one issue's links both ways, through `.claude/skills/check-traceability/check-links.py`.
   - **`/check-consistency`**: read-only check across goals, scenarios and requirements, or one issue against the issues it links to: contradicting requirements, goal conflicts and obstructions, glossary terms used inconsistently, redundancy (Pohl §17.3, §7.4).
   - **`/quality-check #N`**: the umbrella over the three checks above for one issue. Picks the checks that fit its `type:` label, runs them, and merges their findings into one table. With no issue (`/quality-check`), it runs the full check of every issue as the saved workflow `quality-check-full`, on one snapshot, and writes the report `docs/quality-checks/<date>.md`.

## On-ramps & guardrails

Reach for these whenever a smell or friction shows up mid-flow:

- **Something feels too transactional, gig-like, or outside the system boundary** (a goal, scenario, or requirement crosses the **system boundary**, assumes a placement in the **grey zone**, or clashes with a **context facet**) → check or refine `docs/pohl/system-context.md` via **`/write-system-context`**. When a Pohl writing skill hits this, it pauses for the 3-way decision:
  1. **Keep it outside the system boundary** and narrow or drop the artefact;
  2. **Move it inside the system boundary** and update `docs/pohl/system-context.md` (checking impact on existing artefacts); or
  3. **Leave it in the grey zone** as an open stakeholder question.
- **A domain term or stakeholder role is fuzzy, overloaded, or missing** → update **`GLOSSARY.md`** (with Alef's OK). `write-system-context` checks stakeholder roles against `GLOSSARY.md`, and `check-artefact` flags _Avoid_ terms under §16.3 Comprehensible.
- **A GitHub issue template lacks a Pohl field or defines it differently** → raise a **template suggestion** as a `type:change` issue following `docs/agents/template-suggestions.md` and [ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md). Never silently edit `.github/ISSUE_TEMPLATE/` or add extra sections to an issue body.
- **Approval before writes**: reading is free; every GitHub write (`gh`) and every edit to `docs/pohl/system-context.md` or `GLOSSARY.md` waits for explicit approval. Never push to git without asking.

## Preconditions

Every Pohl writing and checking skill enforces two hard-stops:

1. **Local Pohl transcription (`docs/books/pohl-2010-md/`)**: gitignored and read through `docs/references/pohl-2010/map.md`. If required spreads are missing, skills stop and point to `docs/books/README.md`.
2. **System context (`docs/pohl/system-context.md`)**: required before writing or checking any goal, `REQ-STK`, scenario, `REQ-SYS`, or `REQ-QLT`. If missing, skills stop and point to **`/write-system-context`**.
