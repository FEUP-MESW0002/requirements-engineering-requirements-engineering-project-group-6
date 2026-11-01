#!/usr/bin/env python3
"""Mechanical checks on the elicitation docs, and the list of units an audit must cover.

Usage:
  scripts/check-elicitation.py                 run every check; exit 1 on any problem
  scripts/check-elicitation.py --units [--since REV] [--batch K/N | --batch count/N] [FILE..]
      print the audit units as JSON: all files, only FILE.., or only files changed since REV;
      batch K of N (files are never split), or the size of each of the N batches

Checks (the same answer on every run, unlike a reviewer):
  - a quote followed by a message citation appears word for word in a cited message
    ("…" splits a quote into fragments that must each appear, in order);
  - relative links and #anchors resolve;
  - every "What changed" section is 150-200 words;
  - submitted deliverables in docs/10-deliverables/ are unchanged.
ID citations are checked by scripts/trace.sh, which this script also runs.
"""
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ELIC = ROOT / "docs/11-requirements-elicitation"
SCOPE = sorted(ELIC.rglob("*.md")) + [ROOT / "README.md"]
# Submitted deliverables are out of scope: never edited, never audited. Only their content is pinned.
FROZEN = {
    "docs/10-deliverables/2026-10-22-stakeholder-interview-lab.md": "f01a39bf8df60ac0a989357c514f92df71b9ddb1df489e460396b1424675d33c",
    "docs/10-deliverables/README.md": "b359413a20ab41b9b6d3de26e95d18f46f92be6c1438e77fc0bd381eaef569aa",
}

MSG_HEAD = re.compile(r"^\*\*(?:\[(\d+)\]|M(\d+) -)")
CITE = re.compile(r"\[(I\d+-M?\d+|\d+)\]|\(?\b(I\d+-M?\d+)\b")
_C = r"(?:\[(?:I\d+-M?\d+|\d+)\]|\(I\d+-M?\d+\)|I\d+-M?\d+\b)"
# A quote immediately followed by its citations. A quote whose citation comes later can't be
# matched reliably (the citation may belong to something else), so --units lists it for an auditor.
QUOTE = re.compile(rf'"([^"\n]{{4,}}?)"(\s*{_C}(?:\s*(?:,|/|and)\s*{_C})*)')
ANY_QUOTE = re.compile(r'"([^"\n]{4,}?)"')
LINK = re.compile(r"\]\(([^)\s]+)\)")
NUM_WORDS = r"(?:two|three|four|five|six|seven|eight|nine|ten|all (?:two|three|four|five|six)|both|\d+)"
COUNT = re.compile(rf"\b{NUM_WORDS} (?:beliefs?|findings?|interviews?|members?|stakeholders?|messages?|categories|questions?|clusters?|personas?|sessions?)\b", re.I)


def rel(p):
    return str(p.relative_to(ROOT))


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[*_`]", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def interview_dir(n):
    hits = sorted((ELIC / "04-interviews").glob(f"s{n}-*"))
    return hits[0] if hits else None


_messages = {}


def messages(n):
    """{message key: text} for interview n; keys are '16' (I3 onwards) or 'M13' (I1, I2)."""
    if n not in _messages:
        d = interview_dir(n)
        out, key, buf = {}, None, []
        if d and (d / "03-transcript.md").exists():
            for line in (d / "03-transcript.md").read_text().splitlines():
                m = MSG_HEAD.match(line)
                if m or line.startswith("## "):
                    if key:
                        out[key] = "\n".join(buf)
                    key, buf = (m.group(1) or "M" + m.group(2)) if m else None, []
                if key:
                    buf.append(line)
            if key:
                out[key] = "\n".join(buf)
        _messages[n] = out
    return _messages[n]


def local_interview(path):
    m = re.search(r"04-interviews/s(\d+)-", rel(path))
    return int(m.group(1)) if m else None


def resolve(cite, path):
    """('I3', '16') or None for a citation token."""
    m = re.fullmatch(r"I(\d+)-(M?\d+)", cite)
    if m:
        return int(m.group(1)), m.group(2)
    n = local_interview(path)
    return (n, cite) if n else None


def analyst_lines(path):
    """(line number, text) for the lines that aren't recorded speech."""
    lines = path.read_text().splitlines()
    start = 0
    if path.name == "03-transcript.md":
        start = next((i for i, l in enumerate(lines) if l.startswith("## ") and i > 0 and "Transcript" not in l
                      and any(MSG_HEAD.match(x) for x in lines[:i])), len(lines))
    return [(i + 1, l) for i, l in enumerate(lines) if i >= start]


def check_quotes(problems):
    for path in SCOPE:
        for ln, line in analyst_lines(path):
            for q in QUOTE.finditer(line):
                if q.group(1).rstrip().endswith("?"):
                    continue  # a planned or missed question, cited to the messages that triggered it
                cites = [resolve(a or b, path) for a, b in CITE.findall(q.group(2))]
                cites = [c for c in cites if c]
                if not cites:
                    continue
                texts = [messages(n).get(k) for n, k in cites]
                if not any(texts):
                    continue  # dangling IDs are trace.sh's job
                frags = [norm(f).strip(" .,;:!?'") for f in re.split(r"…|\.\.\.", q.group(1))]
                frags = [f for f in frags if f]

                def found(t):
                    t, pos = norm(t), 0
                    for f in frags:
                        pos = t.find(f, pos)
                        if pos < 0:
                            return False
                    return True

                if not any(found(t) for t in texts if t):
                    where = ", ".join(f"I{n}-{k}" for n, k in cites)
                    problems.append(f"{rel(path)}:{ln}: quote \"{q.group(1)}\" is not word for word in {where}")


def slug(heading):
    s = re.sub(r"[^\w\- ]", "", heading.strip().lower().replace("`", ""))
    return s.replace(" ", "-")


def anchors(path):
    seen, out = {}, set()
    for line in path.read_text().splitlines():
        m = re.match(r"#{1,6} (.+)", line)
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0)
            out.add(s if n == 0 else f"{s}-{n}")
            seen[s] = n + 1
    return out


