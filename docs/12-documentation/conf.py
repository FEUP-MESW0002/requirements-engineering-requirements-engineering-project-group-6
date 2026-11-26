# The Pohl schema (grilling record 2026-11-21, decisions 13-22), declared once. `sphinx-build -W` checks it.
project = "Requirements documentation (Pohl)"
root_doc = "README"
extensions = ["myst_parser", "sphinx_needs", "sphinx.ext.graphviz"]
myst_enable_extensions = ["colon_fence"]
exclude_patterns = ["_build", ".venv", "templates", "issues", "requirements.txt"]
needs_flow_engine = "graphviz"
graphviz_output_format = "svg"
needs_id_required = True
needs_id_regex = r"^[GSR]-[1-9][0-9]*$"  # decision 14: G-<n>, S-<n>, R-<n>, no category
needs_build_json = True

text = {"schema": {"type": "string", "minLength": 1}}
optional_text = {"schema": {"type": "string"}, "default": "—"}  # decision 13: "—" until a later pass


def choice(*values):
    return {"schema": {"type": "string", "enum": [*values, "—"]}, "default": "—"}


needs_fields = {
    # Basic attributes (Tab. 8-1, Hint 8-1); the name is the title and the description the content.
    "source": text,
    "responsible": text,
    # Management and context attributes
    "authors": optional_text,
    "priority": optional_text,
    "criticality": optional_text,
    "using": optional_text,
    # Goal attributes
    "level": choice("product", "system", "usage"),
    "decomposition": choice("AND", "OR"),
    "negotiation": {"schema": {"type": "string", "enum": ["unknown", "conflicting", "in agreement", "agreed"]},
                    "default": "in agreement"},
    # Scenario type (Tab. 11-2 row 11, decision 17): goal satisfaction and variant are required, the rest optional
    "goal_satisfaction": {"schema": {"type": "string", "enum": [
        "positive", "allowed negative", "forbidden negative", "misuse"]}},
    "variant": {"schema": {"type": "string", "enum": ["main", "alternative", "exception"]}},
    "abstraction": choice("instance", "type"),
    "interaction": choice("system-internal", "interaction", "context"),
    "state": choice("current", "desired"),
    "purpose": choice("descriptive", "exploratory", "explanatory"),
    # Requirement attributes (decision 18; Tab. 18-2, Definitions 2-3 to 2-5): no stakeholder type (ADR-0005)
    "req_type": {"schema": {"type": "string", "enum": ["functional", "quality", "constraint"]}},
    "quality_property": optional_text,  # quality requirements only, e.g. a Tab. 2-1 property such as availability
    "context_facet": {"schema": {"type": "array", "items": {"type": "string", "enum": [
        "subject", "usage", "IT system", "development"]}}},
    "reason": optional_text,
    # Every artefact (decisions 14, 15)
    "areas": {"schema": {"type": "array", "items": {"type": "string", "enum": [
        "trust-and-safety", "ratings", "availability", "channel", "needs", "payment"]}}},
    "issues": {"schema": {"type": "array", "items": {"type": "integer", "minimum": 1}}},
}

goal = {"target_types": ["goal"]}
needs_types = [
    {"directive": "goal", "title": "Goal", "prefix": "G-", "color": "#F6C177", "id_regex": r"G-",
     "fields": {"source": {"nullable": False}, "responsible": {"nullable": False}},
     "links": {"super_goal": {**goal, "schema": {"maxItems": 1}},
               "requires": goal, "supports": goal, "obstructs": goal,
               "conflicts_with": goal, "equivalent_to": goal}},
    {"directive": "scenario", "title": "Scenario", "prefix": "S-", "color": "#9CCFD8", "id_regex": r"S-",
     "fields": {name: {"nullable": False} for name in ("source", "responsible", "goal_satisfaction", "variant")},
     "links": {"satisfies": goal,  # at least one: needs_warnings below, the schema skips empty links
               "main_scenario": {"target_types": ["scenario"], "schema": {"maxItems": 1}}}},
    {"directive": "requirement", "title": "Requirement", "prefix": "R-", "color": "#C4A7E7", "id_regex": r"R-",
     "fields": {name: {"nullable": False} for name in ("source", "responsible", "req_type")},
     "links": {"traces_to": {"target_types": ["goal", "scenario"]},  # at least one: needs_warnings below
               "depends_on": {"target_types": ["requirement"]}}},
]

needs_links = {
    "super_goal": {"incoming": "sub-goals", "outgoing": "super-goal", "color": "#B07D2B"},
    "requires": {"incoming": "required by", "outgoing": "requires", "color": "#286983", "style": "dashed"},
    "supports": {"incoming": "supported by", "outgoing": "supports", "color": "#40A02B", "style": "dashed"},
    "obstructs": {"incoming": "obstructed by", "outgoing": "obstructs", "color": "#D20F39", "style": "dashed"},
    "conflicts_with": {"incoming": "conflicts with", "outgoing": "conflicts with", "color": "#D20F39"},
    "satisfies": {"incoming": "scenarios", "outgoing": "goals", "color": "#56949F"},
    "main_scenario": {"incoming": "alternatives and exceptions", "outgoing": "main scenario", "color": "#907AA9"},
    "traces_to": {"incoming": "requirements", "outgoing": "elicited from", "color": "#907AA9"},
    "depends_on": {"incoming": "needed by", "outgoing": "depends on", "color": "#286983", "style": "dashed"},
    "equivalent_to": {"incoming": "equivalent to", "outgoing": "equivalent to", "color": "#888888"},
}

# Rules the schema can't state: each fails the build under -W.
needs_warnings_always_warn = True
needs_warnings = {
    "goal_without_name": 'type == "goal" and not title',
    "goal_without_description": 'type == "goal" and not content.strip()',
    "goal_with_subgoals_but_no_decomposition": 'type == "goal" and super_goal_back and decomposition not in ("AND", "OR")',
    "scenario_without_name": 'type == "scenario" and not title',
    "scenario_without_description": 'type == "scenario" and not content.strip()',
    "scenario_without_goal": 'type == "scenario" and not satisfies',  # decision 21: a scenario satisfies at least one goal
    "requirement_without_name": 'type == "requirement" and not title',
    "requirement_without_description": 'type == "requirement" and not content.strip()',
    "requirement_without_trace": 'type == "requirement" and not traces_to',  # decision 21: traces to a scenario or goal
    "quality_requirement_without_property": 'type == "requirement" and req_type == "quality" and quality_property in ("", "—")',
}
