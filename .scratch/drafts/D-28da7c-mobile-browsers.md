---
id: D-28da7c
title: "Required mobile browsers"
derives_from: "#54"
priority: medium
labels: [status:proposed, priority:medium]
milestone: v0.2
spec_section: "SRS: Software system attributes / Portability"
board_source: Team analysis
verification_method: [demonstration, test]
risk: "medium. No elicitation evidence backs it: its only link to #54 G-001 is an open question (F-I12-05), so it may not be necessary and fail validation [@iso29148, sec. 5.2.8.2, p. 15]."
difficulty: nominal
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

ISO/IEC/IEEE 29148:2018 §9.6.18e, Portability: "specify attributes of software that relate to the ease of porting the software to other host machines and/or operating systems, including … use of a particular operating system" [@iso29148, sec. 9.6.18, p. 74]. For a web platform, the host is the browser and the operating system it runs on. The browsers themselves are described, by name, version and source, in the SRS's §9.6.4.4 Software interfaces, which the clause's NOTE allows to name "any currently maintain[ed] version" [@iso29148, sec. 9.6.4.4, p. 69]; this requirement is the binding statement, as §9.6.10 asks [@iso29148, sec. 9.6.10, p. 71]. This is a team proposal (grilling decision 10, 2026-12-16) without elicitation evidence, and review approves or rejects it. Its only, weak link: both interview personas arrange help through WhatsApp (F-I12-05, an open question), that is, from their phones, so a platform that only works on a computer would not reach students where they arrange help today (#54 G-001). Safari is the browser built into iPhones and Chrome is Google's browser for Android; 360 CSS pixels is a common narrow phone width.

### Acceptance Criteria

- **Demonstration** [@iso29148, sec. 6.5.2.2, p. 43]: on each supported mobile browser (four combinations: two browsers, two major versions each, the current ones on the test date), a tester completes every function in the SRS Functions section on a screen of the stated width.
- **Test:** on every page visited in that demonstration, an automated layout check finds that no content or control lies outside the viewport horizontally, so no page needs horizontal scrolling.

### Dependencies / Related Links

- Derives from: #54 G-001 (no stakeholder requirement covers it; traced straight to the goal, ADR 0002)
- No scenario: a property of every function, not of one scenario's steps
- Related: F-I12-05 (open question whether students want an app instead of messaging groups)
- Described in: the SRS's §9.6.4.4 Software interfaces; proposed prose in [srs-product-perspective.md](../requirements-from-srs/srs-product-perspective.md)

### Wiki Link

_No response_

### Priority

medium

### Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-12-19 | Created as a team-analysis proposal for the empty §9.6.18e Portability section (grilling decision 10, 2026-12-16) | Alef Keuffer |
| v0.2 | 2026-12-19 | Citations in Pandoc form; verification method, risk and difficulty added to the front matter (29148-only-requirements/06) | Alef Keuffer |
