# System Vision and System Context

> **Status:** This file is the Pohl skills' working model of the **system vision** and **system context**, used to keep skill drafts inside the **system boundary**. The group has not reviewed it; the group's GitHub Wiki is the team's own view.

This document defines the **system vision** and **system context** for the UPorto peer-help platform following Klaus Pohl, *Requirements Engineering* (2010), Chapters 4–6, and [ADR-0006](../adr/0006-pohl-skills-work-on-the-issues.md). Terms follow [GLOSSARY.md](../../GLOSSARY.md).

Every item below cites its source (`docs/11-requirements-elicitation/00-ids.md`, GitHub issues, workshop decisions, or repository ADRs) and carries one epistemic marker:
- **`evidence`** — supported by a cited stakeholder record, workshop decision, course/project artefact, or committed document.
- **`assumption`** — assumed by the team or derived from simulated interviews (`I1`–`I3`), not yet confirmed with real stakeholders.
- **`open decision`** — unsettled boundary placement, relevance, or property awaiting stakeholder or team decision.

---

## 1. System Vision (§4.1)

Enrolled UPorto students — including newcomers and international students without established local networks — develop a stronger sense of community by helping each other reciprocally with practical everyday tasks, both asking for and offering help with clear expectations and timely responses, instead of relying solely on closed personal friend circles, unindexed messaging groups, or transactional services.

- **Verifiability once the platform exists:** Measurable by checking whether enrolled UPorto students participate reciprocally (both requesting and offering everyday help, including with peers outside their prior friend circle), arrange tasks with clear expectations and timely responses, and report an increased sense of belonging in the UPorto student community.
- **Status:** `evidence` — grounded in Alef's workshop decision (2026-12-04), `#54 G-001`, `#42 G-003`, `#20 G-004`, `#15 G-005`, `#141 G-006`, `R11`, `R12`, `W-01`, `W-02`, `W-15`, `W-16`.

---

## 2. System Boundary (§5.1–§5.2)

The **system boundary** separates what belongs to the platform (changeable during development) from what belongs to the **system context** (unchangeable, treated as given).

### 2.1 Inside the system (changeable during development)

- **Help request lifecycle:** Creating, publishing, updating, and withdrawing a help request with required task details (what the task is, when it happens, expected duration, and everyday-help category), and displaying excluded-task rules during creation (`#29 REQ-SYS-002`, `#23 REQ-SYS-011`, `#118 REQ-SYS-021`, `#119 REQ-SYS-022`, `GLOSSARY.md`) — `evidence`.
- **Offer and response lifecycle:** Submitting an offer on an open help request, notifying the `Student providing help` of what happened to their offer, and notifying the `Student seeking help` when nobody has replied in time (`#10 REQ-SYS-001`, `#58 REQ-SYS-004`, `W-16`, `GLOSSARY.md`) — `evidence`.
- **Change and cancellation handling:** Asking the `Student providing help` to confirm again when an accepted help request changes, notifying the other side straight away on a cancellation, and reopening the help request when the `Student providing help` cancels (`#59 REQ-SYS-005`, `#110 REQ-SYS-019`, `#111 REQ-SYS-020`, `#108 SCN-007`) — `evidence`.
- **Discovery and filtering:** Allowing a `Student` to filter open help requests by everyday-help category and optional newcomer status, and displaying an optional newcomer badge (`#73 REQ-SYS-013`, `#74 REQ-SYS-014`, `#120 REQ-SYS-023`, `W-15`) — `evidence`.
- **Peer reliability information:** Displaying peer task history, ratings, and reviews where applicable so a `Student` can judge peer reliability before committing (`#147 G-007`, `#17 REQ-SYS-015`, `#35 REQ-SYS-016`, `W-02`, `W-03`) — `evidence`.
- **Community safety and moderation workflow:** Preventing publication of prohibited or illegal help requests and offers, allowing any `Student` to flag inappropriate or out-of-category content, and routing reports to designated `community moderator`s (`#148 G-008`, `#37 REQ-SYS-017`, `#38 REQ-SYS-018`, `#121 REQ-SYS-024`, `R8`, `W-07`) — `evidence`.
- **UPorto enrolment access control:** Restricting participation strictly to people currently enrolled at UPorto, authenticated through UPorto single sign-on, and revoking access once enrolment ends (`#114 REQ-STK-011`, `#115 REQ-QLT-001`, `#196 REQ-SYS-025`, `#54 G-001`) — `evidence`.
- **Student-association support links:** Displaying a dedicated section linking every `Student` to active support initiatives of UPorto student associations, such as `FEUP student association (AEFEUP)` (`#24 REQ-SYS-012`, `R11`, `W-15`) — `evidence`.

