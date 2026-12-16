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
