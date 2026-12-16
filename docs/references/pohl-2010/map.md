# Pohl (2010): topic-to-pages map

The Pohl skills read Klaus Pohl, *Requirements Engineering: Fundamentals, Principles, and Techniques* (Springer, 2010), through its transcription in `docs/books/pohl-2010-md/`, and find their way in through this map (decision 3 of the [Pohl grilling](../../grilling/2026-11-26-pohl-requirements-skills.md)). The transcription is gitignored; [`docs/books/README.md`](../../books/README.md) says how to get it. Terms follow [GLOSSARY.md](../../../GLOSSARY.md).

Each entry names a topic, its chapter and section, its book pages, and the transcription files (spreads) that hold them. A spread file is named by its two pages, even page first: p. 107 is in `pp-106-107.md`. "Ch. N intro" is a chapter's text before its first numbered section.

The first entries come from the headings and page references of the quote files of #79–#81 (`docs/references/pohl-2010/*.md` on branch `docs/requirements-documentation`). Every spread this map points to was checked against its page images and corrected (decision 4); see [Checked spreads](#checked-spreads).

## Requirement types (ch. 2)

| Topic | Section | Pages | Spreads |
|---|---|---|---|
| The three requirement types | §2.2 Requirement Types | p. 17 | `pp-16-17` |
| Definition 2-3: Functional requirement | §2.2.1 Functional Requirements | p. 17 | `pp-16-17` |
| Functional requirements are mostly solution-oriented | §2.2.1 Functional Requirements | p. 18 | `pp-18-19` |
| Definition 2-4: Quality requirement | §2.2.2 Quality Requirements | p. 18 | `pp-18-19` |
| Tab. 2-1 and Fig. 2-1: Quality properties of a system | §2.2.2 Quality Requirements | pp. 18–19 | `pp-18-19` |
| Avoid the term "non-functional requirement" | §2.2.2 Quality Requirements | pp. 19–20 | `pp-18-19`, `pp-20-21` |
| Examples 2-3 and 2-4: refining "The system shall be secure" | §2.2.2 Quality Requirements | pp. 20–21 | `pp-20-21` |
| Hint 2-1: How to deal with "non-functional" requirements | §2.2.2 Quality Requirements | pp. 21–22 | `pp-20-21`, `pp-22-23` |
| Definition 2-5: Constraint | §2.2.3 Constraints | p. 22 | `pp-22-23` |

## Vision and system context (ch. 4–6)

| Topic | Section | Pages | Spreads |
|---|---|---|---|
| System vision | §4.1 Goal of Requirements Engineering: Establishing a Vision in Context | p. 42 | `pp-42-43` |
| Definition 4-3: Scenario | §4.6.2 Scenarios | p. 54 | `pp-54-55` |
| Definition 5-1: System context | §5.1 The Term "Context" | p. 64 | `pp-64-65` |
| The two boundaries | §5.1 The Term "Context" | pp. 64–65 | `pp-64-65` |
| Definition 5-2: Context aspect | §5.1 The Term "Context" | p. 65 | `pp-64-65` |
| Definition 5-3: System boundary | §5.2 System Boundary | p. 66 | `pp-66-67` |
| Grey zone between the system and its context | §5.2 System Boundary | p. 67 | `pp-66-67` |
| Hint 5-1: Pay attention to the system boundary | §5.2 System Boundary | p. 68 | `pp-68-69` |
| Definition 5-4: Context boundary | §5.3 Context Boundary | p. 68 | `pp-68-69` |
| Grey zone between the system context and the irrelevant environment | §5.3 Context Boundary | p. 69 | `pp-68-69` |
| The irrelevant environment cannot be fully defined | §5.3 Context Boundary | p. 70 | `pp-70-71` |
| Hint 5-2: Defining the context boundary | §5.3 Context Boundary | p. 70 | `pp-70-71` |
| Need to document context aspects; do not intermingle context and requirements | §5.4 Need to Document Context Aspects | pp. 70–72 | `pp-70-71`, `pp-72-73` |
| Two structuring principles (four facets, classification of context aspects) | §6.1 Structuring Principles | p. 76 | `pp-76-77` |
| Four context facets | §6.2 Four Context Facets and Three Types of Context Aspects | pp. 77–78 | `pp-76-77`, `pp-78-79` |
| Three types of context aspects | §6.2 Four Context Facets and Three Types of Context Aspects | p. 78 | `pp-78-79` |
| Three types of requirement sources (stakeholders, existing documentation, existing systems) | §6.2.1 Requirement Sources | pp. 78–81 | `pp-78-79`, `pp-80-81` |
| Definition 6-1: Stakeholder | §6.2.1 Requirement Sources | p. 79 | `pp-78-79` |
| Hint 6-1: Examples of documents which could serve as valuable sources for requirements | §6.2.1 Requirement Sources | p. 80 | `pp-80-81` |
| Context objects (and distinction from requirement sources) | §6.2.2 Context Objects | p. 81 | `pp-80-81` |
| Properties and relationships of context objects | §6.2.3 Properties and Relationships of Context Objects | pp. 81–82 | `pp-80-81`, `pp-82-83` |
| Hint 6-2: Applying the proposed context structuring | §6.2.3 Properties and Relationships of Context Objects | p. 82 | `pp-82-83` |

