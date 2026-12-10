---
id: "26-supplement"
title: "Formal readings of philosophical and conceptual claims: bounded supplementary note"
status: draft
created: 2026-12-10
method: "LLM-assisted targeted literature review; Scholar, Crossref, OpenAlex, ACL Anthology, publisher/author texts, and repository records"
base_commit: d23ea42381f9b915930af9e73844f6108be15762
related_topics: ["12", "22", "23", "24"]
---

# Formal readings of philosophical and conceptual claims

## Scope and verification convention

This note begins planned topic 26. It covers computational metaphysics, automated proofs of philosophical arguments, criteria of adequate formalization, structural causation, agential possibility, and natural-language-to-logic translation. It is not a comprehensive survey of modal, deontic, agency, or argumentation logics. Search date: 2026-12-10.

The controlling distinction is between **validity or consistency relative to a formalization** and **adequacy of that formalization to the informal position**. A theorem prover can settle the first without settling the second.

## Key findings

1. **Computational metaphysics is an established research programme, not a single formalism.** Fitelson and Zalta’s “Steps Toward a Computational Metaphysics” is a landmark project in using computational methods within metaphysics. The work is included here as a metadata-verified landmark; no detailed theorem or benchmark is attributed to it in this supplement without a claim-level text check. [Marr:C/A] [Evidence:theoretical/formal] [metadata] [@fitelson2007steps]

2. **Automated reasoning can discover a simpler valid formulation of a philosophical argument.** Oppenheimer and Zalta represented an ontological argument in PROVER9 syntax. Their abstract reports a valid representation requiring three non-logical premises and a computationally discovered simpler valid argument using one. This focuses attention on the soundness of the premise and the chosen logic of definite descriptions; it does not settle the argument’s philosophical adequacy merely by reducing its premise count. [Marr:C/A] [Evidence:formal] [metadata + abstract] [@oppenheimer2011computationally]

3. **Higher-order theorem provers can confirm both a conclusion and criticisms relative to supplied premises.** Benzmüller and Woltzenlogel Paleo’s ECAI paper reports an automated proof from Gödel’s premises and automated confirmation of prominent criticisms. The result demonstrates genuine formal discovery and checking. Its evidential force remains relative to the higher-order encoding and premises. [Marr:C/A] [Evidence:formal/computational] [metadata + abstract] [@benzmuller2014automating]

4. **Adequate formalization requires criteria beyond grammaticality.** Baumgartner and Lampert’s article proposes a necessary-and-sufficient criterion of adequate formalization and responds to problems in earlier accounts. The surrounding debate over alternative renderings of De Morgan’s argument shows why a formula’s existence does not close the question of which reading is adequate. This supplement treats the debate as evidence that formalization is a substantive interpretive practice, not as proof that no criterion can work. [Marr:C/A] [Evidence:theoretical] [metadata + abstract/debate text] [@baumgartner2008adequate]

5. **Formal languages have cognitive effects that are not reducible to mathematical precision.** Dutilh Novaes’s book examines formal languages through their history, philosophy, and cognitive use. This supports treating a notation as a constructed carrier that can change tractability and reasoning practice. It does not imply that every recoding creates new content at every grain. [Marr:A] [Evidence:theoretical/review] [metadata + publisher abstract] [@dutilhnovaes2012formal]

6. **Structural causal models give exact but model-relative accounts of cause and explanation.** Halpern and Pearl use structural equations and counterfactuals to define actual causation and, in the companion paper, causal explanation. Their work explicitly evaluates difficult examples and modifies definitions in response. It supplies a formal neighbour to CFS’s edit-driven roles. It also shows that a verdict depends on the variables, equations, contexts, and contingencies admitted by the model. [Marr:C/A] [Evidence:formal/theoretical] [metadata + accessible abstracts/text] [@halpern2005causes; @halpern2005explanations]

7. **A formal level distinction can make determinism and alternative action compatible under stated assumptions.** List distinguishes physical possibility from agential possibility. A coarse agent-level state can be consistent with multiple physical continuations even when a fully specified physical state has only one. The argument depends on non-reductive physicalism and the explanatory legitimacy of agency. It is a worked example of a consistency claim whose formal structure is clearer than its contested philosophical premises. [Marr:C/A] [Evidence:formal/theoretical] [metadata + abstract/accepted text] [@list2014free]

8. **FOLIO provides expert-written natural-language/FOL pairs and machine-checkable logical labels.** The ACL abstract describes 1,430 unique conclusions drawn from 487 premise sets, with FOL annotations checked by an inference engine. The paper also evaluates NL-to-FOL translation. Its full text separates syntactic validity from execution accuracy and explicitly leaves a more reliable translation metric for future work. A syntactically valid formula can therefore still fail to capture the intended reasoning problem. [Marr:A] [Evidence:computational] [metadata + primary abstract/full text] [@han2024folio]

9. **General autoformalization remains far from perfect even on curated mathematics.** The repository’s verification of Wu and colleagues records 25.3% of competition problems translated perfectly into Isabelle/HOL in the cited study. This is a direct measurement against a formal reference, not evidence about every domain or about informal philosophical positions. [Marr:A] [Evidence:computational] [repository + abstract] [@wu2022autoformalization]

