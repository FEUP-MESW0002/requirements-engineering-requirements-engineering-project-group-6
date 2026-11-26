# Pohl (2010): scenarios, ch. 9–12

Short verbatim quotes from Klaus Pohl, *Requirements Engineering: Fundamentals, Principles, and Techniques* (Springer, 2010), checked by eye against the page images. Each quote gives chapter, section and book page. "Intro" means the chapter's text before its first numbered section. A `Glossary:` line names the [GLOSSARY.md](../../../GLOSSARY.md) term the quote supports. Spelling and typos are the book's; `[…]` marks a cut.

## Definition

> A scenario describes a concrete example of satisfying or failing to satisfy a goal (or set of goals). It thereby provides more detail about one or several goals. A scenario typically defines a sequence of interaction steps executed to satisfy the goal and relates these interaction steps to the system context.

— Ch. 9, intro, p. 142 (repeating Definition 4-3, p. 54)

Glossary: Scenario

> Hence a scenario illustrates how goals are satisfied (or not satisfied) by means of a concrete sequence of interactions between the system and its users.

— Ch. 9, intro, p. 142

> Typical pieces of information about the context that are documented in scenarios are actors, roles, goals, preconditions, postconditions, resources, and locations (see [Pohl and Haumer 1997]).

— Ch. 9, §9.2, pp. 143–144

> Actors: Actors are persons or systems interacting with the system.

— Ch. 9, §9.2, p. 144

> Roles: A role characterises a specific class of actors.

— Ch. 9, §9.2, p. 144

> Precondition: Preconditions define conditions that must hold before executing the scenario in order to be able to execute the scenario.

— Ch. 9, §9.2, p. 144

> Postcondition: Postconditions define conditions that must hold, either within the system or in the system context, after executing the scenario […].

— Ch. 9, §9.2, p. 144

## Scenario types

> A scenario can be classified according to multiple different criteria such as its purpose, its contribution to goal satisfaction, or its abstraction level. In this chapter, we present different types of scenarios that result from applying different classification criteria. Note that, in many cases, it is possible to combine multiple classification criteria. Therefore, the presented scenario types are not mutually exclusive.

— Ch. 10, intro, p. 148

Glossary: Scenario type

### Current state and desired state (§10.1)

> A scenario can document either the current state or the desired state of the system and its context. This leads to the distinction between current-state and desired-state scenarios (see Section 10.1).

— Ch. 10, intro, p. 148

> Current-state scenarios support modelling an existing system in its context, whereas desired-state scenarios support modelling a desired system.

— Ch. 10, §10.1, p. 149

> Scenarios that are used to support the modelling of the current state are called indicative scenarios (see [Jackson 1995; Haumer et al. 1998]) or current-state scenarios.

— Ch. 10, §10.1, p. 149

> Scenarios documenting desired system usage are called optative scenarios or desired-state scenarios since they describe a desired but not yet implemented reality (see [Jackson 1995]).

— Ch. 10, §10.1, p. 149

### Positive and negative (§10.2)

> **Definition 10-1:** *Positive scenario*
>
> A positive scenario documents a sequence of interactions that satisfies a goal or set of goals associated with the scenario.

— Ch. 10, §10.2, p. 150

Glossary: Positive scenario

> **Definition 10-2:** *Negative scenario*
>
> A negative scenario documents a sequence of interactions that fails to satisfy a goal or set of goals associated with the scenario. A negative scenario can be either allowed or forbidden.

— Ch. 10, §10.2, p. 150

Glossary: Negative scenario

> Allowed, negative scenarios: In case of an allowed, negative scenario, the system is required to support the documented sequence of interactions even though some goals are not satisfied when executing this sequence.

— Ch. 10, §10.2, p. 150

Glossary: Negative scenario (allowed)

