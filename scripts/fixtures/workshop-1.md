<!-- A frozen test copy of the workshop wiki page at commit 365e89f, for scripts/test-report-items.py. Not a source of record: the workshop record lives only on the wiki. -->

# Workshop 1 - Requirements Elicitation

Simulated elicitation workshop for our project, following the Requirements Elicitation Simulation Workshop lab guide (Gil Gonçalves & Jorge Melegati). Fellow students from other groups play our stakeholders. The people playing the stakeholders are real students, but they are still playing a role (except the generic student, who answers as themselves), so findings are candidates until validated.

<a id="workshop-scope"></a>

## Scope

### Focus

How a student who needs help with an everyday task and a peer who could help **agree on the task**: what it involves, when it happens, what happens if plans change, and what (if anything) is given in return.

**Why this focus:** it covers our three most connected findings, vague scope (F-I12-02), availability and cancellations (F-I12-03) and favours vs. fees (F-I12-01), and the core of the [revised problem statement](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/11-requirements-elicitation/05-synthesis.md) ("mismatched expectations … scope, timing or availability are not clear"). Trust (F-I12-04) appears only as far as it affects agreeing a task.

### Objective

Understand whether and how students currently agree everyday tasks with peers, what goes wrong (scope, timing, cancellations, exchange), and which needs and constraints any solution would have to respect.

### In scope

- Finding help or a task.
- Describing the task.
- Agreeing time, place and effort.
- Changes and cancellations.
- What is given in return (favour, reimbursement, fee).
- How the task is closed.

### Out of scope (exclusions)

- UI and screen design.
- Payment processing and pricing models.
- Technical identity verification.
- Marketing and adoption strategy.
- Legal liability and insurance.
- Tasks outside everyday errands (for example, tutoring).

### Expected outcome

A classified list of candidate goals, requirements, rules, assumptions, conflicts, open questions, requested solutions and out-of-scope items about agreeing a task, plus evidence for or against B1, B3 and B5, each with a validation status (confirmed / corrected / rejected / open) given by the stakeholders.

    ## Stakeholders

    ### Selected

| Stakeholder | Relevance / knowledge | Interest / influence | Why include them |
|---|---|---|---|
| Student seeking help | Starts every agreement; knows what goes wrong when a request is unclear or the helper drops out | High interest: the task has to get done. High influence: no requests, no agreements | Main source of needs about what must be agreed and how fast |
| Student providing help | Decides whether to accept; knows the time, travel and effort a task really takes (F-I12-02, F-I12-03) | High interest: their own time is at stake. High influence: can decline or cancel | Brings the constraints the seeker doesn't see, and the likely conflicts with the seeker |
| FEUP student association (AEFEUP) | Sees student life across courses and years, beyond one person's experience | Medium interest, medium influence: could promote or object to an initiative among students | Gives the community view: who is responsible when something goes wrong, and paid tasks vs. voluntary peer help |
| FEUP student (generic) | Takes part as themselves, without the role of seeking or providing help | High interest: a potential user either way. High influence: their everyday habits decide whether the problem exists | The seeker and provider roles assume students need help and peers offer it (B1, B3, B5). The generic student's answers can confirm or contradict that |

Participants play their stakeholder from their own experience as FEUP students where they can, rather than inventing a persona. The generic student plays no role at all.

## Roles

### Team

| Role | Responsibility | Member |
|---|---|---|
| Facilitator | Opens the workshop, keeps to the agenda, makes sure every stakeholder contributes | Pedro |
| Requirements analyst | Asks follow-up and probing questions, classifies findings | Alef |
| Recorder | Writes the elicitation record as the workshop runs | Nádia & Daniel |
| Observer (optional) | Keeps the observer's record: what worked, what was missed, and anything the recorders didn't capture | João |

## Agenda and questions

The agenda and questions for the workshop on 6 Nov 2026. The session was planned for 35 minutes and started at about 09:30.

### Agenda