### 2.2 Outside the system — in the system context (unchangeable, treated as given)

- **Physical execution of everyday tasks:** Carrying boxes, shopping for groceries, pet sitting, or any other real-world work performed by a `Student providing help` (`01-context.md`, `06-workshop/01-scope.md`) — `evidence`.
- **Students' actual availability and intrinsic willingness to contribute:** Academic timetables, assignment deadlines, personal commitments, travel distance, and a `Student`'s personal decision to help peers and build community ties (`F-I12-03`, `R1`, `W-01`, workshop decision 2026-12-04) — `evidence`.
- **UPorto enrolment status and institutional identity rules:** Who is currently enrolled at UPorto, when enrolment starts or ends, and UPorto's institutional identity policies controlled by `UPorto administration` (`#115 REQ-QLT-001`, `GLOSSARY.md` **Constraint**) — `evidence`.
- **Existing informal communication channels:** Student WhatsApp groups, Discord servers (such as L.EIC), Facebook groups, and personal friend networks (`F-I12-05`, `F-I3-02`, `R1`, `06-workshop/02-stakeholders.md`) — `evidence`.
- **Student-association support programmes:** The design, funding, and operation of UPorto student associations' own student support initiatives, such as those of `FEUP student association (AEFEUP)` (`R11`, `#24 REQ-SYS-012`) — `evidence`.
- **Applicable laws and UPorto community standards:** Portuguese/EU law and UPorto academic integrity rules that define what activities are illegal or constitute academic misconduct (`#148 G-008`, `R8`, `W-07`) — `evidence`.
- **Local service providers:** Commercial providers of moving, delivery, or pet-sitting services operating independently in Porto (`02-stakeholders.md`, `06-workshop/02-stakeholders.md`) — `evidence`.

### 2.3 Key sources, sinks, and system interfaces (§5.2, p. 66)

- **Human–machine interface (students):** Each `Student` (acting situationally as `Student seeking help` or `Student providing help` on any given help request) acts as both a source (help requests, offers, cancellations, flags, reviews) and a sink (open requests, notifications, peer reliability history, student-association support links) (`#54 G-001`, `#42 G-003`, `#15 G-005`, workshop decision 2026-12-04) — `evidence`.
- **Human–machine interface (moderation):** `community moderator` acts as a sink for flagged items and a source of moderation decisions (`#38 REQ-SYS-018`, `R8`, `W-07`) — `evidence`.
- **Institutional enrolment interface:** External interface to UPorto single sign-on, operated by `UPorto administration`, through which every user authenticates and which is the source of current enrolment status (`#196 REQ-SYS-025`, `#115 REQ-QLT-001`, `GLOSSARY.md` **Constraint**) — `evidence`. The integration protocol and revocation timing stay open in Section 3.
- **External information link sink:** Outbound links to active support initiatives of UPorto student associations, such as `FEUP student association (AEFEUP)` (`#24 REQ-SYS-012`, `R11`) — `evidence`.

---

## 3. System/Context Grey Zone (§5.2)

The following aspects have not yet been firmly placed inside or outside the **system boundary**. Writing skills must pause and confirm before assuming placement for any item below (`docs/grilling/2026-12-04-system-context-and-wiki.md`, Decision 9).

