# Grilling record: system context, GitHub Wiki, and ask-pohl router

2026-12-04.

**Problem:** While implementing #133 (`write-requirement`), AI proposed a requirement for accepting an offer on a help request:

> When the student seeking help accepts an offer on a help request, the system shall record the agreed task details (task description, date or time window, and estimated duration) and send a confirmation containing those agreed details to both the student seeking help and the student providing help.

This feels too transactional for informal peer help among FEUP students. The root cause is missing **system context** (Pohl ch. 5–6): without an explicit system boundary, grey zone, and usage/subject facet, an LLM defaults to generic marketplace/booking patterns instead of leaving informal coordination outside the system or surfacing it as a grey-zone decision. Meanwhile, system context and vision (ch. 5–6) were previously retired with the file track (#87, closed `wontfix` under ADR-0006) and deferred to the book survey (#139), even though the group also has a GitHub Wiki deliverable where system context belongs.

Terms follow [GLOSSARY.md](../../GLOSSARY.md). Pohl page references follow `docs/references/pohl-2010/map.md` on `t3/pohl-requirements-skills` (`pp-42-43`, `pp-64-71`, `pp-76-79`).

## Decisions

### Pulling system context forward

1. **Pull system context ahead of #139.** System context and vision (Pohl ch. 4–6) are built now rather than waiting for the #139 book survey. In Pohl's framework, vision and context frame goals, scenarios, and requirements; deriving requirements first causes rework.
2. **Use #133's draft as a motivating example, not in this session.** This session settles the system-context artefact, Wiki workflow, and skill design. The #133 offer-acceptance requirement will be revisited once `System-Context.md` is written.

### System context artefact & GitHub Wiki

3. **Repo is the source of truth; GitHub Wiki is a published view.** System context is authored and versioned as Markdown in this repository so PRs, git history, and Pohl skills can read it directly, then synced to the GitHub Wiki (`.wiki.git`) for the course deliverable.
4. **Canonical path: `docs/wiki/System-Context.md`.** A dedicated `docs/wiki/` folder holds Wiki deliverable pages so they can be mirrored cleanly as one directory.
5. **Manual sync script first.** Start with a small script (`scripts/sync-wiki.sh`) run on demand after explicit approval (no CI tokens needed, respects "don't push without asking", works before merging to `main`). A GitHub Action on `main` can be added later if the team wants automatic publishing.
6. **Full Pohl ch. 4–6 structure.** `docs/wiki/System-Context.md` covers:
   - **System vision** (§4.1 — what should change, not how, verifiable once the platform exists);
   - **System boundary** (§5.2) and **system/context grey zone** (explicitly listing undecided items such as informal coordination);
   - **Context boundary** (§5.3), **context/irrelevant-environment grey zone**, and illustrative **irrelevant environment**;
   - **Four context facets** (§6.2: Subject, Usage, IT System, Development), each organized by Pohl's **three types of context aspects** (people/stakeholder roles aligned with `GLOSSARY.md`, systems/processes, documents/artefacts);
   - Every item cites its source (elicitation finding, workshop record, or issue) and is marked as **evidence**, **assumption**, or **open decision**.
7. **Amend ADR-0006.** Explicitly carve out overarching Wiki deliverables (starting with system context and vision) as `docs/wiki/` files synced to the GitHub Wiki, while keeping goals, scenarios, and requirements as GitHub issues.

### Skills & guardrails

8. **One writing skill + rules inside `check-artefact`.** Match the existing Pohl skill pattern:
   - **`write-system-context`** handles both initial creation (from elicitation docs and existing issues) and iterative refinement (resolving grey-zone items, updating facet aspects, adjusting boundaries).
   - **`context-rules.md`** inside **`check-artefact`** holds the Pohl ch. 4–6 rules in one place so `write-system-context` self-checks against it and `quality-check` can check the context document too.
9. **Mandatory context input & boundary/grey-zone protocol.** Existing Pohl writing and checking skills (`write-goal`, `decompose-goal`, `write-scenario`, `write-requirement`, `check-artefact`, `check-consistency`, and `add-requirements` when built) must load `docs/wiki/System-Context.md`:
   - When a writing skill drafts behaviour that sits **outside the system boundary**, sits in the **grey zone**, or clashes with a context facet, it must **pause and ask** whether to (a) keep it outside the system and narrow/drop the artefact, (b) move it inside the boundary and update `System-Context.md`, or (c) leave it in the grey zone as an open stakeholder question.
   - `check-artefact` and `check-consistency` flag silent boundary crossings and unacknowledged grey-zone assumptions as findings.
10. **Hard-stop on missing context.** If `docs/wiki/System-Context.md` is missing when a Pohl writing or checking skill runs, the skill stops and points to `write-system-context` (mirroring Decision 5 of the 2026-11-26 grilling for a missing book transcription).
11. **`GLOSSARY.md` role alignment.** `write-system-context` checks every stakeholder role it lists against `GLOSSARY.md` and proposes additions or fixes (with Alef's OK) whenever a role is missing or named inconsistently.
12. **`ask-pohl` routing skill.** Add `.claude/skills/ask-pohl/SKILL.md` (`disable-model-invocation: true`), modeled on `ask-matt`, mapping the repo's full RE skill flow (elicitation → system context & wiki sync → goals → scenarios → requirements → quality checks), on-ramps/guardrails (transactional/boundary smell → `System-Context.md`, fuzzy term → `GLOSSARY.md`, missing template field → `type:change`), and the rule to read a skill's `SKILL.md` before stating what it does or recommending skipping it. Clearly mark still-open skills (e.g. `add-requirements`, `quality-check`) as planned until merged.

### Delivery & issue tracking

13. **Target `t3/pohl-requirements-skills` with "done means one real run".** Track this work as four new issues in the Pohl skills series targeting `t3/pohl-requirements-skills` (Decision 18 of 2026-11-26: `write-system-context` is done only after a real run produces `docs/wiki/System-Context.md` with Alef's OK).
14. **Ticket split & order:**
    1. `Pohl skills: check-artefact for system context` — add `context-rules.md` (Pohl ch. 4–6) to `check-artefact`.
    2. `Pohl skills: write-system-context and wiki sync` (blocked by 1) — amend ADR-0006, build `write-system-context` and `scripts/sync-wiki.sh`, and run it for real to produce `docs/wiki/System-Context.md` with Alef's OK.
    3. `Pohl skills: consult system context in writing and checking skills` (blocked by 2) — wire `docs/wiki/System-Context.md` into the existing Pohl skills with the hard-stop guard and boundary/grey-zone protocol.
    4. `Pohl skills: ask-pohl router` (blocked by 3) — build `.claude/skills/ask-pohl/SKILL.md` covering the repo's RE skills and flows.
15. **Updates to existing issues:**
    - Block **#133** (`write-requirement`) on ticket 2 (`write-system-context`) so its real-run requirement is grounded in `docs/wiki/System-Context.md`.
    - Update **#139** (`survey the book for further skills`) to note that system context and vision (ch. 5–6) have been pulled forward into the new tickets.

## Rejected or deferred

- **Editing system context directly in the GitHub Wiki only:** rejected because agents and Pohl skills in this repo cannot read or PR-review `.wiki.git` cleanly (decision 3).
- **Splitting `define-system-context` and `refine-system-context` into two skills:** rejected to stay consistent with `write-goal`, `write-scenario`, and `write-requirement`, which each handle create and revise (decision 8).
- **GitHub Action auto-sync to `.wiki.git` right away:** deferred until the team agrees on CI token setup and auto-publishing from `main` (decision 5).
