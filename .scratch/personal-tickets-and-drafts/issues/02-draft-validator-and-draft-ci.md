# 02: Draft validator and draft CI

**What to build:** A requirement draft in `.scratch/drafts/` is checked against the GitHub issue templates, locally and in CI. A malformed draft fails the check. A teammate's pull request that doesn't touch `.scratch/**` never runs it (grilling record 2026-12-18, decisions 4, 8, 9, 13 and 21).

The ticket fixes the draft format:

- One Markdown file per draft.
- YAML front matter holds the issue template's fields.
- The body keeps the template's sections.
- The ID is `D-` plus 6 random hex digits, such as `D-3f9a2c`, generated when the draft is created.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] The validator reads the required fields and dropdown options from the issue templates themselves, so a template change needs no validator change.
- [ ] It reports a missing required field, a dropdown value outside the options, a duplicate draft ID, and a `Derives from` entry that matches neither a draft ID nor an issue number.
- [ ] It passes on a valid goal, scenario and requirement draft, and fails on each kind of error. Fixture tests cover both cases, in the style of the existing script tests.
- [ ] A separate workflow runs it only on pull requests and pushes that touch `.scratch/**`.
- [ ] The draft format is documented where the writing skills and Alef will find it.
