---
name: fix-elicitation-issues
description: Find and fix problems and inconsistencies in the requirements elicitation docs. Runs a read-only audit workflow, checks the issue list and every content decision with the user, then runs a fix workflow that commits and verifies one cluster at a time, re-audits what it changed until nothing new turns up, and confirms with a full audit. Use when the user asks to audit and fix the elicitation docs, or invokes /fix-elicitation-issues.
---

# Fix elicitation issues

Two saved workflows do the work; you hold the checkpoint between them. Never read the docs yourself, only the workflows' results and the issues file, so the session stays short. The user has opted into running these workflows by invoking this skill.

The goal is a stable result: a second run straight after this one finds nothing. Three things make that possible, so keep them intact:

- The audit covers a fixed list of units every time (`scripts/check-elicitation.py --units`), not whatever an agent chooses to read.
- `.claude/elicitation-rules.md` says what counts as an issue and records every ruling, so nothing the authors settled comes back.
- The fix workflow re-audits what it changed until a round is clean, then runs a full confirmation audit.

Inputs for both workflows:

- `root`: the repo root (`git rev-parse --show-toplevel`).
- `issuesFile`: `ISSUES.md` in your scratchpad directory, never inside the repo.

## 1. Audit

If the user names an existing issues file, skip to step 2 using it. Otherwise run the `elicitation-audit` workflow with `{root, issuesFile}` and wait for it. It edits nothing.

## 2. Checkpoint with the user

From the result:

1. If `gaps` is not empty, say which units were not covered: that audit is incomplete, and a later run may find issues in them.
2. Show the clusters (id, title, issue count, a one-line gist of each issue), the dropped issues (one line each, with the reason) and the issues file path. Ask whether to drop or change anything, and whether any drop was wrong.
3. Ask every `needsDecision` issue's question with AskUserQuestion, using its options (up to 4 questions per call). Record each answer as a `decision` field on that issue. An issue the user skips stays undecided and the fix workflow will leave it alone.
4. Remind the user of the items under "Deferred" in `.claude/elicitation-rules.md`, if any.

Then record what was settled in `.claude/elicitation-rules.md`, one dated line each:

- every decision, under "Rulings";
- every issue the user dropped, and every triage drop the user didn't object to that a later audit could plausibly raise again, under "Rulings" with the reason;
- every question the user skipped, under "Deferred".

Commit that file on `main` ("chore(claude): record elicitation rulings"). Don't continue until the user says to go ahead.

## 3. Fix

Run `git rev-parse --short HEAD` and keep it as `baseCommit`. Run the `elicitation-fix` workflow with `{root, issuesFile, baseCommit, clusters}`, passing the approved clusters with decisions attached. It:

- fixes one cluster at a time, commits each on `main` without pushing, has a fresh agent verify every commit and allows one repair attempt, stopping at the first cluster it can't get right;
- after each round, reviews the round's commits and re-audits the files they changed, and fixes anything new in another round (up to 3 rounds);
- if a round comes back clean, runs a full confirmation audit and returns `stable: true` only if that audit finds nothing.

## 4. Report

Tell the user the commits and whether the result is stable. If it is not, say why, from the result:

- `stopped`: the cluster it couldn't fix and why. Ask how to proceed.
- `pendingDecisions`: issues a re-audit found that need the user. Ask them as in step 2 and record the answers.
- `remaining`: clusters left at the round limit.
- `confirm`: what the confirmation audit found, and any coverage `gaps`.

When there is something left, go back to step 2 with it as the cluster list, then run `elicitation-fix` again with a new `baseCommit`.

If a confirmation audit finds something a previous round should have caught, that points to a gap: a unit kind `check-elicitation.py --units` doesn't list, a check it could make mechanically, or a rule the rules file doesn't state. Say which and offer to close it.
