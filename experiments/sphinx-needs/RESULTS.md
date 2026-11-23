# sphinx-needs on the availability slice: results

Experiment for #61, under the decisions in [the RM tool experiment grilling record](../../docs/grilling/2026-11-23-rm-tool-experiment.md). sphinx-needs 9.3.0, Sphinx 9.2.0, myst-parser 5.2.0, edited in plain MyST Markdown without ubCode.

## Run it

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # plus graphviz (`brew install graphviz`)
PATH="$PWD/.venv/bin:$PATH" ./check.sh      # strict build to _build/html; fails on any schema problem
PATH="$PWD/.venv/bin:$PATH" ./selftest.sh   # breaks a copy of the slice and asserts the check catches it
```

CI: [`.github/workflows/sphinx-needs.yml`](../../.github/workflows/sphinx-needs.yml) runs both on every push to `alef/experiment-rm-tools` that touches this folder, and uploads the HTML.

## What was built

| File | Contents |
|---|---|
| `conf.py` | The model, declared once: item kinds (goal; requirement with subkinds stakeholder, system and quality by type inheritance; scenario; belief; finding), ID patterns per kind, required fields and their allowed values, and link kinds with allowed target kinds and counts |
| `items/*.md` | G-300, REQ-STK-302/303, REQ-SYS-302/303, SCN-302/303/304, and the beliefs and findings they cite (B1, B3, F-I12-02, F-I12-03, W-08, W-09, W-12, W-16) |
| `index.md` | `needflow` graph, known-gaps table, traceability matrix, sources table |

The model is decision 8 of the graph-view grilling record, minus REQ-F:

| Link | From | To | Count |
|---|---|---|---|
| `refines` | goal | goal | at most one |
| `refines` | REQ-STK | goal | exactly one |
| `derives_from` | REQ-SYS, REQ-QLT | REQ-STK | exactly one |
| `satisfies` | scenario | goal | exactly one |
| `traces_to` | scenario | requirement (any subkind) | any |
| `comes_from` | goal, requirement | belief, finding | at least one |
| `bears_on` | finding | belief | any (added: findings cite beliefs, `00-ids.md`) |

sphinx-needs has no built-in requirements framework (its defaults are `req`/`spec`/`impl`/`test`), so the model is ours (decision 6).

Old IDs are mapped to the items' current ones: SCN-302/303's "Goal satisfied" says `#28 G-302` and `#31 G-303` (now REQ-STK-302/303), and their requirement references say REQ-F-302/303 (now REQ-SYS-302/303).

Left out of the port: the Changelog tables; the Author and Wiki fields; the system requirements' Rationale sections and REQ-SYS-302's third acceptance criterion; SCN-302's opening narrative sentence; links to items outside the slice (#9, #10, #11, #58, #59, #60); and links the model has no link kind for: "Depends on" between system requirements, and a scenario's sources (W-…, F-…). Each belief or finding's `doc` link goes to the file that defines it, not to its row, because table rows have no anchors.

## Scores

| # | Criterion | Score | Notes |
|---|---|---|---|
| 1 | Schema declared once, checked locally and in CI | **Good** | Everything is in `conf.py`. Per kind: `target_types` on each link kind (a subkind counts as its kind), `minItems`/`maxItems` for required and one-target links, non-nullable fields, `enum` values, `id_regex`. `sphinx-build -W` fails on all of them. Two weaknesses: a missing required field drops the whole item, so its links turn into "unknown link" errors elsewhere; and there is no way to accept a known gap, so one bad item keeps the check red (see below). |
| 2 | Editing in an ordinary editor | **Fair** | Plain MyST directives with `:field:` lines, easy to read and write. No completion or forms without ubCode, so a typo in a field or ID shows up only when you build (a few seconds). |
| 3 | Traceability graph or matrix, with gaps | **Good** | `needflow` (Graphviz) draws the slice with typed, labelled edges; `needtable` gives the matrix with back links (refined by, satisfied by, …). Gaps: a filter (`type == "scn" and not any(t.startswith("G-") for t in satisfies)`) lists them and outlines them in red in the graph, and the build reports each one. |
| 4 | Links to belief and finding IDs without copying | **Fair** | Beliefs and findings are needs with the same IDs, a one-line label and a `doc` link to where the elicitation docs define them, so `comes_from: W-12` is checked like any link. But each one is declared by hand (a second copy of the ID and a label). A generator writing a `needs.json` for `needimport` would remove that (decision 10 defers it). |
| 5 | HTML or PDF export | **Good (HTML)** | `_build/html`, static, browsable, searchable. PDF not tried (needs LaTeX or rinohtype). |
| 6 | Review through PRs | **Fair** | Diffs are small Markdown changes, and CI gives a check per push. But while the known gaps stay in the data the check is red on every PR, so it can't tell a new error from an old one. |

## Known gaps

SCN-302 and SCN-303 keep the target the issues give them (#28 and #31, now REQ-STK-302 and REQ-STK-303), not a goal. The check reports both and fails:

```
items/scenarios.md:15: WARNING: Need 'SCN-302' link 'REQ-STK-302' in field 'satisfies': target need type 'stk' is not one of 'goal' (or a type inheriting from it), as need type 'scn' declares it [needs.link_target_type]
items/scenarios.md:34: WARNING: Need 'SCN-303' link 'REQ-STK-303' in field 'satisfies': target need type 'stk' is not one of 'goal' (or a type inheriting from it), as need type 'scn' declares it [needs.link_target_type]
```

They also appear in the "Known trace gaps" table and are outlined in red in the graph. sphinx-needs has severities (`violation`, `warning`, `info`), but under `-W` all of them fail the build, and there is no per-item exception. So the slice's check stays red until the authors fix those two scenarios (as the graph-view migration, #44, already plans), or the group turns the check off for that warning type, which would also hide new wrong-kind links.

## Failing run

`./selftest.sh` breaks a copy of the slice in two ways and asserts the check fails with both errors (local output):

```
items/scenarios.md:3: WARNING: Need could not be created: Field 'kind' is not nullable, but no value or default was given. [needs.create_need]
items/requirements.md:41: WARNING: Need 'REQ-SYS-302' link 'REQ-SYS-303' in field 'derives_from': target need type 'sys' is not one of 'stk' (or a type inheriting from it), as need type 'sys' declares it [needs.link_target_type]
...
OK: both errors reported and the build failed
```

A missing required link is reported as a schema violation, for example with `derives_from` removed from REQ-SYS-303:

```
ERROR: Need 'REQ-SYS-303' has schema violations:
  Severity:       violation
  Field:          derives_from
  Schema path:    links > schema > properties > derives_from > minItems
  Schema message: [] has less than 1 item [sn_schema_violation.link_fail]
```

In CI the self-test runs as its own step, which passes because it expects the failure; its log shows both errors. The "Check the slice" step then fails on the two known gaps (wrong-kind links). First CI run: [#45161303245](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/actions/runs/45161303245). The self-test step passed with both errors in its log, and "Check the slice" failed on SCN-302 and SCN-303 only.

## Screenshots

Overview page (graph, known gaps, matrix): ![overview](screenshots/index.png)

Requirement items with their fields and back links: ![requirements](screenshots/requirements.png)

Graph alone: [screenshots/graph.svg](screenshots/graph.svg)

## Time

About an hour and a half, well inside the half day: setup and reading the 9.x config (about 30 min, since the type-level `fields`/`links` declarations are newer than most of the online docs), the port (30 min), checks, CI and screenshots (30 min). Not counted: the CI run itself, which waits for the push.

## Verdict

sphinx-needs meets criteria 1, 3 and 5 well. It costs a hand-built model (no built-in framework) and gives no editor help without ubCode. The thing to settle before adopting it: what to do with known gaps, since the check has no way to accept existing ones and stay green.