> Forbidden, negative scenarios: In case of a forbidden, negative scenario, the failure to satisfy the related goals cannot be tolerated, for instance, because the respective goals are critical for the system and/or its context. The execution of the sequence is regarded as a system failure. Such scenarios are also called failure scenarios. The stakeholders must take appropriate measures to prevent the execution of the sequence of interactions documented in a forbidden, negative scenario.

— Ch. 10, §10.2, p. 151

Glossary: Negative scenario (forbidden)

> We recommend using positive as well as negative scenarios in requirements engineering. Negative scenarios can be used to delimit positive scenarios, i.e. to make clear which possible interaction sequences do not satisfy the specified goals. Additionally, in case of a negative scenario, the stakeholders must define whether the negative scenario is allowed or forbidden.

— Ch. 10, §10.2, p. 151

### Misuse (§10.3)

> **Definition 10-3:** *Misuse scenario (misuse case)*
>
> A misuse scenario documents a sequence of interactions in which a hostile actor uses the system against the stakeholders' intention.

— Ch. 10, §10.3, p. 152

Glossary: Misuse scenario

> The execution of a misuse scenario represents a threat for the system, the stakeholders, or other systems in the context.

— Ch. 10, §10.3, p. 151

> Misuse scenarios are especially relevant when the system to be developed intrinsically deals with safety or security issues. Based on the elicited misuse scenarios, the requirements engineers can define safety and security requirements for such a system.

— Ch. 10, §10.3, p. 152

### Descriptive, exploratory and explanatory (§10.4)

> A descriptive scenario describes a process or workflow for the purpose of understanding its operations, involved agents, triggering events etc. (see [Rolland et al. 1998a]).

— Ch. 10, §10.4, p. 152

> An exploratory scenario is created to explore and evaluate possible, alternative solutions in order to support the selection of one alternative solution […].

— Ch. 10, §10.4, p. 153

> An explanatory scenario is created with the aim of explaining a goal, an alternative solution, or a sequence of interactions. An explanatory scenario typically includes rationales for the individual interactions as well as the sequence of interactions.

— Ch. 10, §10.4, p. 154

> **Hint 10-1:** *Descriptive, exploratory, and explanatory scenarios*
>
> - Use descriptive scenarios to illustrate the meaning of goals and requirements, and in particular, to detail innovative ideas as well as innovative solutions.
> - Use exploratory scenarios in order to support decision making. […]
> - Use explanatory scenarios to explain complex facts. […]

— Ch. 10, §10.4, p. 154

### Instance and type (§10.5)

> If the content of a scenario is at a concrete or instance level, the scenario is called an instance scenario. If a scenario is documented at an abstract or type level, it is called a type scenario (see [Carroll 1995]). The inputs and outputs of the interactions in a type scenario are types as well.

— Ch. 10, §10.5, p. 154

> An instance scenario describes a concrete (existing or envisioned) sequence of interactions between concrete actors.

— Ch. 10, §10.5, p. 155

> A type scenario abstracts from the concrete actors, inputs, and outputs of a specific sequence of interactions. A type scenario refers to types of actors such as the role of a person (e.g. "driver").

— Ch. 10, §10.5, p. 155

> In practice, typically, mixed scenarios are used. Mixed or hybrid scenarios contain content at both the instance and the type level.

— Ch. 10, §10.5, p. 156

> **Hint 10-2:** *Documenting the content of a scenario at the instance level*
>
> To determine whether the content of a scenario should be documented at the instance level, check:
>
> - whether a detailed consideration of the content is necessary because the content is not understood sufficiently well
> - whether there is a potential conflict regarding the content
> - whether the content is of particular importance

— Ch. 10, §10.5, p. 156

### System-internal, interaction and context (§10.6)

> **Definition 10-4:** *System-internal scenario (type A scenario)*
>
> A system-internal scenario documents only system-internal interactions, i.e. a sequence of interactions among different parts of a system.

— Ch. 10, §10.6, p. 157

> **Definition 10-5:** *Interaction scenario (type B scenario)*
>
> An interaction scenario documents interactions between the system and its actors (i.e. persons and systems in the context of the system).

