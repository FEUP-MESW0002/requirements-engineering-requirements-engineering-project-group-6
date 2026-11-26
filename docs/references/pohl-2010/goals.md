# Pohl (2010): goals

Verbatim quotes from Klaus Pohl, *Requirements Engineering: Fundamentals, Principles, and Techniques* (Springer, 2010), checked by eye against the page images. Work from these instead of the book. `[…]` marks an omission; page numbers are the book's own. `Backs:` names the [glossary](../../../GLOSSARY.md) terms a quote supports.

## Goal (Definition 4-2) and levels of abstraction

Source: Ch. 7, §7.2 The Term "Goal", p. 107
Backs: Goal, Goal level, Sub-goal

> We already defined the term "goal" in Definition 4-2 on Page 53 as follows:
>
> *A goal is an intention with regard to the objectives, properties, or use of the system.*
>
> Goals can be defined at different levels of abstraction. High-level goals may define, for instance, objectives that are related to the company strategy or the product strategy. The successive decomposition (also called refinement) of these high-level goals into sub-goals (see Section 7.3) performed during the requirements engineering process results in more concrete goals which define the stakeholders' intention with regard to the use of the system and specific system properties. The refined goals may refer to both functional and quality properties of the system and its services.

Note: ch. 7–8 don't name the levels. Tab. 8-1 only asks for an "identifier for the abstraction level", and Tab. 8-2 uses "System level". The glossary's product, system and usage levels are the team's names for the range this passage describes.

## Goals refine the vision; AND/OR decomposition

Source: Ch. 7, §7.3 AND/OR Goal Decomposition, p. 107
Backs: Sub-goal, AND-decomposition, OR-decomposition

> The system vision (see Section 4.1) typically defines the top-level goal for the system. All other goals should thus refine the system vision. The refinement of a goal is also called "goal decomposition". There are two kinds of goal decomposition (see e.g. [Bubenko et al. 1994; Dardenne et al. 1993; Mylopoulos et al. 1999]):
>
> - *AND-decomposition of a goal*: The decomposition of a super-goal G into a set of sub-goals G<sub>1</sub>,…,G<sub>n</sub> with n ≥ 2 is an AND-decomposition if and only if all sub-goals G<sub>1</sub>,…,G<sub>n</sub> must be satisfied in order to satisfy the super-goal G.
> - *OR-decomposition of a goal*: The decomposition of a super-goal G into a set of sub-goals G<sub>1</sub>,…,G<sub>n</sub> with n ≥ 2 is an OR-decomposition if and only if satisfying one of the sub-goals G<sub>1</sub>,…,G<sub>n</sub> is sufficient for satisfying the super-goal G.

## Example 7-1: AND-decomposition of a goal

Source: Ch. 7, §7.3 AND/OR Goal Decomposition, p. 108
Backs: AND-decomposition

> The following goal G has been defined for a navigation system: "comfortable and fast navigation to the destination". The goal G is decomposed into the following three sub-goals by means of an AND-decomposition:
>
> G<sub>1</sub>: Easy entry of the destination
> G<sub>2</sub>: Automatic routing according to user-specific parameters
> G<sub>3</sub>: Displaying of traffic jams and automatic re-routing to avoid traffic jams

## OR-decomposition documents alternatives (Example 7-2)

Source: Ch. 7, §7.3 AND/OR Goal Decomposition, p. 108
Backs: OR-decomposition

> Hence, the OR-decomposition of a goal G is used to document alternative possibilities for satisfying a goal.

> The goal G "ability to localise the position of the car" is decomposed by an OR-decomposition into the following two sub-goals:
>
> G<sub>1</sub>: Localisation of the car via cell phone
> G<sub>2</sub>: Localisation of the car via GPS

## Goal dependencies

Source: Ch. 7, §7.4 Goal Dependencies, p. 108
Backs: Goal dependency

> In addition to the AND-decomposition and OR-decomposition we define the following types of goal dependencies:
>
> - "Requires" dependency (see Section 7.4.1)
> - "Support" dependency (see Section 7.4.2)
> - "Obstruction" dependency (see Section 7.4.3)
> - "Conflict" dependency (see Section 7.4.4)
> - Goal equivalence (see Section 7.4.5)

## Definition 7-1: "Requires" dependency between goals

Source: Ch. 7, §7.4.1 "Requires" Dependency between Goals, pp. 108–109
Backs: Goal dependency

> However, the "requires" dependency does not imply that G<sub>2</sub> is a sub-goal of G<sub>1</sub>. In other words, the "requires" dependency can exist between goals that are not in a decomposition relationship with each other.

