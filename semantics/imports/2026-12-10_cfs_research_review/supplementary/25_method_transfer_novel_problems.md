---
id: "25-supplement"
title: "Adapting known methods to verifiably novel problems: bounded supplementary note"
status: draft
created: 2026-12-10
method: "LLM-assisted targeted literature review; Scholar, Crossref, OpenAlex, ACL Anthology, and repository verification records"
base_commit: d23ea42381f9b915930af9e73844f6108be15762
related_topics: ["09", "11", "20", "22", "23", "27"]
---

# Adapting known methods to verifiably novel problems

## Scope and verification convention

This note begins planned topic 25. It separates analogical retrieval, structural mapping, method adaptation, and method construction in humans, language models, and hybrid systems. It does not attempt a complete meta-analysis of transfer or a current leaderboard. Quantitative claims are limited to sources whose repository or primary-text record was checked. Search date: 2026-12-10.

## Key findings

1. **Analogical transfer has separable access and use stages.** The classic Gick–Holyoak paradigm distinguishes having an analogous source available from spontaneously noticing and using it. A source can remain unused until a hint or surface/structural cue makes it relevant. Exact effect rates are not reported here because the original articles were metadata-verified but not read in full for this supplement; the access/use distinction is also summarized in the Open Encyclopedia of Cognitive Science’s analogy article listed in Sources. [Marr:A] [Evidence:behavioural/review] [@gick1980analogical; @gick1983schema]

2. **Structure mapping privileges relations and higher-order organization.** Gentner’s theory maps relations rather than object attributes and uses higher-order relations to supply systematicity. This gives a precise rival to an account in which transfer is triggered only by surface similarity. It does not say that every successful mapping constructs a new method; many mappings reuse an existing relational schema. [Marr:A] [Evidence:theoretical] [metadata + publisher abstract] [@gentner1983structure]

3. **Expertise changes which similarities guide spontaneous transfer.** Novick’s three experiments supported the predictions that experts would show more spontaneous positive transfer when problems shared structure without surface features, while novices would show stronger negative transfer when surface features were shared without structure. This makes the prior repertoire and problem representation part of the explanation of transfer. [Marr:A] [Evidence:behavioural] [metadata + abstract] [@novick1988analogical]

4. **“Far transfer” is not one quantity.** Barnett and Ceci identify nine dimensions along which transfer can vary and argue that a single effect size is misleading. They find substantial evidence under some conditions while emphasizing that many important condition combinations remain untested. A claim that people or models “can transfer” must therefore specify content, task, context, and temporal/functional distance. [Marr:C/A] [Evidence:review] [metadata + abstract] [@barnett2002when]

5. **Positive LLM analogy results need task-specific qualification.** Webb, Holyoak, and Lu reported that GPT-3 matched or exceeded human performance in most of their settings, but the repository’s full-text verification notes that college students clearly outperformed it on story analogies and that only near story analogies were reliably above chance. This is evidence of substantial analogical capability in some formats, not a general proof of robust cross-domain transfer. [Marr:C/A] [Evidence:computational] [repository full-text correction] [@webb2023emergent]

6. **Counterfactual alphabets expose a human–model difference.** Lewis and Mitchell used permuted and non-letter symbol alphabets. Their peer-reviewed CogSci version reports humans remaining relatively constant while GPT models decline from standard to altered formats. The verification record also notes a code-executing GPT-4 reply from Webb and colleagues, which changes the system being assessed by adding a tool and a procedure. [Marr:C/A] [Evidence:computational/behavioural] [repository corrected record; full text read by repository verifier] [@lewis2024using]

7. **The 2026 peer-reviewed replication/extension again finds weaker model transfer.** Stevenson and colleagues compared 42 children and 62 adults with repeated runs of four selected LLMs on matched Latin, Greek, and symbol-alphabet analogies. Children and adults generalized across unfamiliar domains more readily than the tested models. The paper also reports rule-specific checks and error analyses; some model failures track missing or brittle predecessor/successor operations, while those checks do not fully explain the analogy-transfer decline. This is strong evidence about these models and this task family, not a universal result about all later systems. [Marr:C/A] [Evidence:computational/behavioural] [metadata + full text accessed through ACL/arXiv] [@stevenson2026generalize]

8. **Counterfactual tasks show partial abstract skill alongside consistent degradation.** Wu and colleagues’ 11-task framework finds nontrivial performance on counterfactual variants but substantial, consistent deterioration relative to defaults. The correct conclusion is mixed: models are not simply reciting every answer, and their performance does not establish a uniformly transferable method. [Marr:C/A] [Evidence:computational] [repository + primary abstract] [@wu2024reasoning]

9. **GSM-Symbolic separates familiar performance from robustness to structural and numerical edits.** The repository’s OpenReview verification reports declines when numerical values change, further deterioration as clauses increase, and drops of up to 65% when a seemingly relevant but non-contributing clause is added. These results provide concrete change-list cases for testing whether a model’s method remains faithful under edits. [Marr:C/A] [Evidence:computational] [repository + OpenReview abstract] [@mirzadeh2025gsmsymbolic]

