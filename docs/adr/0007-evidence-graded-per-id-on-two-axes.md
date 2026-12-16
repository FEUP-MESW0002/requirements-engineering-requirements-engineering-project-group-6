# Evidence is graded per cited ID, on two axes, from where each ID is defined

Status: proposed, pending the group's review of the [2026-12-16 evidence grilling record](../grilling/2026-12-16-evidence-redesign.md).

A requirement's **Evidence** is a pair: its **Origin** (who the statement comes from) and its **Certainty** (how settled the statement is). Both are read from the definition of each ID its Source cites: the wiki's workshop page for R, Obs and W, the findings logs for F, and the context document for B. Nothing is read from the prose an author writes around an ID.

We chose this for three reasons:
- All our sessions were simulated. The interviews were ChatGPT personas, and in the workshop fellow students played the stakeholders, except the generic student, who answered as themselves. A single "stakeholder statement" grade hid that.
- Under the old grading, the same finding got different grades depending on how an author annotated it.
- Who said something and how settled it is are different questions. One ladder can't rank, for example, a real stakeholder's open question against a confident answer from a chatbot persona.

## Considered Options

- **One ladder read from the Source text** (#262): simple, but the grade depends on annotations, and simulated sessions count as stakeholder statements.
- **One ladder with a "simulated" rung**: still mixes the two questions, and leaves the place of an open question arbitrary.
- **Move the workshop record back into the repo**: it would get pull-request review. We rejected this because the wiki works as a source, since the build can clone it. Instead, the report pins the wiki commit it graded against, which makes unreviewed edits visible.

## Consequences

- Grades fall where the records don't show a check. A W counts as confirmed only when its row names the read-back evidence.
- The build depends on the wiki page's format. Missing metadata degrades the grade and warns. Only an ID defined nowhere, or a change to the page's format, fails the build.
- When a finding is confirmed, every requirement citing it is upgraded without anyone editing those requirements.
- Supersedes the Evidence consequence of [ADR 0002](0002-29148-over-team-conventions.md).
