# Pohl (2010): documenting requirements

Verbatim quotes from Klaus Pohl, *Requirements Engineering: Fundamentals, Principles, and Techniques* (Springer, 2010), checked by eye against the page images. Work from these instead of the book. `[…]` marks an omission; page numbers are the book's own. `Backs:` names the [glossary](../../../GLOSSARY.md) terms a quote supports, or `—` when the glossary has no term for it yet. Tables are transcribed row by row; within a cell, `;` separates what the book prints on separate lines.

## Quality criteria for requirements artefacts

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, pp. 299–300
Backs: Requirements artefact

> Quality criteria define the expected quality of the requirements artefacts (i.e. the documented requirements; see Definition 2-2). The quality of a set of requirements artefacts depends on the quality of the individual requirements artefacts as well as the fulfilment of the quality criteria defined for the (set of) requirements artefacts. In this section, we present criteria for individual requirements artefacts. Quality criteria for sets of requirement artefacts and for entire requirements documents are described in Section 17.3.

> In the following, we sketch out important, common quality criteria for requirements artefacts suggested in the literature. A requirements artefact should be:

Note: the ten criteria follow, in the book's order and under its names: Complete, Traceable, Correct, Unambiguous, Comprehensible, Consistent, Verifiable, Rated, Up to date, Atomic. Criteria for whole requirements documents are in §17.3, outside our scope.

## 16.3 criterion: Complete

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 300
Backs: Requirements artefact

> *Complete*: A requirements artefact is complete if it adheres to the rules and guidelines defined for this type of requirements artefact and does not omit any piece of information that is relevant for some stakeholder (user, client, architect, tester, etc.). For example, a template for requirements artefacts of a specific type (see Section 18.4) can facilitate the validation of whether a requirements artefact of this type is complete (in the sense that no attribute is missing). For this purpose, the template defines the attributes to be documented for each requirements artefact of the specific type. In general, we differentiate between two kinds of completeness: the completeness of a single requirements artefact ("Has the requirement been captured completely?") as well as the completeness of a requirement document ("Does the requirements document include all necessary requirements?"). The completeness of requirements documents is discussed in Section 17.3.

## 16.3 criterion: Traceable

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 300
Backs: Requirements artefact

> *Traceable*: A requirements artefact is traceable if its source, its evolution as well as its impact and use in later development phases are traceable. Requirements traceability is discussed in detail in Chapter 31.

## 16.3 criterion: Correct

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 300
Backs: Requirements artefact

> *Correct*: A requirements artefact is correct, if the relevant stakeholders confirm its correctness and demand that the system must realise the documented requirement completely. Hence, a documented requirement is incorrect, for instance, if it unnecessarily adds system functionality or quality properties (so-called gold plating).

Footnote 3 on the same page:

> The term "correctness" for requirements artefacts is somewhat problematic, since correctness in software development normally denotes the compliance of a program with its specification. However, in requirements engineering there is generally no documented reference against which the correctness of a requirement can be checked. Nevertheless, using validation techniques one can check whether the stakeholders agree with and demand the realisation of the requirements artefact.

## 16.3 criterion: Unambiguous (Example 16-1)

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 300
Backs: Requirements artefact

> *Unambiguous*: A requirements artefact is unambiguous, if its documentation permits only one valid interpretation. In contrast, an ambiguous requirement allows for different interpretations. The consequence of an ambiguous requirement may be that the requirement is not realised in the system as intended. The problem of ambiguity in natural language specification is discussed in detail in Section 17.4.2.

> **Example 16-1:** Ambiguous requirement
>
> R14-1: In order to authenticate himself, the driver enters an electronic card and a PIN. If invalid, the engine does not start.
>
> *Ambiguity*: Does the "if invalid" refer to the card, the PIN, or both?

## 16.3 criterion: Comprehensible

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, pp. 300–301
Backs: Requirements artefact

> *Comprehensible*: A requirement is comprehensible if its content is easy to comprehend. The comprehensibility of a requirements artefact depends, among other things, on the documentation format chosen and the stakeholder(s) involved. Comprehensibility and unambiguousness are independent quality criteria. A requirement can be comprehensible but at the same time ambiguous (e.g. interpreted differently by different stakeholders). Vice versa, a requirement can be unambiguous but still incomprehensible. For instance, a requirements artefact documented in a formal language might not be understandable to many stakeholders, who can thus not detect a potential ambiguity.

## 16.3 criterion: Consistent

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 301
Backs: Requirements artefact

