# Issue tracker: local files for work, GitHub for requirement artefacts

The tracker has two parts ([ADR 0008](../adr/0008-personal-tickets-and-drafts-live-in-files.md)):

- **Work tickets and specs**, the output of `/to-spec`, `/to-tickets` and `/wayfinder`, live as Markdown files in `.scratch/`. See **Work tickets** below. Skills that "publish to the issue tracker" or "fetch the relevant ticket" use these files.
- **Requirement artefacts** (goals, scenarios, REQ-*) and other group-facing issues live in GitHub Issues. See **Conventions** and **Requirements artifacts** below.

`.scratch/drafts/` is not a feature folder. It holds requirement drafts that aren't promoted to issues yet.

## Work tickets

- One feature per directory: `.scratch/<feature-slug>/`.
- The spec is `.scratch/<feature-slug>/spec.md`.
- Implementation tickets are one file per ticket, at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`. They are numbered from `01`, never kept in a single combined tickets file. Commits cite a ticket as `<feature-slug>/<NN>`.
- Triage state is a `Status:` line near the top of each ticket file. `triage-labels.md` lists the role strings, plus `done`, which only local work tickets use.
- A ticket is finished by setting `Status: done` in the commit that finishes it.
- Blocking is a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every ticket it lists is closed, which for a work ticket means its status is `done`.
- Comments and the conversation history go at the bottom of the file, under a `## Comments` heading.
- A ticket converted from a GitHub issue records the old number on a `Was: #<n>` line.

## Conventions

These conventions are for GitHub issues.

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

- **Never close one to mark work done.** Its lifecycle is the `status:*` label and the board's Status, and the board's views hide closed issues. Only GitHub issues that are work tickets (the ones that ask for artifacts to be written) get closed. A local work ticket in `.scratch/` is never closed with `gh`: it is finished with `Status: done`. If asked to close an artifact, say what it is and confirm first.
- **Parents** ([ADR 0002](../adr/0002-29148-over-team-conventions.md)): a system or quality requirement may derive from several stakeholder requirements, or from none when it traces straight to the stakeholder need in its Source [@iso29148, sec. 6.4.3.5, pp. 40–41]. A stakeholder requirement need not sit under a goal. List every parent in `Derives from`; GitHub gives a sub-issue only one parent, so make it a sub-issue of the first one listed.
- **Goals**: create a goal only when it has its own Source, never just to give requirements a parent.
- **Source**: only these forms ([grilling record](../grilling/2026-12-16-evidence-redesign.md), decisions 13–14; [ADR 0007](../adr/0007-evidence-graded-per-id-on-two-axes.md)):
  - **Elicitation IDs** defined in `docs/11-requirements-elicitation/00-ids.md`, such as `F-I12-03` or `W-08`. A stakeholder enters a Source only through these IDs; a `Stakeholder: X` line is not a Source.
  - **A regulation with its article**, such as `GDPR Art. 17`, since a regulatory authority is a stakeholder [@iso29148, sec. 5.2.2, p. 10].
  - **A standard or catalog**, written `Standard: <name and section>`, such as `Standard: OWASP ASVS V2.1.1` or `Standard: arc42 §10`.
  - **Team analysis**, written exactly `Team analysis, no elicitation evidence`.
  - The goal or REQ-STK an item derives from, when the IDs alone don't show the need.

  A `Standard` or team-analysis item must give a Rationale [@iso29148, sec. 6.4.3.3, p. 37]. For a `Standard`, the Rationale says why we adopt the standard. Review approves or rejects both.

  When the team chose a value the stakeholders did not give, such as a limit or a count, add this line to the Source, with the date and a link to the grilling record, ADR or meeting note that records the decision:

  `Team decision, <YYYY-MM-DD> (value not validated with stakeholders): [<record title>](<link>)`
