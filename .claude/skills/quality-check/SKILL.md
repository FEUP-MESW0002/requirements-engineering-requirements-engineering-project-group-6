---
name: quality-check
description: Quality check of one goal, scenario or requirement (REQ-STK, REQ-SYS, REQ-QLT) issue with every check that fits - its artefact rules, its traceability and its consistency. Requirements are checked against ISO/IEC/IEEE 29148 by default, and against Pohl only on request. Use when asked to quality-check an issue (`quality-check #N`) or to run all the checks on one issue, when add-requirements verifies an issue it wrote, and with no issue (`quality-check`) to check every issue and write the report under docs/quality-checks/.
---

# Quality check

The umbrella over the three checking skills (decision 14 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)). It owns no rule: each rule lives in the skill that applies it. This skill picks the checks that fit, runs them, and merges their findings. Terms follow `GLOSSARY.md`. It only reads GitHub, never writes to it. Checking one issue prints the findings in chat and writes no file; the full check writes one report file.

| Invocation | Mode |
|---|---|
| `quality-check #N` | **One issue**, inline (decision 16): steps 1–4 below. |
| `quality-check` (no issue) | **Full check** (decision 15): see [Full check](#full-check). |

**Frame.** Requirements (REQ-STK, REQ-SYS, REQ-QLT, posted group issues included) are checked against ISO/IEC/IEEE 29148 by default, and goals and scenarios against Pohl ([ADR 0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md); decision 10 of the [29148 grilling](../../../docs/grilling/2026-12-19-29148-only-requirements.md)). When Alef asks for a Pohl check (`quality-check #N pohl`), pass that request to `check-artefact` and `check-consistency`, which then add Pohl's requirement rules.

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

Run each skill below on issue N in its single-issue mode, in this order. Follow each one's `SKILL.md` in full, including its hard stops: a missing Pohl transcription, a missing 29148 Markdown reference (`docs/books/iso-29148-md/`) for a requirement, or a missing `docs/pohl/system-context.md` for a goal or scenario stops the whole run. Keep each skill's rows and report sections for steps 3 and 4; the merged report in step 4 is the only one printed.

1. **`check-artefact`** on issue N. A requirement: the 29148 rules of `requirement-rules-29148.md`. A goal or scenario: its template, Pohl's rules for its type, system context alignment, and the §16.3 criteria one artefact shows.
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
- **Rule, Problem, Suggested fix**: as the skill wrote them. Keep the quoted words and the page, and a 29148 citation in its Pandoc form (`[@iso29148, sec. 5.2.5, p. 12]`). When a fix gives two ways, keep both: Alef picks.

The three skills split the rules so that a defect has one owner. Some still overlap, for example an empty Source that `check-artefact` reports under §16.3 Complete and `check-traceability` reports under Source. When two rows name the same field of the same issue with the same problem, merge them into one row. The merged row cites every rule and lists every check (`artefact, traceability`). Never merge two different problems in one field.

Order the rows:

1. Issue N's own rows. Among them, severe ones first: a contradiction (consistency rules 1, 2, 6, a goal conflict), a broken reference or link disagreement, and a rule broken outright. Then borderline ones.
2. Rows about other issues, such as a parent whose "Refined by" leaves N out. These come from `check-traceability`.

## 4. Report

Print, in chat:

0. **Run.** Issue `#N ID`, its type, the time from step 2, and the issues `check-consistency` read.
1. **Findings.** The merged table from step 3. Write "None" when it is empty.
2. **Checks run.** One line per skill: run, or not applicable and why.
3. **Met.** The rules that hold, one line per skill, taken from each skill's report.
4. **Scenario types.** For a scenario only: `check-artefact`'s scenario types section, as written.
5. **Dropped.** The findings `check-traceability` dropped, each with the reason. Omit when none.
6. **Divergences.** For a requirement, from `check-artefact` and `check-consistency`, each once: known ones by their entry in `docs/references/29148-divergences.md`, new ones marked **new** with their clause and page. Omit when none.
7. **Template suggestion candidates.** From `check-artefact` and `check-consistency`, each once. Name the issue that already raised it, such as #149. Omit when none.
8. **Not judged.** *Correct* and *agreed*: only stakeholders can confirm them (p. 300; for a requirement, _Correct_ [@iso29148, sec. 5.2.5, p. 13]). *Up to date* (p. 301). Traceability to later phases: the project has no design, code or tests. Issues that link to N without N linking back: `check-consistency` didn't read them. Then each skill's leads, one line each.
9. **Map gaps.** From all three skills, each once. Omit when none.

Fixes go through the writing skills, with Alef's OK on each draft: `write-goal`, `write-scenario`, `write-requirement`, `decompose-goal`, and `mattpocock-skills:domain-modeling` for `GLOSSARY.md`. This skill changes nothing.

## Full check

`quality-check` with no issue checks every open goal, scenario and requirement issue (decision 15), except those labelled `status:rejected`: a rejected artefact no longer states anything, as `check-consistency` says. The saved workflow [`quality-check-full`](../../workflows/quality-check-full.js) does the work; invoking this mode opts into running it. It:

1. reads every issue, with its sub-issue links and comments, once into a snapshot file (`check-links.py --save-snapshot`), so every check sees the same state;
2. runs `check-artefact`, with the 29148 rules for requirements, with one agent per `area:` label, plus one for the issues with no area, each applying step 1 above to each of its issues first. An issue with several `area:` labels is checked once, by the agent of its first area in alphabetical order;
3. runs one agent for `check-traceability` (`check-links.py --snapshot`) and one for `check-consistency` in whole-set mode, both on the snapshot;
4. merges the rows as step 3 above says, and writes the report `docs/quality-checks/<date>.md`, dated from the snapshot. Each row names the issue, the rule with its page and a suggested fix. The report records the snapshot time and ends with the criteria it couldn't check.

It never writes to GitHub: no comment, label or edit on any issue.

### Run it

1. **Root.** `git rev-parse --show-toplevel`, the checkout you are in. The root decides which skills and workflow run and where the report lands, so it stays this checkout. It must hold `docs/pohl/system-context.md`, `docs/books/pohl-2010-md/` and `docs/books/iso-29148-md/`. The books are gitignored; `python3 scripts/setup-books.py` links them into a fresh worktree, and `docs/books/README.md` says how to get them the first time. Without a book, stop and point to that README.
2. **Run** the `quality-check-full` workflow with `{root, snapshotFile}`, where `snapshotFile` is `issues-snapshot.json` in your scratchpad directory, never inside the repo. Wait for it.
3. **Read the result.**
   - `stopped`: a required input is missing (a book, the system context, or the snapshot). Say which, and stop.
   - `report` empty: the report agent failed. Say so; resuming the run reuses the finished checks.
   - `gaps`: issues or checks the run didn't cover. Say the report is incomplete there; it lists them under **Checks run**.
4. **Show** the report's path and row count, and its findings per issue in a line each, as the report states them.
5. **Commit** the report only on Alef's OK: `docs(quality-checks): add the <date> quality check report`. Never push without asking.

Fixes go through the writing skills, one issue at a time, with Alef's OK on each draft, as in step 4 above.
