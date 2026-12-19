---
name: write-requirement
description: Write a new requirement (REQ-STK, REQ-SYS or REQ-QLT) or revise an existing one in ISO/IEC/IEEE 29148 terms, placed by the clause it answers, and post it to GitHub only on Alef's OK. Pohl's frame only on request. Use when asked to add, write, draft, derive, revise, fix or update a stakeholder, system or quality requirement.
---

# Write or revise one requirement

One requirement per run: a stakeholder requirement (REQ-STK, StRS §9.4) or a software requirement (REQ-SYS or REQ-QLT, SRS §9.6), made from `.github/ISSUE_TEMPLATE/requirement.yaml`. Terms follow `GLOSSARY.md`. ISO/IEC/IEEE 29148:2018 decides placement, well-formedness and attributes ([ADR 0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)); the rules live in `check-artefact`'s [`requirement-rules-29148.md`](../check-artefact/requirement-rules-29148.md), and this skill drafts to them. When Alef asks for Pohl's frame (his requirement types, §16.3 criteria or Tab. 18-x attributes), also follow [`pohl-mode.md`](pohl-mode.md). Goals and scenarios stay with `write-goal` and `write-scenario`.

Every `gh` write waits for Alef's OK on the exact draft. Reading is free.

Cite 29148 in the Pandoc form with section and printed page, `[@iso29148, sec. 9.6.18, p. 73]`, in the draft and in chat. A lettered item such as §9.6.18b is cited by its numbered clause, `sec. 9.6.18`, because `citation-check` resolves only numbered sections; name the item in the text. Quote only words you read in `docs/books/iso-29148-md/`.

## 1. Read the rules

Read, in full:

- `.claude/skills/check-artefact/SKILL.md` and `.claude/skills/check-artefact/requirement-rules-29148.md`;
- the **Clause-to-type table**, **Reclassification** and **Identification** in `docs/agents/issue-tracker.md`;
- the divergence register, `docs/references/29148-divergences.md`;
- in `docs/books/iso-29148-md/`: §5.2.4 to §5.2.8 (`05-concepts.md`), §6.4.3.5 and §6.5.2.2 (`06-processes.md`).

If `docs/books/iso-29148-md/README.md` is missing, run `python3 scripts/setup-books.py` from the repository root. If it is still missing, stop and point to `docs/books/README.md`.

## 2. Read the context

**Revise** (an issue number is given):

```sh
gh issue view <N> --json number,title,body,labels,assignees,milestone,comments
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --paginate --jq '.[] | [.number,.title,.state] | @tsv'
```

Read the issue's board Spec Section with the `gh api graphql` query in `requirement-rules-29148.md` (**Read first**). Then read the parent named in "Derives from", and every issue the body names by number or by ID. A reference is **stale** when its ID or title no longer matches the issue it points to, or it names an ID no open issue carries. Replace a stale reference in a body field with the current `#<n> <ID>`. Changelog rows are history: keep what they say, and where a row names an old ID, add the current one beside it (`REQ-SYS-301 (now #10 REQ-SYS-001)`).

**Create** (a need, goal, scenario or parent requirement is given):

- Read the **source**: the need, goal, scenario or requirement the new one comes from, and the Source IDs in `docs/11-requirements-elicitation/`.
- Find the **parents**: traceability goes "upwards to the parent requirements from which it was derived or to the stakeholder needs from which it was transformed" [@iso29148, sec. 6.4.3.5, p. 40]. A goal with its own Source counts as a documented stakeholder need (decision 6 of the [grilling record](../../../docs/grilling/2026-12-19-29148-only-requirements.md)), so a software requirement may derive straight from it.
- Read each parent's other sub-issues and every requirement the source names, so the new one repeats no sibling.

## 3. Place the draft by its clause

Pick the specification first: StRS for a stakeholder's need in the stakeholders' terms, SRS for what the software shall do or how well. Then read the candidate clauses in `09-information-item-content.md` in full: §9.4.11, §9.4.12, §9.4.14 and §9.4.15 for the StRS; §9.6.10 to §9.6.18 for the SRS. Pick the clause whose own sentence the requirement answers, and quote that sentence.