> A goal G<sub>1</sub> requires a goal G<sub>2</sub> if the satisfaction of G<sub>2</sub> is a prerequisite for satisfying G<sub>1</sub>.

> G<sub>1</sub>: The system shall navigate the driver around traffic congestions.
> G<sub>2</sub>: The system shall be able to receive traffic messages.
> "Requires" dependency: G<sub>1</sub> requires G<sub>2</sub>.

## Definition 7-2: Goal support dependency

Source: Ch. 7, §7.4.2 "Support" Dependency between Goals, pp. 109–110
Backs: Goal dependency

> A goal G<sub>1</sub> supports a goal G<sub>2</sub> if the satisfaction of G<sub>1</sub> contributes positively to satisfying G<sub>2</sub>.

> G<sub>1</sub>: The navigation system shall be able to download electronic maps on demand.
> G<sub>2</sub>: The system shall allow simple entry of the destination for navigation.
> "Support" dependency: G<sub>1</sub> supports G<sub>2</sub>.

> Note that each AND- or OR-decomposition implicitly represents a special type of "support" dependency.

## Definition 7-3: Goal obstruction dependency

Source: Ch. 7, §7.4.3 "Obstruction" Dependency between Goals, p. 110
Backs: Goal dependency

> An "obstruction" dependency can thus be understood as the opposite of a goal support dependency. An "obstruction" dependency cannot exist between goals that are part of an AND-decomposition.

> A goal G<sub>1</sub> obstructs a goal G<sub>2</sub> if satisfying G<sub>1</sub> hinders the satisfaction of G<sub>2</sub>.

## Definition 7-4: Goal conflict dependency

Source: Ch. 7, §7.4.4 "Conflict" Dependency between Goals, p. 110
Backs: Goal dependency

> A "conflict" dependency hence documents a very strong obstruction and is, in addition, symmetric.

> A conflict exists between a goal G<sub>1</sub> and a goal G<sub>2</sub> if
> (1) Satisfying G<sub>1</sub> excludes the satisfaction of G<sub>2</sub>, and
> (2) Satisfying G<sub>2</sub> excludes the satisfaction of G<sub>1</sub>.

## Definition 7-5: Goal equivalence dependency

Source: Ch. 7, §7.4.5 Goal Equivalence, p. 111
Backs: Goal dependency

> Two goals G<sub>1</sub> and G<sub>2</sub> are equivalent (with respect to goal satisfaction) if:
> (1) Satisfying the goal G<sub>1</sub> leads to the satisfaction of the goal G<sub>2</sub>, and
> (2) Satisfying the goal G<sub>2</sub> leads to the satisfaction of the goal G<sub>1</sub>.

> The example illustrates that a goal equivalence relationship does not require that the two goal definitions be identical, i.e. goal equivalence should not be confused with the equality of goal definitions.

## Example 8-1: Documenting goals in natural language

Source: Ch. 8, §8.1 A Template for Documenting Goals, p. 114
Backs: Sub-goal, AND-decomposition

> G: Comfortable and fast navigation to the destination
>
> The goal G is refined into the following three sub-goals (AND-decomposition):
>
> G<sub>1</sub>: Easy entry of the destination
> G<sub>2</sub>: Automatic routing according to user-specific parameters
> G<sub>3</sub>: Displaying of traffic jams and automatic re-routing to avoid traffic jams

## Tab. 8-1: Template for documenting goals

Source: Ch. 8, §8.1 A Template for Documenting Goals, p. 115
Backs: Goal level, Sub-goal, Goal dependency

> Goal Template
>
> | No. | Section | Content / Explanation |
> |---|---|---|
> | 1 | Identifier | Unique identifier of the goal |
> | 2 | Name | Unique name for the goal |
> | 3 | Authors | Names of the authors who have documented the goal |
> | 4 | Version | Current version number of the documentation of the goal |
> | 5 | Change history | List of the changes applied to the documentation of the goal including (for each change) the date of the change, the version number, the author, and, if necessary, the reason for and the subject of the change |
> | 6 | Priority | Importance of the documented goal according to the specific prioritisation technique used |
> | 7 | Criticality | Criticality of the goal, e.g. for the overall success of the system |
> | 8 | Source | Name of the source (i.e. the stakeholder, document, or system) from which the goal originates |
> | 9 | Responsible stakeholder | Name of the stakeholder who is responsible for the goal |
> | 10 | Using stakeholders | Stakeholders who benefit from the satisfaction of the goal |
> | 11 | Goal level | Identifier for the abstraction level at which the goal is defined |
> | 12 | Goal description | Description of the goal according to the rules defined in Section 8.2 |
> | 13 | Super-goal | Reference to the super-goal including the type of decomposition (AND/OR) |
> | 14 | Sub-goals | References to sub-goals including the type of decomposition (AND/OR) |
> | 15 | Other goal dependencies | Further dependencies with other goals such as "requires", "conflict", etc. |
> | 16 | Associated scenarios | References to scenarios that describe the satisfaction of the goal or a failure to satisfy the goal |
> | 17 | Supplementary information | Additional information about this goal |

