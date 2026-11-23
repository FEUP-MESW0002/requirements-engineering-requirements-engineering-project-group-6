# Requirements

## Stakeholder requirements

```{stk} Seeker and helper need to know what a task involves and when before committing
:id: REQ-STK-302
:issue: 28
:status: proposed
:area: availability
:refines: G-300
:comes_from: W-12, F-I12-02

Before a helper commits to a task, the seeker and the helper need to know what the task is, when it happens and roughly how long it takes.

**Rationale.** When the scope is vague, both sides lose time or the task turns out different from what was agreed ({need}`F-I12-02`).

**Acceptance criteria.**
- Seekers and helpers we interview confirm that knowing what, when and how long before committing is what they need to avoid mismatched tasks.
- {need}`W-12` is answered by the interviews on tasks that didn't go as agreed.
```

```{stk} A request needs to reach helpers who are free when the task happens
:id: REQ-STK-303
:issue: 31
:status: proposed
:area: availability
:refines: G-300
:comes_from: W-09, F-I12-03

A student who asks for help needs the request to reach helpers who are actually free at the time the task happens.

**Rationale.** Whether a helper can say yes depends on their free time ({need}`F-I12-03`); a request seen by people who are never free at that time waits for nothing.

**Acceptance criteria.**
- Seekers we interview confirm that reaching helpers who are free at the time matters to them.
- Helpers we interview say whether, and how, they would show when they are available ({need}`W-09`).
```

## System requirements

```{sys} A help request shall state what the task is, when it happens and how long it is expected to take
:id: REQ-SYS-302
:issue: 29
:status: proposed
:priority: medium
:area: availability
:derives_from: REQ-STK-302
:comes_from: W-12, F-I12-02

The system shall require every help request to include a description of the task, a date or time window and an estimated duration, and shall show all three to a helper before they can accept it.

**Acceptance criteria.**
- A request that lacks a description, a date or time window, or an estimated duration cannot be posted.
- A helper cannot accept a request without having been shown all three.
```

```{sys} A helper may mark when they are available, and requests shall be shown first to helpers free at that time
:id: REQ-SYS-303
:issue: 33
:status: proposed
:priority: low
:area: availability
:derives_from: REQ-STK-303
:comes_from: W-09, F-I12-03, W-08

When a help request is posted, the system shall show it first to helpers whose marked available times cover the request's time window, and then to all other helpers.

**Acceptance criteria.**
- A helper who has not marked any times still sees every request.
- A request whose time window is covered by a helper's marked times is shown to that helper before helpers whose times don't cover it.
```
