# Grilling record: requirement drafts in ISO/IEC/IEEE 29148 terms only

2026-12-19. Recorded as [ADR 0009](../adr/0009-requirement-drafts-classified-by-29148-clause.md).

**Problem:** Ticket `requirements-from-srs/07` produced three drafts through `write-requirement`. That skill forces the template's `stakeholder|system|quality` type (`requirement.yaml`) and Pohl's requirement types (rule 1 in `check-artefact/requirement-rules.md`). So all three became "quality requirements", and their §9.6 sections were taken from the ticket without reading the clauses. Alef had agreed earlier not to think in the template's type when proposing from the 29148 perspective, but that agreement was not written down anywhere.

Terms follow [GLOSSARY.md](../../GLOSSARY.md). Clause pages were checked against the PDF (printed page = PDF page − 8).

## Facts found

- ADR 0002 (proposed) covers parents, Source, team analysis and laws, not classification. ADR 0006 says the template decides format and Pohl decides quality.
- §5.2.8.2 (p. 15) gives Type as one example attribute, used for "categorizing requirements into groups". §5.2.8.3 (pp. 15–16) lists other example types: Functional/Performance, Interface, Process, Quality (Non-Functional), Usability/Quality-in-Use and Human Factors. None of them is our three-way type.
- 29148 has its own rules for well-formed requirements in §5.2.5 to §5.2.7.
- §9.6.4 Product perspective (p. 68) says "Describe how the software operates within" its interfaces. §9.6.10 (p. 71) says "Specify the software system requirements", and §9.6.11 "should complement the interface descriptions in 9.6.4.1 through 9.6.4.5". §9.6.18e Portability (p. 74) includes "use of a particular operating system". §9.6.18b (p. 73) asks for "the factors required to guarantee a defined availability level … such as checkpoint, recovery and restart". §9.6.17 (p. 73) says to "specify the requirements derived from existing standards or regulations".
- The board's Spec Section field has no option for §9.6.4.x Product perspective. Decisions 7 and 8 of the [2026-12-15 record](2026-12-15-spec-section-and-strs.md) chose to give options only to the clauses that hold requirement items. The prose clauses stay in the report.
- The implementing thread for ticket 07 ([Implement SRS Requirement 07](t3-thread://v2/7b50ecb1-1fcd-4950-83c6-6c2710cdf448/683314cf-48be-4dc8-aa79-086aff284f34)) had already applied this record's frame to the drafts by branch commit `637fc4d`. Alef approved each step there. Decisions 7 to 9 record that outcome.

## Decisions

1. **Scope: every new requirement draft** (REQ-STK, REQ-SYS, REQ-QLT), whatever triggered it. Goals and scenarios stay with Pohl.
2. **29148 replaces Pohl completely for requirement drafts.** It governs placement (§9.4, §9.6), well-formedness (§5.2.5 to §5.2.7) and attributes (§5.2.8). Pohl's §2.2 types, §16.3 criteria and Tab. 18-x attributes are not consulted for requirements.
3. **The classification is the 29148 clause**, cited with its printed page. There is no separate type attribute while drafting, and §5.2.8.3's example types are not used. The template's Type, ID prefix and `type:req-*` label are mechanical fields, derived from the clause at promotion.
4. **Read the clause before placing a draft, and quote the sentence the draft answers. If no clause fits, record a misfit.** A draft is never squeezed into the nearest section.
5. **Recorded as a new ADR 0009**, which amends ADR 0006 for requirements. ADR 0002 stays unchanged.
6. **A goal with its own Source is a documented stakeholder need** (StRS §9.4.7). A system or quality requirement may derive straight from it. The `report-items.py` change on `feat/requirements-from-srs-07`, which puts such a requirement in its goal's matrix row, stays.

7. **§9.6.4 Product perspective describes, and §9.6.10 to §9.6.18 specify.** A requirement goes in a §9.6.10–§9.6.18 clause. Its §9.6.4.x interface description is report prose, drafted beside the requirement drafts (`.scratch/drafts/srs-product-perspective.md`) and merged into `report/4-SRS.md` on promotion. The board needs no §9.6.4.x options.
8. **The ticket 07 drafts are placed as follows** (settled in the implementing thread):
   - mobile browsers (D-28da7c) in §9.6.18e Portability, described in §9.6.4.4;
   - WCAG 2.1 AA (D-34b908) in §9.6.13 Usability, described in §9.6.4.2;
   - service availability split into four drafts under §9.6.18b (§5.2.5 Singular, p. 12): the level (D-71daa0), checkpoint (D-399489), recovery (D-a45e8a) and restart (D-8b13ff).
9. **Every acceptance criterion names its verification method**, one of the four in §6.5.2.2 (p. 43).

These supersede the placements in decision 10 of the [2026-12-16 record](2026-12-16-requirements-from-srs.md).

10. **Checks default to 29148 too.** `quality-check` and `check-artefact` check every requirement, posted group issues included, against 29148 by default. Pohl's requirement rules run only on request.
11. **The availability factor drafts derive from the level draft**, because 29148 prescribes it. A requirement traces "upwards to the parent requirements from which it was derived" (§6.4.3.5, p. 40). §9.6.18b defines the factors as those "required to guarantee a defined availability level" (p. 73), so the level is their parent. The trace holds only as long as 29148 says so.
12. **Every divergence from 29148 is pointed out and explained.** When a term, field, rule or structure of ours, existing or proposed, differs from 29148, the agent says so in its output. It names our term and what 29148 calls it, or says that 29148 never mentions it, cites the clause and page, and explains the consequence. For example, our "system requirement" (REQ-SYS) is an SRS item, and 29148 calls SRS items software requirements. In 29148, system requirements are the SyRS level (§5.4, p. 19).
13. **Drafts carry the 29148 attributes that the issue template lacks**, as front-matter fields, and each missing field becomes a template suggestion to the group:
    - **Verification method**: one of inspection, analysis or simulation, demonstration and test (§6.5.2.2, p. 43). This is needed for three reasons. §9.6.19 asks for verification methods "in a parallel manner with" §9.6.10 to §9.6.18. §6.4.3.5 says a requirement should be traceable "to verification/test entities that satisfy it" (p. 40). And §5.2.5 calls a requirement Verifiable when "its realization can be proven" (p. 13). Acceptance Criteria give the conditions but not the method, so a reviewer cannot see how each requirement will be verified.
    - **Risk**: a value "based on risk factors", including feasibility in "technology, schedule, cost, politics" (§5.2.8.2, p. 15). D-71daa0 shows why this needs its own field. Its check depends on UPorto issuing two test accounts on single sign-on, and that risk is now buried in its Rationale.
    - **Difficulty**: "Easy/Nominal/Difficult", which "helps with cost modelling" (§5.2.8.2, p. 15).

    Rationale and Acceptance Criteria keep their own content. §5.2.8.2 calls all of these "important examples", not mandatory attributes. We adopt them because each answers a question the review of ticket 07's drafts actually raised.
14. **29148 citations use the Pandoc form, such as `[@iso29148, sec. 5.2.5, p. 12]`, everywhere**, drafts and issues included, so `citation-check` covers them. The "§x (printed p. N)" style is dropped. `cite.py list` currently FAILs on a citation that has both a section and a page, and that must be fixed.

15. **Divergences are also collected in one register**, `docs/references/29148-divergences.md`. Each entry gives our term or rule, what 29148 says (clause and page), the consequence, and its status: kept as a convention, template suggestion raised, or fixed. Skills read the register so a known divergence isn't reported as new. The first entries are:
    - our "system requirement" (decision 12);
    - the REQ-SYS/REQ-QLT split (decision 3);
    - **an ID prefix that must match the type.** 29148 allows an ID to carry meaning: identification may be a "mnemonic" and "can reflect linkages and relationships, if needed" (§5.2.8.2, p. 14). It also says the ID "is never changed (even if the identified requirement changes)" (same clause). Our rule is that the ID prefix, Type and label agree (`requirement.yaml`, `check-artefact/requirement-rules.md`). So when an item moves to a clause of another type, our rule demands a new prefix and 29148 forbids one. The prefix is not the divergence; the agreement rule is. Two posted issues already show it: #115 REQ-SYS-028 and #196 REQ-SYS-025 sit in §9.6.18c Security, a clause that the promotion table (Q19) maps to REQ-QLT.
16. **The glossary uses the 29148 term "Software requirement".** **System requirement** and **Quality requirement** stay as the template's names for SRS items, each with a note on how 29148 differs.

17. **A posted requirement's identification, in §5.2.8.2's sense, is its GitHub issue number.** It "is never changed … nor is it reused" (p. 14), and GitHub guarantees both. The REQ-… ID is a name tag, and a draft's `D-…` ID is provisional until promotion. §5.2.8.2 is a "should"-level list of example attributes, so renaming a name tag diverges from a recommendation without breaking a mandatory clause. Name tags still stay unchanged on reclassification for a practical reason: other issues cite them, and a rename leaves those citations stale. The register also lists the past renumbering of #9 (REQ-STK-301 to REQ-STK-001) and the draft-to-issue ID change at promotion (ADR 0008).
18. **#196 REQ-SYS-025 and #115 REQ-SYS-028 are re-placed by reading the clauses, and both are split.** Each states two requirements, which breaks §5.2.5 Singular (p. 12):
    - #196: authenticate every user through UPorto single sign-on, and store or verify no local passwords.
    - #115: admit only people currently enrolled, and stop them from taking part once their enrolment ends.

    Both sit in §9.6.18c Security today and are typed `system`. One ticket places each resulting requirement by its clause and sets the derived fields.

19. **Drafts carry only 29148 classification, and the template fields are derived from it.** A draft names its specification (StRS or SRS) and its clause, and nothing else. One table in `docs/agents/issue-tracker.md` maps the clause to the template's type:
    - §9.4 gives REQ-STK;
    - §9.6.13, §9.6.14 and §9.6.18 give REQ-QLT;
    - the rest of §9.6.10–§9.6.18 gives REQ-SYS.

    From that type the table fills Type, the `type:req-*` label and Spec Section. The SYS/QLT split is our convention, recorded as a divergence. A template suggestion asks the group to replace REQ-SYS and REQ-QLT with one "software requirement" type (§5.4, p. 19).
20. **A requirement can be reclassified at any time.**
    - The clause may change before or after promotion. The reason and the new clause quote are recorded.
    - Type, label and Spec Section are re-derived from the table, and a mismatch among them is a check finding.
    - The name tag (REQ-… ID) stays unchanged (decision 17). The rule that the ID prefix must match the Type is dropped.
    - No template suggestion for type-free IDs, because 29148 allows a mnemonic.

## Glossary and ADR

- Added **Clause (of a requirement)**, **Clause misfit** and **Software requirement** to `GLOSSARY.md`, and noted the 29148 difference on **System requirement** and **Quality requirement**.
- Added [ADR 0009](../adr/0009-requirement-drafts-classified-by-29148-clause.md).

## Proposed changes for the closing round

- **Divergence register** `docs/references/29148-divergences.md`, with the entries from decisions 3, 12, 15, 17 and 19.
- **`docs/agents/issue-tracker.md`**: the clause-to-type table (decision 19), with each Spec Section option allowing exactly one type; the reclassification rule (decision 20); the issue number as identification (decision 17); and the removal of the prefix-agreement rule.
- **`check-artefact`**: a new `requirement-rules-29148.md`, used by default. It covers §5.2.5 to §5.2.7, the §5.2.8 attributes, the clause quote, misfits, the verification method and the divergence register. `requirement-rules.md` stays, for Pohl checks on request, without the prefix-agreement rule.
- **`write-requirement`**: writes every requirement draft, REQ-STK included, in 29148 terms by default. It quotes the clause, records misfits, fills verification method, risk and difficulty, uses Pandoc citations, and flags divergences. Pohl only on request.
- **`write-goal`**: goals; REQ-STK only in Pohl mode.
- **`quality-check`, `check-consistency`, `add-requirements`**: 29148 by default, and they read the register.
- **`citation-check`**: fix `cite.py list` failing on a citation with both a section and a page, and make `cite.py` resolve four-level sections such as 5.2.8.2 and 6.4.3.5.
- **Draft format and validator** (`.scratch/personal-tickets-and-drafts/issues/02` and `05`): front-matter fields for spec, clause, verification method, risk and difficulty, and no type field. The validator must also handle `srs-product-perspective.md`, a prose draft.
- **`AGENTS.md`**, ISO/IEC/IEEE 29148 section: point out and explain every divergence (decision 12), and point to the register.
- **Template suggestions** (`type:change` issues for the group): one "software requirement" type instead of REQ-SYS and REQ-QLT; fields for verification method, risk and difficulty; and "Derives from" wording saying that a goal counts as a stakeholder need (decision 6).
- **Ticket 07 drafts** on `feat/requirements-from-srs-07`: convert their citations to the Pandoc form and add the new front-matter attributes before merging.
- **New ticket**: re-place and split #196 and #115 (decision 18).

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.

## Follow-up decisions (2026-12-19)

Alef decided three questions that came up while the tickets were implemented, after the session above.

- **(a) REQ-STK Statement form.** A REQ-STK Statement takes the requirements construct form [@iso29148, sec. 5.2.4, p. 11]: the system as subject, with "shall", naming the stakeholder whose need it serves. The template's "A <stakeholder> needs …" form is a divergence, with a template suggestion in [#319](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/319). Found in ticket `29148-only-requirements/04`.
- **(b) Boundary check.** In a 29148 check, a boundary check in 29148 terms (`check-artefact`, `requirement-rules-29148.md`, rule 10) replaces Pohl's system context alignment. It still takes its boundary facts from `docs/pohl/system-context.md`, next to the report's scope sections; the divergence register records this.
- **(c) Ticket 06 drafts.** The conformed `requirements-from-srs/07` drafts are accepted, including the risk and difficulty values the agent chose (ticket `29148-only-requirements/06`).
