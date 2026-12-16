---
name: write-requirement
description: Write a new REQ-SYS or REQ-QLT issue, or revise an existing one, derived from a scenario or goal, with Pohl's requirement rules and verifiable acceptance criteria, and post it to GitHub only on Alef's OK. Use when asked to add, write, draft, derive, revise, fix or update a system or quality requirement issue.
---

# Write or revise one REQ-SYS or REQ-QLT issue

One artefact per run: one system requirement (`REQ-SYS`) or quality requirement (`REQ-QLT`) issue made from `.github/ISSUE_TEMPLATE/requirement.yaml`, Type `system` or `quality`. For a REQ-STK, use the `write-goal` skill instead. Terms follow `GLOSSARY.md`. The template decides the format; Pohl decides the quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)). The rules live in the `check-artefact` skill, its `requirement-rules.md`; this skill drafts to them and runs that skill as its self-check.

Every `gh` write waits for Alef's OK on the exact draft. Reading is free.

## 1. Read the rules

Read `.claude/skills/check-artefact/SKILL.md` and `.claude/skills/check-artefact/requirement-rules.md`, then the Pohl spreads its step 3 lists for every artefact and for REQ-SYS or REQ-QLT. Also read §13.2.2, how solution-oriented requirements are elicited from scenarios and goals (pp. 218–219, `pp-218-219`). If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Read `docs/pohl/system-context.md` in full. If `docs/pohl/system-context.md` is missing, stop and point to the `write-system-context` skill (decision 10 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Never draft or revise a requirement without the system context.

## 2. Read the context

**Revise** (an issue number is given):

```sh
gh issue view <N> --json number,title,body,labels,assignees,milestone,comments
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --paginate --jq '.[] | [.number,.title,.state] | @tsv'
```

Then read the parent named in "Derives from", every scenario and goal named in "Dependencies / Related Links", and every other issue the body names by number or by ID. A reference is **stale** when its ID or title no longer matches the issue it points to (renumbered, split, moved to another goal), or it names an ID no open issue carries. Replace a stale reference in a body field with the current `#<n> <ID>`. Changelog rows are history: keep what they say, and where a row names an old ID, add the current one beside it (`REQ-SYS-301 (now #10 REQ-SYS-001)`).

**Create** (a scenario, goal or need is given):

- Read the **source**: the scenario or goal the requirement derives from. From a scenario, find the system behaviour (REQ-SYS) or quality property (REQ-QLT) that must hold for the scenario to be fulfilled (§13.2.2 Elicitation, p. 218). From a goal, find what the system must do or how well it must do it to satisfy that goal. Read the goal a scenario satisfies, and the scenarios that satisfy a goal.
- Find the **parent**, the issue "Derives from" names and the sub-issue link points to. The template's Type description makes it the REQ-STK the requirement meets. Read the goal's REQ-STK sub-issues and pick the one whose need this requirement serves. If none fits, name the goal itself as the parent and ask Alef whether a REQ-STK should come first, through `write-goal`.
- Read the parent's other sub-issues and every requirement the source already names, so the new one doesn't repeat a sibling.
- Read the Source IDs in `docs/11-requirements-elicitation/`.
- Find the **next free ID**: one more than the highest ID an open issue in the series (`REQ-SYS-`, `REQ-QLT-`) holds, three digits. If a closed issue already holds that ID, go one higher: IDs are never reused.

```sh
gh issue list --state all --search '<prefix> in:title' --limit 300 --json number,title,state
```

## 3. Draft

Decide the type first (Rule 1 in `requirement-rules.md`): a service, a reaction to input or a behaviour is a REQ-SYS; a quality property of the whole platform or of one function is a REQ-QLT. When the need holds both, draft them as two issues and say so (Rule 2): this run writes one, and the other is the next run.

Before writing the body, check the proposed requirement against `docs/pohl/system-context.md` (decision 9 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Whenever the draft would introduce behaviour that sits **outside the system boundary** (Section 2.2, §5.2 pp. 66–68), assumes placement for an item in the **system/context grey zone** (Section 3, §5.2 pp. 67–68) or pulls an item from the **irrelevant environment** or **context/irrelevant-environment grey zone** into the system context (Sections 5–6, §5.3 pp. 69–70, Hint 5-2), or **clashes with a context facet** (Section 7, §6.2 pp. 77–79 — e.g. turning informal reciprocal peer help into a transactional booking or gig-marketplace function), **pause before finishing the draft** and ask Alef whether to:

1. **Keep it outside the system boundary** and narrow or drop the artefact;
2. **Move it inside the system boundary** and update `docs/pohl/system-context.md` via `write-system-context` (checking impact on existing artefacts, Hint 5-1, p. 68); or
3. **Leave it in the grey zone** as an open stakeholder question.

Write the body in the issue-form format: `### <field label>` then the value, fields in the template's order, `_No response_` for an empty one. Fill only the template's fields; Pohl's rules shape what goes in them, and information Pohl wants with no field to hold it becomes a template suggestion (step 5). The body never gains a section.

- **ID and title:** `REQ-SYS-<NNN>` or `REQ-QLT-<NNN>`, the same in the ID field and the title's prefix. The title names the requirement in a few words.
- **Type:** `system` or `quality`, matching the ID.
- **Derives from:** `#<n> <ID>` of the parent, matching the sub-issue link.
- **Source:** only the forms in `docs/agents/issue-tracker.md` (Source): elicitation IDs with their short wording, a regulation with its article, `Standard: <name and section>`, or `Team analysis, no elicitation evidence`. Never a `Stakeholder:` line. Add the goal or REQ-STK the need comes from when the elicitation IDs alone don't show it. A value the team chose gets the `Team decision, <YYYY-MM-DD> (value not validated with stakeholders): [<record title>](<link>)` line, linking its grilling record, ADR or meeting note.
- **Author / Responsible:** Alef (`git config user.name`) on a new issue; on a revision it stays.
- **Statement:** one requirement, in Pohl's pattern `[<When>] the system shall <process> <object>` (Rules 5–7): `shall` for a requirement, `may` for a wish, the system as subject, `GLOSSARY.md` terms, no vague words, and a limit stated once. A REQ-QLT names its quality property in the Rationale (`Quality attribute: security.`), as the existing issues do.
- **Rationale:** why the system needs it, tracing to the parent and source. A `Standard` or team-analysis Source needs one; for a `Standard`, say why we adopt it.
- **Acceptance Criteria:** bullets, each an objective test with concrete inputs, outputs, conditions or target values (Rule 8). Every vague term the Statement keeps gets its bound here. A limit still to be set stays out of the bullets: say in the Rationale which open question settles it, and report it in step 5.
- **Dependencies / Related Links:** `- Derives from: #<n> <ID> (under #<goal> <G-ID>)`, `- Scenario: #<n> <SCN-ID>` for every scenario it derives from or relates to (Rule 4), then related requirements. If no scenario covers it, say why in one line.
- **Priority:** `critical`, `high`, `medium` or `low`, matching the `priority:` label. Take the parent's when nothing says otherwise.
- **Changelog:** a revision adds one row; a new issue has the one `Created` row. Version is the current open milestone the change targets (e.g. `v0.2`), matching the template's description and the issue's GitHub milestone — do not bump the version number per edit (Alef's call, 2026-12-04). Date is today. Author is Alef. The Change cell says what changed and why, in one sentence.

On a revision, change what the request or a `check-artefact` finding asks for, and keep the rest of the teammate's wording. A revision changes no label but `status:`, and only when asked.

## 4. Self-check

Run `check-artefact` on the draft's text. A new issue has no number yet, so skip its link checks; a revision keeps them. Fix every finding the draft can fix. A finding the draft can't fix (a limit still to be set by an open question, for example) stays, with what settles it.

## 5. Show the draft

Show Alef, in chat, in this order:

1. The whole draft: title, labels, body. On a revision, a diff against the current body too. Also show the diff (the new line and its Changelog row) for the parent and every scenario that will name this requirement.
2. Every `gh` command step 6 will run, with its values filled in.
3. The `check-artefact` findings left, with why each stays.
4. Template suggestion candidates. For each one Alef wants raised, follow `docs/agents/template-suggestions.md`.

Wait for his OK. A change he asks for means a new draft and a new self-check.

## 6. Write, on Alef's OK

**Create:**

1. `gh issue create --title "<ID>: <name>" --body-file <file> --label <type>,status:proposed,priority:<priority>,<area labels> --assignee @me --parent <parent>`, where `<type>` is `type:req-system` for a REQ-SYS and `type:req-quality` for a REQ-QLT. The `area:` labels are the parent's, unless the requirement belongs to another area.
2. Follow the "Requirements artifacts" section of `docs/agents/issue-tracker.md`: issue type `Requirement`, milestone, board.
3. Edit the parent's body, with a Changelog row for the addition (version, date and author rules of step 3):
   - a REQ-STK parent: add `#<n> <ID>` to the `System requirement(s):` (REQ-SYS) or `Quality requirement(s):` (REQ-QLT) line in its "Dependencies / Related Links", in the parent's style, or add that line. Where the goal above it lists the REQ-STK in "Refined by" with an `(under it: …)` note, add `#<n> <ID>` to that note too, with the goal's own Changelog row;
   - a goal parent: add `#<n> <ID>` to its "Refined by". On Refinement `leaf`, ask Alef whether it becomes AND or OR.
4. For every scenario named in "Dependencies / Related Links", add `#<n> <ID>` to the `Requirements:` line in its References, or add that line, with a Changelog row, and set its milestone to match.

**Revise:**

1. `gh issue edit <N> --body-file <file>`, plus `--title` if the name changed.
2. A `status:` change, when asked: `--remove-label status:<old> --add-label status:<new>`, and the board's Status to match. No other label, and the assignees stay as they are.
3. If the parent moved, move the sub-issue link (`replace_parent=true`) and update both parents' bodies as in Create step 3, each with its own Changelog row. If a scenario link was added or removed, update that scenario as in Create step 4.

Then re-read every issue written and confirm it matches the draft Alef approved, and run the traceability link-check script on every written issue (the requirement, its parent and every updated scenario):

```sh
python3 .claude/skills/check-traceability/check-links.py <written issue numbers>
```

Read its findings as [`check-traceability` step 2](../check-traceability/SKILL.md#2-run-the-script) says for a writing skill's run. Then report each issue's URL.
