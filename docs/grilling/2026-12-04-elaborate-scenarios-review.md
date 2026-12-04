# Grilling record: elaborate-scenarios review

2026-12-04.

**Problem:** A review of PR #159 (`feat(skills): add elaborate-scenarios (#131)`, branch `t3-alef/implement-issue-131` into `t3/pohl-requirements-skills`) found 15 problems in `.claude/skills/elaborate-scenarios/SKILL.md`. The most serious: the skill uses `main`'s three-field scenario template (#152), but its base branch still has `Kind`. It also defines an alternative scenario as one that "still satisfies the goal" (Pohl, Definition 10-8, p. 161), while #152 decision 9 classified #65 SCN-003 as `negative (allowed)` + `alternative`. Those two can't both hold.

Terms follow [GLOSSARY.md](../../GLOSSARY.md). Pohl page numbers come from `docs/books/pohl-2010-md/`.

## Decisions

### Meaning of the scenario fields

1. **An alternative scenario satisfies the goal**, as Pohl defines it: "Alternative scenarios describe alternative ways of satisfying this set of goals" (p. 148); Definition 10-8 (p. 161). The template's broader reading ("another sequence for the same goal") is dropped. `scenario-rules.md` on `t3/pohl-requirements-skills` already uses Pohl's meaning and stays as it is.
2. **Variant gets a fourth value, `none`,** for a negative scenario that is neither an alternative nor an exception. §10.7 doesn't classify such a scenario. This is a template change, so it goes to the team as a template-suggestion issue ("Template suggestion: scenario Variant: add `none`; alternative still satisfies the goal"), like #145 and #149. That issue also changes the template's alternative description to "another sequence that still satisfies the goal", amends #152 decision 9, and migrates #65 SCN-003 to `negative (allowed)` + `none` once the team agrees.
3. **The name "Variant" stays.** Pohl gives the §10.7 classification no name. His own "variant" (Definition 37-3, p. 743) is an option of a product line's variable aspect, which this project doesn't use. Renaming would mean one migration per scenario issue with no change in meaning.
4. **An exception happens during the scenario it relates to.** If the event comes after that scenario has ended, it isn't an exception to it (p. 162; `scenario-rules.md`). #108 SCN-007 and #158 both happen after #43 SCN-001 ends, so both are findings. A separate issue settles them, possibly through a new main scenario under G-003 in which the task is carried out.

### Relationships between scenarios

5. **One reference line for every relationship:** `Related scenario: #<n> <ID> <title>` in References, as in Tab. 11-2 row 19 and Tab. 11-3 (pp. 172–173). It replaces `Branches from` and the `Related to` that #159 proposed. The `Variant` field gives the kind of relationship. The steps an alternative replaces, and the condition that starts an alternative or exception, go in Pre-Conditions / Triggers (Hint 10-4, p. 163).
6. **Both scenarios name each other.** When a scenario names another, the other gets the reverse line too. GitHub's "mentioned in" isn't enough, because a mention can be there for any reason.
7. **Adding the reverse line is a change to the content.** The scenario that gets it also gets a Changelog row whose version is its newest row + 0.1.
8. **The existing scenarios are migrated:** #108 and #158 get `Related scenario` in place of `Branches from`. #43 gets lines for #108 and #158, and #108 gets one for #158.

### Link-check script

9. **A script checks the links, so skills don't check them by hand.** It sits under `.claude/skills/check-traceability/`, has a single-issue mode and a whole-repo mode, and checks:
   - every `Related scenario` line has its reverse line;
   - "Refined by" and "Derives from" agree with the sub-issue links.
10. **The script ships before the full #134 skill.** `write-scenario`, `decompose-goal` (in place of its step 6 loop) and `elaborate-scenarios` call it after their writes. #134 wraps it later.

### elaborate-scenarios (#159)

11. **The base branch is fixed first, in its own PR:** merge `main` into `t3/pohl-requirements-skills`, then move `write-scenario` and `scenario-rules.md` to the three fields, `Related scenario` on both issues, and the Changelog row of decision 7. #159 waits for it.
12. **Every candidate gets all three values.** Alternative, exception, negative and misuse stay as search prompts in step 3. Each candidate is listed once, in one numbered list, with a proposed `Goal satisfaction`, `Variant` and `Misuse`, which Alef confirms or changes per pick. Pohl's types overlap (p. 148), so step 1 also reads `pp-148-149`.
13. **No made-up step numbers.** If the main scenario has no Steps, the candidate quotes the Narrative sentence where it branches. Step numbers are given only when Steps exist.
14. **Existing issues that break a rule are flagged.** An "Already covered" issue that breaks a rule, such as #108 or #158 under decision 4, is listed as a finding, not taken as valid coverage.
15. **No batched goal edit.** Each `write-scenario` run updates `#G` itself, with its own version rule and self-check.
16. **Definitions live in one place.** The skill points to the "Scenario types" table in `scenario-rules.md` and keeps only the prompts specific to elaboration.
17. **Closed issues don't count as coverage.** A candidate that only a closed issue covers is still proposed, with that issue named as earlier work (for example #11 SCN-301).
18. **Rejected issues don't count as coverage.** Step 2 fetches `labels`. `status:rejected` issues don't count as coverage, and the run stops if the target itself is `status:rejected`.
19. **`#G` comes from `Goal satisfied`** and is checked against the parent issue. If the parent is missing or the two differ, the run stops and reports.
20. **Follow-ups.** A forbidden negative or misuse pick gets a "Follow-ups" line in step 4: a preventing scenario or a REQ-QLT (pp. 151–152). Alef can pick it as another candidate or leave it for `write-requirement` (#133). Nothing is written without a pick.
21. **Step 6 runs the script** (decision 9), and also checks the three values against Alef's confirmed ones, the labels, and the new Changelog row on `#G`.
22. **The rules are read once.** Step 5 tells `write-scenario` that its step 1 reading is already done in this run.
23. **#159 is assigned to Alef** (done).

24. **No ADR.** Each decision is cheap to reverse, and the alignment with Pohl is already covered by ADR-0003 and ADR-0006.

## Order

1. Link-check script (decisions 9–10).
2. Base sync (decision 11). Needs 1.
3. Migrate #43, #108 and #158 (decision 8). Needs 2.
4. Fix `elaborate-scenarios` on #159 (decisions 12–22). Needs 2.
5. Template-suggestion issue for `none` (decision 2). Can run at any time.
6. Issue about #108 and #158 (decision 4). Can run at any time.

## Glossary

`GLOSSARY.md`: "Variant" now points to a new "Alternative scenario" entry with Pohl's meaning, and notes that it isn't Pohl's product-line variant. A new "Related scenario" entry has `Branches from` as the term to avoid. `none` is added once the team agrees to decision 2.

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.