> *Consistent*: A requirements artefact is consistent, if the statements within the artefact do not contradict each other. Besides the consistency of each single requirements artefact, especially the consistency of the entire set of requirements artefacts has to be taken into account during requirements documentation (see Section 17.3).

## 16.3 criterion: Verifiable (Example 16-2)

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 301
Backs: Requirements artefact, Quality requirement

> *Verifiable*: A requirements artefact is verifiable, if the stakeholders can check whether the implemented system fulfils the documented requirement or not. For example, if a requirement is underspecified, it is not possible to decide objectively whether the requirement is realised as defined in the requirements artefact or not (see Example 16-2). To facilitate verifiability, typically acceptance criteria are defined (see Section 16.4).

> **Example 16-2:** Verifiability of underspecified requirements
>
> *Verifiable*: R1: The system must respond to event ES-2 in at least 80% of the cases within 2 s, and in all cases within 3 s at the latest for a system load between 80% and 90% of the maximum load as specified by constraint C14 (System load profile).
>
> *Unverifiable:* R2: The normal response time of the system shall be less than 2 s.
>
> R2 cannot be verified since it is unclear what the expression "normal response time" refers to, e.g. what type of response, which system load, and under what conditions the response time may be higher than 2 s.

## 16.3 criterion: Rated

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 301
Backs: Requirements artefact

> *Rated*: A requirements artefact is rated, if its relevance and/or its stability have been determined and documented.

## 16.3 criterion: Up to date

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 301
Backs: Requirements artefact

> *Up to date*: A requirements artefact is up to date, if it reflects the current status of the system and the system context, such as the current stakeholder wishes or current legal regulations.

## 16.3 criterion: Atomic (Example 16-3)

Source: Ch. 16, §16.3 Quality Criteria for Requirements Artefacts, p. 301
Backs: Requirements artefact

> *Atomic*: A requirements artefact is atomic, if it describes a single, coherent fact. A requirement is not atomic, if it describes multiple isolated or merely loosely coupled facts which can easily be divided into several requirements artefacts (see Example 16-3).

> **Example 16-3:** Non-atomic requirement
>
> R23: The user must log on to the system in order to be able to search for a particular order by order ID or by full-text search in the customer database.
>
> *Non-atomicity*: The requirement R23 is not atomic because it describes user authentication as well as different ways of searching for orders.

## Acceptance criterion

Source: Ch. 16, §16.4 Acceptance Criteria, p. 302
Backs: Requirements artefact

> An acceptance criterion defines a rule for checking a development artefact during a formal acceptance test of the system. In order to pass the acceptance test successfully, the considered artefact (e.g. the implemented system or a requirements artefact) must fulfil all defined acceptance criteria. If an artefact does not pass the acceptance test successfully (i.e. if it does not fulfil all required acceptance criteria) the artefact must be adapted accordingly and the acceptance test must be re-executed. Hence, acceptance criteria define the conditions for the acceptance of an artefact in such a verifiable, measurable way.

> Acceptance criteria must facilitate an objective test of whether the criteria are fulfilled or not. This means that an acceptance criterion must not give leeway to misinterpretation or intentional manipulation. It should be possible to verify without doubt whether the checked artefact meets the acceptance criterion or not. Ideally, each acceptance criterion should be related to a set of measures (metrics) against which the fulfilment is checked. Whether a criterion is fulfilled or not should than be checked by comparing the actual values for the defined measures with the pre-defined target values.

> We differentiate acceptance criteria for requirements artefacts from acceptance criteria for the implemented system. Both kinds of acceptance criteria, those for the acceptance of the requirements as well as those for the acceptance of the implemented system, have to be considered during requirements engineering.

## Acceptance criteria for requirements artefacts (Example 16-4)

Source: Ch. 16, §16.4.1 Acceptance Criteria for Requirements Artefacts, pp. 302–303
Backs: Requirements artefact

> Acceptance criteria for requirements artefacts define which conditions a requirements artefact or the requirements document must fulfil for its successful acceptance. The acceptance criteria refine the documentation rules and guidelines (see Section 16.2) as well as the quality criteria for requirements artefacts (see Sections 16.3) and the requirements document (see Section 17.3).

> Acceptance criteria for individual requirements artefacts are used to verify the acceptance of an individual requirements artefact independently of any other requirements artefacts. Typically, such acceptance criteria refine quality criteria as well as documentation rules and guidelines by defining more detailed criteria, rules, and instructions for assessing whether a requirements artefact is accepted or not (Example 16-4).

