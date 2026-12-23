"""Tests for report-items.py, mostly at its fill() seam, with synthetic issues and board data."""
from pathlib import Path
import importlib.util
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True  # importing report-items.py would otherwise leave scripts/__pycache__/

spec = importlib.util.spec_from_file_location(
    "report_items", Path(__file__).resolve().with_name("report-items.py"))
report_items = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report_items)
fill = report_items.fill
records = report_items.records
definitions = report_items.definitions
evidence = report_items.evidence


def matrix(items, lookup, wiki_commit=None):
    """The matrix of `items`, graded by `lookup` as the build grades them."""
    graded = [i for i in items if report_items.status(i) != "rejected"]
    return report_items.matrix(items, evidence(graded, lookup)[0], wiki_commit)


AI, ROLE, REAL, TEAM = "AI-simulated stakeholder", "Role-played stakeholder", "Real stakeholder", "Team"

# A copy of the wiki's workshop page at commit 365e89f.
PAGE = (Path(__file__).resolve().parent / "fixtures/workshop-1.md").read_text()


def edited(*changes):
    """The fixture page with each (old, new) text replaced once."""
    page = PAGE
    for old, new in changes:
        assert old in page, old
        page = page.replace(old, new, 1)
    return page


WORKSHOP = report_items.workshop(PAGE)[0]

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


def scenario(number, sid):
    return {
        "number": number,
        "url": f"https://example.org/issues/{number}",
        "title": f"{sid}: Seeker asks for help",
        "labels": ["type:scenario", "status:draft"],
        "spec_section": OPTIONS[1],
        "body": f"### ID\n\n{sid}\n\n### Goal satisfied\n\n#42 G-003\n\n### Narrative\n\nA seeker asks.\n\n"
                "### Pre-Conditions / Triggers\n\nLogged in.\n\n### Steps (optional)\n\n1. Ask.\n\n"
                "### Post-Conditions\n\nHelp offered.\n\n### References\n\n- F-I1-01\n",
    }


class Fill(unittest.TestCase):
    def test_item_is_one_paragraph_with_its_linked_id_and_statement(self):
        out = fill(SECTION, [goal(42, "G-003")], OPTIONS)
        goals, rest = out.split("## Scenarios")
        self.assertIn("Hand-written prose.", goals)
        self.assertIn("\n\n**[G-003](https://example.org/issues/42){#g-003}** Students get help.\n", goals)
        for text in ["Help arrives.", "W-01", "approved", "[#42]", "#### ", "### G-003"]:
            self.assertNotIn(text, goals)
        self.assertNotIn("G-003", rest)
        self.assertNotIn("<!-- items:", out)
        self.assertNotIn("Changelog", out)

    def test_a_scenarios_statement_is_its_title(self):
        out = fill(SECTION, [scenario(7, "SCN-001")], OPTIONS)
        self.assertIn("**[SCN-001](https://example.org/issues/7){#scn-001}** Seeker asks for help\n", out)
        self.assertNotIn("A seeker asks.", out)

    def test_id_comes_from_the_title(self):
        item = goal(54, "G-001")
        item["body"] = item["body"].replace("### ID\n\nG-001", "### ID\n\n001")  # as on issue #54
        self.assertIn("**[G-001](https://example.org/issues/54){#g-001}**", fill(SECTION, [item], OPTIONS))

    def test_items_in_a_subsection_are_sorted_by_id(self):
        out = fill(SECTION, [requirement(10, "REQ-SYS-001"), requirement(9, "REQ-QLT-002"),
                             requirement(8, "REQ-SYS-000")], OPTIONS)
        ids = re.findall(r"\[(REQ-[A-Z]+-\d+)\]", out)
        self.assertEqual(ids, ["REQ-QLT-002", "REQ-SYS-000", "REQ-SYS-001"])


