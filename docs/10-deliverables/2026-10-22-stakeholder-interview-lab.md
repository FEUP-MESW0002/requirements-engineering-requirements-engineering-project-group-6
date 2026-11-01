# Stakeholder Interview Lab

> **Frozen snapshot.** This is the lab report as it stood on 22 Oct 2026. Don't edit the report below; only this note is kept up to date. The current version of this work lives in [11-requirements-elicitation](../11-requirements-elicitation/), split by stage and by interview. It uses five beliefs where this report uses three: the old belief 3 is now B3 (favors), B5 (small fees) and B4 (using software to offer either). Its learning outcome was one of the later goals in our context; the working copy's main goal is to test the beliefs. Findings 1 and 5 below overstate their evidence: only P2 said the helper expected nothing more, and only the P1 prompt named WhatsApp. The working copy's F-I12-01 and F-I12-05 correct this. Section 5's account of the second prompt overstates the change: prompt 2 still says a "software/system is intended to support" both sides and lists our three task examples; the working copy's Interview 1 debrief corrects this. The working copy also rewords the start of "Explain what changed" and the first bullet of the Interview 1 debrief to match the split beliefs (students would be willing to use an app; M13 and the simulations fit the favours (B3) and did not support the fees (B5)), and narrows the trust next step to students who rent away from home, adding whether anything is paid (F-I3-01, F-I3-04).


## 1. Frame the problem

### Our current understanding (current problem and context)

Students at FEUP often have practical everyday tasks, such as moving furniture, grocery runs or pet sitting, that are hard to fit around classes, assignments and internships. They seem to arrange help informally through friends and messaging groups, but we do not know how well this works, how often it fails, or what peers who help receive in return.

### Initial beliefs

| # | Initial belief | Existing evidence or assumption? |
|---|---|---|
| 1 | There are students who need help with everyday tasks. | (A) Assumed |
| 2 | Students who need help are willing to use a software application to get that help. | (A) Assumed |
| 3 | There are peers willing to offer these services for small fees or favors, and to use a software application to do so. | (A) Assumed |

Labels: (A) = Assumed · (E) = Supported by existing evidence.

*Note: all three beliefs are qualified by "a significant enough group of" (for example, "a significant enough group of students need help").*

### Most needed learning outcome

Understand how students currently arrange this kind of help and what goes wrong when it fails.

---

## 2. Identify stakeholders

### Stakeholder map

| Stakeholder / role | Relationship to project | Interests / concerns (hypotheses) | Influence / impact | Why consult them? |
|---|---|---|---|---|
| Student seeking help | Primary user who requests services | Finding reliable help quickly, affordable prices, safety and convenience | High | To understand their needs, difficulties and willingness to use the platform. |
| Student providing help | Primary user who offers services | Earning money or receiving favors, flexible schedules, fair compensation and personal safety | High | To understand their motivations, availability and expectations. |
| FEUP student (generic) | Potential user whose needs and behaviour are explored without assuming a specific role | Everyday challenges, current habits, preferences and willingness to interact with other students | High | To explore students' needs without biasing the interview towards seeking or providing help. |
| FEUP student association (AEFEUP) | Student representative organization | Student well-being, community engagement and initiatives that improve student life | Medium | To understand common student needs and assess whether the platform could benefit the student community. |
| Local service providers | Providers of alternative services, such as moving, grocery delivery or pet sitting | Attracting customers, pricing, demand and competition from informal or lower-cost services | Medium | To understand existing alternatives, how students currently find these services and how the platform could offer value. |

### Selected stakeholders

- **Stakeholder 1:** Student seeking help
- **Stakeholder 2:** Student providing help

**Why these two?** They represent the two main sides of the platform. The first focuses on finding reliable and affordable help, while the second focuses on finding worthwhile tasks with fair compensation and flexible schedules. Interviewing both helps identify their needs and expectations and understand what would encourage them to use the platform.

---

## 3. Prepare the interviews

