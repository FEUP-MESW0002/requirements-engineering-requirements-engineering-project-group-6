# Pohl (2010): solution-oriented requirements

Verbatim quotes from Klaus Pohl, *Requirements Engineering: Fundamentals, Principles, and Techniques* (Springer, 2010), checked by eye against the page images. Work from these instead of the book. `[…]` marks an omission; page numbers are the book's own. `Backs:` names the [glossary](../../../GLOSSARY.md) terms a quote supports.

The three requirement types are defined in ch. 2, which ch. 13 builds on, so their quotes cite ch. 2.

## The three requirement types

Source: Ch. 2, §2.2 Requirement Types, p. 17
Backs: Solution-oriented requirement, Functional requirement, Quality requirement, Constraint

> In the literature and many requirements engineering standards, although sometimes named slightly differently, the following three main types of requirements are differentiated (see e.g. [IEEE 830-1998; Lauesen 2002; Robertson and Robertson 2006; Sommerville 2007; Wiegers 2003]):
>
> - Functional requirements (see Section 2.2.1)
> - Quality requirements (see Section 2.2.2)
> - Constraints (see Section 2.2.3)
>
> In the following sub-sections, we explain each of these three requirement types. Furthermore, in our framework for requirements engineering, we consider goals and scenarios as essential types of requirements artefacts in addition to the three requirement types stated above (see Section 4.6).

## Definition 2-3: Functional requirements

Source: Ch. 2, §2.2.1 Functional Requirements, p. 17
Backs: Functional requirement

> Functional requirements specify the functionality the system shall provide to its users (persons or other systems; see Definition 2-3).

> *Definition 2-3: Functional requirements*
>
> "These [functional requirements] are statements of services the system should provide, how the system should react to particular inputs and how the system should behave in particular situations. In some cases, the functional requirements may also state what the system should not do. […]
>
> […] When expressed as user requirements, the requirements are usually described in a fairly abstract way. However, functional system requirements describe the system function in detail, its inputs and outputs, exceptions, and so on."
>
> [Sommerville 2007]

> Example 2-2: Functional requirement
>
> R31 If a sensor detects that a glass pane is damaged or broken, the system shall inform the security company.

## Functional requirements are mostly solution-oriented

Source: Ch. 2, §2.2.1 Functional Requirements, p. 18
Backs: Solution-oriented requirement, Functional requirement

> The requirements defining the data, functions, and behaviour of the system are, in most cases, solution-oriented requirements since they are defined in a way that mainly supports the realisation of the system (see Section 4.6 and Chapter 13, respectively, for a detailed explanation). In contrast to this, goals are defined in a solution-neutral way (see Section 4.6.1).

## Definition 2-4: Quality requirement

Source: Ch. 2, §2.2.2 Quality Requirements, p. 18
Backs: Quality requirement

> Quality requirements define quality properties of the system to be developed, e.g. the performance of the system, its reliability, or its stability. Often, a quality requirement defines a quality which affects the entire system. However, a quality requirement may also define quality properties for a particular service, function, or system component.

> *Definition 2-4: Quality requirement*
>
> A quality requirement defines a quality property of the entire system or of a system component, service, or function.

## Tab. 2-1: Quality properties of a system

Source: Ch. 2, §2.2.2 Quality Requirements, pp. 18–19
Backs: Quality requirement

Fig. 2-1 (p. 18) sorts the properties into those "Important primarily to users" (availability, efficiency, flexibility, integrity, interoperability, reliability, robustness, usability) and those "Important primarily to developers" (maintainability, portability, reusability, testability).

> This taxonomy is, however, not exhaustive, i.e. there are also other types of quality requirements that may be important for a project, such as performance or safety requirements. When defining quality requirements, the relationships among the different types of quality requirements must be considered. For instance, efficiency requirements are often in conflict with other requirements such as flexibility and portability requirements.

> Tab. 2-1 Quality properties of a system as defined in [Wiegers 2003]
>
> | Quality property | Short description |
> |---|---|
> | Availability | Availability refers to the percentage of time during which the system is actually available for use and fully operational. |
> | Efficiency | Efficiency is a measure of how well the system utilises hardware resources such as processor time, memory, or communication bandwidth. |
> | Flexibility | Flexibility indicates how much effort is needed to extend the system with new capabilities. |
> | Integrity | Integrity denotes how well the system is protected against unauthorised access, violations of data privacy, information loss, and infections through maleficent software. |
> | Interoperability | Interoperability indicates how easily the system can exchange data or services with other systems. |
> | Reliability | Reliability is the probability of the system executing without failure for a specific period of time. |
> | Robustness | Robustness is the degree to which a system or component continues to function correctly when confronted with invalid inputs, defects in connected systems or components, or unexpected operating conditions. |
> | Usability | Usability measures the effort the user requires to prepare input for, operate, and interpret the output of the system. |
> | Maintainability | Maintainability indicates how easy it is to correct a defect or make a change in the system. |
> | Portability | Portability relates to the effort it takes to migrate a system or component from one operating environment to another. |
> | Reusability | Reusability indicates the extent to which a component can be used in systems other than the one for which it was initially developed. |
> | Testability | Testability refers to the ease with which the software components or integrated system can be tested to find defects. |

