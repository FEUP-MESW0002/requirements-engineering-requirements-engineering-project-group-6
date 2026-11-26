# S-<n>: <Name>

<!-- Copy to scenarios/S-<n>-<slug>.md. Fill the basic attributes (source, responsible, short description, goal satisfaction, variant, goals) first; leave the others "—" until a later pass. Rules: docs/references/pohl-2010/scenarios.md -->

```{scenario} <Name>
:id: S-<n>
:source: <stakeholder, document or system the scenario comes from>
:responsible: <team member who owns this scenario>
:authors: —
:priority: —
:criticality: —
:using: —
:goal_satisfaction: <positive | allowed negative | forbidden negative | misuse>
:variant: <main | alternative | exception>
:abstraction: —
:interaction: —
:state: —
:purpose: —
:negotiation: in agreement
:satisfies: <G-n, the goal(s) the scenario satisfies or fails to satisfy>
:main_scenario:
:areas:
:issues:

<Short description, about a quarter page.>
```

## Actors

<Primary actor, then the other actors.>

## Precondition

—

## Postcondition

—

## Result

—

## Scenario steps

<Numbered steps, one interaction each, following Pohl's eleven rules.>

## Qualities

Quality requirements elicited from this scenario (Tab. 11-2 row 18); each names the scenario under `:traces_to:`.

```{needtable}
:types: requirement
:filter: req_type == "quality" and "S-<n>" in traces_to
:columns: id, title, quality_property
:style: table
```

## Relationships to other scenarios

Its main scenario, or its alternatives and exceptions (Tab. 11-2 row 19); an alternative or exception names its main scenario under `:main_scenario:`.

```{needtable}
:types: scenario
:filter: type == "scenario" and ("S-<n>" in main_scenario or "S-<n>" in main_scenario_back)
:columns: id, title, variant
:style: table
```

## Supplementary information

—

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | YYYY-MM-DD | Created | |
