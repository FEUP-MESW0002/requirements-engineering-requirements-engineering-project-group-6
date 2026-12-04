# System context rules

Part of the `check-artefact` skill: read [`SKILL.md`](SKILL.md) for the steps and the §16.3 criteria. These rules apply to `docs/pohl/system-context.md` (or a draft from `write-system-context`).

## Sections and Pohl ch. 4–6 structure

How `docs/pohl/system-context.md` lines up with Pohl ch. 4–6 and Decision 6 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md). A required section that is missing, empty, or still holds a placeholder is a §16.3 Complete finding (p. 300). Because `docs/pohl/system-context.md` is a repo Markdown document rather than a GitHub issue template, missing sections are reported directly as findings, not as template suggestion candidates.

| Section | Pohl reference | What it must hold |
|---|---|---|
| System vision | §4.1, p. 42 | Brief, precise, verifiable statement of what should change, not how |
| System boundary | §5.1–§5.2, Def. 5-3, Hint 5-1, pp. 65–68 | What belongs inside the system (changeable) vs outside in the context (unchangeable) |
| System/context grey zone | §5.2, Fig. 5-3, Hint 5-1, pp. 67–68 | Aspects whose placement inside or outside the system boundary is not yet decided |
| Context boundary | §5.1, §5.3, Def. 5-4, Hint 5-2, pp. 65, 68–70 | Line separating relevant system context from the irrelevant environment |
| Context/irrelevant-environment grey zone | §5.3, Fig. 5-4, Hint 5-2, pp. 69–70 | Identified aspects whose relevance to system requirements is not yet decided |
| Irrelevant environment (illustrative) | §5.3, Example 5-3, Hint 5-2, pp. 69–70 | Illustrative aspects judged irrelevant, explicitly framed as non-exhaustive |
| Four context facets (Subject, Usage, IT System, Development) | §5.1 Def. 5-1, §6.1–§6.2, pp. 64, 76–82 | Context aspects under all four facets, organized by the three aspect categories |

Cite rules below as `Context rule N, p. X`.

## System vision (§4.1)

1. **Verifiable system vision — what changes, not how** (§4.1, p. 42; `GLOSSARY.md` **System vision**). The vision briefly and precisely defines what should change in current reality without stating how the change should be implemented. It must be clearly defined and verifiable once the platform exists, not an unachievable illusion or vague slogan. Prescribing technical or UI mechanisms in the vision, or stating a change that cannot be checked once the platform exists, is a finding.

## System boundary and grey zone (§5.1, §5.2, §5.4)

2. **Explicit system boundary (changeable vs unchangeable)** (§5.1, p. 65; §5.2, Def. 5-3, Hint 5-1, pp. 66–68; `GLOSSARY.md` **System boundary** — _Avoid_: Scope). Explicitly determines both which aspects belong inside the system (and can be changed during development) and which aspects lie outside in the system context (unchangeable, treated as given), noting key sources, sinks or system interfaces where relevant (p. 66).
   - Omitting either the inside or outside side of the system boundary is a finding (Hint 5-1, p. 68).
   - Intermingling changeable system requirements with unchangeable context aspects so it is unclear what can be changed during development is a finding (§5.4, pp. 71–72).
3. **Explicit system/context grey zone** (§5.2, Fig. 5-3, Example 5-2, Hint 5-1, pp. 67–68; `GLOSSARY.md` **Grey zone**). Explicitly lists aspects whose placement inside or outside the system boundary has not yet been decided (such as informal coordination or undecided responsibilities), rather than leaving the boundary silent or guessing. Omitting the system/context grey zone, or silently placing a contested/undecided item on one side without stakeholder agreement, is a finding.

## Context boundary, grey zone, and irrelevant environment (§5.1, §5.3)

4. **Explicit context boundary and context/irrelevant-environment grey zone** (§5.1, p. 65; §5.3, Def. 5-4, Fig. 5-4, Hint 5-2, pp. 68–70; `GLOSSARY.md` **Context boundary**, **Grey zone**). Defines what separates relevant context aspects from the irrelevant environment, and explicitly lists the grey zone between the system context and the irrelevant environment — aspects already identified whose impact on system requirements is not yet clear. Omitting either the context boundary or this grey zone is a finding.
5. **Illustrative irrelevant environment** (§5.3, Example 5-3, Hint 5-2, pp. 69–70). Documents aspects judged irrelevant as part of the irrelevant environment so their relevance can be re-checked if new functionality is added (Hint 5-2, p. 70). Because the irrelevant environment is the rest of the universe, it cannot be defined completely (p. 70): omitting illustrative examples is a finding, and claiming the list is complete or exhaustive is also a finding.

