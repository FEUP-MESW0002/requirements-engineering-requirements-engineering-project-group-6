# 03: RM tool experiment: comparison page and winner's demo

Was: #63

**What to build:** Turn the two tool results (01 sphinx-needs, 02 StrictDoc) into something Alef can bring to the group: a comparison page on the experiment branch and a runnable demo of the winning tool.

- The page compares the tools on the six criteria, with criteria 1 (schema declared once, checked locally and in CI) and 3 (traceability graph or matrix with gaps) weighted highest, shows screenshots, and recommends one tool or neither, with the reason.
- It notes what adopting the winner would mean for the group: which issue-template fields and links map onto it, what happens to the requirement issues, and that adoption would need an ADR superseding ADR-0001.
- The winner's folder runs from a clean checkout by following the page's instructions.

Context: decisions in `docs/grilling/2026-11-23-rm-tool-experiment.md` on branch `alef/experiment-rm-tools`. Work on that branch and never merge it. Write no ADR; that comes only if the group adopts the tool.

**Blocked by:** 01, 02

**Status:** ready-for-agent

- [ ] The comparison page covers both tools on all six criteria, with weights, screenshots and a recommendation
- [ ] It lists what adoption would change for the group
- [ ] The winner's demo builds and shows its graph from a clean checkout using the page's instructions
