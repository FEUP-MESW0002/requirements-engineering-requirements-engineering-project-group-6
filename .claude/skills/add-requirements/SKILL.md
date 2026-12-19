---
name: add-requirements
description: Take one need, such as an elicitation finding, through the goal tree into goal, scenario and requirement issues. Use when asked to add requirements for a need or an elicitation finding.
---

# Add requirements for one need

One run takes one **need** and carries it through the goal tree in Pohl's order: goal, then scenarios, then requirements (decision 11 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)). A need is a finding (`F-…`, `W-…`), an elicitation record (`R…`) or a belief (`B…`) from `docs/11-requirements-elicitation/`, or a need Alef states in his own words. Terms follow `GLOSSARY.md`. For goals and scenarios, the template decides the format and Pohl decides the quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)). Every requirement, REQ-STK included, is written in ISO/IEC/IEEE 29148 terms through `write-requirement` and placed by the clause it answers ([ADR 0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)). Pohl's requirement frame applies only when Alef asks for it; pass that request on to `write-requirement`.

This skill plans and sequences. Every issue it creates or revises goes through one of these skills, which own the drafting rules, the self-check and the writes:

| Step | Skill | Writes |
|---|---|---|
| Goal | `write-goal` | one goal |
| Goal | `decompose-goal` | sub-goals and moved sub-issues, through `write-goal` and `write-scenario` |
| Scenarios | `write-scenario` | one scenario |
| Scenarios | `elaborate-scenarios` | the alternative, exception, negative and misuse scenarios Alef picks, through `write-scenario` |
| Requirements | `write-requirement` | one requirement: a REQ-STK (StRS §9.4), or a REQ-SYS or REQ-QLT (SRS §9.6), placed by its 29148 clause |

Every `gh` write waits for Alef's OK on the exact draft, in the skill that makes it. Reading is free.

## 1. Read the rules

Read the `SKILL.md` of each skill in the table. Then read, through `docs/references/pohl-2010/map.md`, the spreads on goal–scenario coupling (§12.3, pp. 202–205: `pp-202-203`, `pp-204-205`) and on eliciting requirements from scenarios and goals (§13.2.2, pp. 218–219: `pp-218-219`). If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Read the divergence register, `docs/references/29148-divergences.md`, so that a known divergence isn't reported as new.

Read `docs/pohl/system-context.md` in full. If it is missing, stop and point to the `write-system-context` skill. Never place a need without the system context.

Cite a page from the `<!-- p. N -->` marker above the passage. Each skill in the table reads its own rules and spreads in its step 1 the first time this run uses it, and skips its step 1 on later uses.

## 2. Read the need

**An elicitation ID.** Find where it is defined (`docs/11-requirements-elicitation/00-ids.md` says where each kind of ID lives) and read the definition, every belief and message it cites, and its status (open question, confirmed, out of scope):

```sh
grep -rn '<ID>' docs/11-requirements-elicitation/
```

**A need in Alef's words.** Search the elicitation docs for the findings it rests on, and propose their IDs. The goal and requirement templates' Source field holds elicitation IDs. If none fits, say so, and ask Alef whether to go on with the need as his own statement or to record the finding first; a new finding goes in the elicitation docs and through `elicitation-consistency` before committing (`AGENTS.md`).

Stop and say why, without planning, when the need:

- is marked out of scope (`W-13`, `W-14`), or
- rests only on the simulated interviews (`F-I…` findings and the `I…` messages they cite) and Alef hasn't said to go on: their answers are hypotheses, not evidence (`docs/11-requirements-elicitation/README.md`). Name the open question that would settle it. Workshop IDs (`W-…`, `R…`) come from real stakeholders.

A need that is still an open question (`W-05`, `F-I12-01`) can still get a goal, but no requirement may fix the answer: its limits stay out of the acceptance criteria, as `write-requirement` step 4 says.

## 3. Read the goal tree

Read every open goal, and every issue already citing the need:

```sh
gh issue list --state open --label type:goal --limit 100 --json number,title,body
gh issue list --state all --search '"<ID>" in:body' --limit 100 --json number,title,state,labels
```

For each goal that might hold the need, read its parent and its sub-issues, and the sub-issues of each REQ-STK under it (its REQ-SYS and REQ-QLT):

```sh
gh api repos/{owner}/{repo}/issues/<G>/sub_issues --paginate --jq '.[] | [.number,.title,.state] | @tsv'
gh api repos/{owner}/{repo}/issues/<G>/parent --jq '.number,.title'      # 404 means none
```

Sort what cites the need:

- **Open, not `status:rejected`:** coverage. Read it and say which part of the need it already covers.
- **`status:rejected`:** the team decided against it. Read why. Plan the same artefact again only when Alef asks.
- **Closed:** earlier work, not coverage.

