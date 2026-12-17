# Traceability IDs

Every belief, interview, finding and piece of evidence has a stable ID. Cite the ID, not "Finding 3" or "message 13", so references still work when files are merged or renamed. `scripts/trace.sh` reads these IDs and builds the trace matrix (belief → finding → evidence) from the findings in the `05-synthesis.md` files, and fails if a finding cites a belief, message or finding that doesn't exist. IDs cited outside the findings (debriefs, next steps, plans, indexes) are not checked.

| ID | What it names | Defined in | Example |
|---|---|---|---|
| `B<n>` | Belief about the problem | [context](01-context.md) | `B3` |
| `I<n>` | Interview with stakeholder *n* | `04-interviews/s<n>-*/` | `I3` (Tiago) |
| `I<n>-M<k>` | Message *k* of Interviews 1 and 2 | that interview's `03-transcript.md` | `I1-M13` |
| `I<n>-<k>` | Message *k* of Interview 3 onwards, written `[I3-28]` | that interview's `03-transcript.md` | `[I3-28]` |
| `F-I<n>-<kk>` | Finding *kk* from the synthesis of interview(s) *n* | the synthesis that defines it | `F-I12-01` (Interviews 1 and 2), `F-I3-02` |
| `R<n>` | Record *n* of the elicitation workshop | [workshop elicitation record](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation#elicitation-record) (wiki) | `R5` |
| `W-<kk>` | Candidate finding *kk* from the elicitation workshop | [workshop candidate findings](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation#candidate-findings-and-validation) (wiki) | `W-04` |
| `Obs ~hh:mm`, `Obs, <speaker>` | The note at time *hh:mm* in the workshop observer's record. The note's speaker label (such as "seeker") says who spoke. A note with no time is cited by its speaker, as in `Obs, provider overall` | [workshop observer's record](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation#observers-record) (wiki) | `Obs ~09:53` |
| `G-<NNN>`, `REQ-<T>-<NNN>`, `SCN-<NNN>`, `TASK-<NNN>`, `BL-<NN>` | Goals, requirements (`<T>` is `STK` stakeholder, `SYS` system or `QLT` quality), scenarios, tasks, baselines | GitHub issues | `G-301`, `REQ-SYS-301` |

Rules:

- A finding is defined once: as a `### F-...` heading, or as a findings-log row starting `| **F-...** |`. Everything else cites it.
- Each finding cites the beliefs it bears on and the messages it rests on.
- IDs are never reused. If a finding is dropped, its ID stays retired.
- The workshop record (R, W and Obs) lives only on the [workshop wiki page](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation), and is edited there. Its scope is the page's [Scope section](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation#workshop-scope).
- Every finding, F or W, has a validation status: confirmed, rejected or open. See [the findings log](05-synthesis.md#findings-log) for what each value means.
- Requirements are numbered separately per type, so `REQ-STK-301` and `REQ-SYS-301` are different requirements. A `REQ-SYS` or `REQ-QLT` may derive from several `REQ-STK`s, or from none when it traces straight to the stakeholder need in its Source ([ADR 0002](../adr/0002-29148-over-team-conventions.md); ISO/IEC/IEEE 29148:2018 §6.4.3.5, pp. 40–41). Its `Derives from` lists every parent, or is blank if it has none, and it is a sub-issue of the first one listed, never linked by sharing a number.
- Requirements created before 20 Nov 2026 used `REQ-F` (functional), `REQ-Q` (quality) and `REQ-C` (constraint). When one is moved to the new types it gets a new ID, and its old ID stays retired; the issue number (`#n`) still links to it.
