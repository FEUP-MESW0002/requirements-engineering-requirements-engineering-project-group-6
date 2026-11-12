# Local Service & Errand Helper Network

Connecting FEUP students who need a hand with peers who can help.

Requirements Engineering · Group 6 · 2026/2027

## About

Students at FEUP often have everyday tasks, such as moving furniture, grocery runs or pet sitting, that are hard to fit around classes, assignments and internships. Today they arrange help informally through friends and messaging groups. We are eliciting the requirements for a platform where a student posts a task and a peer offers to help, as a favor or for a small fee.

The project is in requirements elicitation: we have run three stakeholder interviews and an elicitation workshop. The interview stakeholders were simulated, so their answers are hypotheses, not evidence.

## Where to start

- **The work so far:** [requirements elicitation](docs/11-requirements-elicitation/), in reading order, from [framing the problem](docs/11-requirements-elicitation/01-context.md) through the interviews and their [synthesis](docs/11-requirements-elicitation/05-synthesis.md) to the [workshop](docs/11-requirements-elicitation/06-workshop/).
- **Our terms:** the [glossary](GLOSSARY.md) defines the words we use, such as the stakeholder roles.
- **Assets:** our [project presentation](docs/00.01-assets/group-6-project-presentation.pdf) and the [stakeholder interview lab brief](docs/00.01-assets/Stakeholder_Interview_Lab.pdf).

## Repository layout

```text
docs/
  00.01-assets/                  course briefs and our presentation (PDF)
  11-requirements-elicitation/   the elicitation docs
  agents/                        conventions for coding agents
scripts/                         build and check the elicitation docs
.github/ISSUE_TEMPLATE/          goal, requirement, scenario and task issues
GLOSSARY.md                      domain language
AGENTS.md                        instructions for coding agents
```

## Team

| Name | Email |
|---|---|
| João Francisco Costa Cordeiro | up202205682@up.pt |
| Alef Pinto Keuffer | up202610147@up.pt |
| Daniel Tavares da Silva Marques | up202306365@up.pt |
| Pedro André Freitas Monteiro | up202307242@up.pt |
| Nádia Vieira da Silva | up202305685@up.pt |

## Scripts

| Command | What it does |
|---|---|
| `scripts/build-elicitation-report.sh` | Joins the elicitation docs into one report, `build/elicitation-report.md`, with the trace matrix appended. |
| `scripts/trace.sh` | Builds the belief → finding → evidence trace matrix, `build/trace-matrix.md`, and fails if a cited ID doesn't exist. |
| `scripts/check-elicitation.py` | Checks that quotes match the transcripts and that links resolve. Exits 1 on any problem. |

They need bash, perl, awk and Python 3, and run from any directory. `build/` is not tracked.
