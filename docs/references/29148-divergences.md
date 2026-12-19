# Divergences from ISO/IEC/IEEE 29148:2018

This register lists every known place where our terms, fields or rules differ from ISO/IEC/IEEE 29148:2018 ([ADR 0009](../adr/0009-requirement-drafts-classified-by-29148-clause.md); decisions 12, 15 and 17 of the [grilling record](../grilling/2026-12-19-29148-only-requirements.md)). Read it before you report a divergence, so that a known one isn't reported as new. When you find a new divergence, add an entry here.

Each entry gives our term or rule, what 29148 says, the consequence, and a status:

- **kept as a convention**: we keep our term or rule on purpose, and say so wherever it matters;
- **template suggestion raised**: we ask the group to change the issue template or board;
- **fixed**: we changed our term or rule to match 29148.

Quotations and pages are checked against the PDF. Pages are the printed page numbers.

## "System requirement" for an SRS item

- **Ours:** a REQ-SYS issue is called a "system requirement" (`.github/ISSUE_TEMPLATE/requirement.yaml`, `GLOSSARY.md`). It is an item of our Software Requirements Specification (`report/4-SRS.md`).
- **29148:** the specifications correspond to the requirement levels as "SyRS - System Requirements; and SRS - Software Requirements" [@iso29148, sec. 5.4, p. 19]. A requirement in the SRS is a software requirement. A system requirement belongs to the SyRS, a level this project doesn't write.
- **Consequence:** a reader who knows 29148 expects a REQ-SYS issue in a SyRS. `GLOSSARY.md` uses **Software requirement** as the 29148 term and keeps **System requirement** as the template's name, with a note on the difference.
- **Status:** kept as a convention. The planned template suggestion is in the next entry.

## The REQ-SYS/REQ-QLT split

- **Ours:** the template splits SRS items into two types, `system` (REQ-SYS) and `quality` (REQ-QLT), each with its own ID prefix and `type:req-*` label. The type is derived from the item's clause through the clause-to-type table in [`docs/agents/issue-tracker.md`](../agents/issue-tracker.md).
- **29148:** every SRS item is a software requirement [@iso29148, sec. 5.4, p. 19]. A type attribute is only an example attribute that "aids in identifying relevant requirements and categorizing requirements into groups for analysis and allocation" [@iso29148, sec. 5.2.8.2, p. 15]. 29148 doesn't prescribe our two types.
- **Consequence:** the type adds nothing the clause doesn't already say. It must be derived again whenever the clause changes.
- **Status:** kept as a convention until the group answers a template suggestion: replace REQ-SYS and REQ-QLT with one "software requirement" type. The suggestion isn't posted yet (ticket `29148-only-requirements/07`).

## The rule that the ID prefix must agree with the Type

- **Ours:** the rule was that a requirement's ID prefix (`REQ-SYS-` or `REQ-QLT-`), its Type and its `type:req-*` label agree (`.claude/skills/check-artefact/requirement-rules.md`).
- **29148:** identification may be a "number, name tag, mnemonic", and it "can reflect linkages and relationships, if needed". Once assigned, "it is never changed (even if the identified requirement changes) nor is it reused" [@iso29148, sec. 5.2.8.2, p. 14]. So an ID may carry a type, but it may not change when the type does.
- **Consequence:** when an item moves to a clause of another type, the agreement rule demands a new prefix, and 29148 says the identification never changes. Two posted issues show this. #115 REQ-SYS-028 and #196 REQ-SYS-025 sit in §9.6.18c Security, which the clause-to-type table maps to REQ-QLT.
- **Status:** fixed. The agreement rule is dropped. A posted requirement's identification is its GitHub issue number, and the REQ-… ID is a name tag that stays unchanged on reclassification (`docs/agents/issue-tracker.md`). #115 and #196 keep their name tags until they are re-placed and split.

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
