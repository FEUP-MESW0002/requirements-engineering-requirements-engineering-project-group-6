# SRS Markdown Template

Generate the document following **exactly** this structure (aligned with ISO/IEC/IEEE 29148:2018 §8.5.2 Figure 8 and §9.6):

```markdown
# SRS — {Software Title}

**Document ID:** {document_id}
**Version:** {version}
**Status:** {status}
**Date:** {date}
**Authors:** {authors}

---

## Revision History

| Version   | Date   | Changes   |
| --------- | ------ | --------- |
| {version} | {date} | {changes} |

---

## 1. Introduction

### 1.1 Purpose

{purpose}

### 1.2 Scope

{scope summary consistent with, and citing, StRS Goal IDs (e.g., G-001) — do not restate full goal specifications}

### 1.3 Product Overview

#### 1.3.1 Product Perspective

{product_perspective}

#### 1.3.2 Product Functions

{summary of major software functions citing StRS Operational scenario IDs (e.g., SCN-001) — do not duplicate scenario narratives}

#### 1.3.3 User Characteristics

| User Type | Skills/Profile |
| --------- | -------------- |
| {type}    | {skills}       |

#### 1.3.4 Limitations

{list of limitations}

### 1.4 Definitions

| Term   | Description   |
| ------ | ------------- |
| {term} | {description} |

---

## 2. References

{list of references — always include ISO/IEC/IEEE 29148:2018}

---

## 3. Requirements

### 3.1 Functions

#### {id} — {description}

- **Priority:** {priority}
- **Dependencies:** {dependencies}
- **Verification Method:** {verification_method}

### 3.2 Performance Requirements

#### {id}

{description}

### 3.3 Usability Requirements

#### {id}

{description}

### 3.4 Interface Requirements

#### {id} — {type}

**Description:** {description}

### 3.5 Logical Database Requirements

#### {id}

{description}

### 3.6 Design Constraints

{list of constraints}

### 3.7 Standards Compliance

{list of standards}

### 3.8 Software System Attributes

Per ISO/IEC/IEEE 29148:2018 §9.6.18 (p. 73; §9.6.18b titled `Service availability` per project glossary):

| Attribute            | Specification          |
| -------------------- | ---------------------- |
| Reliability          | {reliability}          |
| Service availability | {service_availability} |
| Security             | {security}             |
| Maintainability      | {maintainability}      |
| Portability          | {portability}          |
| Other                | {other}                |

### 3.9 Supporting Information

{list of supporting artifacts}

---

## 4. Verification

Verification approaches and methods planned to qualify the software, parallel to Section 3 per ISO/IEC/IEEE 29148:2018 §9.6.19:

| Method        | When to use                                                      |
| ------------- | ---------------------------------------------------------------- |
| Inspection    | Static check (visual/document review), cheap, no execution       |
| Analysis      | Simulation/calculation when Test is infeasible or unaffordable   |
| Demonstration | Practical run showing behavior qualitatively, no instrumentation |
| Test          | Formal execution with instrumentation, measurable pass/fail      |

{list of verification criteria parallel to Section 3}

---

## 5. Appendices

### 5.1 Assumptions and Dependencies

{list of assumptions and dependencies}

### 5.2 Acronyms and Abbreviations

| Acronym   | Expansion   |
| --------- | ----------- |
| {acronym} | {expansion} |

### 5.3 Traceability Matrix

Cite `REQ-STK` IDs only; do not restate stakeholder requirement statements.

| Stakeholder Requirement | Related Software Requirements |
| ----------------------- | ----------------------------- |
| {REQ-STK-XXX}           | {list of requirements}        |

### 5.4 Pending Items and Ambiguities

{list of open items}
```

## Example of a Well-Written Functional Requirement

```markdown
#### FR-001 — User Authentication

The system shall allow users to authenticate using email and password, with support for JWT-based authentication.

- **Priority:** High
- **Dependencies:** FR-002 (User Registration)
- **Verification Method:** Test
```