## 4. Place the need

Decide where the need sits in the goal tree, with Pohl's reason and page for each choice.

1. **Covered.** Coverage counts per layer: a goal or REQ-STK, a scenario satisfying it, and the REQ-SYS or REQ-QLT that scenario calls for. If open issues cover every layer, say so and stop. Otherwise the plan covers only the missing layers.
2. **Under an existing goal.** The need serves an open goal's statement. One stakeholder's concrete need becomes a REQ-STK under that goal (`write-requirement`, Create, in a StRS §9.4 clause). A need that gathers several such needs becomes a sub-goal of it. Give the goal level of each new goal (`GLOSSARY.md`, "Goal level"): a sub-goal sits on its super-goal's level or a more concrete one (§7.2, p. 107). If the new sub-issue leaves the goal packing several goals into one (`check-artefact` goal Rule 4, p. 117), plan a `decompose-goal` run on it.
3. **As a new goal.** No open goal's statement covers the need. Propose its statement and goal level, and the goal it refines, if any: a new top-level goal is rare, since most open goals refine `#54 G-001`. Also propose its first REQ-STK (`write-requirement`) when the need is a concrete one.
4. **Revise a goal.** The need changes what an existing goal says, its Success Criteria or its Source. Plan a `write-goal` Revise.

Check the placement against `docs/pohl/system-context.md` as `write-goal` step 3 does: the system boundary, the grey zones and the context facets. A clash pauses the run for that step's 3-way decision before any planning.

## 5. Plan the chain

Plan the runs in Pohl's order, each with its reason:

1. **Goal.** The `write-goal`, `decompose-goal` runs from step 4, and the `write-requirement` runs for the REQ-STK placed there.
2. **Scenarios.** Goals initiate scenarios (§12.3.1, p. 202). For each goal the need touches, check whether an open main scenario already satisfies it. If none does, plan a `write-scenario` run for a positive main scenario of that goal. If one does, plan its revision only when the need changes its interactions. Then plan an `elaborate-scenarios` run on that main scenario, when the need brings exceptional events, failures or misuse to cover (§12.3.2, p. 203).
3. **Requirements.** Requirements are elicited from the scenarios and goals (§13.2.2, p. 218). For each scenario planned or found, plan a `write-requirement` run for every system behaviour or quality property that must hold for it. Its parent is the REQ-STK whose need it serves, or the goal itself when that goal has its own Source: such a goal is a documented stakeholder need, and a software requirement may derive straight from it (decision 6 of the [29148 grilling](../../../docs/grilling/2026-12-19-29148-only-requirements.md); [@iso29148, sec. 6.4.3.5, p. 40]). Name the specification it goes in (StRS or SRS); `write-requirement` reads the clauses and places it, or records a clause misfit. Skip a behaviour or property an open requirement already states. Plan only requirements that a goal or scenario calls for; any other is gold plating (p. 219).

Show Alef, in chat:

1. The need, its source passage and its status.
2. The coverage found in step 3.
3. The tree before and after, as indented lists: `#<n> <ID> <title>`, new items as `(new) <type> <title>`. The writing skills find each new ID at their run.
4. The runs, numbered in order: the skill, the issue it creates or revises, and what changes. For a requirement, its parent and specification.
5. Any system-context flags with the 3-way decision for Alef.

Wait for his OK on the plan. A change he asks for means a new plan.

## 6. Run the chain

Run each planned skill in order, with the issue numbers created by the runs before it: a new goal's number goes to the `write-scenario` run that satisfies it, a new scenario's number to the `write-requirement` runs that derive from it. Each run shows its own draft and waits for Alef's OK, as that skill says.

Re-plan, and show the new plan, when:

- Alef declines or changes a write that later runs depend on.
- A scenario reveals a new sub-goal, a new goal, or a goal to revise (§12.3.4, pp. 204–205). The goal runs come first again, then the scenarios and requirements that depend on them.

## 7. Verify

Run the traceability link-check script on every issue the run created or revised:

```sh
python3 .claude/skills/check-traceability/check-links.py <written issue numbers>
```

Read its findings as [`check-traceability` step 2](../check-traceability/SKILL.md#2-run-the-script) says for a writing skill's run. Then run `quality-check #<n>` on each written issue; requirements get its default 29148 checks. Fix every finding the writing skills could fix, through those skills and with Alef's OK.

Report, as one indented list from goal to requirement, each issue written with its URL and the need's ID, each requirement with its clause. Then the findings left, with why each stays. Then the divergences from 29148 the runs met, each once: known ones by their register entry, new ones marked **new** with our term, what 29148 calls it or that it never mentions it, the clause and page, and the consequence. A new one Alef approved is added to the register by `write-requirement`.
