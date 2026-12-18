# Grilling record: personal tickets and requirement drafts in files

2026-12-18. Recorded as [ADR 0008](../adr/0008-personal-tickets-and-drafts-live-in-files.md).

**Problem:** Alef wanted to work independently without polluting the group repo, and to bring something to the group only when it seems relevant. The first idea was a fork.

## Facts found

- The group repo is public, allows forking, and Alef is an admin. A fork of a public repo is always public, and it copies the code but not the issues, labels, project board or wiki.
- All 116 `ready-for-agent` issues are Alef's work tickets (13 open, 103 closed). Only one of them carries a `type:` label.
- The goals, scenarios and requirements are issues, and `report-items.py`, the project board and the Pohl skills all read them.
- A file track was tried before ([ADR 0004](../adr/0004-requirements-files-are-a-parallel-track.md)) and retired ([ADR 0006](../adr/0006-pohl-skills-work-on-the-issues.md)), because a second copy of the artefacts drifted from the issues.

## Decisions

1. **No fork.** The group sees no need for one.
2. **The pollution is in Issues.** Alef's work tickets and requirement drafts crowd the group's issue list.
3. **Files are a personal draft space, not a group-wide replacement.** Accepted artefacts are still group issues.
4. **Plain Markdown, one file per item, with YAML front matter** that holds the issue template's fields. The body keeps the template's sections.
5. **Both work tickets and requirement drafts move to files.** The open requirement issues Alef already created stay in Issues.
6. **Location: `.scratch/` on `main`.** The skills on `main` can see it. Decisions 16 and 17 refine the layout.
7. **Existing tickets.** The 13 open `ready-for-agent` tickets, #263–#270 included, are converted to files, and their issues are closed with a pointer. The closed tickets stay as history.
8. **Validation.**
   - A script reads the required fields and the dropdown options from `.github/ISSUE_TEMPLATE/*.yml`, and checks that draft IDs are unique and that `Derives from` references resolve.
   - ~~Tickets get a lighter check.~~ The skills own the ticket format, so tickets aren't validated.
9. **CI.** A separate workflow runs the validator only on pull requests and pushes that touch `.scratch/**`.
10. **Promotion deletes the draft** in the same commit that records the new issue, so each artefact has one home.
11. **Accepting means promoting.**
    - Alef shares a link to the draft file in the group chat or a meeting.
    - Once the group agrees, the draft is posted as an issue with `status:proposed`.
    - The group's usual review flow takes over.
12. **The writing skills write drafts.**
    - `write-goal`, `write-scenario`, `write-requirement`, `add-requirements`, `decompose-goal` and `elaborate-scenarios` write a draft by default, and post an issue only on promotion.
    - The check skills (`check-artefact`, `quality-check`, `check-consistency`, `check-traceability`) read the drafts together with the issues.
13. **Draft IDs are `D-` plus 6 random hex digits**, such as `D-3f9a2c`, generated when the draft is created. There is no counter for parallel worktrees to race on. The real ID is assigned on promotion, and draft IDs cited in other drafts are rewritten.
14. ~~Ticket IDs `T-001`~~. Replaced by decision 16.
15. **ADR 0008 records this decision** as accepted, since it is Alef's own workflow. It amends ADR 0006.
16. **Tickets use the skills' built-in local-markdown tracker.**
    - A spec is `.scratch/<feature-slug>/spec.md`, and a ticket is `.scratch/<feature-slug>/issues/NN-slug.md`.
    - Commits cite `<feature-slug>/NN`, and a converted ticket records its old `#N`.
    - Alef's global `/implement` and `--assignee @me` instructions need no change. `/implement` reads the repo's tracker doc. The assignee rule fires only when an issue is created, as on promotion.
17. **Drafts live in `.scratch/drafts/`.**
18. **`docs/agents/issue-tracker.md` is split.** Work tickets and specs go to local markdown. Requirement artefacts stay on GitHub under the existing rules, and are created only on promotion.
19. **The validator also checks group issues.** It reads every open goal, scenario and requirement issue, from any author. It posts nothing. `quality-check` runs it as a first structural step, and Pohl's quality rules stay in `check-artefact`.
20. **`validate-issues.yml` runs the issue check nightly and on demand.** It fails on findings, and it is separate from `report.yml`. GitHub notifies only the last editor of the cron line. The implementation has to check whether a failing scheduled run also marks `main`'s latest commit red. If it does, the run passes on findings and notifies Alef another way.
21. **Draft CI checks drafts only** (decision 9 unchanged). A teammate's issue never fails a PR.

## Left for implementation

- Split `docs/agents/issue-tracker.md` (decision 18).
- Update the skills in decision 12, and `AGENTS.md`.
- Write the validator, the draft CI workflow, `validate-issues.yml` and the promotion step.
- Convert the 13 open tickets.
