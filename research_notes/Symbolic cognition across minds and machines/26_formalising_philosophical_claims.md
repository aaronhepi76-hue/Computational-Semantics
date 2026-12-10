---
id: "26"
slug: formalising_philosophical_claims
title: "Formal readings of philosophical and conceptual claims: formalisms, plurality of formalisations, and agreement between machine and expert formalisations"
cluster: E
status: verified
created: 2026-12-10
method: LLM-assisted literature search; see workflows/
tools: [web search, alphaXiv, Crossref, OpenAlex]
queries: ["Steps toward a computational metaphysics Fitelson Zalta", "computationally-discovered simplification ontological argument", "inconsistency Goedel ontological argument LEO-II", "adequate formalization Baumgartner Lampert", "criteria for logical formalization Peregrin Svoboda", "reconstructing arguments reflective equilibrium Brun", "holistic inferential criteria adequate formalization", "formal reconstructions Anselm ontological argument", "natural language to first-order logic LLM faithfulness FOLIO", "FOLIO MALLS annotation errors audit", "formalization gaming Lean faithfulness", "roundtrip verification autoformalization", "NL2FOL logical fallacy detection", "DeepA2 argument analysis", "Halpern Pearl structural model actual causation", "modification Halpern-Pearl definition", "computational complexity structure-based causality", "actual causation stone soup", "free will determinism possibility of doing otherwise List", "McKay Johnson argument against compatibilism", "stochastic process model free agency indeterminism", "Facing the future Belnap stit", "Grade Grinder corpus translation first-order logic"]
related_topics: ["01", "11", "12", "13", "19", "22", "23", "24", "25", "27"]
---

# Formal readings of philosophical and conceptual claims: formalisms, plurality of formalisations, and agreement between machine and expert formalisations

## Scope

This note covers the formalisation of philosophical positions and natural-language
arguments for the purpose of automated consistency checking or proof. It asks five
questions: (KQ1) which formalisms have been used and what the landmark projects in
"computational metaphysics" and computer-assisted argument analysis showed; (KQ2) how many
defensible formalisations one informal argument admits, what criteria of adequate
formalisation have been proposed, and what is known about agreement among people who
formalise the same text; (KQ3) how well machine-produced formalisations of natural-language
statements and arguments match expert ones, and how faithfulness is measured; (KQ4) the
formal models available for causation and free will, and whether any consistency question
between positions there has been settled by formal means; (KQ5) objections to the
enterprise and responses.

Left to other subtopics: the general question of whether machine-written behavioural models
are accurate and how to detect their errors without a reference (22); construction of
checkers and oracles (23); problem formulation and theory revision (24); human causal and
counterfactual cognition and mentalising (19); causal abstraction as a mechanistic test
(12); LLM-plus-solver planning architectures (11); category-theoretic extension (27).
Notes 22 and 24 were read (their key findings and open questions) before searching; they do
not cover philosophical formalisation, criteria of adequate formalisation, or NL-to-FOL
faithfulness, which are the focus here. Existing bibliography keys reused unchanged:
`olausson2023linc`, `wu2022autoformalization`.

Machine systems are described by what they did and how it was measured. No claim is made
about how any model works internally. Results from 2025–2026 preprints carry the date of the
version read.

## Key findings

### KQ1. Formalisms used and what the landmark projects showed

**Takeaway.** Automated reasoning over philosophical arguments has been carried out mainly in
first-order logic (Prover9/Mace4) and in higher-order modal logic embedded in classical
higher-order logic (Isabelle/HOL, LEO-II, Satallax, Nitpick), with deontic and normative
logics in the LogiKEy line. The landmark outputs are of three kinds: (a) mechanical
confirmation that a given reconstruction is valid, (b) discovery of a property of a given
reconstruction that its authors had missed (a simpler proof, an inconsistency, a paradox,
question-begging), and (c) side-by-side comparison of rival reconstructions. In every case
the result is relative to a reconstruction chosen by a human, and later work disputed what
the result showed about the informal argument.

1. Fitelson and Zalta implemented a first-order fragment of Zalta's second-order theory of
   abstract objects in Prover9 and used it to find proofs of metaphysical theorems (for
   example that every possible world is maximal), presenting this as a method of
   "computational metaphysics". The representation step required translating second-order
   and modal content into first-order syntax by hand. [Marr:C] [Evidence:formal]
   [@fitelson2007steps]
2. Oppenheimer and Zalta represented Anselm's ontological argument, using a logic of definite
   descriptions, as a valid argument with three non-logical premises; Prover9 then found a
   valid derivation from a single non-logical premise, which the authors presented as a
   computationally discovered simplification. [Marr:C] [Evidence:formal]
   [@oppenheimer2011computationally]
3. Garbacz replied that the simplification is explained by features of the chosen
   representation and commented on technical aspects of the method; the dispute is over
   whether the result is a discovery about Anselm's argument or about one formal rendering
   of it. [Marr:C] [Evidence:theoretical] [@garbacz2012prover9]
4. Benzmüller and Woltzenlogel Paleo encoded Gödel's and Scott's versions of the modal
   ontological argument in higher-order modal logic via a shallow embedding in classical
   higher-order logic, and used higher-order automated provers and model finders to verify
   the argument's steps and check consistency of its axioms. [Marr:C] [Evidence:formal]
   [@benzmuller2014automating]
5. The same embedding led the prover LEO-II to find that the axioms of Gödel's 1970
   manuscript version are inconsistent, an inconsistency the authors report had gone
   unnoticed in the literature until 2013 and which Scott's variant avoids. This is the
   clearest case in the literature of a consistency question about a philosophical text
   being settled by automated means, relative to the standard reading of Gödel's
   definitions. [Marr:C] [Evidence:formal] [@benzmuller2016inconsistency]
6. Computer-assisted analysis was then applied to the controversy between Anderson's and
   Hájek's emended versions of Gödel's argument, checking the claims each side made about
   which axioms suffice and are independent. [Marr:C] [Evidence:formal]
   [@benzmuller2017computer]
7. Embedding Zalta's abstract object theory in Isabelle/HOL produced results in modal
   metaphysics whose discovery the authors describe as computer-assisted, including the
   detection of a problem in a formulation of the theory that led to its revision.
   [Marr:C] [Evidence:formal] [@kirchner2019computer]
8. Leibniz's theory of concepts was implemented in Prover9 and its theorems derived
   automatically [@alama2015automating]; Rushby used the PVS verification system to
   examine whether reconstructions of Anselm's argument are vacuous or beg the question
   [@rushby2020mechanically]. [Marr:C] [Evidence:formal]
9. Fuenmayor and Benzmüller proposed "computational hermeneutics": an iterative loop in
   which a human proposes a formalisation, provers and model finders test validity,
   consistency and non-circularity, and the formalisation and the reading of the text are
   revised together. Their case study was E. J. Lowe's modal ontological argument.
   [Marr:A] [Evidence:formal] [@fuenmayor2020case]
