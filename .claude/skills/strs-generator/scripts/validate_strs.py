#!/usr/bin/env python3
"""Deterministic checks for an strs-generator output.

Turns the strs-generator SKILL.md's ISO/IEC/IEEE 29148:2018 §9.4 structure,
stakeholder viewpoint boundary, glossary terminology, placeholder/gap
formatting, and quality checklist rules into a checkable pass/fail run BEFORE
the document is handed to a reviewer. Pure standard library, zero dependencies.
Operates only on a generated StRS markdown file - never on the template itself.

What it checks (heuristic markdown inspection, not a full parser):
  ERROR  - missing top-level "# StRS — {title}" header
  ERROR  - a required ISO/IEC/IEEE 29148:2018 Figure 6 / §9.4 section (1..8
           and normative subsections, including §4.5 System Operational Quality)
           is absent
  ERROR  - no mention of "ISO/IEC/IEEE 29148" anywhere in the document
  ERROR  - software-level requirement headings (REQ-SYS, REQ-QLT, FR, NFR, UR,
           PR, DBR, INT) defined in the StRS (violates one-home-per-item)
  ERROR  - fewer than 1 Goal (G-XXX), 1 Stakeholder Requirement (REQ-STK-XXX),
           or 1 Operational Scenario (SCN-XXX) found
  ERROR  - an item id repeats (duplicate G-001, REQ-STK-001, SCN-001, ...)
  ERROR  - an item is placed in the wrong StRS section (e.g., G outside §3.2,
           REQ-STK outside §4.2/§4.3/§4.5/§5, SCN outside §6.2)
  ERROR  - required item metadata is missing or has an invalid enum value
  ERROR  - §1.5 Stakeholders uses deprecated/avoided stakeholder labels
           (e.g., "Student seeking help", "Requester", "Platform maintainer")
  ERROR  - §4.5 System Operational Quality uses bare "Availability" as an
           attribute label instead of "Service availability"
  ERROR  - a "To be defined" gap marker does not use the required
           "> ⚠️ To be defined:" blockquote format
  WARN   - a REQ-STK statement uses software phrasing ("The system shall")
  WARN   - a REQ-STK description contains " and " (possible non-Singular)
  WARN   - a REQ-STK description contains a vague/ambiguous term
  WARN   - a SCN Steps block contains modal verbs (shall, should, can)
  WARN   - avoided glossary terms appear in prose (e.g., "abuse case",
           "non-functional requirement", "uptime")
  WARN   - unfilled "{placeholder}" template tokens remain
  WARN   - "To be defined" gap markers present (informational: review before
           finalizing)

Usage:
  python3 <skill-dir>/scripts/validate_strs.py [target] [--strict]

  target defaults to the newest file under docs/strs/*.md in the current
  directory tree; pass an explicit path otherwise.
  --strict  Treat warnings as errors.

Exit codes: 0 pass, 1 errors found (or warnings under --strict), 2 usage error.
"""

import argparse
import glob
import os
import re
import sys

REQUIRED_SECTIONS = [
    r"^##\s*1\.\s*Introduction\b",
    r"^###\s*1\.1\s*Stakeholder Purpose\b",
    r"^###\s*1\.2\s*Stakeholder Scope\b",
    r"^###\s*1\.3\s*Overview\b",
    r"^###\s*1\.4\s*Definitions\b",
    r"^###\s*1\.5\s*Stakeholders\b",
    r"^##\s*2\.\s*References\b",
    r"^##\s*3\.\s*Business Management Requirements\b",
    r"^###\s*3\.1\s*Business Environment\b",
    r"^###\s*3\.2\s*Mission,\s*Goals,?(?:\s+and|\s*&)\s*Objectives?\b",
    r"^###\s*3\.3\s*Business Model\b",
    r"^###\s*3\.4\s*Information Environment\b",
    r"^##\s*4\.\s*System Operational Requirements\b",
    r"^###\s*4\.1\s*System Processes\b",
    r"^###\s*4\.2\s*(?:System\s+)?Operational Policies(?:\s+and|\s*&)\s*Rules\b",
    r"^###\s*4\.3\s*(?:System\s+)?Operational Constraints\b",
    r"^###\s*4\.4\s*(?:System\s+)?Operational Modes(?:\s+and|\s*&)\s*States\b",
    r"^###\s*4\.5\s*(?:System\s+)?Operational Quality\b",
    r"^##\s*5\.\s*User Requirements\b",
    r"^##\s*6\.\s*Detailed Life-?Cycle Concepts of Proposed System\b",
    r"^###\s*6\.1\s*Operational Concept\b",
    r"^###\s*6\.2\s*Operational Scenarios\b",
    r"^###\s*6\.3\s*Acquisition Concept\b",
    r"^###\s*6\.4\s*Deployment Concept\b",
    r"^###\s*6\.5\s*Support Concept\b",
    r"^###\s*6\.6\s*Retirement Concept\b",
    r"^##\s*7\.?\s*Project Constraints\b",
    r"^##\s*8\.\s*Appendix(?:es)?\b",
    r"^###\s*8\.1\s*Acronyms(?:\s+and|\s*&)\s*Abbreviations\b",
]

FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
SECTION_HEADING_RE = re.compile(r"^(#{2,3})\s*(\d+(?:\.\d+)?)\b.*$", re.MULTILINE)
NEXT_MAJOR_HEADING_RE = re.compile(r"^#{1,3}\s", re.MULTILINE)

SRS_HEADING_RE = re.compile(
    r"^#{2,6}\s*((?:REQ-SYS|REQ-QLT|FR|NFR|UR|PR|DBR|INT)-\d+)\b.*$",
    re.MULTILINE,
)
ITEM_HEADING_RE = re.compile(
    r"^####\s*(G|REQ-STK|SCN)-(\d+)\b.*$",
    re.MULTILINE,
)
FIELD_LINE_RE = re.compile(
    r"^-\s*\*\*([^*:]+?):?\*\*:?\s*(.*)$",
    re.MULTILINE,
)
PLACEHOLDER_RE = re.compile(r"\{[A-Za-z0-9_ /|&.,:-]+\}")

ALLOWED_SECTIONS_BY_KIND = {
    "G": {"3.2"},
    "REQ-STK": {"4.2", "4.3", "4.5", "5"},
    "SCN": {"6.2"},
}

VALID_REFINEMENT = {"leaf", "and", "or"}
VALID_PRIORITY = {"critical", "high", "medium", "low"}
VALID_REQ_KIND = {"capability requirement", "constraint requirement"}
VALID_GOAL_SATISFACTION = {
    "positive",
    "negative (allowed)",
    "negative (forbidden)",
}
VALID_VARIANT = {"main", "alternative", "exception", "none"}
VALID_MISUSE = {"yes", "no"}

VAGUE_TERMS = [
    "etc",
    "as needed",
    "user-friendly",
    "user friendly",
    "fast",
    "TBD",
    "should probably",
]

AVOIDED_STAKEHOLDER_LABELS = [
    "Student seeking help",
    "Student providing help",
    "Requester",
    "Client",
    "Worker",
    "Platform maintainer",
    "DevOps",
    "Unbiased student",
    "Neutral student",
]

AVOIDED_PROSE_TERMS = [
    ("abuse case", "misuse scenario"),
    ("non-functional requirement", "constraint requirement / operational quality"),
    ("uptime", "service availability"),
    ("free time", "availability"),
    ("workshop notes", "elicitation record"),
    ("observer notes", "observer's record"),
]

ItemBlock = tuple[str, str, str, str | None]
CheckResult = tuple[list[str], list[str]]


def _strip_fenced_code(text: str) -> str:
    """Replace fenced code blocks with empty lines to preserve line structure."""
    return FENCED_CODE_RE.sub("", text)


def _label_re(label: str) -> re.Pattern[str]:
    escaped = re.escape(label)
    return re.compile(
        rf"(?:^\|\s*(?:\*\*)?{escaped}(?:\*\*)?\s*\|"
        rf"|^#{{4,6}}\s*(?:\d+(?:\.\d+)*\s+)?{escaped}\b"
        rf"|^-\s*\*\*{escaped}:?\*\*:?)",
        re.MULTILINE | re.IGNORECASE,
    )


BARE_AVAILABILITY_RE = _label_re("Availability")
SECTION_1_5_RE = re.compile(r"^###\s*1\.5\s*Stakeholders\b.*$", re.MULTILINE | re.IGNORECASE)
SECTION_4_5_RE = re.compile(
    r"^###\s*4\.5\s*(?:System\s+)?Operational Quality\b.*$",
    re.MULTILINE | re.IGNORECASE,
)


