# Traceability IDs

Every belief, interview, finding and piece of evidence has a stable ID. Cite the ID, not "Finding 3" or "message 13", so references still work when files are merged or renamed. `scripts/trace.sh` reads these IDs and builds the trace matrix (belief → finding → evidence) from the findings in the `05-synthesis.md` files, and fails if a finding cites a belief, message or finding that doesn't exist. IDs cited outside the findings (debriefs, next steps, plans, indexes) are not checked.

| ID | What it names | Defined in | Example |
|---|---|---|---|
| `B<n>` | Belief about the problem | [context](01-context.md) | `B3` |
| `I<n>` | Interview with stakeholder *n* | `04-interviews/s<n>-*/` | `I3` (Tiago) |
| `I<n>-M<k>` | Message *k* of Interviews 1 and 2 | that interview's `03-transcript.md` | `I1-M13` |
| `I<n>-<k>` | Message *k* of Interview 3 onwards, written `[I3-28]` | that interview's `03-transcript.md` | `[I3-28]` |
| `F-I<n>-<kk>` | Finding *kk* from the synthesis of interview(s) *n* | the synthesis that defines it | `F-I12-01` (Interviews 1 and 2), `F-I3-02` |
| `R<n>` | Record *n* of the elicitation workshop | [workshop elicitation record](06-workshop/05-elicitation-record.md) | `R5` |
| `W-<kk>` | Candidate finding *kk* from the elicitation workshop  | [workshop findings](06-workshop/06-findings.md) | `W-04` |
| `G-<NNN>`, `REQ-<T>-<NNN>`, `SCN-<NNN>`, `TASK-<NNN>`, `BL-<NN>` | Goals, requirements (`<T>` is `STK` stakeholder, `SYS` system or `QLT` quality), scenarios, tasks, baselines | GitHub issues | `G-301`, `REQ-SYS-301` |

Rules:

- A finding is defined once: as a `### F-...` heading, or as a findings-log row starting `| **F-...** |`. Everything else cites it.
- Each finding cites the beliefs it bears on and the messages it rests on.
- IDs are never reused. If a finding is dropped, its ID stays retired.
- Requirements are numbered separately per type, so `REQ-STK-301` and `REQ-SYS-301` are different requirements. A `REQ-SYS` or `REQ-QLT` may derive from several `REQ-STK`s, or from none when it traces straight to the stakeholder need in its Source ([ADR 0002](../adr/0002-29148-over-team-conventions.md); ISO/IEC/IEEE 29148:2018 §6.4.3.5, pp. 40–41). Its `Derives from` lists every parent, or is blank if it has none, and it is a sub-issue of the first one listed, never linked by sharing a number.
- Requirements created before 20 Nov 2026 used `REQ-F` (functional), `REQ-Q` (quality) and `REQ-C` (constraint). When one is moved to the new types it gets a new ID, and its old ID stays retired; the issue number (`#n`) still links to it.