## Goals (ch. 7–8)

| Topic | Section | Pages | Spreads |
|---|---|---|---|
| Definition 4-2: Goal, and levels of abstraction | §7.2 The Term "Goal" | p. 107 | `pp-106-107` |
| Goals refine the vision; AND/OR decomposition | §7.3 AND/OR Goal Decomposition | p. 107 | `pp-106-107` |
| Example 7-1: AND-decomposition | §7.3 AND/OR Goal Decomposition | p. 108 | `pp-108-109` |
| Example 7-2: OR-decomposition documents alternatives | §7.3 AND/OR Goal Decomposition | p. 108 | `pp-108-109` |
| Goal dependencies | §7.4 Goal Dependencies | p. 108 | `pp-108-109` |
| Definition 7-1: "Requires" dependency | §7.4.1 "Requires" Dependency between Goals | pp. 108–109 | `pp-108-109` |
| Definition 7-2: "Support" dependency | §7.4.2 "Support" Dependency between Goals | pp. 109–110 | `pp-108-109`, `pp-110-111` |
| Definition 7-3: "Obstruction" dependency | §7.4.3 "Obstruction" Dependency between Goals | p. 110 | `pp-110-111` |
| Definition 7-4: "Conflict" dependency | §7.4.4 "Conflict" Dependency between Goals | p. 110 | `pp-110-111` |
| Definition 7-5: Goal equivalence | §7.4.5 Goal Equivalence | p. 111 | `pp-110-111` |
| Example 8-1: Documenting goals in natural language | §8.1 A Template for Documenting Goals | p. 114 | `pp-114-115` |
| Tab. 8-1: Template for documenting goals, and how p. 114 groups its rows | §8.1 A Template for Documenting Goals | pp. 114–115 | `pp-114-115` |
| Hint 8-1: Systematic elicitation of goals and goal attributes | §8.1 A Template for Documenting Goals | p. 115 | `pp-114-115` |
| Tab. 8-2: Example of template-based documentation of a goal | §8.1 A Template for Documenting Goals | p. 116 | `pp-116-117` |
| The seven rules for documenting goals, with Examples 8-2 to 8-8 | §8.2 Seven Rules for Documenting Goals | pp. 116–118 | `pp-116-117`, `pp-118-119` |
| Hint 8-2: Stakeholders demanding a particular solution | §8.2 Seven Rules for Documenting Goals | p. 118 | `pp-118-119` |
| Apply the rules during elicitation, but don't over-polish | §8.2 Seven Rules for Documenting Goals | p. 119 | `pp-118-119` |
| Hint 8-3: Seven rules for documenting goals | §8.2 Seven Rules for Documenting Goals | p. 119 | `pp-118-119` |
| Hint 8-5: Recommendations for documenting goals | §8.7 Deciding Which Goal Modelling Language to Use | p. 135 | `pp-134-135` |

