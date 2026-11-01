# Elicitation docs: rules and rulings

Read by the `elicitation-audit` and `elicitation-fix` workflows and the `elicitation-consistency` skill. The rules say what may change and what counts as an issue. The rulings record what the authors already settled, so an audit never raises it again. Add a ruling whenever the authors decide something, reject a reported issue, or defer one.

## Scope

Everything under `docs/11-requirements-elicitation/`, plus the root `README.md` where it describes it. `docs/10-deliverables/` is out of scope: the submitted deliverables are never edited and never audited, and nothing is compared against them. Lines elsewhere that link to that folder are checked only as pointers: the target exists and the line describes it correctly, without opening the reports. IDs are defined in `docs/11-requirements-elicitation/00-ids.md`; finding categories in `docs/11-requirements-elicitation/04-interviews/s3-tiago/05-synthesis.md`.

## What may change

- **Submitted deliverables** (`docs/10-deliverables/`): never, not even a note. Its `README.md` is a fixed note about them and doesn't change either. `scripts/check-elicitation.py` fails if one changes.
- **Transcripts** (`03-transcript.md`): never change the recorded conversation (what the interviewer, persona or interviewee said). The analyst's sections after it (Observer's record, Evidence capture) may be edited directly, with no correction note.
- **Plans and setup prompts** (`01-setup-prompt.md`, `02-plan.md`): they record what was used at the time. Add a note rather than rewriting them.
- Everything else may be edited directly.

## What counts as an issue

Raise something only if it is one of these:

1. A claim the cited messages don't support, or a quote that isn't word for word. Check every clause of a synthesis implication on its own, including what it says about each persona or interview: each one needs a cited message that supports it.
2. Two docs that contradict each other.
3. A broken or dangling ID, link, anchor, count in words ("four beliefs") or numbered row.
4. A note or index that misdescribes a file or folder.
5. A finding whose category doesn't fit its definition (a conflict needs two positions that cannot both be true).
6. A broken rule from "What may change", or a "What changed" section outside 150-200 words.
7. Anything `scripts/check-elicitation.py` reports.

Not issues: style, wording preferences, tense, things that could be added, and anything a ruling below already settles.

## Rulings

Each ruling: date, what was settled, and where. Newest last.

- 2026-11-01: "Don't rewrite transcripts" protects only the conversation. Direct edits to the analyst's sections (Observer's record, Evidence capture) are allowed.
- 2026-11-01: The 4 Dec 2026 "All five members" review of all findings is still planned and is listed in `05-synthesis.md`'s next steps, citing F-I12-01..06 and F-I3-01..05. It is not listed in `s3-tiago/05-synthesis.md`.
- 2026-11-01: The submitted deliverables in `docs/10-deliverables/` are out of scope. They are never edited (the lab report was restored to exactly what was submitted, and its former header note replaced by a fixed `docs/10-deliverables/README.md`), never audited, and the working copies are never compared with them. Differences between the two are expected.
- 2026-11-01: Rule 1 now asks for every clause of a synthesis implication to be checked against its citations, after a full audit missed an unsupported clause in F-I12-06 that a later re-audit caught.

## Deferred

Issues the authors chose not to decide yet. An audit doesn't raise these again; the skill reminds the authors of them at each run.

(none)
