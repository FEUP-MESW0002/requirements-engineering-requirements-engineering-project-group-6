# Grilling record: how a requirement's Evidence is graded

2026-12-16. Follows up #262, and replaces decision 11 of the [grilling record on new requirements from the SRS outline](2026-12-16-requirements-from-srs.md).

**Problem:** #262 grades each item's Evidence on one ladder (stakeholder statement, regulation, unconfirmed, team analysis), read from the words in its Source. This has three weaknesses:

- **The grade depends on the author's annotation, not on the cited ID.** `F-I12-03 (Constraint, B1, B3)` grades unconfirmed, while the same finding written as `F-I12-03 (I2-M7)` grades stakeholder statement.
- **The ladder mixes two questions.** It asks who said something and how settled it is, so the two can't be compared.
- **It calls simulated sessions stakeholder statements.**

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Facts found

- **Interviews I1–I3** were run with ChatGPT personas: the [setup prompts](../11-requirements-elicitation/04-interviews/) under `04-interviews/s*/01-setup-prompt.md`, and the [interviews README](../11-requirements-elicitation/04-interviews/README.md), which says "their answers are hypotheses, not evidence".
- **Workshop 1 was role-played.** Fellow students played the stakeholders. The one exception was the FEUP student (generic), who answered as themselves; that student's statements are R1–R3, with Stakeholder `FEUP Student`.
- **The workshop record lives only on the wiki.** Its page is `Workshop-1-‐-Requirements-Elicitation` (the title contains a Unicode dash), and it is edited by hand. The repo copy was deleted on 4 Dec (`12d1d7e`), and `00-ids.md` still links to the deleted `06-workshop/` files.
  - **R1–R12** are `### R<n>` headings, each with a Stakeholder, a Classification and a Recorded by bullet.
  - **W-01 to W-16** are rows of one table: ID, Type, Statement, Source (record #), Validation status.
  - **Validation status** uses only two values: `Confirmed`, and `Open (not covered in the read-back)`.
  - **The read-back** (Obs ~10:07) was a summary that "didn't cover every topic". No record says which W was read back. W-04 and W-05 are typed Open question but marked Confirmed.
- **Findings `F-…`** have no validation status. The check that would confirm or reject them after real elicitation ([synthesis next steps](../11-requirements-elicitation/05-synthesis.md)) was never recorded.
- **"Team decision" lines.** 11 issues have a line of the form "Team decision, <date> (value not validated with stakeholders)". Each records a number or rule the team chose, such as a reply limit or a confirmation limit. The issue line is the only record of the decision.
- **Catalog citations.** OWASP ASVS and arc42 are cited in #176–#201 and #209, nearly all rejected. "Stakeholder: AEFEUP" (#74) and "Workshop Scope (`01-scope.md`)" (#21, #23, #115, #118, #121; no such file exists) fit no defined Source form.

## Decisions

### Model

1. **Evidence is a pair: Origin and Certainty.** The matrix keeps one Evidence column, with each entry written `ID: origin, certainty`, for example `REQ-SYS-006: role-played, confirmed`.
2. **Origin is who a statement comes from.** Values, strongest first:
   - `Real stakeholder`: someone speaking as themselves.
   - `Regulation`: a law. Its authority is a stakeholder (ISO/IEC/IEEE 29148:2018 §5.2.2, p. 10).
   - `Standard`: a published standard or catalog, such as OWASP ASVS or arc42.
     - 29148 lists "technical documentation review" and "benchmarking" among elicitation techniques (§6.3.3.5, printed p. 31). It gives requirements "derived from existing standards" a section of their own (§9.6.17).
     - It ranks below `Regulation` because it binds us only because we chose it.
   - `Role-played stakeholder`
   - `AI-simulated stakeholder`
   - `Team`

   Role-play ranks above ChatGPT because a person improvised the answers, and the team could not steer them through a prompt.
3. **Certainty is how settled a statement is.** The values are `Confirmed`, `Stated`, `Open question`, `Assumption` and `Rejected`.
   - A W or F whose category is Open question stays `Open question`, even if marked confirmed: confirming that a question exists doesn't answer it.
   - A belief `B…` is an `Assumption`.
4. **Combining citations.** An item shows its strongest Origin, then the most settled Certainty within that Origin.
5. **Parents.** An item whose Source cites only its parents takes the strongest parent's value. A child resting on its parent is what derivation means (§6.4.3.5, pp. 40–41). Decision 6 covers the one gap, a value the child adds.
6. **Need vs value.** When a Source has a `Team decision, <date>` line, the entry adds `; value: team`. That tells a reviewer the need has the stated evidence but the number was chosen by the team.

### Grading each ID where it is defined

7. **Each cited ID is graded from its definition, not from the Source prose.** The text written after an ID is ignored, including "(open question)" and a finding's belief tags.
8. **Workshop IDs come from the wiki.** The build clones the wiki and reads the workshop page. The parse fails loudly if the page's format changes. The report states the wiki commit it graded against, with a link, so an unreviewed wiki edit that changes grades shows up as a new commit. `00-ids.md` links to the wiki page instead of `06-workshop/`.
9. **Origin of workshop records:**
   - Each `### R<n>` entry on the wiki gets an explicit `Origin` bullet, Real or Role-played. This replaces guessing from the "FEUP Student" label.
   - An Obs note's origin comes from its speaker label: a role (such as "seeker") is role-played, the FEUP student (generic) is real, and a team member is Team.
   - A W's origin is the strongest of the R and Obs it cites. A W citing neither, such as "noted on review of the record", is Team.
10. **Confirmed needs a record of the check.** A W counts as `Confirmed` only if its row names the read-back evidence, for example `Obs ~10:07`; otherwise it counts as `Stated`. This lowers today's grades, but honestly: the read-back was a summary, and the table doesn't say what it covered.
11. **Findings get a validation status column**, in `05-synthesis.md` and in Tiago's synthesis.
    - The values are confirmed / rejected / open, and every existing finding starts at open.
    - A correction rejects the old finding and creates a new ID, since IDs are never reused (`00-ids.md`). Requirements citing the old ID then get a warning (decision 15).
    - A confirmation cites what confirmed it, and the finding takes the confirmer's Origin. An AI-simulated finding confirmed by the FEUP student (generic) becomes `Real stakeholder, confirmed`.
12. **One category vocabulary for W and F.** W Types (Assumption, Requirement, Requested solution, Open question, Out of scope) and F categories (Need, Requested solution, Constraint, Conflict, Open question) go into one table in `GLOSSARY.md`. Open question and Assumption set Certainty, and citing an Out of scope W raises a warning.
13. **Standards and catalogs need a Rationale**, as `Team` items do, saying why we adopt them.
14. **Allowed Source forms.**
    - A `Team decision, <date>` line must link its record: a grilling record, an ADR or a meeting note. That makes "Grilling record …" citations the legitimate form.
    - `Stakeholder: X` lines are dropped; a stakeholder enters only through IDs.
    - "Workshop Scope (`01-scope.md`)" is repointed to its wiki section.

### Checks and rollout

15. **Checks:**
    - Fail when a Source cites an ID defined nowhere (a typo or a broken trace).
    - Warn when it cites a rejected finding or W, or an Out of scope W.
    - Warn about a `Team` or `Standard` item with an empty Rationale.
16. **Missing metadata never fails the build.** It grades conservatively and warns: an R without `Origin` is role-played, an Obs that doesn't resolve is Team, and a W without read-back evidence is Stated. An Obs citation needs a time or a speaker that resolves.
17. **Order:**
    1. Clean up the data.
    2. Grade with fallbacks and warnings.
    3. Turn the warnings into failures once a build is clean.

### Definitions

18. **Every term is defined where its reader will see it.**
    - `GLOSSARY.md` defines the two axes and their values, role-played and AI-simulated stakeholders, Confirmed and the read-back, the finding categories, and Team decision.
    - The report prints a legend under the matrix, generated from the same table the grader uses, so the PDF's readers get the definitions and code and text can't drift.
    - [ADR 0007](../adr/0007-evidence-graded-per-id-on-two-axes.md) records why.

## Supersedes

- Decision 11 of the [grilling record on new requirements from the SRS outline](2026-12-16-requirements-from-srs.md), and #262's acceptance example. Under decision 10 of this record, REQ-SYS-006 grades `role-played, stated` until W-08 names its read-back evidence, and `role-played, confirmed` after.

## Glossary and ADR

- **Replaced:** **Evidence (of a requirement)** in `GLOSSARY.md`.
- **Added:** **Origin**, **Certainty**, **Role-played stakeholder**, **AI-simulated stakeholder**, **Finding**, **Finding category**, **Read-back** and **Team decision**.
- [ADR 0007](../adr/0007-evidence-graded-per-id-on-two-axes.md): Evidence is graded per cited ID, on two axes, from where each ID is defined.

## Proposed changes for the closing round

In the order of decision 17.

1. **Wiki data (needs the workshop page's owner):**
   - an `Origin` bullet on each R;
   - a time and speaker on every Obs that W rows cite (W-08 cites "Obs, provider overall");
   - a read-back evidence column in the W table;
   - a section anchor for the workshop scope.
2. **Repo data:**
   - `00-ids.md`: R, W and Obs point to the wiki, and the `Obs ~hh:mm` form is added;
   - a validation status column in both findings logs;
   - the finding category table and the new terms in `GLOSSARY.md`;
   - `docs/agents/issue-tracker.md` and the issue templates: allowed Source forms, `Standard`, and the `Team decision` line with its record.
3. **Issue Sources:**
   - link each `Team decision` line to its record, in one wording;
   - drop the `Stakeholder:` lines;
   - repoint "Workshop Scope".
4. **Grader** (`scripts/report-items.py` and its tests, and CI):
   - clone the wiki in the build job;
   - grade per ID on both axes, with fallbacks and warnings;
   - print the legend and the wiki commit under the matrix.
5. **Strict mode:** turn the fallback warnings into failures once a build is clean.

## Open points for the tickets

- The workshop page is the wiki owner's to edit; agree items 1 and 2's wiki changes with them.
- The meaning of each W Type (in particular `Requirement` and `Requested solution`) still has to be written. Base it on Tiago's synthesis, where the F categories are defined.
- The 29148 pages above were read in the Markdown copy, not checked against the PDF.
- `feat/implement-262` (unpushed) implements #262's single ladder. Decide whether to merge it as an interim or park it until ticket 4 replaces it.

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.