| Time | Block | Goal |
|---|---|---|
| 00:00 – 00:03 (3 min) | Opening | Present objective, scope, roles, agenda, ground rules, and how findings are recorded |
| 00:03 – 00:11 (8 min) | Block 1: Agreeing on Task Scope & Timing | Understand what info both sides need before agreeing, how details are set, and where misunderstandings happen |
| 00:11 – 00:19 (8 min) | Block 2: Handling Cancellations & Exceptions | Understand what happens when plans change, tasks turn out different, or someone cancels |
| 00:19 – 00:27 (8 min) | Block 3: Compensation & Favours | Understand how favours, reimbursements, or payments are discussed and settled |
| 00:27 – 00:33 (6 min) | Validation | Read back each finding with its classification; stakeholders confirm, correct, or reject |
| 00:33 – 00:35 (2 min) | Wrap-up | Missed topics, closing remarks, and thanks |

### Ground rules

- Stay in role (the generic student answers as themselves).
- Separate facts from assumptions.
- Do not invent policies.
- Explore needs before solutions.
- Record disagreements neutrally.
- Do not force agreement when information or authority is missing.
- Every stakeholder contributes.

### Questions

#### Block 1: Agreeing on Task Scope & Timing (8 min)

**FEUP student (generic):**
- Think of the last time you needed something done that you couldn't easily do alone. What was it, and what did you do?
- Have you ever done something for another student? How did it come about?
- Have you ever needed help, for example with groceries?
- Can you recall a time in the last 3 months when you needed or gave help? If not, have you heard of someone who did?

**Student seeking help (Seeker):**
- When you ask for help with a task, what details do you put in your first message, and what do you leave out?
- What do people usually ask you before they agree to help?
- Where and how do you ask for help (e.g., Craigslist, house moving)?
- Is there a way to increase trust?

**Student providing help (Provider):**
- Tell us about a time when a task turned out much bigger or longer than what was described. What happened?
- What goes through your mind when someone asks you to help with something?
- How do you help, what's the usual workflow (e.g., pet sitting, travel)?

**AEFEUP:**
- From what you see at FEUP, what kinds of everyday tasks cause the most confusion or misunderstandings between students?
- Is there friction in mutual help, and is there a way to do tasks faster?

#### Block 2: Handling Cancellations & Exceptions (8 min)

**FEUP student (generic):**
- Has a plan with another student ever fallen through? What happened?
- Have you ever had to back out of something you'd agreed to do for someone? How did you handle it?

**Student seeking help (Seeker):**
- Have you ever experienced a situation where an agreed arrangement changed unexpectedly? Can you tell us about it?
- How much advance notice do you expect if someone can't make it?

**Student providing help (Provider):**
- What usually makes you decline or cancel a task you previously agreed to do?
- Have you ever encountered unexpected difficulties when helping someone (e.g., no elevator, heavy furniture)? What happened?

**AEFEUP:**
- What happens when an informal arrangement between students goes badly wrong (e.g., damaged property or someone gets hurt)? Do students turn to AEFEUP or anyone at FEUP?

#### Block 3: Compensation & Favours (8 min)

**FEUP student (generic):**
- When someone does something for you, what, if anything, happens afterwards? Has money ever come up?
- Have you ever not asked for help because of what you'd owe in return?

**Student seeking help (Seeker):**
- Can you describe how you and the other person usually agree on what, if anything, is exchanged in return?
- For tasks where the helper buys something for you (like groceries), how do you agree on costs and pay them back?

**Student providing help (Provider):**
- What makes an arrangement feel fair to you?
- Have you ever had an awkward moment about money, reimbursement, or favours after helping someone?
- Would you feel comfortable being reviewed by the people you help?

**AEFEUP:**
- What is AEFEUP's view on students paying each other for small tasks versus keeping it as voluntary peer help?

#### Validation (6 min)

Read back each finding with its classification. Stakeholders confirm, correct or reject it.

#### Wrap-up (2 min)

Ask whether any topic was missed, then close and thank the stakeholders.

## Elicitation record

- **Date:** 06/11/2026

### R1

- **Stakeholder:** FEUP Student
- **Origin:** Real
- **Classification:** Finding Help
- **Recorded by:** Nádia Silva

Students often rely on friends and personal networks to find help, as finding available people can be difficult.

### R2

