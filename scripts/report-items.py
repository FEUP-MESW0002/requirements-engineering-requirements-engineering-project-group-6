#!/usr/bin/env python3
"""Fill the report's StRS and SRS sections with the Goals, requirements and scenarios from the GitHub issues,
and the appendix with their traceability matrix and the interview records.

Usage: scripts/report-items.py <dir> <wiki>
       scripts/report-items.py --parts   (the parts a marker's `show:` takes)
Rewrites <dir>/3-StRS.md and <dir>/4-SRS.md (a copy of report/), replacing each `<!-- items: <option> -->`
marker with the open issues whose Project 24 `Spec Section` is that option, and the `<!-- traceability matrix -->`
line in <dir>/5-Appendices.md with the matrix, and its `<!-- interview records -->` line with the records from
docs/11-requirements-elicitation/04-interviews/. The workshop IDs are graded from the workshop page in <wiki>, a
clone of the repository's wiki, and the matrix names its commit. Needs `gh` with a token that can
read the repository's issues and the organization's project (scopes `repo`, `read:org` and `read:project`).
"""
from collections import namedtuple
import json
import posixpath
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

MARKER = re.compile(r"^<!-- items: (.+?)(?: \| show:(.*?))? -->$", re.M)

GOAL, SCENARIO = "type:goal", "type:scenario"
REQUIREMENTS = ("type:req-stakeholder", "type:req-system", "type:req-quality")
# The parts of an item the report can show, in the order shown: each key's description and, per type label, the
# issue-form sections it takes, as (heading in the issue, label in the report). A type not listed lacks the part.
# `title` and `status` come from the issue's title and labels, and a scenario's `statement` from its title.
Part = namedtuple("Part", "description by_type")
PARTS = {k: Part(*v) for k, v in {
    # A scenario has no `title`: its statement is its title.
    "title": ("The issue's title, in italics after the ID.", dict.fromkeys((GOAL, *REQUIREMENTS), [])),
    "status": ("The `status:` label, as `**Status:** <status>`.", dict.fromkeys((GOAL, SCENARIO, *REQUIREMENTS), [])),
    "statement": ("A requirement's Statement, a goal's Goal Statement or a scenario's title, after the ID.",
                  {GOAL: [("Goal Statement", "Statement")], SCENARIO: [],
                   **dict.fromkeys(REQUIREMENTS, [("Statement", "Statement")])}),
    "criteria": ("A goal's Success Criteria / KPIs or a requirement's Acceptance Criteria.",
                 {GOAL: [("Success Criteria / KPIs", "Success criteria")],
                  **dict.fromkeys(REQUIREMENTS, [("Acceptance Criteria", "Acceptance criteria")])}),
    "rationale": ("A requirement's Rationale.", dict.fromkeys(REQUIREMENTS, [("Rationale", "Rationale")])),
    "source": ("The Source, a scenario's References.",
               {GOAL: [("Source", "Source")], SCENARIO: [("References", "Source")],
                **dict.fromkeys(REQUIREMENTS, [("Source", "Source")])}),
    "narrative": ("A scenario's Narrative.", {SCENARIO: [("Narrative", "Narrative")]}),
    "conditions": ("A scenario's pre- and post-conditions.",
                   {SCENARIO: [("Pre-Conditions / Triggers", "Pre-conditions / triggers"),
                               ("Post-Conditions", "Post-conditions")]}),
    "steps": ("A scenario's Steps.", {SCENARIO: [("Steps", "Steps"), ("Steps (optional)", "Steps")]}),
    "goal": ("The goal a scenario satisfies.", {SCENARIO: [("Goal satisfied", "Goal satisfied")]}),
}.items()}
# Per type label other than a Goal: the issue-form field holding the parent's issue number, and the parent's type.
TRACE = {SCENARIO: ("Goal satisfied", GOAL), "type:req-stakeholder": ("Derives from", GOAL),
         "type:req-system": ("Derives from", "type:req-stakeholder"),
         "type:req-quality": ("Derives from", "type:req-stakeholder")}
