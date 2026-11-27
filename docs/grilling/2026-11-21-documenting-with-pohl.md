# Grilling record: documenting goals, scenarios and requirements with Pohl

2026-11-21/25.

> **Partly superseded** by [the 2026-11-26 grilling on Pohl requirements skills](2026-11-26-pohl-requirements-skills.md), which replaces decision 23's `document-requirements` skill with skills for writing and quality checks, and [ADR-0006](../adr/0006-pohl-skills-work-on-the-issues.md) retires the file track that decisions 7–10 and 21–22 set up. [ADR-0003](../adr/0003-follow-pohl-where-the-course-is-silent.md) is amended. The rest is kept as history.

**Problem:** the group is documenting goals, scenarios and requirements, and wants a process that follows Klaus Pohl, *Requirements Engineering* (2010), as closely as possible, carried out with AI tools. The starting material was a hand-made excerpts file (`docs/12-documentation/README.md`) and four screenshots of Tab. 8-1, Tab. 8-2 and Tab. 11-2. The excerpts have no page numbers and contain OCR errors, and the book PDF is a photographed scan with no text layer.

**Question:** how to organise the work, the reference material, the agent instructions and the skills.

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Decisions

### Ground rules

1. **Course or Pohl.** Where the course sets an explicit rule, the course wins; Pohl governs everything else ([ADR-0003](../adr/0003-follow-pohl-where-the-course-is-silent.md)). The file track departs from the course on purpose in three places: storage ([ADR-0004](../adr/0004-requirements-files-are-a-parallel-track.md)), the stakeholder/system/quality split ([ADR-0005](../adr/0005-no-stakeholder-requirements-in-the-file-track.md)), and the ID format (decision 14).
2. **Divergences from Pohl** are logged in `docs/12-documentation/divergences-from-pohl.md`, with columns for what Pohl says (with its page), what we do, why, and where it was decided. Departures from the course are covered by the ADRs instead. Starting rows:

   | Pohl | We do |
   |---|---|
   | Tab. 18-1 (p. 341): an ID has a category, the section where the artefact is defined | No category, because our only candidate, the area, is a tag |
   | Tab. 8-1: a Version attribute | No Version; the Changelog records versions |
   | Ch. 18.3: documentation, content-status and validation attributes | Left out: the template settles format, Pohl's two-pass hint and the Changelog cover content status, and validation is deferred |
   | Requirements models; validation | Deferred |

3. **Scope:**
   - Context: ch. 5–6.
   - Goals: ch. 7–8.
   - Scenarios: ch. 9–12.
   - Natural-language solution-oriented requirements: ch. 13.
   - Writing them down: 14.4, 16.3–16.4, 17.5, 18.3–18.4.
   - Requirements models and validation are deferred.

### The book

4. **OCR.** The whole scan is OCR'd locally, one text file per spread named by its book pages, into `docs/books/pohl-2010-ocr/`. `docs/books/` and the root `The_Requirements_Engineering_Framework.pdf` are gitignored. OCR is noisy near the spine, so every quote is checked by eye against the page image. `cite.py` isn't used, because it needs a PDF with a text layer.
5. **Reference files.** `docs/references/pohl-2010/{context,goals,scenarios,requirements,documentation}.md` hold short verbatim quotes, each with chapter, section and page. Agents and skills work from these files. The excerpts file and the four screenshots are deleted once their content has been transcribed. Their choice of passages serves as the starting list.
6. **Glossary.** Pohl's terms go into `GLOSSARY.md` inline, as they are settled.

### Where the work lives

7. **Parallel track** ([ADR-0004](../adr/0004-requirements-files-are-a-parallel-track.md)). The work lives on branch `docs/requirements-documentation`. Nothing on `main` or in the issues changes, and the issue templates and existing issues are left untouched.
8. **Draft PR.** It asks the group for opinions. It has no approval checkboxes and isn't merged until the group decides. It notes that the file track undoes PR #41's split.
9. **Issue mirror.**
   - `scripts/sync-issues.py` copies the goal, scenario and requirement issues, closed ones included, through `gh` into `docs/12-documentation/issues/<number>.md`.
   - Each copy holds the issue body unchanged, under a table with the number, title, state, labels, parent issue, sub-issues and last update.
   - After syncing, it lists the artefacts that cite an issue that changed.
   - It never writes to the issues or to the artefacts.
   - It runs by hand or from the skill, not from a GitHub Action, because Actions triggered by issue events only run from `main`.
10. **Layout.** `docs/12-documentation/` is for the group's documentation work, not notes on the book. It holds:
    - `README.md`;
    - `01-system-context.md`;
    - `goals/`, `scenarios/` and `requirements/`, one file per artefact named by ID and slug;
    - `templates/`;
    - `issues/` (the mirror);
    - `divergences-from-pohl.md`;
    - the sphinx-needs `conf.py`.

### Process

11. **Order**, following Pohl:
    1. System context.
    2. All goals, with basic attributes only.
    3. Decomposition into the goal tree.
    4. At least one scenario per goal.
    5. Requirements derived from the scenarios.
    6. The remaining attributes.

    It covers the whole system, every area included. The content is rewritten from the elicitation docs and from the issues (through the mirror), citing them as sources.
