---
id: "12"
slug: mechanistic_causal_abstraction
title: "Mechanistic tests: causal abstraction and when continuous networks implement discrete symbolic algorithms"
cluster: C
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, alphaXiv, Crossref, OpenAlex, arXiv API, JMLR site, PMLR site, ICLR proceedings site, ACL Anthology]
queries:
  - "causal abstraction interchange intervention distributed alignment search"
  - "non-linear representation dilemma causal abstraction follow-ups 2025 2026"
  - "identifiability mechanistic interpretability"
  - "interpretability illusion subspace activation patching reply"
  - "symbol abstraction heads emergent symbolic mechanisms variable binding transformers"
  - "compiled transformers RASP Tracr learning transformer programs"
  - "binding ID mechanism language models entity binding"
  - "circuit faithfulness hypothesis testing computational complexity circuit discovery"
  - "tensor product decomposition networks implicit symbolic structure"
  - "triviality arguments computational implementation causal abstraction"
  - "bag of heuristics arithmetic language models helix clock"
  - "Othello world model emergent representation evaluation Myhill-Nerode"
  - "Pass p90 (2026-12-07): Yang et al. 2025 full text (arXiv 2502.20332v2; PMLR v267 yang25c PDF); Altabaa et al. 2024 Abstractor (ICLR 2024 proceedings page, OpenAlex, arXiv API)"
  - "Pass p91 (2026-12-07): Al-Saeedi and Härmä 2025 symbolic abstraction heads (Crossref, OpenAlex and arXiv API title and author searches; ACL Anthology COLING 2025 event page and 2025.neusymbridge-1.9 full text); reference lists of Yang et al. 2025 arXiv v1, v2 and PMLR PDF"
related_topics: ["01", "08", "09", "10", "11", "13"]
---

# Mechanistic tests: causal abstraction and when continuous networks implement discrete symbolic algorithms

## Scope

This note serves RQ5 of the charter: under what conditions does mechanistic evidence show
that continuous hardware implements a discrete symbolic algorithm, and what are the limits
of such evidence? It covers (i) the formal theory of causal abstraction, from structural
equation models to the theory now used for neural networks; (ii) the intervention methods
that test it (interchange interventions, interchange intervention training, distributed
alignment search and its benchmarks); (iii) symbolic programs compiled into transformer
weights, which serve as existence proofs and ground truth; (iv) symbolic circuits and
"emergent symbolic mechanisms" discovered in trained networks; (v) the documented limits
(interpretability illusions, triviality and the non-linear representation dilemma,
non-identifiability, heuristic mixtures, metric fragility, computational intractability);
and (vi) the criteria and the competing readings that follow.

**Level mapping used throughout.** Following Geiger et al. [@geiger2025causala], the
input–output function of a task is treated as the computational level `[Marr:C]`; the
high-level causal model (a program over discrete variables) as the algorithmic level
`[Marr:A]`; and a network's real-valued activations and weights as the implementational
level `[Marr:I]`. Causal abstraction is the bridging relation between A and I, so claims
of the form "network N implements algorithm H" are tagged `[Marr:A/I]`, the link being
the alignment map plus the interventional test. This mapping is itself a modelling
choice: for brains and for networks one can also treat activation geometry as part of the
representational (A) level (see Internal debates).

**Left to other notes.** The classical computational theory of mind, the LoT and Marr's
levels in general (01); physical implementation of symbols, tensor-product and
vector-symbolic architectures and addressable memory as implementational theories (08;
tensor-product work appears here only as a mechanistic test); behavioural
out-of-distribution failures of language models (09); formal vs functional competence and
impossible languages (10); engineered neurosymbolic architectures (11); the general map of
debates inside the symbolic camp (13).

**Framing.** The networks discussed are treated as physical systems whose internal causal
organisation is tested against explicit symbolic hypotheses. No claim is made that their
behaviour is explained by statistical learning; where associationist or "surface
statistics" accounts appear, they are the target that the mechanistic evidence is used to
test. Preprints and non-peer-reviewed items are marked in the text and in Sources.

## Key findings

### A. Causal abstraction as a formal theory of implementation

1. Rubenstein et al. defined *exact transformations* between structural equation models:
   two causal models of one system are consistent when, under a map between their
   variables and a surjective, order-preserving map between *specified sets* of
   interventions, they agree on the effects of every intervention in those sets; the
   authors stress that exactness depends on which interventions are modelled (larger
   intervention sets can break it), and they prove exact transformations for marginalising
   out variables, for aggregating micro-variables into macro-variables (a linear case) and
   for passing from dynamical models to their equilibria. [corrected by verifier]
   [Marr:A/I] [Evidence:formal] [@rubenstein2017causal]
