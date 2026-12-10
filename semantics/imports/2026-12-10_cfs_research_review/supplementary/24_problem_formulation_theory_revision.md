---
id: "24-supplement"
title: "Problem formulation, hypothesis generation and theory revision: bounded supplementary note"
status: draft
created: 2026-12-10
method: "LLM-assisted targeted literature review; Scholar, Crossref, OpenAlex, PubMed, and repository verification records"
base_commit: d23ea42381f9b915930af9e73844f6108be15762
related_topics: ["13", "18", "21", "22", "23"]
---

# Problem formulation, hypothesis generation and theory revision

## Scope and verification convention

This note begins the repository’s planned topic 24. It covers classical ill-structured problems, representation change, insight, scientific-discovery systems, abduction, belief revision, and conceptual change. It does not cover mixed-initiative requirements elicitation in depth, recent language-model discovery systems comprehensively, or the full psychological literature on problem finding.

**Verification tags:** “metadata” means title/authorship/venue were checked against an authoritative record; “abstract” means the stated claim was checked against an abstract or accessible text; “repository” means the source already has a verified/corrected repository record. A metadata-only source is not used for a quantitative claim. Search date: 2026-12-10.

## Key findings

1. **Ill-structuredness need not be a separate problem type with a unique new mechanism.** Simon argues that the boundary between well- and ill-structured problems is vague and fluid, and that a solver with extensive relevant memory or access to real-world consequences can make a process look ill-structured. He explicitly doubts that wholly new concepts or techniques are required for artificial systems operating in such domains. [Marr:C/A] [Evidence:theoretical] [metadata + abstract] [@simon1973structure]

2. **Representation change can itself be formulated as heuristic search.** Korf treats the discovery of representations that yield efficient solution strategies as search in a space of representations. He distinguishes structural and informational change through isomorphisms and homomorphisms, supplies representation/transformation languages, and implements composition and inversion of transformations. This is a concrete constructive model, but its representation space and transformation operators become part of the problem supplied to the system. [Marr:A] [Evidence:computational/theoretical] [metadata + author-page abstract] [@korf1980toward]

3. **Specific representation-change mechanisms can be experimentally distinguished.** Knoblich and colleagues compare constraint relaxation with perceptual-chunk decomposition. Four matchstick-arithmetic experiments supported their differential predictions. The important methodological point is not the generic label “insight”; it is that different edits to the representation predict different difficulty and transfer patterns. [Marr:A] [Evidence:behavioural] [metadata + abstract] [@knoblich1999constraint]

4. **A physically implemented robot scientist can originate and falsify hypotheses within a supplied logical model.** King and colleagues’ system generated hypotheses, selected and physically ran experiments, interpreted results, and repeated the cycle on yeast gene-function experiments. Experiment selection was competitive with human performance on their cost comparisons. The formal pathway model and experimental set-up are part of the supplied problem context; the result is not evidence that the system formed an arbitrary scientific question from an unstructured world. [Marr:A/I] [Evidence:computational/behavioural] [metadata + PubMed abstract] [@king2004functional]

5. **Equation discovery can bootstrap within a fixed data-driven framework.** Schmidt and Lipson report discovering Hamiltonians, Lagrangians, and conservation laws from motion-tracking data without prior physics, kinematics, or geometry supplied to the algorithm. Their method explicitly proposes an algorithmic criterion for which correlations are nontrivial and uses laws found on simpler systems to accelerate later discovery. The result shows constructive search over formal laws; it does not by itself show the creation of the criterion by which a question became worth asking. [Marr:A] [Evidence:computational] [metadata + abstract] [@schmidt2009distilling]

6. **Abduction supplies formal hypothesis-generation operations with nontrivial complexity.** Bylander and colleagues show that finding most-plausible composite explanations is NP-hard in general and identify restrictions that help. Eiter and Gottlob place basic logic-based abduction problems at the second level of the polynomial hierarchy, with prioritisation raising some cases further. These results block an unqualified claim that hypothesis generation is generally cheap, while leaving restricted or parameterized procedures available. [Marr:C] [Evidence:formal] [repository + abstract] [@bylander1991computational; @eiter1995complexity]

7. **Abductive logic programming links hypothesis generation to knowledge assimilation and truth maintenance.** Kakas, Kowalski, and Toni survey a framework that extends logic programming with abduction, including applications to knowledge assimilation and default reasoning and connections to truth maintenance. This offers an implementation vocabulary for CFS-like revision histories, but not evidence that the system finds the right question rather than explanations under a supplied theory. [Marr:A] [Evidence:review/theoretical] [metadata + abstract] [@kakas1992abductive]