— Ch. 10, §10.6, p. 158

> **Definition 10-6:** *Context scenario (type C scenario)*
>
> A context scenario documents the direct interactions between the system and its actors as well as additional context information that is relevant for the system usage or the system itself, e.g. interactions among the actors as well as the indirect users of the system.

— Ch. 10, §10.6, p. 159

> Type A scenarios are typically used during architectural design. They are developed based upon type B and type C scenarios […].

— Ch. 10, §10.6, p. 158

> **Hint 10-3:** *Type A, type B, and type C scenarios*
>
> - Always use context scenarios (type C) in requirements engineering, if possible, i.e. enrich the scenarios with context information.
> - Document the important context aspects in context scenarios and thereby relate the solution-oriented requirements to the context. […]
> - Derive system-internal scenarios (type A) from the context scenarios (type C) to support architectural design, […].

— Ch. 10, §10.6, p. 161

### Main, alternative and exception (§10.7)

> Typically, a goal can be satisfied in different ways. Hence, for a specific goal or set of goals, several scenarios exist, all of which satisfy these goals. With respect to a specific goal or set of goals, one can differentiate between the main scenario, alternative scenarios, and exception scenarios.

— Ch. 10, §10.7, p. 161

> **Definition 10-7:** *Main scenario*
>
> The main scenario documents the sequence of interactions that is normally executed in order to satisfy a specific set of goals.

— Ch. 10, §10.7, p. 161

Glossary: Main scenario

> **Definition 10-8:** *Alternative scenario*
>
> An alternative scenario documents a sequence of interactions that can be executed instead of the main scenario and that results in the satisfaction of the goals that are associated with the main scenario.

— Ch. 10, §10.7, p. 161

Glossary: Alternative scenario

> **Definition 10-9:** *Exception scenario*
>
> An exception scenario documents a sequence of interactions that is executed instead of the interactions documented in another scenario (main, alternative, or exception scenario) when an exceptional event occurs. As a consequence of the exceptional event, one or multiple goals associated with the original scenario cannot be satisfied.

— Ch. 10, §10.7, p. 162

Glossary: Exception scenario

> However, by executing the exception scenario, the system tries to satisfy the goals associated with the scenario to the extent that is achievable after the exceptional event has occured. Note that exception scenarios are still scenarios that the system must support (see Section 10.2).

— Ch. 10, §10.7, p. 162

> Independently of the choice of how alternative and exception scenarios are documented, we recommend relating each alternative and exceptional scenario to the corresponding main scenario.

— Ch. 10, §10.7, p. 163

> **Hint 10-4:** *Main, alternative, and exception scenarios*
>
> - For each main scenario, define the alternative scenarios that must be supported by the system.
> - In addition, define known exception scenarios in order to account for known error conditions.
> - Document which interaction steps in the main scenario are replaced by an alternative scenario.
> - Document the conditions under which an exception scenario shall be executed.

— Ch. 10, §10.7, p. 163

## Documenting scenarios

> **Hint 11-2:** *Structured documentation of scenarios*
>
> Use the tabular style for the final documentation of main, alternative, and exception scenarios. Number the individual interaction steps and enter them into the column corresponding to the actor who initiates the interaction or who is responsible for the interaction step.

— Ch. 11, §11.2, p. 170

> Reference templates support the structured documentation of the interaction sequence of a scenario (see Section 11.2.1) as well as the context information (see Section 9.2) and the management information (see Section 18.3) of the scenario.

— Ch. 11, §11.2.2, p. 171

### Tab. 11-2: Template for documenting a scenario in natural language

Ch. 11, §11.2.2, pp. 171–172. Transcribed in full; the bullet lists in rows 12, 13 and 17 are the book's checkboxes.

