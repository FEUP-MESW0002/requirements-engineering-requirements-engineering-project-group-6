# Grilling record: skills for writing and checking requirements with Pohl

2026-11-25/26. Question: how to use Klaus Pohl, *Requirements Engineering* (2010), to build Claude skills that help add goals, scenarios and requirements of good quality to the group's project, and that run quality checks on them. Terms follow [GLOSSARY.md](../../GLOSSARY.md).

This session supersedes decision 23 of [the 2026-11-21 grilling](2026-11-21-documenting-with-pohl.md), which planned one `document-requirements` skill for the file track, and brings checking, deferred there, back into scope as the **quality check**. Tickets #78–#86 of that session are done; their output is reused where noted below.

## Decisions

### The book

1. **Transcription.** The tesseract OCR from #78 reads too badly (margin navigation mixed into body text). The scan is transcribed again by a vision model, one agent per spread, into Markdown in `docs/books/pohl-2010-md/`, one file per spread named by its book pages (`pp-104-105.md`). Each page starts with a `<!-- p. 104 -->` marker; tables become Markdown tables; figures become a one-line `[Fig. 7-2: caption]`; margin keywords and chapter-opening navigation boxes are dropped. Markdown, not HTML: agents grep and quote it, and tags cost tokens.
2. **Model.** A bake-off on three hard spreads (Tab. 18-1 on pp. 340–341, a two-column page with margin notes, the chapter 7 opener) between Claude Haiku 5.5, in a saved workflow, and Gemini 3.8 Flash, through Antigravity. The winner transcribes the whole book. A stronger model then compares about 10 random spreads with their images before the output replaces the tesseract files. The transcription stays gitignored with the book.
3. **Map, not quote files.** The skills read the transcription through a committed topic-to-pages map, `docs/references/pohl-2010/map.md`. The quote files from #79–#81 (`docs/references/pohl-2010/*.md`) stay on the old branch; their headings and pages seed the first map. We chose the map over keeping the quote files as the skills' source, because the quote files duplicate the book once it is transcribed. Alef may later commit the transcribed pages.
4. **Checking the transcription.** Every page the map points to is checked against its page image and corrected. This replaces re-checking every quote.
5. **Missing transcription.** A skill that can't find `docs/books/pohl-2010-md/` stops and points to `docs/books/README.md`, the one committed file in that folder, which says how to get it. It never writes or checks without the rules.

### Tracks and rules

6. **The skills work on the issues** ([ADR-0006](../adr/0006-pohl-skills-work-on-the-issues.md)). The file track is retired; ADR-0004 and ADR-0005 are superseded.
7. **The templates are the course's rules.** There is no written course guide, so no `docs/references/course.md`; one is created if the teacher sets a written rule. ADR-0003 is amended: the template decides an artefact's format, Pohl decides its quality.
8. **Template wins in the issue.** A skill fills the template's fields as they are and applies Pohl's rules to their content (the seven goal rules on a REQ-STK statement, for example). It never adds sections to an issue body.
9. **Template suggestions.** When Pohl needs information that has no field, or defines a field differently, the skill raises a template suggestion: one `type:change` issue with the Pohl passage and page, what our template lacks, and the proposed field. Nobody edits `.github/ISSUE_TEMPLATE/` because of a suggestion alone. The divergence log, as plain Markdown, tracks each suggestion and its outcome. First candidate: the scenario template's "Kind" folds Pohl's two dimensions, goal satisfaction (positive, negative, misuse; §10.2–10.3, pp. 150–152) and variant (main, alternative, exception; §10.7, pp. 161–163), into one dropdown, and defines an exception as "a special event makes the goal fail", where Pohl's exception scenario is how the system reacts so that it doesn't fail.
10. **Links follow `main`'s templates**: a sub-issue link plus the body field ("Derives from", "Refined by"). [ADR-0001](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/t3/requirements-graph-view/docs/adr/0001-issues-are-the-requirements-store.md) on branch `t3/requirements-graph-view` stores links as body sections instead; the skills follow it only if it reaches `main`.

### Writing skills

11. **Six skills, split by activity:**
    - `add-requirements`, the umbrella: takes a need (an elicitation finding, for example), places it in the goal tree, then runs the skills below in Pohl's order: goal, scenarios, requirements.
    - `write-goal`: one goal or REQ-STK issue, Tab. 8-1 and the seven rules.
    - `decompose-goal`: AND/OR decomposition, goal levels and dependencies, across several issues.
    - `write-scenario`: one scenario, the eleven rules, classified on Pohl's dimensions.
    - `elaborate-scenarios`: from a main scenario, finds its missing alternative, exception, negative and misuse scenarios.
    - `write-requirement`: one REQ-SYS or REQ-QLT, derived from a scenario or goal, with acceptance criteria.

    No skill per scenario type: Pohl's types "are not mutually exclusive" (ch. 10, p. 148), so one scenario has a value on several of them at once.
