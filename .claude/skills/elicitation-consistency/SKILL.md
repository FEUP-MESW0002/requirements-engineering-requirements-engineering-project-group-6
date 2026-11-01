---
name: elicitation-consistency
description: Check that a change to the requirements elicitation docs doesn't leave anything inconsistent, before committing it. Use after editing any file under docs/11-requirements-elicitation/, and always before committing such a change, especially when a belief, finding, category or message citation is added, split, renamed, retagged or reworded. Also use when the user asks whether a change introduced inconsistencies.
---

# Elicitation consistency check

The elicitation docs refer to each other by ID (see `docs/11-requirements-elicitation/00-ids.md`) and also in plain prose. `scripts/trace.sh` validates the IDs only. Most inconsistencies come from the prose: a "four beliefs" count, a table row labelled "3.", "the fees part of belief 3", a note describing what a file contains. Run every step below before committing. Don't commit while any step reports a problem the change introduced.

## 1. List what changed

Diff against the base branch (`git diff main`, plus staged and unstaged changes). Write down:

- every ID whose definition or meaning changed: `B<n>`, `F-I<n>-<kk>`, message IDs;
- every concept whose wording changed (for example "fees", "favors", a finding category);
- every count or list that could depend on them (number of beliefs, findings, interviews).

## 2. Find every dependent mention, with and without IDs

For each item from step 1, search the whole repo, not only the changed files:

```bash
grep -rn -e "B3" -e "elief 3" -e "3\. " docs/11-requirements-elicitation README.md .github
```

Adapt the patterns to the change. Also search for:

- counts in words ("four beliefs", "three interviews", "all three");
- numbered table rows that stand for beliefs (plans, evidence-capture tables);
- notes that describe other files (README indexes, `00-ids.md`);
- the observer's records, debriefs, both synthesis files and their "What changed" and "Next real elicitation step" sections.

Read the text around each hit. Fix it, or make it state explicitly which version it uses. What may be edited, and how, is set out in `.claude/elicitation-rules.md`: submitted deliverables in `docs/10-deliverables/` never (and they are out of scope, so don't search or compare them), transcripts never in the recorded conversation, plans and setup prompts only by adding a note. Its rulings record what the authors already settled.

## 3. Check claims against evidence

For every finding or debrief sentence the change touched, open the cited messages in `04-interviews/*/03-transcript.md` and confirm that they say what is claimed. Check the category against the definitions in `04-interviews/s3-tiago/05-synthesis.md` (need, requested solution, constraint, conflict, open question). A conflict needs two positions that cannot both be true.

## 4. Run the mechanical checks

```bash
python3 -I scripts/check-elicitation.py
```

It runs `scripts/trace.sh` and also checks that cited quotes are word for word, that relative links and anchors resolve, and that every "What changed" section is 150–200 words. Nothing it reports may come from your change.

## 5. Independent review

Give the diff to a fresh agent, not one that saw your reasoning. Brief it with:

- the repo path and how to see the change (`git diff main`);
- the ID scheme (`00-ids.md`), `scripts/check-elicitation.py`, and `.claude/elicitation-rules.md`;
- the task: find inconsistencies the change introduces or leaves behind anywhere in the repo, citing file:line and quoting both sides, and skip problems that already existed on `main` and weren't made worse;
- a request to also list what it checked and found fine.

Don't pass on your own conclusion about whether the change is consistent.

Fix what it reports and review again until it reports nothing new. Only then commit. The commit message explains the problem, why it needed fixing and how it was fixed, and says that `check-elicitation.py` and the review passed.
