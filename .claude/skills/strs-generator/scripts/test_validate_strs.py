#!/usr/bin/env python3
"""Tests for validate_strs.py at its public check() / main() seam."""

from pathlib import Path
import re
import tempfile
import unittest

import validate_strs

TEMPLATE_PATH = (
    Path(__file__).resolve().parent.parent / "references" / "strs-template.md"
)


def build_valid_strs_from_template() -> str:
    """Extract the template markdown and fill every placeholder with valid content."""
    raw = TEMPLATE_PATH.read_text(encoding="utf-8")
    match = re.search(r"```markdown\n(.*?)\n```", raw, re.DOTALL)
    assert match is not None, "Expected a ```markdown fenced template block"
    doc = match.group(1)

    replacements = {
        "{System Title}": "UPorto Peer Help Platform",
        "{document_id}": "STRS-001",
        "{version}": "0.1",
        "{status}": "Draft",
        "{date}": "2026-12-15",
        "{authors}": "Group 6",
        "{changes}": "Initial StRS draft",
        "{ISO/IEC/IEEE 29148:2018 §9.4.2 (p. 61) — organization/community motivation and how the proposed system contributes to objectives. Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md}": (
            "University of Porto students need a trustworthy way to arrange voluntary help "
            "with practical everyday tasks across faculties."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.3 (p. 61) — domain name, range of included activities and out-of-scope external entities, and system scope/assumptions. Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md, 06-workshop/}": (
            "The domain is UPorto peer solidarity for everyday tasks; paid labour and "
            "external non-UPorto users are out of scope."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.4 (p. 61) — major internal divisions, external entities, and how they interrelate (diagram recommended). Source: docs/11-requirements-elicitation/01-context.md, 02-stakeholders.md}": (
            "Generic students interact through the platform, while moderators enforce "
            "safety and student academic associations promote community adoption."
        ),
        "{term}": "Generic student",
        "{description}": "A UPorto student who both requests and offers voluntary help.",
        "{stakeholder}": "Generic student",
        "{relationship}": "Core user who publishes requests and volunteers help.",
        "{companion SRS document ID and path}": "SRS-001 (`docs/srs/2026-12-15-uporto-peer-help.md`)",
        "{ISO/IEC/IEEE 29148:2018 §9.4.6 (pp. 61–62) — external and internal environmental factors (university context, social responsibilities, regulations, technology base). Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md, 06-workshop/}": (
            "Students coordinate across UPorto faculties under GDPR data-protection obligations."
        ),
        "{G-XXX} — {goal statement}": "G-001 — Enable voluntary peer help across UPorto",
        "{goal description}": (
            "UPorto students can give and receive voluntary help with everyday tasks."
        ),
        "{leaf | AND | OR}": "AND",
        "{elicitation source IDs}": "B1, B3, W-02",
        "{success_criteria}": "70% of posted requests receive a volunteer offer within 24 hours.",
        "{sub-goal and REQ-STK IDs only}": "REQ-STK-001, REQ-STK-006",
        "{ISO/IEC/IEEE 29148:2018 §9.4.8 (p. 62) — methods by which the mission/goals are achieved (services, locales, distribution channels, partnerships, voluntary/non-monetary model). Source: docs/11-requirements-elicitation/01-context.md, 05-synthesis.md, 06-workshop/}": (
            "Non-monetary peer favour exchange distributed as a web platform across UPorto."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.9 (p. 62) — project portfolio, long-term system plan, and organization-level database configuration. Mark unknowns with > ⚠️ To be defined: ...}": (
            "Standalone student-run service integrating with UPorto institutional identity."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.10 (p. 62) — how and in which context the system supports community/business activities, referencing policies/rules (§4.2) and operational scenarios (§6.2). Source: docs/11-requirements-elicitation/05-synthesis.md, 06-workshop/}": (
            "Students publish requests, browse open needs, offer help, and complete tasks "
            "subject to §4.2 policies and illustrated in §6.2 scenarios."
        ),
        "{REQ-STK-XXX blocks, or state explicitly that none are currently defined / > ⚠️ To be defined: ...}": (
            "No operational constraints are currently defined for this release."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.13 (p. 62) — operational modes and states supporting system operation (normal, peak exam/move-in periods, degraded/maintenance). Source: docs/11-requirements-elicitation/ or > ⚠️ To be defined: ...}": (
            "Normal academic-term operation, peak semester-start move-in mode, and "
            "scheduled maintenance mode."
        ),
        "{REQ-STK-XXX blocks covering operational quality expectations per ISO/IEC 25010, or > ⚠️ To be defined: ...}": (
            "| Attribute | Expectation |\n"
            "| --- | --- |\n"
            "| Service availability | Reliable platform access during academic terms. |"
        ),
        "{context of use under which the user requirements apply}": (
            "Generic students accessing the platform on mobile or desktop between classes."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.16 (p. 63) — high-level operational features without design details: (a) operational policies and constraints, (b) description of the proposed system, (c) modes of system operation, (d) user classes and other involved personnel, and (e) support environment. Source: docs/11-requirements-elicitation/01-context.md, 02-stakeholders.md, 05-synthesis.md, 06-workshop/}": (
            "A voluntary peer-help web platform operated for UPorto students with "
            "moderator oversight for reported behaviour."
        ),
        "{SCN-XXX} — {actor + goal}": "SCN-001 — Generic student requests help moving a desk",
        "{narrative — high-level story from outside the system, not individual clicks or screens}": (
            "Ana posts a request for help moving a desk on Saturday morning. Bruno "
            "sees the request fits his availability and volunteers to help."
        ),
        "{positive | negative (allowed) | negative (forbidden)}": "positive",
        "{main | alternative | exception | none}": "main",
        "{no | yes}": "no",
        "{G-XXX}": "G-001",
        "{named actors}": "Ana (generic student), Bruno (generic student), the platform",
        "{preconditions}": "Ana and Bruno hold verified UPorto student accounts.",
        "{present-tense active-voice interaction step without modal verbs}": (
            "Ana publishes a help request describing the desk move."
        ),
        "{postconditions}": "Both students have an agreed time for the task.",
        "{traced G / REQ-STK / REQ-SYS / REQ-QLT IDs only and elicitation sources}": (
            "G-001, REQ-STK-001, REQ-SYS-002, W-05"
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system is acquired or built. Mark unknowns with > ⚠️ To be defined: ...}": (
            "Developed in-house by the student engineering team."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system is deployed into the university environment. Mark unknowns with > ⚠️ To be defined: ...}": (
            "Deployed as a web service accessible to UPorto students."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system is operated, moderated, and supported. Mark unknowns with > ⚠️ To be defined: ...}": (
            "Moderators handle safety reports during academic terms."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.18 (p. 63) — how the system and its data are retired. Mark unknowns with > ⚠️ To be defined: ...}": (
            "Student data is purged upon service retirement in line with GDPR."
        ),
        "{ISO/IEC/IEEE 29148:2018 §9.4.19 (p. 64) — cost, schedule, and course/project constraints. Source: docs/11-requirements-elicitation/01-context.md}": (
            "Delivered within the MESW0002 academic semester schedule."
        ),
        "{acronym}": "StRS",
        "{expansion}": "Stakeholder Requirements Specification",
        "{REQ-STK-XXX}": "REQ-STK-006",
        "{SCN-XXX}": "SCN-001",
        "{REQ-SYS-XXX, REQ-QLT-XXX}": "REQ-SYS-001, REQ-QLT-004",
        "{list of open items and unresolved gaps}": "None.",
    }

    # Replace the two REQ-STK template blocks individually so they get unique IDs.
    req_template = (
        "#### {REQ-STK-XXX} — {short title}\n\n"
        "{stakeholder requirement statement in stakeholder terms}\n\n"
        "- **Kind:** {Capability requirement | Constraint requirement}\n"
        "- **Priority:** {Critical | High | Medium | Low}\n"
        "- **Derives from:** {G-XXX, or omit the line if no goal is the parent}\n"
        "- **Source:** {elicitation source IDs}\n"
        "- **Rationale:** {rationale}\n"
        "- **Acceptance Criteria:** {stakeholder validation conditions}\n"
        "- **Traced SRS IDs:** {REQ-SYS-XXX / REQ-QLT-XXX IDs only — never restate SRS statements}"
    )
    req_policy = (
        "#### REQ-STK-006 — Restrict participation to verified UPorto students\n\n"
        "A generic student needs assurance that every participant is an enrolled UPorto student.\n\n"
        "- **Kind:** Constraint requirement\n"
        "- **Priority:** High\n"
        "- **Derives from:** G-001\n"
        "- **Source:** F-I12-03, W-08\n"
        "- **Rationale:** Institutional membership establishes baseline trust.\n"
        "- **Acceptance Criteria:** Non-UPorto accounts cannot publish requests.\n"
        "- **Traced SRS IDs:** REQ-SYS-001, REQ-QLT-004"
    )
    req_user = (
        "#### REQ-STK-001 — Publish everyday help requests\n\n"
        "A generic student needs to publish a practical help request to peers.\n\n"
        "- **Kind:** Capability requirement\n"
        "- **Priority:** High\n"
        "- **Derives from:** G-001\n"
        "- **Source:** B1, W-02\n"
        "- **Rationale:** Posting makes needs visible beyond immediate friend groups.\n"
        "- **Acceptance Criteria:** A generic student publishes a request during validation.\n"
        "- **Traced SRS IDs:** REQ-SYS-002"
    )
    doc = doc.replace(req_template, req_policy, 1)
    doc = doc.replace(req_template, req_user, 1)

    for placeholder, value in replacements.items():
        doc = doc.replace(placeholder, value)

    return doc


