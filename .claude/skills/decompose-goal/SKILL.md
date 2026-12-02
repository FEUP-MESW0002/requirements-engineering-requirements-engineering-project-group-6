---
name: decompose-goal
description: Decompose a goal issue into sub-goals with Pohl's AND/OR decomposition, place each goal on its goal level, and find the goal dependencies, across several goal and REQ-STK issues. Use when asked to decompose or split a goal, or to find the dependencies between goals.
---

# Decompose a goal

One run decomposes one goal, the **target**, and settles the part of the goal tree around it: the target, its new or existing sub-goals, the REQ-STK and scenario sub-issues that move between them, and the goal dependencies among those goals and the target's siblings. Terms follow `GLOSSARY.md`. The template decides the format; Pohl decides the quality ([ADR-0006](../../../docs/adr/0006-pohl-skills-work-on-the-issues.md)).

This skill plans across issues. Every goal or REQ-STK issue it creates or revises goes through the `write-goal` skill, and every scenario through `write-scenario`; they own the drafting rules, the `gh` writes and the self-check. Every `gh` write waits for Alef's OK on the exact draft. Reading is free.

## 1. Read the rules

Read `.claude/skills/write-goal/SKILL.md`, `.claude/skills/write-scenario/SKILL.md`, `.claude/skills/check-artefact/SKILL.md` and `.claude/skills/check-artefact/goal-rules.md`. Then read, through `docs/references/pohl-2010/map.md`, the "Goals (ch. 7–8)" spreads for §7.2 to §7.4 (`pp-106-107`, `pp-108-109`, `pp-110-111`) in full, plus the spreads `check-artefact` lists for goals and REQ-STK. If `docs/books/pohl-2010-md/` lacks any of them, stop and point to `docs/books/README.md`.

Cite a page from the `<!-- p. N -->` marker above the passage.

## 2. Read the tree

Read the target, its parent, the parent's other sub-issues (the target's siblings), and every sub-issue of the target with its own sub-issues:

```sh
gh issue view <N> --json number,title,body,labels
gh api repos/{owner}/{repo}/issues/<N>/parent --jq '.number,.title'      # 404 means none
gh api repos/{owner}/{repo}/issues/<N>/sub_issues --paginate --jq '.[] | [.number,.title,.state] | @tsv'
```

Note, for each goal read, where its sub-issue links and its "Refined by" field disagree. The run's writes fix these on the issues they touch; list the rest for Alef in step 4.

## 3. Plan

Work out each part below and give each decision its reason, with Pohl's page.

### Decomposition

- **Whether.** Decompose when `check-artefact` Rule 4 (p. 117) finds the target abstract or packing several goals into one, when its body or Changelog already says it is to be split, or when Alef asks. Otherwise say the target needs no decomposition, and plan only its goal dependencies. A request for dependencies alone skips this part too.
- **Sub-goals.** At least two (n ≥ 2, §7.3, p. 107). Each sub-goal refines at least two sub-issues of its own, sub-goals or REQ-STK. One with a single REQ-STK refines nothing: keep that REQ-STK under the target, or give the sub-goal a second sub-issue. Reuse an existing open goal as a sub-goal when it already states one; otherwise the sub-goal is new. Read the target's Changelog for goals merged into it earlier: a closed goal that states a sub-goal is a candidate to reopen instead, and Alef decides. Each sub-goal follows the seven rules on its own, as `write-goal` drafts it.
- **AND or OR** (§7.3, pp. 107–108). Ask of each sub-goal: is satisfying this one alone enough to satisfy the target? Yes for each: OR, a set of alternatives (Example 7-2). No for each: AND, all needed (Example 7-1). Mixed answers mean the set is wrong: regroup until one answer holds for all. The answer goes in the target's Refinement field.
- **Sub-issues.** Place every REQ-STK and scenario sub-issue of the target under the one goal it satisfies: a new sub-goal, or the target when it serves the target as a whole. Under an AND target the REQ-STK sub-issues count alongside its sub-goals, as the template's Refinement description has it.

### Goal levels

Give each goal in the plan its goal level (`GLOSSARY.md`): product, system or usage (§7.2, p. 107). A sub-goal sits on its super-goal's level or a more concrete one, and a REQ-STK is usage level (`GLOSSARY.md`, "Stakeholder requirement"). A sub-goal more abstract than its super-goal means the tree is upside down: swap them in the plan. The goal template has no field for the level, which is template suggestion #145, so the level shapes the wording of each statement and appears in the plan, never in a body.

### Goal dependencies

Check every pair among the target, its sub-goals and its siblings against the five dependencies of §7.4 (pp. 108–111), reading each definition before judging: requires (Def. 7-1), supports (Def. 7-2), obstructs (Def. 7-3), conflicts (Def. 7-4) and equivalent (Def. 7-5). Record a dependency only when the statements show it; give the direction and the sentence of each statement that shows it.

- A decomposition already implies support (p. 110): leave it unrecorded.
- An obstruction can't exist inside an AND-decomposition (p. 110), and a conflict is stronger still. One found between AND siblings means a sub-goal is wrong: rework the decomposition.
- Equivalent goals may still be worded differently (Def. 7-5, p. 111): record the equivalence, and plan a merge only when the two statements say the same thing.