MATRIX = "<!-- traceability matrix -->"
RECORDS = "<!-- interview records -->"
# The interview records, each folder's `03-transcript.md`, in folder order (I1, I2, I3).
INTERVIEWS = "docs/11-requirements-elicitation/04-interviews"
REPOSITORY = "https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6"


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


def item_title(item):
    return item["title"].split(":", 1)[1].strip() if ":" in item["title"] else item["title"]


def anchor(item):
    """The id on the item's ID link, which the matrix links to."""
    return item_id(item).lower()


def parts_table():
    """The keys a marker's `show:` takes, each with its description and its issue-form headings per type label."""
    lines = []
    for key, (description, by_type) in PARTS.items():
        lines.append(f"{key}: {description}")
        lines += [f"    {kind}: {', '.join(h for h, _ in fields) or '(no form field)'}"
                  for kind, fields in by_type.items()]
    return "\n".join(lines)


def parse_show(marker, show):
    """The parts a marker shows: `statement` if it has no `show:`, every part for `show: all`."""
    if show is None:
        return {"statement"}
    keys = {k.strip() for k in show.split(",")} - {""}
    if not keys:
        raise ValueError(f"`{marker}` has an empty `show:`")
    if keys == {"all"}:
        return set(PARTS)
    if "all" in keys:
        raise ValueError(f"`{marker}` combines `all` with other parts; `all` must stand alone")
    unknown = sorted(keys - set(PARTS))
    if unknown:
        raise ValueError(f"`{marker}` shows unknown parts {unknown}; the parts are:\n{parts_table()}")
    return keys


def render(item, parts):
    """The item as a paragraph of its ID linked to its issue, then its title and statement if in `parts`, then each
    other part in `parts` that its type has and its issue fills, in PARTS order."""
    found, kind = sections(item["body"]), type_label(item)
    lead = [f"**[{item_id(item)}]({item['url']}){{#{anchor(item)}}}**"]
    blocks = []
    for key, (_, by_type) in PARTS.items():
        if key not in parts or kind not in by_type:
            continue
        if key == "title":
            lead.append(f"*{item_title(item)}*")
        elif key == "status":
            blocks.append(f"**Status:** {status(item)}")
        elif key == "statement" and not by_type[kind]:
            lead.append(item_title(item))  # a scenario has no Statement field: its statement is its title
        elif key == "statement":
            lead += [found[h] for h, _ in by_type[kind] if h in found]
        else:
            blocks += [f"**{label}**\n\n{found[h]}" for h, label in by_type[kind] if h in found]
    return "\n\n".join([" ".join(lead)] + blocks) + "\n"


def fill(text, items, options):
    """Replace each `<!-- items: <Spec Section option>[ | show: <parts>] -->` marker in a section file with its items.

    The markers must name exactly `options`, in their order. Rejected items are left out.
    Raises ValueError for an empty `show:` or an unknown part.
    Raises ValueError listing every other item with no Spec Section."""
    markers = [option for option, _ in MARKER.findall(text)]
    if markers != list(options):
        raise ValueError(f"Item markers {markers} don't match the Spec Section options {list(options)}")
    items = [i for i in items if status(i) != "rejected"]
    unplaced = [f"#{i['number']} {item_id(i)}" for i in sorted(items, key=lambda i: i["number"])
                if not i["spec_section"]]
    if unplaced:
        raise ValueError("No Spec Section on Project 24 for: " + ", ".join(unplaced))

    def replace(match):
        parts = parse_show(match.group(0), match.group(2))
        here = sorted((i for i in items if i["spec_section"] == match.group(1)),
                      key=lambda i: (item_id(i), i["number"]))
        return "\n".join(render(i, parts) for i in here).rstrip("\n")
    return MARKER.sub(replace, text)


def parent(item):
    """The issue number the item's trace field (see TRACE) points at."""
    found = re.search(r"#(\d+)", sections(item["body"]).get(TRACE[type_label(item)][0], ""))
    return int(found.group(1)) if found else None


