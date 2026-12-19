# 08: Re-place and split #196 and #115

**What to build:** #196 REQ-SYS-025 and #115 REQ-SYS-028 each state two requirements, which breaks §5.2.5 Singular (p. 12). Each is split, and every resulting requirement is placed by reading the clauses, with its template fields derived from the clause-to-type table ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 15, 17, 18 and 20).

- #196: authenticate every user through UPorto single sign-on, and store or verify no local passwords.
- #115: admit only people currently enrolled, and stop them from taking part once their enrolment ends.

**Blocked by:** 01, 04

**Status:** ready-for-agent

- [ ] Each of the four requirements has its clause and the quoted clause sentence it answers. Where no clause fits, a misfit is recorded instead.
- [ ] The original issues keep their issue numbers and name tags (decision 17). Each new requirement is written through `write-requirement` in 29148 terms.
- [ ] Type, `type:req-*` label and Spec Section match the table. Any reclassification records its reason and new clause quote.
- [ ] Every issue that cites #196 or #115 still points to the right requirement.
- [ ] The agent shows every issue edit and new issue to Alef first, and posts only on Alef's OK.
- [ ] The register's prefix-agreement entry is updated to say what happened to #196 and #115.
