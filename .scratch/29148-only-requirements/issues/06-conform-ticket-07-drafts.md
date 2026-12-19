# 06: Conform the ticket 07 drafts before merging

**What to build:** The `requirements-from-srs/07` drafts on `feat/requirements-from-srs-07` follow the closing-round format, so the branch can merge. Every 29148 citation in them is in Pandoc form and passes `citation-check`, and each requirement draft carries the new front-matter attributes ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 13 and 14, and "Proposed changes": Ticket 07 drafts).

**Blocked by:** 02

**Status:** done

- [x] Every "§x (printed p. N)" citation in the drafts and in the §9.6.4 prose draft is now `[@iso29148, sec. x, p. N]`.
- [x] Each requirement draft (D-28da7c, D-34b908, D-71daa0, D-399489, D-a45e8a, D-8b13ff) has verification method, risk and difficulty in its front matter. D-71daa0's UPorto test-account dependency moves from its Rationale to Risk.
- [x] `citation-check` passes on every changed file.
- [x] Nothing is pushed or merged without Alef's OK.

## Comments

Done in bdb0507 on `feat/requirements-from-srs-07` (pushed with Alef's OK, 2026-12-19). citation-check passes on all six drafts after Alef-Keuffer/citation-check#6. Risk/difficulty values chosen by the agent, accepted by Alef.