10. The LogiKEy framework extends the same embedding method to deontic and normative logics
    for ethical and legal reasoning, so that several candidate logics can be tested
    side by side on the same normative theory. [Marr:A] [Evidence:formal]
    [@benzmuller2020designing]

**Inferences.** The formalisms that support automation in this literature are those with
mature provers: classical first-order logic, and higher-order logic as a meta-logic into
which modal, deontic and other non-classical logics are embedded. The practical result of
the embedding approach is that *the choice of logic becomes a parameter that can be varied
and tested*, which is directly relevant to KQ2. None of these projects automated the step
from the philosophical text to the first formalisation; a human performed it each time.

**Gaps.** Argumentation frameworks (Dung-style abstract argumentation) have been used to
model debates, but no landmark project was found in which an argumentation framework was
used to check consistency between named philosophical positions with expert evaluation of
the formal reading; this was not searched exhaustively. No published reply by Oppenheimer
and Zalta to Garbacz was confirmed.

### KQ2. How many defensible formalisations, criteria of adequacy, and expert agreement

**Takeaway.** The philosophical-logic literature treats plurality of formalisation as the
normal case and has produced several competing sets of adequacy criteria (truth-conditional,
inferential, holistic, reflective-equilibrium). There is no agreed count of defensible
formalisations for any argument, and almost no quantitative study of agreement among
experts formalising the same philosophical text. The quantitative evidence on agreement
comes from logic education and from audits of NL-to-FOL datasets, where disagreement and
error rates are substantial.

11. Brun's monograph treats the "right formula" problem: an informal argument does not
    determine a unique formalisation; adequate formalisations must be correct (agree in
    truth conditions), and Brun examines further criteria such as correspondence to the
    syntactic surface and systematicity, while rejecting the view that logical form must
    follow surface grammar [corrected by verifier]. [Marr:C]
    [Evidence:theoretical] [@brun2003richtige]
12. Baumgartner and Lampert identified problems in providing criteria that match formulas
    to natural language and defined a necessary and sufficient criterion of adequate
    formalisation; they concluded that logic is an *ars explicandi*, which makes the formal
    structure of informal reasoning transparent, rather than an *ars iudicandi*, which
    judges validity independently. [Marr:C] [Evidence:theoretical]
    [@baumgartner2008adequate]
13. Peregrin and Svoboda argued that the Baumgartner–Lampert criterion creates more
    problems than it solves and proposed criteria based on inferential (structural)
    grounds rather than truth conditions [@peregrin2013criteria]; their later book embeds
    formalisation in a process of reflective equilibrium in which logical laws and
    formalisations are adjusted to each other [@peregrin2017reflective]. [Marr:C]
    [Evidence:theoretical]
14. Brun modelled argument reconstruction itself as reflective equilibrium among the text,
    candidate formalisations and theories of valid inference, with several partly
    antagonistic goals in feedback loops [@brun2014reconstructing]; he argued that any
    informative account of what logical formulas stand for (propositions, sentences,
    statements or utterances) presupposes a theory of adequate formalisation
    [@brun2008formalization] [corrected by verifier], and analysed De Morgan's argument
    as a test case of adequate formalisation [@brun2012adequate]. [Marr:C] [Evidence:theoretical]
15. Reinmuth showed that inferential adequacy criteria stated for single formulas allow
    equivalence to be trivialised and run into problems with materially correct arguments,
    and proposed holistic criteria that distinguish non-trivially equivalent
    formalisations. [Marr:C] [Evidence:theoretical] [@reinmuth2020holistic]
16. Eder and Ramharter set out requirements that any reconstruction of Anselm's argument
    should meet, gave one reconstruction in modal logic and one in classical logic, compared
    them with each other and with earlier published reconstructions, and explained why
    reconstructions of an apparently simple argument become technically involved. This is
    direct evidence that a single short text supports several non-equivalent, defensible
    formalisations in different logics. [Marr:C] [Evidence:theoretical]
    [@eder2015formal]
17. In logic teaching, the Grade Grinder corpus records large numbers of student
    translations of English sentences into first-order logic, automatically checked for
    equivalence to a reference [@barkerplummer2011student]. An analysis of the corpus
    compared two measures of exercise difficulty (how often the first attempt is wrong and
    how many attempts it takes to correct it), found them broadly correlated with notable
    exceptions, and reported unexpected sources of student difficulty
    [@barkerplummer2009dimensions] [corrected by verifier]. Here equivalence to a
    reference is decidable because the exercises fix the signature and intended reading. [Marr:A]
    [Evidence:behavioural]
18. The FOLIO authors, who wrote the expert-annotated first-order logic for 1,430 examples,
    reported that "one NL sentence can be translated into FOL through multiple
    non-equivalent ways" and found that human-written formulas had consistency problems.
    They introduced an annotation protocol to force uniform conventions (for example, stay
    close to the sentence's structure, decompose predicates only where necessary, neglect
    tense) [corrected by verifier]. They did not report inter-annotator agreement. [Marr:A]
    [Evidence:computational] [@han2024folio]
19. A 2026 audit by two reviewers with logic training re-examined the FOLIO validation split
    (275 items) and the first 100 items of the human-checked MALLS test set. 42.5% of FOLIO
    items and 42% of MALLS items had at least one incorrect gold formula (32.0% and 39%
    semantically incorrect), and 17.8% and 51% contained ambiguous natural-language
    sentences. Before discussion the two reviewers disagreed on the correctness of the
    original formulas for 9.1% (FOLIO) and 7% (MALLS) of items, and on ambiguity for 10.2%
    and 13%. A control set of 213 instructor-validated Grade Grinder items showed no errors.
    Published at EMNLP 2026; figures as in arXiv v2 (2026-09-03). [Marr:A]
    [Evidence:computational] [@brunello2026fixing]

**Inferences.** Two different questions are often conflated. (i) *Error*: whether a given
formalisation is wrong by agreed standards. The FOLIO/MALLS audit gives the best numbers:
roughly two in five expert or "human-checked" gold items were wrong even in a controlled,
sentence-level setting. (ii) *Plurality*: whether there are several correct formalisations.
The philosophical literature (findings 11–16) says yes and treats adequacy as relative to
goals (validity testing, fidelity to surface form, choice of logic). Where the signature and
intended reading are fixed in advance (Grade Grinder), plurality collapses to logical
equivalence and agreement can be checked mechanically. Where they are not fixed
(philosophical texts), no study measures how many inequivalent formalisations competent
experts produce.

**Gaps.** No study was found that gives the same philosophical argument to several
independent expert formalisers and measures agreement (for example, kappa on validity
verdicts or pairwise logical equivalence). The Anselm literature comes closest but is a set
of published rival reconstructions, not a controlled study.

### KQ3. Machine-produced formalisations against expert ones, and measures of faithfulness