# Evidence is graded per cited ID on two axes ([ADR 0007](docs/adr/0007-evidence-graded-per-id-on-two-axes.md)):
# (value, label in the matrix, meaning), strongest or most settled first. The matrix's legend is printed from these.
ORIGINS = [("Real stakeholder", "real", "someone speaking as themselves, such as the FEUP student (generic)."),
           ("Regulation", "regulation", "a law, whose authority is a stakeholder (ISO/IEC/IEEE 29148:2018 §5.2.2)."),
           ("Standard", "standard", "a published standard or catalog the team chose to apply, such as OWASP ASVS."),
           ("Role-played stakeholder", "role-played",
            "a person playing a stakeholder they are not, as the fellow students in the elicitation workshop."),
           ("AI-simulated stakeholder", "AI-simulated",
            "a chatbot persona answering as a stakeholder, as in Interviews 1 to 3."),
           ("Team", "team", "the team's own beliefs, analysis and decisions.")]
CERTAINTIES = [("Confirmed", "confirmed", "checked with the people it came from, with a record of the check."),
               ("Stated", "stated", "said but not checked."),
               ("Open question", "open question", "raised but not answered."),
               ("Assumption", "assumption", "taken as true without being said, such as a belief."),
               ("Rejected", "rejected", "checked and found wrong.")]
REAL, REGULATION, STANDARD, ROLE_PLAYED, AI_SIMULATED, TEAM = (o[0] for o in ORIGINS)
CONFIRMED, STATED, OPEN_QUESTION, ASSUMPTION, REJECTED = (c[0] for c in CERTAINTIES)
# The interviews whose findings are cited F-I<n>-…: I1–I3 were ChatGPT personas.
SESSIONS = {"1": AI_SIMULATED, "2": AI_SIMULATED, "3": AI_SIMULATED}
ELICITATION = "docs/11-requirements-elicitation"


def strongest(grades):
    """The strongest Origin, then the most settled Certainty within that Origin."""
    order = [o[0] for o in ORIGINS], [c[0] for c in CERTAINTIES]
    return min(grades, key=lambda g: (order[0].index(g[0]), order[1].index(g[1])))


# The wiki page holding the workshop record (R, W and Obs); its title has a Unicode dash (U+2010).
WORKSHOP_PAGE = "Workshop-1-‐-Requirements-Elicitation"
R_ORIGINS = {"Real": REAL, "Role-played": ROLE_PLAYED}
# An Obs note's speaker label: the roles were role-played, the generic student spoke as themselves, and the
# team's own notes are Team.
SPEAKERS = {"generic student": REAL, "seeker": ROLE_PLAYED, "provider": ROLE_PLAYED, "aefeup": ROLE_PLAYED,
            **dict.fromkeys(["alef", "pedro", "nádia", "daniel", "joão"], TEAM)}
W_TYPES = {"Assumption", "Requirement", "Requested solution", "Open question", "Out of scope"}
W_HEADER = "| ID | Type | Statement | Source (record #) | Validation status | Read-back evidence |"


def speaker_label(text):
    """An observer's note label as compared, such as `provider overall` for `Provider, overall`."""
    return text.replace(",", "").strip().lower()


