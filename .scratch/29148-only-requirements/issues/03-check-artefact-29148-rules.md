# 03: `check-artefact` checks requirements against 29148 by default

**What to build:** By default, checking a requirement (a draft or a posted REQ-STK, REQ-SYS or REQ-QLT issue, group issues included) applies 29148's rules, not Pohl's. Pohl's requirement rules run only when Alef asks for them ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 2, 4, 9, 10, 13 and 20; ADR 0009).

**Blocked by:** 01

**Status:** done

- [x] A new rules file for 29148 is the default for requirements. It covers well-formedness (§5.2.5 to §5.2.7) and the §5.2.8 attributes, including verification method, risk and difficulty.
- [x] The check finds a missing clause or clause quote, and a draft squeezed into a clause that its text doesn't fit and that records no misfit.
- [x] It flags any acceptance criterion that names none of the four verification methods (§6.5.2.2, p. 43).
- [x] It flags a Type, `type:req-*` label or Spec Section that disagrees with the clause-to-type table from 01. A prefix that differs from the Type is not a finding.
- [x] It reads the divergence register and doesn't report a known divergence as new. Every divergence it finds is named with its clause and page.
- [x] `requirement-rules.md` stays for Pohl checks on request, without the prefix-agreement rule.
- [x] Demo: the check runs on one ticket 07 draft and on one posted requirement issue, and the findings cite 29148 clauses only.

## Comments

Demo, 2026-12-19, run on `D-28da7c` (branch `feat/requirements-from-srs-07`) and #196 REQ-SYS-025, read-only. Every finding cited 29148 or the grilling record only.

- `D-28da7c`: clause §9.6.18e quoted and verified, Spec Section agrees, both acceptance criteria name a method. Findings: no `verification_method`, `risk` or `difficulty` front matter (rule 7); "every function" is a term of totality (rule 6, sec. 5.2.7); citations still use "printed p." instead of the Pandoc form (rule 5 Conforming, decision 14). Ticket 06 conforms the drafts.
- #196: no clause named or quoted (rule 1); Type `system` and `type:req-system` disagree with Spec Section `Security`, §9.6.18c, which gives REQ-QLT (rule 3; the REQ-SYS prefix is not a finding); "shall not store" is a negative requirement (rule 4, sec. 5.2.4); two requirements in one (rule 5 Singular, decision 18, ticket 08); "all users … exclusively" (rule 6); no acceptance criterion names a verification method (rule 8); Source cites a grilling record outside the allowed forms (rule 9).
- New divergences added to the register: the Acceptance Criteria field, the template names for the §5.2.8.2 attributes, and the missing fields for verification method, risk and difficulty.