class Show(unittest.TestCase):
    def marker_output(self, show, items):
        return fill(SECTION.replace("SRS: Functions -->", f"SRS: Functions | show:{show} -->"), items, OPTIONS)

    def test_show_renders_exactly_those_parts_in_parts_order(self):
        out = self.marker_output(" source, rationale", [requirement(10, "REQ-SYS-001")])
        self.assertIn("**[REQ-SYS-001](https://example.org/issues/10){#req-sys-001}**\n\n"
                      "**Rationale**\n\nSeekers wait.\n\n**Source**\n\n- W-16\n", out)
        self.assertNotIn("The system shall notify.", out)

    def test_show_all_renders_every_part(self):
        item = requirement(10, "REQ-SYS-001")
        self.assertIn(report_items.render(item, set(report_items.PARTS)).rstrip("\n"), self.marker_output(" all", [item]))

    def test_a_key_the_type_lacks_is_skipped(self):
        out = self.marker_output(" narrative, statement", [requirement(10, "REQ-SYS-001")])
        self.assertIn("{#req-sys-001}** The system shall notify.", out)
        self.assertNotIn("Narrative", out)

    def test_an_empty_show_fails_naming_the_marker(self):
        for show in ["", " ", " , "]:
            with self.assertRaises(ValueError) as caught:
                self.marker_output(show, [])
            self.assertIn("SRS: Functions | show:", str(caught.exception))

    def test_an_unknown_key_fails_naming_it_and_printing_the_key_table(self):
        with self.assertRaises(ValueError) as caught:
            self.marker_output(" statement, nonsense", [])
        self.assertIn("nonsense", str(caught.exception))
        self.assertIn("Acceptance Criteria", str(caught.exception))

    def test_all_with_other_parts_fails_saying_all_stands_alone(self):
        with self.assertRaises(ValueError) as caught:
            self.marker_output(" all, criteria", [])
        self.assertIn("`all` must stand alone", str(caught.exception))
        self.assertNotIn("unknown", str(caught.exception))

    def test_parts_prints_the_key_table(self):
        out = subprocess.run([sys.executable, spec.origin, "--parts"], check=True, capture_output=True,
                             text=True).stdout
        for key in report_items.PARTS:
            self.assertIn(key, out)
        for text in ["A requirement's Rationale.", "Success Criteria / KPIs", "Pre-Conditions / Triggers",
                     "type:req-system"]:
            self.assertIn(text, out)


class Render(unittest.TestCase):
    """Every part, as a marker showing them all will render them (ticket 02)."""
    def test_every_part_of_a_goal_in_parts_order(self):
        self.assertEqual(report_items.render(goal(42, "G-003"), set(report_items.PARTS)),
                         "**[G-003](https://example.org/issues/42){#g-003}** *Students get help* Students get help.\n\n"
                         "**Status:** approved\n\n**Success criteria**\n\n- Help arrives.\n\n"
                         "**Source**\n\n- W-01\n")

    def test_every_part_of_a_requirement_in_parts_order(self):
        self.assertEqual(report_items.render(requirement(10, "REQ-SYS-001"), set(report_items.PARTS)),
                         "**[REQ-SYS-001](https://example.org/issues/10){#req-sys-001}** *Notify the seeker* "
                         "The system shall notify.\n\n**Status:** in-validation\n\n"
                         "**Acceptance criteria**\n\n- Notified in 1 min.\n\n**Rationale**\n\nSeekers wait.\n\n"
                         "**Source**\n\n- W-16\n")

    def test_every_part_of_a_scenario_in_parts_order(self):
        self.assertEqual(report_items.render(scenario(7, "SCN-001"), set(report_items.PARTS)),
                         "**[SCN-001](https://example.org/issues/7){#scn-001}** Seeker asks for help\n\n"
                         "**Status:** draft\n\n**Source**\n\n- F-I1-01\n\n**Narrative**\n\nA seeker asks.\n\n"
                         "**Pre-conditions / triggers**\n\nLogged in.\n\n**Post-conditions**\n\nHelp offered.\n\n"
                         "**Steps**\n\n1. Ask.\n\n**Goal satisfied**\n\n#42 G-003\n")

    def test_an_empty_field_is_left_out(self):
        item = requirement(10, "REQ-SYS-001")
        item["body"] = item["body"].replace("Seekers wait.", "_No response_")
        out = report_items.render(item, {"rationale", "source"})
        self.assertEqual(out, "**[REQ-SYS-001](https://example.org/issues/10){#req-sys-001}**\n\n"
                              "**Source**\n\n- W-16\n")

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


