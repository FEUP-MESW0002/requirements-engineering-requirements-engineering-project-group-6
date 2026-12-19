# Requirement rules (REQ-SYS and REQ-QLT)

Part of the `check-artefact` skill: read [`SKILL.md`](SKILL.md) for the steps, the §16.3 criteria, and the system context alignment checks. These rules apply to a system requirement (`type:req-system`, `REQ-SYS`) or quality requirement (`type:req-quality`, `REQ-QLT`) issue. They run only when Alef asks for a Pohl check; by default a requirement is checked against [`requirement-rules-29148.md`](requirement-rules-29148.md) ([ADR 0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md)).

## Fields and §18.3 attributes

How `.github/ISSUE_TEMPLATE/requirement.yaml` lines up with Pohl's requirements attributes (§18.3, Tab. 18-1 to Tab. 18-8, pp. 340–348). A field that is empty, holds `_No response_`, or still holds the template's placeholder (`YYYY-MM-DD`, `<short statement>`) is a §16.3 Complete finding (p. 300). Wiki Link is optional and exempt.

| Pohl attribute | Table, page | Requirement field |
|---|---|---|
| Identifier | Tab. 18-1, p. 341 | ID, and the title's prefix (`REQ-SYS-<NNN>` or `REQ-QLT-<NNN>`); the two must agree |
| Name | Tab. 18-1, p. 341 | title after the ID |
| Source | Tab. 18-2, p. 341 | Source |
| Context facet | Tab. 18-2, p. 341 | none |
| Reason | Tab. 18-2, p. 341 | Rationale |
| Responsible person | Tab. 18-2, p. 341 | Author / Responsible, a team member as `GLOSSARY.md` defines **Responsible stakeholder** |
| Using stakeholders | Tab. 18-2, p. 341 | none; may show in the Statement |
| Requirement type | Tab. 18-4, p. 343 | Type (`system` or `quality`), and the matching `type:req-system` or `type:req-quality` label |
| Short description | Tab. 18-4, p. 343 | Statement |
| Additional information | Tab. 18-4, p. 343 | Wiki Link (optional) |
| Cross references | Tab. 18-4, p. 344 | Derives from (and parent issue), Dependencies / Related Links |
| Priority | Tab. 18-7, p. 347 | Priority (and §16.3 Rated, p. 301) |
| Risk, Criticality, Stability, Life-cycle phase | Tab. 18-7, p. 347 | none |
| Authors, Version, Change history | Tab. 18-8, p. 348 | Author / Responsible, Changelog rows |

Fields with no Tab. 18-x row: Acceptance Criteria (serves §16.3 Verifiable, p. 301, and §16.4 / §16.4.2, pp. 302, 304–305). Documentation aspects (Tab. 18-3), content status (Tab. 18-4), negotiation (Tab. 18-5) and validation (Tab. 18-6) are intentionally deferred (`docs/12-documentation/divergences-from-pohl.md`); do not report them. Other rows marked "none" are template suggestion candidates when Pohl's text shows they matter to this requirement.

The template's own field descriptions are the course's rules (decision 7 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)) and are checked too, citing the template:

- `Type` (`system` or `quality`) and `type:` label (`type:req-system` or `type:req-quality`) agree. The `ID` prefix doesn't have to match them: the REQ-… ID is a name tag that stays unchanged when a requirement is reclassified (`docs/agents/issue-tracker.md`, **Identification**).
- `Derives from` names the parent issue (`#N REQ-STK-…`, or the goal/scenario it derives from) and agrees with the parent sub-issue link.
- `Statement` uses `"shall"` for a requirement and `"may"` for a wish, states one requirement per issue, and avoids magic numbers (state a limit once and refer to it).
- `Acceptance Criteria` uses bullet points that define verification conditions.
- `Priority` is one of `critical`, `high`, `medium`, `low` (and agrees with any `priority:` label on the issue).

## Requirement type and separation (§2.2, §17.1)

1. **Matches its requirement type** (§2.2, pp. 17–22).
   - A `REQ-SYS` specifies functionality: a service the system provides, how it reacts to inputs, or how it behaves in particular situations (Definition 2-3, p. 17).
   - A `REQ-QLT` defines a quality property of the entire system or of a component, service or function (Definition 2-4, p. 18) and names the specific quality property (Tab. 2-1, pp. 18–19: Availability, Efficiency, Flexibility, Integrity, Interoperability, Reliability, Robustness, Usability, Maintainability, Portability, Reusability, Testability, or performance/safety).
   - **No "non-functional requirement"** (§2.2.2, Hint 2-1, pp. 19–22; `GLOSSARY.md` _Avoid_). Check whether a `REQ-QLT` conceals an underspecified functional requirement (Examples 2-3, 2-4, pp. 20–21) or an underspecified quality requirement (p. 22) that needs refining. If a requirement is actually a **constraint** (Definition 2-5, p. 22), note it: `requirement.yaml` has no `constraint` type yet (a template suggestion candidate).
