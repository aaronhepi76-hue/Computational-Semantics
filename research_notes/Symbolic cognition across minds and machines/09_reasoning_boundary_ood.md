---
id: "09"
slug: reasoning_boundary_ood
title: "The architectural boundary of genuine reasoning: variable binding, systematicity, and out-of-distribution compositional failures"
cluster: C
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, alphaXiv, Crossref, OpenAlex, arXiv API, OpenReview API, Open Library, publisher pages]
queries: ["Fodor Pylyshyn 1988 connectionism cognitive architecture", "Marcus 1998 rethinking eliminative connectionism training space", "overregularization in language acquisition Marcus 1992", "SCAN generalization without systematicity Lake Baroni", "CFQ compound divergence Keysers", "COGS compositional generalization Kim Linzen", "ReCOGS SLOG structural generalization", "hierarchical generalization question formation seq2seq McCoy Frank Linzen", "HANS syntactic heuristics NLI", "faith and fate transformers compositionality", "embers of autoregression", "reasoning or reciting counterfactual tasks", "reversal curse", "reversal curse binding problem", "GSM-Symbolic", "paradox of learning to reason from data", "PrOntoQA greedy reasoners", "counterfactual analogies Lewis Mitchell", "Webb Holyoak Lu emergent analogical reasoning", "Alice in Wonderland reasoning breakdown", "illusion of thinking reasoning models comment", "world model implicit in generative model Myhill-Nerode", "ARC-AGI-2 ARC Prize technical report", "theoretical limitations self-attention Hahn", "neural networks and the Chomsky hierarchy", "parallelism tradeoff log-precision transformers", "expressive power transformers chain of thought", "RASP-L length generalization", "generalization on the unseen min-degree interpolator", "critique Lake Baroni 2023 meta-learning compositionality", "chain-of-thought out-of-distribution reasoning models 2025 2026"]
related_topics: ["01", "02", "05", "08", "10", "11", "12", "13"]
---

# The architectural boundary of genuine reasoning: variable binding, systematicity, and out-of-distribution compositional failures

## Scope

This note covers research question RQ4 (charter section 3) from the side of criteria and
failure evidence. It states the symbolic camp's necessary conditions for genuine reasoning
(operations over variables, role-filler binding, systematicity and productivity,
truth-preserving inference over structured models, generalisation outside the training
distribution), and it assembles the empirical and formal evidence that subsymbolic networks,
including large language models (LLMs) and "large reasoning models" (LRMs), fail them. It
also records the diagnostic tests that separate a system that implements an algorithm from
one that exploits surface regularities, and it reports, under the honesty clause (charter
section 4.2), the results that complicate the picture and the symbolic camp's replies.

Left to other notes: the classical theory of mind and Marr's levels in general (01);
structure dependence and Merge in human syntax (02); infant rule learning such as Marcus et
al. 1999 (05); neural implementations of binding, tensor products and addressable memory
(08); formal versus functional competence and impossible languages (10); neurosymbolic
architectures, PlanBench and LLM-Modulo in depth (11); causal abstraction and
mechanistic circuit evidence (12); unresolved debates inside the symbolic camp in general
(13). Where those topics touch the boundary question they are cross-referenced by id.

