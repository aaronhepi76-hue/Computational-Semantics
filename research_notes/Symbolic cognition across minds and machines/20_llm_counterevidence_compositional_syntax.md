---
id: "20"
slug: llm_counterevidence_compositional_syntax
title: "Counter-evidence the symbolic camp must answer: compositional benchmarks solved by pretrained or prompted models, internal syntactic structure in language models, and verifier-trained reasoning models"
cluster: D
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, alphaXiv, Crossref, OpenAlex, arXiv API, ACL Anthology, PLOS site]
queries: ["compositional generalization pre-training specialized architectures", "least-to-most prompting SCAN length split", "dynamic least-to-most CFQ COGS", "latent structure data augmentation compositional generalization", "AM parser COGS", "structural generalization sequence-to-sequence", "SLOG structural generalization", "ReCOGS logical form", "uncontrolled lexical exposure compositional generalization", "taxonomy generalization NLP", "model scale compositional generalization semantic parsing", "BLiMP minimal pairs", "SyntaxGym syntactic generalization", "structural probe syntax", "number units LSTM", "causal analysis syntactic agreement", "Jabberwocky probing", "DeepSeek-R1 reinforcement learning Nature", "RLVR pass@k base model", "spurious rewards RLVR", "IMO 2025 gold natural language proofs", "Seed-Prover Aristotle Lean IMO", "Open Proof Corpus", "anthropomorphizing intermediate tokens", "reasoning models faithfulness hints", "Pass p90 (2026-12-07): Lakretz et al. 2022 full text (ACL Anthology PDF); OpenAlex works citing arXiv 2110.07240 and Lampinen 2024; transformer nested subject-verb agreement mechanism; Lampinen 2024 (ACL Anthology 2024.cl-4.8); Dentella et al. 2025 (PLOS XML)", "Pass p91 (2026-12-07): Mueller & Linzen 2023 full text (ACL Anthology 2023.acl-long.629; arXiv 2305.19905 v1); Yedetore et al. 2023 full text (ACL Anthology 2023.acl-long.521); Lakretz et al. 2022 and Lampinen 2024 full texts re-read; OpenAlex works citing Lampinen 2024; Zhang et al. 2026 (arXiv 2612.01176 v2)", "Pass p92 (2026-12-07): Lampinen 2024 published full text (ACL Anthology 2024.cl-4.8) and arXiv 2210.15303 v3, prompts and Table B1; Zhang et al. 2026 v2 Introduction and supplement S5.4; Yedetore et al. 2023 sections 4.1 and 6.4 (ACL Anthology 2023.acl-long.521)"]
related_topics: ["09", "10", "11", "12", "13", "02", "15", "19", "21"]
---

# Counter-evidence the symbolic camp must answer: compositional benchmarks solved by pretrained or prompted models, internal syntactic structure in language models, and verifier-trained reasoning models

## Scope

An honesty-clause note (charter §4.2) for the chapters that draw on notes 09
(out-of-distribution generalisation), 10 (formal and functional competence), 11
(neurosymbolic planning) and 12 (mechanistic evidence). Those notes report the failures
of networks trained from scratch on SCAN, CFQ and COGS and the case for external
verifiers. This note gathers the strongest published results that cut the other way,
reports each exactly (system, split, what was solved and what was not), and gives the
symbolic camp's published reply. It covers:

1. compositional benchmarks largely solved by pretrained, prompted or specially trained
   networks (KQ1), and the lexical-exposure, contamination and systematicity replies (KQ2);
2. behavioural, probing and causal evidence that language models encode hierarchical
   syntax, and the critiques of probing (KQ3);
3. reasoning models trained with verifiable rewards, the 2025 olympiad results, and
   Kambhampati's critique of intermediate tokens (KQ4–KQ6).

Left to other notes: meta-learning for compositionality (09, cross-reference only);
impossible languages and acquisition data (10); LLM-Modulo planning (11);
causal-abstraction methods (12); internal debates in general (13); language and thought
(15); counterfactual inference and mentalising in language models (19); external symbol
systems (21).

**Framing (charter §4.1).** Systems are described by architecture and training regime
(pretrained transformer, prompting procedure, reinforcement learning against a rule-based
or formal checker). Each success is presented as a challenge to a symbolic claim, followed
by the reply; none is explained as next-token prediction succeeding by scale.

**Marr discipline.** `[Marr:C]` marks behavioural success on a split. `[Marr:A]` marks
evidence about the representations or procedures that produce it (probes, ablations,
interventions, or the explicit structure of a hybrid). When a behavioural result is used
to argue about the algorithm, the linking inference is stated.

## Key findings

### KQ1. Which methods largely solve SCAN, CFQ and COGS, on which splits, and what remains hard?

#### Takeaway

By 2023 at least one method built on a pretrained transformer had reached 95% or more on:

- every SCAN split, including length and MCD;
- the CFQ MCD splits;
- the COGS generalisation set.

Every method that reaches near-ceiling on the hard splits, however, adds an explicit
compositional scaffold: an induced grammar, a parser, an intermediate representation, or
a prompted decomposition into sub-problems. Fine-tuning pretrained sequence-to-sequence
models without such a scaffold does not solve SCAN length or MCD splits, or the
structural cases of COGS and SLOG. ReCOGS shows that part of the COGS failure is an artefact
of the logical-form format.

#### Cited findings

1. **Baselines (cross-reference 09).** The three benchmarks were built to expose failures of
   networks trained from scratch:
   - SCAN: add-primitive and length splits [@lake2018generalization];
   - CFQ: maximum-compound-divergence (MCD) splits, which hold atoms constant while
     maximising divergence of compounds [@keysers2020measuring];
   - COGS: lexical and structural generalisation to new syntactic positions and deeper
     recursion [@kim2020cogs].

   [Marr:C] [Evidence:computational]
2. **Fine-tuned T5 (preprint).** Fine-tuning pretrained T5 models helped some splits and
   not others [@furrer2020compositional].
   - SCAN add-jump: T5-base reached 99.5%.
   - CFQ MCD mean: T5-11B reached 40.9%, and 42.1% with a modified SPARQL intermediate
     representation. These were the best results at the time.
   - SCAN length: T5-11B scored 2.0%. In a separate length analysis (T5-small on SCAN
     MCD3 and CFQ MCD1), no outputs longer than any seen in training were correct.
     [corrected by verifier]
   - SCAN MCD: 9.1–15.4% (T5-base to T5-11B; T5-small 6.9%). [corrected by verifier]
   - The specialised architecture that did well on the standard SCAN splits (CGPS) did
     poorly on SCAN MCD and CFQ MCD. [corrected by verifier]

   [Marr:C] [Evidence:computational]
3. **Intermediate representations.** Rewriting target logical forms into intermediate
   representations closer to the input's structure gave large gains to pretrained models on
   CFQ (+14.8 points, preprint) [@herzig2021unlocking]. A later comparison table lists T5-3B
   at 49.5% CFQ MCD mean, rising to 83.9% with intermediate representations
   [@drozdov2023compositional]. [Marr:C] [Evidence:computational]
4. **Least-to-most prompting solves SCAN.**
   - With code-davinci-002 and least-to-most prompting, SCAN was solved at 99.7% on the
     length split, with the same rate on the other splits [@zhou2023least].
   - The prompts were an 8-exemplar decomposition prompt and a 14-exemplar
     command-mapping prompt.
   - On the length split, standard prompting scored 16.7% and chain-of-thought 16.2%.
   - Older models did worse: text-davinci-002 scored 76.0% (on a 100-item subset) and
     code-davinci-001 scored 60.7%.

   [Marr:C] [Evidence:computational]
5. **How the least-to-most solution works.** The structure of the solution is explicit.
   - The model first decomposes each command into a list of sub-commands, such as "look
     opposite right", "look opposite right thrice", "walk".
   - It then maps them to Python-style expressions such as `("TURN RIGHT" + "RUN") * 4`.
   - A post-processing script expands these expressions into action sequences. A separate
     prompt can do the expansion at 99.7% on 1,000 sampled expressions.
   - All 13 code-davinci-002 failures were compositional. Six applied "twice" or "thrice"
     wrongly after "around": `* 9` instead of `* 4 * 3`. Seven combined "after" as if it
     were "and".

   [Marr:A] [Evidence:computational] [@zhou2023least]
6. **Dynamic least-to-most prompting solves CFQ and COGS.** Dynamic least-to-most
   prompting with Codex reached the following [@drozdov2023compositional]:
   - CFQ MCD1/2/3: 94.3/95.3/95.5% (mean 95.0%), using an exemplar pool of about 1% of the
     training data;
   - COGS generalisation set: 99.2%, from an 89-exemplar pool (0.4% of the data) plus 28
     static exemplars. This used the variable-free COGS outputs of Qiu et al.
     [@qiu2022improving], and missing closing parentheses were appended to outputs before
     scoring; without that fix the score was 97.8%. [corrected by verifier]

   The previous best on CFQ was LeAR, at 90.9%. [Marr:C] [Evidence:computational]
7. **What dynamic least-to-most relies on.** Its decomposition is itself syntactic.
   - The model is prompted to parse each input into a tree of constituents.
   - Exemplars are selected to cover the parsed sub-structures.
   - Outputs are built bottom-up.
   - CFQ was preprocessed with 52 hand-written mappings from Freebase properties to
     readable names.
   - Zero-shot SPARQL generation scored 0%.
   - The authors flag leakage of test data into Codex's pretraining as a potential
     concern, but argue against memorisation: vanilla few-shot prompting does worse,
     zero-shot SPARQL generation scores 0%, and the least-to-most subproblems are not in
     the data. [corrected by verifier]

   [Marr:A] [Evidence:computational] [@drozdov2023compositional]
8. **CSL: an induced grammar generates the training data.** CSL is a generative model
   with a quasi-synchronous context-free grammar backbone induced from the training data.
   It is used to sample new training pairs for T5 [@qiu2022improving].
   - With CSL augmentation, T5 reached SCAN add-jump 99.7, add-left 100, length 99.2 and
     MCD 99.4.
   - It reached COGS 99.5, GeoQuery TMCD 74.9 and SMCalFlow-CS 32-shot 70.4.
   - T5 alone reached SCAN length 14.4, SCAN MCD 15.4 and COGS 89.8.
   - The induced grammar covers 99.9% of the COGS evaluation set.

   [Marr:A] [Evidence:computational]
9. **Data augmentation without an explicit grammar.**
   - GECA swaps fragments that share contexts. It reduced error by up to 87% on SCAN
     diagnostic splits [@andreas2020good]; a later table gives jump 87.0% and around-right
     82.0% [@furrer2020compositional].
   - R&R (recombine and resample) learns recombinations "without appeal to latent
     symbolic structure". On SCAN it was tested only on the jump and around-right splits
     (best 88% and 82%, below the authors' GECA results), and on few-shot SIGMORPHON 2018
     morphological inflection [@akyurek2021learning]. [corrected by verifier]
   - CSL's authors report that these augmenters fall short of grammar-based augmentation
     [@qiu2022improving].

   [Marr:C] [Evidence:computational]
10. **Hybrids with built-in compositionality.**
    - NQG-T5 pairs a quasi-synchronous grammar parser with T5 and reached 100% on the SCAN
      splits [@shaw2021compositional].
    - The AM parser, a compositional semantic parser, "can solve compositional
      generalization on the COGS dataset". Its authors conclude that compositional
      generalisation "can be best achieved by building compositionality into semantic
      parsers" [@weissenhorn2022compositional].
    - Multiset tagging with latent permutations was the first tree-free model to reach high
      accuracy on COGS deeper-recursion cases [@lindemann2023compositional].

    [Marr:A] [Evidence:computational]
11. **Scale does not close the gap.** On compositional semantic parsing, fine-tuning
    "generally has flat or negative scaling curves" out of distribution, for encoder-decoders
    up to 11B and decoders up to 540B parameters. In-context learning has positive scaling
    curves "but is generally outperformed by much smaller fine-tuned models"
    [@qiu2022evaluating]. [Marr:C] [Evidence:computational]
12. **In-context compositional generalisation needs covering examples.** It weakens when
    the test uses fictional words. It also requires the in-context examples to cover the
    structures the test needs, to be diverse, and to be simple [@an2023how].
    [Marr:C] [Evidence:computational]
13. **Structural generalisation stays hard.** Seq2seq models, including pretrained ones,
    "achieve very low accuracy in generalizing to linguistic structures that were not seen
    in training" [@yao2022structural].
    - The limitation extends to syntactic parsing and text-to-text tasks.
    - It "can often be overcome by neurosymbolic models that have linguistic knowledge
      built in".
    - On unmodified COGS, T5-base, T5-large and T5-xxl score 96–97% on lexical cases
      (T5-xl 82.9%) [corrected by verifier], but on the structural cases they score:

      | Model | Structural accuracy |
      |---|---|
      | T5-base | 5.3% |
      | T5-large | 0% |
      | T5-xl | 0.1% |
      | T5-xxl | 0.6% |

      [@kim2022uncontrolled]

    [Marr:C] [Evidence:computational]
14. **SLOG.** SLOG extends COGS with 17 structural generalisation cases
    [@li2023slog]. Aggregate exact match:

    | System | SLOG aggregate exact match |
    |---|---|
    | Transformer trained from scratch | 27.1% |
    | T5 | 40.6% |
    | LLaMA | 40.1% |
    | AM parser | 70.8% |

    Results by case:
    - Deeper centre embedding: every Transformer variant scored 0%; the AM parser
      scored 99.5–100%.
    - Outputs longer than any seen in training: Transformers scored 0%.
    - Long-movement wh-questions: the AM parser scored 0%, which the authors attribute to
      its A* decoder's restriction to projective trees (a decoder allowing non-projective
      trees reached 36%). Relative clauses with an extracted indirect object: also 0%,
      which they attribute to supertags rare in training. [corrected by verifier]

    [Marr:C] [Evidence:computational]
15. **SLOG with variable-free logical forms (honesty point).** These forms raised T5 to
    72.7% and LLaMA to 71.3%, but deeper centre embedding stayed at 7.8% and 9.4%
    [@li2023slog]. [Marr:C] [Evidence:computational]
16. **ReCOGS: some COGS failures are format artefacts.** Some of COGS's "impossible"
    splits trace to "incidental features of COGS LFs". Converting them to semantically
    equivalent logical forms, and "factoring out capabilities unrelated to semantic
    interpretation", lets "even baseline models get traction". The authors also find that a
    recent variable-free translation of COGS logical forms is not semantically equivalent:
    it cannot represent some COGS meanings. The proposed ReCOGS is still "very challenging"
    [@wu2023recogs]. [corrected by verifier] [Marr:C] [Evidence:computational]
17. **RASP programs (preprint).** A single-author study wrote programs in RASP, a
    programming language whose operations can be compiled into a transformer. Flat,
    non-tree-structured rules reached near-perfect accuracy on COGS and ReCOGS_pos
    structural generalisation [@bruns2025exploring]. This shows that a
    transformer-expressible procedure exists for these splits without recursive tree
    rules; it does not show that trained transformers find it. [Marr:A]
    [Evidence:formal]
18. **MLC (cross-reference 09).** Meta-learning for compositionality reached human-like
    systematic generalisation on an instruction-learning task after optimisation over many
    generated grammars [@lake2023human]. Its replies are covered in 09 and in KQ2 below.
    [Marr:C] [Evidence:computational]

