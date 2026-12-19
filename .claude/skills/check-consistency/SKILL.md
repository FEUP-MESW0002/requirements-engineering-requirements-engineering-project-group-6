---
name: check-consistency
description: Quality check of consistency across goal, scenario and requirement (REQ-STK, REQ-SYS, REQ-QLT) issues, on the whole set or on one issue against the issues it links to. Requirements are compared in ISO/IEC/IEEE 29148 terms by default, and in Pohl's only on request. Use when asked to find contradicting requirements, goal conflicts, inconsistent glossary terms or duplicate artefacts across issues, and when quality-check runs it.
---

# Check consistency across the set

A **quality check** of how the team's requirements artefacts agree with each other: the goal, scenario and requirement (REQ-STK, REQ-SYS, REQ-QLT) issues made from `.github/ISSUE_TEMPLATE/`. Terms follow `GLOSSARY.md`. This skill only reads. It prints findings in chat and writes nothing to GitHub or to any file.

It has two modes:

- **Whole set** (no issue given): every artefact in the set against every other.
- **One issue** (`#N` given, as `quality-check #N` runs it): issue N against the issues it links to.

What other skills check, this one leaves alone. `quality-check` merges these skills' findings, so a defect reported twice is noise.

| Not here | Where |
|---|---|
| A contradiction inside one artefact (§16.3 Consistent, p. 301) | `check-artefact` |
| A word `GLOSSARY.md` lists under _Avoid_, in one artefact (§16.3 Comprehensible) | `check-artefact` |
| Clashes with `docs/pohl/system-context.md` | `check-artefact`, system context alignment |
| Broken, stale or one-way links; a goal with no scenario; a requirement with no source | `check-traceability` and `.claude/skills/check-traceability/check-links.py` |

**Which frame.** Goals and scenarios are compared with Pohl's rules. Requirements are compared in ISO/IEC/IEEE 29148 terms by default ([ADR 0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md); decisions 2 and 10 of the [29148 grilling](../../../docs/grilling/2026-12-19-29148-only-requirements.md)): a finding whose artefacts are all requirements cites only 29148, through Consistency rule 6. A finding that involves a goal or a scenario cites Pohl. When Alef asks for a Pohl check, requirements take Pohl's rules too.

Every rule here is quoted from the book or the standard, not from memory. The page numbers below say where to read; the text decides.

## 1. Read Pohl

Read these spreads in full from `docs/books/pohl-2010-md/`, found through `docs/references/pohl-2010/map.md`. If any is missing, stop: say the check needs Pohl's transcription and point to `docs/books/README.md`. Never check without the book.

| Rules | Pages | Spreads |
|---|---|---|
| §7.4 Goal dependencies, Definitions 7-1 to 7-5, Examples 7-3 to 7-7 | pp. 108–111 | `pp-108-109`, `pp-110-111` |
| §16.3 Consistent, as one artefact's criterion and the set's | p. 301 | `pp-300-301` |
| §17.3 Consistency of a requirements document: the three types of inconsistency; Hint 17-2, avoid redundancy | pp. 315–317 | `pp-314-315`, `pp-316-317` |
| §17.5.1 Glossaries: synonyms, homonyms, the risks a glossary reduces | pp. 323–324 | `pp-322-323`, `pp-324-325` |

Read `GLOSSARY.md` in full too.

When the set holds a requirement, also read, in full:

- §5.2.6 Characteristics of a set of requirements, p. 13, in `docs/books/iso-29148-md/05-concepts.md`. If `docs/books/iso-29148-md/README.md` is missing, run `python3 scripts/setup-books.py`; if it is still missing, stop and point to `docs/books/README.md`.
- The **Clause-to-type table**, **Reclassification** and **Identification** in `docs/agents/issue-tracker.md`.
- The divergence register, `docs/references/29148-divergences.md`. A divergence it lists is known: name its entry, never report it as new.

Cite a page from the `<!-- p. N -->` marker above the passage, not from the file name.

## 2. Read the set

**The set** is every open issue with a `type:goal`, `type:req-stakeholder`, `type:req-system`, `type:req-quality` or `type:scenario` label, except those labelled `status:rejected`. A rejected or closed artefact no longer states anything, so it contradicts nothing.

When `quality-check` passes a snapshot of the issues, read the set from it, so every check sees the same state. Otherwise read it yourself. Note the time you read it, in UTC (`2026-12-04 12:19 UTC`); the report starts with it.

**Whole set:**

```sh
gh issue list --state open --limit 500 --json number,title,body,labels \
  --jq '[.[] | select(any(.labels[]; .name | test("^type:(goal|req-|scenario)")) and all(.labels[]; .name != "status:rejected"))]'
```

**One issue:** read issue N, then its **linked issues**:

