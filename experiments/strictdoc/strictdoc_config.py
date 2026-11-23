# StrictDoc config for the availability slice (RM tool experiment, #62).
# Item kinds, fields and allowed link roles are in docs/model.sgra. StrictDoc's grammar
# can't say which kind a link may point at or how many links a role needs, so this
# plugin adds those rules (decision 8 of the graph-view grilling record, minus REQ-F).
import os
import sys

from strictdoc.core.plugin import StrictDocPlugin
from strictdoc.core.project_config import ProjectConfig
from strictdoc.helpers.exception import StrictDocException

SOURCES = {"BELIEF", "FINDING"}
REQS = {"REQ_STK", "REQ_SYS", "REQ_QLT"}
MANY = None
# kind -> role -> (allowed target kinds, min links, max links)
LINKS = {
    "GOAL": {"Refines": ({"GOAL"}, 0, 1), "ComesFrom": (SOURCES, 1, MANY)},
    "REQ_STK": {"Refines": ({"GOAL"}, 1, 1), "ComesFrom": (SOURCES, 1, MANY)},
    "REQ_SYS": {"DerivesFrom": ({"REQ_STK"}, 1, 1), "ComesFrom": (SOURCES, 1, MANY)},
    "REQ_QLT": {"DerivesFrom": ({"REQ_STK"}, 1, 1), "ComesFrom": (SOURCES, 1, MANY)},
    "SCENARIO": {"Satisfies": ({"GOAL"}, 1, 1), "TracesTo": (REQS, 0, MANY)},
    "FINDING": {"BearsOn": ({"BELIEF"}, 0, MANY)},
}


def link_errors(nodes):
    """nodes: (uid, kind, [(role, target uid, target kind)]) -> list of error lines."""
    errors = []
    for uid, kind, links in nodes:
        for role, (targets, lo, hi) in LINKS.get(kind, {}).items():
            mine = [(t, tk) for r, t, tk in links if r == role]
            errors += [f"{uid}: {role} {t} is a {tk}, expected {'/'.join(sorted(targets))}"
                       for t, tk in mine if tk not in targets]
            if len(mine) < lo or (hi is not None and len(mine) > hi):
                errors.append(f"{uid}: {role} has {len(mine)} links, expected {lo}..{hi if hi is not None else 'n'}")
    return errors


class ModelCheck(StrictDocPlugin):
    def traceability_index_build_finished(self, traceability_index):
        nodes = []
        for iterator in traceability_index.document_iterators.values():
            for node, _ in iterator.all_content():
                if getattr(node, "node_type", None) in LINKS:
                    links = [(role, p.reserved_uid, p.node_type)
                             for p, role in traceability_index.get_parent_relations_with_roles(node)]
                    nodes.append((node.reserved_uid, node.node_type, links))
        errors = link_errors(nodes)
        if not errors:
            return
        report = "Model check failed:\n" + "\n".join(f"  {e}" for e in errors)
        # MODEL_CHECK=warn lets the web GUI start and HTML export finish while known gaps exist.
        if os.environ.get("MODEL_CHECK") == "warn":
            print("WARNING: " + report, file=sys.stderr)
        else:
            raise StrictDocException(report)


def create_config() -> ProjectConfig:
    return ProjectConfig(
        project_title="Availability slice (StrictDoc experiment)",
        project_features=[
            "TABLE_SCREEN", "TRACEABILITY_SCREEN", "DEEP_TRACEABILITY_SCREEN",
            "TRACEABILITY_MATRIX_SCREEN", "SEARCH", "HTML2PDF",
        ],
        user_plugin=ModelCheck(),
    )


assert link_errors([("S", "SCENARIO", [("Satisfies", "R", "REQ_STK")])]) == [
    "S: Satisfies R is a REQ_STK, expected GOAL"]
assert link_errors([("R", "REQ_SYS", [("ComesFrom", "W", "FINDING")])]) == [
    "R: DerivesFrom has 0 links, expected 1..1"]
assert link_errors([("G", "GOAL", [("ComesFrom", "B", "BELIEF")])]) == []
