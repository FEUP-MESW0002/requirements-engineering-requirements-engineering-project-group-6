"""Checks tickets-board.py's parser and frontier rule on fixture tickets in a temporary .scratch/."""
from pathlib import Path
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request

sys.dont_write_bytecode = True  # importing tickets-board.py would otherwise leave scripts/__pycache__/

script = Path(__file__).resolve().with_name("tickets-board.py")
spec = importlib.util.spec_from_file_location("tickets_board", script)
board = importlib.util.module_from_spec(spec)
spec.loader.exec_module(board)


def ticket(title, blocked, status):
    return f"""# {title}

**What to build:** Something.

**Blocked by:** {blocked}

**Status:** {status}

- [ ] A criterion.
"""


FIXTURES = {
    "alpha/issues/01-first.md": ticket("01: First", "None (can start immediately)", "done"),
    "alpha/issues/02-second.md": ticket("02: Second", "01 (Split into 10 parts)", "ready-for-agent"),
    "alpha/issues/03-third.md": ticket("03: Third", "01, 02", "ready-for-agent"),
    "alpha/issues/04-fourth.md": ticket("04: Fourth", "None (can start immediately)", "ready-for-human"),
    "alpha/issues/05-dropped.md": ticket("05: Dropped", "None (can start immediately)", "wontfix"),
    "alpha/spec.md": "# Spec, not a ticket\n",
    "beta/issues/01-only.md": ticket("01: Only", "None (can start immediately)", "needs-info"),
    "way/issues/01-asked.md": ticket("01: Asked", "None (can start immediately)", "resolved"),
    "way/issues/02-follow.md": ticket("02: Follow", "01", "claimed"),
    "way/issues/03-bare.md": "# 03: Bare\n",
    "drafts/issues/01-draft.md": ticket("01: Draft", "None (can start immediately)", "ready-for-agent"),
    "gamma/notes.md": "# No issues folder\n",
}

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp).resolve()
    subprocess.run(["git", "init", "-q", root], check=True)
    scratch = root / ".scratch"
    for path, text in FIXTURES.items():
        (scratch / path).parent.mkdir(parents=True, exist_ok=True)
        (scratch / path).write_text(text)

    tickets = board.tickets(scratch)
    found = [(t["feature"], t["number"], t["title"], t["status"], t["blocked_by"]) for t in tickets]
    assert found == [
        ("alpha", "01", "First", "done", []),
        ("alpha", "02", "Second", "ready-for-agent", ["01"]),
        ("alpha", "03", "Third", "ready-for-agent", ["01", "02"]),
        ("alpha", "04", "Fourth", "ready-for-human", []),
        ("alpha", "05", "Dropped", "wontfix", []),
        ("beta", "01", "Only", "needs-info", []),
        ("way", "01", "Asked", "resolved", []),
        ("way", "02", "Follow", "claimed", ["01"]),
        ("way", "03", "Bare", "(no status)", []),
    ], found

    # 03 waits on 02, which isn't done; 01 is done, 05 is wontfix, and a wayfinder's resolved 01 is closed.
    open_now = [(t["feature"], t["number"], t["next"]) for t in board.frontier(tickets)]
    assert open_now == [
        ("alpha", "02", True),
        ("alpha", "04", False),
        ("beta", "01", True),
        ("way", "02", True),
        ("way", "03", False),
    ], open_now

    # Each card is a <details> block: the summary keeps number, title and badges; the body is pandoc's HTML.
    page = board.render(tickets)
    second = scratch / "alpha/issues/02-second.md"
    assert ('<details class="card next" id="alpha-02"><summary><strong>02</strong> Second'
            '<div><span class="badge">blocked by 01</span></div></summary>') in page, page
    assert "<p><strong>What to build:</strong> Something.</p>" in page, page
    assert "<code>.scratch/alpha/issues/02-second.md</code>" in page, page
    assert '<input type="checkbox" />A criterion.' in page, page

    # Every frontier entry links to the anchor of an existing card, and a script opens the target card.
    links = re.findall(r'<li[^>]*><a href="#([^"]+)">', page)
    ids = set(re.findall(r'<details class="card[^"]*" id="([^"]+)"', page))
    assert links == ["alpha-02", "alpha-04", "beta-01", "way-02", "way-03"], links
    assert set(links) <= ids, (links, ids)
    assert "<script>" in page and ".open = true" in page, page
    # An open ticket's card shows its implement command with a Copy button; a closed one shows neither.
    assert ('<p><code>/implement alpha/02</code> <button type="button" '
            'onclick="navigator.clipboard.writeText(this.previousElementSibling.textContent)">Copy</button></p>') in page, page
    for open_id in ["alpha/04", "beta/01", "way/02", "way/03"]:
        assert f"<code>/implement {open_id}</code>" in page, open_id
    for closed_id in ["alpha/01", "alpha/05", "way/01"]:
        assert f"/implement {closed_id}" not in page, closed_id
    assert page.count("<button") == 6, page.count("<button")  # one per open card: 6 of the 9 tickets

    # The rendering is cached by path and mtime: only a changed file reaches pandoc again.
    calls = []
    real_run = board.subprocess.run
    board.subprocess.run = lambda args, **kw: calls.append(args[-1]) or real_run(args, **kw)
    try:
        board.render(tickets)
        assert calls == [], calls
        os.utime(second, (1, 1))
        board.render(tickets)
        assert calls == [str(second)], calls
    finally:
        board.subprocess.run = real_run

    # Without pandoc on the PATH, the script stops with an error that names pandoc.
    bare = root / "bin"
    bare.mkdir()
    (bare / "git").symlink_to(shutil.which("git"))
    failed = subprocess.run([sys.executable, script], cwd=root, text=True, capture_output=True,
                            env={**os.environ, "PATH": str(bare)})
    assert failed.returncode != 0 and "pandoc" in failed.stderr, failed

    # Running with no flags writes one self-contained page and prints its path.
    out = subprocess.run([sys.executable, script], cwd=root, text=True,
                         capture_output=True, check=True).stdout.strip()
    page = Path(out).read_text()
    assert Path(out).is_absolute() and "Second" in page and "Draft" not in page, out
    assert "http://" not in page and "https://" not in page and "<link" not in page
    # Only the served board reloads, and it does so with a script that keeps open cards, not a meta refresh.
    assert "location.reload" not in page and "http-equiv" not in page, page

    # --serve on port 0 prints its localhost URL and re-parses .scratch/ on every request.
    server = subprocess.Popen([sys.executable, script, "--serve", "0"], cwd=root, text=True,
                              stdout=subprocess.PIPE)
    try:
        url = server.stdout.readline().strip()
        assert url.startswith("http://localhost:"), url
        live = urllib.request.urlopen(url).read().decode()
        assert "http-equiv" not in live and "needs-info" in live, live
        assert "location.reload()" in live and "sessionStorage" in live, live
        assert '<details class="card next" id="beta-01">' in live, live
        assert "<details" in live and "<p><strong>What to build:</strong>" in live, live
        assert '<a href="#beta-01">' in live and "history.replaceState" in live, live
        assert "<code>/implement alpha/02</code> <button" in live, live
        (scratch / "beta/issues/01-only.md").write_text(
            ticket("01: Only", "None (can start immediately)", "ready-for-human"))
        live = urllib.request.urlopen(url).read().decode()
        assert "needs-info" not in live and "ready-for-human" in live, live
    finally:
        server.terminate()
        server.wait()

print("Tickets board checks passed")