- its parent and its sub-issues:

  ```sh
  gh issue view <N> --json number,title,body,labels,state
  gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
  gh api repos/{owner}/{repo}/issues/<N>/sub_issues --paginate --jq '.[] | [.number,.title,.state] | @tsv'
  ```

- every issue its body names by number (`#31`) or by ID (`REQ-STK-003`), in any field but Changelog: "Derives from", "Refined by", "Source", "Goal satisfied", "References", "Dependencies / Related Links". Changelog rows are history; an issue named only there is not linked. Find an ID's issue with `gh issue list --state all --search "<ID> in:title" --json number,title` and keep the one whose title starts with `<ID>:`.

`sub_issues` returns direct children only; deeper issues count only when the body names them. Keep only linked issues that are in the set. An ID that matches no issue is a stale reference, `check-traceability`'s: leave it out. If issue N itself is not in the set (a task, a baseline, a rejected artefact, no `type:` label), say no check of this skill applies, and stop.

## 3. Apply every rule

Compare the artefacts in pairs, and in chains for Rule 2, over what their fields state: a goal's Goal Statement, Refinement and Success Criteria / KPIs; a scenario's Goal satisfaction, Narrative, Steps, Pre-Conditions / Triggers and Post-Conditions; a requirement's Statement, Rationale and Acceptance Criteria. Rule 3 also reads titles. Changelogs are history: skip them. In whole-set mode, compare across areas as well as within one: two areas can describe the same object. In one-issue mode, every pair includes issue N: N against each linked issue, and chains through N for Rule 2. A pair of linked issues without N is left to whole-set mode.

For each requirement, also take its 29148 clause as `check-artefact`'s [`requirement-rules-29148.md`](../check-artefact/requirement-rules-29148.md) (**Read first**, item 3) finds it: the clause the Rationale quotes, else the one the board's Spec Section maps to through the table.

Report what the texts show. Two artefacts that could clash under some reading are not a finding; quote the words that clash. A clash that needs a reading the words don't force goes under **Not judged** as a lead.

### Consistency rule 1: inconsistent properties (§17.3, p. 316)

Two or more artefacts give a real-world object properties that contradict each other: who may do something, a limit, a value, a state, a channel. Pohl's example: one requirement allows entering the destination only by touch screen, another only by voice. On this project, look first at who may take part (enrolment, roles), what a help request holds, when the other side is told, and what is shown to whom.

### Consistency rule 2: inconsistent specification of actions (§17.3, p. 316)

A logical or temporal conflict between actions specified in two or more artefacts: an order that can't all hold (X before Y, Y before B, B before X), an action one artefact requires after an event that another says ends the flow, a scenario step that a REQ-SYS forbids, or a negative forbidden scenario (the platform must prevent it, `GLOSSARY.md`) whose every step the requirements allow, or require. Name every artefact in the chain.

### Consistency rule 3: inconsistent description, and glossary terms (§17.3, p. 316; §17.5.1, pp. 323–324)

