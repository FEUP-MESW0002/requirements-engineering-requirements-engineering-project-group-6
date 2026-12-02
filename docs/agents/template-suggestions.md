# Raising a template suggestion

How a writing skill raises a **template suggestion** (`GLOSSARY.md`): one `type:change` issue for the team, plus an entry in the divergence log. Every writing skill uses this file, so the mechanism lives here only. Nobody edits `.github/ISSUE_TEMPLATE/` because of a suggestion alone ([ADR-0006](../adr/0006-pohl-skills-work-on-the-issues.md)).

## When

Pohl needs information that the template has no field for, or defines a field differently. `check-artefact` lists these as template suggestion candidates. One suggestion covers one field of one template, however many issues showed it.

## 1. Check it isn't raised already

```sh
gh issue list --state all --label type:change --json number,title,state,body
```

Read the "Template suggestions" section of `docs/12-documentation/divergences-from-pohl.md` too. If the same field is already suggested, name that issue and stop. If the earlier suggestion was rejected, say so and raise a new one only when Alef asks.

## 2. Draft the issue

Quote Pohl from the transcription, through `docs/references/pohl-2010/map.md`, with the page from the `<!-- p. N -->` marker above the passage.

- **Title:** `Template suggestion: <template> <field>: <what changes>`, e.g. `Template suggestion: goal Goal level: add a dropdown`.
- **Labels:** `type:change`. **Assignee:** `@me`.
- **Body:**

```markdown
A template suggestion from the Pohl skills (ADR-0006). The team decides; nobody edits the template because of this issue alone.

### Pohl

> <passage, quoted>

<section>, p. <N>.

### Template

`.github/ISSUE_TEMPLATE/<file>.yaml`, field "<field>": <what it lacks, or how it defines the field differently>.

### Suggestion

<the proposed field: label, type (input, textarea or dropdown), options, description>, and what it would change in the issues already written.

### Seen on

<the issues where it showed, e.g. #42 G-003>
```

## 3. Show it, then write

Show Alef the whole draft. Only on his OK:

1. `gh issue create --title "..." --label type:change --assignee @me --body-file <file>`.
2. Add the entry to "Template suggestions" in `docs/12-documentation/divergences-from-pohl.md`, in the format that section gives, with **Outcome:** open. Remove its "None raised yet." line if it is still there.
3. Update any `GLOSSARY.md` definition that calls this suggestion "still to be raised", so it names the issue.

Commit the doc changes on the current branch. Report the issue's URL.
