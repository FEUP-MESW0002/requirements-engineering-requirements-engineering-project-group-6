# Grilling record: what the requirements set is missing

2026-11-25. Question: what is the most important thing the group's goals, scenarios and requirements are missing, and what should Alef contribute before the next class? Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Decisions

### Evidence

1. **The workshop is the evidence.** The workshop findings (W-01…W-16) are our real elicitation; the planned survey and WhatsApp observation in [05-synthesis.md](../11-requirements-elicitation/05-synthesis.md) are not a gap to chase now.
2. **Paid help is supported.** R6, R7 and R12 back paid help, so G-002 (#53) and its payment requirements stand. W-05 leaves open *which* compensation model, not *whether*.

### Alef's contribution: cancellation

3. **The gap.** G-003 (#42) already covers the main flow: posting what, when and how long (#29), offers accepted or declined (#58), changes re-confirmed (#59), requests shown first to free helpers (#33), and its main scenario SCN-001 (#43). Nobody covers a **cancellation**: the second half of W-12, with F-I12-03. G-003 has no exception scenario.
4. **Placement.** Under G-003, agreed with João in a comment on #42 before anything is created.
5. **Either side may cancel**, the student seeking help or the student providing help.
6. **Open parts follow G-003's "first guess" pattern**, not `needs-info`: acceptance criteria say what is still to be set (W-12), as #10 and #29 do.
7. **Issues** (sequential IDs, as the titles now use), assigned to Alef, `area:availability`, `status:proposed`, priority medium like their siblings:
   - **REQ-STK-008**, sub-issue of #42: a student whose task is cancelled after an offer was accepted needs to know in time to make other arrangements. Source: W-12, F-I12-03.
   - **REQ-SYS-015**, sub-issue of REQ-STK-008: when either side cancels, the system tells the other side straight away. The notice period is still to be set (W-12).
   - **REQ-SYS-016**, sub-issue of REQ-STK-008: when the student providing help cancels, the help request opens again to other helpers, and anyone who offered before is told (complements #58).
   - **SCN-005**, kind *exception*, goal #42, branching from SCN-001: Rui cancels on Friday night; Ana is told straight away and her help request is shown again to helpers free on Saturday morning. It ends there: whether someone else takes it is uncertain.
8. **No penalties.** Nothing on late cancellations affecting ratings: no evidence, and it would depend on W-04.

### Comments for the owners (Alef posts them; nobody else's issues are edited)

9. **On #42, to João:** the cancellation proposal (decision 7); the bodies of #42, #9, #10 and #43 still cite the pre-23 Nov IDs (G-300, REQ-STK-301, SCN-304), so title and body disagree.
10. **On TASK-101 (#14), to Pedro:** G-101 (#15) and G-102 (#16) aren't sub-issues of G-001 (#54); their requirements (#17, #35, #37, #38) still use REQ-F IDs and `type:req-functional`; #35 rates every task, which assumes an answer to W-04.
11. **To João, on #9:** add the first quality requirement (REQ-QLT), for reply time (W-16).

### Glossary

12. Added **Help request**, **Offer** and **Cancellation**. Pulling out before acceptance is withdrawing, not a cancellation.

## Rejected

- **No real evidence** as the main gap: the workshop findings are real evidence (decision 1).
- **G-002 contradicts F-I12-01**: the workshop supports paid help, and F-I12-01 came from simulated interviews (decision 2).
- **Alef owns the whole main flow (W-01, W-08, W-12)**: G-003 already covers it, except cancellation (decision 3).
- **Rewrite the ID examples in `00-ids.md`**: they show the format and still fit.
- **REQ-SYS-013 reused**: #72 is a closed duplicate of #73, the same requirement filed twice, not an ID reused for a different one.
- **Ownerless TASK issue**: the work sits under G-003, which has no TASK issue.
