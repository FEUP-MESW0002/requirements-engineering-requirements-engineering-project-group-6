# Availability slice

The `area:availability` items, ported from the GitHub issues for the requirements management tool experiment. The model (item kinds, link kinds and their allowed targets and counts, required fields) is declared once in `conf.py`.

```{toctree}
:maxdepth: 1
items/goals
items/requirements
items/scenarios
items/sources
```

## Traceability graph

Known gaps are outlined in red.

```{needflow}
:filter: type != "belief"
:show_link_names:
:highlight: type == "scn" and not any(t.startswith("G-") for t in satisfies)
```

## Known trace gaps

Scenarios whose "Goal satisfied" names something other than a goal. `sphinx-build -W` also fails on each of them (`needs.link_target_type`).

```{needtable}
:filter: type == "scn" and not any(t.startswith("G-") for t in satisfies)
:columns: id, title, satisfies, issue
:style: table
```

## Traceability matrix

```{needtable}
:types: goal, stk, sys, qlt, scn
:columns: id, title, type, refines, derives_from, satisfies, traces_to, comes_from, refines_back as "refined by", derives_from_back as "derived into", satisfies_back as "satisfied by", traces_to_back as "traced by"
:style: table
```

## Sources

```{needtable}
:types: belief, finding
:columns: id, title, status, bears_on, comes_from_back as "source of", doc
:style: table
```