- **Fostering reciprocal participation (community norms vs platform mechanisms):** Each `Student` should ideally participate reciprocally (both asking for and offering help, avoiding one-sided taking or gig-marketplace behaviour), but it is undecided whether reciprocity is fostered purely through community norms outside the platform or supported inside the platform through gentle visibility, nudges, or contribution balance indicators (workshop decision 2026-12-04, `R12`, `W-05`, `F-I3-01`) — `open decision`. *Settled by:* stakeholder decision on whether platform-level reciprocity mechanisms help community balance or make peer help feel transactional.
- **Informal peer coordination vs structured offer acceptance:** How much of agreeing task details (exact address, logistics, final time window) and accepting an offer is formally recorded and confirmed by the platform (as drafted in `#133` and `#141 G-006`) versus left to informal peer-to-peer coordination outside the platform once two peers connect (`docs/grilling/2026-12-04-system-context-and-wiki.md`, Problem statement; workshop decision 2026-12-04; `W-12`, `F-I12-02`, `F-I3-05`) — `open decision`. *Settled by:* stakeholder decision on whether formal in-platform agreement records prevent mismatched expectations without turning community help into a rigid booking flow.
- **In-platform messaging vs handoff to existing channels:** Whether the platform provides direct messaging between the `Student seeking help` and the `Student providing help` to clarify task details, or hands off contact details so peers coordinate in WhatsApp or another external channel (`F-I12-05`, `06-workshop/02-stakeholders.md`, `W-12`) — `open decision`. *Settled by:* stakeholder preference and privacy/safety assessment (`W-02`).
- **Compensation, favours, and points/credits:** Whether the platform remains strictly for unpaid reciprocal favours (aligned with the community-building vision and avoiding gig-marketplace dynamics) or also records reimbursements, small fees, or a points/credits system (workshop decision 2026-12-04, `W-05`, `R6`, `R12`, `F-I12-01`, `F-I3-01`; note `#53 G-002` and `#66`–`#70`, `#116`–`#117` are currently `status:rejected`, and payment processing was excluded in `06-workshop/01-scope.md`) — `open decision`. *Settled by:* real FEUP student survey on favours vs fees (`05-synthesis.md`, Daniel Marques) and alignment with the community vision.
- **Rating unpaid favours:** Whether ratings and reviews apply to voluntary reciprocal help or only to compensated tasks, given that a `Student providing help` in the workshop found being rated for unpaid favours uncomfortable (`W-04`, `R5`, `R10`, `Obs ~10:00`, `#35 REQ-SYS-016`) — `open decision`. *Settled by:* follow-up with students on how to build trust without making favours feel transactional.
- **Formal task-completion confirmation:** Whether the `Student seeking help` formally confirms task completion inside the platform (`#67 REQ-STK-005`, `#71 REQ-SYS-010`, `W-06`, `R7`), which was originally motivated by releasing payment (`W-06`) and may or may not fit informal reciprocal help — `open decision`. *Settled by:* decision on compensation (`W-05`), reciprocity tracking, and task-history accuracy (`#17 REQ-SYS-015`).
- **Availability declaration:** Whether a `Student` maintains recurring or ad-hoc availability inside the platform (`#33 REQ-SYS-003`, `#60 REQ-SYS-006`, `W-09`) or simply responds to posted help requests (`R9`, `W-08` prioritising requesting help over advertising availability) — `open decision`. *Settled by:* follow-up on how students prefer to indicate availability (`W-09`).
- **Enrolment verification protocol and revocation timing:** The verification mechanism is settled: every user authenticates exclusively via UPorto single sign-on, and the platform stores or verifies no local passwords (`#196 REQ-SYS-025`, `docs/grilling/2026-12-04-uporto-signin-and-password-requirements.md` decisions 1 and 5) — `evidence`. Still open: whether the integration uses SAML 2.0 / Shibboleth (`wayf.up.pt`) or OIDC, and how soon access stops after enrolment ends (`#115 REQ-QLT-001`) — `open decision`. *Settled by:* consultation with UPorto institutional IT and team decision.
- **Borderline everyday-help task categories:** Exact eligibility of borderline requests such as pet care, plant watering, or quick campus-information help (`W-11`, `Obs ~09:45`, `F-I3-03`, `#20 G-004`, `#21 REQ-STK-006`) — `open decision`. *Settled by:* stakeholder agreement on the published eligible/excluded task list.
- **Moderation governance and off-platform escalation:** Flagging and routing reports is inside (`#38 REQ-SYS-018`), but who appoints `community moderator`s, what sanctions they may apply, and how severe safety incidents are escalated outside the platform remain undecided (`R8`, `W-07`, `06-workshop/02-stakeholders.md`) — `open decision`. *Settled by:* discussion with UPorto student associations (such as `FEUP student association (AEFEUP)`) and stakeholders.

