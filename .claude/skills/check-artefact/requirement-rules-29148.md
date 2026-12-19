# Requirement rules from ISO/IEC/IEEE 29148 (REQ-STK, REQ-SYS and REQ-QLT)

Part of the `check-artefact` skill: read [`SKILL.md`](SKILL.md) for the steps. These are the default rules for every requirement, draft or posted issue, group issues included: REQ-STK, REQ-SYS and REQ-QLT ([ADR 0009](../../../docs/adr/0009-requirement-drafts-classified-by-29148-clause.md); decisions 2, 10 and 13 of the [grilling record](../../../docs/grilling/2026-12-19-29148-only-requirements.md)). Pohl's requirement rules ([`requirement-rules.md`](requirement-rules.md), [`goal-rules.md`](goal-rules.md) for REQ-STK), his §16.3 criteria and the system context alignment run only when Alef asks for a Pohl check; rule 10 checks the boundary in 29148 terms instead.

Every finding cites 29148 only, in the Pandoc form with the section and printed page, such as `[@iso29148, sec. 5.2.5, p. 12]`. Read each clause in `docs/books/iso-29148-md/` before you apply its rule: the clause's text decides, and the summaries below only say where to look.

## Find the standard

Every skill that checks or writes a requirement in 29148 terms finds the standard this way.

1. Read the clauses from `docs/books/iso-29148-md/`, through its `README.md`.
2. If `docs/books/iso-29148-md/README.md` is missing, run `python3 scripts/setup-books.py` from the repository root.
3. If it is still missing, read the clauses from `docs/books/ISO-IEC-IEEE-29148-2018.pdf` (PDF page = printed page + 8). Say that the Markdown reference was missing, and flag each conclusion you could not verify in the PDF.
4. If the PDF is missing too, stop and point to `docs/books/README.md`. Never check without the standard.

## Read first

1. **The clause-to-type table** in `docs/agents/issue-tracker.md` (**Spec Section**, **Reclassification**, **Identification**).
2. **The divergence register**, `docs/references/29148-divergences.md`. A divergence it lists is known: name its entry, never report it as new.
3. **The requirement's clause.** Take it from the draft's `clause` front-matter field or the clause the Rationale quotes. Fall back to the draft's `spec_section` or the issue's board Spec Section, and map it through the table:

   ```sh
   gh api graphql -F owner='{owner}' -F name='{repo}' -F n=<N> -f query='query($owner:String!,$name:String!,$n:Int!){repository(owner:$owner,name:$name){issue(number:$n){projectItems(first:5){nodes{fieldValueByName(name:"Spec Section"){... on ProjectV2ItemFieldSingleSelectValue{name}}}}}}}' --jq '.data.repository.issue.projectItems.nodes[].fieldValueByName.name'
   ```

   Then read that clause in full: `09-information-item-content.md`, §9.4.x for a stakeholder requirement, §9.6.10 to §9.6.18 for a software requirement.

## Classification

1. **Clause named and quoted** (ADR 0009; decision 4). The requirement names its 29148 clause with the printed page and quotes the clause's sentence that it answers. A missing clause, or a clause with no quote, is a finding. Check that the quote is the clause's own words.
2. **Clause fits, or the misfit is recorded** (decision 4; `GLOSSARY.md` **Clause misfit**). Compare the Statement with the quoted sentence. When the text answers something the clause doesn't ask for, it is squeezed into that clause. That is a finding unless the requirement records the misfit. Name the clause whose text fits, when one does.
3. **Derived fields agree with the clause** (decisions 19 and 20; `docs/agents/issue-tracker.md`, **Clause-to-type table**). Type, the `type:req-*` label and Spec Section each equal the table's row for the clause. Report each one that disagrees. A draft has no Type, label or Spec Section yet: check that its `spec` field (StRS or SRS) is the one the clause's row names, and a `spec_section` an older draft still carries. The REQ-… prefix is a name tag, and a prefix that differs from the Type is met, not a finding (**Identification**).

## Well-formedness

4. **Requirements construct** [@iso29148, sec. 5.2.4, p. 11]. The Statement names its subject (the system, the software), and says what shall be done or which constraint applies. It uses "shall" for a requirement, "should" for a preference or goal, which is not a requirement, and "may" for an allowance. It is a positive statement in active voice, with no "shall not", "it is required that" or "shall be able to".
5. **Characteristics of an individual requirement** [@iso29148, sec. 5.2.5, pp. 12–13]. Apply each one, with a verdict each:
   - _Necessary_: leaving it out leaves a deficiency no other requirement fills.
   - _Appropriate_: detail fits the level (StRS or SRS), with no needless design constraint.
   - _Unambiguous_: one interpretation. Quote the phrase and give two readings.
   - _Complete_: understandable with no other information.
   - _Singular_: one capability, characteristic, constraint or quality factor. Several conditions on one requirement are allowed (NOTE 2, p. 12).
   - _Feasible_: realisable within constraints with acceptable risk.
   - _Verifiable_: its realisation can be proven. A limit "still to be set" makes it unverifiable now; say which open question settles it.
   - _Conforming_: follows the template (`.github/ISSUE_TEMPLATE/requirement.yaml`) and our style.
   - _Correct_ is not judged: only the stakeholders can say it represents their need.
