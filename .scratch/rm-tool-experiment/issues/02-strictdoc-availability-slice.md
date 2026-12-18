# 02: RM tool experiment: StrictDoc on the availability slice

Was: #62

**What to build:** Try StrictDoc on the availability slice, in half a day at most, and record how it does against the experiment's criteria.

- Port the `area:availability` items (G-300 #42, REQ-STK-302/303 #28 #31, REQ-SYS-302/303 #29 #33, SCN-302/303/304 #30 #34 #43) and, declared by hand, the beliefs and findings they cite.
- Use StrictDoc's own requirements framework where it has one; otherwise declare and enforce the initial model of decision 8 in `docs/grilling/2026-11-21-requirements-graph-view.md` (branch `t3/requirements-graph-view`), without REQ-F.
- Try its web GUI for editing and its traceability views. Find out whether it rejects a link to the wrong kind of item (unconfirmed in its docs); if it does not, record that as a failed criterion 1.
- Write a short results note scoring the six criteria (schema declared once and checked locally and in CI; editing; traceability graph or matrix with gaps; links to belief and finding IDs; HTML or PDF export; review through PRs), with screenshots. Running out of the half day is a result: record where it stopped.

Context: decisions in `docs/grilling/2026-11-23-rm-tool-experiment.md` on branch `alef/experiment-rm-tools` (an experiment to propose to the group; it changes nothing on `main` or in the requirement issues). Work on that branch, in its own folder per tool, and never merge it. Terms follow `GLOSSARY.md` (Pohl).

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] The whole slice and the beliefs and findings it cites are in StrictDoc, with their trace links
- [ ] A local check and a CI job on the branch fail on a link to the wrong kind of item and on a missing required field (show one failing run)
- [ ] The slice's known trace gaps (scenarios whose "Goal satisfied" names a REQ-STK) are flagged
- [ ] A traceability graph or matrix of the slice is produced, and HTML (or PDF) is exported
- [ ] The results note scores all six criteria, with screenshots and time spent
