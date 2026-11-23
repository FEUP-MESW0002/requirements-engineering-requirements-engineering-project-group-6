# Scenarios

```{scn} A student gets help that fits her week
:id: SCN-304
:issue: 43
:status: proposed
:area: availability
:kind: main
:satisfies: G-300
:traces_to: REQ-STK-302, REQ-STK-303, REQ-SYS-302, REQ-SYS-303

Ana needs help carrying boxes to her new flat on Saturday morning. She posts what she needs, when, and roughly how long it will take. Helpers who said they are usually free on Saturday mornings see her request first. Rui is one of them: he sees exactly what the task involves before he accepts, and both get the same agreed details. If nobody had replied in time, Ana would have been told, and she could have widened her request instead of waiting without knowing.
```

```{scn} Seeker and helper agree a task's details before accepting
:id: SCN-302
:issue: 30
:status: proposed
:area: availability
:kind: main
:satisfies: REQ-STK-302
:traces_to: REQ-SYS-302

Ana posts a request with what, when and how long. Rui sees all three, accepts, and both get a confirmation with the agreed details.

1. Ana posts the request "Help me carry boxes to my new flat" for Saturday 10:00 to 12:00, estimated at 2 hours.
2. Rui opens the request and sees the description, the time window and the estimated duration.
3. Rui accepts the request.
4. The system confirms the task to Ana and Rui with the agreed details.

Variation 3a: after Rui accepts, Ana changes the time window. The system notifies Rui and asks him to confirm again.
```

```{scn} A request reaches a helper who marked that time as free
:id: SCN-303
:issue: 34
:status: proposed
:area: availability
:kind: main
:satisfies: REQ-STK-303
:traces_to: REQ-SYS-303

Rui has marked Saturday mornings as free. Ana posts a request for Saturday morning, and the system shows it to Rui before helpers who aren't free then. Rui accepts.

1. Rui marks Saturday mornings as available.
2. Ana posts a request for Saturday 10:00 to 12:00.
3. The system shows the request to Rui before helpers whose marked times don't cover it.
4. Rui accepts the request.

Variation 3a: no helper has marked times that cover the request. The system shows the request to all helpers.
```