> **Example 16-4:** Acceptance criteria for individual requirements
>
> - Each requirements artefact must have a valid identifier. The identifier of a requirement must be unique and structured according to the scheme &lt;Category&gt;--&lt;Number&gt;. Valid labels for categories are G (goal), S (scenario), and R (solution-oriented requirement). Valid numbers must have five digits. Numbers smaller than 10,000 must be filled to five digits with leading zeros.
> - For each requirements artefact, the realisation effort must be defined using one of the three values "high", "medium", or "low".
> - Each requirements artefact must be approved by the responsible project leader, the product manager, and the program manager. For each case, the date of approval and the signature have to be recorded.
> - For each requirement, the source from which the requirement originates must be unambiguously stated. The valid references to the requirement sources are listed in the document AQ-17-004.
> - For each system function, a trigger must be specified. Valid trigger types are "user action", "time event", and "system-internal event".

> To check the acceptance of a requirements artefact, the relevant acceptance criteria for this artefact should be listed in a checklist (see Section 29.1). This checklist should then be used to verify the fulfilment of the acceptance criteria.

Note: the doubled hyphen in "&lt;Category&gt;--&lt;Number&gt;" is as printed.

## Acceptance criteria for the system

Source: Ch. 16, §16.4.2 Acceptance Criteria for the System, pp. 304–305
Backs: Functional requirement, Quality requirement

> Acceptance criteria define under which conditions the client will accept the implemented system or system component (see [IEEE Std 610.12-1990]). During the acceptance test, it is checked whether the system or the system component fulfils all the defined criteria or not.

> Acceptance criteria for individual functional and quality requirements define rules used to test whether the implemented system or component fulfils specific functional and quality requirements. These acceptance criteria are applied during the acceptance of the system or component.

> **Example 16-6:** Acceptance criterion for a functional requirement
>
> Requirement R1 specifies a functional property of an elevator control system:
>
> - *R1*: "When the emergency stop button is pushed, the control system must stop the elevator within 1 s."
>
> For this requirement, the following acceptance criterion A1 is defined:
>
> - *Acceptance criterion A1*: The fulfilment of requirement R1 has to be proven by an acceptance test in the real operational environment. The acceptance test must be performed with the maximum payload allowed and at the maximum vertical speed. At least 30 test runs have to be performed. In at least 20 of the 30 test runs, the elevator must stop within 0.9 s. In at most 10 test runs, the system is allowed to take longer than 1 s to stop the evaluator, but not more than 1.5 s.

> **Example 16-7:** Acceptance criteria for a quality requirement
>
> The requirement R142 defines a performance requirement:
>
> - *R142*: The system responds to a user input within 1 s.
> - *Acceptance criterion A2.1*: The system shall respond to 98% of all requests within 1 s and to the remaining 2% within 5 s at an average load of 50 user requests per second.
> - *Acceptance criterion A2.2*: When 1,000 users are logged on, the log-in process for another user must not take longer than 5 s.

> The acceptance criteria for stable, well-understood requirements should thus be defined already during requirements engineering. […] However, a requirement has to be sufficiently understood and stable to justify spending the effort required to define concrete acceptance criteria.

## Techniques for avoiding ambiguity

Source: Ch. 17, §17.5 Techniques for Avoiding Ambiguity, p. 323
Backs: —

> We present three proven techniques for reducing the ambiguity of natural language requirements: glossaries, syntactic requirements patterns, and controlled languages. By applying these techniques, the risks related to the ambiguity of natural language requirements can be reduced.

Note: we use the first two; controlled languages (§17.5.3) are out of scope.

## Definition 17-5: Glossary

Source: Ch. 17, §17.5.1 Glossaries, p. 323
Backs: —

> Lexical ambiguity is caused by homonyms (a word which has different meanings) and/or by synonyms (different words with the same meaning). This kind of ambiguity can be reduced or even totally avoided by explicitly defining the meaning of the different terms used in the specification in a glossary.

> *A glossary is a collection of technical terms that are part of a language (terminology). A glossary defines the specific meaning of each of these terms. A glossary can additionally contain references to related terms as well as examples that explain the terms.*

## Hint 17-3: Structure of a glossary

Source: Ch. 17, §17.5.1 Glossaries, pp. 323–324
Backs: —

> The definitions of the terms in a glossary typically follow a predefined structure. Hint 17-3 suggests such a structure which consists of the parts "term", "definition", "synonyms", "related terms" (generalisations, specialisations, etc.), and "examples/counter-examples". In requirements engineering, examples and counter-examples can be provided, for example, by referring to scenarios where the term is used.

