#!/usr/bin/env python3
"""Offline self-check of check-links.py on a hand-made snapshot. Run: python3 test_check_links.py"""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("check_links", Path(__file__).with_name("check-links.py"))
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)


def issue(num, title, itype, body, parent=None, subs=(), state="OPEN", labels=()):
    return {"number": num, "title": title, "state": state, "body": body,
            "labels": [f"type:{itype}", *labels], "parent": parent,
            "subs": [(n, "OPEN") for n in subs]}


def body(**fields):
    return "\n\n".join(f"### {k.replace('_', ' ')}\n\n{v}" for k, v in fields.items())


snap = {i["number"]: i for i in [
    # Goal: AND with one REQ-STK, Refined by misses #3.
    issue(1, "G-001: Root", "goal",
          body(Refinement="AND", Source="B1", Refined_by="- #2 REQ-STK-001"), subs=(2, 3)),
    issue(2, "REQ-STK-001: Need", "req-stakeholder",
          body(Derives_from="#1", Source="F-I9-99", Statement="See #4 SCN-009 and REQ-STK-301"),
          parent=1),
    # Scenario under #1 whose Goal satisfied names #5 instead; names #6 as related, one way.
    issue(3, "SCN-001: Main", "scenario",
          body(Goal_satisfied="#5 G-002", References="- Related scenario: #6 SCN-002 x\n- Replaces #7 SCN-301"),
          parent=1),
    issue(4, "SCN-004: Other", "scenario", body(Goal_satisfied="#5", References="- Source: W-01"), parent=5),
    issue(5, "G-002: Covered", "goal", body(Refinement="leaf", Source="", Refined_by=""), subs=(4,)),
    issue(6, "SCN-002: Alt", "scenario", body(Goal_satisfied="#5", References=""), parent=5),
    issue(7, "SCN-301: Old", "scenario", body(), state="CLOSED"),
    # REQ-SYS straight under a goal, and a requirement with no source artefact.
    issue(8, "REQ-SYS-001: Do", "req-system", body(Derives_from="#5", Source="W-01"), parent=5),
    issue(10, "G-003: Uncovered", "goal", body(Refinement="leaf", Source="B1"), subs=(11,)),
    # A goal with its own Source is a stakeholder need, so a requirement may derive from it
    # (decision 6, docs/grilling/2026-12-19-29148-only-requirements.md).
    issue(11, "REQ-QLT-002: Fast", "req-quality", body(Derives_from="#10", Source="B1"), parent=10),
    issue(9, "REQ-QLT-001: Well", "req-quality", body(Derives_from="", Source="B1, see #999")),
]}
findings = cl.check_all(snap, defined_ids={"B1", "W-01"})
got = {(f.issue, f.problem.split(",")[0]) for f in findings}


def has(issue_num, words):
    assert any(i == issue_num and words in p for i, p in got), (issue_num, words, sorted(got))


has(1, "open sub-issue #3 SCN-001 is missing from Refined by")
has(1, "Refinement is AND")
has(10, "no open scenario satisfies this goal")
has(2, "`F-I9-99` is defined nowhere")
has(2, "names `#4 SCN-009`")             # wrong ID for #4
has(2, "names `REQ-STK-301`")            # stale ID
has(3, "GitHub parent is #1 G-001")      # Goal satisfied disagrees with parent
has(6, "#3 SCN-001 names #6 SCN-002 as related")
has(5, "Source is empty")
has(8, "a req-system under #5 G-002")   # #5 has no Source of its own
assert not any(i == 11 and "under" in p for i, p in got), "#10 G-003 has its own Source"
has(9, "no Derives from and no GitHub parent")
has(9, "names #999")
has(6, "no `Source:` line")
assert not any(i == 4 and "Source" in p for i, p in got), "#4 has a Source line"
assert not any(i == 3 and "#7" in p for i, p in got), "a 'Replaces' line may cite a closed issue"
assert not any(i in (1, 5) and "satisfies" in p for i, p in got), "#1 and #5 have scenarios"

# Single-issue mode keeps the findings that involve the issue, both ways.
about_6 = {f.issue for f in findings if f.involves & {6}}
assert about_6 == {6}, about_6
print(f"OK: {len(findings)} findings, all expected")

# A saved snapshot gives the same findings as the snapshot it came from.
import tempfile
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "snap.json"
    cl.save_snapshot(snap, path, "2026-12-04 12:00 UTC")
    taken, loaded = cl.load_snapshot(path)
    assert taken == "2026-12-04 12:00 UTC", taken
    assert loaded == snap, "round trip changed the snapshot"
    assert cl.check_all(loaded, defined_ids={"B1", "W-01"}) == findings
print("OK: saved snapshot round-trips")

# A scenario under the wrong kind of parent cites the Goal satisfied rule.
wrong = {
    2: issue(2, "REQ-STK-001: Need", "req-stakeholder", body(Source="B1")),
    3: issue(3, "SCN-001: Main", "scenario", body(Goal_satisfied="#2", References="- Source: B1"), parent=2),
}
rules = {f.rule for f in cl.check_all(wrong, defined_ids={"B1"}) if "a scenario under" in f.problem}
assert rules == {cl.R_GOAL_SAT}, rules
print("OK: scenario parent kind cites Goal satisfied")

# A connection cut off at its first: limit stops the read instead of making false findings.
import json
conn = lambda more: {"pageInfo": {"hasNextPage": more}, "nodes": []}
node = {"number": 1, "title": "G-001: Root", "state": "OPEN", "body": "", "parent": None,
        "labels": conn(False), "subIssues": conn(True), "comments": conn(False)}
cl.run_gh = lambda args: json.dumps([{"data": {"repository": {"issues": {"nodes": [node]}}}}])
try:
    cl.read_snapshot("o/r")
    raise AssertionError("a cut-off subIssues connection was read silently")
except cl.GhError as exc:
    assert "subIssues" in str(exc), exc
print("OK: cut-off connection stops the read")

# A snapshot that cannot be written exits 2, not 1.
cl.read_snapshot = lambda repo: snap
assert cl.main(["--save-snapshot", "/nonexistent-dir/snap.json"]) == 2
print("OK: snapshot write error exits 2")