def traced(number, iid, link=None, status="in-validation", refined_by="", source="", rationale=""):
    """An item titled `<iid>: T` (anchor `<iid lowercased>`) whose trace field points at issue `link`."""
    kind = {"G": "goal", "SCN": "scenario", "REQ-STK": "req-stakeholder", "REQ-SYS": "req-system",
            "REQ-QLT": "req-quality"}[iid.rsplit("-", 1)[0]]
    field = "Goal satisfied" if kind == "scenario" else "Derives from"
    body = f"### ID\n\n{iid}\n\n### {field}\n\n{f'#{link} X' if link else '_No response_'}\n\n"
    body += f"### Refined by\n\n{refined_by or '_No response_'}\n\n"
    body += f"### {'References' if kind == 'scenario' else 'Source'}\n\n{source or '_No response_'}\n\n"
    body += f"### Rationale\n\n{rationale or '_No response_'}\n"
    return {"number": number, "url": f"https://example.org/issues/{number}", "title": f"{iid}: T",
            "labels": [f"type:{kind}", f"status:{status}"], "spec_section": "x", "body": body}


def rows(text):
    return [line for line in text.splitlines() if line.startswith("|")][2:]  # after the header and its rule


class Matrix(unittest.TestCase):
    def test_goal_traces_to_scenario_stakeholder_and_software_requirements(self):
        out = matrix([traced(1, "G-003"), traced(2, "SCN-001", 1), traced(3, "REQ-STK-001", 1),
                      traced(4, "REQ-SYS-001", 3), traced(5, "REQ-QLT-002", 3)], lookup)
        self.assertIn("| Goal | Scenarios | Stakeholder requirement | System and quality requirements | Evidence |",
                      out)
        self.assertEqual(rows(out), ["| [G-003](#g-003) | [SCN-001](#scn-001) | [REQ-STK-001](#req-stk-001) "
                                     "| [REQ-QLT-002](#req-qlt-002), [REQ-SYS-001](#req-sys-001) "
                                     "| G-003: team, assumption; SCN-001: team, assumption; "
                                     "REQ-STK-001: team, assumption; REQ-QLT-002: team, assumption; "
                                     "REQ-SYS-001: team, assumption |"])

    def test_each_stakeholder_requirement_gets_a_row_sorted_by_id_and_the_goal_shows_once(self):
        out = matrix([traced(1, "G-003"), traced(2, "SCN-001", 1), traced(3, "REQ-STK-002", 1),
                      traced(4, "REQ-STK-001", 1), traced(5, "REQ-SYS-001", 3), traced(6, "G-001")], lookup)
        self.assertEqual(rows(out), [
            "| [G-001](#g-001) |  |  |  | G-001: team, assumption |",
            "| [G-003](#g-003) | [SCN-001](#scn-001) | [REQ-STK-001](#req-stk-001) |  "
            "| G-003: team, assumption; SCN-001: team, assumption; REQ-STK-001: team, assumption |",
            "|  |  | [REQ-STK-002](#req-stk-002) | [REQ-SYS-001](#req-sys-001) "
            "| REQ-STK-002: team, assumption; REQ-SYS-001: team, assumption |"])

    def test_a_sub_goal_names_the_goal_it_refines(self):
        out = matrix([traced(1, "G-001", refined_by="- #2 G-003: T (under it: #3 REQ-STK-001)\n- Some note"),
                      traced(2, "G-003"), traced(3, "REQ-STK-001", 2)], lookup)
        self.assertEqual(rows(out), [
            "| [G-001](#g-001) |  |  |  | G-001: team, assumption |",
            "| [G-003](#g-003), refines [G-001](#g-001) |  | [REQ-STK-001](#req-stk-001) |  "
            "| G-003: team, assumption; REQ-STK-001: team, assumption |"])

    def test_a_software_requirement_deriving_from_a_goal_sits_in_its_row_with_no_stakeholder_requirement(self):
        out = matrix([traced(1, "G-001"), traced(2, "REQ-STK-001", 1), traced(3, "REQ-QLT-001", 1)], lookup)
        self.assertEqual(rows(out), [
            "| [G-001](#g-001) |  | [REQ-STK-001](#req-stk-001) |  "
            "| G-001: team, assumption; REQ-STK-001: team, assumption |",
            "|  |  | — | [REQ-QLT-001](#req-qlt-001) | REQ-QLT-001: team, assumption |"])

    def test_rejected_items_are_left_out_and_items_whose_parent_is_missing_go_last(self):
        out = matrix([traced(1, "G-001", status="rejected"), traced(2, "REQ-STK-001", 1, status="rejected"),
                      traced(3, "REQ-SYS-001", 2), traced(4, "SCN-001", 1), traced(5, "REQ-STK-002"),
                      traced(6, "G-002")], lookup)
        self.assertNotIn("G-001", out)
        self.assertNotIn("REQ-STK-001", out)
        self.assertEqual(rows(out), [
            "| [G-002](#g-002) |  |  |  | G-002: team, assumption |",
            "| — | [SCN-001](#scn-001) | [REQ-STK-002](#req-stk-002) |  "
            "| SCN-001: team, assumption; REQ-STK-002: team, assumption |",
            "|  |  | — | [REQ-SYS-001](#req-sys-001) | REQ-SYS-001: team, assumption |"])

    def test_evidence_is_graded_from_the_cited_ids(self):
        out = matrix([traced(1, "G-001", source="- W-08: Priority (R9)\n- Team decision, 4 Dec 2026: half")],
                     lookup)
        self.assertEqual(rows(out), ["| [G-001](#g-001) |  |  |  | G-001: role-played, stated; value: team |"])

    def test_a_legend_under_the_matrix_defines_every_value_of_both_axes(self):
        out = matrix([traced(1, "G-001")], lookup)
        legend = out[out.rindex("|"):]
        for value, label, meaning in report_items.ORIGINS + report_items.CERTAINTIES:
            self.assertIn(f"**{label}** ({value}): {meaning}", legend)
        self.assertLess(legend.index("**real**"), legend.index("**team**"))
        self.assertIn("value: team", legend)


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