2. Beckers and Halpern ordered successively more restrictive notions: exact transformation
   (Rubenstein et al.'s notion for probabilistic models); uniform transformation, for
   deterministic models, which does not allow differences to be hidden by the "right"
   choice of distribution; abstraction, in which the interventions of interest are
   determined by the map from low-level to high-level states; and strong abstraction,
   which takes all potential interventions into account. Procedures that combine
   micro-variables into macro-variables are instances of strong abstraction. *Constructive*
   abstraction, the special case of strong abstraction in which each high-level variable
   corresponds to a cell of a partition of low-level variables, is the case later carried
   over to neural networks. [corrected by verifier] [Marr:A/I] [Evidence:formal]
   [@beckers2019abstracting; @beckers2019approximate]
3. Graded versions exist: approximate abstraction with an explicit error bound
   [@beckers2019approximate], a compositional abstraction error defined in a category of
   causal models [@rischel2021compositional], and abstraction under soft interventions
   [@massidda2023causal]. These are the formal basis for any claim that a network
   *approximately* implements a symbolic algorithm. [Marr:A/I] [Evidence:formal]
4. Geiger et al. (JMLR 2025) generalise causal abstraction from hard and soft
   interventions to *interventionals* (functionals from old mechanisms to new ones),
   define intervention algebras, bijective translations, constructive abstraction,
   approximate transformation and recursive and distributed interchange interventions,
   and define interchange intervention accuracy (IIA) as a special case of approximate
   abstraction. They state that mechanistic interpretability targets what Marr called the
   algorithmic level of analysis. [Marr:A/I] [Evidence:formal] [@geiger2025causala]
5. The same paper shows that activation and path patching, causal mediation, causal
   scrubbing, causal tracing, circuit analysis, concept erasure, sparse autoencoders,
   differential binary masking, distributed alignment search and steering are special cases
   of causal abstraction analysis; it formalises the linear representation hypothesis as a
   restriction of bijective translations to rotations, and deliberately does not build
   linearity into the theory, citing non-linear "onion" representations in recurrent
   networks [@csordas2024recurrent] as a case where rotations would not suffice.
   [Marr:A/I] [Evidence:formal] [@geiger2025causala]
6. Geiger, Harding and Icard (*Philosophy and the Mind Sciences*, 2026) argue that
   computational implementation, as discussed in philosophy of mind,
   is best analysed as causal abstraction ("abstraction-under-translation"), refining
   Chalmers's combinatorial-state-automaton account; that the representational content of
   an internal vehicle depends on which algorithm it implements; and that extra mapping
   constraints are needed when the goal is explanation that generalises to unobserved
   inputs. [Marr:A/I] [Evidence:theoretical] [@geiger2025causalb; @chalmers1996rock]
7. The old triviality problem returns in causal form. Putnam argued that on a bare mapping
   account every ordinary open system implements every finite automaton; Chalmers answered
   by requiring decomposed, counterfactual-supporting causal structure. Geiger, Harding and
   Icard read the non-linear representation dilemma (finding 44) as a stronger triviality
   argument that survives the causal and counterfactual requirements. [Marr:A/I]
   [Evidence:theoretical] [@putnam1988representation; @chalmers1996rock;
   @geiger2025causalb; @sutter2025nonlinear]
8. Real networks are rarely exact abstractions of one algorithm. Pîslar, Magliacane and
   Geiger model a network as switching among several simple high-level models depending on
   the input and report, on GPT-2 small fine-tuned on two toy tasks, a trade-off between
   hypothesis strength (the share of inputs explained) and faithfulness (IIA).
   [Marr:A/I] [Evidence:computational] [@pislar2025combining]

### B. Intervention methods and what they found

9. The basic test is the *interchange intervention*: run the network on a base input,
   overwrite a candidate internal representation with the value it takes on a source
   input, and check whether the output changes exactly as the high-level model predicts
   when its aligned variable is overwritten in the same way. An early application found
   that, on subsets of the MoNLI dataset, the causal dynamics of a BERT-based NLI model
   fine-tuned on MoNLI mirrored those of a monotonicity algorithm for lexical entailment
   and negation, suggesting that the model at least partially embeds that algorithm
   (models trained only on general-purpose NLI data failed on negation).
   [corrected by verifier] [Marr:A/I] [Evidence:computational]
   [@geiger2020neural; @geiger2025causala]
10. With this method, a BERT-based model trained on the MQNLI corpus (constructed from a
    tree-structured natural-logic causal model) was found to realise parts of the natural
    logic model's causal structure, whereas a simpler baseline model showed no such
    structure. [Marr:A/I] [Evidence:computational] [@geiger2021causal]
11. *Interchange intervention training* (IIT) trains a network to match the counterfactual
    behaviour of a causal model under aligned interchange interventions; zero IIT loss
    guarantees that the causal model is an abstraction of the network. IIT beat multi-task
    training and data augmentation on MNIST-PVR, ReaSCAN and MQNLI. It is, in effect, a way
    of compiling a symbolic causal structure into a network by training rather than by
    hand. [Marr:A/I] [Evidence:computational] [@geiger2022inducing]
12. *Distributed alignment search* (DAS) learns, by gradient descent, a rotation of
    activation space so that high-level variables align with linear subspaces rather than
    with disjoint sets of neurons; it found structure that neuron-aligned search missed.
    [Marr:A/I] [Evidence:computational] [@geiger2024finding]
13. *Boundless DAS* scaled the method to a 7-billion-parameter instruction-tuned model
    (Alpaca): on a simple numerical reasoning task the model was found to implement a causal
    model with two interpretable Boolean variables, and the alignment was robust to changes
    in inputs and instructions. [Marr:A/I] [Evidence:computational]
    [@wu2023interpretability]
14. Benchmarks now compare intervention methods. On RAVEL (Llama2-7B), multi-task DAS gave
    the best disentangling of entity attributes [@huang2024ravel]; on CausalGym (Pythia
    models), DAS outperformed linear probing and other methods, and the mechanisms for
    negative polarity item licensing and filler–gap dependencies were learned in discrete
    stages [@arora2024causalgym]; on MIB, supervised DAS was best at causal-variable
    localisation, sparse-autoencoder features were no better than raw neurons, and
    attribution and mask-optimisation methods were best at circuit localisation
    [@mueller2025mib]. [Marr:A/I] [Evidence:computational]
15. Applied to syntax, distributed interchange interventions indicate that language models
    converge on similar abstract analyses across English filler–gap constructions
    (questions, relative clauses and others), with additional factors (frequency, filler
    type, context) that standard theory does not predict (cross-reference 02, 10).
    [Marr:A/I] [Evidence:computational] [@boguraev2025causal]
16. Interventions displaced probing because a probe shows that information is decodable,
    not that the network uses it: control tasks show that expressive probes can memorise
    [@hewitt2019designing]; amnesic probing shows that removing a decodable property may not
    change behaviour [@elazar2021amnesic]; the general limits are reviewed in
    [@belinkov2022probing]. Precursor interventional methods include causal mediation
    analysis [@vig2020investigating], causal tracing [@meng2022locating] and causal
    scrubbing (non-peer-reviewed) [@chan2022causal]; surveys are
    [@mueller2026quest; @sharkey2025open]. [Marr:A/I] [Evidence:review]

### C. Compiled symbolic programs: existence proofs and ground truth

17. RASP (Restricted Access Sequence Processing) maps attention and feed-forward
    computation onto programming primitives; RASP programs were written for histograms,
    sorting and Dyck languages, a RASP program bounds the number of layers and heads needed,
    and transformers can be trained to mimic a RASP solution. [Marr:A/I]
    [Evidence:formal] [@weiss2021thinking]
18. Tracr compiles RASP programs into the weights of standard decoder-only transformers,
    giving models whose algorithm is known by construction; these serve as ground truth for
    evaluating interpretability methods and were used to study superposition. [Marr:A/I]
    [Evidence:computational] [@lindner2023tracr]
19. *Transformer Programs* are modified transformers trained by gradient descent and then
    converted automatically into discrete, human-readable Python programs; they performed
    on par with standard transformers of comparable size on in-context learning, sorting,
    Dyck recognition, named-entity recognition and text classification. [Marr:A/I]
    [Evidence:computational] [@friedman2023learning]
20. The RASP-Generalization Conjecture holds that a decoder-only transformer trained to
    completion on an algorithmic task is *likely* to length-generalise if the task's
    next-token function can be written as a short RASP-L program that works for all input
    lengths and the training data are diverse enough that no shorter RASP-L program fits
    them in distribution but fails out of distribution. The support is an empirical
    correlation on synthetic tasks (count, mode, sort and unique-token copy generalise;
    standard addition, parity and repeated-token copy do not), which the authors say
    covers most known cases; reformatting addition and parity (index hints, reversed
    output, scratchpads) so that they admit short RASP-L programs yielded strong length
    generalisation. The authors call the conjecture informal and phenomenological rather
    than mechanistic: they do not claim that trained weights resemble the compiled RASP-L
    program. Short symbolic programs thus predict out-of-distribution behaviour, but are not
    shown here to be the learned mechanism. [corrected by verifier]
    [Marr:A/C] [Evidence:computational] [@zhou2024algorithms]
21. Smolensky et al. built a Production System Language (PSL) for abstract symbol
    processing and compilers that implement PSL programs in transformers that are, by
    construction, fully mechanistically interpretable; PSL is Turing-universal. The
    authors stress that this addresses computability, not learnability. [Marr:A/I]
    [Evidence:formal] [@smolensky2025mechanisms]
22. Hard-coded (synthetic) circuits pass formal hypothesis tests for behaviour
    preservation, localisation and minimality, whereas circuits discovered in trained
    transformers satisfy them only to varying degrees. [Marr:A/I]
    [Evidence:computational] [@shi2024hypothesis]
23. Compiled or learned, a symbolic input–output function does not fix the algorithm. A
    transformer with far fewer layers than sequence length can exactly simulate any
    finite-state automaton through "shortcut" solutions (O(log T) depth always suffices,
    O(1) depth is common), standard training finds such shortcuts, and they are brittle out
    of distribution. [Marr:C/A] [Evidence:formal] [@liu2023transformers]

### D. Discovered circuits and emergent symbolic mechanisms

24. Small transformers that "grok" modular addition were fully reverse-engineered: they
    use discrete Fourier transforms and trigonometric identities to turn addition into
    rotation about a circle, confirmed by analysis of weights and activations and by
    ablations in Fourier space; training splits into memorisation, circuit formation and
    cleanup. [Marr:A/I] [Evidence:computational] [@nanda2023progress]
25. The same task admits several algorithms: small changes to hyperparameters and
    initialisation yield the "Clock" algorithm, a different "Pizza" algorithm, or parallel
    implementations of several procedures. [Marr:A/I] [Evidence:computational]
    [@zhong2023clock]
26. For finite-group composition, one study reported a representation-theoretic algorithm
    learned consistently across networks but with arbitrary choice of representations
    ("mixed evidence for universality") [@chughtai2023toy]; a later complete reverse
    engineering of networks trained on permutation groups S5 and S6 found a coset-based
    algorithm and explicitly disputes the earlier description of the same problem
    [@stander2024grokking]. [Marr:A/I] [Evidence:computational]
27. Mechanistic understanding can be turned into proof: for small transformers trained on
    Max-of-K, computer-assisted proofs of accuracy lower bounds transferred across 151
    random seeds; shorter proofs required more mechanistic understanding, and more faithful
    understanding gave tighter bounds. [Marr:A/I] [Evidence:formal] [@gross2024compact]
28. Induction heads implement the copying rule [A][B] … [A] → [B]; they form at the same
    point in training as a sharp rise in in-context learning, with causal evidence in small
    attention-only models and correlational evidence in larger ones (non-peer-reviewed,
    Transformer Circuits Thread). The circuit vocabulary (residual stream, QK and OV
    circuits) comes from a companion framework (non-peer-reviewed). [Marr:A/I]
    [Evidence:computational] [@olsson2022incontext; @elhage2021mathematical]
29. The indirect-object-identification (IOI) circuit in GPT-2 small comprises 26 attention
    heads in 7 functional classes, assessed for faithfulness, completeness and minimality
    [@wang2023interpretability]; it reproduces in a larger GPT-2 and about 78% of its
    in-circuit heads are reused for a different task (Colored Objects), where adjusting four
    heads raised accuracy from 49.6% to 93.7% [@merullo2024circuit]. Automated circuit
    discovery (ACDC) recovered all five component types of a known greater-than circuit,
    selecting 68 of 32,000 edges [@conmy2023automated; @hanna2023gpt2]. [Marr:A/I]
    [Evidence:computational]
30. Language models bind entities to attributes with *binding ID* vectors added to entity
    and attribute representations, a mechanism found in every sufficiently large Pythia and
    LLaMA model tested; binding IDs form a continuous subspace in which distance tracks
    discriminability [@feng2024language]. Binding information has been localised to a
    low-rank subspace [@dai2024representational]; entity tracking works by tracking the
    position of the correct entity, and fine-tuning strengthens rather than replaces this
    circuit [@prakash2024finetuning]. [Marr:A/I] [Evidence:computational]
31. Belief tracking in theory-of-mind stories uses a "lookback" mechanism: character,
    object and state are bound by co-locating ordering IDs in low-rank subspaces, and
    retrieval proceeds by pointer-like lookbacks (cross-reference 06 for mentalising).
    [Marr:A/I] [Evidence:computational] [@prakash2026language]
32. Positional binding does not scale cleanly: with more bound entities the positional
    mechanism becomes noisy in middle positions, and models supplement it with a lexical
    mechanism (retrieval via the bound counterpart) and a reflexive mechanism (a direct
    pointer); a causal model mixing all three estimated the models' output distributions
    with 95% agreement across nine models and ten tasks. [Marr:A/I] [Evidence:computational]
    [@gurarieh2026mixing]
33. A transformer trained to dereference variables through assignment chains up to four
    deep passed through three phases (random constants, a shallow heuristic favouring early
    assignments, then a systematic dereferencing mechanism); causal interventions showed it
    uses the residual stream as an addressable memory, with attention heads routing
    information across token positions (cross-reference 08 on addressable memory).
    [Marr:A/I] [Evidence:computational] [@wu2025transformers]
34. In 13 open models (GPT-2, Gemma-2, Qwen2.5, Llama-3.1), an algebraic rule-induction
    task (ABA vs ABB with arbitrary tokens, a paradigm the authors note was used to argue
    for symbol processing in human infants; cross-reference 05) is solved by a three-stage mechanism: *symbol abstraction heads* map tokens to abstract
    variables based on their relations, *symbolic induction heads* perform induction over
    those variables, and *retrieval heads* output the token bound to the predicted variable.
    Evidence: causal mediation (patching contexts in which the same token occupies different
    roles), attention and representational-similarity analyses, and ablations; in
    Llama-3.1 70B (the only model in which decoding was reported), linear decoders read the
    abstract variable from symbol abstraction and symbolic induction head outputs with about
    98% accuracy on token sets disjoint from training [corrected by verifier]. The mechanism
    was robust in Gemma-2, Qwen2.5 and Llama-3.1, equivocal in GPT-2 models (which also
    performed poorly), and also present for letter-string and verbal analogies.
    [Marr:A/I] [Evidence:computational] [@yang2025emergent]
35. In the same study the variables were not perfectly abstract: head outputs carried some
    token-specific information alongside a subspace in which variables were represented
    abstractly, and abstract-variable structure was weaker on error trials.
    [Marr:A/I] [Evidence:computational] [@yang2025emergent]
36. Follow-ups: networks trained from scratch on abstract sequence tasks develop
    the same signatures, more strongly with greater data diversity, and the signatures
    appear even in modified transformers and multilayer perceptrons, so the authors
    conclude that architectural inductive biases are not necessary (preprint)
    [@li2026drives]; vision language models bind features through a content-independent
    spatial indexing scheme, and binding errors trace to failures of that scheme (ICLR
    2026) [@assouel2025visual]. [Marr:A/I]
    [Evidence:computational]
37. A small number of attention heads transport a compact "function vector" representing
    the demonstrated input–output task; inserted into zero-shot or natural contexts, it
    triggers the task, and function vectors can to some extent be summed to compose tasks.
    [Marr:A/I] [Evidence:computational] [@todd2024function]
38. A transformer trained on a symbolic multi-step (tree path-finding) task implements a
    depth-bounded recurrent mechanism that runs in parallel and stores intermediate results
    in selected token positions [@brinkmann2024mechanistic]. Transformers learn implicit
    two-hop composition and comparison over stored facts only through grokking, and
    generalise systematically out of distribution for comparison but not for composition,
    which the authors trace to the configuration of the generalising circuit
    [@wang2024grokking]. [Marr:A/I] [Evidence:computational]
39. Tensor-product decomposition networks showed that RNN autoencoder representations of
    sequences and trees are closely approximated by tensor-product representations (sums of
    role ⊗ filler bindings), whereas four sentence encoders trained on natural text were
    largely approximated by a bag of words [@mccoy2019rnns]; role-learning networks
    discover the role scheme automatically [@soulos2020discovering]. A 2026 preprint
    extends this to LLMs: replacing the entire representation-generating process with a
    closed-form symbolic structure left behaviour largely unchanged in arithmetic, logic,
    code and language, and targeted interventions on the identified structure changed
    behaviour as predicted [@mccoy2026emergent]. [Marr:A/I] [Evidence:computational]
40. Pruning studies find *structural compositionality*: models often solve sub-routines
    with modular subnetworks that can be ablated while the other subnetworks keep working
    [@lepori2023break]; vision transformers fine-tuned on same–different judgements show a
    perceptual stage that stores disentangled object features and a relational stage that
    compares them, with somewhat abstract relation representations [@lepori2024doors].
    Transformers become more tree-like over training under an unsupervised tree projection
    [@murty2023characterizing], and with very long training generalise hierarchically
    ("structural grokking"), with tree-structuredness predicting the best depth
    [@murty2023grokking]. [Marr:A/I] [Evidence:computational]
41. A sequence model trained on legal Othello moves acquired a board-state representation
    that interventions could edit to change its predictions; the original probes were
    non-linear [@li2023emergent], and a linear representation appears once squares are
    coded as "mine/theirs" relative to the player to move [@nanda2023emergent]. Metrics
    based on the Myhill–Nerode theorem show that generative models that do well on standard
    world-model diagnostics (next-token legality, state probes) in navigation and logic
    puzzles have far less coherent implicit world models than those diagnostics suggest; in
    Othello, the same metrics separate two models that existing diagnostics rate similarly:
    the model trained on synthetic games recovered the true world model, while the model
    trained on championship games did not [@vafa2024evaluating] [corrected by verifier].
    [Marr:A/I] [Evidence:computational]
42. Arithmetic in pretrained LLMs is described in conflicting ways: as a helix-based
    "Clock" algorithm verified with causal interventions (preprint)
    [@kantamneni2025language]; as an unordered "bag of heuristics", a sparse set of neurons
    each keyed to a numerical input pattern whose combination explains most accuracy
    [@nikankin2025arithmetic]; and (non-peer-reviewed, via an interpretable replacement
    model) as parallel low-precision and exact ones-digit pathways joined by "lookup table"
    features that are reused across many non-arithmetic contexts, while the model's own
    verbal account describes the school carry algorithm it does not use
    [@lindsey2025biology]. [Marr:A/I] [Evidence:computational]

### E. Documented limits

43. *Interpretability illusion.* A subspace intervention can make a model behave as if a
    feature had been changed by activating a dormant parallel pathway through a direction
    that is causally disconnected from outputs on natural inputs; this was shown in a
    worked example, in IOI and in factual recall [@makelov2024subspace]. The DAS authors
    reply that the criterion also classes intuitive, desirable explanations as illusions and
    that the reported cases are artefacts of training and evaluation choices
    [@wu2024reply]. [Marr:A/I] [Evidence:computational]
44. *Non-linear representation dilemma.* If alignment maps are unconstrained, then under
    stated assumptions (countable inputs, input-injective and output-surjective layers,
    matchable partial orders, a network that solves the task) any network can be mapped to
    any algorithm with perfect IIA. Empirically, non-linear maps reached over 80% IIA on
    randomly initialised MLPs for hierarchical equality and near-perfect IIA on randomly
    initialised Pythia models for IOI; patterns seen with linear DAS disappeared with more
    powerful maps. Linear maps tracked task competence more closely. The theorem is an
    existence proof that does not guarantee learnability; when train and test used disjoint
    sets of names, no alignment could be found for the randomly initialised Pythia model,
    whereas the trained model still aligned (perfectly with non-linear maps, reasonably well
    with linear ones) [corrected by verifier]. [Marr:A/I] [Evidence:formal]
    [@sutter2025nonlinear]
45. *Parasite features* (NeurIPS 2026): even with linear maps, DAS can
    "find" a feature by exploiting pathways through one direction that discriminates the
    input and another that steers the output, demonstrated for syntactic agreement and
    two-digit addition. [Marr:A/I] [Evidence:computational] [@sutter2026parasite]
46. *Non-identifiability.* Exhaustive enumeration on Boolean functions and small MLPs found
    that several circuits replicate the behaviour, a circuit admits several interpretations,
    several algorithms align with the network, and one algorithm aligns with different
    subspaces, for both "where-then-what" (circuit first) and "what-then-where"
    (algorithm first) strategies. [Marr:A/I] [Evidence:computational]
    [@meloux2025everything]
47. *Simplification illusions.* Simplified proxies (SVD projections, clusters) of
    transformers trained on Dyck languages and code completion matched the model in
    distribution but diverged on systematic-generalisation tests, sometimes generalising
    worse and sometimes better than the model. [Marr:A/I] [Evidence:computational]
    [@friedman2024interpretability]
48. *Metric and method fragility.* Activation-patching results change with the choice of
    corruption method and metric [@zhang2024best]; circuit faithfulness scores are highly
    sensitive to seemingly minor ablation choices, so they partly reflect researcher
    decisions (COLM 2024) [@miller2024transformer]; and causal-tracing localisation does not
    predict where model editing works best [@hase2023localization]. [Marr:A/I]
    [Evidence:computational]
49. *Intractability.* Many circuit-discovery queries on multilayer perceptrons are
    NP-hard, fixed-parameter intractable and inapproximable, though more modest queries
    are tractable. [Marr:A/I] [Evidence:formal] [@adolfi2025computational]
50. *Format assumptions cut both ways.* Gated recurrent networks trained to repeat token
    sequences can represent each position by an order of magnitude rather than a direction
    ("onion" representations that cannot be located in distinct linear subspaces); the
    smallest networks found only this magnitude-based solution, while larger ones had
    linear representations [@csordas2024recurrent] [corrected by verifier], and some
    language-model features are irreducibly
    multi-dimensional (for example circular codes for days and months)
    [@engels2025language]. A failure to find a linear alignment is therefore weak evidence
    that a symbolic variable is absent, just as success with an unconstrained map is weak
    evidence that it is present. [Marr:A/I] [Evidence:computational]
51. *Shortcuts that pass intervention tests* (preprint): for the ABA/ABB task, training data
    in which tokens keep fixed roles cannot distinguish reading the role from the pattern
    from memorising each token's role, and even swapping all token roles can be fooled; a
    small transformer trained from scratch switched from the pattern solution to the
    memorised-role solution while standard interventions on the variable still succeeded.
    Pretrained Gemma 2 and Llama 3.1 kept reading the pattern after fine-tuning with fixed
    roles. [Marr:A/I] [Evidence:formal] [@zhang2026emergent]
52. The epistemic situation was anticipated in neuroscience: standard analysis methods
    applied to a microprocessor whose algorithm is fully known failed to recover that
    algorithm. [Marr:A/I] [Evidence:computational] [@jonas2017could]

### F. Readings of the positive findings

53. Yang et al. state both readings explicitly: the emergent architecture is at odds with
    claims that networks need innately configured symbol-processing mechanisms, yet it
    can be read as vindicating the long-standing claim that symbol processing of some form
    is necessary for human-like reasoning, since the network reached abstract reasoning by
    developing its own symbolic machinery. They also note relevant built-in features:
    key–query similarity and a form of indirection (keys and queries are separate from the
    retrieved values), and binding that depends on discrete token slots.
    [Marr:A/I] [Evidence:theoretical] [@yang2025emergent]
54. The classical position anticipated the vindication reading: Fodor and Pylyshyn allowed
    that connectionism might serve as a "theory of implementation" of classical
    architecture, in which case it is neutral about cognitive processes and leaves the
    classical account of the algorithm and the representations it operates on intact
    (the label "implementational connectionism" is not theirs) [@fodor1988connectionism]
    [corrected by verifier];
    Marcus likewise held that a connectionist model may implement symbol manipulation, so
    that whether a given network does so is an empirical question, while explicitly
    declining Pinker and Prince's "implementational" vs "eliminative" connectionism
    dichotomy in favour of testing each symbol-manipulation hypothesis separately
    [@marcus2001algebraic] [corrected by verifier]. [Marr:A/I] [Evidence:theoretical]
55. Smolensky's subsymbolic paradigm held that symbolic descriptions are approximate
    higher-level descriptions of non-symbolic processing [@smolensky1988proper];
    tensor-product binding was proposed as a way for distributed representations to carry
    symbolic structure [@smolensky1990tensor]; Fodor and McLaughlin replied that the
    constituents of a tensor-product vector are not tokened when the vector is, so they
    cannot be causally efficacious in the way systematicity requires
    [@fodor1990connectionism]. The neurocompositional programme now holds that
    compositionality and continuity can be realised together in neural computation
    [@smolensky2022neurocompositional]. [Marr:A/I] [Evidence:theoretical]
56. Challenge reading, independent of mechanistic work: networks without built-in symbols
    learned equality, ABA-type sequential equality from positive examples only, and
    hierarchical equality zero-shot, which the authors take to show that essential
    aspects of symbolic reasoning can emerge from non-symbolic learning
    [@geiger2023relational]; pruning results are read as "obviating the need for
    specialized symbolic mechanisms" [@lepori2023break]; and the argument that LLMs lack
    symbolic structure is held to be undermined by such internal evidence
    [@pavlick2023symbols]. [Marr:A/I] [Evidence:theoretical]
57. The LoT revival allows that the mind may contain several formats, including
    deep-network-like architectures, while arguing that six LoT properties (discrete
    constituents, role–filler independence, predicate–argument structure, logical
    operators, inferential promiscuity, abstract content) recur across cognitive science
    [@quiltydunn2023best]. These six properties supply a checklist against which emergent
    mechanisms can be scored (see KQ6). [Marr:A] [Evidence:review]
58. Philosophical and cognitive-science frames for mechanistic interpretability include:
    a Marr-style split between semantic interpretation (which representations) and
    algorithmic interpretation (which operations) (preprint) [@davies2024cognitive]; a
    multi-level framework from cognitive neuroscience [@vilas2024position]; mechanistic
    explanation via coordinated discovery strategies from the life sciences
    [@kastner2024explaining]; a tiered account of understanding that notes LLMs' "parallel
    exploitation of heterogeneous mechanisms" diverges from human cognition
    (*Philosophical Studies* 2026) [@beckmann2025mechanistic]; Fodor-inspired unit tests for concepts that leave causal
    criteria open [@lovering2022unit]; and a survey of what causal interventions show about
    LLM representations (preprint) [@milliere2024philosophical]. [Marr:A/I]
    [Evidence:theoretical]

## Answers to the key questions

### KQ1. Causal abstraction theory: what it is and how it developed

#### Takeaway
Causal abstraction gives a precise, testable sense to "network N implements algorithm H":
there are maps from low-level states and interventions to high-level ones under which
every (allowed) intervention has the same effect in both models. The theory runs from
consistency of structural equation models (2017) through Beckers–Halpern abstraction
(2019) to the interventional, distributed version that grounds current mechanistic
interpretability (JMLR 2025), with IIT, DAS and Boundless DAS as its experimental arm.

#### Cited findings
- Exact transformation as agreement on interventions under variable and intervention maps
  [@rubenstein2017causal] (finding 1).
- Stricter abstraction notions, constructive abstraction and approximate abstraction
  [@beckers2019abstracting; @beckers2019approximate; @rischel2021compositional;
  @massidda2023causal] (findings 2–3).
- Generalisation to interventionals, distributed interchange interventions and IIA as
  graded faithfulness; unification of interpretability methods; explicit appeal to Marr's
  algorithmic level [@geiger2025causala] (findings 4–5).
- Empirical arm: interchange interventions on NLI models [@geiger2020neural;
  @geiger2021causal]; IIT [@geiger2022inducing]; DAS [@geiger2024finding]; Boundless DAS
  on a 7B model [@wu2023interpretability]; benchmarks [@huang2024ravel;
  @arora2024causalgym; @mueller2025mib] (findings 9–14).
- Seed correction: the JMLR paper is Geiger, Ibeling, Zur, Chaudhary, Chauhan, Huang,
  Arora, Wu, Goodman, Potts and Icard, *JMLR* 26(83), 2025 (arXiv 2301.04709; earlier
  arXiv versions were titled "Causal abstraction for faithful model interpretation").
  Boundless DAS is Wu, Geiger, Icard, Potts and Goodman, NeurIPS 2023. DAS appeared in
  CLeaR 2024, PMLR 236: 160–187.

#### Inferences
- The theory is neutral about substrate: the same definitions apply to an MLP, a
  transformer or (in principle) a brain recording, which is what makes it a candidate
  formalisation of multiple realisability for RQ5.
- The empirical programme is hypothesis-driven ("what-then-where"): a symbolic algorithm is
  proposed first and then searched for, which suits the symbolic camp's own practice of
  specifying algorithms before seeking their implementation.

#### Gaps
- No probabilistic version is used in the neural-network work; the JMLR paper treats
  deterministic models only. How graded faithfulness should be thresholded for a claim of
  "implementation" is left to the use case.

### KQ2. Limits: illusions, triviality, non-identifiability, multiple algorithms, heuristics

#### Takeaway
Every positive mechanistic claim inherits four weaknesses: the alignment map can do the
explanatory work (triviality), interventions can recruit pathways the model does not use
on natural inputs (illusions, parasite features), several algorithms and circuits can fit
equally well (non-identifiability, multiple algorithms), and the true mechanism may be a
mixture of heuristics rather than one algorithm.

#### Cited findings
- Illusion and reply [@makelov2024subspace; @wu2024reply] (finding 43); parasite
  features with linear maps [@sutter2026parasite] (finding 45).
- Non-linear representation dilemma, with the theorem's assumptions and empirical IIA on
  random networks [@sutter2025nonlinear] (finding 44); read as a triviality argument
  [@geiger2025causalb; @putnam1988representation; @chalmers1996rock] (finding 7).
- Non-identifiability [@meloux2025everything] (finding 46); Clock vs Pizza
  [@zhong2023clock]; competing group-theoretic accounts [@chughtai2023toy;
  @stander2024grokking] (findings 25–26).
- Bag of heuristics [@nikankin2025arithmetic] against a helix/Clock account
  [@kantamneni2025language] and parallel pathways with reusable lookup-table features
  [@lindsey2025biology] (finding 42).
- Further limits: simplification illusions [@friedman2024interpretability]; metric
  fragility [@zhang2024best; @miller2024transformer; @hase2023localization];
  intractability [@adolfi2025computational]; non-linear and multi-dimensional formats
  [@csordas2024recurrent; @engels2025language]; shortcuts that pass interventions
  [@zhang2026emergent] (findings 47–51).
- Seed corrections: Sutter et al. appeared at NeurIPS 2025 (Advances in Neural Information
  Processing Systems 38). Méloux et al. is ICLR 2025. Zhong et al. is NeurIPS 2023.
  Nikankin et al. is ICLR 2025. Makelov, Lange, Geiger and Nanda is ICLR 2024 (the arXiv
  version lists only Makelov, Lange and Nanda); the reply is an
  arXiv preprint (Wu, Geiger, Huang, Arora, Icard, Potts and Goodman 2024).

#### Inferences
- The dilemma is not a refutation of causal abstraction but a proof that the alignment
  class is part of the hypothesis: "N implements H" is only informative relative to a
  stated, independently motivated class of maps (identity, linear, bounded-complexity),
  just as a probe result is only informative relative to probe capacity
  [@hewitt2019designing].
- Non-identifiability and multiple algorithms bear on the symbolic camp's multiple
  realisability thesis in a double way: they confirm that one computational-level function
  has many algorithmic realisations [@liu2023transformers; @zhong2023clock], but they
  also mean that a single successful alignment does not show that *the* algorithm has been
  found.
- The arithmetic disagreement is the clearest case where the same models and task receive
  "one algorithm", "heuristic bag" and "mixed pathways" descriptions; the reusable
  lookup-table features in [@lindsey2025biology] sit between the two, as abstract
  operations applied in many contexts but combined non-algorithmically.

#### Gaps
- No published resolution of the Makelov–Wu dispute by an agreed test was found; the
  2026 "pernicious divergence" line of work is still preprint-only and was not used.
- Whether the Sutter et al. theorem's input-injectivity assumption holds for trained
  networks in practice is argued, not settled.

### KQ3. Compiled symbolic programs

#### Takeaway
Symbolic programs can be compiled exactly into transformer weights (RASP, Tracr, PSL) and
discrete programs can be read out of specially constrained trained transformers
(Transformer Programs); IIT does the same by training. These establish that transformer
hardware can implement discrete symbolic algorithms with known ground truth, and they are
the benchmark against which discovery methods are validated.

#### Cited findings
- RASP and its layer/head bounds [@weiss2021thinking]; Tracr [@lindner2023tracr];
  Transformer Programs [@friedman2023learning]; PSL and Turing-universality
  [@smolensky2025mechanisms]; IIT [@geiger2022inducing] (findings 11, 17–19, 21).
- Having a short RASP-L program is conjectured to predict length generalisation, a
  phenomenological rather than mechanistic claim [@zhou2024algorithms]
  [corrected by verifier] (finding 20).
- Synthetic circuits pass hypothesis tests that discovered circuits pass only partly
  [@shi2024hypothesis] (finding 22).
- Seed correction: Smolensky et al. is no longer only an arXiv preprint; it was published
  in the *Journal of Artificial Intelligence Research* 84 (2025), with authors Smolensky,
  Fernandez, Zhou, Opper, Davies and Gao.

#### Inferences
- Compilation is a computability result; it does not show that trained networks learn the
  compiled solution, a limit the PSL authors state themselves. It does, however, defeat
  any in-principle claim that the architecture cannot host discrete variable binding or
  production rules.
- Compiled models supply the missing ground truth for method validation (Tracr, synthetic
  circuits), the analogue of a calibrated instrument; neuroscience lacks this for brains
  [@jonas2017could].

#### Gaps
- Few studies test whether DAS-style discovery recovers the exact algorithm of a compiled
  model after it has been compressed or fine-tuned; such tests exist only partially
  (superposition in Tracr, synthetic circuits).

### KQ4. Discovered circuits and emergent symbolic mechanisms

#### Takeaway
Trained networks contain discrete, rule-like mechanisms that survive interventions:
Fourier circuits for modular addition, induction heads, the IOI circuit, binding IDs and
pointer-like lookbacks, a residual-stream addressable memory for variable dereferencing,
and symbol abstraction and symbolic induction heads that operate over relational
variables. The same literature shows that these mechanisms are approximate,
seed-dependent, sometimes mixed with heuristics and sometimes brittle out of distribution.

#### Cited findings
- Algorithmic tasks: [@nanda2023progress; @zhong2023clock; @chughtai2023toy;
  @stander2024grokking; @gross2024compact] (findings 24–27).
- Language models: [@olsson2022incontext; @elhage2021mathematical;
  @wang2023interpretability; @merullo2024circuit; @conmy2023automated; @hanna2023gpt2;
  @todd2024function] (findings 28–29, 37).
- Binding and variables: [@feng2024language; @dai2024representational;
  @prakash2024finetuning; @prakash2026language; @gurarieh2026mixing;
  @wu2025transformers] (findings 30–33).
- Abstract rule induction: [@yang2025emergent; @li2026drives; @assouel2025visual]
  (findings 34–36).
- Composition and hierarchy: [@mccoy2019rnns; @soulos2020discovering; @mccoy2026emergent;
  @lepori2023break; @lepori2024doors; @murty2023characterizing; @murty2023grokking;
  @brinkmann2024mechanistic; @wang2024grokking] (findings 38–40).
- World models: [@li2023emergent; @nanda2023emergent; @vafa2024evaluating] (finding 41).
- Seed corrections: McCoy, Linzen, Dunbar and Smolensky is ICLR 2019 (arXiv December
  2018). The Murty et al. 2023 seed is ambiguous; two papers are relevant: "Characterizing
  intrinsic compositionality in transformers with tree projections" (ICLR 2023) and
  "Grokking of hierarchical structure in vanilla transformers" (ACL 2023, short). Feng and
  Steinhardt is ICLR 2024; Yang et al. is ICML 2025 (PMLR 267); Wang et al. (IOI) is ICLR
  2023; Conmy et al. is NeurIPS 2023; Olsson et al. is a Transformer Circuits Thread
  report (arXiv 2209.11895), not peer reviewed.

#### Inferences
- Two of the charter's symbolic properties now have direct interventional evidence in
  trained transformers: operations over variables that are invariant to fillers (symbol
  abstraction heads read on disjoint token sets [@yang2025emergent]) and role–filler
  binding with pointer-like retrieval [@feng2024language; @wu2025transformers;
  @prakash2026language]. Hierarchical compositionality has weaker, mostly
  approximation-based evidence [@murty2023characterizing; @mccoy2026emergent].
- The binding results show the mechanism can be symbol-like in function (content-
  independent indices) while continuous in format (a subspace in which IDs differ by
  degree) and graded in reliability (positional binding degrades with list length
  [@gurarieh2026mixing]).

#### Gaps
- Independent replication of symbol abstraction heads by a group outside the original
  laboratory was not found; the from-scratch and vision–language extensions share an
  author [@li2026drives; @assouel2025visual].
- No study yet reports IIA for the full three-stage architecture of [@yang2025emergent]
  under a DAS-style alignment with generalisation tests; the evidence is patching-based
  causal mediation plus representational analyses.

### KQ5. Criteria: what licenses "this network implements this symbolic algorithm", and how causal abstraction formalises Marr's A-to-I relation

#### Takeaway
Causal abstraction formalises Marr's algorithmic-to-implementational relation as an
(approximate) exact transformation between a high-level causal model and the network
under an alignment map. Because unconstrained maps trivialise the relation, the claim
that continuous hardware *demonstrably* compiles a discrete symbolic circuit requires a
conjunction of conditions, none of which is sufficient alone.

#### Cited findings
- Marr link and IIA: [@geiger2025causala] (finding 4); implementation as abstraction and
  explanatory constraints from generalisation [@geiger2025causalb] (finding 6).
- Triviality without constraints [@sutter2025nonlinear] (finding 44).
- Generalisation tests: with disjoint train and test names, alignment maps failed on a
  randomly initialised model but not on the trained one [@sutter2025nonlinear]
  [corrected by verifier];
  disjoint-token decoding [@yang2025emergent]; simplification illusions out of
  distribution [@friedman2024interpretability]; "fair" generalisation splits for NLI
  [@geiger2019posing].
- Ground truth and proof: [@lindner2023tracr; @shi2024hypothesis; @gross2024compact].
- Developmental coincidence: mechanism emergence aligned with acquisition
  [@nanda2023progress; @olsson2022incontext; @wu2025transformers; @arora2024causalgym].

#### Inferences: a working list of criteria
The list below is this note's synthesis; each item is tied to the sources that motivate
it.
1. **Prior, discrete high-level model.** The symbolic algorithm, with its variables and
   their values, is specified before the search, and alternative algorithms are tested
   against it [@geiger2025causala; @meloux2025everything].
2. **Constrained, reported alignment class.** Identity or linear maps, or a map class
   whose complexity is bounded and justified, with random-initialisation and control-task
   baselines; an alignment that also succeeds on an untrained network is not evidence
   [@sutter2025nonlinear; @hewitt2019designing; @arora2024causalgym].
3. **High IIA under multi-variable and recursive interchange interventions**, not just
   behavioural accuracy [@geiger2025causala; @geiger2022inducing].
4. **Filler generalisation.** The alignment learned on one set of fillers transfers to
   disjoint fillers, lengths and distributions (the mechanistic counterpart of
   Marcus-style "outside the training space" tests; cross-reference 09)
   [@marcus2001algebraic; @sutter2025nonlinear; @yang2025emergent; @friedman2024interpretability].
5. **On-manifold checks.** Evidence that the intervened subspace is used on natural inputs,
   not a dormant or parasitic pathway [@makelov2024subspace; @sutter2026parasite].
6. **Ruling out mixtures.** Tests of whether one algorithm or a switching combination of
   heuristics accounts for the inputs [@nikankin2025arithmetic; @gurarieh2026mixing;
   @pislar2025combining].
7. **Convergence of methods.** Weights, activations, ablations and interventions agree; at
   the limit, a compact proof of behaviour from the mechanism [@nanda2023progress;
   @gross2024compact].
8. **Robustness across seeds and models**, or an account of the variation
   [@zhong2023clock; @chughtai2023toy; @stander2024grokking].
9. **Method validation on compiled ground truth** [@lindner2023tracr;
   @shi2024hypothesis].

On Marr: criterion 2 is where the A-to-I relation is fixed. Marr's own formulation left
the realisation relation informal; causal abstraction makes it a family of relations
indexed by the map class, and the dilemma shows the index cannot be dropped. Geiger,
Harding and Icard's proposal that admissible maps be those that support prediction on
unobserved inputs and under further learning makes generalisation (criterion 4) the
principled way to choose the index [@geiger2025causalb].

#### Gaps
- No source states a quantitative IIA threshold for "implements"; reported results range
  from near-perfect on toy models to partial on large models.
- The criteria have not been applied jointly to any single LLM mechanism in a published
  study.

### KQ6. What positive findings imply for the symbolic camp

#### Takeaway
Three readings coexist. The **vindication** reading: networks achieve abstract reasoning
only by building variables, binding and indirection, so symbols are necessary (Yang et
al.'s second reading; connectionism as a possible implementation of symbol manipulation,
as allowed by Fodor–Pylyshyn and Marcus [corrected by verifier]). The
**challenge** reading: such mechanisms emerge from training without being built in, which
weakens nativist claims that symbolic machinery must be innate (Yang et al.'s first
reading; Geiger et al. 2023; Lepori et al.; Li and Webb; Pavlick). A **deflationary**
reading: what emerges is approximate, mixed and brittle, so it is neither a full symbolic
system nor evidence against the need for one (content leakage, heuristic bags, shortcut
solutions, incoherent world models).

#### Cited findings
- Both readings in the primary source [@yang2025emergent] (finding 53).
- Implementational connectionism [@fodor1988connectionism; @marcus2001algebraic]
  (finding 54).
- Subsymbolic and neurocompositional positions and the systematicity reply
  [@smolensky1988proper; @smolensky1990tensor; @fodor1990connectionism;
  @smolensky2022neurocompositional; @mccoy2026emergent] (findings 39, 55).
- Challenge reading [@geiger2023relational; @lepori2023break; @pavlick2023symbols;
  @li2026drives] (findings 36, 56).
- Deflationary evidence [@yang2025emergent; @nikankin2025arithmetic;
  @liu2023transformers; @vafa2024evaluating; @zhang2026emergent; @gurarieh2026mixing]
  (findings 23, 32, 35, 41–42, 51).
- Pluralist LoT position [@quiltydunn2023best] (finding 57).

#### Inferences
- The vindication reading turns on a question about the algorithmic level, the challenge
  reading on a question about learning and innateness. They are compatible: the evidence
  can show that a symbolic algorithm is *needed and present* (vindicating the
  representational thesis) while showing that it was *acquired* in a given architecture
  (challenging a strong nativism about its origin). Topic 13 should keep the two theses
  apart.
- The "not built in" premise is weaker than it looks. Transformers supply discrete token
  slots, content-addressable key–query matching and a separation of keys from retrieved
  values, which Yang et al. themselves list as relevant built-in biases and which match the
  addressable, indirect memory that classical theorists require (cross-reference 08)
  [@yang2025emergent; @wu2025transformers]. The from-scratch MLP result [@li2026drives]
  is the strongest counter and is still a preprint.
- Scored against the six LoT properties [@quiltydunn2023best], current mechanistic
  evidence supports discrete-like constituents and role–filler independence (binding IDs,
  abstract variables), partly supports abstract content (variables decodable on disjoint
  tokens but with token leakage), and offers little on logical operators and inferential
  promiscuity.
- Mechanistic interventions offer, for the first time, a direct test of Fodor and
  McLaughlin's objection: if interchange interventions on a role or filler subspace
  change behaviour exactly as the symbolic model predicts, the constituent is causally
  efficacious in the interventionist sense, whether or not it is "tokened" as a separate
  physical part. Whether that sense satisfies the classical requirement is open (see
  Internal debates).

#### Gaps
- No published reply by Marcus, Fodor's successors or the LoT-revival authors addressing
  symbol abstraction heads or binding IDs in a peer-reviewed venue was found; the
  positions above are inferred from their earlier texts.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| geiger2025causala | Formal theory of causal abstraction with interventionals | Deterministic causal models; neural networks in general | Define exact, constructive, approximate and distributed abstraction; IIA | Unifies 10+ interpretability methods as abstraction analyses; explicitly targets Marr's algorithmic level | Gives a precise criterion for when continuous hardware implements a discrete algorithm | A/I | replicated (framework adopted across benchmarks) |
| geiger2021causal | Interchange interventions on NLI | BERT-based model and baseline on MQNLI | Swap aligned internal representations between inputs | BERT realises parts of a natural-logic tree causal model; baseline does not | A trained network can realise a compositional symbolic causal structure | A/I | single study |
| geiger2022inducing | Interchange intervention training | Networks on MNIST-PVR, ReaSCAN, MQNLI | Train to match counterfactual behaviour of a causal model | Zero loss guarantees abstraction; best results vs baselines | Symbolic causal structure can be induced into a network by training | A/I | single study |
| geiger2024finding | Distributed alignment search | MLPs on hierarchical equality; other tasks | Learn rotation aligning subspaces with variables | Finds distributed structure neuron-level search misses | Symbolic variables may be realised in non-basis-aligned subspaces | A/I | replicated (benchmarks: RAVEL, CausalGym, MIB) |
| wu2023interpretability | Boundless DAS | Alpaca 7B | Learned-boundary distributed interventions | Two Boolean variables; alignment robust across inputs and instructions | A large model implements a small discrete causal model for a numerical task | A/I | single study |
| weiss2021thinking | RASP language | Transformer encoders | Map attention/MLP to program primitives; train to mimic | Programs for histogram, sort, Dyck; layer/head bounds | Transformer computation has a symbolic programming abstraction | A/I | replicated (Tracr, Transformer Programs, RASP-L) |
| lindner2023tracr | Compiler from RASP to weights | Decoder-only transformers | Compile programs (frequency, sort, parenthesis) | Exact implementation by construction; ground truth for methods | Continuous weights can exactly implement discrete programs | A/I | replicated (used as ground truth in later work) |
| smolensky2025mechanisms | Production System Language compiled to transformers | Constructed transformers | Compile PSL programs for templatic generation | Fully interpretable by construction; Turing-universal | Symbol processing is computable in the architecture (not shown learnable) | A/I | single study |
| nanda2023progress | Reverse engineering grokked modular addition | One-layer transformers | Weight/activation analysis; Fourier ablations | Fourier/trigonometric "Clock" algorithm; three training phases | Exact algorithm discoverable in a trained network | A/I | replicated (Zhong et al. find Clock in some runs) |
| zhong2023clock | Algorithmic phase space of modular addition | Small transformers and MLPs | Vary hyperparameters, initialisation | Clock, Pizza, and mixtures | One function, several learned algorithms | A/I | single study |
| olsson2022incontext | Induction heads (non-peer-reviewed) | Attention-only and larger transformers | Ablation, phase-change timing | Heads coincide with in-context learning onset | A copy-by-variable rule implemented by attention circuits | A/I | replicated (widely used diagnostic; prefix-matching in Yang et al.) |
| wang2023interpretability | IOI circuit | GPT-2 small | Path patching, ablations | 26 heads in 7 classes; faithful, complete, minimal to a degree | Name-role assignment by a structured circuit | A/I | replicated (larger GPT-2; reuse in Merullo et al.) |
| feng2024language | Binding ID mechanism | Pythia and LLaMA families | Interventions swapping binding vectors | Additive binding IDs in a continuous subspace | Content-independent indices bind fillers to roles | A/I | replicated (Dai et al.; Prakash et al.), refined by Gur-Arieh et al. |
| gurarieh2026mixing | Binding with many entities | Nine LMs, ten tasks | Vary number of bound entities; causal modelling | Positional, lexical and reflexive mechanisms mixed; 95% agreement | Binding is a mixture, not a single symbolic index scheme | A/I | single study |
| wu2025transformers | Variable dereferencing in symbolic programs | Transformer trained from scratch | Causal interventions across training | Residual stream used as addressable memory after heuristic phase | Systematic variable binding can be learned without built-in binding operations | A/I | single study |
| yang2025emergent | Algebraic rule induction (ABA/ABB), analogies | 13 LLMs (GPT-2, Gemma-2, Qwen2.5, Llama-3.1) | Role-swap patching, RSA, ablations, decoding on disjoint tokens | Symbol abstraction, symbolic induction and retrieval heads | Abstract variables with indirection emerge; partly approximate | A/I | single study (extended by same group; challenged by a preprint) |
| mccoy2019rnns | Tensor product decomposition networks | RNN autoencoders; sentence encoders | Fit TPR approximations | Synthetic-task RNNs ≈ TPRs; natural sentence encoders ≈ bag of words | Learned vectors can implicitly realise role–filler structure, task-dependently | A/I | replicated (ROLE; 2026 LLM extension, preprint) |
| li2023emergent | Othello world model | GPT variant trained on legal moves | Probing and intervention on board state | Editable board-state representation | Structured state variables can emerge | A/I | replicated (linear version by Nanda et al.); Vafa et al.'s Myhill–Nerode metrics find the synthetic-data Othello model coherent and the championship-data model incoherent [corrected by verifier] |
| makelov2024subspace | Interpretability illusion | Toy model; GPT-2 small IOI; factual recall | Subspace activation patching | Effects via dormant parallel pathways | Successful interventions need not reveal the used variable | A/I | contested (reply by Wu et al.) |
| sutter2025nonlinear | Non-linear representation dilemma | MLPs; Pythia (random and trained) | Alignment maps of increasing complexity | Theorem: any network maps to any algorithm; near-perfect IIA on random models | Implementation claims are vacuous without a constrained map class | A/I | single study (formal result) |
| meloux2025everything | Identifiability of explanations | Small MLPs on Boolean functions | Exhaustive enumeration of circuits and alignments | Multiple circuits, interpretations, algorithms, subspaces | Uniqueness of the implemented algorithm is not guaranteed | A/I | single study |
| nikankin2025arithmetic | Arithmetic circuits at neuron level | Several LLMs | Circuit discovery, neuron classification, ablation | Unordered heuristic neurons explain most accuracy | Apparent arithmetic need not be a single symbolic algorithm | A/I | contested (helix/Clock account; parallel-pathway account) |
| geiger2023relational | Equality and hierarchical equality learning | Feed-forward and other non-symbolic networks | OOD tests with arbitrary and pretrained representations | Learn identity, ABA patterns, zero-shot hierarchical equality | Taken by authors to show symbolic abilities can emerge | C/A | single study |

## Challenges and responses

**1. Triviality (non-linear representation dilemma).** With unconstrained alignment maps,
any network that solves a task can, under five stated assumptions, be shown to implement
any algorithm for it (an existence proof); empirically, non-linear maps also aligned
randomly initialised networks, though for IOI not when training and test names were
disjoint [@sutter2025nonlinear] [corrected 2026-12-08, see addendum]. *Response from the
causal-abstraction side:* Geiger, Harding and Icard read this as a triviality argument
stronger than Putnam's, one that Chalmers-style causal and counterfactual requirements do
not block; rather than tightening the analysis
of implementation, they accept the minimal notion and argue that an implementation claim
is explanatory only under further constraints on the admissible maps, motivated by goals
such as prediction on unobserved inputs and under further learning [@geiger2025causalb;
@chalmers1996rock] [corrected by verifier]; the JMLR theory already treats the choice of translation as an
empirical hypothesis [@geiger2025causala]. *Assessment:* the response concedes that
linearity or another constraint is a substantive assumption, which Sutter et al. also
note can fail for real features [@csordas2024recurrent; @engels2025language].

**2. Interpretability illusions.** Subspace patching can work through dormant pathways
[@makelov2024subspace]; linear DAS can find parasite features [@sutter2026parasite].
*Response:* the illusion criterion would reject intuitive, correct explanations, and the
reported cases reflect training and evaluation choices [@wu2024reply]. The dispute is
unresolved.

**3. Non-identifiability and multiple algorithms.** Several algorithms and circuits fit
the same network [@meloux2025everything]; networks trained on the same task learn
different algorithms depending on hyperparameters and initialisation, sometimes several in
parallel [@zhong2023clock]; and independent analyses of networks trained on the same
group-composition problem reached conflicting algorithmic descriptions
[@stander2024grokking] [corrected by verifier].
*Response:* the identifiability authors themselves suggest that predictive and
manipulability standards may suffice for some purposes, with multi-criterion frameworks
for stronger claims [@meloux2025everything; @vilas2024position]; Pîslar et al. propose
explicit combinations of high-level models [@pislar2025combining].

**4. Heuristics rather than algorithms.** LLM arithmetic is explained by a bag of
heuristics [@nikankin2025arithmetic], and production models combine approximate and
exact pathways [@lindsey2025biology]. This challenges claims that LLMs compute arithmetic
symbolically; a competing analysis finds a helix-based Clock algorithm
[@kantamneni2025language]. *Symbolic-camp relevance:* both outcomes are compatible with
the symbolic thesis about human cognition; they bear on whether these particular networks
implement it.

**5. Challenges to the symbolic camp's nativism.** Emergent symbol abstraction heads
[@yang2025emergent], learned variable binding [@wu2025transformers], symbolic signatures
in MLPs trained from scratch (preprint) [@li2026drives], and non-symbolic networks that
learn equality relations [@geiger2023relational] are read as showing that symbolic
mechanisms need not be innate. *Responses:* (a) on the classical view a network that
learns to implement variables and binding has become a symbolic system at the algorithmic
level, which is implementational connectionism and is compatible with the LoT
[@fodor1988connectionism; @marcus2001algebraic]; (b) transformers already provide
slot-structured, content-addressable and indirect memory, which Yang et al. identify as
relevant built-in biases [@yang2025emergent]; (c) the emergent variables are approximate
[@yang2025emergent] and can be replaced by memorised-role shortcuts that still pass
standard interventions (preprint) [@zhang2026emergent]. No direct peer-reviewed reply from
the nativist side was found.

**6. Approximate symbols as the subsymbolic thesis revived.** Approximate abstraction
[@beckers2019approximate; @geiger2025causala] gives formal content to Smolensky's claim
that symbolic descriptions are approximate higher-level descriptions
[@smolensky1988proper], and LLM representations are reported to be closely approximated
by symbolic structures (preprint) [@mccoy2026emergent]. *Classical response:* Fodor and
McLaughlin's argument that approximated constituents are not causally efficacious
[@fodor1990connectionism]; the mechanistic programme can now test causal efficacy
directly by interventions, which neither side had in 1990.

**7. World models and coherence.** Emergent board-state representations
[@li2023emergent; @nanda2023emergent] do not by themselves show a coherent world model:
automaton-theoretic metrics find navigation and logic-puzzle models, and an Othello model
trained on championship games, far less coherent than standard diagnostics suggest,
although an Othello model trained on synthetic games passes them [@vafa2024evaluating]
[corrected by verifier]; and grokked composition fails out of distribution
[@wang2024grokking]. These support the symbolic camp's claim (topic 09) that local
symbol-like mechanisms do not amount to truth-preserving inference over a structured world
model.

**8. Methodological fragility.** Faithfulness metrics depend on ablation choices
[@miller2024transformer; @zhang2024best]; localisation does not predict editability
[@hase2023localization]; circuit discovery is often intractable
[@adolfi2025computational]; simplified proxies diverge out of distribution
[@friedman2024interpretability]. *Response:* benchmarks with ground truth and agreed
metrics [@mueller2025mib; @lindner2023tracr; @shi2024hypothesis] and formal proofs
[@gross2024compact].

## Internal debates

- **Does "learned" count as "symbolic"?** One side holds that whatever implements
  variables, binding and rules is a symbolic architecture, however it arose
  [@fodor1988connectionism; @marcus2001algebraic; @yang2025emergent, second reading]; the
  other holds that emergence from non-symbolic learning shows symbols are not a separate
  architectural primitive [@geiger2023relational; @lepori2023break; @pavlick2023symbols].
  Cross-reference 13 (concept nativism vs bootstrapping).
- **Exact vs approximate symbols.** Classical theory treats constituents as discrete and
  causally efficacious [@fodor1990connectionism]; the neurocompositional view treats
  continuous realisations of compositional structure as the right target
  [@smolensky2022neurocompositional; @mccoy2026emergent]; mechanistic data show partial
  abstraction with content leakage [@yang2025emergent]. Cross-reference 13 (analog vs
  discrete formats).
- **What fixes the implementation relation?** Causal-counterfactual structure alone
  (Chalmers-style) [@chalmers1996rock], causal abstraction plus explanatory constraints
  [@geiger2025causalb], or a mechanistic account that does not reduce computation to
  causal structure [@piccinini2015physical]. Sutter et al.'s result
  [@sutter2025nonlinear] presses the first option hardest.
- **Which level do activations belong to?** Treating activations as implementation
  [@geiger2025causala] versus treating their geometry as representational format
  [@davies2024cognitive; @engels2025language]. The answer affects whether "binding IDs
  form a continuous subspace" [@feng2024language] is an implementational detail or a
  claim about representational format (analog vs discrete; topic 13).
- **Addressable memory.** The finding that transformers use the residual stream as
  addressable memory for variable binding [@wu2025transformers] bears on the
  molecular-memory vs circuit-abstraction debate (topics 08 and 13): it shows a circuit
  realisation of addressable read/write memory in an artificial substrate, not in neurons.

## Open questions

- For a given network and task, does a linearly aligned high-level model with high IIA on
  training fillers keep high IIA on disjoint fillers, lengths and compositions? A
  pre-registered test across several published mechanisms (IOI, binding IDs, symbol
  abstraction heads) would settle how many claimed symbolic mechanisms generalise.
- Is there a principled complexity bound for alignment maps (for example a description-
  length penalty) under which random networks never reach high IIA but trained networks
  that solve a task do? A theorem or a systematic sweep could decide this.
- Do symbol abstraction heads exist in models from other groups' training runs and in
  other rule types (for example AAB, ABC), and do they pass on-manifold checks against
  parasite pathways? An independent replication with DAS and dormant-pathway controls
  would answer this.
- When training data hold token roles fixed, which training conditions make models read
  roles from relations rather than memorise them, and can a mechanistic test distinguish
  the two without behavioural OOD tests? The 2026 shortcut preprint gives a testable
  setup.
- Do the same three-stage mechanisms implement inferences with logical operators (for
  example negation, quantification) and support inferential promiscuity, the LoT
  properties for which mechanistic evidence is weakest? Interchange interventions on
  natural-logic tasks with modern LLMs would test this.
- Can causal abstraction be applied to neural recordings in animals performing a symbolic
  task (for example abstract rule learning) with the same criteria, so that the A-to-I
  evidence standard is common to minds and machines? A paired study with matched tasks
  would test whether the methods transfer.

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual item R63 of
`workflows/residuals_triage_2026-12-07.json`. One new work is recorded in
`bibliography/verification/12_mechanistic_causal_abstraction_p90.json`; the check of Yang
et al. (2025) is appended to its record in `_p4`. The entry adds detail to findings 34
and 53, KQ4 and criterion 1 of KQ5. It does not change them.

**R63 (check). Was the three-stage model of Yang et al. specified before the search for
the heads?**

- C1. *Outcome: prior, as reported; the claim of an explicit discrete model is
  confirmed.* The full text (arXiv v2, the extended version, and the PMLR PDF) states the
  three-stage architecture as a hypothesis before any result: "we describe a specific
  mechanistic hypothesis for how symbol-processing might be carried out in this model ...
  Our hypothesis consists of three stages". The first two stages are taken from earlier
  mechanisms, and the third (retrieval) is described as the inverse of the first, a form
  of indirection. The first stage comes from the relational cross-attention of the
  Abstractor, an architecture proposed before the study by authors including two of Yang
  et al.'s, which "disentangles relational information from object-level features"
  [@altabaa2024abstractors]. In Yang et al.'s version, value embeddings are hypothesised
  to be "invariant to the content of those tokens" and to encode only position within an
  example. The second stage comes from induction heads [@olsson2022incontext], and the
  binding assumption from binding IDs [@feng2024language]. The search for heads was
  designed from the hypothesis. Abstract context pairs bind the same final token to
  different variables, and token context pairs keep the rule and swap the tokens; together
  they give "a double dissociation" between variables and tokens. Heads were isolated at
  the positions where each hypothesised stage should act ("to isolate the hypothesized
  attention heads"; positions "chosen because they most directly targeted the hypothesized
  computations"). Attention patterns and representational-similarity matrices were
  predicted for each head type and then reported as confirmed. Which heads realise each
  stage was found empirically: head-level mediation scores were thresholded by
  permutation tests. [Marr:A/I] [Evidence:computational] [@yang2025emergent]
- C2. *Limits of "prior".* The paper reports no preregistration and does not say in what
  order the exploratory work was done, so "prior" here means prior in design and in the
  report. The model is given in words and a schematic (two abstract variables, three
  operations), not as a formal high-level causal model with value sets and an alignment
  map; no IIA under an alignment search is reported (see KQ4 *Gaps*). One detail of the
  second stage was left open and settled by an added test. For the keys and queries of
  symbolic induction heads, an encoding of the previous abstract variable and an encoding
  of position within the example were dissociated with length-4 rules (AABA, ABCB,
  ABCC). Position fitted better (representational-similarity correlations: queries 0.63
  vs 0.33, keys 0.73 vs 0.29), which the authors take to allow induction beyond bigram
  statistics. The length-4 rules were used only for this test; they do not extend the
  mediation results to other rule types (see *Open questions*). [Marr:A/I]
  [Evidence:computational] [@yang2025emergent]
- C3. *Rivals.* Rivals within the same family of mechanisms were tested. Mediation
  separated abstract variables from tokens. Symbolic induction heads were set against
  standard induction heads: prefix-matching and mediation scores correlated at r = 0.11,
  so the two are "disjoint sets of attention heads". Function-vector heads turned out to
  be "essentially the same set" (r = 0.86), so they coincide rather than compete
  [@yang2025emergent; @olsson2022incontext; @todd2024function]. No non-symbolic rival
  algorithm (memorised token roles, positional heuristics, a heuristic mixture) was
  specified or tested. The authors leave open "the extent to which language models
  precisely implement symbolic processes, as opposed to merely approximating these
  processes". The memorised-role rival was later formalised in a preprint. It showed
  that a small transformer trained from scratch could switch to memorised roles while
  standard interventions still succeeded. Pretrained Gemma 2 and Llama 3.1 kept reading
  the pattern after fine-tuning with fixed roles (preprint) [@zhang2026emergent].
  [Marr:A/I] [Evidence:computational]
- C4. *Bearing on criterion 1 of KQ5.* The modular-addition circuit was reverse-engineered
  and meets the requirement of a prior high-level model only after the fact
  [@nanda2023progress; @zhong2023clock]. The symbol abstraction head model, by contrast,
  was specified before the head search, as reported. Its operations are defined over
  variables for arbitrary tokens and bind fillers to roles, so on the authors' report it
  meets the "prior" and "discrete, symbolic" parts of criterion 1. The rivals part is met
  only for alternatives within the same family of mechanisms and stays open for
  non-symbolic shortcuts [@yang2025emergent; @zhang2026emergent]. [Marr:A/I] Linking
  inference: specifying a model in advance protects against fitting a model to whatever
  the components turn out to do. It does not show that the model is the only one the
  interventions support, which is what testing rivals adds.

### Round 2

Pass p91 (LLM-assisted), round 2 of the honesty and verification pass, covering item S05
of `workflows/residuals2_triage_2026-12-07.json`. One new work is recorded in
`bibliography/verification/12_mechanistic_causal_abstraction_p91.json`. The entry adds
detail to finding 34, the KQ4 *Gaps* and the *Open questions*. It does not change them.

**S05 (source). Is Al-Saeedi and Härmä (2025) an independent report of symbol abstraction
heads?**

- S05.1 *The work.* Al-Saeedi and Härmä (Maastricht University) published "Emergence of
  symbolic abstraction heads for in-context learning in large language models" in the
  proceedings of the Bridging Neurons and Symbols workshop held at COLING 2025 on
  20 January 2025 (pages 86–96; ACL Anthology 2025.neusymbridge-1.9; no DOI). It is a
  workshop paper; the review procedure of this edition was not documented on the pages
  consulted. Despite the title, the models are not pretrained language models. They are
  transformers with one, two or three layers (hidden size 128, absolute positional
  embeddings) trained from scratch on digit sequences. Each sequence holds four
  instantiations of one length-8 template over three variables (for example ABCABCAB
  written as 12312312), and testing uses held-out templates (20% of 1,806) written in the
  same digits. Two- and three-layer models learned to complete new templates in context.
  Three-layer runs scored perfectly (three of five) or about 98% (two) on the final token;
  two-layer runs scored perfectly (two), 96–98% (two) or at most 60% (one); one-layer
  models failed. [Marr:C] [Evidence:computational] [@alsaeedi2025emergence]
- S05.2 *The "abstraction head" and its method limits.* The authors identify the head
  from attention maps. Positions in the second to fourth instantiations attend to "the
  corresponding next position in the first instantiation", and the authors liken this to
  an induction head operating "at a more abstract level". The evidence is visualised
  attention for selected heads in individual runs, plus accuracy and training loss. No
  ablation, activation patching, causal mediation, decoding, representational-similarity
  analysis or statistical test is reported, so the paper shows neither that the head is
  needed nor what it encodes. In a second experiment, with the variables listed before the
  instantiations, "some models were able to solve this task without developing similar
  abstraction heads". The test digits are the training digits, so there is no
  disjoint-token test. An attention map aimed at a template position does not by itself
  show an abstract variable code: the token attended to is the first instantiation's
  filler, and how the model maps it onto the current instantiation's filler was not
  analysed (note's inference). The authors' own limits are "very simplified experiments
  based on sequences of numbers" in "small transformer models with only 1-3 layers", and
  the mechanism may not be primary "in reasoning tasks based on human language".
  [Marr:A/I] [Evidence:computational] [@alsaeedi2025emergence] Linking inference: the
  authors read an implementational observation (where one component attends) as an
  algorithmic step (template matching), without an intervention to license the step
  (criteria 3, 4 and 7 of KQ5 are not met).
- S05.3 *Relation to Yang et al.* The two papers share no authors, so this is a different
  group. It predates Yang et al. rather than replicating them: the workshop met before
  their first arXiv version (27 February 2025), whose reference list does not include it.
  Their extended arXiv version and ICML paper cite it among "complementary work" on "how
  structured mechanisms emerge in smaller models trained on synthetic tasks"
  [@yang2025emergent]. It does not test their three-stage mechanism. The models differ
  (small and trained from scratch, against 13 pretrained open models), and so do the task
  (length-8 digit templates, against ABA/ABB with arbitrary tokens) and the evidence
  (attention maps, against causal mediation, ablations, representational similarity and
  disjoint-token decoding). By its description, the "abstraction head" attends across
  instantiations to the same template position. That resembles what Yang et al. report
  for the queries and keys of their symbolic induction heads (position within the example;
  Addendum C2) more than their symbol abstraction heads, which abstract over relations
  between tokens within an example. Neither paper tests the correspondence (note's
  inference). [Marr:A/I] [@alsaeedi2025emergence; @yang2025emergent]
- S05.4 *Outcome: the replication statement stands, with a qualification.* No replication
  of symbol abstraction heads outside the original laboratory has been found, and "single
  study, one laboratory" remains accurate for the Yang et al. evidence. The Al-Saeedi and
  Härmä paper is an earlier, independent and weaker report of a related, similarly named
  attention head, in two- and three-layer transformers trained from scratch on digit
  templates and identified without causal tests [@alsaeedi2025emergence]. Under charter
  §4.2, a statement that no other group has reported such heads would be incomplete;
  statements that the Yang et al. mechanism has not been replicated are accurate. The
  paper is weak convergent evidence that template-matching attention heads can emerge in
  small transformers trained on abstract patterns. It does not bear on whether pretrained
  models implement filler-invariant variables. [Marr:A/I] Emergent heads of this kind
  bear on the nativism challenge (*Challenges and responses*, item 5). The camp's general
  response there applies: a network that learns variables has become a symbolic system at
  the algorithmic level [@fodor1988connectionism; @marcus2001algebraic]. No reply to this
  paper was found. The open question on heads "in models from other groups' training runs"
  stays open; an independent test would still need the interventions listed there.

## Addendum: editorial sync (2026-12-08)

LLM-assisted factual correction carried over from the 2026-12-08 editorial pass (item E01),
which checked the sutter2025nonlinear record against arXiv 2507.08802 v2 (Theorem 1 and
App. F, five assumptions, the fifth that the network solves the task; Sec. 7, an existence
proof with no guarantee of learnability or generalisation; App. I.2.3 and Fig. 12, no
alignment found for the randomly initialised Pythia-410m with disjoint names, while the
trained model aligned, perfectly with non-linear maps and reasonably with linear ones).
*Challenges and responses*, item 1, first sentence, said that "any network can be shown to
implement any algorithm, including untrained networks", which joined the theorem (which
assumes a network that solves the task) to the empirical random-network result. It now
states the assumption, the existence-proof status and the disjoint-names limit. The
response and assessment that follow are unchanged. [Marr:A/I]

## Sources

- [@adolfi2025computational] Adolfi, F., Vilas, M. G., & Wareham, T. (2025). The computational complexity of circuit discovery for inner interpretability. *International Conference on Learning Representations (ICLR 2025)*. https://doi.org/10.48550/arXiv.2410.08025 — verified
- [@alsaeedi2025emergence] Al-Saeedi, A., & Härmä, A. (2025). Emergence of symbolic abstraction heads for in-context learning in large language models. In *Proceedings of Bridging Neurons and Symbols for Natural Language Processing and Knowledge Graphs Reasoning, COLING 2025 workshop* (pp. 86–96). ELRA and ICCL. https://aclanthology.org/2025.neusymbridge-1.9/ (no DOI; workshop paper) — verified
- [@altabaa2024abstractors] Altabaa, A., Webb, T. W., Cohen, J. D., & Lafferty, J. (2024). Abstractors and relational cross-attention: An inductive bias for explicit relational reasoning in transformers. *International Conference on Learning Representations (ICLR 2024)*, 24597–24613. https://doi.org/10.48550/arXiv.2304.00195 — verified
- [@arora2024causalgym] Arora, A., Jurafsky, D., & Potts, C. (2024). CausalGym: Benchmarking causal interpretability methods on linguistic tasks. *Proceedings of the 62nd Annual Meeting of the ACL (Volume 1: Long Papers)*, 14638–14663. https://doi.org/10.18653/v1/2024.acl-long.785 — verified
- [@assouel2025visual] Assouel, R., Campbell, D., Bengio, Y., & Webb, T. (2026). Visual symbolic mechanisms: Emergent symbol processing in vision language models. *International Conference on Learning Representations (ICLR 2026)*. https://openreview.net/forum?id=3RQ863cRbx (arXiv:2506.15871, 2025) — corrected (was listed as a 2025 arXiv preprint; published at ICLR 2026)
- [@beckers2019abstracting] Beckers, S., & Halpern, J. Y. (2019). Abstracting causal models. *Proceedings of the AAAI Conference on Artificial Intelligence*, 33(01), 2678–2685. https://doi.org/10.1609/aaai.v33i01.33012678 — verified
- [@beckers2019approximate] Beckers, S., Eberhardt, F., & Halpern, J. Y. (2019). Approximate causal abstractions. *Proceedings of the 35th Conference on Uncertainty in Artificial Intelligence (UAI 2019)*, PMLR 115 (published 2020). arXiv:1906.11583. — verified
- [@beckmann2025mechanistic] Beckmann, P., & Queloz, M. (2026). Mechanistic indicators of understanding in large language models. *Philosophical Studies*, 183(6), 1747–1792. https://doi.org/10.1007/s11098-026-02513-1 (arXiv:2507.08017, 2025) — corrected (was listed as a 2025 arXiv preprint; published in *Philosophical Studies* 2026)
- [@belinkov2022probing] Belinkov, Y. (2022). Probing classifiers: Promises, shortcomings, and advances. *Computational Linguistics*, 48(1), 207–219. https://doi.org/10.1162/coli_a_00422 — verified
- [@boguraev2025causal] Boguraev, S., Potts, C., & Mahowald, K. (2025). Causal interventions reveal shared structure across English filler–gap constructions. *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing*, 25032–25053. https://doi.org/10.18653/v1/2025.emnlp-main.1271 — verified
- [@brinkmann2024mechanistic] Brinkmann, J., Sheshadri, A., Levoso, V., Swoboda, P., & Bartelt, C. (2024). A mechanistic analysis of a transformer trained on a symbolic multi-step reasoning task. *Findings of the Association for Computational Linguistics: ACL 2024*. https://doi.org/10.18653/v1/2024.findings-acl.242 — verified
- [@chalmers1996rock] Chalmers, D. J. (1996). Does a rock implement every finite-state automaton? *Synthese*, 108(3), 309–333. https://doi.org/10.1007/BF00413692 — verified
- [@chan2022causal] Chan, L., Garriga-Alonso, A., Goldowsky-Dill, N., Greenblatt, R., Nitishinskaya, J., Radhakrishnan, A., Shlegeris, B., & Thomas, N. (2022). Causal scrubbing: A method for rigorously testing interpretability hypotheses. AI Alignment Forum. https://www.alignmentforum.org/posts/JvZhhzycHu2Yd57RN/causal-scrubbing-a-method-for-rigorously-testing **Non-peer-reviewed.** — verified
- [@chughtai2023toy] Chughtai, B., Chan, L., & Nanda, N. (2023). A toy model of universality: Reverse engineering how networks learn group operations. *Proceedings of the 40th International Conference on Machine Learning (ICML 2023)*, PMLR 202. https://doi.org/10.48550/arXiv.2302.03025 — verified
- [@conmy2023automated] Conmy, A., Mavor-Parker, A. N., Lynch, A., Heimersheim, S., & Garriga-Alonso, A. (2023). Towards automated circuit discovery for mechanistic interpretability. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*. https://doi.org/10.52202/075280-0719 — verified
- [@csordas2024recurrent] Csordás, R., Potts, C., Manning, C. D., & Geiger, A. (2024). Recurrent neural networks learn to store and generate sequences using non-linear representations. *Proceedings of the 7th BlackboxNLP Workshop*, 248–262. https://doi.org/10.18653/v1/2024.blackboxnlp-1.17 — verified
- [@dai2024representational] Dai, Q., Heinzerling, B., & Inui, K. (2024). Representational analysis of binding in language models. *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing*, 17468–17493. https://doi.org/10.18653/v1/2024.emnlp-main.967 — verified
- [@davies2024cognitive] Davies, A., & Khakzar, A. (2024). The cognitive revolution in interpretability: From explaining behavior to interpreting representations and algorithms. arXiv:2408.05859. **Preprint.** — verified
- [@elazar2021amnesic] Elazar, Y., Ravfogel, S., Jacovi, A., & Goldberg, Y. (2021). Amnesic probing: Behavioral explanation with amnesic counterfactuals. *Transactions of the Association for Computational Linguistics*, 9, 160–175. https://doi.org/10.1162/tacl_a_00359 — verified
- [@elhage2021mathematical] Elhage, N., Nanda, N., Olsson, C., Henighan, T., Joseph, N., Mann, B., Askell, A., et al. (2021). A mathematical framework for transformer circuits. *Transformer Circuits Thread*. https://transformer-circuits.pub/2021/framework/index.html **Non-peer-reviewed.** — verified
- [@engels2025language] Engels, J., Michaud, E. J., Liao, I., Gurnee, W., & Tegmark, M. (2025). Not all language model features are one-dimensionally linear. *International Conference on Learning Representations (ICLR 2025)*. https://doi.org/10.48550/arXiv.2405.14860 — verified
- [@feng2024language] Feng, J., & Steinhardt, J. (2024). How do language models bind entities in context? *International Conference on Learning Representations (ICLR 2024)*. https://doi.org/10.48550/arXiv.2310.17191 — verified
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. *Cognition*, 28(1–2), 3–71. https://doi.org/10.1016/0010-0277(88)90031-5 — verified
- [@fodor1990connectionism] Fodor, J. A., & McLaughlin, B. P. (1990). Connectionism and the problem of systematicity: Why Smolensky's solution doesn't work. *Cognition*, 35(2), 183–204. https://doi.org/10.1016/0010-0277(90)90014-B — verified
- [@friedman2023learning] Friedman, D., Wettig, A., & Chen, D. (2023). Learning transformer programs. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*. https://doi.org/10.52202/075280-2131 — verified
- [@friedman2024interpretability] Friedman, D., Lampinen, A. K., Dixon, L., Chen, D., & Ghandeharioun, A. (2024). Interpretability illusions in the generalization of simplified models. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235. https://doi.org/10.48550/arXiv.2312.03656 — verified
- [@geiger2019posing] Geiger, A., Cases, I., Karttunen, L., & Potts, C. (2019). Posing fair generalization tasks for natural language inference. *Proceedings of EMNLP-IJCNLP 2019*. https://doi.org/10.18653/v1/D19-1456 — verified
- [@geiger2020neural] Geiger, A., Richardson, K., & Potts, C. (2020). Neural natural language inference models partially embed theories of lexical entailment and negation. *Proceedings of the Third BlackboxNLP Workshop*, 163–173. https://doi.org/10.18653/v1/2020.blackboxnlp-1.16 — verified
- [@geiger2021causal] Geiger, A., Lu, H., Icard, T., & Potts, C. (2021). Causal abstractions of neural networks. *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*. https://doi.org/10.48550/arXiv.2106.02997 — verified
- [@geiger2022inducing] Geiger, A., Wu, Z., Lu, H., Rozner, J., Kreiss, E., Icard, T., Goodman, N. D., & Potts, C. (2022). Inducing causal structure for interpretable neural networks. *Proceedings of the 39th International Conference on Machine Learning (ICML 2022)*, PMLR 162. https://doi.org/10.48550/arXiv.2112.00826 — verified
- [@geiger2023relational] Geiger, A., Carstensen, A., Frank, M. C., & Potts, C. (2023). Relational reasoning and generalization using nonsymbolic neural networks. *Psychological Review*, 130(2), 308–333. https://doi.org/10.1037/rev0000371 — verified
- [@geiger2024finding] Geiger, A., Wu, Z., Potts, C., Icard, T., & Goodman, N. D. (2024). Finding alignments between interpretable causal variables and distributed neural representations. *Proceedings of the 3rd Conference on Causal Learning and Reasoning (CLeaR 2024)*, PMLR 236, 160–187. https://doi.org/10.48550/arXiv.2303.02536 — verified
- [@geiger2025causala] Geiger, A., Ibeling, D., Zur, A., Chaudhary, M., Chauhan, S., Huang, J., Arora, A., Wu, Z., Goodman, N., Potts, C., & Icard, T. (2025). Causal abstraction: A theoretical foundation for mechanistic interpretability. *Journal of Machine Learning Research*, 26(83), 1–64. https://jmlr.org/papers/v26/23-0058.html (arXiv:2301.04709) — verified
- [@geiger2025causalb] Geiger, A., Harding, J., & Icard, T. (2026). How causal abstraction underpins computational explanation. *Philosophy and the Mind Sciences*, 7(1). https://doi.org/10.33735/phimisci.2026.12325 (arXiv:2508.11214, 2025) — corrected (was listed as a 2025 arXiv preprint stated to appear; published in *Philosophy and the Mind Sciences* 2026)
- [@gross2024compact] Gross, J., Agrawal, R., Kwa, T., Ong, E., Yip, C. H., Gibson, A., Noubir, S., & Chan, L. (2024). Compact proofs of model performance via mechanistic interpretability. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*. https://doi.org/10.52202/079017-2523 — verified
- [@gurarieh2026mixing] Gur-Arieh, Y., Geva, M., & Geiger, A. (2026). Mixing mechanisms: How language models retrieve bound entities in-context. *International Conference on Learning Representations (ICLR 2026)*. https://doi.org/10.48550/arXiv.2510.06182 — verified
- [@hanna2023gpt2] Hanna, M., Liu, O., & Variengien, A. (2023). How does GPT-2 compute greater-than?: Interpreting mathematical abilities in a pre-trained language model. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*. https://doi.org/10.52202/075280-3322 — verified
- [@hase2023localization] Hase, P., Bansal, M., Kim, B., & Ghandeharioun, A. (2023). Does localization inform editing? Surprising differences in causality-based localization vs. knowledge editing in language models. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*. https://doi.org/10.52202/075280-0774 — verified
- [@hewitt2019designing] Hewitt, J., & Liang, P. (2019). Designing and interpreting probes with control tasks. *Proceedings of EMNLP-IJCNLP 2019*. https://doi.org/10.18653/v1/D19-1275 — verified
- [@huang2024ravel] Huang, J., Wu, Z., Potts, C., Geva, M., & Geiger, A. (2024). RAVEL: Evaluating interpretability methods on disentangling language model representations. *Proceedings of the 62nd Annual Meeting of the ACL (Volume 1: Long Papers)*. https://doi.org/10.18653/v1/2024.acl-long.470 — verified
- [@jonas2017could] Jonas, E., & Kording, K. P. (2017). Could a neuroscientist understand a microprocessor? *PLoS Computational Biology*, 13(1), e1005268. https://doi.org/10.1371/journal.pcbi.1005268 — verified
- [@kantamneni2025language] Kantamneni, S., & Tegmark, M. (2025). Language models use trigonometry to do addition. arXiv:2502.00873. **Preprint.** — verified
- [@kastner2024explaining] Kästner, L., & Crook, B. (2024). Explaining AI through mechanistic interpretability. *European Journal for Philosophy of Science*, 14. https://doi.org/10.1007/s13194-024-00614-4 — verified
- [@lepori2023break] Lepori, M. A., Serre, T., & Pavlick, E. (2023). Break it down: Evidence for structural compositionality in neural networks. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*. https://doi.org/10.52202/075280-1848 — verified
- [@lepori2024doors] Lepori, M. A., Tartaglini, A. R., Vong, W. K., Serre, T., Lake, B. M., & Pavlick, E. (2024). Beyond the doors of perception: Vision transformers represent relations between objects. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*. https://doi.org/10.52202/079017-4180 — verified
- [@li2023emergent] Li, K., Hopkins, A. K., Bau, D., Viégas, F., Pfister, H., & Wattenberg, M. (2023). Emergent world representations: Exploring a sequence model trained on a synthetic task. *International Conference on Learning Representations (ICLR 2023)*. https://doi.org/10.48550/arXiv.2210.13382 — verified
- [@li2026drives] Li, M. Z., & Webb, T. (2026). What drives the emergence of symbolic mechanisms in large language models? arXiv:2611.13270 (comment: to appear at NeurIPS 2026). **Preprint.** — verified
- [@lindner2023tracr] Lindner, D., Kramár, J., Farquhar, S., Rahtz, M., McGrath, T., & Mikulik, V. (2023). Tracr: Compiled transformers as a laboratory for interpretability. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*. https://doi.org/10.52202/075280-1649 — verified
- [@lindsey2025biology] Lindsey, J., Gurnee, W., Ameisen, E., et al. (2025). On the biology of a large language model. *Transformer Circuits Thread*. https://transformer-circuits.pub/2025/attribution-graphs/biology.html **Non-peer-reviewed.** — verified
- [@liu2023transformers] Liu, B., Ash, J. T., Goel, S., Krishnamurthy, A., & Zhang, C. (2023). Transformers learn shortcuts to automata. *International Conference on Learning Representations (ICLR 2023)*. https://doi.org/10.48550/arXiv.2210.10749 — verified
- [@lovering2022unit] Lovering, C., & Pavlick, E. (2022). Unit testing for concepts in neural networks. *Transactions of the Association for Computational Linguistics*, 10. https://doi.org/10.1162/tacl_a_00514 — verified
- [@makelov2024subspace] Makelov, A., Lange, G., Geiger, A., & Nanda, N. (2024). Is this the subspace you are looking for? An interpretability illusion for subspace activation patching. *International Conference on Learning Representations (ICLR 2024)*. https://openreview.net/forum?id=Ebt7JgMHv1 (arXiv:2311.17030, 2023) — corrected (author list: the ICLR 2024 version adds Atticus Geiger; the arXiv version lists three authors)
- [@marcus2001algebraic] Marcus, G. F. (2001). *The algebraic mind: Integrating connectionism and cognitive science*. MIT Press. — verified
- [@massidda2023causal] Massidda, R., Geiger, A., Icard, T., & Bacciu, D. (2023). Causal abstraction with soft interventions. *Proceedings of the 2nd Conference on Causal Learning and Reasoning (CLeaR 2023)*, PMLR 213, 68–87. https://doi.org/10.48550/arXiv.2211.12270 — verified
- [@mccoy2019rnns] McCoy, R. T., Linzen, T., Dunbar, E., & Smolensky, P. (2019). RNNs implicitly implement tensor-product representations. *International Conference on Learning Representations (ICLR 2019)*. https://doi.org/10.48550/arXiv.1812.08718 — verified
- [@mccoy2026emergent] McCoy, R. T., Soulos, P., Linzen, T., & Smolensky, P. (2026). The emergent symbolic structure of artificial neural networks. arXiv:2608.29530. **Preprint.** — verified
- [@meloux2025everything] Méloux, M., Maniu, S., Portet, F., & Peyrard, M. (2025). Everything, everywhere, all at once: Is mechanistic interpretability identifiable? *International Conference on Learning Representations (ICLR 2025)*. https://doi.org/10.48550/arXiv.2502.20914 — verified
- [@meng2022locating] Meng, K., Bau, D., Andonian, A., & Belinkov, Y. (2022). Locating and editing factual associations in GPT. *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*. https://doi.org/10.52202/068431-1262 — verified
- [@merullo2024circuit] Merullo, J., Eickhoff, C., & Pavlick, E. (2024). Circuit component reuse across tasks in transformer language models. *International Conference on Learning Representations (ICLR 2024)*. https://doi.org/10.48550/arXiv.2310.08744 — verified
- [@miller2024transformer] Miller, J., Chughtai, B., & Saunders, W. (2024). Transformer circuit evaluation metrics are not robust. *First Conference on Language Modeling (COLM 2024)*. https://openreview.net/forum?id=zSf8PJyQb2 (arXiv:2407.08734, titled "Transformer circuit faithfulness metrics are not robust") — corrected (was listed as a preprint with venue not confirmed; peer-reviewed at COLM 2024, where the title reads "evaluation metrics")
- [@milliere2024philosophical] Millière, R., & Buckner, C. (2024). A philosophical introduction to language models, Part II: The way forward. arXiv:2405.03207. **Preprint.** — verified
- [@mueller2025mib] Mueller, A., Geiger, A., Wiegreffe, S., Arad, D., Arcuschin, I., Belfki, A., Chan, Y. S., Fiotto-Kaufman, J., et al. (2025). MIB: A mechanistic interpretability benchmark. *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, PMLR 267. https://doi.org/10.48550/arXiv.2504.13151 — verified
- [@mueller2026quest] Mueller, A., Brinkmann, J., Li, M., Marks, S., Pal, K., Prakash, N., Rager, C., Sankaranarayanan, A., Sharma, A. S., Sun, J., Todd, E., Bau, D., & Belinkov, Y. (2026). The quest for the right mediator: Surveying mechanistic interpretability for NLP through the lens of causal mediation analysis. *Computational Linguistics*, 52(1), 331–378. https://doi.org/10.1162/coli.a.572 — verified
- [@murty2023characterizing] Murty, S., Sharma, P., Andreas, J., & Manning, C. D. (2023). Characterizing intrinsic compositionality in transformers with tree projections. *International Conference on Learning Representations (ICLR 2023)*. https://doi.org/10.48550/arXiv.2211.01288 — verified
- [@murty2023grokking] Murty, S., Sharma, P., Andreas, J., & Manning, C. D. (2023). Grokking of hierarchical structure in vanilla transformers. *Proceedings of the 61st Annual Meeting of the ACL (Volume 2: Short Papers)*. https://doi.org/10.18653/v1/2023.acl-short.38 — verified
- [@nanda2023emergent] Nanda, N., Lee, A., & Wattenberg, M. (2023). Emergent linear representations in world models of self-supervised sequence models. *Proceedings of the 6th BlackboxNLP Workshop*. https://doi.org/10.18653/v1/2023.blackboxnlp-1.2 — verified
- [@nanda2023progress] Nanda, N., Chan, L., Lieberum, T., Smith, J., & Steinhardt, J. (2023). Progress measures for grokking via mechanistic interpretability. *International Conference on Learning Representations (ICLR 2023)*. https://doi.org/10.48550/arXiv.2301.05217 — verified
- [@nikankin2025arithmetic] Nikankin, Y., Reusch, A., Mueller, A., & Belinkov, Y. (2025). Arithmetic without algorithms: Language models solve math with a bag of heuristics. *International Conference on Learning Representations (ICLR 2025)*. https://doi.org/10.48550/arXiv.2410.21272 — verified
- [@olsson2022incontext] Olsson, C., Elhage, N., Nanda, N., Joseph, N., DasSarma, N., Henighan, T., Mann, B., Askell, A., et al. (2022). In-context learning and induction heads. *Transformer Circuits Thread*; arXiv:2209.11895. **Non-peer-reviewed.** — verified
- [@pavlick2023symbols] Pavlick, E. (2023). Symbols and grounding in large language models. *Philosophical Transactions of the Royal Society A*, 381(2251), 20220041. https://doi.org/10.1098/rsta.2022.0041 — verified
- [@piccinini2015physical] Piccinini, G. (2015). *Physical computation: A mechanistic account*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199658855.001.0001 — verified
- [@pislar2025combining] Pîslar, T.-M., Magliacane, S., & Geiger, A. (2025). Combining causal models for more accurate abstractions of neural networks. *Proceedings of the 4th Conference on Causal Learning and Reasoning (CLeaR 2025)*, PMLR 275, 114–138. https://doi.org/10.48550/arXiv.2503.11429 — verified
- [@prakash2024finetuning] Prakash, N., Rott Shaham, T., Haklay, T., Belinkov, Y., & Bau, D. (2024). Fine-tuning enhances existing mechanisms: A case study on entity tracking. *International Conference on Learning Representations (ICLR 2024)*. https://doi.org/10.48550/arXiv.2402.14811 — verified
- [@prakash2026language] Prakash, N., Shapira, N., Sharma, A. S., Riedl, C., Belinkov, Y., Rott Shaham, T., Bau, D., & Geiger, A. (2026). Language models use lookbacks to track beliefs. *International Conference on Learning Representations (ICLR 2026)*. https://doi.org/10.48550/arXiv.2505.14685 — verified
- [@putnam1988representation] Putnam, H. (1988). *Representation and reality*. MIT Press. — verified
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. *Behavioral and Brain Sciences*, 46, e261 (online 2022). https://doi.org/10.1017/S0140525X22002849 — verified
- [@rischel2021compositional] Rischel, E. F., & Weichwald, S. (2021). Compositional abstraction error and a category of causal models. *Proceedings of the 37th Conference on Uncertainty in Artificial Intelligence (UAI 2021)*, PMLR 161. https://doi.org/10.48550/arXiv.2103.15758 — verified
- [@rubenstein2017causal] Rubenstein, P. K., Weichwald, S., Bongers, S., Mooij, J. M., Janzing, D., Grosse-Wentrup, M., & Schölkopf, B. (2017). Causal consistency of structural equation models. *Proceedings of the 33rd Conference on Uncertainty in Artificial Intelligence (UAI 2017)*, 808–817. http://auai.org/uai2017/proceedings/papers/11.pdf (arXiv:1707.00819) — verified
- [@sharkey2025open] Sharkey, L., Chughtai, B., Batson, J., Lindsey, J., Wu, J., Bushnaq, L., Goldowsky-Dill, N., Heimersheim, S., et al. (2025). Open problems in mechanistic interpretability. *Transactions on Machine Learning Research* (Survey Certification). https://openreview.net/forum?id=91H76m9Z94 (arXiv:2501.16496) — verified
- [@shi2024hypothesis] Shi, C., Beltran-Velez, N., Nazaret, A., Zheng, C., Garriga-Alonso, A., Jesson, A., Makar, M., & Blei, D. M. (2024). Hypothesis testing the circuit hypothesis in LLMs. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 94539–94567. https://doi.org/10.52202/079017-2997 — verified
- [@smolensky1988proper] Smolensky, P. (1988). On the proper treatment of connectionism. *Behavioral and Brain Sciences*, 11(1), 1–23. https://doi.org/10.1017/S0140525X00052432 — verified
- [@smolensky1990tensor] Smolensky, P. (1990). Tensor product variable binding and the representation of symbolic structures in connectionist systems. *Artificial Intelligence*, 46(1–2), 159–216. https://doi.org/10.1016/0004-3702(90)90007-M — verified
- [@smolensky2022neurocompositional] Smolensky, P., McCoy, R. T., Fernandez, R., Goldrick, M., & Gao, J. (2022). Neurocompositional computing: From the central paradox of cognition to a new generation of AI systems. *AI Magazine*, 43(3), 308–322. https://doi.org/10.1002/aaai.12065 — verified
- [@smolensky2025mechanisms] Smolensky, P., Fernandez, R., Zhou, Z. H., Opper, M., Davies, A., & Gao, J. (2025). Mechanisms of symbol processing for in-context learning in transformer networks. *Journal of Artificial Intelligence Research*, 84, article 23. https://doi.org/10.1613/jair.1.17469 (seed listed it as a 2024 arXiv preprint) — verified
- [@soulos2020discovering] Soulos, P., McCoy, R. T., Linzen, T., & Smolensky, P. (2020). Discovering the compositional structure of vector representations with role learning networks. *Proceedings of the Third BlackboxNLP Workshop*, 238–254. https://doi.org/10.18653/v1/2020.blackboxnlp-1.23 — verified
- [@stander2024grokking] Stander, D., Yu, Q., Fan, H., & Biderman, S. (2024). Grokking group multiplication with cosets. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235, 46441–46467. https://doi.org/10.48550/arXiv.2312.06581 — verified
- [@sutter2025nonlinear] Sutter, D., Minder, J., Hofmann, T., & Pimentel, T. (2025). The non-linear representation dilemma: Is causal abstraction enough for mechanistic interpretability? *Advances in Neural Information Processing Systems 38 (NeurIPS 2025)*, 166009–166057. https://doi.org/10.52202/085713-5000 — verified
- [@sutter2026parasite] Sutter, D., Yao, Q., Boguraev, S., Minder, J., Di Maio, A., Hofmann, T., Mahowald, K., & Pimentel, T. (2026). Parasite features: Causal abstraction through spurious pathways. *Advances in Neural Information Processing Systems 39 (NeurIPS 2026)*, poster. https://openreview.net/forum?id=pXYWXZE3QV (arXiv:2611.26711) — corrected (was listed as a preprint; accepted at NeurIPS 2026 per OpenReview; proceedings pagination not yet available)
- [@todd2024function] Todd, E., Li, M., Sharma, A. S., Mueller, A., Wallace, B. C., & Bau, D. (2024). Function vectors in large language models. *International Conference on Learning Representations (ICLR 2024)*. https://doi.org/10.48550/arXiv.2310.15213 — verified
- [@vafa2024evaluating] Vafa, K., Chen, J. Y., Rambachan, A., Kleinberg, J., & Mullainathan, S. (2024). Evaluating the world model implicit in a generative model. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 26941–26975. https://doi.org/10.52202/079017-0846 — verified
- [@vig2020investigating] Vig, J., Gehrmann, S., Belinkov, Y., Qian, S., Nevo, D., Singer, Y., & Shieber, S. (2020). Investigating gender bias in language models using causal mediation analysis. *Advances in Neural Information Processing Systems 33 (NeurIPS 2020)*, 12388–12401. https://proceedings.neurips.cc/paper/2020/hash/92650b2e92217715fe312e6fa7b90d82-Abstract.html — verified
- [@vilas2024position] Vilas, M. G., Adolfi, F., Poeppel, D., & Roig, G. (2024). Position: An inner interpretability framework for AI inspired by lessons from cognitive neuroscience. *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, PMLR 235, 49506–49522. https://doi.org/10.48550/arXiv.2406.01352 — verified
- [@wang2023interpretability] Wang, K., Variengien, A., Conmy, A., Shlegeris, B., & Steinhardt, J. (2023). Interpretability in the wild: A circuit for indirect object identification in GPT-2 small. *International Conference on Learning Representations (ICLR 2023)*. https://doi.org/10.48550/arXiv.2211.00593 — verified
- [@wang2024grokking] Wang, B., Yue, X., Su, Y., & Sun, H. (2024). Grokking of implicit reasoning in transformers: A mechanistic journey to the edge of generalization. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 95238–95265. https://doi.org/10.52202/079017-3017 (arXiv title: "Grokked transformers are implicit reasoners: A mechanistic journey to the edge of generalization", arXiv:2405.15071) — verified
- [@weiss2021thinking] Weiss, G., Goldberg, Y., & Yahav, E. (2021). Thinking like transformers. *Proceedings of the 38th International Conference on Machine Learning (ICML 2021)*, PMLR 139, 11080–11090. https://doi.org/10.48550/arXiv.2106.06981 — verified
- [@wu2023interpretability] Wu, Z., Geiger, A., Icard, T., Potts, C., & Goodman, N. D. (2023). Interpretability at scale: Identifying causal mechanisms in Alpaca. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 78205–78226. https://doi.org/10.52202/075280-3418 — verified
- [@wu2024reply] Wu, Z., Geiger, A., Huang, J., Arora, A., Icard, T., Potts, C., & Goodman, N. D. (2024). A reply to Makelov et al. (2023)'s "interpretability illusion" arguments. arXiv:2401.12631. **Preprint.** — verified
- [@wu2025transformers] Wu, Y., Geiger, A., & Millière, R. (2025). How do transformers learn variable binding in symbolic programs? *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, PMLR 267, 67284–67299. https://doi.org/10.48550/arXiv.2505.20896 — verified
- [@yang2025emergent] Yang, Y., Campbell, D., Huang, K., Wang, M., Cohen, J., & Webb, T. (2025). Emergent symbolic mechanisms support abstract reasoning in large language models. *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, PMLR 267, 70515–70549. https://doi.org/10.48550/arXiv.2502.20332 — verified
- [@zhang2024best] Zhang, F., & Nanda, N. (2024). Towards best practices of activation patching in language models: Metrics and methods. *International Conference on Learning Representations (ICLR 2024)*. https://doi.org/10.48550/arXiv.2309.16042 — verified
- [@zhang2026emergent] Zhang, X., & Sheng, V. S. (2026). Emergent symbols or reasoning shortcuts? arXiv:2612.06114. **Preprint.** — verified
- [@zhong2023clock] Zhong, Z., Liu, Z., Tegmark, M., & Andreas, J. (2023). The clock and the pizza: Two stories in mechanistic explanation of neural networks. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 27223–27250. https://doi.org/10.52202/075280-1186 — verified
- [@zhou2024algorithms] Zhou, H., Bradley, A., Littwin, E., Razin, N., Saremi, O., Susskind, J., Bengio, S., & Nakkiran, P. (2024). What algorithms can transformers learn? A study in length generalization. *International Conference on Learning Representations (ICLR 2024)*. https://doi.org/10.48550/arXiv.2310.16028 — verified

### Seed verification summary
All 25 seed landmarks were found. Corrections: Geiger et al. (JMLR) has eleven authors and
is *JMLR* 26(83), 2025; Sutter et al. is NeurIPS 2025; Smolensky et al. (2024 arXiv) is
now *JAIR* 84 (2025), with Adam Davies added as an author; McCoy et al. "RNNs implicitly
implement tensor-product representations" is ICLR 2019 (arXiv December 2018); the
"Murty et al. 2023" seed is resolved as two papers (ICLR 2023 tree projections; ACL 2023
structural grokking); Olsson et al. 2022 is non-peer-reviewed; the Makelov reply is an
arXiv preprint by Wu, Geiger, Huang, Arora, Icard, Potts and Goodman (2024). No seed was
dropped.