> To define a term in the glossary you could use the following structure:
>
> | | |
> |---|---|
> | Term: | name of term |
> | Definition: | definition text |
> | Synonyms: | synonym-1; […] |
> | Related terms: | term-1; […] |
> | Examples/counter-examples: | references to examples/counter-examples |

## Risks a glossary reduces

Source: Ch. 17, §17.5.1 Glossaries, p. 324
Backs: —

> Explicitly defining important terms in a glossary helps to reduce or even avoids the following risks:
>
> - The risk that some stakeholders do not know the meaning of a technical term and thus the technical term is interpreted differently
> - The risk that different stakeholders interpret a technical term that is familiar to them differently
> - The risk that different interpretations of a term exist but are not discovered; often different interpretations of a term surface during the definition of the term in the glossary
> - The risk that the stakeholders use different terms for the same real-world object, i.e. synonyms
> - The risk that stakeholders use the same term for several different real-world objects (possibly related to each other), i.e. homonyms

## Hint 17-4: Creating a glossary

Source: Ch. 17, §17.5.1 Glossaries, pp. 324–325
Backs: —

> (1) Define a structure for the glossary entries to be used by all authors editing glossary entries.
> (2) Check the structure of the glossary frequently.
> (3) Ask stakeholders with different backgrounds to provide their own definition of a term and align the definitions obtained.
> (4) If you question whether a term should be defined in the glossary, rather define the term than leave it out.
> (5) Involve stakeholders with different backgrounds to review the glossary entries, comment on existing definitions, and identify missing ones.
> (6) Make the glossary available online as hypertext, if possible.
> (7) If possible, provide support for managing the glossary in the intra- or Internet, e.g. by establishing a wiki where stakeholders can comment on definitions and suggest new glossary entries (see e.g. [Stricker et al. 2009]).

## Definition 17-6: Syntactic requirements pattern

Source: Ch. 17, §17.5.2 Syntactic Requirements Patterns, p. 325
Backs: Solution-oriented requirement

> The use of syntactic patterns for documenting requirements aims, right from the beginning, at avoiding mistakes that frequently occur when defining textual requirements. An example of a frequent mistake is the use of the passive voice. Syntactic requirements patterns define concrete syntactic structures for documenting requirements.

> *A syntactic requirements pattern defines a syntactic structure for documenting requirements in natural language and defines the meaning of each part of the syntactic structure.*

## Fig. 17-4: Syntactic requirements pattern with a condition

Source: Ch. 17, §17.5.2 Syntactic Requirements Patterns, p. 325
Backs: Functional requirement

> Fig. 17-4 Syntactic requirements pattern for documenting requirements with a condition [Rupp 2009]
>
> [&lt;When?&gt; &lt;Under what conditions?&gt;] THE SYSTEM &lt;system name&gt; { SHALL | SHOULD | WILL } { &lt;process&gt; | PROVIDE &lt;whom?&gt; WITH THE ABILITY TO &lt;process&gt; | BE ABLE TO &lt;process&gt; } &lt;object&gt; [&lt;additional details about the object&gt;]

Note: the figure is a diagram of alternative paths; the line above is our transcription of it, with `{ a | b }` for a choice of path and `[ ]` for the optional parts the figure brackets.

## The pattern's structural elements (Example 17-13)

Source: Ch. 17, §17.5.2 Syntactic Requirements Patterns, pp. 325–326
Backs: Functional requirement

> The syntactic requirements pattern consists of the following structural elements (see [Rupp 2009]):
>
> - *&lt;When&gt;*: This element of a requirement defines one or more logical or temporal conditions under which the function documented in the requirement shall be performed or provided.
> - *&lt;System name&gt;*: This element defines the name of the system which shall provide the documented function. This system is the grammatical subject of the sentence.
> - *"Shall/Should/…"*: This element indicates the importance of the requirement. For instance, the modal verb "shall" indicates a legally binding requirement, while "should" indicates a requirement that is highly recommended but would not make the system unacceptable if it is not implemented.
> - *&lt;Process&gt;*: This element indicates the required functionality (called the "process" in [Rupp 2009]). This functionality is documented by a full verb such as "print" or "transfer". The syntactic pattern depicted in Fig. 17-4 distinguishes three types of functionality and suggests a different pattern for each type. The first pattern (&lt;process&gt;) applies to requirements that document functionality that the system shall offer independently of interactions with users. The second pattern (PROVIDE &lt;whom?&gt; WITH THE ABILITY TO &lt;process&gt;) applies to requirements that document functionality that the system shall provide to specific users. The third pattern (BE ABLE TO &lt;process&gt;) is suggested for documenting functionality that the system shall perform as reactions to trigger events from other systems (see [Rupp 2009]).
> - *&lt;Object&gt;*: This element describes the object for which the functionality is required, such as the type of document to be printed (e.g. a tax form). The object as well as additional details about the object are documented after the process.

