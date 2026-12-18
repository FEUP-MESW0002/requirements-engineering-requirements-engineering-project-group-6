---
status: accepted, amended twice on 2026-12-04, amended by ADR-0008 on 2026-12-18
---

# Pohl's skills work on the team's issues, and the file track is retired

The group's goals, scenarios and requirements are GitHub issues, made from the templates in `.github/ISSUE_TEMPLATE/`. The skills that write and check them use Klaus Pohl, *Requirements Engineering* (2010), as first principles, and they write those issues directly. The template decides an artefact's format and Pohl decides its quality. Where Pohl needs information that a template has no field for, or defines a field differently, the skill raises a template suggestion as a `type:change` issue for the team to decide. It never adds sections to an issue body or edits a template.

This supersedes [ADR-0004](0004-requirements-files-are-a-parallel-track.md) and [ADR-0005](0005-no-stakeholder-requirements-in-the-file-track.md). The parallel file track in `docs/12-documentation/` (sphinx-needs artefacts, the issue mirror and the `document-requirements` skill) stays unmerged on branch `docs/requirements-documentation` as history. We rejected keeping it because skills that write the issues have to live on `main` beside the templates, and a second, unmaintained set of artefacts would only drift from the issues. REQ-STK stays in the issues, as the template has it; Pohl's view that a stakeholder's concrete need is a usage-level goal becomes a template suggestion.

The skills read Pohl from a transcription of the book through a committed topic-to-pages map, `docs/references/pohl-2010/map.md`, not from curated quote files. The transcription is gitignored with the book, so the skills only work where it is present; without it they stop and say how to get it.

## Amendment (2026-12-04): Overarching Wiki deliverables live in `docs/wiki/`

Overarching course deliverables published on the repository's GitHub Wiki — starting with the system context and vision (`docs/wiki/System-Context.md`, Pohl ch. 4–6) — are authored and versioned as Markdown files under `docs/wiki/` rather than as GitHub issues (decisions 3–7 of the [system context grilling](../grilling/2026-12-04-system-context-and-wiki.md)). The repository is the source of truth so PRs, git history and Pohl skills can read them directly; `scripts/sync-wiki.sh` mirrors `docs/wiki/` to the GitHub Wiki (`.wiki.git`) on demand after explicit approval. Goals, scenarios and requirements remain GitHub issues under the templates in `.github/ISSUE_TEMPLATE/`.

## Amendment (2026-12-04, later): System context is a Pohl-skills input, not a Wiki deliverable

This reverses the amendment above. The group keeps its own GitHub Wiki, so the system context no longer goes there and the repository no longer mirrors anything to the Wiki. It lives at `docs/pohl/system-context.md` as the Pohl skills' working model of the system vision and system context (Pohl ch. 4–6). The skills read it to keep their drafts inside the system boundary. The group has not reviewed it, and it is not a group deliverable. `docs/wiki/` and `scripts/sync-wiki.sh` are removed ([scope grilling](../grilling/2026-12-04-scope-system-context-to-pohl.md)).