## Scenarios (ch. 9–12)

| Topic | Section | Pages | Spreads |
|---|---|---|---|
| Scenario: definition, goal–scenario coupling | ch. 9 intro | p. 142 | `pp-142-143` |
| Context information in scenarios: actors, roles, preconditions, postconditions | §9.2 Scenarios as a Means for Putting Requirements in Context | pp. 143–144 | `pp-142-143`, `pp-144-145` |
| Scenario types are not mutually exclusive | ch. 10 intro | p. 148 | `pp-148-149` |
| Current-state and desired-state scenarios | §10.1 Current-State and Desired-State Scenarios | pp. 148–149 | `pp-148-149` |
| Positive and negative scenarios | §10.2 Positive and Negative Scenarios | pp. 150–151 | `pp-150-151` |
| Definitions 10-1 and 10-2: Positive and negative scenario | §10.2 Positive and Negative Scenarios | p. 150 | `pp-150-151` |
| Misuse scenarios | §10.3 Misuse Scenarios | pp. 151–152 | `pp-150-151`, `pp-152-153` |
| Definition 10-3: Misuse scenario | §10.3 Misuse Scenarios | p. 152 | `pp-152-153` |
| Descriptive, exploratory and explanatory scenarios | §10.4 Descriptive, Exploratory, and Explanatory Scenarios | pp. 152–154 | `pp-152-153`, `pp-154-155` |
| Hint 10-1: Descriptive, exploratory, and explanatory scenarios | §10.4 Descriptive, Exploratory, and Explanatory Scenarios | p. 154 | `pp-154-155` |
| Instance and type scenarios | §10.5 Instance and Type Scenarios | pp. 154–156 | `pp-154-155`, `pp-156-157` |
| Hint 10-2: Documenting the content of a scenario at the instance level | §10.5 Instance and Type Scenarios | p. 156 | `pp-156-157` |
| System-internal, interaction and context scenarios | §10.6 System-Internal, Interaction, and Context Scenarios | pp. 157–161 | `pp-156-157`, `pp-158-159`, `pp-160-161` |
| Definition 10-4: System-internal scenario (type A) | §10.6 System-Internal, Interaction, and Context Scenarios | p. 157 | `pp-156-157` |
| Definition 10-5: Interaction scenario (type B) | §10.6 System-Internal, Interaction, and Context Scenarios | p. 158 | `pp-158-159` |
| Definition 10-6: Context scenario (type C) | §10.6 System-Internal, Interaction, and Context Scenarios | p. 159 | `pp-158-159` |
| Hint 10-3: Type A, type B, and type C scenarios | §10.6 System-Internal, Interaction, and Context Scenarios | p. 161 | `pp-160-161` |
| Main, alternative and exception scenarios | §10.7 Main Scenario, Alternative Scenarios, and Exception Scenarios | pp. 161–163 | `pp-160-161`, `pp-162-163` |
| Definitions 10-7 and 10-8: Main and alternative scenario | §10.7 Main Scenario, Alternative Scenarios, and Exception Scenarios | p. 161 | `pp-160-161` |
| Definition 10-9: Exception scenario | §10.7 Main Scenario, Alternative Scenarios, and Exception Scenarios | p. 162 | `pp-162-163` |
| Hint 10-4: Main, alternative, and exception scenarios | §10.7 Main Scenario, Alternative Scenarios, and Exception Scenarios | p. 163 | `pp-162-163` |
| Hint 11-2: Structured documentation of scenarios | §11.2 Structured Scenarios | p. 170 | `pp-170-171` |
| Reference templates for scenarios | §11.2.2 Reference Templates for Scenarios | p. 171 | `pp-170-171` |
| Tab. 11-2: Template for documenting a scenario in natural language, and adapting it | §11.2.2 Reference Templates for Scenarios | pp. 171–172 | `pp-170-171`, `pp-172-173` |
| Hint 11-3: Systematic documentation of scenarios | §11.2.2 Reference Templates for Scenarios | p. 174 | `pp-174-175` |
| The eleven rules for documenting scenarios | §11.4 Eleven Rules for Documenting Scenarios | pp. 178–183 | `pp-178-179`, `pp-180-181`, `pp-182-183` |
| Hint 11-6: Eleven rules for documenting scenarios | §11.4 Eleven Rules for Documenting Scenarios | p. 183 | `pp-182-183` |
| Fig. 12-1: Interdependencies between goals and scenarios | §12.3 Benefits of Goal–Scenario–Coupling | p. 202 | `pp-202-203` |
| Goals initiate scenarios; changed goals change scenarios | §12.3.1 Goals Initiate the Definition of Scenarios | pp. 202–203 | `pp-202-203` |
| Goals classify scenarios | §12.3.2 Goals Classify Scenarios | p. 203 | `pp-202-203` |
| Scenarios lead to refined, new or revised goals | §12.3.4 Scenarios Initiate the Elaboration of Goals | pp. 204–205 | `pp-204-205` |