## Avoid the term "non-functional requirement"

Source: Ch. 2, §2.2.2 Quality Requirements ("Non-functional Requirements"), pp. 19–20
Backs: Quality requirement, Functional requirement

> We strongly recommend not using the term "non-functional requirement" for several reasons. Most non-functional requirements described in the literature, as well as most requirements categorised as non-functional in requirements specifications in practice are in fact underspecified requirements. When looking at so-called non-functional requirements more carefully, two types of non-functional requirements can be identified:
>
> - *Underspecified functional requirements*: Quite often a non-functional requirement documents an underspecified functional requirement. In such a case, we strongly recommend refining the underspecified functional requirement, i.e. defining it in more detail as a (set of) functional requirement(s) and, if required, with additional quality requirements.
> - *Quality requirements*: Besides the underspecified functional requirements, the so-called non-functional requirements also document quality requirements. In other words, the requirements which remain after separating out the underspecified functional requirements are quality requirements. As explained above, quality requirements define required quality properties of the entire system or of system components, services, or functions (see Definition 2-4).
>
> Summarising, a non-functional requirement is either an underspecified functional requirement or a quality requirement (see Fig. 2-2).

Note: the right margin of p. 20 is cut off in the scan; the line ends above follow the OCR and p. 19's wording.

## Example 2-3 and 2-4: refining "The system shall be secure"

Source: Ch. 2, §2.2.2 Quality Requirements ("Non-functional Requirements"), pp. 20–21
Backs: Functional requirement, Quality requirement

> R12 The system shall be secure.

> Moreover, there is no way to objectively prove or check whether requirement R12 is realised correctly in the final system.
>
> Non-functional requirements that conceal underspecified functional requirements should therefore be refined. […] By refining the original, underspecified requirement, the functionality and quality expected from the system are clearly defined.

> R12.1 Each user must log in to the system with his user name and password prior to using the system. (*functional requirement*)
> R12.2 The system shall remind the user every four weeks to change the password. (*functional requirement*)
> R12.3 When the user changes his password, the system shall validate that the new password is at least eight characters long and contains alphanumeric characters. (*functional requirement*)
> R12.4 The user passwords stored in the system must be protected against password theft. (*quality requirement - integrity*)

## Hint 2-1: How to deal with "non-functional" requirements

Source: Ch. 2, §2.2.2 Quality Requirements ("Non-functional Requirements"), pp. 21–22
Backs: Quality requirement, Functional requirement

> We thus strongly recommend avoiding the category of "non-functional" requirements when writing specifications. Where a requirement is declared as "non-functional" in a specification, we recommend carefully checking this requirement (see also Hint 2-1).

> *Hint 2-1: How to deal with "non-functional" requirements*
>
> - Avoid the category "non-functional" requirements in the requirements specification.
> - Instead, differentiate between functional requirements and (specific types of) quality requirements (see Fig. 2-1).
> - "Non-functional" requirements often conceal underspecified functional requirements.
> - Only a few of the so-called non-functional requirements are actually quality requirements.
> - For each "non-functional" requirement, check whether it represents an underspecified functional requirement and, if so, refine it adequately.

> If a "non-functional" requirement represents a quality requirement, also the quality requirement can be underspecified. In this case, the underspecified quality requirement needs to be refined as well.

## Definition 2-5: Constraint

Source: Ch. 2, §2.2.3 Constraints, p. 22
Backs: Constraint

> Constraints either restrict the development process or the properties of the system to be developed. Constraints are typically superimposed by other organisational processes (e.g. time or resource constraints from project management) or by the environment or context in which the system shall operate (see Part II for a detailed description of the system context). Constraints can thus typically not be changed by the stakeholders involved in the requirements engineering process.

> *Definition 2-5: Constraint*
>
> A constraint is an organisational or technological requirement that restricts the way in which the system shall be developed.
>
> based on [Robertson and Robertson 2004]

> A constraint can affect the system itself (e.g. it may demand or restrict a system function) or the development process of the system (e.g. the process model to be used).

Note: the right margin of p. 22 is cut off in the scan; the line ends follow the OCR of the same page.

## Solution-oriented requirements: a single, consolidated view

Source: Ch. 13, intro, p. 214
Backs: Solution-oriented requirement

> Solution-oriented requirements define the properties and features to be fulfilled by the system. Compared with goals and scenarios, solution-oriented requirements are defined in more detail. Goals and scenarios may document different views which are partly in conflict with each other, see e.g. conflicting goals (Section 7.4) and exploratory scenarios (Section 10.4). In contrast, solution-oriented requirements should document a single, consolidated view and be conflict free. In other words, any existing conflicts should be resolved prior to developing the system.

## Three perspectives on solution-oriented requirements