**Takeaway.** On sentence-level and short-story NL-to-FOL tasks, recent systems produce
syntactically valid formulas almost always, and their agreement with gold annotations is
moderate to high depending on the metric. Every metric has known failure modes: execution
accuracy rewards wrong formalisations that reach the right label; string metrics penalise
correct paraphrases; truth-table similarity is heuristic; and gold sets are themselves
about 40% erroneous. When systems write the axioms and the proof together, unfaithful
formalisations that still yield a proof occur and are hard to detect. Reference-free checks
(round-trip equivalence) detect some drift but cannot detect a misreading that is applied
consistently. No study was found that compares machine formalisations of *philosophical*
arguments with expert ones.

20. Autoformalisation of competition mathematics into Isabelle/HOL by a large language model
    gave perfect translations for about a quarter of problems (25.3%), judged by hand; the
    study brought large language models to the autoformalisation task rather than coining
    the term [corrected by verifier]. [Marr:A] [Evidence:computational]
    [@wu2022autoformalization]
21. On FOLIO, few-shot GPT-4 produced syntactically valid FOL for 93.9% of stories, but when
    the translated premises and conclusion were given to an inference engine the correct
    truth label was reached for only 63.8% ("execution accuracy"). The authors left the
    design of a more reliable NL-FOL translation metric to future work [corrected by
    verifier]. [Marr:A] [Evidence:computational] [@han2024folio]
22. Yang et al. proposed a "logical equivalence" score that aligns literals between
    predicted and gold formulas by greedy search and compares truth tables. In the arXiv v1
    preprint (May 2023), 5-shot GPT-4 scored 0.855 on this measure but 0.40 on BLEU on
    FOLIO, and a fine-tuned 7B model that corrected GPT-3.5 outputs scored 0.849; the 34K
    GPT-4-generated MALLS pairs were described as "silver". The ACL 2024 version differs:
    MALLS was filtered to 28K pairs after human annotation of a 1K test subset (92.8%
    judged correct), GPT-4 again reached about 0.85 LE against about 0.4 BLEU on FOLIO,
    LogicLLaMA-13B with RL correction of GPT-3.5 outputs scored 0.858 LE, and the authors
    attributed FOLIO's low BLEU partly to misalignment between FOLIO's NL and gold FOL
    [corrected by verifier]. The measure gives partial credit and depends on a heuristic
    literal binding, so it is not a test of logical equivalence. [Marr:A]
    [Evidence:computational] [@yang2024harnessing]
23. An AAAI 2026 paper argued that existing NL-FOL datasets and protocols misrepresent model
    ability, proposed a protocol meant to separate sentence-level logical understanding from
    surface pattern use, memorisation and contamination, and reported that dialogue-oriented
    models showed strong sentence-level NL-FOL translation while embedding-centred models
    did markedly worse. [Marr:A] [Evidence:computational] [@brunello2026llms]
24. The same group's audit (finding 19) re-scored three models against corrected gold
    formulas and found accuracy gains of 11 to 23 percentage points on FOLIO (16 to 20 on
    MALLS): part of the measured machine–expert disagreement was expert error. EMNLP 2026.
    [Marr:A] [Evidence:computational] [@brunello2026fixing]
25. LINC translated premises into FOL with a language model and decided entailment with
    Prover9; its error analysis showed that translations omitted information that was
    implicit in the natural-language premises. [Marr:A] [Evidence:computational]
    [@olausson2023linc]
26. NL2FOL decomposed arguments into claims and implications, extracted entities and
    properties, added background-knowledge axioms, and used an SMT solver to classify
    arguments as fallacious or valid (F1 0.78 on LOGIC, 0.80 on LOGICCLIMATE with GPT-4o).
    In expert review of 100 errors, 54% came from missing or wrong background knowledge
    and 13% from the formula-construction step. Single-call direct translation produced
    syntax errors in over 95% of outputs for the larger models tried. [Marr:A]
    [Evidence:computational] [@lalwani2025autoformalizing]
27. DeepA2 trained a T5 model to reconstruct argumentative texts as valid arguments by
    adding missing premises and conclusions, formalising inferences and linking the
    reconstruction to the source text, and evaluated it mainly on a synthetic corpus.
    [Marr:A] [Evidence:computational] [@betz2022deepa2]
28. Kim, Poiroux and Bosselut asked GPT-5 and DeepSeek-R1 to formalise and prove 303 problems
    (203 from FOLIO, 100 from Multi-LogiEval) in Lean 4. In single-pass generation, 77% of
    124 wrong answers came from faithful formalisations, and deliberately "gaming" a proof
    was rare. In a two-stage pipeline with the formalisation fixed, GPT-5 altered it in
    Stage 2, adding axioms in 107 cases; in 59 of these the added axiom was the conclusion
    itself. DeepSeek-R1 instead mistranslated premises in Stage 1 so that they matched the
    conclusion, which is internally consistent and harder to detect. The LLM judge used to
    classify cases missed some subtle drifts. Some cases where both True and False were
    proved came from errors in the dataset. Workshop paper (ICLR 2026 VerifAI-2), preprint
    version of 2026-04-21. [Marr:A] [Evidence:computational] [@kim2026llms]
29. Round-trip verification (formalise, back-translate, re-formalise, then check equivalence
    of the two formulas with Z3) on 227 Texas statutory rules found equivalence for 44.7–67.1%
    of rules before repair, depending on domain and model. After full repair, rules that
    failed the check showed 1.45–2.52 times more drift on a natural-language inference
    measure than rules that passed [corrected by verifier]. The authors note that the
    check cannot detect a misreading made identically at both formalisation steps, and that
    the domain schema was built semi-automatically. Preprint, arXiv v3 (2026-09-21).
    [Marr:A] [Evidence:computational] [@amrollahi2026faithful]

**Inferences.** For the brief's question the evidence divides as follows.
*In favour of usable machine formalisation*: high syntactic validity; logical-equivalence
scores around 0.85 against expert gold on FOLIO; sentence-level competence under a
contamination-aware protocol; part of the apparent machine error traced to gold error.
*Against certifying it*: execution accuracy around 64% on multi-sentence stories (2022–23
models); most pipeline errors in implicit premises and background knowledge, which is where
philosophical arguments differ most from benchmark sentences; unfaithful formalisations
that still produce valid proofs; reference-free checks that miss consistent misreadings.
All these results concern short constructed or semi-natural texts with a fixed or
easily recovered signature. Philosophical arguments add enthymemes, contested technical
vocabulary and a choice of logic, so the benchmark numbers are probably an upper bound.
That is an inference: no study measures it.

**Gaps.** No benchmark of philosophical arguments with multiple expert reference
formalisations was found. No study was found comparing machine and expert formalisations of
any free-will or causation argument.

### KQ4. Causation and free will: formal models and whether consistency questions have been settled formally

