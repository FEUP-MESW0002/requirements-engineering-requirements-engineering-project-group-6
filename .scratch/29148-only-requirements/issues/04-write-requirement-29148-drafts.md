# 04: `write-requirement` drafts in 29148 terms; `write-goal` keeps REQ-STK only in Pohl mode

**What to build:** Asking for a new requirement, REQ-STK included, gives a draft written in 29148 terms. The draft names its specification (StRS or SRS) and its clause, quotes the sentence the draft answers, and carries no type. Pohl's frame applies only on request ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 1–4, 9, 12–14 and 19; ADR 0009).

**Blocked by:** 03

**Status:** done

- [x] `write-requirement` reads the clause before placing a draft and quotes the sentence the draft answers. If no clause fits, it records a misfit instead.
- [x] The draft's front matter holds spec, clause, verification method (§6.5.2.2), risk and difficulty (§5.2.8.2), and no type field. Rationale and Acceptance Criteria keep their own content.
- [x] Every 29148 citation uses the Pandoc form `[@iso29148, sec. x, p. N]`.
- [x] The skill flags each divergence it meets, with clause and page, and checks the register first.
- [x] The self-check runs the 29148 rules from 03.
- [x] `write-requirement` handles REQ-STK too. `write-goal` writes goals, and REQ-STK only when Pohl mode is asked for.
- [x] Pohl's requirement types, §16.3 criteria and Tab. 18-x attributes are used only on request.

## Comments

Done. `write-requirement` drafts every requirement in 29148 terms, with the clause, `spec`, `verification_method`, `risk` and `difficulty` front-matter fields that `check-artefact/requirement-rules-29148.md` reads. Pohl's frame moved to `write-requirement/pohl-mode.md`, used only on request. A lettered item such as §9.6.18b is cited as `sec. 9.6.18`, because `cite.py` resolves only numbered sections. New divergence in the register: the template's "A <stakeholder> needs …" REQ-STK Statement form against §5.2.4 (status: not decided).
