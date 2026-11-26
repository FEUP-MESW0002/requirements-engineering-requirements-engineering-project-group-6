# Requirements management tool experiment: sphinx-needs vs StrictDoc

Comparison for #63, from the two ports of the `area:availability` slice: [sphinx-needs](sphinx-needs/RESULTS.md) (#61) and [StrictDoc](strictdoc/RESULTS.md) (#62). Criteria, slice and time box are the decisions in [the grilling record](../docs/grilling/2026-11-23-rm-tool-experiment.md). This branch is an experiment and is never merged; nothing on `main` or in the Issues has changed.

**Recommendation: sphinx-needs.** It is the only one of the two that checks the whole model natively (criterion 1) and draws a real graph that marks the gaps (criterion 3), the two criteria weighted highest. StrictDoc is the better editor, but it can't say which kind of item a link may point at, so that rule would be our own plugin that its GUI doesn't run on save, and none of its views shows a gap.

## Scores

Both ports use the same model (decision 8 of the graph-view grilling record, minus REQ-F), the same slice and the same known gaps. Neither tool ships a requirements framework of its own, so decision 4 doesn't separate them and both fall back to decision 6 (a schema we declare).

Scoring: Good = 2, Fair = 1, Failed = 0, times the weight. Criteria 1 and 3 weigh 2, the rest 1.