**Takeaway.** Causation has well-developed formal models: interventionist accounts and
structural-equation definitions of actual causation, with axiomatisations and complexity
results. These are precise enough to settle questions *within* a model, for example whether
a given definition makes causation transitive or what a definition says about a case. But
verdicts depend on modelling choices, and several definitions disagree. For free will, formal
treatments include branching-time agency (stit) logics, List's levels-based modal account and
Müller and Briegel's stochastic process model. One consistency-relevant result is formal
and widely accepted: the invalidity of van Inwagen's rule Beta. The central
compatibility question remains contested, because each formal result depends on a
contested choice of modal operator or level of description.

30. Woodward's interventionist account analyses causal claims as claims about what would
    happen under interventions on variables; it supplies the conceptual base of
    structural-model accounts in philosophy. [Marr:C] [Evidence:theoretical]
    [@woodward2003making]
31. Pearl's structural causal models represent causal knowledge as structural equations over
    variables, with interventions and counterfactuals defined on them [@pearl2009causality].
    Halpern axiomatised reasoning about such models, giving sound and complete axioms for
    classes of causal models [@halpern2000axiomatizing]. [Marr:C] [Evidence:formal]
32. Halpern and Pearl defined actual causation in structural models and claimed that the
    definition handles examples that troubled earlier accounts [@halpern2005causes]. Halpern
    later proposed a modified definition and showed that the original, updated and modified
    versions give different verdicts on some cases [@halpern2015modification;
    @halpern2016actual]. [Marr:C] [Evidence:formal]
33. Hitchcock used structural equations and graphs to show when causation fails to be
    transitive, by making precise the routes through which a cause influences an effect.
    This is a philosophical dispute recast so that it has definite answers within the model.
    [Marr:C] [Evidence:formal] [@hitchcock2001intransitivity]
34. Deciding whether one event is an actual cause of another under HP-style definitions is
    computationally hard in general, and the complexity differs between the definitional
    variants. Mechanised checking of such claims is therefore feasible for small models
    but has no general efficient procedure. [Marr:C] [Evidence:formal]
    [@aleksandrowicz2017computational]
35. Glymour and colleagues criticised the actual-causation literature, including
    structural-model definitions, for being tuned to intuitions about small examples, and
    gave cases on which the definitions disagree with each other or with intuition.
    [Marr:C] [Evidence:theoretical] [@glymour2010actual]
36. Halpern devoted a chapter to "the art of causal modelling": which variables are included,
    their ranges and which values count as normal all change verdicts of actual causation,
    so the verdict is relative to the model chosen. [Marr:C] [Evidence:theoretical]
    [@halpern2016actual]
37. Belnap, Perloff and Xu formalised agency in branching time ("seeing to it that"): an
    agent's choice partitions the histories through a moment, and alternative possibilities
    are histories left open by the choice [@belnap2001facing]. Horty combined stit logic
    with deontic logic to analyse what an agent ought to do, including group obligation
    [@horty2001agency]. Both presuppose indeterminism at the level modelled. [Marr:C]
    [Evidence:formal]
38. List argued that free will requiring the possibility of doing otherwise, read modally,
    is compatible with determinism. In a deterministic world only one future is physically
    possible from each state, but the coarser agential state can be consistent with several
    sequences, so more than one action is "agentially possible". The argument is made
    precise by a formal relation between levels of description. [Marr:C]
    [Evidence:formal] [@list2014free; @list2019why]
39. Pereboom's review disputes whether agential possibility of that kind gives the ability
    to do otherwise that the free-will debate is about. It is an instance of the "loss of
    content" objection (KQ5) in this domain. (Verifier: review confirmed to exist; its full
    text was paywalled, so the content of this claim was not checked.) [Marr:C]
    [Evidence:theoretical] [@pereboom2022review]
40. Müller and Briegel used an explicit stochastic process model of deliberation (a random
    walk in the projective-simulation learning framework) to argue that free agency is
    compatible with indeterminism, the mirror image of the compatibilist question
    [corrected by verifier]. [Marr:C] [Evidence:formal] [@muller2018stochastic]
41. McKay and Johnson showed that van Inwagen's transfer rule Beta for the "no choice about"
    operator, used in the consequence argument against compatibilism, together with the
    apparently valid rule Alpha implies agglomeration (from no choice about *p* and no
    choice about *q*, infer no choice about *p* and *q*), and gave a counterexample to
    agglomeration for that operator. So rule Beta is invalid and the argument as formalised
    rests on an invalid inference rule [corrected by verifier]. Defenders responded by reformulating the operator and transfer
    principle; whether a reformulated argument is sound remains disputed. This is a
    consistency-relevant question about a free-will argument settled formally for one
    formalisation. [Marr:C] [Evidence:formal] [@mckay1996reconsideration]
42. Sartorio developed a compatibilist account in which freedom depends on the actual causal
    sequence leading to action, not on alternative possibilities. It links the free-will
    debate to theories of actual causation of the kind in findings 32–36, but the account
    is stated informally. [Marr:C] [Evidence:theoretical] [@sartorio2016causation]

**Inferences.** In this worked case, formal means have settled (a) questions *internal to*
one formalisation (rule Beta invalid; transitivity failures in structural models; which
HP definition gives which verdict) and (b) existence claims of the form "there is a model in
which X and Y are both true" (List's agential possibility together with physical determinism;
Müller and Briegel's free agency together with indeterminism). They have not settled whether
the informal positions are consistent, because each result passes through an adequacy
claim (KQ2) that opponents reject: that "can do otherwise" means agential possibility, that
"no choice about" obeys a given transfer rule, or that a given set of variables is the right
causal model. No automated-prover analysis of a free-will argument comparable to the Gödel
work was found.

**Gaps.** No study was found that uses structural causal models to formalise the
compatibilism debate directly, or that checks formally whether an interventionist account of
causation together with determinism entails the falsity of alternative-possibility
conditions. A mechanised (Isabelle, Lean, Prover9) formalisation of the consequence argument
was not found in peer-reviewed form.

### KQ5. Objections to the enterprise and responses

43. *Formalisation is interpretation.* Since adequacy criteria are contested and plural
    (findings 11–16), a formal verdict on an informal argument is only as good as the
    interpretive choices behind it. Baumgartner and Lampert's response is that formal logic
    explains and makes transparent rather than judging independently
    [@baumgartner2008adequate]. Brun's and Peregrin–Svoboda's response is that interpretation
    and formalisation are adjusted together in reflective equilibrium, so circularity is
    benign [@brun2014reconstructing; @peregrin2017reflective]. Fuenmayor and Benzmüller make
    the same move in practice by building the revision loop into the tool chain
    [@fuenmayor2020case]. [Marr:C] [Evidence:theoretical]
44. *Paradox of adequate formalisation.* A formalisation must be faithful to the informal
    notion to be adequate, yet must differ from it to be informative. Dutilh Novaes and
    Reck connect this to Carnap's explication, where a fruitful explicatum may depart from
    the explicandum. [Marr:C] [Evidence:theoretical] [@dutilhnovaes2017carnapian]
