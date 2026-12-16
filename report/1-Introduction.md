# Introduction

## Purpose

This report specifies the requirements of the Local Service & Errand Helper Network: a platform where students of the University of Porto (UPorto) help each other with everyday tasks, such as moving furniture or a grocery run, as voluntary peer help. It records what the stakeholders need from the platform, what the software must do to meet those needs, and how we found and manage both.

The report follows the requirements engineering standard ISO/IEC/IEEE 29148:2018 [@iso29148]. Terms such as *student*, *generic student*, *capability requirement* and *goal satisfaction* have the meanings given in the project's [glossary](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/blob/main/GLOSSARY.md).

## Scope

After this introduction, the report has four parts:

- [Process](#process) describes how the requirements were obtained and how they are managed: the interviews and their synthesis, the elicitation workshop (Workshop 1), the validation workshop (Workshop 2), and how the requirements are kept as GitHub issues, on a board and in baselines, with a Definition of Ready and a Definition of Done.
- [Part I, the Stakeholder Requirements Specification (StRS)](#part-i-stakeholder-requirements-specification-strs), gives the stakeholder's view of the problem: the goals, the stakeholder requirements and the operational scenarios, in the outline of the standard's example StRS [@iso29148, fig. 6, p. 53].
- [Part II, the Software Requirements Specification (SRS)](#part-ii-software-requirements-specification-srs), gives the software's view of the solution: the system and quality requirements derived from the stakeholder requirements, in the outline of the standard's example SRS [@iso29148, fig. 8, p. 56].
- The [appendices](#appendices) hold the traceability matrix, which links each goal to its scenarios and requirements, and the records of the three interviews.

There is no system requirements specification (SyRS). The standard notes that when the software is part of a larger system, there would typically be a requirement specification stating the interfaces between the system and its software [@iso29148, sec. 8.5.1, p. 56]. The platform is software only, so a SyRS would repeat the SRS.

## How this report is built

Each goal, requirement and scenario has one home: its GitHub issue. Parts I and II and the traceability matrix are generated from the issues on every build, so they show each item's statement, criteria, rationale, source and status as they stood when the report was built. Every item that hasn't been rejected is included, so some items are still proposed or in validation. The prose sections are written by hand in the repository's `report/` folder, which builds both this PDF and the report's pages on the project wiki.

![The section files in `report/` build both the PDF and the wiki pages.](figures/report-build.svg)