#### Inferences

- **Every near-ceiling system has explicit compositional structure.** Each method that
  reaches near-ceiling on a hard split contains a component that represents the
  compositional structure, which in each case sits outside the trained transformer's weights
  or is imposed on its outputs:

  | Method | Component |
  |---|---|
  | CSL | induced QCFG |
  | NQG | quasi-synchronous grammar |
  | AM parser | graph algebra |
  | Least-to-most | sub-command decomposition plus a symbolic expression language and expander |
  | Dynamic least-to-most | constituency decomposition and bottom-up assembly |

  This is a system-level algorithmic fact. [Marr:A]
- **What these successes support at C and at A.** At the C level they show that the
  benchmarks are solvable by a system with a learned component. At the A level they
  support the symbolic camp's claim that a compositional procedure over structured
  representations is what solves them. [Marr:C/A]

  Linking inference: when removing the scaffold returns accuracy to near zero (T5 alone on
  SCAN length; standard and chain-of-thought prompting on SCAN length), the procedure in
  the scaffold is doing the compositional work.
- **The strongest challenge is prompting.** In least-to-most and dynamic least-to-most
  prompting, the pretrained network itself carries out each step: parsing into
  sub-commands, mapping primitives and composing them, given a few exemplars.
  - Only the decomposition schema and the output notation are supplied.
  - The 13 SCAN errors are compositional errors made by the network, not by the scaffold.

  On this reading the network executes a symbolic procedure written in its prompt, rather
  than having no compositional competence. Whether that execution is systematic in Fodor
  and Pylyshyn's sense is the question of KQ2. [Marr:A]
- **Where the residual failures lie.** They are structural (recursion depth, new
  argument positions for modified noun phrases, output length beyond training) rather than
  lexical [@yao2022structural; @li2023slog; @kim2022uncontrolled]. ReCOGS and the RASP
  result mean these structural failures cannot be read as proof that no transformer can
  compute the mapping. They are evidence about what training finds without structural
  priors. [Marr:C/A]

#### Gaps

- No peer-reviewed evaluation of 2025–2026 reasoning models on SLOG or ReCOGS
  structural cases was found.
- The per-category COGS breakdown for dynamic least-to-most prompting (structural cases
  separately) was not extracted.
- Furrer et al. (2020) and Herzig et al. (2021) appear never to have been published in a
  peer-reviewed venue.

### KQ2. The lexical-exposure and contamination reply, the taxonomy of compositional generalisation, and whether the successes meet systematicity

#### Takeaway

The symbolic camp's reply has three parts:

1. **Measurement.** Pretrained models have seen the "novel" words and structures. Kim,
   Linzen and Smolensky show that this inflates compositional scores substantially.
2. **Logic.** Systematicity is a property the architecture must guarantee, not one it may
   happen to show on a test set (Fodor and Pylyshyn and their successors).
3. **Attribution.** The successful systems succeed by adding grammars or decompositions,
   which concedes the need for symbolic structure.

Challenges to this reply come from the "neurocompositional" and "metalearning" positions,
and from Pavlick's view that it is premature to rule out language models as models of
human language understanding. [corrected by verifier]

#### Cited findings

19. **Lexical exposure inflates scores (preprint).** Kim, Linzen and Smolensky retested
    T5-base on COGS with controlled lexical exposure [@kim2022uncontrolled].
    - Original COGS: 83.3%.
    - "Novel" words replaced by unseen character strings: 64–69%, so the original figure
      overestimates by 14–19 points.
    - Words replaced by new embeddings: about 6% (average or unused-embedding
      initialisation) to 32% (random initialisation), a drop of about 51 points.
    - In T5-small, under the novel-embedding condition with random initialisation, the
      fully pretrained model (27.9%) did worse than the model without pretraining (74.9%).
      [corrected by verifier]

    [Marr:C] [Evidence:computational]
20. **The authors' criterion.** They tie their criterion to Fodor and Pylyshyn and to Marcus:
    a system that generalises systematically should be robust to the surface form of
    the lexical items it composes [@kim2022uncontrolled; @fodor1988connectionism;
    @marcus2001algebraic]. [Marr:C] [Evidence:theoretical]
21. **Compositionality decomposed.** Hupkes et al. split compositionality into five
    separately testable properties, tested on LSTM, convolutional and Transformer
    sequence-to-sequence models with the PCFG SET data [@hupkes2020compositionality]:
    - systematicity;
    - productivity;
    - substitutivity;
    - localism;
    - overgeneralisation.

    The benchmarks in KQ1 test mainly systematic recombination and productivity (length,
    depth). [Marr:C] [Evidence:computational]
22. **Generalisation taxonomy.** The 2023 taxonomy classifies generalisation studies on
    five axes: motivation, generalisation type, shift type, shift source and shift
    locus. It classifies over 700 experiments [@hupkes2023taxonomy]. In its terms,
    pretrained models face a train–test shift whose source (pretraining data) is
    uncontrolled. This is the formal version of Kim et al.'s worry. [Marr:C] [Evidence:review]
23. **Contamination evidence outside compositional parsing.**
    - GSM1k, a freshly written mirror of GSM8K, found drops of up to 8% for some model
      families. Frontier models showed little overfitting, and all models broadly
      generalised to the new problems. The probability a model assigns to GSM8K items
      correlated with its GSM8K–GSM1k gap (Spearman's r² = 0.36), suggesting partial
      memorisation, but the authors judge contamination likely not the full explanation of
      the overfitting [@zhang2024careful]. [corrected by verifier]
    - MathArena evaluates models only on competitions held after their release, and found
      strong signs of contamination on AIME 2024 [@balunovic2025matharena].

    [Marr:C] [Evidence:computational]
24. **Systematicity as an architectural guarantee.** Fodor and Pylyshyn argue that
    systematicity is a lawful property of cognition. A classical architecture explains it
    because structured representations and structure-sensitive operations guarantee it; a
    connectionist network can at most implement such an architecture
    [@fodor1988connectionism]. Fodor and McLaughlin add that an architecture which merely
    permits systematic representations, without making systematicity nomologically
    necessary, has not explained it; they argue that Smolensky's tensor-product
    representations are such an architecture [@fodor1990connectionism]. [corrected by
    verifier] [Marr:C/A] [Evidence:theoretical] Linking inference: the
    guarantee is a computational-level law, explained at the algorithmic level by the
    representational format.
25. **Algebraic rules.** Marcus's criterion is free generalisation of operations over
    variables to items outside the training space. On this criterion, success that
    depends on lexical familiarity (finding 19) fails the test
    [@marcus2001algebraic]. [Marr:A] [Evidence:theoretical]
26. **Current replies to MLC (cross-reference 09).**
    - Goodale and Mascarenhas argue that the systematicity challenge "still stands"
      [@goodale2026fodor].
    - Woydt et al. argue that there is "still no human-like systematic compositionality in
      neural networks" (preprint position paper) [@woydt2025fodor].

    Both argue that learned systematicity which depends on the training distribution does
    not meet the challenge. [Marr:C/A] [Evidence:theoretical]
27. **The LoT revival's criteria.** Quilty-Dunn, Porot and Mandelbaum list six core
    properties of LoT-like formats: discrete constituents, role-filler independence,
    predicate-argument structure, logical operators, inferential promiscuity and abstract
    content. They say these properties specify the cluster of features that a neural-network
    implementation of a LoT should aim for, and, for deep networks as models of vision, they
    agree that research has focused too much on performance benchmarks
    [@quiltydunn2023best]. Measuring language-model evidence against these features rather
    than against benchmark accuracy is this note's extension of their position. [corrected
    by verifier] [Marr:A] [Evidence:theoretical]
28. **Challenge: Pavlick.** Pavlick argues that it is premature to rule out language
    models as models of human language understanding on the grounds that they lack
    symbolic structure or grounding. Whether they can inform theories of human language
    understanding is, she argues, an empirical question about the representations and
    processing algorithms behind their behaviour, to be settled by work that interprets
    their internal states [@pavlick2023symbols]. [corrected by verifier] [Marr:A]
    [Evidence:theoretical]
29. **Challenge: neurocompositional computing.** Smolensky et al. propose that
    compositional structure can be encoded in continuous vector representations, as in
    tensor-product representations. On this view the issue is how compositional
    structure is encoded, not whether networks can have it [@smolensky2022neurocompositional].
    [Marr:A/I] [Evidence:theoretical] Linking inference: an implementational encoding of
    a classical algorithm.
30. **Challenge: metalearning.** Russin, McGrath and Williams argue that metalearning,
    and large-scale pretraining understood as a kind of metalearning, can let networks
    without built-in symbolic components reproduce the behavioural signatures of
    compositionality in some cases. They conclude that such networks may get past the first
    horn of Fodor and Pylyshyn's dilemma, and that the second horn does not follow: success
    need not mean that the network merely implements a classical architecture
    [@russin2024frege]. [corrected by verifier] [Marr:C/A] [Evidence:theoretical]

#### Inferences

- **The successes do not meet the classical criterion.** None of the KQ1 successes meets
  the strict criterion that systematicity be guaranteed by the representational format of
  the learned component alone:
  - the guarantee comes from an attached grammar or decomposition (findings 5–10);
  - or it depends on exemplar coverage (finding 12) and lexical familiarity (finding 19).

  [Marr:A]
- **The cost of that criterion.** The classical criterion is stricter than many
  behavioural measures of human performance. The MLC debate turns on whether human
  systematicity is itself graded (note 09). The camp's reply is that human errors are
  performance errors over a systematic competence; the challengers say this is the point
  at issue. [Marr:C/A]
- **The weight of Kim et al.'s result.** It is a measurement argument with no peer-reviewed
  replication found. Its direction matches the GSM1k and MathArena contamination results
  in another domain. [Marr:C]

#### Gaps

- No peer-reviewed venue was found for Kim, Linzen and Smolensky (2022). The arXiv
  record is labelled "Preprint".
- No direct reply to Kim et al. defending pretrained models' lexical generalisation was
  found.
- No published response by Marcus specifically to least-to-most or dynamic least-to-most
  prompting was found. His general reply ("hybrid systems vindicate symbols") is
  inferred, not quoted.

### KQ3. Behavioural and probing evidence that language models represent hierarchical syntax, and the critiques of probing

#### Takeaway

The [Marr:C] evidence is strong: language models track hierarchical agreement and pass many
minimal-pair tests. The [Marr:A] evidence is real but limited.

- **Probes** recover tree distances and dependency-relation geometry.
- **Ablation and intervention** studies find sparse number and syntax units and show that
  relative-clause structure causally affects agreement.

What the mechanisms show, and where the critiques bite:

- The mechanisms found are partial and construction-specific. They fail on nested
  long-range dependencies.
- Performance is weakest on islands and NPI licensing.
- The probing literature's own critiques (control tasks, Jabberwocky probing, probing
  without use, shuffled-order pretraining) cut much of the correlational evidence down.

The symbolic camp's further reply concerns data quantity and failure profiles (note 10).

#### Cited findings

31. **Agreement in LSTMs.** LSTMs trained with explicit number supervision tracked
    subject–verb agreement across intervening material. Errors rose when sequential and
    structural cues conflicted, and rose sharply under a plain language-modelling objective
    [@linzen2016assessing]. LSTM language models later tracked agreement in nonsensical
    "colorless green" sentences in four languages [@gulordava2018colorless].
    [Marr:C] [Evidence:computational]
32. **Targeted syntactic evaluation.** Targeted minimal pairs (agreement, reflexive
    anaphora, NPI licensing) found LSTM language models poor on many constructions and
    far below humans [@marvin2018targeted]. Multitask training with CCG supertags helped
    only partly. [Marr:C] [Evidence:computational]
33. **BLiMP.** BLiMP has 67 paradigms of 1,000 minimal pairs each, with 96.4% human
    agreement in validation [@warstadt2020blimp]. Overall accuracy:

    | System | BLiMP overall |
    |---|---|
    | Humans | 88.6% |
    | GPT-2 | 83.0% |
    | LSTM | 69.8% |
    | Transformer-XL | 69.6% |
    | 5-gram | 61.2% |

    - Island effects were hardest; NPI licensing and quantifiers were also hard.
    - The authors' log-linear extrapolation put the data the LSTM and Transformer-XL
      models would need for human-level island and NPI performance at well over 10^20
      tokens. [corrected by verifier]

    [Marr:C] [Evidence:computational]
34. **SyntaxGym.** Twenty model and training-data combinations were tested on 34
    test suites [@hu2020systematic].
    - Architecture mattered more than training-data size (1M–40M words).
    - Perplexity dissociated from syntactic generalisation.

    [Marr:C] [Evidence:computational]
35. **Architecture with explicit syntax.** Recurrent neural network grammars, which build
    explicit syntactic structure, beat matched LSTMs on NPI licensing and filler–gap
    dependencies and learned several island constraints [@wilcox2019structural].
    [Marr:A] [Evidence:computational] Linking inference: architectures that encode tree
    structure perform better.
36. **What induces hierarchical inductive biases.** Model depth matters more than width,
    and pretraining on child-directed speech induces a hierarchical bias with about an
    order of magnitude less data than typical corpora [@mueller2023plant]. The models were
    T5-style encoder–decoder Transformers pretrained on 5 million words of English
    child-directed speech (CHILDES) and then fine-tuned on ambiguous examples. On question
    formation the best (8-layer) model chose the main auxiliary in 0.73 of generalisation
    items (2-layer: 0.49), a majority rather than a consistent preference; web text and
    Simple Wikipedia needed 100 million words, and Wikipedia 1 billion, to reach "well over
    50%". On passivisation (0.99) every pretraining corpus was at or near ceiling from 10
    million words, so the data advantage rests on question formation (see the addendum,
    S14). [corrected by verifier] Related work is in note 09. [Marr:C]
    [Evidence:computational]
37. **Structural probe.** A linear transformation of ELMo and BERT embeddings makes
    squared L2 distance approximate parse-tree distance, and squared norm approximate tree
    depth; baselines did not show this [@hewitt2019structural]. [Marr:A]
    [Evidence:computational]
38. **Emergent structure in BERT.** Individual attention heads track specific syntactic
    relations (for example direct objects and determiners), and tree structure is linearly
    recoverable from embeddings [@manning2020emergent]. [Marr:A] [Evidence:computational]
39. **Layer ordering.** BERT's layers encode part of speech, parsing, named entities,
    semantic roles and coreference in roughly the order of the classical NLP pipeline
    [@tenney2019bert]. [Marr:A] [Evidence:computational]
40. **Polar probe.** A probe that reads relation type and direction from the angle and
    distance between word representations recovers dependency labels and direction,
    nearly doubling the structural probe's performance on these measures
    [@diegosimon2024polar]. [Marr:A] [Evidence:computational]
41. **Number and syntax units.** In a trained LSTM language model, ablating two
    long-range number units (one singular, one plural) brought agreement in incongruent
    conditions to near chance (for example, from 87.2% to 54.2%) [@lakretz2019emergence].
    - A separate "syntax" unit tracked the subject–verb dependency and gated the number
      units.
    - Short-range units were not syntax-sensitive.

    [Marr:A] [Evidence:computational]
