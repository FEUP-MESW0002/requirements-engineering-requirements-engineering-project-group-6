#!/usr/bin/env python3
"""Fill the report's StRS and SRS sections with the Goals, requirements and scenarios from the GitHub issues.

Usage: scripts/report-items.py <dir>
Rewrites <dir>/3-StRS.md and <dir>/4-SRS.md (a copy of report/), replacing each `<!-- items: <option> -->`
marker with the open issues whose Project 24 `Spec Section` is that option. Needs `gh` with a token that can
read the repository's issues and the organization's project (scopes `repo`, `read:org` and `read:project`).
"""
import json
from pathlib import Path
import re
import subprocess
import sys

MARKER = re.compile(r"^<!-- items: (.+?) -->$", re.M)

# Per type label: the issue-form sections shown, as (heading in the issue, label in the report).
FIELDS = {
    "type:goal": [("Goal Statement", "Statement"), ("Success Criteria / KPIs", "Success criteria"),
                  ("Source", "Source")],
    "type:scenario": [("Narrative", "Narrative"), ("Pre-Conditions / Triggers", "Pre-conditions / triggers"),
                      ("Steps", "Steps"), ("Steps (optional)", "Steps"),
                      ("Post-Conditions", "Post-conditions"), ("Goal satisfied", "Goal satisfied"),
                      ("References", "Source")],
}
REQUIREMENT = [("Statement", "Statement"), ("Acceptance Criteria", "Acceptance criteria"),
               ("Rationale", "Rationale"), ("Source", "Source")]


def sections(body):
    """The issue form's `### Heading` sections, as {heading: text}, empty ones left out."""
    parts = re.split(r"^### (.+?)[ \t]*$", body.replace("\r\n", "\n"), flags=re.M)
    found = {}
    for heading, text in zip(parts[1::2], parts[2::2]):
        text = text.strip()
        if text and text != "_No response_":
            found[heading] = text
    return found


def item_id(item):
    # The title's `ID:` prefix, which every artifact has; the form's ID field can be wrong (#54 says `001`).
    return item["title"].split(":")[0].strip() if ":" in item["title"] else sections(item["body"]).get("ID", "")


def type_label(item):
    return next(label for label in item["labels"] if label.startswith("type:"))


def status(item):
    return next((label[len("status:"):] for label in item["labels"] if label.startswith("status:")), "unknown")


def render(item, level):
    found = sections(item["body"])
    title = item["title"].split(":", 1)[1].strip() if ":" in item["title"] else item["title"]
    out = [f"{'#' * level} {item_id(item)} — {title} {{.unnumbered .unlisted}}", "",
           f"**Status:** {status(item)} · [#{item['number']}]({item['url']})", ""]
    for heading, label in FIELDS.get(type_label(item), REQUIREMENT):
        if heading in found:
            out += [f"**{label}**", "", found[heading], ""]
    return "\n".join(out)


def fill(text, items, options):
    """Replace each `<!-- items: <Spec Section option> -->` marker in a section file with its items.

    The markers must name exactly `options`, in their order. Rejected items are left out.
    Raises ValueError listing every other item with no Spec Section."""
    markers = MARKER.findall(text)
    if markers != list(options):
        raise ValueError(f"Item markers {markers} don't match the Spec Section options {list(options)}")
    items = [i for i in items if status(i) != "rejected"]
    unplaced = [f"#{i['number']} {item_id(i)}" for i in sorted(items, key=lambda i: i["number"])
                if not i["spec_section"]]
    if unplaced:
        raise ValueError("No Spec Section on Project 24 for: " + ", ".join(unplaced))

    def replace(match):
        headings = re.findall(r"^(#+) ", text[:match.start()], re.M)
        level = min(6, len(headings[-1]) + 1 if headings else 2)
        here = sorted((i for i in items if i["spec_section"] == match.group(1)),
                      key=lambda i: (item_id(i), i["number"]))
        return "\n".join(render(i, level) for i in here).rstrip("\n")
    return MARKER.sub(replace, text)


OWNER, PROJECT, LIMIT = "FEUP-MESW0002", "24", "1000"
TYPES = {"type:goal", "type:req-stakeholder", "type:scenario", "type:req-system", "type:req-quality"}
FILES = {"3-StRS.md": "StRS:", "4-SRS.md": "SRS:"}


def gh(*args):
    return json.loads(subprocess.run(["gh", *args], check=True, stdout=subprocess.PIPE, text=True).stdout)


def fetch():
    """The Spec Section options in board order, and the open Goal, requirement and scenario issues."""
    fields = gh("project", "field-list", PROJECT, "--owner", OWNER, "--format", "json")["fields"]
    options = [o["name"] for f in fields if f["name"] == "Spec Section" for o in f["options"]]
    board = gh("project", "item-list", PROJECT, "--owner", OWNER, "--limit", LIMIT, "--format", "json")["items"]
    # gh lowercases the first letter of a custom field's name in its JSON.
    placed = {i["content"]["url"]: i.get("spec Section") for i in board if "url" in i["content"]}
    # Closed issues were merged into or replaced by others; the board's views hide them too.
    issues = gh("issue", "list", "--state", "open", "--limit", LIMIT, "--json", "number,title,body,labels,url")
    if max(len(board), len(issues)) >= int(LIMIT):
        sys.exit(f"More than {LIMIT} board items or open issues; raise LIMIT in {__file__}")
    items = [{**i, "labels": [l["name"] for l in i["labels"]], "spec_section": placed.get(i["url"])}
             for i in issues if any(l["name"] in TYPES for l in i["labels"])]
    return options, items


def main(directory):
    options, items = fetch()
    if not options:
        sys.exit("Project 24 has no Spec Section options")
    for name, prefix in FILES.items():
        path = Path(directory) / name
        try:
            text = fill(path.read_text(), items, [o for o in options if o.startswith(prefix)])
        except ValueError as error:
            sys.exit(f"{path}: {error}")
        path.write_text(text)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