- **Stakeholder:** FEUP Student
- **Origin:** Real
- **Classification:** Transportation
- **Recorded by:** Nádia Silva

Students living in areas with limited public transportation may struggle to commute to FEUP. Connecting students from nearby areas could provide alternative transportation options.

### R3

- **Stakeholder:** FEUP Student
- **Origin:** Real
- **Classification:** Service Discovery
- **Recorded by:** Nádia Silva

Students offering services, such as private tutoring, may struggle to promote them and reach potential clients.

### R4

- **Stakeholder:** Student Seeking Help
- **Origin:** Role-played
- **Classification:** Trust & Safety
- **Recorded by:** Nádia Silva

Finding reliable people is particularly important for tasks involving homes or personal belongings, due to concerns about damage, theft and safety.

### R5

- **Stakeholder:** Student Seeking Help
- **Origin:** Role-played
- **Classification:** Reputation System
- **Recorded by:** Nádia Silva

Reviews, ratings and task history could help students assess the reliability of potential helpers.

### R6

- **Stakeholder:** Student Seeking Help
- **Origin:** Role-played
- **Classification:** Compensation
- **Recorded by:** Nádia Silva

Two compensation models were suggested: direct monetary payments and a points-based system where students earn points by helping others.

### R7

- **Stakeholder:** Student Seeking Help
- **Origin:** Role-played
- **Classification:** Payment Protection
- **Recorded by:** Nádia Silva

Payments could be released only after task completion and confirmation from the seeker. Negative feedback could trigger a report for moderation.

### R8

- **Stakeholder:** Student Providing Help
- **Origin:** Role-played
- **Classification:** Safety & Moderation
- **Recorded by:** Nádia Silva

Filters should prevent illegal or inappropriate activities from being requested or offered. Moderation could be handled by members of the FEUP community.


### R9

- **Stakeholder:** Student Providing Help
- **Origin:** Role-played
- **Classification:** Usability & Priorities
- **Recorded by:** Daniel Marques

Since the platform is primarily aimed at students seeking help, requesting help should be prioritised over offering help. This would better reflect the products' main purpose and make its intended use clearer to users.

### R10

- **Stakeholder:** Student Providing Help
- **Origin:** Role-played
- **Classification:** Reputation System
- **Recorded by:** Daniel Marques

Reviews and ratings should apply to both students offering help and students requesting it, allowing both parties to assess each other's reliability and behaviour. However, a rating system may be more appropriate when monetary compensation is involved, as evaluating informal or voluntary acts of help could feel less comfortable for students.

### R11

- **Stakeholder:** AEFEUP
- **Origin:** Role-played
- **Classification:** Community & Accessibility
- **Recorded by:** Daniel Marques

Students joining FEUP later or coming from abroad may struggle to build connections and find help. The stakeholder showed interest in the platform as a way to make existing support initiatives more accessible.

### R12

- **Stakeholder:** AEFEUP
- **Origin:** Role-played
- **Classification:** Compensation
- **Recorded by:** Daniel Marques

Voluntary peer help encourages solidarity, while monetary compensation may motivate students to offer more time-consuming or specialised services. 


### Observer's record

- **Recorded by:** João

My live notes are timed from the session start at 09:30; times are approximate, and the session ran a few minutes past its planned 35.