## Solution-oriented requirements (ch. 13–14)

| Topic | Section | Pages | Spreads |
|---|---|---|---|
| Solution-oriented requirements: a single, consolidated view | ch. 13 intro | p. 214 | `pp-214-215` |
| Three perspectives on a solution | §13.1 Three Perspectives on a Solution | p. 215 | `pp-214-215` |
| Key differences from goals and scenarios | §13.2.1 Key Differences | pp. 216–217 | `pp-216-217` |
| Eliciting requirements from scenarios and goals; gold plating | §13.2.2 Key Relationships | pp. 218–219 | `pp-218-219` |
| Documenting quality requirements in the three perspectives | §14.4 Documenting Quality Requirements in the Three Perspectives | pp. 263–264 | `pp-262-263`, `pp-264-265` |

## Documenting requirements (ch. 16–18)

| Topic | Section | Pages | Spreads |
|---|---|---|---|
| Quality criteria for requirements artefacts | §16.3 Quality Criteria for Requirements Artefacts | pp. 299–300 | `pp-298-299`, `pp-300-301` |
| 16.3 criteria: complete, traceable, correct, unambiguous (Example 16-1) | §16.3 Quality Criteria for Requirements Artefacts | p. 300 | `pp-300-301` |
| 16.3 criteria: comprehensible, consistent, verifiable (Example 16-2), rated, up to date, atomic (Example 16-3) | §16.3 Quality Criteria for Requirements Artefacts | pp. 300–301 | `pp-300-301` |
| Acceptance criterion | §16.4 Acceptance Criteria | p. 302 | `pp-302-303` |
| Acceptance criteria for requirements artefacts (Example 16-4) | §16.4.1 Acceptance Criteria for Requirements Artefacts | pp. 302–303 | `pp-302-303` |
| Acceptance criteria for the system (Examples 16-6 and 16-7) | §16.4.2 Acceptance Criteria for the System | pp. 304–305 | `pp-304-305` |
| Quality criteria for requirements documents: completeness, consistency, modifiability and readability | §17.3 Quality Criteria for Requirements Documents | pp. 315–317 | `pp-314-315`, `pp-316-317` |
| Three types of inconsistency: description, properties, actions | §17.3 Quality Criteria for Requirements Documents | p. 316 | `pp-316-317` |
| Hint 17-2: Avoid redundancy in requirements documents | §17.3 Quality Criteria for Requirements Documents | p. 317 | `pp-316-317` |
| Separating functional and quality requirements (Examples 17-2 and 17-3) | §17.1 Natural Language Requirements | pp. 308–309 | `pp-308-309` |
| Ambiguity in natural language: underspecification, lexical, syntactic, semantic, referential, vagueness (Examples 17-6 to 17-11) | §17.4.2 Key Disadvantages of Using Natural Language | pp. 318–323 | `pp-318-319`, `pp-320-321`, `pp-322-323` |
| Techniques for avoiding ambiguity | §17.5 Techniques for Avoiding Ambiguity | p. 323 | `pp-322-323` |
| Definition 17-5: Glossary | §17.5.1 Glossaries | p. 323 | `pp-322-323` |
| Hint 17-3: Structure of a glossary | §17.5.1 Glossaries | pp. 323–324 | `pp-322-323`, `pp-324-325` |
| Risks a glossary reduces | §17.5.1 Glossaries | p. 324 | `pp-324-325` |
| Hint 17-4: Creating a glossary | §17.5.1 Glossaries | pp. 324–325 | `pp-324-325` |
| Definition 17-6 and Fig. 17-4: Syntactic requirements pattern | §17.5.2 Syntactic Requirements Patterns | p. 325 | `pp-324-325` |
| The pattern's structural elements (Example 17-13) | §17.5.2 Syntactic Requirements Patterns | pp. 325–326 | `pp-324-325`, `pp-326-327` |
| Definition 18-1: Requirements attribute | §18.2 Defining Attributes for Requirements | p. 338 | `pp-338-339` |
| Definition 18-2: Attribute scheme | §18.2 Defining Attributes for Requirements | p. 339 | `pp-338-339` |
| Seven categories of requirements attributes | §18.3 Requirements Attributes | p. 340 | `pp-340-341` |
| Tab. 18-1: Identification attributes | §18.3.1 Identification | pp. 340–341 | `pp-340-341` |
| Tab. 18-2: Context relationships | §18.3.2 Context Relationships | p. 341 | `pp-340-341` |
| Tab. 18-3: Documentation aspects | §18.3.3 Documentation Aspects | pp. 342–343 | `pp-342-343` |
| Tab. 18-4: Content aspects | §18.3.4 Content Aspects | pp. 343–344 | `pp-342-343`, `pp-344-345` |
| Tab. 18-5: Negotiation aspects | §18.3.5 Negotiation Aspects | pp. 344–345 | `pp-344-345` |
| Tab. 18-6: Validation aspects | §18.3.6 Validation Aspects | pp. 345–346 | `pp-344-345`, `pp-346-347` |
| Tab. 18-7: Status information | §18.3.7 Management Aspects | pp. 346–347 | `pp-346-347` |
| Tab. 18-8: General management information | §18.3.7 Management Aspects | pp. 347–348 | `pp-346-347`, `pp-348-349` |
| Templates for each requirement type | §18.4.1 Template-Based Documentation | p. 349 | `pp-348-349` |
| Advantages of reference templates | §18.4.1 Template-Based Documentation | pp. 349–350 | `pp-348-349`, `pp-350-351` |
| Basic and detailed documentation | §18.4.1 Template-Based Documentation | p. 350 | `pp-350-351` |
| Fig. 18-6: Relationships between goals, scenarios and solution-oriented requirements | §18.4.2 Information Model-Based Documentation | p. 351 | `pp-350-351` |

