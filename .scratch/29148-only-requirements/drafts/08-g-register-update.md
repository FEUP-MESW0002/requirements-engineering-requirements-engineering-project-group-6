# 08-g: Register update for the prefix-agreement entry

Applied in this commit to `docs/references/29148-divergences.md`, entry "The rule that the ID prefix must agree with the Type", as a planned change pending posting. The old last sentence of its Status ("#115 and #196 keep their name tags until they are re-placed and split.") is replaced by a "#196 and #115, planned" bullet that says:

- both are split for §5.2.5 Singular (p. 12) and re-placed by clause, and both keep their issue numbers and name tags (#196 holds only single sign-on);
- both stay in §9.6.18c Security, so Type becomes `quality` and label `type:req-quality`, with REQ-SYS-025 and REQ-SYS-028 kept as name tags;
- the split-off parts become REQ-SYS-030 (§9.6.15, deriving from #196) and REQ-QLT-024 (§9.6.18c, deriving from #114).

At posting, change "planned (pending posting …)" to "done", and add the two new issue numbers.

No new divergence was found while drafting. Known ones met: "System requirement" for an SRS item; the REQ-SYS/REQ-QLT split; the prefix-agreement rule; "Acceptance Criteria" field; template names for the §5.2.8.2 attributes; no issue fields for verification method, risk and difficulty.