- **Overall, good.** Stakeholders had time to think before answering, which gave more considered answers.
- **~09:41, generic student.** We opened with "have you ever needed help?", using groceries as an example. A more open question, without the example, might have let them pick their own.
- **~09:43, AEFEUP.** "Is there friction in mutual help, and is there a way to do tasks faster?" combined two questions; we could have asked what "friction" and "faster" meant to them.
- **~09:44, seeker.** We gave Craigslist and house moving as examples of where and how to ask for help.
- **~09:45.** A stakeholder asked whether "any type of help" counts (a dog, plants), so the scope could have been clearer in the opening.
- **~09:46, provider.** We gave pet sitting and travel as examples. Around this point we had introduced the topic to all four stakeholders, which took about half the session.
- **~09:46, good.** "How do you help, what's the usual workflow?" was an open question about the current process.
- **~09:53, seeker.** Safety and high price came up; these would have been worth exploring further, including with the provider.
- **~09:55, AEFEUP.** They shared a useful story of joining a platform and getting no confirmation for two months, told from personal experience rather than as the association. The seeker was then asked "is there a way to increase trust?".
- **~10:00, provider.** Asked how they would show their availability, Alef replied "that's what we want to know", handing the question back (good), then suggested two options. Alef also linked the other stakeholders' trust concern and asked the provider "would you feel comfortable?" (good cross-linking). The provider accepted reviews when paid, not for favours; asking why would be a good follow-up.
- **~10:02, seeker.** Suggested reviews, payment only after a good review, and a ticket or credit system for people who have built up favours. These are solution ideas, and payments are outside our scope.
- **~10:03, AEFEUP.** Mentioned moderation and tutoring; tutoring is outside our scope.
- **~10:07, good.** We read a summary back and the stakeholders agreed with it. Time was short, so it didn't cover every topic.
- **Provider, overall.** Concluded that answering requests for help matters more than advertising availability, and wants to review the people they help too.


## Candidate findings and validation


