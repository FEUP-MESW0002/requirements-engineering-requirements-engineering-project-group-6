# 01: Convert the 13 open work tickets to files

**What to build:** Every open `ready-for-agent` issue (#61, #62, #63, #139, #263–#270, #287) becomes a local ticket file, and its GitHub issue is closed with a pointer to that file. Alef's open work then lives only in `.scratch/`, and the group's issue list holds no open work tickets (grilling record 2026-12-18, decision 7).

Group the tickets into one feature folder per originating grilling record, named after the record's slug:

| Folder | Issues | Grilling record |
|---|---|---|
| `requirements-from-srs/` | #263–#270 | 2026-12-16-requirements-from-srs |
| `rm-tool-experiment/` | #61, #62, #63 | 2026-11-23-rm-tool-experiment |
| `evidence-redesign/` | #287 | 2026-12-16-evidence-redesign |
| `pohl-skills/` | #139 | Confirm the record from the issue body |

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [x] Each issue is one file in the local-ticket template: `# NN: Title`, **What to build:**, **Blocked by:**, **Status:** and checkbox criteria, not the GitHub issue's section headings.
- [x] Context links from the issue body (Parent, Decisions, grilling record, ADRs) are kept in **What to build:**.
- [x] Each file carries a `Was: #N` line near the top.
- [x] Within each folder, tickets are numbered from `01` in dependency order (blockers first), not by old issue number.
- [x] Every `Blocked by #N` in an issue body is rewritten to the new `NN` in the same folder. If a blocker would cross folders, stop and ask Alef.
- [x] The issue's comments (#139 has one) are copied under a `## Comments` heading at the bottom of the file.
- [ ] Each converted issue is closed with a comment linking to its file on `main`. Closed tickets are left untouched.
- [ ] `gh issue list --label ready-for-agent --state open` returns nothing.
