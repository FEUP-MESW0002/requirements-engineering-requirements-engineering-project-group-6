---
id: D-28da7c
title: "Required mobile browsers"
derives_from: "#54"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: ""
board_source: Team analysis
---

### ID

D-28da7c

### Type

_No response_

### Derives from

#54 G-001

### Source

- Team analysis, no elicitation evidence
- Team decision, 2026-12-19 (value not validated with stakeholders): [Team decisions on values not validated with stakeholders](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/docs/meetings/2026-12-16-team-decisions-on-values.md#d10-supported-mobile-browsers)

### Author / Responsible

Alef Keuffer

### Statement

The system shall provide every function to a student using any of the supported mobile browsers, on a screen 360 CSS pixels wide. The supported mobile browsers are:

| Name | Version | Source |
|---|---|---|
| Safari on iOS | current and previous major version | Apple |
| Chrome on Android | current and previous major version | Google |

Each browser shows the platform's pages to the student and passes the student's input back; the interface is the web content (HTML, CSS and JavaScript) the browser implements, as its maker documents it.

### Rationale

ISO/IEC/IEEE 29148:2018 §9.6.4.4, Software interfaces: "Specify the use of other required software products", with each product's name, mnemonic, specification number, version number and source, and for each interface its purpose and definition (printed pp. 68–69). The browsers have no mnemonic or specification number. The clause's NOTE says it is "rarely feasible to require a specific version" and that "any currently maintain[ed] version can be specified", hence current and previous major versions. This is a team proposal (grilling decision 10, 2026-12-16) without elicitation evidence, and review approves or rejects it. Its only, weak link: both interview personas arrange help through WhatsApp (F-I12-05, an open question), that is, from their phones, so a platform that only works on a computer would not reach students where they arrange help today (#54 G-001). Safari is the browser built into iPhones and Chrome is Google's browser for Android; 360 CSS pixels is a common narrow phone width.

### Acceptance Criteria

- On each supported mobile browser (four combinations: two browsers, two major versions each, the current ones on the test date), a tester completes every function in the SRS Functions section on a screen of the stated width.
- On every page visited in that test, no content or control lies outside the viewport horizontally, so no page needs horizontal scrolling.

### Dependencies / Related Links

- Derives from: #54 G-001 (no stakeholder requirement covers it; traced straight to the goal, ADR 0002)
- No scenario: a property of every function, not of one scenario's steps
- Related: F-I12-05 (open question whether students want an app instead of messaging groups)
- No Spec Section yet: the board's Spec Section field has no option for the §9.6.4 Product perspective clauses (by design in the 2026-12-13 and 2026-12-15 grilling records); placement waits on that decision

### Wiki Link

_No response_

### Priority

medium

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for §9.6.4.4 Software interfaces (first placed in the empty Portability section) (grilling decision 10, 2026-12-16) | Alef Keuffer |