§9.6.4 Product perspective describes interfaces and holds no requirement (decision 7). A requirement that needs an interface description goes in a §9.6.10–§9.6.18 clause, and its description is report prose drafted beside it.

When no clause's text fits, the draft is a **clause misfit** (`GLOSSARY.md`): set `clause: misfit`, and say in the Rationale which clauses you read and why each one doesn't fit. Never put it in the nearest clause. A misfit has no Type, so it isn't posted until Alef places it.

The clause decides Type, `type:req-*` label and Spec Section through the clause-to-type table. On Create, the name tag is the next free ID in the series the table gives (three digits, one more than the highest ID any issue holds):

```sh
gh issue list --state all --search '<REQ-STK-|REQ-SYS-|REQ-QLT-> in:title' --limit 300 --json number,title,state
```

On Revise, the name tag stays as it is, even when the clause moves to another type (**Identification**). A changed clause is a **reclassification**: record the reason and the new clause quote in the Rationale and the Changelog, and derive Type, label and Spec Section again.

## 4. Draft

A draft is YAML front matter followed by the issue body: `### <field label>` then the value, fields in the template's order, `_No response_` for an empty one. The front matter carries the classification and the 29148 attributes the template lacks (decisions 13 and 19), and no type:

```yaml
---
id: D-3f9a2c               # D- plus 6 random hex digits; the issue's ID on a revision
title: "<a few words naming the requirement>"
spec: SRS                  # StRS or SRS
clause: "9.6.18b"          # the clause number, or misfit
verification_method: [analysis]   # each method the Acceptance Criteria name: inspection, analysis, demonstration, test
risk: "<the risk factors, such as feasibility in technology, schedule, cost or politics; or none known>"
difficulty: Nominal        # Easy, Nominal or Difficult
derives_from: "#9, #31"
priority: medium
milestone: v0.2
---
```

- **Verification method** is one of the four in [@iso29148, sec. 6.5.2.2, p. 43]: inspection, analysis or simulation, demonstration, and test.
- **Risk** is "a risk value assigned to each requirement based on risk factors" [@iso29148, sec. 5.2.8.2, p. 15]. An assumption the check depends on, such as an external party issuing test accounts, is a risk factor.
- **Difficulty** is "Easy/Nominal/Difficult" [@iso29148, sec. 5.2.8.2, p. 15].

The body fills only the template's fields:

- **ID:** the draft's `D-…` ID on Create; the name tag on Revise.
- **Type:** `_No response_` in a draft. The posted issue takes the type the clause-to-type table derives.
- **Derives from:** `#<n> <ID>` of each parent, first the one the sub-issue link will point to.
- **Source:** only the forms in `docs/agents/issue-tracker.md` (**Source**). A value the team chose adds the `Team decision, <YYYY-MM-DD> (value not validated with stakeholders): [<record title>](<link>)` line.
- **Author / Responsible:** Alef (`git config user.name`) on Create; unchanged on Revise.
- **Statement:** the requirements construct [@iso29148, sec. 5.2.4, p. 11]: the subject (the system), "shall", what shall be done or the constraint, and its conditions. A REQ-STK names the stakeholder whose need it serves, with the system as subject (see the register entry on the REQ-STK Statement form). One requirement [@iso29148, sec. 5.2.5, p. 12], in `GLOSSARY.md` terms, free of the §5.2.7 vague terms, positive and in active voice. A limit is stated once.
- **Rationale:** opens with the clause and its quoted sentence, cited (`§9.6.18b Availability: "…" [@iso29148, sec. 9.6.18, p. 73]`). Then why the requirement is needed, tracing to the parents and Source. A `Standard` or team-analysis Source needs this; for a `Standard`, say why we adopt it. Every assumption is stated here.
- **Acceptance Criteria:** bullets, each opening with its verification method in bold and giving an objective condition with concrete inputs, outputs or target values (decision 9). A limit still to be set stays out of the bullets: the Rationale names the open question that settles it.
- **Dependencies / Related Links:** `- Derives from: …`, each scenario it relates to, related requirements. With no scenario, one line says why.
- **Priority:** `critical`, `high`, `medium` or `low`; the parent's when nothing says otherwise.
- **Changelog:** one `Created` row on Create; one new row on Revise. Version is the current open milestone (e.g. `v0.2`), date today, author Alef, and the Change cell says what changed and why in one sentence.