| No. | Section | Content/Explanation |
|---|---|---|
| 1 | Identifier | Unique identifier of the scenario |
| 2 | Name | Unique name of the scenario |
| 3 | Author | Names of the authors who have worked on the scenario description |
| 4 | Version | Current version number of the scenario |
| 5 | Change history | List of the changes applied to the scenario including, for each change, the date of the change, the version number, the author, and, if necessary, the reason for and the subject of the change |
| 6 | Priority | Indication of the importance of the described scenario according to the prioritisation technique used |
| 7 | Criticality | Criticality of the scenario, e.g. for the success of the system |
| 8 | Source | Denomination of the source ([stakeholder \| document \| system]) from which the scenario stems |
| 9 | Responsible stakeholder | The stakeholder responsible for the scenario |
| 10 | Short description | Concise description of the scenario (approximately 1/4 page) |
| 11 | Scenario type | Classification of the scenario based on the scenario types presented in Chapter 10, e.g. context, interaction, or system-internal scenario |
| 12 | Goal(s) | Goal(s) that shall be satisfied by executing the scenario including identifiers pointing to the associated goal definitions<br><br>*Relevant rules* (see Section 11.4):<br>• Name the goal of the scenario explicitly (rule 10)<br>• Focus on the achievement of the goal (rule 11)<br><br>*Rules for documenting goals* (see Section 8.2):<br>• Document goals concisely (rule 1)<br>• Use the active voice (rule 2)<br>• Document the stakeholder's intention precisely (rule 3)<br>• Decompose high-level goals into more concrete sub-goals (rule 4)<br>• State the additional value of the goal (rule 5)<br>• Document the reasons for introducing a goal (rule 6)<br>• Avoid defining unnecessary restrictions (rule 7) |
| 13 | Actors | Indication of the primary actor and other actors<br><br>*Relevant rules* (see Section 11.4):<br>• Name the actors explicitly (rule 9) |
| 14 | Precondition | A list of necessary prerequisites that need to be fulfilled before the execution of the scenario can be initiated |
| 15 | Postcondition | A list of conditions that hold after execution of the scenario |
| 16 | Result | Description of the outputs that are created during execution of the scenario |
| 17 | Scenario steps | Detailed interaction sequence of the scenario: narrative/sequentially numbered/tabular<br><br>*Relevant rules* (see Section 11.4):<br>• Use the present tense (rule 1)<br>• Use the active voice (rule 2)<br>• Use the subject–predicate–object (SPO) sentence structure (rule 3)<br>• Avoid modal verbs (rule 4)<br>• Only one interaction per sentence (rule 5)<br>• Number each scenario step (rule 6)<br>• Only one sequence of interactions per scenario (rule 7)<br>• Describe the scenario from the "view from afar" (rule 8)<br>• Explicitly name the actors (rule 9)<br>• Focus on illustrating the satisfaction of the goal (rule 11) |
| 18 | Qualities | Cross references to quality requirements |
| 19 | Relationships to other scenarios | Relationships of the scenario to other scenarios |
| 20 | Supplementary information | Additional information regarding this scenario |

> The scenario attributes defined in this template comprise:
>
> - Attributes for the identification of scenarios (rows 1–2)
> - Management attributes (rows 3–7)
> - Attributes for documenting the reference to the system context (rows 8–9)
> - Attributes for documenting general content aspects (rows 10 and 20)
> - Specific scenario attributes (rows 11–19), i.e. the scenario type (row 11), the association to goals (row 12), the actors of the scenario (row 13), pre- and post-conditions (rows 14–15), the result of the scenario (row 16), the scenario steps (row 17), the reference to quality requirements (row 18) as well as the relationships to other scenarios (row 19)

— Ch. 11, §11.2.2, p. 172

> Prior to documenting scenarios using the reference template, it may be necessary to adapt the template. For instance, the stakeholders may have to define additional slots (i.e. attributes) due to specific needs of the organisation or project such as project size, project risk, liability laws, or process standards.

— Ch. 11, §11.2.2, p. 172

### Hint 11-3