LOG = """### Findings log

| Finding and category | Persona + message / excerpt | Implication | How to validate | Validation status |
|---|---|---|---|---|
| **F-I12-01** Help is a favour. **Open question** (B3, B5) | I1-M7 | x | y | open |
| **F-I12-02** Vague scope wastes time. **Need** (B3) | I2-M17 | x | y | open |
| **F-I12-03** Availability varies. **Constraint** (B1, B3) | I2-M7 | x | y | rejected |
| **F-I12-04** Trust depends on risk. **Constraint** (B2) | I1-M7 | x | y | confirmed (R1) |
| **F-I12-05** WhatsApp. **Open question** (B2) | I1-M17 | x | y | confirmed (R1) |
| **F-I12-06** Uncovered students. **Need** (B1) | I2-M27 | x | y | |
| **F-I12-07** Confirmed by nobody. **Need** (B1) | I2-M27 | x | y | confirmed |
"""
TIAGO = """### F-I3-01

#### Finding

Help is unpaid.

#### Category

Open question (B3, B4)

#### Validation status

open

### F-I3-02

#### Finding

Rooms come through friends.

#### Category

Need (B1)

#### Validation status

open
"""
CONTEXT = "- **B1.** Enough students need help (A)\n- **B3.** Peers help as favours (A)\n"


