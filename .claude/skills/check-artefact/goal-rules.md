# Goal and REQ-STK rules

Part of the `check-artefact` skill: read [`SKILL.md`](SKILL.md) for the steps, the §16.3 criteria, and the system context alignment checks. These rules apply to a goal or REQ-STK issue.

## Fields and Tab. 8-1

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

Fields with no row: Success Criteria / KPIs on a goal (they serve Rule 3 and Verifiable), Rationale (Rule 6) and Acceptance Criteria (§16.4) on a REQ-STK. A row marked "none" is a template suggestion candidate when Pohl's text shows it matters to this artefact.

The template's own field descriptions are the course's rules (decision 7 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)) and are checked too, citing the template: on a REQ-STK, "A <stakeholder> needs ..." and "no magic numbers"; on a goal, a Refinement that matches its sub-goals and REQ-STK sub-issues (`leaf` only with none; scenario sub-issues don't count).

## The seven goal rules (§8.2, pp. 116–118)

Apply each to the Goal Statement or Statement. Read the rule and its example in the book first.

1. **Concise** (p. 116): no fillers, repetition or sentences that say the same thing twice. Text that belongs in another field (sources, links to other goals) also counts.
2. **Active voice** (p. 117): prefer the active voice, which names the actor. A passive clause that hides who acts is a finding.
3. **Intention precise** (p. 117): ideally checkable objectively later. Vague words ("timely", "soon enough", "easy") are findings unless Success Criteria / KPIs or Acceptance Criteria make them precise. Pohl allows softgoals that can't be made precise; say so when that applies.
4. **Decompose high-level goals** (p. 117): an abstract goal has sub-goals. A `leaf` that is abstract, or a statement that packs several goals into one, is a finding.
5. **Additional value** (pp. 117–118): the value to the stakeholder is stated, not only a feature.
6. **Reasons** (p. 118): why the goal exists. On a REQ-STK, Rationale holds it. On a goal there is no field: the statement holds it (as Example 8-7 does), or it is a finding. A Source that lists IDs gives origins, not reasons.
7. **No unnecessary restrictions** (p. 118): no solution or mechanism the stakeholder didn't need, unless law or contract imposes it. The fix follows Hint 8-2: the solution-free goal behind it.