- **Set its issue type** (Goal, Requirement or Scenario; Task for `type:task`): `gh api -X PATCH repos/<owner>/<repo>/issues/<n> -f type=Requirement`.
- **Set its milestone** to the version in its newest changelog row (`gh issue edit <n> --milestone v0.1`).
- **Put every new one on the board**, project 24 "Group 6: requirements" (`gh project item-add 24 --owner FEUP-MESW0002 --url <issue-url>`), and set its fields with `gh project item-edit`: Status to match the `status:*` label, Kind (Goal, Requirement, Scenario or Task), Source to the IDs in its Source section, comma-separated (e.g. `W-12, F-I12-03`; a regulation as cited, e.g. `GDPR Art. 17`; a standard as cited, e.g. `OWASP ASVS V2.1.1`; or `Team analysis`), and `Spec Section` (for every Kind except Task).
- **Spec Section**: single-select field mapping each non-Task board item to its home section in either the Stakeholder Requirements Specification (StRS) [@iso29148, sec. 9.4, pp. 61–64] or the Software Requirements Specification (SRS) [@iso29148, sec. 9.6, pp. 67–74]. Set when the item is added to the board, and required before moving to `In validation` (team convention; no automation enforces it).
  - **Viewpoint**: every item has one home document based on viewpoint. The option's `StRS:` or `SRS:` prefix names that document:
    - **StRS** (stakeholder / problem-and-context-of-use viewpoint, validated with stakeholders): `Goal`, `REQ-STK` and `Scenario`.
    - **SRS** (software / solution viewpoint, `"The system shall …"`, verified by Inspection/Analysis/Demonstration/Test): `REQ-SYS` and `REQ-QLT`.
    - **`Task`**: stays blank.
  - **Clause-to-type table** ([ADR 0009](../adr/0009-requirement-drafts-classified-by-29148-clause.md); decision 19 of the [grilling record](../grilling/2026-12-19-29148-only-requirements.md)): a requirement is classified by the 29148 clause it answers. Its Type, `type:req-*` label and Spec Section are derived from this table, never chosen on their own. A clause of 9.4 gives REQ-STK [@iso29148, sec. 9.4, pp. 61–64]. Clauses 9.6.13, 9.6.14 and 9.6.18 give REQ-QLT [@iso29148, sec. 9.6.13, p. 72; @iso29148, sec. 9.6.14, pp. 72–73; @iso29148, sec. 9.6.18, pp. 73–74]. The rest of 9.6.10 to 9.6.18 gives REQ-SYS [@iso29148, sec. 9.6, pp. 71–73]. Each option allows exactly one type. The 19 options are the 6 `StRS:` options in Figure 6 order [@iso29148, sec. 8.3.2, p. 53], then the 13 `SRS:` options in Figure 8 order [@iso29148, sec. 8.5.2, p. 56]. Goals and scenarios have their own rows but stay with Pohl. The §-labels in the table name clauses; the lettered items of 9.6.18 are cited as `sec. 9.6.18`.

    | Option | 29148:2018 clause | Allowed type | Type field | Label |
    | --- | --- | --- | --- | --- |
    | `StRS: Mission, goals & objectives` | §9.4.7 | `Goal` | — | `type:goal` |
    | `StRS: Operational policies & rules` | §9.4.11 | `REQ-STK` | `stakeholder` | `type:req-stakeholder` |
    | `StRS: Operational constraints` | §9.4.12 | `REQ-STK` | `stakeholder` | `type:req-stakeholder` |
    | `StRS: Operational quality` | §9.4.14 | `REQ-STK` | `stakeholder` | `type:req-stakeholder` |
    | `StRS: User requirements` | §9.4.15 | `REQ-STK` | `stakeholder` | `type:req-stakeholder` |
    | `StRS: Operational scenarios` | §9.4.17 | `Scenario` | — | `type:scenario` |
    | `SRS: Functions` | §9.6.12 | `REQ-SYS` | `system` | `type:req-system` |
    | `SRS: Performance` | §9.6.14 | `REQ-QLT` | `quality` | `type:req-quality` |
    | `SRS: Usability` | §9.6.13 | `REQ-QLT` | `quality` | `type:req-quality` |
    | `SRS: Interface requirements` | §9.6.11 | `REQ-SYS` | `system` | `type:req-system` |
    | `SRS: Logical database` | §9.6.15 | `REQ-SYS` | `system` | `type:req-system` |
    | `SRS: Design constraints` | §9.6.16 | `REQ-SYS` | `system` | `type:req-system` |
    | `SRS: Standards compliance` | §9.6.17 | `REQ-SYS` | `system` | `type:req-system` |
    | `SRS: Software system attributes / Reliability` | §9.6.18a | `REQ-QLT` | `quality` | `type:req-quality` |
    | `SRS: Software system attributes / Service availability` | §9.6.18b | `REQ-QLT` | `quality` | `type:req-quality` |
    | `SRS: Software system attributes / Security` | §9.6.18c | `REQ-QLT` | `quality` | `type:req-quality` |
    | `SRS: Software system attributes / Maintainability` | §9.6.18d | `REQ-QLT` | `quality` | `type:req-quality` |
    | `SRS: Software system attributes / Portability` | §9.6.18e | `REQ-QLT` | `quality` | `type:req-quality` |
    | `SRS: Software system attributes / Other` | §9.6.18 | `REQ-QLT` | `quality` | `type:req-quality` |

    The REQ-SYS/REQ-QLT split is our convention. 29148 calls every SRS item a software requirement [@iso29148, sec. 5.4, p. 19]. See the [divergence register](../references/29148-divergences.md).
  - **Reclassification**: a requirement's clause may change at any time, before or after promotion. Record the reason and quote the new clause's sentence that the requirement answers. Then derive Type, label and Spec Section again from the table. A mismatch among them is a check finding. The name tag (REQ-… ID) stays unchanged, so its prefix may no longer match the Type.
  - **Identification**: a posted requirement's identification, in the sense of [@iso29148, sec. 5.2.8.2, p. 14], is its GitHub issue number, which GitHub never changes or reuses. The REQ-… ID is a name tag that other issues cite, so don't rename it. A draft's `D-…` ID is provisional until promotion. The ID prefix doesn't have to match the Type.
  - **Constraints note**: ISO/IEC/IEEE 29148:2018 `Design constraints` (software-level SRS constraints on system design) [@iso29148, sec. 9.6.16, p. 73] and `Operational constraints` (stakeholder-level StRS conditions imposed in conducting the process) [@iso29148, sec. 9.4.12, p. 62] are specification sections, distinct from `GLOSSARY.md`'s stakeholder-level **Constraint requirement**.
