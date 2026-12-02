---
name: check-artefact
description: Quality check of one goal, REQ-STK or scenario issue against Pohl's templates, his goal and scenario rules, and the §16.3 quality criteria that one artefact shows. Use when asked to check, review or quality-check a goal, stakeholder requirement or scenario issue, and when a writing skill self-checks its draft.
---

# Check one artefact against Pohl

A **quality check** of one artefact: one goal, REQ-STK or scenario issue, made from `.github/ISSUE_TEMPLATE/goal.yaml`, `requirement.yaml` or `scenario.yaml`. Terms follow `GLOSSARY.md`. The template decides the artefact's format and Pohl decides its quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)). This skill only reads: it prints findings in chat and writes nothing to GitHub, to the issue or anywhere else.

Every rule here is quoted from the book, not from memory. The page numbers below say where to read; the book's text decides.

## 1. Find the book

Check that `docs/books/pohl-2010-md/` holds every spread step 3 lists. If any is missing, stop: say the check needs Pohl's transcription and point to `docs/books/README.md`, which says how to get it. Never check without the book.

## 2. Read the artefact

```sh
gh issue view <N> --json number,title,body,labels,comments              # a comment may explain an odd field
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # super-goal, or a scenario's goal; 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --jq '.[] | [.number,.title] | @tsv'
```

A draft from a writing skill has no number yet: read its text instead, and skip what needs links (parent, sub-issues).

Its `type:` label decides the rules:

