---
name: check-artefact
description: Quality check of one goal, scenario, requirement (REQ-STK, REQ-SYS, REQ-QLT) issue, or the system context document (docs/wiki/System-Context.md) against Pohl's templates, his documentation rules, and the §16.3 quality criteria that one artefact shows. Use when asked to check, review or quality-check a goal, scenario, requirement issue or system context, and when a writing skill self-checks its draft.
---

# Check one artefact against Pohl

A **quality check** of one artefact: one goal, scenario or requirement (REQ-STK, REQ-SYS, REQ-QLT) issue made from `.github/ISSUE_TEMPLATE/goal.yaml`, `scenario.yaml` or `requirement.yaml`, or the system context document `docs/wiki/System-Context.md` (decision 6 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Terms follow `GLOSSARY.md`. For issues, the template decides the artefact's format and Pohl decides its quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)). This skill only reads: it prints findings in chat and writes nothing to GitHub, to the issue or anywhere else.

Every rule here is quoted from the book, not from memory. The page numbers below say where to read; the book's text decides.

## 1. Read the artefact

For a GitHub issue:

```sh
gh issue view <N> --json number,title,body,labels,comments              # a comment may explain an odd field
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # super-goal, a scenario's goal, or a requirement's parent; 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --jq '.[] | [.number,.title] | @tsv'
```

For `docs/wiki/System-Context.md`, read the file directly (no `gh issue` commands), and read `GLOSSARY.md` to verify stakeholder role names and terminology.

A draft from a writing skill has no number or labels (or file on disk) yet: read its text instead, take its type from the template or document structure the writing skill drafted it with, and skip what needs issue links (parent, sub-issues).

Its `type:` label, file path, or a draft's template decides the rules. Read the rules file for its type in full:

| Label | Template / path | Artefact | Rules |
|---|---|---|---|
| `type:goal` | `goal.yaml` | goal | [`goal-rules.md`](goal-rules.md), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |
| `type:req-stakeholder` | `requirement.yaml`, Type `stakeholder` | REQ-STK | [`goal-rules.md`](goal-rules.md) (a usage-level goal, decision 8 of the [Pohl grilling](../../../docs/grilling/2026-11-26-pohl-requirements-skills.md)), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |
| `type:scenario` | `scenario.yaml` | scenario | [`scenario-rules.md`](scenario-rules.md), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |
| `type:req-system` | `requirement.yaml`, Type `system` | REQ-SYS | [`requirement-rules.md`](requirement-rules.md), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |
| `type:req-quality` | `requirement.yaml`, Type `quality` | REQ-QLT | [`requirement-rules.md`](requirement-rules.md), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |
| _(none — repo file)_ | `docs/wiki/System-Context.md` | system context | [`context-rules.md`](context-rules.md), [§16.3 criteria](#163-criteria-judged-from-one-artefact) |

For an issue with any other label, no `type:` label, or a label that disagrees with the template the body follows: say no rules of this skill apply yet, and stop.

A scenario is judged against its goal. Read the goal issue its "Goal satisfied" field names, and, when its References name a related scenario (`Related scenario: #<n> <ID> <title>`), that scenario too.

## 2. Find the book

Check that `docs/books/pohl-2010-md/` holds every spread step 3 lists for the artefact's type. If any is missing, stop: say the check needs Pohl's transcription and point to `docs/books/README.md`, which says how to get it. Never check without the book.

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

REQ-SYS or REQ-QLT:

| Rules | Pages | Spreads |
|---|---|---|
| §2.2 Requirement types, Definitions 2-3 to 2-5, Tab. 2-1, Examples 2-3 and 2-4, Hint 2-1 | pp. 17–22 | `pp-16-17` to `pp-22-23`, four spreads |
| §13.2 Solution-oriented requirements: key differences and relationships | pp. 216–219 | `pp-216-217`, `pp-218-219` |
| §16.4, §16.4.2 Acceptance criteria for individual functional and quality requirements (Examples 16-6, 16-7) | pp. 302, 304–305 | `pp-302-303`, `pp-304-305` |
| §17.1 Separating functional and quality requirements (Examples 17-2, 17-3) | pp. 308–309 | `pp-308-309` |
| §17.4.2 Ambiguity in natural language (Examples 17-6 to 17-11) | pp. 318–323 | `pp-318-319`, `pp-320-321`, `pp-322-323` |
| §17.5.1–§17.5.2 Glossaries and syntactic requirements patterns (Fig. 17-4, Example 17-13) | pp. 323–326 | `pp-322-323`, `pp-324-325`, `pp-326-327` |
| §18.3–§18.4 Requirements attributes (Tab. 18-1, 18-2, 18-4, 18-7, 18-8) and information model (Fig. 18-6) | pp. 340–344, 346–351 | `pp-340-341` to `pp-350-351`, six spreads |

System context (`docs/wiki/System-Context.md`):

| Rules | Pages | Spreads |
|---|---|---|
| §4.1 System vision | p. 42 | `pp-42-43` |
| §5.1–§5.4 System context, system and context boundaries, grey zones, irrelevant environment, need to document context aspects (Definitions 5-1 to 5-4, Hints 5-1 and 5-2) | pp. 64–72 | `pp-64-65` to `pp-72-73`, five spreads |
| §6.1–§6.2 Four context facets, three types of context aspects, requirement sources (Def. 6-1, Hint 6-1), context objects, properties and relationships (Hint 6-2) | pp. 76–82 | `pp-76-77` to `pp-82-83`, four spreads |
| §17.5.1 Glossaries | pp. 323–324 | `pp-322-323`, `pp-324-325` |

Cite a page from the `<!-- p. N -->` marker above the passage, not from the file name. When a finding needs a passage the map doesn't list (glossary use, §17.5, for example), find it through the map's chapter rows, cite it, and name it under **Map gaps** in the report; adding it to the map is a separate change, as the map's "Adding a topic" section says.

## 4. Apply every rule

Go field by field through the issue body (or section by section through `docs/wiki/System-Context.md`) and apply every rule in the artefact's rules file and in [§16.3 criteria](#163-criteria-judged-from-one-artefact) to the content as it is. Each rule ends with a verdict: a finding, or met. A rule you didn't apply is a rule not checked.

For GitHub issues, when Pohl needs information that the template has no field for, or defines a field differently, that is a **template suggestion** candidate, not a finding against the issue. List it; never ask for a section the template lacks. (`docs/wiki/System-Context.md` is a repo Markdown file, not an issue template, so missing sections are findings directly.)

## 5. Report

Print, in chat:

1. **Findings.** One row per defect; a defect that breaks several rules (vague words under Rule 3 and Verifiable, an empty Priority under Complete and Rated) is one row citing them all. Each row: the artefact (`#N ID`, the ID alone for an issue draft, or `System-Context.md` for system context), the field or section, the rule with its page (`Rule 3, p. 117`; `Scenario rule 2, p. 179`; `Requirement rule 8, p. 302`; `Context rule 2, p. 66`; `§16.3 Atomic, p. 301`), the problem with the words quoted from the artefact, and a suggested fix, rewritten text where the fix is wording. Most severe first: a rule broken outright before a borderline one.
2. **Met.** One line naming the rules that hold.
3. **Scenario types** (scenarios only). One line per classification in [Scenario types](scenario-rules.md#scenario-types): the scenario's value, the words that show it, and the page. "Not shown" when the text doesn't decide it.
4. **Template suggestion candidates** (issues only; omit for `docs/wiki/System-Context.md`). For each: the Pohl passage and page, what our template lacks or defines differently, and the field it would take. When step 1 of `docs/agents/template-suggestions.md` finds it raised already, name its issue. These are candidates for the team; raising one as a `type:change` issue is a separate step, with Alef's OK, as `docs/agents/template-suggestions.md` describes.
5. **Not judged.** The criteria one artefact can't show: *correct* and *agreed* (only stakeholders can confirm them, p. 300), *up to date* (whether it reflects current stakeholder wishes and regulations, p. 301), *traceable* and *consistent* across the set (the planned `check-traceability` and `check-consistency` skills). A lead for them that you noticed may go here, one line each. A contradiction inside the one artefact is still reported, as §16.3 Consistent, p. 301.
6. **Map gaps.** Each passage cited that `docs/references/pohl-2010/map.md` doesn't list: its section, page and spread. Omit when none.

Pohl warns against over-polishing goals at the cost of eliciting new ones (p. 119). Report what a rule shows; leave out matters of taste.

## §16.3 criteria judged from one artefact

Pp. 300–301. Apply each to every artefact.

- **Complete** (p. 300): every field or required section filled, per the fields or sections table in the artefact's rules file.
- **Unambiguous** (p. 300): only one valid interpretation. Quote the phrase and give two readings, as Example 16-1 does.
- **Comprehensible** (pp. 300–301): a stakeholder can read it. A word `GLOSSARY.md` lists under _Avoid_ is a finding; a short form it doesn't list ("helper") is borderline. On `docs/wiki/System-Context.md`, a stakeholder role missing from `GLOSSARY.md` is also a finding (Context rule 10).
- **Verifiable** (p. 301): a stakeholder can check whether the system fulfils it. A limit "still to be set" makes the artefact unverifiable now; report it and say which open question settles it. On a requirement (REQ-STK, REQ-SYS or REQ-QLT), each Acceptance Criteria bullet must allow an objective test with no leeway for interpretation (§16.4, p. 302); an open note or scope disclaimer there is not a criterion. On a scenario, each Post-Condition is a state a stakeholder can check after the scenario ends. On `docs/wiki/System-Context.md`, the system vision must be stated so it can be checked once the platform exists (§4.1, p. 42; Context rule 1).
- **Atomic** (p. 301): one coherent fact. Loosely coupled facts that split easily are a finding, as in Example 16-3; an AND-goal whose parts are its sub-goals is not. A scenario with more than one interaction sequence breaks Scenario rule 7 instead.
- **Rated** (p. 301): relevance or stability documented. On a requirement (REQ-STK, REQ-SYS or REQ-QLT), Priority; on a goal or scenario, there is no field: a template suggestion candidate, not a finding. On `docs/wiki/System-Context.md`, each item carries an `evidence`, `assumption`, or `open decision` marker (Context rule 9).
