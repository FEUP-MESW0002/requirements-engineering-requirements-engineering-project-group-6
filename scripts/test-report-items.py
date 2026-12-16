"""Tests for report-items.py at its fill() seam, with synthetic issues and board data."""
from pathlib import Path
import importlib.util
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True  # importing report-items.py would otherwise leave scripts/__pycache__/

spec = importlib.util.spec_from_file_location(
    "report_items", Path(__file__).resolve().with_name("report-items.py"))
report_items = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report_items)
fill = report_items.fill
matrix = report_items.matrix
records = report_items.records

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

    def test_item_heading_has_the_anchor_github_gives_it(self):
        item = goal(42, "G-003")
        item["title"] = 'G-003: Students "new" to UPorto get help'
        self.assertIn('### G-003 — Students "new" to UPorto get help {#g-003--students-new-to-uporto-get-help ',
                      fill(SECTION, [item], OPTIONS))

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


def traced(number, iid, link=None, status="in-validation", refined_by=""):
    """An item titled `<iid>: T` (anchor `<iid lowercased>--t`) whose trace field points at issue `link`."""
    kind = {"G": "goal", "SCN": "scenario", "REQ-STK": "req-stakeholder", "REQ-SYS": "req-system",
            "REQ-QLT": "req-quality"}[iid.rsplit("-", 1)[0]]
    field = "Goal satisfied" if kind == "scenario" else "Derives from"
    body = f"### ID\n\n{iid}\n\n### {field}\n\n{f'#{link} X' if link else '_No response_'}\n\n"
    body += f"### Refined by\n\n{refined_by or '_No response_'}\n"
    return {"number": number, "url": f"https://example.org/issues/{number}", "title": f"{iid}: T",
            "labels": [f"type:{kind}", f"status:{status}"], "spec_section": "x", "body": body}


def rows(text):
    return [line for line in text.splitlines() if line.startswith("|")][2:]  # after the header and its rule


class Matrix(unittest.TestCase):
    def test_goal_traces_to_scenario_stakeholder_and_software_requirements(self):
        out = matrix([traced(1, "G-003"), traced(2, "SCN-001", 1), traced(3, "REQ-STK-001", 1),
                      traced(4, "REQ-SYS-001", 3), traced(5, "REQ-QLT-002", 3)])
        self.assertIn("| Goal | Scenarios | Stakeholder requirement | System and quality requirements |", out)
        self.assertEqual(rows(out), ["| [G-003](#g-003--t) | [SCN-001](#scn-001--t) | [REQ-STK-001](#req-stk-001--t) "
                                     "| [REQ-QLT-002](#req-qlt-002--t), [REQ-SYS-001](#req-sys-001--t) |"])

    def test_each_stakeholder_requirement_gets_a_row_sorted_by_id_and_the_goal_shows_once(self):
        out = matrix([traced(1, "G-003"), traced(2, "SCN-001", 1), traced(3, "REQ-STK-002", 1),
                      traced(4, "REQ-STK-001", 1), traced(5, "REQ-SYS-001", 3), traced(6, "G-001")])
        self.assertEqual(rows(out), [
            "| [G-001](#g-001--t) |  |  |  |",
            "| [G-003](#g-003--t) | [SCN-001](#scn-001--t) | [REQ-STK-001](#req-stk-001--t) |  |",
            "|  |  | [REQ-STK-002](#req-stk-002--t) | [REQ-SYS-001](#req-sys-001--t) |"])

    def test_a_sub_goal_names_the_goal_it_refines(self):
        out = matrix([traced(1, "G-001", refined_by="- #2 G-003: T (under it: #3 REQ-STK-001)\n- Some note"),
                      traced(2, "G-003"), traced(3, "REQ-STK-001", 2)])
        self.assertEqual(rows(out), [
            "| [G-001](#g-001--t) |  |  |  |",
            "| [G-003](#g-003--t), refines [G-001](#g-001--t) |  | [REQ-STK-001](#req-stk-001--t) |  |"])

    def test_rejected_items_are_left_out_and_items_whose_parent_is_missing_go_last(self):
        out = matrix([traced(1, "G-001", status="rejected"), traced(2, "REQ-STK-001", 1, status="rejected"),
                      traced(3, "REQ-SYS-001", 2), traced(4, "SCN-001", 1), traced(5, "REQ-STK-002"),
                      traced(6, "G-002")])
        self.assertNotIn("G-001", out)
        self.assertNotIn("REQ-STK-001", out)
        self.assertEqual(rows(out), [
            "| [G-002](#g-002--t) |  |  |  |",
            "| — | [SCN-001](#scn-001--t) | [REQ-STK-002](#req-stk-002--t) |  |",
            "|  |  | — | [REQ-SYS-001](#req-sys-001--t) |"])


class Records(unittest.TestCase):
    APPENDIX = "# Appendices\n\n## Interview records\n\n<!-- interview records -->\n"

    def transcript(self, root, folder, text):
        path = Path(root) / "docs" / "interviews" / folder / "03-transcript.md"
        path.parent.mkdir(parents=True)
        path.write_text(text)
        return path

    def test_each_record_replaces_the_marker_in_order_with_its_headings_two_levels_down(self):
        with tempfile.TemporaryDirectory() as root:
            paths = [self.transcript(root, "s1", "# Interview record: I1\n\n## Transcript\n\n**M1:** Hi #1\n"),
                     self.transcript(root, "s2", "# Interview record: I2\n")]
            out = records(self.APPENDIX, paths, root)
        self.assertNotIn("<!-- interview records -->", out)
        self.assertLess(out.index("### Interview record: I1"), out.index("### Interview record: I2"))
        self.assertIn("#### Transcript\n\n**M1:** Hi #1", out)
        self.assertTrue(out.startswith("# Appendices\n\n## Interview records\n"))

    def test_relative_links_point_to_the_file_in_the_repository_and_others_are_kept(self):
        with tempfile.TemporaryDirectory() as root:
            paths = [self.transcript(root, "s2", "# I2\n\nSet up with [the prompt](01-setup-prompt.md), "
                                     "revised after [the debrief](../s1/04-debrief.md#top). "
                                     "See [the course](https://example.org/a.md) and [below](#observers-record).\n")]
            out = records(self.APPENDIX, paths, root)
        blob = "https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main"
        self.assertIn(f"[the prompt]({blob}/docs/interviews/s2/01-setup-prompt.md)", out)
        self.assertIn(f"[the debrief]({blob}/docs/interviews/s1/04-debrief.md#top)", out)
        self.assertIn("[the course](https://example.org/a.md)", out)
        self.assertIn("[below](#observers-record)", out)

    def test_marker_must_appear_once(self):
        for text in ["# Appendices\n", self.APPENDIX * 2]:
            with self.assertRaises(ValueError):
                records(text, [], "/")


if __name__ == "__main__":
    unittest.main()
