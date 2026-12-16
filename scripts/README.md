# Scripts

Build and check the [elicitation docs](../docs/11-requirements-elicitation/), and build the [report](../report/).

| Script | What it does |
|---|---|
| [`build-elicitation-report.sh`](build-elicitation-report.sh) | Joins the elicitation docs into one report, `build/elicitation-report.md`, with the trace matrix appended. |
| [`trace.sh`](trace.sh) | Builds the belief → finding → evidence trace matrix, `build/trace-matrix.md`, and fails if a cited ID doesn't exist. |
| [`check-elicitation.py`](check-elicitation.py) | Checks that quotes match the transcripts and that links resolve. Exits 1 on any problem. |
| [`build-report.sh`](build-report.sh) | Builds the [report](../report/) PDF and its wiki pages into `build/report/`. Needs pandoc 3, lualatex and rsvg-convert; see [report/README.md](../report/README.md). |
| [`report-items.py`](report-items.py) | Fills the report's StRS and SRS sections with the items from the issues and Project 24, and the appendix with their traceability matrix; `build-report.sh` runs it. Needs `gh` with the `repo`, `read:org` and `read:project` scopes. Tested by `test-report-items.py`. |
| [`publish-wiki.sh`](publish-wiki.sh) | Replaces the `Report-*` pages in a clone of the wiki with the built ones, commits if anything changed, and pushes, rebasing and retrying when a concurrent edit lands. CI runs it after the build. Tested by `test-publish-wiki.sh`. |

They need bash, perl, awk and Python 3 (the report also needs pandoc, lualatex and rsvg-convert), and run from any directory. `build/` is not tracked.
