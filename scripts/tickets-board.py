"""Write a self-contained HTML board of the local work tickets in .scratch/<feature>/issues/.

Run from anywhere inside a checkout; it reads that checkout's .scratch/ and writes
build/tickets-board.html, then prints the file's path. With `--serve [PORT]` it instead serves
a live board on localhost (default port 8765), re-parsed on every request, and prints its URL.
Each card expands to its ticket file, rendered by pandoc (required on the PATH), and an open
ticket's card also shows its /implement command with a Copy button.
Read-only: the ticket files are the only source. See docs/agents/issue-tracker.md for the ticket format.
"""
import argparse
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import shutil
import subprocess
import sys

# Column order for the statuses the triage-label doc defines; any other status found follows them.
STATUSES = ["needs-triage", "needs-info", "ready-for-agent", "ready-for-human", "done", "wontfix"]
MISSING = "(no status)"
# `resolved` is how /wayfinder children in the same folders close (issue-tracker.md).
DONE = {"done", "resolved"}
CLOSED = DONE | {"wontfix"}
REFRESH = 5  # seconds between reloads of the served board


def field(text, name):
    match = re.search(rf"^\*\*{name}:\*\*\s*(.*)$", text, re.M)
    return match.group(1).strip() if match else ""


def tickets(scratch):
    """Every ticket under scratch/<feature>/issues/, sorted by feature and number."""
    found = []
    for path in sorted(Path(scratch).glob("*/issues/[0-9][0-9]-*.md")):
        feature = path.parent.parent.name
        if feature == "drafts":
            continue
        text = path.read_text()
        title = re.search(r"^#\s+(.*)$", text, re.M)
        title = re.sub(r"^\d+:\s*", "", title.group(1).strip()) if title else path.stem
        blocked = field(text, "Blocked by")
        found.append({
            "feature": feature,
            "number": path.name[:2],
            "title": title,
            "status": field(text, "Status") or MISSING,
            # "None (can start immediately)" has no numbers; "02 (Title)" and "02, 04" do.
            # Titles in brackets are dropped first, so a number inside one is not a blocker.
            "blocked_by": re.findall(r"\b\d{2}\b", re.sub(r"\([^)]*\)", "", blocked)),
            "path": path,
        })
    return found


def frontier(all_tickets):
    """Open tickets whose blockers are all done; `next` marks the lowest number per feature."""
    done = {(t["feature"], t["number"]) for t in all_tickets if t["status"] in DONE}
    ready, seen = [], set()
    for t in all_tickets:
        if t["status"] in CLOSED or any((t["feature"], b) not in done for b in t["blocked_by"]):
            continue
        ready.append({**t, "next": t["feature"] not in seen})
        seen.add(t["feature"])
    return ready


_rendered = {}  # path -> (mtime_ns, html), so a reload re-runs pandoc only on changed tickets


def ticket_html(path):
    """The ticket file rendered as HTML by pandoc, cached by path and modification time."""
    mtime = path.stat().st_mtime_ns
    cached = _rendered.get(path)
    if not cached or cached[0] != mtime:
        html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", str(path)], text=True,
                              capture_output=True, check=True).stdout
        cached = _rendered[path] = (mtime, html)
    return cached[1]


CSS = """
:root { color-scheme: light dark; --bg: #fff; --fg: #1f2328; --muted: #656d76; --card: #f6f8fa;
  --line: #d0d7de; --accent: #0969da; --badge: #fff1e5; }
@media (prefers-color-scheme: dark) { :root { --bg: #0d1117; --fg: #e6edf3; --muted: #8d96a0;
  --card: #161b22; --line: #30363d; --accent: #4493f8; --badge: #3d2a14; } }
body { background: var(--bg); color: var(--fg); font: 14px/1.4 system-ui, sans-serif; margin: 16px; }
h1 { font-size: 20px; } h2 { font-size: 16px; margin-top: 24px; } .muted { color: var(--muted); }
.columns { display: flex; gap: 12px; overflow-x: auto; }
.column { flex: 1 0 200px; } .column h3 { font-size: 13px; color: var(--muted); }
.card { background: var(--card); border: 1px solid var(--line); border-radius: 6px; padding: 8px; margin-bottom: 8px; }
.card.next { border: 2px solid var(--accent); } .card summary { cursor: pointer; }
.card .body { border-top: 1px solid var(--line); margin-top: 8px; overflow-wrap: anywhere; }
.badge { display: inline-block; background: var(--badge); border-radius: 10px; padding: 0 6px; font-size: 12px; margin-right: 4px; }
ul.frontier { padding-left: 20px; } li.next { font-weight: 600; color: var(--accent); }
"""


def anchor(t):
    """The card's stable id, which frontier links point at."""
    return escape(f'{t["feature"]}-{t["number"]}')


# Opens and scrolls to the card a frontier link (or a #fragment on load) points at. The hash is kept out of
# the URL, or the served board's reload every REFRESH seconds would jump back to that card.
OPEN_TARGET = """<script>
function openCard(hash) {
  const card = document.getElementById(hash.slice(1));
  if (card && card.tagName === "DETAILS") { card.open = true; card.scrollIntoView(); }
}
document.addEventListener("click", (e) => {
  const a = e.target.closest("ul.frontier a");
  if (a) { e.preventDefault(); openCard(a.getAttribute("href")); }
});
if (location.hash) { openCard(decodeURIComponent(location.hash)); history.replaceState(null, "", location.pathname + location.search); }
</script>"""