> **Example 17-13:** Documentation of requirements using a syntactic requirements pattern
>
> R114: If the glass break detector detects the damaging of a window, the system shall inform the head office of the security service.
>
> [&lt;When&gt;: If the glass break detector detects the damaging of a window] THE SYSTEM SHALL [&lt;Process&gt;: inform] [&lt;Object&gt;: the head office of the security service].

## Definition 18-1: Requirements attribute

Source: Ch. 18, §18.2 Defining Attributes for Requirements, p. 338
Backs: Requirements artefact

> A requirements attribute is defined by the attribute name, the associated semantics of the attribute, the range of values defined for the attribute, and the semantics of these values.

## Definition 18-2: Attribute scheme

Source: Ch. 18, §18.2 Defining Attributes for Requirements, p. 339
Backs: Requirements artefact

> An attribute scheme defines the attributes for a particular requirement type. For each attribute, the attribute scheme defines a unique attribute name, the semantics of the attribute, its range of values, and the semantics of the values.

> The definition of attribute schemes is typically domain-, project- and/or company-specific.

## Seven categories of requirements attributes

Source: Ch. 18, §18.3 Requirements Attributes, p. 340
Backs: Requirements artefact

> In the following, we structure the requirements attributes into seven categories: one category which subsumes the attributes needed for a unique identification of requirements and six categories derived from the requirements engineering framework presented in Chapter 4. For each category, we present the attributes that are, according to our experience, most important and most frequently used.

> The categories as well as the attributes suggested in the specific categories provide a good foundation for defining project- or domain-specific attribute schemes. […] Further attributes can be added when defining a specific attribute scheme, and the attribute definitions suggested in the following can be adapted. However, when adding new or changing existing attribute definitions it is important to define meaningful attribute names and ensure that the attribute semantics as well as ranges of values and value semantics are adequately defined.

## Tab. 18-1: Attributes for the identification of requirements artefacts

Source: Ch. 18, §18.3.1 Identification (Category 1), pp. 340–341
Backs: Requirements artefact

> The identifier of a requirement is typically a unique ID that unambiguously identifies the requirement. The name of a requirement should preferably characterise the content of the requirement and also be unique.

> | Attribute name | Semantics (outlined) | Range of values (outlined) | Semantics of values (outlined) |
> |---|---|---|---|
> | Identifier <<unique>> | An ID which ensures the unique identification of a requirements artefact | Identifier = [G\|S\|R] "-" Category "-" Number; Category = {Digit}; Number = {Digit}; Digit = [0\|1\|2\|…\|8\|9] | *G* ≡ Requirements artefact is a goal; *S* ≡ Requirements artefact is a scenario; *R* ≡ Requirements artefact is a solution-oriented requirement; *Category* ≡ Section where the artefact is defined; *Number* ≡ Number of the requirement in the category |
> | Name <<unique>> | Unique name characterising the requirement | Sequence of characters | Equal to the meaning of the name in natural language |

## Tab. 18-2: Attributes for documenting relationships between the requirement artefact and the context

Source: Ch. 18, §18.3.2 Context Relationships (Category 2), p. 341
Backs: Context facet, Responsible stakeholder, Using stakeholder

> | Attribute name | Semantics (outlined) | Range of values (outlined) | Semantics of values (outlined) |
> |---|---|---|---|
> | Source | Denominates the source or sources of the requirement | Stakeholders, documents, systems | Derived from the particular meaning of the context aspect (see Section 5.1) |
> | Context facet | Denominates the facet(s) which mainly influenced the definition of the requirement | "Subject facet" "Usage facet" "IT system facet" "Development facet" | Derived from the particular meaning of the context aspect (see Section 5.1) |
> | Reason | Denominates the reason why the requirement was defined | Document types (e.g. interview minutes, business plans) | Defined by the project- or company-specific document types |
> | Responsible person | Denominates the stakeholder responsible for this requirement | Stakeholder from a context facet | Derived from the particular meaning of the context aspect (see Section 5.1) |
> | Using stakeholders | Denominates the stakeholders who benefit from the requirement | Set of stakeholder identifiers | Derived from the stakeholder identifiers |