Framing note (charter section 4.1). Statistical sequence models appear here only as the
targets of refutation. Each is described in at most one or two sentences; the weight is on
the test and the failure. Two sources mix a representational result with a Bayesian or
probabilistic framing (Lake & Baroni 2023 compare their network with "probabilistic symbolic
models"; Ahuja et al. 2025 offer a "Bayesian perspective" on hierarchical generalisation);
only their structural and behavioural results are reported, and the inference framing is out
of scope.

Verification note. Bibliographic records below were checked by the author of this note
against Crossref, OpenAlex, the arXiv API, OpenReview or the publisher page, and specific
quantitative claims were checked against abstracts or full-text summaries. Status in the
Sources list remains `unverified` until the verifier runs, as the protocol requires.

## Key findings

### KQ1. The criteria: what the symbolic camp says genuine reasoning requires

#### Takeaway
The symbolic camp's criteria form a cumulative set: representations with constituent
structure whose operations are sensitive to that structure (Fodor & Pylyshyn), operations
over variables that extend universally quantified relations to arbitrary new values outside
the training space (Marcus), and a cluster of format properties (discrete constituents,
role-filler independence, predicate-argument structure, logical operators, inferential
promiscuity, abstract content) that together make inference systematic and
content-independent (Quilty-Dunn, Porot & Mandelbaum). Each criterion predicts a specific
out-of-distribution test.

#### Cited findings

1. Fodor and Pylyshyn argued that cognition is systematic (a mind that can entertain *aRb*
   can entertain *bRa*), productive (unboundedly many thoughts from finite means),
   compositional, and inferentially coherent (the same inference applies to every
   instance of a logical form), and that these properties are explained only by a
   combinatorial syntax and semantics for mental representations with structure-sensitive
   operations; connectionist networks lacking constituent structure can at best be an
   implementation of such an architecture. [Marr:C/A — the systematicity facts are
   computational-level explananda; the explanation is a claim about representational
   format] [Evidence:theoretical] [@fodor1988connectionism]

2. Fodor and McLaughlin sharpened the requirement: an architecture must make systematicity
   a lawful consequence of its structure, not merely something it can be trained to show
   case by case; they argued that tensor-product representations do not have causally
   efficacious constituents and so do not meet the requirement. Smolensky's
   "subsymbolic" proposal is the target of that reply. [Marr:A/I — the debate is about
   whether an implementational encoding preserves algorithmic-level constituency]
   [Evidence:theoretical] [@fodor1990connectionism; @smolensky1988proper] (implementation
   side handled in 08)

3. Hadley distinguished weak, quasi- and strong systematicity; strong systematicity
   requires correct processing of known words in syntactic positions in which they never
   occurred during training. He argued that the connectionist language models of the time
   showed at most weak systematicity. This definition is the template for later
   "primitive held out of composition" splits such as SCAN's add-jump. [Marr:C]
   [Evidence:theoretical] [@hadley1994systematicity]

4. Marcus argued that humans freely generalise universally quantified one-to-one mappings
   ("if glork then frum", identity, reduplication) to arbitrary new items, and that
   multilayer networks trained by back-propagation, when each input unit is trained
   independently, cannot extend such mappings to values outside the "training space"
   (the set of feature values seen in training); he proposed that the limitation is avoided
   only by an architecture that implements symbol manipulation over variables. The
   training-space distinction is the earliest precise statement of the in-distribution
   versus out-of-distribution boundary used throughout this note. [Marr:C/A]
   [Evidence:formal; Evidence:computational] [@marcus1998rethinking; @marcus2001algebraic]

5. Marcus (2001) set out three requirements for an algebraic mind: representations of
   abstract relationships between variables, recursively structured representations, and a
   distinction between individuals and kinds; he argued that each is needed to explain
   human generalisation in language and inference, and that the open question is how
   neural hardware implements them, not whether they are needed. [Marr:C/A]
   [Evidence:theoretical] [@marcus2001algebraic] (infant evidence in Marcus et al. 1999
   is covered in 05 [@marcus1999rule])

6. The past-tense debate was the first large empirical test of rules versus associations.
   Rumelhart and McClelland's pattern associator learned English past tenses without an
   explicit rule (target model); Pinker and Prince argued that it could not represent the
   stem as a variable, mishandled novel and unusual stems and homophones, and owed its
   U-shaped curve to a change in the training input. [Marr:A] [Evidence:theoretical;
   Evidence:computational] [@rumelhart1986learning; @pinker1988language]

7. Marcus et al. analysed 11,521 irregular past-tense utterances from 83 children and found
   overregularisation errors rare (median 2.5% of irregular forms), roughly constant from
   age two into school age, preceded by a period of correct performance, and uncorrelated
   with changes in the proportion of regular verbs in parental input, which they took to
   rule out an account in which a single network switches from rote to rule-like behaviour
   in response to input statistics. [Marr:A] [Evidence:developmental]
   [@marcus1992overregularization]

8. German noun plurals were offered as a decisive case: the *-s* plural behaves as the
   default rule (applying to names, borrowings, novel and unusual words) although only a
   small minority of nouns take it, so default status cannot be explained by type frequency.
   [Marr:A] [Evidence:behavioural] [@marcus1995german; @pinker1999words]

9. Pinker and Ullman's words-and-rules theory assigns regular inflection to a
   combinatorial rule system and irregulars to associative lexical memory, citing
   dissociations in development, neuropsychology and processing; McClelland and Patterson,
   in the same issue, argued that the evidence instead supports the connectionist
   predictions: gradual acquisition of the past-tense inflection, graded sensitivity to
   phonological and semantic content, and a single integrated mechanism for regular and
   irregular forms [corrected by verifier]. [Marr:A/I] [Evidence:review] [@pinker2002past;
   @mcclelland2002rules]

10. Quilty-Dunn, Porot and Mandelbaum list six core properties of a language of thought:
    discrete constituents, role-filler independence, predicate-argument structure, logical
    operators, inferential promiscuity, and abstract content; they argue that the
    properties cluster across perception, development, comparative cognition and adult
    reasoning, while granting that minds may also contain iconic, associative and
    network-like formats. Inferential promiscuity (a representation can enter any
    inference its logical form licenses, regardless of the task in which it was formed) is
    the property most directly tested by counterfactual and transfer tasks below. [Marr:A]
    [Evidence:review] [@quiltydunn2023best; @quiltydunn2023language]

11. Lake, Ullman, Tenenbaum and Gershman argued that human-like learning needs (among other
    things) causal models of the world that support explanation rather than pattern
    recognition, and compositionality with learning-to-learn for rapid generalisation to new
    tasks; they proposed combining network methods with more structured cognitive models.
    (Only the compositionality and causal-model parts are used here.) [Marr:C/A]
    [Evidence:review] [@lake2017building]

12. Marcus's later critiques extend the criteria to deep learning: limited transfer beyond
    the training distribution, no natural treatment of hierarchical structure, difficulty
    with open-ended inference, and poor integration of prior knowledge (2018); and a
    programme of hybrid architecture, explicit knowledge, reasoning and cognitive models
    (2020; Marcus & Davis 2019). These are argumentative essays and a trade book, not
    empirical reports, and are used here only for the statement of criteria. [Marr:C]
    [Evidence:theoretical] [@marcus2018deep; @marcus2020next; @marcus2019rebooting]

13. Chollet defined intelligence as skill-acquisition efficiency over a scope of tasks,
    relative to priors and experience, using algorithmic information theory as the
    measure, and argued that skill on a fixed task can be "bought" with unlimited data or
    priors; the Abstraction and Reasoning Corpus (ARC) was built on explicit core-knowledge
    priors to test generalisation to novel tasks. The information-theoretic measure is in
    scope (charter section 4.1). [Marr:C] [Evidence:theoretical] [@chollet2019measure]

#### Inferences
- The criteria converge on one operational test: a system that has a rule over a variable
  should perform the same on any value of the variable and on any structure the rule
  generates, including values and structures absent from training. Statistical success
  within the training space is not evidence either way (findings 3, 4, 13).
- The past-tense literature already shows the pattern that recurs with modern models: a
  network can fit the in-distribution data, and the dispute moves to the
  generalisation profile on novel items (see Challenges, C1).

#### Gaps
- No source found gives an agreed operational threshold for "strong systematicity" in
  graded (accuracy) terms; benchmark papers use binary splits rather than a shared metric.
- Fodor and Pylyshyn's "inferential coherence" has no dedicated modern benchmark; it is
  tested only indirectly (logic-entailment and content-effect studies below).

### KQ2. Out-of-distribution compositionality benchmarks

#### Takeaway
Across controlled benchmarks (SCAN, CFQ, COGS, PCFG-SET, gSCAN, SLOG) standard sequence
networks succeed when the test items recombine familiar material in familiar ways and fail,
often near zero, when the test requires applying a known operation to a primitive in a new
role, extending a rule to longer outputs, or interpreting an unfamiliar structure. Tree
structure, explicit stacks and symbolic executors close the gap; architectural tweaks and
pre-training narrow it on lexical splits but much less on structural ones.

#### Cited findings

14. SCAN: sequence-to-sequence recurrent networks trained on a grammar of navigation
    commands generalised almost perfectly to a random 20% test split (best model 99.8%) but
    failed when test commands needed longer action sequences than training (best 20.8%) and
    failed almost completely on the "add-jump" split, in which "jump" appears only in
    isolation during training and must be composed at test (best 1.2%). Lake and Baroni
    called the first kind "mix-and-match" generalisation and the second systematic
    compositionality. [Marr:A] [Evidence:computational] [@lake2018generalization]

15. Loula, Baroni and Lake showed that the failure does not depend on learning a new word:
    networks generalised to "jump around right" only after extensive training on the
    specific pattern "X around right", and failed when the meaning had to be inferred from
    the separately learned functions of "around" and "right". [Marr:A]
    [Evidence:computational] [@loula2018rearranging]

16. Keysers et al. constructed splits that maximise compound divergence while keeping atom
    divergence small (the CFQ dataset and SCAN variants) and found that three standard
    architectures failed to generalise compositionally, with a strong negative correlation
    between compound divergence and accuracy. [Marr:A] [Evidence:computational]
    [@keysers2020measuring]

17. COGS: Transformers and LSTMs trained to map English sentences to logical forms reached
    96–99% in-distribution but 16–35% on generalisation items (novel combinations of known
    words and structures, deeper recursion), with high sensitivity to random seed.
    [Marr:A] [Evidence:computational] [@kim2020cogs]

18. Hupkes et al. decomposed compositionality into five tests (systematic recombination,
    productivity to longer inputs, substitutivity of synonyms, localism, and
    overgeneralisation of rules over exceptions) on an artificial PCFG-SET task, and found
    distinct profiles of strength and weakness for recurrent, convolutional and
    Transformer models rather than uniform compositional competence. [Marr:A]
    [Evidence:computational] [@hupkes2020compositionality]

19. In grounded settings the same contrast holds: in a synthetic visual question-answering
    test, modular networks with the correct layout generalised systematically to unseen
    object pairs while generic end-to-end models did not, and learned layouts were often
    wrong (Bahdanau et al.); on gSCAN, a multimodal baseline and a then state-of-the-art
    compositional method mostly failed when generalisation required systematic rules (for
    example interpreting "small" relative to the current scene, or a known adverb with a new
    verb). [Marr:A] [Evidence:computational] [@bahdanau2019systematic; @ruis2020benchmark]

20. Human baseline: adults learning a novel instruction language from a few examples
    applied familiar functions to novel inputs and composed concepts in ways that went
    beyond the demonstrations, while showing three inductive biases: mutual exclusivity,
    one-to-one mappings and iconic concatenation.
    [Marr:C/A] [Evidence:behavioural] [@lake2019human]

21. Hierarchical generalisation: on English question formation and tense reinflection, where
    training data are consistent with both a linear and a hierarchical rule, every
    architectural factor varied (LSTM vs GRU, attention type) changed how models
    generalised, but only tree-structured models consistently generalised hierarchically.
    [Marr:A] [Evidence:computational] [@mccoy2020syntax]

22. LSTMs and Transformers trained on a child-directed-speech corpus of about the size of a
    child's input captured the surface statistics well (by perplexity) but generalised
    yes/no-question formation in a way more consistent with the incorrect linear rule than
    the hierarchical one; the authors conclude that human-like generalisation from text
    alone requires stronger biases than standard sequence architectures provide. [Marr:C]
    [Evidence:computational] [@yedetore2023poor] (poverty-of-stimulus context in 02, 10)
    Linking inference: the rule adopted on ambiguous data is read as the learner's
    inductive bias. [Marr:C/A]

23. Neural models of natural language inference trained on MNLI, including BERT, performed
    very poorly on HANS, a controlled set on which the lexical-overlap, subsequence and
    constituent heuristics give the wrong answer, indicating that high benchmark accuracy
    was achieved with those heuristics rather than with structure-sensitive inference.
    [Marr:A] [Evidence:computational] [@mccoy2019right]

24. Structural versus lexical generalisation: SLOG adds 17 structural generalisation cases
    to COGS; Transformer models, including pre-trained ones, reached at most 40.6% and a
    structure-aware parser 70.8%, far below the near-ceiling scores models now achieve on
    COGS's lexical cases. [Marr:A] [Evidence:computational] [@li2023slog]

25. Hybrid and structured systems solve the canonical splits: a neural controller that
    emits traces executed by a symbolic stack machine reached 100% generalisation on SCAN,
    few-shot instruction learning, a compositional translation benchmark and context-free
    parsing (Chen et al.); a model that synthesises an explicit rule system from examples
    outperformed neural meta-learning on SCAN, the human instruction-learning task and
    number-word translation (Nye et al.); networks augmented with a stack or tape were the
    only ones to generalise on context-free and context-sensitive tasks (finding 47).
    [Marr:A] [Evidence:computational] [@chen2020compositional; @nye2020learning]

#### Inferences
- The success/failure boundary tracks Marcus's training-space distinction (finding 4):
  random splits sample the space covered in training; add-jump, length and
  structural splits require operations on values or structures outside it.
- Where the gap closes, an explicit structure (tree, stack, symbolic executor, synthesised
  program) has been added or a curriculum of compositional tasks has been generated from a
  symbolic grammar (KQ6). This is consistent with the symbolic camp's claim that the
  structure must come from the architecture or the data generator, not from generic
  sequence learning; it is an inference, not a demonstration, because a sufficiently
  different learner could in principle find the same solution.

#### Gaps
- Few benchmarks report human performance on exactly the same splits (finding 20 and
  Lake & Baroni 2023 are exceptions), so "human-like" is often asserted rather than
  measured.
- No benchmark found isolates role-filler independence for multi-place relations in a
  fully crossed design at scale; the reversal curse (KQ3) is the closest naturalistic case.

### KQ3. LLM and LRM failure modes

#### Takeaway
Pre-trained LLMs and reasoning-tuned LRMs show a consistent signature: accuracy depends on
the frequency or probability of the task, input and output; it drops when surface details
irrelevant to the logic change (numbers, names, distractor clauses, alphabets, bases,
vocabularies); relations learned in one direction do not transfer to the converse;
compositional problems decay with depth; and implicit "world models" pass next-move tests
while failing coherence tests. Reasoning-tuned models reduce but do not remove these
effects.

#### Cited findings

26. Faith and fate: on multi-digit multiplication, logic-grid puzzles and a dynamic
    programming problem, formulated as computation graphs, LLM accuracy fell from near
    perfect to near zero as graph depth and width grew, in zero-shot, few-shot and
    fine-tuned settings; exhaustive fine-tuning gave near-perfect in-domain but poor
    out-of-domain accuracy; scratchpads helped less as complexity grew; correct answers
    correlated with how often the relevant partial computation subgraphs appeared in
    training. The authors conclude that the models reduce multi-step composition to
    "linearized subgraph matching" and give a formal argument that error probability
    compounds with the number of steps. [Marr:A] [Evidence:computational; Evidence:formal]
    [@dziri2023faith]

27. Embers of autoregression: across 11 deterministic tasks and five LLMs, accuracy
    tracked the probability of the task, the input and the target output; GPT-4 decoded a
    shift cipher with 51% accuracy when the output was a high-probability sentence and 13%
    when it was low-probability, although probability is irrelevant to the task. (Target
    framing: the authors explain the pattern by the models' training objective over
    Internet text; that explanation is reported, not adopted.) [Marr:A]
    [Evidence:computational] [@mccoy2024embers]

28. A follow-up found that OpenAI's o1, optimised for reasoning, substantially
    outperformed earlier LLMs, especially on rare task variants, but still performed better
    and used fewer "thinking" tokens on high-probability examples and tasks than on
    low-probability ones (preprint). [Marr:A] [Evidence:computational]
    [@mccoy2024language]

29. Counterfactual task variants: across 11 tasks (for example arithmetic in bases other than
    ten, and code evaluation with 1-based indexing), LLM performance on counterfactual
    variants was non-trivial but substantially and consistently below the default
    variants; the authors infer partial abstract skill combined with reliance on narrow,
    non-transferable procedures. [Marr:A] [Evidence:computational] [@wu2024reasoning]

30. The reversal curse: models fine-tuned on "A is B" (for example fictitious "Uriah
    Hawthorne is the composer of Abyssal Melodies") did not answer the converse question
    above chance; the effect held across model sizes and families and was not removed by
    data augmentation, although in-context the converse can be deduced; GPT-4 answered
    celebrity-to-parent questions 79% of the time and parent-to-celebrity 33%. [Marr:A]
    [Evidence:computational] [@berglund2024reversal]

31. Converse and inverse retrieval fail in controlled pre-training too: inverse knowledge
    search ("which person's attribute equals T?") was "virtually 0%" regardless of prompt,
    and classification and comparison over stored facts required chain-of-thought at
    training and inference (Allen-Zhu & Li); the failure persisted across model scale,
    reversed tokens and naive bidirectional training (Kitouni et al.); Wang and Sun
    conjecture that the reversal curse is a manifestation of the binding problem, caused by
    inconsistent and entangled concept representations, report experiments supporting the
    conjecture, and break the curse with a design based on a joint-embedding predictive
    architecture (JEPA), without data augmentation or non-causal masking; adding memory
    layers that support disentangled concept representations further improved
    generalisation [corrected by verifier].
    [Marr:A] [Evidence:computational] [@allenzhu2025physics; @kitouni2024factorization;
    @wang2025reversal]

32. GSM-Symbolic: generating grade-school maths problems from symbolic templates showed
    that all tested models' accuracy fell when only the numerical values were changed,
    fell further as clauses were added, and dropped by up to 65% when a single clause that
    is irrelevant to the solution was added (the "NoOp" variant). An earlier study found
    the same sensitivity to irrelevant context on GSM-IC. [Marr:A] [Evidence:computational]
    [@mirzadeh2025gsmsymbolic; @shi2023large]

33. Token bias and frequency: in a hypothesis-testing framework on controlled
    conjunction-fallacy and syllogistic problems, most LLMs did well on the classic
    problems but their success depended largely on recognising superficial token patterns,
    which the authors call token bias; separately, few-shot arithmetic accuracy correlated
    with how often the operands appeared in pre-training data.
    [Marr:A] [Evidence:computational] [@jiang2024peek; @razeghi2022impact]

34. Paradox of learning to reason: BERT trained on SimpleLogic (propositional definite-clause
    reasoning, a space in which a parameter setting that simulates correct reasoning
    exists) reached near-perfect accuracy on its training distribution but failed on a
    different sampling distribution over the same problems; the authors show it learned
    statistical features that co-occur with entailment and that such features cannot all
    be removed jointly. This answers the earlier claim that Transformers act as "soft
    reasoners" over natural-language rules. [Marr:A] [Evidence:computational;
    Evidence:formal] [@zhang2023paradox; @clark2020transformers]

35. PrOntoQA: when chain-of-thought outputs on first-order-logic problems over fictional
    ontologies were parsed into proofs, GPT-3-class models made individually valid
    deduction steps but failed at proof planning, choosing greedily when several valid
    steps were available. [Marr:A] [Evidence:computational] [@saparov2023language]

36. Analogy: Webb, Holyoak and Lu reported zero-shot GPT-3 performance matching or exceeding
    human participants in most settings, including digit-matrix and letter-string analogies;
    on story analogies, however, college students clearly outperformed GPT-3, which chose
    the causally analogous story reliably only in the near-analogy condition [corrected by
    verifier]. Lewis and
    Mitchell built counterfactual variants (permuted alphabets, non-letter symbols) and found
    human accuracy stayed high while GPT models declined sharply; on story analogies GPT
    models, unlike humans, were sensitive to answer order and possibly to paraphrase.
    [Marr:A] [Evidence:behavioural; Evidence:computational] [@webb2023emergent;
    @lewis2024using; @lewis2025evaluating] (rebuttal in KQ6)

37. "Alice in Wonderland": a one-sentence problem ("Alice has N brothers and M sisters; how
    many sisters does Alice's brother have?") produced low average accuracy and large
    fluctuations across variants that do not change the problem's structure in the
    conventional state-of-the-art LLMs tested (for example GPT-4 and Claude 3 Opus), with
    confident confabulated explanations; chain-of-thought and re-evaluation prompts did not
    fix it. In later versions of the preprint most reasoning models tested (for example
    DeepSeek-R1, o1-mini) also fluctuated across variants, although reasoning models were
    more robust overall and o1-preview solved the original variants robustly, faltering
    only on a harder "colleague circles" variant [corrected by verifier] (preprint; short
    version at a NeurIPS 2024 workshop). [Marr:A] [Evidence:computational]
    [@nezhurina2024alice]

38. The illusion of thinking: in puzzle environments with controllable complexity (Tower of
    Hanoi, checker jumping, river crossing, blocks world), LRMs showed complete accuracy
    collapse beyond a complexity threshold, increased their reasoning effort with complexity
    up to a point and then, near the collapse point, reduced it despite remaining token
    budget [corrected by verifier], failed to benefit from being given an
    explicit algorithm, and reasoned inconsistently across scales; standard LLMs did better
    at low complexity and both collapsed at high complexity. [Marr:A]
    [Evidence:computational] [@shojaee2025illusion] (dispute in KQ6)

39. Easy problems remain hard: a suite of procedurally generated "easy" tasks (counting,
    first-order logic, proof trees, travel planning) with parameters that add computation
    without adding conceptual difficulty defeated thinking models for reasons similar to
    earlier LLMs; on "unpuzzles" (trivialised versions of famous puzzles) models that solved
    the originals often failed the trivial versions, reproducing memorised solutions
    (preprint). On the 2025 USA Mathematical Olympiad, graded as full proofs by experts,
    no tested reasoning model exceeded 30% and most scored below 5% (preprint). [Marr:A]
    [Evidence:computational] [@malek2025frontier; @petrov2025proof]

40. Chain-of-thought as distribution-bound: in a fully controlled environment (models
    trained from scratch), chain-of-thought performance degraded systematically with shifts
    in task, length and format away from training, described by the authors as "a brittle
    mirage" outside the training distribution (Findings of the ACL: ACL 2026). Prompted
    chain-of-thought improved Blocksworld planning only when examples were highly specific to the problem class, and gains vanished as stack size exceeded that
    in the examples. [Marr:A] [Evidence:computational] [@zhao2025chain; @stechly2024chain]

41. Traces are not the algorithm: chain-of-thought explanations can omit the feature that
    actually drove the answer (for example answer-position bias) and rationalise wrong
    answers (Turpin et al.); Transformers trained from scratch on formally verifiable traces
    produced invalid traces even when the answer was right, models trained on traces
    unrelated to the problem performed about as well and generalised better out of
    distribution, RL post-training raised answer accuracy without raising trace validity,
    and trace length did not track problem complexity (Valmeekam et al. 2026). [Marr:A]
    [Evidence:computational] [@turpin2023language; @valmeekam2025beyond;
    @kambhampati2025reasoning]

42. Incoherent implicit world models: using metrics derived from the Myhill-Nerode theorem
    (do two prefixes that lead to the same state license the same continuations; are
    prefixes leading to different states distinguished), Vafa et al. found that
    Transformers trained on New York taxi routes made almost always valid next turns and
    supported accurate state probes yet failed sequence compression, implied street maps
    with impossible streets, and broke down under small detours; LLMs that solved seating
    logic puzzles also scored low on compression; in Othello, a model trained on synthetic
    games passed the metrics while one trained on championship games did not. [Marr:A]
    [Evidence:computational; Evidence:formal] [@vafa2024evaluating] (contrast with
    Othello probing results, KQ6; mechanistic tests in 12)

43. Role-filler binding in image generation and image-text matching: DALL·E 2 failed to
    reliably render binding, coordination, comparatives, negation and other common
    syntactic processes (Leivada, Murphy & Marcus); DALL·E 2 images matched prompts for
    15 basic physical and social relations (for example spatial relations and
    agent-patient actions) only about 22% of the time by human judgement (Conwell &
    Ullman, preprint) [corrected by verifier]; on
    Winoground, in which two captions contain exactly the same words in a different order
    (so that the same words fill different roles), none of the state-of-the-art
    vision-language models tested did much better than chance. [Marr:A] [Evidence:computational]
    [@leivada2023dalle; @conwell2022testing; @thrush2022winoground]

44. ARC: in 2024 the state of the art on the ARC-AGI-1 private set rose from 33% to 55.5%,
    driven by program synthesis guided by deep learning and by test-time training. On
    ARC-AGI-2, built for multi-rule, multi-step, contextual and in-context-symbol
    composition and verified as solvable by at least two non-expert humans per task,
    frontier systems scored 0.9–3.0% in May 2025; the ARC Prize 2025 Kaggle winner reached
    24% on the private set, and the organisers report that frontier reasoning
    performance "remains fundamentally constrained to knowledge coverage". All three are
    technical reports by the benchmark's organisers, not peer-reviewed. [Marr:C/A]
    [Evidence:computational] [@chollet2024arc; @chollet2025arcagi; @chollet2026arc]

45. Planning with obfuscated vocabulary: in autonomous plan generation on
    International-Planning-Competition-style domains the best model (GPT-4) averaged about
    12% success; PlanBench includes "Mystery Blocksworld", in which action and predicate
    names are replaced by unrelated words while the domain's logic is unchanged, and LLM
    plan generation fell short across capabilities; o1 was a large improvement but did not
    saturate the benchmark (preprint). Detailed treatment in 11. [Marr:A] [Evidence:computational]
    [@valmeekam2023planbench; @valmeekam2023planning; @valmeekam2024llms;
    @kambhampati2024large]

#### Inferences
- The failures share a structure that maps onto the criteria in KQ1: the reversal curse and
  Winoground violate role-filler independence and converse inference; GSM-Symbolic, token
  bias and counterfactual tasks violate invariance of a rule to the values of its variables
  (Marcus's universally quantified mappings); Faith and Fate, the illusion-of-thinking
  collapse and "easy problems remain hard" violate productivity; Vafa et al. and Saparov &
  He show that locally valid steps do not add up to a coherent structured model or a
  systematic search.
- Reasoning-tuned models move the threshold at which failure begins (findings 28, 44, 45)
  rather than removing the dependence on familiarity; this is what a symbolic reading
  predicts if serial generation and search are being added without variables that are
  bound independently of surface tokens (see KQ4, finding 53).

#### Gaps
- Most LLM studies test closed commercial models whose training data are unknown, so
  "out of distribution" is estimated by construction (counterfactual variants, fictional
  vocabularies) rather than verified against the corpus.
- Results on the newest (2026) reasoning models for GSM-Symbolic, reversal and analogy
  counterfactuals were not found in peer-reviewed form during this search.

### KQ4. Formal expressivity limits

#### Takeaway
Theory now explains much of the empirical boundary. Transformers that answer in a single
forward pass with realistic (logarithmic) precision lie in a small parallel circuit class
(uniform TC0); they cannot represent some periodic and hierarchical languages robustly, and
cannot compute some inherently serial functions unless standard complexity conjectures fail.
Chain-of-thought raises expressive power in proportion to the number of generated steps,
but expressivity results say what a network could represent, not what training finds or what
deployed models do. Learnability results (min-degree bias, RASP-L, shortcuts) explain why
networks that can represent a general algorithm often learn a length- or
distribution-bound one.

#### Cited findings

46. Hahn proved that self-attention, with hard or soft attention, cannot model periodic
    finite-state languages such as PARITY or hierarchical structure such as Dyck languages
    unless the number of layers or heads grows with input length; for soft attention the
    limitation takes the form of decisions whose confidence decays with length. Chiang and
    Cholak showed by explicit construction that Transformers exist that recognise PARITY
    and FIRST with perfect accuracy at arbitrary lengths, and that layer normalisation can
    restore confidence (only with ε = 0, not the nonzero ε used in practice); but trained
    Transformers did not learn PARITY, and Transformers trained on FIRST failed to
    generalise from shorter to longer strings, which the authors remedied by scaling
    attention logits by log n [corrected by verifier]. Hao, Angluin and Frank placed unique
    hard-attention Transformers in AC0, subsuming Hahn's hard-attention results. [Marr:A]
    [Evidence:formal] [@hahn2020theoretical; @chiang2022overcoming; @hao2022formal]

47. Neural networks and the Chomsky hierarchy: across 20,910 trained models on 15 tasks,
    grouping tasks by Chomsky-hierarchy level predicted out-of-distribution (length)
    generalisation: for the tasks tested, RNNs and Transformers failed on non-regular
    tasks, LSTMs handled regular and counter tasks, and only networks augmented with
    structured memory (stack or tape) generalised on context-free and context-sensitive
    tasks; in some cases extensive data and training never produced non-trivial
    generalisation although the models had sufficient capacity to fit the training data
    perfectly [corrected by verifier]. [Marr:A] [Evidence:computational] [@deletang2023neural]

48. Merrill and Sabharwal proved that Transformers with arithmetic precision logarithmic in
    input length can be simulated by constant-depth logspace-uniform threshold circuits
    (uniform TC0); hence, if L ≠ P, they cannot accurately solve linear equalities or decide
    membership in an arbitrary context-free grammar with empty productions. They attribute
    the limit to the architecture's parallelism and conjecture a general "parallelism
    trade-off" for any similarly parallelisable architecture. [Marr:A/I — precision is an
    implementational parameter; the class bound is algorithmic] [Evidence:formal]
    [@merrill2023parallelism]

49. Function composition: a communication-complexity argument shows that a single
    Transformer layer cannot compose two functions (for example find a person's grandparent
    from a parent relation) once the function domains are large enough, with the failure
    already visible empirically at small domains, and that several compositional tasks
    thought hard for LLMs are unlikely to be solvable for large instances under standard
    complexity conjectures. [Marr:A] [Evidence:formal] [@peng2024limitations]

50. Turing-completeness results do not contradict these bounds: Transformers are Turing
    complete only with unbounded (arbitrary) precision and unbounded decoding steps (and
    Pérez et al.'s construction also uses hard attention) [corrected by verifier]; the
    survey by Strobl et al. reconciles apparently contradictory expressivity results by
    making precision, attention type, positional encoding and decoding assumptions
    explicit. [Marr:A/I] [Evidence:formal; Evidence:review] [@perez2021attention;
    @strobl2024formal]

51. Chain-of-thought, stated precisely (Merrill & Sabharwal 2024): a decoder-only
    Transformer allowed t(n) intermediate decoding steps gains power that depends on t(n):
    with O(log n) steps it goes only slightly beyond the no-CoT bound; with a linear
    number of steps (and the paper's "projected pre-norm" layer-norm variant) it recognises
    all regular languages, which is not possible without CoT under standard conjectures, and
    stays within the context-sensitive languages; with polynomially many steps (and
    "generalized pre-norm") it recognises exactly the problems solvable in polynomial
    time. What this establishes: an upper and lower bound on what such idealised
    decoders can represent as a function of the length of their own intermediate output.
    What it does not establish: that gradient training finds these constructions; that the
    natural-language chains produced by deployed LLMs implement them or are faithful to
    the computation (finding 41); or any out-of-distribution or length generalisation,
    which concerns learning rather than representation. [Marr:A] [Evidence:formal]
    [@merrill2024expressive]

52. Related results agree: bounded-depth log-precision Transformers cannot directly output
    answers to basic arithmetic and linear-equation tasks unless size grows
    super-polynomially (assuming TC0 ≠ NC1), but constant-size autoregressive Transformers
    can solve them by generating derivations (Feng et al.) [corrected by verifier]; constant-depth, constant-precision Transformers without CoT are in AC0,
    while with T steps of CoT they can solve any problem with Boolean circuits of size T
    (Li et al.). [Marr:A] [Evidence:formal] [@feng2023towards; @li2024chain]

53. Inference from 51–52 (symbolic reading). The extra power in every CoT result comes from
    serial generation in which each step writes discrete tokens that later steps read: the
    network plus its own output buffer functions as a sequential machine with a read/write
    tape. That is the architectural feature (addressable, serially updated symbolic memory)
    that the symbolic camp argues reasoning needs (cross-reference 08). This is an
    interpretation linking an algorithmic-level result to an architectural claim, not a
    finding of the cited papers. [Marr:A/I] [Evidence:theoretical]

54. Generalisation on the unseen: for sparse Boolean target functions learned by
    (stochastic) gradient descent and evaluated on a region of the input space never seen
    in training, theoretical and experimental evidence indicates that a class of models
    including instances of Transformers, random-features models and linear networks learns
    a "min-degree interpolator" (the interpolant with least Fourier mass on high-degree
    terms), which the authors offer as an explanation of length-generalisation failures on
    Boolean tasks; they note that the min-degree bias may fade in other models or
    non-sparse regimes [corrected by verifier]. Reading this as a formal counterpart of
    Marcus's training-space argument (finding 4) is this note's interpretation. [Marr:A]
    [Evidence:formal; Evidence:computational] [@abbe2023generalization]

55. Shortcuts: shallow Transformers can exactly simulate any finite-state automaton on
    sequences of length T with o(T) layers through "shortcut" solutions (O(log T) depth
    always suffices; constant depth is common, analysable with Krohn-Rhodes theory);
    standard training finds such shortcuts, and they are brittle out of distribution.
    [Marr:A] [Evidence:formal; Evidence:computational] [@liu2023transformers]

56. RASP-L conjecture: a decoder-only Transformer trained to completion is likely to
    length-generalise on an algorithmic task when the task can be solved by a short program
    in RASP-L (a restricted version of RASP, a programming language whose primitives
    correspond to Transformer operations) that works for all lengths, and the training data
    are diverse enough that no shorter RASP-L program fits them in distribution only. The
    authors call the conjecture informal and phenomenological rather than mechanistic; they
    report that it captures most known instances of length generalisation, is consistent
    with the failures they observed on standard addition, parity and copying with repeated
    tokens, and guided reformulations (index hints, reversed output order, scratchpads)
    that improved parity and addition [corrected by verifier]. Huang et al. later proved, for an
    idealised inference scheme with learnable absolute positional encodings, which
    functions are identifiable in the limit from long inputs, and validated the theory as a
    predictor of success and failure. [Marr:A] [Evidence:formal; Evidence:computational]
    [@zhou2024algorithms; @huang2025formal]

57. Empirical length generalisation is fragile: naive fine-tuning showed length
    generalisation deficits independent of scale, partly relieved by scratchpad prompting
    (Anil et al.); positional-encoding choice changed length generalisation substantially
    (Kazemnejad et al.); with the right data format and position encoding a standard
    Transformer reached 2.5 times the training length on addition, but success varied
    widely with random seed and data order (Zhou et al. 2024b, preprint). [Marr:A]
    [Evidence:computational] [@anil2022exploring; @kazemnejad2023impact;
    @zhou2024transformers]

58. Grokking narrows but does not close the gap for composition: Transformers trained far
    past overfitting learned implicit two-hop composition and comparison over stored facts,
    but on out-of-distribution facts they generalised systematically for comparison and not
    for composition; the authors trace the difference to how the generalising circuit is
    configured across layers. [Marr:A] [Evidence:computational] [@wang2024grokking]

#### Inferences
- The formal and empirical literatures agree on a two-part boundary. Representation: in a
  single pass, a log-precision Transformer cannot compute inherently serial functions
  (composition chains, CFG membership, state tracking) for unbounded inputs. Learning: even
  when a general algorithm is representable (with CoT, or within RASP-L), gradient
  training on a finite distribution selects interpolants (min-degree, shortcuts) that are
  correct only on the training region.
- The architectural remedies that work in this literature (stacks, tapes, index
  embeddings, serial decoding with an external buffer) supply what symbolic theories posit:
  addressable memory and variables that range over positions or values independently of
  their training frequency (cross-reference 08, 12).

#### Gaps
- No result found bounds the expressivity of current LRMs as deployed (mixtures of
  experts, tool use, very long contexts with non-standard positional schemes); the theory
  applies to idealised architectures.
- Learnability of CoT algorithms under realistic training (as opposed to expressivity) has
  only partial theory; results like Huang et al. 2025 assume idealised inference.

### KQ5. Diagnostics that separate algorithm from surface statistics

#### Takeaway
A system implements an algorithm over variables if its behaviour is invariant to every
change that leaves the algorithm's inputs and structure unchanged and degrades only with the
algorithm's own complexity. Six families of tests operationalise this, each with a clear
prediction and representative studies.

#### Cited findings

59. Length (productivity) generalisation: train on short instances, test on longer ones
    generated by the same rule. Prediction for an algorithm: accuracy limited only by
    resources. Instances: SCAN length split; PCFG productivity; Chomsky-hierarchy tasks;
    multiplication and puzzles by size; Blocksworld stack size. [Marr:A]
    [Evidence:computational] [@lake2018generalization; @hupkes2020compositionality;
    @deletang2023neural; @dziri2023faith; @stechly2024chain]

60. Novel role-filler combinations (strong systematicity): a familiar item in a role it never
    filled in training, or a familiar relation queried in the converse direction.
    Prediction: no cost. Instances: SCAN add-jump; COGS subject-to-object; SLOG; reversal
    curse; Winoground. [Marr:A] [Evidence:computational] [@hadley1994systematicity;
    @lake2018generalization; @kim2020cogs; @li2023slog; @berglund2024reversal;
    @thrush2022winoground]

61. Invariance to irrelevant surface perturbation: change numbers, names, order of options
    or add irrelevant clauses. Prediction: no change. Instances: GSM-Symbolic and NoOp;
    GSM-IC; token-bias tests; answer-order effects in analogies; CoT biasing features.
    [Marr:A] [Evidence:computational] [@mirzadeh2025gsmsymbolic; @shi2023large;
    @jiang2024peek; @lewis2025evaluating; @turpin2023language]

62. Counterfactual task variants: change a parameter of the task that the same algorithm
    handles (base of arithmetic, indexing convention, alphabet order, cipher shift).
    Prediction: equal accuracy, or a cost explained by the variant's real complexity.
    Instances: counterfactual tasks; embers of autoregression; counterfactual analogies;
    unpuzzles. [Marr:A] [Evidence:computational] [@wu2024reasoning; @mccoy2024embers;
    @lewis2024using; @malek2025frontier]

63. Obfuscated vocabularies and fictional content: replace content words with nonsense or
    unrelated words while keeping the logic. Prediction: no change for a formal reasoner.
    Instances: fictional ontologies in PrOntoQA; Mystery Blocksworld; fictitious entities
    in the reversal curse; SCAN's "dax" logic. [Marr:A] [Evidence:computational]
    [@saparov2023language; @valmeekam2023planbench; @berglund2024reversal]

64. Structural coherence of the implied model: test whether states reached by different
    paths are treated as the same state, and different states are distinguished, rather
    than only whether the next move is legal; and test whether intermediate steps are
    valid, not only whether answers are right. Instances: Myhill-Nerode compression and
    distinction metrics; proof parsing of chains of thought; trace validity. [Marr:A]
    [Evidence:computational; Evidence:formal] [@vafa2024evaluating;
    @saparov2023language; @valmeekam2025beyond] (mechanistic counterpart in 12)

65. Human comparison on the same items: diagnostics are informative only relative to a
    reasoner known to use the target competence. Instances with human data: Lake, Linzen
    and Baroni's instruction learning; Lewis and Mitchell's counterfactual analogies
    (humans robust); ARC-AGI-2 (every task human-verified); Lampinen et al.'s content effects
    (humans and models both show them). [Marr:C/A] [Evidence:behavioural]
    [@lake2019human; @lewis2024using; @chollet2025arcagi; @lampinen2024language]

#### Inferences
- The diagnostics are graded, not binary. A system can pass one family and fail another (for
  example, o1 improves on counterfactual variants but keeps probability sensitivity,
  finding 28). A reasoned verdict needs the full battery on the same task family.
- Behavioural invariance is necessary but not sufficient evidence of a symbolic algorithm;
  the complementary test is causal-abstraction or circuit analysis showing that internal
  variables mediate behaviour (12).

#### Gaps
- No shared, multi-diagnostic battery applied to the same models with human controls was
  found; each study uses one or two diagnostics.
- Thresholds for "invariance" (what size of drop counts as a failure, given that humans
  also show content and frequency effects) are not standardised.

### KQ6. Contested results, narrowing gaps, and the symbolic camp's reply
(Summary; details in Challenges and responses below.)

#### Takeaway
Several symbolic-camp claims have been challenged by systems that close particular gaps:
meta-learned networks on systematic instruction learning, pre-trained or long-trained
Transformers on hierarchical generalisation, encoder-decoder networks on the past tense,
code-executing LLMs on counterfactual analogies, and reasoning models on puzzles and ARC.
The symbolic camp's replies, where they exist, are that the successes are narrow (they fail
slightly outside the meta-training distribution), that the structure is supplied by a
symbolic data generator or by an external executor, or that the original failures were
measured correctly once confounds are removed.

#### Cited findings

66. Meta-learning for compositionality (MLC): a standard Transformer trained on a stream of
    compositional instruction-learning episodes, each generated from a different
    grammar, matched or exceeded human systematicity and error patterns on a novel
    instruction-learning task and improved results on SCAN and COGS splits; Lake and Baroni
    present this as meeting Fodor and Pylyshyn's challenge. An earlier memory-augmented
    meta sequence-to-sequence learner solved several SCAN splits. [Marr:A]
    [Evidence:computational; Evidence:behavioural] [@lake2023human; @lake2019compositional]

67. Replies to MLC: Goodale and Mascarenhas (TACL) found that the MLC model struggles with
    rules even slightly outside its meta-training distribution and behaves unsystematically
    on many within-distribution problems, concluding the challenge "remains unmet"; Woydt et
    al. (preprint position paper) argue that MLC succeeds only under a narrow definition of
    the meta-learning set-up. [Marr:A] [Evidence:computational; Evidence:theoretical]
    [@goodale2026fodor; @woydt2025fodor]

68. Hierarchical generalisation can emerge: pre-trained seq2seq models (T5, BART and
    multilingual variants) generalised hierarchically on question formation and
    passivisation in English and German, though after far more data than children receive;
    vanilla Transformers generalised hierarchically after very long training ("structural
    grokking"), with an inverted-U dependence on depth; the language-modelling objective,
    unlike seq2seq or classification objectives, consistently produced hierarchical
    generalisation on synthetic datasets. [Marr:A] [Evidence:computational]
    [@mueller2022coloring; @murty2023grokking; @ahuja2025learning]

69. Architecture and training details matter on benchmarks: relative positional encodings,
    embedding scaling, early stopping on proper validation sets and Universal Transformer
    variants raised COGS from 35% to 81% and PCFG productivity from 50% to 85%, and gave
    100% on a re-split SCAN length task whose training outputs run to 26 tokens (20% at
    the standard 22-token cutoff); the differences were invisible on IID splits. The
    authors state that length generalisation was then solved only by hybrid neurosymbolic
    approaches [corrected by verifier]. Other architectural changes also improved
    compositional splits. [Marr:A] [Evidence:computational] [@csordas2021devil;
    @ontanon2022making]

70. Benchmark confounds: some of COGS's apparently impossible generalisation splits were
    traced to incidental details of its logical forms; after semantically equivalent
    reformatting, baseline models gained traction, and the authors proposed ReCOGS, which
    remains challenging. [Marr:A] [Evidence:computational] [@wu2023recogs]

71. Analogy rebuttal: Webb, Holyoak and Lu reported that LLMs generalise to the
    counterfactual analogy variants when augmented with the ability to write and execute
    code, and read this as supporting emergent analogical reasoning. [Marr:A]
    [Evidence:computational] [@webb2025evidence]

72. Illusion-of-thinking dispute: a comment (non-peer-reviewed; an early version listed an
    AI system as co-author, later removed) argued that the Tower of Hanoi failures partly
    reflected output-token limits, that the automated scoring misclassified truncation as
    failure, and that river-crossing instances with N > 5 and boat capacity 3 are
    unsolvable; in preliminary tests, asking for a generating program (a Lua function)
    instead of an exhaustive move list gave very high accuracy on 15-disk Tower of Hanoi
    [corrected by verifier].
    A replication found the Hanoi failures were "not purely" output constraints (models
    still stumbled at around 8 disks with stepwise prompting) and that solvable
    river-crossing instances with over 100 pairs were solved. [Marr:A]
    [Evidence:computational] [@lawsen2025comment; @dellibardavarela2025rethinking]

73. Length generalisation by engineered positions: adding an embedding that encodes each
    digit's position relative to the start of its number let Transformers trained on
    20-digit addition reach up to 99% on 100-digit addition. [Marr:A]
    [Evidence:computational] [@mcleish2024transformers]

74. Reversal curse mitigations: training on reversed strings (preserving entity spans)
    substantially improved reversal tasks; factorisation-agnostic objectives mitigated it;
    a design based on a joint-embedding predictive architecture broke it without data
    augmentation or non-causal masking, and added memory layers further improved
    generalisation [corrected by verifier]. [Marr:A]
    [Evidence:computational] [@golovneva2024reverse; @kitouni2024factorization;
    @wang2025reversal]

75. Emergent board-state representation: a sequence model trained only on legal Othello
    moves developed an internal representation of the board that probes could read and
    interventions could manipulate, which its authors took as evidence against "surface
    statistics" alone (details in 12). [Marr:A] [Evidence:computational]
    [@li2023emergent]

76. Human content effects: LLMs, like humans, are more accurate on syllogisms, NLI and Wason
    problems when content supports the logical answer; on the Wason task humans did much
    worse than large models. This complicates the use of idealised human logic as the
    baseline. [Marr:C/A] [Evidence:behavioural; Evidence:computational]
    [@lampinen2024language]

77. Systematicity in situated agents: a fairly generic agent that manipulated and
    positioned objects in a simulated 3D room generalised well to never-seen instructions;
    performance depended on the number of object and word experiences, the visual
    invariances afforded by the agent's egocentric frame of reference, and the variety of
    visual input, leading the authors to suggest that richly varying, multi-modal
    experience increases networks' propensity to generalise systematically. [Marr:A] [Evidence:computational]
    [@hill2020environmental]

#### Inferences
- Many of the successful remedies add or presuppose structure: index embeddings act as
  variable addresses (73); code execution supplies an exact symbolic interpreter (71); ARC
  progress comes from program synthesis and refinement loops (44); MLC's episodes are
  generated by explicit grammars (66). The symbolic camp can accept these as evidence for its
  thesis that systematic generalisation needs symbolic structure somewhere in the system,
  while acknowledging that the structure need not be hand-built in the network's weights.
- The cases where vanilla networks reach hierarchical or systematic generalisation (68, 75,
  58) require orders of magnitude more data or training than humans and remain
  distribution-bound (Vafa et al. show the Othello result depends on synthetic, diverse
  training data). That makes them evidence about learnability under special conditions, not
  about the human-like efficiency the criteria (finding 13) target.

#### Gaps
- No peer-reviewed reply by Lake and Baroni to Goodale and Mascarenhas was found.
- No peer-reviewed reply from Webb, Holyoak and Lu was found that addresses whether code
  execution makes the system hybrid (and therefore support for, rather than against, the
  symbolic thesis).
- Peer-reviewed replication of the illusion-of-thinking dispute was not found; both
  replies located are arXiv preprints.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| marcus1998rethinking | Universally quantified one-to-one mappings (identity) | Back-propagation networks; humans (argument) | Test values outside the training space | Networks fail to extend the mapping to untrained feature values (status note: formalised by abbe2023generalization) | Generalising a rule to arbitrary instances needs variables bound to values | C/A | replicated |
| marcus1992overregularization | Past-tense overregularisation in spontaneous speech | 83 children, 11,521 utterances | Error rate over age; correlation with input regular-verb proportion | Median 2.5%, steady low rate, not tied to input statistics | Default rule plus blocking memory, not one associative network | A | contested |
| lake2018generalization | SCAN command-to-action translation | Seq2seq RNNs (SRN, LSTM, GRU, attention) | Random, length and add-jump splits | 99.8% random; ≤20.8% length; ≤1.2% add-jump | No systematic composition of a primitive in a new role; no productive iteration | A | replicated |
| loula2018rearranging | SCAN template splits | Seq2seq RNNs | Hold out "X around right" and similar | Generalise only with many examples of the exact template | Failure is not about new words; composition of known functions fails | A | replicated |
| keysers2020measuring | CFQ question to SPARQL; MCD splits | Transformer, LSTM, universal Transformer | Maximise compound divergence, keep atoms fixed | Strong negative correlation of accuracy with compound divergence | Novel compounds of familiar atoms defeat the models | A | replicated |
| kim2020cogs | COGS sentence to logical form | Transformer, LSTM | Lexical and structural generalisation splits | 96–99% in-distribution vs 16–35% generalisation (status note: wu2023recogs; csordas2021devil) | Lexical and structural role recombination fail | A | contested |
| li2023slog | SLOG structural splits | Transformers incl. pre-trained; structure-aware parser | 17 novel-structure cases | ≤40.6% Transformers; 70.8% structure-aware parser | Structural generalisation is the hard core | A | single study |
| mccoy2020syntax | Question formation, tense reinflection | Seq2seq variants, tree-structured nets | Ambiguous training (linear vs hierarchical rule) | Only tree-structured models generalise hierarchically (status note: mueller2022coloring; murty2023grokking; ahuja2025learning) | Hierarchical bias must be built into architecture | A | contested |
| yedetore2023poor | Question formation from child-directed speech | LSTM, Transformer trained on CHILDES | Child-scale input | Linear rather than hierarchical generalisation | Generic sequence biases insufficient at child-scale data | C/A | single study |
| mccoy2019right | HANS diagnostic for NLI | BERT and others trained on MNLI | Cases where overlap heuristics fail | Very poor accuracy | Benchmark success via heuristics, not structure-sensitive inference | A | replicated |
| dziri2023faith | Multiplication, logic grids, DP as computation graphs | GPT-3/3.5/4, LLaMA, FlanT5; fine-tuned GPT-3 | Depth and width beyond training | Near-zero accuracy at higher complexity; subgraph-frequency effect | Composition reduced to matching of seen subcomputations | A | single study |
| mccoy2024embers | Deterministic tasks varying output, input, task probability | Five LLMs | High vs low probability variants | Cipher decoding 51% vs 13% (GPT-4) (status note: mccoy2024language, same group) | Accuracy depends on irrelevant probability, not rule | A | replicated |
| wu2024reasoning | 11 default vs counterfactual tasks | GPT-4 and other LLMs | Base-9 arithmetic, 1-based indexing, etc. | Consistent degradation on counterfactuals | Abstract skill only to an extent; frequent reliance on narrow, non-transferable procedures [corrected by verifier] | A | replicated |
| berglund2024reversal | Fine-tune on "A is B", test "B is A" | GPT-3, Llama-1; GPT-4 on real facts | Direction of query | Converse at chance after fine-tuning; 79% vs 33% (GPT-4) (status note: allenzhu2025physics; kitouni2024factorization) | No role-filler independence for stored relations | A | replicated |
| mirzadeh2025gsmsymbolic | Templated grade-school maths | Open and closed LLMs | Change numbers; add clauses; add irrelevant clause | Accuracy falls; up to 65% drop with irrelevant clause (status note: shi2023large) | Not invariant to variable values or irrelevant content | A | replicated |
| zhang2023paradox | SimpleLogic propositional reasoning | BERT | Two sampling distributions over same problems | Near-perfect in-distribution, fails on other distribution | Learned statistical features rather than the reasoning function | A | single study |
| lewis2024using | Letter-string analogies with counterfactual alphabets | Humans; GPT-3, 3.5, 4 | Permuted alphabets, symbols | Humans stay high; GPT declines sharply (status note: webb2025evidence) | Analogy without robust abstract mapping | A | contested |
| shojaee2025illusion | Controllable-complexity puzzles | LRMs and paired LLMs | Increase puzzle size | Accuracy collapse; effort declines; explicit algorithm not used (status note: lawsen2025comment; dellibardavarela2025rethinking) | No faithful execution of a known algorithm at scale | A | contested |
| vafa2024evaluating | Myhill-Nerode coherence metrics | Transformers on NYC taxi routes; Othello models; LLMs on logic puzzles | Compression, distinction, detours | Valid next moves but incoherent implied maps; failure under detours | Next-step accuracy does not imply a structured world model | A | single study |
| lake2023human | Meta-learning for compositionality vs humans | Transformer (MLC); human adults | Episodes from varied grammars; novel instruction task | MLC matches human systematicity and errors (status note: goodale2026fodor; woydt2025fodor) | Challenge: systematicity from meta-learning | A | contested |
| deletang2023neural | Formal-language tasks across Chomsky hierarchy | RNN, LSTM, Transformer, stack/tape-augmented nets (20,910 models) | Test on longer strings | Only memory-augmented nets generalise on CF/CS tasks | Structured (stack/tape) memory needed beyond regular languages | A | single study |
| merrill2023parallelism | Circuit-complexity bound | Log-precision Transformers (formal) | Proof | Contained in uniform TC0 (status note: consistent results in strobl2024formal) | Single-pass Transformers cannot do inherently serial symbolic computation (if L ≠ P) | A/I | replicated |
| merrill2024expressive | Expressivity with CoT steps | Decoder-only Transformers (formal) | Vary number of intermediate steps | Log: little gain; linear: all regular languages; polynomial: exactly P (status note: feng2023towards; li2024chain) | Serial generation into a buffer adds power; says nothing about learning | A | replicated |
| abbe2023generalization | Generalisation on the unseen for sparse Boolean functions | Transformers, random features, linear nets | Hold out a region of input space | Min-degree interpolator learned | Formal version of the training-space limit | A | single study |
| chollet2025arcagi | ARC-AGI-2 novel abstract tasks | Frontier AI systems; 407 human testers | Novel multi-rule compositional tasks | AI 0.9–3.0% (May 2025); each task solved by ≥2 humans (status note: non-peer-reviewed report) | Few-shot novel composition remains a human advantage | C/A | single study |

## Challenges and responses

C1. Past tense revisited. Kirov and Cotterell argued that modern encoder-decoder networks
"obviate most of Pinker and Prince's criticisms" [@kirov2018recurrent]. Responses from
within computational linguistics: the networks' fit to human nonce-word judgements was
unstable across runs and, aggregated, worse than an older rule-based model
[@corkery2019encoder]; on German plurals, such networks generalised the most frequently
produced plural class but did not show speakers' variability or their 'regular' extension
of two other suffixes to phonologically atypical nouns, which the authors read as difficulty
with minority-class generalisation [corrected by verifier] [@mccurdy2020inflecting].
Separately, Maratsos argued that low overall overregularisation rates would be expected even
if overregularisations were a genuine grammatical alternative rather than speech errors, and
reported substantial overregularisation periods in three longitudinal children (Abe, Adam and
Sarah) [corrected by verifier] [@maratsos2000overregularizations]. The
dual-mechanism side's reply is the dissociation evidence collected by Pinker and Ullman
[@pinker2002past]. Status: contested.

C2. Systematicity as an empirical claim. Johnson argued that the systematicity claim for
language is either false or not well defined, which weakens it as an a priori constraint on
architecture [@johnson2004systematicity]. The camp's later strategy, represented by
Quilty-Dunn et al., is to rest the LoT on converging empirical evidence for six format
properties rather than on systematicity alone [@quiltydunn2023best; @quiltydunn2023language].
The modern benchmarks address only the definitional part of Johnson's complaint: they make
the claim operational by specifying held-out role-filler and structure combinations (KQ2),
but they do not answer his argument that, because words belong to more than one linguistic
category, general statements of systematicity come out false or trivial (an inference; Johnson
did not propose such benchmarks) [corrected by verifier].

C3. Meta-learned systematicity. Lake and Baroni's MLC [@lake2023human] is the strongest
challenge to Fodor and Pylyshyn's conclusion. Responses: failure on rules slightly outside
the meta-training distribution and unsystematic behaviour within it [@goodale2026fodor]; and
the argument that the success depends on a narrowly defined meta-learning set-up
[@woydt2025fodor] (preprint). A further symbolic-camp point (inference, not found stated in a
peer-reviewed reply): the meta-training stream is produced by sampling explicit grammars, so
the systematicity is supplied by a symbolic generator.

C4. Hierarchical bias from data or training time. Pre-training [@mueller2022coloring],
extended training [@murty2023grokking] and the language-modelling objective
[@ahuja2025learning] yield hierarchical generalisation without built-in trees. The
symbolic-camp response draws on the data requirement: pre-trained models needed far more
input than children receive (stated by Mueller et al. themselves), and models trained on
child-scale input preferred the linear rule [@yedetore2023poor]. Ahuja et al.'s Bayesian
interpretation is out of scope; their behavioural result is reported. Status: contested;
the question moves to topic 02 and 10.

C5. Benchmark artefacts and engineering. ReCOGS shows that part of COGS's difficulty came from
its logical-form conventions [@wu2023recogs]; careful configuration lifts several benchmarks
[@csordas2021devil]. Response: the structural cases remain hard (SLOG, ≤40.6% for
Transformers) [@li2023slog], and the configuration effects are invisible on IID splits,
which supports the point that only OOD splits diagnose systematicity [@csordas2021devil].

C6. Analogy. Webb et al.'s emergent-analogy results [@webb2023emergent] were challenged by
counterfactual variants [@lewis2024using; @lewis2025evaluating]; Webb et al. reply that
code-augmented LLMs solve the counterfactual variants [@webb2025evidence]. The symbolic-camp
reading is that an LLM writing and running code is a hybrid whose exact symbolic component is
the interpreter (consistent with 11); whether the reply defeats the counterfactual critique
depends on whether the abstraction is located in the LLM or in the executed program.
Status: contested.

C7. Reasoning models and the illusion of thinking. The illusion-of-thinking results
[@shojaee2025illusion] were criticised for token limits and unsolvable instances
[@lawsen2025comment]; a replication kept part of the original conclusion (Hanoi failures at
moderate size) and withdrew another (river crossing) [@dellibardavarela2025rethinking]. Both
replies are preprints. Independent evidence pointing the same way as the original claim:
reasoning models keep probability sensitivity [@mccoy2024language]; fail trivialised puzzles
[@malek2025frontier]; and score low on full-proof olympiad grading [@petrov2025proof]. The
Kambhampati group argues that intermediate tokens should not be read as reasoning traces
[@valmeekam2025beyond; @kambhampati2025reasoning].

C8. Narrowing on ARC and planning. Deep-learning-guided program synthesis and test-time
training raised the ARC-AGI-1 private-set state of the art to 55.5% in 2024
[@chollet2024arc]; the 2025 Kaggle top score on ARC-AGI-2 was 24%, from an entry built on
test-time training with heavy synthetic-data generation [@chollet2026arc]; o1 made a large
improvement on PlanBench [@valmeekam2024llms]. The organisers name per-task "refinement
loops" as the defining theme of 2025: evolutionary program synthesis, test-time training
in weight space, zero-pretraining networks (a 7M-parameter recursive model is cited as
competitive), and application-layer harnesses around commercial models. Separately, they
report that frontier commercial models' reasoning remains constrained to knowledge
coverage, with knowledge-dependent overfitting to ARC data [@chollet2026arc]. The
symbolic-camp reading, that these gains come from per-task search, refinement and
verification rather than from a network generalising in a single pass, is an inference;
the report itself counts weight-space refinement by small networks among the successes
[corrected by verifier]. The reports are not peer-reviewed.

C9. World models in networks. The Othello result [@li2023emergent] is the main evidence that
sequence training can produce a structured state representation. Vafa et al. found the
result depends on training data: models trained on synthetic games passed coherence tests,
those trained on championship games did not; navigation and logic-puzzle models failed
[@vafa2024evaluating]. Response: structured state can emerge under dense, diverse
coverage of the state space, but it is not guaranteed by next-move accuracy and does not
make the model robust to detours.

C10. Length generalisation can be engineered. Index-like embeddings give 100-digit addition
from 20-digit training [@mcleish2024transformers], and format plus position choices give 2.5x
extrapolation [@zhou2024transformers]. Response: the fix is to give each digit an explicit
address, which is a variable-binding device; and success remains seed-sensitive
[@zhou2024transformers].

C11. Humans are not ideal logicians. Content effects in humans [@lampinen2024language] mean
human performance is also content-sensitive. The symbolic-camp position relies on the
competence-performance distinction; the relevant empirical contrast is that humans remain
robust on counterfactual variants where models degrade [@lewis2024using] and solve every
ARC-AGI-2 task in the human-verified set [@chollet2025arcagi]. No source located directly tests
whether human content effects and model content effects have the same cause.

C12. Learned rather than built-in structure. Botvinick et al., commenting on Lake et al.,
argued that machines should learn structure for themselves rather than have it built in
[@botvinick2017building]; Hill et al. found that an agent's out-of-sample generalisation
depends on its training environment (egocentric perspective, variety of visual input)
[@hill2020environmental]. Response from the target article's side is to keep
compositional and causal structure as the target, whatever its source [@lake2017building].

## Internal debates

D1. Must the structure be innate in the architecture, or can it be learned given the right
priors? Fodor and Pylyshyn and Marcus hold that symbol manipulation over variables must be
part of the cognitive architecture [@fodor1988connectionism; @marcus2001algebraic]; Lake et
al. allow it to be acquired through learning-to-learn and program induction
[@lake2017building; @lake2023human]; Chollet locates intelligence in efficient program
acquisition from minimal priors [@chollet2019measure]. Related to 13 (nativism versus
bootstrapping).

D2. Implementation versus elimination. Whether a network that implements variable binding
(tensor products, index embeddings, memory layers) vindicates or refutes the symbolic camp
depends on whether one accepts Fodor and McLaughlin's requirement that constituents be causally
efficacious [@fodor1990connectionism] or Smolensky's graded alternative
[@smolensky1988proper]. Wang and Sun's binding diagnosis of the reversal curse revives the
question [@wang2025reversal]. Handled in depth in 08 and 12.

D3. Where should the symbolic component sit? Marcus argues for hybrid architectures with
explicit knowledge and reasoning modules [@marcus2020next]; Kambhampati argues that LLMs
cannot reason or plan alone and should generate candidates for external sound verifiers
[@kambhampati2024large]; the expressivity literature shows that serial generation with an
external buffer already turns a Transformer into a more powerful sequential device
[@merrill2024expressive]. Whether CoT-based LRMs count as an internalised symbolic loop or as
a surface imitation is unsettled; Valmeekam et al. argue against reading intermediate tokens
as reasoning traces or as evidence of algorithmic behaviour [@valmeekam2025beyond]
[corrected by verifier]. Detailed in 11.

D4. Is the boundary one of expressivity or of learning? Formal results (TC0, communication
complexity) locate part of the boundary in what a single pass can represent
[@merrill2023parallelism; @peng2024limitations]; others (min-degree interpolators, shortcuts,
RASP-L) locate it in what gradient training selects [@abbe2023generalization;
@liu2023transformers; @zhou2024algorithms]. The symbolic camp's classical arguments are
mostly about the second (generalisation outside the training space) [@marcus1998rethinking],
but the first gives the clearest in-principle limits.

D5. What is the right human baseline? Systematicity as idealised competence
[@fodor1988connectionism] versus measured human performance with content effects and
inductive biases [@lake2019human; @lampinen2024language]. The answer determines whether
"human-like" error patterns (claimed for MLC) count for or against a model.

## Open questions

- Does MLC-style meta-learning generalise to grammars drawn from a family that differs in a
  specified structural respect (new rule types, deeper nesting) from every meta-training
  grammar, at human accuracy? A preregistered split with human controls would settle it.
- If an LRM is given unlimited output tokens and a correct algorithm in the prompt, does its
  accuracy on Tower of Hanoi or multi-digit multiplication stay flat as size grows, or
  decline with size at a rate that error compounding predicts? Measuring per-step error
  against instance size would distinguish a resource limit from an algorithmic one.
- Does a Transformer with index embeddings or memory layers that breaks the reversal curse
  also pass converse inference for three-place relations and novel role assignments
  (agent-patient-recipient) without additional data? A fully crossed role-filler test
  would answer this.
- Do the internal variables that causal-abstraction analysis identifies in a network (12)
  predict which of the six behavioural diagnostics (KQ5) it passes? A study applying both
  to the same models would test whether mechanistic and behavioural criteria agree.
- At child-scale input, does any architecture without explicit hierarchical structure
  generalise question formation hierarchically? A controlled comparison at CHILDES scale
  across objectives (including the language-modelling objective) would settle whether
  Ahuja et al.'s result survives the data constraint.
- Are human content effects and model content effects produced by the same manipulation
  profile? Crossing believability with counterfactual task parameters, in both humans and
  models on identical items, would test whether models differ from humans in kind or only
  in degree.
- Under which training distributions does next-move accuracy coincide with Myhill-Nerode
  coherence? Varying coverage of the state space systematically (as Vafa et al. began)
  would give a learnability curve for structured world models.

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual items R52 and R53 of
`workflows/residuals_triage_2026-12-07.json`. No new works were added, so no `_p90`
verification file was created. The checks are recorded in place in the existing records:
`bibliography/verification/09_reasoning_boundary_ood_p1.json` (Csordás, Irie & Schmidhuber
2021; fidelity changed from supported to partially for the claim as first stated) and
`09_reasoning_boundary_ood_p2.json` (Lewis & Mitchell 2024; status changed from verified
to corrected). Finding 69 and the Sources entry for Lewis and Mitchell (2024) were
corrected in place.

- **R52 (notes fix): Csordás et al. (2021), finding 69.** Outcome: corrected in place
  [corrected by verifier]; full text (ACL Anthology) read. The standard SCAN length split
  trains on outputs of up to 22 tokens. Following Newman et al. (2020), the authors re-split
  SCAN at several length cutoffs. Configuration changes gave 100% on a re-split SCAN length
  task whose training outputs run to 26 tokens: the best variant was a Universal
  Transformer with relative positional embedding, and the standard Transformer with
  relative positional embedding reached 100% from a 27-token cutoff. At the standard
  22-token cutoff both relative-embedding variants scored 20% (median of five runs), and
  models with absolute positional embedding were near zero at every cutoff. The
  configuration differences were invisible on IID splits. [Marr:A]
  [Evidence:computational] [@csordas2021devil]
  On this note's reading, the challenge to the symbolic camp is real but narrow: a
  Transformer without symbolic components, configured differently, largely mitigates the
  end-of-sequence decision problem that had blocked length extrapolation. The authors
  limit their own result. They say it addresses "a subproblem required for length
  generalization". They say the scores at short cutoffs
  (22–25 tokens) indicate "that the model finds it hard to zero-shot generalize to unseen
  compositions of specific rules", and that "models which assume analogies between rules
  and compositions are necessary" to improve further. They also state that "currently only
  hybrid task-specific neuro-symbolic approaches" solve length generalisation; the hybrids
  they cite include a neural program-synthesis model and a neural-symbolic stack machine
  [@csordas2021devil; @nye2020learning; @chen2020compositional]. Symbolic camp's response:
  the residual failure falls on unseen compositions, which is the systematicity target, and
  the structural cases remain hard after engineering (SLOG, ≤40.6% for Transformers)
  [@li2023slog]. Chapter 09 already carries the corrected wording. The evidence-matrix rows
  E08.6 (`bibliography/evidence_matrix/E08_reasoning_boundary_ood.md`) and E08-06
  (`bibliography/evidence_matrix.md`) still read "gave 100% on SCAN length with a length
  cutoff". They should take the wording of finding 69 at the later matrix stage.
- **R53 (check): Lewis and Mitchell (2024).** Outcome: a peer-reviewed version exists, and
  the record is corrected (status corrected, peer_reviewed true, key kept). OpenAlex gives
  the published location as the Proceedings of the Annual Meeting of the Cognitive Science
  Society, vol. 46. The eScholarship PDF, read in full, is the CogSci 2024 paper in the
  Proceedings of the 46th Annual Conference of the Cognitive Science Society, pp.
  5259–5265. It is marked "Peer reviewed" and has no DOI [@lewis2024using]. The findings
  that cite it stand as stated. In the paper, 136 human participants and GPT-3, GPT-3.5 and
  GPT-4 solved letter-string analogies over the standard alphabet, partly permuted
  alphabets and non-letter symbol alphabets. Human accuracy stayed relatively constant
  across alphabets. Every GPT model declined on permuted alphabets and dropped sharply again
  on symbol sequences. Overall accuracy was 0.753 for humans, 0.488 for GPT-3, 0.350 for
  GPT-3.5 and 0.452 for GPT-4. Error profiles also differed: 38.59% of human errors applied
  a defensible alternative rule, against 22.00% for GPT-4 and 5.81% for GPT-3. Contra Webb
  et al., the GPT models also scored below these human participants, on average, on the
  unpermuted problems. [Marr:A] [Evidence:behavioural; Evidence:computational]
  [@lewis2024using; @webb2023emergent]
  Two caveats, stated by the authors, go the other way. Their participants scored higher
  than Webb et al.'s on the original problems, which they attribute to possible differences
  in protocol or participant pool. They also cite Webb, Holyoak and Lu's code-executing
  GPT-4 as improving on some permuted-alphabet problems, particularly those involving
  counting [@lewis2024using; @webb2025evidence]. The symbolic-camp reading of that reply
  is in C6. Chapter 09 (the sentence on counterfactual letter-string alphabets) and the
  evidence-matrix rows E08.25 and E08-25 still flag this work "(preprint)". The flag
  should be dropped at the later stage.

### Round 3, sync stage (2026-12-07)

- Marr tag (round 3, item T07, proposed by the chapter 02 pass): finding 22 tagged the
  question-formation result of Yedetore et al. [Marr:A]. It is a behavioural result, now
  tagged [Marr:C], and the step to the learners' inductive bias is stated as a linking
  inference [Marr:C/A], as in Chapter 02 Section 3. The landmark row now gives C/A. No
  source was re-read for this change; the yedetore2023poor record
  (`09_reasoning_boundary_ood_p5.json`) holds the round-3 full-text check of its Sections
  4.1, 6.4 and 7.

## Sources

- [@abbe2023generalization] Abbe, E., Bengio, S., Lotfi, A., & Rizk, K. (2023). Generalization on the unseen, logic reasoning and degree curriculum. Proceedings of the 40th International Conference on Machine Learning (ICML 2023); extended version in JMLR. arXiv:2301.13105. verified
- [@ahuja2025learning] Ahuja, K., Balachandran, V., Panwar, M., He, T., Smith, N. A., Goyal, N., & Tsvetkov, Y. (2025). Learning syntax without planting trees: Understanding hierarchical generalization in transformers. Transactions of the Association for Computational Linguistics, 13, 121–141. doi:10.1162/tacl_a_00733. verified
- [@allenzhu2025physics] Allen-Zhu, Z., & Li, Y. (2025). Physics of language models: Part 3.2, knowledge manipulation. International Conference on Learning Representations (ICLR 2025). arXiv:2309.14402. verified
- [@anil2022exploring] Anil, C., Wu, Y., Andreassen, A., Lewkowycz, A., Misra, V., Ramasesh, V., Slone, A., Gur-Ari, G., Dyer, E., & Neyshabur, B. (2022). Exploring length generalization in large language models. Advances in Neural Information Processing Systems 35, 38546–38556. doi:10.52202/068431-2793. verified
- [@bahdanau2019systematic] Bahdanau, D., Murty, S., Noukhovitch, M., Nguyen, T. H., de Vries, H., & Courville, A. (2019). Systematic generalization: What is required and can it be learned? International Conference on Learning Representations (ICLR 2019). arXiv:1811.12889. verified
- [@berglund2024reversal] Berglund, L., Tong, M., Kaufmann, M., Balesni, M., Stickland, A. C., Korbak, T., & Evans, O. (2024). The reversal curse: LLMs trained on "A is B" fail to learn "B is A". International Conference on Learning Representations (ICLR 2024). arXiv:2309.12288. verified
- [@botvinick2017building] Botvinick, M., Barrett, D. G. T., Battaglia, P., de Freitas, N., Kumaran, D., Leibo, J. Z., Lillicrap, T., Modayil, J., et al. (2017). Building machines that learn and think for themselves. Behavioral and Brain Sciences, 40, e255 (commentary). doi:10.1017/s0140525x17000048. verified
- [@chen2020compositional] Chen, X., Liang, C., Yu, A. W., Song, D., & Zhou, D. (2020). Compositional generalization via neural-symbolic stack machines. Advances in Neural Information Processing Systems 33 (NeurIPS 2020). arXiv:2008.06662. verified
- [@chiang2022overcoming] Chiang, D., & Cholak, P. (2022). Overcoming a theoretical limitation of self-attention. Proceedings of the 60th Annual Meeting of the ACL (ACL 2022). arXiv:2202.12172. verified
- [@chollet2019measure] Chollet, F. (2019). On the measure of intelligence. arXiv:1911.01547. preprint. verified
- [@chollet2024arc] Chollet, F., Knoop, M., Kamradt, G., & Landers, B. (2024). ARC Prize 2024: Technical report. arXiv:2412.04604. preprint, non-peer-reviewed technical report. verified
- [@chollet2025arcagi] Chollet, F., Knoop, M., Kamradt, G., Landers, B., & Pinkard, H. (2025). ARC-AGI-2: A new challenge for frontier AI reasoning systems. arXiv:2505.11831. preprint. verified
- [@chollet2026arc] Chollet, F., Knoop, M., Kamradt, G., & Landers, B. (2026). ARC Prize 2025: Technical report. arXiv:2601.10904. preprint, non-peer-reviewed technical report. verified
- [@clark2020transformers] Clark, P., Tafjord, O., & Richardson, K. (2020). Transformers as soft reasoners over language. Proceedings of IJCAI 2020, 3882–3890. doi:10.24963/ijcai.2020/537. verified
- [@conwell2022testing] Conwell, C., & Ullman, T. (2022). Testing relational understanding in text-guided image generation. arXiv:2208.00005. preprint. verified
- [@corkery2019encoder] Corkery, M., Matusevych, Y., & Goldwater, S. (2019). Are we there yet? Encoder-decoder neural networks as cognitive models of English past tense inflection. Proceedings of the 57th Annual Meeting of the ACL, 3868–3877. doi:10.18653/v1/p19-1376. verified
- [@csordas2021devil] Csordás, R., Irie, K., & Schmidhuber, J. (2021). The devil is in the detail: Simple tricks improve systematic generalization of transformers. Proceedings of EMNLP 2021, 619–634. doi:10.18653/v1/2021.emnlp-main.49. verified
- [@dellibardavarela2025rethinking] Dellibarda Varela, I., Romero-Sorozabal, P., Rocon, E., & Cebrian, M. (2025). Rethinking the illusion of thinking. arXiv:2507.01231. preprint. verified
- [@deletang2023neural] Delétang, G., Ruoss, A., Grau-Moya, J., Genewein, T., Wenliang, L. K., Catt, E., Cundy, C., Hutter, M., Legg, S., Veness, J., & Ortega, P. A. (2023). Neural networks and the Chomsky hierarchy. International Conference on Learning Representations (ICLR 2023). arXiv:2207.02098. verified
- [@dziri2023faith] Dziri, N., Lu, X., Sclar, M., Li, X. L., Jiang, L., Lin, B. Y., Welleck, S., West, P., Bhagavatula, C., Le Bras, R., Hwang, J. D., Sanyal, S., Ren, X., Ettinger, A., Harchaoui, Z., & Choi, Y. (2023). Faith and fate: Limits of transformers on compositionality. Advances in Neural Information Processing Systems 36, 70293–70332. doi:10.52202/075280-3081. corrected (author order follows the NeurIPS 36 proceedings record for this DOI; the arXiv version lists West seventh and Welleck twelfth)
- [@feng2023towards] Feng, G., Zhang, B., Gu, Y., Ye, H., He, D., & Wang, L. (2023). Towards revealing the mystery behind chain of thought: A theoretical perspective. Advances in Neural Information Processing Systems 36 (NeurIPS 2023). arXiv:2305.15408. verified
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. Cognition, 28(1–2), 3–71. doi:10.1016/0010-0277(88)90031-5. verified
- [@fodor1990connectionism] Fodor, J., & McLaughlin, B. P. (1990). Connectionism and the problem of systematicity: Why Smolensky's solution doesn't work. Cognition, 35(2), 183–204. doi:10.1016/0010-0277(90)90014-b. verified
- [@golovneva2024reverse] Golovneva, O., Allen-Zhu, Z., Weston, J., & Sukhbaatar, S. (2024). Reverse training to nurse the reversal curse. Conference on Language Modeling (COLM 2024). arXiv:2403.13799. verified
- [@goodale2026fodor] Goodale, M., & Mascarenhas, S. (2026). Fodor and Pylyshyn's systematicity challenge still stands. Transactions of the Association for Computational Linguistics, 14, 1598–1611. doi:10.1162/tacl.a.743. verified
- [@hadley1994systematicity] Hadley, R. F. (1994). Systematicity in connectionist language learning. Mind & Language, 9(3), 247–272. doi:10.1111/j.1468-0017.1994.tb00225.x. verified
- [@hahn2020theoretical] Hahn, M. (2020). Theoretical limitations of self-attention in neural sequence models. Transactions of the Association for Computational Linguistics, 8, 156–171. doi:10.1162/tacl_a_00306. verified
- [@hao2022formal] Hao, Y., Angluin, D., & Frank, R. (2022). Formal language recognition by hard attention transformers: Perspectives from circuit complexity. Transactions of the Association for Computational Linguistics, 10, 800–810. doi:10.1162/tacl_a_00490. verified
- [@hill2020environmental] Hill, F., Lampinen, A., Schneider, R., Clark, S., Botvinick, M., McClelland, J. L., & Santoro, A. (2020). Environmental drivers of systematicity and generalization in a situated agent. International Conference on Learning Representations (ICLR 2020). arXiv:1910.00571. verified
- [@huang2025formal] Huang, X., Yang, A., Bhattamishra, S., Sarrof, Y., Krebs, A., Zhou, H., Nakkiran, P., & Hahn, M. (2025). A formal framework for understanding length generalization in transformers. International Conference on Learning Representations (ICLR 2025). arXiv:2410.02140. verified
- [@hupkes2020compositionality] Hupkes, D., Dankers, V., Mul, M., & Bruni, E. (2020). Compositionality decomposed: How do neural networks generalise? Journal of Artificial Intelligence Research, 67, 757–795. doi:10.1613/jair.1.11674. verified
- [@jiang2024peek] Jiang, B., Xie, Y., Hao, Z., Wang, X., Mallick, T., Su, W. J., Taylor, C. J., & Roth, D. (2024). A peek into token bias: Large language models are not yet genuine reasoners. Proceedings of EMNLP 2024, 4722–4756. doi:10.18653/v1/2024.emnlp-main.272. verified
- [@johnson2004systematicity] Johnson, K. (2004). On the systematicity of language and thought. Journal of Philosophy, 101(3), 111–139. doi:10.5840/jphil2004101321. verified
- [@kambhampati2024large] Kambhampati, S. (2024). Can large language models reason and plan? Annals of the New York Academy of Sciences, 1534(1), 15–18. doi:10.1111/nyas.15125. verified
- [@kambhampati2025reasoning] Kambhampati, S., Stechly, K., & Valmeekam, K. (2025). (How) do reasoning models reason? Annals of the New York Academy of Sciences, 1547(1), 33–40. doi:10.1111/nyas.15339. verified
- [@kazemnejad2023impact] Kazemnejad, A., Padhi, I., Ramamurthy, K. N., Das, P., & Reddy, S. (2023). The impact of positional encoding on length generalization in transformers. Advances in Neural Information Processing Systems 36, 24892–24928. doi:10.52202/075280-1082. verified
- [@keysers2020measuring] Keysers, D., Schärli, N., Scales, N., Buisman, H., Furrer, D., Kashubin, S., Momchev, N., Sinopalnikov, D., Stafiniak, L., Tihon, T., Tsarkov, D., Wang, X., van Zee, M., & Bousquet, O. (2020). Measuring compositional generalization: A comprehensive method on realistic data. International Conference on Learning Representations (ICLR 2020). arXiv:1912.09713. verified
- [@kim2020cogs] Kim, N., & Linzen, T. (2020). COGS: A compositional generalization challenge based on semantic interpretation. Proceedings of EMNLP 2020, 9087–9105. doi:10.18653/v1/2020.emnlp-main.731. verified
- [@kirov2018recurrent] Kirov, C., & Cotterell, R. (2018). Recurrent neural networks in linguistic theory: Revisiting Pinker and Prince (1988) and the past tense debate. Transactions of the Association for Computational Linguistics, 6, 651–665. doi:10.1162/tacl_a_00247. verified
- [@kitouni2024factorization] Kitouni, O., Nolte, N., Bouchacourt, D., Williams, A., Rabbat, M., & Ibrahim, M. (2024). The factorization curse: Which tokens you predict underlie the reversal curse and more. Advances in Neural Information Processing Systems 37 (NeurIPS 2024). arXiv:2406.05183. verified (NeurIPS 37 proceedings record: pp. 112329–112355, doi:10.52202/079017-3568; author order as in that record)
- [@lake2017building] Lake, B. M., Ullman, T. D., Tenenbaum, J. B., & Gershman, S. J. (2017). Building machines that learn and think like people. Behavioral and Brain Sciences, 40, e253. doi:10.1017/s0140525x16001837. verified
- [@lake2018generalization] Lake, B. M., & Baroni, M. (2018). Generalization without systematicity: On the compositional skills of sequence-to-sequence recurrent networks. Proceedings of the 35th International Conference on Machine Learning (ICML 2018), PMLR 80. arXiv:1711.00350. verified (PMLR 80, 2873–2882)
- [@lake2019compositional] Lake, B. M. (2019). Compositional generalization through meta sequence-to-sequence learning. Advances in Neural Information Processing Systems 32 (NeurIPS 2019). arXiv:1906.05381. verified
- [@lake2019human] Lake, B. M., Linzen, T., & Baroni, M. (2019). Human few-shot learning of compositional instructions. Proceedings of the 41st Annual Conference of the Cognitive Science Society. arXiv:1901.04587. verified (Proceedings of the Annual Meeting of the Cognitive Science Society, 41, 611–617)
- [@lake2023human] Lake, B. M., & Baroni, M. (2023). Human-like systematic generalization through a meta-learning neural network. Nature, 623(7985), 115–121. doi:10.1038/s41586-023-06668-3. verified
- [@lampinen2024language] Lampinen, A. K., Dasgupta, I., Chan, S. C. Y., Sheahan, H. R., Creswell, A., Kumaran, D., McClelland, J. L., & Hill, F. (2024). Language models, like humans, show content effects on reasoning tasks. PNAS Nexus, 3(7), pgae233. doi:10.1093/pnasnexus/pgae233. verified
- [@lawsen2025comment] Lawsen, A. (2025). Comment on The Illusion of Thinking: Understanding the strengths and limitations of reasoning models via the lens of problem complexity. arXiv:2506.09250. preprint, non-peer-reviewed comment (v1 listed an AI system as co-author; removed in later version). verified
- [@leivada2023dalle] Leivada, E., Murphy, E., & Marcus, G. (2023). DALL·E 2 fails to reliably capture common syntactic processes. Social Sciences & Humanities Open, 8(1), 100648. doi:10.1016/j.ssaho.2023.100648. verified
- [@lewis2024using] Lewis, M., & Mitchell, M. (2024). Using counterfactual tasks to evaluate the generality of analogical reasoning in large language models. In L. K. Samuelson, S. L. Frank, M. Toneva, A. Mackey, & E. Hazeltine (Eds.), Proceedings of the 46th Annual Conference of the Cognitive Science Society (Vol. 46, pp. 5259–5265). https://escholarship.org/uc/item/58d9s666. arXiv:2402.08955. corrected (peer-reviewed CogSci 2024 version of record located in pass p90; previously listed as an arXiv preprint only; key kept)
- [@lewis2025evaluating] Lewis, M., & Mitchell, M. (2025). Evaluating the robustness of analogical reasoning in large language models. Transactions on Machine Learning Research (accepted, per OpenReview). arXiv:2411.14215. verified (TMLR 2025, OpenReview id t5cy5v9wph)
- [@li2023emergent] Li, K., Hopkins, A. K., Bau, D., Viégas, F., Pfister, H., & Wattenberg, M. (2023). Emergent world representations: Exploring a sequence model trained on a synthetic task. International Conference on Learning Representations (ICLR 2023). arXiv:2210.13382. verified (OpenReview: ICLR 2023 oral)
- [@li2023slog] Li, B., Donatelli, L., Koller, A., Linzen, T., Yao, Y., & Kim, N. (2023). SLOG: A structural generalization benchmark for semantic parsing. Proceedings of EMNLP 2023, 3213–3232. doi:10.18653/v1/2023.emnlp-main.194. verified
- [@li2024chain] Li, Z., Liu, H., Zhou, D., & Ma, T. (2024). Chain of thought empowers transformers to solve inherently serial problems. International Conference on Learning Representations (ICLR 2024). arXiv:2402.12875. verified (OpenReview: ICLR 2024 poster)
- [@liu2023transformers] Liu, B., Ash, J. T., Goel, S., Krishnamurthy, A., & Zhang, C. (2023). Transformers learn shortcuts to automata. International Conference on Learning Representations (ICLR 2023). arXiv:2210.10749. verified
- [@loula2018rearranging] Loula, J., Baroni, M., & Lake, B. M. (2018). Rearranging the familiar: Testing compositional generalization in recurrent networks. Proceedings of the 2018 EMNLP Workshop BlackboxNLP, 108–114. doi:10.18653/v1/w18-5413. verified
- [@malek2025frontier] Malek, A., Ge, J., Lazic, N., Jin, C., György, A., & Szepesvári, C. (2025). Frontier LLMs still struggle with simple reasoning tasks. arXiv:2507.07313. preprint. verified (OpenReview lists it as an ICLR 2026 submission that was not accepted)
- [@maratsos2000overregularizations] Maratsos, M. (2000). More overregularizations after all: New data and discussion on Marcus, Pinker, Ullman, Hollander, Rosen & Xu. Journal of Child Language, 27(1), 183–212. doi:10.1017/s0305000999004067. verified
- [@marcus1992overregularization] Marcus, G. F., Pinker, S., Ullman, M., Hollander, M., Rosen, T. J., & Xu, F. (1992). Overregularization in language acquisition. Monographs of the Society for Research in Child Development, 57(4), 1–182. doi:10.2307/1166115. corrected (pages per PubMed PMID 1518508, which lists these six authors; Crossref and OpenAlex also list H. Clahsen, apparently as author of the commentary published with the monograph; the earlier range i–178 could not be matched to an accessible record)
- [@marcus1995german] Marcus, G. F., Brinkmann, U., Clahsen, H., Wiese, R., & Pinker, S. (1995). German inflection: The exception that proves the rule. Cognitive Psychology, 29(3), 189–256. doi:10.1006/cogp.1995.1015. verified
- [@marcus1998rethinking] Marcus, G. F. (1998). Rethinking eliminative connectionism. Cognitive Psychology, 37(3), 243–282. doi:10.1006/cogp.1998.0694. verified
- [@marcus1999rule] Marcus, G. F., Vijayan, S., Bandi Rao, S., & Vishton, P. M. (1999). Rule learning by seven-month-old infants. Science, 283(5398), 77–80. doi:10.1126/science.283.5398.77. verified
- [@marcus2001algebraic] Marcus, G. F. (2001). The algebraic mind: Integrating connectionism and cognitive science. Cambridge, MA: MIT Press. doi:10.7551/mitpress/1187.001.0001. verified
- [@marcus2018deep] Marcus, G. (2018). Deep learning: A critical appraisal. arXiv:1801.00631. preprint, non-peer-reviewed essay. verified
- [@marcus2019rebooting] Marcus, G., & Davis, E. (2019). Rebooting AI: Building artificial intelligence we can trust. New York: Pantheon. non-peer-reviewed trade book. verified
- [@marcus2020next] Marcus, G. (2020). The next decade in AI: Four steps towards robust artificial intelligence. arXiv:2002.06177. preprint, non-peer-reviewed essay. verified
- [@mcclelland2002rules] McClelland, J. L., & Patterson, K. (2002). Rules or connections in past-tense inflections: What does the evidence rule out? Trends in Cognitive Sciences, 6(11), 465–472. doi:10.1016/s1364-6613(02)01993-9. verified
- [@mccoy2019right] McCoy, R. T., Pavlick, E., & Linzen, T. (2019). Right for the wrong reasons: Diagnosing syntactic heuristics in natural language inference. Proceedings of the 57th Annual Meeting of the ACL, 3428–3448. doi:10.18653/v1/p19-1334. verified
- [@mccoy2020syntax] McCoy, R. T., Frank, R., & Linzen, T. (2020). Does syntax need to grow on trees? Sources of hierarchical inductive bias in sequence-to-sequence networks. Transactions of the Association for Computational Linguistics, 8, 125–140. doi:10.1162/tacl_a_00304. verified
- [@mccoy2024embers] McCoy, R. T., Yao, S., Friedman, D., Hardy, M. D., & Griffiths, T. L. (2024). Embers of autoregression show how large language models are shaped by the problem they are trained to solve. Proceedings of the National Academy of Sciences, 121(41), e2322420121. doi:10.1073/pnas.2322420121. verified
- [@mccoy2024language] McCoy, R. T., Yao, S., Friedman, D., Hardy, M. D., & Griffiths, T. L. (2024). When a language model is optimized for reasoning, does it still show embers of autoregression? An analysis of OpenAI o1. arXiv:2410.01792. preprint. verified
- [@mccurdy2020inflecting] McCurdy, K., Goldwater, S., & Lopez, A. (2020). Inflecting when there's no majority: Limitations of encoder-decoder neural networks as cognitive models for German plurals. Proceedings of the 58th Annual Meeting of the ACL, 1745–1756. doi:10.18653/v1/2020.acl-main.159. verified
- [@mcleish2024transformers] McLeish, S., Bansal, A., Stein, A., Jain, N., Kirchenbauer, J., Bartoldson, B. R., Kailkhura, B., Bhatele, A., Geiping, J., Schwarzschild, A., & Goldstein, T. (2024). Transformers can do arithmetic with the right embeddings. Advances in Neural Information Processing Systems 37 (NeurIPS 2024). arXiv:2405.17399. verified (NeurIPS 37 proceedings record: pp. 108012–108041, doi:10.52202/079017-3430)
- [@merrill2023parallelism] Merrill, W., & Sabharwal, A. (2023). The parallelism tradeoff: Limitations of log-precision transformers. Transactions of the Association for Computational Linguistics, 11, 531–545. doi:10.1162/tacl_a_00562. verified
- [@merrill2024expressive] Merrill, W., & Sabharwal, A. (2024). The expressive power of transformers with chain of thought. International Conference on Learning Representations (ICLR 2024). arXiv:2310.07923. verified (OpenReview: ICLR 2024 poster)
- [@mirzadeh2025gsmsymbolic] Mirzadeh, I., Alizadeh, K., Shahrokhi, H., Tuzel, O., Bengio, S., & Farajtabar, M. (2025). GSM-Symbolic: Understanding the limitations of mathematical reasoning in large language models. International Conference on Learning Representations (ICLR 2025). arXiv:2410.05229. verified (OpenReview: ICLR 2025 poster)
- [@mueller2022coloring] Mueller, A., Frank, R., Linzen, T., Wang, L., & Schuster, S. (2022). Coloring the blank slate: Pre-training imparts a hierarchical inductive bias to sequence-to-sequence models. Findings of the ACL: ACL 2022, 1352–1368. doi:10.18653/v1/2022.findings-acl.106. verified
- [@murty2023grokking] Murty, S., Sharma, P., Andreas, J., & Manning, C. D. (2023). Grokking of hierarchical structure in vanilla transformers. Proceedings of the 61st Annual Meeting of the ACL (Volume 2: Short Papers), 439–448. doi:10.18653/v1/2023.acl-short.38. verified
- [@nezhurina2024alice] Nezhurina, M., Cipolina-Kun, L., Cherti, M., & Jitsev, J. (2024). Alice in Wonderland: Simple tasks showing complete reasoning breakdown in state-of-the-art large language models. arXiv:2406.02061. preprint (short version at NeurIPS 2024 SciDL workshop). verified (OpenReview also lists the short version as a NeurIPS 2024 SciForDL workshop poster, under the title "Alice in Wonderland: Simple tasks reveal severe generalization and basic reasoning deficits in state-of-the-art large language models")
- [@nye2020learning] Nye, M. I., Solar-Lezama, A., Tenenbaum, J. B., & Lake, B. M. (2020). Learning compositional rules via neural program synthesis. Advances in Neural Information Processing Systems 33 (NeurIPS 2020). arXiv:2003.05562. verified (NeurIPS 33 proceedings: pp. 10832–10842)
- [@ontanon2022making] Ontañón, S., Ainslie, J., Fisher, Z., & Cvicek, V. (2022). Making transformers solve compositional tasks. Proceedings of the 60th Annual Meeting of the ACL, 3591–3607. doi:10.18653/v1/2022.acl-long.251. verified (Volume 1: Long Papers)
- [@peng2024limitations] Peng, B., Narayanan, S., & Papadimitriou, C. (2024). On limitations of the transformer architecture. Conference on Language Modeling (COLM 2024). arXiv:2402.08164. verified (COLM 2024 accepted-papers list; OpenReview id KidynPuLNW)
- [@perez2021attention] Pérez, J., Barceló, P., & Marinkovic, J. (2021). Attention is Turing-complete. Journal of Machine Learning Research, 22(75), 1–35. https://jmlr.org/papers/v22/20-302.html. verified
- [@petrov2025proof] Petrov, I., Dekoninck, J., Baltadzhiev, L., Drencheva, M., Minchev, K., Balunović, M., Jovanović, N., & Vechev, M. (2025). Proof or bluff? Evaluating LLMs on 2025 USA Math Olympiad. arXiv:2503.21934. preprint. verified (also presented as a poster at the AI4Math workshop at ICML 2025)
- [@pinker1988language] Pinker, S., & Prince, A. (1988). On language and connectionism: Analysis of a parallel distributed processing model of language acquisition. Cognition, 28(1–2), 73–193. doi:10.1016/0010-0277(88)90032-7. verified
- [@pinker1999words] Pinker, S. (1999). Words and rules: The ingredients of language. New York: Basic Books. verified (Open Library / LC record: New York: Basic Books, 1999, xi + 348 pp., ISBN 0465072690)
- [@pinker2002past] Pinker, S., & Ullman, M. T. (2002). The past and future of the past tense. Trends in Cognitive Sciences, 6(11), 456–463. doi:10.1016/s1364-6613(02)01990-3. verified
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. Behavioral and Brain Sciences, 46, e261. doi:10.1017/s0140525x22002849. verified (first published online December 2022; volume year 2023)
- [@quiltydunn2023language] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The language-of-thought hypothesis as a working hypothesis in cognitive science (response to commentaries). Behavioral and Brain Sciences, 46, e292. doi:10.1017/s0140525x23002431. verified
- [@razeghi2022impact] Razeghi, Y., Logan IV, R. L., Gardner, M., & Singh, S. (2022). Impact of pretraining term frequencies on few-shot numerical reasoning. Findings of the ACL: EMNLP 2022, 840–854. doi:10.18653/v1/2022.findings-emnlp.59. verified
- [@ruis2020benchmark] Ruis, L., Andreas, J., Baroni, M., Bouchacourt, D., & Lake, B. M. (2020). A benchmark for systematic generalization in grounded language understanding. Advances in Neural Information Processing Systems 33 (NeurIPS 2020). arXiv:2003.05161. verified (NeurIPS 33 proceedings: pp. 19861–19872)
- [@rumelhart1986learning] Rumelhart, D. E., & McClelland, J. L. (1986). On learning the past tenses of English verbs. In J. L. McClelland, D. E. Rumelhart, & the PDP Research Group (Eds.), Parallel distributed processing, Vol. 2 (pp. 216–271). Cambridge, MA: MIT Press. doi:10.7551/mitpress/5236.003.0008. verified (Crossref chapter record has no author list; MIT Press also registered the same chapter as doi:10.7551/mitpress/5237.003.0008, dated 1987)
- [@saparov2023language] Saparov, A., & He, H. (2023). Language models are greedy reasoners: A systematic formal analysis of chain-of-thought. International Conference on Learning Representations (ICLR 2023). arXiv:2210.01240. verified (OpenReview: ICLR 2023, id qFVVBzXxR2V)
- [@shi2023large] Shi, F., Chen, X., Misra, K., Scales, N., Dohan, D., Chi, E., Schärli, N., & Zhou, D. (2023). Large language models can be easily distracted by irrelevant context. Proceedings of the 40th International Conference on Machine Learning (ICML 2023). arXiv:2302.00093. verified (PMLR 202, 31210–31227)
- [@shojaee2025illusion] Shojaee, P., Mirzadeh, I., Alizadeh, K., Horton, M., Bengio, S., & Farajtabar, M. (2025). The illusion of thinking: Understanding the strengths and limitations of reasoning models via the lens of problem complexity. Advances in Neural Information Processing Systems 38 (NeurIPS 2025), 119605–119646. doi:10.52202/085713-3603. verified
- [@smolensky1988proper] Smolensky, P. (1988). On the proper treatment of connectionism. Behavioral and Brain Sciences, 11(1), 1–23. doi:10.1017/s0140525x00052432. verified
- [@stechly2024chain] Stechly, K., Valmeekam, K., & Kambhampati, S. (2024). Chain of thoughtlessness? An analysis of CoT in planning. Advances in Neural Information Processing Systems 37, 29106–29141. doi:10.52202/079017-0917. verified
- [@strobl2024formal] Strobl, L., Merrill, W., Weiss, G., Chiang, D., & Angluin, D. (2024). What formal languages can transformers express? A survey. Transactions of the Association for Computational Linguistics, 12, 543–561. doi:10.1162/tacl_a_00663. (Author order corrected from the brief: Chiang precedes Angluin.) verified
- [@thrush2022winoground] Thrush, T., Jiang, R., Bartolo, M., Singh, A., Williams, A., Kiela, D., & Ross, C. (2022). Winoground: Probing vision and language models for visio-linguistic compositionality. Proceedings of CVPR 2022, 5228–5238. doi:10.1109/cvpr52688.2022.00517. verified
- [@turpin2023language] Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023). Language models don't always say what they think: Unfaithful explanations in chain-of-thought prompting. Advances in Neural Information Processing Systems 36, 74952–74965. doi:10.52202/075280-3275. verified
- [@vafa2024evaluating] Vafa, K., Chen, J. Y., Rambachan, A., Kleinberg, J., & Mullainathan, S. (2024). Evaluating the world model implicit in a generative model. Advances in Neural Information Processing Systems 37, 26941–26975. doi:10.52202/079017-0846. verified
- [@valmeekam2023planbench] Valmeekam, K., Marquez, M., Olmo, A., Sreedharan, S., & Kambhampati, S. (2023). PlanBench: An extensible benchmark for evaluating large language models on planning and reasoning about change. Advances in Neural Information Processing Systems 36 (Datasets and Benchmarks Track), 38975–38987. doi:10.52202/075280-1693. verified
- [@valmeekam2023planning] Valmeekam, K., Marquez, M., Sreedharan, S., & Kambhampati, S. (2023). On the planning abilities of large language models: A critical investigation. Advances in Neural Information Processing Systems 36, 75993–76005. doi:10.52202/075280-3320. verified
- [@valmeekam2024llms] Valmeekam, K., Stechly, K., & Kambhampati, S. (2024). LLMs still can't plan; can LRMs? A preliminary evaluation of OpenAI's o1 on PlanBench. arXiv:2409.13373. preprint. verified (no peer-reviewed version found)
- [@valmeekam2025beyond] Valmeekam, K., Palod, V., Stechly, K., Gundawar, A., & Kambhampati, S. (2026). Beyond semantics: The unreasonable effectiveness of reasonless intermediate tokens. Transactions on Machine Learning Research. https://openreview.net/forum?id=gDE7YcRC3F. arXiv:2505.13775 (first posted 2025). corrected (year 2025 -> 2026: OpenReview TMLR record, J2C Certification, published May 2026, bibtex year 2026; key kept; an earlier version appeared at the NeurIPS 2025 FoRLM workshop with Stechly as first author)
- [@wang2024grokking] Wang, B., Yue, X., Su, Y., & Sun, H. (2024). Grokking of implicit reasoning in transformers: A mechanistic journey to the edge of generalization. Advances in Neural Information Processing Systems 37, 95238–95265. doi:10.52202/079017-3017. arXiv:2405.15071. corrected (title of the NeurIPS 37 version of record per Crossref and OpenReview; the arXiv preprint is titled "Grokked transformers are implicit reasoners: A mechanistic journey to the edge of generalization"; key kept)
- [@wang2025reversal] Wang, B., & Sun, H. (2026). Is the reversal curse a binding problem? Uncovering limitations of transformers from a basic generalization failure. International Conference on Learning Representations (ICLR 2026). https://openreview.net/forum?id=iiLLQhhrtb. arXiv:2504.01928 (first posted 2025). corrected (year and venue updated to the ICLR 2026 version of record, OpenReview poster; key kept)
- [@webb2023emergent] Webb, T., Holyoak, K. J., & Lu, H. (2023). Emergent analogical reasoning in large language models. Nature Human Behaviour, 7(9), 1526–1541. doi:10.1038/s41562-023-01659-w. verified
- [@webb2025evidence] Webb, T. W., Holyoak, K. J., & Lu, H. (2025). Evidence from counterfactual tasks supports emergent analogical reasoning in large language models. PNAS Nexus, 4(5), pgaf135. doi:10.1093/pnasnexus/pgaf135. verified
- [@woydt2025fodor] Woydt, T., Willig, M., Wüst, A., Helff, L., Stammer, W., Rothkopf, C. A., & Kersting, K. (2025). Fodor and Pylyshyn's legacy: Still no human-like systematic compositionality in neural networks. arXiv:2506.01820. preprint, position paper. verified (arXiv v3, January 2026; OpenReview lists the first author as T. Tobiasch on ICML 2025 and NeurIPS 2025 position-paper-track submissions, neither accepted)
- [@wu2023recogs] Wu, Z., Manning, C. D., & Potts, C. (2023). ReCOGS: How incidental details of a logical form overshadow an evaluation of semantic interpretation. Transactions of the Association for Computational Linguistics, 11, 1719–1733. doi:10.1162/tacl_a_00623. verified
- [@wu2024reasoning] Wu, Z., Qiu, L., Ross, A., Akyürek, E., Chen, B., Wang, B., Kim, N., Andreas, J., & Kim, Y. (2024). Reasoning or reciting? Exploring the capabilities and limitations of language models through counterfactual tasks. Proceedings of NAACL 2024 (Long Papers), 1819–1862. doi:10.18653/v1/2024.naacl-long.102. verified
- [@yedetore2023poor] Yedetore, A., Linzen, T., Frank, R., & McCoy, R. T. (2023). How poor is the stimulus? Evaluating hierarchical generalization in neural networks trained on child-directed speech. Proceedings of the 61st Annual Meeting of the ACL (Long Papers), 9370–9393. doi:10.18653/v1/2023.acl-long.521. verified
- [@zhang2023paradox] Zhang, H., Li, L. H., Meng, T., Chang, K.-W., & Van den Broeck, G. (2023). On the paradox of learning to reason from data. Proceedings of IJCAI 2023, 3365–3373. doi:10.24963/ijcai.2023/375. verified
- [@zhao2025chain] Zhao, C., Tan, Z., Ma, P., Li, D., Jiang, B., Wang, Y., Yang, Y., & Liu, H. (2026). Is chain-of-thought reasoning of LLMs a mirage? A data distribution lens. Findings of the Association for Computational Linguistics: ACL 2026, 15231–15261. doi:10.18653/v1/2026.findings-acl.749. arXiv:2508.01191 (first posted 2025). corrected (published in Findings of the ACL: ACL 2026, not the ACL 2026 main conference; year 2025 -> 2026 and pages and DOI added per Crossref; key kept)
- [@zhou2024algorithms] Zhou, H., Bradley, A., Littwin, E., Razin, N., Saremi, O., Susskind, J., Bengio, S., & Nakkiran, P. (2024). What algorithms can transformers learn? A study in length generalization. International Conference on Learning Representations (ICLR 2024). arXiv:2310.16028. verified (OpenReview: ICLR 2024 poster)
- [@zhou2024transformers] Zhou, Y., Alon, U., Chen, X., Wang, X., Agarwal, R., & Zhou, D. (2024). Transformers can achieve length generalization but not robustly. arXiv:2402.09371. preprint (ME-FoMo workshop 2024). verified (OpenReview: ME-FoMo 2024 poster, ICLR 2024 workshop)
