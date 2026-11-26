# Pohl (2010): system vision and system context

Verbatim quotes from Klaus Pohl, *Requirements Engineering: Fundamentals, Principles, and Techniques* (Springer, 2010), checked by eye against the page images. Work from these instead of the book. `[…]` marks an omission; page numbers are the book's own. `Backs:` names the [glossary](../../../GLOSSARY.md) terms a quote supports.

## System vision

Source: Ch. 4, §4.1 Goal of Requirements Engineering: Establishing a Vision in Context, p. 42
Backs: System vision

> Each requirement engineering process starts with an aim to change the current reality. Regardless of the complexity of the project, the essence of the desired change should be defined briefly and precisely. We call this definition of the envisioned change the system "vision".

> A vision may also express a small change to the current reality, such as the integration of a new functionality into a multimedia system, or the increase of the level of security of an online banking system. A vision defines only what should be changed without stating how the change should be implemented. In other words, the vision defines a goal but does not state how this goal should be achieved.

> A vision does not express an unachievable illusion. Rather, it describes a goal that is clearly defined and verifiable, and often also associated with a particular point in time when it should be achieved. The vision serves, for all stakeholders involved in the development process, as guidance throughout the entire development process.

## Definition 5-1: System context

Source: Ch. 5, §5.1 The Term "Context", p. 64
Backs: System context, Context facet

> The system context is the part of the system environment relevant for defining, understanding, and interpreting the system requirements. The system context consists of the four context facets: the subject facet, the usage facet, the IT system facet, and the development facet.

## The two boundaries

Source: Ch. 5, §5.1 The Term "Context", pp. 64–65
Backs: System boundary, Context boundary

> To separate the system context from the system itself as well as from the irrelevant environment, we define two boundaries (see Fig. 5-1):
>
> - *The system boundary*: By defining the system boundary, the stakeholders separate the aspects that belong to the system from the aspects that are part of the system context or the irrelevant environment, i.e. from aspects which do not belong to the system itself. Material and immaterial objects which belong to the system (i.e. artefacts that are within the system boundary) can be changed during system development. Artefacts outside the system boundary (i.e. artefacts that belong to the system context or the irrelevant environment) cannot be changed during the development process and are hence considered to be stable.
> - *The context boundary*: The context boundary separates the system context from the part of the environment that is considered to be irrelevant for the system development. In other words, the context boundary separates the irrelevant part of the environment from the relevant part and thus reduces the aspects of the environment to be considered during requirements engineering.

## Definition 5-2: Context aspect

Source: Ch. 5, §5.1 The Term "Context", p. 65
Backs: System context

> Context aspects are material and immaterial objects of the system context such as people, technical and non-technical systems, processes, or physical laws.

## Definition 5-3: System boundary

Source: Ch. 5, §5.2 System Boundary, p. 66
Backs: System boundary

> The system boundary separates the system to be developed from the system context. The system boundary separates the parts that belong to the system and can hence be changed during the development process from the parts of the system context that cannot be changed during the development process.

## Grey zone between the system and its context

Source: Ch. 5, §5.2 System Boundary, p. 67
Backs: Grey zone

> Due to an (initially) vague separation of the system and its context (i.e. a "blurred" definition of the system boundary) typically there is a so-called grey zone between the system and its context. The grey zone denotes, at a given point in time, the range of the potential system boundaries, as illustrated in Fig. 5-3.

## Hint 5-1: Pay attention to the system boundary

Source: Ch. 5, §5.2 System Boundary, p. 68
Backs: System boundary, Grey zone

> - Determine explicitly which aspects belong to the system.
> - Determine which aspects are outside the system boundary.
> - When defining the system boundary involve all relevant stakeholders.
> - Try to reach an agreement about the system boundary. In case you cannot decide whether some object belongs to the system or not, put it in the grey zone.
> - Check periodically whether the defined system boundary is still valid. Pay attention to required extensions or reductions of the system boundary.
> - If the system boundary needs to be adjusted, verify whether the adjustment impacts the already defined requirements.

## Definition 5-4: Context boundary

Source: Ch. 5, §5.3 Context Boundary, p. 68
Backs: Context boundary

> The context boundary (see Fig. 5-1) divides the context aspects into two groups. The system context comprises the first group of context aspects, namely the aspects to be considered during system development. The irrelevant environment comprises the second group of context aspects, namely those aspects that do not need to be considered during system development.

