---
id: D-28da7c
title: "Work in current mobile browsers"
type: quality
derives_from: "#54"
priority: medium
labels: [type:req-quality, status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Software system attributes / Portability"
board_source: Team analysis
---

### ID

D-28da7c

### Type

quality

### Derives from

#54 G-001

### Source

- Team analysis, no elicitation evidence
- Team decision, 2026-12-19 (value not validated with stakeholders): [Team decisions on values not validated with stakeholders](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/meetings/2026-12-16-team-decisions-on-values.md#d10-supported-mobile-browsers)

### Author / Responsible

Alef Keuffer

### Statement

The system shall provide every function to a student using any of the supported mobile browsers. The supported mobile browsers are Safari on iOS and Chrome on Android, each in its current and previous major version, on a screen 360 CSS pixels wide.

### Rationale

Quality attribute: portability (ISO/IEC/IEEE 29148:2018 §9.6.18e). This is a team proposal (grilling decision 10, 2026-12-16) without elicitation evidence, and review approves or rejects it. Its only, weak link: both interview personas arrange help through WhatsApp (F-I12-05, an open question), that is, from their phones, so a platform that only works on a computer would not reach students where they arrange help today (#54 G-001). The two browsers are the defaults of the two main phone systems; 360 CSS pixels is a common narrow phone width.

### Acceptance Criteria

- On each supported mobile browser (four combinations: two browsers, two major versions each, the current ones on the test date), a tester completes every function in the SRS Functions section at a viewport 360 CSS pixels wide.
- On every page visited in that test, no content or control lies outside the viewport horizontally, so no page needs horizontal scrolling.
- The list of supported mobile browsers is stated once.

### Dependencies / Related Links

- Derives from: #54 G-001 (no stakeholder requirement covers it; traced straight to the goal, ADR 0002)
- No scenario: a property of every function, not of one scenario's steps
- Related: F-I12-05 (open question whether students want an app instead of messaging groups)

### Wiki Link

_No response_

### Priority

medium

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for the empty Portability section (grilling decision 10, 2026-12-16) | Alef Keuffer |
