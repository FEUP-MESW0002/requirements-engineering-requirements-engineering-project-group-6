# Instructions for coding agents

## Git

- Before committing changes to the elicitation docs (`docs/11-requirements-elicitation/`), run the `elicitation-consistency` skill.
- Don't push without asking.

## Agent skills

### Issue tracker

Issues are tracked in this repo's GitHub Issues, using the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Uses the five default triage labels (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

### Requirements documentation

To write or review a goal, scenario or requirement in `docs/12-documentation/`, or record a departure from Pohl, use the `document-requirements` skill (`.claude/skills/document-requirements/SKILL.md`).
