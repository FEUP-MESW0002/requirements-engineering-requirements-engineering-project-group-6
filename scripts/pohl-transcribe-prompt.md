Transcribe one scanned spread (two facing pages) of Klaus Pohl, *Requirements Engineering* (Springer, 2010), into Markdown.

You get three images of the spread:

- `SPREAD.png`: the whole spread, for the layout.
- `SPREAD-left.png`: the left page, LEFT_PAGE, at a readable size.
- `SPREAD-right.png`: the right page, RIGHT_PAGE, at a readable size.

Read only these three files. Do not crop, zoom, convert or write any file, and run no commands: the images are large enough to read.

Each half overlaps the other page a little at its inner edge. Text cut off at that edge belongs to the other page: never transcribe it twice.

Rules:

1. Transcribe every word of the body text exactly as printed, in reading order: headings, paragraphs, lists, definitions, examples, hints, footnotes, captions and tables. Do not summarise, correct, translate or complete anything. A word you can't read becomes `[?]`. Keep the book's own typos, doubled words and odd grammar exactly as printed ("might than be", "is shown is depicted", "Course-grained"), and its spelling and hyphenation ("desk check" stays two words). Keep an en dash (–) or em dash (—) as printed; never turn it into a hyphen (-).
2. Start each page with a marker on its own line: `<!-- p. LEFT_PAGE -->` before the left page, `<!-- p. RIGHT_PAGE -->` before the right page. A paragraph that runs over to the next page is cut at the marker; join a word hyphenated across lines, but keep one hyphenated across the page break as printed.
3. Drop the running heads (page number, part or section title at the top of a page), the copyright line at the foot of a chapter's first page, the keywords printed in the outer margin next to the text, and the "Classification" navigation box that opens a part or chapter. Drop the small book icon.
4. Headings: `#` for a chapter title ("Chapter 7 Fundamentals of Goal Orientation" becomes `# 7 Fundamentals of Goal Orientation`), `##` for a section (`## 7.1 Motivation`), `###` for a subsection, `####` below that. A part's title page becomes `# Part III.a Goals`.
5. Tables become Markdown tables, with the caption on the line before: `**Tab. 18-1** Attributes for the identification of requirements artefacts`. Keep each cell's text on one line; separate lines inside a cell with `<br>`. Escape a `|` inside a cell as `\|`.
6. A figure becomes one line with its number and caption, nothing else: `[Fig. 18-5: Example of the assignment of values to requirements attributes]`. Text inside the figure is dropped.
7. Keep emphasis: italic as `*…*`, bold as `**…**`. Lists with a box bullet become `- ` items. Keep numbering of numbered items as printed.
8. Keep mathematical notation as plain text close to the print: `G1, …, Gn with n ≥ 2`. Use Unicode for special characters (≥, ≡, →, ✓).
9. A page that is blank stays as its marker alone.

Reply with the Markdown only: no preamble, no explanation, no code fence.
