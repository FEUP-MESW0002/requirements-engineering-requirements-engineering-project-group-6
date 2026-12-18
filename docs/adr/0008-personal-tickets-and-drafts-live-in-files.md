---
status: accepted
---

# Alef's work tickets and requirement drafts live in files on `main`, not in Issues

Alef's work tickets (116 `ready-for-agent` issues by 2026-12-18) and requirement drafts filled the group's issue list with work that only Alef acts on. So both now live in `.scratch/` on `main`, which only Alef uses.

- **Work tickets and specs** follow the local-markdown tracker that the ticket skills already support:
  - A spec is `.scratch/<feature-slug>/spec.md`.
  - A ticket is `.scratch/<feature-slug>/issues/NN-slug.md`.
  - `docs/agents/issue-tracker.md` points the skills there, so `/to-tickets`, `/to-spec`, `/triage` and `/implement` work unchanged.
- **Goal, scenario and requirement drafts** are Markdown files with YAML front matter in `.scratch/drafts/`. A draft becomes a group issue only when the group agrees it is relevant. Then it is promoted:
  - It is posted with `status:proposed` and given its real ID.
  - Its file is deleted in the same commit, so every artefact has one home.

A validator reads the required fields and the dropdown options from `.github/ISSUE_TEMPLATE/*.yml`. It checks drafts in CI, only on changes under `.scratch/**`, so teammates' pull requests are unaffected. A separate nightly workflow, `validate-issues.yml`, checks the group's open goal, scenario and requirement issues from every author. It fails on findings and never comments, so GitHub notifies only the last editor of its cron line.

This amends [ADR 0006](0006-pohl-skills-work-on-the-issues.md). The Pohl writing skills now write a draft, and they post an issue only on promotion. The check skills read the drafts together with the issues. Unlike the file track of [ADR 0004](0004-requirements-files-are-a-parallel-track.md), the drafts are not a second copy of the issues: no artefact is in both places.

## Considered Options

- **A fork of the group repo**: a fork of a public repo must be public, it has no issues of its own, and the group saw no need for one.
- **A separate private repo**: it would be invisible, but the skills on `main` would have to reach a second checkout.
- **A gitignored local folder**: it has no history, and it doesn't follow work across worktrees.
- **A long-lived personal branch**: it needs endless rebasing, and the skills on `main` can't see it.
- **A custom ticket format (`T-001`)**: rejected for the skills' built-in local convention, which needs no maintenance.
- **Sequential draft IDs (`D-007`)**: parallel worktrees would race for the next number. Drafts get `D-` plus 6 random hex digits instead, such as `D-3f9a2c`, which the validator checks for uniqueness.
- **Validating issues on every issue edit**: a failing run emails the teammate who edited. A passing run with a summary is never read.
- **Validating issues in the report build**: the findings would be published to the whole group.

## Consequences

- The 13 open work tickets move to files, each recording its old `#N`, and their issues are closed with a pointer. Closed tickets stay as history, so the `#N` cited in commits still resolves. The requirement issues Alef already created stay in Issues.
- A draft's `Derives from` may cite another draft ID or an issue number. Promotion rewrites the draft IDs that other drafts cite.
- If a failing scheduled run also marks `main`'s latest commit red, `validate-issues.yml` has to pass on findings and notify Alef another way.
