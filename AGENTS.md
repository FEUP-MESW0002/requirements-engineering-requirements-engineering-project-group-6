# Instructions for coding agents

## Git

- Before committing changes to the elicitation docs (`docs/11-requirements-elicitation/`), run the `elicitation-consistency` skill.
- Don't push without asking.

## Private references

New worktrees link the books automatically through the `post-checkout` hook in `.githooks/`. If a book is still missing, run `python3 scripts/setup-books.py` from the repository root. See `docs/books/README.md` for first-time setup. Keep references and local links out of Git.

### ISO/IEC/IEEE 29148:2018

When drafting or reviewing requirements, structuring specifications, or assessing conformance, use `docs/books/iso-29148-md/README.md` to find and read the relevant clauses.

- Cite the clause and printed page when attributing guidance to the standard. Preserve the distinction between “shall”, “should” and “may”.
- Verify quotations against the PDF. Treat AI figure notes and example outlines as explanatory material.
- If the Markdown reference is missing, look for `docs/books/ISO-IEC-IEEE-29148-2018.pdf`. Flag any conclusions you could not verify.
- Point out and explain every divergence from 29148. When a term, field, rule or structure of ours, existing or proposed, differs from the standard, say so in your output: name our term and what 29148 calls it, or say that 29148 never mentions it. Cite the clause and page, and explain the consequence. Check `docs/references/29148-divergences.md` first, and add any new divergence to it.

## Agent skills

### Issue tracker

Issues are tracked in this repo's GitHub Issues, using the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default triage labels (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
