---
status: accepted, amended by the 2026-11-26 grilling
---

# The template decides an artefact's format, and Pohl decides its quality

Goals, scenarios and requirements are documented following Klaus Pohl, *Requirements Engineering: Fundamentals, Principles, and Techniques* (Springer, 2010), for everything the course doesn't fix. There is no written course guide, so the course's rules are the team's issue templates in `.github/ISSUE_TEMPLATE/`. The template decides an artefact's format: its fields, IDs and labels. Pohl decides its quality: the writing rules for goals, scenarios and requirements, the scenario dimensions, goal decomposition and dependencies, the quality criteria of §16.3, and the terms in `GLOSSARY.md`. If the teacher sets a written rule, it is recorded in `docs/references/course.md`, and it wins too, because the course is what the group is graded on.

We rejected following Pohl everywhere for that reason. We also rejected treating him as advice only, because the templates had grown ad hoc and members filled them in differently.

Where Pohl needs information that a template has no field for, or defines a field differently, the template still wins in the issue, and the difference becomes a template suggestion for the team to decide ([ADR-0006](0006-pohl-skills-work-on-the-issues.md)). Every template suggestion and its outcome, and every other place we depart from Pohl, is listed with Pohl's page in `docs/12-documentation/divergences-from-pohl.md`, so that "following Pohl" stays checkable.

Pohl is read from a transcription of the book through the topic-to-pages map `docs/references/pohl-2010/map.md` ([ADR-0006](0006-pohl-skills-work-on-the-issues.md)). The book and its transcription stay out of git.

## History

- 2026-11-21: accepted, with Pohl governing wherever the course is silent, quotes taken from curated files in `docs/references/pohl-2010/`, and the file track of [ADR-0004](0004-requirements-files-are-a-parallel-track.md) departing from the course in storage and in the stakeholder/system/quality split ([ADR-0005](0005-no-stakeholder-requirements-in-the-file-track.md)).
- 2026-11-26: amended by decision 7 of [the Pohl requirements-skills grilling](../grilling/2026-11-26-pohl-requirements-skills.md). The template decides format and Pohl decides quality, and there is no written course guide. The file track is retired ([ADR-0006](0006-pohl-skills-work-on-the-issues.md)).