## Tab. 18-3: Attributes for defining documentation aspects

Source: Ch. 18, §18.3.3 Documentation Aspects (Category 3), pp. 342–343
Backs: Requirements artefact

> The third category comprises attributes for capturing information related to the documentation of the requirement. This includes the documentation and specification formats to be used for documenting the requirement, the documentation and specification rules to be considered as well as the status of validation of the documentation and specification aspects of the requirement (see Section 27.3).

> | Attribute name | Semantics (outlined) | Range of values (outlined) | Semantics of values (outlined) |
> |---|---|---|---|
> | Documentation formats | Denominates permissible formats for documenting this requirement | Natural language, UML or SysML models, scenario templates, goal templates | Derived from the meaning of the value assigned to the attribute |
> | Documentation rules | Denominates the rules to be considered when documenting this requirement | References to the documentation rules | Denominates the artefact (e.g. file) in which the documentation rules are defined |
> | Specification formats | Denominates permissible forms to be used for specifying this requirement | Natural language, UML or SysML models, scenario templates, goal templates | Derived from the respective meaning of the value assigned to the attribute |
> | Specification rules | Denominates the rules to be considered when specifying this requirement | References to the specification rules | Denominates the artefact (e.g. file) in which the specification rules are defined |
> | Validation status of the documentation | Denominates the current status of the validation of the documentation | "unchecked" "under examination" "partially checked" "checked" "in revision" "released" | *unchecked* ≡ the requirements artefact is not validated and it is not under examination; *under examination* ≡ the requirement is currently being validated; *partially checked* ≡ the requirement has been validated partially, but is currently not being checked; *checked* ≡ the validation of the requirement has been finished; *in revision* ≡ the requirements artefact is currently being revised; *released* ≡ the requirements artefact has been checked. Revisions have been integrated and validated. |
> | Validation status of the specification | Denominates the current status of the validation of the specification | "unchecked" "under examination" "partially checked" "checked" "in revision" "released" | See attribute "validation status of the documentation" |

## Tab. 18-4: Attributes for documenting content aspects

Source: Ch. 18, §18.3.4 Content Aspects (Category 4), pp. 343–344
Backs: Functional requirement, Quality requirement, Constraint

> These attributes include the requirement type (e.g. goal, scenario, functional requirement, quality requirement, or constraint), a brief overview of the requirement, additional information provided by the creator, the status of the content (e.g. idea, rough content) as well as cross references to other development artefacts. […] Since cross references can exist between any types of requirements, this attribute should be specialised by defining different types of cross references such as a cross reference between a super-goal and its sub-goals, or a cross reference between conflicting goals.

> | Attribute name | Semantics (outlined) | Range of values (exemplarily outlined) | Semantics of values (exemplarily sketched) |
> |---|---|---|---|
> | Requirement type | Describes the type of the requirement with regard to the chosen requirements classification scheme | "Functional requirement" "Quality requirement" … | *Functional requirement* ≡ requirement describing functional system aspects; *Quality requirement* ≡ requirement describing qualitative system aspects |
> | Short description | Briefly summarises the content of the requirement | Text in natural language | Derived from the meaning of the text in natural language |
> | Additional information | Contains additional information provided by the creator | Text in natural language | Derived from the meaning of the text in natural language |
> | Cross references | Describes the relationships to other development artefacts | References to requirements artefacts (e.g. goals, scenarios, solution-oriented requirements), and to development artefacts (e.g. components, test cases) | Derived from the respective meaning of the values assigned to the attribute |
> | Status of the content | Describes the completenes of the requirement content | "idea" "rough content" "detailed content" | *idea* ≡ content is sketchy and thus incomplete; *rough content* ≡ essential content is there but details are missing; *detailed content* ≡ the content is complete, including relevant details |
> | Validation status of the content | Describes the current status of the validation of content aspects of the requirement | "unchecked" "under examination" "partially checked" "checked" "in revision" "released" | See Tab. 18-3, attribute "Validation status of the documentation" |

## Tab. 18-5: Attributes for documenting negotiation aspects

Source: Ch. 18, §18.3.5 Negotiation Aspects (Category 5), pp. 344–345
Backs: Negotiation status

