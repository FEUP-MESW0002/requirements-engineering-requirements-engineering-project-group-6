# The Pohl schema (grilling record 2026-11-21, decisions 13-16, 20-21), declared once. `sphinx-build -W` checks it.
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
]

needs_links = {
    "super_goal": {"incoming": "sub-goals", "outgoing": "super-goal", "color": "#B07D2B"},
    "requires": {"incoming": "required by", "outgoing": "requires", "color": "#286983", "style": "dashed"},
    "supports": {"incoming": "supported by", "outgoing": "supports", "color": "#40A02B", "style": "dashed"},
    "obstructs": {"incoming": "obstructed by", "outgoing": "obstructs", "color": "#D20F39", "style": "dashed"},
    "conflicts_with": {"incoming": "conflicts with", "outgoing": "conflicts with", "color": "#D20F39"},
    "equivalent_to": {"incoming": "equivalent to", "outgoing": "equivalent to", "color": "#888888"},
}

# Rules the schema can't state: each fails the build under -W.
needs_warnings_always_warn = True
needs_warnings = {
    "goal_without_name": 'type == "goal" and not title',
    "goal_without_description": 'type == "goal" and not content.strip()',
    "goal_with_subgoals_but_no_decomposition": 'type == "goal" and super_goal_back and decomposition not in ("AND", "OR")',
}