10. **Library learning can construct reusable symbolic components without proving unrestricted novelty.** DreamCoder grows a library through refactoring and learns a search policy across multiple domains. This is a real case of method/component construction within a supplied DSL and task framework. It does not show that the target problem class was absent from all prior experience, and library growth alone does not settle whether a CFS-level new question was constructed. [Marr:A] [Evidence:computational] [repository + abstract] [@ellis2021dreamcoder]

11. **A sound checker can recover performance without creating the method or target.** The repository’s planning and oracle literature shows gains from solvers, validators, tests, and counterexample feedback. Those gains are relative to a formal model and evaluator. When the model writes the method but people supply the final evaluator, the resulting history is mixed rather than wholly machine-originative. [Marr:C/A] [Evidence:formal/computational] [repository notes 11, 22, and 23] [@pan2023logiclm; @kambhampati2024position]

12. **Explicit structure plus measured transfer plus verified novelty remains an unresolved combination.** Note 27’s 2026-12-10 search found no demonstration combining all three. Close cases used held-out combinations, larger instances of trained algorithms, learned mappings, or public benchmarks without contamination control. “Not found” here is a bounded search result, not an impossibility theorem. [Marr:C/A] [Evidence:review] [@chollet2019measure]

## Landmark paradigms

| Key | Novelty manipulation | What it diagnoses | Main limitation for a CFS origin claim |
|---|---|---|---|
| gick1980analogical | source analogue available with or without prompt | retrieval and noticing | does not by itself show method construction |
| novick1988analogical | structural versus surface match across expertise | prior repertoire and representation | expertise is correlated with more than representation |
| lewis2024using | permuted and symbol alphabets | robustness of an analogy method | prior exposure is not fully auditable |
| stevenson2026generalize | matched Latin/Greek/symbol tasks in children, adults, LLMs | near and far transfer plus rule prerequisites | the tested models and one task family bound the conclusion |
| wu2024reasoning | counterfactual task assumptions across 11 tasks | abstract skill versus narrow procedures | counterfactual does not mean absent from pretraining |
| mirzadeh2025gsmsymbolic | number, clause, and irrelevant-clause edits | robustness under changes to a mathematics task | measures performance, not internal construction history |
| ellis2021dreamcoder | new tasks within multiple supplied domains | library/component growth and reusable abstractions | DSL and evaluation framework are supplied |

## Challenges and responses

- **Challenge:** models already exhibit emergent analogical reasoning.  
  **Response:** positive results stand for particular tasks and models. Counterfactual-alphabet and counterfactual-task studies show that the same systems can lose performance sharply under changes people tolerate. Both sides need to be reported.

- **Challenge:** humans also fail at far transfer.  
  **Response:** correct. Retrieval prompts, surface similarity, expertise, and task context matter. The human comparison is not an ideal of spontaneous perfection; it is a set of conditions under which transfer does or does not occur.

- **Challenge:** adding code execution or a solver answers the objection.  
  **Response:** it changes the system and its boundary. Evaluate the hybrid explicitly, record who supplied the formal target and evaluator, and do not attribute the whole result to the base model.

- **Challenge:** a new answer on a new task shows a new method.  
  **Response:** it does not. The same method can produce new answers. A construction claim needs changes in the method’s organization or bindings and a history showing who produced them.

- **Challenge:** a held-out split verifies novelty.  
  **Response:** it verifies an allocation rule within a known generator. It does not establish absence from pretraining, prior repertoire, or designer knowledge. Those are different claims and can remain partially unknown.

## Open questions

1. Does an explicit structure-preserving map improve performance on a target class independently verified as novel, under a structure-matched non-categorical control?
2. When tools improve transfer, which new bindings were constructed by the model, which by the tool, and which by the human evaluator?
3. Can a system adapt a known method by changing its organization rather than only its parameters? What intervention distinguishes those histories?
4. Do expert and novice humans differ in method construction after retrieval opportunity and domain knowledge are controlled?
5. What fraction of failures on novel formats comes from missing primitive operations rather than failure to compose them?
6. Can a checker-guided loop recover from a novel-format failure without being given the target method or a task-specific evaluator?

## Bearing on CFS (non-evidential)

The evidence supports CFS’s refusal to infer an account from outputs, but it also exposes how demanding `(New)` and `Build` are in practice. A rigorous test must establish the prior deployable repertoire, identify the constructed binding or contract, and record external contributions. Partial transfer can be real without originative construction, and a failed transfer cannot prove that no construction capacity exists.

## Sources

Full entries are in `supplementary/references.bib`. Repository verification is reused for Webb, Lewis, Wu, Mirzadeh, Ellis, Pan, and Kambhampati. New metadata/full-text evidence for Stevenson is in `supplementary/verification/`. The Open Encyclopedia analogy article is included as a secondary review for the access/use distinction, not as a replacement for the Gick–Holyoak originals.
