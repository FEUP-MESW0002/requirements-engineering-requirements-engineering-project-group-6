# Private reference library

Ask the team maintainer for access to the restricted shared folder. Sync it locally and make the files available offline. The folder contains the PDFs and prepared transcriptions, so each teammate can use the same material without running a conversion.

## First use in a clone

Run this from the repository root with Python 3 and Git. Use the local folder path, including any spaces. On Windows, enable symbolic link creation or use WSL.

```sh
python3 scripts/setup-books.py "/path/to/synced/books"
```

The script saves the absolute path in the clone's local Git setting `books.directory`, shared by its worktrees. It links each top-level file and directory into `docs/books/`, skipping hidden entries and the library's own README. Only this README belongs in Git.

The script also sets the clone's `core.hooksPath` to `.githooks`. It skips this step if `core.hooksPath` is already set or `.git/hooks` holds an active hook. The setting would disable those hooks. In that case, call `.githooks/post-checkout` from your own hook, or run setup by hand in each new worktree.

## New worktrees and updates

The committed `post-checkout` hook runs setup when `git worktree add` creates a worktree. Where `books.directory` is unset, the hook prints a one-line hint and the worktree is still created. Run setup by hand in these cases:

- an existing worktree, or one of a branch without `.githooks/`
- a new top-level entry in the library
- a clone set up before the hook existed, to enable the hook

```sh
python3 scripts/setup-books.py
```

Edits inside linked folders appear as the sync client updates them. Treat linked files as shared originals. To disconnect a worktree, remove only its symbolic links. If a name conflicts, check the existing file or link before moving it aside and rerunning setup.

## Lookups

- For Pohl (2010), search `pohl-2010-md/` by topic or book page. Check the scan in `Requirements Engineering (Klaus Pohl).pdf` for exact wording.
- For ISO/IEC/IEEE 29148:2018, start at `iso-29148-md/README.md`. Verify quotations in `ISO-IEC-IEEE-29148-2018.pdf`.

## Maintaining the library

Use a dedicated folder with access limited to authorized teammates. Put the files and folders listed above directly inside it, alongside any other permitted references. Keep private URLs, credentials and library contents out of Git. Never force-add ignored files. A maintainer with an existing library in another checkout can pass that checkout's `docs/books` as the source.

## Pohl, *Requirements Engineering* (2010)

The Pohl skills read the book through its transcription, `pohl-2010-md/`, and a committed topic-to-pages map (decisions 1, 3 and 5 of the [Pohl grilling](../grilling/2026-11-26-pohl-requirements-skills.md)). A skill that can't find `pohl-2010-md/` stops and sends you here.

| Path | What it is |
|---|---|
| `Requirements Engineering (Klaus Pohl).pdf` | The scanned book, two facing pages (a spread) per PDF page. |
| `pohl-2010-md/` | The transcription: one Markdown file per spread, named by its book pages (`pp-340-341.md`). Each page starts with a `<!-- p. 340 -->` marker. Tables are Markdown tables; a figure is one line, `[Fig. 18-5: caption]`; margin keywords, running heads and navigation boxes are dropped. Front matter counts as page 0, so its files keep roman numerals (`pp-xii-xiii.md`). |
| `pohl-2010-img/` | Page images rendered from the PDF, made while transcribing. Safe to delete. |

Search it with grep, for example `grep -rl "Tab. 18-1" docs/books/pohl-2010-md`.

### Re-transcribing from the PDF

If you ever need to regenerate `pohl-2010-md/` from the PDF, run Gemini through the Antigravity CLI:

```sh
scripts/pohl-transcribe-gemini.sh 0 779
```

It skips spreads already done, so a stopped run resumes. Gemini refuses five spreads as copyrighted (pp. x–xvii and 640–641) and leaves them as `.rejected`; those have to be transcribed another way. See [`scripts/README.md`](../../scripts/README.md#transcribing-pohls-book) for what it needs and how it works.

### How it was made

Gemini 3.8 Flash transcribed every spread from its page images, with the rules in [`scripts/pohl-transcribe-prompt.md`](../../scripts/pohl-transcribe-prompt.md). It won a bake-off against Claude Haiku 5.5 (#123). A stronger model then compared a random sample of spreads with their images (#124); the spot check below records what it found and what was fixed.

### Spot check (2026-11-27)

Two Claude Opus agents compared 10 random spreads with their page images, line by line: front matter pp. ii–iii, and pp. 112–113, 216–217, 228–229, 538–539, 546–547, 550–551, 616–617, 708–709 and 710–711.

What it found:

- **No dropped, invented or misread words**, and no running heads, margin keywords or misplaced page markers. Figure lines and tables were right. Two spreads were clean (pp. ii–iii, 112–113).
- **One repeating content error: the model corrected the book.** It fixed the author's typos ("might than be" became "might be", "is shown is depicted" became "is depicted", "Course-grained" became "Coarse-grained"), hyphenated "desk check", and turned en dashes into hyphens (pp. 216–217, 546–547, 616–617, 708–709).
- Cosmetic: a plain body line set as a `###` heading (p. 616), italics lost in a table cell (p. 711), bold lost in Tab. 28-1's labels (p. 550), two same-styled headings at different levels (pp. 228–229), and numbered lines ❶–❼ with no blank line between them (pp. 538–539).

What was fixed:

- Every content error above, by hand, plus the heading on p. 616 and the italics on p. 711. The other cosmetic items were left as they are.
- The prompt now says to keep the book's typos, spelling and dashes as printed (rule 1 of [`pohl-transcribe-prompt.md`](../../scripts/pohl-transcribe-prompt.md)).
- Every spread made with the old prompt was transcribed again with the new one, except the 13 checked by hand (these 10 and the 3 from the bake-off). The redo has 156 en dashes where the old run had 117. In a test run with the new prompt (its output discarded), pp. 216–217 and 616–617 kept all four corrected spots as printed, though three of them are the prompt's own examples.
- Gemini refused five spreads as copyrighted, after writing part of them: the table of contents (pp. x–xvii) and pp. 640–641. Its refusal follows a page marker, so the script now also requires the right page marker and rejects a reply containing "verbatim transcription". Claude Opus transcribed those spreads from the images (p. 640 up to Tab. 32-3 is Gemini's). They are not in the spot check.