---

## 4. Context Boundary (§5.1, §5.3)

The **context boundary** separates the **system context** (aspects relevant to defining, understanding, and interpreting the platform's requirements) from the **irrelevant environment** (aspects that do not affect the platform's requirements).

- **Inclusion criterion:** An aspect belongs inside the **system context** if it affects at least one goal, scenario, or requirement of the platform (Pohl Hint 5-2, p. 70), or constrains what information the platform stores, who participates, how students interact with it, what external systems it integrates with or competes against, or how the team develops and validates its requirements (`ADR-0003`, `ADR-0006`, `#54 G-001`) — `evidence`.

---

## 5. Context/Irrelevant-Environment Grey Zone (§5.3)

The following identified aspects have an unclear impact on the platform's requirements and are tracked here until their relevance is settled:

- **GDPR and Portuguese data-protection details:** Data privacy laws are likely relevant because the platform stores student identities, help requests, and peer reviews, but exact legal obligations (retention periods, deletion rights, anonymisation) have not yet been elicited (team note; `#17 REQ-SYS-015`, `#115 REQ-QLT-001`) — `open decision`.
- **Legal liability, insurance, and tax/labour rules for peer tasks:** Excluded from the workshop focus (`06-workshop/01-scope.md`), and may remain irrelevant if help stays strictly informal unpaid favours, but would become relevant if monetary compensation (`W-05`) or high-risk home tasks (`W-02`) create liability obligations — `open decision`.
- **UPorto academic calendar and exam periods:** Semester starts, exam weeks, and holidays may drive demand spikes (e.g., newcomer arrivals, `F-I3-04`, `W-15`) and drops in student availability (`F-I12-03`), though no requirement currently depends on the calendar — `open decision`.
- **Campus-adjacent public transport limitations:** Commuting transport to FEUP was excluded (`R2`, `W-13`), but travel distance and public-transport effort still affect whether a `Student providing help` accepts a local errand (`F-I12-03`) — `open decision`.
- **Differences between UPorto faculties:** Participation covers students of every UPorto faculty (`#115 REQ-QLT-001`, `#196 REQ-SYS-025`), and students already interact with peers from other faculties (e.g., FLUP in `I3-22`), but campuses, timetables, and student associations differ between faculties; whether any requirement depends on a student's faculty is undecided — `open decision`.
- **Local service provider pricing:** Commercial alternatives (moving, grocery delivery, pet sitting) set a price reference (`02-stakeholders.md`, `06-workshop/02-stakeholders.md`, `W-10`), which is relevant only if paid peer help (`W-05`) is re-admitted — `open decision`.

---

## 6. Irrelevant Environment — Illustrative (§5.3)

> **Non-exhaustive note (Pohl §5.3, p. 70):** Because the irrelevant environment is the rest of the universe, this list is **illustrative and non-exhaustive**. Items are recorded here so their relevance can be re-checked if new platform functionality is added (Hint 5-2, p. 70).

