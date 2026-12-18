# 04: Promotion step

**What to build:** Once the group agrees, Alef promotes a draft to a group issue in one step. The draft is posted with `status:proposed` and its real ID. Other drafts that cite its draft ID are rewritten to the new issue. The draft file is deleted in the same commit, so the artefact has one home (grilling record 2026-12-18, decisions 10, 11 and 13).

**Blocked by:** 02

**Status:** ready-for-agent

- [ ] Promotion refuses a draft that fails the validator.
- [ ] The issue follows the existing requirement-artefact conventions in the issue-tracker doc: `status:proposed` and type labels, issue type, milestone, board fields, assignee `@me`, and a sub-issue of its first parent.
- [ ] The draft's real ID replaces `D-xxxxxx` in the title and ID field.
- [ ] Every other draft whose `Derives from` or body cites the promoted draft ID now cites the new issue number, and still validates.
- [ ] The draft file's deletion and the rewrites land in one commit that names the new issue.
- [ ] Nothing is posted without Alef's OK on the exact issue.