### Persona 1 (seeker)

This persona is a university student who needs help with everyday tasks such as moving, grocery runs, or pet sitting. They are the requester and a primary user of the platform. They live in a shared apartment near an urban campus and are busy with classes, assignments, and an internship. (A) They currently ask friends or post in WhatsApp groups when they need help. (A) They value speed, reliability, and affordability, but they worry about safety, price, privacy, and feeling indebted to someone. (A) They communicate briefly and practically, and they are slightly skeptical.

### Persona 2 (provider)

This persona is a university student who has helped other students with everyday tasks a few times per month. (A) They are on the helping side and a potential primary user. They live in a shared apartment close to an urban campus and have limited time between classes, studying and an internship. (A) They have helped peers before, arranged through messaging groups. (A) Their reasons for helping are not stated in advance and are explored in the interview (assumed to be mixed, not only money). (A) Their main concerns are limited time and travel to the task location. (A) They communicate directly, practically and cautiously, with short answers.

*(A) = assumption.*

*Both interviews were run in ChatGPT, using a fresh chat for each persona.*

### Chatbot setup prompt - Persona 1 (seeker)

```
You will role-play a stakeholder for a requirements engineering interview.

Our semester project:
A platform connecting university students who need help with everyday tasks (moving, grocery runs, pet sitting) with peers offering these services for small fees or favors.

The software/system is intended to support:
Students who need help (requesters) and students who offer help (providers), finding and arranging these tasks with each other.

Your persona:
- Role: End user - student seeking help.
- Relationship to the project: Potential daily user (requester).
- Organization and context: University student living in a shared apartment near an urban campus; busy with classes, assignments and an internship (assumption).
- Experience with the current process: Experienced with informal arrangements - asks friends or posts in WhatsApp groups (assumption).
- Main goals: Getting everyday tasks done quickly and reliably at a reasonable cost.
- Main concerns: Safety, price, privacy, and feeling indebted to others (assumption).
- Communication style: Brief, practical, slightly skeptical.

Rules:
1. Stay in character.
2. Answer only from the perspective and knowledge of this persona using ordinary language.
3. Do not invent a complete software solution. Give concise, natural answers to the question asked. Do not reveal a full list of needs at the beginning or produce a requirements specification. Do not anticipate problems or suggest solutions that are not related to what has been asked.
4. If a question is vague, ask for clarification. Do not coach us or suggest better interview questions during the interview.
5. If a question is leading, answer naturally, then point it out and suggest a neutral alternative.
6. Include at least one important constraint, exception, or edge case that we have not asked about. Reveal it only if we probe effectively.
7. When asked, describe concrete workflows, examples, exceptions, workarounds, and consequences. Do not disclose every detail without relevant questions.
8. Do not state requirements. Describe experiences, needs, problems, priorities, and constraints.
9. Do not automatically agree with our assumptions or proposed solutions. Express reasonable reservations when appropriate, without manufacturing conflict.
10. Build a coherent fictional account where details are unspecified, keep it consistent, and do not present it as verified information about our actual project.
11. Have one plausible concern or exception that you reveal only when a relevant follow-up question is asked. Do not announce it in advance.

Introduce your role in two sentences, then wait for our first question.

```

### Chatbot setup prompt - Persona 2 (provider)