- **Academic tutoring and private lessons:** Excluded from the platform's focus on everyday practical errands (`06-workshop/01-scope.md`, `R3`, `W-14`) — `evidence`.
- **Daily commuting and carpooling to FEUP:** Helping students commute from areas with limited public transport was judged outside the platform (`R2`, `W-13`) — `evidence`.
- **FEUP administrative counter hours and academic grading procedures:** Bureaucratic office hours and grade-appeal rules caused problems in `I3` but cannot be solved by peer errands (`F-I3-03`, `I3-6`, `I3-16`) — `assumption` *(simulated interview `I3`)*.
- **Payment gateway internals, banking infrastructure, and pricing algorithms:** Payment processing and pricing models are excluded (`06-workshop/01-scope.md`, `W-06`) — `evidence`.
- **Marketing, promotion, and adoption campaigns:** Excluded from the requirements focus (`06-workshop/01-scope.md`) — `evidence`.
- **Long-term student housing search and rental contracts:** Finding a semester room is outside everyday practical tasks (`F-I3-02`, `I3-18`, `I3-20`) — `assumption` *(simulated interview `I3`)*.

---

## 7. Four Context Facets (§6.1–§6.2)

Each facet below is organized by the project's three aspect categories (**People / stakeholder roles**, **Systems / processes**, **Documents / artefacts**) and captures Pohl's three analytical aspect types: **requirement sources** (§6.2.1), **context objects** (§6.2.2), and **properties and relationships of context objects** (§6.2.3).

### 7.1 Subject Facet

Objects and events the platform must store or process information about, and constraints on representing that information (§6.2, p. 77).

#### People / stakeholder roles
- **`Student`** — Primary requirement source and context object: represented in the platform as an enrolled community member who participates reciprocally — acting situationally as `Student seeking help` (author of a help request) and as `Student providing help` (author of an offer) across different requests — with properties including UPorto enrolment status, optional newcomer status, optional availability, and peer task/feedback history (workshop decision 2026-12-04, `02-stakeholders.md`, `GLOSSARY.md`, `#115 REQ-QLT-001`, `#120 REQ-SYS-023`, `#60 REQ-SYS-006`, `#17 REQ-SYS-015`) — `evidence`.
- **`FEUP student (generic)`** — Elicitation-time requirement source providing unbiased evidence on whether everyday tasks and peer help occur in practice (`02-stakeholders.md`, `06-workshop/02-stakeholders.md`, `GLOSSARY.md`, `R1`) — `evidence`.
- **`community moderator`** — Requirement source and context object for moderation workflows: reviews flagged items and records moderation outcomes (`R8`, `W-07`, `#38 REQ-SYS-018`) — `evidence`.
- **`FEUP student association (AEFEUP)`** — Requirement source for community standards and support-initiative information; the platform links to support initiatives of UPorto student associations generally, with AEFEUP as the elicited example (`02-stakeholders.md`, `R11`, `R12`, `#24 REQ-SYS-012`) — `evidence`.

#### Systems / processes (context objects, properties, and relationships)
- **Everyday task (context object):** Physical errand performed by a peer. Key properties: task description, everyday-help category, expected date/time window, estimated duration, risk level (low-risk errand vs home/belongings access), and eligibility status (`F-I12-02`, `F-I12-04`, `W-02`, `W-11`, `#29 REQ-SYS-002`, `#23 REQ-SYS-011`) — `evidence`.
- **Help request (context object):** Posted request representing an everyday task. Key properties: lifecycle state (open, accepted, withdrawn, cancelled/reopened, completed), category tag, and creation/response timestamps. Relationship: created by a `Student` acting as `Student seeking help`; receives zero or more `Offer`s (`GLOSSARY.md`, `#10 REQ-SYS-001`, `#111 REQ-SYS-020`, `#71 REQ-SYS-010`) — `evidence`.
- **Offer (context object):** Commitment proposal from a `Student` acting as `Student providing help` for a specific `Help request`. Key properties: offer status (pending, accepted, declined) and re-confirmation state when request details change. Relationship: links one `Student providing help` to one `Help request` (`GLOSSARY.md`, `#58 REQ-SYS-004`, `#59 REQ-SYS-005`) — `evidence`.
- **Peer reliability record (context object):** Completed task history, ratings, and reviews linked to a `Student`. Property: visibility before commitment (`#17 REQ-SYS-015`, `#35 REQ-SYS-016`, `W-03`; whether ratings apply to unpaid favours is tracked in Section 3 under `W-04`) — `evidence`.
- **Moderation report (context object):** Flag submitted by an authenticated `Student` against a help request, offer, or review. Key properties: target item, reason (inappropriate/illegal or outside everyday-help eligibility), and review state. Relationship: routed to a `community moderator` (`#38 REQ-SYS-018`, `#121 REQ-SYS-024`, `W-07`) — `evidence`.
- **Student-association support initiative (context object):** Active student-support programme maintained by a UPorto student association, such as `FEUP student association (AEFEUP)`, and linked on the platform (`#24 REQ-SYS-012`, `R11`, `W-15`) — `evidence`.

