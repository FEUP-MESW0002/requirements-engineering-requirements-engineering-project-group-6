# Synthesis across interviews

## Interviews 1 and 2

Sources: [Interview 1 transcript](04-interviews/s1-seeker/03-transcript.md), [Interview 2 transcript](04-interviews/s2-provider/03-transcript.md).

### Findings log

- I1 = Interview 1, with P1 = Persona 1 (seeker)
- I2 = Interview 2, with P2 = Persona 2 (provider)
- Evidence is cited as I1-M13 (message 13 of the Interview 1 transcript)
- Validation status says whether a finding has been checked with stakeholders: `confirmed`, `rejected` or `open`. Every finding starts `open`.
  - A correction rejects the finding. The finding is marked `rejected`, and the corrected version gets a new ID, because IDs are never reused ([00-ids.md](00-ids.md)).
  - A confirmation cites what confirmed it, as in `confirmed (R1)`. The finding then takes the **Origin** of what confirmed it ([GLOSSARY.md](../../GLOSSARY.md)): a finding from an AI-simulated stakeholder that the FEUP student (generic) confirms becomes real stakeholder, confirmed.


| Finding and category | Persona + message / excerpt | Implication for problem understanding | How to validate | Validation status |
|---|---|---|---|---|
| **F-I12-01** Help given in both simulations was reimbursement or a thank-you, never a fee; P2 expected nothing more (I2-M23, I2-M25), and P1 did not feel they owed anything (I1-M13). Only P1 mentioned students who help "for some extra money", and only about other people. **Open question** (B3, B5) | I1-M7, I1-M13, I1-M21; I2-M9, I2-M11, I2-M15, I2-M23, I2-M25 | Help given as a favour fits B3, both between friends who return it (I2-M9, I2-M11) and to students they barely knew (I1-M7, I1-M13, I2-M15). The small fees of B5 are not supported so far: P1's students who help for extra money (I1-M21) are a secondhand claim to check, and P2 expects nothing in return (I2-M23, I2-M25). Both can be true, so this is not a conflict. We never asked if they would accept or offer payment. | Short survey of FEUP students on what they gave and received the last time they helped or were helped, and in which situations they would accept payment | open |
| **F-I12-02** Vague scope at request time leads to wasted time and frustration. **Need** (B3) | I2-M17, I2-M19, I2-M21 | Both sides need to share what the task is and how long it takes before agreeing; the helper already works around it by asking. Caution: this concern was seeded in rule 11 of our P2 prompt, so the simulation only shows that our probing surfaced it, not that it happens. | Ask real helpers and seekers about the last task that turned out different from what was agreed, without suggesting solutions | open |
| **F-I12-03** Whether a helper says yes depends on free time, distance and effort, and last-minute cancellations or same-day needs are hard. **Constraint** (B1, B3) | I2-M7, I2-M9, I2-M13, I2-M15, I2-M23; I1-M15, I1-M19 | Helper availability is variable, so reliable same-day help cannot be assumed. | Ask real students how often they decline or cancel and why; ask seekers how long they spent finding help last time | open |
| **F-I12-04** Trust depends on knowing the person and on the task's risk (groceries vs keys); strangers are helped mainly for small tasks. **Constraint** (B2, B4) | I1-M7, I1-M9, I1-M11; I2-M13, I2-M15 | Helping strangers may be acceptable for low-risk tasks and not for high-risk ones. P1's wish for a "university profile" and reviews (I1-M9) is a requested solution, possibly induced by our prompt; the underlying need is confidence that the helper is reliable. P2 was never asked about trust. | Interview 3-5 real students about the last time they accepted or offered help to someone they did not know | open |
| **F-I12-05** Both personas arrange help through WhatsApp; P1 says it is because everyone is already there. **Open question** (B2, B4) | I1-M17; I2-M3, I2-M7, I2-M13, I2-M15 | The value of a new channel is unclear. Weak evidence: the P1 prompt named WhatsApp, and the P2 prompt mentioned messaging groups. | Observe how requests appear in real student WhatsApp groups (with permission) and ask what works and what does not | open |
| **F-I12-06** The simulations point to students we did not cover: frequent requesters with few friends nearby (urgent needs), recent movers, and helpers of strangers. **Open question** (B1) | I2-M27; I1-M21 | In Interview 2 we heard mostly the helper's side (I2-M27). P1 could ask their apartment's WhatsApp group (I1-M5), and P2 had a friend who had helped them before (I2-M9, I2-M11), so frequent requesters with few friends nearby are not covered. | Recruit real students in these groups for the next interviews | open |

