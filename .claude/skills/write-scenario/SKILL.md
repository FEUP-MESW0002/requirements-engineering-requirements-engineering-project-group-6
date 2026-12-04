---
name: write-scenario
description: Write a new scenario issue, or revise an existing one, with Pohl's scenario template, eleven scenario rules and scenario types, and post it to GitHub only on Alef's OK. Use when asked to add, write, draft, revise, fix or update a scenario issue.
---

# Write or revise one scenario issue

One artefact per run: one scenario issue (`.github/ISSUE_TEMPLATE/scenario.yaml`). Terms follow `GLOSSARY.md`. The template decides the format; Pohl decides the quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)). The rules and scenario types live in the `check-artefact` skill, its `scenario-rules.md`; this skill drafts to them and runs that skill as its self-check.

Every `gh` write waits for Alef's OK on the exact draft. Reading is free.

## 1. Read the rules

Read `.claude/skills/check-artefact/SKILL.md` and `.claude/skills/check-artefact/scenario-rules.md`, then the Pohl spreads its step 3 lists for every artefact and for scenarios. If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Read `docs/pohl/system-context.md` in full. If `docs/pohl/system-context.md` is missing, stop and point to the `write-system-context` skill (decision 10 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Never draft or revise a scenario without the system context.

## 2. Read the context

**Revise** (an issue number is given):

```sh
gh issue view <N> --json number,title,body,labels,assignees,milestone,comments
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --jq '.[] | [.number,.title,.state] | @tsv'
```

Then read the goal issue named in "Goal satisfied" (and the parent issue if different), any related scenario named in References (`Related scenario: #<n> <ID> <title>`), and every other issue the body names by number or by ID. A reference is **stale** when its ID or title no longer matches the issue it points to (renumbered, split, moved to another goal), or it names an ID no open issue carries. Replace a stale reference in a body field with the current `#<n> <ID>`. Changelog rows are history: keep what they say, and where a row names an old ID, add the current one beside it (`SCN-301 (now #43 SCN-001)`).

**Create** (a goal or need is given):

- Read the goal issue this scenario serves ("Goal satisfied", and the parent). If none is named, propose one from the open goals and say why.
- Read the goal's existing scenario sub-issues so the new one doesn't repeat a sibling. For an alternative, exception or other related scenario, read each scenario it relates to.
- Read any Source IDs in `docs/11-requirements-elicitation/`.
- Find the **next free ID**: one more than the highest ID an open issue in the `SCN-` series holds, three digits. If a closed issue already holds that ID, go one higher: IDs are never reused.

```sh
gh issue list --state all --search 'SCN- in:title' --limit 300 --json number,title,state
```

## 3. Classify and draft

Classify the scenario on Pohl's classifications from `check-artefact` (`scenario-rules.md`, "Scenario types"): `Goal satisfaction` (`positive`, `negative (allowed)`, `negative (forbidden)`), `Variant` (`main`, `alternative`, `exception`, `none`), `Misuse` (`no`, `yes`), state (current-state, desired-state), purpose (descriptive, exploratory, explanatory), abstraction (instance, type, mixed), and context (system-internal A, interaction B, context C). Use the classification to shape the draft — an interaction or context scenario stays at the view from afar, an alternative or exception names the related scenario, the steps an alternative replaces, and the condition or event during that scenario that starts it (Hint 10-4, p. 163), and a negative scenario is decided as `negative (allowed)` or `negative (forbidden)` (p. 151).

Before writing the body, check the scenario's actors, interactions, and post-conditions against `docs/pohl/system-context.md` (decision 9 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Whenever the draft would introduce system behaviour that sits **outside the system boundary** (Section 2.2, §5.2 pp. 66–68), assumes placement for an item in the **system/context grey zone** (Section 3, §5.2 pp. 67–68) or pulls an item from the **irrelevant environment** or **context/irrelevant-environment grey zone** into the system context (Sections 5–6, §5.3 pp. 69–70, Hint 5-2), or **clashes with a context facet** (Section 7, §6.2 pp. 77–79 — e.g. turning informal reciprocal peer help into a transactional booking or gig-marketplace flow), **pause before finishing the draft** and ask Alef whether to:

1. **Keep it outside the system boundary** and narrow or drop the artefact;
2. **Move it inside the system boundary** and update `docs/pohl/system-context.md` via `write-system-context` (checking impact on existing artefacts, Hint 5-1, p. 68); or
3. **Leave it in the grey zone** as an open stakeholder question.

Write the body in the issue-form format: `### <field label>` then the value, fields in `.github/ISSUE_TEMPLATE/scenario.yaml`'s order, `_No response_` for an empty one. Fill only the template's fields; Pohl's rules shape what goes in them, and information Pohl wants with no field to hold it becomes a template suggestion (step 5). The body never gains a section.

- **ID and title:** `SCN-<NNN>: <actor + goal>`, matching the `ID` field.
- **Goal satisfaction:** `positive`, `negative (allowed)`, or `negative (forbidden)`.
- **Variant:** `main`, `alternative` (another sequence that still satisfies the goal, Def. 10-8, p. 161), `exception` (how the system reacts to an exceptional event during another scenario to satisfy the goal to the extent achievable, Def. 10-9, p. 162), or `none` (a negative scenario that is neither an alternative nor an exception).
- **Misuse:** `yes` when a hostile actor uses the system against the stakeholders' intention (Def. 10-3, p. 152), otherwise `no`.
- **Goal satisfied:** `#<n> <ID>`, matching the parent goal issue.
- **Actors:** everyone who takes part, named explicitly with their role, using `GLOSSARY.md` terms.
- **Narrative and Steps (optional):** apply the eleven scenario rules (§11.4) and the template's field descriptions as `check-artefact` gives them. Write the Narrative first (Hint 11-2, p. 170); leave `Steps (optional)` as `_No response_` unless the narrative needs numbered steps, and when present, number every step (one interaction per step). Keep every sentence focused on the goal (Rule 11): background and `Related scenario` notes belong in Pre-Conditions / Triggers and References, not Narrative.
- **Pre-Conditions / Triggers:** prerequisites in the present tense, and the triggering event. For an alternative or exception scenario, state the related scenario, the steps an alternative replaces (or the Narrative point where it diverges when Steps are absent), and the condition or event during that scenario that starts it (Hint 10-4, p. 163).
- **Post-Conditions:** verifiable states that hold when the scenario ends (§16.3 Verifiable, p. 301).
- **References:** `#<n> <ID>` for the goal, every related scenario as `Related scenario: #<n> <ID> <title>` (Tab. 11-2 row 19, Tab. 11-3, pp. 172–173), related requirements (including any `REQ-QLT`), and elicitation `Source:` IDs. Both scenarios name each other reciprocally.
- **Changelog:** a revision adds one row; a new issue has the one `Created` row. Version is the current open milestone the change targets (e.g. `v0.2`), matching the template's description and the issue's GitHub milestone — do not bump the version number per edit (Alef's call, 2026-12-04). Date is today. Author is Alef (`git config user.name`). The Change cell says what changed and why, in one sentence.

On a revision, change what the request or a `check-artefact` finding asks for, and keep the rest of the teammate's wording. A revision changes no label but `status:`, and only when asked.

## 4. Self-check

Run `check-artefact` on the draft's text. A new issue has no number yet, so skip its link checks; a revision keeps them. Fix every finding the draft can fix. A finding the draft can't fix stays, with what settles it.

## 5. Show the draft

Show Alef, in chat, in this order:

1. The whole draft: title, labels, body. On a revision, a diff against the current body too. Also show the diff (the reverse `Related scenario` line and its Changelog row) for every other scenario that will receive a reciprocal link.
2. The "Scenario types" lines of the step 4 `check-artefact` report.
3. Every `gh` command step 6 will run, with its values filled in.
4. The `check-artefact` findings left, with why each stays.
5. Template suggestion candidates. For each one Alef wants raised, follow `docs/agents/template-suggestions.md`.

Wait for his OK. A change he asks for means a new draft and a new self-check.

## 6. Write, on Alef's OK

**Create:**

1. `gh issue create --title "<ID>: <name>" --body-file <file> --label type:scenario,status:proposed,<area labels> --assignee @me --parent <goal>`. The `area:` labels are the parent goal's, unless the scenario belongs to another area.
2. Follow the "Requirements artifacts" section of `docs/agents/issue-tracker.md`: issue type, milestone, board.
3. Edit the parent goal's body: add the new scenario line (matching the parent's style, e.g. `- Scenario: #<n> <ID>` or `- Exception scenario: #<n> <ID>`) to its "Refined by" and a Changelog row for the addition, with the version, date and author rules of step 3.
4. For every scenario named in `Related scenario`, edit that scenario's body to add the reciprocal `Related scenario: #<new> <ID> <title>` line in References and a new Changelog row for the current open milestone (today's date, author), and set its milestone to match.

**Revise:**

1. `gh issue edit <N> --body-file <file>`, plus `--title` if the name changed.
2. A `status:` change, when asked: `--remove-label status:<old> --add-label status:<new>`, and the board's Status to match. No other label, and the assignees stay as they are.
3. If the goal link moved, move the sub-issue link (`replace_parent=true`) and update both goals' "Refined by" fields, each with its own Changelog row.
4. If `Related scenario` lines were added or removed, update the reciprocal line on each affected scenario, adding a Changelog row for the current open milestone and setting its milestone to match.

Then re-read every issue written and confirm it matches the draft Alef approved, and run the traceability link-check script on every written issue (including the parent goal and any updated related scenarios):

```sh
.claude/skills/check-traceability/check-links.py <written issue numbers>
```

Confirm it reports no finding the run caused. A finding about a field or link the run didn't write is older than the run: list it for Alef instead of fixing it. Then report each issue's URL.