class TestValidateStrs(unittest.TestCase):
    def _run_check(self, content: str) -> tuple[list[str], list[str]]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "strs.md"
            path.write_text(content, encoding="utf-8")
            return validate_strs.check(str(path))

    def test_filled_template_passes_without_errors_or_warnings(self) -> None:
        errors, warnings = self._run_check(build_valid_strs_from_template())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_operational_quality_section_is_rejected(self) -> None:
        doc = re.sub(
            r"### 4\.5 System Operational Quality.*?(?=---)",
            "",
            build_valid_strs_from_template(),
            flags=re.DOTALL,
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("4\\.5" in e for e in errors),
            f"Expected missing §4.5 error, got: {errors}",
        )

    def test_duplicated_srs_requirement_heading_is_rejected(self) -> None:
        doc = build_valid_strs_from_template() + (
            "\n#### REQ-SYS-001 — Authenticate via OIDC\n\n"
            "The system shall authenticate students via UPorto OIDC.\n"
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("REQ-SYS-001" in e for e in errors),
            f"Expected REQ-SYS-001 viewpoint error, got: {errors}",
        )

    def test_avoided_stakeholder_label_in_section_1_5_is_rejected(self) -> None:
        doc = build_valid_strs_from_template().replace(
            "| Generic student |", "| Student seeking help |"
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("Student seeking help" in e for e in errors),
            f"Expected avoided stakeholder error, got: {errors}",
        )

    def test_bare_availability_in_section_4_5_is_rejected(self) -> None:
        doc = build_valid_strs_from_template().replace(
            "| Service availability |", "| Availability |"
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("Service availability" in e for e in errors),
            f"Expected Service availability error, got: {errors}",
        )

    def test_student_availability_in_prose_does_not_false_positive(self) -> None:
        doc = build_valid_strs_from_template()
        self.assertIn("fits his availability", doc)
        errors, warnings = self._run_check(doc)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_req_stk_without_derives_from_passes(self) -> None:
        # ADR 0002: a stakeholder requirement need not sit under a goal.
        doc = build_valid_strs_from_template()
        self.assertIn("- **Derives from:** G-001\n", doc)
        for label, replacement in (("absent", ""), ("empty", "- **Derives from:**\n")):
            with self.subTest(label):
                errors, warnings = self._run_check(
                    doc.replace("- **Derives from:** G-001\n", replacement)
                )
                self.assertEqual(errors, [])
                self.assertEqual(warnings, [])

    def test_software_phrasing_in_req_stk_warns(self) -> None:
        doc = build_valid_strs_from_template().replace(
            "A generic student needs to publish a practical help request to peers.",
            "The system shall allow publishing a practical help request.",
        )
        errors, warnings = self._run_check(doc)
        self.assertEqual(errors, [])
        self.assertTrue(
            any("The system shall" in w for w in warnings),
            f"Expected software-phrasing warning, got: {warnings}",
        )

    def test_modal_verb_in_scenario_steps_warns(self) -> None:
        doc = build_valid_strs_from_template().replace(
            "Ana publishes a help request describing the desk move.",
            "Ana shall publish a help request describing the desk move.",
        )
        errors, warnings = self._run_check(doc)
        self.assertEqual(errors, [])
        self.assertTrue(
            any("modal verb" in w for w in warnings),
            f"Expected modal verb warning, got: {warnings}",
        )

    def test_valid_gap_marker_warns_and_malformed_gap_marker_errors(self) -> None:
        valid_gap = build_valid_strs_from_template().replace(
            "No operational constraints are currently defined for this release.",
            "> ⚠️ To be defined: operational constraints pending workshop review",
        )
        errors, warnings = self._run_check(valid_gap)
        self.assertEqual(errors, [])
        self.assertTrue(any("To be defined" in w for w in warnings))

        bad_gap = build_valid_strs_from_template().replace(
            "No operational constraints are currently defined for this release.",
            "To be defined: operational constraints",
        )
        errors, _ = self._run_check(bad_gap)
        self.assertTrue(
            any("malformed gap marker" in e for e in errors),
            f"Expected malformed gap marker error, got: {errors}",
        )

    def test_unfilled_placeholder_warns(self) -> None:
        doc = build_valid_strs_from_template().replace("STRS-001", "{document_id}")
        errors, warnings = self._run_check(doc)
        self.assertEqual(errors, [])
        self.assertTrue(
            any("unfilled template placeholder" in w for w in warnings),
            f"Expected placeholder warning, got: {warnings}",
        )

    def test_item_in_wrong_section_is_rejected(self) -> None:
        doc = build_valid_strs_from_template().replace(
            "No operational constraints are currently defined for this release.",
            "#### G-002 — Misplaced goal\n\n"
            "Goal placed under section 4.3.\n\n"
            "- **Refinement:** leaf\n"
            "- **Source:** W-01",
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("G-002" in e and "expected section 3.2" in e for e in errors),
            f"Expected misplaced goal error, got: {errors}",
        )

    def test_cli_main_exits_zero_on_valid_document(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "strs.md"
            path.write_text(build_valid_strs_from_template(), encoding="utf-8")
            rc = validate_strs.main([str(path), "--strict"])
            self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