On Revise, change what the request or a `check-artefact` finding asks for, and keep the rest of the teammate's wording. A revision changes no label but `status:` and the derived `type:req-*`, and only when asked or reclassified.

## 5. Self-check

Run `check-artefact` on the draft's text, with its default 29148 rules. A new draft has no number yet, so skip its link checks; a revision keeps them. Fix every finding the draft can fix. A finding it can't fix stays, with what settles it.

Collect every **divergence** met: a field, term, rule or template wording of ours that differs from 29148. Check the register first: name a listed one by its entry heading. A divergence the register lacks is **new**: give our term, what 29148 calls it or that 29148 never mentions it, the clause and page, and the consequence, and draft its register entry.

## 6. Show the draft

Show Alef, in chat, in this order:

1. The whole draft: front matter and body. On Revise, a diff against the current body too, and the diff for each parent and scenario whose body will name this requirement.
2. The derived fields: Type, `type:req-*` label, Spec Section, and the name tag, from the clause-to-type table.
3. Every `gh` command step 7 will run, with its values filled in.
4. The `check-artefact` findings left, with why each stays.
5. The divergences: known ones by register entry, new ones with their drafted register entry.
6. Template suggestion candidates. For each one Alef wants raised, follow `docs/agents/template-suggestions.md`.

Wait for his OK. A change he asks for means a new draft and a new self-check.

## 7. Write, on Alef's OK

The posted body is the draft's body with ID and Type filled from step 6. The front-matter attributes have no issue field (register entry "No issue fields for verification method, risk and difficulty"), so they stay in the draft only.

**Create:**

1. `gh issue create --title "<ID>: <name>" --body-file <file> --label <type label>,status:proposed,priority:<priority>,<area labels> --assignee @me --parent <first parent>`. The `area:` labels are the parent's, unless the requirement belongs to another area.
2. Follow the "Requirements artifacts" section of `docs/agents/issue-tracker.md`: issue type `Requirement`, milestone, board, and Spec Section from the table.
3. Edit each parent's body, with a Changelog row for the addition: a REQ-STK parent gets `#<n> <ID>` on its `System requirement(s):` or `Quality requirement(s):` line in "Dependencies / Related Links"; a goal parent gets it in "Refined by". Where the goal above a REQ-STK parent lists it with an `(under it: …)` note, add `#<n> <ID>` there too. On a goal with Refinement `leaf`, ask Alef whether it becomes AND or OR.
4. For every scenario named in "Dependencies / Related Links", add `#<n> <ID>` to the `Requirements:` line in its References, with a Changelog row, and set its milestone to match.

**Revise:**

1. `gh issue edit <N> --body-file <file>`, plus `--title` if the name changed.
2. A reclassification: swap the `type:req-*` label for the derived one, and set Spec Section on the board. A `status:` change, when asked: swap the `status:` label and set the board's Status to match. No other label, and the assignees stay.
3. If a parent moved, move the sub-issue link (`replace_parent=true`) and update both parents' bodies as in Create step 3. If a scenario link was added or removed, update that scenario as in Create step 4.

Add each new divergence Alef approved to `docs/references/29148-divergences.md`.

Then re-read every issue written, confirm it matches the approved draft, and run the link check on the requirement, its parents and every updated scenario:

```sh
python3 .claude/skills/check-traceability/check-links.py <written issue numbers>
```

Read its findings as [`check-traceability` step 2](../check-traceability/SKILL.md#2-run-the-script) says for a writing skill's run. Then report each issue's URL.
