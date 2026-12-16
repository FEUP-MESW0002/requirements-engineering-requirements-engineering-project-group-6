---
status: superseded by ADR-0006
---

# The file track has no stakeholder requirements: a concrete need is a usage-level goal

> **Superseded** by [ADR-0006](0006-pohl-skills-work-on-the-issues.md) (2026-11-26): the file track is retired, and the skills work on the issues. Kept as history.

The issues split requirements into stakeholder (REQ-STK), system (REQ-SYS) and quality (REQ-QLT) requirements, following ISO/IEC/IEEE 29148. João added that split in PR #41 after the teacher asked for broader goals, which left concrete needs such as REQ-STK-301 ("A student who asks for help needs to hear back before giving up") without a home. Pohl has no stakeholder requirement. A stakeholder's intention is a goal, and goals range from why the platform exists down to one concrete intention of use. So in the file track ([ADR-0004](0004-requirements-files-are-a-parallel-track.md)), a concrete need is a goal at the usage level, a sub-goal of a broader goal, and scenarios satisfy it. The teacher asked only for broader goals, not for fewer artefacts. Broader goals sit at the product and system levels, and decomposition reaches the concrete ones.

Goals have three levels: product (why the platform exists), system (what it achieves for its users) and usage (one concrete intention of a stakeholder). Solution-oriented requirements are functional, quality or constraint (Pohl, ch. 13). We avoid "non-functional". A constraint is a type of its own, because stakeholder/system/quality has no place for an organisational or technological restriction.

This undoes PR #41's split in the file track only. The issues keep REQ-STK, REQ-SYS and REQ-QLT.
