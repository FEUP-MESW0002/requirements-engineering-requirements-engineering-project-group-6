# Proposed SRS prose: Product perspective interfaces

Report prose, not a requirement draft. It describes the interfaces that the requirement drafts D-34b908 (WCAG 2.1 AA) and D-28da7c (mobile browsers) specify. ISO/IEC/IEEE 29148:2018 asks the SRS to "describe how the software operates within" its user and software interfaces in Product perspective [@iso29148, sec. 9.6.4, p. 68]. The binding requirements go in §9.6.10 to §9.6.18.

**Target:** `report/4-SRS.md`, under `#### Product perspective`, when D-34b908 and D-28da7c are promoted. The two paragraphs below go after the existing paragraph on UPorto services. In that existing paragraph, change "The user, hardware and communications interfaces" to "The hardware and communications interfaces". If only one draft is promoted, add only its paragraph and keep the "not yet specified" wording for the other interface.

---

**User interfaces.** Students and moderators use the platform through web pages in a browser, mostly on their phones. A student signs in on UPorto's single sign-on page and then uses the platform's pages to publish help requests, browse and filter open help requests, offer help, agree, cancel and confirm tasks, and leave feedback. Moderators use pages for blocked and reported content. The pages follow one set of rules for how they are built and operated: WCAG 2.1 Level AA, which a usability requirement makes binding (`D-34b908`). The language of the pages, their layout and their visual style are not yet specified.

**Software interfaces.** The platform needs no software on the student's device other than a web browser. It requires the following software products, with no mnemonic or specification number:

| Name | Version | Source |
|---|---|---|
| Safari on iOS | current and previous major version | Apple |
| Chrome on Android | current and previous major version | Google |

29148 notes that it is "rarely feasible to require a specific version" of such software [@iso29148, sec. 9.6.4, p. 69], so versions are counted back from the current one. Each browser displays the platform's pages and passes the student's input back to the platform. The interface is web content (HTML, CSS and JavaScript) as each browser's maker documents it. A portability requirement makes the browsers binding (`D-28da7c`).

---

On promotion, replace the draft IDs with the issues' requirement IDs.
