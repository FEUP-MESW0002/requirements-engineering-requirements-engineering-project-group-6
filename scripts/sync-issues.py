#!/usr/bin/env python3
"""Copies the goal, scenario and requirement issues, closed ones included, into the issue mirror
(docs/12-documentation/issues/<number>.md), then lists the artefacts whose Related issues cite an issue that changed.

Reads the issues with `gh`; never writes to GitHub or to the artefacts (grilling record 2026-11-21, decision 9).
Usage: scripts/sync-issues.py [--json FILE] [--docs DIR]   (--json reads saved `gh issue list` output, for tests)
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

FIELDS = "number,title,state,labels,parent,subIssues,updatedAt,body"
LIMIT = 1000
MIRRORED = re.compile(r"^type:(goal|scenario|req-)")  # the labels the goal, scenario and requirement templates set


def fetch():
    out = subprocess.run(["gh", "issue", "list", "--state", "all", "--limit", str(LIMIT), "--json", FIELDS],
                         capture_output=True, text=True, check=True).stdout
    issues = json.loads(out)
    if len(issues) >= LIMIT:
        raise SystemExit(f"gh returned {LIMIT} issues, the limit: raise LIMIT so none are missed")
    return issues


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def render(i):
    subs = i["subIssues"] or {"nodes": [], "totalCount": 0}
    if len(subs["nodes"]) < subs["totalCount"]:
        raise SystemExit(f"#{i['number']}: gh listed {len(subs['nodes'])} of {subs['totalCount']} sub-issues")
    rows = [("Number", f"#{i['number']}"), ("Title", i["title"]), ("State", i["state"]),
            ("Labels", ", ".join(sorted(l["name"] for l in i["labels"]))),
            ("Parent issue", f"#{i['parent']['number']}" if i["parent"] else "—"),
            ("Sub-issues", ", ".join(f"#{s['number']}" for s in subs["nodes"]) or "—"),
            ("Last update", i["updatedAt"])]
    table = "| Field | Value |\n|---|---|\n" + "".join(f"| {k} | {cell(v)} |\n" for k, v in rows)
    body = i["body"] or ""
    return f"<!-- Copied from the issue by scripts/sync-issues.py; edit the issue, not this file. -->\n\n{table}\n{body}" \
        + ("" if body.endswith("\n") else "\n")


def cited(path):
    """The issue numbers an artefact lists under Related issues (its `:issues:` field)."""
    return {int(n) for line in re.findall(r"^:issues:(.*)$", path.read_text(), re.M) for n in re.findall(r"\d+", line)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", type=Path)
    ap.add_argument("--docs", type=Path, default=Path(__file__).resolve().parent.parent / "docs/12-documentation")
    args = ap.parse_args()

    issues = json.loads(args.json.read_text()) if args.json else fetch()
    wanted = {i["number"]: render(i) for i in issues if any(MIRRORED.match(l["name"]) for l in i["labels"])}

    mirror = args.docs / "issues"
    mirror.mkdir(exist_ok=True)
    changed = set()
    for old in mirror.glob("*.md"):
        if old.stem.isdigit() and int(old.stem) not in wanted:
            old.unlink()
            changed.add(int(old.stem))
    for n, text in wanted.items():
        path = mirror / f"{n}.md"
        if not path.exists() or path.read_text(newline="") != text:
            path.write_text(text, newline="")
            changed.add(n)

    print(f"Mirror: {len(wanted)} issues, {len(changed)} changed" + (": " + ", ".join(f"#{n}" for n in sorted(changed)) if changed else ""))
    skip = {"issues", "templates", "_build", ".venv"}
    hits = [(p.relative_to(args.docs), sorted(cited(p) & changed)) for p in sorted(args.docs.rglob("*.md"))
            if not skip & set(p.relative_to(args.docs).parts)]
    hits = [(p, ns) for p, ns in hits if ns]
    if hits:
        print("Artefacts citing a changed issue:")
        for p, ns in hits:
            print(f"  {p.as_posix()}: " + ", ".join(f"#{n}" for n in ns))


if __name__ == "__main__":
    main()