42. **Nested dependencies.** The sparse long-range mechanism predicted failure on nested
    constructions.
    - LSTM language models scored below chance on the embedded long-range dependency,
      where humans scored above chance [@lakretz2021mechanisms].
    - Transformer language models were near-perfect on short embedded dependencies but
      fell below chance when only three words lengthened the embedded dependency
      [@lakretz2022transformers]. The drop was below chance in one incongruent condition
      (PSP) for the causal models and in both incongruent conditions for the masked
      models; all models stayed above chance on the main dependency. This is a
      behavioural result: the study reports no transformer mechanism that predicts it
      (see the addendum, R64). [corrected by verifier]

    [Marr:A] [Evidence:computational] (cross-reference 10, 02)
43. **Causal mediation.** Causal-mediation analysis of transformer language models found
    two distinct mechanisms for subject–verb agreement, depending on the syntactic
    structure of the sentence. Larger models did not necessarily show stronger syntactic
    preferences [@finlayson2021causal]. [Marr:A] [Evidence:computational]
44. **AlterRep counterfactuals.** These intervene on BERT's representation of whether a
    word is inside a relative clause. Agreement predictions changed in the direction
    grammar predicts, so the model uses relative-clause boundary information
    [@ravfogel2021counterfactual]. [Marr:A] [Evidence:computational]
45. **Amnesic probing.** Removing a linguistic property from the representation and
    measuring the effect on predictions shows that high probe accuracy does not imply the
    property is used [@elazar2021amnesic]. [Marr:A] [Evidence:computational]
46. **Critique: control tasks.** Expressive probes reach high accuracy on control tasks
    that assign random labels to word types, so probe accuracy alone does not show what a
    representation encodes. Hewitt and Liang propose selectivity, the gap between task and
    control accuracy, as the measure [@hewitt2019designing]. [Marr:A]
    [Evidence:computational]
47. **Critique: probing reviewed.** Belinkov's review distinguishes information a probe can
    decode from information the model uses: a probe shows a correlation between the
    representations and a property, not that the model uses the property. Interventions on
    the representations, such as amnesic probing, are the advances he reviews for testing
    use [@belinkov2022probing]. [corrected by verifier] [Marr:A] [Evidence:review]
48. **Critique: Jabberwocky probing.** Two syntactic probes trained on ordinary sentences
    were tested on Jabberwocky sentences, which are syntactically well formed but
    semantically meaningless, using BERT, GPT and RoBERTa representations
    [@maudslay2021syntactic].
    - The probes did worse in every setting; for one probe, UUAS (undirected unlabelled
      attachment score) fell by 15.4 points on average.
    - In most cases the probes still beat the baselines, but their lead shrank
      substantially, for example by 53% for BERT with one probe.
    - The authors conclude that semantic cues in the training data mean syntactic probes
      do not properly isolate syntax. [corrected by verifier]

    [Marr:A] [Evidence:computational]
49. **Critique: probing without use.** Models encode linguistic properties even when the
    training task does not need them, and even when the properties are random noise in the
    data. This calls "into question the interpretation of absolute claims on probing tasks"
    [@ravichander2021probing]. [Marr:A] [Evidence:computational]
50. **Critique: shuffled word order.** Models pretrained on text with shuffled word order
    still did well on many downstream tasks after fine-tuning, and performed surprisingly
    well on some parametric syntactic probes, in some cases almost matching the model
    pretrained on natural word order. Non-parametric probes (minimal-pair agreement
    stimuli) did show them markedly worse. Parametric probe success can therefore arise
    without word-order-sensitive syntax [@sinha2021masked]. [corrected by verifier]
    [Marr:A] [Evidence:computational]
51. **Synthesis.** Linzen and Baroni survey representative studies of deep networks'
    syntactic abilities and discuss what they imply for theoretical linguistics, including
    acquisition debates [@linzen2021syntactic]. [Marr:C/A] [Evidence:review]

#### Inferences

- **What the evidence shows at C and A.** At the C level, trained language models show
  substantial structure-sensitivity. At the A level, the best causal evidence (findings
  41, 43, 44) shows specific, sparse, construction-dependent mechanisms that use hierarchical
  information. [Marr:A]
- **What the evidence does not show.** It does not yet show a recursive, unbounded
  procedure. The documented mechanism has a capacity of one long-range dependency and fails
  on nesting (finding 42). [Marr:A]
- **Two readings remain open.**
  1. These mechanisms are a bounded approximation to a symbolic grammar, as a
     performance system would be.
  2. They are a different, non-recursive solution that coincides with grammar on common
     constructions.

  Note 12's causal-abstraction methods are the tools for deciding between them.
  [Marr:A]
- **The critiques narrow the probing evidence.** Findings 46–50 limit purely correlational
  probing claims, so intervention studies should carry the evidential weight. [Marr:A]

#### Gaps

- Exact UUAS figures for Hewitt and Manning's structural probe were not extracted.
- No published causal-intervention study was found showing a recursive mechanism (one
  that handles two or more nested long-range dependencies) in any trained language model.
- BLiMP figures for 2024–2026 instruction-tuned and reasoning models were not collected.

### KQ4. How are 2024–2026 reasoning models trained, and does reinforcement learning add new reasoning or reweight existing outputs?

#### Takeaway

Current reasoning models are pretrained transformers further trained by policy-gradient
reinforcement learning against a rule-based checker, usually a final-answer match or code
tests. This is "reinforcement learning with verifiable rewards" (RLVR). The checker is a
symbolic component that sits outside the network during training.

The evidence on what RL adds is split. Several studies find that RL reweights reasoning
paths already present in the base model:

- the base model matches or beats the RL model at large pass@k;
- random rewards help for some base models;
- a single training example suffices.

Others report that prolonged RL extends the set of problems the base model can solve.

#### Cited findings

52. **DeepSeek-R1-Zero.** It was trained with GRPO on DeepSeek-V3-Base using only
    rule-based accuracy and format rewards [@guo2025deepseekr1].
    - Neural reward models (outcome and process) were avoided because of reward hacking.
    - AIME 2024 pass@1 rose from 15.6% to 77.9% (Nature version); DeepSeek-R1 reached
      79.8%.
    - Reported limitations: readability, language mixing, structured output, tool use,
      token efficiency and prompt sensitivity.
    - Attempts with process reward models and Monte Carlo tree search did not succeed.

    [Marr:C] [Evidence:computational]
53. **DeepSeek-R1 on its base model.** The authors attribute the gains partly to the base
    model. They write that "pre-trained checkpoints inherently have substantial potential
    for complex reasoning tasks", and place the key to unlocking it in hard reasoning
    questions, a reliable verifier and enough RL compute. Their supplementary material adds
    that the base model had been exposed to a significant volume of reasoning-trace data,
    "from which reinforcement learning can effectively identify and optimize high-quality
    outputs". The supplementary material also reports a control meant to show that
    reasoning strategies develop without such exposure: RL on Qwen2-Math-7B, a base model released before the first
    reasoning model, outperformed non-reasoning baselines on AIME [@guo2025deepseekr1].
    [corrected by verifier] [Marr:A] [Evidence:computational]
54. **GRPO (preprint).** GRPO (group relative policy optimisation) was introduced with
    DeepSeekMath, which reached 51.7% on MATH [@shao2024deepseekmath]. [Marr:A]
    [Evidence:computational]
55. **Process and outcome supervision.**
    - Process supervision, with step-level human labels (PRM800K, about 800,000 labels),
      beat outcome supervision for training reward models; best-of-N with the process
      reward model solved 78% of a representative MATH subset [@lightman2024lets].
    - Earlier, training verifiers to rank sampled solutions on GSM8K (8.5K problems)
      scaled better than fine-tuning alone (preprint) [@cobbe2021training].

    [Marr:A] [Evidence:computational]
56. **RLVR named.** The term "reinforcement learning with verifiable rewards"
    was introduced in the Tülu 3 post-training report [@lambert2024tulu]. [Marr:A]
    [Evidence:computational]
57. **RL stays within the base model's boundary.** On math, code and visual reasoning, RL
    models beat their base models at small k, but base models win at large k. Yue et al.
    conclude that RLVR does not elicit new reasoning patterns beyond the base model
    [@yue2025does].
    - Six RLVR algorithms behaved similarly.
    - Distillation from a stronger model, unlike RLVR, could add new patterns.

    [Marr:C] [Evidence:computational]
58. **Challenge: prolonged RL.** ProRL trained DeepSeek-R1-Distill-Qwen-1.5B with
    prolonged RL, KL control and reference-policy resets [@liu2025prorl]. On several
    tasks the RL model beat its base at all pass@k, including tasks the base model never
    solved at any k. Gains in the reasoning boundary were largest where the base model was
    weakest; on some tasks where the base was already strong, particularly in maths,
    pass@128 fell or stayed level, as Yue et al. report. [corrected by verifier] Wen et al.
    argue that pass@k over-credits lucky final answers. On a chain-of-thought-aware metric
    (CoT-Pass@K), RLVR extends the boundary [@wen2026reinforcement]. [Marr:C] [Evidence:computational]
59. **Spurious rewards.** On Qwen2.5-Math-7B, random rewards improved MATH-500
    by 21.4 points, against 29.1 for correct rewards [@shao2025spurious].
    - The authors trace this to a clipping bias in GRPO that amplifies a pretrained
      behaviour (code-style reasoning, from 65% to over 90% of outputs).
    - The effect did not hold for Llama 3 or OLMo 2.

    [Marr:A] [Evidence:computational]
60. **One training example.** RLVR with a single training example raised
    Qwen2.5-Math-1.5B on MATH-500 from 36.0% to 73.6%; the authors estimate that 8.6
    points of this gain go beyond format correction. Similar gains held for other models
    and for both GRPO and PPO [@wang2025reinforcement]. [corrected by verifier]
    [Marr:C] [Evidence:computational]
61. **RL converges on a pretraining distribution.** In 150M- and 1B-parameter models
    pretrained from scratch on controlled mixtures of open maths datasets, RL post-training
    converged on the output format of one pretraining distribution and suppressed the
    others; which distribution won depended on model scale [@zhao2025echo]. [corrected by
    verifier] Whether a base model improves under RL depends on whether it already
    shows behaviours such as verification and backtracking; priming with examples of those
    behaviours, even with wrong answers, enables improvement
    [@gandhi2025cognitive]. [Marr:A] [Evidence:computational]

#### Inferences

- **The checker is symbolic.** The reward in RLVR is a symbolic checker: exact-match on
  answers, unit tests, or a formal proof kernel (KQ5). The training loop is therefore a
  generate-and-test architecture in which the test is sound by construction. This is the
  structure the LLM-Modulo position (note 11) recommends, moved from inference time to
  training time. [Marr:A]
- **The reweighting evidence is mostly a C-level argument.** Findings 53, 57 and 59–61
  are mostly behavioural (pass@k curves, reward ablations); only the clipping-bias account
  in finding 59 is a mechanism. They fit the reading that RL selects among solution
  procedures already present rather than constructing new symbolic machinery. The
  challenge results (finding 58) are not yet matched by mechanistic evidence either way.
  [Marr:C/A]

#### Gaps

- No mechanistic study was found that compares the internal procedures of a base model and
  its RLVR descendant on the same problems.
- The Nature page for DeepSeek-R1 could not be fetched directly; figures are from the
  arXiv version labelled as the Nature version.

### KQ5. The 2025 olympiad-level proof results, and how much of the verification lives in symbolic components

#### Takeaway

The 2024–2025 olympiad results divide into two families.

- **Formal systems.** AlphaGeometry, AlphaProof, Seed-Prover and Aristotle search for
  proofs that a symbolic engine or the Lean kernel checks, so correctness is guaranteed by
  the symbolic component.
- **Natural-language systems.** Gemini Deep Think and OpenAI's experimental model wrote
  informal proofs judged by human graders. The Huang–Yang pipeline and DeepSeekMath-V2 also
  write informal proofs, with self-verification by the language model; their IMO 2025
  scores rest on the authors' own assessment (for DeepSeekMath-V2, by the authors'
  mathematical experts). [corrected by verifier]

In July 2025 both families reached gold-medal-equivalent scores at IMO 2025. The
natural-language results are the stronger challenge to the claim that sound reasoning
needs an external verifier, but they are announced in non-peer-reviewed form and are not
guaranteed correct. Independent full-proof grading shows a persistent gap between
final-answer accuracy and proof validity.

#### Cited findings

62. **AlphaGeometry.** A language model proposes auxiliary constructions, and a symbolic
    deduction engine (deductive database plus algebraic reasoning, DD+AR) carries out all
    deduction steps. It solved 25 of 30 problems on IMO-AG-30, on problems translated by
    hand into a specialised geometry language [@trinh2024solving]. AlphaGeometry 2 raised
    the solve rate on 2000–2024 IMO geometry problems to 84% (preprint)
    [@chervonyi2025gold]. [Marr:A] [Evidence:computational]
63. **Wu's method.** Wu's algebraic method combined with DD+AR reached 21 of 30 with no
    learned component, and adding it to AlphaGeometry reached 27 of 30 (preprint)
    [@sinha2024wus]. [Marr:A] [Evidence:computational]
64. **AlphaProof.** AlphaProof searches for proofs in Lean, with every proof checked by
    the Lean kernel, and trains by reinforcement learning on auto-formalised problems
    [@hubert2025olympiad].
    - At IMO 2024 it solved three of the five non-geometry problems.
    - Together with AlphaGeometry 2 it reached silver-medal standard.
    - The IMO problem statements were formalised by hand.

    [Marr:A] [Evidence:computational]
65. **Gemini Deep Think at IMO 2025 (non-peer-reviewed).** An advanced Gemini Deep Think
    model scored 35 of 42 (five of six problems), writing natural-language proofs within
    the 4.5-hour limit. IMO coordinators graded and certified the proofs
    (DeepMind blog) [@luong2025advanced]. [Marr:C] [Evidence:computational]
66. **OpenAI's experimental model at IMO 2025 (non-peer-reviewed).** It also scored 35 of
    42 [@bechard2025openai].
    - It worked in two 4.5-hour sessions without tools or the internet.
    - Its proofs were graded by three former IMO medallists, not by official IMO graders.
    - The source is a journalist's report.

    [Marr:C] [Evidence:computational]
67. **Huang–Yang pipeline (preprint).** A model-agnostic verification-and-refinement
    pipeline, in which the language model generates, critiques and revises its own proofs,
    solved five of the six IMO 2025 problems with each of Gemini 2.5 Pro, Grok-4 and GPT-5,
    on the authors' own assessment: they offer the verbatim proofs as the primary evidence
    and report no independent grading [@huang2025winning]. The comparison figures of 31.6%,
    21.4% and 38.1% are MathArena's independent, human-graded best-of-32 results for the
    same models. GPT-5 was released after the competition, and the first Gemini solutions
    to Problems 1 and 2 used general hints (later reproduced without them). [corrected by
    verifier] [Marr:A] [Evidence:computational]
68. **Formal systems at IMO 2025 (preprints).**
    - Seed-Prover is a Lean prover with a dedicated geometry engine (Seed-Geometry). From
      IMO 2025 statements formalised by human experts, it proved four of the six problems
      by the submission deadline and a fifth (Problem 1) after it; three of these proofs
      needed a "heavy" search setting that runs for days. It proved 78.1% (121 of 155) of
      formalised past IMO problems and saturated MiniF2F (99.6% on the test split)
      [@chen2025seedprover]. [corrected by verifier]
    - Aristotle combines Lean proof search, informal lemma generation and a geometry
      solver. It reported formally verified gold-medal-equivalent IMO 2025 solutions
      [@achim2025aristotle].

    [Marr:A] [Evidence:computational]