class Definitions(unittest.TestCase):
    def lookup(self, workshop=None):
        with tempfile.TemporaryDirectory() as root:
            elic = Path(root) / "docs/11-requirements-elicitation"
            (elic / "04-interviews/s3-tiago").mkdir(parents=True)
            (elic / "05-synthesis.md").write_text(LOG)
            (elic / "04-interviews/s3-tiago/05-synthesis.md").write_text(TIAGO)
            (elic / "01-context.md").write_text(CONTEXT)
            return definitions(root, workshop or WORKSHOP)

    def test_an_open_finding_from_the_interviews_is_ai_simulated_and_stated(self):
        lookup, _ = self.lookup()
        self.assertEqual(lookup("F-I12-02"), (AI, "Stated"))
        self.assertEqual(lookup("F-I3-02"), (AI, "Stated"))

    def test_an_open_question_finding_stays_an_open_question_even_when_confirmed(self):
        lookup, _ = self.lookup()
        self.assertEqual(lookup("F-I12-01"), (AI, "Open question"))
        self.assertEqual(lookup("F-I3-01"), (AI, "Open question"))
        self.assertEqual(lookup("F-I12-05"), (REAL, "Open question"))

    def test_a_confirmed_finding_takes_its_confirmers_origin(self):
        self.assertEqual(self.lookup()[0]("F-I12-04"), (REAL, "Confirmed"))  # R1, the FEUP student (generic)
        r1_role_played = report_items.workshop(edited(("- **Origin:** Real\n", "- **Origin:** Role-played\n")))[0]
        self.assertEqual(self.lookup(r1_role_played)[0]("F-I12-04"), (ROLE, "Confirmed"))

    def test_a_rejected_finding_is_rejected(self):
        self.assertEqual(self.lookup()[0]("F-I12-03"), (AI, "Rejected"))

    def test_missing_status_or_confirmer_grades_stated_and_warns(self):
        lookup, warnings = self.lookup()
        self.assertEqual(lookup("F-I12-06"), (AI, "Stated"))
        self.assertEqual(lookup("F-I12-07"), (AI, "Stated"))
        self.assertTrue(any("F-I12-06" in w for w in warnings))
        self.assertTrue(any("F-I12-07" in w for w in warnings))
        self.assertFalse(any("F-I12-02" in w for w in warnings))

    def test_a_belief_is_a_team_assumption(self):
        self.assertEqual(self.lookup()[0]("B3"), (TEAM, "Assumption"))

    def test_an_id_defined_nowhere_has_no_grade(self):
        lookup, _ = self.lookup()
        for cid in ["F-I12-99", "B9"]:
            self.assertIsNone(lookup(cid))

    def test_the_axes_values_in_order(self):
        self.assertEqual([o[0] for o in report_items.ORIGINS],
                         [REAL, "Regulation", "Standard", ROLE, AI, TEAM])
        self.assertEqual([c[0] for c in report_items.CERTAINTIES],
                         ["Confirmed", "Stated", "Open question", "Assumption", "Rejected"])

    def test_the_repositorys_findings_and_beliefs_all_parse(self):
        lookup, warnings = definitions(Path(__file__).resolve().parent.parent, WORKSHOP)
        self.assertEqual(warnings, [])
        for fid in [f"F-I12-0{n}" for n in range(1, 7)] + [f"F-I3-0{n}" for n in range(1, 6)]:
            self.assertEqual(lookup(fid)[0], AI, fid)
        self.assertEqual(lookup("F-I12-01"), (AI, "Open question"))
        self.assertEqual(lookup("B5"), (TEAM, "Assumption"))

    def test_workshop_ids_grade_from_the_wiki(self):
        lookup, _ = self.lookup()
        for cid in ["R5", "W-08", "Obs ~09:53"]:
            self.assertEqual(lookup(cid), (ROLE, "Stated"))
        self.assertEqual(lookup("Obs"), (TEAM, "Stated"))


GRADES = {"F-I12-02": (AI, "Stated"), "F-I12-01": (AI, "Open question"), "F-I12-04": (REAL, "Confirmed"),
          "F-I12-03": (AI, "Rejected"), "B1": (TEAM, "Assumption"), "B3": (TEAM, "Assumption")}


def lookup(cid):
    return GRADES.get(cid) or WORKSHOP(cid)


def graded(*items):
    grades, warnings = evidence(list(items), lookup)
    return {n: report_items.evidence_text(g) for n, g in grades.items()}, warnings


