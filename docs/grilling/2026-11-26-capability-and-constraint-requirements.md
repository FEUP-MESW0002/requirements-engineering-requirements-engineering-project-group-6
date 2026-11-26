# Grilling record: capability and constraint requirements

2026-11-26.

**Problem:** the requirement issues are almost all capabilities (G-001…G-005, REQ-STK-001…010, REQ-SYS-001…020), and no `REQ-QLT` exists yet. For this session, user requirements are read in two categories: capabilities users need to solve a problem or reach an objective, and constraints users place on how it is solved (quality attributes such as adaptability, availability, portability and security). This lens decides only what this session considers adding. It doesn't require every stakeholder requirement to be one or the other.

**Question:** which goals, scenarios and requirements are the most relevant to add, given the evidence in `docs/11-requirements-elicitation/`.

Terms follow [GLOSSARY.md](../../GLOSSARY.md).

## Decisions

### How requirements are written down

1. **Issue types stay as they are.** A constraint is recorded as a `REQ-STK` that limits how the problem is solved, refined by a `REQ-QLT`. No new types, no renumbering.
2. **Numerical limits follow ISO/IEC/IEEE 29148.** IEEE 830 §5.3.3 and 29148 §9.5.13 agree word for word: "Numerical limits applied to one specific function are normally specified as part of the processing subparagraph description of that function." A limit on one function goes in that function's `REQ-SYS`. Only system-wide numbers (capacity, simultaneous users, peak load) become a `REQ-QLT`. Since this follows 29148, it needs no ADR.
3. **No numbers are added to existing requirements** in this work (for example REQ-SYS-001 #10 and REQ-SYS-019 #110 stay as they are).
4. **The requirement template is unchanged.** `.github/ISSUE_TEMPLATE/requirement.yaml` doesn't say that a `REQ-STK` is either a capability or a constraint, because that isn't known.
5. **"Availability" means a student's free time.** G-003, SCN-001 and `area:availability` keep that meaning. The quality attribute is called **service availability**.
6. **Adaptability is a valid attribute name.** Neither 29148 §9.5.17 nor IEEE 830 §5.3.6 lists it, but both call their list partial.

### What to add

7. **Security constraint under G-005**, priority `high`:
   - `REQ-STK`: "A student needs everyone they deal with on the platform to be currently enrolled at FEUP, including exchange students."
   - `REQ-QLT` (security): "Only people currently enrolled at FEUP shall be able to take part, and a person shall stop being able to take part once they are no longer enrolled." The method of checking isn't specified.
   - Source: G-001 (the platform is for FEUP students), W-02, W-07, F-I12-04.
   - Exchange students are included because they are the newcomers of W-15 and G-004.
   - **Note to add as a comment on the issue:** this leaves out FEUP staff, alumni and AEFEUP members who aren't students. The workshop scope excluded *how* identity is checked ("Technical identity verification"), not *whether* taking part is restricted, so the requirement states the restriction and leaves the method open.
8. **Adaptability constraint under G-002**, priority `medium`:
   - `REQ-STK`: "Students need the forms in which help can be repaid (as a favour, for pay or for points) to be able to change as students' preferences become clear."
   - `REQ-QLT` (adaptability): "The forms of repayment offered shall be changeable without changing the other requirements under G-002."
   - Source: W-05, F-I12-01, F-I3-01.
   - The stakeholder is students, not AEFEUP: AEFEUP raised W-05 as one stakeholder speaking for many students' concerns.
   - W-11 (which tasks are eligible) is not a source: it is a different concern, already covered by REQ-STK-006.
9. **No new goals.** Both constraints fit existing goals.
10. **No new scenarios.** Turning away someone who isn't enrolled is covered by the `REQ-QLT`'s acceptance criteria, as SCN-006 covers a blocked task. The adaptability constraint has no interaction to narrate.

## Open questions

Not requirements yet; for later elicitation.

- **Portability:** the platform works on the phones students already carry, without installing anything. Weak evidence: F-I12-05 and F-I3-02 show students arranging things on WhatsApp and Discord. Tiago's Android phone and data plan come from our own setup prompt, not evidence.
- **Service availability:** no evidence. F-I12-03's same-day needs are about helpers' free time, not the platform being up.
- **Privacy** (part of security in 29148 §9.5.17): for example, a seeker's address shown only to the helper they accepted, following W-02's tasks in the home. The only privacy concern on record is in P1's setup prompt, marked as our assumption.
- **Helper no-show:** F-I3-05's no-show was a book buyer, not a helper, so it isn't folded into SCN-007.
- **W-08 (R9), deferred:** "requesting help should be prioritised over offering help". R9 classifies it as "Usability & Priorities". It is a priority rule, not a new requirement: seeking-side requirements rank above offering-side ones. REQ-SYS-003 and REQ-SYS-006 are already `low`, so applying it would only add W-08 as their reason. Not done now.

## Glossary

Added to `GLOSSARY.md`: Capability requirement, Constraint requirement, Availability (of a student), Service availability.

## Next step

Run `/to-tickets` on this record, then start a fresh session for each ticket with `/implement <ticket>`.
