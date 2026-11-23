# StrictDoc on the availability slice: results

Experiment for #62, under the decisions in [the RM tool experiment grilling record](../../docs/grilling/2026-11-23-rm-tool-experiment.md). StrictDoc 0.31.1, `.sdoc` files with RST markup, edited both by hand and in StrictDoc's web GUI.

## Run it

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
PATH="$PWD/.venv/bin:$PATH" ./check.sh      # exports _build/html, then fails on any grammar or model error
PATH="$PWD/.venv/bin:$PATH" ./selftest.sh   # breaks copies of the slice and asserts the check catches it
MODEL_CHECK=warn .venv/bin/strictdoc server docs --config strictdoc_config.py   # web GUI on http://127.0.0.1:5111
.venv/bin/strictdoc export docs --config strictdoc_config.py --formats html2pdf --output-dir _build   # PDF; needs Chrome
```

CI: [`.github/workflows/strictdoc.yml`](../../.github/workflows/strictdoc.yml) runs both scripts on every push to `alef/experiment-rm-tools` that touches this folder, and uploads the HTML.

## What was built

| File | Contents |
|---|---|
| `docs/model.sgra` | The grammar, declared once and imported by every document: item kinds (GOAL, REQ_STK, REQ_SYS, REQ_QLT, SCENARIO, BELIEF, FINDING), their fields in order, which fields are required, the allowed values of choice fields, and the relation roles each kind may use |
| `strictdoc_config.py` | Project config (enabled views) and a plugin, `ModelCheck`, that adds what the grammar can't say: which kinds each role may point at, and how many links each role needs |
| `docs/*.sdoc` | G-300, REQ-STK-302/303, REQ-SYS-302/303, SCN-302/303/304, and the beliefs and findings they cite (B1, B3, F-I12-02, F-I12-03, W-08, W-09, W-12, W-16) |

The model is decision 8 of the graph-view grilling record, minus REQ-F, the same as in the sphinx-needs port:

| Role | From | To | Count |
|---|---|---|---|
| `Refines` | goal | goal | at most one |
| `Refines` | REQ-STK | goal | exactly one |
| `DerivesFrom` | REQ-SYS, REQ-QLT | REQ-STK | exactly one |
| `Satisfies` | scenario | goal | exactly one |
| `TracesTo` | scenario | requirement (any subkind) | any |
| `ComesFrom` | goal, requirement | belief, finding | at least one |
| `BearsOn` | finding | belief | any (added, as in sphinx-needs: findings cite beliefs, `00-ids.md`) |

StrictDoc has no requirements framework of its own beyond a default `REQUIREMENT` element (UID, LEVEL, STATUS, TAGS, TITLE, STATEMENT, RATIONALE, COMMENT), so the model is ours (decision 6). Every link is a `Parent` relation with a role. Reverse names ("Refined by", "Satisfied by", …) are declared in the grammar and shown on the target. The port's mapping of old IDs and its omissions are the same as in [the sphinx-needs results](../sphinx-needs/RESULTS.md#what-was-built); both ports also leave out the scenarios' Actors, Pre-conditions and Post-conditions.

## Does StrictDoc reject a link to the wrong kind of item?

**No.** The grammar declares relations per element as `TYPE` (Parent, Child, File) plus an optional `ROLE`, and StrictDoc checks only that a node uses a type and role its element allows (`sdoc_validator.py`, "REFS validation"). The grammar has no way to name the target kind or a count. Checked three ways:

- **Source:** `GrammarElementRelationParent` has only `relation_type`, `relation_role` and `reverse_relation_role`; the validator calls `has_relation_type_role` and nothing else on relations.
- **CLI:** with the plugin removed, `strictdoc export` exits 0 on the slice, although SCN-302 and SCN-303 `Satisfies` a REQ-STK.
- **Web GUI:** the role dropdown offers only the roles the grammar allows, but the target-UID autocomplete lists every node. Changing SCN-304's `Satisfies` from G-300 to REQ-SYS-302 saved and was written back to `scenarios.sdoc`, with no error ([screenshot](screenshots/gui-edit-relation.png) of picking the target; the resulting file diff is below). The GUI rejected the save only once, and only because REQ-SYS-302 was already a `TracesTo` target of SCN-304 (no two relations to the same target).

```
 RELATIONS:
 - TYPE: Parent
-  VALUE: G-300
+  VALUE: REQ-SYS-302
   ROLE: Satisfies
```

So criterion 1 **fails natively**. The plugin closes the gap for the CLI and CI, but not for the GUI: StrictDoc calls the plugin hook (`traceability_index_build_finished`) only when it builds the full index, so the GUI checks on startup, not on save.

## Scores

| # | Criterion | Score | Notes |
|---|---|---|---|
| 1 | Schema declared once, checked locally and in CI | **Failed natively; Fair with the plugin** | Kinds, field order, required fields and choice values are declared once in `model.sgra` and enforced by every command and by the GUI form. Target kinds and counts are not expressible, so they live in a ~30-line Python plugin, a second place to keep in step with the grammar. A missing required field stops parsing at the first error in each file. The plugin raises before StrictDoc writes the HTML, so `check.sh` runs it in warn mode and fails on the report. |
| 2 | Editing in an ordinary editor | **Good** | `.sdoc` is plain text, line-oriented, easy to diff. Field order is strict (a field out of order is an error). The web GUI is the strongest part: a form per node with dropdowns for choice fields, UID autocomplete for relations, a role dropdown limited to the grammar, required-field errors in the form ([screenshot](screenshots/gui-required-field.png)), and minimal, clean diffs written back to the files. No VS Code extension was tried. |
| 3 | Traceability graph or matrix, with gaps | **Fair** | Built-in traceability matrix with one column per role ([screenshot](screenshots/matrix.png)), a per-node trace view (parents, node, children) ([screenshot](screenshots/trace.png)), and a deep trace view (a tree of cards, very wide even for this slice). No node-and-edge graph, and none of the views shows the role on an edge or highlights a gap: SCN-302 sits in REQ-STK-302's "Satisfies" column with nothing marking it wrong. The gaps are flagged only by the plugin's report (check output, CI log, server log). |
| 4 | Links to belief and finding IDs without copying | **Fair** | Same as sphinx-needs: beliefs and findings are nodes with the same IDs, a one-line title and a `DOC` link to where the elicitation docs define them, declared by hand. `ComesFrom` links to them are checked by the plugin, and inline `[LINK: W-16]` in text is checked by StrictDoc itself. A generator would remove the hand copies (decision 10 defers it). |
| 5 | HTML or PDF export | **Good** | Static HTML (`_build/html`) with document, table, trace, deep trace, matrix and search views. PDF works through `--formats html2pdf` ([sample](screenshots/requirements.pdf)), one PDF per document with a table of contents; it needs Chrome and downloads a matching ChromeDriver on first run. |
| 6 | Review through PRs | **Fair** | Text diffs are small, including those the GUI writes. CI gives a check per push. As with sphinx-needs, the known gaps keep the check red on every PR; the plugin could take an allow-list of accepted gaps, but that's more of our code. |

## Known gaps

SCN-302 and SCN-303 keep the target the issues give them (#28 and #31, now REQ-STK-302 and REQ-STK-303), not a goal. The check reports both and fails:

```
WARNING: Model check failed:
  SCN-302: Satisfies REQ-STK-302 is a REQ_STK, expected GOAL
  SCN-303: Satisfies REQ-STK-303 is a REQ_STK, expected GOAL
```

## Failing run

`./selftest.sh` breaks two copies of the slice and asserts the check fails with the right error each time (local output):

```
error: Model check failed:
  REQ-SYS-302: DerivesFrom REQ-SYS-303 is a REQ_SYS, expected REQ_STK
Semantic error: Node is missing a field that is required by grammar: KIND.
Location: …/docs/scenarios.sdoc:7:1
OK: both errors reported and the build failed
```

The first error comes from the plugin, the second from StrictDoc's grammar check. In CI the self-test is its own step and passes because it expects the failures; "Check the slice" then fails on the two known gaps. First CI run: [#45164067440](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/actions/runs/45164067440). The self-test step passed with both errors in its log, and "Check the slice" failed on SCN-302 and SCN-303 only.

## Screenshots

- Document view: ![document](screenshots/document.png)
- Web GUI, changing a `Satisfies` target to a system requirement (accepted): ![edit relation](screenshots/gui-edit-relation.png)
- Web GUI, empty required field (rejected): ![required field](screenshots/gui-required-field.png)
- Traceability matrix: ![matrix](screenshots/matrix.png)
- Trace view: ![trace](screenshots/trace.png)
- PDF export: [screenshots/requirements.pdf](screenshots/requirements.pdf)

## Time

Done by an agent in about 15 minutes of wall-clock time, so it doesn't compare directly with a person's half day. The parts that cost the most were: finding that a custom grammar must also declare `SECTION` and `TEXT`; reading StrictDoc's source to answer the wrong-kind question, which its docs don't; and working around the plugin hook running before the HTML is written. A person new to StrictDoc should fit inside the half day.

## Verdict

StrictDoc is the better editor: its web GUI with forms, choice dropdowns and clean write-back is something sphinx-needs only offers through ubCode. It is weaker on criterion 1, which is weighted highest: it can't declare which kind a link may point at, so that rule needs our own plugin, which the GUI doesn't run on save. It also has no gap highlighting in its views. If the group picks StrictDoc, the plugin (or an upstream feature request for typed relation targets) is part of the cost.
