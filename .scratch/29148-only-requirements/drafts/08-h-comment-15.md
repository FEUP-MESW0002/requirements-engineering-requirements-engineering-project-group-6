# 08-h: Comment for #15 G-005, asking Pedro before editing it

Ticket `29148-only-requirements/08`, phase 1. Posted on Alef's OK, after the two new issues exist, with `#<D-145575>` and `#<D-b4dbfb>` replaced by their numbers. #15's body is not edited until Pedro answers yes (`08-e`, `08-f`).

---

@pedroafmonteiro, #15 G-005 is approved, so we're asking before we edit it.

Two requirements under #114 REQ-STK-011 each stated two requirements, which breaks Singular in ISO/IEC/IEEE 29148 (§5.2.5, p. 12). We split them:

- #196 REQ-SYS-025 keeps UPorto single sign-on. Its "no stored passwords" part is now #<D-145575> REQ-SYS-030, which derives from #196.
- #115 REQ-SYS-028 keeps the enrolment check at sign-in. Its "end of access when enrolment ends" part is now #<D-b4dbfb> REQ-QLT-024, which derives from #114.

May we add the two new requirements to the Refined by list of #15? The line would read:

`- #114 REQ-STK-011 (under it: #115 REQ-SYS-028, #196 REQ-SYS-025, #<D-b4dbfb> REQ-QLT-024; under #196: #<D-145575> REQ-SYS-030)`

with a Changelog row. The goal statement, Source and Success Criteria stay unchanged. Until you answer, #15 stays as it is.