def workshop(page):
    """Parse the wiki's workshop page into a lookup from a workshop ID (R, W or Obs) to its grade, (Origin, Certainty),
    or None if it is defined nowhere; the warnings about missing metadata, which the lookup adds to as it grades
    (an R without Origin is role-played, an Obs that doesn't resolve is Team, and a W marked Confirmed without
    read-back evidence is Stated); and the IDs of the Out of scope Ws.
    Raises ValueError if the page's format has changed."""
    def section(heading):
        found = re.search(rf"^{re.escape(heading)}[ \t]*\n(.*?)(?=^#{{1,{heading.index(' ')}}} |\Z)", page, re.M | re.S)
        if not found:
            raise ValueError(f"workshop page: no `{heading}` section")
        return found[1]

    warnings = []

    def warn(text):
        if text not in warnings:
            warnings.append(text)

    origins = {}
    for rid, body in re.findall(r"^### (R\d+)[ \t]*\n(.*?)(?=^#|\Z)", section("## Elicitation record"), re.M | re.S):
        fields = dict(re.findall(r"^- \*\*(.+?):\*\* *(.*?)\s*$", body, re.M))
        missing = [f for f in ("Stakeholder", "Classification", "Recorded by") if not fields.get(f)]
        if missing:
            raise ValueError(f"workshop page: {rid} has no {', '.join(missing)} bullet")
        if "Origin" in fields and fields["Origin"] not in R_ORIGINS:
            raise ValueError(f"workshop page: {rid} has Origin `{fields['Origin']}`, not one of {list(R_ORIGINS)}")
        origins[rid] = R_ORIGINS.get(fields.get("Origin"))
    if not origins:
        raise ValueError("workshop page: no `### R<n>` entries")

    # Each note's (time, the rest of its label), such as ("~09:53", "seeker") or ("", "provider overall").
    notes = [(found[1] or "", speaker_label(found[2]))
             for found in re.finditer(r"^- \*\*(?:(~\d{1,2}:\d\d),? *)?(.*?)\.\*\*", section("### Observer's record"),
                                      re.M)]

    w_rows = {}
    table = section("## Candidate findings and validation")
    if W_HEADER not in table:
        raise ValueError(f"workshop page: the W table's header is not `{W_HEADER}`")
    for line in table.splitlines():
        if re.match(r"\| W-\d+ \|", line):
            wid, kind, _, cites, validation, read_back = [c.strip() for c in line.strip().strip("|").split("|")]
            if kind not in W_TYPES or not re.match(r"Confirmed|Open|Rejected", validation):
                raise ValueError(f"workshop page: {wid} has Type `{kind}` and Validation status `{validation}`")
            w_rows[wid] = kind, cites, validation, read_back

    def obs(cid, warn=warn):
        found = re.fullmatch(r"Obs(?: (~\d{1,2}:\d\d)|, (.+))", cid)
        if not found:
            return (TEAM, STATED) if cid == "Obs" else None
        time, label = found[1], found[2] and speaker_label(found[2])
        matches = [speaker for t, speaker in notes if (t == time if time else speaker == label)]
        # A note's speaker is its label's first part ("provider overall" was said by the provider).
        origin = next((o for s, o in SPEAKERS.items() if len(matches) == 1
                       and (matches[0] == s or matches[0].startswith(s + " "))), None)
        if origin is None:
            warn(f"{cid} resolves to {len(matches)} observer's notes, none with a known speaker, so graded as {TEAM}"
                 if len(matches) != 1 else f"{cid} has no known speaker, so graded as {TEAM}")
            origin = TEAM
        return origin, STATED

    def r(rid, warn=warn):
        if rid not in origins:
            return None
        if origins[rid] is None:
            warn(f"{rid} has no Origin bullet on the workshop page, so graded as {ROLE_PLAYED}")
        return origins[rid] or ROLE_PLAYED, STATED

    def w(wid, warn=warn):
        if wid not in w_rows:
            return None
        kind, cites, validation, read_back = w_rows[wid]
        cited = [p for part in cites.split(";") for p in ([part] if part.strip().startswith("Obs")
                                                          else part.split(","))]
        grades = []
        for cid in (c.strip() for c in cited):
            if re.fullmatch(r"R\d+|Obs.*", cid):
                g = r(cid, warn) if cid.startswith("R") else obs(cid, warn)
                if g is None:
                    raise ValueError(f"workshop page: {wid} cites {cid}, which is defined nowhere")
                grades.append(g)
        origin = strongest(grades or [(TEAM, STATED)])[0]
        if validation.startswith("Rejected"):
            return origin, REJECTED
        if kind in (OPEN_QUESTION, ASSUMPTION):
            return origin, kind
        if validation.startswith("Confirmed"):
            if read_back:
                return origin, CONFIRMED
            warn(f"{wid} is marked Confirmed but names no read-back evidence, so graded as {STATED}")
        return origin, STATED

    def lookup(cid):
        return r(cid) if re.fullmatch(r"R\d+", cid) else w(cid) if cid.startswith("W-") else obs(cid)
    for wid in w_rows:  # a W citing an ID defined nowhere fails now, not when it's first cited; it warns once cited
        w(wid, warn=lambda text: None)
    return lookup, warnings, {wid for wid, row in w_rows.items() if row[0] == "Out of scope"}