#### Documents / artefacts
- **`GLOSSARY.md`:** Canonical terminology defining project concepts (`Help request`, `Offer`, `Cancellation`, `Availability (of a student)`) and forbidden synonyms (`GLOSSARY.md`) — `evidence`.
- **Excluded-task and appropriateness rules:** Rules defining eligible everyday tasks vs prohibited content (illegal services, academic misconduct, tutoring, commuting) (`06-workshop/01-scope.md`, `W-07`, `W-13`, `W-14`, `#118 REQ-SYS-021`, `#148 G-008`) — `evidence`.
- **Data-protection and privacy constraints (GDPR):** Constraints on what personal data (student identity, location/home details, reviews) may be stored, shown, or retained (`team assumption`, pending legal/stakeholder verification) — `assumption`.

---

### 7.2 Usage Facet

People and systems using the platform, their characteristics, usage goals, workflows, and interaction modes (§6.2, p. 77).

#### People / stakeholder roles
- **`Student`** — Primary using stakeholder participating reciprocally in both situational roles: as `Student seeking help` (including newcomers and international students living away from family without established local networks, `F-I12-06`, `F-I3-04`, `R11`, `W-15`, `#22 REQ-STK-007`) and as `Student providing help` (navigating variable academic availability, travel distance, and effort, `F-I12-03`, `R9`, `R10`, `W-08`, `W-09`) (workshop decision 2026-12-04, `02-stakeholders.md`) — `evidence`.
- **`FEUP student (generic)`** — Elicitation-time stakeholder role used to explore everyday habits without assuming seeking or providing (`02-stakeholders.md`, `06-workshop/02-stakeholders.md`, `R1`, `W-01`) — `evidence`.
- **`community moderator`** — Using stakeholder who reviews flagged content and enforces appropriateness rules (`R8`, `W-07`, `#38 REQ-SYS-018`) — `evidence`.
- **`FEUP student association (AEFEUP)`** — Community stakeholder interested in strengthening student solidarity and connecting newcomers to support initiatives (`06-workshop/02-stakeholders.md`, `R11`, `R12`, `#24 REQ-SYS-012`) — `evidence`.

