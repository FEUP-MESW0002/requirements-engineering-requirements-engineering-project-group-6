"""Tests for sync-issues.py through its command line, fed a fixture in place of `gh issue list`.

Run: python3 -m unittest scripts/test_sync_issues.py
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("sync-issues.py")


def issue(number, title, labels, state="OPEN", body="Body.", parent=None, subs=(), updated="2026-11-20T10:00:00Z"):
    return {
        "number": number, "title": title, "state": state, "body": body, "updatedAt": updated,
        "labels": [{"name": n} for n in labels],
        "parent": {"number": parent} if parent else None,
        "subIssues": {"nodes": [{"number": s} for s in subs], "totalCount": len(subs)},
    }


ISSUES = [
    issue(54, "G-001: Students get help", ["type:goal", "status:proposed"], subs=[42]),
    issue(42, "G-003: Timely help", ["type:goal"], parent=54, subs=[43], body="Line one.\n\n- a | b\n"),
    issue(43, "SCN-001: A student gets help", ["type:scenario"], parent=42),
    issue(72, "REQ-SYS-013: Filter requests", ["type:req-system", "status:rejected"], state="CLOSED"),
    issue(31, "REQ-STK-003: Reach helpers", ["type:req-stakeholder"]),
    issue(26, "TASK-201: Derive goals", ["type:task"]),  # not a goal, scenario or requirement
]


class SyncIssues(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.docs = Path(self.tmp.name)
        (self.docs / "goals").mkdir()
        (self.docs / "goals" / "G-1-help.md").write_text(":id: G-1\n:issues: 42, 57\n")
        (self.docs / "goals" / "G-2-other.md").write_text(":id: G-2\n:issues: 31\n")

    def tearDown(self):
        self.tmp.cleanup()

    def sync(self, issues):
        fixture = self.docs.parent / f"{self.docs.name}.json"
        fixture.write_text(json.dumps(issues))
        try:
            out = subprocess.run([sys.executable, SCRIPT, "--json", fixture, "--docs", self.docs],
                                 capture_output=True, text=True, check=True).stdout
        finally:
            fixture.unlink()
        return out

    def mirror(self):
        return {p.name: p.read_text() for p in sorted((self.docs / "issues").glob("*.md"))}

    def test_copies_every_goal_scenario_and_requirement_closed_ones_included(self):
        self.sync(ISSUES)
        self.assertEqual(set(self.mirror()), {"31.md", "42.md", "43.md", "54.md", "72.md"})
        copy = self.mirror()["42.md"]
        for row in ["| Number | #42 |", "| Title | G-003: Timely help |", "| State | OPEN |",
                    "| Labels | type:goal |", "| Parent issue | #54 |", "| Sub-issues | #43 |",
                    "| Last update | 2026-11-20T10:00:00Z |"]:
            self.assertIn(row, copy)
        self.assertTrue(copy.endswith("Line one.\n\n- a | b\n"), "the body is copied unchanged")
        self.assertIn("| State | CLOSED |", self.mirror()["72.md"])

    def test_second_run_without_changes_changes_nothing_and_lists_nothing(self):
        self.sync(ISSUES)
        before = self.mirror()
        out = self.sync(ISSUES)
        self.assertEqual(self.mirror(), before)
        self.assertNotIn("G-1-help.md", out)
        self.assertNotIn("G-2-other.md", out)

    def test_lists_the_artefacts_that_cite_a_changed_issue(self):
        self.sync(ISSUES)
        changed = [dict(i, body="New body.", updatedAt="2026-11-25T09:00:00Z") if i["number"] == 42 else i
                   for i in ISSUES]
        out = self.sync(changed)
        self.assertIn("goals/G-1-help.md", out)
        self.assertNotIn("G-2-other.md", out)
        self.assertTrue(self.mirror()["42.md"].endswith("New body.\n"))

    def test_an_issue_that_leaves_the_mirror_counts_as_changed(self):
        self.sync(ISSUES)
        out = self.sync([i for i in ISSUES if i["number"] != 31])
        self.assertNotIn("31.md", self.mirror())
        self.assertIn("goals/G-2-other.md", out)


if __name__ == "__main__":
    unittest.main()