| ID | Type | Statement | Source (record #) | Validation status | Read-back evidence |
|---|---|---|---|---|---|
| W-01 | Assumption | Students often find help through friends and personal networks, and finding someone available is hard. Asked to recall a recent time they needed or gave help, the students struggled, which questions B1 and B3 | R1; Alef's broad commentary | Confirmed |  |
| W-02 | Requirement | For tasks in someone's home or with their belongings, the seeker needs to be able to judge whether a helper is reliable (damage, theft, safety). "Safety" was not probed | R4; Obs ~09:53 | Confirmed |  |
| W-03 | Requested solution | Reviews, ratings and task history, for both helpers and seekers, to assess reliability. Need behind it: W-02 | R5, R10; Obs ~10:00 | Confirmed |  |
| W-04 | Open question | Should help given as a favour be rated? The seeker wants ratings to judge helpers' reliability (R5); the provider accepts ratings but finds them more fitting for paid help and less comfortable for favours (R10), and in the session accepted reviews when paid, not for favours. It becomes a conflict only if seekers also want favour-helpers rated, which nobody asked; nor did anyone ask the provider why | R5, R10; Obs ~10:00 | Confirmed |  |
| W-05 | Open question | Should help be a favour, paid, or earned as points? AEFEUP: voluntary help builds solidarity, while money may draw people into longer or specialised tasks (B3, B5) | R6, R12; Obs ~10:02 | Confirmed |  |
| W-06 | Requested solution | Release payment only after the task is done and the seeker confirms it; negative feedback triggers a report. Payment processing is out of scope | R7; Obs ~10:02 | Confirmed |  |
| W-07 | Requested solution | Filters against illegal or inappropriate requests and offers, moderated by FEUP community members | R8; Obs ~10:03 | Confirmed |  |
| W-08 | Requested solution | Give requesting help priority over advertising availability | R9; Obs, provider overall | Confirmed |  |
| W-09 | Open question | How would a helper show when they are available? The provider asked us; the observer's record doesn't record their own answer | Obs ~10:00 | Open (not covered in the read-back) |  |
| W-10 | Open question | The seeker raised high price as a concern; what counts as "high price", and how does the provider see it? | Obs ~09:53 | Open (not covered in the read-back) |  |
| W-11 | Open question | Which tasks count as everyday help (pets, plants)? A stakeholder asked during the session | Obs ~09:45 | Open (not covered in the read-back) |  |
| W-12 | Open question | How do students currently agree a task's scope and timing, and what happens on a cancellation? No record answers it | Absent from R1–R12; noted on review of the record | Open (not covered in the read-back) |  |
| W-13 | Out of scope | Transport to FEUP for students in areas with little public transport | R2 | Confirmed |  |
| W-14 | Out of scope | Promoting tutoring services (tutoring is excluded in the scope) | R3; Obs ~10:03 | Confirmed |  |
| W-15 | Open question | Students who join FEUP late or come from abroad may struggle to build connections and find help; AEFEUP is interested in making existing support initiatives easier to reach. Do these students need help more often than others (B1)? Bears on the groups F-I12-06 says we haven't covered | R11 | Open (not covered in the read-back) |  |
| W-16 | Open question | AEFEUP, speaking from personal experience rather than for the association, once joined a platform and heard nothing back for two months. How long will a student wait for a reply, from the platform or from a peer, before giving up (B2)? | Obs ~09:55 | Open (not covered in the read-back) |  |

## Reflection

### Group reflection

Giving each stakeholder group time to think before answering, and linking one stakeholder's concern to another, worked well: it surfaced our clearest open question, whether help given as a favour should be rated (W-04), and showed that students struggle to recall recent help, which questions B1 and B3 (W-01). With 35 minutes and four stakeholders, the introductions took longer than planned, so cancellations and favours vs. fees got less time than we wanted. The conversation also moved naturally towards solutions (ratings, points, moderation), which we recorded as requested solutions so we can explore the needs behind them. The stakeholders confirmed our end-of-session summary, although with the time left it could not cover every topic; next time we would ask open questions first and give examples only when a stakeholder needs one, explore vague words (safety, high price, friction, faster) on the spot, ask what problem a proposed solution solves and steer out-of-scope topics back to the focus, and keep the opening short so the validation can cover every topic.

### Individual reflection

#### Alef

I really liked that I allowed the groups to think and discuss while I went to the next group to make the prompt. I think this worked like asking AI for high reasoning effort, we let them think for a while before getting the answer. Other groups asked the questions in real time which favors a more dynamic flow, but I feel like it forces the person to give an answer right away without much time to think.

I would've liked to maybe integrate everyone into a group conversation after the initial individual group discussions. Some stakeholders would naturally be able to communicate their concerns to others, for example, the students seeking help with their concerns of trust and suggesting reviewing and rating their peers, while the students providing help could oppose on the idea of being rated when not given anything in exchange. This would be more dynamic. However we had limited time (35 minutes) and I liked the way we structured the session.

#### Nádia

I think the workshop went well overall. We were able to validate some of our assumptions with the stakeholders and identify concerns we had not considered before, such as moderation and whether favours should be rated. However, I think we could have managed the time better by giving stakeholders less time to reflect before answering. Although it is important to allow them to provide a coherent and complete answer, we may have given them more time than necessary. In a future session, we should also promote a more open discussion between the stakeholders, while asking more follow-up questions to explore their needs in greater depth.

#### João (observer)

Watching the session, what worked best was when we turned a question back to the stakeholders or linked their concerns: when the provider asked how they would show availability, Alef answered “that’s what we want to know”, and putting the seeker’s trust worries to the provider showed they accept reviews when paid but not for favours.

What I’d change is how we asked. We often gave an example first (groceries, Craigslist, pet sitting), which shaped the answers, and words like “safety” and “high price” came up without us exploring them. The introductions also took about half the time, so the wrap-up was rushed.

#### Daniel

The overall workshop went well. We were able to confirm some of our initial assumptions, such as users primarily posting requests for help that other users would then answer. Initially, we had envisioned the platform working in both directions, allowing users to both ask for and offer help. We also identified new requirements that we had not previously considered, such as user ratings and moderation.

I think we could have managed our time better. The time available forced us to improvise during certain parts of the workshop, which may have prevented us from gathering more information and exploring some topics in greater depth. With better time management, we could have asked more follow-up questions and had more meaningful discussions with each stakeholder group.

#### Pedro (facilitator)

As facilitator, my main focus was keeping everyone engaged and moving through our agenda within the 35-minute limit. Giving each stakeholder group dedicated time to think worked well to get everyone contributing meaningfully, and coordinating the handoffs with Alef kept the discussion moving between groups.

However, our approach to the questions didn't work as planned. Instead of following structured topic blocks together, we went to each stakeholder individually and tried to ask all of our prepared questions for that group. This consumed far too much time, and with only 35 minutes, we simply couldn't get through all the questions or explore topics in depth. Next time, I would prioritize a much shorter list of essential questions per stakeholder and enforce stricter time limits per round so we don't run out of time.
