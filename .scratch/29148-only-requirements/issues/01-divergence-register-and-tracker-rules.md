# 01: Divergence register and tracker rules

**What to build:** Agents and Alef find every known divergence between our terms or rules and ISO/IEC/IEEE 29148:2018 in one register, and derive a requirement's template fields from its clause through one table. This ticket comes first because every later ticket reads these files ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 3, 12, 15, 17, 19 and 20; ADR 0009).

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] `docs/references/29148-divergences.md` exists. Each entry gives our term or rule, what 29148 says (clause and printed page, as a Pandoc citation `[@iso29148, sec. x, p. N]`), the consequence, and a status: kept as a convention, template suggestion raised, or fixed.
- [ ] It holds the first entries: our "system requirement" against 29148's software requirement (§5.4, p. 19); the REQ-SYS/REQ-QLT split; the rule that the ID prefix must agree with the Type (§5.2.8.2, p. 14), with #115 and #196 as examples; the past renumbering of #9 (REQ-STK-301 to REQ-STK-001); and the draft-to-issue ID change at promotion (ADR 0008).
- [ ] Every quotation and page in the register is checked against the PDF.
- [ ] The Spec Section part of `docs/agents/issue-tracker.md` has one clause-to-type table: §9.4 gives REQ-STK, §9.6.13, §9.6.14 and §9.6.18 give REQ-QLT, and the rest of §9.6.10–§9.6.18 gives REQ-SYS. Each Spec Section option allows exactly one type, and Type, `type:req-*` label and Spec Section are derived from the table.
- [ ] `issue-tracker.md` states the reclassification rule: the clause may change at any time, before or after promotion, and the reason and new clause quote are recorded. The derived fields are then derived again, and the name tag (REQ-… ID) stays unchanged.
- [ ] `issue-tracker.md` says a posted requirement's identification (§5.2.8.2) is its GitHub issue number. The REQ-… ID is a name tag, and a `D-…` ID is provisional. The rule that the ID prefix must match the Type is removed everywhere it appears in the docs.
- [ ] The ISO/IEC/IEEE 29148 section of `AGENTS.md` says to point out and explain every divergence (decision 12) and points to the register.
