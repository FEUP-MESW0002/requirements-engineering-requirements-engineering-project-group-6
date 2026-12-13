# Issue tracker: GitHub

Issues and specs for this repo live as GitHub issues. Use the `gh` CLI for all operations.

## Conventions

- **Create an issue**: `gh issue create --title "..." --body "..."`. Use a heredoc for multi-line bodies.
- **Read an issue**: `gh issue view <number> --json number,title,body,labels,comments`.
- **List issues**: `gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'` with appropriate `--label` and `--state` filters.
- **Make an issue a sub-issue of a parent**: `gh issue create --parent <parent> ...`, or `gh issue edit <parent> --add-sub-issue <child>` afterwards (`gh` 2.94+). Older `gh`: `gh api --method POST repos/<owner>/<repo>/issues/<parent>/sub_issues -F sub_issue_id=<child-db-id>` (database id, as in **Blocking** below). Without sub-issues, put `Part of #<parent>` at the top of the child body.
- **Comment on an issue**: `gh issue comment <number> --body "..."`
- **Apply / remove labels**: `gh issue edit <number> --add-label "..."` / `--remove-label "..."`
- **Close**: `gh issue close <number> --comment "..."`

Infer the repo from `git remote -v`; `gh` does this automatically when run inside a clone.

## Requirements artifacts

An issue labelled `type:goal`, `type:req-*`, `type:scenario` or `type:task` is a requirements artifact, not a work ticket.

- **Never close one to mark work done.** Its lifecycle is the `status:*` label and the board's Status, and the board's views hide closed issues. Only work tickets (the ones that ask for artifacts to be written) get closed. If asked to close an artifact, say what it is and confirm first.
- **Set its issue type** (Goal, Requirement or Scenario; Task for `type:task`): `gh api -X PATCH repos/<owner>/<repo>/issues/<n> -f type=Requirement`.
- **Set its milestone** to the version in its newest changelog row (`gh issue edit <n> --milestone v0.1`).
- **Put every new one on the board**, project 24 "Group 6: requirements" (`gh project item-add 24 --owner FEUP-MESW0002 --url <issue-url>`), and set its fields with `gh project item-edit`: Status to match the `status:*` label, Kind (Goal, Requirement, Scenario or Task), Source to the IDs in its Source section, comma-separated (e.g. `W-12, F-I12-03`), and `SRS Category` (for every Kind except Task).
- **SRS Category**: single-select field mapping each non-Task board item to its ISO/IEC/IEEE 29148:2018 SRS section. Set when the item is added to the board, and required before moving to In validation (team convention; no automation enforces it). Defaults: `Goal` → `Overview: Scope` (§9.6.3), `Scenario` → `Overview: Product functions` (§9.6.5), `REQ-STK` → `StRS / Traceability` (§9.4 / RTM), `REQ-SYS` and `REQ-QLT` → the matching Section 3 category (`Functions`, `Performance`, `Usability`, `Interface requirements`, `Logical database`, `Design constraints`, `Standards compliance`, or `Attribute: Reliability` / `Availability` / `Security` / `Maintainability` / `Portability` / `Other`), and `Task` → blank. Defaults may be overridden when an item genuinely belongs in another section (e.g. `Overview: Limitations` §9.6.7 or `Appendix: Assumptions & dependencies` §9.6.8). Note: `Design constraints` (§9.6.16) is a software-level SRS constraint and is distinct from `GLOSSARY.md`'s stakeholder-level **Constraint requirement**.
- **Reviewer**: the one team member who validates an item, deciding whether it moves from In validation to Approved or Rejected. It is the board's single-select `Validator` field (options are the team's GitHub logins; GitHub reserves the name `Reviewer`), not the built-in `Reviewers` column, which only shows reviewers of linked PRs. It applies to every Kind and is optional until the item moves to In validation; set it then. The reviewer must not be the item's author or assignee, and only the reviewer moves the item to Approved or Rejected. This is a team convention; nothing enforces it.

## Pull requests as a triage surface

**PRs as a request surface: no.** _(Set to `yes` if this repo treats external PRs as feature requests; `/triage` reads this flag.)_

When set to `yes`, PRs run through the same labels and states as issues, using the `gh pr` equivalents:

- **Read a PR**: `gh pr view <number> --comments` and `gh pr diff <number>` for the diff.
- **List external PRs for triage**: `gh api --paginate 'repos/{owner}/{repo}/pulls?state=open' --jq '.[] | select(.author_association | IN("OWNER","MEMBER","COLLABORATOR") | not) | {number, title, author: .user.login, author_association, labels: [.labels[].name]}'`.
- **Comment / label / close**: `gh pr comment`, `gh pr edit --add-label`/`--remove-label`, `gh pr close`.

GitHub shares one number space across issues and PRs, so a bare `#42` may be either: resolve with `gh pr view 42` and fall back to `gh issue view 42`.

## When a skill says "publish to the issue tracker"

Create a GitHub issue.

## When a skill says "fetch the relevant ticket"

Read it as in **Read an issue** above.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a single issue with **child** issues as tickets.

- **Map**: a single issue labelled `wayfinder:map`, holding the Notes / Decisions-so-far / Fog body. `gh issue create --label wayfinder:map`.
- **Child ticket**: an issue linked to the map as a GitHub sub-issue (see **Make an issue a sub-issue of a parent**). Where sub-issues aren't enabled, add the child to a task list in the map body and put `Part of #<map>` at the top of the child body. Labels: `wayfinder:<type>` (`research`/`prototype`/`grilling`/`task`). Once claimed, the ticket is assigned to the driving dev.
- **Blocking**: GitHub's **native issue dependencies**, the canonical, UI-visible representation. Add an edge with `gh api --method POST repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`, where `<blocker-db-id>` is the blocker's numeric **database id** (`gh api repos/<owner>/<repo>/issues/<n> --jq .id`, _not_ the `#number` or `node_id`). GitHub reports `issue_dependencies_summary.blocked_by` (open blockers only, the live gate). Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the child body. A ticket is unblocked when every blocker is closed.
- **Frontier query**: list the map's open children (`gh issue list --state open`, scoped to the map's sub-issues / task list), drop any with an open blocker (`issue_dependencies_summary.blocked_by > 0`, or an open issue in the `Blocked by` line) or an assignee; first in map order wins.
- **Claim**: `gh issue edit <n> --add-assignee @me`, the session's first write.
- **Resolve**: `gh issue comment <n> --body "<answer>"`, then `gh issue close <n>`, then append a context pointer (gist + link) to the map's Decisions-so-far.