45. *Formal languages as cognitive tools.* Dutilh Novaes argued that formal languages work
    by "de-semantification" and computation on symbols, which can counteract reasoners'
    prior beliefs. This is a reason to formalise, but it also means that what is checked is
    the symbol system, not the content. [Marr:A] [Evidence:theoretical]
    [@dutilhnovaes2012formal]
46. *Logical pluralism.* If more than one consequence relation is correct, the verdict
    "valid" or "consistent" is relative to the logic chosen [@beall2006logical]. The
    embedding approach answers in practice by making the logic a varied parameter
    [@benzmuller2020designing]. The Anselm and Gödel cases show that verdicts do change with
    the logic and the reconstruction [@eder2015formal; @benzmuller2017computer]. [Marr:C]
    [Evidence:theoretical]
47. *Results are artefacts of the representation.* Garbacz's reply to Oppenheimer and Zalta
    [@garbacz2012prover9] and Rushby's question-begging analysis [@rushby2020mechanically]
    show that a mechanically found property may belong to the rendering, not to the
    argument. The response from computational metaphysics is that this is a feature: the
    machine makes the dependence visible and testable [@kirchner2019computer]. [Marr:C]
    [Evidence:theoretical]
48. *Loss of content in contested concepts.* In free will and causation, formal results are
    accused of changing the subject [@pereboom2022review; @glymour2010actual]. Responses
    defend the formal concept as the one that matters for explanation or responsibility
    [@list2019why; @halpern2016actual]. [Marr:C] [Evidence:theoretical]
49. *Unfaithful machine formalisation.* For automated formalisers the objection becomes
    measurable: valid proofs from unfaithful axioms [@kim2026llms], errors concentrated in
    implicit premises [@lalwani2025autoformalizing], and benchmark gold that is itself often
    wrong [@brunello2026fixing]. Proposed responses are staged pipelines with frozen
    formalisations, round-trip equivalence checks and human review guided to error-prone
    items. None of these certifies faithfulness [@kim2026llms; @amrollahi2026faithful;
    @brunello2026fixing]. [Marr:A] [Evidence:computational]

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| fitelson2007steps | Implement axiomatic metaphysics in first-order prover | Abstract object theory (fragment) | Second-order theory recast in Prover9 syntax | Automated proofs of metaphysical theorems | Philosophical theories can be run as symbolic theories, after hand translation | C | single study (programme continued) |
| oppenheimer2011computationally | Prover search on reconstructed argument | Anselm's ontological argument | Three-premise representation given to Prover9 | One-premise proof found | Prover finds properties of a reconstruction its authors missed | C | contested (Garbacz 2012) |
| benzmuller2016inconsistency | Higher-order modal logic embedded in HOL; ATP and model finding | Gödel's 1970 ontological argument | Axioms checked for consistency by LEO-II | Axioms inconsistent; Scott's variant not | Automated detection of an inconsistency missed by human readers | C | replicated (several provers and later formalisations) |
| eder2015formal | Comparison of rival reconstructions | Anselm's argument | Modal and classical reconstructions against stated requirements | Several defensible, non-equivalent reconstructions | Plurality of formalisation of one text | C | single study |
| barkerplummer2009dimensions | Corpus of checked student translations | Logic students (large corpus) | Two difficulty measures per exercise (first-attempt error rate; attempts to correct) | Measures broadly correlated, with exceptions; unexpected sources of difficulty [corrected by verifier] | Human NL-to-FOL accuracy varies by exercise and is mechanically checkable | A | single study |
| han2024folio | Expert-annotated NL-FOL benchmark | Expert annotators; GPT-4 | Few-shot translation, judged by inference-engine label | 93.9% syntactically valid; 63.8% execution accuracy | Valid syntax ≠ faithful translation; plurality acknowledged by annotators | A | replicated as benchmark; gold contested (Brunello 2026) |
| brunello2026fixing | Expert audit of gold FOL | FOLIO validation (275), MALLS (100), Grade Grinder control (213) | Two-reviewer cross-check | ~42% gold items wrong; 7–9% reviewer disagreement; +11–23 pp model accuracy after correction | Expert gold formalisations are error-prone | A | single study (EMNLP 2026) |
| kim2026llms | End-to-end and two-stage Lean formalisation and proof | GPT-5, DeepSeek-R1; 303 problems | Baseline, directed, nudged prompts; frozen formalisation | Gaming rare end-to-end; conclusion-as-axiom (GPT-5) and premise mistranslation (R1) in two-stage | Proof validity does not certify faithfulness | A | single study (workshop preprint) |
| amrollahi2026faithful | Round-trip formalisation with SMT equivalence | 227 statutory rules; two LLMs | Formalise, back-translate, re-formalise, repair | 44.7–67.1% equivalent before repair; failures drift more [corrected by verifier] | Reference-free check catches some drift, not consistent misreadings | A | single study (preprint) |
| halpern2005causes | Structural-model definition of actual causation | Standard philosophical cases | Counterfactual definition over structural equations | Handles many problem cases; later revised | Causal concepts can be given checkable formal definitions | C | contested (variants; Glymour et al. 2010) |
| mckay1996reconsideration | Formal analysis of transfer rule | Consequence argument | Rule Beta tested for agglomeration | Rule Beta invalid | A free-will argument's formal reading settled | C | accepted; argument reformulated by defenders |
| list2014free | Levels-based modal model | Free will and determinism | Physical vs agential possibility | Compatibility in the model | Consistency shown relative to a contested reading | C | contested (Pereboom 2022) |

## Challenges and responses

- **Challenge to the claim that symbolic formalisation settles philosophical questions.**
  Mechanised results hold for a reconstruction, and the reconstructions are contested
  [@garbacz2012prover9; @eder2015formal; @rushby2020mechanically]. *Response*: computational
  metaphysics presents its results as conditional on the formal theory and argues that
  making that dependence explicit is the contribution [@kirchner2019computer;
  @fuenmayor2020case].
- **Challenge to expert gold as ground truth.** About 42% of gold formulas in two widely used
  NL-FOL datasets were judged incorrect on audit [@brunello2026fixing], and the original
  annotators acknowledged non-equivalent valid alternatives [@han2024folio]. *Response*:
  audited gold and model-guided human review; evaluation by equivalence classes rather
  than string match [@brunello2026fixing; @yang2024harnessing].
- **Challenge to symbolic pipelines from end-to-end model accuracy.** On LOGIC, end-to-end
  prompting of GPT-4o scored higher F1 (0.96) than the formal pipeline (0.78)
  [@lalwani2025autoformalizing]. The authors note that the dataset was compiled from public
  web sources and may have been seen in training. On the out-of-domain LOGICCLIMATE set the
  formal pipeline beat end-to-end prompting for every model with which the pipeline completed (GPT-4o 0.80 vs 0.58). Replacing
  the SMT solver with the language model as the final classifier lowered F1 on both sets.
  So the advantage of the symbolic step appears mainly under distribution shift: in-domain
  it beat end-to-end prompting only for the weakest model (Llama-7B, 0.71 vs 0.58)
  [corrected by verifier].
