# 08-f: Board field changes and posting commands

Ticket `29148-only-requirements/08`, phase 1. Run only on Alef's OK, in this order. Project 24 "Group 6: requirements".

## Board fields

| Item | Field | Now | New |
|---|---|---|---|
| #196 REQ-SYS-025 (`PVTI_lADOBYoX3s4BrcVIzhObDjQ`) | Spec Section | `SRS: Software system attributes / Security` | unchanged |
| #196 | Source | `REQ-STK-011, REQ-QLT-001` | `REQ-STK-011` (REQ-QLT-001 is #115's old tag, and #115 left Source; #115's board Source leaves out its team decision line too) |
| #196 | Status, Kind, Validator | Proposed, Requirement, danielmrqs | unchanged |
| #115 REQ-SYS-028 (`PVTI_lADOBYoX3s4BrcVIzhMIYis`) | Spec Section | `SRS: Software system attributes / Security` | unchanged |
| #115 | Source, Status, Kind | `G-001, W-02, W-07, F-I12-04`, Proposed, Requirement | unchanged |
| new REQ-SYS-030 (D-145575) | Status / Kind / Spec Section / Source | — | Proposed / Requirement / `SRS: Logical database` / `REQ-STK-011` |
| new REQ-QLT-024 (D-b4dbfb) | Status / Kind / Spec Section / Source | — | Proposed / Requirement / `SRS: Software system attributes / Security` / `G-001, F-I12-04` |

Validator stays blank on the new items until they move to In validation.

## Derived fields (clause-to-type table, `docs/agents/issue-tracker.md`)

| Requirement | Clause | Type | Label | Spec Section | Name tag |
|---|---|---|---|---|---|
| #196 | §9.6.18c | quality (was system) | `type:req-quality` (was `type:req-system`) | Security | REQ-SYS-025, kept |
| #115 | §9.6.18c | quality (was system) | `type:req-quality` (was `type:req-system`) | Security | REQ-SYS-028, kept |
| D-145575 | §9.6.15 | system | `type:req-system` | Logical database | REQ-SYS-030, new |
| D-b4dbfb | §9.6.18c | quality | `type:req-quality` | Security | REQ-QLT-024, new |

## Commands

```sh
R=FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6
D=.scratch/29148-only-requirements/drafts
body() { awk 'c<2 && /^---$/ {c++; next} c>=2' "$1" | grep -v '^<!--'; }   # drop front matter and the note

# 1. New issues (set ID and Type in the body first: REQ-SYS-030 / system, REQ-QLT-024 / quality)
gh issue create -R $R --title "REQ-SYS-030: Store no user passwords or password hashes" --body-file <(body $D/08-c-D-145575-no-stored-passwords.md) \
  --label type:req-system,status:proposed,priority:high,area:trust --assignee @me --milestone v0.2 --parent 196
gh issue create -R $R --title "REQ-QLT-024: End access once UPorto enrolment ends" --body-file <(body $D/08-d-D-b4dbfb-end-access-when-enrolment-ends.md) \
  --label type:req-quality,status:proposed,priority:high,area:trust --assignee @me --milestone v0.2 --parent 114
# --parent is in the installed gh (2.107.0, `gh issue create --help`); on gh older than 2.94 use the sub_issues API in docs/agents/issue-tracker.md.
# then: gh api -X PATCH repos/$R/issues/<n> -f type=Requirement; gh project item-add 24 --owner FEUP-MESW0002 --url <url>; set fields above

# 2. Fill #<D-145575> / #<D-b4dbfb> in 08-a, 08-b, 08-e, 08-h; then revise the originals
gh issue edit 196 -R $R --body-file <(body $D/08-a-196-revised.md) --title "REQ-SYS-025: Authenticate every user only through UPorto single sign-on" \
  --remove-label type:req-system --add-label type:req-quality
gh issue edit 115 -R $R --body-file <(body $D/08-b-115-revised.md) --title "REQ-SYS-028: Admit at sign-in only people currently enrolled at UPorto" \
  --remove-label type:req-system --add-label type:req-quality
# 3. Board Source on #196 (gh project item-edit, field Source)
# 4. Citing-issue edits in 08-e (#114, #176, #184, #200, #201), each with its Changelog row
# 5. Ask Pedro on #15 (fill the two numbers in 08-h first); #15's body is not edited now
gh issue comment 15 -R $R --body-file <(awk 'f; /^---$/ {f=1}' $D/08-h-comment-15.md)
# 6. Only after Pedro agrees in that thread: the #15 Refined by edit in 08-e, with its Changelog row
# 7. Repo file edits in 08-e; register entry from "planned" to "done"
python3 .claude/skills/check-traceability/check-links.py 196 115 114 <new numbers>   # add 15 once its edit is made
```