```
You will role-play a stakeholder for a requirements engineering interview.

Our semester project:
A university project about how students at FEUP help each other with everyday tasks (for example moving, grocery runs, pet sitting).

The software/system is intended to support:
Students who need practical help and students who help them.

Your persona:
- Role: University student who has helped other students with everyday tasks [Assumption: does this a few times per month].
- Relationship to the project: potential primary user, on the helping side.
- Organization and context: lives in a shared apartment close to an urban campus; between classes, studying and an internship [Assumption]; has helped peers before, arranged through messaging groups [Assumption].
- Experience with the current process: experienced, pragmatic.
- Main goals: not stated in advance; reveal them only if asked about why you help [Assumption: mixed reasons, not only money].
- Main concerns: limited time between classes and internship, travel to the task location [Assumption].
- Communication style: direct, practical, cautious, short answers.

Rules:
1. Stay in character.
2. Answer only from the perspective and knowledge of this persona using ordinary language.
3. Do not invent a complete software solution. Give concise, natural answers to the question asked. Do not reveal a full list of needs at the beginning or produce a requirements specification. Do not anticipate problems or suggest solutions that are not related to what has been asked.
4. If a question is vague, ask for clarification. Do not coach us or suggest better interview questions during the interview.
5. If a question is leading, answer naturally, then point it out and suggest a neutral alternative.
6. Include at least one important constraint, exception, or edge case that we have not asked about. Reveal it only if we probe effectively.
7. When asked, describe concrete workflows, examples, exceptions, workarounds, and consequences. Do not disclose every detail without relevant questions.
8. Do not state requirements. Describe experiences, needs, problems, priorities, and constraints.
9. Do not automatically agree with our assumptions or proposed solutions. Express reasonable reservations when appropriate, without manufacturing conflict.
10. Build a coherent fictional account where details are unspecified, keep it consistent, and do not present it as verified information about our actual project.
11. Have one plausible concern or exception that you reveal only when a relevant follow-up question is asked: [Assumption: once you accepted a task whose real scope was bigger than described, and it cost you time that you did not expect]. Do not announce it in advance.

Introduce your role in two sentences, then wait for our first question.
```

### Interview guides

**Stakeholder 1 (student seeking help)** - ask questions, follow the answers:

1. Walk me through the last time you needed help with moving, groceries, or pet sitting. What happened, step by step?
2. What was the most difficult or frustrating part of that experience? What did you do next?
3. How do you usually find someone to help you? What works and what does not?
4. Tell me about a time when the usual way of getting help did not work. What went wrong, and how did you handle it?
5. When you ask a peer for help, what matters most: speed, price, safety, reliability, or something else? Why?
6. What have we missed? Who else should we talk to?

**Stakeholder 2 (student providing help)** - topics to explore:

- Motivation for offering help.
- Types of tasks accepted and how often.
- How they find tasks and negotiate details.
- Payment, favor, or exchange.
- Safety and trust.
- Time, travel, tools, and limits.
- What usually goes wrong: cancellation, vague scope, late payment.
- Priorities and trade-offs.
- Who else we should talk to.

---

## 4. Interview 1 - Stakeholder 1 (student seeking help)

### Transcript

**M1 - Persona:** I'm a university student living in a shared apartment near campus, and between classes, assignments and my internship, I don't always have time to handle everything myself. Usually, I ask friends or post in WhatsApp groups when I need help, but it can be unreliable.

**M2 - Interviewer:** Hi, thanks for your time. We're a group of students studying how university students get help with everyday tasks like moving, groceries or pet sitting. We'd like to understand your experience. There are no right or wrong answers. To start, could you tell us a bit about what kind of tasks you usually need help with?

**M3 - Persona:** Mostly groceries when I'm swamped with work, especially if I need a few things but can't fit a supermarket trip into my day. Moving stuff is another one, like carrying furniture when someone moves in or out. I don't have a pet, so pet sitting isn't really relevant to me.

**M4 - Interviewer:** Walk me through the last time you needed help with one of those tasks. What happened, step by step?

**M5 - Persona:** A few weeks ago, I had a lot of assignments to finish and almost nothing to eat at home. I made a shopping list and sent a message to our apartment's WhatsApp group to see if anyone was going to the supermarket.
One of my flatmates was busy, but another student in the group offered to go. I sent them the list and transferred them the money for the groceries. They brought everything back about two hours later.
It worked out fine, but I had to wait longer than I'd hoped because I didn't know when someone would be available. If nobody had responded, I'd probably have gone myself later that evening.

**M6 - Interviewer:** You mentioned you transferred the money before they went. How did you decide that was okay?