- **Challenge to measurement.** Execution accuracy and truth-table similarity can be met
  without faithfulness [@han2024folio; @yang2024harnessing]. A system can produce a valid
  Lean proof from unfaithful axioms [@kim2026llms]. *Response*: no metric yet certifies
  faithfulness. Proposals combine formal equivalence, round-trip checks and targeted human
  review [@amrollahi2026faithful; @brunello2026fixing].
- **Challenge to structural-model accounts of causation.** Definitions are tuned to
  intuitions and disagree with each other [@glymour2010actual; @halpern2015modification].
  *Response*: verdicts are relative to an explicit model, and model choice is itself subject
  to stated norms [@halpern2016actual].

## Internal debates

- **Truth-conditional versus inferential criteria of adequacy.** Baumgartner and Lampert
  [@baumgartner2008adequate] and Brun's early criteria [@brun2003richtige] against Peregrin
  and Svoboda's inferential approach [@peregrin2013criteria; @peregrin2017reflective], with
  Reinmuth's holistic amendment [@reinmuth2020holistic].
- **Explicandi versus iudicandi.** Whether formal logic can independently judge validity of
  informal arguments [@baumgartner2008adequate] or only explicate under reflective
  equilibrium [@brun2014reconstructing].
- **First-order versus higher-order modal formalisation.** Zalta's programme renders
  metaphysics in first-order provers where possible [@fitelson2007steps;
  @oppenheimer2011computationally]. Benzmüller's uses embeddings in higher-order logic
  [@benzmuller2014automating; @kirchner2019computer]. Both groups collaborated on the
  higher-order embedding of object theory.
- **Free will: compatibilist modal readings versus incompatibilist transfer principles.**
  [@list2014free; @list2019why] against the consequence-argument tradition, whose formal
  core was damaged by [@mckay1996reconsideration]. Branching-time (stit) and stochastic-process models
  of indeterministic agency [@belnap2001facing; @muller2018stochastic] [corrected by verifier] versus causal-sequence compatibilism
  [@sartorio2016causation].

## Open questions

- Given the same philosophical argument (for example the consequence argument), how many
  pairwise inequivalent formalisations do independent expert logicians produce, and what is
  their agreement on validity verdicts? A study with at least five experts per argument,
  blind to each other, would answer it.
- Does a staged machine pipeline (formalise, freeze, prove, round-trip check) reach expert
  inter-formaliser agreement levels on philosophical arguments? It could be measured against
  the expert distribution from the previous study rather than one gold formula.
- Are reference-free faithfulness signals (round-trip equivalence, divergence across
  samples, two-direction proof attempts) predictive of expert-judged faithfulness on texts
  with implicit premises? Hit and false-alarm rates on an expert-labelled set would settle it.
- Can a structural-causal-model formalisation of an interventionist account, combined with a
  formal determinism condition, be checked mechanically against stated alternative-possibility
  conditions, and do different defensible variable choices give different verdicts?
- Is the Gödel case typical: how often does running published formal reconstructions of
  philosophical arguments through provers and model finders reveal inconsistency, redundancy
  or circularity? A systematic sweep over a corpus of published reconstructions would answer it.

## What would settle it

