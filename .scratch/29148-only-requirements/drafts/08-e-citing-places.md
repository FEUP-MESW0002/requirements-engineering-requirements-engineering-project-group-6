# 08-e: Places that cite #196 or #115, and the edit each needs

Ticket `29148-only-requirements/08`, phase 1. Nothing here is posted or applied yet. `#<D-145575>` (REQ-SYS-030, no stored passwords) and `#<D-b4dbfb>` (REQ-QLT-024, end of access when enrolment ends) stand for the new issues' numbers, filled in at posting.

Found with `gh issue list --state all --limit 500` (bodies and comments), `gh pr list --state all`, and `grep -rnE "#196|#115|REQ-SYS-025|REQ-SYS-028|REQ-QLT-001"` over the repo, `report/` and the branches `origin/feat/requirements-from-srs-07` and `docs/conform-srs-07-drafts`. `REQ-QLT-001` is #115's old name tag (renamed 2026-12-06), so citations of it count too.

What stays pointing at #196 is the single sign-on part; what stays at #115 is the enrolment check at sign-in. A citation needs an edit only when it means a part that moved, or when it uses the stale tag `REQ-QLT-001`.

## Open issues: body edits

Each edit adds a Changelog row: `| v0.2 | 2026-12-19 | <change> | Alef Keuffer |`.

| Issue | Where | Now | Edit |
|---|---|---|---|
| #114 REQ-STK-011 (parent) | Dependencies | `- System requirements: #115 REQ-SYS-028 (enrolment eligibility), #196 REQ-SYS-025 (UPorto single sign-on)` | `- Quality requirement(s): #115 REQ-SYS-028 (enrolment check at sign-in), #<D-b4dbfb> REQ-QLT-024 (end of access when enrolment ends), #196 REQ-SYS-025 (UPorto single sign-on; under it: #<D-145575> REQ-SYS-030, no stored passwords)`. #<D-145575> derives from #196, not from #114, so #114 names it only in #196's note. Row: "Split #196 and #115 (29148 §5.2.5 Singular): added #<D-b4dbfb> REQ-QLT-024 under #114 and #<D-145575> REQ-SYS-030 under #196; #115 and #196 now Type quality". The Acceptance Criteria bullet citing #196 stays. |
| #15 G-005 (approved; author Pedro) | Refined by | `- #114 REQ-STK-011 (under it: #115 REQ-SYS-028, #196 REQ-SYS-025)` | **Waits on Pedro's answer** to the comment in `08-h-comment-15.md`; not edited until he agrees. If he does: `- #114 REQ-STK-011 (under it: #115 REQ-SYS-028, #196 REQ-SYS-025, #<D-b4dbfb> REQ-QLT-024; under #196: #<D-145575> REQ-SYS-030)`. Row: "Added #<D-b4dbfb> REQ-QLT-024 under #114 and #<D-145575> REQ-SYS-030 under #196, split from #115 and #196 (agreed by Pedro Monteiro in a comment on this issue)". If he declines, #15 stays as it is and the Refined by line goes back to Alef. |
| #176 REQ-STK-013 (rejected) | Dependencies | `- Rejected quality requirements (superseded by #196 REQ-SYS-025): #179 …` | `(superseded by #196 REQ-SYS-025 and #<D-145575> REQ-SYS-030)`. The Rationale and "Related constraint & authentication" lines mean single sign-on and stay. |
| #184 REQ-QLT-010 (rejected) | Rationale; Dependencies | `#115 REQ-QLT-001` (twice) | `#115 REQ-SYS-028` (stale tag; the participation constraint stays at #115). #196 citations stay. |
| #200 REQ-QLT-020 (rejected) | Rationale; Dependencies | Rationale `(#114 REQ-STK-011, #115 REQ-QLT-001)`; Related `#115 REQ-QLT-001` | Rationale: `(#114 REQ-STK-011, #115 REQ-SYS-028, #<D-b4dbfb> REQ-QLT-024)`, since it is about a former student's continued participation. Related: `#115 REQ-SYS-028, #<D-b4dbfb> REQ-QLT-024`. |
| #201 REQ-QLT-021 (rejected) | Rationale; Dependencies | Rationale `must revoke access when a student's UPorto enrolment ends (#115 REQ-QLT-001)`; Related `#115 REQ-QLT-001` | Rationale: `(#<D-b4dbfb> REQ-QLT-024)`. Related: `#115 REQ-SYS-028, #<D-b4dbfb> REQ-QLT-024`. |
| #196 REQ-SYS-025, #115 REQ-SYS-028 | whole body | | `08-a-196-revised.md`, `08-b-115-revised.md`. |

