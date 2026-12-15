# Private reference library

Ask the team maintainer for access to the restricted shared folder. Sync it locally and make the files available offline. The folder contains the PDFs and prepared transcriptions, so each teammate can use the same material without running a conversion.

## First use in a clone

Run this from the repository root with Python 3 and Git. Use the local folder path, including any spaces. On Windows, enable symbolic link creation or use WSL.

```sh
python3 scripts/setup-books.py "/path/to/synced/books"
```

The script saves the absolute path in the clone's local Git setting `books.directory`, shared by its worktrees. It links each top-level file and directory into `docs/books/`, skipping hidden entries and the library's own README. Only this README belongs in Git.

## New worktrees and updates

```sh
python3 scripts/setup-books.py
```

Run this once in each new worktree and again when the team adds a top-level entry. Edits inside linked folders appear as the sync client updates them. Treat linked files as shared originals. To disconnect a worktree, remove only its symbolic links. If a name conflicts, check the existing file or link before moving it aside and rerunning setup.

## Lookups

- For Pohl (2010), search `pohl-2010-md/` by topic or book page. Check the scan in `Requirements Engineering (Klaus Pohl).pdf` for exact wording.
- For ISO/IEC/IEEE 29148:2018, start at `iso-29148-md/README.md`. Verify quotations in `ISO-IEC-IEEE-29148-2018.pdf`.

## Maintaining the library

Use a dedicated folder with access limited to authorized teammates. Put the files and folders listed above directly inside it, alongside any other permitted references. Keep private URLs, credentials and library contents out of Git. Never force-add ignored files. A maintainer with an existing library in another checkout can pass that checkout's `docs/books` as the source.
