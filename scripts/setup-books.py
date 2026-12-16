"""Link the private reference library into this worktree."""
import argparse
from pathlib import Path
import subprocess
import sys


def git(*args):
    return subprocess.run(["git", *args], check=True, stdout=subprocess.PIPE,
                          text=True).stdout.rstrip("\n")


def setup(source):
    root = Path(git("rev-parse", "--show-toplevel"))
    books = root / "docs/books"
    if books.resolve() != books:
        raise ValueError("Expected docs/books to be a real directory")
    if source is None:
        source = git("config", "--local", "--get", "--default", "", "books.directory")
    if not source:
        raise ValueError("Pass the synced library directory. See docs/books/README.md")
    library = Path(source).expanduser().resolve(strict=True)
    if library in books.parents or books in library.parents:
        raise ValueError("Choose a library outside the destination tree")
    entries = [p for p in sorted(library.iterdir())
               if not p.name.startswith(".") and p.name.casefold() != "readme.md"]
    if not entries:
        raise ValueError("No references found. Check the folder and sync status.")

    # Check every destination before creating any links.
    pending = []
    for item in entries:
        dest = books / item.name
        if not (item.is_file() or item.is_dir()):
            raise ValueError(f"Missing or unsupported source: {item}")
        if subprocess.run(["git", "check-ignore", "-q", "--", str(dest)]).returncode:
            raise ValueError(f"Expected Git to ignore {dest}")
        if dest.exists() or dest.is_symlink():
            if dest.resolve() != item.resolve():
                raise ValueError(f"Refusing to replace {dest}")
        else:
            pending.append((item, dest))

    books.mkdir(parents=True, exist_ok=True)
    for item, dest in pending:
        dest.symlink_to(item, target_is_directory=item.is_dir())
    git("config", "--local", "books.directory", str(library))
    # Run this script in each new worktree, unless that would disable other hooks.
    hooks_path = git("config", "--get", "--default", "", "core.hooksPath")
    hooks = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")) / "hooks"
    if not hooks_path and all(p.name.endswith(".sample") for p in hooks.glob("*")):
        git("config", "--local", "core.hooksPath", ".githooks")
    elif hooks_path != ".githooks":
        print("Run this script in each new worktree. See docs/books/README.md")
    print(f"{len(entries)} references available, {len(pending)} new links")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", help="synced folder containing the references")
    try:
        setup(parser.parse_args().directory)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
