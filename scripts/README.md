# Scripts

Build and check the [elicitation docs](../docs/11-requirements-elicitation/).

| Script | What it does |
|---|---|
| [`build-elicitation-report.sh`](build-elicitation-report.sh) | Joins the elicitation docs into one report, `build/elicitation-report.md`, with the trace matrix appended. |
| [`trace.sh`](trace.sh) | Builds the belief → finding → evidence trace matrix, `build/trace-matrix.md`, and fails if a cited ID doesn't exist. |
| [`check-elicitation.py`](check-elicitation.py) | Checks that quotes match the transcripts and that links resolve. Exits 1 on any problem. |

They need bash, perl, awk and Python 3, and run from any directory. `build/` is not tracked.

## Transcribing Pohl's book

Decisions 1–2 of the [Pohl grilling](../docs/grilling/2026-11-26-pohl-requirements-skills.md). The book, its page images and the transcription live in `docs/books/`, which is gitignored; set `POHL_BOOKS` when the book is in another checkout.

| Script | What it does |
|---|---|
| [`pohl-render.sh`](pohl-render.sh) `FIRST LAST [IMGDIR]` | Renders the spreads with a page in `FIRST..LAST` (front matter counts as page 0) to `IMGDIR`, default `docs/books/pohl-2010-img/`: the spread plus each page. Finds each spread's PDF page in [`pohl-pages.tsv`](pohl-pages.tsv). |
| [`pohl-transcribe-gemini.sh`](pohl-transcribe-gemini.sh) `FIRST LAST [OUTDIR] [MODEL]` | Transcribes those spreads with Gemini through the Antigravity CLI (`agy`), one `pp-X-Y.md` per spread in `OUTDIR`, default `docs/books/pohl-2010-md/`. Skips spreads already done; a reply without both page markers, or with a refusal, is kept as `pp-X-Y.md.rejected`. |
| [`pohl-transcribe-prompt.md`](pohl-transcribe-prompt.md) | The transcription rules, shared with the Haiku workflow `.claude/workflows/pohl-transcribe.js`. |

They need `pdftoppm` (poppler) and `magick` (ImageMagick); the Gemini script also needs `agy` and `perl`.

## Syncing the GitHub Wiki

Decisions 3–5 of the [system context grilling](../docs/grilling/2026-12-04-system-context-and-wiki.md). `docs/wiki/` is the repository source of truth for overarching Wiki deliverables (starting with `docs/wiki/System-Context.md`).

| Script | What it does |
|---|---|
| [`sync-wiki.sh`](sync-wiki.sh) `[--dry-run] [--delete] [--wiki-url URL] [-m MESSAGE]` | Clones the repository's GitHub Wiki (`.wiki.git`) into a temporary directory, copies `docs/wiki/` into it (preserving existing wiki pages such as `Home.md` unless `--delete` is passed), shows `git status` and a diff preview, and requires typing `yes` interactively before committing and pushing. |
