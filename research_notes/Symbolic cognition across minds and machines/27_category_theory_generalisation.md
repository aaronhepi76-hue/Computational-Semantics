---
id: "27"
slug: category_theory_generalisation
title: "Category theory and related structural mathematics as a means of extending what language models have learned to problem classes beyond their training targets"
cluster: E
status: verified
created: 2026-12-10
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, alphaXiv, Crossref, OpenAlex, arXiv API]
queries: ["categorial compositionality category theory systematicity Phillips Wilson", "categorial compositionality II universal constructions", "categorial compositionality III F-coalgebras", "why are there failures of systematicity universal constructions", "reconstruction theory relational schema induction", "sheaving universal construction semantic compositionality", "category theory analogy and comparison Brown Porter", "category theory approach to analogy re-representation numerical knowledge", "types of relations defining analogies with category theory", "compositional distributional model of meaning Coecke Sadrzadeh Clark", "experimental support categorical compositional distributional model", "tensor-based compositional settings neural word representations", "QNLP in practice", "enriched category theory of language", "backprop as functor", "categorical foundations of gradient-based learning", "category theory in machine learning survey", "categorical deep learning algebraic theory of all architectures", "geometric deep learning grids groups graphs", "graph neural networks are dynamic programmers", "neural algorithmic reasoning", "what can neural networks reason about algorithmic alignment", "how neural networks extrapolate", "CLRS algorithmic reasoning benchmark", "generalist neural algorithmic learner", "transformers meet neural algorithmic reasoners", "CLRS-Text", "permutation equivariant models compositional generalization language", "equivariant transduction invariant alignment", "LexSym compositionality lexical symmetry", "equi-tuning group equivariant fine-tuning pretrained models", "Lie derivative measuring learned equivariance", "does equivariance matter at scale", "provably strict generalisation benefit equivariant models", "algebraic positional encodings", "neural sheaf diffusion", "type-constrained code generation language models", "ologs categorical knowledge representation", "functorial data migration", "on the power of foundation models category theory", "meta prompting for AI systems functor", "on meta-prompting category theory", "topos theory generative AI LLMs", "category theory functor large language models analogy", "LLM structure mapping analogical transfer novel problems", "emergent analogical reasoning transformers functor", "metaphor cross-domain procedural transfer code generation", "critique category theory machine learning cognitive science"]
related_topics: ["01", "09", "11", "12", "13", "20", "24", "25", "26"]
---

# Category theory and related structural mathematics as a means of extending what language models have learned to problem classes beyond their training targets

## Scope

This note asks whether category theory and neighbouring structural mathematics (type
theory, universal algebra, sheaf and topos theory, group equivariance, algorithmic
alignment) have been shown to let learning systems, and language models in particular,
carry a way of solving one class of problem over to classes they were not trained or tuned
on. It separates three uses: (a) use during training, as architectural constraints or data
symmetries; (b) use at the point of use, as prompt schemes, decomposition, explicit
structure-preserving mappings, typed decoding or categorical knowledge representation
handed to a model; and (c) the cognitive-science use of category theory to explain
systematicity and analogy. Throughout, it separates measured results from position papers
and theory, and reports evidence of failure and of absent tests as fully as evidence of
gains (cluster E rule 2).

Machine systems are described by what they did and how it was measured. No claim is made
here about how any model works internally (cluster E rule 3); where a cited paper makes such
claims, only its behavioural measurements are reported.

This note extends 09 (out-of-distribution failures, SCAN/COGS baselines, counterfactual
analogies), 20 (benchmarks solved with explicit compositional scaffolds) and 25 (analogical
transfer on contamination-controlled tasks). Note 25 did not yet exist in the repository at
the time of writing, so analogy in people and contamination control are only
cross-referenced here, not covered. It leaves to 11 the general case for external
verifiers, to 12 causal abstraction (including its categorical formulations), to 26 the
plurality of formalisations, and to 24 problem formulation.

What the earlier notes already cover, and this note does not repeat: the SCAN, CFQ and COGS
failures of networks trained from scratch and their baselines [@lake2018generalization;
@kim2020cogs] (09); least-to-most and dynamic least-to-most prompting [@zhou2023least] and
grammar-induced augmentation (20); the Webb–Lewis dispute over letter-string analogies
under permuted alphabets [@webb2023emergent; @lewis2024using; @webb2025evidence] and
counterfactual task variants [@wu2024reasoning; @mccoy2024embers] (09).

## Key findings

### KQ1. Which category-theoretic and neighbouring frameworks have been proposed, and what does each claim about generalisation beyond training targets?

#### Takeaway

The proposals fall into five families. Only two make a direct claim about generalising
beyond the training targets:

- symmetry/equivariance constraints claim it for transformations in a known group;
- algorithmic alignment claims it for input sizes larger than those trained on.

The categorical-learning frameworks (backprop as functor, parametric lenses, categorical
deep learning) are claims about specification and compositional bookkeeping, not about
out-of-distribution transfer. The LLM-facing categorical proposals (Yuan, meta-prompting,
topos architectures) state transfer claims as theorems under idealised assumptions, and in
most cases do not test them empirically.

#### Cited findings

1. **Surveys.** Shiebler, Gavranović and Wilson survey three strands of category theory
   in machine learning:
   - gradient-based learning;
   - probability;
   - invariant and equivariant learning.

   They present category theory chiefly as a unifying language for comparing
   constructions, not as a source of new generalisation guarantees. (arXiv, not
   peer-reviewed.) [Marr:C] [Evidence:review] [@shiebler2021category]
2. **Backprop as functor.** Fong, Spivak and Tuyéras define a category of
   learners. Gradient descent, with a fixed step size and an error function meeting a
   stated condition, defines a monoidal functor from parametrised functions into that
   category. The result is that learners compose: the update rule of a composite is the
   composite of the update rules. Nothing in the paper concerns behaviour outside the
   training distribution. [Marr:A] [Evidence:formal] [@fong2019backprop]
3. **Parametric lenses.** Cruttwell, Gavranović, Ghani, Wilson and Zanasi give a
   single framework for gradient-based learning, built from parametric lenses, reverse
   derivative categories and optimisers as lenses. Again the contribution is uniform
   description and implementation; no out-of-distribution claim is made.
   [Marr:A] [Evidence:formal] [@cruttwell2022categorical]
4. **Categorical deep learning (position paper).** Gavranović, Lessard, Dudzik, von Glehn,
   Araújo and Veličković propose one theory for both:
   - the constraints a model must satisfy;
   - the architectures that implement them.

   The theory is the universal algebra of monads valued in a 2-category of parametric
   maps. They show that it recovers the equivariance constraints of geometric deep learning
   and implementations such as RNNs. It is an ICML 2024 position paper: it contains
   derivations but no experiments, and it predicts no generalisation result.
   [Marr:A] [Evidence:theoretical] [@gavranovic2024position]
5. **Geometric deep learning.** Bronstein, Bruna, Cohen and Veličković organise
   architectures by the symmetry group of their input domain (grids, groups, graphs,
   geodesics, gauges). The claim is that building invariance or equivariance to the
   domain's symmetries into the architecture restricts the hypothesis class, which cuts
   sample complexity and makes outputs consistent under transformation. (arXiv book-length
   preprint.) [Marr:A] [Evidence:theoretical] [@bronstein2021geometric]

   The formal backing for the sample-complexity part is narrow. Elesedy and Zaidi prove a
   strictly positive gap in generalisation error for equivariant models over their
   non-equivariant counterparts, when the target is itself equivariant. The result holds
   for linear models and related settings. It concerns generalisation within the data
   distribution, not transfer to new problem classes. [Marr:C] [Evidence:formal]
   [@elesedy2021provably]
6. **Algorithmic alignment.** Xu et al. formally define how well a network's
   computational structure "aligns" with an algorithm. They derive a sample-complexity
   bound that falls as alignment improves, and they argue that graph neural networks (GNNs)
   align with dynamic programming [@xu2020what].

   A companion analysis shows that ReLU multilayer perceptrons become linear along
   directions away from the training support. Hence they do not extrapolate most
   non-linear functions. GNN extrapolation to larger graphs relies on task-specific
   non-linearities built into the architecture or features [@xu2021how].

   Dudzik and Veličković use category theory and abstract algebra (polynomial spans and
   integral transforms) to make the GNN–dynamic-programming correspondence exact. They
   use it to design edge-centric GNN variants, which they test on CLRS
   [@dudzik2022graph].

   Veličković and Blundell's "neural algorithmic reasoning" programme proposes training
   processors to imitate classical algorithms, so that their out-of-distribution
   behaviour is inherited from the algorithm [@velickovic2021neural].

   [Marr:A] [Evidence:formal; Evidence:theoretical]
