"""Integration check using synthetic references and a disposable Git clone."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

script = Path(__file__).resolve().with_name("setup-books.py")


def run(directory, *args, success=True):
    result = subprocess.run(args, cwd=directory, text=True, capture_output=True)
    assert (result.returncode == 0) == success, result
    return result.stdout.strip()


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp).resolve()
    library = root / "shared library"
    library.mkdir()
    repo = root / "repo"
    other = root / "other"
    run(root, "git", "init", "-q", repo)
    shutil.copy(script.parent.parent / ".gitignore", repo)
    run(repo, "git", "add", ".gitignore")
    run(repo, "git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
        "commit", "-qm", "fixture")
    run(repo, "git", "worktree", "add", "--detach", other)
    setup = [sys.executable, script]
    run(repo, *setup, success=False)
    run(repo, *setup, library, success=False)
    (library / "README.md").touch()
    (library / ".private").touch()
    (library / "book one.pdf").write_text("sample")
    (library / "chapters").mkdir()
    run(repo, *setup, library)
    for checkout in (repo, other):
        run(checkout, *setup)
        books = checkout / "docs/books"
        assert sorted(p.name for p in books.iterdir()) == ["book one.pdf", "chapters"]
        assert (books / "book one.pdf").read_text() == "sample"
        assert (books / "chapters").is_symlink()
        assert not run(checkout, "git", "status", "--porcelain")
    (library / "addition").touch()
    (library / "conflict").touch()
    (books / "conflict").write_text("keep")
    run(other, *setup, success=False)
    assert (books / "conflict").read_text() == "keep"
    assert not (books / "addition").exists()
    (books / "conflict").unlink()
    run(other, *setup)
    assert (books / "addition").is_symlink()
    (other / ".gitignore").write_text("")
    run(other, *setup, success=False)
    print("Worktree setup checks passed")