The text on p. 114 groups the rows:

> - Attributes for uniquely identifying goals (Tab. 8-1, rows 1–2)
> - Management attributes (Tab. 8-1, rows 3–7)
> - Attributes for documenting references to the context (Tab. 8-1, rows 8–10)
> - Specific goal attributes (Tab. 8-1, rows 11–16), i.e. the goal level (Tab. 8-1, row 11), the description of the goal (Tab. 8-1, row 12), dependencies to other goals (Tab. 8-1, rows 13–15) as well as relationships to scenarios (Tab. 8-1, row 16)
> - An attribute for documenting any type of additional information (Tab. 8-1, row 17)

## Hint 8-1: Systematic elicitation of goals and goal attributes

Source: Ch. 8, §8.1 A Template for Documenting Goals, p. 115
Backs: Goal, Sub-goal

> - Try to elicit all relevant goals first
> - Avoid capturing all goal attributes right at the beginning
> - When defining attributes for a goal, define the basic attributes (identifier, name, source, responsible stakeholder, goal description) first
> - Subsequently, define the attributes super-goal and sub-goals for each goal
> - Validate whether the elicited goals are complete and the documented goal relationships are correct
> - Complement missing goals and missing goal relationships and, if required, revise the defined goals and goal relationships
> - Define scenarios in order to support the elicitation and validation of goals (see Section 12.3)
> - Add missing information in all slots of the goal template
>
> *Note*: If you elicit relevant information that does not fit in any of the predefined slots of the template, record this information in the slot "supplementary information" or define additional slots to document this information.

## Tab. 8-2: Example of template-based documentation of a goal

Source: Ch. 8, §8.1 A Template for Documenting Goals, p. 116
Backs: Goal level, Goal dependency

> | Section | Content |
> |---|---|
> | Identifier | G-2-17 |
> | Name | Automatic navigation |
> | Authors | Peter Miller, Dan Smith |
> | Version | V.1.1 |
> | Change history | V.1.0 12.01.2009 Dan Smith<br>V.1.1 14.02.2009 Peter Miller |
> | Priority | High |
> | Criticality | Medium |
> | Source | William Garland (product manager) |
> | Responsible stakeholder | Peter Miller |
> | Using stakeholders | Driver of the car (usage facet) |
> | Goal level | System level |
> | Goal description | The system shall automatically direct the driver to the desired destination. |
> | Super-goal | G-2-2: Comfortable and fast navigation to the destination |
> | Sub-goals | G-2-25: Localisation of the car via GPS<br>G-2-26: Download of electronic maps on demand |
> | Other goal dependencies | Conflict with G-1-45: Reduce costs for cars<br>Support of G-1-37: Technological leadership in the automotive segment of medium-sized vehicles |
> | Associated scenarios | S-2-34: Navigate to destination |
> | Supplementary information | The competing system SX-23-44 realises this goal. |

## The seven rules for documenting goals

Source: Ch. 8, §8.2 Seven Rules for Documenting Goals, pp. 116–118
Backs: Goal, Sub-goal

> *Rule 1: document goals concisely.* Document goals as concisely as possible (yet, not too briefly). Avoid unnecessary phrases, fillers, and repetition.

> *Rule 2: use the active voice.* Preferably use the active voice, when documenting goals. Avoid using the passive voice. Using the active voice enhances understandability and clearly names the actor.

> *Rule 3: document the stakeholder's intention precisely.* As far as possible, document the stakeholder's intention precisely. Ideally, it should be possible to check objectively (later on) whether the implemented system satisfies the goal or not. However, documenting goals in an objectively checkable way is not always desirable or possible (e.g. for softgoals as described in Sections 8.5 and 8.6).

> *Rule 4: decompose high-level goals into more concrete sub-goals.* If a goal is very abstract, the stakeholders should decompose this goal during the requirements engineering process into more concrete sub-goals. The decomposition enables the stakeholders to check (later on) whether the system satisfies the sub-goals defined during the requirements engineering process.

> *Rule 5: state the additional value of the goal.* Clearly describe the additional value that the goal offers to the stakeholders. Describe the intended additional value as precisely as possible.

> *Rule 6: document the reasons for introducing a goal.* Provide a brief and precise description of the reasons for introducing the goal. Knowing the rationale for introducing a goal facilitates discussions about the goal itself and supports the identification of additional goals.