7. **Categorical semantics of language.**
   - *DisCoCat.* Coecke, Sadrzadeh and Clark map pregroup grammar into a category of
     vector spaces by a structure-preserving functor. Sentence meaning is computed from
     word vectors according to grammatical type [@coecke2010mathematical].
   - *Enriched categories.* Bradley, Terilla and Vlassopoulos model language as a
     category enriched over [0,1], with probabilities of extensions as hom-values. They
     use the Yoneda embedding to pass from syntax to semantics [@bradley2022enriched].

   Neither paper makes a claim about transfer to new task classes.
   [Marr:C] [Evidence:formal]
8. **Yuan: what prompting and fine-tuning can reach.** Yuan treats a pretrained model as
   inducing a category. He idealises the setting: infinite data and compute, and zero
   pretext-task error. Under these assumptions he proves three results:
   - a downstream task (a presheaf) is solvable by prompt tuning if and only if it is
     representable;
   - fine-tuning can in principle solve any task in the presheaf category;
   - with a "feature-aligned functor", structure learned in one category transfers to
     another.

   He presents the last result as a "generalization theorem for structural learning" that
   explains novel compositions in multimodal generation. The paper has no experiments, and
   its transfer claim rests on assuming that such a functor exists. (ICML 2023; arXiv v6,
   24 April 2026.) [Marr:C] [Evidence:formal] [@yuan2023power]
9. **Topos-theoretic architectures.** Mahadevan argues that the category of LLMs, viewed
   as functions, is (co)complete and forms a topos. He proposes architectures built from
   pullbacks, pushouts, equalisers and subobject classifiers. It sketches an implementation
   only formally, as a functor into the category of learners of Fong et al., and defers any
   empirical evaluation to future work; it reports no experiments or measurements. (arXiv
   preprint, 2025.) [corrected by verifier] [Marr:A] [Evidence:theoretical]
   [@mahadevan2025topos]
10. **Ologs and functorial data migration.** Spivak and Kent define ologs, category-theoretic
    knowledge-representation schemas, and show that ologs can be aligned and joined by
    functors [@spivak2012ologs]. Functorial data migration gives the operations that move
    instance data along a schema functor: pullback and its left and right adjoints
    [@spivak2012functorial]. Both are offered as rigorous knowledge representation. Neither
    tests a learning system. [Marr:C] [Evidence:formal]

### KQ2. Which constructions have measured results on out-of-distribution, compositional or cross-domain transfer; which reported no gain; which have no test?

#### Takeaway

Measured gains exist, but they are local. They come from:

- symmetry constraints or symmetry-derived data augmentation, where the symmetry group is
  known or can be extracted;
- algorithmic alignment, for size extrapolation on classical algorithms (modest ranges);
- typed decoding, for well-formedness.

In every measured case the gain is tied to a specified group, algorithm or type system.
Nothing in the result transfers a method to a structurally different problem class. Three
results cut the other way:

- size extrapolation fails on part of the algorithm suite;
- length and recursion generalisation is not delivered by the lexical symmetry methods;
- at scale, or with augmentation, unconstrained models can match constrained ones.

The categorical-learning frameworks themselves (findings 2–4 and 8–10 of KQ1) have no
empirical test of out-of-distribution transfer.

#### Cited findings

11. **Equivariant seq2seq on SCAN.** Gordon, Lopez-Paz, Baroni and Bouchacourt
    hypothesised that the compositionality SCAN requires is a form of group equivariance
    over word permutations. They built permutation-equivariant sequence-to-sequence
    models, whose groups were specified by hand over the verb and direction words. These
    models generalised on the SCAN splits that hold out a primitive in composition. Per
    the paper and later comparisons, they did not solve the length split. [Marr:A]
    [Evidence:computational] [@gordon2020permutation]

    White and Cotterell's equivariant transducer, built on invariant alignment, reached
    100% on SCAN splits other than length and outperformed Gordon et al.'s model.
    [Marr:A] [Evidence:computational] [@white2022equivariant]

    The limit is clear: the group must be given, and the length split (which requires
    longer outputs than any seen) is not addressed by lexical-permutation symmetry.
12. **LexSym.** Akyürek and Andreas prove that a task solvable by a compositional model
    has a corresponding data-augmentation scheme. The scheme is given by homomorphisms of
    a "lexicon" (L-homomorphisms), and it imparts the matching inductive bias to any model
    trained on the augmented data [@akyurek2023lexsym]. LexSym extracts these symmetries
    automatically. Results with an LSTM (Table 1; means ± s.d.):

    | Split | LSTM | LSTM + LexSym |
    |---|---|---|
    | SCAN jump | 0.41% | 100% |
    | SCAN around-right | 8.65% | 99.51% |
    | COGS | 61.13% | 81.86% |

    A specialised LexLSTM reached 82.17% on COGS, so LexSym is comparable to it there.
    A simpler substitution augmentation (99.95/99.17/81.99) performed almost
    identically on these three splits.

    The authors state the limits themselves. LexSym produces single-token swaps. It "will
    not synthesize examples longer than those already present in the training set". It
    "targets compositionality but not recursion". [Marr:A] [Evidence:computational;
    Evidence:formal] [@akyurek2023lexsym]
13. **Equi-tuning.** Basu et al. fine-tune pretrained models into group-equivariant ones
    while minimising the L2 distance between features. They report gains on three
    applications:
    - image classification;
    - SCAN-style compositional generalisation with RNN, GRU and LSTM models (not
      transformer LLMs);
    - a group-theoretic fairness criterion for GPT-2 generation.

    The groups are again specified in advance. [Marr:A] [Evidence:computational]
    [@basu2023equi]
14. **Algorithmic alignment on CLRS.** The CLRS benchmark tests classical algorithms
    out of distribution by training on small inputs and testing on larger ones
    [@velickovic2022clrs].

    Ibarz et al. introduced changes to input representation, training and processor
    architecture (yielding the Triplet-GMPNN) that raised average single-task
    out-of-distribution performance on CLRS-30 by more than 20% (absolute) over prior art.
    A single "generalist" processor trained on all 30 algorithms then matched the
    corresponding single-task specialists on average, exceeding them on some tasks
    [@ibarz2022generalist]. [corrected by verifier]

    Dudzik and Veličković's categorically derived edge-centric variants were also tested
    on CLRS [@dudzik2022graph].

    These are measured out-of-distribution gains in *size*, inside a fixed algorithm
    class, with intermediate execution traces ("hints") available in training.
    [Marr:A] [Evidence:computational]
15. **TransNAR (preprint; CVPR 2024 MAR workshop).** Bounsi et al. combined a 70M-parameter
    decoder-only transformer with a frozen, pretrained Triplet-GMPNN processor through
    gated cross-attention. They evaluated it on CLRS-Text, a text version of CLRS
    [@markeeva2024clrs]. Set-up:
    - training sizes "[4, 8] and 12" in the paper's notation;
    - test sizes 10 (interpolation), 12 (in distribution) and 14 (extrapolation);
    - randomised positional encodings throughout.

    Results:
    - TransNAR beat the transformer-only baseline on most algorithms. Average execution
      accuracy on out-of-distribution sizes rose by more than 20 points absolute in
      several algorithm classes.
    - The authors attribute part of the gain to TransNAR producing outputs of the correct
      shape far more often than the baseline (shape score). [corrected by verifier]
    - It did not beat the baseline on index-search algorithms (binary search, minimum,
      quickselect, maximum subarray).

    The NAR requires a graph version of every input, so the transformer never meets the
    problem only in text. [Marr:A] [Evidence:computational] [@bounsi2024transformers]
    Linking inference: the extrapolation tested is from size 12 to size 14, and the source
    of the gain is a module trained on the same algorithms. It is evidence of carrying a
    trained algorithm to slightly larger instances, not to a new problem class.
