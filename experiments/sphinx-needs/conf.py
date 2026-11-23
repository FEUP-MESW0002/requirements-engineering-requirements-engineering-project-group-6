# Requirements model of decision 8 (graph-view grilling record), minus REQ-F, declared once here.
project = "Availability slice (sphinx-needs experiment)"
extensions = ["myst_parser", "sphinx_needs", "sphinx.ext.graphviz"]
needs_flow_engine = "graphviz"
graphviz_output_format = "svg"
myst_enable_extensions = ["colon_fence"]
exclude_patterns = ["_build", ".venv", "RESULTS.md", "screenshots"]
needs_id_required = True
needs_id_regex = r"^[A-Z][A-Z0-9-]*[0-9]$"
needs_build_json = True

one = {"minItems": 1, "maxItems": 1}
some = {"minItems": 1}

needs_fields = {
    "status": {"schema": {"type": "string", "enum": ["proposed", "accepted", "rejected", "open", "confirmed"]}},
    "area": {"schema": {"type": "string", "enum": ["availability"]}},
    "priority": {"schema": {"type": "string", "enum": ["low", "medium", "high"]}},
    "refinement": {"schema": {"type": "string", "enum": ["AND", "OR", "leaf"]}},
    "kind": {"schema": {"type": "string", "enum": ["main", "alternative", "negative"]}},
    "issue": {"schema": {"type": "integer", "minimum": 1}},
    "doc": {"schema": {"type": "string", "format": "uri"}},
}

needs_types = [
    {"directive": "goal", "title": "Goal", "prefix": "G-", "color": "#F6C177",
     "id_regex": r"G-\d{3}$",
     "fields": {"refinement": {"nullable": False}, "area": {"nullable": False}, "issue": {"nullable": False}},
     "links": {"refines": {"target_types": ["goal"], "schema": {"maxItems": 1}},
               "comes_from": {"target_types": ["belief", "finding"], "schema": some}}},
    {"directive": "req", "title": "Requirement", "prefix": "REQ-", "color": "#9CCFD8",
     "id_regex": r"REQ-(STK|SYS|QLT)-\d{3}$",
     "fields": {"area": {"nullable": False}, "issue": {"nullable": False}},
     "links": {"comes_from": {"target_types": ["belief", "finding"], "schema": some}}},
    {"directive": "stk", "title": "Stakeholder requirement", "prefix": "REQ-STK-", "inherits": "req",
     "color": "#9CCFD8", "id_regex": r"REQ-STK-",
     "links": {"refines": {"target_types": ["goal"], "schema": one}}},
    {"directive": "sys", "title": "System requirement", "prefix": "REQ-SYS-", "inherits": "req",
     "color": "#C4A7E7", "id_regex": r"REQ-SYS-",
     "links": {"derives_from": {"target_types": ["stk"], "schema": one}}},
    {"directive": "qlt", "title": "Quality requirement", "prefix": "REQ-QLT-", "inherits": "req",
     "color": "#EBBCBA", "id_regex": r"REQ-QLT-",
     "links": {"derives_from": {"target_types": ["stk"], "schema": one}}},
    {"directive": "scn", "title": "Scenario", "prefix": "SCN-", "color": "#A6DA95",
     "id_regex": r"SCN-\d{3}$",
     "fields": {"kind": {"nullable": False}, "area": {"nullable": False}, "issue": {"nullable": False}},
     "links": {"satisfies": {"target_types": ["goal"], "schema": one},
               "traces_to": {"target_types": ["req"]}}},
    # Read-only kinds: declared by hand, each linking to where the elicitation docs define it.
    {"directive": "belief", "title": "Belief", "prefix": "B", "color": "#DDDDDD",
     "id_regex": r"B\d+$", "fields": {"doc": {"nullable": False}}},
    {"directive": "finding", "title": "Finding", "prefix": "F-", "color": "#EEEEEE",
     "id_regex": r"(F-I\d+-\d{2}|W-\d{2})$", "fields": {"doc": {"nullable": False}},
     "links": {"bears_on": {"target_types": ["belief"]}}},
]

needs_links = {
    "refines": {"incoming": "refined by", "outgoing": "refines", "color": "#B07D2B"},
    "derives_from": {"incoming": "derived into", "outgoing": "derives from", "color": "#286983"},
    "satisfies": {"incoming": "satisfied by", "outgoing": "satisfies", "color": "#40A02B"},
    "traces_to": {"incoming": "traced by", "outgoing": "traces to", "color": "#888888", "style": "dashed"},
    "comes_from": {"incoming": "source of", "outgoing": "comes from", "color": "#AAAAAA", "style": "dotted"},
    "bears_on": {"incoming": "borne on by", "outgoing": "bears on", "color": "#AAAAAA", "style": "dotted"},
}
html_theme_options = {"page_width": "1400px"}
