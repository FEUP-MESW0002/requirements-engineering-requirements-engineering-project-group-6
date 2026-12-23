# Divergences from ISO/IEC/IEEE 29148:2018

This register lists every known place where our terms, fields or rules differ from ISO/IEC/IEEE 29148:2018 ([ADR 0009](../adr/0009-requirement-drafts-classified-by-29148-clause.md); decisions 12, 15 and 17 of the [grilling record](../grilling/2026-12-19-29148-only-requirements.md)). Read it before you report a divergence, so that a known one isn't reported as new. When you find a new divergence, add an entry here.

Each entry gives our term or rule, what 29148 says, the consequence, and a status:

- **kept as a convention**: we keep our term or rule on purpose, and say so wherever it matters;
- **template suggestion raised**: we ask the group to change the issue template or board;
- **template suggestion closed**: the suggestion was closed without changing the template, so the divergence stays;
- **fixed**: we changed our term or rule to match 29148;

Quotations and pages are checked against the PDF. Pages are the printed page numbers.

## "System requirement" for an SRS item

- **Ours:** a REQ-SYS issue is called a "system requirement" (`.github/ISSUE_TEMPLATE/requirement.yaml`, `GLOSSARY.md`). It is an item of our Software Requirements Specification (`report/4-SRS.md`).
- **29148:** the specifications correspond to the requirement levels as "SyRS - System Requirements; and SRS - Software Requirements" [@iso29148, sec. 5.4, p. 19]. A requirement in the SRS is a software requirement. A system requirement belongs to the SyRS, a level this project doesn't write.
- **Consequence:** a reader who knows 29148 expects a REQ-SYS issue in a SyRS. `GLOSSARY.md` uses **Software requirement** as the 29148 term and keeps **System requirement** as the template's name, with a note on the difference.
- **Status:** kept as a convention. The template suggestion in the next entry ([#316](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/316)) was closed as not planned on 2026-12-23.

## The REQ-SYS/REQ-QLT split

- **Ours:** the template splits SRS items into two types, `system` (REQ-SYS) and `quality` (REQ-QLT), each with its own ID prefix and `type:req-*` label. The type is derived from the item's clause through the clause-to-type table in [`docs/agents/issue-tracker.md`](../agents/issue-tracker.md).
- **29148:** every SRS item is a software requirement [@iso29148, sec. 5.4, p. 19]. A type attribute is only an example attribute that "aids in identifying relevant requirements and categorizing requirements into groups for analysis and allocation" [@iso29148, sec. 5.2.8.2, p. 15]. 29148 doesn't prescribe our two types.
- **Consequence:** the type adds nothing the clause doesn't already say. It must be derived again whenever the clause changes.
- **Status:** kept as a convention. Template suggestion closed: [#316](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/316), replace REQ-SYS and REQ-QLT with one "software requirement" type (ticket `29148-only-requirements/07`), was closed as not planned on 2026-12-23.

## The rule that the ID prefix must agree with the Type

- **Ours:** the rule was that a requirement's ID prefix (`REQ-SYS-` or `REQ-QLT-`), its Type and its `type:req-*` label agree (`.claude/skills/check-artefact/requirement-rules.md`).
- **29148:** identification may be a "number, name tag, mnemonic", and it "can reflect linkages and relationships, if needed". Once assigned, "it is never changed (even if the identified requirement changes) nor is it reused" [@iso29148, sec. 5.2.8.2, p. 14]. So an ID may carry a type, but it may not change when the type does.
- **Consequence:** when an item moves to a clause of another type, the agreement rule demands a new prefix, and 29148 says the identification never changes. Two posted issues show this. #115 REQ-SYS-028 and #196 REQ-SYS-025 sit in §9.6.18c Security, which the clause-to-type table maps to REQ-QLT, so they now have Type `quality` under REQ-SYS name tags.
- **Status:** fixed. The agreement rule is dropped. A posted requirement's identification is its GitHub issue number, and the REQ-… ID is a name tag that stays unchanged on reclassification (`docs/agents/issue-tracker.md`).
- **#196 and #115, done 2026-12-19 (ticket `29148-only-requirements/08`):** both are split for Singular [@iso29148, sec. 5.2.5, p. 12] and re-placed by their clause. Both issues keep their numbers. #196 REQ-SYS-025 keeps only single sign-on and #115 REQ-SYS-028 keeps the enrolment check at sign-in. Both stay in §9.6.18c Security, so their Type becomes `quality` and their label `type:req-quality`, and both keep their REQ-SYS name tags. They are the first posted items whose prefix differs from their Type. The split-off parts are new issues whose prefixes match: #320 REQ-SYS-030, no stored passwords, in §9.6.15 Logical database requirements, deriving from #196; and #321 REQ-QLT-024, end of access when enrolment ends, in §9.6.18c Security, deriving from #114. Drafts: `.scratch/29148-only-requirements/drafts/08-*.md`. Posted on Alef's OK. #15 G-005's Refined by list waits on Pedro Monteiro's answer to a comment on #15.

## Past renumbering of #9 (REQ-STK-301 to REQ-STK-001)

- **Ours:** issue #9 was first REQ-STK-301 and was later renumbered to REQ-STK-001. The template's ID example still reads `REQ-STK-301`.
- **29148:** once assigned, the identification "is never changed" [@iso29148, sec. 5.2.8.2, p. 14]. The clause lists example attributes with "should", so this is a departure from a recommendation, not from a mandatory clause.
- **Consequence:** a citation of REQ-STK-301 made before the rename no longer resolves to #9 by name. The issue number didn't change, and it is now the identification.
- **Status:** kept as a convention. The rename stays; name tags aren't renamed again.

## Draft ID changes to an issue ID at promotion

- **Ours:** a requirement draft in `.scratch/drafts/` carries a provisional `D-…` ID. On promotion it becomes a GitHub issue with a number and a REQ-… name tag ([ADR 0008](../adr/0008-personal-tickets-and-drafts-live-in-files.md)).
- **29148:** once assigned, the identification "is never changed" [@iso29148, sec. 5.2.8.2, p. 14].
- **Consequence:** a reference to a `D-…` ID goes stale at promotion. We treat a draft as not yet a requirement of the specification, so its ID is provisional and the identification is assigned at promotion.
- **Status:** kept as a convention.

## "Acceptance Criteria" field

- **Ours:** every requirement issue has an Acceptance Criteria field (`.github/ISSUE_TEMPLATE/requirement.yaml`), and each bullet names its verification method (decision 9 of the [grilling record](../grilling/2026-12-19-29148-only-requirements.md)).
- **29148:** never uses the term "acceptance criteria". It splits the content in two. Conditions "are measurable qualitative or quantitative attributes that are stipulated for a requirement" [@iso29148, sec. 5.2.4, p. 11]. A verification method "defines how (including success criteria and closure approach), where and when each requirement's compliance can be proven" [@iso29148, sec. 6.5.2.2, p. 42].
- **Consequence:** one field holds both the conditions and the verification approach that the SRS gives in §9.6.19 Verification, "in a parallel manner with" §9.6.10 to §9.6.18 [@iso29148, sec. 9.6.19, p. 74]. Naming the method in each bullet keeps the two parts apart.
- **Status:** kept as a convention.

## Template names for the §5.2.8.2 attributes

- **Ours:** the template's Author / Responsible, Priority and Changelog fields.
- **29148:** calls these attributes Owner, Stakeholder Priority and Version Number [@iso29148, sec. 5.2.8.2, p. 15].
- **Consequence:** only the names differ. A check maps each field to its attribute (`.claude/skills/check-artefact/requirement-rules-29148.md`, rule 7).
- **Status:** kept as a convention.

## No issue fields for verification method, risk and difficulty

- **Ours:** `requirement.yaml` has no field for a requirement's verification method, risk or difficulty. Drafts carry them in their front matter (decision 13 of the [grilling record](../grilling/2026-12-19-29148-only-requirements.md)).
- **29148:** Risk and Difficulty are among the "important examples of requirements attributes" [@iso29148, sec. 5.2.8.2, pp. 14–15]. A verification method "should be documented", and is associated "as requirements are created" [@iso29148, sec. 6.5.2.2, p. 42].
- **Consequence:** a posted issue loses these attributes at promotion, and a reviewer can't see them on the issue.
- **Status:** template suggestion closed: [#317](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/317) (ticket `29148-only-requirements/07`) was closed as not planned on 2026-12-23. The template keeps no fields for them.

## "A <stakeholder> needs …" as the REQ-STK Statement form

- **Ours:** the template asks a stakeholder requirement's Statement to read "A <stakeholder> needs ..." (`.github/ISSUE_TEMPLATE/requirement.yaml`, Type description and Statement description). Its subject is the stakeholder, and it has no "shall".
- **29148:** "Well-formed stakeholder requirements, system requirements and system element requirements shall be developed" [@iso29148, sec. 5.2.4, p. 10]. A well-formed requirement "defines the performance of the system when used by a specific stakeholder or the corresponding capability of the system, but not a capability of the user, operator or other stakeholder" [@iso29148, sec. 5.2.4, p. 10]. And "A requirement shall state the subject of the requirement (e.g., the system, the software, etc.), what shall be done (e.g., operate at a power level, provide a field for) or a constraint on the system" [@iso29148, sec. 5.2.4, p. 11]. The construct applies to stakeholder requirements too.
- **Consequence:** a REQ-STK written as the template asks fails the requirements construct (`check-artefact`, `requirement-rules-29148.md`, rule 4), and a REQ-STK written in the §5.2.4 form fails the template's wording (§5.2.5 Conforming). `write-requirement` drafts a new REQ-STK in the §5.2.4 form, with the system as subject and the stakeholder named in the Statement.
- **Status:** template suggestion closed: [#319](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/319) (ticket `29148-only-requirements/07`) was closed as not planned on 2026-12-23, so the template keeps its wording. Decided by Alef on 2026-12-19 ([follow-up decision (a) of the grilling record](../grilling/2026-12-19-29148-only-requirements.md#follow-up-decisions-2026-12-19)): a REQ-STK Statement takes the 29148 form, with the system as subject and "shall", naming the stakeholder whose need it serves. Found while implementing ticket `29148-only-requirements/04`.

## A goal issue as the parent of a requirement

- **Ours:** a goal is its own issue (`.github/ISSUE_TEMPLATE/goal.yaml`) in a goal tree of sub-goals, written with Pohl's rules. A goal with its own Source counts as a documented stakeholder need, so a REQ-SYS or REQ-QLT may derive straight from it, with no REQ-STK between (decision 6 of the [grilling record](../grilling/2026-12-19-29148-only-requirements.md)). `check-traceability` accepts such a goal as a requirement's parent, and `add-requirements` plans requirements under it.
- **29148:** goals appear only as StRS prose: §9.4.7 Mission, goals and objectives says to "Describe the business results to be obtained through or by the proposed system" [@iso29148, sec. 9.4.7, p. 62]. They are not requirement items, and 29148 has no goal tree. A requirement traces "upwards to the parent requirements from which it was derived or to the stakeholder needs from which it was transformed" [@iso29148, sec. 6.4.3.5, p. 40].
- **Consequence:** a software requirement whose parent is a goal traces to a stakeholder need, not to a stakeholder requirement, so the StRS holds no stakeholder requirement for it. A goal without its own Source isn't a documented need, so a requirement under it has no 29148 parent and stays a traceability finding.
- **Status:** kept as a convention. Found while implementing ticket `29148-only-requirements/05`. Template suggestion closed: [#318](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/318), for the "Derives from" wording (ticket `29148-only-requirements/07`), was closed as not planned on 2026-12-23.

## Pohl's system context as the source of boundary facts

- **Ours:** the boundary check of a requirement (`.claude/skills/check-artefact/requirement-rules-29148.md`, rule 10) takes its facts from `docs/pohl/system-context.md`, a document built with Pohl's system boundary, context boundary and grey zones (Pohl §5.2–§5.3). Its Section 3 grey zone lists aspects not yet placed inside or outside the system. The rule replaces Pohl's system context alignment in a 29148 check ([follow-up decision (b) of the grilling record](../grilling/2026-12-19-29148-only-requirements.md#follow-up-decisions-2026-12-19)).
- **29148:** never mentions a system context document, a context boundary or a grey zone. It asks to "Define the functional boundary of the system [software system or element] in terms of the behaviour and properties to be provided" [@iso29148, sec. 6.4.3.2, p. 35]. The boundary is written in the specification: the StRS scope "includes assumptions on which business activities are supported by the system" [@iso29148, sec. 9.4.3, p. 61], and the SRS gives the software's scope and its relationship to other products [@iso29148, sec. 9.6.3, p. 67; @iso29148, sec. 9.6.4, p. 68]. An unsettled factor is an assumption or dependency: "any changes to these factors can affect the requirements in the SRS" [@iso29148, sec. 9.6.8, p. 70].
- **Consequence:** the boundary lives in two places, `system-context.md` and the report's scope sections, and the two can drift. The check reads both and reports any disagreement. A grey-zone `open decision` is treated as an assumption in 29148's sense, so a requirement that depends on one names it in its Rationale or Risk.
- **Status:** kept as a convention.
