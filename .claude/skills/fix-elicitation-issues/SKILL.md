---
name: fix-elicitation-issues
description: Find and fix problems and inconsistencies in the requirements elicitation docs. Runs a read-only audit workflow, checks the issue list and every content decision with the user, then runs a fix workflow that commits and independently verifies one cluster at a time. Use when the user asks to audit and fix the elicitation docs, or invokes /fix-elicitation-issues.
---

# Fix elicitation issues

Two saved workflows do the work; you hold the checkpoint between them. Never read the docs yourself, only the workflows' results and the issues file, so the session stays short. The user has opted into running these workflows by invoking this skill.

Inputs for both workflows:

- `root`: the repo root (`git rev-parse --show-toplevel`).
- `issuesFile`: `ISSUES.md` in your scratchpad directory, never inside the repo.

## 1. Audit

If the user names an existing issues file, skip to step 2 using it. Otherwise run the `elicitation-audit` workflow with `{root, issuesFile}` and wait for it. It edits nothing.

## 2. Checkpoint with the user

From the result:

1. Show the clusters (id, title, issue count, a one-line gist of each issue) and the number dropped, with the issues file path. Ask whether to drop or change anything.
2. Ask every `needsDecision` issue's question with AskUserQuestion, using its options (up to 4 questions per call). Record each answer as a `decision` field on that issue. An issue the user skips stays undecided and the fix workflow will leave it alone.

Don't continue until the user says to go ahead.

## 3. Fix

Run `git rev-parse --short HEAD` and keep it as `baseCommit`. Run the `elicitation-fix` workflow with `{root, issuesFile, baseCommit, clusters}`, passing the approved clusters with decisions attached. It fixes one cluster at a time, commits each on `main` without pushing, has a fresh agent verify every commit, allows one repair attempt, and stops at the first cluster it can't get right.

## 4. Report

Tell the user the commits, the final review result, and any deferred issues. If the workflow stopped, show where and why, ask how to proceed, then run `elicitation-fix` again with only the remaining clusters (with the new answer attached) and a new `baseCommit`.