class Evidence(unittest.TestCase):
    def test_a_belief_grades_as_an_assumption(self):
        self.assertEqual(graded(traced(1, "G-001", source="- B1: Enough students need help"))[0][1],
                         "team, assumption")

    def test_text_after_an_id_does_not_change_the_grade(self):
        grades, _ = graded(traced(1, "G-001", source="- F-I12-02: Vague scope (Need, B3)"),
                           traced(2, "G-002", source="- F-I12-02 (I2-M17)"),
                           traced(3, "G-003", source="- F-I12-02: Vague scope (open question, R4)"))
        self.assertEqual(set(grades.values()), {"AI-simulated, stated"})

    def test_citations_combine_into_the_strongest_origin_then_the_most_settled_certainty(self):
        grades, _ = graded(traced(1, "G-001", source="- F-I12-01: Help\n- W-08: Priority (R9)\n- B1"),
                           traced(2, "G-002", source="- F-I12-01, F-I12-02, B1"),
                           traced(3, "G-003", source="- Source: W-12, F-I12-04"))
        self.assertEqual(grades, {1: "role-played, stated", 2: "AI-simulated, stated", 3: "real, confirmed"})

    def test_regulation_standard_and_team_analysis(self):
        grades, _ = graded(traced(1, "G-001", source="- GDPR Art. 17\n- B1"),
                           traced(2, "REQ-QLT-001", source="- Standard: OWASP ASVS V2.1.1", rationale="Why."),
                           traced(3, "REQ-SYS-001", source="- Team analysis, no elicitation evidence",
                                  rationale="Why."))
        self.assertEqual(grades, {1: "regulation, stated", 2: "standard, stated", 3: "team, assumption"})

    def test_an_item_citing_only_its_parents_takes_the_strongest_parents_value(self):
        grades, _ = graded(traced(1, "REQ-STK-001", source="- W-08"), traced(2, "REQ-STK-002", source="- B1"),
                           traced(3, "REQ-SYS-001", link="1, #2", source="- #1 REQ-STK-001: Text\n- REQ-STK-002 (#2)"),
                           traced(4, "REQ-SYS-002", link=2, source="- #1 REQ-STK-001"),
                           traced(5, "REQ-SYS-003", link=2, rationale="Why."))
        self.assertEqual(grades[3], "role-played, stated")
        self.assertEqual(grades[4], "team, assumption")  # #1 is not its parent
        self.assertEqual(grades[5], "team, assumption")  # an empty Source cites no parent

    def test_a_team_decision_line_adds_value_team(self):
        grades, _ = graded(traced(1, "REQ-SYS-001", source="- W-16 (Obs ~09:55)\n- Team decision, 4 Dec 2026 "
                                  "(value not validated with stakeholders): half of the time (#33 REQ-SYS-003)"))
        self.assertEqual(grades[1], "role-played, open question; value: team")  # W-16 is an open question

    def test_an_id_defined_nowhere_fails_listing_each(self):
        with self.assertRaises(ValueError) as caught:
            graded(traced(1, "G-001", source="- F-I12-99: Typo\n- B9"), traced(2, "G-002", source="- B1"))
        self.assertIn("#1 G-001 cites F-I12-99", str(caught.exception))
        self.assertIn("#1 G-001 cites B9", str(caught.exception))
        self.assertNotIn("G-002", str(caught.exception))

    def test_warns_on_a_rejected_finding_and_on_team_or_standard_with_no_rationale(self):
        _, warnings = graded(traced(1, "REQ-STK-001", source="- F-I12-03\n- W-08"),
                             traced(2, "REQ-SYS-001", source="- Standard: arc42 §10"),
                             traced(3, "REQ-SYS-002", source="- B1"),
                             traced(4, "REQ-SYS-003", source="- B1", rationale="Why."),
                             traced(5, "SCN-001", source="- B1"),
                             traced(6, "REQ-SYS-004", source="- W-08"))
        text = "\n".join(warnings)
        self.assertIn("#1 REQ-STK-001 cites rejected F-I12-03", text)
        self.assertIn("#2 REQ-SYS-001", text)
        self.assertIn("#3 REQ-SYS-002", text)
        for quiet in ["REQ-SYS-003", "SCN-001", "REQ-SYS-004"]:
            self.assertNotIn(quiet, text)

    def test_an_obs_with_no_time_or_speaker_grades_as_team_and_warns(self):
        grades, warnings = graded(traced(1, "G-001", source="- Obs"), traced(2, "G-002", source="- Obs ~09:53"))
        self.assertEqual(grades, {1: "team, stated", 2: "role-played, stated"})
        self.assertIn("#1 G-001", "\n".join(warnings))

    def test_an_obs_citing_a_speaker_resolves_on_the_wiki(self):
        grades, warnings = graded(traced(1, "G-001", source="- Obs, generic student: Asked about scope"),
                                  traced(2, "G-002", source="- Obs, seeker"))
        self.assertEqual(grades, {1: "real, stated", 2: "team, stated"})  # three notes are the seeker's

    def test_a_source_line_with_no_gradable_citation_warns(self):
        grades, warnings = graded(traced(1, "G-001", source="- Stakeholder: AEFEUP\n- W-08"),
                                  traced(2, "G-002", source="- OWASP ASVS V2.1.1"),
                                  traced(3, "REQ-STK-001", source="- W-08"),
                                  traced(4, "REQ-SYS-001", link=3, source="- #3 REQ-STK-001: Text"),
                                  traced(5, "REQ-SYS-002", link=3, rationale="Why.", source="- Team decision: 2 hours"),
                                  traced(6, "REQ-SYS-003", link=3, rationale="Why.", source="- #1 G-001"))
        self.assertEqual(grades[1], "role-played, stated")
        text = "\n".join(warnings)
        self.assertIn("#1 G-001 has a `Stakeholder:` Source line, which is not a Source", text)
        self.assertIn("#2 G-002 Source cites nothing gradable, so graded as Team, Assumption", text)
        self.assertIn("#6 REQ-SYS-003 Source cites nothing gradable", text)  # #1 is not its parent
        for quiet in ["REQ-STK-001", "REQ-SYS-001", "REQ-SYS-002"]:
            self.assertNotIn(quiet, text)


