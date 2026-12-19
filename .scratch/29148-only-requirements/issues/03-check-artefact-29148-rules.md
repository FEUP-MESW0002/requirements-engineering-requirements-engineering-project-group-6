# 03: `check-artefact` checks requirements against 29148 by default

**What to build:** By default, checking a requirement (a draft or a posted REQ-STK, REQ-SYS or REQ-QLT issue, group issues included) applies 29148's rules, not Pohl's. Pohl's requirement rules run only when Alef asks for them ([grilling record 2026-12-19](../../../docs/grilling/2026-12-19-29148-only-requirements.md), decisions 2, 4, 9, 10, 13 and 20; ADR 0009).

**Blocked by:** 01

**Status:** ready-for-agent

- [ ] A new rules file for 29148 is the default for requirements. It covers well-formedness (§5.2.5 to §5.2.7) and the §5.2.8 attributes, including verification method, risk and difficulty.
- [ ] The check finds a missing clause or clause quote, and a draft squeezed into a clause that its text doesn't fit and that records no misfit.
- [ ] It flags any acceptance criterion that names none of the four verification methods (§6.5.2.2, p. 43).
- [ ] It flags a Type, `type:req-*` label or Spec Section that disagrees with the clause-to-type table from 01. A prefix that differs from the Type is not a finding.
- [ ] It reads the divergence register and doesn't report a known divergence as new. Every divergence it finds is named with its clause and page.
- [ ] `requirement-rules.md` stays for Pohl checks on request, without the prefix-agreement rule.
- [ ] Demo: the check runs on one ticket 07 draft and on one posted requirement issue, and the findings cite 29148 clauses only.