Source: Ch. 13, §13.1 Three Perspectives on a Solution, p. 215
Backs: Solution-oriented requirement

> We refer to the data, the functional, and the behavioural perspectives outlined above as the three traditional requirements perspectives. Each of these three perspectives represents a specific view on the software solution. Over the years, modelling languages have been developed to support the documentation of solution-oriented requirements within each perspective. We present some well-established modelling techniques for solution-oriented requirements in Chapter 14. A requirement defined within one of these perspectives (data, function, or behaviour) always partially defines an intended solution at a conceptual level. We therefore call such requirements solution-oriented requirements.

## Key differences from goals and scenarios

Source: Ch. 13, §13.2.1 Key Differences, pp. 216–217
Backs: Solution-oriented requirement, Goal, Scenario

> We characterise the key differences between solution-oriented requirements, goals, and scenarios based on five typical characteristics of these three artefact types:
>
> - *Agreement*: There is usually no complete agreement about goals. […] In contrast, the solution-oriented requirements defined for the system should be agreed on by all stakeholders.
> - *Completeness*: Goals state the desired, essential properties of the system but do not define the details of each property. Scenarios typically do not define all possible sequences of interactions between the system and the context. They define exemplary, characteristic interaction sequences for satisfying the defined goals. In contrast, the solution-oriented requirements defined for a system should be as complete as possible. […] Solution-oriented requirements must define all relevant details for implementing and testing the system.
> - *Conflicts*: While goals typically contain conflicts (see Chapter 7), the solution-oriented requirements defined for the system should be free of conflicts. Thus, the stakeholders must resolve the conflicts that emerge during the requirements engineering process and decide which solution-oriented requirements are to be fulfilled by the system. […]
> - *Level of detail*: In contrast to goals and scenarios, solution-oriented requirements should be defined at a level of detail that facilitates the unambiguous realisation of the system. Compared with goals and scenarios, solution-oriented requirements thus contain far more detail.
> - *Intended solution*: Goals are defined independently of the intended solution, i.e. in a solution-neutral way. In contrast, solution-oriented requirements typically partly specify the intended solution and thus severely restrict the solution space. […] Moreover, solution-oriented requirements should not be neglected or ignored when developing (deriving) the software solution. In contrast, the scenarios defined during requirements engineering need not necessarily be realised by the system.

## Key relationships: eliciting requirements from scenarios and goals

Source: Ch. 13, §13.2.2 Key Relationships, pp. 218–219
Backs: Solution-oriented requirement, Goal, Scenario

> Goals and scenarios are an excellent foundation for eliciting and validating solution-oriented requirements (see e.g. [Van Lamsweerde and Willemet 1998; Van Lamsweerde 2009, Haumer et al. 1998]). Figure 13-2 depicts the key relationships between goals, scenarios, and solution-oriented requirements:
>
> - *Elicitation of solution-oriented requirements*: Solution-oriented requirements can be elicited from scenarios (and partially from goals) by analysing the scenarios and thereby identifying which particular solution-oriented requirement must be achieved to fulfil the scenarios.
> - *Refinement of solution-oriented requirements*: Scenarios and goals facilitate the refinement of solution-oriented requirements. […]
> - *Validation of solution-oriented requirements*: Scenarios and goals facilitate the validation of solution-oriented requirements (see Section 27.7). For example, one can check whether each solution-oriented requirement contributes (positively or negatively) to a specific goal and thereby avoid "gold plating". Furthermore, the stakeholders can check whether the solution-oriented requirement is in conflict with a defined scenario. […]
> - *Identification of new goals and scenarios*: Vice versa, the elicitation and definition of solution-oriented requirements (directly from stakeholders or other sources) can lead to the identification of new scenarios and/or goals which the system should fulfil as well as to a refinement of existing scenarios and goals.

> However, solution-oriented requirements are also elicited from other sources (see Section 6.2).

Note: footnote 3 on p. 219: "Gold plating refers to defining and implementing unnecessary features and requirements (see e.g. [Robertson and Robertson 2006])."

## Documenting quality requirements

Source: Ch. 14, §14.4 Documenting Quality Requirements in the Three Perspectives, pp. 263–264
Backs: Quality requirement

> Quality requirements such as the accuracy or performance of a system function can be documented in all three perspectives. Quality requirements can be documented in the three perspectives, for example, by:

> - *Adding quality requirements as notes*: Quality requirements can also be documented by annotating the model elements using textual notes. For example, if a function shall provide results with a specific accuracy or within a specific time, these quality requirements can be annotated in a data flow diagram using textual notes. However, in contrast to the other possibilities for documenting quality requirements, these textual notes have no defined syntax and semantics. In other words, the quality requirements are documented as comments and not as dedicated model elements.

Note: the list's other three ways (built-in language constructs such as MSC timers and timed automata, UML profiles, and the SysML requirements diagram) all need a requirements model, which is deferred (decision 3). Section 14.4 says nothing about natural-language quality requirements beyond this.