6. **Language criteria** [@iso29148, sec. 5.2.7, p. 14]. The requirement says _what_, not _how_. Quote each vague or general term from the clause's list: superlatives, subjective language, vague pronouns, ambiguous adverbs and adjectives, "or" and "and/or", open-ended terms, comparatives, loopholes, terms of totality ("all", "every"), and references without date, version or the applicable part. Every assumption is documented in an attribute, such as the Rationale.

## Attributes and verification

7. **Attributes** [@iso29148, sec. 5.2.8.2, pp. 14–15]. 29148 lists them with "should": a missing one is a recommendation missed. Check each against our field:

   | 29148 attribute | Our field |
   |---|---|
   | Identification | the issue number; a draft's `D-…` ID until promotion |
   | Version Number | the Changelog rows |
   | Owner | Author / Responsible |
   | Stakeholder Priority | Priority |
   | Risk | a draft's `risk` field; no issue field |
   | Rationale | Rationale |
   | Difficulty | a draft's `difficulty` field; no issue field |
   | Type | Type, derived from the clause (rule 3) |

   An empty field, `_No response_` or a template placeholder is a finding. A draft carries `verification_method`, `risk` and `difficulty` in its front matter (decision 13), so a draft without them is a finding. A posted issue has no field for them, so their absence is a template suggestion candidate, not a finding.
8. **Every acceptance criterion names its verification method** (decision 9) [@iso29148, sec. 6.5.2.2, p. 43]. Each bullet names one of the four methods: inspection, analysis or simulation, demonstration, or test. A bullet that names none is a finding. Each bullet also gives an objective condition: a scope disclaimer or an open note is not a criterion.
9. **Traces upwards** [@iso29148, sec. 6.4.3.5, p. 40]. `Derives from` names the parent requirement or the stakeholder need it was transformed from. A goal with its own Source counts as a stakeholder need (decision 6). `Source` uses a form `docs/agents/issue-tracker.md` (**Source**) allows. Link disagreements across issues belong to `check-traceability`.

## Boundary

10. **Inside the system boundary**. The requirements definition starts by defining "the functional boundary of the system [software system or element] in terms of the behaviour and properties to be provided" [@iso29148, sec. 6.4.3.2, p. 35], and a well-formed requirement states a "capability of the system, but not a capability of the user, operator or other stakeholder" [@iso29148, sec. 5.2.4, p. 10]. This rule replaces Pohl's system context alignment in a 29148 check ([follow-up decision (b) of the grilling record](../../../docs/grilling/2026-12-19-29148-only-requirements.md#follow-up-decisions-2026-12-19)). Take the boundary facts from:
    - `docs/pohl/system-context.md`: Section 2.1 (inside), 2.2 (outside), 2.3 (interfaces) and Section 3 (items still `open decision`);
    - the specification's own scope: `report/3-StRS.md` **Stakeholder scope** and **Overview** for a §9.4 clause [@iso29148, sec. 9.4.3, p. 61], `report/4-SRS.md` **Scope** and **Product perspective** for a §9.6 clause [@iso29148, sec. 9.6.3, p. 67; @iso29148, sec. 9.6.4, p. 68].

    Apply each check, with a verdict each:
    - _Inside_: the Statement specifies behaviour or a property of the system itself. Behaviour that the scope places outside (an entity of Section 2.2, or what "It leaves out" lists) is a finding. Suggest either narrowing the requirement to what the system does at that boundary, or changing the scope first through `write-system-context` and the report.
    - _External entities as interfaces_: what an external entity does (UPorto single sign-on, enrolment records) is described as an interface [@iso29148, sec. 9.6.4, p. 68] or listed as an assumption or dependency [@iso29148, sec. 9.6.8, pp. 70–71]. It is never a "shall" on the system. A Statement that makes the system responsible for it is a finding.
    - _Open boundary items named_: a requirement that depends on a Section 3 `open decision` names that item in its Rationale or Risk, as an assumption. A silent dependency is a finding under _Verifiable_ or _Feasible_ (rule 5).
    - _Sources agree_: when `system-context.md` and the report's scope disagree about where an item sits, report the disagreement. Neither source wins, and the finding goes against the sources, not the requirement.

    Without `docs/pohl/system-context.md`, use the report's scope alone and say so.

## Divergences

Whenever the requirement, its template field or one of our rules differs from 29148, say so. Name our term and what 29148 calls it, or say that 29148 never mentions it, with the clause and page and the consequence. Check the register first: a listed divergence is named by its entry heading. A divergence the register lacks is reported as **new**; adding it to the register is a separate change.

## Not judged

The set characteristics [@iso29148, sec. 5.2.6, p. 13] (complete, consistent, feasible, comprehensible and able to be validated as a set) belong to `check-consistency`. _Correct_ needs the stakeholders.
