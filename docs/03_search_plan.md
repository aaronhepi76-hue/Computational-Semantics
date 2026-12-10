---
title: Search plan and chapter map
project: Symbolic cognition across minds and machines
version: 1.4
date: 2026-12-10
status: active
---

# Search plan and chapter map

The review was first decomposed into 13 subtopics (01 to 13, clusters A to C), chosen to be
mutually exclusive and jointly exhaustive with respect to the research questions in the
charter. A completeness critique of the verified notes (`workflows/gap.js`) then produced
gap-research subtopics 14 to 21 (cluster D), each written to fill gaps in specific earlier
notes and chapters; the gap plan, including the gaps deferred, is in `workflows/gap_plan.json`. Full briefs (objective,
key questions, seed landmarks) are in `workflows/topics.json`, which is also the input to
the research workflow. Subtopics are grouped into clusters only so that the work can run
in parallel; the clusters carry no theoretical meaning.

On 2026-12-10 five further subtopics (22 to 26, cluster E) were added under `ADR-0005`.
They ask what is known about turning an informally stated question into a checkable formal
problem: the accuracy of machine-written behavioural models, the construction of checking
methods, problem formulation and theory revision, the transfer of known methods to novel
problems, and the formalisation of philosophical claims. Each question is worded so that
a negative answer is as reportable as a positive one, and the notes are evidential
content under `ADR-0006`: researchers and verifiers do not read `semantics/` or
`src/fable_harness/`. The briefs are in `workflows/topics.json`. Cluster E has no chapter
yet; it is run one subtopic at a time.
Subtopic 27 was added to cluster E on the same day at the project owner's request.

Also on 2026-12-10 four subtopics (28 to 31, cluster F) were added at the project owner's
request, as the next research agenda: the effect of social life on reason, rationality and
the discovery of truth, with the weight on one question, here called RQ-F: what part does
a single reasoner play in the discovery of truth, and what do interaction with others,
institutions and community add to it or take from it? RQ-F is provisional: it is recorded
here and not in the charter, whose research questions are unchanged until the owner amends
them. The four subtopics take the question from four sides: controlled experiments on
reasoning alone and with others (28), the history, sociology and quantitative study of
scientific discovery (29), theories of knowledge and formal models of inquiry (30), and
claims that reason is social in origin or constitution (31). They are in priority order
and are run one at a time, so that the work already done is committed if the run has to
stop early. Each brief is worded so that evidence for the sufficiency of the individual
reasoner is as reportable as evidence against it, and the notes are evidential content
under `ADR-0006`: researchers and verifiers do not read `semantics/` or
`src/fable_harness/`, and the notes do not refer to them. The charter's framing
exclusions (section 4.1) and honesty clause (section 4.2) apply; where a formal model of
group inquiry assumes agents who update by a probabilistic rule, the notes report the
structural result and record the rule as a modelling assumption. Cluster F has no chapter
yet.
Subtopic 32 was added to cluster F on the same day at the project owner's request: human
fallibility and the creative process, as they bear on RQ-F (how far a person can detect
and correct their own errors, and where new ideas come from). It runs under the same
rules as 28 to 31.

## Subtopics