def from_wiki(page=PAGE):
    """The grade of each cited ID by the page's lookup, and the warnings once they are looked up."""
    lookup, warnings, out_of_scope = report_items.workshop(page)
    return lookup, warnings, out_of_scope


class Workshop(unittest.TestCase):
    def test_an_r_takes_its_origin_bullet(self):
        lookup, warnings, _ = from_wiki()
        self.assertEqual(lookup("R1"), (REAL, "Stated"))
        self.assertEqual(lookup("R9"), (ROLE, "Stated"))
        self.assertIsNone(lookup("R13"))
        self.assertEqual(warnings, [])

    def test_an_r_without_origin_is_role_played_and_warns(self):
        lookup, warnings, _ = from_wiki(edited(("- **Origin:** Real\n", "")))
        self.assertEqual(lookup("R1"), (ROLE, "Stated"))
        self.assertIn("R1", "\n".join(warnings))

    def test_an_obs_takes_its_origin_from_its_speaker(self):
        lookup, warnings, _ = from_wiki(edited(("~09:43, AEFEUP", "~09:43, Pedro")))
        self.assertEqual(lookup("Obs ~09:41"), (REAL, "Stated"))  # the generic student
        self.assertEqual(lookup("Obs ~09:53"), (ROLE, "Stated"))  # the seeker
        self.assertEqual(lookup("Obs, provider overall"), (ROLE, "Stated"))
        self.assertEqual(lookup("Obs ~09:43"), (TEAM, "Stated"))  # a team member
        self.assertEqual(warnings, [])

    def test_an_obs_that_does_not_resolve_is_team_and_warns(self):
        lookup, warnings, _ = from_wiki()
        for cid in ["Obs ~09:45", "Obs ~09:46", "Obs ~10:07", "Obs ~11:00", "Obs, nobody"]:
            self.assertEqual(lookup(cid), (TEAM, "Stated"), cid)
            self.assertIn(cid, "\n".join(warnings))

    def test_a_w_takes_the_strongest_origin_of_what_it_cites_or_team(self):
        lookup, _, _ = from_wiki()
        self.assertEqual(lookup("W-02")[0], ROLE)  # R4; Obs ~09:53
        self.assertEqual(lookup("W-01")[0], REAL)  # R1; Alef's broad commentary
        self.assertEqual(lookup("W-12")[0], TEAM)  # Absent from R1–R12; noted on review of the record
        self.assertEqual(lookup("W-11")[0], TEAM)  # Obs ~09:45, which has no speaker
        self.assertIsNone(lookup("W-17"))

    def test_a_w_is_confirmed_only_with_read_back_evidence(self):
        lookup, warnings, _ = from_wiki()
        self.assertEqual(lookup("W-08"), (ROLE, "Stated"))
        self.assertIn("W-08", "\n".join(warnings))
        self.assertEqual(lookup("W-09"), (ROLE, "Open question"))
        page = edited(("| R9; Obs, provider overall | Confirmed |  |", "| R9; Obs, provider overall | Confirmed | Obs ~10:07 |"),
                      ("provider why | R5, R10; Obs ~10:00 | Confirmed |  |", "provider why | R5, R10; Obs ~10:00 | Confirmed | Obs ~10:07 |"))
        lookup, warnings, _ = from_wiki(page)
        self.assertEqual(lookup("W-08"), (ROLE, "Confirmed"))
        self.assertNotIn("W-08", "\n".join(warnings))
        self.assertEqual(lookup("W-04"), (ROLE, "Open question"))  # an open question, though marked Confirmed
        self.assertEqual(lookup("W-01"), (REAL, "Assumption"))

    def test_rejected_and_out_of_scope_ws(self):
        lookup, _, out_of_scope = from_wiki(edited(("| R7; Obs ~10:02 | Confirmed |", "| R7; Obs ~10:02 | Rejected |")))
        self.assertEqual(lookup("W-06"), (ROLE, "Rejected"))
        self.assertEqual(out_of_scope, {"W-13", "W-14"})
        grades, warnings = evidence([traced(1, "G-001", source="- W-13"), traced(2, "G-002", source="- W-06"),
                                     traced(3, "G-003", source="- W-02")], lookup, out_of_scope)
        text = "\n".join(warnings)
        self.assertIn("#1 G-001 cites out-of-scope W-13", text)
        self.assertIn("#2 G-002 cites rejected W-06", text)
        self.assertNotIn("G-003", text)

    def test_a_changed_page_format_fails(self):
        for old, new in [("| Source (record #) |", "| Source |"), ("### Observer's record", "### Notes"),
                         ("- **Stakeholder:** AEFEUP\n", ""), ("| R2 | Confirmed |", "| R2 | Maybe |"),
                         ("| W-13 | Out of scope |", "| W-13 | Out of range |"), ("### R", "#### R")]:
            with self.subTest(old), self.assertRaises(ValueError):
                report_items.workshop(edited((old, new)))

    def test_req_sys_006_is_role_played_stated_until_w_08_names_read_back_evidence(self):
        req = traced(1, "REQ-SYS-006", source="- W-08: Requesting help has priority over advertising availability")
        lookup, _, out = from_wiki()
        self.assertEqual(report_items.evidence_text(evidence([req], lookup, out)[0][1]), "role-played, stated")
        lookup, _, out = from_wiki(edited(("| R9; Obs, provider overall | Confirmed |  |",
                                           "| R9; Obs, provider overall | Confirmed | Obs ~10:07 |")))
        self.assertEqual(report_items.evidence_text(evidence([req], lookup, out)[0][1]), "role-played, confirmed")

    def test_the_matrix_names_the_wiki_commit_it_graded_against(self):
        out = matrix([traced(1, "G-001")], from_wiki()[0], wiki_commit="365e89fdb337174dfc0da660f9f699e3e7e38c6b")
        self.assertIn("[`365e89f`](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering"
                      "-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation/"
                      "365e89fdb337174dfc0da660f9f699e3e7e38c6b)", out[out.rindex("|"):])