> | Attribute name | Semantics (outlined) | Range of values (outlined) | Semantics of values (outlined) |
> |---|---|---|---|
> | Negotiation status | Describes the current level of agreement about the artefact | "unknown" "conflicting" "in agreement" "agreed" | *unknown* ≡ it is not known whether a conflict exists about this requirement; *conflicting* ≡ there are known conflicts among the stakeholders with regard to this requirement; *in agreement* ≡ the requirement is currently subject to agreement; *agreed* ≡ the stakeholders have agreed upon the requirement |
> | Validation status of the achieved agreement | Denominates the current status of validation of the achieved agreement | "unchecked" "under examination" "partially checked" "checked" "in revision" "released" | See Tab. 18-3, attribute "Validation status of the documentation" |
> | Identified conflicts | Denominates identified conflicts about this requirement | Set of documented conflicts | Derived from the respective meaning of the values assigned to the attribute |
> | Decisions | States the decisions that were made to attain agreement on this requirement | Set of documented decisions in the context of negotiation | Derived from the respective meaning of the values assigned to the attribute |

## Tab. 18-6: Attributes for documenting validation aspects

Source: Ch. 18, §18.3.6 Validation Aspects (Category 6), pp. 345–346
Backs: Requirements artefact

> Note that the status of validation of the documentation, content, and negotiation aspects of a requirement is already captured by attributes defined in the corresponding attribute categories (see Sections 18.3.3–18.3.5).

> | Attribute name | Semantics (outlined) | Range of values (outlined) | Semantics of values (outlined) |
> |---|---|---|---|
> | Compliance with entry criteria | Describes whether the artefact already complies with the defined entry criteria for validation | "compliant" "not compliant" | *compliant* ≡ the requirements artefact fulfils the defined entry criteria for validation; *not compliant* ≡ the requirements artefact does not fulfil the defined entry criteria for validation |
> | Validation techniques | Denominates the techniques to be used for validating the requirement | Names of validation techniques, including references to the descriptions of the techniques | Derived from the meaning of each name of a validation technique |
> | Current validation step | Denominates the step of the validation technique currently being executed | Names of steps of the validation techniques | The denoted step is currently being executed to validate the requirement |
> | Overall validation status | Denominates the current overall status of validation, determined based on the three validation states concerning documentation, content, and agreement | "unchecked" "under examination" "partially checked" "checked" "in revision" "released" | See Tab. 18-3, attribute "Validation status of the documentation" |

## Tab. 18-7: Attributes for documenting the status information of a requirement

Source: Ch. 18, §18.3.7 Management Aspects (Category 7), pp. 346–347
Backs: Requirements artefact

> The requirements attributes risk, criticality, priority, and project status document different statuses about the requirement. For the attributes risk, criticality, and priority, different views can be documented; i.e. the semantics of the attribute has to be defined based on the actual view considered in the project. […] In addition, depending on the prioritisation technique used, criticality and risk can also be considered when defining the priority of a requirement (see Chapter 32).

> | Attribute name | Semantics (outlined) | Range of values (outlined) | Semantics of values (outlined) |
> |---|---|---|---|
> | Risk | Describes the risk associated with the requirement (e.g. regarding the schedule or the required resources). *Calculation: e.g. Risk = Probability of Occurrence × Impact* | "high" "medium" "low" "no" | For example, with regard to project planning: [*high* \| *medium* \| *low*] = the risk of this requirement in terms of meeting the deadlines defined in the project plan is high, medium, or low; *no* ≡ this requirement causes no risk for meeting the deadlines defined in the project plan |
> | Criticality | Criticality of the requirement, e.g. with regard to the risk of persons getting injured | "critical" "uncritical" | *critical* ≡ an error in the requirement (introduced e.g. during elicitation, documentation, or realisation) can result in a threat to the physical well-being of persons; *uncritical* ≡ an error in the requirement does not endanger the physical well-being of persons |
> | Priority | Describes, e.g. the importance of the requirement for achieving the overall goals defined for the system | "high" "medium" "low" | For example, for the success of the system: *high* ≡ realisation of the requirement is mandatory; *medium* ≡ realisation of the requirement is important; *low* ≡ realisation of the requirement is optional |
> | Stability | Measure of the probability that the requirement changes in the course of the project | "stable" "probably stable" "volatile" | *stable* ≡ change probability is close to zero (<2%); *probably stable* ≡ change probability is low (<30%); *volatile* ≡ change probability is high (≥30%) |
> | Life-cycle phase | Denominates the current phase in the life cycle of the requirement | "pre-concept" "specified" "development" "integration" "installation" "operation" "support" | *Pre-concept* ≡ requirement is not completely elicited/documented; *specified* ≡ requirement is completely elicited and specified; *development* ≡ requirement is the subject of design and implementation; *integration* ≡ requirement is being integrated into the existing system; *installation* ≡ requirement is being installed with the current system release; *operation* ≡ system release of the requirement is currently in operation; *support* ≡ requirement is currently subject of maintenance and support |

