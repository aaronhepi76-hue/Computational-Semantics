---
title: "Digest of Chapter 12"
status: reviewed
date: 2026-12-07
sources: ["12"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 12: Mechanistic tests: causal abstraction and compiled symbolic circuits

## Thesis

Causal abstraction gives a precise, testable sense to "network N implements algorithm H",
and so formalises Marr's algorithmic–implementational relation as a family of relations
indexed by the class of admissible alignment maps [@geiger2025causala]. [Marr:A/I]
Compiled programs prove that transformer hardware can implement discrete variables,
production rules and variable binding exactly, but this is a computability result, not
evidence that standard training finds such solutions. Trained networks contain mechanisms
with the functional signature of symbols (exact algorithms in small networks,
addressable-memory dereferencing, binding IDs, pointer-like lookbacks, filler-invariant
abstract variables), yet these are approximate, mixed with other pathways and dependent on
seed, model and training data; in the sources reviewed no recursive mechanism for nested
dependencies has been shown in any trained language model, and the below-chance failure on
nested agreement has an identified mechanism behind it only in the LSTM (for transformers
it is a zero-shot result, confined to some conditions, that two-shot or eight-shot prompts
removed in a larger model on the stimuli tested; at greater depths a preprint, not peer
reviewed, finds it in most of 12 models, with prompting bringing the best two to parity
with humans, not beyond [@zhang2026humanlike]). Because of the non-linear representation
dilemma, illusions, parasite features, non-identifiability and shortcuts, an
implementation claim is informative only relative to a stated map class with controls and
generalisation tests;
the chapter derives ten criteria (K1–K10), met by compiled models by construction and by no
pretrained-language-model mechanism jointly. Positive findings support a vindication reading
and a challenge reading, which answer different questions and are compatible, plus a
deflationary reading.

## Key claims

1. **Behaviour underdetermines the algorithm.** Shallow transformers simulate finite-state
   automata through shortcuts that training finds and that are brittle out of distribution
   [@liu2023transformers]; the RASP-Generalisation Conjecture predicts length generalisation
   but is phenomenological, not mechanistic [@zhou2024algorithms]. [Marr:C/A] Strength:
   formal result plus experiments (established); the conjecture is a single study.
2. **Decodability underdetermines use.** Expressive probes succeed on control tasks and
   removing a decodable property may leave behaviour unchanged, so interventions are needed
   [@hewitt2019designing; @elazar2021amnesic; @belinkov2022probing]. [Marr:A/I] Established.
3. **Causal abstraction formalises implementation.** Exact transformations, constructive and
   approximate abstraction, and the neural-network theory with interventionals and
   interchange intervention accuracy (IIA) subsume the main interpretability methods
   [@rubenstein2017causal; @beckers2019abstracting; @beckers2019approximate;
   @geiger2025causala]. [Marr:A/I] Established as formal theory; no source justifies an IIA
   threshold for "implements".
4. **Interventions find partial symbolic causal structure.** Fine-tuned BERT models partly
   realised monotonicity and natural-logic causal models [@geiger2020neural;
   @geiger2021causal]; Boundless DAS found two Boolean variables in Alpaca
   [@wu2023interpretability]; supervised DAS leads on benchmarks [@huang2024ravel;
   @arora2024causalgym; @mueller2025mib]. [Marr:A/I] Natural-logic results are single
   studies on fine-tuned encoders; method benchmarks are replicated with caveats.
5. **Compilation is an existence proof.** RASP, Tracr, Transformer Programs and PSL realise
   discrete programs in transformer weights [@weiss2021thinking; @lindner2023tracr;
   @friedman2023learning; @smolensky2025mechanisms]. [Marr:A/I] Established
   (computability, not learnability). Hand-written flat RASP programs (19 rules plus
   masking), run in the RASP interpreter, reached near-perfect scores on most COGS and
   ReCOGS_pos structural splits (obj_pp_to_subj_pp 100 on COGS but 92.2 on ReCOGS_pos)
   (single-author preprint) [@bruns2025exploring]. [Marr:C/A] Linking inference: the
   procedure is known by construction, so the scores show that a transformer-expressible
   procedure exists, not that training finds it.
6. **Small algorithmic-task networks yield exact algorithms, but not one per task.**
   Modular addition is solved by a Fourier circuit [@nanda2023progress], yet runs differ
   (Clock, Pizza, parallel mixtures) [@zhong2023clock]; group-composition analyses
   disagree [@chughtai2023toy; @stander2024grokking]. [Marr:A/I] Replicated with caveats.
7. **Addressable memory in an artificial substrate.** A transformer trained to dereference
   variables uses the residual stream as an addressable memory after a heuristic phase
   [@wu2025transformers]. [Marr:A/I] Single study.
8. **Binding IDs and their limits.** Pythia and LLaMA models bind entities to attributes with
   binding-ID vectors in a continuous subspace [@feng2024language]; at scale, positional,
   lexical and reflexive schemes mix [@gurarieh2026mixing]. [Marr:A/I] Replicated, refined.
9. **Lookbacks for belief tracking.** Llama-3-70B-Instruct binds character–object–state
   triples and retrieves them by pointer-like lookbacks [@prakash2026language]; perceptual
   access is supplied, not inferred. [Marr:A/I] Single study.
10. **Symbol abstraction heads.** Across 13 open models, a three-stage mechanism abstracts
    tokens to variables, inducts over them and retrieves fillers; the model was stated as a
    hypothesis before the head search, drawn from the Abstractor, induction heads and
    binding IDs [@yang2025emergent; @altabaa2024abstractors]. [Marr:A/I] Single study, one
    laboratory; the strongest emergent-symbol finding. The model is prior but informal (no
    value sets, alignment map or preregistration); rivals were tested only within the
    mechanism family, not against non-symbolic shortcuts. An earlier workshop paper from a
    different group reports a related "abstraction head" in two- and three-layer
    transformers trained from scratch on digit templates, identified from attention maps
    only (no ablation, patching or decoding; some models solved a variant task without
    it); it is weaker and not a replication [@alsaeedi2025emergence]. [Marr:A/I]
11. **Counter-cases.** World-model coherence depends on training data [@vafa2024evaluating]
    [Marr:C/A]; arithmetic has three conflicting descriptions [@kantamneni2025language;
    @nikankin2025arithmetic; @lindsey2025biology]. [Marr:A/I] Contested.
12. **Agreement uses hierarchical information through sparse, construction-specific
    mechanisms.** LSTM number units and a gating syntax unit, found post hoc by ablating
    units one at a time [@lakretz2019emergence]; structure-dependent mechanisms in
    transformers [@finlayson2021causal; @ravfogel2021counterfactual; @boguraev2025causal].
    [Marr:A/I] Replicated with caveats. The LSTM mechanism meets the prior-model criterion
    (K1) only after the fact; its predicted failure on nesting was then confirmed
    [@lakretz2021mechanisms], a prediction test rather than prior specification.
13. **No recursive mechanism.** Evaluated zero-shot, LSTM and transformer models fall
    below chance on nested long-range dependencies (transformers only in one or both
    incongruent conditions of the lengthened embedded dependency, and above chance on the
    main one), where trained humans stayed narrowly above chance [@lakretz2021mechanisms;
    @lakretz2022transformers]. [Marr:C] With two-shot or eight-shot prompts a larger
    transformer beat the human error rates in every condition on those stimuli, and a
    reanalysis finds first-encounter human performance on the hardest structures not
    clearly above chance [@lampinen2024can]. [Marr:C] On synthetic centre-embeddings of
    total depth 1 to 10, a preprint (not peer reviewed) finds most of 12 models below
    chance at intermediate depths zero-shot and, with Lampinen's eight-shot prompt, the
    best two at parity with humans, not beyond [@zhang2026humanlike]. [Marr:C] Linking
    inference: only the LSTM failure was predicted by an identified
    mechanism, so only it bears on the algorithm (a single-slot store); the transformer
    results are behavioural. [Marr:C/A] Strength: established for the LSTM with caveats
    (small human margin); contested for transformers (below chance zero-shot; a few-shot
    prompt reversed it in a larger model on the long-nested stimuli, while at greater
    depths prompting gave parity, not superiority, in a preprint not peer reviewed). The
    recursive-mechanism gap is a documented absence in the sources reviewed. [Marr:A/I]
14. **Criteria verdict.** No mechanism in a pretrained language model has been shown to meet
    all of K1–K10 (the chapter's own synthesis). [Marr:A/I]
15. **Level of activations.** Whether a continuous subspace implements a discrete variable or
    is a graded format is decided by K7; binding evidence leans toward graded format
    [@feng2024language; @gurarieh2026mixing]. [Marr:A/I] Chapter's inference.

## Strongest evidence

| Paradigm | Population or system | Manipulation | Result | Keys | Marr |
|---|---|---|---|---|---|
| Compiled programs | Tracr and PSL transformers | Compile RASP/PSL programs into weights | Known algorithm by construction; ground truth for calibration | [@lindner2023tracr; @smolensky2025mechanisms; @shi2024hypothesis] | [Marr:A/I] |
| Modular-addition reverse engineering | Small grokking transformers | Weight and activation analysis; Fourier-space ablations | Fourier/rotation algorithm; Clock vs Pizza across runs | [@nanda2023progress; @zhong2023clock] | [Marr:A/I] |
| Variable dereferencing | Transformer trained from scratch | Causal interventions on residual-stream positions | Shift from heuristic to addressable-memory mechanism | [@wu2025transformers] | [Marr:A/I] |
| Binding IDs | Pythia and LLaMA models; nine models, ten tasks | Swap interventions; causal model of mixed schemes | Content-independent binding vectors; 95% agreement for a three-scheme mixture | [@feng2024language; @gurarieh2026mixing] | [Marr:A/I] |
| Symbol abstraction heads | 13 open models (GPT-2, Gemma-2, Qwen2.5, Llama-3.1) | Causal mediation, RSA, ablations, linear decoding | Three-stage mechanism; about 98% disjoint-token decoding in Llama-3.1 70B; token leakage | [@yang2025emergent] | [Marr:A/I] |
| Number units | LSTM language model | Single-unit ablation (mechanism identified post hoc) | Singular-unit ablation drops agreement from 87.2% to 54.2%; predicted nesting failure confirmed | [@lakretz2019emergence; @lakretz2021mechanisms] | [Marr:A/I]; [Marr:C/A] |

## Challenges and responses

- **Non-linear representation dilemma.** Under five stated assumptions, among them that
  the network solves the task, unconstrained maps can align any network with any algorithm
  for the task (an existence proof, not a guarantee of learnability or generalisation);
  empirically, random networks reached high IIA [@sutter2025nonlinear]. Response: an
  implementation claim is explanatory only under constrained maps justified by prediction
  on unobserved inputs [@geiger2025causalb; @geiger2025causala]; trained but not random
  Pythia aligned with disjoint names. Status: concedes linearity is substantive, and it can
  fail [@csordas2024recurrent; @engels2025language]; no principled bound has been
  established. [Marr:A/I]
- **Interpretability illusions and parasites.** Subspace patching can activate dormant
  pathways [@makelov2024subspace]; DAS authors reply the cases are artefacts (preprint)
  [@wu2024reply]; parasite features occur even with linear maps [@sutter2026parasite].
  Status: unresolved. [Marr:A/I]
- **Non-identifiability.** Several circuits and algorithms fit one network
  [@meloux2025everything]. Response: predictive and manipulability standards may suffice
  for some purposes, multi-criterion frameworks for stronger claims [@vilas2024position].
  Status: open. [Marr:A/I]
- **Shortcuts that pass interventions.** A 6-layer transformer memorised roles while
  interventions still succeeded; pretrained Gemma 2 and Llama 3.1 kept reading the pattern
  (preprint) [@zhang2026emergent]. Status: requires role-varying training designs.
  [Marr:A/I]
- **Metric fragility, simplification and intractability** [@zhang2024best;
  @miller2024transformer; @hase2023localization; @friedman2024interpretability;
  @adolfi2025computational]. Response: agreed benchmarks, OOD tests, modest
  hypothesis-driven queries. [Marr:A/I]
- **Probing critiques of syntax.** Probes degrade on Jabberwocky input and succeed on
  shuffled-order pretraining [@maudslay2021syntactic; @sinha2021masked]. Response: weight
  rests on interventions. [Marr:A/I]
- **Infant ABA/ABB paradigm.** The looking-time effect failed close and multi-laboratory
  replication [@geambasu2023robustness; @visser2026manybabies] [Marr:C]; the response
  cites newborn neural sensitivity [@gervain2008neonate] [Marr:I], which does not identify a
  variable-based rule; no reply by the original authors was found.
- **Theory of mind.** Lookbacks coexist with failures on perturbed false-belief vignettes
  [@ullman2023large; @dehaan2026evaluating]. [Marr:C/A] Status: compatible; inference of
  perceptual access not shown.
- **Symbol abstraction heads.** No outside replication found, no IIA under DAS with random
  controls, and no non-symbolic rival (memorised roles, positional heuristics) specified or
  tested; the three-stage model itself was specified before the search, as reported
  [@yang2025emergent]. The one independent report found is earlier and weaker: an
  "abstraction head" in small transformers trained from scratch on digit templates,
  identified from attention maps without causal tests, which tests neither the three-stage
  mechanism nor pretrained models; by its description it resembles the symbolic induction
  heads more than the symbol abstraction heads (the chapter's inference)
  [@alsaeedi2025emergence]. Status: open. [Marr:A/I]
- **Nested agreement, zero-shot versus prompted.** A larger transformer was also below
  chance zero-shot on the long-nested stimuli, but with two-shot prompts (two short nested
  sentences) beat the human error rates in every condition, as it did with eight-shot
  prompts (eight sentences, mostly nested, at most two of the long type); a reanalysis finds
  first-encounter human performance on the hardest structures not clearly above chance,
  and the comparison was unmatched (instructions and training, language, response type)
  [@lampinen2024can]. [Marr:C] Response: no reply by Lakretz and colleagues found; critics
  reply in general terms that it is not clear that trying several prompts makes the
  comparison with humans fair [@dentella2025language]. Qualification: a preprint (not peer
  reviewed) whose authors include Lampinen took his eight-shot prompt to synthetic
  centre-embeddings of total depth 1 to 10; zero-shot, most of 12 models were below chance
  at most intermediate depths where 42 English-speaking adults were above chance at 56 of
  65 positions, and with the prompt the two best models reached parity with humans, not
  superiority; the authors describe the earlier result as superiority on shallow
  centre-embedding without comparing the two directly, and since models, stimuli, human
  samples and tasks differ, the two need not conflict (the chapter's inference); in the
  preprint's sentence-completion task proprietary models outperformed humans at depths 2
  to 4 and converged with them from depth 5 [@zhang2026humanlike]. [Marr:C] Status:
  contested; no study reports a mechanism, so the recursive-mechanism question stays open
  in both directions.
- **Systematicity objection.** Fodor and McLaughlin deny tensor-product constituents causal
  efficacy and demand nomological necessity [@fodor1990connectionism]; Smolensky's
  programme replies [@smolensky1988proper; @smolensky1990tensor;
  @smolensky2022neurocompositional]. Interventions support interventionist causal efficacy;
  seed and model dependence cuts against necessity [@zhong2023clock; @yang2025emergent;
  @zhang2026emergent]. [Marr:A] Chapter's inference.

## Debates touched

- **Implementation of a classical architecture.** Mechanistic work tests the hypothesis
  Fodor and Pylyshyn and Marcus posed [@fodor1988connectionism; @marcus2001algebraic].
  [Marr:A/I]
- **Addressable memory.** Variable dereferencing realises the read/write organisation
  Gallistel and King require [@gallistel2009memory; @wu2025transformers], in an artificial
  substrate only. [Marr:A/I]
- **Nativism versus bootstrapping.** The challenge reading [@geiger2023relational;
  @lepori2023break; @pavlick2023symbols] against the chapter's reply that transformer
  built-ins resemble addressable memory [@yang2025emergent]; the from-scratch preprint
  [@li2026drives] is the strongest counter. An attention-map report of an "abstraction
  head", read by its authors as template matching, emerging in small from-scratch
  transformers [@alsaeedi2025emergence] is weak convergent evidence that such heads can
  emerge in small models; it does not show that the head is needed or what it encodes, and
  (the chapter's inference) leaves the built-ins reply untouched. No nativist reply found.
  [Marr:A]
- **Analog versus discrete formats.** Whether activation geometry is implementation or
  algorithmic format [@davies2024cognitive; @engels2025language]; K7 decides. [Marr:A/I]
- **Recursion.** Below-chance nested agreement versus narrowly above-chance humans is
  suggestive evidence for a non-recursive solution in the LSTM, whose mechanism predicts
  the failure; for transformers the contrast no longer tilts clearly, since a few-shot
  prompt removed the below-chance profile in a larger model on the long-nested stimuli and
  the human margin there is itself in doubt [@lakretz2021mechanisms;
  @lakretz2022transformers; @lampinen2024can], while at greater depths a preprint (not
  peer reviewed) finds the zero-shot profile in most of 12 models and prompted parity with
  humans [@zhang2026humanlike]. [Marr:C/A]
  Linking inference: a below-chance profile (C) indicates a non-recursive procedure (A)
  only where a mechanism stands behind it.
- **One LoT versus many; what emergent circuits mean.** Table 12.4 scores mechanisms on the
  six LoT properties [@quiltydunn2023best]; external structured belief tracking gave
  robustness [@sclar2023minding]. [Marr:C/A] Linking inference: the tracker's procedure is
  known by design, so its behavioural gains are credited to the structured state it
  supplies.

## Verdicts on the criteria

| Criterion | System | Verdict | Marr |
|---|---|---|---|
| Discreteness | Compiled transformers | Met by construction | [Marr:A/I] |
| | Pretrained LMs | Discrete-like in causal role, continuous in format; binding leans graded (K7) [@feng2024language; @gurarieh2026mixing] | [Marr:A/I] |
| | LSTM LM | Number units listed as discrete-like constituents [@lakretz2019emergence] | [Marr:A/I] |
| Operations over variables | Small trained networks | Exact algorithms, run-dependent [@nanda2023progress; @zhong2023clock] | [Marr:A/I] |
| | Pretrained LMs | Symbol abstraction heads, model specified in advance, with token leakage; single study [@yang2025emergent] | [Marr:A/I] |
| | Infants (ABA/ABB) | Behavioural effect contested | [Marr:C] |
| Role–filler binding | Pretrained LMs | Supported, with mixtures at scale; predicate–argument partial [@feng2024language; @prakash2026language; @wang2023interpretability] | [Marr:A/I] |
| Hierarchical recursion | LSTM and transformer LMs | Not shown in the sources reviewed; below chance on nesting zero-shot (LSTM, as its mechanism predicts; transformers in some conditions only); a larger transformer with two-shot or eight-shot prompts beat the human error rates on the long-nested stimuli [@lakretz2021mechanisms; @lakretz2022transformers; @lampinen2024can]; at depths 1 to 10, most of 12 models below chance at intermediate depths zero-shot and the best two at parity with humans with an eight-shot prompt (preprint, not peer reviewed) [@zhang2026humanlike]; no mechanism examined in either | [Marr:C/A]; [Marr:A/I] |
| | Small trained networks | Depth-bounded tree path-finding; tree-like structure with long training [@brinkmann2024mechanistic; @murty2023grokking] | [Marr:A/I] |
| | Humans | Narrowly above chance on nesting after training; first-encounter reanalysis not clearly above chance on the hardest structures [@lakretz2021mechanisms; @lampinen2024can]; English-speaking online adults above chance at 56 of 65 positions at depths 1 to 10 (preprint, not peer reviewed) [@zhang2026humanlike] | [Marr:C] |
| Systematic OOD generalisation | Small trained networks | Comparison yes, composition no [@wang2024grokking]; shortcuts brittle [@liu2023transformers]; zero-shot hierarchical equality [@geiger2023relational] | [Marr:A/I]; [Marr:C/A] |
| | Pretrained LMs | Partial K4 (disjoint-token decoding, one model) | [Marr:A/I] |
| Truth-preserving inference | Fine-tuned encoders | Partial natural-logic structure [@geiger2020neural; @geiger2021causal] | [Marr:A/I] |
| | Pretrained LMs | Not shown; logical operators not shown in modern models; world-model coherence mixed [@vafa2024evaluating] | [Marr:A/I] |
| Addressable memory | Transformer trained from scratch | Residual stream as addressable memory; single study [@wu2025transformers] | [Marr:A/I] |
| | Pretrained LMs | Pointer-like lookbacks; single study [@prakash2026language] | [Marr:A/I] |

## Open questions

- Do published alignments (IOI, binding IDs, symbol abstraction heads) keep high IIA on
  disjoint fillers, lengths and compositions (K4)?
- Is there a complexity bound on alignment maps that excludes random networks but admits
  trained ones?
- Do symbol abstraction heads replicate in other groups' models and other rule types, and
  pass DAS-style IIA with controls and against non-symbolic rivals specified in advance?
  Is the related head reported in small from-scratch models [@alsaeedi2025emergence]
  needed, what does it encode, and does it correspond to any of the three stages?
- What makes models read roles from relations rather than memorise them, and can
  interventions alone separate the two?
- Can intervention find a mechanism keeping two nested agreement dependencies apart, do
  intermediate steps make failure capacity-shaped, and what mechanism does a few-shot
  prompt recruit when it lets a larger transformer beat the human error rates on the
  long-nested stimuli, or brings models to parity with humans at greater depths
  (preprint, not peer reviewed)? Does a human advantage survive a matched human–model
  comparison?
- Do binding and abstract-variable subspaces switch fillers categorically or by graded
  distance (K7)?
- Do modern pretrained models have aligned logical operators meeting K4–K6, reused across
  tasks?
- Do lookbacks, or another mechanism, implement higher-order beliefs recursively?
- Can causal abstraction apply with the same criteria to animal neural recordings and
  networks on a matched abstract-rule task?
