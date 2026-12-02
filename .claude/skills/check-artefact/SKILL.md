---
name: check-artefact
description: Quality check of one goal or REQ-STK issue against Pohl's goal template, his seven goal rules and the §16.3 quality criteria that one artefact shows. Use when asked to check, review or quality-check a goal or stakeholder requirement issue, and when a writing skill self-checks its draft.
---

# Check one artefact against Pohl

A **quality check** of one artefact: one goal issue or one REQ-STK issue, made from `.github/ISSUE_TEMPLATE/goal.yaml` or `requirement.yaml`. Terms follow `GLOSSARY.md`. The template decides the artefact's format and Pohl decides its quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)). This skill only reads: it prints findings in chat and writes nothing to GitHub, to the issue or anywhere else.

Every rule here is quoted from the book, not from memory. The page numbers below say where to read; the book's text decides.

## 1. Find the book

Check that `docs/books/pohl-2010-md/` holds every spread step 3 lists. If any is missing, stop: say the check needs Pohl's transcription and point to `docs/books/README.md`, which says how to get it. Never check without the book.

## 2. Read the artefact

```sh
gh issue view <N> --json number,title,body,labels
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # super-goal; 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --jq '.[] | [.number,.title] | @tsv'
```

A draft from a writing skill has no number yet: read its text instead, and skip what needs links (parent, sub-issues).

Its `type:` label decides the rules:

| Label | Artefact | Rules |
|---|---|---|
| `type:goal` | goal | [Goal and REQ-STK rules](#goal-and-req-stk-rules) |
| `type:req-stakeholder` | REQ-STK | [Goal and REQ-STK rules](#goal-and-req-stk-rules): a REQ-STK is a usage-level goal in Pohl's terms (decision 8 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)) |

Any other label, no `type:` label, or a label that disagrees with the template the body follows: say no rules of this skill apply yet, and stop.

## 3. Read Pohl

Read through the map, `docs/references/pohl-2010/map.md`. Read these spreads in full before judging anything:

| Rules | Pages | Spreads |
|---|---|---|
| Tab. 8-1, goal template, and how p. 114 groups its rows | pp. 114–115 | `pp-114-115` |
| Tab. 8-2, a filled example | p. 116 | `pp-116-117` |
| §8.2, the seven rules, Examples 8-2 to 8-8, Hint 8-2 | pp. 116–118 | `pp-116-117`, `pp-118-119` |
| Don't over-polish; Hint 8-3 | p. 119 | `pp-118-119` |
| §16.3 quality criteria, Examples 16-1 to 16-3 | pp. 300–301 | `pp-300-301` |
| §16.4 acceptance criteria (for verifiable) | pp. 302–303 | `pp-302-303` |

Cite a page from the `<!-- p. N -->` marker above the passage, not from the file name. When a finding needs a passage the map doesn't list (glossary use, §17.5, for example), add it to the map first, as its "Adding a topic" section says, including checking each new spread against its page images.

## 4. Apply every rule

Go field by field through the issue body and apply every rule in the section below to the field's content as it is. Each rule ends with a verdict: a finding, or met. A rule you didn't apply is a rule not checked.

When Pohl needs information that the template has no field for, or defines a field differently, that is a **template suggestion** candidate, not a finding against the issue. List it; never ask for a section the template lacks.

## 5. Report

Print, in chat:

1. **Findings.** One row per defect; a defect that breaks several rules (vague words under Rule 3 and Verifiable, an empty Priority under Complete and Rated) is one row citing them all. Each row: the issue (`#N ID`), the field, the rule with its page (`Rule 3, p. 117`; `§16.3 Atomic, p. 301`), the problem with the words quoted from the issue, and a suggested fix, rewritten text where the fix is wording. Most severe first: a rule broken outright before a borderline one.
2. **Met.** One line naming the rules that hold.
3. **Template suggestion candidates.** For each: the Pohl passage and page, what our template lacks or defines differently, and the field it would take. These are candidates for the team; raising one as a `type:change` issue is a separate step, with Alef's OK, as `docs/agents/template-suggestions.md` describes.
4. **Not judged.** The criteria one artefact can't show: *correct* and *agreed* (only stakeholders can confirm them, p. 300), *up to date* (whether it reflects current stakeholder wishes and regulations, p. 301), *traceable* and *consistent* across the set (the planned `check-traceability` and `check-consistency` skills). A lead for them that you noticed may go here, one line each. A contradiction inside the one artefact is still reported, as §16.3 Consistent, p. 301.

Pohl warns against over-polishing goals at the cost of eliciting new ones (p. 119). Report what a rule shows; leave out matters of taste.

## Goal and REQ-STK rules

### Fields and Tab. 8-1

How the template's fields line up with Tab. 8-1's rows (p. 115). A field that is empty, or still holds the template's placeholder (`YYYY-MM-DD`, `<goal statement>`), is a §16.3 Complete finding (p. 300). Wiki Link is optional and exempt.

| Tab. 8-1 row | Goal field | REQ-STK field |
|---|---|---|
| 1 Identifier | ID, and the title's prefix; the two must agree | ID, and the title's prefix |
| 2 Name | title after the ID | title after the ID |
| 3 Authors, 4 Version, 5 Change history | Changelog rows | Author / Responsible, Changelog rows |
| 6 Priority | none | Priority |
| 7 Criticality | none | none |
| 8 Source | Source | Source |
| 9 Responsible stakeholder | none | Author / Responsible, a team member as `GLOSSARY.md` defines it |
| 10 Using stakeholders | none; may show in the statement | the stakeholder in "A <stakeholder> needs …" |
| 11 Goal level | none | none (Pohl would make it usage level) |
| 12 Goal description | Goal Statement | Statement |
| 13 Super-goal | the parent issue, if any | Derives from |
| 14 Sub-goals with AND/OR | Refinement, Refined by | none: its sub-issues are REQ-SYS and REQ-QLT, not sub-goals |
| 15 Other goal dependencies | none; may show in the statement | Dependencies / Related Links |
| 16 Associated scenarios | Refined by, scenario lines | none; may show in Dependencies |
| 17 Supplementary information | none | Wiki Link |

Fields with no row: Success Criteria / KPIs on a goal (they serve Rule 3 and Verifiable), Rationale (Rule 6) and Acceptance Criteria (§16.4) on a REQ-STK. A row marked "none" is a template suggestion candidate when Pohl's text shows it matters to this artefact; list each such row once, not once per issue.

The template's own field descriptions are the course's rules (decision 7 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)) and are checked too, citing the template: on a REQ-STK, "A <stakeholder> needs ..." and "no magic numbers"; on a goal, a Refinement that matches its sub-goals and REQ-STK sub-issues (`leaf` only with none; scenario sub-issues don't count).

### The seven goal rules (§8.2, pp. 116–118)

Apply each to the Goal Statement or Statement. Read the rule and its example in the book first.

1. **Concise** (p. 116): no fillers, repetition or sentences that say the same thing twice. Text that belongs in another field (sources, links to other goals) also counts.
2. **Active voice** (p. 117): prefer the active voice, which names the actor. A passive clause that hides who acts is a finding.
3. **Intention precise** (p. 117): ideally checkable objectively later. Vague words ("timely", "soon enough", "easy") are findings unless Success Criteria / KPIs or Acceptance Criteria make them precise. Pohl allows softgoals that can't be made precise; say so when that applies.
4. **Decompose high-level goals** (p. 117): an abstract goal has sub-goals. A `leaf` that is abstract, or a statement that packs several goals into one, is a finding.
5. **Additional value** (pp. 117–118): the value to the stakeholder is stated, not only a feature.
6. **Reasons** (p. 118): why the goal exists. On a REQ-STK, Rationale holds it. On a goal there is no field: the statement holds it (as Example 8-7 does), or it is a finding. A Source that lists IDs gives origins, not reasons.
7. **No unnecessary restrictions** (p. 118): no solution or mechanism the stakeholder didn't need, unless law or contract imposes it. The fix follows Hint 8-2: the solution-free goal behind it.

### §16.3 criteria judged from one artefact (pp. 300–301)

- **Complete** (p. 300): every field filled, per the table above.
- **Unambiguous** (p. 300): only one valid interpretation. Quote the phrase and give two readings, as Example 16-1 does.
- **Comprehensible** (pp. 300–301): a stakeholder can read it. A word `GLOSSARY.md` lists under _Avoid_ is a finding; a short form it doesn't list ("helper") is borderline.
- **Verifiable** (p. 301): a stakeholder can check whether the system fulfils it. A limit "still to be set" makes the artefact unverifiable now; report it and say which open question settles it. On a REQ-STK, each Acceptance Criteria bullet must allow an objective test with no leeway for interpretation (§16.4, p. 302); an open note there is not a criterion.
- **Atomic** (p. 301): one coherent fact. Loosely coupled facts that split easily are a finding, as in Example 16-3; an AND-goal whose parts are its sub-goals is not.
- **Rated** (p. 301): relevance or stability documented. On a REQ-STK, Priority; on a goal, there is no field: a template suggestion candidate, not a finding.