16. **Algebraic positional encodings.** Kogkalidis, Bernardy and Garg map an algebraic
    specification of the input domain (sequences, grids, trees and their compositions)
    to orthogonal operators. They report performance "on par with or surpassing" the
    state of the art without hyperparameter search (NeurIPS 2024). The tests are
    in-domain structure tasks, not cross-class transfer. [Marr:A] [Evidence:computational]
    [@kogkalidis2024algebraic]
17. **Sheaf diffusion.** Bodnar et al. use cellular sheaf theory to analyse GNN
    oversmoothing and heterophily. They prove separation results and obtain "competitive"
    results on heterophilic node classification. The construction changes in-distribution
    performance on graph types where standard GNNs are weak; it is not a transfer result.
    [Marr:A] [Evidence:formal; Evidence:computational] [@bodnar2022neural]
18. **Type-constrained decoding.** Mündler et al. enforce well-typedness during LLM
    generation, using prefix automata and a search over inhabitable types (a simply typed
    core, extended to TypeScript). On HumanEval and MBPP it more than halved compilation
    errors. It also "significantly" increased functional correctness in synthesis,
    translation and repair, across models up to more than 30B parameters (PACMPL/PLDI
    2025). This is a measured point-of-use gain from type theory. The gain is in
    well-formedness within a known language, not in transfer to a new problem class.
    [Marr:A] [Evidence:computational] [@mundler2025type]
19. **DisCoCat, measured.**
    - Grefenstette and Sadrzadeh implemented DisCoCat with corpus-learned relational-word
      matrices. It matched competitors on an intransitive-verb disambiguation task and
      beat them on a new transitive-sentence task [@grefenstette2011experimental].
    - Milajevs et al. compared seven tensor-based compositional models with simple
      additive and multiplicative composition. In the constrained tasks, the choice of
      composition method mattered and co-occurrence vectors were competitive. On larger
      tasks, simple composition over neural word embeddings gave the most robust
      performance [@milajevs2014evaluating].
    - Lorenz et al. ran DisCoCat-derived quantum circuits on two simple classification
      tasks (datasets just over 100 sentences). Results matched what "the nature of the
      tasks" predicted relative to bag-of-words and word-order baselines
      [@lorenz2023qnlp].

    None of these tests out-of-distribution transfer. [Marr:C] [Evidence:computational]
20. **No-gain results from categorical priors (preprint, low weight).** A single-author
    2026 preprint added several category-theory-derived components to a GPT-2 Small
    backbone. It reports a perplexity gain on WikiText-103 that it attributes to one
    component (simplicial message passing). It also reports three negative results: sheaf
    smoothing, an adjunction round-trip prior and curvature regularisation did not
    improve language modelling. The evaluation is in-distribution perplexity, the paper is
    an unreviewed arXiv preprint (arXiv:2605.28864), and it is cited here only as the one
    explicit report found of categorical priors giving no gain. [Marr:A]
    [Evidence:computational] [@kari2026cognitive]

### KQ3. Point-of-use uses: prompts, decomposition, agent workflows, structure-preserving mappings and categorical knowledge representation

#### Takeaway

The category-theoretic prompting papers describe prompting in categorical terms (functor,
monad, internal hom). Their experiments do not isolate the categorical structure, and they
do not test transfer to a verified-novel problem class:

- meta prompting reports in-distribution benchmark accuracy without contamination or
  ablation controls for the formalism;
- "On Meta-Prompting" reports human preference rankings.

Analogy-as-functor proposals for LLMs are either:

- definitions without measurement;
- synthetic tasks in which the "functor" is a trained bijection between two entity sets.

The one 2026 study that measured cross-domain procedural transfer by LLMs found it
occurring through metaphor and degrading algorithm choice.

#### Cited findings

21. **Meta prompting (preprint; v10, 3 August 2026).** Zhang, Yuan and Yao formalise a
    "meta prompt" as a functor from a category of tasks to a category of structured,
    example-free prompts. They formalise recursive prompt refinement as a (writer) monad.
    The functor laws are offered as a guarantee that composite strategies give composite
    prompts.

    Reported results: with prompts produced by the recursive procedure, the Qwen-72B base
    model scored 46.3% pass@1 on MATH (n = 5,000) and 83.5% on GSM8K (n = 1,319). An agent
    variant solved all 1,362 Game of 24 puzzles in one batched response by writing Python
    code.

    Problems with the evidence:
    - The comparisons are against figures reported in other papers.
    - Nothing ablates the categorical formulation against an equally structured prompt
      written without it.
    - MATH and GSM8K are public benchmarks; no contamination control is described.
    - The Game of 24 result comes from program execution, not from the model's own
      arithmetic.

    The functoriality of the actual LLM mapping is stipulated, not tested. (Read through the
    alphaXiv structured report of the current version.) [Marr:C] [Evidence:computational;
    Evidence:formal] [@zhang2023meta]
22. **On Meta-Prompting (preprint; v4, 13 March 2026, "under review").** de Wynter, Wang,
    Gu and Chen model prompts as morphisms in a right-closed monoidal category, and
    meta-prompts as morphisms into an internal hom. They prove that meta-prompt morphisms
    are task-agnostic and equivalent to one another.

    In a GPT-4 study on two tasks (ideation and creativity; 300 samples drawn from
    WikiText-103, TOEFL11 and CNN/DailyMail), annotators ranked meta-generated prompts and
    their outputs above hard-coded baselines (Wilcoxon, p < 0.01).

    The measure is preference, not accuracy on a new problem class, and the theorems treat
    the model as deterministic. (The alphaXiv report described this paper as accepted at a
    learning-theory conference. The arXiv record checked here says "Preprint. Under
    review", so it is treated as a preprint.) [Marr:C] [Evidence:formal;
    Evidence:behavioural] [@dewynter2023meta]
23. **Analogy as functor: definitions without tests.**
    - Brown and Porter argued that category theory gives an abstract setting for analogy
      and comparison: analogies as maps that preserve the relations that matter
      [@brown2006category].
    - Ott and Jäkel formalise knowledge domains as categories. They define an analogy by
      functors, its core by a pullback, and the corresponding blend by a pushout,
      worked through the solar-system/atom example (arXiv v2, 26 February 2026).

    Neither paper tests the definitions on human or machine data. [Marr:C]
    [Evidence:formal] [@ott2025types]
24. **Functor-framed analogy in transformers (ICML 2026 spotlight; arXiv v5, 27 May
    2026).** Minegishi et al. built a synthetic task. Entities in one set carry relations
    on a graph, a bijection F maps them to a second set, and a "functor" token cues the
    mapping; 10% of analogical facts are held out.

    Small transformers trained on this task came, in order, to:
    1. memorise the training facts;
    2. generalise two-hop composition;
    3. generalise the held-out analogical facts.

    The last stage was sensitive to the number of relations, graph sparsity, weight decay
    and model width; it failed when relations were too few or the held-out ratio was 0.9.
    Gemma-2 and Llama models were also probed in-context and on the E-KAR benchmark.

    The "novel" items are held-out pairs of a bijection whose other pairs were trained, so
    this is not transfer to a new problem class. (Only behavioural results are reported
    here.) [Marr:C] [Evidence:computational] [@minegishi2026emergent]
25. **Analogical prompting without a formal mapping.** Yasunaga et al. prompted LLMs to
    generate relevant exemplars before solving. This beat zero-shot and manual few-shot
    chain-of-thought on GSM8K, MATH, Codeforces and BIG-Bench tasks (ICLR 2024). There is
    no explicit mapping, no verification that source and target are structurally related,
    and no novelty control. [Marr:C] [Evidence:computational] [@yasunaga2024large]
26. **Cross-domain procedural transfer that hurts (preprint; v1, 30 July 2026).** Hu et
    al. appended metaphorical "skills" from non-programming domains to APPS and BIRD-SQL
    tasks. Example: a clinical-laboratory rule to review every original record. The tasks
    were pre-selected because models already solved them efficiently.

    Metaphorical skills steered models to less efficient but correct algorithms more often
    than literal instructions did:

    | Model | Metaphorical (task-level) | Literal (task-level) |
    |---|---|---|
    | Qwen-Coder-Next 80B | 41.1% | 17.8% |
    | DeepSeek-Coder-33B | 43.8% | 8.2% |
    | Gemma-4-31B | 28.6% | 3.9% |

    Manual audit found that the generated algorithm matched the procedure implied by the
    metaphor in 90.9% of Gemma, 78.4% of Qwen and 21.9% of DeepSeek cases. Strategies were
    judged by model-based evaluators without executing the code. [Marr:C]
    [Evidence:computational] [@hu2026metaphor]
    This is the clearest measured case of an LLM carrying a procedure across domains. The
    mapping was implicit, not specified as a structure-preserving map, and the transfer was
    unwanted.