class Fetch(unittest.TestCase):
    """fetch() on the shapes GitHub's REST API returns, by the endpoint each comes from."""
    URL = f"{report_items.REPOSITORY}/issues/"

    def fetch(self, fields):
        def placed(number, value):
            return {"content": {"html_url": f"{self.URL}{number}"}, "fields": [{"id": 7, "value": value}]}

        def issue(number, label, **more):
            return {"number": number, "title": f"Item {number}", "body": "Text", "labels": [{"name": label}],
                    "html_url": f"{self.URL}{number}", **more}

        replies = {
            "fields": fields,
            "items": [placed(1, {"name": {"raw": "StRS: Mission, goals & objectives",
                                          "html": "StRS: Mission, goals &amp; objectives"}}),
                      placed(2, None), {"content": {"title": "A draft"}, "fields": [{"id": 7, "value": None}]}],
            "issues": [issue(1, "type:goal"), issue(2, "type:scenario", body=None), issue(3, "type:req-system"),
                       issue(4, "type:goal", pull_request={}), issue(5, "documentation")]}
        with mock.patch.object(report_items, "gh", lambda path: replies[path.split("?")[0].rsplit("/", 1)[1]]):
            return report_items.fetch()

    def test_the_open_items_get_their_spec_section(self):
        options, items = self.fetch([{"id": 1, "name": "Title"}, {"id": 7, "name": "Spec Section", "options": [
            {"name": {"raw": "StRS: Mission, goals & objectives", "html": "StRS: Mission, goals &amp; objectives"}}]}])
        self.assertEqual(options, ["StRS: Mission, goals & objectives"])
        # A pull request, which the issues endpoint also lists, and an issue of another type are left out.
        self.assertEqual([(i["number"], i["spec_section"]) for i in items],
                         [(1, "StRS: Mission, goals & objectives"), (2, None), (3, None)])
        self.assertEqual(items[0]["labels"], ["type:goal"])
        self.assertEqual(items[0]["url"], f"{self.URL}1")
        self.assertEqual(items[1]["body"], "")

    def test_a_board_without_the_field_has_no_options(self):
        self.assertEqual(self.fetch([{"id": 1, "name": "Title"}]), ([], []))


if __name__ == "__main__":
    unittest.main()