## Checked spreads

Each spread was compared with its page images, line by line, by a Claude Opus agent, and its errors were fixed in the transcription. The whole spread was checked, both pages. Most fixes are cosmetic: an example's or hint's label set as printed (only "Example 7-1:" bold), italics, quotes. Five changed words: three misreadings ("facer", "forms", "docunenting") and two of the book's own typos that the transcription had corrected ("satisifying", "enters enters"). "forms" and "enters enters" were confirmed against the image a second time.

| Spread | Checked | Result |
|---|---|---|
| `pp-16-17` | #125, 2026-12-02 | clean |
| `pp-18-19` | #125, 2026-12-02 | p. 19 straight quotes made curly |
| `pp-20-21` | #125, 2026-12-02 | Example 2-3, 2-4 and Hint 2-1 labels as printed; p. 21 en dash in "quality requirement - integrity" back to the printed hyphen |
| `pp-22-23` | #125, 2026-12-02 | Definition 2-5 and Example 2-5 to 2-7 labels as printed |
| `pp-42-43` | #125, 2026-12-02 | clean |
| `pp-54-55` | #125, 2026-12-02 | Definition 4-3 and Example 4-5 labels as printed; curly apostrophes |
| `pp-64-65` | #125, 2026-12-02 | pp. 64–65 italics corrected (Hammond et al., system context, context aspects, the two boundary list items); footnote 1 as [^1] |
| `pp-66-67` | #125, 2026-12-02 | clean |
| `pp-68-69` | #125, 2026-12-02 | clean |
| `pp-70-71` | #125, 2026-12-02 | Example 5-4 label as printed; colons after italic labels set upright, as printed |
| `pp-72-73` | #172, 2026-12-04 | clean |
| `pp-76-77` | #125, 2026-12-02 | p. 77 misread "IT system facer" → "IT system facet" |
| `pp-78-79` | #125, 2026-12-02 | clean |
| `pp-80-81` | #172, 2026-12-04 | clean |
| `pp-82-83` | #172, 2026-12-04 | Hint 6-2 title italic as printed |
| `pp-106-107` | #125, 2026-12-02 | p. 106 en dashes in "goal–scenario–coupling" |
| `pp-108-109` | #125, 2026-12-02 | Example 7-1 to 7-4 labels as printed |
| `pp-110-111` | #125, 2026-12-02 | Example 7-5 to 7-7 labels as printed |
| `pp-114-115` | #125, 2026-12-02 | Example 8-1 and Hint 8-1 labels as printed; curly quotes |
| `pp-116-117` | #125, 2026-12-02 | clean |
| `pp-118-119` | #125, 2026-12-02 | Hint 8-2 and 8-3 labels as printed |
| `pp-134-135` | #125, 2026-12-02 | clean |
| `pp-142-143` | #125, 2026-12-02 | clean |
| `pp-144-145` | #125, 2026-12-02 | clean |
| `pp-148-149` | #125, 2026-12-02 | p. 149 spurious italics on "indicative scenarios", "optative scenarios" removed |
| `pp-150-151` | #125, 2026-12-02 | p. 151 book's doubled word "Chris enters enters" restored |
| `pp-152-153` | #125, 2026-12-02 | clean |
| `pp-154-155` | #125, 2026-12-02 | clean |
| `pp-156-157` | #125, 2026-12-02 | Example 10-9 label as printed |
| `pp-158-159` | #125, 2026-12-02 | Example 10-10 label as printed |
| `pp-160-161` | #125, 2026-12-02 | p. 161 "i.e." upright as printed (×3) |
| `pp-162-163` | #125, 2026-12-02 | curly quotes |
| `pp-170-171` | #125, 2026-12-02 | Hint 11-2 label as printed; p. 171 "[stakeholder \| document \| system]" brackets as printed; italics limited to the rule names |
| `pp-172-173` | #125, 2026-12-02 | Tab. 11-2 header row as printed; en dashes in "subject–predicate–object"; curly quotes; Tab. 11-3 caption not italic |
| `pp-174-175` | #125, 2026-12-02 | Use case template header row as printed; italics limited to the rule names; footnote 3 style |
| `pp-178-179` | #125, 2026-12-02 | Example and hint labels set as printed (bold number, plain or italic title); "Improved definition:" not italic |
| `pp-180-181` | #125, 2026-12-02 | Example labels as printed; literal asterisks around `***incorrect user data***` etc. escaped; spurious italics removed |
| `pp-182-183` | #125, 2026-12-02 | Example 11-11, 11-12 and Hint 11-6 labels as printed |
| `pp-202-203` | #125, 2026-12-02 | clean |
| `pp-204-205` | #125, 2026-12-02 | p. 204 book typo "satisifying" restored |
| `pp-214-215` | #125, 2026-12-02 | clean |
| `pp-216-217` | #125, 2026-12-02 | clean |
| `pp-218-219` | #125, 2026-12-02 | clean |
| `pp-262-263` | #125, 2026-12-02 | colon after an italic label set upright, as printed |
| `pp-264-265` | #125, 2026-12-02 | colons after italic labels set upright, as printed; p. 265 chapter summary items italic as printed |
| `pp-298-299` | #125, 2026-12-02 | colons after italic labels set upright, as printed |
| `pp-300-301` | #125, 2026-12-02 | Example 16-1 to 16-3 labels as printed |
| `pp-302-303` | #125, 2026-12-02 | Example 16-4 label as printed |
| `pp-304-305` | #125, 2026-12-02 | Example 16-5 to 16-7 labels as printed; italic list labels (R1, A1, R142, A2.1, A2.2); colons after italic labels set upright, as printed |
| `pp-308-309` | #132, 2026-12-04 | Example 17-1 `R2:` italic as printed |
| `pp-314-315` | #135, 2026-12-04 | Definition 17-4 label as printed (bold number, italic title) |
| `pp-316-317` | #135, 2026-12-04 | clean |
| `pp-318-319` | #132, 2026-12-04 | Example 17-6 and 17-7 labels as printed; spurious italics removed on R2 and R21 body text |
| `pp-320-321` | #132, 2026-12-04 | Semantic Ambiguity set to `####`; Example 17-8 and 17-9 labels as printed; italic/bold on Example 17-9 interpretation lines |
| `pp-322-323` | #125, 2026-12-02 | clean (blank lines only) |
| `pp-324-325` | #125, 2026-12-02 | p. 325 `<*When*>` italic as printed |
| `pp-326-327` | #125, 2026-12-02 | p. 326 italic pattern labels as printed; "a priori" roman |
| `pp-338-339` | #125, 2026-12-02 | clean |
| `pp-340-341` | #125, 2026-12-02 | Tab. 18-1 italic value terms |
| `pp-342-343` | #125, 2026-12-02 | p. 342 misread "permissible forms" → "permissible formats" (Documentation formats row); "*(continued)*" |
| `pp-344-345` | #125, 2026-12-02 | p. 345 misread "docunenting" → "documenting" in the Tab. 18-6 caption; italic value terms in Tab. 18-4 to 18-6 |
| `pp-346-347` | #125, 2026-12-02 | "*(continued)*" |
| `pp-348-349` | #125, 2026-12-02 | Tab. 18-8 line-wrap `<br>`s joined into one line per cell |
| `pp-350-351` | #125, 2026-12-02 | clean |

