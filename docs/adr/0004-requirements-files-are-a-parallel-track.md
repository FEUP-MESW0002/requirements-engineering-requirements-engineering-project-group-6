---
status: superseded by ADR-0006
---

# Requirements artefacts are also documented in files, as a parallel track to the issues

> **Superseded** by [ADR-0006](0006-pohl-skills-work-on-the-issues.md) (2026-11-26): the file track is retired, and the skills work on the issues. Kept as history.

The group's goals, scenarios and requirements are GitHub issues, as the course guide and ADR-0001 and ADR-0002 (on branch `t3/requirements-graph-view`) say. Alongside them, Alef documents the whole system again following Pohl ([ADR-0003](0003-follow-pohl-where-the-course-is-silent.md)), as one file per artefact in `docs/12-documentation/`. The two tracks stay separate. No issue is linked, replaced or edited. The file track lives on branch `docs/requirements-documentation` and stays unmerged until the group decides whether to adopt it. A draft PR asks the group what they think.

Information flows one way, from the issues to the files. `scripts/sync-issues.py` copies the goal, scenario and requirement issues into an issue mirror, `docs/12-documentation/issues/`, and lists the artefacts that cite an issue that changed. Artefacts cite issues only by number under Related issues, so every `G-`, `S-` or `R-` ID in the folder is one of ours. The number is written bare (`:issues: 42, 57`, and `issue 42` in `:source:`), not `#42`: in a MyST directive option ` #` starts a comment and fails the build.

We chose files because the artefacts have to be reviewed as text in a PR, with each artefact's history in git. Writing them as issues would add a second set of issues to the team's tracker, and a PR can't review those. The files are sphinx-needs items in MyST Markdown. The schema is declared once in `conf.py` and checked by `sphinx-build -W`, locally and in CI, and the build also draws the goal tree and the trace graph. We considered plain Markdown checked by our own script, which renders on GitHub but means a few hundred lines that any adopted tool would replace. We also considered StrictDoc. It has the better editor, but it can't restrict which kind of artefact a link points to without a plugin, and its web GUI doesn't run that plugin on save. Both tools are compared in `experiments/*/RESULTS.md` on branch `alef/experiment-rm-tools`.

The cost is that the two tracks can drift apart. The mirror shows when an issue changes, but nothing flows back. On GitHub the fields appear as a raw block, so reviewers read the HTML that CI builds.