| ID | Subtopic | Cluster | Research questions |
|----|----------|---------|--------------------|
| 01 | Classical computational theory of mind, the Language of Thought, and Marr's levels | A | RQ1 |
| 02 | Biolinguistics: Merge, recursion, structure dependence, neurobiology of hierarchical syntax | A | RQ1, RQ3 |
| 03 | Specialised symbolic calculators in animal navigation, timing and spatial geometry | B | RQ2 |
| 04 | Core number, abstract relations and logical inference in non-human animals | B | RQ2 |
| 05 | Core knowledge and pre-linguistic symbolic primitives in human infants | A | RQ2 |
| 06 | Uniquely human cognition: combining core systems via language, recursion and bootstrapping | A | RQ3 |
| 07 | Comparative evidence on sequence, recursion and syntax: animals vs humans | B | RQ2, RQ3 |
| 08 | Physical implementation of symbols, variable binding and addressable memory | B | RQ1, RQ6 |
| 09 | The architectural boundary of genuine reasoning and out-of-distribution failures | C | RQ4 |
| 10 | Formal vs functional competence, impossible languages, LLMs as linguistic theories | C | RQ4 |
| 11 | Neurosymbolic architectures, planning verification and LLM-Modulo | C | RQ4 |
| 12 | Mechanistic tests: causal abstraction and compiled symbolic circuits | C | RQ5 |
| 13 | Unresolved debates within the symbolic camp | A | RQ6 |
| 14 | Gap: vertebrate dead reckoning, inherited migratory vectors, hippocampal-entorhinal path integration | D | RQ2, RQ6 |
| 15 | Gap: is thought run in language? Exact arithmetic, deduction, theory of mind, language deprivation, relativity | D | RQ3 |
| 16 | Gap: object files as discrete indexes across species | D | RQ2, RQ6 |
| 17 | Gap: direct tests of symbols and role structure in non-human animals | D | RQ2 |
| 18 | Gap: testing modularity: dissociations, complexity of central processes, encapsulation | D | RQ6 |
| 19 | Gap: causal-counterfactual inference and recursive mentalising across animals, humans and LLMs | D | RQ3, RQ4 |
| 20 | Gap: counter-evidence for the symbolic camp: solved compositional benchmarks, syntax in LMs, verifier-trained reasoning models | D | RQ4, RQ5 |
| 21 | Gap: conceptual bootstrapping beyond number, infants and external symbols, classical accounts of human uniqueness | D | RQ3 |
| 22 | Accuracy of machine-written behavioural models of systems, and detection of their errors without a reference | E | RQ4 |
| 23 | Automatic construction of checking methods: the test-oracle problem, specification mining, machine-written tests and verifiers | E | RQ4 |
| 24 | Problem formulation, hypothesis generation and theory revision: how ill-defined problems are made well defined | E | RQ3, RQ6 |
| 25 | Adapting known methods to verifiably novel problems: analogical transfer in people; models and hybrid systems on contamination-controlled tasks | E | RQ3, RQ4 |
| 26 | Formal readings of philosophical and conceptual claims: formalisms, plurality of formalisations, machine and expert agreement | E | RQ1, RQ6 |
| 27 | Category theory and related structural mathematics as a means of extending what language models have learned to new problem classes | E | RQ1, RQ4 |
| 28 | Reasoning alone and reasoning with others: experiments on individuals, interacting groups and combined independent judgements | F | RQ-F (provisional) |
| 29 | The individual in scientific discovery: historical, sociological and quantitative evidence | F | RQ-F (provisional) |
| 30 | Individual and community in theories of knowledge: social epistemology, philosophy of science and formal models | F | RQ-F (provisional) |
| 31 | Is reason social in origin or constitution? Sociological, philosophical, developmental and cultural-evolutionary claims and their critics | F | RQ-F (provisional) |
| 32 | Fallibility and the creative process: human error and its detection, fallibilist accounts of knowledge, and where new ideas come from | F | RQ-F (provisional) |

In the chapter map, notes in parentheses are secondary sources: chapter writers read only
their relevant sections.

## Chapter map

| Chapter file | Title | Draws mainly on notes |
|--------------|-------|-----------------------|
| `review/00_introduction_framework.md` | Introduction: what makes a representation symbolic, and Marr's levels | 01 (also 16, 21), all |
| `review/01_classical_foundations.md` | Classical foundations: CTM, LoT, the algebraic mind, the computational brain | 01, 13 (also 18) |
| `review/02_biolinguistics.md` | Biolinguistics: Merge, hierarchy and the neurobiology of syntax | 02, 10 (also 18) |
| `review/03_animal_calculators.md` | Animal symbolic calculators: navigation, timing and geometry | 03, 14 (also 17) |
| `review/04_animal_number_logic.md` | Number, relations and inference in non-human animals | 04 (also 14, 16, 17, 19) |
| `review/05_infant_core_knowledge.md` | Core knowledge in pre-linguistic infants | 05, 16 (also 14, 15, 21) |
| `review/06_comparative_syntax.md` | Sequence, recursion and syntax across species | 07, 17 |
| `review/07_human_singularity.md` | Human singularity: composing core systems | 06, 15, 19, 21 (also 02, 16, 17) |
| `review/08_implementation_memory.md` | Implementation: symbols, binding and memory in the brain | 08 (also 14, 16) |
| `review/09_reasoning_boundary.md` | The reasoning boundary: criteria and the failures of subsymbolic systems | 09, 19, 20 |
| `review/10_formal_functional.md` | Formal vs functional competence and impossible languages | 10, 02, 20 (also 15, 19) |
| `review/11_neurosymbolic.md` | Neurosymbolic architectures and LLM-Modulo | 11 (also 20) |
| `review/12_mechanistic.md` | Mechanistic tests: causal abstraction | 12 (also 19, 20) |
| `review/13_internal_debates.md` | Internal debates of the symbolic camp | 13, 18 (also 14, 15, 16, 17, 21), all |

The integrated report (`reports/Symbolic cognition across minds and machines.md`)
synthesises across chapters: the criteria for symbolhood, the graded strength of the
evidence at each Marr level, the human–animal contrast, the architectural boundary for
reasoning, and the map of open debates.