- **Reviewer**: the one team member who validates an item, deciding whether it moves from In validation to Approved or Rejected. It is the board's single-select `Validator` field (options are the team's GitHub logins; GitHub reserves the name `Reviewer`), not the built-in `Reviewers` column, which only shows reviewers of linked PRs. It applies to every Kind and is optional until the item moves to In validation; set it then. The reviewer must not be the item's author or assignee, and only the reviewer moves the item to Approved or Rejected. This is a team convention; nothing enforces it.

## Pull requests as a triage surface

**PRs as a request surface: no.** _(Set to `yes` if this repo treats external PRs as feature requests; `/triage` reads this flag.)_

When set to `yes`, PRs run through the same labels and states as issues, using the `gh pr` equivalents:

- **Read a PR**: `gh pr view <number> --comments` and `gh pr diff <number>` for the diff.
- **List external PRs for triage**: `gh api --paginate 'repos/{owner}/{repo}/pulls?state=open' --jq '.[] | select(.author_association | IN("OWNER","MEMBER","COLLABORATOR") | not) | {number, title, author: .user.login, author_association, labels: [.labels[].name]}'`.
- **Comment / label / close**: `gh pr comment`, `gh pr edit --add-label`/`--remove-label`, `gh pr close`.

GitHub shares one number space across issues and PRs, so a bare `#42` may be either: resolve with `gh pr view 42` and fall back to `gh issue view 42`.

## When a skill says "publish to the issue tracker"

Create a new file under `.scratch/<feature-slug>/`, creating the directory if needed. Never create a GitHub issue for a work ticket or spec.

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user normally passes the path, or `<feature-slug>/<NN>`. A bare `#<n>` is a GitHub issue: read it as in **Read an issue** above.

## Wayfinding operations

Used by `/wayfinder`. The **map** is a file with one **child** file per ticket.

- **Map**: `.scratch/<effort>/map.md` (the Notes / Decisions-so-far / Fog body).
- **Child ticket**: `.scratch/<effort>/issues/NN-<slug>.md`, numbered from `01`, with the question in the body. A `Type:` line records the ticket type (`research`/`prototype`/`grilling`/`task`), and a `Status:` line records `claimed`/`resolved`.
- **Blocking**: a `Blocked by: NN, NN` line near the top. A ticket is unblocked when every file it lists is `resolved`.
- **Frontier**: scan `.scratch/<effort>/issues/` for files that are open, unblocked and unclaimed. The first by number wins.
- **Claim**: set `Status: claimed` and save before any work.
- **Resolve**: append the answer under an `## Answer` heading, set `Status: resolved`, then add a context pointer (gist and link) under the `## Decisions so far` heading in `map.md`.
