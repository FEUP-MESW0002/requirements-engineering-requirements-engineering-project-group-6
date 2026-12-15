# Report

The source of the final report: one Markdown file per section, reviewed in pull requests. [ADR 0001](../docs/adr/0001-report-authored-in-repo-published-to-wiki.md) (proposed) explains the setup.

## Build

You need pandoc 3, a TeX distribution with xelatex (MacTeX or TeX Live) and `rsvg-convert` (librsvg) for the SVG figures. From any directory:

```sh
scripts/build-report.sh
```

This writes to `build/report/`, which Git ignores:

- `<version>.pdf`, named with the `git describe` version the title page prints.
- `wiki/Report-*.md`, one GitHub-flavoured Markdown page per section file, with `Report-Home` linking the others, and `wiki/figures/`.

Each pull request runs the same build and uploads both outputs as workflow artifacts. Nothing is published to the wiki.

## Editing

- `pandoc.yaml` lists the section files in order. Add a new section file there. Its wiki page is `Report-<file name without .md>`.
- Cite with `[@key]`, using the keys in `references.bib`.
- Put figures in `figures/` as SVG and reference them as `figures/<name>.svg`. Don't use TikZ: the wiki can't show it.