def finding_rows(root):
    """Each finding's (ID, category, validation status) from the findings logs: the rows of a `| **F-…** |` table,
    whose category is the cell's last bold text and whose status is the last cell, and the `### F-…` sections."""
    for path in sorted((Path(root) / ELICITATION).rglob("05-synthesis.md")):
        text = path.read_text()
        for line in text.splitlines():
            found = re.match(r"\| \*\*(F-I\d+-\d+)\*\*(.*)\|$", line)
            if found:
                cells = found[2].split("|")
                yield found[1], re.findall(r"\*\*(.+?)\*\*", cells[0])[-1], cells[-1].strip()
        parts = re.split(r"^### (F-I\d+-\d+)[ \t]*$", text, flags=re.M)
        for fid, body in zip(parts[1::2], parts[2::2]):
            fields = dict(re.findall(r"^#### (.+?)\n+(.*?)\s*(?=^#|\Z)", body, re.M | re.S))
            yield fid, fields.get("Category", ""), fields.get("Validation status", "")


def definitions(root, workshop):
    """A lookup from each cited ID to its grade, (Origin, Certainty), or None if the ID is defined nowhere, and the
    warnings about definitions missing metadata, which grade conservatively. Findings are graded from their log rows,
    beliefs (`**B<n>.**` in the context document) as team assumptions, and workshop IDs by `workshop`."""
    grades, warnings = {}, []
    context = Path(root) / ELICITATION / "01-context.md"
    for belief in re.findall(r"\*\*(B\d+)\.\*\*", context.read_text() if context.exists() else ""):
        grades[belief] = TEAM, ASSUMPTION
    for fid, category, validation in finding_rows(root):
        sessions = re.match(r"F-I(\d+)-", fid)[1]
        if all(s in SESSIONS for s in sessions):
            origin = strongest((SESSIONS[s], STATED) for s in sessions)[0]
        else:
            origin = TEAM
            warnings.append(f"{fid}: interview(s) {sessions} not in SESSIONS, so graded as {TEAM}")
        status, _, cited = validation.partition("(")
        status = status.strip().lower()
        # shortcut: a confirmer is looked up as a workshop ID only; widen it if a finding is confirmed by another.
        confirmers = [g for g in (workshop(c.strip()) for c in cited.rstrip(")").split(",")) if g]
        if status == "rejected":
            certainty = REJECTED
        elif status == "confirmed" and confirmers:
            origin, certainty = strongest(confirmers)[0], CONFIRMED
        else:
            certainty = STATED
            if status != "open":
                warnings.append(f"{fid}: validation status `{validation}` is not open, rejected, or confirmed "
                                "citing what confirmed it, so graded as stated")
        category = re.match(r"[^(]*", category)[0].strip()
        if certainty != REJECTED and category in (OPEN_QUESTION, ASSUMPTION):
            certainty = category
        grades[fid] = origin, certainty
    return (lambda cid: grades.get(cid) or workshop(cid)), warnings


ARTEFACT = r"(?:G|SCN|REQ-(?:STK|SYS|QLT))-\d+"
# One ID at the start of a Source line: an issue (`#12`, `#12 REQ-STK-001`, `G-001 (#54)`) or an elicitation ID.
CITED = re.compile(rf"\s*(?:#(\d+)(?:\s+{ARTEFACT})?|({ARTEFACT})(?:\s*\(#(\d+)\))?"
                   r"|(F-I\d+-\d+|W-\d+|R\d+|B\d+|Obs(?: ~\d{1,2}:\d\d|, [^\W\d_][^,;:()\n]*?(?=\s*(?:[,;:()]|\band\b|$)))?))"
                   r"\s*(?:,|and\b)?")
