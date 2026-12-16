#!/usr/bin/env python3
"""Fill the report's StRS and SRS sections with the Goals, requirements and scenarios from the GitHub issues,
and the appendix with their traceability matrix and the interview records.

Usage: scripts/report-items.py <dir>
Rewrites <dir>/3-StRS.md and <dir>/4-SRS.md (a copy of report/), replacing each `<!-- items: <option> -->`
marker with the open issues whose Project 24 `Spec Section` is that option, and the `<!-- traceability matrix -->`
line in <dir>/5-Appendices.md with the matrix, and its `<!-- interview records -->` line with the records from
docs/11-requirements-elicitation/04-interviews/. Needs `gh` with a token that can
read the repository's issues and the organization's project (scopes `repo`, `read:org` and `read:project`).
"""
import json
import posixpath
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
# Per type label other than a Goal: the issue-form field holding the parent's issue number, and the parent's type.
TRACE = {"type:scenario": ("Goal satisfied", "type:goal"), "type:req-stakeholder": ("Derives from", "type:goal"),
         "type:req-system": ("Derives from", "type:req-stakeholder"),
         "type:req-quality": ("Derives from", "type:req-stakeholder")}
MATRIX = "<!-- traceability matrix -->"
RECORDS = "<!-- interview records -->"
# The interview records, each folder's `03-transcript.md`, in folder order (I1, I2, I3).
INTERVIEWS = "docs/11-requirements-elicitation/04-interviews"
REPOSITORY = "https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6"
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


def item_heading(item):
    title = item["title"].split(":", 1)[1].strip() if ":" in item["title"] else item["title"]
    return f"{item_id(item)} — {title}"


def anchor(item):
    """The heading's anchor as GitHub makes it, so one link works in the PDF and on the wiki."""
    return re.sub(r"[^\w\- ]", "", item_heading(item).lower()).replace(" ", "-")


def render(item, level):
    found = sections(item["body"])
    out = [f"{'#' * level} {item_heading(item)} {{#{anchor(item)} .unnumbered .unlisted}}", "",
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


def parent(item):
    """The issue number the item's trace field (see TRACE) points at."""
    found = re.search(r"#(\d+)", sections(item["body"]).get(TRACE[type_label(item)][0], ""))
    return int(found.group(1)) if found else None


def matrix(items):
    """The traceability matrix: each Goal (and the goal it refines), its scenarios and stakeholder requirements, and the
    system and quality requirements under each of those, as a table whose IDs link to the items. Rejected items are
    left out; items whose parent isn't in the report go in the last rows, under `—`."""
    items = sorted((i for i in items if status(i) != "rejected"), key=lambda i: (item_id(i), i["number"]))
    kinds = {i["number"]: type_label(i) for i in items}
    software = ("type:req-system", "type:req-quality")
    children, refines = {}, {}
    for i in items:
        if type_label(i) == "type:goal":
            for sub in re.findall(r"^- #(\d+)", sections(i["body"]).get("Refined by", ""), re.M):
                refines.setdefault(int(sub), i)
            continue
        up = parent(i)
        children.setdefault(up if kinds.get(up) == TRACE[type_label(i)][1] else None, []).append(i)

    def links(group, *types):
        return ", ".join(f"[{item_id(i)}](#{anchor(i)})" for i in group if type_label(i) in types)

    def table_rows(goal_cell, under):
        """One row per stakeholder requirement in `under`, then one for its software requirements without one;
        the goal and its scenarios fill only the first row."""
        cells = [[links([i], "type:req-stakeholder"), links(children.get(i["number"], []), *software)]
                 for i in under if type_label(i) == "type:req-stakeholder"]
        unplaced = links(under, *software)
        cells += [["—", unplaced]] if unplaced else []
        first = [goal_cell, links(under, "type:scenario")]
        return [f"| {' | '.join((first if n == 0 else ['', '']) + c)} |" for n, c in enumerate(cells or [["", ""]])]

    out = ["| Goal | Scenarios | Stakeholder requirement | System and quality requirements |", "|---|---|---|---|"]
    for g in (i for i in items if type_label(i) == "type:goal"):
        above = refines.get(g["number"])
        out += table_rows(links([g], "type:goal") + (f", refines {links([above], 'type:goal')}" if above else ""),
                    children.get(g["number"], []))
    if None in children:
        out += table_rows("—", children[None])
    return "\n".join(out)


OWNER, PROJECT, LIMIT = "FEUP-MESW0002", "24", "1000"
TYPES = {"type:goal", "type:req-stakeholder", "type:scenario", "type:req-system", "type:req-quality"}
FILES = {"3-StRS.md": "StRS:", "4-SRS.md": "SRS:"}


def records(text, paths, root):
    """Replace the `<!-- interview records -->` line with each interview record in `paths`, in order,
    its headings two levels down so each record sits under the appendix's `## Interview records`, and its
    links to other files in the repository (`root`) made into links to them on GitHub."""
    if text.count(RECORDS) != 1:
        raise ValueError(f"needs one `{RECORDS}` line")
    parts = []
    for p in paths:
        folder = Path(p).parent.relative_to(root).as_posix()
        # shortcut: also shifts a `#` line inside a code block; the records have none, so parse the Markdown if one gets one.
        record = re.sub(r"^#", "###", Path(p).read_text(), flags=re.M)
        # A target with no scheme and not starting with `#` is a file path relative to the record.
        record = re.sub(r"\]\((?![a-z][a-z0-9+.-]*:|#)([^)\s]+)\)",
                        lambda m: f"]({REPOSITORY}/blob/main/{posixpath.normpath(f'{folder}/{m[1]}')})", record)
        parts.append(record.strip())
    return text.replace(RECORDS, "\n\n".join(parts))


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
    path = Path(directory) / "5-Appendices.md"
    text = path.read_text()
    if text.count(MATRIX) != 1:
        sys.exit(f"{path}: needs one `{MATRIX}` line")
    text = text.replace(MATRIX, matrix(items))
    root = Path(__file__).resolve().parent.parent
    transcripts = sorted((root / INTERVIEWS).glob("*/03-transcript.md"))
    try:
        text = records(text, transcripts, root)
    except ValueError as error:
        sys.exit(f"{path}: {error}")
    path.write_text(text)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
