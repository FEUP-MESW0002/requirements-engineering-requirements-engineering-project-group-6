# 02: `cite.py` accepts a section with a page, and four-level sections

**What to build:** A 29148 citation in the Pandoc form `[@iso29148, sec. 5.2.8.2, p. 14]` passes `citation-check`. `cite.py list` lists it instead of failing, and `cite.py` resolves four-level sections such as 5.2.8.2 and 6.4.3.5 to the right clause ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decision 14).

The change belongs in the `citation-check` skill's own repository (Alef-Keuffer/citation-check), not in this one.

**Blocked by:** None (can start immediately)

**Status:** done

- [x] `cite.py list` lists a citation that has both a section and a page, and no longer fails on it.
- [x] `cite.py` resolves 5.2.8.2 and 6.4.3.5 in the 29148 Markdown reference to their own clauses, not to a parent clause.
- [x] Tests in the skill's repository cover both cases, plus a citation with only a section and one with only a page.

## Comments

Done in Alef-Keuffer/citation-check#5 (merged as a22f018). Sections resolve from the PDF (references.bib points there), with sub-outline sections found by number under their parent.
