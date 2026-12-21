# Report

The source of the final report: one Markdown file per section, reviewed in pull requests. [ADR 0001](../docs/adr/0001-report-authored-in-repo-published-to-wiki.md) (proposed) explains the setup.

## Build

You need pandoc 3, a TeX distribution with lualatex (MacTeX or TeX Live) and `rsvg-convert` (librsvg) for the SVG figures. The PDF falls back to `DejaVuSans.ttf` for symbols and `NotoColorEmoji.ttf` for emoji, which TeX Live includes; elsewhere install them as system fonts (on Ubuntu, `fonts-dejavu-core` and `fonts-noto-color-emoji`). From any directory:

```sh
scripts/build-report.sh
```

Part I (StRS) and Part II (SRS) get their Goals, requirements and scenarios from the GitHub issues, so `gh` must be logged in with the `repo`, `read:org` and `read:project` scopes. This writes to `build/report/`, which Git ignores:

- `<version>.pdf`, named with the `git describe` version the title page prints.
- `wiki/Report-*.md`, one GitHub-flavoured Markdown page per section file, with `Report-0-Contents` linking the others, and `wiki/Report-figures/`.
- `src/`, the copy of `report/` the outputs are built from, with the items filled in.

Each pull request runs the same build and uploads both outputs as workflow artifacts. The workflow reads the issues with the `REPORT_TOKEN` repository secret, a token with the `repo`, `read:org` and `read:project` scopes.

## Wiki

A push to `main`, a nightly run and a manual run (`workflow_dispatch`) on `main` build the report and then publish it to the wiki with [`scripts/publish-wiki.sh`](../scripts/publish-wiki.sh). Pull requests and manual runs on other branches never publish.

- A run writes every built `Report-*` page, deletes the `Report-*` pages no longer built, and commits only if something changed. Pages without the prefix (`Home`, `_Sidebar`, `_Footer`, Goals, Requirements, Scenarios, the Workshop pages) are never touched, so the links to the report in the wiki's Home and sidebar are kept by hand.
- The runs share one concurrency group, so the newest cancels an older one and the wiki never goes back to older pages.
- If a hand edit lands on the wiki during a run, the push is rejected; the script fetches, rebases and retries, and fails the run after 5 rejected pushes, or at once if the rebase conflicts because someone edited a `Report-*` page.
- It pushes with the workflow's `GITHUB_TOKEN`, given `contents: write` for that job.

## Releases

Pushing a `delivery-*` tag (for example `git tag delivery-1 && git push origin delivery-1`) builds the report from that tag and attaches `<tag>.pdf` to a GitHub release of the tag, creating the release if it doesn't exist. Other tags and branches create no release.

- The run fails without releasing if the title page would show another version, which happens when another tag names the same commit, since `git describe` picks one of them.
- Re-running the workflow replaces the PDF on the release.

## Editing

- `pandoc.yaml` lists the section files in order. Add a new section file there. Its wiki page is `Report-<file name without .md>`.
- Cite with `[@key]`, using the keys in `references.bib`.
- Put figures in `figures/` as SVG and reference them as `figures/<name>.svg`. Don't use TikZ: the wiki can't show it.

## Items from the issues

Each item has one home, its issue; nothing is written to `docs/strs/` or `docs/srs/`. On every build, [`scripts/report-items.py`](../scripts/report-items.py) replaces each `<!-- items: <option> -->` line in `3-StRS.md` and `4-SRS.md` with the open Goal, `REQ-STK`, `SCN`, `REQ-SYS` and `REQ-QLT` issues whose Project 24 `Spec Section` is that option, sorted by ID. Each is one paragraph: its ID, linked to its issue, then its statement (a scenario's is its title).

To show other parts, add `show:` to the marker: `<!-- items: SRS: Functions | show: statement, criteria, rationale -->`. `show:` replaces the default `statement`, and `show: all` gives every part. The parts follow a fixed order, whatever the order of the list, and a part an item's type lacks is skipped for that item. `python3 scripts/report-items.py --parts` prints the keys, what each shows and its issue-form heading per type. An empty `show:` or an unknown key fails the build.

- Items labelled `status:rejected`, and closed issues (merged into or replaced by others), are left out.
- The build fails, listing them, if any other item has no `Spec Section`, or isn't on the board.
- The same run replaces the `<!-- traceability matrix -->` line in `5-Appendices.md` with a table tracing each Goal to its scenarios (`Goal satisfied`) and stakeholder requirements (`Derives from`), and each of those to its system and quality requirements (`Derives from`). A sub-goal names the Goal whose `Refined by` list holds it. Items whose parent isn't in the report are listed last, under "—". Its last column gives each item's Evidence as `ID: origin, certainty`, with a legend under the table ([ADR 0007](../docs/adr/0007-evidence-graded-per-id-on-two-axes.md)): each ID the Source cites is graded from where it is defined (findings from their log rows, beliefs as team assumptions, workshop IDs from the workshop wiki page, whose commit the matrix names), and text written after an ID is ignored. The build fails if a Source cites an ID defined nowhere, and warns about a cited rejected finding, a `Team` or `Standard` item with no Rationale, a finding or Obs missing the metadata to grade it, a `Stakeholder:` Source line, and a Source citing nothing gradable other than the item's parents.
- The same run replaces the `<!-- interview records -->` line in `5-Appendices.md` with each interview's `03-transcript.md` from `docs/11-requirements-elicitation/04-interviews/`, in folder order, its headings two levels down and its relative links made into links to the file on GitHub. Edit the records there, not in the report.
- Each item's ID link carries the id `{#<lowercased ID>}`, such as `{#req-sys-003}`, which the matrix links to in the PDF; on the wiki, `build-report.sh` adds the page name to each link to an explicit `{#id}`, since the wiki shows each section on its own page.
- The two files must hold one marker per `Spec Section` option, in the board's order: the `StRS:` options in `3-StRS.md`, the `SRS:` options in `4-SRS.md`. The outline around them follows the `strs-generator` and `srs-generator` templates (ISO/IEC/IEEE 29148:2018 Figures 6 and 8).