## Four context facets and three aspect types (§6.1–§6.2)

6. **All four context facets covered and classified accurately** (§5.1 Def. 5-1, p. 64; §6.1, p. 76; §6.2, pp. 77–78; `GLOSSARY.md` **Context facet**). Every context aspect is placed under one of Pohl's four facets:
   - *Subject facet* (p. 77): objects and events the system must store or process information about, plus constraints on representing that information (such as privacy rules or data accuracy).
   - *Usage facet* (p. 77): people and systems using the platform — user groups and their characteristics, usage goals, workflows, and interaction modes.
   - *IT system facet* (p. 77): operational and technical environment — other existing or parallel systems, hardware/software platforms, networks, devices, existing services, and IT policies.
   - *Development facet* (p. 78): influences and constraints on the development process — process guidelines, tools, quality assurance methods, course or organisational rules.
   Omitting any of the four facets, or placing an aspect under the wrong facet, is a finding.
7. **Three aspect categories per facet** (§5.1 Def. 5-2, p. 65; §6.2, pp. 78–82; Decision 6 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Within each facet, aspects are organized under the project's three categories:
   - **People / stakeholder roles** (§6.2.1 Def. 6-1, p. 79): stakeholders and user/authority roles relevant to the facet.
   - **Systems / processes** (§6.2.1 Existing systems, pp. 80–81; §6.2.2 Context objects, p. 81): existing, legacy, competitor or analogous systems, and relevant non-technical or business processes.
   - **Documents / artefacts** (§6.2.1 Existing documentation, Hint 6-1, pp. 79–80): laws, standards, guidelines, manuals, domain models, or existing project artefacts.
   When a category genuinely has no relevant items in a facet, state that explicitly (e.g. `None identified`) instead of silently omitting it. Also check Pohl's three analytical types of context aspects (§6.2, p. 78): *requirement sources* (§6.2.1, pp. 78–81), *context objects* (§6.2.2, p. 81), and *properties and relationships of context objects* (§6.2.3, pp. 81–82). A facet that only lists sources without capturing the relevant context objects and their key properties or relationships that constrain requirements is a finding (or borderline if flagged as an `open decision`).

## Traceability, epistemic markers, and glossary alignment (§16.3, §17.5.1, Decisions 6 & 11)

8. **Every item cites a source** (§16.3 Traceable, p. 300; Decision 6). Every boundary entry, grey-zone entry, irrelevant-environment entry, and context aspect cites where it comes from — an elicitation finding, belief or record ID (`docs/11-requirements-elicitation/00-ids.md`), a GitHub issue (`#N`), a course or repository document, or an explicit note that it is a team assumption/open question awaiting stakeholder confirmation. Any item without a source citation is a finding.
9. **Every item is marked as `evidence`, `assumption`, or `open decision`** (§16.3 Unambiguous, p. 300; Decision 6). Every item carries exactly one of the three status markers:
   - `evidence`: supported by a cited stakeholder or document source.
   - `assumption`: assumed by the team, not yet confirmed by stakeholders.
   - `open decision`: unsettled boundary placement, relevance, or property awaiting decision.
   A missing marker, an unknown marker, or an item marked `evidence` without a supporting source is a finding.
10. **Stakeholder role names match `GLOSSARY.md`** (§6.2.1 Def. 6-1, p. 79; Hint 6-2, p. 82; §16.3 Comprehensible, pp. 300–301; §17.5.1, pp. 323–324; Decision 11). Every stakeholder role named in `docs/pohl/system-context.md` must match a role defined in `GLOSSARY.md` (see `## Stakeholders` and `## Requirements` in `GLOSSARY.md`), and the document must not use terms `GLOSSARY.md` lists under _Avoid_ (such as `Requester`, `client`, `Worker`, `Environment`, `domain`, or `Scope`). A stakeholder role missing from `GLOSSARY.md` or named inconsistently with it is a finding: flag the role and suggest either using the canonical `GLOSSARY.md` term or proposing a `GLOSSARY.md` addition with Alef's OK.
