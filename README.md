# PeerUP - Local Service & Errand Helper Network

Connecting University of Porto (UPorto) students who need a hand with everyday tasks with peers who can help.

Requirements Engineering · Group 6 · 2026/2027

## About

Students at the University of Porto (UPorto) often have everyday tasks, such as moving furniture, grocery runs or pet sitting, that are hard to fit around classes, assignments and internships. Today they arrange help informally through friends and messaging groups. PeerUP is a platform where a student posts a task and a peer who is free at that time offers to help.

This repository holds the requirements for PeerUP: how we elicited them (stakeholder interviews and an elicitation workshop), documented them as goals, requirements and scenarios, validated them (a validation workshop and an internal team review) and managed them on GitHub. The interview stakeholders were simulated, so their answers are hypotheses, not evidence.

## Where to look

- **The final report:** the [wiki](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki), starting from [its contents](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Report-0-Contents). It follows ISO/IEC/IEEE 29148:2018: Part I is the Stakeholder Requirements Specification (StRS), Part II the Software Requirements Specification (SRS).
- **The requirements themselves:** the [issues](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/issues) labelled `type:goal`, `type:req-stakeholder`, `type:req-system`, `type:req-quality` and `type:scenario`. They are the source of truth: the report is generated from them, sub-issues give the traceability, and each issue's changelog records its history. Rejected artefacts stay open with `status:rejected`; duplicates are closed as duplicates.
- **Their status:** the [board](https://github.com/orgs/FEUP-MESW0002/projects/24), with each artefact's status, kind, source and report section.
- **The workshops:** [elicitation](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-1-%E2%80%90-Requirements-Elicitation) and [validation](https://github.com/FEUP-MESW0002/requirements-engineering-requirements-engineering-project-group-6/wiki/Workshop-2-%E2%80%90-Requirements-Validation), in the wiki.
- **The elicitation work:** [docs/11-requirements-elicitation/](docs/11-requirements-elicitation/), in reading order, from [framing the problem](docs/11-requirements-elicitation/01-context.md) through the interviews and their [synthesis](docs/11-requirements-elicitation/05-synthesis.md).
- **Our terms:** the [glossary](GLOSSARY.md) defines the words we use, such as the stakeholder roles.
- **Our decisions:** the [ADRs](docs/adr/) record the decisions about how we document, and [docs/meetings/](docs/meetings/) the team decisions on requirement values.

## The rest of the repository

These folders support the work above; they are not part of the deliverable.

- [report/](report/) is the source of the report, and [scripts/](scripts/) with [.github/workflows/](.github/workflows/) build it from the issues and publish it to the wiki ([how it works](report/README.md)).
- [docs/grilling/](docs/grilling/) holds the records of the design discussions behind some decisions.
- [docs/books/](docs/books/), [docs/pohl/](docs/pohl/) and [docs/references/](docs/references/) support the AI tools: how to set up the course books (kept out of Git), a page map of Pohl's book, the tools' working model of the system context, and a log of where we diverge from ISO/IEC/IEEE 29148.
- [.claude/](.claude/), [.scratch/](.scratch/), [docs/agents/](docs/agents/) and [AGENTS.md](AGENTS.md) are the configuration, instructions and working notes for the AI tools we used.
- Closed issues without a `type:` label, and those labelled `type:task` or `type:change`, track this tooling and the team's work, not requirements.

## Course material

- [Lean Requirements Management with GitHub](docs/00.01-assets/Lean%20Requirements%20Management%20with%20GitHub.pdf), the course guide we followed to manage requirements on GitHub.
- The [stakeholder interview lab brief](docs/00.01-assets/Stakeholder_Interview_Lab.pdf).
- The [requirements management lecture slides](docs/00.01-assets/ER_2627_02.pptx.pdf) (module 5).

## Presentations

- [Final presentation](docs/00.01-assets/group-6-final-presentation.pdf) (18 December 2026): context and scope, the process we used, what we learnt from the workshops, the main results and our conclusions.
- [Project presentation](docs/00.01-assets/group-6-project-presentation.pdf), from the start of the project.

## Team

| Name | Email |
|---|---|
| João Francisco Costa Cordeiro | up202205682@up.pt |
| Alef Pinto Keuffer | up202610147@up.pt |
| Daniel Tavares da Silva Marques | up202306365@up.pt |
| Pedro André Freitas Monteiro | up202307242@up.pt |
| Nádia Vieira da Silva | up202305685@up.pt |
