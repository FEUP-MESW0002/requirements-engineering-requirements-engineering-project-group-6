---
name: check-traceability
description: Quality check of the links across the goal, scenario and requirement issues - the goal tree, a scenario for every goal, sources, broken or stale references, and sub-issue links that disagree with the body fields. Use when asked to check traceability, links or the goal tree, of the whole set or of one issue, and when quality-check needs the traceability findings.
---

# Check traceability across the issues

A **quality check** of the links between the goal, scenario and requirement (REQ-STK, REQ-SYS, REQ-QLT) issues. Links follow `main`'s templates: a sub-issue link plus the body field ("Refined by", "Derives from", "Goal satisfied"), and `Related scenario` lines in a scenario's References (decision 10 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)). Terms follow `GLOSSARY.md`. One artefact's own rules belong to `check-artefact`. This skill only reads: it prints findings in chat and writes nothing to GitHub or to any file.

[`check-links.py`](check-links.py) does the checks. It reads every issue, open and closed, with its sub-issue links, into one snapshot, so every check sees the same state. Its findings are the check: read the issues only to confirm them (step 3).

## 1. Find the book

Check that `docs/books/pohl-2010-md/` holds these spreads. If one is missing, stop: say the check needs Pohl's transcription and point to `docs/books/README.md`. Never check without the book.

| Rule the script cites | Page | Spread |
|---|---|---|
| §7.3 AND/OR decomposition, n ≥ 2 | p. 107 | `pp-106-107` |
| Tab. 11-2, scenario template (related scenarios) | pp. 172–173 | `pp-172-173` |
| Hint 11-3: relate each scenario with its goals, and check that each goal is satisfied by some scenario; source is a basic attribute | p. 174 | `pp-174-175` |
| §16.3 Traceable: its source and evolution are traceable | p. 300 | `pp-300-301` |
| Tab. 18-1 Identifier; Tab. 18-2 Source | p. 341 | `pp-340-341` |
| Fig. 18-6: a goal's satisfaction is exemplified by one or more scenarios | p. 351 | `pp-350-351` |

Read a spread when a finding is in doubt, or when Alef asks why a rule holds. Cite a page from the `<!-- p. N -->` marker above the passage.

## 2. Run the script

Whole set, every open goal, scenario and requirement issue:

```sh
python3 .claude/skills/check-traceability/check-links.py
```

One issue's links both ways (`quality-check #N` uses this mode): the findings on the issue itself and the findings about it on other issues, such as a parent whose "Refined by" leaves it out, or a scenario that names it as related without the reverse line:

```sh
python3 .claude/skills/check-traceability/check-links.py <N> [<M> ...]
```

The full `quality-check` reads the issues once and saves them, so every check sees the same state. It runs the script on that saved snapshot instead of on GitHub:

```sh
python3 .claude/skills/check-traceability/check-links.py --save-snapshot <file>   # read GitHub once, save, check nothing
python3 .claude/skills/check-traceability/check-links.py --snapshot <file> [<N> ...]
```

After a writing skill's run on the issues it wrote, confirm it reports no finding the run caused. A finding about a field or link the run didn't write is older than the run: list it for Alef instead of fixing it.

Exit `0` means no findings, and `1` means findings. Exit `2` is a `gh` error, an unknown issue, a snapshot file it can't read or write, or an issue with more labels (30), sub-issues (100) or comments (100) than the script reads. On `2`, report the error and stop.

The script checks:

| Check | Finding when | Rule |
|---|---|---|
| Related scenarios | a `Related scenario` line has no reverse line, names a closed issue, or names its own scenario | Scenario template, References; Tab. 11-2, pp. 172–173 |
| Refined by | it misses an open sub-issue, or names an open issue that isn't one | Goal template, Refined by |
| Derives from | it disagrees with the GitHub parent, or it's empty and there's no parent | Requirement template, Derives from; §16.3 Traceable, p. 300 |
| Goal satisfied | it disagrees with the GitHub parent, or the scenario has neither | Scenario template, Goal satisfied; Hint 11-3, p. 174 |
| Goal tree: parent kind | the parent is closed, or the wrong kind: a goal or a REQ-STK goes under a goal, a REQ-SYS or REQ-QLT under a REQ-STK or under a goal with its own Source (a documented stakeholder need, decision 6 of the [29148 grilling](../../../docs/grilling/2026-12-19-29148-only-requirements.md)), and a scenario under a goal | Goal template, Refined by (goal, REQ-STK); Requirement template, Derives from (REQ-SYS, REQ-QLT); Scenario template, Goal satisfied (scenario); §16.3 Traceable, p. 300 (closed parent) |
| Goal tree: Refinement | `leaf` with open sub-goals or REQ-STK; `AND` or `OR` with fewer than two | Goal template, Refinement; §7.3, p. 107 |
| Scenario per goal | no open scenario that isn't `status:rejected` names the goal in Goal satisfied or sits under it | Hint 11-3, p. 174; Fig. 18-6, p. 351 |
| Source | a goal's or requirement's Source is empty, or a scenario's References has no `Source:` line | §16.3 Traceable, p. 300; Tab. 18-2, p. 341; Hint 11-3, p. 174 |
| Source IDs | a `B`, `F-I` or `W-` ID in a source is defined nowhere in `docs/11-requirements-elicitation/` (`00-ids.md`) | §16.3 Traceable, p. 300 |
| Broken or stale references | `#N` names no issue, or a closed one; `#N ID` names an ID that isn't #N's; an artefact ID (`G-`, `SCN-`, `REQ-…-`) belongs to no open issue | §16.3 Traceable, p. 300; Tab. 18-1, p. 341 |

The stale-reference check skips the ID and Changelog fields, which hold history. It also skips a line that says why it cites an old issue or ID ("replaces", "merged", "formerly", "reopened" and the like).

## 3. Confirm the findings

The script reads text, so it can misread a note. For each finding, read the issue's field the finding names (`gh issue view <N> --json body`, or the issue's entry in the snapshot file when the run used one). Then do one of these:

- **Keep it** when the field shows the problem.
- **Drop it** when the field shows that the script misread it, for example a `#N` inside a quoted ID that isn't a reference. List it under **Dropped**, with the reason.

A note inside a link field is still a finding. For example, a "Refined by" line saying an issue is "to be moved in" is a finding, because that field lists only the refining issues. The fix moves the note to the Changelog, or makes the move.

## 4. Report

Print, in chat:

1. **Findings.** The script's table, one row per finding, minus the dropped ones: issue (`#N ID`), field, rule with its page or template field, problem, and suggested fix. Group the rows by issue, most severe first: broken references and link disagreements, then the goal tree, then the missing scenarios and sources. When a fix offers two ways, keep both: Alef picks. `quality-check` reuses these rows as they are. In single-issue mode, rows about other issues come after the issue's own rows.
2. **Dropped.** Each finding dropped in step 3, with the reason. Omit when none.
3. **Not checked.** Traceability to later development phases (§16.3 Traceable, p. 300): the project has no design, code or tests yet. Whether each source supports the artefact: that needs stakeholders. Contradictions between linked issues belong to `check-consistency`.

Fixes are made through the writing skills (`write-goal`, `write-scenario`, `write-requirement`, `decompose-goal`), with Alef's OK on each draft. This skill never fixes anything itself.
