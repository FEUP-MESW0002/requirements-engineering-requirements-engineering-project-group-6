# The report is authored in the repo and published to the wiki by CI

Status: proposed. One team member is building it to show the group; adopting it is the group's decision.

The report's source is Markdown in `report/`, reviewed in pull requests. Its StRS and SRS items are generated from the GitHub issues on every build, so the issues stay the single source of truth. CI builds a PDF with pandoc and lualatex and publishes the same sections to the wiki as GitHub-flavoured Markdown, under a `Report-` prefix that CI alone writes. We chose this because the wiki has no pull requests or review, can't run Actions of its own, and renders neither citeproc citations nor LaTeX, while the PDF needs all three.

## Considered Options

- **Author on the wiki, build the PDF from a wiki clone** (triggered by the `gollum` event): no review before text lands, and citations and diagrams would have to be limited to what the wiki renders.
- **Maintain the wiki and the PDF separately**: two homes for the same text, which drift.
- **Copy the item text into the report by hand**: duplicates the issues and goes stale; generating it keeps one home per item.

## Consequences

- Editing an issue changes the wiki only after the next publish, so a nightly and a manual (`workflow_dispatch`) run keep it at most a day behind.
- Hand edits to `Report-*` wiki pages are overwritten; edit `report/` instead. Wiki pages without the prefix are never touched.
- Diagrams are SVG files rather than TikZ, so both outputs can show them.
