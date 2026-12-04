---
name: write-system-context
description: Create or refine docs/pohl/system-context.md using Pohl ch. 4–6 (system vision, system and context boundaries, grey zones, irrelevant environment, four context facets × three aspect categories), align stakeholder roles with GLOSSARY.md, self-check with check-artefact, and write files only on Alef's OK. Use when asked to create, write, draft, refine, update, or resolve grey-zone items in the system context.
---

# Write or refine the system context

One artefact per run: `docs/pohl/system-context.md`, the repository's source of truth for the system vision and system context published to the GitHub Wiki ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md); decisions 3–8 and 11 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Terms follow `GLOSSARY.md`. The rules live in the `check-artefact` skill, its `context-rules.md`; this skill drafts to them and runs that skill as its self-check.

Every file write (`docs/pohl/system-context.md`, `GLOSSARY.md`) waits for Alef's OK on the exact draft. Reading is free. Never push to git or `.wiki.git` without explicit approval.

## 1. Read the rules

Read `.claude/skills/check-artefact/SKILL.md`, `.claude/skills/check-artefact/context-rules.md`, and `GLOSSARY.md`. Then read the Pohl spreads `check-artefact/SKILL.md` step 3 lists for System context and §16.3 through `docs/references/pohl-2010/map.md`:

- `pp-42-43` (§4.1 System vision)
- `pp-64-65` to `pp-72-73` (§5.1–§5.4 System context, boundaries, grey zones, irrelevant environment, documenting context aspects)
- `pp-76-77` to `pp-82-83` (§6.1–§6.2 Four context facets, three aspect types, requirement sources, context objects, properties and relationships)
- `pp-300-301` (§16.3 Quality criteria)
- `pp-322-323`, `pp-324-325` (§17.5.1 Glossaries)

If `docs/books/pohl-2010-md/` lacks any of these spreads, stop and point to `docs/books/README.md`. Never draft or refine without the book.

## 2. Read the context

**Create** (`docs/pohl/system-context.md` does not exist yet):

- Read the elicitation sources in `docs/11-requirements-elicitation/`: `00-ids.md`, `01-context.md`, `02-stakeholders.md`, `05-synthesis.md`, `06-workshop/01-scope.md`, `06-workshop/02-stakeholders.md`, `06-workshop/05-elicitation-record.md`, `06-workshop/06-findings.md`, and interview summaries/debriefs/transcripts under `04-interviews/` as needed to ground every item in primary evidence.
- Read existing GitHub issues so the context reflects goals, scenarios, and requirements already documented:

```sh
gh issue list --state all --limit 100 --json number,title,state,labels
```

  Inspect open `type:goal`, `type:scenario`, `type:req-stakeholder`, `type:req-system`, and `type:req-quality` issues (`gh issue view <N>`) as needed.
- Read relevant ADRs in `docs/adr/` and grilling records in `docs/grilling/`.

**Refine** (`docs/pohl/system-context.md` already exists):

- Read `docs/pohl/system-context.md` in full.
- Read the new inputs driving the refinement: new elicitation findings or workshop/interview records, stakeholder decisions resolving a grey-zone item, new or changed GitHub issues, or `check-artefact` findings.
- Check whether any boundary or grey-zone adjustment affects existing goals, scenarios, or requirements (Hint 5-1, p. 68; Hint 5-2, p. 70) and list them for step 5.

## 3. Draft and align roles

Draft (or revise) `docs/pohl/system-context.md` following the full Pohl ch. 4–6 structure in `check-artefact/context-rules.md`:

1. **System vision** (§4.1, p. 42; Context rule 1): brief, precise statement of what should change in current reality, not how it is implemented, verifiable once the platform exists.
2. **System boundary** (§5.1–§5.2, Def. 5-3, Hint 5-1, pp. 65–68; Context rule 2): explicitly separate:
   - **Inside the system** (changeable during development), and
   - **Outside the system — in the system context** (unchangeable, treated as given),
   noting key sources, sinks, and system interfaces (p. 66). Never intermingle changeable system requirements with unchangeable context aspects (§5.4, pp. 71–72).
