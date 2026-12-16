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
    return (result.stdout + result.stderr).strip()


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp).resolve()
    library = root / "shared library"
    library.mkdir()
    repo = root / "repo"
    other = root / "other"
    run(root, "git", "init", "-q", repo)
    source = script.parent.parent
    shutil.copy(source / ".gitignore", repo)
    shutil.copytree(source / ".githooks", repo / ".githooks")
    (repo / "scripts").mkdir()
    shutil.copy(script, repo / "scripts")
    run(repo, "git", "add", ".")
    run(repo, "git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
        "commit", "-qm", "fixture")
    run(repo, "git", "worktree", "add", "--detach", other)
    unset = root / "unset"
    run(repo, "git", "config", "core.hooksPath", ".githooks")
    assert "hint" in run(repo, "git", "worktree", "add", "--detach", unset)
    run(repo, "git", "config", "--unset", "core.hooksPath")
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
    assert run(repo, "git", "config", "core.hooksPath") == ".githooks"
    fresh = root / "fresh"
    run(repo, "git", "worktree", "add", "--detach", fresh)
    assert (fresh / "docs/books/book one.pdf").is_symlink()
    # A later checkout must not rerun setup or fail.
    run(fresh, "git", "checkout", "-q", "--detach", "HEAD")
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