12. **First deliverable:** `01-system-context.md`, with the system vision, the system boundary, the context sorted by the four facets, the grey zone and the irrelevant environment.
13. **Basic attributes** come first: identifier, name, source, responsible stakeholder and description, plus, for scenarios, their goal satisfaction and variant. Every other attribute shows "—" until a later pass.

### Artefacts

14. **IDs:** `G-<n>`, `S-<n>` and `R-<n>`, with no category. IDs are never reused. Issues are cited only by number (`#42`) under Related issues, never by the team's IDs such as G-300, so the two schemes can't be confused.
15. **Areas** are tags in an optional Areas attribute, and an artefact can have several. The areas so far are trust and safety, ratings, availability, channel (how students reach helpers, F-I12-05), needs, and payment (W-05, W-06).
16. **Goals:**
    - Tab. 8-1's sections, without Version.
    - Goal level: product, system or usage.
    - AND- or OR-decomposition.
    - Dependencies: requires, supports, obstructs, conflicts with, is equivalent to.
    - Pohl's seven goal rules apply.
17. **Scenarios:**
    - Tab. 11-2's sections.
    - Two dimensions are required: goal satisfaction (positive / allowed negative / forbidden negative / misuse) and variant (main / alternative / exception).
    - Pohl's other dimensions are optional: instance/type, system-internal/interaction/context, current/desired state, and descriptive/exploratory/explanatory.
    - The eleven scenario rules (11.4) also apply to the Narrative, except the rule to number each step.
18. **Requirements:**
    - Type: functional, quality (with its quality property, such as availability) or constraint.
    - Identification: Identifier, Name, Authors.
    - Context: Source, Context facet, Reason, Responsible stakeholder, Using stakeholders.
    - Content: Short description (the statement), Acceptance criteria (16.4), Additional information.
    - Links: Cross references (the scenario or goal it was elicited from, and its dependencies), Related issues, Areas.
    - Management: Priority and Criticality, which stay "—" until a prioritisation technique is chosen.
19. **No stakeholder requirements** ([ADR-0005](../adr/0005-no-stakeholder-requirements-in-the-file-track.md)). A concrete need is a usage-level goal.
20. **Every artefact also has:**
    - a Changelog table (Version | Date | Change | Author);
    - a Responsible stakeholder, the team member who owns it;
    - Using stakeholders, the glossary's roles plus a facet;
    - a Negotiation status with Pohl's four values. It starts as *in agreement*, becomes *agreed* when a teammate other than the author accepts it in review, and *conflicting* when someone objects. Nothing enforces this beyond checking that the value is one of the four.

### Tooling

21. **sphinx-needs.** The Pohl schema is declared in `conf.py`, and `sphinx-build -W` checks it locally and in CI on the branch:
    - references resolve;
    - basic attributes are present;
    - values and the ID format are allowed;
    - each link points to an allowed kind of artefact, with the allowed number of links: a scenario satisfies at least one goal, a requirement traces to a scenario or goal, and a sub-goal has one super-goal;
    - a warning filter checks that every goal with sub-goals has AND or OR.

    `needflow` draws the goal tree and the trace graph, which replaces the hand-kept tree in the README.
22. **Gaps.** "Every goal has a scenario" (Hint 11-3) is listed on a Gaps page and outlined in red in the graph, but doesn't fail the build, because the order in decision 11 breaks it until step 4. Every other rule fails the build.
23. **Skill `document-requirements`** (superseded by decision 11 of [the 2026-11-26 grilling](2026-11-26-pohl-requirements-skills.md)):
    - It writes or reviews one artefact.
    - Reviews use the quality criteria of 16.3.
    - It runs the sync before writing and builds afterwards.
    - It adds a row to the divergence log whenever a departure from Pohl is decided.

    An `AGENTS.md` section points to the skill.
24. **ADRs** 0003–0005 are accepted. They are numbered after ADR-0001 and ADR-0002 on branch `t3/requirements-graph-view`, so the numbers won't clash if both branches reach `main`.
25. **Tickets** come from `/to-tickets`, as sub-issues of one parent issue assigned to Alef, so the team's tracker gets a single top-level entry.

## Rejected or superseded

- **The excerpts file as the reference:** it has no page numbers, OCR errors and gaps (decision 5).
- **Clean chapter PDFs from SpringerLink:** Alef chose OCR (decision 4).
- **Changing the issue templates** to Pohl's sections (two scenario dropdowns, a constraint type, REQ-STK written as goals): superseded by the parallel track (decision 7).
- **IDs `G-<level>-<n>` and `G-<area>-<n>`:** Pohl's category is the section where an artefact is defined, not its level, and areas are tags (decision 14).
- **A proposal issue, then per-teammate approval checkboxes:** replaced by a draft PR that asks for opinions (decision 8).
- **Generating the Pohl files from the issues:** each sync would overwrite the edits, and the two structures don't map one to one (decision 9).
- **Plain Markdown with our own check script, and StrictDoc:** see [ADR-0004](../adr/0004-requirements-files-are-a-parallel-track.md).
- **Failing the build on Hint 11-3:** decision 22.
- **A viewer of our own:** the sphinx-needs HTML covers it for now.

## Open

- Whether a sphinx-needs warning filter can express "a goal with sub-goals has AND or OR". The tool experiment didn't try it.
- Whether `gh issue view --json` returns parent and sub-issue links, or the sync needs the GraphQL API for them.
- The page numbers of the OCR quotes collected so far still have to be checked against the page images.