27. **Categorical knowledge representation handed to LLMs.** No controlled study was found
    in which ologs or functorial data migration [@spivak2012ologs; @spivak2012functorial]
    were given to an LLM and transfer to a new problem class was measured. Searches of
    alphaXiv, OpenAlex and Consensus (2026-12-10) returned position papers and
    domain-specific retrieval pipelines that use "functor" language, without such a test.
    That is a search result, not proof of absence. [Marr:C] [Evidence:review]

### KQ4. The cognitive-science use: categorial compositionality and analogy as functor

#### Takeaway

Phillips and Wilson's programme is the main cognitive-science use. It argues that
systematicity follows from a categorial architecture whose processes are functors in
adjunctions (universal constructions). On their account, classical and connectionist
theories explain systematicity only with ad hoc exclusions. The programme is largely
formal. Its few empirical tests are:

- one human learning experiment, whose result was mixed (systematicity appeared only under
  some orders of training);
- a reformulation of the relational schema-induction paradigm.

No published critique specific to the programme was found. Reception is thin: 99 OpenAlex
citations for the 2010 paper and about 26 or fewer for each sequel. Structure-mapping theory's own
formalisation is not categorical, and the category-theoretic analogy models add
vocabulary without new behavioural predictions that have been tested.

#### Cited findings

28. **The core argument.** Phillips and Wilson argue as follows:
    - Classical theory (combinatorial syntax) and connectionist theory (functional
      compositionality) both admit grammars or networks that lack systematicity. So each
      needs ad hoc assumptions to rule those out; the paper's analogy is with Ptolemaic
      epicycles.
    - Category theory explains systematicity as a necessary consequence of adjunction.
      Adjunction relates a pair of functors, which map processes as well as states.

    [Marr:C] [Evidence:formal; Evidence:theoretical] [@phillips2010categorial]
    Linking inference: the claim is computational-level. Universal constructions specify
    which capacities must co-occur. The papers give no algorithm or implementation that
    could be tested against reaction times or errors.
29. **Extensions.**
    - Quasi-systematicity (language, where not every combination is acceptable) is
      explained by universal constructions over restricted categories
      [@phillips2011categorial].
    - Recursive capacities are explained by F-(co)algebras [@phillips2012categorial].
    - Analogy and relational systematicity are explained by one kind of universal
      construction [@phillips2014analogy].
    - Learned associations are treated as "second-order systematicity", which they argue
      poses a paradox for classical compositionality that a coalgebraic construction
      resolves [@phillips2016second].
    - Semantic compositionality is treated as sheaving, the patching of local knowledge
      [@phillips2020sheaving].
    - The programme was set out for philosophers in the edited systematicity volume
      [@phillips2014category] and in a review [@phillips2016systematicity].

    [Marr:C] [Evidence:formal; Evidence:theoretical]
30. **The one direct human test found.** Phillips, Takeda and Sugimoto had adults learn two
    series of cue–target pair maps. In one condition the maps were Cartesian products (a
    universal construction); in the control they were not. Set sizes ran from three to six,
    learned in ascending or descending order.

    Only the product series showed an effect of order:
    - systematicity appeared at every size in the descending group;
    - in the ascending group it appeared only for large sets (order × size interaction on
      errors, F(3, 87) = 3.38, p < 0.05).

    The authors read this as failure of systematicity when learning each map as
    independent associations is cheaper than inducing the common structure. They then
    pose the open problem of explaining "second-order systematicity". [Marr:C/A]
    [Evidence:behavioural] [@phillips2016why]
    The study is single, and the paper is the authors' own test. It shows that the theory
    must be supplemented with a cost account, an assumption outside the categorical core,
    to predict when systematicity appears.
31. **Relational schema induction.** Phillips reformulates the relational schema-induction
    paradigm as a "reconstruction" process derived from Tannakian reconstruction. In this
    paradigm, learning speeds up over tasks that share a group-like structure. Algebraic
    structure is rebuilt by comparing stimulus relations learned within each task across
    tasks. The paper claims to place human and non-human transfer on a common footing, and
    it does not presuppose language [@phillips2021reconstruction].

    Of the two older relational-transfer frameworks cross-referenced here:
    - relational complexity (Halford) is the background [@halford1998processing];
    - LISA/DORA provide the competing algorithmic accounts of the same transfer
      [@hummel1997distributed; @doumas2022theory].

    No head-to-head fit of the categorical theory against those models on the same data
    was found. [Marr:C] [Evidence:theoretical]
32. **Structure-mapping and its categorical restatements.** Gentner's structure-mapping
    theory treats analogy as mapping a relational system from base to target. It is
    governed by one-to-one correspondence, parallel connectivity and systematicity (a
    preference for connected systems of higher-order relations); object attributes are
    discarded [@gentner1983structure].

    Navarrete and Dartnell restate parts of this in categorical terms:
    - commutative diagrams for the effect of number board games;
    - coequalisers as a model of "re-representation", the flexibility by which
      non-identical elements are placed in correspondence;
    - a learning model for rational-number knowledge.

    They describe the account as "compatible with empirical evidence". They do not test a
    new prediction against data [@navarrete2017towards]. [Marr:C] [Evidence:theoretical]
33. **Reception.** By OpenAlex counts (2026-12-10), the 2010 paper had been cited 99 times
    and the sequels about 5–26 times each. A targeted search found
    no published critique of categorial compositionality and no reply by its authors to
    one. Phillips reviewed Aizawa's book *The Systematicity Arguments*, whose demand that
    an architecture explain rather than merely accommodate systematicity
    [@aizawa2003systematicity] is the standard Phillips and Wilson accept and claim to
    meet. A 2026 developmental proposal formalises Piagetian groupings as groupoids
    and proposes a programme of empirical structure comparisons [@moriguchi2026structural].
    [Marr:C] [Evidence:review]

### KQ5. Main criticisms and the responses

#### Takeaway

Each of the three criticisms named in the brief has published support. Each also has a
partial response, as the subsections below set out. The response that is best supported
empirically concedes the main point: the gain comes from the constraint (the group, the
algorithm, the type system), and category theory is a way to state and derive it.

#### Cited findings

34. **"Redescription without prediction."** This is the dominant pattern in the
    LLM-facing literature:
    - the KQ1 frameworks (findings 2–4, 8–10) have no empirical tests;
    - the prompting papers stipulate functoriality rather than test it (21–22);
    - the cognitive programme's single behavioural test needed an extra cost assumption
      (30).

    Response: the formalisms derive constructions that are then tested. Examples are
    LexSym's augmentation scheme [@akyurek2023lexsym], Dudzik and Veličković's
    edge-centric GNNs [@dudzik2022graph] and algebraic positional encodings
    [@kogkalidis2024algebraic]. Gavranović et al. argue that the value is a single
    bridge from constraints to implementations [@gavranovic2024position]. [Marr:C]
    [Evidence:theoretical]
35. **"The gain comes from the constraint and could be had without the formalism."**
    - LexSym's gain is matched almost exactly by a simpler substitution augmentation on
      SCAN and COGS [@akyurek2023lexsym].
    - Brehmer, Behrends, de Haan and Cohen compared equivariant and non-equivariant
      transformers on a rigid-body interaction benchmark, varying model size, training
      steps and dataset size. Equivariance improved data efficiency, but data augmentation
      "largely closes this gap" given enough epochs. Equivariant models were better at
      every compute budget tested (TMLR, July 2025) [@brehmer2025does].
    - Gruver et al. measured equivariance with the Lie derivative across hundreds of
      pretrained vision models. Larger, more accurate models tended to be more
      equivariant "regardless of architecture", and transformers could be more
      equivariant than CNNs after training (ICLR 2023) [@gruver2023lie].
    - Meta-learning on a distribution of compositional tasks gave systematic
      generalisation without an explicit algebraic constraint [@lake2023human] (see 09
      and 20 for its limits).

    [Marr:A] [Evidence:computational]
    Response: equivariance keeps a compute advantage [@brehmer2025does], and a hard
    constraint holds by construction on inputs where learned symmetry is approximate. Both
    responses apply only where the symmetry is known in advance.
