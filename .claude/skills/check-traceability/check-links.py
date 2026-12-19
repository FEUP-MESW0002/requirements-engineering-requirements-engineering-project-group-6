#!/usr/bin/env python3
"""Read-only traceability check of the goal, scenario and requirement issues.

Reads every issue, with its sub-issue links, into one snapshot (one paginated
GraphQL query), then checks:

  Links     `Related scenario` lines name each other; "Refined by" and
            "Derives from" agree with the GitHub sub-issue links; a scenario's
            "Goal satisfied" agrees with its parent.
  Goal tree Each artefact sits under the right kind of parent; a goal's
            Refinement fits its open sub-goals and REQ-STK (leaf: none;
            AND/OR: at least two).
  Coverage  Every open goal has a scenario; every scenario names its goal.
  Sources   Every goal, scenario and requirement has a source (a scenario's
            is a `Source:` line in References), every requirement a
            "Derives from", and each elicitation ID in a source exists.
  Stale     `#N` references to missing or closed issues, `#N ID` pairs whose
            ID isn't #N's, and artefact IDs no open issue has.

Usage:
  check-links.py                 # whole-set mode (every open requirements issue)
  check-links.py <N> [<M> ...]   # single-issue mode (the findings that involve N, both ways)
  check-links.py --save-snapshot FILE   # only save the snapshot as JSON, with the UTC time read
  check-links.py --snapshot FILE [...]  # check a saved snapshot instead of reading GitHub

A saved snapshot holds every issue with its comments, so the other checks of a
full quality-check read the same state from it.

Prints one Markdown table row per finding: issue, field, rule, problem, fix.

Exit codes:
  0  Clean (no findings)
  1  One or more traceability findings
  2  Usage, GitHub API or snapshot file error
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any, NamedTuple

REQ_LABEL_PREFIXES = ("type:goal", "type:req-", "type:scenario")
SECTION_RE = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)
ISSUE_NUM_RE = re.compile(r"#(\d+)")
# A reference `#N`, not an HTML entity (`&#38;`), URL fragment or word#1.
REF_RE = re.compile(r"(?<![\w&/])#(\d+)\b")
ARTEFACT_ID = r"(?:G|SCN|TASK|BL)-\d+|REQ-[A-Z]+-\d+"
ARTEFACT_ID_RE = re.compile(rf"\b(?:{ARTEFACT_ID})\b")
REF_THEN_ID_RE = re.compile(rf"(?<![\w&/])#(\d+)[\s(]+({ARTEFACT_ID})\b")
ID_THEN_REF_RE = re.compile(rf"\b({ARTEFACT_ID})\s*\(#(\d+)\b")
SOURCE_ID_RE = re.compile(r"\b(F-I\d+-\d+|W-\d+|B\d+)\b")
# Words that show a reference to a closed issue or retired ID is deliberate.
ACK_RE = re.compile(
    r"\b(?:clos|merg|retir|supersed|replac|split|duplicat|former|reopen|renumber)", re.I
)
RELATED_SCENARIO_LINE_RE = re.compile(
    r"^\s*[-*]?\s*Related scenario\s*:\s*(.*)$", re.IGNORECASE
)
SCENARIO_SOURCE_RE = re.compile(r"^\s*[-*]?\s*Source\s*:(.*)$", re.IGNORECASE | re.MULTILINE)
UNDER_IT_RE = re.compile(r"\(under it[^)]*\)", re.IGNORECASE)
PARENS_RE = re.compile(r"\([^)]*\)")
NOT_SCANNED_FOR_LINKS = {"ID", "Changelog"}  # Changelog rows are history

PARENT_TYPES = {
    "goal": {"goal"},
    "req-stakeholder": {"goal"},
    "req-system": {"req-stakeholder"},
    "req-quality": {"req-stakeholder"},
    "scenario": {"goal"},
}
# A goal with its own Source is a stakeholder need, so these may derive from it (ADR 0009, decision 6).
NEED_PARENT_TYPES = {"req-system", "req-quality"}
PARENT_FIELD = {
    "goal": "sub-issue link",
    "req-stakeholder": "Derives from",
    "req-system": "Derives from",
    "req-quality": "Derives from",
    "scenario": "Goal satisfied",
}

R_TRACEABLE = "§16.3 Traceable, p. 300"
R_IDENT = "Tab. 18-1 Identifier, p. 341"
R_RELATED = "Scenario template, References (`Related scenario`); Tab. 11-2, pp. 172–173"
R_REFINED = "Goal template, Refined by"
R_DERIVES = "Requirement template, Derives from"
R_GOAL_SAT = "Scenario template, Goal satisfied"
R_REFINEMENT = "Goal template, Refinement"
R_ANDOR = "§7.3 AND/OR decomposition (n ≥ 2), p. 107"
R_COVERAGE = "Hint 11-3, p. 174; Fig. 18-6, p. 351"
R_SCN_GOAL = "Hint 11-3, p. 174"
R_SOURCE = f"{R_TRACEABLE}; Tab. 18-2 Source, p. 341"


class GhError(RuntimeError):
    """Raised when a gh CLI invocation fails unexpectedly."""


class Finding(NamedTuple):
    issue: int
    field: str
    rule: str
    problem: str
    fix: str
    involves: frozenset[int]  # every issue the finding is about, for single-issue mode


def run_gh(args: list[str]) -> str:
    proc = subprocess.run(["gh", *args], capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise GhError(f"gh {' '.join(args[:2])} failed: {proc.stderr.strip()}")
    return proc.stdout


def is_req_issue(issue: dict[str, Any]) -> bool:
    return any(l.startswith(REQ_LABEL_PREFIXES) for l in issue["labels"])


def issue_type(issue: dict[str, Any]) -> str | None:
    for label in issue["labels"]:
        if label.startswith("type:"):
            return label[len("type:"):]
    return None


def parent_allowed(itype: str, parent: dict[str, Any] | None) -> bool:
    """Whether `parent` may be the GitHub parent of an `itype` issue: PARENT_TYPES, or a stakeholder need."""
    ptype = issue_type(parent) if parent else None
    if ptype in PARENT_TYPES[itype]:
        return True
    return (itype in NEED_PARENT_TYPES and ptype == "goal"
            and bool(parse_sections(parent.get("body")).get("Source", "").strip()))


def is_open(issue: dict[str, Any] | None) -> bool:
    return bool(issue) and (issue.get("state") or "").upper() == "OPEN"


def parse_sections(body: str | None) -> dict[str, str]:
    text = (body or "").replace("\r\n", "\n")
    matches = list(SECTION_RE.finditer(text))
    sections: dict[str, str] = {}
    for idx, m in enumerate(matches):
        heading = m.group(1).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        value = text[start:end].strip()
        sections[heading] = "" if value == "_No response_" else value
    return sections


def unique_nums(text: str) -> list[int]:
    nums: list[int] = []
    for num_str in ISSUE_NUM_RE.findall(text):
        if int(num_str) not in nums:
            nums.append(int(num_str))
    return nums


def extract_related_scenarios(body: str | None) -> list[int]:
    nums: list[int] = []
    for line in parse_sections(body).get("References", "").splitlines():
        m = RELATED_SCENARIO_LINE_RE.match(line)
        if m:
            nums += [n for n in unique_nums(PARENS_RE.sub("", m.group(1))) if n not in nums]
    return nums


def extract_refined_by(body: str | None) -> list[int] | None:
    sections = parse_sections(body)
    if "Refined by" not in sections:
        return None
    return unique_nums(UNDER_IT_RE.sub("", sections["Refined by"]))


def extract_derives_from(body: str | None) -> list[int] | None:
    sections = parse_sections(body)
    if "Derives from" not in sections:
        return None
    return unique_nums(PARENS_RE.sub("", sections["Derives from"]))


def extract_goal_satisfied(body: str | None) -> list[int]:
    return unique_nums(PARENS_RE.sub("", parse_sections(body).get("Goal satisfied", "")))


def artefact_id(issue: dict[str, Any]) -> str | None:
    head = (issue.get("title") or "").split(":", 1)[0].strip()
    return head if re.fullmatch(ARTEFACT_ID, head) else None


def issue_label(issue: dict[str, Any] | None, num: int) -> str:
    if issue is None:
        return f"#{num}"
    aid = artefact_id(issue)
    return f"#{num} {aid}" if aid else f"#{num}"


# --- Reading ---------------------------------------------------------------

SNAPSHOT_QUERY = """
query($owner: String!, $name: String!, $endCursor: String) {
  repository(owner: $owner, name: $name) {
    issues(first: 50, after: $endCursor, states: [OPEN, CLOSED]) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number title state body
        labels(first: 30) { pageInfo { hasNextPage } nodes { name } }
        parent { number }
        subIssues(first: 100) { pageInfo { hasNextPage } nodes { number state } }
        comments(first: 100) { pageInfo { hasNextPage } nodes { author { login } createdAt body } }
      }
    }
  }
}
"""


def read_snapshot(repo: str | None) -> dict[int, dict[str, Any]]:
    """Every issue, open and closed, with its labels, parent and sub-issues."""
    if repo:
        owner, name = repo.split("/", 1)
    else:
        owner, name = "{owner}", "{repo}"  # gh fills these in from the clone
    out = run_gh([
        "api", "graphql", "--paginate", "--slurp",
        "-f", f"query={SNAPSHOT_QUERY}", "-F", f"owner={owner}", "-F", f"name={name}",
    ])
    snapshot: dict[int, dict[str, Any]] = {}
    for page in json.loads(out):
        for node in page["data"]["repository"]["issues"]["nodes"]:
            # A cut-off connection would make false findings: stop instead.
            cut = [k for k in ("labels", "subIssues", "comments")
                   if node[k]["pageInfo"]["hasNextPage"]]
            if cut:
                raise GhError(f"issue #{node['number']} has more {', '.join(cut)} "
                              "than the snapshot query reads; raise its first: limit")
            snapshot[node["number"]] = {
                "number": node["number"],
                "title": node["title"],
                "state": node["state"],
                "body": node["body"],
                "labels": [l["name"] for l in node["labels"]["nodes"]],
                "parent": (node.get("parent") or {}).get("number"),
                "subs": [(s["number"], s["state"]) for s in node["subIssues"]["nodes"]],
                "comments": [
                    {"author": (c.get("author") or {}).get("login"),
                     "createdAt": c["createdAt"], "body": c["body"]}
                    for c in node["comments"]["nodes"]
                ],
            }
    return snapshot


def save_snapshot(snap: dict[int, dict[str, Any]], path: Path, taken: str) -> None:
    data = {"taken": taken, "issues": [snap[n] for n in sorted(snap)]}
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def load_snapshot(path: Path) -> tuple[str, dict[int, dict[str, Any]]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    snap = {}
    for i in data["issues"]:
        snap[i["number"]] = {**i, "subs": [tuple(s) for s in i["subs"]]}
    return data["taken"], snap


def read_elicitation_ids(root: Path) -> set[str] | None:
    """IDs defined in the elicitation docs (00-ids.md), or None when they are missing."""
    src = root / "docs" / "11-requirements-elicitation"
    if not src.is_dir():
        return None
    ids: set[str] = set()
    patterns = [
        re.compile(r"^### (F-I\d+-\d+)", re.M),          # finding heading
        re.compile(r"^\| \*\*(F-I\d+-\d+)\*\*", re.M),      # findings-log row
        re.compile(r"^- \*\*(B\d+)\.\*\*", re.M),        # belief in 01-context.md
        re.compile(r"^\| (W-\d+) \|", re.M),             # workshop finding
    ]
    for path in src.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for pattern in patterns:
            ids.update(pattern.findall(text))
    return ids


# --- Checks ----------------------------------------------------------------


def check_all(
    snap: dict[int, dict[str, Any]], defined_ids: set[str] | None
) -> list[Finding]:
    findings: list[Finding] = []
    seen: set[tuple[Any, ...]] = set()

    def add(key: tuple[Any, ...], issue: int, field: str, rule: str,
            problem: str, fix: str, *others: int) -> None:
        if key not in seen:
            seen.add(key)
            findings.append(Finding(issue, field, rule, problem, fix,
                                    frozenset((issue, *others))))

    def lab(num: int) -> str:
        return issue_label(snap.get(num), num)

    open_ids: dict[str, int] = {}
    closed_ids: dict[str, int] = {}
    for i in snap.values():
        aid = artefact_id(i)
        if aid:
            (open_ids if is_open(i) else closed_ids).setdefault(aid, i["number"])

    reqs = sorted((i for i in snap.values() if is_open(i) and is_req_issue(i)),
                  key=lambda i: i["number"])
    scenarios = [i for i in reqs if issue_type(i) == "scenario"]

    for issue in reqs:
        num, body, itype = issue["number"], issue["body"], issue_type(issue)
        sections = parse_sections(body)
        open_subs = {n for n, state in issue["subs"] if state == "OPEN"}
        parent = issue["parent"]

        # Links: Related scenario, both ways.
        outgoing = extract_related_scenarios(body)
        for t in outgoing:
            target = snap.get(t)
            if t == num:
                add(("rel-self", num), num, "References", R_RELATED,
                    f"`Related scenario` names the scenario itself (#{num})",
                    "Remove the line")
            elif target is None:
                continue  # reported as a broken reference below
            elif not is_open(target):
                add(("rel-closed", num, t), num, "References", R_RELATED,
                    f"`Related scenario` names {lab(t)}, which is {target['state']}",
                    "Remove the line, or name the open scenario that replaced it", t)
            elif num not in extract_related_scenarios(target["body"]):
                add(("rel-back", num, t), t, "References", R_RELATED,
                    f"{lab(num)} names {lab(t)} as related, but {lab(t)} doesn't name {lab(num)} back",
                    f"Add `Related scenario: {lab(num)} …` to {lab(t)}'s References, "
                    f"or remove the line from {lab(num)}", num)

        # Links: Refined by vs open sub-issues.
        refined_by = extract_refined_by(body)
        if refined_by is not None:
            for s in sorted(open_subs - set(refined_by)):
                add(("ref-missing", num, s), num, "Refined by", R_REFINED,
                    f"open sub-issue {lab(s)} is missing from Refined by",
                    f"Add {lab(s)} to Refined by, or move the sub-issue link", s)
            for r in sorted(set(refined_by) - open_subs):
                if is_open(snap.get(r)):
                    add(("ref-extra", num, r), num, "Refined by", R_REFINED,
                        f"names {lab(r)}, which is not an open sub-issue of #{num}",
                        f"Make {lab(r)} a sub-issue of #{num}, or remove it from Refined by", r)

        # Links: Derives from vs parent.
        derives = extract_derives_from(body)
        if derives is not None:
            if parent is not None and parent not in derives:
                add(("der-missing", num, parent), num, "Derives from", R_DERIVES,
                    f"GitHub parent {lab(parent)} is missing from Derives from",
                    f"Name {lab(parent)} in Derives from, or move the sub-issue link", parent)
            for d in derives:
                if d != parent:
                    actual = f"parent is {lab(parent)}" if parent is not None else "no GitHub parent"
                    add(("der-mismatch", num, d), num, "Derives from", R_DERIVES,
                        f"names {lab(d)}, which disagrees with the sub-issue link ({actual})",
                        f"Make #{num} a sub-issue of {lab(d)}, or correct Derives from", d)
            if not derives and parent is None:
                add(("der-none", num), num, "Derives from", f"{R_TRACEABLE}; {R_DERIVES}",
                    "no Derives from and no GitHub parent: the requirement has no source artefact",
                    "Name the goal (REQ-STK) or the REQ-STK or goal with its own Source (REQ-SYS, REQ-QLT) it derives from, "
                    "and add it as a sub-issue there")

        # Links: Goal satisfied vs parent; coverage: every scenario names its goal.
        if itype == "scenario":
            goals = extract_goal_satisfied(body)
            if not goals and parent is None:
                add(("scn-nogoal", num), num, "Goal satisfied", R_SCN_GOAL,
                    "names no goal and has no GitHub parent",
                    "Name the goal it satisfies in Goal satisfied, and add it as a sub-issue of that goal")
            elif parent is not None and parent not in goals:
                add(("scn-parent", num, parent), num, "Goal satisfied", R_GOAL_SAT,
                    f"GitHub parent is {lab(parent)}, but Goal satisfied names "
                    f"{', '.join(lab(g) for g in goals) or 'nothing'}",
                    "Make Goal satisfied and the sub-issue link name the same goal", parent, *goals)
            elif parent is None:
                add(("scn-noparent", num), num, "Goal satisfied", R_GOAL_SAT,
                    f"names {', '.join(lab(g) for g in goals)}, but has no GitHub parent",
                    f"Add #{num} as a sub-issue of {lab(goals[0])}", *goals)

        # Goal tree: the parent is the right kind of artefact, and open.
        if parent is not None and itype in PARENT_TYPES:
            p = snap.get(parent)
            ptype = issue_type(p) if p else None
            if p is not None and not is_open(p):
                add(("tree-closed", num, parent), num, PARENT_FIELD[itype], R_TRACEABLE,
                    f"GitHub parent {lab(parent)} is {p['state']}",
                    "Move the sub-issue link to the open issue that replaced it", parent)
            elif not parent_allowed(itype, p):
                want = " or ".join(sorted(PARENT_TYPES[itype]))
                if itype in NEED_PARENT_TYPES:
                    want += " or a goal with its own Source"
                add(("tree-type", num, parent), num, PARENT_FIELD[itype],
                    R_DERIVES if itype.startswith("req-")
                    else R_GOAL_SAT if itype == "scenario" else R_REFINED,
                    f"a {itype} under {lab(parent)} (type:{ptype}); its parent should be a {want}",
                    f"Move #{num} under the {want} it refines", parent)

        # Goal tree: Refinement fits the open sub-goals and REQ-STK.
        if itype == "goal":
            refinement = sections.get("Refinement", "").strip().lower()
            kids = sorted(s for s in open_subs
                          if s in snap and issue_type(snap[s]) in ("goal", "req-stakeholder"))
            if refinement == "leaf" and kids:
                add(("tree-leaf", num), num, "Refinement", R_REFINEMENT,
                    f"Refinement is leaf, but it has open sub-goals or REQ-STK: "
                    f"{', '.join(lab(k) for k in kids)}",
                    "Set Refinement to AND or OR, or move the sub-issues", *kids)
            elif refinement in ("and", "or") and len(kids) < 2:
                add(("tree-andor", num), num, "Refinement", R_ANDOR,
                    f"Refinement is {refinement.upper()}, but it has "
                    f"{len(kids)} open sub-goal or REQ-STK"
                    f"{': ' + lab(kids[0]) if kids else ''}",
                    "Add a second sub-goal or REQ-STK, or set Refinement to leaf "
                    "(decompose-goal)", *kids)

            # Coverage: Hint 11-3, every goal is satisfied by some scenario.
            covering = [s["number"] for s in scenarios
                        if "status:rejected" not in s["labels"]
                        and (num in extract_goal_satisfied(s["body"]) or s["parent"] == num)]
            if not covering:
                add(("cov-goal", num), num, "(scenarios)", R_COVERAGE,
                    "no open scenario satisfies this goal",
                    "Write a scenario for it (write-scenario), or name it in an existing "
                    "scenario's Goal satisfied")

        # Sources: every goal, scenario and requirement has one, and its IDs exist.
        # A scenario keeps its source as a `Source:` line in References (Hint 11-3, p. 174).
        if itype == "scenario":
            field = "References"
            source = " ".join(m[1] for m in SCENARIO_SOURCE_RE.finditer(sections.get(field, "")))
        else:
            field = "Source"
            source = sections.get(field, "")
        if itype in PARENT_TYPES:
            if not source.strip():
                add(("src-none", num), num, field,
                    f"{R_SOURCE}; {R_SCN_GOAL}" if itype == "scenario" else R_SOURCE,
                    "no `Source:` line" if itype == "scenario" else "Source is empty",
                    "Name the elicitation IDs (00-ids.md), regulation, standard or team analysis it comes from"
                    + (" in a `- Source:` line" if itype == "scenario" else ""))
            elif defined_ids is not None:
                for sid in sorted(set(SOURCE_ID_RE.findall(source))):
                    if sid not in defined_ids:
                        add(("src-id", num, sid), num, field, f"{R_TRACEABLE}; 00-ids.md",
                            f"`{sid}` is defined nowhere in docs/11-requirements-elicitation/",
                            "Correct the ID, or cite the finding that replaced it")

        # Stale links: every `#N` and artefact ID outside ID and Changelog.
        own_id = artefact_id(issue)
        for heading, text in sections.items():
            if heading in NOT_SCANNED_FOR_LINKS:
                continue
            for line in text.splitlines():
                if RELATED_SCENARIO_LINE_RE.match(line):
                    continue  # Related scenario lines are checked above
                ack = bool(ACK_RE.search(line))
                for n in map(int, REF_RE.findall(line)):
                    target = snap.get(n)
                    if target is None:
                        add(("ref-broken", num, n), num, heading, f"{R_TRACEABLE}; {R_IDENT}",
                            f"names #{n}, which doesn't exist",
                            "Correct the issue number, or remove the reference")
                    elif not is_open(target) and not ack:
                        add(("ref-closed", num, n), num, heading, R_TRACEABLE,
                            f"names {lab(n)}, which is CLOSED",
                            "Name the open issue that replaced it, or say why the closed one is cited", n)
                ref_then_id = list(REF_THEN_ID_RE.finditer(line))
                pairs = [(int(m[1]), m[2]) for m in ref_then_id]
                # "#34 SCN-303 (#30 …": SCN-303 belongs to #34, not to #30.
                pairs += [(int(m[2]), m[1]) for m in ID_THEN_REF_RE.finditer(line)
                          if not any(r.start(2) == m.start(1) for r in ref_then_id)]
                for n, aid in pairs:
                    real = artefact_id(snap[n]) if n in snap else None
                    if real and real != aid and not ack:
                        add(("ref-id", num, n, aid), num, heading, f"{R_TRACEABLE}; {R_IDENT}",
                            f"names `#{n} {aid}`, but #{n} is {real}",
                            f"Correct it to `#{n} {real}`", n)
                paired_ids = {aid for _, aid in pairs}
                for aid in ARTEFACT_ID_RE.findall(line):
                    if aid == own_id or aid in paired_ids or aid in open_ids:
                        continue
                    if aid in closed_ids:
                        if not ack:
                            add(("id-closed", num, aid), num, heading, f"{R_TRACEABLE}; {R_IDENT}",
                                f"names `{aid}`, which only a closed issue has "
                                f"({lab(closed_ids[aid])})",
                                "Name the open artefact that replaced it, with its #N",
                                closed_ids[aid])
                    elif not ack:
                        add(("id-broken", num, aid), num, heading, f"{R_TRACEABLE}; {R_IDENT}",
                            f"names `{aid}`, which no issue has",
                            "Replace it with the `#N ID` of the artefact it means, or remove it")

    return sorted(findings, key=lambda f: f.issue)


# --- Output ----------------------------------------------------------------


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def print_findings(snap: dict[int, dict[str, Any]], findings: list[Finding]) -> None:
    print("| Issue | Field | Rule | Problem | Fix |")
    print("|---|---|---|---|---|")
    for f in findings:
        print("| " + " | ".join(cell(x) for x in (
            issue_label(snap.get(f.issue), f.issue), f.field, f.rule, f.problem, f.fix)) + " |")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Read-only traceability check of the goal, scenario and requirement issues."
    )
    parser.add_argument(
        "issues", nargs="*", type=int,
        help="Issue number(s) for single-issue mode: only findings that involve them. "
             "Omit for whole-set mode.",
    )
    parser.add_argument(
        "--repo", help="Target repository in OWNER/REPO format (defaults to current git clone)."
    )
    source = parser.add_mutually_exclusive_group()
    source.add_argument(
        "--snapshot", type=Path, metavar="FILE",
        help="Check this saved snapshot instead of reading GitHub.",
    )
    source.add_argument(
        "--save-snapshot", type=Path, metavar="FILE",
        help="Read GitHub, save the snapshot to FILE as JSON, and check nothing.",
    )
    args = parser.parse_args(argv)
    if args.repo and "/" not in args.repo:
        parser.error("--repo must be OWNER/REPO")
    if args.save_snapshot and args.issues:
        parser.error("--save-snapshot takes no issue numbers")

    try:
        if args.snapshot:
            taken, snap = load_snapshot(args.snapshot)
            print(f"Snapshot read {taken}.", file=sys.stderr)
        else:
            taken = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            snap = read_snapshot(args.repo)
    except GhError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Error: cannot read snapshot {args.snapshot}: {exc}", file=sys.stderr)
        return 2
    if args.save_snapshot:
        try:
            save_snapshot(snap, args.save_snapshot, taken)
        except OSError as exc:
            print(f"Error: cannot write snapshot {args.save_snapshot}: {exc}", file=sys.stderr)
            return 2
        print(f"Saved {len(snap)} issues to {args.save_snapshot}, read {taken}.")
        return 0
    for n in args.issues:
        if n not in snap:
            print(f"Error: issue #{n} not found", file=sys.stderr)
            return 2

    root = Path(__file__).resolve().parents[3]
    defined_ids = read_elicitation_ids(root)
    if defined_ids is None:
        print("Note: docs/11-requirements-elicitation/ not found; Source IDs not checked.",
              file=sys.stderr)

    findings = check_all(snap, defined_ids)
    if args.issues:
        wanted = set(args.issues)
        findings = [f for f in findings if f.involves & wanted]

    if findings:
        print_findings(snap, findings)
        print(f"\nFound {len(findings)} traceability finding(s).")
        return 1
    print("OK: no traceability findings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