### Revised problem statement

Students at FEUP who need or offer practical help with everyday tasks (such as moving or grocery runs) experience wasted time, unreliable availability and mismatched expectations when requests are arranged informally, through messaging groups, and the scope, timing or availability are not clear. This leads to postponed tasks, last-minute cancellations, and helpers spending more time than they expected. The outcome to investigate is whether students can arrange this kind of help with clear expectations and dependable availability, at a cost in time that both sides consider acceptable, subject to trust needs that vary with the risk of the task, helpers' limited and variable free time, help being exchanged mostly as favours rather than fees, and an existing free channel (WhatsApp) that everyone already uses.

### What changed

Before the interviews we assumed that a significant group of students would offer help as favours (B3) or for small fees (B5) and would be willing to use an app to arrange it. The simulations fit the favours and did not support the fees: helpers received only reimbursement or a thank-you (I1-M13; I2-M23, I2-M25), helped mainly out of reciprocity (I2-M9, I2-M11), and WhatsApp stayed because everyone is already there (I1-M17). Vague scope also appeared: a few boxes became a couple of hours (I2-M17, I2-M19). Our paraphrases worked best when they drew corrections (I2-M12 -> I2-M13, I2-M24 -> I2-M25), and the neutral exception question I2-M16 exposed that mismatch. Some answers may reflect our design: the university profile and reviews (I1-M9) followed our hypothetical question I1-M8 and a prompt describing our platform, I2-M3 repeated the task examples from our prompt, and the scope mismatch was seeded by our own rule 11. Each persona is also one invented person, and P2 noted we heard mostly the helper's side (I2-M27). Our highest-risk unresolved assumption is that students would accept fees or move away from WhatsApp; we will test it with a short survey of real FEUP students and by observing real student WhatsApp groups.

### Next real elicitation step

| Question / assumption to validate | Person, document, or observation | Owner | Target date |
|---|---|---|---|
| Do students accept or offer fees, or only favours, and in which situations? (F-I12-01, F-I3-01, B3, B5) | Short survey of real FEUP students on what they gave and received the last time they helped or were helped | Daniel Marques | Fri 13 Nov 2026 |
| Do students want to use an app instead of messaging groups? (F-I12-05, B2, B4) | Observation of real student WhatsApp groups (with permission) and interviews asking what works and what does not | Alef Keuffer | Fri 20 Nov 2026 |
| How often do tasks turn out different from what was agreed, and how often do helpers cancel or decline? (F-I12-02, F-I12-03) | Interviews with 3-5 real students about the last task that did not go as agreed | João Cordeiro | Fri 20 Nov 2026 |
| What makes students trust someone they do not know, for which tasks, and is anything paid? (F-I12-04, F-I3-01, F-I3-04) | Interviews with 3-5 real students who rent away from home about the last time they accepted or offered help to a stranger | Pedro Monteiro | Fri 20 Nov 2026 |
| Do students outside our simulations (frequent requesters with few friends nearby, recent movers, helpers of strangers) experience the problem differently? (F-I12-06) | Interviews with real students from these groups, and with AEFEUP as a representative | Nádia Silva | Fri 27 Nov 2026 |
| Which findings are confirmed or rejected after real elicitation (a correction rejects a finding and gets a new ID)? (F-I12-01, F-I12-02, F-I12-03, F-I12-04, F-I12-05, F-I12-06, F-I3-01, F-I3-02, F-I3-03, F-I3-04, F-I3-05) | Review of all real evidence collected, updating the findings logs of Interviews 1 and 2 and of [Interview 3](04-interviews/s3-tiago/05-synthesis.md) | All five members | Fri 4 Dec 2026 |

## Interview 3 (Tiago)

Findings, a revised problem statement and next steps from the third interview are in [Tiago's synthesis](04-interviews/s3-tiago/05-synthesis.md).