12. **Creating and editing issues.** A skill drafts the whole issue and shows it to Alef. Only on his OK does it run `gh`: on create, the template's labels, `status:proposed`, its `area:` labels and `--assignee @me`; the sub-issue link; the parent's "Refined by" and Changelog; the next free ID in its series. It may revise any goal, scenario or requirement issue, teammates' included, adding a Changelog row in Alef's name each time. It changes no label but `status:` and never reassigns.
13. **Self-check.** Each writing skill runs `check-artefact` on its draft before showing it, so each rule lives in one place.

### Checking skills

14. **Four skills, split by what the checker reads:**
    - `quality-check`, the umbrella.
    - `check-artefact`: one artefact against its type's rules plus the 16.3 criteria judged from one artefact (unambiguous, comprehensible, verifiable, atomic, complete, rated).
    - `check-traceability`: across the set: the goal tree, every goal has a scenario (Hint 11-3), every requirement has a source, broken or stale links, and sub-issue links that disagree with the body field.
    - `check-consistency`: across the set: contradicting requirements, goal conflicts, glossary terms used inconsistently.
15. **Full check.** `quality-check` runs as a saved workflow, opted into by invoking it:
    1. Read every goal, scenario and requirement issue, with sub-issue links, into one snapshot, so every check sees the same state.
    2. Run `check-artefact` with one agent per `area:` label, plus one for issues with no area.
    3. Run one agent each for `check-traceability` and `check-consistency`.
    4. Merge the results into a committed report, `docs/quality-checks/<date>.md`. Each finding names the issue, the rule with its page, and a suggested fix. The report records the snapshot time and ends with the criteria it couldn't check (correct, agreed).

    It never comments on issues. Findings are fixed through the writing skills, with Alef's OK.
16. **Checking one issue.** `quality-check #N` runs inline, without a workflow. It reads the issue's type from its `type:` label and applies every check that fits: `check-artefact` on the issue, `check-traceability` on its links both ways, `check-consistency` against the issues it links to. It prints the findings in chat. When no check applies (a task, a baseline, a missing label, or a label that disagrees with the template), it says so and stops.

### Work

17. **Branch.** `t3/pohl-requirements-skills`, as a PR to `main`. It brings over from `docs/requirements-documentation`: the Pohl glossary terms; ADR-0003, amended (decision 7); ADR-0004 and ADR-0005, marked superseded; the divergence log as plain Markdown; the 2026-11-21 grilling record; and the `docs/books/` gitignore rule, with an exception for its README.
18. **Done means one real run.** Each skill ticket is accepted after one run on the team's issues, with Alef's OK at each write: `write-goal` revises G-003 (#42), including its stale references to `REQ-STK-301` and the like; the first full `quality-check` writes the first report; and so on. No fixture issues or test repository.
19. **Survey, last.** Once the transcription and its check are done, a final ticket surveys the whole book for further skills. Candidates so far: system context and vision (ch. 5–6), glossary upkeep (Hints 17-3, 17-4), prioritisation (the "rated" criterion), and Pohl's validation techniques (Part V: inspections, checklists, perspective-based reading), to bring stakeholders into what a quality check can't judge.

## Rejected or superseded

- **One `document-requirements` skill** (2026-11-21, decision 23): too coarse for writing and checking a whole set.
- **The file track**: see [ADR-0006](../adr/0006-pohl-skills-work-on-the-issues.md).
- **Skills writing artefacts only as files, or both tracks alive**: decision 6.
- **One skill per scenario type**: decision 11.
- **One skill per 16.3 criterion**: each would re-read the whole set; the criteria are split by what the checker reads (decision 14).
- **HTML transcription**: decision 1.
- **Quote files as the skills' source**, and re-checking every quote: decisions 3 and 4.
- **A `course.md` of course rules**: there is no written guide (decision 7).
- **Comments on issues from the quality check**: decision 15.
- **"Validation" or "health check" for what the agent does**: it can't judge correctness or agreement, so the term is **quality check**.

## Open

- ~~Which model wins the bake-off.~~ Settled 2026-11-27 (#123): **Gemini 3.8 Flash** (medium), through `scripts/pohl-transcribe-gemini.sh`. It transcribed all three spreads with no content errors. Haiku 5.5 refused two of the three (pp. 104–105, 106–107) as copyrighted text; on pp. 340–341, the one it transcribed, it matched Gemini word for word. A whole-book run with Haiku would leave gaps. The comparison is in the ignored `docs/books/pohl-2010-bakeoff/comparison.md`.
- Whether Alef commits the transcribed pages (decision 3). That is a copyright question for the group: the repo is private, with 7 collaborators.