> *Rule 7: avoid defining unnecessary restrictions.* When documenting a goal, avoid defining unnecessary restrictions which constrain potential realisations of the system. Only define restrictions if they are super-imposed by law or a contractual document.

## Examples of the seven rules (Examples 8-2 to 8-8)

Source: Ch. 8, §8.2 Seven Rules for Documenting Goals, pp. 116–118
Backs: Goal

> Goal G<sub>1</sub>: Expert users as well as inexperienced users shall be able to use the system. […]
> Improved definition of G<sub>1</sub>: The users shall be able to use the system without training and/or knowledge of the previous system.

> Goal G<sub>2</sub>: The duration of creating the quarterly reports shall be cut down by half compared with the predecessor system.
> Improved definition of G<sub>2</sub>: The user shall be able to create quarterly reports in half of the time needed using the current system.

> Goal G<sub>3</sub>: The system shall lead to an improved workflow in the company.
> Improved definition of G<sub>3</sub>: The system shall speed up the workflow for order processing by at least 20%.

> Goal G<sub>4</sub>: Increase driving safety!
> Improved definition of G<sub>4</sub>: The goal G<sub>4</sub> is decomposed into the following sub-goals by means of an AND-decomposition:
> G<sub>4.1</sub>: Reduce the braking distance on slippery roads by 20%.
> G<sub>4.2</sub>: Ensure that the vehicle remains steerable during braking manoeuvres.

> Goal G<sub>5</sub>: The navigation system shall provide an intuitive way of entering the destination of a trip.
> Improved definition of G<sub>5</sub>: The navigation system shall allow the driver to enter the desired destination without being distracted from driving.

> Goal G<sub>6</sub>: The system shall offer an intuitive user interface.
> Improved definition of G<sub>6</sub>: The system shall offer an intuitive user interface, since 80% of its users use the system only once or twice a month.

> Goal G<sub>7</sub>: The response times of the system shall be reduced by 10% by optimizing the time for data transfers.
> Improved definition of G<sub>7</sub>: The response times of the system shall be reduced by 10%.

## Hint 8-2: Dealing with stakeholders demanding a particular solution

Source: Ch. 8, §8.2 Seven Rules for Documenting Goals, p. 118
Backs: OR-decomposition

> If a stakeholder (such as the client) demands a specific solution or expresses a specific constraint for the realisation of the system, apply the following steps:
>
> - Elicit the actual, solution/constraint-free super-goal that is behind the required solution by asking "why" questions.
> - Try to identify viable solution alternatives for the super-goal.
> - Document the identified, alternative solutions as sub-goals of the solution-free super-goal using an OR-decomposition.

## Apply the rules during elicitation, but don't over-polish

Source: Ch. 8, §8.2 Seven Rules for Documenting Goals, p. 119
Backs: Goal

> Consideration of the seven rules for documenting goals already during the elicitation of new goals is recommended in order to avoid eliciting inappropriate goals (e.g. goals which contain unnecessary restrictions) which might be difficult to correct afterwards.
>
> However, you should avoid putting too much emphasis on the enhancement of already elicited goals as this may hinder the elicitation of new goals. Instead, strive for achieving sufficient coverage of the stakeholders' intentions through the elicited goals. In addition, you should analyse the documented goals using the seven rules and the template (introduced in Section 8.1) later on and improve the documentation, if required.

## Hint 8-3: Seven rules for documenting goals

Source: Ch. 8, §8.2 Seven Rules for Documenting Goals, p. 119
Backs: Goal

> Rule 1: Document goals concisely.
> Rule 2: Use the active voice.
> Rule 3: Document the stakeholder's intention precisely.
> Rule 4: Decompose high-level goals into more concrete sub-goals.
> Rule 5: State the additional value of the goal.
> Rule 6: Document the reasons for introducing a goal.
> Rule 7: Avoid defining unnecessary restrictions.

## Hint 8-5: Recommendations for documenting goals

Source: Ch. 8, §8.7 Deciding Which Goal Modelling Language to Use, p. 135
Backs: Goal, Goal dependency

> Documenting goals using templates as well as model-based techniques is recommended. To define a goal model you should:
>
> - First, elicit the goals of the individual stakeholders.
> - Second, describe each goal using the goal template. Consider the hints given in Section 8.1 when you define the goals using the goal template. For example, focus on the identification of sub-goals, decomposition relationships and goal dependencies first.
> - Third, model the goals and the identified decompositions, and dependencies using (extended) AND/OR graphs.
> - Fourth, validate the defined goals, decompositions, and dependencies.
> - Fifth, complete the template for each goal (if possible).
