# Grilling record: link text on Report-0-Contents

2026-12-19.

**Problem:** A teammate reported that the links on the wiki's `Report-0-Contents` page show pandoc's heading attribute in their text, for example "Process {#process}" and "Part I: Stakeholder Requirements Specification (StRS) {#part-i-stakeholder-requirements-specification-strs}". `scripts/build-report.sh` took each link's text with `sed -n 's/^# //p'`, which copies the raw H1 line, `{#id}` included. The link targets (`Report-2-Process` and so on) were already right.

Follows decision 9 of the [report scaffold record](2026-12-15-report-scaffold.md). No glossary term or ADR is involved.

## Decisions

1. **Pandoc gives the link text, not `sed`.** For each section, pandoc reads the file with `--shift-heading-level-by=-1`, which makes the first H1 the document title, and prints only `$title$` as GFM, with `--citeproc` and `report/references.bib`. Pandoc parses the heading, so attribute blocks are dropped, brackets are escaped, citations resolve and inline formatting survives, which a `sed` strip of a trailing `{...}` would get wrong. Chosen over the one-line `sed` strip for robustness against future headings, at the cost of one pandoc call per section.
2. **The one-line template is written at build time** to `$out/title.template`, not committed under `report/`: it is a build detail of the Contents page, not report content.
3. **The build checks for the bug.** At the end of `build-report.sh`, the build fails if `Report-0-Contents.md` contains a pandoc attribute block (`{#` or `{.`), so CI catches a regression.
4. **Delivery:** one commit on `fix/report-contents-anchors` and one pull request, with no ticket, since it is a one-line bug fix.