36. **"Results do not scale or do not reach new classes."**
    - The CLRS-family gains are size extrapolations within trained algorithms
      [@ibarz2022generalist; @bounsi2024transformers].
    - TransNAR fails on index-search algorithms [@bounsi2024transformers].
    - Equivariant and symmetry methods leave SCAN length and recursion unsolved
      [@gordon2020permutation; @akyurek2023lexsym].
    - In Milajevs et al.'s comparison the tensor-based models were tested only on the
      small, constrained tasks; the larger-scale tasks were run with simple additive and
      multiplicative composition alone, so no tensor-model gain at scale was shown
      [@milajevs2014evaluating]. [corrected by verifier]

    Xu et al.'s analysis gives the reason in their own terms: extrapolation succeeds only
    when the task-specific non-linearity is built in [@xu2021how]. That is, the transfer
    is supplied by the designer. [Marr:A] [Evidence:computational; Evidence:formal]
37. **Idealisation.** Yuan's and de Wynter et al.'s theorems assume perfect models or
    deterministic prompting [@yuan2023power; @dewynter2023meta]. Counterfactual-task
    studies (09) find that model accuracy drops when familiar task parameters change
    [@wu2024reasoning; @mccoy2024embers]. That is the condition under which the existence
    of a "feature-aligned functor" would need to be shown, not assumed. [Marr:C]
    [Evidence:theoretical]

### KQ6. Up to 2026, is there a demonstrated case of a language model applying a learned solution method to a verifiably novel problem class, made possible by an explicit structure-preserving mapping? How was novelty verified?

#### Takeaway

No such case was found. The closest results each lack one of the three components the
question requires:

| Result | Explicit mapping? | Verified-novel problem class? | Measured gain? |
|---|---|---|---|
| TransNAR | No (learned cross-attention to a trained algorithm module) | No (size 14 of trained algorithms) | Yes |
| LexSym, equivariant seq2seq | Yes (symmetry) | No (held-out combinations in one task) | Yes |
| Meta prompting | Stipulated functor | No (public benchmarks, no contamination control) | Reported, uncontrolled |
| Minegishi et al. | Trained bijection | No (held-out pairs) | Yes (synthetic) |
| Hu et al. (MASC) | No (implicit metaphor) | Cross-domain, but tasks pre-selected | Transfer occurred; harmful |

Novelty, where it was checked at all, was checked by held-out splits of a generator
(SCAN, CLRS sizes, synthetic bijections). No study verified that the target problem class
was absent from pretraining.

#### Cited findings

38. Summary of the evidence against each criterion, with sources as above
    [@bounsi2024transformers; @akyurek2023lexsym; @gordon2020permutation; @zhang2023meta;
    @minegishi2026emergent; @hu2026metaphor]. [Marr:C] [Evidence:review]
39. Chollet's criterion is a test of generalisation that controls for priors and
    experience. On it, skill obtained by training on the target distribution does not
    count [@chollet2019measure]. None of the studies above estimates the training
    experience relevant to its test class. [Marr:C] [Evidence:theoretical]

## Landmark papers and paradigms

| Key | Paradigm | Population / system | Manipulation | Result | What it shows about symbolic representation | Marr | Status |
|-----|----------|---------------------|--------------|--------|---------------------------------------------|------|--------|
| phillips2010categorial | Formal theory of systematicity | Human cognition (theoretical) | Adjunction vs classical/connectionist compositionality | Systematicity derived without ad hoc exclusions (claimed) | Structure of processes, not only of representations, as explanandum | C | single study (formal; no critique found) |
| phillips2016why | Pair-map learning, product vs non-product | Adult humans | Map structure × set size × order | Systematicity in descend group at all sizes; ascend only at large sizes | Universal construction is induced only when cheaper than associations | C/A | single study |
| gentner1983structure | Structure-mapping theory | Human analogy (theoretical) | Relational vs attribute mapping | Systematicity principle for mapping | Analogy as relational-structure mapping | C/A | replicated (programme; see 25) |
| grefenstette2011experimental | Verb disambiguation by composed sentence vectors | DisCoCat on BNC | Categorical composition vs additive/multiplicative | Matched on intransitive, better on transitive | Grammatical type guides composition | C | contested (milajevs2014evaluating) |
| gordon2020permutation | SCAN with equivariant seq2seq | Seq2seq networks | Hand-specified permutation group | Primitive-in-composition splits solved; length not | Known symmetry gives role–filler generalisation | A | replicated (white2022equivariant extends) |
| akyurek2023lexsym | Symmetry-derived augmentation | LSTM on SCAN, COGS, CLEVR-CoGenT, ALCHEMY | Learned lexical homomorphisms | SCAN jump 0.41→100%; COGS 61→82% | Compositional bias can be moved from model to data; recursion not covered | A | single study (substitution baseline equal) |
| ibarz2022generalist | CLRS size extrapolation | Triplet-GMPNN | Model and training improvements; multi-task training with hints | >20% absolute single-task OOD gain over prior art; multi-task generalist matches specialists on average | Aligned processors extrapolate in size within an algorithm | A | replicated within CLRS line |
| bounsi2024transformers | CLRS-Text | 70M transformer + frozen NAR | Cross-attention to NAR embeddings | Large gains at sizes 10/14; failures on index search | Trained algorithm module improves text execution at modestly larger sizes | A | single study (preprint) |
| brehmer2025does | Scaling equivariant vs non-equivariant transformers | Rigid-body simulation | Model/data/compute size; augmentation | Augmentation largely closes data-efficiency gap; equivariant better per compute | Constraint benefit partly substitutable by data | A | single study |
| zhang2023meta | Functor-framed structure-only prompting | Qwen-72B base | Recursive meta-prompt vs reported baselines | MATH 46.3%, GSM8K 83.5%; Game of 24 100% via code | No isolation of categorical structure; no novelty control | C | single study (preprint) |
| minegishi2026emergent | Synthetic functor task | Small transformers; Gemma-2, Llama in context | Held-out analogical facts | Analogical generalisation emerges last; fragile to data and optimisation | Mapping over a trained bijection, not a new class | C | single study |
| hu2026metaphor | Metaphor-induced procedural steering | Three code LLMs on APPS, BIRD-SQL | Metaphorical vs literal skill | 28.6–43.8% vs 3.9–17.8% task-level steering | Cross-domain procedure transfer occurs, implicitly and harmfully | C | single study (preprint) |

## Challenges and responses

1. **Is the categorical explanation of systematicity more than redescription?** Challenge:
   the programme's only direct behavioural test [@phillips2016why] needed an added
   cost-of-induction assumption. Its schema-induction theory [@phillips2021reconstruction]
   was not compared quantitatively with LISA/DORA [@hummel1997distributed;
   @doumas2022theory]. Response: Phillips and Wilson hold that their account derives
   systematicity, which classical theory only accommodates [@phillips2010categorial;
   @phillips2016systematicity]. This is the explanatory standard of Fodor and Pylyshyn
   and of Aizawa [@fodor1988connectionism; @aizawa2003systematicity]. Second-order
   systematicity is offered as a phenomenon classical theory cannot handle
   [@phillips2016second].
2. **Do structural constraints carry networks past the training distribution?** Challenge
   (against a symbolic reading of the failures in 09): the SCAN primitive splits that
   defeated plain seq2seq models fall to symmetry constraints or symmetry-derived data
   [@gordon2020permutation; @akyurek2023lexsym; @lake2018generalization]. Response
   consistent with 09 and 20: the group or lexicon is supplied or extracted as an explicit
   symbolic object, and length and recursion remain unsolved by these methods.
3. **Can unconstrained models learn the constraint?** Challenge: learned equivariance
   grows with scale [@gruver2023lie], and augmentation closes data-efficiency gaps
   [@brehmer2025does]. Response: the evidence is in-distribution. A learned symmetry is
   approximate and measured only on transformations seen in training, while a built-in
   one holds for every group element.