Where a dependency goes:

| Between | Field |
|---|---|
| two REQ-STK | "Dependencies / Related Links" of both, as a line read from that issue's side, with the reason: `- Requires: #31 REQ-STK-003 (…)`, `- Supported by: #114 REQ-STK-011 (…)` |
| goals | no field: the plan, and the template suggestion below |

### Template suggestions

Information Pohl's decomposition needs that the goal template can't hold is a template suggestion candidate, never a body section:

- Goal level: #145, already raised. Name it.
- Goal dependencies (Tab. 8-1 row 15, p. 115; §7.4, p. 108): the goal template has no field. #149, already raised. Name it, and list the goal dependencies the run found in the report of step 6, so they are kept until the team adds a field.
- Any other the run turns up.

## 4. Show the plan

Show Alef, in chat:

1. The tree before and after, as indented lists: `#<n> <ID> <title>`, each goal with its level and Refinement.
2. Each decision of step 3 with its reason and page.
3. The writes, in the order step 5 runs them: each issue to create or revise and what changes in it.
4. The goal dependencies, the template suggestion candidates, and any link mismatch from step 2 left outside the run.

Wait for his OK on the plan. A change he asks for means a new plan.

## 5. Write

Run the writes in this order. Each `write-goal` or `write-scenario` run shows its own draft and waits for Alef's OK, as that skill says.

Each goal whose sub-issues change gets one revision and one Changelog row for the whole decomposition. So the writing skills' edits of a goal's "Refined by" for a link change (`write-goal` step 6, Create 3 and Revise 3; `write-scenario` step 6, Revise 3) all wait for step 3 below.

1. **New sub-goals.** For each, run `write-goal` to create it under the target, with the plan's wording and its "Refined by" listing the sub-issues it will receive.
2. **Moved sub-issues.** For each REQ-STK, scenario or reused goal that moves to another goal, one run of its writing skill: `write-goal` for a goal or REQ-STK, `write-scenario` for a scenario. Its draft revises the field that names the goal ("Derives from" on a REQ-STK; "Goal satisfied" and the goal line of "References" on a scenario; none on a goal), plus any "Dependencies / Related Links" the plan adds. Show the move command with the draft. On Alef's OK, run the move, then the body edit:

   ```sh
   id=$(gh api repos/{owner}/{repo}/issues/<moved> --jq .id)
   gh api -X POST repos/{owner}/{repo}/issues/<new goal>/sub_issues -F sub_issue_id=$id -F replace_parent=true
   ```

3. **The goals.** Run `write-goal` to revise each existing goal whose sub-issues changed, the target last: Refinement, "Refined by" matching its sub-issues, and its statement where the plan changes it. A new sub-goal from step 1 already lists its sub-issues and needs no revision. If the parent's "Refined by" carries a note on the target that the run settles ("to be split"), revise the parent through `write-goal` too.
4. **Template suggestions** Alef wants raised, through `docs/agents/template-suggestions.md`.

## 6. Verify

Re-read every goal the run touched. For each, every open sub-issue link must appear in "Refined by", and every `#<n>` there must be an open sub-issue or a closed issue kept as history. The REQ-SYS listed in "(under it: …)" sit under a REQ-STK, so the check drops them. Refinement must be `leaf` exactly when the goal has no open sub-goal or REQ-STK sub-issue. This prints each goal's mismatches and nothing when they agree:

```sh
for n in <goal numbers>; do
  body=$(gh issue view $n --json body --jq .body)
  open=$(gh api repos/{owner}/{repo}/issues/$n/sub_issues --paginate --jq '.[] | select(.state=="open") | .number' | sort -u)
  field=$(echo "$body" | awk '/^### Refined by/{f=1; next} /^### /{f=0} f' | sed 's/(under it[^)]*)//g' | grep -o '#[0-9][0-9]*' | tr -d '#' | sort -u)
  for r in $(comm -23 <(echo "$open") <(echo "$field")); do echo "#$n: open sub-issue #$r missing from Refined by"; done
  for r in $(comm -13 <(echo "$open") <(echo "$field")); do
    [ "$(gh issue view $r --json state --jq .state)" = CLOSED ] || echo "#$n: Refined by names #$r, which is not a sub-issue"
  done
  refinement=$(echo "$body" | awk '/^### Refinement/{f=1; next} /^### /{f=0} f && NF {print; exit}')
  kids=$(gh api repos/{owner}/{repo}/issues/$n/sub_issues --paginate \
    --jq '.[] | select(.state=="open") | select(any(.labels[]; .name=="type:goal" or .name=="type:req-stakeholder")) | .number' | wc -l)
  { [ "$refinement" = leaf ] && [ $kids -gt 0 ]; } || { [ "$refinement" != leaf ] && [ $kids -eq 0 ]; } \
    && echo "#$n: Refinement $refinement with $kids open sub-goal or REQ-STK sub-issues"
done
```

The script can't tell AND from OR: check each against the plan by eye. Each REQ-STK and scenario that moved names its new goal in "Derives from" or "Goal satisfied". Fix any mismatch through step 5. Report each issue's URL, the template suggestions raised or named, and the goal dependencies found between goals.