> **Hint 11-3:** *Systematic documentation of scenarios*
>
> - Avoid filling in all attributes of a scenario right away.
> - Elicit an initial set of basic scenarios, i.e. fill in only the basic attributes identifier, name, source, responsible stakeholder, short description, and scenario type.
> - Relate each scenario with the goals that are satisfied by the scenario.
> - Validate that all relevant scenarios have been elicited, e.g. by checking that each goal defined for the system is satisfied by some scenario.
> - Document the missing scenarios as described in the second step.
> - Complete the basic scenarios by filling in the remaining slots of the scenario template.
>
> *Note*: When eliciting an initial set of scenarios, you may gather information about a scenario that is beyond the scope of a basic scenario. In this case, do not discard the information but document it for later use.

— Ch. 11, §11.2.2, p. 174

### The eleven rules (§11.4)

> In the following, we present 11 rules that have proven useful in supporting the documentation of scenarios in natural language. We subdivide the rules into:
>
> - Rules concerning the language and grammar of scenarios
> - Rules concerning the structure of scenarios
> - Rules concerning the content of scenarios

— Ch. 11, §11.4, p. 178

Language and grammar rules:

> **Rule 1:** *Use the present tense when documenting scenarios.* Scenarios document exemplary courses of interactions. The description of the interactions is more vivid and comprehensible if the present tense is used.

— Ch. 11, §11.4, p. 178

> **Rule 2:** *Use the active voice when documenting scenarios.* Using the active voice makes clear who acts or initiates an interaction. Documenting scenario steps using the active voice guarantees that each scenario step clearly and unambiguously states the responsible actor. Thereby, the documented scenario assigns each action to the responsible person or system and hence avoids ambiguity concerning the initiator of an interaction.

— Ch. 11, §11.4, p. 179

> **Rule 3:** *Use the subject–predicate–object (SPO) sentence structure.* This simple sentence structure eases reading the scenario and supports focussing on the essential parts of the scenario.

— Ch. 11, §11.4, p. 179

> **Rule 4:** *Avoid modal verbs.* Modal verbs express that an interaction is possible rather than that it happens. This contradicts the exemplary character of scenarios and should hence be avoided.

— Ch. 11, §11.4, p. 179

Structure rules:

> **Rule 5:** *Clearly separate each interaction from other interactions.* Avoid describing several interactions within the same sentence. By adhering to this rule, the individual interactions can be numbered, identified, and referenced more easily.

— Ch. 11, §11.4, p. 180

> **Rule 6:** *Number each scenario step.* The unique numbering of the individual scenario steps improves the clarity of the scenario and facilitates referencing the scenario steps.

— Ch. 11, §11.4, p. 180

Content rules:

> **Rule 7:** *Only one interaction sequence per scenario.* Describe only a single sequence of interactions in each scenario. Avoid merging a main scenario or an alternative scenario with other alternative or exception scenarios. Alternative and exceptional sequences should be described in separate scenarios.

— Ch. 11, §11.4, p. 180

> **Rule 8:** *Describe scenarios from the view of an outsider ("view from afar").* Avoid the description of details that are not necessary for a scenario. For example, abstain from detailed description of internal system workflows (i.e. type A scenarios, see Section 10.6), if the main task is to define the interactions between the user and the system.

— Ch. 11, §11.4, p. 181

> **Rule 9:** *Explicitly name the actors involved.* The actors involved in a scenario should be named explicitly in the scenario description. In this way, misunderstandings regarding the acting persons or systems are avoided. Sentences in the active voice support the explicit naming of actors in a scenario (see rule 2). The requirements engineers should also make clear which actor initiates the interaction and which actor is affected by the interaction. Adhering to rule 3 supports a clear distinction between the initiating and the affected actors in a scenario.

— Ch. 11, §11.4, p. 182

> **Rule 10:** *Explicitly state the goal of the scenario.* Scenarios describe the satisfaction or failure to satisfy a goal. Document for each scenario, which goal or goals are satisfied by executing the scenario (see Example 11-12).