4. **Do functor-framed prompts deliver transfer?** Challenge: the reported gains
   [@zhang2023meta; @dewynter2023meta] have no ablation separating the categorical form
   from structured prompting in general, and no novelty control. No response from the
   authors addressing these controls was found.

## Internal debates

- **Explaining systematicity: syntax or universal construction?** One side holds the
  classical view: combinatorial syntax and structure-sensitive processes
  [@fodor1988connectionism; @hadley1994systematicity]. The other holds categorial
  compositionality [@phillips2010categorial; @phillips2011categorial]. They agree that
  systematicity must be derived, not accommodated. They disagree on whether the
  explanatory unit is representations or the maps between processes.
- **Analogy: structure-mapping or universal construction?** Structure-mapping gives
  algorithmic-level constraints on correspondence [@gentner1983structure]; neural-symbolic
  implementations are LISA/DORA [@hummel1997distributed; @doumas2022theory]. Categorical
  accounts claim to subsume these [@phillips2014analogy; @navarrete2017towards;
  @ott2025types; @brown2006category]. No dataset has been used to separate them.
- **Architecture or data as the locus of the constraint.** One side builds the constraint
  into the architecture [@bronstein2021geometric; @gavranovic2024position]. The other
  places it in the data, as symmetry-derived augmentation [@akyurek2023lexsym]. Brehmer
  et al.'s compute result [@brehmer2025does] is the main quantitative input to this
  debate.

## Open questions

- Does a categorically specified constraint ever outperform an equally strong
  non-categorical constraint stated directly? A matched ablation would settle it, for
  example LexSym against hand-written substitution on a task where the two differ.
- On CLRS-Text, does TransNAR's advantage persist at sizes several times the largest
  training size (for example 48 or 64), and on algorithms held out from NAR pretraining?
  Held-out-algorithm splits would separate size extrapolation from transfer.
- In an ablation, does a functor-framed meta-prompt beat a structure-matched prompt
  written without categorical framing? The test would use problem families generated
  after the model's training cut-off.
- Do humans in the Phillips, Takeda and Sugimoto paradigm show the predicted order × size
  interaction in a preregistered, independently run replication?
- Can a fitted categorical reconstruction model predict trial-by-trial transfer in
  relational schema induction better than DORA on the same data?

## What would settle it

The question is whether structural mathematics lets a language model apply a learned
method to a problem class outside its training. The following would change the answer:

1. **A positive demonstration with three components.** The answer would turn positive
   if a single study had all three:
   - an explicit, machine-checkable structure-preserving map from a source class (where
     the model's method is validated) to a target class;
   - a target class certified absent from training, for example generated after the
     training cut-off from a new grammar, or a family with a proved isomorphism to the
     source but no shared surface form;
   - a measured gain over the same model given the same information without the map.
2. **Ablation of the formalism.** Comparing the categorical construction with an equally
   informative non-categorical constraint would show whether category theory adds
   anything beyond the constraint (findings 12, 35). If the two are equal, the
   "redescription" criticism stands for that case.
3. **Held-out algorithms in algorithmic alignment.** Results on algorithms never seen by
   the reasoning module would show whether alignment transfers methods or only scales
   them (findings 14–15).
4. **Negative evidence of equal weight.** The case for structural-mathematical transfer
   would be weakened by either:
   - preregistered failures of explicit functor mappings on new problem classes, where
     the source method is solved and the mapping is correct but target accuracy does not
     rise;
   - learned symmetry matching built-in symmetry out of distribution, not only in
     distribution (finding 35).
5. **Cognitive side.** Either of these would move the human-cognition part of the
   question:
   - an independent replication of the product-map systematicity effect [@phillips2016why];
   - a quantitative fit of a categorical model against structure-mapping or LISA/DORA on
     shared transfer data.

## Sources

- [@aizawa2003systematicity] Aizawa, K. (2003). *The Systematicity Arguments* (Studies in Brain and Mind). Kluwer Academic Publishers. doi:10.1007/978-1-4615-0275-3. Reviewed by S. Phillips, *Minds and Machines* 17(3), 357–360 (2007), doi:10.1007/s11023-007-9076-0. corrected (the DOI given was that of the review, not the book; book DOI from Crossref and existing references.bib entry)
- [@akyurek2023lexsym] Akyürek, E., & Andreas, J. (2023). LexSym: Compositionality as lexical symmetry. *Proceedings of the 61st Annual Meeting of the ACL (Volume 1: Long Papers)*, 639–657. doi:10.18653/v1/2023.acl-long.38. verified
- [@basu2023equi] Basu, S., Sattigeri, P., Natesan Ramamurthy, K., Chenthamarakshan, V., Varshney, K. R., Varshney, L. R., & Das, P. (2023). Equi-tuning: Group equivariant fine-tuning of pretrained models. *Proceedings of the AAAI Conference on Artificial Intelligence*, 37(6), 6788–6796. doi:10.1609/aaai.v37i6.25832. verified
- [@bodnar2022neural] Bodnar, C., Di Giovanni, F., Chamberlain, B. P., Liò, P., & Bronstein, M. M. (2022). Neural sheaf diffusion: A topological perspective on heterophily and oversmoothing in GNNs. *Advances in Neural Information Processing Systems 35*, 18527–18541. doi:10.52202/068431-1346. verified
- [@bounsi2024transformers] Bounsi, W., Ibarz, B., Dudzik, A., Hamrick, J. B., Markeeva, L., Vitvitskyi, A., Pascanu, R., & Veličković, P. (2024). Transformers meet neural algorithmic reasoners. arXiv:2406.09308 (v1, 13 June 2024; CVPR 2024 Multimodal Algorithmic Reasoning workshop). Preprint. verified
- [@bradley2022enriched] Bradley, T.-D., Terilla, J., & Vlassopoulos, Y. (2022). An enriched category theory of language: From syntax to semantics. *La Matematica*, 1(2), 551–580. doi:10.1007/s44007-022-00021-2. verified
- [@brehmer2025does] Brehmer, J., Behrends, S., de Haan, P., & Cohen, T. (2025). Does equivariance matter at scale? *Transactions on Machine Learning Research* (07/2025). https://openreview.net/forum?id=wilNute8Tn. arXiv:2410.23179. verified
- [@bronstein2021geometric] Bronstein, M. M., Bruna, J., Cohen, T., & Veličković, P. (2021). Geometric deep learning: Grids, groups, graphs, geodesics, and gauges. arXiv:2104.13478. Preprint (not peer-reviewed). verified
- [@brown2006category] Brown, R., & Porter, T. (2006). Category theory: An abstract setting for analogy and comparison. In G. Sica (Ed.), *What Is Category Theory?* (pp. 257–274). Polimetrica. (The Bangor repository lists the author order as Porter, Brown.) verified
- [@chollet2019measure] Chollet, F. (2019). On the measure of intelligence. arXiv:1911.01547. Preprint. verified (existing key)
- [@coecke2010mathematical] Coecke, B., Sadrzadeh, M., & Clark, S. (2010). Mathematical foundations for a compositional distributional model of meaning. *Linguistic Analysis*, 36(1–4), 345–384. arXiv:1003.4394. verified
- [@cruttwell2022categorical] Cruttwell, G. S. H., Gavranović, B., Ghani, N., Wilson, P., & Zanasi, F. (2022). Categorical foundations of gradient-based learning. In *Programming Languages and Systems (ESOP 2022)*, LNCS 13240, 1–28. doi:10.1007/978-3-030-99336-8_1. verified
- [@dewynter2023meta] de Wynter, A., Wang, X., Gu, Q., & Chen, S.-Q. (2023). On meta-prompting. arXiv:2312.06562 (v4, 13 March 2026, "Preprint. Under review"). Preprint. verified (the seed listed a co-author "Mi"; the arXiv record gives Gu)
- [@doumas2022theory] Doumas, L. A. A., Puebla, G., Martin, A. E., & Hummel, J. E. (2022). A theory of relation learning and cross-domain generalization. *Psychological Review*, 129(5), 999–1041. doi:10.1037/rev0000346. verified (existing key)
- [@dudzik2022graph] Dudzik, A., & Veličković, P. (2022). Graph neural networks are dynamic programmers. *Advances in Neural Information Processing Systems 35*, 20635–20647. doi:10.52202/068431-1500. verified
- [@elesedy2021provably] Elesedy, B., & Zaidi, S. (2021). Provably strict generalisation benefit for equivariant models. *Proceedings of the 38th ICML*, PMLR 139, 2959–2969. verified
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. *Cognition*, 28(1–2), 3–71. doi:10.1016/0010-0277(88)90031-5. verified (existing key)
- [@fong2019backprop] Fong, B., Spivak, D. I., & Tuyéras, R. (2019). Backprop as functor: A compositional perspective on supervised learning. *34th Annual ACM/IEEE Symposium on Logic in Computer Science (LICS)*, 1–13. doi:10.1109/LICS.2019.8785665. verified
- [@gavranovic2024position] Gavranović, B., Lessard, P., Dudzik, A., von Glehn, T., Araújo, J. G. M., & Veličković, P. (2024). Position: Categorical deep learning is an algebraic theory of all architectures. *Proceedings of the 41st ICML*, PMLR 235, 15209–15241. arXiv:2402.15332. Position paper. verified
- [@gentner1983structure] Gentner, D. (1983). Structure-mapping: A theoretical framework for analogy. *Cognitive Science*, 7(2), 155–170. doi:10.1207/s15516709cog0702_3. verified
- [@gordon2020permutation] Gordon, J., Lopez-Paz, D., Baroni, M., & Bouchacourt, D. (2020). Permutation equivariant models for compositional generalization in language. *International Conference on Learning Representations (ICLR 2020)*. https://openreview.net/forum?id=SylVNerFvr. verified
- [@grefenstette2011experimental] Grefenstette, E., & Sadrzadeh, M. (2011). Experimental support for a categorical compositional distributional model of meaning. *Proceedings of EMNLP 2011*, 1394–1404. arXiv:1106.4058. verified
- [@gruver2023lie] Gruver, N., Finzi, M., Goldblum, M., & Wilson, A. G. (2023). The Lie derivative for measuring learned equivariance. *International Conference on Learning Representations (ICLR 2023)*. arXiv:2210.02984. verified
- [@hadley1994systematicity] Hadley, R. F. (1994). Systematicity in connectionist language learning. *Mind & Language*, 9(3), 247–272. doi:10.1111/j.1468-0017.1994.tb00225.x. verified (existing key)
- [@halford1998processing] Halford, G. S., Wilson, W. H., & Phillips, S. (1998). Processing capacity defined by relational complexity: Implications for comparative, developmental, and cognitive psychology. *Behavioral and Brain Sciences*, 21(6), 803–831. doi:10.1017/S0140525X98001769. verified (existing key; subtitle added)
- [@hu2026metaphor] Hu, Z., Wang, C., Shu, Y., Paik, H., Dong, L., & Zhu, L. (2026). Metaphor-induced algorithmic steering: Cross-domain procedural transfer in LLM code generation. arXiv:2607.28683 (v1, 30 July 2026). Preprint. verified
- [@hummel1997distributed] Hummel, J. E., & Holyoak, K. J. (1997). Distributed representations of structure: A theory of analogical access and mapping. *Psychological Review*, 104(3), 427–466. doi:10.1037/0033-295X.104.3.427. verified (existing key)
- [@ibarz2022generalist] Ibarz, B., Kurin, V., Papamakarios, G., Nikiforou, K., Bennani, M., Csordás, R., Dudzik, A. J., et al. (2022). A generalist neural algorithmic learner. *Proceedings of the First Learning on Graphs Conference (LoG 2022)*, PMLR 198, 2:1–2:23. arXiv:2209.11142. verified
- [@kari2026cognitive] Kari, A. (2026). The Cognitive Categorical Transformer: Category-theoretic inductive biases for language modeling. arXiv:2605.28864 (v1, 22 May 2026). Preprint. corrected (author given name Al; arXiv identifier confirmed on arXiv, replacing the Consensus index record)
- [@kogkalidis2024algebraic] Kogkalidis, K., Bernardy, J.-P., & Garg, V. (2024). Algebraic positional encodings. *Advances in Neural Information Processing Systems 37*, 34824–34845. doi:10.52202/079017-1099. verified
- [@lake2018generalization] Lake, B. M., & Baroni, M. (2018). Generalization without systematicity: On the compositional skills of sequence-to-sequence recurrent networks. *Proceedings of the 35th ICML*, PMLR 80, 2873–2882. https://proceedings.mlr.press/v80/lake18a.html. verified (existing key; subtitle added)
- [@lake2023human] Lake, B. M., & Baroni, M. (2023). Human-like systematic generalization through a meta-learning neural network. *Nature*, 623(7985), 115–121. doi:10.1038/s41586-023-06668-3. verified (existing key)
- [@kim2020cogs] Kim, N., & Linzen, T. (2020). COGS: A compositional generalization challenge based on semantic interpretation. *Proceedings of EMNLP 2020*, 9087–9105. doi:10.18653/v1/2020.emnlp-main.731. verified (existing key)
- [@lewis2024using] Lewis, M., & Mitchell, M. (2024). Using counterfactual tasks to evaluate the generality of analogical reasoning in large language models. *Proceedings of the 46th Annual Conference of the Cognitive Science Society*, 46, 5259–5265. https://escholarship.org/uc/item/58d9s666. verified (existing key)
- [@lorenz2023qnlp] Lorenz, R., Pearson, A., Meichanetzidis, K., Kartsaklis, D., & Coecke, B. (2023). QNLP in practice: Running compositional models of meaning on a quantum computer. *Journal of Artificial Intelligence Research*, 76, 1305–1342. doi:10.1613/jair.1.14329. verified
- [@mahadevan2025topos] Mahadevan, S. (2025). Topos theory for generative AI and LLMs. arXiv:2508.08293. Preprint. verified
- [@markeeva2024clrs] Markeeva, L., McLeish, S., Ibarz, B., Bounsi, W., Kozlova, O., Vitvitskyi, A., Blundell, C., Goldstein, T., Schwarzschild, A., & Veličković, P. (2024). The CLRS-Text algorithmic reasoning language benchmark. arXiv:2406.04229. Preprint. verified
- [@mccoy2024embers] McCoy, R. T., Yao, S., Friedman, D., Hardy, M. D., & Griffiths, T. L. (2024). Embers of autoregression show how large language models are shaped by the problem they are trained to solve. *PNAS*, 121(41), e2322420121. doi:10.1073/pnas.2322420121. verified (existing key)
- [@milajevs2014evaluating] Milajevs, D., Kartsaklis, D., Sadrzadeh, M., & Purver, M. (2014). Evaluating neural word representations in tensor-based compositional settings. *Proceedings of EMNLP 2014*, 708–719. doi:10.3115/v1/D14-1079. verified
- [@minegishi2026emergent] Minegishi, G., Feng, J., Furuta, H., Kojima, T., Iwasawa, Y., & Matsuo, Y. (2026). Emergent analogical reasoning in transformers. arXiv:2602.01992 (v5, 27 May 2026; "Accepted to ICML2026 (spotlight)"). verified
- [@moriguchi2026structural] Moriguchi, Y., Tsuchiya, N., & Saigo, H. (2026). A structural approach in cognitive developmental research with category theory. *Human Development* (online first, 30 April 2026), 1–12. doi:10.1159/000552297. corrected (full author list and DOI from Crossref; volume and issue not yet assigned)
- [@mundler2025type] Mündler, N., He, J., Wang, H., Sen, K., Song, D., & Vechev, M. (2025). Type-constrained code generation with language models. *Proceedings of the ACM on Programming Languages*, 9 (PLDI), 601–626. doi:10.1145/3729274. verified
- [@navarrete2017towards] Navarrete, J. A., & Dartnell, P. (2017). Towards a category theory approach to analogy: Analyzing re-representation and acquisition of numerical knowledge. *PLoS Computational Biology*, 13(8), e1005683. doi:10.1371/journal.pcbi.1005683. verified
- [@ott2025types] Ott, C., & Jäkel, F. (2025). Types of relations: Defining analogies with category theory. arXiv:2505.19792 (v2, 26 February 2026). Preprint. verified
- [@phillips2010categorial] Phillips, S., & Wilson, W. H. (2010). Categorial compositionality: A category theory explanation for the systematicity of human cognition. *PLoS Computational Biology*, 6(7), e1000858. doi:10.1371/journal.pcbi.1000858. verified
- [@phillips2011categorial] Phillips, S., & Wilson, W. H. (2011). Categorial compositionality II: Universal constructions and a general theory of (quasi-)systematicity in human cognition. *PLoS Computational Biology*, 7(8), e1002102. doi:10.1371/journal.pcbi.1002102. verified
- [@phillips2012categorial] Phillips, S., & Wilson, W. H. (2012). Categorial compositionality III: F-(co)algebras and the systematicity of recursive capacities in human cognition. *PLoS ONE*, 7(4), e35028. doi:10.1371/journal.pone.0035028. verified
- [@phillips2014analogy] Phillips, S. (2014). Analogy, cognitive architecture and universal construction: A tale of two systematicities. *PLoS ONE*, 9(2), e89152. doi:10.1371/journal.pone.0089152. verified
- [@phillips2014category] Phillips, S., & Wilson, W. H. (2014). A category theory explanation for systematicity: Universal constructions. In P. Calvo & J. Symons (Eds.), *The Architecture of Cognition: Rethinking Fodor and Pylyshyn's Systematicity Challenge* (pp. 227–250). MIT Press. doi:10.7551/mitpress/9780262027236.003.0009. verified (Crossref title: "A Category Theory Explanation for Systematicity")
- [@phillips2016second] Phillips, S., & Wilson, W. H. (2016). Second-order systematicity of associative learning: A paradox for classical compositionality and a coalgebraic resolution. *PLoS ONE*, 11(8), e0160619. doi:10.1371/journal.pone.0160619. verified
- [@phillips2016systematicity] Phillips, S., & Wilson, W. H. (2016). Systematicity and a categorical theory of cognitive architecture: Universal construction in context. *Frontiers in Psychology*, 7, 1139. doi:10.3389/fpsyg.2016.01139. verified
- [@phillips2016why] Phillips, S., Takeda, Y., & Sugimoto, F. (2016). Why are there failures of systematicity? The empirical costs and benefits of inducing universal constructions. *Frontiers in Psychology*, 7, 1310. doi:10.3389/fpsyg.2016.01310. verified
- [@phillips2020sheaving] Phillips, S. (2020). Sheaving—a universal construction for semantic compositionality. *Philosophical Transactions of the Royal Society B*, 375(1791), 20190303. doi:10.1098/rstb.2019.0303 (online 2019). verified
- [@phillips2021reconstruction] Phillips, S. (2021). A reconstruction theory of relational schema induction. *PLoS Computational Biology*, 17(1), e1008641. doi:10.1371/journal.pcbi.1008641. verified
- [@shiebler2021category] Shiebler, D., Gavranović, B., & Wilson, P. (2021). Category theory in machine learning. arXiv:2106.07032. Preprint (survey, not peer-reviewed). verified
- [@spivak2012functorial] Spivak, D. I. (2012). Functorial data migration. *Information and Computation*, 217, 31–51. doi:10.1016/j.ic.2012.05.001. verified
- [@spivak2012ologs] Spivak, D. I., & Kent, R. E. (2012). Ologs: A categorical framework for knowledge representation. *PLoS ONE*, 7(1), e24274. doi:10.1371/journal.pone.0024274. verified
- [@velickovic2021neural] Veličković, P., & Blundell, C. (2021). Neural algorithmic reasoning. *Patterns*, 2(7), 100273. doi:10.1016/j.patter.2021.100273. verified
- [@velickovic2022clrs] Veličković, P., Puigdomènech Badia, A., Budden, D., Pascanu, R., Banino, A., Dashevskiy, M., Hadsell, R., & Blundell, C. (2022). The CLRS algorithmic reasoning benchmark. *Proceedings of the 39th ICML*, PMLR 162, 22084–22102. arXiv:2205.15659. verified
- [@webb2023emergent] Webb, T., Holyoak, K. J., & Lu, H. (2023). Emergent analogical reasoning in large language models. *Nature Human Behaviour*, 7(9), 1526–1541. doi:10.1038/s41562-023-01659-w. verified (existing key)
- [@webb2025evidence] Webb, T. W., Holyoak, K. J., & Lu, H. (2025). Evidence from counterfactual tasks supports emergent analogical reasoning in large language models. *PNAS Nexus*, 4(5), pgaf135. doi:10.1093/pnasnexus/pgaf135. verified (existing key)
- [@white2022equivariant] White, J. C., & Cotterell, R. (2022). Equivariant transduction through invariant alignment. *Proceedings of the 29th International Conference on Computational Linguistics (COLING 2022)*, 4651–4663. https://aclanthology.org/2022.coling-1.412/. arXiv:2209.10926. verified
- [@wu2024reasoning] Wu, Z., Qiu, L., Ross, A., Akyürek, E., Chen, B., Wang, B., Kim, N., Andreas, J., & Kim, Y. (2024). Reasoning or reciting? Exploring the capabilities and limitations of language models through counterfactual tasks. *Proceedings of NAACL-HLT 2024 (Volume 1: Long Papers)*, 1819–1862. doi:10.18653/v1/2024.naacl-long.102. verified (existing key)
- [@xu2020what] Xu, K., Li, J., Zhang, M., Du, S. S., Kawarabayashi, K., & Jegelka, S. (2020). What can neural networks reason about? *International Conference on Learning Representations (ICLR 2020)*. arXiv:1905.13211. verified
- [@xu2021how] Xu, K., Zhang, M., Li, J., Du, S. S., Kawarabayashi, K., & Jegelka, S. (2021). How neural networks extrapolate: From feedforward to graph neural networks. *International Conference on Learning Representations (ICLR 2021)*. arXiv:2009.11848. verified
- [@yasunaga2024large] Yasunaga, M., Chen, X., Li, Y., Pasupat, P., Leskovec, J., Liang, P., Chi, E. H., & Zhou, D. (2024). Large language models as analogical reasoners. *International Conference on Learning Representations (ICLR 2024)*. arXiv:2310.01714. verified
- [@yuan2023power] Yuan, Y. (2023). On the power of foundation models. *Proceedings of the 40th ICML*, PMLR 202, 40519–40530. arXiv:2211.16327 (v6, 24 April 2026). corrected (arXiv version was given as v5, 22 October 2024)
- [@zhang2023meta] Zhang, Y., Yuan, Y., & Yao, A. C.-C. (2023). Meta prompting for AI systems. arXiv:2311.11482 (v10, 3 August 2026). Preprint. verified
- [@zhou2023least] Zhou, D., Schärli, N., Hou, L., Wei, J., Scales, N., Wang, X., Schuurmans, D., Cui, C., Bousquet, O., Le, Q., & Chi, E. (2023). Least-to-most prompting enables complex reasoning in large language models. *International Conference on Learning Representations (ICLR 2023)*. arXiv:2205.10625. verified (existing key; Sources entry added by verifier)

### Seed check (cluster E rule 9)

| Seed | Outcome |
|---|---|
| Phillips & Wilson 2010 | Confirmed |
| Phillips & Wilson 2011 | Confirmed |
| Coecke, Sadrzadeh & Clark 2010 | Confirmed (Linguistic Analysis 36, 345–384) |
| Bradley, Terilla & Vlassopoulos 2022 | Confirmed |
| Fong, Spivak & Tuyéras 2019 | Confirmed (LICS) |
| Cruttwell et al. 2022 | Confirmed (ESOP, LNCS) |
| Shiebler et al. 2021 | Confirmed (arXiv) |
| Gavranović et al. 2024 | Confirmed (ICML position paper). The second author is Paul Lessard |
| Bronstein et al. 2021 | Confirmed (arXiv) |
| Dudzik & Veličković 2022 | Confirmed (NeurIPS) |
| Veličković & Blundell 2021 | Confirmed (Patterns) |
| Spivak & Kent 2012 | Confirmed |
| Brown & Porter 2006 | Confirmed (book chapter, Polimetrica). Repository author order varies |
| Yuan 2023 | Confirmed (Yang Yuan, ICML 2023) |
| Zhang, Yuan & Yao 2023 | Confirmed (arXiv preprint) |
| de Wynter, Wang, Mi & Chen 2023 | Corrected: the third author is Qilong Gu, not Mi. Still a preprint (v4, 2026) |
| Gentner 1983 | Confirmed |

No seed was dropped.