10. **Solver-backed reasoning can improve accuracy while semantic translation remains the weak link.** The repository’s Logic-LM record describes gains from symbolic solvers and notes that self-refinement can raise executability while accuracy stagnates because solver feedback addresses syntax rather than semantics. This is the same distinction as CFS’s formal fidelity versus intended-target fidelity. [Marr:A] [Evidence:computational] [repository full text] [@pan2023logiclm]

11. **Expert opinion research is not yet an expert-agreement metric for formalization.** Poszler, Portmann, and Lütge interviewed 12 experts about formalizing ethical principles in AI and report clusters of practical, societal, and epistemic arguments. The study documents reasons for and against the enterprise; it does not measure independent experts producing and agreeing on formalizations of the same philosophical text. [Marr:C/A] [Evidence:behavioural/review] [metadata + abstract] [@poszler2025formalizing]

12. **Direct evidence on machine–expert equivalence is narrower than the broad ambition.** FOLIO and autoformalization provide benchmarks against annotated or formal references, but this bounded search found no general study measuring how often multiple experts and machines independently produce equivalent adequate formalizations of the same philosophical claims. Legal-formalization methodology work confirms that evaluation is an active concern, but no quantitative agreement result is attributed to it here. [Marr:C/A] [Evidence:review] [bounded search] [@libal2022evaluation]

## Landmark projects and what they establish

| Key | Formalism or method | Established relative result | Residual interpretive question |
|---|---|---|---|
| fitelson2007steps | computational metaphysics | landmark research programme | which metaphysical commitments are encoded |
| oppenheimer2011computationally | PROVER9 and definite descriptions | simpler valid argument from fewer non-logical premises | premise soundness and representational adequacy |
| benzmuller2014automating | higher-order automated theorem proving | proof and criticism relative to Gödel encoding | adequacy of modal/higher-order premises |
| baumgartner2008adequate | criteria of adequate formalization | explicit adequacy proposal | rival formalizations and philosophical acceptance |
| halpern2005causes | structural causal models | counterfactual definitions tested on difficult examples | variable choice, mechanisms, and context |
| list2014free | physical/agential possibility and levels | compatibility under stated non-reductive assumptions | whether agential possibility is explanatory and real |
| han2024folio | first-order logic and inference engine | annotated reasoning benchmark and translation tasks | semantic fidelity of NL-to-FOL translation |
| wu2022autoformalization | LLM to Isabelle/HOL | measured perfect translation on a subset | generality and target adequacy outside benchmark |

## Main objections and responses

### Formalization as interpretation

**Objection:** a formal proof validates a selected reading, not the informal position itself.  
**Response:** this is a genuine limit. The practical remedy is not to abandon formalization but to preserve multiple defensible readings, correspondence rules, premises, and disagreements, and to assess what each reading changes.

### Loss of content

**Objection:** formal languages omit pragmatic, historical, or normative content.  
**Response:** Dutilh Novaes’s wider account and the philosophical-formalization literature show that the carrier can have cognitive and social roles beyond its formal content. A complete claim must state which aspects are intentionally outside the formal contract.

### Logical pluralism

**Objection:** classical, modal, higher-order, structural, and argumentation frameworks need not give the same verdict.  
**Response:** that is a reason to report the framework as an index. A contradiction between formalizations refutes their compatibility only under stated translations and shared meanings, not automatically the informal position.

### Circularity and question-begging

**Objection:** the desired conclusion may be built into premises, variable choice, or the proof encoding.  
**Response:** provenance and independent premise review are essential. A smaller premise set can clarify rather than eliminate this problem, as the Oppenheimer–Zalta example illustrates.

### Human agreement as gold standard

**Objection:** expert references are themselves inconsistent or theory-laden.  
**Response:** correct. Agreement should be measured rather than presumed, and disagreement should remain visible. A human reference supplies a responsible comparison, not infallibility.

## Open questions

1. What is expert–expert agreement on independently formalizing the same informal argument before discussion, and which disagreements survive a stated adequacy criterion?
2. Can machine-generated formalizations match that expert distribution without training on the evaluation texts?
3. Can a system preserve several non-equivalent formalizations and identify the change in interpretation that separates them?
4. Does counterexample-guided revision improve the informal adequacy of a formalization or only its formal consistency?
5. Can a formal result such as List’s level distinction be translated into CFS transports without quietly changing the physical and agential contracts?
6. Who should own the adequacy decision when a machine, domain expert, and affected user prefer different readings?

## Bearing on CFS (non-evidential)

Formalization is best represented as a constructed organization and transport with a provenance, not as a transparent relabelling. Multiple defensible transports may exist for one informal target. CFS can record them, but fidelity to a selected formal organization does not by itself answer the original philosophical question. This is an application of the attachment’s own question-fidelity and scope discipline, not a refutation of it.

## Sources

Full entries are in `supplementary/references.bib`. Verification records distinguish metadata-only landmarks from abstract- or full-text-supported claims. Existing repository records are reused for Wu and Pan. No claim is made that this bounded supplement exhausts the field of philosophical formalization.