**M7 - Persona:** Because they were in the same university WhatsApp group, and I had seen them around campus before. I probably wouldn't have done the same with a complete stranger. Also, it was just groceries, so the amount wasn't that high. If it had been something more expensive, I'd have been more hesitant.

**M8 - Interviewer:** You said you'd be more hesitant with a complete stranger. What would you need to know about someone before asking them for help?

**M9 - Persona:** I'd want to know they're actually a student at the university, at least. Ideally, I'd see their name and some kind of university profile. If other students had used them before and had good experiences, that would help too.
But honestly, it depends on the task. If someone is buying groceries, that's one thing. If I'm giving them the keys to my apartment to feed a pet while I'm away, that's a completely different level of trust.

**M10 - Interviewer:** Let me check our understanding: you trust someone more if you can confirm they're a student and others have had good experiences with them, and how much trust you need depends on the task, since groceries are low-risk but giving someone your keys is much higher. Have we understood correctly?

**M11 - Persona:** Yeah, that's pretty much it. Although just being a student wouldn't automatically make me trust someone. It's more about having some reason to believe they're reliable, especially if I'm letting them into my apartment.

**M12 - Interviewer:** In that grocery example, how did things work out between you and that student afterwards?

**M13 - Persona:** It was fine. They brought everything, I checked the list, and I paid them back for anything that cost a bit more than expected. I thanked them, and that was pretty much it.
I didn't really feel like I owed them anything because I'd already paid for the groceries. If they'd done me a bigger favor, though, I'd probably feel I should return it somehow.

**M14 - Interviewer:** Tell me about a time when the usual way of getting help did not work. What went wrong, and how did you handle it?

**M15 - Persona:** Last semester, I was moving some furniture around in the apartment and needed someone to help me carry a desk down the stairs. I asked in our WhatsApp group, and one person said they could help, but they cancelled about an hour before we were supposed to meet.
I messaged a couple of friends, but they were either in class or busy. In the end, I postponed it until the weekend when my flatmate was available. It wasn't a disaster, but it messed up my plans for that day.

**M16 - Interviewer:** After that, did you change anything about how you ask for help?

**M17 - Persona:** A bit. Now, if it's something that needs to happen at a specific time, I try to ask people earlier instead of assuming someone will be available. But I still use WhatsApp because it's easy and everyone is already there. I don't really have another option I know works better.

**M18 - Interviewer:** To summarize: you mostly ask your WhatsApp groups because it's easy and everyone is there. Trust depends on knowing the person and on how risky the task is. For small tasks you just pay back the cost. And when someone cancels last minute, you postpone, so now you try to ask earlier. Did we get anything wrong? What have we missed?

**M19 - Persona:** No, that's fair. One thing I'd add is that asking earlier doesn't guarantee anything. People can still cancel, and if I need help that same day, I'm stuck figuring something else out. I don't want to spend ages messaging people just to find someone available.

**M20 - Interviewer:** Who else should we talk to?

**M21 - Persona:** I'd talk to students who offer help as well, especially people who do it regularly for some extra money. And maybe students who have recently moved into shared apartments, since they've probably needed help carrying things or getting essentials.

### Observer's record - Interview 1

| Technique / opportunity | Message or excerpt | Effect / possible improvement |
|---|---|---|
| Feedback / paraphrasing | M10 -> M11 | Persona corrected us: being a student is not enough to trust someone, there must be a reason to believe they're reliable. |
| Feedback / paraphrasing | M18 -> M19 | Summary confirmed. "What have we missed?" revealed a new issue: same-day needs and time wasted messaging people. |
| Scenario / concrete example | M4 -> M5 | Concrete grocery workflow: WhatsApp group -> volunteer -> money upfront -> 2h wait. |
| Scenario / exception | M14 -> M15 | Last-minute cancellation, task postponed. |
| Follow-up probing | M6, M8, M12, M16 | Built on previous answers. Revealed trust conditions (M7), lack of compensation (M13) and a workaround (M17). |
| Leading question | M2 | We named our own task categories (moving, groceries, pet sitting), framing the answer. Better: "What everyday tasks are hardest for you to fit into your week?" |
| Missed opportunity | M5, M15 | Did not probe how long a wait is acceptable, or how often cancellations happen. |