— Ch. 11, §11.4, p. 182

> **Rule 11:** *Focus on illustrating how the goal is satisfied by the scenario.* Document how the scenario satisfies the goal that is related to this scenario (see rule 10) or fails to satisfy the goal. Avoid documenting unnecessary information, i.e. information that does not contribute to illustrating the satisfaction of the goal (see Example 11-12).

— Ch. 11, §11.4, p. 183

> **Hint 11-6:** *Eleven rules for documenting scenarios*
>
> Language and grammar of the scenario
> - Rule 1: Use the present tense.
> - Rule 2: Use the active voice.
> - Rule 3: Use the subject–predicate–object (SPO) sentence structure.
> - Rule 4: Avoid modal verbs.
>
> Structure of the scenario:
> - Rule 5: Only one interaction per sentence.
> - Rule 6: Number each scenario step.
>
> Content of the scenario
> - Rule 7: Only one sequence of interactions per scenario.
> - Rule 8: Describe the scenario from the "view from afar".
> - Rule 9: Explicitly name the actors.
> - Rule 10: Explicitly state the goal of the scenario.
> - Rule 11: Focus on illustrating the satisfaction of the goal.

— Ch. 11, §11.4, p. 183

## How goals and scenarios relate

> Goal–scenario–coupling (see e.g. [Rolland et al. 1999]) means that goals and scenarios are developed together in a complementary way. Goal–scenario–coupling aims to bridge the gap between the stakeholders' intentions and the requirements for the system.

— Ch. 9, intro, p. 142

> Figure 12-1 illustrates the most important interdependencies between goals and scenarios. These interdependencies are the key motivation for coupling goals and scenarios in requirements engineering […].

— Ch. 12, §12.3, p. 202

Fig. 12-1 (p. 202), *Interdependencies between goals and scenarios*, labels the arrows: goals "…initiate and influence the definition of…" scenarios (Section 12.3.1) and "…classify…" scenarios (Section 12.3.2); scenarios "…illustrate satisfaction…" of goals (Section 12.3.3), "…lead to the refinement of…" (Section 12.3.4), "…lead to the identification of new…" (Section 12.3.5) and "…lead to the revision of…" goals (Section 12.3.6).

> In order to improve the stakeholders' understanding of a goal, scenarios are developed for this goal. These scenarios describe exemplary interaction sequences that lead either to the satisfaction of the goal or to failure to satisfy the goal. Hence, a goal initiates the definition of scenarios (see Fig. 12-2).

— Ch. 12, §12.3.1, p. 202

> If goals in the goal model change, this leads to a change of the associated scenarios in the majority of cases.

— Ch. 12, §12.3.1, p. 203

> Scenarios illustrate the satisfaction of goals or the failure to satisfy some goals. Hence, each scenario can be related to the goals that are (partly or fully) satisfied by the scenario. These goals can be used to classify the scenarios […].

— Ch. 12, §12.3.2, p. 203

> - *Scenarios documenting the satisfaction of the goal*: This set or class of scenarios can be determined by considering the scenarios of types "main" and "alternative" that are related to a specific goal.
> - *Scenarios documenting the failure to satisfy the goal*: This set of scenarios can be determined by considering the scenarios of type "exception" that are related to a specific goal.
> - *Scenarios documenting system usage violating the goal*: This set of scenarios can be determined by considering the scenarios of type "misuse" that are related to a specific goal.

— Ch. 12, §12.3.2, p. 203

> Illustrating the satisfaction of goals by means of scenarios often leads to the elaboration of the goals. The elaboration of scenarios and the associated elaboration of goals support the stakeholders' learning process and improve the understanding of the requirements.

— Ch. 12, §12.3.4, p. 204

> The elaboration of goals includes the following cases […]:
>
> - Goal decomposition, i.e. the identification of new sub-goals
> - Identification of new, independent goals
> - Revision or removal of existing goals

— Ch. 12, §12.3.4, p. 205
