#!/usr/bin/env python3
"""Tests for validate_srs.py at its public check() / main() seam."""

from pathlib import Path
import re
import tempfile
import unittest

import validate_srs

TEMPLATE_PATH = (
    Path(__file__).resolve().parent.parent / "references" / "srs-template.md"
)


def build_valid_srs_from_template() -> str:
    """Extract the template markdown and fill placeholders with valid sample content."""
    raw = TEMPLATE_PATH.read_text(encoding="utf-8")
    match = re.search(r"```markdown\n(.*?)\n```", raw, re.DOTALL)
    assert match is not None, "Expected a ```markdown fenced template block"
    doc = match.group(1)

    doc = doc.replace("{Software Title}", "UPorto Peer Help Platform")
    doc = doc.replace(
        "#### {id} — {description}\n\n"
        "- **Priority:** {priority}\n"
        "- **Dependencies:** {dependencies}\n"
        "- **Verification Method:** {verification_method}",
        "#### FR-001 — Authenticate UPorto student\n\n"
        "The system shall authenticate students using UPorto credentials.\n\n"
        "- **Priority:** High\n"
        "- **Dependencies:** None\n"
        "- **Verification Method:** Test\n\n"
        "#### FR-002 — Publish help request\n\n"
        "The system shall allow a student to publish a help request.\n\n"
        "- **Priority:** High\n"
        "- **Dependencies:** FR-001\n"
        "- **Verification Method:** Test\n\n"
        "#### FR-003 — Offer help on request\n\n"
        "The system shall allow a student to offer help on an open request.\n\n"
        "- **Priority:** Medium\n"
        "- **Dependencies:** FR-002\n"
        "- **Verification Method:** Demonstration",
    )
    doc = doc.replace(
        "### 3.2 Performance Requirements\n\n#### {id}\n\n{description}",
        "### 3.2 Performance Requirements\n\n"
        "#### PR-001\n\n"
        "The system shall respond to search queries within 500 ms at p95.",
    )
    doc = doc.replace(
        "### 3.3 Usability Requirements\n\n#### {id}\n\n{description}",
        "### 3.3 Usability Requirements\n\n"
        "#### UR-001\n\n"
        "First-time students shall publish a help request within 2 minutes.",
    )
    doc = doc.replace(
        "### 3.4 Interface Requirements\n\n#### {id} — {type}\n\n**Description:** {description}",
        "### 3.4 Interface Requirements\n\n"
        "#### INT-01 — Identity Provider\n\n"
        "**Description:** OIDC integration with UPorto identity provider.",
    )
    doc = doc.replace(
        "### 3.5 Logical Database Requirements\n\n#### {id}\n\n{description}",
        "### 3.5 Logical Database Requirements\n\n"
        "#### DBR-001\n\n"
        "The system shall store help requests with student identifiers.",
    )
    doc = doc.replace(
        "{service_availability}",
        "The platform shall maintain 99.5% service availability during academic terms.",
    )
    return doc


class TestValidateSrs(unittest.TestCase):
    def _run_check(self, content: str) -> tuple[list[str], list[str]]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "srs.md"
            path.write_text(content, encoding="utf-8")
            return validate_srs.check(str(path))

    def test_filled_template_passes_without_errors_or_warnings(self) -> None:
        errors, warnings = self._run_check(build_valid_srs_from_template())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_bare_availability_table_row_in_section_3_8_is_rejected(self) -> None:
        doc = build_valid_srs_from_template().replace(
            "| Service availability |", "| Availability |"
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("Service availability" in e for e in errors),
            f"Expected Service availability error, got: {errors}",
        )

    def test_empty_priority_line_does_not_swallow_next_field(self) -> None:
        doc = build_valid_srs_from_template().replace(
            "- **Priority:** High\n- **Dependencies:** None\n",
            "- **Dependencies:** None\n- **Priority:**\n",
            1,
        )
        errors, _ = self._run_check(doc)
        self.assertIn("FR-001: missing '**Priority:**' field", errors)
        self.assertFalse(
            any("Verification Method" in e for e in errors),
            f"Expected no Verification Method error, got: {errors}",
        )

    def _replace_section_3_8(self, replacement: str) -> str:
        return re.sub(
            r"### 3\.8 Software System Attributes.*?(?=### 3\.9)",
            replacement,
            build_valid_srs_from_template(),
            flags=re.DOTALL,
        )

    def test_bare_availability_subheading_in_section_3_8_is_rejected(self) -> None:
        doc = self._replace_section_3_8(
            "### 3.8 Software System Attributes\n\n"
            "#### 3.8.1 Reliability\n\n99.9% successful requests.\n\n"
            "#### 3.8.2 Availability\n\n99.5% uptime.\n\n"
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("Service availability" in e for e in errors),
            f"Expected Service availability error, got: {errors}",
        )

    def test_service_availability_subheading_in_section_3_8_passes(self) -> None:
        doc = self._replace_section_3_8(
            "### 3.8 Software System Attributes\n\n"
            "#### 3.8.1 Reliability\n\n99.9% successful requests.\n\n"
            "#### 3.8.2 Service availability\n\n"
            "The platform shall maintain 99.5% service availability.\n\n"
        )
        errors, warnings = self._run_check(doc)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_service_availability_in_section_3_8_is_rejected(self) -> None:
        doc = re.sub(
            r"^\| Service availability \|.*\n",
            "",
            build_valid_srs_from_template(),
            flags=re.MULTILINE,
        )
        errors, _ = self._run_check(doc)
        self.assertTrue(
            any("Service availability" in e for e in errors),
            f"Expected missing Service availability error, got: {errors}",
        )

    def test_student_availability_in_prose_does_not_false_positive(self) -> None:
        doc = build_valid_srs_from_template().replace(
            "The system shall allow a student to offer help on an open request.",
            "The system shall allow a student to filter requests that fit her availability.",
        )
        errors, warnings = self._run_check(doc)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_section_3_8_only_reports_missing_section(self) -> None:
        doc = self._replace_section_3_8("")
        errors, _ = self._run_check(doc)
        self.assertTrue(any("3\\.8" in e for e in errors))
        self.assertFalse(any("Service availability" in e for e in errors))

    def test_cli_main_exits_zero_on_valid_document(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "srs.md"
            path.write_text(build_valid_srs_from_template(), encoding="utf-8")
            rc = validate_srs.main([str(path), "--strict"])
            self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