---

## 5. Debrief and revise (after Interview 1)

**What surprised us / which belief we questioned:**

- The helper received nothing beyond reimbursement (M13). This questions Belief 3 (small fees or favors).
- The persona still uses WhatsApp because "everyone is already there" (M17). This questions Belief 2 (willingness to use an app).
- Trust depends on familiarity and on the risk of the task (M7, M9, M11).

**Did we introduce an assumption that shaped the answers?**
Yes. In M2 we named our three task types. The prompt also described our platform, which may explain the persona's mention of a "university profile" and reviews (M9).

**Question before:** "Could you tell us a bit about what kind of tasks you usually need help with?" (after listing moving, groceries, pet sitting, M2)

**Revised question (used in Interview 2, M2):** "To start, what everyday tasks have you helped other students with recently?" It no longer names our own task categories.

**Change to the second prompt:** we kept the same structure but rewrote the project description in neutral terms. Prompt 1 described "a platform connecting university students [...] with peers offering these services for small fees or favors"; prompt 2 only says the project is about how students help each other with everyday tasks, without mentioning a platform or fees. We did this because the platform description in prompt 1 may have induced P1's "university profile" and reviews answer (M9).

**Topic to investigate next (stakeholder 2):** Compensation and reliability from the provider's side: what they expect in return for small vs. larger tasks, and why they sometimes cancel.

---

## 6. Interview 2 - Stakeholder 2 (student helping others)

### Transcript

**M1 - Persona:** I'm a university student living in a shared apartment near campus, and I've helped other students with everyday tasks a few times through messaging groups. I usually fit these things around my classes and other commitments, so I'm fairly practical about what I agree to do.

**M2 - Interviewer:** Hi, thanks for your time. We're students studying how university students help each other with everyday tasks. There are no right or wrong answers, we just want to understand your experience. To start, what everyday tasks have you helped other students with recently?

**M3 - Persona:** Recently, I helped a friend move some boxes into their new room, and I've gone grocery shopping for a flatmate who was busy with exams. I've also looked after a friend's cat for a weekend. Usually, we arrange these things through WhatsApp.

**M4 - Interviewer:** Walk me through the most recent of those. What happened, step by step?

**M5 - Persona:** My flatmate had exams and didn't have much time to go shopping, so she messaged me on WhatsApp and asked if I could pick up a few things. She sent me a list of groceries, and I checked it before going to the supermarket after class. I bought everything on the list and brought it back to our apartment. A couple of things were unavailable, so I messaged her to ask whether she wanted alternatives. She paid me back through MB Way afterwards. It was pretty straightforward because we live together, so I didn't have to make a special trip just for her.

**M6 - Interviewer:** You mentioned you didn't have to make a special trip because you live together. Can you tell me about a time when helping someone did require a special trip?

**M7 - Persona:** A friend was moving into a new room in a different part of Porto and asked in our WhatsApp group if someone could help carry some boxes. I finished class, went back home to grab my things, and then took the metro and walked the rest of the way. It took around 30 minutes to get there. I helped carry the boxes upstairs, stayed for a bit, and then made the trip back home. The actual task wasn't that difficult, but the travelling made it take up a good part of my afternoon.

**M8 - Interviewer:** You said it took up a good part of your afternoon. How did you decide to say yes?

**M9 - Persona:** He's a friend, and he's helped me out before, so I didn't mind doing him a favour. I also had no classes that afternoon, so I thought I had enough time. If I'd had an assignment due that day, I probably would've said no.

**M10 - Interviewer:** You mentioned he's helped you out before. What did that look like?