| Label | Artefact | Rules |
|---|---|---|
| `type:goal` | goal | [Goal and REQ-STK rules](#goal-and-req-stk-rules), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |
| `type:req-stakeholder` | REQ-STK | [Goal and REQ-STK rules](#goal-and-req-stk-rules): a REQ-STK is a usage-level goal in Pohl's terms (decision 8 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)); [§16.3 criteria](#163-criteria-judged-from-one-artefact) |
| `type:scenario` | scenario | [Scenario rules](#scenario-rules), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |

Any other label, no `type:` label, or a label that disagrees with the template the body follows: say no rules of this skill apply yet, and stop.

A scenario is judged against its goal. Read the goal issue its "Goal satisfied" field names, and, when its References or Narrative say it branches from another scenario, that scenario too.

## 3. Read Pohl

Read through the map, `docs/references/pohl-2010/map.md`. Read the spreads for the artefact's type in full before judging anything.

Every artefact:

| Rules | Pages | Spreads |
|---|---|---|
| §16.3 quality criteria, Examples 16-1 to 16-3 | pp. 300–301 | `pp-300-301` |

Goal or REQ-STK:

| Rules | Pages | Spreads |
|---|---|---|
| Tab. 8-1, goal template, and how p. 114 groups its rows | pp. 114–115 | `pp-114-115` |
| Tab. 8-2, a filled example | p. 116 | `pp-116-117` |
| §8.2, the seven rules, Examples 8-2 to 8-8, Hint 8-2 | pp. 116–118 | `pp-116-117`, `pp-118-119` |
| Don't over-polish; Hint 8-3 | p. 119 | `pp-118-119` |
| §16.4 acceptance criteria (for verifiable) | pp. 302–303 | `pp-302-303` |

Scenario:

| Rules | Pages | Spreads |
|---|---|---|
| Definition of a scenario; context information (actors, preconditions, postconditions) | pp. 142–145 | `pp-142-143`, `pp-144-145` |
| Ch. 10, the scenario types, Definitions 10-1 to 10-9, Hints 10-1 to 10-4 | pp. 148–163 | `pp-148-149` to `pp-162-163`, eight spreads |
| Hint 11-2, narrative first; Tab. 11-2, scenario template; Tab. 11-3, a filled example | pp. 170–173 | `pp-170-171`, `pp-172-173` |
| §11.4, the eleven rules, Examples 11-3 to 11-12, Hint 11-6 | pp. 178–183 | `pp-178-179`, `pp-180-181`, `pp-182-183` |

Cite a page from the `<!-- p. N -->` marker above the passage, not from the file name. When a finding needs a passage the map doesn't list (glossary use, §17.5, for example), add it to the map first, as its "Adding a topic" section says, including checking each new spread against its page images.

## 4. Apply every rule

Go field by field through the issue body and apply every rule in the artefact's sections below to the field's content as it is. Each rule ends with a verdict: a finding, or met. A rule you didn't apply is a rule not checked.

When Pohl needs information that the template has no field for, or defines a field differently, that is a **template suggestion** candidate, not a finding against the issue. List it; never ask for a section the template lacks.

## 5. Report

Print, in chat:

1. **Findings.** One row per defect; a defect that breaks several rules (vague words under Rule 3 and Verifiable, an empty Priority under Complete and Rated) is one row citing them all. Each row: the issue (`#N ID`), the field, the rule with its page (`Rule 3, p. 117`; `Scenario rule 2, p. 179`; `§16.3 Atomic, p. 301`), the problem with the words quoted from the issue, and a suggested fix, rewritten text where the fix is wording. Most severe first: a rule broken outright before a borderline one.
2. **Met.** One line naming the rules that hold.
3. **Scenario types** (scenarios only). One line per classification in [Scenario types](#scenario-types): the scenario's value, the words that show it, and the page. "Not shown" when the text doesn't decide it.
4. **Template suggestion candidates.** For each: the Pohl passage and page, what our template lacks or defines differently, and the field it would take. When step 1 of `docs/agents/template-suggestions.md` finds it raised already, name its issue. These are candidates for the team; raising one as a `type:change` issue is a separate step, with Alef's OK, as `docs/agents/template-suggestions.md` describes.
5. **Not judged.** The criteria one artefact can't show: *correct* and *agreed* (only stakeholders can confirm them, p. 300), *up to date* (whether it reflects current stakeholder wishes and regulations, p. 301), *traceable* and *consistent* across the set (the planned `check-traceability` and `check-consistency` skills). A lead for them that you noticed may go here, one line each. A contradiction inside the one artefact is still reported, as §16.3 Consistent, p. 301.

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

## Scenario rules

### Fields and Tab. 11-2

How the template's fields line up with Tab. 11-2's rows (pp. 171–172). A field that is empty, or still holds the template's placeholder (`YYYY-MM-DD`, or `<actor + goal>` in the title), is a §16.3 Complete finding (p. 300). Steps (optional) is exempt; see Scenario rule 6.

| Tab. 11-2 row | Scenario field |
|---|---|
| 1 Identifier | ID, and the title's prefix; the two must agree |
| 2 Name | title after the ID |
| 3 Author, 4 Version, 5 Change history | Changelog rows |
| 6 Priority | none |
| 7 Criticality | none |
| 8 Source | none; the "Source" line of References holds it |
| 9 Responsible stakeholder | none |
| 10 Short description | Narrative |
| 11 Scenario type | Kind, which holds two of ch. 10's classifications in one value; see [Kind against Pohl](#kind-against-pohl) |
| 12 Goal(s) | Goal satisfied, and the parent issue |
| 13 Actors | Actors |
| 14 Precondition | Pre-Conditions / Triggers |
| 15 Postcondition | Post-Conditions |
| 16 Result | none |
| 17 Scenario steps | Steps (optional), or the Narrative while there are none ("narrative/sequentially numbered/tabular", p. 172) |
| 18 Qualities | References, REQ-QLT lines |
| 19 Relationships to other scenarios | References, "Branches from" lines |
| 20 Supplementary information | none |

A row marked "none" is a template suggestion candidate when Pohl's text shows it matters to this scenario; list each such row once, not once per issue. Tab. 11-2's row 12 also lists the seven goal rules: they apply to the goal issue, checked on its own, not to the scenario.

The template's own field descriptions are the course's rules (decision 7 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)) and are checked too, citing the template: Kind against its option descriptions; Goal satisfied names a goal issue (`#N G-…`) and agrees with the parent issue; Actors names everyone who takes part; Narrative is a short paragraph seen from outside that "describe[s] what happens, not each click or screen"; Steps are "a few high-level numbered steps, one interaction per step" (the rest of its description repeats Scenario rules 1, 2, 4 and 7); Post-Conditions say what is true when the scenario ends.

### The eleven scenario rules (§11.4, pp. 178–183)

Apply each to every sentence of the Narrative and the Steps; Rule 6 applies to the Steps only. Read the rule and its example in the book first. Cite them as "Scenario rule N", so they don't read as the goal rules.

1. **Present tense** (p. 178). Past tense is a finding. What happened before the scenario starts belongs in Pre-Conditions / Triggers, in the present tense, not in the Narrative.
2. **Active voice** (p. 179). A passive clause that hides who acts ("is shown", "is told") is a finding; the fix names the actor.
3. **Subject–predicate–object** (p. 179). A sentence that hides its subject, predicate or object behind other parts is a finding, as Example 11-5's "By means of the user database, the system validates …" does. A short time clause before the subject is met: Example 11-12's improved definition opens "After five unsuccessful login attempts, the system locks …" (p. 182).
4. **No modal verbs** (p. 179): can, could, may, might, must, shall, should, would. A scenario says what happens, not what may happen.
5. **One interaction per sentence** (p. 180). A sentence that chains several interactions is a finding, as in Example 11-7.
6. **Number each step** (p. 180). Steps, when present, are numbered. No Steps is not a finding: the template makes them optional, and Hint 11-2 (p. 170) puts the narrative first and numbered steps in the final documentation.
7. **One interaction sequence per scenario** (p. 180). Branches inside one scenario ("if …, otherwise …") are a finding. Numbered variations (`2a`), each marked as an alternative or exception, are met, as in Example 11-9's improved definition and the template's Steps description.
8. **View from afar** (p. 181). Platform-internal workflows (databases, servers, queues) and screen-level detail are a finding when the scenario is about how actors and the platform interact.
9. **Name the actors** (p. 182). In each interaction, the actor who starts it and the actor it affects are named, and listed in Actors. "Someone" or "it" as the one who starts an interaction is a finding, and so is an interaction whose affected actor is unclear.
10. **State the goal** (p. 182). Goal satisfied names the goal the scenario satisfies or fails to satisfy.
11. **Focus on the goal** (p. 183). Every sentence helps to show how the goal is satisfied or fails. Text that doesn't is a finding: background, and text that belongs in another field ("This scenario branches from …" belongs in References).

### Scenario types

Ch. 10 classifies scenarios in several ways, and its types "are not mutually exclusive" (p. 148): a scenario has a value on each classification at once. Read the Narrative, Steps, conditions, the goal, and the scenario this one branches from, then give the value with the words that show it. "Not shown" when the text doesn't decide it is not a finding.

| Classification | Values | Decided by |
|---|---|---|
| Goal satisfaction (§10.2–10.3, pp. 150–152) | positive; negative, allowed or forbidden; misuse | whether the sequence satisfies the goal in Goal satisfied (Definitions 10-1, 10-2, p. 150); for an AND-goal, the parts the scenario is about, named. A negative scenario is allowed when the platform must still support it, forbidden when its failure can't be tolerated and the stakeholders must take measures to prevent it (pp. 150–151). Misuse: a hostile actor uses the platform against the stakeholders' intention (Definition 10-3, p. 152) |
| Variant (§10.7, pp. 161–163) | main, alternative, exception | main: the sequence normally executed to satisfy the goal (Definition 10-7, p. 161); alternative: executed instead of the main scenario, and still satisfies its goals (Definition 10-8, p. 161); exception: executed instead of another scenario when an exceptional event occurs in one of that scenario's steps, after which one or more of its goals can't be satisfied (Definition 10-9, p. 162); the platform tries to satisfy them "to the extent that is achievable" (p. 162) |
| State (§10.1, pp. 148–149) | current-state, desired-state | today's usage, or the desired usage of the platform |
| Purpose (§10.4, pp. 152–154) | descriptive, exploratory, explanatory | describes a workflow; compares alternative solutions; gives the reasons for its interactions |
| Abstraction (§10.5, pp. 154–156) | instance, type, mixed | concrete actors and inputs ("Ana", "Saturday morning"), roles and types of input ("a student"), or both |
| Context (§10.6, pp. 156–161) | system-internal (A), interaction (B), context (C) | only interactions inside the platform; interactions between the platform and its actors; those plus interactions among the actors or other context |

Three rules follow from the types:

- **Negative: allowed or forbidden.** The stakeholders must decide which (p. 151). When the text doesn't show it, the template has no field for it: part of the Kind candidate below.
- **Alternative or exception: related to its main scenario.** It names the scenario it replaces part of, and the condition or event that starts it, in Pre-Conditions / Triggers (p. 163; Hint 10-4, p. 163). A missing one is a finding: Hint 10-4 tells to document it, where Hint 10-3 below says only "if possible". So is a named scenario that has already ended before the event, as the event "occurs in some interaction step during the execution of another scenario" (p. 162).
- **System-internal (type A).** When the goal is an actor's, a type A scenario is a Scenario rule 8 finding (p. 181). Hint 10-3 (p. 161) prefers context scenarios (type C) "if possible": advice, not a finding.

### Kind against Pohl

The template's Kind holds one value from two of the classifications above, goal satisfaction (negative, misuse) and variant (main, alternative, exception), and defines exception as "a special event makes the goal fail", where Pohl's exception scenario is the platform's reaction to that event, trying to satisfy the goal "to the extent that is achievable" (Definition 10-9 and the text above it, p. 162). That difference is template suggestion #152 (decision 9 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)).

Compare Kind with the values you gave:

- **Kind breaks the template's own option description** (a "main" that fails its goal): a finding, citing the template.
- **Kind follows the template but disagrees with Pohl**: for example an "exception" in which the platform doesn't react, which is a negative scenario by Definition 10-2. Name it as a **template suggestion candidate**: Kind's value, Pohl's values with their pages, and the field it would take. It is never a finding against the issue.
- **Kind agrees with Pohl, but the scenario has a value on the other classification** that the one dropdown can't also hold: an exception that is also negative or positive, say. The same candidate.
- **Kind agrees, and the other classification is not shown**: no candidate from this scenario.

One candidate covers every way Kind disagrees, however many points showed it.

## §16.3 criteria judged from one artefact

Pp. 300–301. Apply each to every artefact.

- **Complete** (p. 300): every field filled, per the artefact's fields table.
- **Unambiguous** (p. 300): only one valid interpretation. Quote the phrase and give two readings, as Example 16-1 does.
- **Comprehensible** (pp. 300–301): a stakeholder can read it. A word `GLOSSARY.md` lists under _Avoid_ is a finding; a short form it doesn't list ("helper") is borderline.
- **Verifiable** (p. 301): a stakeholder can check whether the system fulfils it. A limit "still to be set" makes the artefact unverifiable now; report it and say which open question settles it. On a REQ-STK, each Acceptance Criteria bullet must allow an objective test with no leeway for interpretation (§16.4, p. 302); an open note there is not a criterion. On a scenario, each Post-Condition is a state a stakeholder can check after the scenario ends.
- **Atomic** (p. 301): one coherent fact. Loosely coupled facts that split easily are a finding, as in Example 16-3; an AND-goal whose parts are its sub-goals is not. A scenario with more than one interaction sequence breaks Scenario rule 7 instead.
- **Rated** (p. 301): relevance or stability documented. On a REQ-STK, Priority; on a goal or scenario, there is no field: a template suggestion candidate, not a finding.
