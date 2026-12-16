# Grilling record: Reviewer field on the requirements board

2026-12-11.

**Problem:** Project 24 "Group 6: requirements" has a Status of In validation, but no way to say who validates an item. The board's built-in `Reviewers` column only shows reviewers of linked pull requests and cannot be set on an issue.

## Decisions

1. **A reviewer validates an artifact.** The reviewer is the team member who checks a board item and moves its Status from In validation to Approved or Rejected. Pull request review keeps GitHub's own reviewers and is out of scope.
2. **Exactly one reviewer per item.** Projects v2 has no multi-select or user-type custom field; several reviewers would need a free-text field, which allows typos and only filters by substring. One accountable reviewer is enough.
3. **Every Kind.** The field applies to Goal, Requirement, Scenario and Task items alike.
4. **Single-select `Reviewer` field.** Options are the team members' GitHub logins: `Alef-Keuffer`, `danielmrqs`, `joaocordeiro7`, `nadia-silva`, `pedroafmonteiro`. The repository admins `melegati` and `gilmgoncalves` are not options.
5. **Required from In validation.** The field is optional until an item moves to In validation, and must be set then. This is a convention, written in `docs/agents/issue-tracker.md`; no automation enforces it.
6. **Independent reviewer.** The reviewer must not be the item's author or assignee.
7. **Only the reviewer approves or rejects.** Only the item's reviewer moves it to Approved or Rejected.
8. **Not a glossary term.** "Reviewer" is a team-process role, not a product-domain term, so it is defined in `docs/agents/issue-tracker.md` and stays out of `GLOSSARY.md`.
9. **No backfill by agents.** The 35 items already In validation on 2026-12-11 get their reviewers from the team, by hand.
10. **No ADR.** The field is easy to remove or change, so the decision is not hard to reverse.

## Follow-up

- Create the `Reviewer` single-select field on project 24 with the options in decision 4.

## Amendment

- GitHub refuses `Reviewer` as a project field name ("Name cannot have a reserved value"). The field from decision 4 is named `Validator` instead (#227). The role is still called the reviewer.