def _extract_section_body(text: str, heading_re: re.Pattern[str]) -> str | None:
    match = heading_re.search(text)
    if match is None:
        return None
    next_heading = NEXT_MAJOR_HEADING_RE.search(text, match.end())
    end = next_heading.start() if next_heading else len(text)
    return text[match.end() : end]


def _section_at_offset(text: str, offset: int) -> str | None:
    current: str | None = None
    for match in SECTION_HEADING_RE.finditer(text):
        if match.start() > offset:
            break
        current = match.group(2)
    return current


def find_item_blocks(text: str) -> list[ItemBlock]:
    """Split the document into one entry per G / REQ-STK / SCN heading."""
    matches = list(ITEM_HEADING_RE.finditer(text))
    next_major = list(NEXT_MAJOR_HEADING_RE.finditer(text))
    blocks: list[ItemBlock] = []
    for i, match in enumerate(matches):
        kind, num = match.group(1), match.group(2)
        item_id = f"{kind}-{num}"
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        for heading in next_major:
            if start < heading.start() < end:
                end = heading.start()
                break
        section = _section_at_offset(text, match.start())
        blocks.append((item_id, kind, text[start:end], section))
    return blocks


def check_structure(text: str) -> list[str]:
    """Check the document header, required §9.4 sections, and standard reference."""
    errors: list[str] = []
    if not re.search(r"^#\s*StRS\s*—", text, re.MULTILINE):
        errors.append("missing top-level '# StRS — {title}' header")
    errors.extend(
        f"missing required section matching /{pattern}/"
        for pattern in REQUIRED_SECTIONS
        if not re.search(pattern, text, re.MULTILINE | re.IGNORECASE)
    )
    if "ISO/IEC/IEEE 29148" not in text:
        errors.append("no reference to 'ISO/IEC/IEEE 29148' found in the document")
    return errors


def check_viewpoint_boundary(text: str) -> list[str]:
    """Enforce one-home-per-item: no SRS software requirement definitions in StRS."""
    errors: list[str] = []
    for match in SRS_HEADING_RE.finditer(text):
        rid = match.group(1)
        errors.append(
            f"{rid}: software-level requirement defined as a heading in StRS "
            "(belongs in SRS; cite ID only in traceability fields)"
        )
    return errors


def _extract_steps_text(body: str) -> str:
    match = re.search(r"^-\s*\*\*Steps:?\*\*:?(.*)$", body, re.MULTILINE)
    if match is None:
        return ""
    lines = [match.group(1)]
    for line in body[match.end() :].splitlines():
        if re.match(r"^-\s*\*\*[^*]+\*\*", line):
            break
        lines.append(line)
    return "\n".join(lines)


