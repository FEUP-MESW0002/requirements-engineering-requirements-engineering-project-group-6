# Grilling record: requirements management tool experiment

2026-11-22/23. Problem: the group's goal, scenario and requirement templates (GitHub issue forms) grew ad hoc. The schema is unclear (REQ-F next to REQ-STK/SYS/QLT), members fill forms in differently, editing is clumsy, and traceability is hard to see. Question: is there a collaborative requirements management tool that would be easier to work with? Terms follow [GLOSSARY.md](../../GLOSSARY.md) (Pohl, *Requirements Engineering*, 2010).

## Decisions

### Scope

1. **Parallel experiment.** This is Alef's experiment to bring to the group, not a reversal of [ADR-0001](../adr/0001-issues-are-the-requirements-store.md) (on branch `t3/requirements-graph-view`) or the graph-view tickets #44–#52. Nothing on `main` or in the Issues changes.
2. **Branch.** `alef/experiment-rm-tools`, one folder per tool under `experiments/<tool>/`. Never merged.
3. **Constraints.** Free tools only (OSS or free licence). Everyone is comfortable with git and markdown, so tools that keep requirements as text in the repo are acceptable. The requirements may live outside GitHub Issues. Migration cost is not a hard limit.

### What a tool must do

4. **Built-in framework preferred.** A tool that ships its own requirements framework is better than one we configure. A framework that matches Pohl's artefacts (goals with AND/OR refinement and levels, scenarios, solution-oriented and quality requirements) is a plus, not a requirement; `GLOSSARY.md` keeps Pohl's terms either way.
5. **One tool.** One tool covering goals, scenarios and requirements beats a pair, because links between two tools would be checked by neither.
6. **Fallback.** If no tool ships a fitting framework, a tool that enforces a schema we declare is acceptable, using the initial model of decision 8 in the graph-view grilling record (minus REQ-F). It must still be easy to edit, show a graph and give traceability.
7. **Criteria**, with 1 and 3 weighted highest:
   1. The schema is declared in one place, and links to wrong targets or missing required fields fail a check, locally and in CI.
   2. Editing in an ordinary editor, with completion or forms if the tool offers them.
   3. A traceability graph or matrix, including gaps.
   4. Links to belief and finding IDs in `docs/11-requirements-elicitation/` without copying them.
   5. HTML or PDF export for the report.
   6. Review through ordinary PRs.

### Experiment

8. **Slice.** Every tool gets the same slice, the `area:availability` items: G-300 #42, REQ-STK-302/303 #28 #31, REQ-SYS-302/303 #29 #33, SCN-302/303/304 #30 #34 #43, plus the beliefs and findings they cite. The slice's known gaps (scenarios whose "Goal satisfied" names a REQ-STK) must be flagged by the tool.
9. **Tools tested.** sphinx-needs and StrictDoc:
   - **sphinx-needs** (MIT, v9.3.0, 2026-11-19): typed item kinds, fields and link kinds with allowed targets and counts, checked by `sphinx-build -W`; `needflow` graph and tables; HTML and PDF. Tested without ubCode, its VS Code editor, which is free only for open-source projects (this repo is private). No licence request.
   - **StrictDoc** (Apache-2.0, 0.31.1, 2026-11-21): grammar with required fields, web GUI that writes back to the text files, traceability views. Its own `.sdoc` format; whether it rejects links to the wrong kind is unconfirmed, so the experiment checks it.
10. **Beliefs and findings.** Declared by hand in each tool, only those the slice cites. A generator that reads the elicitation docs waits until a tool is chosen.
11. **Time box.** Half a day per tool: setup, porting the slice, the CI check and the graph. A tool that can't get there in that time fails "easy to adopt".

### Outcome

12. **Deliverable.** A comparison page on the branch (criteria × tools, with screenshots) and a runnable demo of the winner. An ADR superseding ADR-0001 is written only if the group adopts the tool.

## Rejected

- **piStar** (iStar 2.0): AND/OR goal models, MIT, runs in the browser, but covers goals only (last release 2021), so it needs a second tool (decision 5).
- **jUCMNav** (GRL + UCM): closest metamodel to Pohl (linked goals and scenarios), but dormant and needs Eclipse 3.7.
- **SysML v2 textual notation**: scenarios and requirements with typed `satisfy` links in plain text, but no goals, systems-engineering vocabulary and a Jupyter or Eclipse toolchain.
- **Doorstop, OpenFastTrace, Obsidian**: no typed links or no schema checks.
- **ReqView, Objectiver**: licence terms (ReqView's educational licence must be requested by the instructor; Objectiver is commercial).
- No free, maintained tool was found that ships Pohl's three artefact types as text in git.
