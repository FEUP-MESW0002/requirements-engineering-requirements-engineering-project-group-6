# Requirements documentation

The system's goals, documented following Pohl, *Requirements Engineering* (2010), as a parallel track to the requirement issues ([ADR-0004](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/docs/requirements-documentation/docs/adr/0004-requirements-files-are-a-parallel-track.md)). Terms follow the [glossary](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/docs/requirements-documentation/GLOSSARY.md). The decisions are in the [grilling record](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/docs/requirements-documentation/docs/grilling/2026-11-21-documenting-with-pohl.md).

One file per goal in `goals/`, named `G-<n>-<slug>.md` and written from the goal template, `templates/goal.md`. The schema (attributes, allowed values, links) is declared once in `conf.py`.

```{toctree}
:glob:
:maxdepth: 1
goals/*
divergences-from-pohl
```

## Goal tree

Solid arrows point up from a sub-goal to its super-goal; dashed arrows are other goal dependencies. GitHub shows this block as source; build the folder to see the drawing.

```{needflow}
:types: goal
:show_link_names:
:direction: up
```

## Goals

```{needtable}
:types: goal
:columns: id, title, level, decomposition, super_goal, super_goal_back as "sub-goals", negotiation, areas, issues
:style: table
```

## Build and check

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # plus Graphviz (`brew install graphviz`)
PATH="$PWD/.venv/bin:$PATH" ./check.sh      # strict build to _build/html; fails on any schema problem
PATH="$PWD/.venv/bin:$PATH" ./selftest.sh   # builds throwaway goals and checks that each kind of error fails the build
```

CI runs the same two scripts on every push to `docs/requirements-documentation` that touches this folder, and uploads the HTML.