def check_item_fields(item_id: str, kind: str, body: str) -> CheckResult:
    """Validate required fields, enum values, and quality rules for one item."""
    errors: list[str] = []
    warnings: list[str] = []

    fields = {
        m.group(1).strip(): m.group(2).strip()
        for m in FIELD_LINE_RE.finditer(body)
    }

    if kind == "G":
        if "Refinement" not in fields:
            errors.append(f"{item_id}: missing '**Refinement:**' field")
        elif fields["Refinement"].lower() not in VALID_REFINEMENT:
            errors.append(
                f"{item_id}: invalid Refinement value {fields['Refinement']!r} "
                "(want leaf/AND/OR)"
            )
        if not fields.get("Source"):
            errors.append(f"{item_id}: missing '**Source:**' field")

    elif kind == "REQ-STK":
        if "Priority" not in fields:
            errors.append(f"{item_id}: missing '**Priority:**' field")
        elif fields["Priority"].lower() not in VALID_PRIORITY:
            errors.append(
                f"{item_id}: invalid Priority value {fields['Priority']!r} "
                "(want Critical/High/Medium/Low)"
            )
        if not fields.get("Derives from"):
            errors.append(f"{item_id}: missing '**Derives from:**' field")
        if not fields.get("Source"):
            errors.append(f"{item_id}: missing '**Source:**' field")
        if "Kind" in fields and fields["Kind"].lower() not in VALID_REQ_KIND:
            errors.append(
                f"{item_id}: invalid Kind value {fields['Kind']!r} "
                "(want Capability requirement/Constraint requirement per GLOSSARY.md)"
            )

        first_line = body.strip().splitlines()[0] if body.strip() else ""
        if re.search(r"\bthe system shall\b", first_line, re.IGNORECASE):
            warnings.append(
                f"{item_id}: uses software-level phrasing 'The system shall' "
                "(phrase stakeholder requirements in stakeholder terms)"
            )
        if re.search(r"\band\b", first_line, re.IGNORECASE):
            warnings.append(
                f"{item_id}: description contains ' and ' "
                "(possible non-Singular requirement)"
            )
        warnings.extend(
            f"{item_id}: possibly ambiguous term {term!r} in description"
            for term in VAGUE_TERMS
            if re.search(rf"\b{re.escape(term)}\b", first_line, re.IGNORECASE)
        )

    elif kind == "SCN":
        if "Goal satisfaction" not in fields:
            errors.append(f"{item_id}: missing '**Goal satisfaction:**' field")
        elif fields["Goal satisfaction"].lower() not in VALID_GOAL_SATISFACTION:
            errors.append(
                f"{item_id}: invalid Goal satisfaction value "
                f"{fields['Goal satisfaction']!r} "
                "(want positive/negative (allowed)/negative (forbidden))"
            )
        if "Variant" not in fields:
            errors.append(f"{item_id}: missing '**Variant:**' field")
        elif fields["Variant"].lower() not in VALID_VARIANT:
            errors.append(
                f"{item_id}: invalid Variant value {fields['Variant']!r} "
                "(want main/alternative/exception/none)"
            )
        if "Misuse" not in fields:
            errors.append(f"{item_id}: missing '**Misuse:**' field")
        elif fields["Misuse"].lower() not in VALID_MISUSE:
            errors.append(
                f"{item_id}: invalid Misuse value {fields['Misuse']!r} "
                "(want yes/no)"
            )
        if not fields.get("Goal satisfied"):
            errors.append(f"{item_id}: missing '**Goal satisfied:**' field")

        steps_text = _extract_steps_text(body)
        if steps_text and re.search(r"\b(shall|should|can)\b", steps_text, re.IGNORECASE):
            warnings.append(
                f"{item_id}: Steps contain a modal verb (shall/should/can); "
                "use present tense, active voice"
            )

    return errors, warnings


def check_items(text: str) -> CheckResult:
    """Check item uniqueness, section placement, metadata, and minimum counts."""
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()
    counts = {"G": 0, "REQ-STK": 0, "SCN": 0}

    for item_id, kind, body, section in find_item_blocks(text):
        counts[kind] = counts.get(kind, 0) + 1
        if item_id in seen_ids:
            errors.append(f"duplicate item id: {item_id}")
        seen_ids.add(item_id)

        allowed = ALLOWED_SECTIONS_BY_KIND[kind]
        if section not in allowed:
            allowed_list = ", ".join(sorted(allowed))
            errors.append(
                f"{item_id}: placed in section {section or 'unknown'}; "
                f"expected section {allowed_list}"
            )

        block_errors, block_warnings = check_item_fields(item_id, kind, body)
        errors.extend(block_errors)
        warnings.extend(block_warnings)

    if counts["G"] < 1:
        errors.append("no goal (G-XXX) found in section 3.2")
    if counts["REQ-STK"] < 1:
        errors.append(
            "no stakeholder requirement (REQ-STK-XXX) found in sections 4.2/4.3/4.5/5"
        )
    if counts["SCN"] < 1:
        errors.append("no operational scenario (SCN-XXX) found in section 6.2")

    return errors, warnings