# Source lines graded as a whole, by how they start (docs/agents/issue-tracker.md).
WHOLE = [(re.compile(r"Team analysis\b"), (TEAM, ASSUMPTION)), (re.compile(r"Standard:"), (STANDARD, STATED)),
         (re.compile(r"GDPR\b|Regulation \(EU\)|Lei\b"), (REGULATION, STATED))]


def source(item):
    """The item's source text, from the form field PARTS["source"] names for its type (a scenario's References)."""
    found = sections(item["body"])
    return next((found[h] for h, _ in PARTS["source"].by_type.get(type_label(item), []) if h in found), "")


def citations(text):
    """A Source's citations: the elicitation IDs (or `Team analysis`, `Standard: …`, a regulation) each line starts
    with, the issues it cites (numbers or IDs), whether it has a `Team decision` line, and whether it has a
    `Stakeholder:` line, which is not a Source form and is dropped. Text after the leading IDs, such as
    `(open question)` or a finding's belief tags, is ignored."""
    cited, issues, team_decision, stakeholder = [], [], False, False
    for line in text.splitlines():
        line = re.sub(r"^\s*[-*]\s*", "", line)
        if "Team decision" in line:
            team_decision = True
            continue
        if line.startswith("Stakeholder:"):
            stakeholder = True
            continue
        whole = next((grade for pattern, grade in WHOLE if pattern.match(line)), None)
        if whole:
            cited.append((line.split(":")[0], whole))
            continue
        line = re.sub(r"^[A-Z][A-Za-z ]*:", "", line)  # a label such as `Source:` or `Goal:`
        while found := CITED.match(line):
            if not found[0].strip():
                break
            issues += [x for x in (found[1], found[2], found[3]) if x]
            cited += [(found[4], None)] if found[4] else []
            line = line[found.end():]
    return cited, issues, team_decision, stakeholder


def evidence(items, lookup, out_of_scope=()):
    """Each item's Evidence, by issue number, as (Origin, Certainty, whether a Team decision set a value), and the
    warnings about it. Each cited ID is graded by `lookup` (see `definitions`), and citing a rejected ID or one in
    `out_of_scope` warns; an item citing none, and only its
    parents, takes the strongest parent's grade; one citing nothing is a team assumption.
    Raises ValueError listing every cited ID defined nowhere."""
    by_number = {i["number"]: i for i in items}
    by_id = {item_id(i): i["number"] for i in items}
    found, warnings, undefined = {}, [], []

    def grade(item):
        n = item["number"]
        if n in found:
            return found[n]
        found[n] = (TEAM, ASSUMPTION, False)  # also ends a cycle of parents
        cited, issues, team_decision, stakeholder = citations(source(item))
        if stakeholder:
            warnings.append(f"#{n} {item_id(item)} has a `Stakeholder:` Source line, which is not a Source")
        grades = []
        for cid, whole in cited:
            g = whole or lookup(cid)
            if g is None:
                undefined.append(f"#{n} {item_id(item)} cites {cid}")
                continue
            if g[1] == REJECTED:
                warnings.append(f"#{n} {item_id(item)} cites rejected {cid}")
            if cid in out_of_scope:
                warnings.append(f"#{n} {item_id(item)} cites out-of-scope {cid}")
            if cid == "Obs":
                warnings.append(f"#{n} {item_id(item)} cites an Obs with no time or speaker, so graded as {TEAM}")
            grades.append(g)
        parents = set(map(int, re.findall(r"#(\d+)", sections(item["body"]).get(TRACE.get(type_label(item),
                                                                                           ("",))[0], ""))))
        cites = {int(x) if x.isdigit() else by_id.get(x) for x in issues}
        if not grades and cites and cites <= parents:
            grades = [grade(by_number[p])[:2] for p in cites if p in by_number]
        elif not grades and not team_decision:
            warnings.append(f"#{n} {item_id(item)} Source cites nothing gradable, so graded as {TEAM}, {ASSUMPTION}")
        found[n] = (*strongest(grades or [(TEAM, ASSUMPTION)]), team_decision)
        return found[n]

    for i in items:
        grade(i)
    if undefined:
        raise ValueError("Source cites an ID defined nowhere: " + "; ".join(undefined))
    warnings += [f"#{i['number']} {item_id(i)} is {found[i['number']][0]} evidence with no Rationale"
                 for i in items if found[i["number"]][0] in (TEAM, STANDARD)
                 and type_label(i) != SCENARIO and not sections(i["body"]).get("Rationale")]
    return found, warnings


