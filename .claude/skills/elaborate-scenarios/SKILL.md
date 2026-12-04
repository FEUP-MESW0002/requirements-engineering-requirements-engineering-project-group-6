---
name: elaborate-scenarios
description: Elaborate a main scenario into its missing alternative, exception, negative and misuse scenarios (§10.2–10.3, §10.7), and write the ones Alef picks through write-scenario. Use when asked to elaborate a scenario or find missing alternative, exception, negative or misuse scenarios for a main scenario.
---

# Elaborate a main scenario

One run starts from one **main scenario** issue (`.github/ISSUE_TEMPLATE/scenario.yaml`) and finds its missing alternative, exception, negative and misuse scenarios under the same goal. Terms follow `GLOSSARY.md`. The template decides the format; Pohl decides the quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)).

This skill plans across scenarios. Every scenario Alef picks is drafted, self-checked and written through the `write-scenario` skill; every `gh` write waits for Alef's OK on the exact draft. Reading is free.

## 1. Read the rules

Read `.claude/skills/write-scenario/SKILL.md`, `.claude/skills/check-artefact/SKILL.md` and `.claude/skills/check-artefact/scenario-rules.md`. Then read, through `docs/references/pohl-2010/map.md`, the "Scenarios (ch. 9–12)" spreads for the Ch. 10 intro, §10.2–10.3 and §10.7 (`pp-148-149`, `pp-150-151`, `pp-152-153`, `pp-160-161`, `pp-162-163`) plus the spreads `check-artefact` step 3 lists for every artefact (`pp-300-301`, `pp-66-67`, `pp-68-69`, `pp-70-71`, `pp-76-77`, `pp-78-79`) in full. If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Read `docs/pohl/system-context.md` in full. If `docs/pohl/system-context.md` is missing, stop and point to the `write-system-context` skill (decision 10 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Never elaborate scenarios without the system context.

Cite a page from the `<!-- p. N -->` marker above the passage.

## 2. Read the scenario and existing issues

Read the target scenario `#<N>`, its parent issue, and every scenario issue in the repo (open and closed, with `labels`):

```sh
gh issue view <N> --json number,title,body,labels,comments
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
gh issue list --state all --label type:scenario --limit 300 --json number,title,state,labels,body
```

Validate the target before continuing:

- Confirm `#<N>` carries `type:scenario` and `Variant` `main`. If it isn't a main scenario, say so and stop (naming any related main scenario in `References`).
- If `#<N>` carries `status:rejected`, say so and stop.
- Derive `#<G>` from `#<N>`'s `Goal satisfied` field, and check it against `#<N>`'s GitHub parent issue. If the parent is missing (404) or differs from `Goal satisfied`, stop and report the mismatch.

Then read `#<G>` and its sub-issues:

```sh
gh issue view <G> --json number,title,body,labels
gh api repos/{owner}/{repo}/issues/<G>/sub_issues --paginate --jq '.[] | [.number,.title,.state] | @tsv'
```

Read any elicitation `Source:` IDs named in `#<N>` or `#<G>` under `docs/11-requirements-elicitation/`, and any sibling REQ-STK or REQ-QLT issues under `#<G>`, so candidates stay grounded in the project's domain.

## 3. Find the missing scenarios

Scenario-type definitions live in `.claude/skills/check-artefact/scenario-rules.md` ("Scenario types"); Pohl's types overlap (p. 148), so one candidate can combine values across `Goal satisfaction`, `Variant` and `Misuse`. Walk `#<N>`'s goal, actors, pre-conditions, interactions and post-conditions using these four search prompts:

- **Alternative prompt** (Def. 10-8, p. 161; Hint 10-4, p. 163): look for another sequence of interactions that **still satisfies `#<G>`**. State the condition that starts it and where it diverges from `#<N>`.
- **Exception prompt** (Def. 10-9, pp. 162–163; Hint 10-4, p. 163): look for an exceptional event **during `#<N>`** where the platform reacts to satisfy `#<G>` as far as is achievable. Name the triggering event, where during `#<N>` it happens, and the platform's reaction. An event after `#<N>` has already ended is not an exception to `#<N>` (p. 162).
- **Negative prompt** (Def. 10-2, pp. 150–151): look for sequences that **fail to satisfy `#<G>`**, delimiting the positive scenarios. Propose `negative (allowed)` or `negative (forbidden)` (pp. 150–151).
- **Misuse prompt** (Def. 10-3, pp. 151–152): look for a **hostile actor** using `#<N>`'s actors or interactions against the stakeholders' intentions, to surface safety or security requirements.

When locating where a candidate branches or triggers:

- **Never invent step numbers.** Cite step numbers only when `#<N>` has `Steps (optional)` filled in. When `#<N>` has no Steps (`_No response_`), quote the exact Narrative sentence where the candidate branches or occurs.

Check every candidate against the scenario issues read in step 2:

- **Open, non-rejected issues:** if an open issue without `status:rejected` covers a candidate **and** follows the scenario rules, drop the candidate and list that issue under **Already covered** in step 4.
- **Rule-breaking existing issues:** if an existing related issue breaks a rule (for example, an exception whose event happens after `#<N>` ended, such as `#108` or `#158`), list it under **Findings on existing issues** in step 4 rather than treating it as valid coverage.
- **Closed issues don't count as coverage:** if only a closed issue covers a candidate, still propose the candidate and name the closed issue as earlier work (for example `#11 SCN-301`).
- **Rejected issues don't count as coverage:** ignore `status:rejected` issues when checking coverage (you may mention them as rejected context if helpful, never as coverage).
- Deduplicate overlapping candidates so each distinct scenario appears **once**, with a proposed `Goal satisfaction`, `Variant` and `Misuse`.

Check every candidate against `docs/pohl/system-context.md` (decision 9 of the [system context grilling](../../../docs/grilling/2026-12-04-system-context-and-wiki.md)). Whenever a candidate would introduce system behaviour that sits **outside the system boundary** (Section 2.2, §5.2 pp. 66–68), assumes placement for an item in the **system/context grey zone** (Section 3, §5.2 pp. 67–68) or pulls an item from the **irrelevant environment** or **context/irrelevant-environment grey zone** into the system context (Sections 5–6, §5.3 pp. 69–70, Hint 5-2), or **clashes with a context facet** (Section 7, §6.2 pp. 77–79 — e.g. turning informal reciprocal peer help into a transactional booking or gig-marketplace flow), do not silently assume it belongs inside the system. Flag it explicitly in step 4 and pause to ask Alef whether to:

1. **Keep it outside the system boundary** and narrow or drop the candidate;
2. **Move it inside the system boundary** and update `docs/pohl/system-context.md` via `write-system-context` (checking impact on existing artefacts, Hint 5-1, p. 68); or
3. **Leave it in the grey zone** as an open stakeholder question.

## 4. Show the list and let Alef pick

Show Alef, in chat:

1. **Target:** `#<N> <ID> <title>` and its parent goal `#<G> <ID> <title>`.
2. **Already covered:** valid, open, non-rejected scenario issues related to `#<N>` (`#<n> <ID>`, `Goal satisfaction` / `Variant` / `Misuse`, and one-line summary), showing why they were excluded.
3. **Findings on existing issues** (omit if none): any related existing scenario that breaks a rule, with the rule and page, noted as a finding rather than valid coverage.
4. **Missing scenarios:** one flat numbered list (each candidate listed once, not split into duplicate groups). Each entry gives:
   - Proposed title (`<actor + goal/event>`)
   - Proposed classification: `Goal satisfaction`, `Variant`, `Misuse`
   - Summary: where it branches or occurs (quoting the Narrative sentence when `#<N>` has no Steps; step numbers only when Steps exist), trigger/condition, and earlier closed work if any
   - Pohl's reason and page
   - **Follow-ups** (for every candidate proposed as `negative (forbidden)` or `Misuse: yes`): a preventing scenario or a `REQ-QLT` (pp. 151–152) that Alef can pick as another candidate or defer to `write-requirement` (#133). Nothing is written without a pick.
5. **Template suggestions:** list any new template suggestion candidate the run turns up (none if the `Goal satisfaction` / `Variant` / `Misuse` template covers all candidates).

Ask Alef which numbered scenarios to write, and to confirm or adjust the proposed `Goal satisfaction`, `Variant` and `Misuse` for each pick (plus whether he wants any listed follow-up written now or deferred). Wait for his reply.

## 5. Write the picked scenarios

For each scenario Alef picks, run `write-scenario` to create it under `#<G>`, using `Related scenario: #<N> <ID> <title>` in `References` (and any other related scenarios), with Alef's confirmed `Goal satisfaction`, `Variant` and `Misuse`. Tell `write-scenario` that its step 1 reading of the rules and Pohl spreads is already done in this run, so the rules are read once.

Each `write-scenario` run handles its own draft, `check-artefact` self-check, `gh` commands, `#<G>` `"Refined by"` + Changelog update, and reciprocal `Related scenario` + Changelog update on `#<N>` (and any other related scenario), waiting for Alef's OK before every write. Do not batch `#<G>` edits across scenarios.

## 6. Verify

Run the traceability link-check script on every created scenario, `#<G>`, `#<N>`, and any other updated related scenario:

```sh
.claude/skills/check-traceability/check-links.py <created and updated issue numbers>
```

Confirm it reports no finding the run caused. A finding about a field or link the run didn't write is older than the run: list it for Alef instead of fixing it. Then re-read each created scenario issue and `#<G>`, and confirm:

- Every created scenario's `Goal satisfaction`, `Variant` and `Misuse` match Alef's confirmed values.
- Every created scenario carries the expected labels (`type:scenario`, `status:proposed`, `area:*`), issue type (`Scenario`), milestone and project board fields, and names `#<G> <ID>` in `Goal satisfied`.
- `#<G>` has a new Changelog row for each created scenario.
- Report each created issue's URL, `#<N>`'s URL (and any other updated scenario's URL), and `#<G>`'s URL.
