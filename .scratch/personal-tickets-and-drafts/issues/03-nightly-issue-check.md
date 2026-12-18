# 03: Nightly issue check (`validate-issues.yml`)

**What to build:** The validator also checks the group's open goal, scenario and requirement issues, from every author, against the same templates. It runs nightly and on demand in its own workflow, separate from `report.yml`. It never posts to an issue (grilling record 2026-12-18, decisions 19 and 20).

**Blocked by:** 02

**Status:** ready-for-agent

- [ ] The validator has a mode that reads every open goal, scenario and requirement issue and reports the same findings as for drafts. It writes nothing to GitHub.
- [ ] `validate-issues.yml` runs on a nightly schedule and on `workflow_dispatch`, and fails on findings.
- [ ] Find out, with evidence, whether a failing scheduled run marks `main`'s latest commit red. If it does, the run passes on findings and notifies Alef another way. Record what was found and chosen in the workflow's header comment.
- [ ] A test covers the issue mode against a fixture snapshot, without calling GitHub.