The same real-world object or role is named with different terms in different artefacts (synonyms; Pohl's example: "enter the city you like to travel to" and "enter your destination"), or one term names different objects (homonyms). Check each term across the set against `GLOSSARY.md`:

- two artefacts use different words for one thing that `GLOSSARY.md` names with one term ("helper", "student providing help");
- an artefact uses a `GLOSSARY.md` term in a different sense from its definition ("cancellation" for a withdrawal before any offer was accepted; "availability" for service availability);
- one term, used for different things across artefacts, that `GLOSSARY.md` doesn't define.

Report the term once, listing every artefact that shows it, not once per artefact; in one-issue mode, list the linked issues and add "and others in the set" when you saw it beyond them. Give two fixes when a term is in wide use: reword the artefacts to the `GLOSSARY.md` term, or add the word to that term's entry as a synonym (Hint 17-3, p. 324), which `GLOSSARY.md` edits through `mattpocock-skills:domain-modeling` with Alef's OK. A word `GLOSSARY.md` lists under _Avoid_ in a single artefact is `check-artefact`'s; report it here only when it is used for the same object as another term elsewhere.

### Consistency rule 4: goal conflict and obstruction (§7.4.3–§7.4.4, Definitions 7-3 and 7-4, p. 110)

Check pairs of goals, and each goal against the REQ-STK that derive from it or that it names (a REQ-STK is a usage-level goal in Pohl's frame, `GLOSSARY.md`; its Statement and Acceptance Criteria both state it). Two REQ-STK alone are requirements: compare them under Consistency rule 6, unless Alef asked for a Pohl check.

- **Conflict** (Def. 7-4): satisfying either one excludes satisfying the other, both ways.
- **Obstruction** (Def. 7-3): satisfying one hinders satisfying the other.

Give the direction for an obstruction and the sentence of each statement that shows it. An obstruction or conflict between sibling sub-issues of one AND-decomposition (sub-goals or REQ-STK of a parent whose Refinement says `AND`), or between such a sub-issue and that parent, can't exist (p. 110): there, it means the decomposition is wrong, and the fix is to rework it through `decompose-goal`. Elsewhere, a conflict is resolved by negotiation; the fix names the stakeholders who must decide and the options. The goal template has no field for a dependency: that is template suggestion #149, already raised, so name it rather than asking for a field.

Requires, supports and equivalent dependencies (Definitions 7-1, 7-2, 7-5) are not defects. Report equivalent goals under Rule 5 only.

### Consistency rule 5: redundancy (Hint 17-2, p. 317; Def. 7-5, p. 111)

Two artefacts that state the same thing: duplicate requirements, or goals equivalent in Def. 7-5's sense whose statements say the same. Hint 17-2: redundant aspects "may easily be overlooked when integrating the change". Suggested fix: merge them, or, where both must stay, make each name the other. Equivalent goals worded differently, with different scope, are not redundant (p. 111): not a finding. A parent goal whose statement restates its AND sub-issues word for word is redundant with them: one copy drifts when a sub-issue changes. Suggested fix: state the parent at its own goal level and let "Refined by" carry the parts.

### Consistency rule 6: the set characteristics [@iso29148, sec. 5.2.6, p. 13]

Compare the requirements (REQ-STK, REQ-SYS, REQ-QLT) of the set, or issue N and the requirements it links to, against §5.2.6. "Each set of requirements for a system, software or service shall possess" these characteristics, so a break is a finding, not a recommendation. Rules 1 to 3 and 5 say what to look for; between requirements, cite this rule instead of Pohl's pages:

- **Consistent:** each requirement is unique, and none conflicts or overlaps with another. A conflict of properties or actions is what Rules 1 and 2 describe; a duplicate is Rule 5's. The units and measurement systems are homogeneous: one availability stated as a percentage and another as hours of downtime per month is a finding. The same term means the same thing across the set (Rule 3).
- **Clauses across the set:** two requirements that state the same thing under different clauses overlap; name the clause whose text fits each. A Type, label or Spec Section that disagrees with an issue's own clause is `check-artefact`'s rule 3: leave it there. A name tag whose prefix differs from the type is met, not a finding (`docs/agents/issue-tracker.md`, **Identification**).
- **Complete:** the set holds no TBD, TBS or TBR item, such as a limit "still to be set". Report each one with the open question that settles it. Whether the set covers every need is not judged here.
- **Feasible, Comprehensible, Able to be validated:** report only what the texts show, such as two requirements that together demand what no one requirement does and that a constraint in a third rules out. Otherwise they go under **Not judged**.

Each row names every requirement involved and its clause. A conflict that only stakeholders can settle names who must decide.

## 4. Report

Print, in chat:

0. **Set.** The mode, issue N for one-issue mode, the issues read (`#N ID` each in one-issue mode; a count in whole-set mode), and when the set was read.
1. **Findings.** A table, one row per inconsistency, with columns Artefacts (field), Rule, Problem, Suggested fix; an inconsistency that breaks several rules is one row citing them all. Each row: the artefacts involved (`#N ID` each, every one of them), the field of each, the rule with its page (`Consistency rule 1, p. 316`; `Consistency rule 4, Def. 7-4, p. 110`; `Consistency rule 6, Consistent [@iso29148, sec. 5.2.6, p. 13]`), the problem with the clashing words quoted from each artefact, and a suggested fix: which artefact changes and to what wording, or, for a conflict only stakeholders can settle, who must decide and the options. Most severe first: a contradiction outright (Rules 1, 2, a conflict) before an obstruction, a term mismatch or a redundancy.
2. **Met.** One line naming the rules that hold over the issues read, and, for a rule with findings, the part of it that holds.
3. **Divergences** (when the set held a requirement). Each place where a requirement, a template field or one of our rules differs from 29148: our term and what 29148 calls it, or that 29148 never mentions it, with the clause, page and consequence. Name a listed one by its register entry heading; mark one the register lacks **new**. Adding it to the register is a separate change. Omit when none.
4. **Template suggestion candidates.** Goal dependencies have no field: #149. Name it when a Rule 4 finding is reported, and list any other the run turns up. Omit when none.
5. **Not judged.** *Correct* and *agreed*: only stakeholders can confirm them (p. 300; _Correct_ [@iso29148, sec. 5.2.5, p. 13] for requirements), and a goal conflict is settled by negotiation, not by this check. Leads that need a reading the words don't force, one line each. In one-issue mode, add that issues linking to N without N linking back were not read.
6. **Map gaps.** Each passage cited that `docs/references/pohl-2010/map.md` doesn't list: its section, page and spread. Omit when none.

Fixes go through the writing skills with Alef's OK: `write-goal`, `write-scenario`, `decompose-goal`, `write-requirement` for requirements (REQ-STK, REQ-SYS and REQ-QLT), and `mattpocock-skills:domain-modeling` for `GLOSSARY.md`. This skill changes nothing.