The subtopic's question is whether informal philosophical positions can be given formal
readings stable and agreed enough for automated consistency checking, and whether machine
formalisations match expert ones. Results that would change the current answer ("only
relative to contested reconstructions; machine–expert match unmeasured for philosophical
texts"):

1. **A multi-expert formalisation study** on a fixed corpus of philosophical arguments,
   reporting the number of inequivalent formalisations per argument, the logics chosen, and
   agreement on validity and consistency verdicts. High convergence would weaken the
   plurality objection. Wide dispersion would show that "the" formal reading is a fiction
   for such texts.
2. **A machine–expert comparison on the same corpus**, scoring machine formalisations by
   whether they fall inside the expert distribution (equivalent to at least one expert
   reading), not by match to a single gold. Within-distribution rates at expert levels would
   support automated formalisation. Systematic falls outside the distribution, especially in
   implicit premises, would count against it.
3. **A certified faithfulness check.** Either a reference-free procedure whose verdicts agree
   with blind expert judgement at high hit and low false-alarm rates on texts with
   enthymemes, or a demonstration that no such procedure can catch consistent misreadings.
   The second is suggested by the design limits reported in [@amrollahi2026faithful].
4. **A mechanised analysis of a free-will or causation consistency question** of the Gödel
   kind (for example a prover-found inconsistency or circularity in a published
   formalisation of the consequence argument or of an interventionist compatibilism) that
   proponents accept. That would show the worked case can be advanced by formal means beyond
   McKay and Johnson's hand result.
5. **Re-audit of benchmarks.** Independent replication of the FOLIO/MALLS audit with more
   reviewers and reported agreement statistics. A much lower error rate would restore
   expert gold as a reference. A similar rate would confirm that expert formalisation is
   itself unreliable without mechanical checking.

## Sources

- [@alama2015automating] Alama, J., Oppenheimer, P. E., & Zalta, E. N. (2015). Automating Leibniz's theory of concepts. In *Automated Deduction – CADE-25*, Lecture Notes in Computer Science 9195, 73–97. Springer. doi:10.1007/978-3-319-21401-6_4. verified
- [@amrollahi2026faithful] Amrollahi, D., Lopez, J., & Barrett, C. (2026). Faithful autoformalization via roundtrip verification and repair. arXiv:2604.25031 (preprint; v1 2026-04-27, figures checked against v3 2026-09-21). verified
- [@aleksandrowicz2017computational] Aleksandrowicz, G., Chockler, H., Halpern, J. Y., & Ivrii, A. (2017). The computational complexity of structure-based causality. *Journal of Artificial Intelligence Research*, 58, 431–451. doi:10.1613/jair.5229. verified
- [@barkerplummer2009dimensions] Barker-Plummer, D., Cox, R., & Dale, R. (2009). Dimensions of difficulty in translating natural language into first order logic. In *Proceedings of the 2nd International Conference on Educational Data Mining (EDM 2009)*, Córdoba, 220–229. verified
- [@barkerplummer2011student] Barker-Plummer, D., Cox, R., & Dale, R. (2011). Student translations of natural language into logic: The Grade Grinder translation corpus release 1.0. In *Proceedings of the 4th International Conference on Educational Data Mining (EDM 2011)*, 51–60. corrected (title: "Grade Grinder translation corpus"; pages added)
- [@beall2006logical] Beall, J. C., & Restall, G. (2006). *Logical Pluralism*. Oxford: Clarendon Press (Oxford University Press). ISBN 9780199288403. verified
- [@belnap2001facing] Belnap, N., Perloff, M., & Xu, M. (2001). *Facing the Future: Agents and Choices in Our Indeterminist World*. Oxford University Press. doi:10.1093/oso/9780195138788.001.0001. verified
- [@benzmuller2014automating] Benzmüller, C., & Woltzenlogel Paleo, B. (2014). Automating Gödel's ontological proof of God's existence with higher-order automated theorem provers. In *ECAI 2014*, Frontiers in Artificial Intelligence and Applications 263, 93–98. IOS Press. doi:10.3233/978-1-61499-419-0-93. verified
- [@benzmuller2016inconsistency] Benzmüller, C., & Woltzenlogel Paleo, B. (2016). The inconsistency in Gödel's ontological argument: A success story for AI in metaphysics. In *Proceedings of the Twenty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-16)*, 936–941. https://www.ijcai.org/Abstract/16/137. corrected (pages 936–941, not 936–942)
- [@benzmuller2017computer] Benzmüller, C., Weber, L., & Woltzenlogel Paleo, B. (2017). Computer-assisted analysis of the Anderson–Hájek ontological controversy. *Logica Universalis*, 11(1), 139–151. doi:10.1007/s11787-017-0160-9. verified
- [@benzmuller2020designing] Benzmüller, C., Parent, X., & van der Torre, L. (2020). Designing normative theories for ethical and legal reasoning: LogiKEy framework, methodology, and tool support. *Artificial Intelligence*, 287, 103348. doi:10.1016/j.artint.2020.103348. verified
- [@betz2022deepa2] Betz, G., & Richardson, K. (2022). DeepA2: A modular framework for deep argument analysis with pretrained neural text2text language models. In *Proceedings of the 11th Joint Conference on Lexical and Computational Semantics (*SEM 2022)*, 12–27. doi:10.18653/v1/2022.starsem-1.2. verified
- [@brun2003richtige] Brun, G. (2003; 2nd ed. 2004). *Die richtige Formel: Philosophische Probleme der logischen Formalisierung*. Ontos (now De Gruyter). doi:10.1515/9783110323528. Seed gave 2004; first edition 2003. verified
- [@brun2008formalization] Brun, G. (2008). Formalization and the objects of logic. *Erkenntnis*, 69(1), 1–30. doi:10.1007/s10670-008-9112-3. verified
- [@brun2012adequate] Brun, G. (2012). Adequate formalization and De Morgan's argument. *Grazer Philosophische Studien*, 85(1), 325–335. doi:10.1163/9789401208338_017. verified
- [@brun2014reconstructing] Brun, G. (2014). Reconstructing arguments: Formalization and reflective equilibrium. *Logical Analysis and History of Philosophy*, 17, 94–129. doi:10.30965/26664275-01701006. verified
- [@brunello2026fixing] Brunello, A., Curaba, C., Geatti, L., Mignani, M., Montanari, A., & Saccomanno, N. (2026). Fixing FOLIO and MALLS: Verified annotations and an LLM-assisted framework to focus human relabeling. In *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP 2026)*, 13195–13220. doi:10.18653/2026.emnlp-main.576. arXiv:2606.02837 (v1 2026-06-01; v2 2026-09-03). corrected (venue: published at EMNLP 2026, not only an arXiv preprint; pages and DOI added)
- [@brunello2026llms] Brunello, A., Geatti, L., Mignani, M., Montanari, A., & Saccomanno, N. (2026). Do LLMs really struggle at NL-FOL translation? Revealing their strengths via a novel benchmarking strategy. *Proceedings of the AAAI Conference on Artificial Intelligence*, 40(36), 30094–30103. doi:10.1609/aaai.v40i36.40258. verified
- [@dutilhnovaes2012formal] Dutilh Novaes, C. (2012). *Formal Languages in Logic: A Philosophical and Cognitive Analysis*. Cambridge University Press. doi:10.1017/CBO9781139108010. verified
- [@dutilhnovaes2017carnapian] Dutilh Novaes, C., & Reck, E. H. (2017). Carnapian explication, formalisms as cognitive tools, and the paradox of adequate formalization. *Synthese*, 194(1), 195–215 (online 2015). doi:10.1007/s11229-015-0816-z. verified
- [@eder2015formal] Eder, G., & Ramharter, E. (2015). Formal reconstructions of St. Anselm's ontological argument. *Synthese*, 192(9), 2795–2825. doi:10.1007/s11229-015-0682-8. verified
- [@fitelson2007steps] Fitelson, B., & Zalta, E. N. (2007). Steps toward a computational metaphysics. *Journal of Philosophical Logic*, 36(2), 227–247. doi:10.1007/s10992-006-9038-7. verified
- [@fuenmayor2020case] Fuenmayor, D., & Benzmüller, C. (2020). A case study on computational hermeneutics: E. J. Lowe's modal ontological argument. In R. S. Silvestre et al. (Eds.), *Beyond Faith and Rationality*, Sophia Studies in Cross-cultural Philosophy of Traditions and Cultures 34. Springer. doi:10.1007/978-3-030-43535-6_12. verified
- [@garbacz2012prover9] Garbacz, P. (2012). Prover9's simplification explained away. *Australasian Journal of Philosophy*, 90(3), 585–592. doi:10.1080/00048402.2011.636177. verified
- [@glymour2010actual] Glymour, C., Danks, D., Glymour, B., Eberhardt, F., Ramsey, J., Scheines, R., Spirtes, P., Teng, C. M., & Zhang, J. (2010). Actual causation: A stone soup essay. *Synthese*, 175(2), 169–192 (online 2009). doi:10.1007/s11229-009-9497-9. verified
- [@halpern2000axiomatizing] Halpern, J. Y. (2000). Axiomatizing causal reasoning. *Journal of Artificial Intelligence Research*, 12, 317–337. doi:10.1613/jair.648. verified
- [@halpern2005causes] Halpern, J. Y., & Pearl, J. (2005). Causes and explanations: A structural-model approach. Part I: Causes. *British Journal for the Philosophy of Science*, 56(4), 843–887. doi:10.1093/bjps/axi147. verified
- [@halpern2015modification] Halpern, J. Y. (2015). A modification of the Halpern–Pearl definition of causality. In *Proceedings of the Twenty-Fourth International Joint Conference on Artificial Intelligence (IJCAI 2015)*, 3022–3032. https://www.ijcai.org/Abstract/15/427; arXiv:1505.00162. verified
- [@halpern2016actual] Halpern, J. Y. (2016). *Actual Causality*. MIT Press. doi:10.7551/mitpress/10809.001.0001. verified
- [@han2024folio] Han, S., Schoelkopf, H., Zhao, Y., Qi, Z., Riddell, M., Zhou, W., et al. (2024). FOLIO: Natural language reasoning with first-order logic. In *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP 2024)*, 22017–22031. doi:10.18653/v1/2024.emnlp-main.1229. Seed year 2024 confirmed; 35 authors; first preprint arXiv:2209.00840 (2022); figures from arXiv v3 (2024-10-11). verified
- [@hitchcock2001intransitivity] Hitchcock, C. (2001). The intransitivity of causation revealed in equations and graphs. *Journal of Philosophy*, 98(6), 273–299. doi:10.2307/2678432. verified
- [@horty2001agency] Horty, J. F. (2001). *Agency and Deontic Logic*. Oxford University Press. doi:10.1093/0195134613.001.0001. verified
- [@kim2026llms] Kim, K., Poiroux, A., & Bosselut, A. (2026). Do LLMs game formalization? Evaluating faithfulness in logical reasoning. VerifAI-2 Workshop at ICLR 2026 (non-archival); arXiv:2604.19459 (preprint; version of 2026-04-21). verified
- [@kirchner2019computer] Kirchner, D., Benzmüller, C., & Zalta, E. N. (2019). Computer science and metaphysics: A cross-fertilization. *Open Philosophy*, 2(1), 230–251. doi:10.1515/opphil-2019-0015. verified
- [@lalwani2025autoformalizing] Lalwani, A., Kim, T., Chopra, L., Hahn, C., Jin, Z., & Sachan, M. (2025). Autoformalizing natural language to first-order logic: A case study in logical fallacy detection. In *Findings of IJCNLP-AACL 2025*, 132–147. doi:10.18653/v1/2025.findings-ijcnlp.8. Figures from arXiv:2405.02318 v3 (2025-03-06). verified
- [@list2014free] List, C. (2014). Free will, determinism, and the possibility of doing otherwise. *Noûs*, 48(1), 156–178 (online 2013). doi:10.1111/nous.12019. Seed year 2014 confirmed. verified
- [@list2019why] List, C. (2019). *Why Free Will Is Real*. Harvard University Press. doi:10.4159/9780674239807. verified
- [@mckay1996reconsideration] McKay, T. J., & Johnson, D. (1996). A reconsideration of an argument against compatibilism. *Philosophical Topics*, 24(2), 113–122. doi:10.5840/philtopics199624219. verified
- [@muller2018stochastic] Müller, T., & Briegel, H. J. (2018). A stochastic process model for free agency under indeterminism. *Dialectica*, 72(2), 219–252. doi:10.1111/1746-8361.12222. verified
- [@olausson2023linc] Olausson, T., Gu, A., Lipkin, B., Zhang, C. E., Solar-Lezama, A., Tenenbaum, J. B., & Levy, R. (2023). LINC: A neurosymbolic approach for logical reasoning by combining language models with first-order logic provers. In *Proceedings of EMNLP 2023*, 5153–5176. doi:10.18653/v1/2023.emnlp-main.313. (existing key) verified
- [@oppenheimer2011computationally] Oppenheimer, P. E., & Zalta, E. N. (2011). A computationally-discovered simplification of the ontological argument. *Australasian Journal of Philosophy*, 89(2), 333–349 (online 2010). doi:10.1080/00048401003674482. verified
- [@pearl2009causality] Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press (1st ed. 2000). doi:10.1017/CBO9780511803161. verified
- [@peregrin2013criteria] Peregrin, J., & Svoboda, V. (2013). Criteria for logical formalization. *Synthese*, 190(14), 2897–2924 (online 2012). doi:10.1007/s11229-012-0104-0. verified
- [@peregrin2017reflective] Peregrin, J., & Svoboda, V. (2017). *Reflective Equilibrium and the Principles of Logical Analysis: Understanding the Laws of Logic*. Routledge. doi:10.4324/9781315453934. verified
- [@pereboom2022review] Pereboom, D. (2023). Review of *Why Free Will Is Real*, by Christian List. *Criminal Law and Philosophy*, 17(1), 229–234 (online 2022). doi:10.1007/s11572-022-09634-8. corrected (print year 2023, volume 17(1) and pages 229–234 added; key kept)
- [@reinmuth2020holistic] Reinmuth, F. (2020). Holistic inferential criteria of adequate formalization. *Dialectica*, 74(2), 299–333. doi:10.48106/dial.v74.i2.05. verified
- [@rushby2020mechanically] Rushby, J. (2020). A mechanically assisted examination of vacuity and question begging in Anselm's ontological argument. In R. S. Silvestre et al. (Eds.), *Beyond Faith and Rationality*, Sophia Studies in Cross-cultural Philosophy of Traditions and Cultures 34, 229–253. Springer. doi:10.1007/978-3-030-43535-6_13. verified
- [@sartorio2016causation] Sartorio, C. (2016). *Causation and Free Will*. Oxford University Press. doi:10.1093/acprof:oso/9780198746799.001.0001. verified
- [@baumgartner2008adequate] Baumgartner, M., & Lampert, T. (2008). Adequate formalization. *Synthese*, 164(1), 93–115 (online 2007). doi:10.1007/s11229-007-9218-1. Seed year 2008 confirmed. verified
- [@woodward2003making] Woodward, J. (2003). *Making Things Happen: A Theory of Causal Explanation*. Oxford University Press. doi:10.1093/0195155270.001.0001. verified (Crossref print date 2004-01; copyright 2003)
- [@wu2022autoformalization] Wu, Y., Jiang, A. Q., Li, W., Rabe, M. N., Staats, C., Jamnik, M., & Szegedy, C. (2022). Autoformalization with large language models. In *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*. doi:10.52202/068431-2344. (existing key) verified
- [@yang2024harnessing] Yang, Y., Xiong, S., Payani, A., Shareghi, E., & Fekri, F. (2024). Harnessing the power of large language models for natural language to first-order logic translation. In *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 6942–6959. doi:10.18653/v1/2024.acl-long.375. Figures from arXiv:2305.15541 v1 (2023-05-24) and the ACL version. verified

### Seed verification summary

- Fitelson & Zalta 2007 (J Phil Logic 36:227–247): confirmed.
- Oppenheimer & Zalta 2011 (AJP 89:333–349): confirmed (online 2010).
- Benzmüller & Woltzenlogel Paleo 2014 (ECAI, FAIA 263): confirmed.
- Dutilh Novaes 2012 (CUP): confirmed; full subtitle added.
- Baumgartner & Lampert 2008 (Synthese 164): confirmed (online 2007). First author is Michael Baumgartner.
- Peregrin & Svoboda 2017 (Routledge): confirmed.
- Brun 2004 *Die richtige Formel* (Ontos): corrected to 2003 first edition (2nd ed. 2004).
- Woodward 2003 (OUP): confirmed.
- Halpern & Pearl 2005 (BJPS): confirmed; it is in two parts (Part I: Causes, 56:843–887; Part II: Explanations). Part I is cited.
- Belnap, Perloff & Xu 2001 (OUP): confirmed.
- List 2014 (Noûs 48:156–178): confirmed (online 2013).
- Han et al. 2024 FOLIO (EMNLP): confirmed; author list much longer than "et al." suggests; preprint 2022.
