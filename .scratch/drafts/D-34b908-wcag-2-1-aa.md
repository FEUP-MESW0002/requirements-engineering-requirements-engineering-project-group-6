---
id: D-34b908
title: "Meet WCAG 2.1 Level AA"
derives_from: "#54"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: ""
board_source: Team analysis
---

### ID

D-34b908

### Type

_No response_

### Derives from

#54 G-001

### Source

- Team analysis, no elicitation evidence

### Author / Responsible

Alef Keuffer

### Statement

The system shall meet every Level A and Level AA success criterion of WCAG 2.1 on every page.

### Rationale

ISO/IEC/IEEE 29148:2018 §9.6.4.2, User interfaces: "Specify the logical characteristics of each interface between the software product and its users"; its NOTE adds that a style guide "can provide consistent rules for organization, coding and interaction of the user with the system" (printed p. 68). WCAG 2.1 is such a set of rules for the interface between the platform and its users. This is a team proposal (grilling decision 10, 2026-12-16) without elicitation evidence, and review approves or rejects it. #54 G-001 is about students getting help from their peers; a student with a visual or motor impairment who cannot use the platform cannot ask for or give help. WCAG 2.1 is the W3C's testable accessibility standard, and Level AA is the level European web accessibility rules refer to, through EN 301 549. We do not claim that Decreto-Lei n.º 83/2018 applies to the platform: whether it does depends on who runs it, which is not decided. Related: #190 REQ-STK-018 (rejected), which made that claim from a catalog only.

### Acceptance Criteria

- An automated WCAG 2.1 A and AA check (axe-core, tags wcag2a, wcag2aa, wcag21a and wcag21aa) reports no violation on any page.
- A manual review of every page against the WCAG 2.1 Level A and AA success criteria the automated check does not cover finds no failure.
- Using only a keyboard, and with VoiceOver on iOS and TalkBack on Android, a tester completes every function in the SRS Functions section.

### Dependencies / Related Links

- Derives from: #54 G-001 (no stakeholder requirement covers it; traced straight to the goal, ADR 0002)
- No scenario: a property of every page, not of one scenario's steps
- Related: #190 REQ-STK-018 (rejected), #194 REQ-QLT-015 (rejected), #193 REQ-QLT-016 (rejected)
- WCAG 2.1: https://www.w3.org/TR/WCAG21/
- No Spec Section yet: the board's Spec Section field has no option for the §9.6.4 Product perspective clauses (by design in the 2026-12-13 and 2026-12-15 grilling records); placement waits on that decision

### Wiki Link

_No response_

### Priority

medium

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for §9.6.4.2 User interfaces (grilling decision 10, 2026-12-16) | Alef Keuffer |