2. **Separate function and quality** (§17.1, Examples 17-2 and 17-3, pp. 308–309). Functional and quality aspects should be documented separately, even when logically related, so neither is overlooked during testing and a quality property affecting several functions is not duplicated. A `REQ-SYS` that bundles a separate quality property (such as a response-time bound) or a `REQ-QLT` that bundles functional behaviour without separating them is a finding.

## Traceability to source, goal and scenario (§13.2.2, §16.3, §18.3.2, §18.4.2)

3. **Names its source** (§16.3 Traceable, p. 300; Example 16-4, p. 303; Tab. 18-2, p. 341). `Source` must unambiguously name where the requirement comes from in one of the forms `docs/agents/issue-tracker.md` (Source) allows: elicitation IDs from `docs/11-requirements-elicitation/00-ids.md` (the only way a stakeholder enters), a regulation with its article, `Standard: <name and section>`, team analysis, or its parent goal or REQ-STK. A missing, empty or vague source, a `Stakeholder:` line, a `Team decision` line without a link to its record, or a `Standard` or team-analysis item without a Rationale is a finding.
4. **Derives from a goal or scenario** (§13.2.2, pp. 218–219; §18.4.2 Fig. 18-6, p. 351). Each solution-oriented requirement must trace to at least one goal (to prevent gold plating, p. 219) and should link to the scenario(s) it derives from or relates to (Fig. 18-6, p. 351).
   - Missing `Derives from` (or a `Derives from` that names no goal or `REQ-STK` issue, or disagrees with the parent sub-issue link) is a finding.
   - A `REQ-SYS` or `REQ-QLT` that names no scenario in `Dependencies / Related Links` (or `Derives from`) is a finding (Fig. 18-6, p. 351); if the issue explains why no scenario covers it (for example, a system-wide quality or access restriction), report it as borderline and note Fig. 18-6, p. 351.

## Natural-language statement (§13.2.1, §17.4.2, §17.5.2)

Apply to the Statement (and check Acceptance Criteria for ambiguity and vagueness too):

5. **Syntactic pattern and active voice** (§17.5.2, Fig. 17-4, Example 17-13, pp. 325–326). Prefer Pohl's syntactic requirements pattern: `[<When>] <System name> <Shall/Should/...> <Process> <Object>` (or `PROVIDE <whom?> WITH THE ABILITY TO <process>`, or `BE ABLE TO <process>`). Passive voice that hides who acts, or omitting the system as grammatical subject when a system function is being specified, is a finding (pp. 325–326).
6. **Unambiguous and not vague** (§16.3 Unambiguous, p. 300; §17.4.2, pp. 318–323). Check all five causes in §17.4.2:
   - *Underspecification* (p. 318): missing details that let stakeholders assume different behaviour.
   - *Lexical ambiguity* (pp. 318–319): synonyms or homonyms — check against `GLOSSARY.md` (§17.5.1, pp. 323–324).
   - *Syntactic ambiguity* (Examples 17-6, 17-7, pp. 319–320): a sentence with two valid parse trees.
   - *Semantic ambiguity* (Examples 17-8, 17-9, pp. 320–321): unclear precedence of logical operators (`and`, `or`, `not`).
   - *Referential ambiguity* (Example 17-10, p. 322): a pronoun (`it`, `they`, `this`) with an unclear antecedent.
   - *Vagueness of terms* (Example 17-11, pp. 322–323): a term with borderline cases (`as soon as`, `straight away`, `normal`, `timely`, `user-friendly`) unless Acceptance Criteria give it a sharp, objective bound.
7. **Detail for realisation** (§13.2.1, p. 217). Unlike goals and scenarios, a solution-oriented requirement must be detailed enough to allow unambiguous realisation and testing.

## Acceptance criteria and verifiability (§16.3, §16.4, §16.4.2)

8. **Verifiable acceptance criteria** (§16.3 Verifiable, Example 16-2, p. 301; §16.4, p. 302; §16.4.2, Examples 16-6 and 16-7, pp. 304–305).
   - Missing or empty `Acceptance Criteria` is a finding (§16.3 Complete, p. 300; §16.3 Verifiable, p. 301).
   - Every bullet must allow an objective test with no leeway for misinterpretation or intentional manipulation (§16.4, p. 302), ideally with concrete inputs/outputs, operating conditions or measurable target values (Examples 16-6 and 16-7, p. 305).
   - A scope disclaimer ("This requirement does not set…") or an open note ("still to be set") in Acceptance Criteria is not a verification criterion; an unset bound makes the requirement unverifiable now — report it and say which open question settles it.
   - Any vague timing or quality term in the Statement must be bounded by a testable metric or condition in Acceptance Criteria (Example 16-2, p. 301; Examples 16-6 and 16-7, p. 305).