def evidence_text(grade):
    """A grade as the matrix shows it, such as `role-played, stated; value: team`."""
    labels = {value: label for value, label, _ in ORIGINS + CERTAINTIES}
    return f"{labels[grade[0]]}, {labels[grade[1]]}" + ("; value: team" if grade[2] else "")


def legend():
    """The matrix's legend, printed from the tables the grader uses."""
    def values(table):
        return [f"- **{label}** ({value}): {meaning}" for value, label, meaning in table]
    return "\n".join([
        "Each item's **Evidence** is written `ID: origin, certainty`, graded from where each ID its Source cites is "
        "defined ([ADR 0007]"
        f"({REPOSITORY}/blob/main/docs/adr/0007-evidence-graded-per-id-on-two-axes.md)): the strongest origin among "
        "them, then the most settled certainty within that origin. An item citing only its parents takes the "
        "strongest parent's evidence.", "", "**Origin**, who a cited statement comes from, strongest first:", "",
        *values(ORIGINS), "", "**Certainty**, how settled it is, most settled first:", "", *values(CERTAINTIES), "",
        "`value: team` marks a Source with a Team decision: the evidence covers the need, but the team chose the "
        "value."])


def matrix(items, grades, wiki_commit=None):
    """The traceability matrix: each Goal (and the goal it refines), its scenarios and stakeholder requirements, and the
    system and quality requirements under each of those or straight under the goal, as a table whose IDs link to the
    items, with the Evidence of the items new in each row (`grades`, by issue number, from `evidence`), then its legend
    and the wiki commit the workshop IDs were graded against. Rejected items are left out; items whose parent isn't in
    the report go in the last rows, under `—`."""
    items = sorted((i for i in items if status(i) != "rejected"), key=lambda i: (item_id(i), i["number"]))
    kinds = {i["number"]: type_label(i) for i in items}
    software = ("type:req-system", "type:req-quality")
    children, refines = {}, {}
    for i in items:
        if type_label(i) == GOAL:
            for sub in re.findall(r"^- #(\d+)", sections(i["body"]).get("Refined by", ""), re.M):
                refines.setdefault(int(sub), i)
            continue
        up = parent(i)
        # A system or quality requirement may derive straight from a goal, with `—` for its stakeholder requirement.
        expected = {TRACE[type_label(i)][1], "type:goal"} if type_label(i) in software else {TRACE[type_label(i)][1]}
        has_row = kinds.get(up) in expected
        children.setdefault(up if has_row else None, []).append(i)

    def links(group, *types):
        return ", ".join(f"[{item_id(i)}](#{anchor(i)})" for i in group if type_label(i) in types)

    def table_rows(goal, goal_cell, under):
        """One row per stakeholder requirement in `under`, then one for its software requirements without one;
        the goal and its scenarios fill only the first row."""
        groups = [([i], [c for c in children.get(i["number"], []) if type_label(c) in software])
                  for i in under if type_label(i) == "type:req-stakeholder"]
        unplaced = [i for i in under if type_label(i) in software]
        groups += [([], unplaced)] if unplaced else []
        scenarios = [i for i in under if type_label(i) == SCENARIO]
        out = []
        for n, (stakeholder, below) in enumerate(groups or [([], [])]):
            shown = (goal + scenarios if n == 0 else []) + stakeholder + below
            cells = [goal_cell, links(scenarios, SCENARIO)] if n == 0 else ["", ""]
            cells += [links(stakeholder, "type:req-stakeholder") or ("—" if below else ""), links(below, *software),
                      "; ".join(f"{item_id(i)}: {evidence_text(grades[i['number']])}" for i in shown)]
            out.append(f"| {' | '.join(cells)} |")
        return out

    out = ["| Goal | Scenarios | Stakeholder requirement | System and quality requirements | Evidence |",
           "|---|---|---|---|---|"]
    for g in (i for i in items if type_label(i) == GOAL):
        above = refines.get(g["number"])
        out += table_rows([g], links([g], GOAL) + (f", refines {links([above], GOAL)}" if above else ""),
                          children.get(g["number"], []))
    if None in children:
        out += table_rows([], "—", children[None])
    graded = (f"\n\nWorkshop IDs (R, W and Obs) are graded against the workshop wiki page at commit "
              f"[`{wiki_commit[:7]}`]({REPOSITORY}/wiki/{quote(WORKSHOP_PAGE)}/{wiki_commit})." if wiki_commit else "")
    return "\n".join(out) + "\n\n" + legend() + graded


