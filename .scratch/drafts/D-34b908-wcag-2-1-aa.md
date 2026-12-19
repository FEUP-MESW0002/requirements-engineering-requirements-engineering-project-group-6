---
id: D-34b908
title: "Meet WCAG 2.1 Level AA"
derives_from: "#54"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Usability"
board_source: Team analysis
verification_method: [test, inspection, demonstration]
risk: "medium. No elicitation evidence backs it, so it may fail validation [@iso29148, sec. 5.2.8.2, p. 15]. Whether Decreto-Lei n.º 83/2018 applies depends on who runs the platform, which is not decided."
difficulty: difficult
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

ISO/IEC/IEEE 29148:2018 §9.6.13, Usability requirements: "Define usability and quality in use requirements and objectives for the software system that can include measurable effectiveness, efficiency, satisfaction criteria and avoidance of harm that could arise from use in specific contexts of use" [@iso29148, sec. 9.6.13, p. 72]. WCAG 2.1 Level AA makes the platform usable in one such context of use, a student with a visual or motor impairment, with criteria that can be checked. The interface between the platform and its users is described in the SRS's §9.6.4.2 User interfaces [@iso29148, sec. 9.6.4.2, p. 68]; this requirement is the binding statement, as §9.6.10 asks [@iso29148, sec. 9.6.10, p. 71]. This is a team proposal (grilling decision 10, 2026-12-16) without elicitation evidence, and review approves or rejects it. #54 G-001 is about students getting help from their peers; a student with a visual or motor impairment who cannot use the platform cannot ask for or give help. WCAG 2.1 is the W3C's testable accessibility standard, and Level AA is the level European web accessibility rules refer to, through EN 301 549. We do not claim that Decreto-Lei n.º 83/2018 applies to the platform: whether it does depends on who runs it, which is not decided. Related: #190 REQ-STK-018 (rejected), which made that claim from a catalog only.

### Acceptance Criteria

- **Test** [@iso29148, sec. 6.5.2.2, p. 43]: an automated WCAG 2.1 A and AA check (axe-core, tags wcag2a, wcag2aa, wcag21a and wcag21aa) reports no violation on any page.
- **Inspection:** a manual review of every page against the WCAG 2.1 Level A and AA success criteria the automated check does not cover finds no failure.
- **Demonstration:** using only a keyboard, and with VoiceOver on iOS and TalkBack on Android, a tester completes every function in the SRS Functions section.

### Dependencies / Related Links

- Derives from: #54 G-001 (no stakeholder requirement covers it; traced straight to the goal, ADR 0002)
- No scenario: a property of every page, not of one scenario's steps
- Related: #190 REQ-STK-018 (rejected), #194 REQ-QLT-015 (rejected), #193 REQ-QLT-016 (rejected)
- WCAG 2.1: https://www.w3.org/TR/WCAG21/
- Described in: the SRS's §9.6.4.2 User interfaces; proposed prose in [srs-product-perspective.md](../requirements-from-srs/srs-product-perspective.md)

### Wiki Link

_No response_

### Priority

medium

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for the empty §9.6.13 Usability section (grilling decision 10, 2026-12-16) | Alef Keuffer |
| v0.2 | 2026-12-19 | Citations in Pandoc form; verification method, risk and difficulty added to the front matter (29148-only-requirements/06) | Alef Keuffer |