69. **DeepSeekMath-V2 (preprint).** It trains a language-model proof verifier and uses
    it as the reward for a proof generator. It reported gold-level IMO 2025 performance
    and 118 of 120 on Putnam 2024 [@shao2025deepseekmathv2]. [Marr:A] [Evidence:computational]
70. **Independent proof grading.**
    - The Open Proof Corpus (ICLR 2026) collected more than 5,000 human-evaluated LLM
      proofs and found a gap between final-answer accuracy and proof validity
      [@dekoninck2025open].
    - Full-proof grading on USAMO 2025 found low scores (preprint) [@petrov2025proof].
    - MathArena reported top models below 40% on IMO 2025 at the time of its evaluation
      [@balunovic2025matharena].

    [Marr:C] [Evidence:computational]

#### Inferences

- **Formal systems: verification lives in the symbolic component.**
  - In the formal systems, all correctness guarantees come from the Lean kernel or the
    geometry engine.
  - The learned component proposes constructions, tactics or lemmas.
  - Statements are formalised by hand or automatically, and auto-formalisation is itself
    unverified with respect to the informal problem.
  - For geometry, a learning-free symbolic method comes close to the hybrid (finding 63).

  [Marr:A]
- **Natural-language systems: verification is not symbolic, and not guaranteed.**
  - Correctness is established after the fact by human graders or, for the Huang–Yang
    pipeline, by the authors' own presentation of the proofs. [corrected by verifier]
  - The Huang–Yang pipeline and DeepSeekMath-V2 add an internal generate–verify–revise
    loop in which the verifier is a learned model, not a sound checker.
  - These systems are the clearest challenge to the claim that LLM self-verification is
    unreliable (note 11). They are not yet peer-reviewed, and nothing guarantees their
    correctness.

  [Marr:A]
- **What the gold-medal claim can show.** Gold-medal scores are C-level facts about a
  single competition. They do not show which procedure produced the proofs, or how
  reliably it does so on unseen problems (finding 70). [Marr:C]

#### Gaps

- No peer-reviewed paper on the IMO 2025 natural-language results (DeepMind or OpenAI)
  was found as of December 2026.
- OpenAI's result is documented here only through journalism.
- Seed-Prover, Aristotle and DeepSeekMath-V2 are preprints.
- Exact final scores in Petrov et al. (2025) were not re-extracted for this note.

### KQ6. What Kambhampati and colleagues argue about reasoning traces and intermediate tokens, and whether this should move the architectural boundary drawn in 09 and 11

#### Takeaway

The Kambhampati group argues that the intermediate tokens of reasoning models should not be
read as reasoning traces, for three reasons:

- models trained on corrupted or invalid traces perform about as well;
- trace length does not track problem complexity;
- trace correctness and answer correctness come apart.

Independent faithfulness studies from other groups agree that traces often omit the
factors that drive answers. The boundary in 09 and 11, that sound guarantees require an
external verifier, is therefore not moved by trace evidence. Trace evidence is weak evidence
about the algorithm in either direction. The olympiad results in KQ5 are the stronger
challenge.

#### Cited findings

71. **The position (ICML 2026 position paper).** Kambhampati et al. argue that
    intermediate tokens should not be anthropomorphised as "reasoning" or "thinking"
    traces, and that doing so misleads evaluation and design [@kambhampati2025stopa]. A
    peer-reviewed companion argues that reasoning-model gains come from generate-and-test
    against verifiers during training and inference, not from human-like reasoning
    [@kambhampati2025reasoning]. [Marr:A] [Evidence:theoretical]
72. **Invalid traces work as well.** Transformers were trained on formally verifiable A*
    search traces versus corrupted traces unrelated to the problem
    [@valmeekam2025beyond].
    - Accuracy was similar, and the corrupted-trace models sometimes generalised better
      out of distribution.
    - GRPO raised answer accuracy without raising trace validity.

    [Marr:A] [Evidence:computational]
73. **Trace length does not track complexity (preprint).** In maze tasks, A*-trace length
    correlated only loosely with problem complexity and tracked distance from the training
    distribution [@palod2025performative]. [Marr:A] [Evidence:computational]
74. **Trace interpretability and accuracy come apart (ACL 2026).** In trace
    distillation, correct traces led to correct answers in only 28% of cases. DeepSeek-R1
    traces gave the best performance but were rated least interpretable
    [@bhambri2025interpretable]. [Marr:A] [Evidence:computational]
75. **Planning results (cross-reference 11).**
    - Chain-of-thought gains in Blocksworld depended on highly problem-specific exemplars
      and disappeared as problem size grew [@stechly2024chain].
    - o1 improved substantially on PlanBench but degraded on larger and obfuscated
      instances and gave no correctness guarantee (preprint) [@valmeekam2024llms].
    - Self-verification was unreliable, while sound external verifiers were effective
      [@stechly2025self].

    [Marr:C] [Evidence:computational]
76. **Unfaithful traces.**
    - Chain-of-thought explanations systematically omit biasing features that change
      answers [@turpin2023language].
    - Reasoning models acknowledged hints they used in fewer than 20% of cases in many
      settings (preprint) [@chen2025reasoning].

    [Marr:A] [Evidence:computational]
77. **What intermediate tokens add computationally.**
    - Theory shows that, under standard complexity conjectures, a linear number of
      intermediate steps (with projected pre-norm) adds the ability to recognise all
      regular languages, which transformers answering immediately lack, while keeping them
      within the context-sensitive languages; a polynomial number (with generalised
      pre-norm) gives exactly the class P [@merrill2024expressive]. [corrected by verifier]
    - Meaningless filler tokens can replace chain-of-thought on some parallelisable
      3SUM-like tasks, but learning to use them needs dense supervision (COLM 2024)
      [@pfau2024lets].

    [Marr:A] [Evidence:formal]

#### Inferences

- **Tokens as working memory.** The expressivity result (finding 77) gives
  intermediate tokens a role as an external, serial working memory. That makes a
  reasoning model a sequential machine with a scratchpad. The open question is whether
  what is written there is a symbolic derivation the system depends on (findings 72 and
  74 suggest often not). [Marr:A]
- **Where this leaves the boundary.** The boundary in 09 and 11 concerns sound guarantees
  and systematic generalisation outside the training distribution. Kambhampati's critique
  does not touch the C-level olympiad results. It does undercut the inference from
  human-readable traces to a human-like reasoning algorithm. The boundary should be
  qualified, not withdrawn, in two ways. [Marr:C/A]
  1. Learned self-verification has reached competition-level C performance on
     natural-language proofs (findings 65–69).
  2. No result shows that it carries guarantees.

#### Gaps

- No study was found that applies the corrupted-trace manipulation (finding 72) to a
  frontier reasoning model on olympiad proofs.
- Pfau et al. (2024) is confirmed as a COLM 2024 paper (OpenReview); no gap remains on
  its status. [corrected by verifier]

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| [@furrer2020compositional] | SCAN, CFQ fine-tuning | T5 (base to 11B) | pretraining vs specialised architectures | add-jump 99.5%; length 2.0%; CFQ MCD 40.9% | pretraining helps lexical recombination, not length or MCD | C | single study (preprint) |
| [@zhou2023least] | SCAN, least-to-most prompting | code-davinci-002 | decomposition + mapping prompts; Python expressions | ≥99% all splits; chain of thought 16% | network executes a supplied decomposition procedure | C/A | single study |
| [@drozdov2023compositional] | CFQ MCD, COGS, dynamic least-to-most | Codex | prompted syntactic parse + exemplar selection | CFQ 95.0%; COGS 99.2% | syntactic decomposition is the working component | C/A | single study |
| [@qiu2022improving] | SCAN, COGS, GeoQuery, SMCalFlow-CS | T5 + CSL | grammar-induced data augmentation | SCAN ≥99.2% all splits; COGS 99.5% | an induced QCFG supplies compositional coverage | A | single study |
| [@shaw2021compositional] | SCAN, GeoQuery | NQG-T5 | grammar parser + T5 | 100% on SCAN splits | hybrid with grammar solves splits | A | replicated (as baseline) |
| [@weissenhorn2022compositional] | COGS | AM parser | compositional semantic parser | solves COGS | compositionality built in | A | single study |
| [@kim2022uncontrolled] | COGS lexical exposure | T5 | novel strings / novel embeddings | 83.3% → 64–69% → about 6–32% | pretrained success inflated by lexical exposure | C | single study (preprint) |
| [@li2023slog] | SLOG structural generalisation | Transformer, T5, LLaMA, AM parser | 17 structural cases | Transformers 27–41%; centre embedding 0%; AM 70.8% | structural generalisation remains hard without built-in structure | C | single study |
| [@wu2023recogs] | ReCOGS | seq2seq baselines | semantically equivalent logical forms | some "impossible" COGS splits become tractable | part of COGS failure is format artefact | C | single study |
| [@warstadt2020blimp] | BLiMP minimal pairs | n-gram, LSTM, TXL, GPT-2 | 67 paradigms | GPT-2 83.0% vs human 88.6%; islands hardest | partial C-level syntactic competence | C | replicated (widely used) |
| [@hewitt2019structural] | structural probe | ELMo, BERT | linear distance probe | tree distance and depth recoverable | tree geometry decodable | A | replicated; contested by probing critiques |
| [@lakretz2019emergence] | number units ablation | LSTM language model | single-unit ablation | agreement to near chance in incongruent conditions | sparse, gated number mechanism | A | replicated in extensions; capacity-limited |
| [@ravfogel2021counterfactual] | AlterRep counterfactuals | BERT | intervene on relative-clause encoding | agreement shifts as grammar predicts | causal use of hierarchical information | A | single study |
| [@maudslay2021syntactic] | Jabberwocky probing | BERT etc. | meaningless but grammatical input | one probe: UUAS −15.4 (mean); lead over baselines cut, e.g. −53% for BERT | probes do not fully isolate syntax | A | single study |
| [@guo2025deepseekr1] | RL with verifiable rewards | DeepSeek-V3-Base | GRPO, rule-based rewards | AIME 2024 15.6% → 77.9% | symbolic checker as training signal | C | single study (Nature) |
| [@yue2025does] | pass@k boundary | several base/RL pairs | compare at large k | base wins at large k | RL reweights existing procedures | C | contested |
| [@trinh2024solving] | IMO-AG-30 | AlphaGeometry | language model + DD+AR | 25/30 | deduction done by symbolic engine | A | replicated (AG2) |
| [@hubert2025olympiad] | IMO 2024, Lean | AlphaProof | RL proof search, kernel-checked | 3/5 non-geometry; silver with AG2 | guarantees from Lean kernel | A | single study (Nature) |
| [@luong2025advanced] | IMO 2025, natural language | Gemini Deep Think | informal proofs, 4.5 h | 35/42, certified by coordinators | C-level success without formal verifier | C | non-peer-reviewed |
| [@valmeekam2025beyond] | corrupted traces | transformers on A* | train on invalid traces | similar accuracy; GRPO no gain in validity | traces not reliable algorithm evidence | A | single study (TMLR) |

## Challenges and responses

Each challenge is stated with the finding numbers above; the reply follows.

1. **"Pretrained or prompted models solve SCAN, CFQ and COGS"** (findings 2–12)
   [@zhou2023least; @drozdov2023compositional; @qiu2022improving]. *Replies:* lexical
   exposure inflates scores [@kim2022uncontrolled]; structural splits stay hard without
   built-in structure [@yao2022structural; @li2023slog]; near-ceiling systems contain
   grammars or decompositions [@weissenhorn2022compositional; @shaw2021compositional];
   the prompted results carry a test-leakage risk that the authors flag, though they
   argue against memorisation [@drozdov2023compositional]. [corrected by verifier]
   *Residual:* in prompting, the network executes the decomposition itself, so the camp
   must say whether executing a supplied procedure counts as systematicity.
2. **"COGS structural failures are artefacts"** [@wu2023recogs; @bruns2025exploring];
   variable-free forms raised SLOG scores to about 72% (finding 15). *Replies:* ReCOGS
   remains "very challenging"; deeper centre embedding stays below 10% even with
   variable-free forms [@li2023slog]; the RASP result shows a procedure exists, not that
   training finds it.
3. **"Meta-learning or pretraining yields systematicity"** [@lake2023human;
   @russin2024frege] (note 09). *Reply:* systematicity that depends on the training
   distribution does not meet the challenge [@goodale2026fodor; @woydt2025fodor;
   @fodor1990connectionism].
4. **"Language models represent hierarchical syntax"** (findings 37–44)
   [@hewitt2019structural; @manning2020emergent; @lakretz2019emergence;
   @ravfogel2021counterfactual; @diegosimon2024polar]. *Replies:* probing critiques
   [@hewitt2019designing; @maudslay2021syntactic; @ravichander2021probing;
   @sinha2021masked; @belinkov2022probing]; the causal mechanisms found are bounded and
   fail on nesting [@lakretz2021mechanisms; @lakretz2022transformers]; gaps persist on
   islands and NPIs [@warstadt2020blimp]; acquisition-data and impossible-language
   arguments (note 10). *Residual:* interventions show causal use of hierarchical
   information, which is more than correlation.
5. **"RL with verifiable rewards produces reasoning"** [@guo2025deepseekr1;
   @liu2025prorl; @wen2026reinforcement]. *Replies:* the reward is a symbolic checker;
   gains largely reweight the base model's existing procedures [@yue2025does;
   @shao2025spurious; @zhao2025echo]; DeepSeek's authors credit the pretrained base's
   potential, alongside hard questions and a reliable verifier, and report a control
   against exposure to reasoning traces [@guo2025deepseekr1]. [corrected by verifier]
6. **"Language models now write olympiad-gold proofs"** [@luong2025advanced;
   @bechard2025openai; @huang2025winning; @shao2025deepseekmathv2]. *Replies:* the formal
   successes put guarantees in Lean or geometry engines [@trinh2024solving;
   @hubert2025olympiad; @chen2025seedprover; @achim2025aristotle]; a learning-free method
   nearly matches AlphaGeometry [@sinha2024wus]; independent grading shows gaps between
   answers and proof validity [@dekoninck2025open; @petrov2025proof]; the natural-language
   claims are non-peer-reviewed. *Residual:* these results are the most direct challenge
   to the claim that LLM self-verification is unreliable, and no published reply
   addressing them specifically was found.
7. **"Traces show the reasoning."** *Replies:* [@kambhampati2025stopa;
   @valmeekam2025beyond; @bhambri2025interpretable; @turpin2023language;
   @chen2025reasoning].

## Internal debates

- **Implementation versus elimination.** Fodor and Pylyshyn allow networks that implement
  a classical architecture [@fodor1988connectionism]. Smolensky et al. argue for
  compositional structure encoded in vectors [@smolensky2022neurocompositional],
  developing the tensor-product approach whose earlier version Fodor and McLaughlin
  rejected as not explaining systematicity [@fodor1990connectionism]. [corrected by
  verifier] The KQ3 causal findings, and future causal-abstraction work
  (note 12), are where this debate becomes empirical. Cross-reference 13.
- **Guarantee versus profile.** One side treats systematicity as an architectural
  guarantee [@goodale2026fodor]. The other measures it behaviourally against human
  performance [@lake2023human]. Kim et al. occupy a middle position: they hold models to
  a behavioural test, but one that controls lexical exposure [@kim2022uncontrolled].