OWNER, PROJECT = "FEUP-MESW0002", "24"
TYPES = {GOAL, SCENARIO, *REQUIREMENTS}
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


def gh(path):
    """Every entry of the list at `path` in GitHub's REST API, from all its pages.
    REST, because GraphQL, which `gh project` and `gh issue` use, has a separate hourly limit per user, and the
    token's owner can use that up outside the build."""
    pages = json.loads(subprocess.run(["gh", "api", "--paginate", "--slurp", path], check=True,
                                      stdout=subprocess.PIPE, text=True).stdout)
    return [entry for page in pages for entry in page]


def fetch():
    """The Spec Section options in board order, and the open Goal, requirement and scenario issues."""
    project = f"orgs/{OWNER}/projectsV2/{PROJECT}"
    field = next((f for f in gh(f"{project}/fields?per_page=100") if f["name"] == "Spec Section"), None)
    if not field:
        return [], []
    options = [o["name"]["raw"] for o in field["options"]]
    # Each entry then holds only this field, with a null value where the board has none.
    board = gh(f"{project}/items?per_page=100&fields={field['id']}")
    placed = {i["content"].get("html_url"): i["fields"][0]["value"]["name"]["raw"]
              for i in board if i["fields"][0]["value"]}
    # Closed issues were merged into or replaced by others; the board's views hide them too.
    issues = gh(f"repos/{REPOSITORY.removeprefix('https://github.com/')}/issues?state=open&per_page=100")
    items = [{"number": i["number"], "title": i["title"], "body": i["body"] or "", "url": i["html_url"],
              "labels": [l["name"] for l in i["labels"]], "spec_section": placed.get(i["html_url"])}
             for i in issues if "pull_request" not in i and any(l["name"] in TYPES for l in i["labels"])]
    return options, items


def main(directory, wiki):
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
    root = Path(__file__).resolve().parent.parent
    try:
        workshop_lookup, wiki_warnings, out_of_scope = workshop((Path(wiki) / f"{WORKSHOP_PAGE}.md").read_text())
        lookup, warnings = definitions(root, workshop_lookup)
        grades, evidence_warnings = evidence([i for i in items if status(i) != "rejected"], lookup, out_of_scope)
    except (OSError, ValueError) as error:
        sys.exit(f"Evidence: {error}")
    for warning in warnings + evidence_warnings + wiki_warnings:
        print(f"warning: {warning}", file=sys.stderr)
    commit = subprocess.run(["git", "-C", wiki, "rev-parse", "HEAD"], check=True, stdout=subprocess.PIPE,
                            text=True).stdout.strip()
    text = text.replace(MATRIX, matrix(items, grades, commit))
    transcripts = sorted((root / INTERVIEWS).glob("*/03-transcript.md"))
    try:
        text = records(text, transcripts, root)
    except ValueError as error:
        sys.exit(f"{path}: {error}")
    path.write_text(text)


if __name__ == "__main__":
    if sys.argv[1:] == ["--parts"]:
        print(parts_table())
        sys.exit()
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
