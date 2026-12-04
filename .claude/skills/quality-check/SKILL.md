---
name: quality-check
description: Quality check of one goal, scenario or requirement (REQ-STK, REQ-SYS, REQ-QLT) issue with every check that fits - its artefact rules, its traceability and its consistency. Use when asked to quality-check an issue (`quality-check #N`) or to run all the checks on one issue, and when add-requirements verifies an issue it wrote.
---

# Quality check

The umbrella over the three checking skills (decision 14 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)). It owns no rule: each rule lives in the skill that applies it. This skill picks the checks that fit, runs them, and merges their findings. Terms follow `GLOSSARY.md`. It only reads: it prints findings in chat and writes nothing to GitHub or to any file.

| Invocation | Mode |
|---|---|
| `quality-check #N` | **One issue**, inline (decision 16): steps 1–4 below. |
| `quality-check` (no issue) | **Full check** (decision 15): see [Full check](#full-check). |

For `docs/pohl/system-context.md`, run `check-artefact` on it directly: it has no links for the other checks to read.

## 1. Decide which checks apply

Read issue N once:

```sh
gh issue view <N> --json number,title,state,labels,body
```

The checks apply only when all of these hold:

- It has exactly one `type:` label, and that label is one of the five artefact types below.
- Its body follows the template the label names. Look for the field heading in the table.

| Label | Template | The body has |
|---|---|---|
| `type:goal` | `goal.yaml` | `### Goal Statement` |
| `type:scenario` | `scenario.yaml` | `### Goal satisfaction` and `### Goal satisfied` |
| `type:req-stakeholder` | `requirement.yaml` | `### Statement`, and `stakeholder` under `### Type` |
| `type:req-system` | `requirement.yaml` | `### Statement`, and `system` under `### Type` |
| `type:req-quality` | `requirement.yaml` | `### Statement`, and `quality` under `### Type` |

Otherwise say why no check applies, and stop:

- a `type:task`, `type:baseline`, `type:change` or other non-artefact label;
- no `type:` label;
- more than one `type:` label;
- a label that disagrees with the template.

Run none of the three skills in that case.

## 2. Run the checks

Run each skill below on issue N in its single-issue mode, in this order. Follow each one's `SKILL.md` in full, including its hard stops: a missing Pohl transcription or a missing `docs/pohl/system-context.md` stops the whole run. Keep each skill's rows and report sections for steps 3 and 4; the merged report in step 4 is the only one printed.

1. **`check-artefact`** on issue N: its template, Pohl's rules for its type, system context alignment, and the §16.3 criteria one artefact shows.
2. **`check-traceability`** on issue N's links both ways: `python3 .claude/skills/check-traceability/check-links.py <N>`, then that skill's step 3 to confirm or drop each finding.
3. **`check-consistency`** in one-issue mode: issue N against the issues it links to.

A skill that says none of its checks apply to N adds no rows; name it under **Checks run**. One example is `check-consistency` on a `status:rejected` artefact.

Note the time, in UTC, when you start step 2 (`2026-12-04 12:19 UTC`). The checks read GitHub one after another, so an edit to an issue during the run can make two checks see different states. When a row looks stale, re-read that issue and drop the stale row.

## 3. Merge the findings

Put every kept row from the three skills into one table, with these columns:

| Issue | Field | Check | Rule | Problem | Suggested fix |
|---|---|---|---|---|---|

- **Issue**: `#N ID`. Use every artefact involved for a `check-consistency` row.
- **Field**: the template field, or each artefact's field.
- **Check**: `artefact`, `traceability` or `consistency`.
- **Rule, Problem, Suggested fix**: as the skill wrote them. Keep the quoted words and the page. When a fix gives two ways, keep both: Alef picks.

The three skills split the rules so that a defect has one owner. Some still overlap, for example an empty Source that `check-artefact` reports under §16.3 Complete and `check-traceability` reports under Source. When two rows name the same field of the same issue with the same problem, merge them into one row. The merged row cites every rule and lists every check (`artefact, traceability`). Never merge two different problems in one field.

Order the rows:

1. Issue N's own rows. Among them, severe ones first: a contradiction (consistency rules 1, 2, a goal conflict), a broken reference or link disagreement, and a rule broken outright. Then borderline ones.
2. Rows about other issues, such as a parent whose "Refined by" leaves N out. These come from `check-traceability`.

## 4. Report

Print, in chat:

0. **Run.** Issue `#N ID`, its type, the time from step 2, and the issues `check-consistency` read.
1. **Findings.** The merged table from step 3. Write "None" when it is empty.
2. **Checks run.** One line per skill: run, or not applicable and why.
3. **Met.** The rules that hold, one line per skill, taken from each skill's report.
4. **Scenario types.** For a scenario only: `check-artefact`'s scenario types section, as written.
5. **Dropped.** The findings `check-traceability` dropped, each with the reason. Omit when none.
6. **Template suggestion candidates.** From `check-artefact` and `check-consistency`, each once. Name the issue that already raised it, such as #149. Omit when none.
7. **Not judged.** *Correct* and *agreed*: only stakeholders can confirm them (p. 300). *Up to date* (p. 301). Traceability to later phases: the project has no design, code or tests. Issues that link to N without N linking back: `check-consistency` didn't read them. Then each skill's leads, one line each.
8. **Map gaps.** From all three skills, each once. Omit when none.

Fixes go through the writing skills, with Alef's OK on each draft: `write-goal`, `write-scenario`, `write-requirement`, `decompose-goal`, and `mattpocock-skills:domain-modeling` for `GLOSSARY.md`. This skill changes nothing.

## Full check

<!-- Ticket #137 fills this section: the no-argument full check runs as a saved workflow (`.claude/workflows/`), opted into by invoking it, and writes the committed report `docs/quality-checks/<date>.md` (decision 15). -->

Not built yet (#137). When `quality-check` runs with no issue, say so and stop. Offer instead:

- `check-traceability` and `check-consistency` on the whole set;
- `quality-check #N` on single issues.