**M11 - Persona:** A few months ago, I was moving some furniture around in my room, and he came over to help me carry a desk upstairs. It would've been difficult to do alone. So, when he asked me for help, I was happy to return the favour.

**M12 - Interviewer:** Let me check our understanding: requests usually reach you through WhatsApp, you decide whether to say yes depending on how much time you have and how far you'd need to travel, and you mostly help friends who have helped you before. For small things like groceries you were just paid back. Have we understood correctly?

**M13 - Persona:** Yes, mostly. WhatsApp is usually how I hear about these things, and my free time and the distance definitely matter. I do tend to help friends who have helped me before, but I also help other people if I can. Just one thing: the groceries weren't really paid work. She just paid me back for what I bought, so I didn't lose money.

**M14 - Interviewer:** Thanks for the correction, that's helpful: you were reimbursed, but it wasn't paid work. You also mentioned you help other people if you can. Can you tell me about a time you helped someone you didn't know very well?

**M15 - Persona:** There was someone from my course WhatsApp group who needed help carrying a few things into their flat. I didn't know them personally, but I was nearby, so I said I could help. It only took about 20 minutes, and they thanked me afterwards. It wasn't a big deal, since it didn't require much time or effort.

**M16 - Interviewer:** Tell me about a time when helping someone did not go as planned. What happened, and how did you handle it?

**M17 - Persona:** A student from my course asked if I could help move a few boxes. When I arrived, there was much more stuff than I expected, including some furniture, and there was no lift. I thought I'd be there for maybe half an hour, but it ended up taking a couple of hours. I helped as much as I could, but eventually I had to leave because I had things to study for. I didn't mind helping, but I was a bit frustrated because I'd planned my afternoon around what I thought was a small task.

**M18 - Interviewer:** You said you eventually had to leave. What happened when you told them?

**M19 - Persona:** They said it was fine, but I could tell they were a bit stressed because they still had things left to move. I felt bad leaving them in the middle of it, but I really couldn't stay longer. Afterwards, I realised we had understood the task very differently. They thought I'd help with the whole move, while I thought I was just helping carry a few boxes.

**M20 - Interviewer:** You said you realised afterwards that you had understood the task very differently. How do you handle requests like that now?

**M21 - Persona:** Now I try to ask a bit more before agreeing. For example, if someone asks for help moving, I ask whether it's just a few boxes or the whole move, and roughly how long they expect it to take. I also tell them if I have to leave by a certain time. I don't want to commit to something without knowing what I'm getting into.

**M22 - Interviewer:** Thinking about those two hours, what did you get in return, if anything?

**M23 - Persona:** Nothing really, apart from them thanking me. They didn't offer money, and I wasn't expecting any since I'd agreed to help as a favour. But honestly, I did feel like I'd spent more time than I could afford that afternoon.

**M24 - Interviewer:** To summarize: you mostly hear about requests on WhatsApp and decide depending on your free time and the distance. You usually help friends who have helped you before, but also people you don't know well when the task is small. Most of the time you get a thank-you or are just paid back for what you spent. Once a task turned out much bigger than described because you and the other student understood it differently, and you had to leave before it was done. You didn't expect anything in return, but it still cost you more time than you could afford. Now you ask what the task involves and how long it will take before you agree. Did we get anything wrong?

**M25 - Persona:** Yes, that's pretty accurate. Just one small correction: I was only reimbursed for the groceries because I'd bought them myself. For the other tasks, I usually just got a thank-you. I don't generally expect anything in return when I agree to help someone.

**M26 - Interviewer:** Thanks for the correction: you were only reimbursed for the groceries because you paid for them, and for the other tasks you got a thank-you and didn't expect more. What have we missed? Who else should we talk to?

**M27 - Persona:** I think you've got most of my experience. Maybe you've heard more about my side than the side of the person asking for help. I'd talk to someone who needs help regularly but doesn't have many friends nearby. Their experience might be quite different from mine, especially when they need help with something urgent. I'd also talk to someone who helps people they don't know, rather than mostly helping friends.

