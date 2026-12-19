# 08: Re-place and split #196 and #115

**What to build:** #196 REQ-SYS-025 and #115 REQ-SYS-028 each state two requirements, which breaks §5.2.5 Singular (p. 12). Each is split, and every resulting requirement is placed by reading the clauses, with its template fields derived from the clause-to-type table ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 15, 17, 18 and 20).

- #196: authenticate every user through UPorto single sign-on, and store or verify no local passwords.
- #115: admit only people currently enrolled, and stop them from taking part once their enrolment ends.

**Blocked by:** 01, 04

**Status:** done

- [x] Each of the four requirements has its clause and the quoted clause sentence it answers. Where no clause fits, a misfit is recorded instead.
- [x] The original issues keep their issue numbers and name tags (decision 17). Each new requirement is written through `write-requirement` in 29148 terms.
- [x] Type, `type:req-*` label and Spec Section match the table. Any reclassification records its reason and new clause quote.
- [x] Every issue that cites #196 or #115 still points to the right requirement.
- [x] The agent shows every issue edit and new issue to Alef first, and posts only on Alef's OK.
- [x] The register's prefix-agreement entry is updated to say what happened to #196 and #115.

## Comments

2026-12-19, posted on Alef's OK (drafts `08-a` to `08-h`):

- New: https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/320 (#320 REQ-SYS-030, no stored passwords, §9.6.15, sub-issue of #196) and https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/321 (#321 REQ-QLT-024, end of access when enrolment ends, §9.6.18c, sub-issue of #114).
- Revised: https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/196 and https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/115 (Type `quality`, label `type:req-quality`, name tags kept).
- Citing issues edited with Changelog rows: #114, #176, #184, #200, #201. Board (project 24): #320 and #321 added with their fields; #196 Source set to `REQ-STK-011`.
- #15 G-005 is not edited. Its Refined by line waits on Pedro Monteiro's answer to https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues/15#issuecomment-7870192111 (`08-e`).
- Not done here: on `feat/requirements-from-srs-07` (and `docs/conform-srs-07-drafts`), `report/3-StRS.md:91` and `report/4-SRS.md:25` need `REQ-QLT-024` added next to `REQ-SYS-028`. #316 (posted from `07-a`) still says #115 and #196 "are typed `system`".
- `check-links.py 196 115 114 320 321`: `W-02` and `W-07` undefined in #114 and #115 Source (already there before this ticket); #320 sits under #196, a `req-quality`, which the rule wants to be a `req-stakeholder` or goal. Decision 18 chose that parent on purpose.