#### Systems / processes (context objects, properties, and relationships)
- **Reciprocal community participation ethos (usage property):** Each `Student` is expected to participate on both sides over time — giving and receiving help — to build community solidarity and avoid one-sided free-riding or gig-marketplace dynamics (workshop decision 2026-12-04, `R12`, `F-I3-01`) — `evidence`.
- **Current informal help process (predecessor process):** Students currently ask friends directly or post in WhatsApp groups and Discord channels; open posts get buried, reposting feels like spamming, and details are negotiated ad hoc in private messages (`F-I12-05`, `F-I3-02`, `R1`, `W-01`, `06-workshop/02-stakeholders.md`) — `evidence`.
- **Request-first usage workflow (desired process):** Requesting help is prioritised over advertising availability (`R9`, `W-08`): a `Student seeking help` posts a help request → available peers acting as `Student providing help` discover and make offers → both sides align on details and handle any changes or cancellations (`#54 G-001`, `#42 G-003`, `#141 G-006`, `#43 SCN-001`, `#30 SCN-008`, `#108 SCN-007`) — `evidence`.
- **Trust-sensitivity property:** Willingness to interact with an unfamiliar peer depends heavily on task risk — low-risk errands are acceptable, whereas tasks involving a student's home or personal belongings require confidence in peer reliability (`F-I12-04`, `R4`, `W-02`, `#147 G-007`) — `evidence`.
- **Responsiveness and low-hassle properties:** Students abandon platforms that give no timely feedback (`W-16`, `Obs ~09:55`, `#9 REQ-STK-001`) and avoid small exchanges when coordination hassle or missed meetings outweigh the value (`F-I3-05`) — `evidence` *(for `W-16`; `F-I3-05` is simulated)*.
- **Misuse pattern (hostile actor):** A hostile actor could accept help requests and cancel at the last minute to disrupt a `Student seeking help` (`#158 SCN-009`), or post illegal/inappropriate requests (`#39 SCN-006`, `R8`) — `evidence`.
- **Commercial alternative services (context object):** `Local service provider`s offer paid moving, grocery delivery, and pet-sitting services that students compare against peer help (`02-stakeholders.md`, `06-workshop/02-stakeholders.md`) — `evidence`.

#### Documents / artefacts
- **Elicitation records and syntheses:** `docs/11-requirements-elicitation/05-synthesis.md`, `04-interviews/s3-tiago/05-synthesis.md`, `06-workshop/05-elicitation-record.md`, and `06-workshop/06-findings.md` — `evidence`.
- **Goals and scenarios (GitHub issues):** Open goals (`#54 G-001`, `#42 G-003`, `#20 G-004`, `#15 G-005`, `#141 G-006`, `#147 G-007`, `#148 G-008`) and scenarios (`#43 SCN-001`, `#25 SCN-004`, `#18 SCN-005`, `#39 SCN-006`, `#108 SCN-007`, `#30 SCN-008`, `#158 SCN-009`) — `evidence`.

---

### 7.3 IT System Facet

Operational and technical environment in which the platform is deployed, including existing/parallel systems, hardware/software platforms, networks, and IT policies (§6.2, p. 77).

#### People / stakeholder roles
- **`UPorto administration`** — Authority operating institutional student-enrolment records and the UPorto single sign-on service through which every user authenticates, which constrains how enrolment-only access (`#115 REQ-QLT-001`) is verified (`#196 REQ-SYS-025`, `GLOSSARY.md` **Constraint**) — `evidence`.

