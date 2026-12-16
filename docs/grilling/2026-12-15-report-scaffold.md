# Grilling record: report scaffold, PDF build and wiki publishing

2026-12-15.

**Problem:** We need to start the final report, which integrates the specifications into one document, put it on the wiki, and produce a PDF as good as the one built for `feup.devops.places`. The wiki is a separate git repository (`….wiki.git`) holding hand-written pages (Home, Workshop 1 and 2, `_Sidebar`, `_Footer`) and traceability index pages (Goals, Requirements, Scenarios) that list IDs, titles and links only.

**Scope:** This is Alef's part of the report, built as a proposal to show the group how the report can look and be produced. Nothing here replaces existing wiki pages or binds the group; adoption is the group's decision. See [ADR 0001](../adr/0001-report-authored-in-repo-published-to-wiki.md) (status: proposed).

Terms follow [GLOSSARY.md](../../GLOSSARY.md). The specification model follows [2026-12-15-spec-section-and-strs.md](2026-12-15-spec-section-and-strs.md).

## Decisions

### Specification model

1. **StRS and SRS only, no SyRS.** Keeps decision 3 of the [Spec Section record](2026-12-15-spec-section-and-strs.md): the platform is software-only, so a SyRS would repeat the SRS. The report says so in one line, citing ISO/IEC/IEEE 29148:2018 §8.5.1.
2. **Report outline:** Introduction; Process (elicitation, Workshop 1, Workshop 2, how requirements are managed: issues, board, baselines, Definition of Ready and Done); Part I StRS (29148 Figure 6); Part II SRS (29148 Figure 8); Appendices (traceability matrix, interview records). The process content already exists in `docs/11-requirements-elicitation/` and on the wiki.

### Source and content

3. **The source is `report/*.md` in this repo**, one file per section, reviewed in pull requests. The wiki is a published copy.
4. **Items are generated from the issues on every build:** Goals, `REQ-STK`, `SCN`, `REQ-SYS`, `REQ-QLT` and the traceability matrix, each with its statement, acceptance criteria, rationale, source and status. Every item that is not `status:rejected` is included, with no milestone filter. Prose sections are written by hand.
5. **The generator skills set the outline, a script pulls the items.** The `strs-generator` and `srs-generator` templates give the subsection outline of Part I and Part II, and the skills help draft prose. A deterministic script reads the items. Nothing is written to `docs/strs/` or `docs/srs/`, so each item keeps one home (the issue).
6. **`Spec Section` places each item.** An item appears under the Part I or Part II subsection named by its Project 24 `Spec Section` value, in the 19-option order, and by ID within it. The build fails, listing them, if any non-rejected Goal, requirement or scenario has no `Spec Section`.

### Outputs

7. **PDF:** copy the `feup.devops.places` setup: pandoc 3, xelatex, `report/pandoc.yaml` listing the section files in order, citeproc with `report/references.bib` (29148, Pohl, Wiegers, the course material), `report/preamble.tex`, and `report/version.lua` putting `git describe` and the repository link on the title page. Leave out its Moodle zip jobs.
8. **Wiki output:** `pandoc --citeproc -t gfm` turns each section file into one wiki page, so citations read the same on the wiki as in the PDF. Diagrams are SVG files in `report/figures/`, included as images in both outputs; no TikZ, which the wiki can't render.
9. **Separate `Report-` pages.** Every generated page is named `Report-…` (for example `Report-Home`, `Report-3-StRS`), with `Report-Home` as the entry page (renamed `Report-0-Contents` on 2026-12-16, so it sorts first in the wiki's alphabetical Pages list). CI writes and deletes only `Report-*` pages. `Home`, `_Sidebar`, `_Footer`, Goals, Requirements, Scenarios and the Workshop pages stay untouched, and the navigation doesn't link the report until the group agrees.

### CI

10. **Pull requests build, never publish.** Each PR builds the PDF and the GFM pages and uploads them as artifacts, so a broken build shows before merge. No PR previews on the wiki: the report is mostly text, and per-PR pages would clutter the wiki's Pages list.
11. **Publishing to the wiki** runs on a push to `main`, a nightly `schedule` (issue edits trigger no push) and `workflow_dispatch`. Runs share one concurrency group with `cancel-in-progress`, so the newest run, which checks out the latest `main`, wins and an older one can't overwrite it. Each wiki push fetches, rebases and retries, because hand edits to other pages may land at the same time.
12. **Releases:** a pushed `delivery-*` tag attaches the PDF to a release of that tag.

## Glossary

No changes. StRS, SRS and `Spec Section` stay out of `GLOSSARY.md`, as decided in the Spec Section record.

## Not verified

- Whether the `gollum` event fires on a `git push` to the wiki or only on web edits (irrelevant to the chosen design, relevant to the rejected wiki-first option).
- That the workflow's `GITHUB_TOKEN` with `contents: write` can push to the wiki repository.
- That the 44 Project 24 items with no `Spec Section` are all Tasks or rejected; decision 6 fails the build otherwise.

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.