3. **System/context grey zone** (§5.2, Fig. 5-3, Example 5-2, Hint 5-1, pp. 67–68; Context rule 3): explicitly list aspects whose placement inside or outside the system boundary is not yet decided (such as informal peer coordination or undecided platform responsibilities), together with what stakeholder decision settles each item. Never silently guess or place a contested item on one side without agreement.
4. **Context boundary** (§5.1, §5.3, Def. 5-4, Hint 5-2, pp. 65, 68–70; Context rule 4): state the line separating relevant system context from the irrelevant environment.
5. **Context/irrelevant-environment grey zone** (§5.3, Fig. 5-4, Hint 5-2, pp. 69–70; Context rule 4): list identified aspects whose impact on system requirements is not yet clear.
6. **Irrelevant environment (illustrative)** (§5.3, Example 5-3, Hint 5-2, pp. 69–70; Context rule 5): document illustrative aspects judged irrelevant so their relevance can be re-checked if new functionality is added, explicitly stating that the list is illustrative and non-exhaustive (the rest of the universe cannot be fully defined, p. 70).
7. **Four context facets** (§5.1 Def. 5-1, §6.1–§6.2, pp. 64, 76–82; Context rules 6–7): cover all four facets — **Subject facet**, **Usage facet**, **IT system facet**, and **Development facet**. Organize each facet under the project's three categories:
   - **People / stakeholder roles** (§6.2.1 Def. 6-1, p. 79)
   - **Systems / processes** (§6.2.1 Existing systems, pp. 80–81; §6.2.2 Context objects, p. 81)
   - **Documents / artefacts** (§6.2.1 Existing documentation, Hint 6-1, pp. 79–80)

   When a category genuinely has no relevant items in a facet, write `None identified` explicitly instead of silently omitting it. Within each facet, capture not only *requirement sources* (§6.2.1) but also relevant *context objects* (§6.2.2, p. 81) and their *properties and relationships* (§6.2.3, pp. 81–82) that constrain requirements.

Apply these cross-cutting rules to every item:

- **Source citations** (Context rule 8): cite where every boundary entry, grey-zone entry, irrelevant-environment entry, and context aspect comes from — an elicitation ID (`B<n>`, `F-I<n>-<kk>`, `R<n>`, `Obs ...` per `docs/11-requirements-elicitation/00-ids.md`), a GitHub issue (`#N`), a course or repository document, or an explicit note that it is a team assumption/open question.
- **Epistemic markers** (Context rule 9): mark every item with exactly one of `evidence`, `assumption`, or `open decision`. Never mark an item `evidence` without a supporting source.
- **`GLOSSARY.md` role alignment** (Context rule 10; Decision 11): check every stakeholder role named in the draft against `GLOSSARY.md` (`## Stakeholders` and `## Requirements`), and verify that no `GLOSSARY.md` _Avoid_ term is used (`Requester`, `client`, `Worker`, `Environment`, `domain`, `Scope`, etc.). When a role is missing from `GLOSSARY.md` or named inconsistently, either use the canonical `GLOSSARY.md` term or prepare a proposed `GLOSSARY.md` addition/fix to show Alef in step 5.

On a refinement, change only what the request, new evidence, or `check-artefact` finding calls for, keeping the rest of the existing wording intact.

## 4. Self-check

Run `check-artefact` (`context-rules.md` + §16.3 criteria) on the draft text. Fix every finding the draft can fix before showing it to Alef. A finding the draft cannot fix without Alef's input (such as a proposed new stakeholder role not yet added to `GLOSSARY.md`, or an open stakeholder question) stays, with what settles it.

## 5. Show the draft

Show Alef, in chat, in this order:

1. The whole draft of `docs/pohl/system-context.md` (on a refinement, include a summary or diff against the current file).
2. Proposed `GLOSSARY.md` role additions or fixes (if any), with exact wording.
3. The `check-artefact` self-check report: any findings left (with why each stays), the `Met` rules line, and `Not judged`.
4. Impacted artefacts (on a refinement that moves a boundary or grey-zone item): any existing goals, scenarios, or requirements that should be re-checked (Hint 5-1, p. 68; Hint 5-2, p. 70).

Wait for Alef's OK. Any change he asks for means a new draft and a new self-check.

## 6. Write, on Alef's OK

1. Write `docs/pohl/system-context.md` (creating `docs/pohl/` if needed).
2. Apply any approved `GLOSSARY.md` role additions or fixes.
3. Re-read `docs/pohl/system-context.md` (and `GLOSSARY.md` if edited) to confirm they match what Alef approved, and re-run `check-artefact` to confirm zero fixable findings remain.
4. Remind Alef that publishing `docs/wiki/` to the GitHub Wiki is a separate manual step via `scripts/sync-wiki.sh`, which previews the diff and asks for explicit confirmation before pushing.