- **Do language models bear on linguistic theory at all?** Linzen and Baroni review the
  case that they do [@linzen2021syntactic]. Symbolic linguists dispute it on grounds of
  acquisition data and impossible languages (note 10). Pavlick argues that it is
  premature to rule them out as models of human language understanding
  [@pavlick2023symbols]. Quilty-Dunn et al. supply the LoT feature list, which they say a
  network implementation of a LoT should aim for [@quiltydunn2023best]. [corrected by
  verifier]
- **Hybrids as vindication or concession.** One reading treats AlphaGeometry, AlphaProof and
  grammar-augmented parsers as evidence that symbols are needed (note 11). Another treats
  them as engineering conveniences that learned components may absorb. The
  natural-language IMO results sharpen this disagreement. Cross-reference 11, 21 (formal
  notation as an external symbol system).
- **Status of intermediate tokens.** Kambhampati's group denies them the status of
  reasoning traces [@kambhampati2025stopa]. Expressivity theory gives them a functional
  role as serial memory [@merrill2024expressive]. Whether that role makes a reasoning
  model a symbol-manipulating sequential machine bears on the language-of-thought versus
  natural-language question in note 15.

## Open questions

- **COGS structural cases under lexical control.** Does dynamic least-to-most prompting
  keep its accuracy on COGS structural cases when every lexical item is replaced by an
  unseen character string, following the Kim et al. protocol?
- **Frontier models on SLOG.** Do 2025–2026 reasoning models reach above 50% on SLOG's
  deeper centre-embedding cases when prompted zero-shot with the variable-free format?
- **Nested dependencies.** Can causal intervention find, in any trained language model,
  a mechanism that keeps two nested long-range agreement dependencies separate? Success
  would be both dependencies predicted above chance, and ablation of separate units
  breaking each one.
- **Reasoning-model syntax.** Does controlling for semantic plausibility (Jabberwocky
  input) remove the advantage of reasoning models over their base models on BLiMP islands
  and NPI paradigms?
- **New procedures from RLVR.** On a problem family defined by a formal grammar, does
  RLVR yield a model that solves instances its base model never solves at any k, and does
  causal analysis then show a new circuit rather than reweighting of existing ones?
- **Corrupted traces at frontier scale.** Does training a frontier-scale model on
  olympiad proofs whose intermediate steps are corrupted leave final-answer accuracy
  unchanged, as Valmeekam et al. found for A*?
- **Unverified natural-language proofs.** What fraction of gold-claimed natural-language
  IMO 2025 proofs, once formalised in Lean, pass the kernel? This tests whether learned
  self-verification has reached soundness on that set.

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual item R64 of
`workflows/residuals_triage_2026-12-07.json`. Two new works are recorded in
`bibliography/verification/20_llm_counterevidence_compositional_syntax_p90.json`. The
full-text check of Lakretz et al. (2022) is appended to its record in `_p2`, and that
record's claim fidelity changes from supported to partially. Finding 42 is qualified in
place. Challenge 4 and the *Nested dependencies* open question stand.

**R64 (check). Has any transformer mechanism been shown to predict the nested-agreement
failure reported by Lakretz et al. (2022)?**

- C1. *Outcome: confirmed for this source. The study is behavioural and reports no
  transformer mechanism.* The full text (COLING 2022, pp. 3226–3232) was read. The study
  tested English causal transformers (GPT-2 in four sizes), two masked models (RoBERTa,
  RoBERTa-Large) and two Italian transformers on two number-agreement tasks. In
  Short-Nested the embedded dependency is short; in Long-Nested a three-word prepositional
  phrase lengthens it. An English LSTM was the baseline. Agreement was scored by
  comparing the probabilities a model assigns to the correct and incorrect verb forms.
  Short-Nested error rates were close to zero. In Long-Nested, error on the embedded
  dependency was "worse than chance-level for one of the incongruent conditions ...
  consistently across all models" (PSP, with the singular inner noun between plural
  nouns) for the causal models, and in both incongruent conditions (SPS and PSP) for the
  masked models. "All models performed above chance on the main, longer, dependency."
  The Italian transformers were judged under-trained and set aside. No ablation, probing
  or intervention was run on any transformer. The Discussion says the LSTM failure "was
  predicted by the underlying neural mechanism for grammatical agreement identified in
  the models". It asks "Do transformers use syntactic-processing strategies akin to those
  emerged in RNN-LMs?" and states that "currently, the neural mechanisms underlying
  syntactic processing in transformers are poorly understood". [Marr:C]
  [Evidence:computational] [@lakretz2022transformers] Linking inference: the single-slot
  algorithm (A) rests on unit ablations in LSTMs [@lakretz2019emergence;
  @lakretz2021mechanisms]. Carrying it over to transformers is the authors' open question,
  not a result, so the transformer failure is evidence only at the computational level.
