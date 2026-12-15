"""Tests for report-items.py at its fill() seam, with synthetic issues and board data."""
from pathlib import Path
import importlib.util
import sys
import unittest

sys.dont_write_bytecode = True  # importing report-items.py would otherwise leave scripts/__pycache__/

spec = importlib.util.spec_from_file_location(
    "report_items", Path(__file__).resolve().with_name("report-items.py"))
report_items = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report_items)
fill = report_items.fill

OPTIONS = ["StRS: Mission, goals & objectives", "StRS: Operational scenarios", "SRS: Functions"]
SECTION = """# Part I

## Goals

Hand-written prose.

<!-- items: StRS: Mission, goals & objectives -->

## Scenarios

<!-- items: StRS: Operational scenarios -->

## Functions

<!-- items: SRS: Functions -->
"""


def goal(number, gid, section=OPTIONS[0], status="approved"):
    return {
        "number": number,
        "url": f"https://example.org/issues/{number}",
        "title": f"{gid}: Students get help",
        "labels": ["type:goal", f"status:{status}"],
        "spec_section": section,
        "body": f"### ID\n\n{gid}\n\n### Goal Statement\n\nStudents get help.\n\n"
                "### Refinement\n\nleaf\n\n### Source\n\n- W-01\n\n"
                "### Success Criteria / KPIs\n\n- Help arrives.\n\n"
                "### Changelog\n\n| v0.1 | Created |\n",
    }


def requirement(number, rid, section="SRS: Functions"):
    return {
        "number": number,
        "url": f"https://example.org/issues/{number}",
        "title": f"{rid}: Notify the seeker",
        "labels": ["type:req-system", "status:in-validation"],
        "spec_section": section,
        "body": f"### ID\n\n{rid}\n\n### Statement\n\nThe system shall notify.\n\n"
                "### Rationale\n\nSeekers wait.\n\n### Source\n\n- W-16\n\n"
                "### Acceptance Criteria\n\n- Notified in 1 min.\n\n"
                "### Wiki Link\n\n_No response_\n",
    }


class Fill(unittest.TestCase):
    def test_item_is_rendered_under_its_spec_section(self):
        out = fill(SECTION, [goal(42, "G-003")], OPTIONS)
        goals, rest = out.split("## Scenarios")
        self.assertIn("Hand-written prose.", goals)
        self.assertIn("### G-003 — Students get help", goals)
        for text in ["Students get help.", "Help arrives.", "W-01", "approved",
                     "https://example.org/issues/42"]:
            self.assertIn(text, goals)
        self.assertNotIn("G-003", rest)
        self.assertNotIn("<!-- items:", out)
        self.assertNotIn("Changelog", out)

    def test_id_comes_from_the_title(self):
        item = goal(54, "G-001")
        item["body"] = item["body"].replace("### ID\n\nG-001", "### ID\n\n001")  # as on issue #54
        self.assertIn("### G-001 — Students get help", fill(SECTION, [item], OPTIONS))

    def test_items_in_a_subsection_are_sorted_by_id(self):
        out = fill(SECTION, [requirement(10, "REQ-SYS-001"), requirement(9, "REQ-QLT-002"),
                             requirement(8, "REQ-SYS-000")], OPTIONS)
        ids = [line.split()[1] for line in out.splitlines() if line.startswith("### REQ-")]
        self.assertEqual(ids, ["REQ-QLT-002", "REQ-SYS-000", "REQ-SYS-001"])

    def test_items_without_spec_section_fail_listing_each(self):
        with self.assertRaises(ValueError) as caught:
            fill(SECTION, [goal(1, "G-001", section=None), requirement(2, "REQ-SYS-002", section=None),
                           goal(3, "G-003")], OPTIONS)
        message = str(caught.exception)
        self.assertIn("#1 G-001", message)
        self.assertIn("#2 REQ-SYS-002", message)
        self.assertNotIn("G-003", message)

    def test_rejected_items_are_left_out_even_without_spec_section(self):
        out = fill(SECTION, [goal(1, "G-001", status="rejected"),
                             goal(2, "G-002", section=None, status="rejected")], OPTIONS)
        self.assertNotIn("G-00", out)

    def test_markers_must_match_the_options_in_order(self):
        missing = SECTION.replace("<!-- items: SRS: Functions -->", "")
        swapped = OPTIONS[1], OPTIONS[0], OPTIONS[2]
        unknown = SECTION.replace("SRS: Functions -->", "SRS: Fun -->")
        for text, options in [(missing, OPTIONS), (SECTION, swapped), (unknown, OPTIONS)]:
            with self.assertRaises(ValueError):
                fill(text, [], options)

    def test_same_input_gives_same_output(self):
        items = [goal(42, "G-003"), requirement(10, "REQ-SYS-001"), requirement(9, "REQ-QLT-002")]
        self.assertEqual(fill(SECTION, items, OPTIONS), fill(SECTION, items[::-1], OPTIONS))


if __name__ == "__main__":
    unittest.main()
