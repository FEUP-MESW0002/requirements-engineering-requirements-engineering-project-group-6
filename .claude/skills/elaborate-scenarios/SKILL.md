---
name: elaborate-scenarios
description: Elaborate a main scenario into its missing alternative, exception, negative and misuse scenarios (§10.2–10.3, §10.7), and write the ones Alef picks through write-scenario. Use when asked to elaborate a scenario or find missing alternative, exception, negative or misuse scenarios for a main scenario.
---

# Elaborate a main scenario

One run starts from one **main scenario** issue (`.github/ISSUE_TEMPLATE/scenario.yaml`) and finds its missing alternative, exception, negative and misuse scenarios under the same goal. Terms follow `GLOSSARY.md`. The template decides the format; Pohl decides the quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)).

This skill plans across scenarios. Every scenario Alef picks is drafted, self-checked and written through the `write-scenario` skill; every `gh` write waits for Alef's OK on the exact draft. Reading is free.

## 1. Read the rules

Read `.claude/skills/write-scenario/SKILL.md`, `.claude/skills/check-artefact/SKILL.md` and `.claude/skills/check-artefact/scenario-rules.md`. Then read, through `docs/references/pohl-2010/map.md`, the "Scenarios (ch. 9–12)" spreads for §10.2–10.3 and §10.7 (`pp-150-151`, `pp-152-153`, `pp-160-161`, `pp-162-163`) in full. If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Cite a page from the `<!-- p. N -->` marker above the passage.

## 2. Read the scenario and existing issues

Read the target scenario `#<N>`, its parent goal `#<G>`, the goal's sub-issues, and every scenario issue in the repo (open and closed) so no proposed scenario duplicates one that already exists:

```sh
gh issue view <N> --json number,title,body,labels,comments
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
gh issue view <G> --json number,title,body,labels
gh api repos/{owner}/{repo}/issues/<G>/sub_issues --paginate --jq '.[] | [.number,.title,.state] | @tsv'
gh issue list --state all --label type:scenario --limit 300 --json number,title,state,body
```

Confirm the target carries `type:scenario` and `Variant` `main`. If it isn't a main scenario, say so and stop (naming the main scenario it branches from, if any). Read any elicitation `Source:` IDs named in `#<N>` or `#<G>` under `docs/11-requirements-elicitation/`, and any sibling REQ-STK or REQ-QLT issues under `#<G>`, so candidates stay grounded in the project's domain.

## 3. Find the missing scenarios

Walk the target scenario's goal, actors, pre-conditions, interaction steps and post-conditions against each of Pohl's four kinds below.

- **Alternative scenarios** (§10.7, Def. 10-8, p. 161; Hint 10-4, p. 163): another sequence of interactions — differing in one or more steps or their order — executed instead of the main scenario that **still satisfies the goal**. For each candidate, name the step(s) in `#<N>` it replaces and the condition that starts it (pp. 161–163).
- **Exception scenarios** (§10.7, Def. 10-9, pp. 162–163; Hint 10-4, p. 163): an exceptional event occurs **during an interaction step** of `#<N>` so the goal cannot be fully satisfied, and the platform **reacts** to satisfy it "to the extent that is achievable" (p. 162). Name the step during `#<N>` where the event occurs, the triggering event, and the platform's reaction. An event after `#<N>` has already ended is not an exception to `#<N>` (p. 162).
- **Negative scenarios** (§10.2, Def. 10-2, pp. 150–151): a sequence of interactions that **fails to satisfy the goal**, delimiting the positive scenarios (p. 151). Propose whether each candidate is **allowed** (the platform must still support the sequence and react appropriately, p. 150) or **forbidden** (a failure scenario that cannot be tolerated and must be prevented, p. 151) for Alef to confirm.
- **Misuse scenarios** (§10.3, Def. 10-3, pp. 151–152): a **hostile actor** uses the platform against the stakeholders' intentions, creating a threat to the platform, stakeholders or context, to surface safety or security requirements (pp. 151–152). Ground each candidate in the actors and interactions of `#<N>`.

Check every candidate against the scenario issues read in step 2:

- Drop any candidate already covered by an open scenario issue (under `#<G>` or under another goal) and list that issue under **Already covered** in step 4.
- If a closed scenario issue covers a candidate, note it for Alef rather than proposing a duplicate.
- If a kind has no genuine gap for this main scenario, write "None" with a one-line reason.

## 4. Show the list and let Alef pick

Show Alef, in chat:

1. **Target:** `#<N> <ID> <title>` and its parent goal `#<G> <ID> <title>`.
2. **Already covered:** existing scenario issues related to `#<N>` (`#<n> <ID>`, classification, and one-line summary), showing why they were excluded.
3. **Missing scenarios**, grouped by kind (`Alternative`, `Exception`, `Negative`, `Misuse`) and numbered across the list for easy picking. Each entry gives:
   - Proposed title (`<actor + goal/event>`)
   - Summary (branching step and trigger for alternative/exception; proposed `allowed` or `forbidden` for negative)
   - Pohl's reason and page
4. **Template suggestions:** list any new template suggestion candidate the run turns up (none if the three-axis `Goal satisfaction` / `Variant` / `Misuse` template covers all candidates).

Ask Alef which numbered scenarios to write (and, for any negative scenario picked, to confirm `allowed` or `forbidden`). Wait for his reply.

## 5. Write the picked scenarios

For each scenario Alef picks, run `write-scenario` to create it under `#<G>`, with `Branches from: #<N> <ID>` (or `Related to: #<N> <ID>` for negative/misuse) in `References`. Each `write-scenario` run shows its own draft, `check-artefact` self-check, and `gh` commands, and waits for Alef's OK.

When Alef picks two or more scenarios, hold `write-scenario` step 6 Create 3 (editing `#<G>`'s `"Refined by"` and Changelog) until all picked scenarios are created, then update `#<G>` once with all new scenario lines and one Changelog row — showing the diff and waiting for Alef's OK first. When Alef picks one scenario, `write-scenario` Create 3 updates `#<G>` directly.

## 6. Verify

Re-read each created scenario issue and `#<G>`. Confirm:

- Every created scenario is an open sub-issue of `#<G>`, names `#<G> <ID>` in `Goal satisfied`, has its issue type (`Scenario`), milestone and project board fields set, and appears in `#<G>`'s `"Refined by"`.
- Report each created issue's URL and `#<G>`'s URL.