def check_glossary(text: str) -> CheckResult:
    """Check project glossary vocabulary in Stakeholders, Operational Quality, and prose."""
    errors: list[str] = []
    warnings: list[str] = []

    stakeholders_body = _extract_section_body(text, SECTION_1_5_RE)
    if stakeholders_body is not None:
        for label in AVOIDED_STAKEHOLDER_LABELS:
            if _label_re(label).search(stakeholders_body):
                errors.append(
                    f"section 1.5 uses avoided stakeholder label {label!r}; "
                    "use project glossary terms (e.g. 'Generic student', "
                    "'Moderator / admin')"
                )

    quality_body = _extract_section_body(text, SECTION_4_5_RE)
    if quality_body is not None and BARE_AVAILABILITY_RE.search(quality_body):
        errors.append(
            "section 4.5 uses bare 'Availability'; use 'Service availability' "
            "per project glossary (ISO/IEC/IEEE 29148:2018 §9.4.14)"
        )

    for avoided, preferred in AVOIDED_PROSE_TERMS:
        if re.search(rf"\b{re.escape(avoided)}\b", text, re.IGNORECASE):
            warnings.append(
                f"avoided glossary term {avoided!r} found; prefer {preferred!r} "
                "per GLOSSARY.md"
            )

    return errors, warnings


def check_placeholders_and_gaps(text: str) -> CheckResult:
    """Check for unfilled template placeholders and gap marker formatting."""
    errors: list[str] = []
    warnings: list[str] = []

    placeholders = PLACEHOLDER_RE.findall(text)
    if placeholders:
        sample = ", ".join(placeholders[:3])
        warnings.append(
            f"{len(placeholders)} unfilled template placeholder(s) remaining "
            f"(e.g. {sample})"
        )

    valid_gap_count = 0
    for lineno, line in enumerate(text.splitlines(), start=1):
        # Ignore inline code references to the marker format itself.
        scrubbed = re.sub(r"`[^`]*`", "", line)
        if not re.search(r"to be defined", scrubbed, re.IGNORECASE):
            continue
        if re.match(r"^\s*>\s*⚠️\s*To be defined:\s*\S", scrubbed):
            valid_gap_count += 1
        else:
            errors.append(
                f"line {lineno}: malformed gap marker; use "
                "'> ⚠️ To be defined: [what is missing]'"
            )

    if valid_gap_count:
        warnings.append(
            f"{valid_gap_count} 'To be defined' gap marker(s) present - "
            "review before saving"
        )

    return errors, warnings


def check(path: str) -> CheckResult:
    """Run every check against the StRS document at `path`."""
    with open(path, encoding="utf-8") as f:
        raw_text = f.read()

    text = _strip_fenced_code(raw_text)

    errors = check_structure(text)
    errors.extend(check_viewpoint_boundary(text))
    warnings: list[str] = []

    item_errors, item_warnings = check_items(text)
    errors.extend(item_errors)
    warnings.extend(item_warnings)

    glossary_errors, glossary_warnings = check_glossary(text)
    errors.extend(glossary_errors)
    warnings.extend(glossary_warnings)

    placeholder_errors, placeholder_warnings = check_placeholders_and_gaps(text)
    errors.extend(placeholder_errors)
    warnings.extend(placeholder_warnings)

    return errors, warnings


def default_target() -> str | None:
    """Find the most recently named StRS file under docs/strs/."""
    candidates = sorted(glob.glob("docs/strs/*.md"), reverse=True)
    return candidates[0] if candidates else None


def main(argv: list[str] | None = None) -> int:
    """Parse arguments, run the checks, print results, and return an exit code."""
    parser = argparse.ArgumentParser(
        prog="validate_strs.py",
        description="Deterministic checks for an strs-generator output.",
    )
    parser.add_argument("target", nargs="?", default=None)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)

    path = args.target or default_target()
    if path is None:
        print(  # noqa: T201 -- CLI diagnostic output, not debug leftover
            "validate_strs: no target given and no file under docs/strs/*.md found",
            file=sys.stderr,
        )
        return 2
    if os.path.isdir(path):
        found = sorted(glob.glob(os.path.join(path, "*.md")), reverse=True)
        path = found[0] if found else path
    if not os.path.isfile(path):
        print(f"validate_strs: file not found: {path}", file=sys.stderr)  # noqa: T201
        return 2

    errors, warnings = check(path)
    for warning in warnings:
        print(f"  WARN  {warning}")  # noqa: T201
    for error in errors:
        print(f"  ERROR {error}")  # noqa: T201
    fail = bool(errors) or (bool(warnings) and args.strict)
    print(  # noqa: T201
        f"\nvalidate_strs: {len(errors)} error(s), {len(warnings)} warning(s) in {path}"
    )
    return 1 if fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
