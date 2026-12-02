# Scenario rules

Part of the `check-artefact` skill: read [`SKILL.md`](SKILL.md) for the steps and the §16.3 criteria. These rules apply to a scenario issue.

## Fields and Tab. 11-2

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

A row marked "none" is a template suggestion candidate when Pohl's text shows it matters to this scenario. Tab. 11-2's row 12 also lists the seven goal rules: they apply to the goal issue, checked on its own, not to the scenario.

The template's own field descriptions are the course's rules (decision 7 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)) and are checked too, citing the template: Kind against its option descriptions; Goal satisfied names a goal issue (`#N G-…`) and agrees with the parent issue; Actors names everyone who takes part; Narrative is a short paragraph seen from outside that "describe[s] what happens, not each click or screen"; Steps are "a few high-level numbered steps, one interaction per step"; Post-Conditions say what is true when the scenario ends.

## The eleven scenario rules (§11.4, pp. 178–183)

Apply each to every sentence of the Narrative and the Steps; Rule 6 applies to the Steps only. Read the rule and its example in the book first. Cite them as "Scenario rule N", so they don't read as the goal rules.

1. **Present tense** (p. 178). Past tense is a finding. What happened before the scenario starts belongs in Pre-Conditions / Triggers, in the present tense, not in the Narrative.
2. **Active voice** (p. 179). A passive clause that hides who acts ("is shown", "is told") is a finding; the fix names the actor.
3. **Subject–predicate–object** (p. 179). A sentence that hides its subject, predicate or object behind other parts is a finding, as Example 11-5's "By means of the user database, the system validates …" does. A short time clause before the subject is met: Example 11-12's improved definition opens "After five unsuccessful login attempts, the system locks …" (p. 182).
4. **No modal verbs** (p. 179): can, could, may, might, must, shall, should, would. A scenario says what happens, not what may happen.
5. **One interaction per sentence** (p. 180). A sentence that chains several interactions is a finding, as in Example 11-7.
6. **Number each step** (p. 180). Steps, when present, are numbered. No Steps is not a finding: the template makes them optional, and Hint 11-2 (p. 170) puts the narrative first and numbered steps in the final documentation.
7. **One interaction sequence per scenario** (p. 180). Branches inside one scenario ("if …, otherwise …") are a finding. Numbered variations (`2a`), each marked as an alternative or exception, are met, as in Example 11-9's improved definition and the template's Steps description.
8. **View from afar** (p. 181). Platform-internal workflows (databases, servers, queues) and screen-level detail are a finding when the scenario is about how actors and the platform interact.
9. **Name the actors** (p. 182). In each interaction, the actor who starts it and the actor it affects are named. "Someone" or "it" as the one who starts an interaction is a finding, and so is an interaction whose affected actor is unclear.
10. **State the goal** (p. 182). Goal satisfied names the goal the scenario satisfies or fails to satisfy.
11. **Focus on the goal** (p. 183). Every sentence helps to show how the goal is satisfied or fails. Text that doesn't is a finding: background, and text that belongs in another field ("This scenario branches from …" belongs in References).

## Scenario types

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
- **Alternative or exception: related to its main scenario.** It names the scenario it replaces part of, and the condition or event that starts it, in Pre-Conditions / Triggers (p. 163; Hint 10-4, p. 163). A missing one is a finding. Also a finding: the named scenario has already ended when the event occurs, as the event "occurs in some interaction step during the execution of another scenario" (p. 162).
- **System-internal (type A).** When the goal is an actor's, a type A scenario is a Scenario rule 8 finding (p. 181). Hint 10-3 (p. 161) prefers context scenarios (type C) "if possible": advice, not a finding.

## Kind against Pohl

The template's Kind holds one value from two of the classifications above, goal satisfaction (negative, misuse) and variant (main, alternative, exception), and defines exception as "a special event makes the goal fail", where Pohl's exception scenario is the platform's reaction to that event, trying to satisfy the goal "to the extent that is achievable" (Definition 10-9 and the text above it, p. 162). That difference is decision 9 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md).

Compare Kind with the values you gave:

- **Kind breaks the template's own option description** (a "main" that fails its goal): a finding, citing the template.
- **Kind follows the template but disagrees with Pohl**: for example an "exception" in which the platform doesn't react, which is a negative scenario by Definition 10-2. Name it as a **template suggestion candidate**: Kind's value, Pohl's values with their pages, and the field it would take. It is never a finding against the issue.
- **Kind agrees with Pohl, but the scenario has a value on the other classification** that the one dropdown can't also hold: an exception that is also negative or positive, say. The same candidate.
- **Kind agrees, and the other classification is not shown**: no candidate from this scenario.

One candidate covers every way Kind disagrees, however many points showed it.