def card(t, cls="card"):
    badges = "".join(f'<span class="badge">blocked by {escape(b)}</span>' for b in t["blocked_by"])
    return (f'<details class="{cls}" id="{anchor(t)}"><summary><strong>{escape(t["number"])}</strong> {escape(t["title"])}'
            f'{"<div>" + badges + "</div>" if badges else ""}</summary>'
            f'<div class="body"><p class="muted"><code>{escape(str(Path(".scratch", t["feature"], "issues", t["path"].name)))}</code></p>'
            f'{"" if t["status"] in CLOSED else implement(t)}{ticket_html(t["path"])}</div></details>')


def implement(t):
    """The ticket's `/implement <feature-slug>/<NN>` command with a button that copies it."""
    return (f'<p class="implement"><code>/implement {escape(t["feature"])}/{escape(t["number"])}</code> '
            '<button type="button" onclick="navigator.clipboard.writeText(this.previousElementSibling.textContent)">'
            'Copy</button></p>')


# Saves the open cards and the scroll position, reloads, and restores them in the reloaded page.
# Without sessionStorage the reload still happens; only the saved state is lost.
RELOAD = """<script>
try {
  const saved = JSON.parse(sessionStorage.getItem("board"));
  if (saved) {
    for (const id of saved.open) document.getElementById(id)?.setAttribute("open", "");
    scrollTo(0, saved.y);
  }
} catch {}
setTimeout(() => {
  try {
    const open = [...document.querySelectorAll("details[open]")].map(d => d.id);
    sessionStorage.setItem("board", JSON.stringify({open, y: scrollY}));
  } catch {}
  location.reload();
}, %d);
</script>"""


def render(all_tickets, refresh=None):
    """The board and the frontier as one HTML page with inline CSS and no external requests.

    `refresh` adds a script that reloads the page every that many seconds and keeps its state.
    """
    parts = ["<!doctype html><html lang=en><head><meta charset=utf-8>",
             '<meta name=viewport content="width=device-width, initial-scale=1">',
             f"<title>Tickets board</title><style>{CSS}</style></head><body><h1>Tickets board</h1>"]
    ready = frontier(all_tickets)
    parts.append("<h2>Frontier</h2>")
    if ready:
        parts.append('<ul class="frontier">')
        for t in ready:
            cls = ' class="next"' if t["next"] else ""
            parts.append(f'<li{cls}><a href="#{anchor(t)}">{escape(t["feature"])}/{escape(t["number"])} '
                         f'{escape(t["title"])}</a>{" (next)" if t["next"] else ""}</li>')
        parts.append("</ul>")
    else:
        parts.append('<p class="muted">No open, unblocked tickets.</p>')
    next_ids = {(t["feature"], t["number"]) for t in ready if t["next"]}
    for feature in dict.fromkeys(t["feature"] for t in all_tickets):
        own = [t for t in all_tickets if t["feature"] == feature]
        found = {t["status"] for t in own}
        columns = [s for s in STATUSES if s in found] + sorted(found - set(STATUSES))
        parts.append(f'<h2>{escape(feature)}</h2><div class="columns">')
        for status in columns:
            parts.append(f'<div class="column"><h3>{escape(status)}</h3>')
            parts += [card(t, "card next" if (feature, t["number"]) in next_ids else "card")
                      for t in own if t["status"] == status]
            parts.append("</div>")
        parts.append("</div>")
    if not all_tickets:
        parts.append('<p class="muted">No tickets in .scratch/.</p>')
    if refresh:
        parts.append(RELOAD % (refresh * 1000))
    # After RELOAD, so a followed link wins over the scroll position it restores.
    parts.append(f"{OPEN_TARGET}</body></html>\n")
    return "\n".join(parts)


def serve(scratch, port):
    class Board(BaseHTTPRequestHandler):
        def do_GET(self):
            try:
                body = render(tickets(scratch), refresh=REFRESH)
            except (OSError, ValueError, subprocess.CalledProcessError) as error:
                # A file can vanish or be half-written mid `git pull`; keep reloading until it settles.
                body = f'<meta http-equiv="refresh" content="{REFRESH}"><p>{escape(str(error))}</p>'
            body = body.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass  # a request every REFRESH seconds per open tab would flood the terminal

    with ThreadingHTTPServer(("localhost", port), Board) as server:
        print(f"http://localhost:{server.server_address[1]}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--serve", nargs="?", const=8765, type=int, metavar="PORT",
                        help="serve a live board on localhost instead of writing a file")
    args = parser.parse_args()
    if not shutil.which("pandoc"):
        sys.exit("tickets-board.py: pandoc not found on the PATH; it renders the ticket details. "
                 "Install it (https://pandoc.org/installing.html) and run again.")
    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], text=True,
                               capture_output=True, check=True).stdout.strip())
    if args.serve is not None:
        serve(root / ".scratch", args.serve)
        return
    out = root / "build" / "tickets-board.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(tickets(root / ".scratch")))
    print(out)


if __name__ == "__main__":
    main()