8. **AGM revision gives exact operators and representation results, not a psychology of discovery.** Alchourrón, Gärdenfors, and Makinson define partial-meet contraction through intersections of selected maximal subtheories and prove representation results for the associated postulates. This formalizes coherence under revision. It does not determine which question, ontology, or worth relation should guide revision. [Marr:C/A] [Evidence:formal] [metadata + abstract] [@alchourron1985logic]

9. **Psychological theory revision may reuse conceptual systems across domains.** Ohlsson’s resubsumption account proposes that nonmonotonic conceptual change occurs when experience is brought under a conceptual system originally developed elsewhere, followed by competitive evaluation of cognitive utility. He explicitly notes that the pedagogical implications were untested. This is a candidate mechanism for changing a question’s organization, not settled evidence for a universal construction algorithm. [Marr:A] [Evidence:theoretical/review] [metadata + abstract] [@ohlsson2009resubsumption]

10. **Computational tractability needs parameterized, domain-specific analysis.** Van Rooij’s tractable-cognition thesis argues against treating polynomial time alone as the criterion for plausible cognition and instead emphasizes fixed-parameter tractability. For CFS, a worst-case result about abduction or `(F1)` does not establish practical impossibility without identifying the parameters and resource regime. [Marr:C/A] [Evidence:theoretical/formal] [repository + abstract] [@vanrooij2008tractable]

## Landmark paradigms

| Key | System or population | Constructive operation | What remains supplied |
|---|---|---|---|
| simon1973structure | theoretical analysis | movement between vague and structured formulations | memory, external environment, and problem context |
| korf1980toward | representation-search program | representation transformations, composition, inversion | representation space and transformation vocabulary |
| knoblich1999constraint | human matchstick-arithmetic solvers | constraint relaxation and chunk decomposition | experimenters’ problem set and diagnostic theory |
| king2004functional | laboratory robot scientist | hypothesis generation, experiment selection, falsification | logical pathway model, apparatus, and task |
| schmidt2009distilling | equation-discovery program | law search and reuse across systems | data, search framework, and nontriviality principle |
| alchourron1985logic | formal theory | contraction and revision | theory, postulates, and selection structure |
| ohlsson2009resubsumption | psychological theory | cross-domain resubsumption and competitive evaluation | domains and candidate conceptual systems |

## Challenges and responses

- **Challenge:** “Every problem formulation can be reduced to search in a supplied space.”  
  **Response:** Korf’s model shows how much can be done with that architecture, but the origin of the representation space and transformations remains a further question. A CFS construction witness must say whether these were supplied, selected, induced, or constructed.

- **Challenge:** “Robot scientists already automate problem finding.”  
  **Response:** The robot-scientist result automates cycles of hypothesis and experiment within a deliberately modelled pathway. It is strong evidence for hypothesis generation and experimental action, not for unrestricted question-finding.

- **Challenge:** “Formal revision is psychologically or creatively adequate once it satisfies the AGM postulates.”  
  **Response:** The representation theorem concerns a formal class of revision functions. It does not supply empirical process evidence, explanatory adequacy, or the worth of a question.

- **Challenge:** “Intractability makes realistic abduction or representation change impossible.”  
  **Response:** General hardness does not exclude restricted, parameterized, approximate, or interactive procedures. The required claim should name its actual resource contract.

- **Challenge:** “Conceptual change always adds new structure monotonically.”  
  **Response:** Ohlsson’s account and the repository’s conceptual-bootstrapping literature both allow revision or displacement of earlier organization. The older and newer theories can coexist for different uses.

## Open questions

1. Can a system construct a new representation space or transformation vocabulary, rather than search within one supplied by its designers? What witness distinguishes those achievements?
2. Do experts formulate an unfamiliar problem by retrieval, analogy, constraint relaxation, chunk decomposition, or a mixture? Can independent ratings separate the adequacy of these routes?
3. Can a robot scientist’s own failures revise the logical model and experimental question, rather than only hypotheses within the model?
4. Which parameters make abduction and theory revision tractable on realistic problem families?
5. Can mixed-initiative clarification improve the independently assessed adequacy of a formal problem statement, not merely user satisfaction or speed?
6. Does marking the provenance of constraints, observations, and assumptions improve revision accuracy or reduce expert review time?

## Bearing on CFS (non-evidential)

The literature supplies concrete candidates for CFS’s `Build`, `Repair`, and contract-construction clauses. It also exposes a recurring gap: a system may construct an answer, law, or explanation while its question, success criterion, and representation vocabulary remain externally supplied. That does not refute CFS. It means that a claim of originative question-finding needs a separate witness for the contract and query, not merely a witness for a solution produced under them.

## Sources

Full bibliographic entries are in `supplementary/references.bib`. Raw metadata and abstract records are under `supplementary/verification/`. Existing repository evidence is used for `bylander1991computational`, `eiter1995complexity`, and `vanrooij2008tractable`.