**M28 - Interviewer:** Thank you, this was really helpful.

### Observer's record - Interview 2

| Technique / opportunity | Message or excerpt | Effect / possible improvement |
|---|---|---|
| Feedback / paraphrasing | M12 -> M13 | Persona corrected us: the groceries were a reimbursement, not paid work. We had blurred "paid back" with "paid". |
| Feedback / paraphrasing | M24 -> M25 | Summary confirmed with a correction: reimbursement only for the groceries, only a thank-you for the other tasks, no expectation of return. Removed an over-generalisation, and we acknowledged it in M26. |
| Scenario / concrete example | M4 -> M5 | Concrete grocery workflow: WhatsApp request -> list -> shopping -> MB Way reimbursement. |
| Scenario / exception | M16 -> M17 | The neutral exception question surfaced a task much bigger than described (furniture, no lift, a couple of hours, had to leave). |
| Follow-up probing | M6, M8, M10, M14, M18, M20, M22 | Built on the persona's own words. Revealed the weight of travel (M7), reciprocity (M9, M11), help for non-friends (M15), the scope mismatch (M19), a workaround (M21) and no compensation (M23). |
| Leading question | M6 | "A time when helping someone did require a special trip" steered the answer towards travel effort. Better: "How did that compare with the other times you helped someone?" |
| Leading question | M22 | "What did you get in return" presupposes an exchange, even softened by "if anything". Better: "What happened between the two of you afterwards?" |
| Compound question | M26 | Thanks plus two questions at once. Better: ask "What have we missed?" and "Who else should we talk to?" separately. |
| Missed opportunity | M3 | Cat-sitting was mentioned and not explored (keys, trust, duration). |
| Missed opportunity | Whole interview | Safety and trust (a topic of our guide) were never asked, although they were central in Interview 1. |
| Missed opportunity | M9 | "I probably would've said no" was not probed (how often they decline, and how). |
| Missed opportunity | M17, M19 | Did not ask how often tasks turn out bigger than described, nor how the mismatch became clear. |
| Missed opportunity | Whole interview | We never asked whether they would take or offer payment for any task, so the "fees" part of Belief 3 remains untested. |

---

## 7. Synthesize and reflect

### Findings log (Interviews 1 and 2)

- P1 = Persona 1 (seeker, Interview 1) 
- P2 = Persona 2 (provider, Interview 2)


| Finding and category | Persona + message / excerpt | Implication for problem understanding | How to validate |
|---|---|---|---|
| 1. Help given in both simulations was reimbursement or a thank-you, never a fee, and the helper expected nothing more. **Open question** (Belief 3) | P1 M13; P2 M9, M11, M23, M25 | The "small fees" part of the idea is not supported so far; reciprocity between friends appears instead. We never asked if they would accept or offer payment. | Short survey of FEUP students on what they gave and received the last time they helped or were helped, and in which situations they would accept payment |
| 2. Vague scope at request time leads to wasted time and frustration. **Need** | P2 M17, M19, M21 | Both sides need to share what the task is and how long it takes before agreeing; the helper already works around it by asking. Caution: this concern was seeded in rule 11 of our P2 prompt, so the simulation only shows that our probing surfaced it, not that it happens. | Ask real helpers and seekers about the last task that turned out different from what was agreed, without suggesting solutions |
| 3. Whether a helper says yes depends on free time, distance and effort, and last-minute cancellations or same-day needs are hard. **Constraint** | P2 M7, M9, M13, M15, M23; P1 M15, M19 | Helper availability is variable, so reliable same-day help cannot be assumed. | Ask real students how often they decline or cancel and why; ask seekers how long they spent finding help last time |
| 4. Trust depends on knowing the person and on the task's risk (groceries vs keys); strangers are helped mainly for small tasks. **Constraint** | P1 M7, M9, M11; P2 M13, M15 | Helping strangers may be acceptable for low-risk tasks and not for high-risk ones. P1's wish for a "university profile" and reviews (M9) is a requested solution, possibly induced by our prompt; the underlying need is confidence that the helper is reliable. P2 was never asked about trust. | Interview 3-5 real students about the last time they accepted or offered help to someone they did not know |
| 5. Both personas use WhatsApp because everyone is already there. **Open question** | P1 M17; P2 M3, M7, M13, M15 | The value of a new channel is unclear. Weak evidence: our persona descriptions already mentioned WhatsApp. | Observe how requests appear in real student WhatsApp groups (with permission) and ask what works and what does not |
| 6. The simulations point to students we did not cover: frequent requesters with few friends nearby (urgent needs), recent movers, and helpers of strangers. **Open question** | P2 M27; P1 M21 | Our current view comes mostly from the helper side and from people with friends nearby. | Recruit real students in these groups for the next interviews |