## Tab. 18-8: Attributes for documenting general management information

Source: Ch. 18, §18.3.7 Management Aspects (Category 7), pp. 347–348
Backs: Requirements artefact

> Such information includes, for example, the authors of the requirement, the current version of the requirement, the change history as well as the system release in which the requirement shall be or has been implemented.

> | Attribute name | Semantics (outlined) | Range of values (outlined) | Semantics of values (outlined) |
> |---|---|---|---|
> | Authors | Denominates the authors of the requirements artefact | Set of identifiers which refer to the authors of the artefact (e.g. initials, personnel IDs) | Derived from the meaning of the identifiers |
> | Version | Version of the requirement | Version = {Num} "." {Num}; Num = [0\|1\|2\|…\|8\|9] | The number before the separating dot is incremented, if milestones have been achieved or significant changes have been made. In the case of smaller changes, the number after the dot is incremented. |
> | Change history | Lists the changes performed to the requirement | Set of textual descriptions | Derived from the meaning of the individual textual descriptions |
> | System release | Denominates the release of the system in which this requirement is/will be realised | Set of system releases | The release number in which the requirement shall be realised or has been realised |
> | Estimated effort | Effort for realising the requirement estimated e.g. by applying an effort estimation model | Positive integer in person days | The value represents the effort in person days estimated for realising the requirement |
> | Current effort | Effort already spent for realising the requirement | Positive integer in person days | The value represents the effort in person days already spent on realising the requirement |
> | Estimated cost | Estimated cost for realising the requirement estimated e.g. by applying a cost estimation model | Positive integer in EUR | The value represents the estimated effort in EUR for realising the requirement |
> | Current cost | Amount already spent for realising the requirement | Positive integer in EUR | The value represents the expenses in a specific currency so far spent on realising the requirement |

## Templates for each requirement type

Source: Ch. 18, §18.4.1 Template-Based Documentation, p. 349
Backs: Requirements artefact, Functional requirement, Quality requirement, Constraint

> A template can be defined for each type of requirement (e.g. goal, scenario, functional requirement, quality requirement, constraint) by (selectively) reusing the attributes presented in Section 18.3. Furthermore, new attributes can be added and the reused ones can be adapted.

> In addition to goal, scenario, and use-case templates, also reference templates for functional requirements, quality requirements, and constraints can be defined.

> Due to the large amount of different kinds of information about requirements that can be documented, project-specific selection of the relevant attributes and thus a project-specific definition of the requirements templates is mandatory.

## Advantages of reference templates

Source: Ch. 18, §18.4.1 Template-Based Documentation, pp. 349–350
Backs: Requirements artefact

> - *Determining the required information*: Reference templates support the documentation of requirements. They define which kinds of information shall be documented for each type of requirements. In addition, they define the permissible attribute values and the semantics of the attributes and values.
> - *Detecting gaps*: If no values have been assigned to one or several attributes, the corresponding slots of the requirements in the template are empty. Template-based documentation thus facilitates detection of gaps in the documented requirements. Compared with an unstructured documentation, the detection of gaps requires significantly less effort.

## Basic and detailed documentation

Source: Ch. 18, §18.4.1 Template-Based Documentation, p. 350
Backs: Requirements artefact

> Moreover, a two-step procedure for the elicitation, negotiation, and validation of requirements can be established based on a simple categorisation of the attributes defined in the reference template. For this purpose, the attributes defined in the reference template are assigned to two categories:
>
> - *Basic documentation:* This category subsumes all attributes that are indispensable even for an initial sketch of a requirement.
> - *Detailed documentation:* This category subsumes all the additional attributes required for detailed documentation of the requirement.

> For example, during requirements elicitation, the stakeholders can first focus on the elicitation of the basic attributes for a set of requirements. After the basic attributes for all the elicited requirements have been defined to a sufficient extent, the stakeholders focus on the attributes defined in the second category (detailed documentation).

Note: §18.4.2 (information models, Fig. 18-6 and 18-7) isn't quoted; the sphinx-needs schema plays that role, and requirements models are deferred (decision 3).
