#!/usr/bin/env python3
"""Read-only traceability link checker for requirements issues.

Checks:
  1. Reciprocal `Related scenario` lines in `### References`.
  2. Agreement between `### Refined by` / `### Derives from` body fields and
     GitHub sub-issue links.

Usage:
  check-links.py                 # whole-repo mode (all open requirements issues)
  check-links.py <N> [<M> ...]   # single-issue mode (checks each issue in both directions)

Exit codes:
  0  Clean (no findings)
  1  One or more traceability findings
  2  Usage or GitHub API error
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import re
import subprocess
import sys
from typing import Any

REQ_LABEL_PREFIXES = ("type:goal", "type:req-", "type:scenario")
SECTION_RE = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)
ISSUE_NUM_RE = re.compile(r"#(\d+)")
RELATED_SCENARIO_LINE_RE = re.compile(
    r"^\s*[-*]?\s*Related scenario\s*:\s*(.*)$", re.IGNORECASE
)
UNDER_IT_RE = re.compile(r"\(under it[^)]*\)", re.IGNORECASE)
PARENS_RE = re.compile(r"\([^)]*\)")


class GhError(RuntimeError):
    """Raised when a gh CLI invocation fails unexpectedly."""


def run_gh(args: list[str], allow_404: bool = False) -> tuple[int, str, str]:
    proc = subprocess.run(
        ["gh", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        if allow_404 and ("404" in proc.stderr or "Not Found" in proc.stderr):
            return proc.returncode, proc.stdout, proc.stderr
        raise GhError(f"gh {' '.join(args)} failed: {proc.stderr.strip()}")
    return proc.returncode, proc.stdout, proc.stderr


def is_req_issue(issue: dict[str, Any]) -> bool:
    labels = [
        l["name"] if isinstance(l, dict) else str(l)
        for l in issue.get("labels", [])
    ]
    return any(l.startswith(REQ_LABEL_PREFIXES) for l in labels)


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


def extract_related_scenarios(body: str | None) -> list[int]:
    sections = parse_sections(body)
    refs = sections.get("References", "")
    nums: list[int] = []
    for line in refs.splitlines():
        m = RELATED_SCENARIO_LINE_RE.match(line)
        if not m:
            continue
        cleaned = PARENS_RE.sub("", m.group(1))
        for num_str in ISSUE_NUM_RE.findall(cleaned):
            n = int(num_str)
            if n not in nums:
                nums.append(n)
    return nums


def extract_refined_by(body: str | None) -> list[int] | None:
    sections = parse_sections(body)
    if "Refined by" not in sections:
        return None
    cleaned = UNDER_IT_RE.sub("", sections["Refined by"])
    nums: list[int] = []
    for num_str in ISSUE_NUM_RE.findall(cleaned):
        n = int(num_str)
        if n not in nums:
            nums.append(n)
    return nums


def extract_derives_from(body: str | None) -> list[int] | None:
    sections = parse_sections(body)
    if "Derives from" not in sections:
        return None
    cleaned = PARENS_RE.sub("", sections["Derives from"])
    nums: list[int] = []
    for num_str in ISSUE_NUM_RE.findall(cleaned):
        n = int(num_str)
        if n not in nums:
            nums.append(n)
    return nums


def issue_label(issue: dict[str, Any]) -> str:
    title = (issue.get("title") or "").strip()
    short_id = title.split(":", 1)[0].strip() if ":" in title else title
    return f"#{issue['number']} {short_id}" if short_id else f"#{issue['number']}"


class GitHubReader:
    """Cached, strictly read-only GitHub reader built on the gh CLI."""

    def __init__(self, repo: str | None = None) -> None:
        self.repo = repo
        self._issues: dict[int, dict[str, Any]] = {}
        self._parents: dict[int, int | None] = {}
        self._sub_issues: dict[int, list[dict[str, Any]]] = {}

    def _repo_prefix(self) -> str:
        return f"repos/{self.repo}" if self.repo else "repos/{owner}/{repo}"

    def _repo_flags(self) -> list[str]:
        return ["--repo", self.repo] if self.repo else []

    def list_open_issues(self, label: str | None = None) -> list[dict[str, Any]]:
        args = [
            "issue",
            "list",
            "--state",
            "open",
            "--limit",
            "500",
            "--json",
            "number,title,state,labels,body",
            *self._repo_flags(),
        ]
        if label:
            args.extend(["--label", label])
        _, out, _ = run_gh(args)
        issues = json.loads(out)
        for issue in issues:
            self._issues[issue["number"]] = issue
        return issues

    def get_issue(self, number: int) -> dict[str, Any]:
        if number not in self._issues:
            _, out, _ = run_gh(
                [
                    "issue",
                    "view",
                    str(number),
                    "--json",
                    "number,title,state,labels,body",
                    *self._repo_flags(),
                ]
            )
            self._issues[number] = json.loads(out)
        return self._issues[number]

    def get_parent(self, number: int) -> int | None:
        if number not in self._parents:
            code, out, _ = run_gh(
                ["api", f"{self._repo_prefix()}/issues/{number}/parent"],
                allow_404=True,
            )
            if code != 0 or not out.strip():
                self._parents[number] = None
            else:
                data = json.loads(out)
                self._parents[number] = data.get("number")
        return self._parents[number]

    def get_sub_issues(self, number: int) -> list[dict[str, Any]]:
        if number not in self._sub_issues:
            _, out, _ = run_gh(
                [
                    "api",
                    "--paginate",
                    f"{self._repo_prefix()}/issues/{number}/sub_issues",
                ]
            )
            text = out.strip()
            if not text:
                self._sub_issues[number] = []
            else:
                # --paginate can concatenate multiple JSON arrays across pages.
                decoder = json.JSONDecoder()
                pos = 0
                items: list[dict[str, Any]] = []
                while pos < len(text):
                    while pos < len(text) and text[pos].isspace():
                        pos += 1
                    if pos >= len(text):
                        break
                    chunk, pos = decoder.raw_decode(text, pos)
                    if isinstance(chunk, list):
                        items.extend(chunk)
                self._sub_issues[number] = items
        return self._sub_issues[number]


def check_related_scenarios_for_issue(
    reader: GitHubReader,
    issue: dict[str, Any],
    all_open_scenarios: list[dict[str, Any]],
    findings: list[str],
    seen: set[tuple[str, ...]],
) -> None:
    num = issue["number"]
    tag = issue_label(issue)

    # Outgoing: every Related scenario on this issue must name this issue back.
    outgoing = extract_related_scenarios(issue.get("body"))
    for target_num in outgoing:
        if target_num == num:
            key = ("related-self", str(num))
            if key not in seen:
                seen.add(key)
                findings.append(
                    f"{tag}: Related scenario — lists itself (#{num})"
                )
            continue
        target = reader.get_issue(target_num)
        target_tag = issue_label(target)
        if (target.get("state") or "").upper() != "OPEN":
            key = ("related-closed", str(num), str(target_num))
            if key not in seen:
                seen.add(key)
                findings.append(
                    f"{tag}: Related scenario -> {target_tag} — target issue is {target.get('state')}, not OPEN"
                )
            continue
        back_refs = extract_related_scenarios(target.get("body"))
        if num not in back_refs:
            key = ("related-missing-back", str(num), str(target_num))
            if key not in seen:
                seen.add(key)
                findings.append(
                    f"{tag}: Related scenario -> {target_tag} — missing reciprocal `Related scenario: #{num}` line on {target_tag}"
                )

    # Incoming: any other open scenario naming this issue must be named back here.
    for other in all_open_scenarios:
        other_num = other["number"]
        if other_num == num:
            continue
        other_refs = extract_related_scenarios(other.get("body"))
        if num in other_refs and other_num not in outgoing:
            other_tag = issue_label(other)
            key = ("related-missing-back", str(other_num), str(num))
            if key not in seen:
                seen.add(key)
                findings.append(
                    f"{other_tag}: Related scenario -> {tag} — missing reciprocal `Related scenario: #{other_num}` line on {tag}"
                )


def check_refined_by_for_issue(
    reader: GitHubReader,
    issue: dict[str, Any],
    findings: list[str],
    seen: set[tuple[str, ...]],
) -> None:
    refined_by = extract_refined_by(issue.get("body"))
    if refined_by is None:
        return
    num = issue["number"]
    tag = issue_label(issue)
    open_subs = [
        s for s in reader.get_sub_issues(num)
        if (s.get("state") or "").lower() == "open"
    ]
    open_sub_nums = {s["number"] for s in open_subs}

    for sub_num in sorted(open_sub_nums - set(refined_by)):
        key = ("refined-missing-sub", str(num), str(sub_num))
        if key not in seen:
            seen.add(key)
            findings.append(
                f"{tag}: Refined by — open sub-issue #{sub_num} is missing from Refined by"
            )

    for ref_num in sorted(set(refined_by) - open_sub_nums):
        ref_issue = reader.get_issue(ref_num)
        if (ref_issue.get("state") or "").upper() == "CLOSED":
            continue
        key = ("refined-extra", str(num), str(ref_num))
        if key not in seen:
            seen.add(key)
            findings.append(
                f"{tag}: Refined by — names #{ref_num}, which is not an open sub-issue of #{num}"
            )


def check_derives_from_for_issue(
    reader: GitHubReader,
    issue: dict[str, Any],
    findings: list[str],
    seen: set[tuple[str, ...]],
) -> None:
    derives_from = extract_derives_from(issue.get("body"))
    if derives_from is None:
        return
    num = issue["number"]
    tag = issue_label(issue)
    parent_num = reader.get_parent(num)

    if parent_num is not None and parent_num not in derives_from:
        key = ("derives-missing-parent", str(num), str(parent_num))
        if key not in seen:
            seen.add(key)
            findings.append(
                f"{tag}: Derives from — GitHub parent #{parent_num} is missing from Derives from"
            )

    for d_num in derives_from:
        if d_num != parent_num:
            actual = f"parent is #{parent_num}" if parent_num is not None else "no GitHub parent"
            key = ("derives-mismatch", str(num), str(d_num))
            if key not in seen:
                seen.add(key)
                findings.append(
                    f"{tag}: Derives from — names #{d_num}, which disagrees with GitHub sub-issue link ({actual})"
                )


def run_whole_repo(reader: GitHubReader) -> list[str]:
    all_open = reader.list_open_issues()
    req_issues = [i for i in all_open if is_req_issue(i)]
    open_scenarios = [
        i for i in req_issues
        if any(
            (l["name"] if isinstance(l, dict) else str(l)) == "type:scenario"
            for l in i.get("labels", [])
        )
    ]

    refined_targets = [
        i["number"] for i in req_issues
        if extract_refined_by(i.get("body")) is not None
    ]
    derives_targets = [
        i["number"] for i in req_issues
        if extract_derives_from(i.get("body")) is not None
    ]

    with ThreadPoolExecutor(max_workers=8) as pool:
        sub_futs = [pool.submit(reader.get_sub_issues, n) for n in refined_targets]
        par_futs = [pool.submit(reader.get_parent, n) for n in derives_targets]
        for fut in sub_futs + par_futs:
            fut.result()

    findings: list[str] = []
    seen: set[tuple[str, ...]] = set()

    for issue in sorted(req_issues, key=lambda i: i["number"]):
        check_related_scenarios_for_issue(reader, issue, open_scenarios, findings, seen)
        check_refined_by_for_issue(reader, issue, findings, seen)
        check_derives_from_for_issue(reader, issue, findings, seen)

    return findings


def run_single_issues(reader: GitHubReader, issue_numbers: list[int]) -> list[str]:
    open_scenarios = reader.list_open_issues(label="type:scenario")
    findings: list[str] = []
    seen: set[tuple[str, ...]] = set()

    for num in issue_numbers:
        issue = reader.get_issue(num)
        check_related_scenarios_for_issue(reader, issue, open_scenarios, findings, seen)
        check_refined_by_for_issue(reader, issue, findings, seen)
        check_derives_from_for_issue(reader, issue, findings, seen)

        # Check upward: if this issue has a GitHub parent with Refined by,
        # verify the parent's Refined by lists this open issue.
        parent_num = reader.get_parent(num)
        if parent_num is not None and (issue.get("state") or "").upper() == "OPEN":
            parent_issue = reader.get_issue(parent_num)
            parent_refined = extract_refined_by(parent_issue.get("body"))
            if parent_refined is not None and num not in parent_refined:
                key = ("refined-missing-sub", str(parent_num), str(num))
                if key not in seen:
                    seen.add(key)
                    findings.append(
                        f"{issue_label(parent_issue)}: Refined by — open sub-issue #{num} is missing from Refined by"
                    )

        # Check downward: for every open sub-issue with Derives from,
        # verify it names this issue.
        for sub in reader.get_sub_issues(num):
            if (sub.get("state") or "").lower() != "open":
                continue
            sub_issue = reader.get_issue(sub["number"])
            check_derives_from_for_issue(reader, sub_issue, findings, seen)

    return findings


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Read-only check of Related scenario reciprocity and "
            "Refined by / Derives from agreement with GitHub sub-issue links."
        )
    )
    parser.add_argument(
        "issues",
        nargs="*",
        type=int,
        help="Issue number(s) to check in single-issue mode. Omit for whole-repo mode.",
    )
    parser.add_argument(
        "--repo",
        help="Target repository in OWNER/REPO format (defaults to current git clone).",
    )
    args = parser.parse_args(argv)

    reader = GitHubReader(repo=args.repo)
    try:
        if args.issues:
            findings = run_single_issues(reader, args.issues)
        else:
            findings = run_whole_repo(reader)
    except GhError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if findings:
        for line in findings:
            print(line)
        print(f"\nFound {len(findings)} traceability link finding(s).")
        return 1

    print("OK: no traceability link findings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