- C2. *Wording.* A universal claim ("no transformer mechanism has been shown") cannot be
  confirmed from one paper. Causal mediation analysis of GPT-2 did cover agreement within
  and across object relative clauses, but only with a short inner dependency (the
  Short-Nested type); it found structure-dependent mechanisms (finding 43) and did not test
  the Long-Nested case [@finlayson2021causal]. Searches on 2026-12-07 found no
  causal-intervention study of the Long-Nested failure. They covered OpenAlex keyword
  searches and the works citing the study's 2021 preprint (arXiv:2110.07240) and citing
  Lampinen (2024). That is a search result, not proof of absence. The supported statement is: *no transformer
  mechanism that predicts this failure was reported in the sources reviewed; the authors
  themselves call transformer syntactic mechanisms "poorly understood"*. Chapter 12's
  current wording ("no transformer mechanism in the sources reviewed here was shown to
  predict it") already matches this. The condition-specific scope of "below chance" in C1
  applies wherever the result is restated. [Marr:C]
- C3. *Challenge (charter §4.2): the zero-shot comparison.* Lampinen re-tested the
  Long-Nested stimuli that Lakretz et al. (2022) released in BIG-bench, with the same
  likelihood scoring. The models were two decoder-only transformers, Chinchilla (70B) and
  a 7B model. With no prompt, Chinchilla "exhibits worse than chance error rates in two
  difficult conditions", which reproduces the original pattern in a larger model. With a
  two-shot prompt of short nested sentences, whose lexicon did not overlap the test items,
  it beat the human error rates of Lakretz et al. (2021) "in every condition", and the
  7B model also outperformed humans. Adding a further plural prefix, a deeper nesting not
  tested in humans, "more dramatically increases model error rates in the PPSP
  condition". Error there stayed below the human error rate in the easier PSP condition.
  A reanalysis of the human data (55 participants, Italian) found that, on first
  encounter after training, humans were not clearly above chance on the hardest
  structures. The learning effect over repeated PSP trials was only marginal (β = −0.23,
  p = 0.063), which the author calls inconclusive. He concludes that large language
  models "may indeed process recursively nested grammatical structures as reliably as
  humans, when evaluated comparably". He also lists the limits: humans were tested in
  Italian and models in English; humans flagged violations while models chose a verb
  form; and "it remains to be seen" whether such models could learn these structures "from
  a human-like amount of language experience". This study is also behavioural and reports
  no mechanism. [Marr:C] [Evidence:computational] [@lampinen2024can]
  *Response.* No reply by Lakretz and colleagues was found in the citing-work searches.
  Critics of human-like grammatical competence in language models reply in general
  terms. Different prompt wordings "can contribute substantial differences" to results,
  and "while it is true that attempting several prompting styles can aid the LLMs in
  providing correct answers, it is not clear that such practice would contribute to establishing a
  fair comparison with humans", citing Lampinen. In the same study, on grammaticality
  judgments that included centre embedding, the best model (ChatGPT-4) was overall more
  accurate than 80 human participants (80% vs 76%), but only because it outperformed them
  on grammatical sentences, and its answers oscillated more [@dentella2025language].
  Lampinen's own caveat about human-like amounts of experience points to the
  acquisition-data argument recorded in note 10. *Bearing.* The below-chance transformer
  result holds for zero-shot evaluation of the models tested. With a short prompt, a
  larger decoder-only transformer outperforms the human results, and the human side of
  the contrast is itself marginal [@lakretz2021mechanisms; @lampinen2024can]. Neither
  study identifies a mechanism, recursive or otherwise. So the *Nested dependencies* open
  question, whether causal intervention can find a mechanism that keeps two nested
  long-range dependencies separate, remains open in both directions. [Marr:C]

### Round 2

Pass p91 (LLM-assisted), round 2 of the honesty and verification pass (2026-12-07),
covering items S14 and S15 of `workflows/residuals2_triage_2026-12-07.json`. One new work
is recorded in `bibliography/verification/20_llm_counterevidence_compositional_syntax_p91.json`.
The full-text check of Mueller & Linzen (2023) is appended to its record in `_p2`, whose
claim fidelity changes from supported to partially, and finding 36 is qualified in place.
The re-check of Lakretz et al. (2022) is appended to its `_p2` record with no change.
Sources read on 2026-12-07: the ACL Anthology full texts of Mueller & Linzen (2023),
Yedetore et al. (2023), Lakretz et al. (2022) and Lampinen (2024); arXiv 2305.19905 v1;
the OpenAlex list of works citing Lampinen (2024), which led to one new preprint (D6).

**S14 (consistency). Mueller and Linzen (2023): how much child-directed input, and how
strong a bias.**

- D1. *Outcome: the statement every chapter should make.* Mueller and Linzen pretrained
  T5-style encoder–decoder Transformers (span-denoising objective) from scratch on 5
  million words of English child-directed speech from CHILDES, all of that corpus they had,
  and call this "a developmentally plausible amount of data"; they give no age equivalent.
  The models were then fine-tuned on 100,000 examples consistent with both a linear and a
  hierarchical rule and tested on 10,000 items on which the rules diverge. On question
  formation the best model (8 encoder and 8 decoder layers) moved the main auxiliary in
  0.73 of generalisation items, against 0.49 for a 2-layer model (means over checkpoints
  and five fine-tuning seeds; one pretraining run per configuration). That is a majority
  preference, not consistent hierarchical generalisation. Simple Wikipedia and web text
  (C4) needed 100 million words, and Wikipedia 1 billion, to reach "well over 50%"; at 100
  million words C4 reached 0.67, and in the authors' plot it matched the 5-million-word
  result only at about 1 billion words. On passivisation the child-directed model moved
  the object in 0.99 of items, but models pretrained on every corpus were at or near
  ceiling from 10 million words (0.98–1.00 at 100 million), so that task shows little
  advantage for child-directed data. Only English, two transformations and T5-like models
  were tested [@mueller2023plant]. [Marr:C] [Evidence:computational] Linking inference: the
  rule a pretrained model adopts on ambiguous fine-tuning data (C) is taken as evidence of
  the inductive bias pretraining induced (A); no representation was examined.
- D2. *Is the amount child-sized?* Yes, on the estimate used by Yedetore et al., whose
  authors include Linzen. They trained their LSTMs and Transformers on 8.5 million words
  of CHILDES and place that "near the lower end" of the 10 to 33 million words American
  children receive by age 3 (their citation of Hart and Risley); at that scale their
  models generalised yes/no questions "in a way more consistent with an incorrect linear
  rule" [@yedetore2023poor]. [Marr:C] Mueller and Linzen's 5 million words is below that range.
  What separates both set-ups from a child's experience is the task training children do
  not receive (Mueller and Linzen's synthetic fine-tuning set; declarative–question pairs
  in Yedetore et al.'s second experiment). One further caveat: the pretraining length on
  child-directed speech was the checkpoint at which "the best performance on our syntactic
  transformations tasks is achieved", and Wikipedia models were trained for the same number
  of steps [@mueller2023plant]. *Response.* No symbolic-camp reply specific to this study
  was found. The comparison the camp draws is with children, whom Crain and Nakayama found
  to "unerringly hypothesize structure-dependent rules" between ages 3 and 5
  [@crain1987structure]; on this note's inference, a 0.73 majority preference falls short of
  that near-categorical profile, and the two child-scale studies from overlapping authors
  point in opposite directions [@yedetore2023poor; @mueller2023plant]. [Marr:C]
- D3. *Which chapters are wrong.* Chapter 00 §3.5 (around line 502) and digest 00 (around
  line 210) say the amount was "not shown to be child-sized", and Chapter 02 §3 (around
  line 262) and digest 02 (around line 176) say "whether that amount is child-sized was not
  established". Both understate what is known: the size is reported (5 million words), the
  authors call it developmentally plausible, and it is below the estimate in D2. All four
  passages also omit the 0.73 majority and the passivisation ceiling, and Chapter 02 tags
  the behavioural result [Marr:A] where it should be [Marr:C] with the linking inference
  of D1. Chapter 10 §6 (around lines 690 and 779–786, and the table rows around lines 766
  and 1035) and digest 10 give no size and state "induced a hierarchical bias" without the
  two qualifications. Chapter 09 §7 (lines 523–529) matches D1 except for one phrase: "web
  text needed about 100 million words to exceed 50%" should read "to reach 'well over 50%'
  (0.67 at 100 million words)", since in the authors' plot the 10-million-word web-text
  model is already at about 0.54. Its figures, which Chapter 09 checked against the arXiv
  version, are now recorded in the mueller2023plant record (the ACL version gives the same
  numbers). The evidence-matrix rows that cite this study (E05-03, E08-14, E09-20, E09-21,
  E12-09), and note 10's restatements in its Challenges section, carry the abstract-level
  wording only; finding 36 here is now qualified. [Marr:C]

**S15 (consistency). Lakretz et al. (2022): the scope of the below-chance transformer
result, and the zero-shot challenge.**

- D4. *Outcome: the statement every chapter should make.* Lakretz et al. tested English
  causal transformers (GPT-2 in four sizes) and masked ones (RoBERTa, RoBERTa-Large)
  zero-shot on number agreement in sentences with one centre-embedded clause, scoring which
  verb form a model assigned the higher probability. With a short embedded dependency
  (Short-Nested) error was close to zero. When a three-word prepositional phrase lengthened
  the embedded dependency (Long-Nested), error on the embedded verb was worse than chance in
  one incongruent condition (PSP, a singular inner noun between plural nouns) for the GPT-2
  models and in both incongruent conditions (SPS and PSP) for the masked models, while every
  model stayed above chance on the main dependency. Two Italian transformers were set aside
  as under-trained. The study is behavioural, and its authors call the mechanisms of
  syntactic processing in transformers "poorly understood" [@lakretz2022transformers].
  [Marr:C] [Evidence:computational] *Challenge (as in C3).* On the same stimuli and scoring,
  Chinchilla (70B) was also worse than chance zero-shot in two difficult conditions, but
  with a two-shot prompt of short nested sentences it beat the human error rates in every
  condition, and a reanalysis put first-encounter human performance on the hardest
  structures not clearly above chance [@lampinen2024can]. [Marr:C] *Response.* No reply by
  Lakretz and colleagues was found; critics of human-like grammatical competence in
  language models reply that trying several prompts need not make the comparison with
  humans fair [@dentella2025language]. The below-chance result holds for zero-shot
  evaluation of the models tested, not for transformers as such. [Marr:C]
- D5. *Which chapters are wrong.* Chapter 00 §3.5 (around line 492) says transformer models
  "fall below chance once an embedded dependency is lengthened by three words", and digest
  00 (around line 207) lists "failure on lengthened embeddings". Both drop the zero-shot
  condition, the condition-specific scope and the above-chance main dependency, and neither
  reports the challenge or the reply in D4. Chapter 02 and digest 02 do not restate this
  result (no citation of the study in either), so nothing there needs correcting. Chapters
  09 §7, 10 §8 and 12 §12.7 and digests 10 and 12 match D4; Chapter 09 §7 could add that
  all models stayed above chance on the main dependency. Digest 09 (around line 163) says
  the zero-shot result "reverses with a two-shot prompt"; Lampinen did not re-test the
  GPT-2 or RoBERTa models, so it should say that in a larger model the zero-shot pattern
  recurs and a two-shot prompt removes it. [Marr:C]
- D6. *New evidence (charter §4.2): zero-shot failure at greater depths in more models, and
  prompted parity rather than superiority.* A preprint posted on 2026-12-01 tested 12
  open-weight language models (GPT-2 in four sizes, Llama 2 and Llama 3 in two sizes each,
  OLMo, Qwen 3.5, GPT OSS and Gemma 3) and 42 online participants on subject–verb
  agreement in centre-embedded sentences of total depth 1 to 10, scoring models by which
  verb form they assigned the higher probability and humans by a forced choice between the
  two forms. Where the nouns' numbers varied at random, humans were above chance at 56 of
  65 positions (mean accuracy 0.67), whereas "most LMs performed below chance for most
  intermediate depths, especially when the total depth exceeded three"; the best model,
  Gemma 3, reached 0.59, significantly below humans. With Lampinen's eight-shot prompt,
  accuracy rose in every model but one, "but the sharp drop in accuracy rates at
  intermediate depths persisted", and the two best models became statistically
  indistinguishable from humans. GPT-2 small fine-tuned on 10,000 synthetic
  centre-embeddings of depth 1 to 5 rose from 0.49 to 0.73 mean accuracy, with "only some
  limited capacity to generalize this improvement to untrained depths (Depths 6-7)"
  [@zhang2026humanlike]. [Marr:C] [Evidence:computational] The authors argue that human
  centre-embedding difficulty is better explained by exposure statistics than by
  working-memory limits; that interpretation is reported as their claim, not adopted
  (charter §4.1), and they state that their results are "largely neutral" on whether human
  linguistic representations are recursive or hierarchical. *Bearing.* The zero-shot
  below-chance profile recurs in more models, including post-trained ones, and at
  greater depths than Lakretz et al. tested, and humans were above chance in this English
  paradigm, which differs from the Italian first-encounter reanalysis [@lampinen2024can].
  With a prompt, the best models reached human parity at these depths rather than
  exceeding humans. So neither "transformers fail where humans succeed" nor "prompted
  transformers outperform humans" holds without naming the model, the prompt and the depth.
  On this note's linking inference, the fine-tuned model's weak transfer beyond its trained
  depths (C) gives no evidence of a depth-unbounded procedure (A). [Marr:C/A] *Response.*
  The preprint is six days old and no reply was found. On this note's reading it does not
  target the competence–performance distinction as such [@chomsky1965aspects]: the authors
  argue that working-memory limits are "neither necessary nor sufficient" to explain
  centre-embedding difficulty, and say they are not denying that human linguistic
  representations are recursive. No mechanism was examined, so the *Nested dependencies*
  open question stands. [Marr:C] It is a preprint, not peer reviewed; the chapters may cite
  it only with that status.

### Round 3

Pass p92 (LLM-assisted), round 3 of the honesty and verification pass (2026-12-07),
covering items T06, T07 and T08 of `workflows/residuals3_items_2026-12-07.json`. No new
work is recorded. The lampinen2024can record (`_p90`) and the zhang2026humanlike record
(`_p91`) are extended in place, and the section 6.4 check of Yedetore et al. (2023) is
added to the three yedetore2023poor records (in the verification files of notes 02, 09
and 10); no claim fidelity changes. Sources read on 2026-12-07: the ACL Anthology full
texts of Lampinen (2024) and Yedetore et al. (2023); arXiv 2210.15303 v3; arXiv
2612.01176 v2 (Introduction, the agreement experiment and supplement S5).

**T06 (consistency). Lampinen (2024): which prompts the main result used, and how the
later preprint relates to it.**

- F1. *Outcome: the statement every chapter should make.* Lampinen re-tested the
  Long-Nested stimuli of Lakretz et al. (2022), with the same verb-likelihood scoring, in
  two decoder-only transformers, Chinchilla (70B) and a 7B model. Zero-shot, Chinchilla
  was worse than chance in two difficult conditions. The main experiments then preceded
  each test sentence with one of three two-shot prompts (two sentences of the short nested
  type) or one of three eight-shot prompts (eight sentences of varying length, "only one
  or two" of the long type), whose vocabulary "did not overlap with the test examples in
  nouns, verbs, or prepositions". With the two-shot prompts Chinchilla "performs better
  than humans in every condition" (pooled over the three prompts; "almost every
  condition" with single prompts), and it outperformed humans "in every condition with
  every eight-shot prompt"; the 7B model outperformed humans with both prompt types.
  Under the eight-shot prompts, a further plural prefix (a deeper nesting, PPSP, not
  tested in humans) raised the inner-dependency error to 0.39, still below the human
  error in the easier PSP condition. The human comparison is with the 55 Italian
  participants of Lakretz et al. (2021), tested after 40 training trials, who flagged
  violations; the reanalysis and caveats in C3 stand [@lampinen2024can]. [Marr:C]
  [Evidence:computational] C3 and D4 name only the two-shot prompt, and C3 leaves the
  deeper-nesting result without its prompt; F1 supersedes them on these points. The arXiv
  v3 preprint had one prompt of each kind and words the two-shot result more weakly
  ("comparably or better than humans in all conditions"); the chapters cite the
  published version.
- F2. *Are the two-shot and eight-shot descriptions inconsistent?* No. Lampinen used both
  kinds, and the preprint of D6 took "directly from Lampinen" the eight-shot prompt
  printed in his paper (its supplement S5.4 reproduces the eight sentences)
  [@zhang2026humanlike]. What differs is the test: synthetic centre-embeddings of total
  depth 1 to 10 instead of the Long-Nested set; 12 open-weight models instead of
  Chinchilla; and 42 English-speaking online participants choosing between two verb forms
  instead of trained Italian participants flagging violations. With the prompt the two
  best models (Llama 3 70B and Gemma 3) were statistically indistinguishable from humans
  (p = 0.09 and p = 0.61); the other ten models were not compared with humans
  individually. [Marr:C] [Evidence:computational] *Response.* Lampinen is a co-author of
  the preprint. Its authors write that in tests of shallow centre-embedding "LMs ...
  outperform humans", citing Lampinen (2024), and present their own study as a test at
  greater depths; they do not compare the two results directly. That prompted superiority
  on the Long-Nested stimuli and prompted parity at greater depths need not conflict is
  this note's inference from that framing and from the differences listed above, not the
  authors' statement (corrected in the adversarial check below). No reply by Lakretz and colleagues to
  either study was found, and the preprint, not peer reviewed, examined no mechanism.
  [Marr:C]
- F3. *Which chapters were wrong.* Chapter 12 (section 12.7 thesis, challenge,
  human-contrast and two-readings paragraphs; section 12.9; section 12.10; Summary; Open
  questions) and
  digest 12 reported only the two-shot prompt, attached the deeper-nesting result to it,
  said the prompts "shared no words" with the test items, and did not report the
  preprint; all are corrected. Chapter 09 section 7 and digest 09 named only the
  two-shot prompt and did not say that the preprint used one of Lampinen's own prompts
  or that he co-authored it; corrected. Chapter 00 section 3.5 and Chapter 10 sections 7
  and 8, with their digests, state the two-shot result as the published version does;
  Chapter 10 does not report the preprint (wording proposed to the sync stage).

**T07 (consistency). The Marr tag of Yedetore et al. (2023).**

- F4. As D2 has it, Yedetore et al.'s result is behavioural [Marr:C]. The authors'
  conclusion, that human-like generalisation needs biases stronger than those of LSTMs
  and Transformers, is algorithmic only through the linking inference that the rule a
  learner adopts on data ambiguous between a linear and a hierarchical rule reveals its
  inductive bias, by elimination over the architectures tested; no representation was
  examined [@yedetore2023poor]. [Marr:C/A] Chapter 02 (Table 2, Section 3 and its reply to
  Mahowald et al., Table 7, Summary) and digest 02 now tag it so, as Chapter 09 and
  digest 09 already did, and apply the same tag to McCoy et al. (2020) and Lan et al.
  (2024), which rest on the same inference. Chapter 10 (table C1 and digest 10) still tags
  these results [Marr:A] (wording proposed to the sync stage).

**T08 (bibliography). Yedetore et al. (2023): the 8.5-million-word figure.**

- F5. Section 6.4 of the ACL Anthology full text (p. 9378) was read: "By age 3, American
  children receive approximately 10 to 33 million words of input (Hart and Risley, 1995),
  and the 8.5 million of our training set is near the lower end of that range." The
  authors add that a training set nearer 33 million words "would have been ideal" but that
  their source "did not contain enough text to make this possible". The corpus was the
  North American English portion of CHILDES without the children's own utterances, 9.6
  million words, of which 90% was used for training (section 4.1, p. 9372)
  [@yedetore2023poor]. [Marr:C] [Evidence:computational] The check is now in each
  yedetore2023poor record, with claim fidelity unchanged (supported), not only in the
  mueller2023plant record and D2. Chapters 00, 02 and 09 state the figure correctly (8.5
  million words, which the authors place near the lower end of a three-year-old's input);
  8.5 million is just below the cited range's lower bound of 10 million, so "near the
  lower end" is the authors' wording, quoted as such.

**Adversarial check, round 3** (2026-12-07, LLM-assisted). The three sources were re-read
independently (ACL Anthology 2024.cl-4.8 and arXiv 2210.15303 v3; arXiv 2612.01176 v2;
ACL Anthology 2023.acl-long.521, sections 4.1, 6.4 and 7). F1, F4 and F5 are confirmed;
the following were corrected.

- F1 addition: Lampinen's eight-shot prompts are not all nested; section 3.3 says their
  examples were "either sentences with at least a short nested structure, or basic
  sentences with only a single noun and verb". Chapters 12 and 09 and digest 12 now say
  "mostly nested" (Chapter 12: "a prompt of grammatical example sentences", no longer
  "grammatical nested sentences"). Chapter 12 also now gives the deeper-nesting error
  (0.39) and names the condition it stayed below (the easier one without the prefix).
- F2 correction: the preprint does not compare its result with Lampinen's directly; that
  the two need not conflict is an inference. Chapters 09 and 12 and digests 09 and 12 now
  mark it as the review's inference and add that the models differ too (Chinchilla
  against 12 open-weight models), besides stimuli, human samples and tasks.
- F2 addition (charter §4.2): in the preprint's deep sentence-completion task, proprietary
  post-trained models outperformed humans at depths 2 to 4 (p = 0.010) and converged with
  them from depth 5; the authors call this a transient gap whose cause their study cannot
  resolve [@zhang2026humanlike]. [Marr:C] [Evidence:computational] The parity finding is
  therefore specific to agreement judgements. Chapter 12 now scopes its conclusion to
  agreement judgements ("was not found at greater depths" rather than "not at greater
  depths") and reports the completion result; digest 12 reports it in the
  nested-agreement challenge. The zhang2026humanlike record holds the quotation.
- F2 wording: "statistically indistinguishable from humans, not better" (Chapter 12) now
  reads "with no significant gain over them", the authors' finding ("neither the zero-shot
  nor the 8-shot evaluation conditions revealed gains relative to humans"; Llama 3 70B's
  estimate, 0.689, is above the human mean, p = 0.087).
- F4 follow-through: Chapter 02 tagged the Mueller and Linzen inference sentence [Marr:A]
  after calling it "the same linking inference" that it tags [Marr:C/A] for Yedetore et
  al.; it is now [Marr:C/A], as is the matching parenthesis in digest 02 claim 6. The Lan
  et al. sentence no longer suggests that the authors themselves apply the review's
  linking inference.

## Sources

- [@lake2018generalization] Lake, B. M., & Baroni, M. (2018). Generalization without systematicity: On the compositional skills of sequence-to-sequence recurrent networks. Proceedings of the 35th International Conference on Machine Learning (ICML 2018), PMLR 80, 2873–2882. https://proceedings.mlr.press/v80/lake18a.html. verified (also verified in note 09)
- [@keysers2020measuring] Keysers, D., Schärli, N., Scales, N., Buisman, H., Furrer, D., Kashubin, S., Momchev, N., Sinopalnikov, D., Stafiniak, L., Tihon, T., Tsarkov, D., Wang, X., van Zee, M., & Bousquet, O. (2020). Measuring compositional generalization: A comprehensive method on realistic data. International Conference on Learning Representations (ICLR 2020). arXiv:1912.09713. verified (also verified in note 09)
- [@kim2020cogs] Kim, N., & Linzen, T. (2020). COGS: A compositional generalization challenge based on semantic interpretation. Proceedings of EMNLP 2020, 9087–9105. doi:10.18653/v1/2020.emnlp-main.731. verified (also verified in note 09)
- [@furrer2020compositional] Furrer, D., van Zee, M., Scales, N., & Schärli, N. (2020). Compositional generalization in semantic parsing: Pre-training vs. specialized architectures. arXiv:2007.08970 (v3). preprint. verified
- [@herzig2021unlocking] Herzig, J., Shaw, P., Chang, M.-W., Guu, K., Pasupat, P., & Zhang, Y. (2021). Unlocking compositional generalization in pre-trained models using intermediate representations. arXiv:2104.07478. preprint. verified
- [@zhou2023least] Zhou, D., Schärli, N., Hou, L., Wei, J., Scales, N., Wang, X., Schuurmans, D., Cui, C., Bousquet, O., Le, Q., & Chi, E. (2023). Least-to-most prompting enables complex reasoning in large language models. International Conference on Learning Representations (ICLR 2023). arXiv:2205.10625. verified
- [@drozdov2023compositional] Drozdov, A., Schärli, N., Akyürek, E., Scales, N., Song, X., Chen, X., Bousquet, O., & Zhou, D. (2023). Compositional semantic parsing with large language models. International Conference on Learning Representations (ICLR 2023). arXiv:2209.15003. verified
- [@qiu2022improving] Qiu, L., Shaw, P., Pasupat, P., Nowak, P. K., Linzen, T., Sha, F., & Toutanova, K. (2022). Improving compositional generalization with latent structure and data augmentation. Proceedings of NAACL 2022, 4341–4362. doi:10.18653/v1/2022.naacl-main.323. verified
- [@qiu2022evaluating] Qiu, L., Shaw, P., Pasupat, P., Shi, T., Herzig, J., Pitler, E., Sha, F., & Toutanova, K. (2022). Evaluating the impact of model scale for compositional generalization in semantic parsing. Proceedings of EMNLP 2022, 9157–9179. doi:10.18653/v1/2022.emnlp-main.624. verified
- [@andreas2020good] Andreas, J. (2020). Good-enough compositional data augmentation. Proceedings of ACL 2020, 7556–7566. doi:10.18653/v1/2020.acl-main.676. verified
- [@akyurek2021learning] Akyürek, E., Akyürek, A. F., & Andreas, J. (2021). Learning to recombine and resample data for compositional generalization. International Conference on Learning Representations (ICLR 2021). arXiv:2010.03706. verified
- [@shaw2021compositional] Shaw, P., Chang, M.-W., Pasupat, P., & Toutanova, K. (2021). Compositional generalization and natural language variation: Can a semantic parsing approach handle both? Proceedings of ACL-IJCNLP 2021 (Long Papers), 922–938. doi:10.18653/v1/2021.acl-long.75. verified
- [@lake2023human] Lake, B. M., & Baroni, M. (2023). Human-like systematic generalization through a meta-learning neural network. Nature, 623(7985), 115–121. doi:10.1038/s41586-023-06668-3. verified (also verified in note 09)
- [@weissenhorn2022compositional] Weißenhorn, P., Donatelli, L., & Koller, A. (2022). Compositional generalization with a broad-coverage semantic parser. Proceedings of the 11th Joint Conference on Lexical and Computational Semantics (*SEM 2022), 44–54. doi:10.18653/v1/2022.starsem-1.4. verified
- [@yao2022structural] Yao, Y., & Koller, A. (2022). Structural generalization is hard for sequence-to-sequence models. Proceedings of EMNLP 2022, 5048–5062. doi:10.18653/v1/2022.emnlp-main.337. verified
- [@lindemann2023compositional] Lindemann, M., Koller, A., & Titov, I. (2023). Compositional generalization without trees using multiset tagging and latent permutations. Proceedings of ACL 2023 (Long Papers), 14488–14506. doi:10.18653/v1/2023.acl-long.810. verified
- [@an2023how] An, S., Lin, Z., Fu, Q., Chen, B., Zheng, N., Lou, J.-G., & Zhang, D. (2023). How do in-context examples affect compositional generalization? Proceedings of ACL 2023 (Long Papers), 11027–11052. doi:10.18653/v1/2023.acl-long.618. verified
- [@li2023slog] Li, B., Donatelli, L., Koller, A., Linzen, T., Yao, Y., & Kim, N. (2023). SLOG: A structural generalization benchmark for semantic parsing. Proceedings of EMNLP 2023, 3213–3232. doi:10.18653/v1/2023.emnlp-main.194. verified (also verified in note 09)
- [@wu2023recogs] Wu, Z., Manning, C. D., & Potts, C. (2023). ReCOGS: How incidental details of a logical form overshadow an evaluation of semantic interpretation. Transactions of the Association for Computational Linguistics, 11, 1719–1733. doi:10.1162/tacl_a_00623. verified
- [@bruns2025exploring] Bruns, W. (2025). Exploring compositional generalization (in COGS/ReCOGS_pos) by transformers using Restricted Access Sequence Processing (RASP). arXiv:2504.15349 (v3). preprint, single author. verified
- [@kim2022uncontrolled] Kim, N., Linzen, T., & Smolensky, P. (2022). Uncontrolled lexical exposure leads to overestimation of compositional generalization in pretrained models. arXiv:2212.10769. preprint (no peer-reviewed version found). verified
- [@hupkes2020compositionality] Hupkes, D., Dankers, V., Mul, M., & Bruni, E. (2020). Compositionality decomposed: How do neural networks generalise? Journal of Artificial Intelligence Research, 67, 757–795. doi:10.1613/jair.1.11674. verified (also verified in note 09)
- [@hupkes2023taxonomy] Hupkes, D., Giulianelli, M., Dankers, V., Artetxe, M., Elazar, Y., Pimentel, T., Christodoulopoulos, C., Lasri, K., Saphra, N., Sinclair, A., Ulmer, D., Schottmann, F., Batsuren, K., Sun, K., Sinha, K., Khalatbari, L., Ryskina, M., Frieske, R., Cotterell, R., & Jin, Z. (2023). A taxonomy and review of generalization research in NLP. Nature Machine Intelligence, 5(10), 1161–1174. doi:10.1038/s42256-023-00729-y. verified
- [@zhang2024careful] Zhang, H., Da, J., Lee, D., Robinson, V., Wu, C., Song, W., Zhao, T., Raja, P., et al. (2024). A careful examination of large language model performance on grade school arithmetic. Advances in Neural Information Processing Systems 37 (Datasets and Benchmarks), 46819–46836. doi:10.52202/079017-1485. verified
- [@balunovic2025matharena] Balunović, M., Dekoninck, J., Petrov, I., Jovanović, N., & Vechev, M. (2025). MathArena: Evaluating LLMs on uncontaminated math competitions. Advances in Neural Information Processing Systems 38 (Datasets and Benchmarks). doi:10.52202/085713-0679. arXiv:2505.23281. verified
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. Cognition, 28(1–2), 3–71. doi:10.1016/0010-0277(88)90031-5. verified (also verified in notes 01, 09)
- [@fodor1990connectionism] Fodor, J., & McLaughlin, B. P. (1990). Connectionism and the problem of systematicity: Why Smolensky's solution doesn't work. Cognition, 35(2), 183–204. doi:10.1016/0010-0277(90)90014-B. verified (also verified in notes 01, 09)
- [@marcus2001algebraic] Marcus, G. F. (2001). The Algebraic Mind: Integrating Connectionism and Cognitive Science. MIT Press. doi:10.7551/mitpress/1187.001.0001. verified (also verified in notes 01, 09)
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. Behavioral and Brain Sciences, 46, e261. doi:10.1017/S0140525X22002849. verified (also verified in note 01)
- [@goodale2026fodor] Goodale, M., & Mascarenhas, S. (2026). Fodor and Pylyshyn's systematicity challenge still stands. Transactions of the Association for Computational Linguistics, 14, 1598–1611. doi:10.1162/tacl.a.743. verified (also verified in note 09)
- [@woydt2025fodor] Woydt, T., Willig, M., Wüst, A., Helff, L., Stammer, W., Rothkopf, C. A., & Kersting, K. (2025). Fodor and Pylyshyn's legacy: Still no human-like systematic compositionality in neural networks. arXiv:2506.01820. preprint, position paper. verified (also verified in note 09)
- [@pavlick2023symbols] Pavlick, E. (2023). Symbols and grounding in large language models. Philosophical Transactions of the Royal Society A, 381(2251), 20220041. doi:10.1098/rsta.2022.0041. verified (also verified in notes 12, 13)
- [@smolensky2022neurocompositional] Smolensky, P., McCoy, R. T., Fernandez, R., Goldrick, M., & Gao, J. (2022). Neurocompositional computing: From the Central Paradox of Cognition to a new generation of AI systems. AI Magazine, 43(3), 308–322. doi:10.1002/aaai.12065. verified (also verified in notes 08, 11, 12)
- [@russin2024frege] Russin, J., McGrath, S. W., & Williams, D. J. (2026). From Frege to ChatGPT: Compositionality in language, cognition, and deep neural networks. In F. De Brigard & W. Sinnott-Armstrong (Eds.), Neuroscience and Philosophy II (pp. 373–428). MIT Press. doi:10.7551/mitpress/15862.003.0017. Preprint: arXiv:2405.15164 (2024; v2 2025). corrected (published chapter found via Crossref; was cited as a forthcoming preprint; key keeps the preprint year)
- [@linzen2016assessing] Linzen, T., Dupoux, E., & Goldberg, Y. (2016). Assessing the ability of LSTMs to learn syntax-sensitive dependencies. Transactions of the ACL, 4, 521–535. doi:10.1162/tacl_a_00115. verified (also verified in note 10)
- [@gulordava2018colorless] Gulordava, K., Bojanowski, P., Grave, E., Linzen, T., & Baroni, M. (2018). Colorless green recurrent networks dream hierarchically. Proceedings of NAACL-HLT 2018, 1195–1205. doi:10.18653/v1/N18-1108. verified (also verified in note 10)
- [@marvin2018targeted] Marvin, R., & Linzen, T. (2018). Targeted syntactic evaluation of language models. Proceedings of EMNLP 2018, 1192–1202. doi:10.18653/v1/D18-1151. verified
- [@warstadt2020blimp] Warstadt, A., Parrish, A., Liu, H., Mohananey, A., Peng, W., Wang, S.-F., & Bowman, S. R. (2020). BLiMP: The benchmark of linguistic minimal pairs for English. Transactions of the Association for Computational Linguistics, 8, 377–392. doi:10.1162/tacl_a_00321. verified
- [@hu2020systematic] Hu, J., Gauthier, J., Qian, P., Wilcox, E., & Levy, R. (2020). A systematic assessment of syntactic generalization in neural language models. Proceedings of ACL 2020, 1725–1744. doi:10.18653/v1/2020.acl-main.158. verified
- [@wilcox2019structural] Wilcox, E., Qian, P., Futrell, R., Ballesteros, M., & Levy, R. (2019). Structural supervision improves learning of non-local grammatical dependencies. Proceedings of NAACL-HLT 2019, 3302–3312. doi:10.18653/v1/N19-1334. verified
- [@mueller2023plant] Mueller, A., & Linzen, T. (2023). How to plant trees in language models: Data and architectural effects on the emergence of syntactic inductive biases. Proceedings of ACL 2023 (Long Papers), 11237–11252. doi:10.18653/v1/2023.acl-long.629. verified (full text checked in pass p91; claim qualified)
- [@hewitt2019structural] Hewitt, J., & Manning, C. D. (2019). A structural probe for finding syntax in word representations. Proceedings of NAACL-HLT 2019, 4129–4138. doi:10.18653/v1/N19-1419. verified
- [@manning2020emergent] Manning, C. D., Clark, K., Hewitt, J., Khandelwal, U., & Levy, O. (2020). Emergent linguistic structure in artificial neural networks trained by self-supervision. Proceedings of the National Academy of Sciences, 117(48), 30046–30054. doi:10.1073/pnas.1907367117. verified
- [@tenney2019bert] Tenney, I., Das, D., & Pavlick, E. (2019). BERT rediscovers the classical NLP pipeline. Proceedings of ACL 2019, 4593–4601. doi:10.18653/v1/P19-1452. verified
- [@diegosimon2024polar] Diego-Simón, P., d'Ascoli, S., Chemla, E., Lakretz, Y., & King, J.-R. (2024). A polar coordinate system represents syntax in large language models. Advances in Neural Information Processing Systems 37, 105375–105396. doi:10.52202/079017-3344. verified
- [@lakretz2019emergence] Lakretz, Y., Kruszewski, G., Desbordes, T., Hupkes, D., Dehaene, S., & Baroni, M. (2019). The emergence of number and syntax units in LSTM language models. Proceedings of NAACL-HLT 2019, 11–20. doi:10.18653/v1/N19-1002. verified
- [@lakretz2021mechanisms] Lakretz, Y., Hupkes, D., Vergallito, A., Marelli, M., Baroni, M., & Dehaene, S. (2021). Mechanisms for handling nested dependencies in neural-network language models and humans. Cognition, 213, 104699. doi:10.1016/j.cognition.2021.104699. verified (also verified in note 10)
- [@lakretz2022transformers] Lakretz, Y., Desbordes, T., Hupkes, D., & Dehaene, S. (2022). Can transformers process recursive nested constructions, like humans? Proceedings of COLING 2022, 3226–3232. https://aclanthology.org/2022.coling-1.285 (no DOI issued). verified (also verified in note 10) (full text checked in pass p90; claim qualified)
- [@lampinen2024can] Lampinen, A. K. (2024). Can language models handle recursively nested grammatical structures? A case study on comparing models and humans. Computational Linguistics, 50(4), 1441–1476. doi:10.1162/coli_a_00525. Preprint: arXiv:2210.15303. verified (pass p90)
- [@dentella2025language] Dentella, V., Günther, F., & Leivada, E. (2025). Language in vivo vs. in silico: Size matters but larger language models still do not comprehend language on a par with humans due to impenetrable semantic reference. PLoS ONE, 20(7), e0327794. doi:10.1371/journal.pone.0327794. verified (pass p90)
- [@finlayson2021causal] Finlayson, M., Mueller, A., Gehrmann, S., Shieber, S. M., Linzen, T., & Belinkov, Y. (2021). Causal analysis of syntactic agreement mechanisms in neural language models. Proceedings of ACL-IJCNLP 2021 (Long Papers), 1828–1843. doi:10.18653/v1/2021.acl-long.144. verified
- [@ravfogel2021counterfactual] Ravfogel, S., Prasad, G., Linzen, T., & Goldberg, Y. (2021). Counterfactual interventions reveal the causal effect of relative clause representations on agreement prediction. Proceedings of CoNLL 2021, 194–209. doi:10.18653/v1/2021.conll-1.15. verified
- [@elazar2021amnesic] Elazar, Y., Ravfogel, S., Jacovi, A., & Goldberg, Y. (2021). Amnesic probing: Behavioral explanation with amnesic counterfactuals. Transactions of the Association for Computational Linguistics, 9, 160–175. doi:10.1162/tacl_a_00359. verified (Crossref; also verified in note 12)
- [@hewitt2019designing] Hewitt, J., & Liang, P. (2019). Designing and interpreting probes with control tasks. Proceedings of EMNLP-IJCNLP 2019, 2733–2743. doi:10.18653/v1/D19-1275. verified (Crossref; also verified in note 12)
- [@belinkov2022probing] Belinkov, Y. (2022). Probing classifiers: Promises, shortcomings, and advances. Computational Linguistics, 48(1), 207–219. doi:10.1162/coli_a_00422. verified (Crossref; also verified in note 12)
- [@maudslay2021syntactic] Hall Maudslay, R., & Cotterell, R. (2021). Do syntactic probes probe syntax? Experiments with Jabberwocky probing. Proceedings of NAACL-HLT 2021, 124–131. doi:10.18653/v1/2021.naacl-main.11. verified (Crossref; key uses "maudslay"; first author's family name is "Hall Maudslay")
- [@ravichander2021probing] Ravichander, A., Belinkov, Y., & Hovy, E. (2021). Probing the probing paradigm: Does probing accuracy entail task relevance? Proceedings of EACL 2021, 3363–3377. doi:10.18653/v1/2021.eacl-main.295. verified (Crossref)
- [@sinha2021masked] Sinha, K., Jia, R., Hupkes, D., Pineau, J., Williams, A., & Kiela, D. (2021). Masked language modeling and the distributional hypothesis: Order word matters pre-training for little. Proceedings of EMNLP 2021, 2888–2913. doi:10.18653/v1/2021.emnlp-main.230. verified (Crossref)
- [@linzen2021syntactic] Linzen, T., & Baroni, M. (2021). Syntactic structure from deep learning. Annual Review of Linguistics, 7(1), 195–212. doi:10.1146/annurev-linguistics-032020-051035. verified (Crossref)
- [@guo2025deepseekr1] Guo, D., Yang, D., Zhang, H., Song, J., et al. (DeepSeek-AI; 194 authors) (2025). DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning. Nature, 645(8081), 633–638. doi:10.1038/s41586-025-09422-z. arXiv:2501.12948 (preprint title "DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning"). verified (Crossref; figures and quotations checked against the PMC full text, PMC12443585, and arXiv v2, whose appendices correspond to the supplementary material)
- [@shao2024deepseekmath] Shao, Z., Wang, P., Zhu, Q., Xu, R., Song, J., Bi, X., Zhang, H., Zhang, M., Li, Y. K., Wu, Y., & Guo, D. (2024). DeepSeekMath: Pushing the limits of mathematical reasoning in open language models. arXiv:2402.03300. preprint. verified (arXiv)
- [@lightman2024lets] Lightman, H., Kosaraju, V., Burda, Y., Edwards, H., Baker, B., Lee, T., Leike, J., Schulman, J., Sutskever, I., & Cobbe, K. (2024). Let's verify step by step. International Conference on Learning Representations (ICLR 2024). arXiv:2305.20050. verified (OpenReview, ICLR 2024 poster; ICLR proceedings)
- [@cobbe2021training] Cobbe, K., Kosaraju, V., Bavarian, M., Chen, M., Jun, H., Kaiser, L., Plappert, M., Tworek, J., Hilton, J., Nakano, R., Hesse, C., & Schulman, J. (2021). Training verifiers to solve math word problems. arXiv:2110.14168. preprint. verified (arXiv)
- [@lambert2024tulu] Lambert, N., Morrison, J., Pyatkin, V., Huang, S., Ivison, H., Brahman, F., Miranda, L. J. V., et al. (2025). Tülu 3: Pushing frontiers in open language model post-training. Conference on Language Modeling (COLM 2025). arXiv:2411.15124 (v5; 2024). corrected (published at COLM 2025 per OpenReview; was cited as a preprint; key keeps the preprint year)
- [@yue2025does] Yue, Y., Chen, Z., Lu, R., Zhao, A., Wang, Z., Yue, Y., Song, S., & Huang, G. (2025). Does reinforcement learning really incentivize reasoning capacity in LLMs beyond the base model? Advances in Neural Information Processing Systems 38 (NeurIPS 2025), 64304–64339. doi:10.52202/085713-1933. verified (Crossref, arXiv and OpenReview; Crossref lists seven authors because it merges the two authors named Yang Yue)
- [@liu2025prorl] Liu, M., Diao, S., Lu, X., Hu, J., Dong, X., Choi, Y., Kautz, J., & Dong, Y. (2025). ProRL: Prolonged reinforcement learning expands reasoning boundaries in large language models. Advances in Neural Information Processing Systems 38 (NeurIPS 2025), 20475–20508. doi:10.52202/085713-0608. verified (Crossref)
- [@wen2026reinforcement] Wen, X., Liu, Z., Zheng, S., Ye, S., Wu, Z., Wang, Y., Xu, Z., et al. (2026). Reinforcement learning with verifiable rewards implicitly incentivizes correct reasoning in base LLMs. International Conference on Learning Representations (ICLR 2026). arXiv:2506.14245. verified (OpenReview, ICLR 2026 poster; ICLR proceedings)
- [@shao2025spurious] Shao, R., Li, S. S., Xin, R., Geng, S., Wang, Y., Oh, S., Du, S. S., Lambert, N., Min, S., Krishna, R., Tsvetkov, Y., Hajishirzi, H., Koh, P. W., & Zettlemoyer, L. (2026). Spurious rewards: Rethinking training signals in RLVR. Proceedings of the 43rd International Conference on Machine Learning (ICML 2026), PMLR 306, 110167–110207. arXiv:2506.10947 (2025). corrected (published at ICML 2026 per PMLR; was cited as a preprint; key keeps the preprint year)
- [@wang2025reinforcement] Wang, Y., Yang, Q., Zeng, Z., Ren, L., Liu, L., Peng, B., Cheng, H., et al. (2025). Reinforcement learning for reasoning in large language models with one training example. Advances in Neural Information Processing Systems 38 (NeurIPS 2025), 136065–136108. doi:10.52202/085713-4093. arXiv:2504.20571 (v3). corrected (published at NeurIPS 2025 per Crossref and OpenReview; was cited as a preprint with venue not confirmed)
- [@zhao2025echo] Zhao, R., Meterez, A., Kakade, S., Pehlevan, C., Jelassi, S., & Malach, E. (2025). Echo chamber: RL post-training amplifies behaviors learned in pretraining. Conference on Language Modeling (COLM 2025). arXiv:2504.07912. verified (OpenReview and arXiv)
- [@gandhi2025cognitive] Gandhi, K., Chakravarthy, A., Singh, A., Lile, N., & Goodman, N. D. (2025). Cognitive behaviors that enable self-improving reasoners, or, four habits of highly effective STaRs. Conference on Language Modeling (COLM 2025). arXiv:2503.01307. corrected (published at COLM 2025 per OpenReview; was cited as a preprint)
- [@trinh2024solving] Trinh, T. H., Wu, Y., Le, Q. V., He, H., & Luong, T. (2024). Solving olympiad geometry without human demonstrations. Nature, 625(7995), 476–482. doi:10.1038/s41586-023-06747-5. verified (Crossref; also verified in notes 09, 11)
- [@chervonyi2025gold] Chervonyi, Y., Trinh, T. H., Olšák, M., Yang, X., Nguyen, H., Menegali, M., Jung, J., Kim, J., Verma, V., Le, Q. V., & Luong, T. (2025). Gold-medalist performance in solving olympiad geometry with AlphaGeometry2. arXiv:2502.03544. preprint. verified (arXiv; no peer-reviewed version found; also verified in note 11)
- [@sinha2024wus] Sinha, S., Prabhu, A., Kumaraguru, P., Bhat, S., & Bethge, M. (2024). Wu's method can boost symbolic AI to rival silver medalists and AlphaGeometry to outperform gold medalists at IMO geometry. arXiv:2404.06405. preprint (workshop version at NeurIPS 2024 MATH-AI). verified (arXiv and OpenReview; also verified in note 11)
- [@hubert2025olympiad] Hubert, T., Mehta, R., Sartran, L., Horváth, M. Z., Žužić, G., Wieser, E., Huang, A., Schrittwieser, J., Schroecker, Y., Masoom, H., Bertolli, O., Zahavy, T., et al. (2025). Olympiad-level formal mathematical reasoning with reinforcement learning. Nature, 651(8106), 607–613 (online 12 November 2025). doi:10.1038/s41586-025-09833-y. verified (Crossref; also verified in note 11)
- [@luong2025advanced] Luong, T., & Lockhart, E. (2025, 21 July). Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the International Mathematical Olympiad. Google DeepMind blog. https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/. non-peer-reviewed. verified (blog page checked)
- [@bechard2025openai] Béchard, D. E. (2025, 21 August). OpenAI model earns gold-medal score at International Math Olympiad and advances path to artificial general intelligence. Scientific American. https://www.scientificamerican.com/article/openai-model-earns-gold-medal-score-at-international-math-olympiad-and/. non-peer-reviewed (journalism; on-page heading "Can writing math proofs teach AI to reason like humans?"). verified (article page checked)
- [@huang2025winning] Huang, Y., & Yang, L. F. (2025). Winning gold at IMO 2025 with a model-agnostic verification-and-refinement pipeline. arXiv:2507.15855 (v4; earlier versions titled "Gemini 2.5 Pro capable of winning gold at IMO 2025"). preprint. verified (arXiv API: two authors, title and year match; no peer-reviewed version found; claim rewritten to note that the 5/6 result is the authors' own assessment and the baselines are MathArena's)
- [@chen2025seedprover] Chen, L., Gu, J., Huang, L., Huang, W., Jiang, Z., Jie, A., Jin, X., et al. (ByteDance Seed; 36 authors) (2025). Seed-Prover: Deep and broad reasoning for automated theorem proving. arXiv:2507.23726. preprint. verified (arXiv API: 36 authors, title and year match; no peer-reviewed version found; claim rewritten: 4/6 by the IMO deadline, 5/6 after)
- [@achim2025aristotle] Achim, T., Best, A., Bietti, A., Der, K., Fédérico, M., Gukov, S., Halpern-Leistner, D., et al. (Harmonic; 23 authors) (2025). Aristotle: IMO-level automated theorem proving. arXiv:2510.01346. preprint. verified (arXiv API: 23 authors, title and year match; a 2026 reprint appears in SuperIntelligence - Robotics - Safety & Alignment, 3(3), doi:10.70777/si.v3i3.18745, a venue whose review process was not established)
- [@shao2025deepseekmathv2] Shao, Z., Luo, Y., Lu, C., Ren, Z. Z., Hu, J., Ye, T., Gou, Z., Ma, S., & Zhang, X. (2025). DeepSeekMath-V2: Towards self-verifiable mathematical reasoning. arXiv:2511.22570. preprint. verified (arXiv API: nine authors, title and year match; no peer-reviewed version found)
- [@dekoninck2025open] Dekoninck, J., Petrov, I., Minchev, K., Marinov, M., Drencheva, M., Konova, L., Shumanov, M., Tsvetkov, K., Drenchev, N., Todorov, L., Nikolova, K., Georgiev, N., Kalinkova, V., Ismoldayev, M., Balunović, M., & Vechev, M. (2026). The Open Proof Corpus: A large-scale study of LLM-generated mathematical proofs. International Conference on Learning Representations (ICLR 2026), 22214–22244. arXiv:2506.21621 (2025). corrected (published at ICLR 2026 per the ICLR proceedings and OpenReview, with Balunović and Vechev moved to the end of the author list; was cited as a preprint with arXiv author order; key keeps the preprint year)
- [@petrov2025proof] Petrov, I., Dekoninck, J., Baltadzhiev, L., Drencheva, M., Minchev, K., Balunović, M., Jovanović, N., & Vechev, M. (2025). Proof or bluff? Evaluating LLMs on 2025 USA Math Olympiad. arXiv:2503.21934. preprint (also an AI4Math@ICML 2025 workshop poster). verified (arXiv API; also verified in note 09)
- [@kambhampati2025stopa] Kambhampati, S., Valmeekam, K., Bhambri, S., Palod, V., Saldyt, L. P., Stechly, K., Samineni, S. R., Kalwar, D., & Biswas, U. (2026). Position: Stop anthropomorphizing intermediate tokens as reasoning/thinking traces! Proceedings of the 43rd International Conference on Machine Learning (ICML 2026), PMLR 306, 170819–170835. arXiv:2504.09762 (v2, 2025, ten authors with Gundawar, under the title without "Position:"; v1 of this identifier is the Annals paper). corrected (published version per PMLR has nine authors in a new order and the "Position:" title; was cited as the ten-author 2025 preprint; key keeps the preprint year)
- [@kambhampati2025reasoning] Kambhampati, S., Stechly, K., & Valmeekam, K. (2025). (How) do reasoning models reason? Annals of the New York Academy of Sciences, 1547(1), 33–40. doi:10.1111/nyas.15339. verified (Crossref; preprint text arXiv:2504.09762v1 checked; also verified in notes 09, 11)
- [@valmeekam2025beyond] Valmeekam, K., Palod, V., Stechly, K., Gundawar, A., & Kambhampati, S. (2026). Beyond semantics: The unreasonable effectiveness of reasonless intermediate tokens. Transactions on Machine Learning Research. https://openreview.net/forum?id=gDE7YcRC3F. arXiv:2505.13775. verified (OpenReview: accepted by TMLR, bibtex year 2026; key keeps the preprint year; also verified as corrected in notes 09, 11)
- [@stechly2024chain] Stechly, K., Valmeekam, K., & Kambhampati, S. (2024). Chain of thoughtlessness? An analysis of CoT in planning. Advances in Neural Information Processing Systems 37, 29106–29141. doi:10.52202/079017-0917. verified (Crossref; also verified in notes 09, 11)
- [@valmeekam2024llms] Valmeekam, K., Stechly, K., & Kambhampati, S. (2024). LLMs still can't plan; can LRMs? A preliminary evaluation of OpenAI's o1 on PlanBench. arXiv:2409.13373. preprint. verified (arXiv API; no peer-reviewed version found; also verified in notes 09, 11)
- [@stechly2025self] Stechly, K., Valmeekam, K., & Kambhampati, S. (2025). On the self-verification limitations of large language models on reasoning and planning tasks. International Conference on Learning Representations (ICLR 2025). arXiv:2402.08115. verified (OpenReview, ICLR 2025 poster; ICLR proceedings; also verified in note 11)
- [@bhambri2025interpretable] Bhambri, S., Biswas, U., & Kambhampati, S. (2026). Interpretable traces, unexpected outcomes: Investigating the disconnect in trace-based knowledge distillation. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (ACL 2026, Volume 1: Long Papers), 36390–36408. doi:10.18653/v1/2026.acl-long.1686. arXiv:2505.13792 (2025). corrected (published in the ACL 2026 proceedings per the ACL Anthology; was cited as an arXiv preprint accepted at ACL 2026; key keeps the preprint year)
- [@palod2025performative] Palod, V., Valmeekam, K., Stechly, K., & Kambhampati, S. (2025). Performative thinking? The brittle correlation between CoT length and problem complexity. arXiv:2509.07339. preprint (also a NeurIPS 2025 Efficient Reasoning workshop paper). verified (arXiv API and OpenReview)
- [@turpin2023language] Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023). Language models don't always say what they think: Unfaithful explanations in chain-of-thought prompting. Advances in Neural Information Processing Systems 36, 74952–74965. doi:10.52202/075280-3275. verified (Crossref; also verified in notes 09, 11)
- [@chen2025reasoning] Chen, Y., Benton, J., Radhakrishnan, A., Uesato, J., Denison, C., Schulman, J., Somani, A., Hase, P., Wagner, M., Roger, F., Mikulik, V., Bowman, S. R., Leike, J., Kaplan, J., & Perez, E. (2025). Reasoning models don't always say what they think. arXiv:2505.05410. preprint. verified (arXiv API: 15 authors, title and year match; no peer-reviewed version found)
- [@pfau2024lets] Pfau, J., Merrill, W., & Bowman, S. R. (2024). Let's think dot by dot: Hidden computation in transformer language models. First Conference on Language Modeling (COLM 2024). https://openreview.net/forum?id=NikbrdtYvG. arXiv:2404.15758. corrected (published at COLM 2024 per OpenReview; was cited as a preprint with conference status not confirmed)
- [@merrill2024expressive] Merrill, W., & Sabharwal, A. (2024). The expressive power of transformers with chain of thought. International Conference on Learning Representations (ICLR 2024). arXiv:2310.07923. verified (OpenReview, ICLR 2024 poster; also verified in note 09)
- [@yedetore2023poor] Yedetore, A., Linzen, T., Frank, R., & McCoy, R. T. (2023). How poor is the stimulus? Evaluating hierarchical generalization in neural networks trained on child-directed speech. Proceedings of ACL 2023 (Long Papers), 9370–9393. doi:10.18653/v1/2023.acl-long.521. verified (also verified in notes 02, 09, 10; full text read in pass p91, section 6.4)
- [@crain1987structure] Crain, S., & Nakayama, M. (1987). Structure dependence in grammar formation. Language, 63(3), 522–543. doi:10.2307/415004. verified (also verified in note 02; cited here from pass p91)
- [@chomsky1965aspects] Chomsky, N. (1965). Aspects of the Theory of Syntax. MIT Press. verified (also verified in notes 02, 10; cited here from pass p91)
- [@zhang2026humanlike] Zhang, Y., Aravind, A., Lampinen, A., Fang, C., Gibson, E., & Shain, C. (2026). Human-like recursion difficulty without human-like memory constraints. arXiv:2612.01176 (v2). doi:10.48550/arXiv.2612.01176. preprint, not peer reviewed. verified (pass p91; arXiv API)
