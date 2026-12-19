---
name: write-goal
description: Write a new goal issue, or revise an existing one, with Pohl's goal template and seven goal rules, and post it to GitHub only on Alef's OK; a REQ-STK only in Pohl mode. Use when asked to add, write, draft, revise, fix or update a goal, or a stakeholder requirement in Pohl's frame.
---

# Write or revise one goal issue

One artefact per run: a goal issue (`.github/ISSUE_TEMPLATE/goal.yaml`). A REQ-STK issue (`requirement.yaml`, Type `stakeholder`) is a requirement, written in ISO/IEC/IEEE 29148 terms by the `write-requirement` skill ([ADR-0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)). This skill writes a REQ-STK only when Alef asks for Pohl's frame (**Pohl mode**), as a usage-level goal; read "goal or REQ-STK" below as "goal" otherwise. Terms follow `GLOSSARY.md`. The template decides the format; Pohl decides the quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)). The rules live in the `check-artefact` skill, its `goal-rules.md`; this skill drafts to them and runs that skill as its self-check.

Every `gh` write waits for Alef's OK on the exact draft. Reading is free.

## 1. Read the rules

Read `.claude/skills/check-artefact/SKILL.md` and `.claude/skills/check-artefact/goal-rules.md`, then the Pohl spreads its step 3 lists for every artefact and for goals and REQ-STK. If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Read `docs/pohl/system-context.md` in full. If `docs/pohl/system-context.md` is missing, stop and point to the `write-system-context` skill (decision 10 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Never draft or revise a goal or REQ-STK without the system context.

## 2. Read the context

**Revise** (an issue number is given):

```sh
gh issue view <N> --json number,title,body,labels,assignees,milestone
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --jq '.[] | [.number,.title,.state] | @tsv'
```

Then read every issue the body names, by number or by ID. A reference is **stale** when its ID or title no longer matches the issue it points to (renumbered, split, moved to another goal), or it names an ID no open issue carries. Replace a stale reference in a body field with the current `#<n> <ID>`. Changelog rows are history: keep what they say, and where a row names an old ID, add the current one beside it (`REQ-STK-301 (now #9 REQ-STK-001)`).

**Create** (a need is given, such as an elicitation finding):

- Read the parent: the super-goal for a goal, the goal for a REQ-STK. If none is named, propose one from the open goals and say why.
- Read the parent's other sub-issues, so the new one doesn't repeat a sibling and sits at their goal level (`GLOSSARY.md`). One stakeholder's concrete need is a REQ-STK under a goal, which `write-requirement` writes outside Pohl mode; a goal gathers several such needs.
- Read the Source IDs in `docs/11-requirements-elicitation/`.
- Find the **next free ID**: one more than the highest ID an open issue in the series (`G-`, `REQ-STK-`) holds, three digits. If a closed issue already holds that ID, go one higher: IDs are never reused.

```sh
gh issue list --state all --search '<prefix> in:title' --limit 300 --json number,title,state
```

## 3. Draft

Before writing the body, check the proposed goal or REQ-STK against `docs/pohl/system-context.md` (decision 9 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Whenever the draft would introduce behaviour that sits **outside the system boundary** (Section 2.2, §5.2 pp. 66–68), assumes placement for an item in the **system/context grey zone** (Section 3, §5.2 pp. 67–68) or pulls an item from the **irrelevant environment** or **context/irrelevant-environment grey zone** into the system context (Sections 5–6, §5.3 pp. 69–70, Hint 5-2), or **clashes with a context facet** (Section 7, §6.2 pp. 77–79 — e.g. turning informal reciprocal peer help into a transactional booking or gig-marketplace feature), **pause before finishing the draft** and ask Alef whether to:

1. **Keep it outside the system boundary** and narrow or drop the artefact;
2. **Move it inside the system boundary** and update `docs/pohl/system-context.md` via `write-system-context` (checking impact on existing artefacts, Hint 5-1, p. 68); or
3. **Leave it in the grey zone** as an open stakeholder question.

Write the body in the issue-form format: `### <field label>` then the value, fields in the template's order, `_No response_` for an empty one. Fill only the template's fields; Pohl's rules shape what goes in them, and information Pohl wants with no field to hold it becomes a template suggestion (step 5). The body never gains a section.

- **Goal statement or Statement:** apply the seven rules and the §16.3 criteria as `check-artefact` gives them. A REQ-STK opens "A <stakeholder> needs …".
- **Source:** only the forms in `docs/agents/issue-tracker.md` (Source): elicitation IDs with their short wording, a regulation with its article, `Standard: <name and section>`, or `Team analysis, no elicitation evidence`. Never a `Stakeholder:` line. A value the team chose gets the `Team decision, <YYYY-MM-DD> (value not validated with stakeholders): [<record title>](<link>)` line, linking its grilling record, ADR or meeting note. A `Standard` or team-analysis Source needs a Rationale; for a `Standard`, it says why we adopt it.
- **Refined by / Derives from:** `#<n> <ID>` for each link, matching the sub-issue links.
- **Changelog:** a revision adds one row; a new issue has the one `Created` row. Version is the current open milestone the change targets (e.g. `v0.2`), matching the template's description and the issue's GitHub milestone — do not bump the version number per edit (Alef's call, 2026-12-04). Date is today. Author is Alef (`git config user.name`). The Change cell says what changed and why, in one sentence.

On a revision, change what the request or a `check-artefact` finding asks for, and keep the rest of the teammate's wording. A revision changes no label but `status:`, and only when asked.

## 4. Self-check

Run `check-artefact` on the draft's text. A new issue has no number yet, so skip its link checks; a revision keeps them. Fix every finding the draft can fix. A finding the draft can't fix (a limit still to be set by an open question, for example) stays, with what settles it.

## 5. Show the draft

Show Alef, in chat, in this order:

1. The whole draft: title, labels, body. On a revision, a diff against the current body too.
2. Every `gh` command step 6 will run, with its values filled in.
3. The `check-artefact` findings left, with why each stays.
4. Template suggestion candidates. For each one Alef wants raised, follow `docs/agents/template-suggestions.md`.

Wait for his OK. A change he asks for means a new draft and a new self-check.

## 6. Write, on Alef's OK

**Create:**

1. `gh issue create --title "<ID>: <name>" --body-file <file> --label <type>,status:proposed,<area labels> --assignee @me --parent <parent>`, where `<type>` is `type:goal` for a goal and `type:req-stakeholder` for a REQ-STK (the requirement template's Type description asks for it). The `area:` labels are the parent's, unless the need belongs to another area.
2. Follow the "Requirements artifacts" section of `docs/agents/issue-tracker.md`: issue type, milestone, board.
3. Edit the parent's body: add `#<n> <ID>` to its "Refined by" (a goal parent) and a Changelog row for the addition, with the version, date and author rules of step 3. On a goal parent with Refinement `leaf`, ask Alef whether it becomes AND or OR.

**Revise:**

1. `gh issue edit <N> --body-file <file>`, plus `--title` if the name changed.
2. A `status:` change, when asked: `--remove-label status:<old> --add-label status:<new>`, and the board's Status to match. No other label, and the assignees stay as they are.
3. If a link moved, update the sub-issue links and the other side's body field the same way, each with its own Changelog row.

Then re-read every issue written and confirm it matches the draft Alef approved. Report each issue's URL.