| # | Criterion | Weight | sphinx-needs | StrictDoc |
|---|---|---|---|---|
| 1 | Schema declared once; wrong link targets and missing required fields fail a check, locally and in CI | 2 | **Good**: kinds, fields, allowed values, link target kinds and counts all in `conf.py`, enforced by `sphinx-build -W` | **Failed natively, Fair with our plugin**: the grammar declares kinds, required fields and choices, but not link target kinds or counts; a ~30-line Python plugin adds those for the CLI and CI, not for the GUI |
| 2 | Editing in an ordinary editor, with completion or forms if offered | 1 | **Fair**: plain MyST directives, readable; no completion or forms without ubCode (not free for this private repo), so typos show at build time | **Good**: plain `.sdoc` text, plus a web GUI with forms, dropdowns, UID autocomplete and clean write-back to the files |
| 3 | Traceability graph or matrix, with gaps | 2 | **Good**: `needflow` graph with typed, labelled edges; matrix with back links; gaps listed in a table and outlined in red in the graph | **Fair**: matrix, trace and deep-trace views, but no node-and-edge graph, no role on edges, and no gap marked in any view (only in the plugin's report) |
| 4 | Links to belief and finding IDs without copying them | 1 | **Fair**: checked links, but each belief and finding is declared by hand | **Fair**: the same |
| 5 | HTML or PDF export | 1 | **Good** (HTML; PDF not tried) | **Good** (HTML and PDF) |
| 6 | Review through ordinary PRs | 1 | **Fair**: small diffs and a CI check, but red on every PR while the known gaps stay | **Fair**: the same |
| | **Weighted total (of 16)** | | **13** | **10** (8 without the plugin) |

Both ports fit well inside the half-day time box (sphinx-needs about 1½ hours by hand; StrictDoc about 15 minutes by an agent, which doesn't compare directly).

### What decided it

- **Criterion 1.** sphinx-needs rejects `SCN-302 satisfies REQ-STK-302` from its own config. StrictDoc accepted the same link, and in its GUI saved a scenario that `Satisfies` a system requirement without complaint ([screenshot](strictdoc/screenshots/gui-edit-relation.png)). Closing that gap means owning and maintaining a plugin that duplicates part of the grammar.
- **Criterion 3.** The trace problem the group has today is that gaps are hard to see. sphinx-needs shows them in the graph; StrictDoc's matrix puts SCN-302 in REQ-STK-302's "Satisfies" column with nothing marking it wrong.
- **What we give up.** StrictDoc's form editor. With sphinx-needs, members edit Markdown by hand and find mistakes when the check runs (a few seconds locally, or in CI on the PR).

## Screenshots

sphinx-needs, the overview page with the graph, the known-gaps table and the matrix (the two gaps outlined in red):

![sphinx-needs overview](sphinx-needs/screenshots/index.png)

sphinx-needs, requirement items with fields and back links:

![sphinx-needs requirements](sphinx-needs/screenshots/requirements.png)

StrictDoc, traceability matrix (SCN-302 under REQ-STK-302's "Satisfies", unmarked):

![StrictDoc matrix](strictdoc/screenshots/matrix.png)

StrictDoc, web GUI editing a relation (any node is offered as the target):

![StrictDoc GUI](strictdoc/screenshots/gui-edit-relation.png)

More: [sphinx-needs graph (SVG)](sphinx-needs/screenshots/graph.svg), [StrictDoc trace view](strictdoc/screenshots/trace.png), [StrictDoc document view](strictdoc/screenshots/document.png), [StrictDoc required-field error](strictdoc/screenshots/gui-required-field.png), [StrictDoc PDF](strictdoc/screenshots/requirements.pdf).

## Run the demo

From a clean checkout of this branch. Needs Python 3 and Graphviz (`brew install graphviz` or `apt install graphviz`).

```sh
git clone --branch alef/experiment-rm-tools <repo-url> && cd <repo>/experiments/sphinx-needs
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/sphinx-build -b html . _build/html    # builds the site; prints the two known gaps as warnings
open _build/html/index.html                       # the graph is at the top (xdg-open on Linux)
```

Then the check and its self-test:

```sh
PATH="$PWD/.venv/bin:$PATH" ./check.sh      # strict build: fails, on SCN-302 and SCN-303 only (the known gaps)
PATH="$PWD/.venv/bin:$PATH" ./selftest.sh   # breaks a copy of the slice and asserts the check catches both errors
```

To see the check go green, point SCN-302's and SCN-303's `:satisfies:` in `items/scenarios.md` at `G-300` and run `check.sh` again. To see it catch a mistake, set a system requirement's `:derives_from:` to another `REQ-SYS-…`.

## What adopting sphinx-needs would change for the group

### Issue-template fields

Each item becomes a directive in a Markdown file under the requirements folder. Fields map like this:

| Template | Field | In sphinx-needs |
|---|---|---|
| all | ID | `:id:`, checked against the kind's pattern |
| all | Statement / Goal Statement / Narrative / Steps | the directive's body |
| all | issue number | `:issue:` while the issues still exist (see below), then dropped |
| all | `area:…` label | `:area:` field with allowed values |
| all | Changelog | git history of the file; the section is dropped |
| goal | Refinement (AND/OR/leaf) | `:refinement:` field with allowed values |
| goal | Source | `:comes_from:` link to beliefs and findings |
| goal | Success Criteria / KPIs | body, under a **Success criteria** heading |
| goal | Refined by | not written: shown as the reverse of `:refines:` |
| requirement | Type (stakeholder, system, quality) | the directive: `stk`, `sys` or `qlt`, each with its own link rules |
| requirement | Derives from | `:refines:` (REQ-STK → goal) or `:derives_from:` (REQ-SYS/QLT → REQ-STK) |
| requirement | Source | `:comes_from:` |
| requirement | Rationale, Acceptance Criteria | body, under headings |
| requirement | Priority | `:priority:` field with allowed values |
| requirement | Dependencies / Related Links | no link kind yet; would need a `depends_on` link kind in `conf.py` |
| requirement | Author / Responsible | dropped (git authorship), or a free `:author:` field if the group wants it |
| requirement | Wiki Link | dropped, or a free `:wiki:` field |
| scenario | Kind | `:kind:` field (main, alternative, negative) |
| scenario | Goal satisfied | `:satisfies:`, which must be a goal |
| scenario | References | `:traces_to:` (requirements); its sources (W-…, F-…) would need a `comes_from` link on scenarios, which the port left out |
| scenario | Actors, Pre-Conditions, Post-Conditions | body sections, or free fields if the group wants them checked |

Beliefs and findings stay where they are in `docs/11-requirements-elicitation/`. The port declares the ones it cites by hand; for real use a small generator would write them out from the elicitation docs (decision 10), so they aren't copied.

### The requirement issues

- Goals, requirements and scenarios move out of GitHub Issues into Markdown files in the repo. The issues are closed with a link to their file, or kept read-only until the port is checked, and the `goal`, `requirement` and `scenario` issue templates are removed. Task and baseline templates are unaffected.
- New items and changes go through PRs, with the check as a required status. Discussion moves from issue comments to PR reviews.
- The two known gaps (SCN-302 and SCN-303 satisfy a stakeholder requirement, not a goal) must be fixed before the check can be required, since sphinx-needs can't accept a known gap and stay green. The same holds for any other wrong-kind links the full port finds.
- The graph-view tickets (#44–#52) would be dropped: `needflow` is the graph view.

### Decision record

Adoption reverses [ADR-0001](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/t3/requirements-graph-view/docs/adr/0001-issues-are-the-requirements-store.md) (GitHub Issues are the requirements store). It needs a new ADR that supersedes it, written only if the group decides to adopt (decision 12). None is written here.
