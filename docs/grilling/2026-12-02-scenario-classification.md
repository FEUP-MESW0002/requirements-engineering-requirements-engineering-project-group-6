# Grilling record: scenario classification

2026-12-02.

**Problem:** #152. The scenario template's `Kind` dropdown (`.github/ISSUE_TEMPLATE/scenario.yaml`) puts Pohl's separate classifications into one list (`main`, `alternative`, `exception`, `negative`, `misuse`), so a scenario can't be, for example, both an exception scenario and a negative scenario. It also says `exception` means "a special event makes the goal fail". Pohl's exception scenario is the opposite: it shows how the system reacts to an exceptional event so that the goal is still satisfied as far as is achievable (§10.7, p. 162). Pohl's scenario types are not mutually exclusive (Ch. 10 intro, p. 148).

`Kind` is also the name of a project-board field (Goal, Requirement, Scenario, Task; `docs/agents/issue-tracker.md`), so the template reused a name the board already uses.

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Decisions

### Template

1. **The team agreed to change the template.** #152 asked for the team's decision before any edit.
2. **`Kind` is split into three required dropdowns**, in the place where `Kind` was:
   - **Goal satisfaction**: `positive`, `negative (allowed)`, `negative (forbidden)`.
   - **Variant**: `main`, `alternative`, `exception`.
   - **Misuse**: `no`, `yes`.

   #152 proposed putting `misuse` in Goal satisfaction. It gets its own field instead, because Pohl defines it separately (§10.3) and it overlaps negative: SCN-006 blocks a hostile student, so its goal is still satisfied.
3. **Misuse is a dropdown, not a checkbox.** A required checkbox in a GitHub issue form has to be ticked, so it can't record "no".
4. **The name `Kind` is dropped from the template**, so it no longer clashes with the board's Kind field.
5. **Exact template text:**

   ```yaml
     - type: dropdown
       attributes:
         label: Goal satisfaction
         description: "positive: the interactions satisfy the goal; negative (allowed): they fail it, and that may happen; negative (forbidden): they fail it, and the system must prevent that"
         options: ["positive", "negative (allowed)", "negative (forbidden)"]
       validations:
         required: true
     - type: dropdown
       attributes:
         label: Variant
         description: "main: the most common way to satisfy the goal; alternative: another sequence for the same goal; exception: how the system reacts to an exceptional event during another scenario to satisfy the goal to the extent achievable"
         options: ["main", "alternative", "exception"]
       validations:
         required: true
     - type: dropdown
       attributes:
         label: Misuse
         description: "yes: a hostile actor uses the system against the stakeholders' intention"
         options: ["no", "yes"]
       validations:
         required: true
   ```

6. **The label "Goal satisfied" stays as it is.** Renaming it would change the heading in every existing issue body. Only its description changes, to: "The goal this scenario satisfies, fails to satisfy, or is used against, e.g. #9 G-301".
7. **No ADR.** The change is cheap to reverse, and #152 records why it was made.

### Migrating existing scenarios

8. **Only the 8 open scenarios are migrated.** The closed ones (#40 SCN-201, #36 SCN-102, #34 SCN-303, #11 SCN-301) keep their old `Kind` as history.
9. **Mapping.** In each body, `### Kind` is replaced by the three new headings and their values:

   | Issue | Old Kind | Goal satisfaction | Variant | Misuse |
   |---|---|---|---|---|
   | #43 SCN-001, #64 SCN-002, #30 SCN-008, #25 SCN-004, #18 SCN-005 | main | positive | main | no |
   | #65 SCN-003 | negative | negative (allowed) | alternative | no |
   | #108 SCN-007 | exception | negative (allowed) | exception | no |
   | #39 SCN-006 | misuse | positive | main | yes |

   - #65: failing to agree on compensation is another path through SCN-002, not an exceptional event, so its Variant is `alternative`. Amended (#163): an alternative scenario still satisfies the goal (Pohl, Definition 10-8, p. 161), so `Variant` gained `none` and #65 SCN-003 is migrated to `negative (allowed)` + `none`.
   - #39: the system blocks the prohibited post, so G-008 is satisfied and the scenario is `positive`. `negative (forbidden)` would describe a scenario in which the post goes through.
10. **Each migrated scenario gets a Changelog row:** `| v0.2 | <date> | Split Kind into Goal satisfaction, Variant and Misuse (#152) | <author> |`. The version is `v0.2`, matching #108's latest row, although only the `v0.1` milestone exists. Creating a `v0.2` milestone is outside this work. Amended during the migration (#155): a version never goes back, so #43, #18 and #39, whose latest row was already `v0.3`, got `v0.4` instead.

### Order

11. **Template first, then the issues.** One PR changes `scenario.yaml` and `GLOSSARY.md`, with `Refs #152` (not `Closes`). After it merges, the 8 issue bodies are edited with `gh`. Once they are all migrated, #152 is closed by hand, with a comment listing the migrated issues.

## Glossary

Added to `GLOSSARY.md` in a new Scenarios section: Goal satisfaction, Variant, Exception scenario, Misuse scenario.

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.
