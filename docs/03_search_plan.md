---
title: Search plan and chapter map
project: Symbolic cognition across minds and machines
version: 1.0
date: 2026-12-05
status: active
---

# Search plan and chapter map

The review is decomposed into 13 subtopics, chosen to be mutually exclusive and jointly
exhaustive with respect to the research questions in the charter. Full briefs (objective,
key questions, seed landmarks) are in `workflows/topics.json`, which is also the input to
the research workflow. Subtopics are grouped into clusters only so that the work can run
in parallel; the clusters carry no theoretical meaning.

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

A gap-analysis round after the first pass may add notes numbered 14 and up; they are
listed in the notes' front matter and in `CHANGELOG.md`.

## Chapter map

| Chapter file | Title | Draws mainly on notes |
|--------------|-------|-----------------------|
| `review/00_introduction_framework.md` | Introduction: what makes a representation symbolic, and Marr's levels | 01, all |
| `review/01_classical_foundations.md` | Classical foundations: CTM, LoT, the algebraic mind, the computational brain | 01, 13 |
| `review/02_biolinguistics.md` | Biolinguistics: Merge, hierarchy and the neurobiology of syntax | 02, 10 |
| `review/03_animal_calculators.md` | Animal symbolic calculators: navigation, timing and geometry | 03 |
| `review/04_animal_number_logic.md` | Number, relations and inference in non-human animals | 04 |
| `review/05_infant_core_knowledge.md` | Core knowledge in pre-linguistic infants | 05 |
| `review/06_comparative_syntax.md` | Sequence, recursion and syntax across species | 07 |
| `review/07_human_singularity.md` | Human singularity: composing core systems | 06, 02 |
| `review/08_implementation_memory.md` | Implementation: symbols, binding and memory in the brain | 08 |
| `review/09_reasoning_boundary.md` | The reasoning boundary: criteria and the failures of subsymbolic systems | 09 |
| `review/10_formal_functional.md` | Formal vs functional competence and impossible languages | 10, 02 |
| `review/11_neurosymbolic.md` | Neurosymbolic architectures and LLM-Modulo | 11 |
| `review/12_mechanistic.md` | Mechanistic tests: causal abstraction | 12 |
| `review/13_internal_debates.md` | Internal debates of the symbolic camp | 13, all |

The integrated report (`reports/Symbolic cognition across minds and machines.md`)
synthesises across chapters: the criteria for symbolhood, the graded strength of the
evidence at each Marr level, the human–animal contrast, the architectural boundary for
reasoning, and the map of open debates.
