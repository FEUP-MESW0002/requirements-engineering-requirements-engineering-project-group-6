# Scripts

Build and check the [elicitation docs](../docs/11-requirements-elicitation/), and build the [report](../report/).

| Script | What it does |
|---|---|
| [`build-elicitation-report.sh`](build-elicitation-report.sh) | Joins the elicitation docs into one report, `build/elicitation-report.md`, with the trace matrix appended. |
| [`trace.sh`](trace.sh) | Builds the belief → finding → evidence trace matrix, `build/trace-matrix.md`, and fails if a cited ID doesn't exist. |
| [`check-elicitation.py`](check-elicitation.py) | Checks that quotes match the transcripts and that links resolve. Exits 1 on any problem. |
| [`build-report.sh`](build-report.sh) | Builds the [report](../report/) PDF and its wiki pages into `build/report/`. Needs pandoc 3, lualatex and rsvg-convert; see [report/README.md](../report/README.md). |
| [`report-items.py`](report-items.py) | Fills the report's StRS and SRS sections with the items from the issues and Project 24, and the appendix with their traceability matrix, grading workshop IDs from the wiki's workshop page; `build-report.sh` runs it with a clone of the wiki. `--parts` prints the parts a marker's `show:` takes. Needs `gh` with the `repo`, `read:org` and `read:project` scopes. Tested by `test-report-items.py` against a copy of that page in `fixtures/workshop-1.md`. |
| [`publish-wiki.sh`](publish-wiki.sh) | Replaces the `Report-*` pages in a clone of the wiki with the built ones, commits if anything changed, and pushes, rebasing and retrying when a concurrent edit lands. CI runs it after the build. Tested by `test-publish-wiki.sh`. |

They need bash, perl, awk and Python 3 (the report also needs pandoc, lualatex and rsvg-convert), and run from any directory. `build/` is not tracked.

## Local work tickets

| Script | What it does |
|---|---|
| [`tickets-board.py`](tickets-board.py) | Writes `build/tickets-board.html`, a self-contained board of the local work tickets in `.scratch/<feature>/issues/`, and prints its path. The board groups tickets by feature with one column per status and shows blockers as badges. The frontier lists the open, unblocked tickets and highlights the lowest-numbered one in each feature. An agent can show the file in a thread with `html_render`. Reads the checkout it runs from; skips `.scratch/drafts/`. With `--serve [PORT]` (default 8765) it serves a live board on `localhost` instead and prints its URL: every request re-parses `.scratch/`, and the page reloads every 5 seconds, so open it in a T3 Code preview tab. Start it from the main checkout; ticket edits made in a worktree appear once they're merged and pulled. Tested by `test-tickets-board.py`. |

It needs only Python 3 and git.

## Transcribing Pohl's book

Decisions 1–2 of the [Pohl grilling](../docs/grilling/2026-11-26-pohl-requirements-skills.md). The book, its page images and the transcription live in `docs/books/`, which is gitignored; set `POHL_BOOKS` when the book is in another checkout.

| Script | What it does |
|---|---|
| [`pohl-render.sh`](pohl-render.sh) `FIRST LAST [IMGDIR]` | Renders the spreads with a page in `FIRST..LAST` (front matter counts as page 0) to `IMGDIR`, default `docs/books/pohl-2010-img/`: the spread plus each page. Finds each spread's PDF page in [`pohl-pages.tsv`](pohl-pages.tsv). |
| [`pohl-transcribe-gemini.sh`](pohl-transcribe-gemini.sh) `FIRST LAST [OUTDIR] [MODEL]` | Transcribes those spreads with Gemini through the Antigravity CLI (`agy`), one `pp-X-Y.md` per spread in `OUTDIR`, default `docs/books/pohl-2010-md/`. Skips spreads already done; a reply without both page markers, or with a refusal, is kept as `pp-X-Y.md.rejected`. |
| [`pohl-transcribe-prompt.md`](pohl-transcribe-prompt.md) | The transcription rules, shared with the Haiku workflow `.claude/workflows/pohl-transcribe.js`. |

They need `pdftoppm` (poppler) and `magick` (ImageMagick); the Gemini script also needs `agy` and `perl`.
