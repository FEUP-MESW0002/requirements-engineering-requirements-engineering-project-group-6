# Traceability IDs

Every belief, interview, finding and piece of evidence has a stable ID. Cite the ID, not "Finding 3" or "message 13", so references still work when files are merged or renamed. `scripts/trace.sh` reads these IDs and builds the trace matrix (belief → finding → evidence) from the findings in the `05-synthesis.md` files, and fails if a finding cites a belief, message or finding that doesn't exist. IDs cited outside the findings (debriefs, next steps, plans, indexes) are not checked.

| ID | What it names | Defined in | Example |
|---|---|---|---|
| `B<n>` | Belief about the problem | [context](01-context.md) | `B3` |
| `I<n>` | Interview with stakeholder *n* | `04-interviews/s<n>-*/` | `I3` (Tiago) |
| `I<n>-M<k>` | Message *k* of Interviews 1 and 2 | that interview's `03-transcript.md` | `I1-M13` |
| `I<n>-<k>` | Message *k* of Interview 3 onwards, written `[I3-28]` | that interview's `03-transcript.md` | `[I3-28]` |
| `F-I<n>-<kk>` | Finding *kk* from the synthesis of interview(s) *n* | the synthesis that defines it | `F-I12-01` (Interviews 1 and 2), `F-I3-02` |
| `G-<NNN>`, `REQ-<TYPE>-<NNN>`, `SCN-<NNN>`, `TASK-<NNN>` | Goals, requirements, scenarios, tasks | GitHub issues | `G-001` |

Rules:

- A finding is defined once: as a `### F-...` heading, or as a findings-log row starting `| **F-...** |`. Everything else cites it.
- Each finding cites the beliefs it bears on and the messages it rests on.
- IDs are never reused. If a finding is dropped, its ID stays retired.
- The [frozen lab report](../10-deliverables/2026-10-22-stakeholder-interview-lab.md) predates these IDs and keeps its own numbering. Its belief 3 is now B3 (favors), B5 (small fees) and B4 (using software to offer either).