## Open issues: no edit

- #197 REQ-QLT-017, #198 REQ-QLT-018, #199 REQ-QLT-019: cite #196 for single sign-on, which stays at #196.
- #179 REQ-QLT-005 to #183 REQ-QLT-009: only Changelog rows and comments cite #196. Both are history.
- Comments on #184, #200, #15: history; not edited.
- #15 G-005: gets a new comment (`08-h-comment-15.md`) asking Pedro whether the two new requirements may join its Refined by list. Its body edit above waits on his answer.

## Closed issues and PRs: no edit

History, left as they are: #288, #284, #265 (requirements-from-srs ticket, closed), #233 (comment that proposed Security for both, with Functions and Design constraints as alternatives), #202, #132, #112; PRs #315, #290, #216, #204, #171.

## Repo files

Apply these in the posting commit, once the new issues have numbers.

| File | Line | Now | Edit |
|---|---|---|---|
| `report/3-StRS.md` | 91 | `so that access ends when enrolment ends (`REQ-SYS-028`)` | `(`REQ-SYS-028`, `REQ-QLT-024`)` |
| `report/3-StRS.md` | 90, 155 | `REQ-SYS-025` for single sign-on | none |
| `report/4-SRS.md` | 25 | `the record of who is currently enrolled (`REQ-SYS-028`)` | `(`REQ-SYS-028`, `REQ-QLT-024`)`. The single sign-on citation stays. The same lines are on `origin/feat/requirements-from-srs-07` and `docs/conform-srs-07-drafts`; whichever merges later needs the same edit. |
| `docs/pohl/system-context.md` | 35 | `` `#115 REQ-QLT-001`, `#196 REQ-SYS-025` `` | `` `#115 REQ-SYS-028`, `#<D-b4dbfb> REQ-QLT-024`, `#196 REQ-SYS-025`, `#<D-145575> REQ-SYS-030` `` (the line names restriction, sign-on and revocation) |
| `docs/pohl/system-context.md` | 42, 86, 90, 117, 167, 171 | `` `#115 REQ-QLT-001` `` | `` `#115 REQ-SYS-028` `` (stale tag) |
| `docs/pohl/system-context.md` | 52 | `` `#196 REQ-SYS-025`, `#115 REQ-QLT-001` `` | `` `#196 REQ-SYS-025`, `#115 REQ-SYS-028` `` |
| `docs/pohl/system-context.md` | 68 | `` the platform stores or verifies no local passwords (`#196 REQ-SYS-025`, … `` and `` how soon access stops after enrolment ends (`#115 REQ-QLT-001`) `` | `` (`#196 REQ-SYS-025`, `#<D-145575> REQ-SYS-030`, … `` and `` (`#<D-b4dbfb> REQ-QLT-024`) `` |
| `.scratch/requirements-from-srs/issues/03-sso-and-enrolment-interface-requirements.md` | 8 | `the source of enrolment status, which #115 relies on.` | `which #115 and #<D-b4dbfb> REQ-QLT-024 rely on.` (ticket is `ready-for-agent`) |
| `.scratch/29148-only-requirements/drafts/07-a-software-requirement-type.md` | 31 | `both are typed `system` but sit in §9.6.18c Security` | If 07-a posts after 08: `both were typed `system` in §9.6.18c Security; ticket 08 re-derived them to `quality` and kept their REQ-SYS name tags, so their prefix now differs from their type.` |
| `docs/references/29148-divergences.md` | prefix-agreement entry | | Done in this commit as "planned, pending posting" (`08-g`). |

`docs/pohl/system-context.md` is owned by `write-system-context`; its edits are reference fixes only, no boundary change.

No edit, history or records: `docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md`, `2026-12-15-spec-section-and-strs.md`, `2026-12-16-evidence-redesign.md`, `2026-12-16-requirements-from-srs.md`, `2026-12-04-quality-issues-review.md`, `2026-12-19-29148-only-requirements.md`; `.scratch/29148-only-requirements/issues/01`, `03`, `08`. Test fixtures in `scripts/test-report-items.py` and `.claude/skills/check-traceability/test_check_links.py` use `REQ-QLT-001` as a made-up ID, not #115.