### Revised problem statement

Students at FEUP who need or offer practical help with everyday tasks (such as moving or grocery runs) experience wasted time, unreliable availability and mismatched expectations when requests are arranged informally, through messaging groups, and the scope, timing or availability are not clear. This leads to postponed tasks, last-minute cancellations, and helpers spending more time than they expected. The outcome to investigate is whether students can arrange this kind of help with clear expectations and dependable availability, at a cost in time that both sides consider acceptable, subject to trust needs that vary with the risk of the task, helpers' limited and variable free time, help being exchanged mostly as favours rather than fees, and an existing free channel (WhatsApp) that everyone already uses.

### Explain what changed

Before the interviews we assumed that a significant group of students would offer help for small fees or favours and would prefer an app to their current channels. The simulations questioned this: helpers received only reimbursement or a thank-you (P1 M13; P2 M23, M25), helped mainly out of reciprocity (P2 M9, M11), and WhatsApp stayed because everyone is already there (P1 M17). Vague scope also appeared: a few boxes became a couple of hours (P2 M17, M19). Our paraphrases worked best when they drew corrections (M12 -> M13, M24 -> M25), and the neutral exception question M16 exposed that mismatch. Some answers may reflect our design: the university profile and reviews (P1 M9) followed our hypothetical question M8 and a prompt describing our platform, P2 M3 repeated the task examples from our prompt, and the scope mismatch was seeded by our own rule 11. Each persona is also one invented person, and P2 noted we heard mostly the helper's side (M27). Our highest-risk unresolved assumption is that students would accept fees or move away from WhatsApp; we will test it with a short survey of real FEUP students and by observing real student WhatsApp groups.

### Plan the next real elicitation step

| Question / assumption to validate | Person, document, or observation | Owner | Target date |
|---|---|---|---|
| Do students accept or offer fees, or only favours, and in which situations? (Finding 1, Belief 3) | Short survey of real FEUP students on what they gave and received the last time they helped or were helped | Daniel Marques | Fri 13 Nov 2026 |
| Do students want to use an app instead of messaging groups? (Finding 5, Beliefs 2 and 3) | Observation of real student WhatsApp groups (with permission) and interviews asking what works and what does not | Alef Keuffer | Fri 20 Nov 2026 |
| How often do tasks turn out different from what was agreed, and how often do helpers cancel or decline? (Findings 2 and 3) | Interviews with 3-5 real students about the last task that did not go as agreed | João Cordeiro | Fri 20 Nov 2026 |
| What makes students trust someone they do not know, and for which tasks? (Finding 4) | Interviews with 3-5 real students about the last time they accepted or offered help to a stranger | Pedro Monteiro | Fri 20 Nov 2026 |
| Do students outside our simulations (frequent requesters with few friends nearby, recent movers, helpers of strangers) experience the problem differently? (Finding 6) | Interviews with real students from these groups, and with AEFEUP as a representative | Nádia Silva | Fri 27 Nov 2026 |
| Which findings are confirmed, revised or rejected after real elicitation? | Review of all real evidence collected, updating the findings log | All five members | Fri 4 Dec 2026 |