> The context boundary separates the relevant part of the system environment from the irrelevant part. In other words, it separates the system context from the irrelevant environment which contains all those aspects that do not need to be considered during system development.

## Grey zone between the system context and the irrelevant environment

Source: Ch. 5, §5.3 Context Boundary, p. 69
Backs: Grey zone

> Similar to the grey zone between the system and the system context, there is a grey zone between the system context and the irrelevant environment (see Fig. 5-4). This grey zone contains context aspects that have been identified but not yet classified into aspects belonging to the system context and aspects belonging to the irrelevant environment. The grey zone thus contains aspects for which it is unclear whether they influence the definition of the system requirements or not.

## The irrelevant environment cannot be fully defined

Source: Ch. 5, §5.3 Context Boundary, p. 70
Backs: Context boundary

> Since the context boundary separates the system context from the irrelevant environment (the rest of the universe), it is impossible to achieve a complete and precise definition of the context aspects which belong to the irrelevant environment.

## Hint 5-2: Defining the context boundary

Source: Ch. 5, §5.3 Context Boundary, p. 70
Backs: Context boundary, Grey zone, Context facet

> - Apply the structuring scheme of the four context facets explained in Chapter 6 in order to separate the system context, step by step, from the irrelevant environment.
> - If you are unsure whether some context aspect impacts the system requirements or not, assign it to the grey zone.
> - When you come to the conclusion that some context aspect is irrelevant for the system, document this aspect as a part of the irrelevant environment. This allows you to re-check the relevance of this aspect, for instance, when new system functionality is added.
> - When defining new requirements (e.g. functions) check whether context aspects (e.g. a law) classified as irrelevant so far become relevant due to the new requirements.
> - Use goals and scenarios to check whether specific aspects of the environment are relevant for the system or not. If an aspect is relevant, it should affect at least one goal or one scenario.
> - Iterate these steps, since the system and context boundaries influence the definition of the goals and scenarios and vice versa (see COSMOD-RE Method; Part VII).

## Four context facets

Source: Ch. 6, §6.2 Four Context Facets and Three Types of Context Aspects, pp. 77–78
Backs: Context facet

> In Section 4.3, we proposed four context facets for structuring the system context:
>
> - *Subject facet:* The subject facet comprises the objects and events in the context that are relevant for the system, for instance, because the system must store or process information about these objects and events. In other words, the objects and events in the subject facet must be represented in the system, e.g. by means of appropriate data structures. In addition, the subject facet comprises aspects that influence or constrain the representation of information in the system (e.g. data privacy laws disallowing the storage of certain types of data, or computational considerations demanding a certain accuracy of the data).
> - *Usage facet:* A software-intensive system is used by people or other software-intensive systems in order to achieve a goal or accomplish some task. The usage facet comprises all aspects concerning the usage of the system by people and other systems. These include, for instance, usage goals, desired usage workflows, different user groups with specific characteristics, different modes of interacting with the system through its user interface, etc.
> - *IT system facet:* This facet comprises all aspects concerning the operational or technical environment in which the system is deployed. This environment comprises other software-intensive systems (existing systems and/or systems that are under development) as well as hardware and software components such as the underlying hardware and software platform, the communication network(s), peripheral devices, existing application software components, existing services, etc. In addition, the IT system facet deals with IT strategies and policies such as the policy to use only software components that have passed a specific certification.
> - *Development facet:* This facet comprises all aspects that influence the development of the system or, more specifically, all aspects in the context that are imposed, for instance, by law or by the client and relate to the development process of the system. Such aspects include, for example, process guidelines and constraints, development tools, development and quality assurance methods, maturity models, quality certifications, and other means or techniques for ensuring the quality of a software-intensive system.

## Three types of context aspects

Source: Ch. 6, §6.2 Four Context Facets and Three Types of Context Aspects, p. 78
Backs: Context facet

> In addition to distinguishing the four context facets, we differentiate between the following three types of context aspects (see Fig. 6-3):
>
> - *Requirement sources*: Requirement sources are the origins of the requirements defined for the system (see Section 6.2.1).
> - *Context objects*: Context objects are people and material or immaterial objects in a context facet that need to be involved in or considered during requirements engineering. In other words, the stakeholders must identify the relevant context objects and elicit information about them (see Section 6.2.2).
> - *Properties and relationships of context objects*: Properties and relationships represent additional information about the context objects and characterise a context object (person, material object, or immaterial object) within each context facet more precisely (see Section 6.2.3).