def check_links(problems):
    for path in SCOPE:
        for ln, line in enumerate(path.read_text().splitlines(), 1):
            for target in LINK.findall(line):
                if re.match(r"[a-z]+:", target):
                    continue
                file, _, anchor = target.partition("#")
                dest = (path.parent / file).resolve() if file else path
                if not dest.exists():
                    problems.append(f"{rel(path)}:{ln}: link target {target} does not exist")
                elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                    problems.append(f"{rel(path)}:{ln}: anchor #{anchor} not found in {rel(dest)}")


def check_word_limits(problems):
    for path in [ELIC / "05-synthesis.md", ELIC / "04-interviews/s3-tiago/05-synthesis.md"]:
        lines, i = path.read_text().splitlines(), 0
        while i < len(lines):
            m = re.match(r"(#+) What changed", lines[i])
            if m:
                body, j = [], i + 1
                while j < len(lines) and not re.match(rf"#{{1,{len(m.group(1))}}} ", lines[j]):
                    if not lines[j].startswith(">"):
                        body.append(lines[j])
                    j += 1
                n = len(" ".join(body).split())
                if not 150 <= n <= 200:
                    problems.append(f"{rel(path)}:{i + 1}: \"What changed\" has {n} words (limit 150-200)")
                i = j
            else:
                i += 1


def check_frozen(problems):
    for f, digest in FROZEN.items():
        path = ROOT / f
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            problems.append(f"{f}: changed, but submitted deliverables must never be edited (restore it with git)")


def units(only):
    """Every sentence an auditor must check, so two runs cover the same ground."""
    out = []
    for path in SCOPE:
        if only and rel(path) not in only:
            continue
        for ln, line in analyst_lines(path):
            if not line.strip():
                continue
            kinds = []
            if [c for c in CITE.findall(line) if resolve(c[0] or c[1], path)]:
                kinds.append("claim")
                if len(ANY_QUOTE.findall(line)) > len(QUOTE.findall(line)):
                    kinds.append("quote")
            if re.search(r"\bF-I\d+-\d+\b|\bB\d+\b", line):
                kinds.append("id")
            if LINK.search(line) and (path.name == "README.md" or "00-ids" in path.name):
                kinds.append("describes")
            if COUNT.search(line):
                kinds.append("count")
            if re.match(r"#+ F-I\d+-\d+|\| \*\*F-I\d+-\d+\*\*", line):
                kinds.append("finding")
            if kinds:
                out.append({"id": f"{rel(path)}:{ln}", "kinds": kinds, "text": line.strip()[:300]})
    return out


def batches(us, n):
    """Split units into at most n batches of similar size, never splitting a file."""
    by_file = {}
    for u in us:
        by_file.setdefault(u["id"].rsplit(":", 1)[0], []).append(u)
    out, left = [[]], len(us)
    for group in by_file.values():
        target = (left + sum(map(len, out[-1:]))) / max(1, n - len(out) + 1)
        if out[-1] and len(out[-1]) + len(group) / 2 > target and len(out) < n:
            out.append([])
        out[-1].extend(group)
        left -= len(group)
    return [b for b in out if b]


def unit_args(argv):
    since, batch, files = None, None, set()
    it = iter(argv)
    for a in it:
        if a == "--since":
            since = next(it)
        elif a == "--batch":
            batch = next(it)
        else:
            files.add(a)
    if since:
        diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", f"{since}..HEAD"],
                              capture_output=True, text=True, check=True).stdout.split()
        files |= {f for f in diff if f.endswith(".md")}
        if not files:
            files = {"<none>"}
    return since, batch, files


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--units":
        _, batch, files = unit_args(sys.argv[2:])
        us = units(files)
        if batch and batch.startswith("count/"):
            print(json.dumps([len(b) for b in batches(us, int(batch[6:]))]))
        elif batch:
            k, n = map(int, batch.split("/"))
            bs = batches(us, n)
            print(json.dumps(bs[k - 1] if k <= len(bs) else [], ensure_ascii=False, indent=1))
        else:
            print(json.dumps(us, ensure_ascii=False, indent=1))
        return 0
    problems = []
    check_quotes(problems)
    check_links(problems)
    check_word_limits(problems)
    check_frozen(problems)
    trace = subprocess.run(["bash", str(ROOT / "scripts/trace.sh"), "-"], capture_output=True, text=True)
    problems += [l for l in trace.stderr.splitlines() if l and "warning" not in l]
    for p in problems:
        print(p)
    print(f"check-elicitation: {len(problems)} problem(s)", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
