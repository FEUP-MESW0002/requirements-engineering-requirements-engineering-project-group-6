# Grilling record: promoting the six team-analysis drafts

2026-12-21.

**Problem:** Daniel Marques approved promoting Alef's six requirement drafts in `.scratch/drafts/` to group issues ([ADR 0008](../adr/0008-personal-tickets-and-drafts-live-in-files.md)). The scripted promotion step (`personal-tickets-and-drafts/04`) isn't built, and the issue template lacks some of the drafts' fields.

No glossary term or ADR changes.

## Facts found

- `main` held the drafts without the changes of ticket `29148-only-requirements/06`. Its commit `bdb0507` was made after PR #309 merged, so it stayed on `feat/requirements-from-srs-07`.
- In that version, the level draft's Rationale pointed to a risk held only in the front matter, which is not posted.

## Decisions

1. **Daniel's approval is for promotion, not the requirements themselves.** The issues start at `status:proposed`, milestone v0.2. Daniel is set as their Validator on the board and approves or rejects them there.
2. **The `bdb0507` text is the one promoted.** It is brought into the promotion branch first.
3. **Each Rationale ends with a `Risk:` paragraph** taken from the draft's front matter, because the template has no Risk field ([#317](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/317)). Difficulty is left out until the team decides #317. The verification methods are already in the Acceptance Criteria.
4. **No `area:` label.** `area:availability`, which the parents #9 and #31 carry, is about when students are free. Service availability is the platform being up. This departs from the `write-requirement` default of copying the parent's area.
5. **The §9.6.4 interface prose enters `report/4-SRS.md` in the same branch** that deletes the drafts.
6. **Promotion is done by hand,** following `write-requirement` step 7. The level is posted first, because its three factors derive from it.
7. **Each issue's Changelog starts with one `Created` row.** The drafts' own history stays in Git.

## Result

| Draft | Issue |
|---|---|
| D-71daa0, service availability level | #331 REQ-QLT-031 |
| D-399489, checkpoint | #332 REQ-QLT-032 |
| D-a45e8a, recovery | #333 REQ-QLT-033 |
| D-8b13ff, restart | #334 REQ-QLT-034 |
| D-28da7c, mobile browsers | #335 REQ-QLT-035 |
| D-34b908, WCAG 2.1 AA | #336 REQ-QLT-036 |
