# 01: Report: Evidence strict mode

Was: #287

**What to build:** Once a build is clean, the Evidence fallback warnings become build failures, so new data gaps are caught at once.

Parent: grilling record [Evidence grading redesign](../../../docs/grilling/2026-12-16-evidence-redesign.md), decisions 16–17, and proposed change 5. Follows up #262.

**Blocked by:** None (can start immediately; its blockers #284 and #286 are closed)

**Status:** ready-for-agent

- [ ] A build on main shows no Evidence warnings before the switch.
- [ ] Each fallback warning fails the build: an R without Origin, an unresolved Obs, a W without read-back evidence, a rejected or Out of scope citation, and an empty Rationale on a `Team` or `Standard` item.
- [ ] An Obs citation without a time or speaker that resolves fails the build.
- [ ] Tests cover strict mode, and the docs that describe the report's checks say the warnings are now failures.