## Adding a topic

1. Find the topic's pages: `grep -rn "Tab. 18-1" docs/books/pohl-2010-md`. Cite the page from the `<!-- p. N -->` marker above the hit, not the file name alone.
2. Add a row to the right part above, or a new part, with the topic, its section, its pages and its spreads.
3. For each spread not yet in [Checked spreads](#checked-spreads), compare the `.md` file with its page images (`docs/books/pohl-2010-img/pp-X-Y-left.png` and `-right.png`; if they are gone, render them from the PDF with `scripts/pohl-render.sh FIRST LAST`) against the rules in [`scripts/pohl-transcribe-prompt.md`](../../../scripts/pohl-transcribe-prompt.md). Fix every error in the transcription, then add a row for the spread to the table: the ticket and date in Checked, and what was fixed (or "clean") in Result.
4. Check that every spread in the map exists and is checked. This prints nothing when all is well:

   ```sh
   m=docs/references/pohl-2010/map.md
   grep -o '`pp-[0-9]*-[0-9]*`' "$m" | sort -u | tr -d '`' | while read -r s; do
     [ -f "docs/books/pohl-2010-md/$s.md" ] || echo "no file: $s"
     sed -n '/^## Checked spreads/,/^## Adding/p' "$m" | grep -q "^| \`$s\` |" || echo "not checked: $s"
   done
   ```