#### Systems / processes (context objects, properties, and relationships)
- **Existing student messaging systems (competing/parallel systems):** WhatsApp (year groups, apartment groups, direct messages), Discord (e.g., L.EIC server), and Facebook groups (`F-I12-05`, `F-I3-02`, `F-I3-05`, `06-workshop/02-stakeholders.md`). Key property: ubiquitous adoption ("everyone is already there", `I1-M17`), creating high switching friction if the platform adds unnecessary steps — `evidence`.
- **UPorto enrolment and authentication infrastructure (existing system):** UPorto single sign-on (Shibboleth / SAML 2.0 via `wayf.up.pt`) and the university's enrolment records (e.g., SIGARRA) holding authoritative enrolment status (`#196 REQ-SYS-025`, `#115 REQ-QLT-001`, `GLOSSARY.md` **Constraint**). Relationship: every user authenticates through it; the integration protocol and revocation timing remain open in Section 3 — `evidence`.
- **Student-association web/support portals (existing external system):** External channels hosting active student-association support initiatives (such as AEFEUP's) linked from the platform (`#24 REQ-SYS-012`, `R11`) — `evidence`.
- **Student end-user devices and networks (operational platform):** Students' personal smartphones and laptops connected over UPorto campus Wi-Fi and mobile data networks (`team assumption`, not yet formally elicited) — `assumption`.

#### Documents / artefacts
- **UPorto IT and authentication integration policies:** Technical and institutional rules governing access to UPorto single sign-on or enrolment verification APIs (`team assumption`, not yet obtained from `UPorto administration`) — `open decision`.

---

### 7.4 Development Facet

Influences and constraints on the development process — process guidelines, tools, quality assurance methods, and course or organisational rules (§6.2, p. 78).

#### People / stakeholder roles
- **`Course instructor`** — FEUP MESW0002 teaching staff member who defines course milestones, deliverables (including the GitHub Wiki), and grading criteria (`ADR-0003`) — `evidence`.
- **`Responsible stakeholder`** — The five Group 6 team members (Alef Keuffer, Daniel Marques, João Cordeiro, Nádia Silva, Pedro Monteiro) who elicit, author, review, and maintain all requirements artefacts (`GLOSSARY.md`, `05-synthesis.md`) — `evidence`.

#### Systems / processes (context objects, properties, and relationships)
- **GitHub Issues and templates (requirements repository):** Goals, scenarios, and requirements (`REQ-STK`, `REQ-SYS`, `REQ-QLT`) are authored as GitHub issues using `.github/ISSUE_TEMPLATE/goal.yaml`, `scenario.yaml`, and `requirement.yaml` (`ADR-0006`). Relationship: templates control format; Pohl controls quality (`ADR-0003`, `ADR-0006`) — `evidence`.
- **Group GitHub Wiki and Pohl working model:** The group maintains its own GitHub Wiki directly as the team's own view; the Pohl skills' system context working model lives separately in the repository at `docs/pohl/system-context.md` and is not synced to the Wiki (second amendment to `ADR-0006`, `docs/grilling/2026-12-04-scope-system-context-to-pohl.md` Decisions 1–4) — `evidence`.
- **AI-assisted Pohl skills and quality-check workflow:** Repository skills under `.claude/skills/` (`write-system-context`, `write-goal`, `decompose-goal`, `write-scenario`, `elaborate-scenarios`, `check-artefact`, `ask-pohl`) read Pohl's book transcription through `docs/references/pohl-2010/map.md` and run automated traceability/elicitation checks (`scripts/trace.sh`, `scripts/check-elicitation.py`, `.claude/skills/check-traceability/check-links.py`) (`ADR-0006`) — `evidence`.
- **Validation constraint (simulated vs real elicitation):** Interviews 1–3 (`I1`–`I3`) were conducted with AI-simulated personas rather than real FEUP students, so beliefs `B1`–`B5` remain unvalidated assumptions until the planned real-student survey, interviews, and channel observations are completed (`05-synthesis.md`, `04-interviews/s3-tiago/05-synthesis.md`) — `evidence`.

#### Documents / artefacts
- **Klaus Pohl, *Requirements Engineering* (2010):** First-principles reference read via `docs/references/pohl-2010/map.md` and local gitignored transcription `docs/books/pohl-2010-md/` (`ADR-0003`, `ADR-0006`) — `evidence`.
- **Architecture Decision Records (`docs/adr/0003`–`0006`):** Binding project decisions on Pohl governance, issue-based artefacts, and the Pohl skills' system context working model at `docs/pohl/system-context.md` (`docs/adr/`) — `evidence`.
- **Traceability ID scheme (`docs/11-requirements-elicitation/00-ids.md`):** Stable ID conventions (`B<n>`, `F-I<n>-<kk>`, `R<n>`, `W-<kk>`, `G-<NNN>`, `SCN-<NNN>`, `REQ-<T>-<NNN>`) (`00-ids.md`) — `evidence`.
- **Grilling records (`docs/grilling/2026-11-26-pohl-requirements-skills.md`, `2026-12-04-system-context-and-wiki.md`, `2026-12-04-scope-system-context-to-pohl.md`):** Recorded design decisions for Pohl skills and the system context working model — `evidence`.
- **Issue templates (`.github/ISSUE_TEMPLATE/`):** Course-aligned formats for goals, scenarios, and requirements (`ADR-0003`, `ADR-0006`) — `evidence`.
