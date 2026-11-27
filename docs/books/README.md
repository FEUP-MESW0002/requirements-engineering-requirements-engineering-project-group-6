# Books

This folder holds copyrighted books and their transcriptions. They stay on your machine: everything here but this README is gitignored ([`.gitignore`](../../.gitignore)).

## Pohl, *Requirements Engineering* (2010)

The Pohl skills read the book through its transcription, `pohl-2010-md/`, and a committed topic-to-pages map (decisions 1, 3 and 5 of the [Pohl grilling](../grilling/2026-11-26-pohl-requirements-skills.md)). A skill that can't find `pohl-2010-md/` stops and sends you here.

| Path | What it is |
|---|---|
| `Requirements Engineering (Klaus Pohl).pdf` | The scanned book, two facing pages (a spread) per PDF page. |
| `pohl-2010-md/` | The transcription: one Markdown file per spread, named by its book pages (`pp-340-341.md`). Each page starts with a `<!-- p. 340 -->` marker. Tables are Markdown tables; a figure is one line, `[Fig. 18-5: caption]`; margin keywords, running heads and navigation boxes are dropped. Front matter counts as page 0, so its files keep roman numerals (`pp-xii-xiii.md`). |
| `pohl-2010-img/` | Page images rendered from the PDF, made while transcribing. Safe to delete. |

Search it with grep, for example `grep -rl "Tab. 18-1" docs/books/pohl-2010-md`.

### Getting it

1. Ask Alef for the PDF and the `pohl-2010-md/` folder, and put both here. That is all the skills need.
2. Or transcribe it yourself from the PDF, with Gemini through the Antigravity CLI:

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
