---
name: document-requirements
description: Write or review one goal, scenario or requirement in docs/12-documentation/, following Pohl (2010). Use when asked to write, add, draft, review or check a goal (G-n), scenario (S-n) or solution-oriented requirement (R-n) on the file track, or when a departure from Pohl is decided.
---

# Document requirements

Writes or reviews **one** artefact (goal, scenario or requirement) on the file track in `docs/12-documentation/`. Terms follow `GLOSSARY.md`: read it before writing. The folder's `README.md` and its `goals/`, `scenarios/`, `requirements/` READMEs say how each kind is laid out.

Work from the **quote files** in `docs/references/pohl-2010/`, never the book or its OCR. Every rule you apply or cite is a quote there, with its section and page.

| Kind | Template | Rules for that kind |
|---|---|---|
| Goal | `templates/goal.md` | `goals.md` § "The seven rules for documenting goals" (Examples 8-2 to 8-8 below it) |
| Scenario | `templates/scenario.md` | `scenarios.md` § "The eleven rules (§11.4)". The Scenario steps follow all eleven; the short description (the narrative) follows all but Rule 6, numbering |
| Requirement | `templates/requirement.md` | The four requirement checks below |

The **requirement checks**, each quoted in `requirements.md` or `documentation.md`:

1. *Type*: the statement fits its `:req_type:` definition (Definition 2-3 functional, 2-4 quality, 2-5 constraint).
2. *Quality property*: a quality requirement names its property from Tab. 2-1.
3. *Elicited from*: `:traces_to:` names the scenario or goal it came from (§13.2.2, "Key relationships").
4. *Acceptance criteria*: they exist and make the implemented system testable against it ("Acceptance criteria for the system", §16.4.2, Examples 16-6 and 16-7). The statement may use the Fig. 17-4 pattern; it isn't required.

All three kinds are also held to the ten **16.3 criteria**: `documentation.md`, the sections headed "16.3 criterion: …".

## 1. Sync the issue mirror

From the repo root run `scripts/sync-issues.py` (it reads GitHub with `gh` and writes only `docs/12-documentation/issues/`; `--docs DIR` points it at another folder). Done when it exits 0. If it lists artefacts citing an issue that changed, tell the user, and when you're reviewing one of them, treat the change as input to *Up to date*. If `gh` fails, say so and carry on with the mirror as it is.

## 2a. Write

1. **ID.** Take the next free number for the kind: one above the highest in the folder *and* in history (`git log --all --name-only --format= -- docs/12-documentation/ | grep -oE '[GSR]-[0-9]+' | sort -u`), or 1 if there is none. IDs are never reused.
2. **Copy** the template to `<kind folder>/<ID>-<slug>.md`, replace `G-<n>`/`S-<n>`/`R-<n>` and `<Name>`, and delete the leading `<!-- … -->` comment.
3. **Fill the basic attributes** the template comment names, plus `:areas:` and `:issues:`; leave the rest as the template has them, for a later pass. `:responsible:` is the user unless they name someone else. Content comes from the user, the elicitation docs (`docs/11-requirements-elicitation/`) and the issue mirror.
4. **Cite sources.** `:source:` names where the content comes from, several separated by `;`: a stakeholder role, an elicitation doc path with its finding, record or message ID, or an issue written `issue 42`. Write `issue 42`, never `#42`: in a directive option, ` #` starts a comment and fails the build. An issue the content comes from goes in both `:source:` and `:issues:`; under `:issues:` by number only (`42, 57`), never by the team's issue IDs such as G-300. Cite a closed issue together with the one that replaced it.
5. **Write the text** against the rules for that kind, reading their quotes first. Links the build checks (super-goal, goals satisfied, elicited from, dependencies) go in their link fields; prose may still mention an artefact or a step, such as "S-1 step 1". Note a non-obvious rule choice in Supplementary/Additional information.
6. **Changelog:** set the v0.1 row's date to today and author to the user.
7. **Self-review:** run step 2b on your draft and fix every *not met* you can, then go to step 3.

## 2b. Review

Read the artefact, the artefacts it links to and those linking to it (its page lists them), and the issues it cites. Report one table, every row filled:

| Check | Verdict | Evidence | Fix |
|---|---|---|---|

- One row per 16.3 criterion (all ten, in the book's order), then one row per rule for that kind (all seven goal rules, all eleven scenario rules, or the four requirement checks).
- Verdict is *met*, *not met* or *n/a*, and *n/a* says why. *Rated* is *n/a* while priority and criticality are `—`: they stay so until a prioritisation technique is chosen. *Correct* judges the content against its sources and flags anything unnecessary; stakeholder confirmation waits for validation, which is deferred, so it alone is no reason for *not met*.
- Evidence quotes the artefact's own words; Fix is a concrete rewrite or next step, `—` when met. Cite the rule as `goals.md` Rule 3, `documentation.md` 16.3 Verifiable, and so on.

Done when the table has every row. When the user asked for the review, change the file only if they then ask; build after any change (step 3).

## 3. Build

From `docs/12-documentation/` run `./check.sh` (needs `pip install -r requirements.txt` and Graphviz; the README has the setup). Done when it ends with `build succeeded.` A failure names the artefact and attribute: fix it and rebuild. A goal with no scenario only shows on the Gaps page; mention it, it doesn't need fixing.

## Divergence from Pohl

A **departure** is doing what a quoted rule or table says otherwise. Choosing among options Pohl himself offers (type scenarios over instance scenarios, say) is not one: record nothing. When the user (Alef) decides a departure, while writing or reviewing, add a row to `docs/12-documentation/divergences-from-pohl.md` in the same change:

| Pohl says | We do | Why | Decided in |
|---|---|---|---|

*Pohl says* is the quote with its table/section and page, linked to its heading in the quote file; *Decided in* links where the decision is recorded (an ADR, a grilling record, or the artefact's Changelog row). A departure from the *course* goes in an ADR instead. Rebuild after adding the row.
