---
id: "19"
slug: causal_counterfactual_mentalising
title: "Causal-counterfactual inference and recursive mentalising across animals, humans and LLMs"
cluster: D
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [PubMed, alphaXiv, Crossref, OpenAlex]
queries:
  - "Kosinski evaluating large language models theory of mind tasks"
  - "Strachan testing theory of mind large language models humans"
  - "LLMs achieve adult human performance higher-order theory of mind"
  - "large language models fail trivial alterations theory-of-mind"
  - "Clever Hans neural theory of mind stress testing"
  - "FANToM BigToM Hi-ToM ToMBench SimpleToM benchmark"
  - "symbolic multi-character belief tracker language models"
  - "language models lookbacks track beliefs"
  - "theory of mind reasoning models robustness"
  - "CLadder causal reasoning language models"
  - "infer causation from correlation Corr2Cause"
  - "causal parrots talk causality"
  - "Kiciman causal reasoning large language models new frontier"
  - "Binz Schulz cognitive psychology GPT-3 causal reasoning"
  - "counterfactual reasoning language models hypothetical scenarios"
  - "CRASS counterfactual benchmark; IfQA; CounterBench"
  - "causal reasoning in rats intervention Blaisdell; reappraisal Dwyer"
  - "trap-tube transfer rooks chimpanzees capuchins"
  - "New Caledonian crows metatool sequential tool use mental representation"
  - "Aesop's fable paradigm meta-analysis trial-and-error"
  - "hidden causal agents crows replication"
  - "fictive outcomes anterior cingulate monkeys"
  - "hypothetical outcomes prefrontal rock-paper-scissors"
  - "regret rats Restaurant Row orbitofrontal; mice learn to avoid regret"
  - "factual and counterfactual action-outcome mappings rats"
  - "orbitofrontal lesion regret; prefrontal lesion spontaneous counterfactual"
  - "counterfactual sentences N400 truth value; inferior frontal"
  - "counterfactual hypothetical conditionals fMRI"
  - "chimpanzees prepare for alternative possible outcomes"
  - "backtracking counterfactual reasoning; Rips two causal theories of counterfactual conditionals (pass p90)"
  - "counterfactual and semifactual conditionals prime alternative possibilities (pass p90)"
related_topics: ["04", "06", "09", "10", "12", "17", "18", "20", "21"]
---

# Causal-counterfactual inference and recursive mentalising across animals, humans and LLMs

## Scope

This note asks whether three capacities often listed as hallmarks of human symbolic
thought (inference over explicit causal structure, counterfactual inference, and
recursive mentalising) are present in large language models (LLMs) and in non-human
animals, and what the human implementation looks like. It covers: LLM theory-of-mind
(ToM) claims and their refutations; LLM performance on formally specified causal and
counterfactual problems; animal causal and physical reasoning (rats, primates, corvids);
neural coding of foregone ("fictive", "counterfactual") outcomes in monkeys, rats and
mice; and human lesion, imaging and ERP work on regret and counterfactual sentences. It
ends with a diagnostic profile for separating inference over a structured causal or
mental-state model from retrieval of surface regularities.

Left to other subtopics (cross-referenced by id only): human developmental timetables for
second-order belief and counterfactual reasoning (06, KQ5 and KQ6, whose findings are
reused here only for comparison); the general out-of-distribution diagnostics for LLMs
(09, KQ5, findings 59 to 65, cited by number); mechanistic binding in LLMs (12, findings
30 and 31); formal versus functional competence (10); direct tests of symbols and role
structure in animals, including language-trained animals (17); modularity (18);
counter-evidence that LLMs solve benchmarks and that verifier-trained reasoning models
generalise (20); bootstrapping beyond number (21); animal number, logic and the
domain-restriction thesis (04, KQ7).

Framing note (charter §4.1). Several sources pair a behavioural or neural result with a
probabilistic inference model: causal Bayes-net accounts of rat intervention studies
[@blaisdell2006causal] and of human collider judgments [@dettki2025large], and
reinforcement-learning or Bayesian models of counterfactual prediction errors
[@boorman2011counterfactual]. Only the behavioural and representational results are
reported; the inference framing is out of scope. Associative accounts of animal results
appear only as challenges (honesty clause) or as targets of refutation, in one or two
sentences each. LLM findings are reported as input-output behaviour and, where available,
as mechanistic evidence; no claim is made about what the training objective "is".

Working distinctions used throughout (this note's own, stated so they can be examined):

- **D1. Causal talk versus inference over a causal model.** Producing true causal
  statements about familiar variables versus deriving the answer to an interventional or
  counterfactual query from an explicitly given structure, such that the answer changes
  when the structure changes and is unchanged when only names change.
- **D2. Foregone-outcome representation versus structured counterfactual inference.**
  Defined in KQ5.
- **D3. Literal versus functional ToM** [@riemer2025position]: predicting another agent's
  behaviour (or mental state) versus adapting one's own behaviour in context to that
  agent, following a rational response to its behaviour. [corrected by verifier]
- **D4. Depth versus format of embedding.** How many levels of embedded attitude a system
  gets right versus whether it has a representational format in which an attitude can
  take another attitude as argument, with depth limited by resources.

## Key findings

Findings are grouped under the six key questions of the brief. Each group has a
takeaway, numbered findings, inferences (this note's own reasoning, marked as such) and
gaps.

### KQ1. Theory of mind in LLMs: target claims, refutations, invariance, mechanism and orders of intentionality

**Takeaway.** Strong ToM claims for LLMs rest on canonical vignettes and on
true/false verification of embedded-attitude statements. They do not survive note 09's
invariance diagnostic (finding 61) for the models first tested, nor its coherence
diagnostic (64) for current models: answers change with premise-relevant perturbations
that models ignore, and correct mental-state reports do not carry over to behaviour
prediction. Reasoning-trained models are more robust to some perturbations but still
fail others and exploit answer options. The best-understood internal mechanism (lookback
belief tracking) is a pointer-like binding and retrieval procedure for first-order
beliefs under explicitly stated visibility, which does not cover the inference of
perceptual access that the perturbations target. "Adult human performance" at sixth
order is measured on a verification format whose human curve is non-monotonic, and is
not comparable with the stricter tasks on which humans fall to 15-17 % at level 5.

1. *Target claim.* Eleven LLMs were given 40 false-belief tasks (unexpected contents and
   unexpected transfer), each paired with true-belief controls and reversed versions,
   with a task scored as solved only if all eight scenarios were answered correctly.
   Older models solved none; two 2022-2023 models solved 20 %; ChatGPT-4 (June 2023)
   solved 75 %, matched to 6-year-olds in earlier studies. The author suggests that a
   ToM-like ability may have emerged as a by-product of language training.
   [Marr:C] [Evidence:computational] [@kosinski2024evaluating]
2. *Target claim.* Across a battery including false belief, indirect requests (hinting),
   misdirection and faux pas, GPT-4 performed at or above the level of 1,907 human
   participants on indirect requests, false beliefs and misdirection, but struggled on
   faux pas; the authors trace the faux-pas failure to a hyperconservative refusal to
   commit rather than an inference failure, and show that LLaMA2's apparent faux-pas
   superiority was illusory, possibly reflecting a bias toward attributing ignorance
   [corrected by verifier].
   [Marr:C] [Evidence:computational] [@strachan2024testing]
3. *Target claim.* On MoToMQA (true/false statements derived from the Imposing Memory
   Task; 7 stories, 140 statements of which 70 are ToM statements, 14 per order), GPT-4
   scored 100/95/73/82/93 % at orders 2-6 (aggregate 89 %) against human 96/93/82/98/82 %
   (aggregate 90 %); humans were significantly better than GPT-4 only at order 5, and
   GPT-4's higher score at order 6 (93 vs 82 %) was not a statistically significant
   difference, although the authors describe it as exceeding human performance.
   Flan-PaLM aggregated 84 %, GPT-3.5 and LaMDA were at chance (LaMDA answered "true"
   throughout). The human curve rose from order 4 to order 5, unlike earlier Imposing
   Memory results; humans, GPT-4, Flan-PaLM and GPT-3.5 did better on matched factual
   statements (PaLM and LaMDA did not). The authors interpret the results as evidence
   that GPT-4 and Flan-PaLM have ToM capabilities beyond superficial statistical
   relationships, but refrain from a strong conclusion that this is the cognitive ability
   called ToM. The preprint withheld the benchmark to limit contamination; the journal
   version releases it as supplementary material. Journal version 2026; preprint 2024.
   [corrected by verifier] [Marr:C] [Evidence:computational] [@street2026llms]
4. *Refutation by perturbation.* Applying Kosinski's set-up to GPT-3.5, small changes
   that alter the premise of the vignette while preserving its surface should change
   the correct answer, but the model kept the original false-belief answer: with a
   transparent bag of popcorn labelled "chocolate", it gave 95 % probability that the
   protagonist believes the bag contains chocolate; it did the same when she cannot
   read (98 %), when a trusted friend tells her the truth (97 %), when she wrote the
   label herself (87 %), with transparent containers in the transfer story (94 %), and
   when "in" was changed to "on" (97 %). The author argues that
   such outlying failures outweigh average success, as a calculator that is right on
   most sums but wrong on 213×261 does not "know" multiplication, and recommends
   pairing LMs with explicit models of ToM. Preprint. [Marr:C/A] [Evidence:computational]
   [@ullman2023large]. Linking inference: an input-output failure under premise-relevant
   change (C) is evidence that the procedure (A) does not compute perceptual access.
5. Stress tests across six ToM tasks found that models show some ToM-consistent
   behaviour that is not robust: adversarial variants produce failures indicating
   reliance on shallow heuristics ("Clever Hans") [@shapira2024clever]. Earlier, GPT-3
   scored 55 % on SocialIQa and 60 % on ToMi [@sap2022neural]; ToMi itself was built
   after showing that earlier ToM question-answering data contained regularities that
   allowed success without belief tracking [@le2019revisiting]. [Marr:A]
   [Evidence:computational]
6. Template-generated tests with controls: BigToM (25 control conditions, 5,000 items
   generated from causal templates) found that GPT-4 mirrored human inference patterns
   but less reliably, and other models struggled [@gandhi2023understanding]. FANToM, in
   multi-party conversations with information asymmetry, asks several question types
   that require the same underlying belief; models answered inconsistently across them
   ("illusory ToM") and stayed far below humans even with chain-of-thought or
   fine-tuning [@kim2023fantom]. A preregistered test of whether exposure to language
   suffices found GPT-3 sensitive to characters' beliefs above chance but below humans,
   and not explaining the full extent of human performance despite more language
   exposure than a human receives in a lifetime [corrected by verifier]
   [@trott2023large]. [Marr:C/A] [Evidence:computational]
7. Order and breadth. Accuracy falls with order of belief up to fourth order on Hi-ToM
   [@wu2023hitom]. On ToMBench (8 tasks, 31 abilities, built from scratch to limit
   contamination) GPT-4 was more than 10 points below humans [@chen2024tombench]. Six
   experiments spanning belief attribution, emotional inference and pragmatic reasoning
   found mixed results: five LLMs matched humans on several tasks but made systematic
   errors on others, especially pragmatic reasoning from mental-state information
   [corrected by verifier] [@jones2024comparing]. Instruction-tuned GPT models often
   exceeded children aged 7-10 on advanced tests while base models mostly failed
   [@vanduijn2023theory]. On faux-pas tests, models seemed sometimes to answer correctly
   but in fact struggled: many seemingly correct answers reflected over-interpretation by
   the human reader (the "ELIZA effect"), and most models failed the presupposition
   questions [corrected by verifier] [@shapira2023well]. [Marr:C]
   [Evidence:computational]
8. Literal versus functional ToM. A position paper distinguishes literal ToM
   (predicting another's behaviour or state) from functional ToM (adapting one's own
   behaviour to a partner in context) and reports that many open-source LLMs show strong
   literal but weak functional ToM, even with very simple partner policies [corrected by
   verifier] [@riemer2025position]. SimpleToM finds that models reliably infer
   characters' mental states (e.g., awareness) but drop sharply when the same stories
   require predicting the character's behaviour or judging whether it was reasonable
   [@gu2026simpletom]. [Marr:C/A] [Evidence:computational]. Linking inference: a
   representation that is reported but not used to derive the next inference does not
   function as a premise in an inference (A).
9. Reasoning-trained models. Nine models (five reasoning, four non-reasoning) on Hi-ToM,
   ToMATO and ToMBench: reasoning models did not consistently outperform their
   non-reasoning counterparts; at Hi-ToM order 4, DeepSeek-R1 scored 0.196 against
   DeepSeek-V3's 0.608, and GPT-o3 0.467; accuracy fell as responses lengthened, and
   raising GPT-o3's reasoning effort lowered Hi-ToM accuracy from 0.838 to 0.693;
   removing the multiple-choice options improved reasoning models markedly, which the
   authors read as an option-matching shortcut [@gong2026think] (preprint). A second
   study found reasoning models (GPT-5, Claude, DeepSeek-R1, Grok-3-mini) at ceiling on
   first- and second-order Sally-Anne items (except Grok-3-mini at second order) and
   mostly high on Imposing Memory items (DeepSeek-R1 scored 0.50 on third-order
   intentionality), and more robust to new Ullman-style modifications than the GPT-3.5
   model in Ullman's study and than Claude with thinking switched off, but no model fully solved two of the
   modification tasks (the transparent-container and "in"-to-"on" transfer variants);
   reasoning traces sometimes labelled the item a "classic false-belief test"; the
   authors read the gains as robustness, not a new ToM ability [corrected by verifier]
   [@dehaan2026evaluating] (Discovery Science 2026 proceedings). [Marr:C/A]
   [Evidence:computational]
   (Cross-reference 20 for verifier-trained models generally.)
10. *Explicit symbolic scaffold.* SymbolicToM, a decoding-time algorithm that maintains
    explicit graph-structured belief states for each character, including nested
    beliefs, gave large zero-shot gains on ToMi, was robust on out-of-distribution story
    structures, and exposed spurious patterns in the benchmark; the authors argue that
    because of ToM's "inherently symbolic and implicit nature" it is unlikely to arise
    from model scale alone [@sclar2023minding]. [Marr:A] [Evidence:computational]
11. Internal belief representations. Agents' belief status (from several perspectives)
    is linearly decodable from LLM activations, and manipulating these representations
    changes ToM performance [@zhu2024language]. Such representations are structured but
    brittle to prompt variation, and targeted activation edits repair errors
    [@bortoletto2025brittle]. [Marr:A/I] [Evidence:computational]. Linking inference:
    causal intervention on activations (I) identifies a variable that plays the role of
    a belief representation in the procedure (A).
12. *Lookback mechanism.* In CausalToM stories (two characters, two opaque containers,
    explicit instructions that beliefs form only from one's own actions or observed
    actions), Llama-3-70B-Instruct and other high-performing models bind each
    character-object-state triple by co-locating ordering IDs in low-rank subspaces of
    the state token; a binding lookback retrieves the answer state's ordering ID and an
    answer lookback retrieves its value. When a sentence states that one character can
    (not) observe the other, a visibility ID is generated and a visibility lookback
    updates the observing character's belief. Analysis used 80 correctly answered
    items; the authors report preliminary evidence (not all experiments could be
    replicated) that the mechanism generalises to BigToM [corrected by verifier]. Most
    smaller models did not solve the task reliably. [Marr:A/I] [Evidence:computational]
    [@prakash2026language] (see 12,
    finding 31). Linking inference: interchange interventions on residual streams (I)
    align with a pointer-dereference causal model (A).
13. Evaluation framing. A review attributes much of the disagreement over LLM ToM to
    whether evaluators require behaviour-matching or computation-matching
    [@hu2025reevaluating]. [Marr:C] [Evidence:review]
14. *Human limits for comparison* (from 06, KQ5). Second-order belief attribution
    emerges at about 6-7 years [@perner1985john]. Adult error rates rise steeply around
    fifth-order intentionality on the original higher-order intentionality task
    [@kinderman1998theory]; adults track at least seven levels both when scenarios are
    described explicitly and when states are conveyed implicitly by observed
    interactions, the implicit format being easier [corrected by verifier]
    [@ogrady2015ease]; on stricter tasks level-5
    accuracy falls to 17 % and 15 % (80 % on the originals), reaching 45 % only with
    bonuses, unlimited time and a taught strategy [@wilson2023recursive]. [Marr:A]
    [Evidence:behavioural]
15. *Non-human mentalising.* A 30-year review concluded that chimpanzees understand
    others' goals, intentions, perception and knowledge but showed no evidence of
    false-belief understanding [@call2008does].
    Rhesus monkeys represent others' knowledge (ignorance) but not their beliefs
    [@marticorena2011monkeys]. Anticipatory-looking evidence that great apes expect
    agents to act on false beliefs [@krupenye2016great; @kano2019great] relies on a
    paradigm that replicates poorly in humans [@kulke2018implicit]. A critical review
    argues that the experimental protocols then in vogue had failed to produce
    compelling evidence that non-human animals possess anything resembling a ToM
    [corrected by verifier] [@penn2007lack]. [Marr:A] [Evidence:comparative]
16. *Human implementation of first-order belief.* Damage to left temporoparietal
    junction impaired false-belief reasoning even with incidental task demands reduced
    [@samson2004left]. Single neurons recorded in human dorsomedial prefrontal cortex
    carried information predictive of others' beliefs [@jamali2021single] (title-level
    claim; an author correction appeared in 2023). [Marr:I] [Evidence:lesion]
    [Evidence:neurophysiological]

**Inferences (this note's).**

- *Against note 09's diagnostics.* Finding 4 and the two unsolved modification tasks in
  finding 9 are failures of diagnostic 61 (invariance to irrelevant change, and its
  converse: sensitivity to relevant change that leaves the surface intact). FANToM,
  SimpleToM and the literal/functional gap (findings 6, 8) are failures of diagnostic 64
  (coherence of the implied model across queries). Option-matching (finding 9) shows
  that answer format, not the story, can carry the solution. Human comparison
  (diagnostic 65) is present in findings 2, 3 and 6 but on canonical items; the
  perturbation studies lack human baselines on the same items, which is a real gap in
  the refutation literature. Diagnostic 63 (obfuscated content) has rarely been applied
  to ToM. Conclusion: the 2023 successes did not survive; current reasoning models pass
  more perturbations, so the strongest remaining claim is "robust on canonical and
  lightly perturbed first- and second-order vignettes, incoherent across query types."
- *Lookback versus perturbation failures.* The lookback mechanism (finding 12) is a
  role-filler binding with retrieval by reference, the kind of variable binding the
  symbolic camp requires (charter §2). It operates on stories in which visibility is
  stated explicitly and belief-formation rules are given in the prompt. Ullman's
  perturbations instead require inferring perceptual access from world knowledge
  (transparency, literacy, authorship). The mechanism and the failures are therefore
  compatible: binding and retrieval are present, the inference that fixes what an agent
  can perceive is not shown. Whether higher-order beliefs reuse the same lookback
  recursively is untested.
- *Orders of intentionality (D4).* Street et al.'s order-6 advantage is descriptive
  (not statistically significant) and comes from 14 statements per order in a
  verification format on which human accuracy is non-monotonic (82 % at order 4, 98 %
  at order 5) [corrected by verifier]. Wilson et al.'s stricter tasks show
  human limits that are capacity-like (improved by time, incentive and strategy). The
  two literatures measure different things. Model curves on Hi-ToM fall with order but
  are non-monotonic for some models (DeepSeek-V3: 0.600 at order 2, 0.633 at order 3)
  and depend on the answer options (finding 9). Neither result shows an embedding
  format: the human evidence for a format comes from complement-syntax and development
  work (06, KQ5), not from depth counts.
- SymbolicToM and the CausalCoT/CoIn results (KQ2, KQ3) share a pattern: an explicit
  symbolic state supplied from outside restores robustness that the model alone lacks.

**Gaps.** No study located applies Ullman-style perturbations to humans and models on
the same items with matched response formats. No mechanistic study of second- or
higher-order belief tracking was located. The MoToMQA items, withheld in the 2024
preprint, are released with the 2026 journal version; no independent re-test of the
sixth-order result was located [corrected by verifier].

### KQ2. Causal inference over explicit causal structures in LLMs

**Takeaway.** On formally specified problems with nonsense or anti-commonsense
variables, LLMs without scaffolding perform near chance on interventional and
counterfactual queries, collapse under variable renaming and paraphrase, and fail to
use causal structure where humans do (common cause versus chain; explaining away). They
transcribe causal graphs almost perfectly but fail at classifying the query and deriving
the estimand. Performance rises when an explicit formal procedure is imposed. The
profile is causal talk plus graph transcription, not inference over an internal
structured causal model (D1).

17. *Formal background.* Pearl's hierarchy distinguishes associational,
    interventional and counterfactual queries; the causal hierarchy theorem shows that
    higher-layer queries are generically not answerable from lower-layer information
    alone [@bareinboim2022pearls]. [Marr:C] [Evidence:formal]
18. *Human benchmark.* People give different predictions for observed versus
    intervened-on variables in the same causal model ("seeing versus doing")
    [@waldmann2005seeing]. In six studies, people "undid" the link from an intervened-on
    effect to its cause for causal statements, though not consistently for parallel
    conditional ("if A then B") statements; two of the studies showed that effects were
    treated as diagnostic of causes when observed, not when intervened on
    [corrected by verifier] [@sloman2005do]. [Marr:A] [Evidence:behavioural]
19. CLadder (10,000 questions over the three rungs, posed as commonsensical,
    anti-commonsensical and nonsensical stories): in v1.5, against a random baseline of
    49.27 %, GPT-4 scored 62.03 % (rungs 1-3: 63.01, 62.82, 60.55), GPT-3.5 52.18 %, and
    LLaMa/Alpaca about 44 %; GPT-4 scored 62.27 % on commonsensical, 63.09 % on
    nonsensical and 60.47 % on anti-commonsensical items. In v1.0 GPT-4 was 5.34 points
    worse on nonsensical items. The CausalCoT prompt, which walks the model through
    formal steps, raised accuracy to 70.40 % (rungs 83.35, 67.47, 62.05).
    [Marr:C] [Evidence:computational] [@jin2023cladder]
20. CausalCoT step analysis: causal-graph extraction was near perfect (node F1 99.34,
    edge F1 97.01) and arithmetic nearly so, but query-type classification had F1 50.65
    (rung 3: 42.12), estimand derivation was about 53 % correct, and data extraction F1
    was 47.53. [Marr:A] [Evidence:computational] [@jin2023cladder]
21. Corr2Cause (207,972 items asking whether a causal relation follows from stated
    correlations and independences): 17 LLMs were near random; GPT-4 reached F1 29.08
    against a uniform-random 20.38. Fine-tuned models did well in-distribution (best:
    RoBERTa-Large-MNLI, F1 94.74) but all dropped drastically on perturbed test sets, by
    up to 39.29 points under paraphrase and up to 62.30 under variable renaming (A, B, C
    to Z, Y, X); RoBERTa-Large-MNLI had the largest paraphrase drop (39.29) but was the
    most robust to renaming (F1 67.87) [corrected by verifier]. [Marr:C/A]
    [Evidence:computational]
    [@jin2024large]. Linking inference: collapse under renaming (C) shows the learned
    procedure is keyed to variable tokens, not to variable roles (A); this is note 09's
    diagnostics 60 and 63.
22. *Target and critique.* LLMs scored 97 % on pairwise causal discovery, 92 % on a
    counterfactual benchmark (CRASS) and 86 % on actual-causality vignettes, which the
    authors argue cannot be explained by memorisation alone, while noting unpredictable
    failures and that the models work from variable names and descriptions rather than
    data [@kiciman2024causal] (TMLR 2024; preprint 2023). The "causal parrots" analysis
    argues that LLMs recite causal facts present in their training text ("talk
    causality") without being causal models [@zecevic2023causal]. [Marr:C]
    [Evidence:computational] [Evidence:theoretical]
23. *Structure insensitivity.* On a seeing-versus-doing task adapted from Waldmann and
    Hagmayer, GPT-3 gave the same predictions for common-cause and causal-chain
    structures (its normatively correct common-cause interventional predictions the
    authors therefore judge likely accidental) and did not lower its prediction when a
    variable was observed to be absent; a counterfactual pill vignette it answered
    correctly, once rephrased as a blicket-machine problem, drew some wrong answers and
    self-contradictory explanations [corrected by verifier]. Small perturbations of
    classic vignettes also led it astray. [Marr:C/A] [Evidence:computational]
    [@binz2023using]. (The paper's successes on other tasks are not reported here; see
    20.)
24. Further failures: on CausalProbe-2024, built from text published after training
    cut-offs, performance dropped significantly, and the authors conclude that LLMs do
    only shallow ("level-1") causal reasoning [@chi2024unveiling]; LLMs infer causation
    from mention order and commit post hoc fallacies, and have difficulty inferring
    causation from counterfactual statements, when fine-tuned on synthetic text
    containing temporal, spatial and counterfactual relations [corrected by verifier]
    [@joshi2024llms]; ChatGPT explains causal
    relations well but hallucinates causal links, more so with in-context examples or
    chain-of-thought, and is sensitive to wording [@gao2023chatgpt]. [Marr:C/A]
    [Evidence:computational]
25. On collider (common-effect) tasks, several LLMs gave more normatively aligned
    judgments than humans and lacked the human associative bias, but no model fully
    captured explaining away (discounting of one cause given the other): only
    Gemini-Pro showed a clear instance, while GPT-4o and Claude showed only the
    complementary augmentation pattern [corrected by verifier] [@dettki2025large]
    (CogSci proceedings; inference framing out of scope). [Marr:C] [Evidence:computational]

**Inferences (this note's).**

- *Structured causal model or causal talk?* Findings 19-25 converge on D1's first
  horn. The diagnostic that matters most is structure sensitivity: holding the story
  fixed and changing the graph should change the answer, holding the graph fixed and
  changing names should not. LLMs fail both directions (findings 21, 23). Finding 20
  localises the failure: the structure is available as text (graph transcription is
  near perfect), but the operations that use it (query classification, do-operator,
  estimand derivation) are not reliably applied. When those operations are supplied as
  an explicit procedure (CausalCoT; CoIn in finding 30), accuracy rises. The competence
  then resides in the imposed procedure, the symbolic camp's prediction.
- The small and inconsistent commonsensical/nonsensical gap in CLadder (finding 19) is
  not evidence of abstraction, because overall accuracy is close to chance; it shows
  that world knowledge is not doing the work on these items, not that the formal
  inference is.
- Kıcıman et al.'s high scores (finding 22) come from benchmarks where variable names
  carry the answer; their own observation that models use names rather than data is
  the causal-parrot reading.

**Gaps.** No study located tests the seeing/doing distinction on matched items in LLMs,
rats and humans. Results for 2025-2026 reasoning models on CLadder and Corr2Cause were
not located in peer-reviewed form.

### KQ3. Counterfactual-conditional reasoning in LLMs, counterfactual task variants and human developmental benchmarks

**Takeaway.** Three things are called "counterfactual": (a) counterfactual
conditionals, where a system must suppose a contrary-to-fact antecedent and reason
within the supposed world; (b) counterfactual task variants (note 09, finding 62),
which change a task parameter (e.g., base-9 arithmetic) to test whether a procedure
generalises; (c) developmental counterfactual tasks, which test whether a child can
hold reality fixed except for the changed antecedent ("nearest possible world"). LLM
success on (a) mostly reflects overriding world knowledge under lexical cues; on
formally specified counterfactual queries with nonsense variables, models are near
chance without an imposed procedure. No LLM study located uses the developmental
nearest-possible-world items.

26. Models tested on counterfactual premises that conflict with world knowledge
    ("if cats were vegetarians ...") can override world knowledge, but largely through
    lexical cues; only GPT-3 showed sensitivity to counterfactual nuance, and it too was
    affected by lexical associations [@li2023counterfactual]. [Marr:A]
    [Evidence:computational]
27. CRASS poses counterfactual conditionals as questions with answer options and was a
    valid challenge for six models at release [@frohberg2022crass]; a later study
    reported 92 % accuracy on it for LLMs [@kiciman2024causal]. TimeTravel (29,849
    counterfactual story rewritings) requires minimal edits that keep the invariant
    parts of the story fixed [@qin2019counterfactual]. IfQA (3,800 questions with
    counterfactual presuppositions) yielded F1 44.5 for retrieve-then-read systems and
    57.2 for ChatGPT with chain-of-thought [@yu2023ifqa]. [Marr:C] [Evidence:computational]
28. Counterfactual task variants are a different test: they ask whether a procedure
    learned on a default task applies to a changed parameter, and LLM accuracy drops on
    the variants relative to defaults [@wu2024reasoning] (09, finding 62). [Marr:A]
    [Evidence:computational]
29. *Human developmental benchmarks* (06, KQ6). Young children use counterfactual
    alternatives in causal judgments [@harris1996children]; difficulty with false belief
    may reflect a broader difficulty with counterfactuality [@riggs1998errors]; children
    answer single future-hypothetical and counterfactual questions before they can
    treat the alternatives as possibilities, for example by marking both possible
    outcomes [@beck2006children] [corrected by verifier];
    a sense of the "nearest possible world" develops slowly, with performance at 12-14
    years still approaching adult levels [@rafetseder2010counterfactual;
    @rafetseder2013counterfactual]; yet 4- and 5-year-olds reason counterfactually when
    given a novel causal structure [@nyhout2019mature]. Counterfactual thought is
    reviewed in [@byrne2016counterfactual]. [Marr:A] [Evidence:developmental]
30. CounterBench (1,200 yes/no counterfactual queries over deterministic structural
    causal models, five query types, nonsense variable names): most LLMs were near the
    50 % random level under standard prompting (best 68.0 %); with CausalCoT GPT-4o
    reached 75.8 %, and 86 % of errors were in the inference step rather than graph
    extraction. An explicit procedure (extraction, abduction, intervention, forward
    inference, back-tracking validation) raised accuracy to about 90 % (GPT-4o 89.4 %,
    DeepSeek-V3 91.8 %); two human annotators scored 97.75 % on 200 items. AAAI 2026.
    [Marr:C/A] [Evidence:computational] [@chen2025counterbench]

**Inferences (this note's).**

- (a), (b) and (c) are dissociable. Passing (a) on CRASS-style items requires
  suppressing a default association, which lexical cues can trigger (finding 26).
  Passing (b) requires the procedure to be parameterised. Passing (c) requires holding
  the factual model fixed while modifying one variable and propagating consequences,
  that is, a dual representation of factual and supposed worlds. CounterBench
  (finding 30) approximates (c) formally and shows near-chance performance without an
  imposed procedure and most errors in propagation. The human ERP evidence (finding 48)
  shows that adults integrate counterfactual context at once.
- Children at 4-5 years succeed on (c) with novel causal structures (finding 29),
  where LLMs given explicit structure do not (finding 30). The child result is the
  relevant human baseline for the claim that counterfactual inference is a human
  hallmark, and it predates mature performance on nearest-possible-world items.

**Gaps.** No study located administers Rafetseder-style or Nyhout-style items to
LLMs with human baselines. Reasoning-model results on CounterBench were not located.

### KQ4. Animal causal and physical reasoning

**Takeaway.** Rats discriminate their own interventions from observed events in a
causal set-up, but a replication with a response-competition explanation leaves this
contested. Primates and corvids solve trap problems after training but generally fail
to transfer across apparatus, with single-individual exceptions; New Caledonian crows
solve multi-stage tool problems on first trials and avoid non-functional tools, which
shows structured sub-goal representation within the tool domain. Re-analyses of the
Aesop's fable paradigm attribute success to object preferences plus trial-and-error,
and the hidden-agent result failed a small direct replication. The pattern supports
note 04's domain-restriction thesis: competence general within a trained or ecological
domain, restricted across task formats.

31. Rats learned that a light was a common cause of a tone and of food. At test, rats
    nose-poked for food much less during a tone produced by their own lever press than
    during an observed tone, whereas for a cue that directly preceded food, producing
    and observing it did not differ; it is as if the intervention cut the tone from its
    usual cause [@blaisdell2006causal] [corrected by verifier]. Discounting occurred
    only for the rat's own actions, not for other events preceding the tone, switched
    flexibly, and appeared on the first test trial [@leising2008special]. [Marr:A]
    [Evidence:behavioural] (Causal Bayes-net framing out of scope.)
32. *Challenge.* A replication of Blaisdell et al.'s Experiments 1 and 2a found
    reciprocal patterns of lever pressing and food-well approach during the critical
    cues, and found reduced food-well approach after lever-produced cues in the control
    conditions as well (including the direct-cause cue), where the causal-model account
    predicts none; the authors attribute the reduction to response competition
    [@dwyer2009causal]. The negative relation between lever pressing and food-well
    approach held only when tested across conditions, not within them [corrected by
    verifier]. [Marr:A] [Evidence:behavioural]
33. Rats distinguished absence of an outcome from lack of evidence: covering the food
    receptacle during extinction spared the learned response, though a renewal
    explanation is discussed [@waldmann2012rats]. [Marr:A] [Evidence:behavioural]
34. *Trap tubes, primates.* Of four capuchins, three were at chance; one improved to
    95 % success over the last six 10-trial blocks, using a distance-based rule rather
    than by understanding the trap [@visalberghi1994lack] [corrected by verifier]. Two
    of five chimpanzees performed above chance, and a distance rule was ruled out
    [@limongelli1995comprehension]. With tool use removed
    from the task, all eight chimpanzees solved a trap problem within 40-100 trials, but
    only one transferred; including a tool impaired performance [@seed2009chimpanzees].
    Apes of four species solved trap-tube and trap-platform tasks, the platform more
    easily, with no correlation or transfer between them [@martinordas2008tubes].
    [Marr:A] [Evidence:comparative]
35. *Trap tubes, corvids.* Seven of eight rooks solved a two-trap tube, all seven
    transferred across a change of stimulus, but six of seven failed two further
    transfer tasks; one female passed [@seed2006investigating]. In a version with
    non-tool-using rooks, three of seven solved and none passed transfers
    [@tebbich2007nontoolusing]. Three of six New Caledonian crows solved a trap-tube,
    performance persisted when arbitrary features were removed, they failed a combined
    hole-and-trap version but solved a trap-table [@taylor2009new]. [Marr:A]
    [Evidence:comparative]
36. *Tool manufacture.* A New Caledonian crow bent straight wire into a hook to retrieve
    a bucket [@weir2002shaping]; tool bending was later shown to be part of the
    species' natural repertoire, weakening the novelty claim [@rutz2016tool]. [Marr:A]
    [Evidence:comparative]
37. *Metatool and sequential tool use.* Six of seven crows first tried to extract the
    long tool with the short one (short stick to obtain a long stick to obtain food),
    and four obtained the meat on their first trial; the authors proposed analogical
    reasoning [@taylor2007spontaneous] [corrected by verifier]. Crows with prior
    experience of each stage's behaviour linked the stages into a novel three-stage
    sequence on the first trial, which the authors argue was not based on resurgence,
    chaining or conditional reinforcement but on transfer of an abstract causal rule
    [@taylor2010complex] [corrected by verifier]. With up to three tools in random
    order across six tasks, seven crows' performance suggested that sequential tool use
    can rest on several mechanisms, so success alone does not establish analogical
    reasoning [@wimpenny2009cognitive]. Crows solved metatool problems whose stages
    were out of sight and avoided distractor apparatus and non-functional tools; the
    authors infer planning several moves ahead [@gruber2019new]. [Marr:A]
    [Evidence:comparative]
38. *Aesop's fable.* All four rooks raised a water level with stones; three rapidly
    learned to use large stones over small ones and that sawdust could not be
    manipulated like water [@bird2009rooks] [corrected by verifier]. New Caledonian
    crows preferred water over sand, sinking over floating, solid over hollow objects
    and higher water levels,
    but failed a width discrimination and a U-tube, a profile likened to 5-7-year-old
    children [@jelbert2014using]. A modified study found U-tube and volume
    discriminations solvable, no support for inference about a hidden mechanism, and
    reasons to question earlier object discriminations [@logan2014modifications].
    [Marr:A] [Evidence:comparative]
39. *Challenge.* Re-analysis of trial-by-trial Aesop's fable data attributes the
    results to initial object preferences plus trial-and-error learning
    [@ghirlanda2017aesops]. A meta-analysis of five articles (more than 30 experiments)
    found improvement tied to successful trials, no transfer, and a paradigm that, as
    used, cannot distinguish causal understanding from learning
    [@hennefield2018metaanalytic]. [Marr:A] [Evidence:review]
40. *Hidden agents.* Eight crows inspected the hide and abandoned probing for food
    with a tool more often when a stick moved with no human seen entering or leaving
    the hide than when a human had been seen entering the hide before the movement and
    leaving it afterwards [@taylor2012new] [corrected by verifier]; a direct
    replication with four crows did not reproduce the effect, with low power
    acknowledged [@oneill2021new]. [Marr:A] [Evidence:comparative]
41. *Chimpanzee folk physics.* A programme of tool tests concluded that chimpanzees
    reason about observable features of tools, not unobservable causal properties
    [@povinelli2000folk]; a behaviour-analytic review contested the book's inferences
    [@machado2003you]; twenty years on, Povinelli and Henley argue that first-order
    perceptual relational reasoning suffices for chimpanzee successes and that adding
    task variants cannot license inferences to higher-order causal reasoning
    [@povinelli2020more]. [Marr:A] [Evidence:behavioural] [Evidence:theoretical]
42. *Reviews and theory.* A comparative, critical review found that the evidence on
    animal causal cognition fits neither the traditional associationist nor the
    inferential account, human and nonhuman causal cognition differing in more
    multifarious ways than that dichotomy allows [@penn2007causal] [corrected by
    verifier]. The relational
    reinterpretation hypothesis holds that only humans reinterpret perceptual relations
    as higher-order, role-governed structural relations [@penn2008darwinsa]. Great apes
    chose the baited cup when only the empty cup was shown or shaken silently; controls
    ruled out attraction to noisy cups and learning of the auditory cue during the
    study, and the author concluded that the apes understood that the food caused the
    noise rather than merely associating noise with food [@call2004inferences]
    [corrected by verifier] (04, KQ7). [Marr:A] [Evidence:review]
    [Evidence:theoretical]

**Inferences (this note's).**

- *Representational claims only.* The strongest representational claim surviving
  challenge is within-domain sub-goal structure in New Caledonian crows (findings 37,
  first-trial solutions and avoidance of non-functional tools): a hierarchical
  representation of means and ends in which a tool is a variable that can take another
  tool as its target. What fails is transfer to structurally equivalent but
  perceptually different apparatus (findings 34, 35). This matches note 04's thesis:
  general within a core or trained domain, restricted across tasks and domains.
- The rat intervention result (finding 31) is the only animal evidence for a
  distinction between an event's being produced and its being observed. Given
  finding 32, it should be treated as contested until a design removes response
  competition (e.g., interventions that do not use the response that competes with
  approach).
- None of these studies tests counterfactual inference; they test prospective causal
  prediction.

**Gaps.** No study located tests the seeing/doing distinction in primates or corvids
with a design immune to response competition. No within-subject comparison of trap
problems in social versus arbitrary formats (the gap noted in 04) was found.

### KQ5. Counterfactual outcomes in animals and the human implementation

**Takeaway.** Monkeys, rats and mice represent foregone outcomes, and rats and mice
show regret-like responses with orbitofrontal and striatal signatures; rats also encode
outcome-specific "counterfactual" action-outcome mappings. These are representations
of an outcome variable bound to an unchosen or alternative action, often shown or
previously experienced, and none requires supposing a contrary-to-fact antecedent in
a structured world model. No animal study located tests counterfactual inference in
the strict sense; note 06's gap stands. In humans, orbitofrontal damage abolishes
regret, prefrontal damage impairs spontaneous (not prompted) counterfactual
generation, and counterfactual sentences recruit right inferior frontal, cuneus and
caudate regions while their truth value is integrated as fast as for real-world
sentences.

**The distinction (D2).** A *foregone-outcome representation* encodes the value of an
option not chosen, given by display or by learned option value, as one extra outcome
variable bound to an action; nothing in the world model is altered. *Counterfactual
inference over a structured world* supposes an antecedent contrary to fact, holds the
rest of a structured causal or role model fixed, cuts the supposed variable from its
usual causes, propagates the change to consequences that were never observed, and
evaluates propositions relative to the supposed world while keeping the factual world
represented. Diagnostics: (i) the counterfactual value is computed, not displayed; (ii)
antecedents are novel; (iii) consequences require multi-step propagation; (iv) answers
depend on causal structure (a change to a cause propagates to effects, a change to an
effect does not propagate to its cause); (v) factual and supposed worlds are held
together. Intermediate cases are listed in the table below.

| Representation | What is encoded | Evidence | Meets diagnostics | Marr |
|----------------|-----------------|----------|-------------------|------|
| Foregone outcome | Value of unchosen option | hayden2009fictive; abe2011distributed; boorman2011counterfactual | none (value displayed or learned) | A (outcome variable); I (dACC, DLPFC, OFC, lFPC) |
| Regret | Foregone outcome attributed to own alternative choice | steiner2014behavioral; sweis2018mice; camille2004involvement; coricelli2005regret | (i) partly: the lost option must be recalled | A (comparison plus agency); I (OFC, ventral striatum) |
| Non-occurrence mapping | Action predicts absence of a specific outcome | laurent2015factual; laurent2016extinction | none (learned contingency) | A; I (infralimbic cortex) |
| Alternative future possibilities | Two mutually exclusive future outcomes | redshaw2016children; suddendorf2017preparatory; engelmann2023chimpanzeesa | future, not counterfactual; contested | A |
| Intervention versus observation | Produced events cut from usual causes | blaisdell2006causal; leising2008special; waldmann2005seeing; sloman2005do | (iv) in humans; contested in rats | A |
| Structured counterfactual inference | Supposed world propagated from contrary antecedent | nyhout2019mature; rafetseder2013counterfactual; gerstenberg2017eyetracking; nieuwland2012if | (i), (ii), (iv), (v) in human adults across separate studies; (iii) not shown without an explicit procedure (no study reports accuracy by number of steps; diamond evidence mixed, gerstenberg2013back; two causal-inference experts with practice items and reasoning guidelines 97.75 % on queries over five- to nine-event structures, chen2025counterbench); non-backtracking clause of (iv) fails under some question orders [corrected 2026-12-08] | C/A; I (right IFG, cuneus, caudate, PFC) |

43. Monkeys' choices depended on fictive outcomes (rewards they would have received for
    unchosen options); dorsal anterior cingulate neurons signalled fictive as well as
    experienced outcomes: half of the 68 recorded neurons (34) reflected fictive reward
    size and about a third (24) were tuned to both experienced and fictive outcomes
    [@hayden2009fictive] [corrected by verifier]. [Marr:A/I] [Evidence:neurophysiological]. Linking inference:
    neurons whose firing covaries with a displayed but unobtained reward (I) implement
    an outcome variable for the unchosen action (A).
44. In rock-paper-scissors against a computer, monkeys' choices were influenced by
    hypothetical outcomes, and neurons in dorsolateral prefrontal and orbitofrontal
    cortex encoded both actual and hypothetical outcomes, DLPFC more action-specifically
    [@abe2011distributed]. [Marr:A/I] [Evidence:neurophysiological]
45. Rats on Restaurant Row distinguished regret (a missed good offer caused by their
    own choice) from disappointment: after regret-inducing errors they looked back
    toward the lost option, orbitofrontal cortex and ventral striatum represented the
    missed action, and they were more willing to wait at the next offer and ate more
    hastily [@steiner2014behavioral]. After an error on a spatial task, orbitofrontal
    representations shifted to the site that would have been rewarded
    [@steiner2012road]. Thirty-one mice over 70 days showed regret-like responses after
    changes of mind and shifted toward a deliberative strategy that prevented regret
    [@sweis2018mice]. [Marr:A/I] [Evidence:neurophysiological] [Evidence:behavioural]
46. A cue predicting the absence of a specific outcome elevated the action whose
    learned relation predicted that outcome's absence, showing that rats' choices are
    controlled by counterfactual as well as factual action-outcome mappings
    [@laurent2015factual]. Extinction generated outcome-specific conditioned inhibition
    that depended on infralimbic cortex (abolished by chemogenetic inactivation) and on
    dorsal hippocampus for context [@laurent2016extinction]. [Marr:A/I]
    [Evidence:behavioural] [Evidence:lesion]
47. Patients with orbitofrontal lesions did not report regret when shown the better
    outcome of an unchosen gamble and did not anticipate the negative consequences of
    their choices [@camille2004involvement]. Patients with prefrontal lesions were
    impaired only on spontaneous, not prompted, counterfactual thinking
    [@gomezbeldarrain2005only]. In fMRI, regret-related activity involved orbitofrontal
    cortex and choices came to avoid anticipated regret [@coricelli2005regret]. Lateral frontopolar, dorsomedial frontal and
    posteromedial cortex encoded evidence for the best unchosen option and a
    counterfactual prediction error [@boorman2011counterfactual]. [Marr:I]
    [Evidence:lesion] [Evidence:neuroimaging]
48. Truth-value N400 effects were as large and as early for counterfactual sentences as
    for real-world sentences, with no processing delay, in negated counterfactuals whose
    described consequences were true and predictable given the counterfactual premise;
    the authors restrict the conclusion to sufficiently constraining contexts
    [@nieuwland2012if] [corrected by verifier]. Left
    inferior frontal gyrus (BA47) responded equally to falsehood in both contexts, while
    right BA47 responded more to counterfactual falsehoods [@nieuwland2012establishing].
    Counterfactual (subjunctive) conditionals, compared with hypothetical (indicative)
    ones, engaged right cuneus under both visual and auditory presentation, with a
    right caudate effect that was only marginally significant at the whole-brain level
    (cluster p(FWE) = .06; both regions stronger for counterfactuals in each modality in
    post hoc tests; N = 21), interpreted as sustaining factual and supposed
    representations together [@kulakova2013processing] [corrected by verifier]. [Marr:A/I] [Evidence:neurophysiological]
    [Evidence:neuroimaging]. Linking inference: equal and immediate truth-value effects
    (I-level ERP) imply that the supposed world is available as a context for semantic
    evaluation as soon as words are integrated (A).
49. Counterfactual thinking about past events was compared with episodic remembering
    and future thinking in fMRI [@vanhoeck2013counterfactual], and a review proposes that
    counterfactual reasoning depends on three interacting networks: mental simulation
    (medial temporal lobe and prefrontal cortex), cognitive control (fronto-parietal and
    cingulo-opercular networks) and motivation and valuation (limbic regions and
    ventromedial prefrontal cortex) [@vanhoeck2015cognitive] [corrected by verifier].
    [Marr:I] [Evidence:neuroimaging] [Evidence:review]
50. When judging whether one billiard ball caused another to go through a gate, people
    spontaneously looked to where the second ball would have gone had the first been
    absent, more so when asked for causal (or explicitly counterfactual) judgments than
    when asked only about the outcome (no difference between the causal and
    counterfactual conditions; 10 participants per condition), and causal judgments
    tracked certainty that the outcome would have differed
    [@gerstenberg2017eyetracking] [corrected by verifier].
    [Marr:A] [Evidence:behavioural]
51. In a gambling task, 6- and 7-year-olds (as well as 8- and 9-year-olds) reported
    regret and relief appropriate to whether the unchosen gamble's prize was better or
    worse; younger children were not tested, so the study shows these emotions by at
    least 6-7 years rather than an age of emergence
    [@mccormack2016development] [corrected by verifier]. A dual-systems account holds that animals have only a
    temporal updating system, keeping a model of the present current, whereas humans
    also have a temporal reasoning system that represents events as located in time
    [@hoerl2019thinking]. [Marr:A] [Evidence:developmental] [Evidence:theoretical]
52. *Alternative possibilities in apes.* Spontaneous first-trial covering of both
    exits of an inverted-Y tube increased linearly with age from 2 to 4 years (none of
    the 2-year-olds, most of the 4-year-olds; 90 children); none of 8 chimpanzees and
    orangutans covered both on the first trial, and apes and 2-year-olds who eventually
    passed did so in a manner consistent with trial-and-error learning
    [@redshaw2016children] [corrected by verifier]; with a
    socially determined version, 4-year-olds covered both possibilities while
    chimpanzees and younger children typically covered one
    [@suddendorf2017preparatory]. In a preregistered study chimpanzees protected both
    food pieces more when a competitor could target either [@engelmann2023chimpanzeesa];
    a comment argues that leaner explanations remain available
    [@redshaw2024can]. [Marr:A] [Evidence:comparative] [Evidence:developmental]

**Inferences (this note's).**

- *Answer to note 06's gap.* The search found no comparative test of counterfactual
  inference over a structured world in animals. The animal literature tests rows 1-4 of
  the table, and row 5 in rats (contested). Foregone-outcome coding and regret-like
  responses are therefore not uniquely human; what has not been shown outside humans is
  the operation of supposing a contrary antecedent and propagating it through a
  structured model.
- *Marr placement.* Rows 1-3 have clear implementational correlates (dACC, OFC,
  DLPFC, ventral striatum, infralimbic cortex) and simple algorithmic descriptions (a
  stored or displayed value for an alternative; a comparison tagged with agency; an
  inhibitory action-outcome link). Row 6 is defined at the computational level (what is
  computed) and requires at the algorithmic level a structured model with variables, an
  operation that replaces one variable's value while holding the rest fixed, and dual
  representation; the human implementational evidence (findings 47-49) is consistent
  with this but does not identify the operation.
- Steiner and Redish's regret (finding 45) comes closest among animal results to
  diagnostic (i), because the lost option must be retrieved; it does not meet (ii)-(v).
  Laurent and Balleine's "counterfactual" mappings are learned contingencies about
  non-occurrence, so the label should not be read as row 6.
- Gomez Beldarrain et al. (finding 47) suggest that prefrontal cortex is needed to
  generate counterfactual antecedents, not to evaluate them once given, which predicts
  that tasks supplying the antecedent (as in LLM benchmarks and most developmental tasks)
  tap a different component from spontaneous counterfactual thought.

**Gaps.** No animal study was found that requires a counterfactual value to be computed
from a causal structure rather than displayed. No human imaging study was found that
manipulates causal structure (chain versus common cause) inside a counterfactual
judgment. A technical comment on the orbitofrontal regret study and the authors' reply
(Science 308:1260, 2005) were located but not read. No reply by Engelmann et al. to
Redshaw and Suddendorf (2024) was found.

### KQ6. Synthesis: separating structured inference from surface retrieval, and which hallmarks survive

**Takeaway.** Across systems, the same profile separates inference over a structured
causal or mental-state model from retrieval of surface regularities: invariance to
irrelevant change, sensitivity to small relevant change, structure sensitivity,
coherence across queries on one model, transfer across task formats, computed rather
than displayed alternatives, and capacity-shaped rather than item-shaped limits. Humans
meet it in adulthood and partially from age 4-5; LLMs meet it only when an explicit
symbolic procedure or state is imposed; animals meet it within a domain but not across
formats. The hallmarks that survive as uniquely human are structured counterfactual
inference and recursive attitude embedding beyond first order; foregone-outcome coding
and regret do not survive as uniquely human.

53. *Profile.* P1 invariance to premise-preserving surface change (findings 4, 21; 09
    finding 61); P2 sensitivity to small premise-changing change (finding 4); P3
    structure sensitivity, same surface with different structure (findings 18, 23, 25,
    31); P4 coherence across query types on the same model (findings 6, 8; 09 finding
    64); P5 abstract or novel content (findings 19, 30; 09 finding 63); P6 transfer
    across formats within a domain (findings 34, 35); P7 computed rather than displayed
    alternatives (KQ5 diagnostic i); P8 dual representation of factual and supposed
    worlds (findings 29, 48); P9 limits that are capacity-shaped (improved by time and
    aids, monotonic in depth) rather than item-shaped (findings 3, 9, 14). [Marr:C/A]
    [Evidence:theoretical]
54. *LLMs.* Unscaffolded models fail P1, P3, P4 and P5 on causal, counterfactual and
    ToM problems (findings 4, 6, 8, 19-24, 30); reasoning-trained models improve on P1
    but not P4, and show item-shaped limits (finding 9). Imposed symbolic procedures or
    states (findings 10, 19, 30) restore much of the gap. Internal belief bindings exist
    (findings 11, 12) but cover the binding and retrieval step, not the inference of
    access. [Marr:A] [Evidence:computational] [Evidence:theoretical]
55. *Animals.* Corvids and apes pass P6 within a single apparatus family at best (one or
    two individuals beyond); rats' P3 evidence is contested; no animal study tests P7 or
    P8; first-order false-belief evidence in apes is contested and knowledge-ignorance
    tracking in monkeys is the firmest mentalising result (findings 15, 31-42, 52).
    [Marr:A] [Evidence:comparative] [Evidence:theoretical]
56. *Humans.* Adults meet P1-P9 on causal and counterfactual problems across separate
    studies (findings 18, 48, 50), except that propagation through several causal steps is
    shown only by trained experts following reasoning guidelines and answers sometimes
    backtrack depending on question order (addendum R66) [corrected 2026-12-08]; children meet P3 and P8 at 4-5 years on novel causal structures but master
    nearest-possible-world items only in adolescence (finding 29); recursive mentalising
    is capacity-limited (finding 14). [Marr:A] [Evidence:behavioural]
    [Evidence:developmental]

**Inferences (this note's).**

- *Hallmarks.* (1) Structured counterfactual inference survives: no animal evidence;
  LLMs only with imposed procedures. (2) Recursive mentalising beyond first order
  survives as a format claim (D4), not a depth claim: humans are depth-limited, and LLM
  depth scores on verification formats are not comparable. (3) Distinguishing
  interventions from observations is human-attested but contested in rats. (4)
  Representing foregone outcomes and regret-like comparison do not survive as uniquely
  human. (5) Within-domain causal-physical structure (crow metatool use) does not
  survive as uniquely human; cross-format and cross-domain generality does (04, KQ7).
- The convergence between SymbolicToM, CausalCoT and CoIn (externally supplied
  symbolic state or procedure restores performance) and the animal pattern (within-domain
  competence, no cross-format transfer) points to the same missing ingredient: an
  operation over a structured representation that applies whatever the content. This
  is the charter's "algebraic rule governance" (§2), here tested on causal and mental
  structure.

**Gaps.** No single study applies P1-P9 to the same items across humans, an animal
species and LLMs. The recursion-format claim (D4) lacks a direct test that separates
format from depth in any system.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| kosinski2024evaluating | False-belief battery with controls | 11 LLMs | Unexpected contents/transfer; true-belief controls; reversals | ChatGPT-4 75 % (6-year-old level) | Target: success on canonical items | C | contested (ullman2023large; shapira2024clever) |
| strachan2024testing | ToM battery | GPT-4, GPT-3.5, LLaMA2; 1,907 humans | Five ToM tests, repeated sessions | GPT-4 at/above humans except faux pas | Target: behaviour-matching on standard items | C | contested |
| street2026llms | MoToMQA true/false verification | 5 LLMs; adult humans | Orders 2-6 | GPT-4 89 % vs humans 90 %; GPT-4 93 vs humans 82 % at order 6 (not significant) [corrected by verifier] | Target; human curve non-monotonic; not comparable with strict tasks | C | single study |
| ullman2023large | Perturbed false-belief vignettes | GPT-3.5 | Transparent containers, illiteracy, testimony, "on" vs "in" | Answers ignore altered premise (87-99 %) | Perceptual access not computed | C/A | replicated in kind (shapira2024clever; dehaan2026evaluating) |
| kim2023fantom | Multi-party conversation ToM | LLMs; humans | Several question types per belief | Inconsistent answers, far below humans | No coherent belief model | C/A | single study |
| sclar2023minding | Explicit belief-graph tracker | LLMs on ToMi | Symbolic belief states added at decoding | Large zero-shot and OOD gains | Explicit symbolic state supplies robustness | A | single study |
| prakash2026language | Causal mediation on belief tracking | Llama-3-70B and others | Interchange interventions on CausalToM | Ordering-ID binding, binding/answer/visibility lookbacks | Pointer-like role-filler binding for first-order beliefs | A/I | single study (preliminary generalisation to BigToM) [corrected by verifier] |
| gong2026think | Reasoning vs non-reasoning models | 9 LLMs | Hi-ToM orders 0-4; reasoning budget; options removed | No consistent gain; longer reasoning hurts; option matching | Answer format carries solutions | C/A | single study (preprint) |
| jin2023cladder | Formal causal queries in stories | LLMs | Three rungs; commonsense/anti/nonsense | GPT-4 62 %; graph extraction near perfect, estimands poor | Structure transcribed, not used | C/A | single study |
| jin2024large | Correlation to causation inference | 17 LLMs; fine-tuned models | Paraphrase; variable renaming | Near random; fine-tuned F1 drops up to 62 points on renaming | Procedure keyed to tokens, not roles | C/A | single study |
| binz2023using | Seeing vs doing; blicket counterfactual | GPT-3; human data | Common cause vs chain | Same predictions for both structures | No structure sensitivity | C/A | single study |
| chen2025counterbench | Counterfactual queries over SCMs | 10 LLMs; 2 humans | Five query types; nonsense names | Near 50 % unscaffolded; ~90 % with explicit procedure | Inference supplied by imposed procedure | C/A | single study |
| li2023counterfactual | Counterfactual premises vs world knowledge | LMs | Counterfactual vs real-world contexts | Override via lexical cues | Lexical cueing, not supposed worlds | A | single study |
| blaisdell2006causal | Common-cause training; intervention test | Rats | Observed tone vs lever-produced tone | Less food expectation after intervention | Intervention distinguished from observation | A | contested (dwyer2009causal) |
| seed2006investigating | Two-trap tube with transfers | Rooks | Stimulus change; new apparatus | 7/8 learn; 6/7 fail later transfers | Within-apparatus learning, limited transfer | A | replicated pattern (tebbich2007nontoolusing; martinordas2008tubes) |
| seed2009chimpanzees | Trap problem without tool | Chimpanzees | Tool vs no tool | 8/8 learn; 1 transfers; tool impairs | Task demands mask or limit causal representation | A | single study |
| gruber2019new | Out-of-sight metatool problems | New Caledonian crows | Distractor apparatus, non-functional tools | Correct multi-stage sequences | Hierarchical sub-goal representation in tool domain | A | single study |
| ghirlanda2017aesops | Re-analysis of Aesop's fable data | Corvids | Trial-by-trial modelling | Object preference plus trial-and-error fits | Challenge to causal-understanding reading | A | contested |
| taylor2012new | Hidden causal agent | New Caledonian crows | Stick moves after a human is seen entering the hide (and later leaving) vs with no human seen [corrected by verifier] | More caution after hidden-agent movement | Inference to unobserved cause | A | failed replication (oneill2021new) |
| hayden2009fictive | Fictive reward display | Rhesus monkeys | Show unchosen rewards | Choices and dACC track fictive outcomes | Foregone-outcome variable, not counterfactual inference | A/I | replicated in kind (abe2011distributed) |
| steiner2014behavioral | Restaurant Row | Rats | Own-choice loss vs bad luck | Look-back; OFC/vStr represent missed action | Regret: foregone outcome plus agency | A/I | replicated in kind (sweis2018mice) |
| laurent2015factual | Conditioned inhibitor and choice | Rats | Cue predicting outcome absence | Elevates action predicting that absence | Learned non-occurrence mapping | A | single study (extended by laurent2016extinction) |
| camille2004involvement | Gambles with unchosen outcome shown | OFC patients; controls | Complete vs partial feedback | No regret, no anticipation | OFC necessary for regret | I | single study |
| nieuwland2012if | ERP truth-value in counterfactual sentences | Adults | Counterfactual vs real-world truth | Equal, immediate N400 effects | Supposed world available for evaluation at once | A/I | single study |
| redshaw2016children | Inverted-Y tube | Children 2-4; great apes (chimpanzees, orangutans; n = 8) | Two possible exits | First-trial covering of both rises linearly with age (most 4-year-olds); no ape on first trial; later passes consistent with trial and error [corrected by verifier] | Representing mutually exclusive possibilities | A | contested (engelmann2023chimpanzeesa; redshaw2024can) |

## Challenges and responses

1. **LLM ToM is a benchmark artefact.** Perturbations and stress tests show that
   successes depend on surface features [@ullman2023large; @shapira2024clever;
   @kim2023fantom]. *Response from the target side:* newer models match humans on
   standard batteries [@strachan2024testing], reasoning models pass many perturbations
   [@dehaan2026evaluating], and internal
   belief representations exist [@zhu2024language; @prakash2026language]. *Symbolic
   camp's reply:* robustness gains leave coherence failures (functional ToM, behaviour
   prediction) in place [@riemer2025position; @gu2026simpletom], and the identified
   mechanism handles binding of explicitly stated access, not inference of access; the
   explicit symbolic tracker remains the robust solution [@sclar2023minding].
2. **LLMs match adults on high orders of intentionality** [@street2026llms]. This
   challenges the claim that recursive mentalising is uniquely human. *Response:* the
   format is statement verification with 14 items per order, the human curve is
   non-monotonic, and stricter tasks show much lower human depth
   [@wilson2023recursive]; depth on one format is not evidence of an embedding format
   (D4). Model curves on Hi-ToM fall steeply and are option-dependent
   [@wu2023hitom; @gong2026think].
3. **LLMs reason causally** [@kiciman2024causal]. *Response:* on formally specified
   problems without informative variable names, performance is near chance and
   collapses under renaming [@jin2023cladder; @jin2024large; @chen2025counterbench];
   models do not use causal structure [@binz2023using]; and the high scores come from
   tasks solvable by causal facts in text [@zecevic2023causal]. A partial counter:
   some LLMs are more normative than humans on collider judgments
   [@dettki2025large], though none fully captures explaining away
   [corrected by verifier].
4. **Rat "causal reasoning" is response competition** [@dwyer2009causal]. *Response:*
   discounting is specific to the rat's own actions and not to other antecedent events,
   and appears on the first test trial [@leising2008special]; rats also distinguish
   absence of events from lack of evidence [@waldmann2012rats]. The competition account
   has not been excluded by a design that removes it, so the result stays contested.
5. **Aesop's fable success is trial-and-error** [@ghirlanda2017aesops;
   @hennefield2018metaanalytic]. *Response:* no direct reply was located. The
   proponents' own work already concedes limits: crows' profile of successes and
   failures was likened to that of 5-7-year-old children rather than adults
   [@jelbert2014using], and a modified design found no support for inference about a
   hidden mechanism and questioned earlier object discriminations
   [@logan2014modifications]. The representational claim in the tool domain now rests
   on first-trial metatool solutions instead (challenge 7). The paradigm alone cannot
   settle the question.
6. **Crow hidden-agent inference did not replicate** [@oneill2021new] against
   [@taylor2012new]. *Response:* the replication was small (n = 4) and the authors
   acknowledge low power; the claim stands as unreplicated.
7. **Crow hook-bending may not have been innovation** [@rutz2016tool] against
   [@weir2002shaping]; the challengers do not rule out causal understanding but offer
   pre-existing tool-manipulation routines as an alternative explanation [corrected by
   verifier]. *Response:* later work moves the case for representation to
   first-trial multi-stage and out-of-sight metatool solutions
   [@taylor2010complex; @gruber2019new], while sequential tool use is acknowledged to
   rest on several possible mechanisms [@wimpenny2009cognitive].
8. **Chimpanzee folk-physics failures reflect task demands.** Removing tool use lets
   all chimpanzees solve a trap problem [@seed2009chimpanzees]; behaviour analysts
   contested Povinelli's inferences [@machado2003you]. *Response:* transfer remains
   rare [@seed2009chimpanzees; @martinordas2008tubes], and first-order perceptual
   relational reasoning suffices for the successes [@povinelli2020more].
9. **Apes represent alternative possibilities** [@engelmann2023chimpanzeesa], against
   earlier negative findings [@redshaw2016children; @suddendorf2017preparatory].
   *Response:* leaner explanations remain [@redshaw2024can]; in any case the result
   concerns future possibilities, not counterfactual inference.
10. **Animal ToM.** Anticipatory looking suggests false-belief tracking in apes
    [@krupenye2016great; @kano2019great]. *Response:* the paradigm replicates poorly
    [@kulke2018implicit]; a review found no evidence of false-belief understanding in
    chimpanzees while crediting them with understanding of goals, intentions,
    perception and knowledge [@call2008does], and a critical review argued that the
    protocols then in vogue had not produced compelling evidence of a ToM
    [@penn2007lack] [corrected by verifier]; knowledge-ignorance tracking is better
    supported [@marticorena2011monkeys].

## Internal debates

- **Where the human-animal discontinuity lies.** Penn, Holyoak and Povinelli place it
  in the ability to reinterpret perceptual relations as role-governed structural
  relations [@penn2008darwinsa; @penn2007causal]; Povinelli and Henley argue that
  first-order perceptual relations suffice for all chimpanzee causal successes
  [@povinelli2020more]. Corvid researchers argue for mental representation of
  multi-stage tool problems [@gruber2019new; @taylor2010complex]. A domain-restriction
  position (04, KQ7) reconciles these: within-domain structure, no cross-domain
  operation.
- **Counterfactual thought as a separate system.** Hoerl and McCormack argue that a
  temporal reasoning system, absent in animals, is needed to represent events as
  located in time [@hoerl2019thinking]; regret about risky decisions is present by at
  least 6-7 years, the youngest age tested [@mccormack2016development] [corrected by
  verifier]. Against a strong discontinuity, rats and mice show
  regret-like comparisons with orbitofrontal coding [@steiner2014behavioral;
  @sweis2018mice]. The D2 distinction locates the disagreement: regret needs a
  foregone outcome tied to one's own past choice, counterfactual inference needs a
  supposed world.
- **Counterfactuals and false belief.** Riggs et al. link false-belief errors to
  counterfactual difficulty [@riggs1998errors]; Beck et al. separate answering single
  counterfactual or future-hypothetical questions from treating the alternatives as
  possibilities [@beck2006children] [corrected by verifier]; Rafetseder and colleagues
  argue that early success can rest on default reasoning rather than nearest-world
  reasoning [@rafetseder2010counterfactual]. This bears on whether LLM ToM and LLM
  counterfactual failures share a cause (no study tests this).
- **Explicit structure versus emergent binding in LLMs.** One position holds that
  robust ToM needs an explicit symbolic belief tracker [@sclar2023minding; @ullman2023large];
  another finds structured belief bindings inside the model [@prakash2026language;
  @zhu2024language] that are brittle but repairable [@bortoletto2025brittle]. Both are
  compatible with a symbolic description at Marr's algorithmic level; they differ on
  whether the binding is reliably deployed.
- **Behaviour-matching versus computation-matching** as the criterion for attributing
  ToM [@hu2025reevaluating]; the literal/functional distinction [@riemer2025position]
  is a version of the same debate.

## Open questions

- Do adults and LLMs given identical Ullman-style perturbations, in identical response
  formats, differ in the rate at which answers follow the altered premise?
- Does the lookback mechanism, or another, implement second- and third-order beliefs,
  and do interventions on a first-order belief ID change higher-order answers in the
  way a recursive format predicts?
- When perceptual access must be inferred from world knowledge (transparency,
  literacy), does an LLM generate an internal visibility variable equivalent to the one
  produced by an explicit visibility sentence?
- Given matched chain and common-cause structures with nonsense variable names, do
  rats, children aged 4-5 and LLMs give structure-dependent predictions after
  interventions, with response competition removed in the rat design?
- Can any animal compute an outcome value for a never-experienced counterfactual
  action from a learned causal structure (diagnostic i), for example in a two-step
  task whose structure changes between training and test?
- Do orbitofrontal or prefrontal neurons in monkeys represent the outcome of a
  counterfactual intervention on a learned structure differently from a displayed
  foregone outcome?
- In humans, does right inferior frontal or caudate activity scale with the number of
  propagation steps between a counterfactual antecedent and its consequence?
- Do reasoning-trained models pass CounterBench and Corr2Cause renaming tests without
  an imposed procedure, and do their errors remain concentrated in propagation?
- Does human depth of embedded mentalising on stricter tasks improve with external
  memory aids in the same way as depth of other recursion, and do LLM depth curves
  respond to such aids?
- Do trap-problem solvers transfer when the causal structure is held constant and only
  the response modality changes, in a within-subject design that also includes a
  social version of the same structure?

## Addendum: honesty and verification pass (2026-12-07)

Item R66 of `workflows/residuals_triage_2026-12-07.json`. New works are recorded in
`bibliography/verification/19_causal_counterfactual_mentalising_p90.json`; no existing
record changed fidelity. The body of the note was not edited.

- **R66 (check): do human adults meet all five diagnostics of structured counterfactual
  inference?** The claim checked is that human adults meet diagnostics (i)-(v) of KQ5
  (Chapter 07, section 8.1; in this note the KQ5 table row "(i)-(v) in humans" and
  finding 56). Outcome: confirmed only as a synthesis across separate studies, with two
  qualifications, on (iii) and on (iv). No single study located tests all five
  diagnostics, and none was designed against them. Primary sources re-read for this
  check: Rafetseder et al. (2013; full text, PubMed Central), Gerstenberg et al. (2017;
  full text), Nyhout and Ganea (2019; accepted manuscript), and Gerstenberg,
  Bechlivanidis and Lagnado (2013; full text); the other works were checked against
  their abstracts. The adult evidence,
  diagnostic by diagnostic:
  - (i) *Computed, not displayed.* All adults, against 24 % of 6-year-olds, answered
    that the candy would have stayed on the top shelf had the girl come instead of the
    boy (reported from the 2010 study). In Study 2 of the 2013 paper (a task after Harris
    and colleagues), 21 adults answered every subjunctive question correctly when
    ordinary conditional reasoning gave the same answer, and 95 % when only
    counterfactual reasoning gave the right one [@rafetseder2013counterfactual].
    People judging billiard-ball causation looked to where the ball would have gone, a
    path never shown (n = 10 per condition) [@gerstenberg2017eyetracking]. [Marr:A]
    [Evidence:behavioural]
  - (ii) *Novel antecedents.* Abstract variables [@sloman2005do], new video clips
    [@gerstenberg2017eyetracking] and new acted-out stories
    [@rafetseder2013counterfactual]. The novel-causal-structure result
    [@nyhout2019mature] tested only children aged 3 to 5; it has no adult group, and its
    "adult-like" means the pattern of answers. Nieuwland and Martin's counterfactuals
    rely on world knowledge, so they do not test (ii) [@nieuwland2012if]. [Marr:A]
    [Evidence:behavioural] [Evidence:developmental]
  - (iii) *Multi-step propagation.* This is the weakest. No adult study located varies
    the number of steps between antecedent and consequence (see the open question on
    right inferior frontal and caudate activity). The nearest evidence is diamond
    structures, in which A causes B and C and both cause D. In Sloman and Lagnado's
    abstract version, as Gerstenberg et al. summarise it, 80 % answered that D would
    still have occurred had B not occurred, which is consistent with propagation through
    the untouched path from A through C [@gerstenberg2013back; @sloman2005do]. On the
    same structure, answers about the upstream component were less certain than answers
    about downstream ones. The authors read this as "local" processing "rather than
    simultaneously considering the states of all variables in the system"
    [@gerstenberg2013back]. [Marr:A] [Evidence:behavioural]
  - (iv) *Dependence on causal structure.* Adults are sensitive to structure: they
    "undo" the link from an intervened-on effect to its cause [@sloman2005do], predict
    differently for observed and manipulated variables [@waldmann2005seeing], carry over
    facts that do not depend causally on the antecedent
    [@rafetseder2013counterfactual], and answer differently for disjunctive and
    conjunctive devices [@gerstenberg2013back]. The clause "a change to an effect does
    not propagate to its cause" does not hold consistently (challenge below). [Marr:A]
    [Evidence:behavioural]
  - (v) *Factual and supposed worlds held together.* After a counterfactual, people
    read "not p and not q" (the facts) faster than after an indicative conditional, and
    read "p and q" (the supposition) equally fast after either. The authors take this
    to mean that the counterfactual brings both possibilities to mind
    [@santamaria2005counterfactual]. Truth-value N400 effects for counterfactual
    sentences, shown only in constraining contexts [@nieuwland2012if], and right cuneus
    (with right caudate only marginal) activity in fMRI [@kulakova2013processing] are
    consistent with (v) only on the authors' interpretations. [Marr:A/I]
    [Evidence:behavioural] [Evidence:neurophysiological] [Evidence:neuroimaging]

  By this pass's reading, no study covers all five and none tests (iii) directly.
  Rafetseder et al. bear on (i), (ii) and (iv) (carrying unaffected facts over), and on
  (v) only indirectly; Gerstenberg et al. (2017) on (i) and (ii); Sloman and Lagnado on
  (ii) and (iv); Gerstenberg, Bechlivanidis and Lagnado on (ii), (iv) and, partly,
  (iii); Santamaría et al. on (v). [Marr:C/A] [Evidence:theoretical]

  *Challenge (honesty clause): adults sometimes backtrack.* Two causal-network theories
  of counterfactuals, one of which rules out backtracking, failed to predict people's
  judgments of backtracking counterfactuals (Experiments 1-3) and of forward
  counterfactuals (Experiment 4) [@rips2010two]. Answers about simple machines depended
  on whether the antecedent component "had not operated" or "had failed", and on whether
  the device was deterministic or probabilistic. Participants' explanations "often
  invoked non-operation of causally prior components" [@rips2013inference]. In a
  replication (N = 40), for "if B had not operated" on a conjunctive device, 24
  participants backtracked and 8 answered as non-backtracking theory predicts. When
  question order was manipulated (N = 320), 36 of the 160 participants asked about the
  upstream component first answered as the backtracking theory predicts and 42 as the
  non-backtracking theory predicts (the rest fitted neither), against 15 and 68 of the
  160 asked about the downstream effect first [@gerstenberg2013back]. [Marr:A]
  [Evidence:behavioural] Response: no reply from the symbolic camp addressed to these
  results was located. The sources themselves show that backtracking does not ignore
  causal structure: answers still differed between disjunctive and conjunctive devices
  (F(1, 156) = 44.13), explanations cite causally prior components, and backtracking is
  what a theory that keeps every causal law intact predicts for deterministic devices
  [@gerstenberg2013back; @rips2013inference]. The results therefore count against the
  non-backtracking clause of (iv) and against whole-model propagation (iii), not against
  structure sensitivity as such. Linking inference: order effects on which variables
  change (A-level behaviour) bear on how much of a structured model is updated per query.
  They do not decide whether the model is structured. [Marr:A]

  Suggested wording for Chapter 07, section 8.1 (for the later stage): "On the evidence
  assembled in note 19 across separate studies (no single study tests all five), human
  adults meet the five diagnostics; multi-step propagation is the least directly tested,
  and adults' answers, though structure-sensitive, sometimes propagate a change back to
  its causes, depending on question order and framing." The KQ5 table row "(i)-(v) in
  humans" and finding 56 should carry the same qualification.

## Addendum: editorial sync (2026-12-08)

LLM-assisted factual corrections carried over from the 2026-12-08 editorial pass (item E07)
and its adversarial check, which re-read Gerstenberg, Bechlivanidis and Lagnado (2013; the
authors' PDF) and CounterBench (arXiv 2502.11008 v2, §2.2 and Appendix B). They apply the
qualification that the R66 addendum above asked for, in the stronger form the check
settled on.

- KQ5 table, row "Structured counterfactual inference", column "Meets diagnostics": "(i)-(v)
  in humans" now reads (i), (ii), (iv) and (v) in human adults across separate studies;
  (iii) not shown without an explicit procedure; the non-backtracking clause of (iv) fails
  under some question orders. [Marr:C/A]
- Finding 56: "Adults meet P1-P9 on causal and counterfactual problems" now adds "across
  separate studies" and the exceptions for multi-step propagation and backtracking.
  [Marr:A]
- R66 study-by-diagnostic list (addition): CounterBench's human baseline
  [@chen2025counterbench] bears on (i), (ii), (iii) and (iv), but only for two PhD students
  with causal-inference expertise who received practice items, reasoning guidelines and a
  calibration phase; they answered formally specified yes/no queries with nonsense
  variable names over structures of five to nine events at 97.75 % on 200 items. It shows
  multi-step propagation by trained experts following an explicit procedure and leaves
  untrained adults untested, so (iii) remains not shown for adults reasoning without such
  a procedure. No study located reports adult accuracy as a function of the number of
  causal steps. [Marr:C/A] [Evidence:behavioural]

## Sources

- [@abe2011distributed] Abe, H., & Lee, D. (2011). Distributed coding of actual and hypothetical outcomes in the orbital and dorsolateral prefrontal cortex. *Neuron*, 70(4), 731–741. https://doi.org/10.1016/j.neuron.2011.03.026 — verified
- [@bareinboim2022pearls] Bareinboim, E., Correa, J. D., Ibeling, D., & Icard, T. (2022). On Pearl's hierarchy and the foundations of causal inference. In *Probabilistic and Causal Inference: The Works of Judea Pearl* (pp. 507–556). ACM Books. https://doi.org/10.1145/3501714.3501743 — verified
- [@beck2006children] Beck, S. R., Robinson, E. J., Carroll, D. J., & Apperly, I. A. (2006). Children's thinking about counterfactuals and future hypotheticals as possibilities. *Child Development*, 77(2), 413–426. https://doi.org/10.1111/j.1467-8624.2006.00879.x — verified
- [@binz2023using] Binz, M., & Schulz, E. (2023). Using cognitive psychology to understand GPT-3. *PNAS*, 120(6), e2218523120. https://doi.org/10.1073/pnas.2218523120 — verified
- [@bird2009rooks] Bird, C. D., & Emery, N. J. (2009). Rooks use stones to raise the water level to reach a floating worm. *Current Biology*, 19(16), 1410–1414. https://doi.org/10.1016/j.cub.2009.07.033 — verified
- [@blaisdell2006causal] Blaisdell, A. P., Sawa, K., Leising, K. J., & Waldmann, M. R. (2006). Causal reasoning in rats. *Science*, 311(5763), 1020–1022. https://doi.org/10.1126/science.1121872 — verified
- [@boorman2011counterfactual] Boorman, E. D., Behrens, T. E. J., & Rushworth, M. F. S. (2011). Counterfactual choice and learning in a neural network centered on human lateral frontopolar cortex. *PLoS Biology*, 9(6), e1001093. https://doi.org/10.1371/journal.pbio.1001093 — verified
- [@bortoletto2025brittle] Bortoletto, M., Ruhdorfer, C., Shi, L., & Bulling, A. (2025). Brittle minds, fixable activations: Understanding belief representations in language models. *Findings of EMNLP 2025*, 22521–22543. https://doi.org/10.18653/v1/2025.findings-emnlp.1226 — verified
- [@byrne2016counterfactual] Byrne, R. M. J. (2016). Counterfactual thought. *Annual Review of Psychology*, 67, 135–157. https://doi.org/10.1146/annurev-psych-122414-033249 — verified
- [@call2004inferences] Call, J. (2004). Inferences about the location of food in the great apes (*Pan paniscus*, *Pan troglodytes*, *Gorilla gorilla*, and *Pongo pygmaeus*). *Journal of Comparative Psychology*, 118(2), 232–241. https://doi.org/10.1037/0735-7036.118.2.232 — verified
- [@call2008does] Call, J., & Tomasello, M. (2008). Does the chimpanzee have a theory of mind? 30 years later. *Trends in Cognitive Sciences*, 12(5), 187–192. https://doi.org/10.1016/j.tics.2008.02.010 — verified
- [@camille2004involvement] Camille, N., Coricelli, G., Sallet, J., Pradat-Diehl, P., Duhamel, J.-R., & Sirigu, A. (2004). The involvement of the orbitofrontal cortex in the experience of regret. *Science*, 304(5674), 1167–1170. https://doi.org/10.1126/science.1094550 — verified
- [@chen2024tombench] Chen, Z., Wu, J., Zhou, J., Wen, B., Bi, G., Jiang, G., Cao, Y., Hu, M., Lai, Y., Xiong, Z., & Huang, M. (2024). ToMBench: Benchmarking theory of mind in large language models. *Proceedings of ACL 2024 (Vol. 1: Long Papers)*, 15959–15983. https://doi.org/10.18653/v1/2024.acl-long.847 — verified
- [@chen2025counterbench] Chen, Y., Singh, V. K., Ma, J., & Tang, R. (2026). CounterBench: Evaluating and improving counterfactual reasoning in large language models. *Proceedings of the AAAI Conference on Artificial Intelligence*, 40(36), 30350–30358. https://doi.org/10.1609/aaai.v40i36.40287 (preprint arXiv:2502.11008, v2 2026) — corrected (was listed as an arXiv preprint dated 2025; published in the AAAI 2026 proceedings)
- [@chi2024unveiling] Chi, H., Li, H., Yang, W., Liu, F., Lan, L., Ren, X., Liu, T., & Han, B. (2024). Unveiling causal reasoning in large language models: Reality or mirage? *Advances in Neural Information Processing Systems 37*, 96640–96670. https://doi.org/10.52202/079017-3064 — verified
- [@coricelli2005regret] Coricelli, G., Critchley, H. D., Joffily, M., O'Doherty, J. P., Sirigu, A., & Dolan, R. J. (2005). Regret and its avoidance: A neuroimaging study of choice behavior. *Nature Neuroscience*, 8(9), 1255–1262. https://doi.org/10.1038/nn1514 — verified
- [@dehaan2026evaluating] de Haan, I. B., van der Putten, P., & van Duijn, M. (2026). Evaluating theory of mind in reasoning models: Robustness over reasoning. In *Discovery Science (DS 2026)*, Lecture Notes in Computer Science (pp. 364–379). Springer Nature Switzerland. https://doi.org/10.1007/978-3-032-41086-3_24 (preprint arXiv:2608.04646) — corrected (was listed as an arXiv preprint; published in the Discovery Science 2026 proceedings, LNCS, online October 2026)
- [@dettki2025large] Dettki, H., Lake, B. M., Wu, C. M., & Rehder, B. (2025). Do large language models reason causally like us? Even better? *Proceedings of the Annual Meeting of the Cognitive Science Society*, 47. arXiv:2502.10215. https://arxiv.org/abs/2502.10215 — verified
- [@dwyer2009causal] Dwyer, D. M., Starns, J. J., & Honey, R. C. (2009). "Causal reasoning" in rats: A reappraisal. *Journal of Experimental Psychology: Animal Behavior Processes*, 35(4), 578–586. https://doi.org/10.1037/a0015007 — verified
- [@engelmann2023chimpanzeesa] Engelmann, J. M., Völter, C. J., Goddu, M. K., Call, J., Rakoczy, H., & Herrmann, E. (2023). Chimpanzees prepare for alternative possible outcomes. *Biology Letters*, 19(6), 20230179. https://doi.org/10.1098/rsbl.2023.0179 — verified
- [@frohberg2022crass] Frohberg, J., & Binder, F. (2022). CRASS: A novel data set and benchmark to test counterfactual reasoning of large language models. *Proceedings of LREC 2022*, 2126–2140. https://aclanthology.org/2022.lrec-1.229 — verified
- [@gandhi2023understanding] Gandhi, K., Fränken, J.-P., Gerstenberg, T., & Goodman, N. D. (2023). Understanding social reasoning in language models with language models. *Advances in Neural Information Processing Systems 36 (Datasets and Benchmarks)*, 13518–13529. https://doi.org/10.52202/075280-0595 — verified
- [@gao2023chatgpt] Gao, J., Ding, X., Qin, B., & Liu, T. (2023). Is ChatGPT a good causal reasoner? A comprehensive evaluation. *Findings of EMNLP 2023*, 11111–11126. https://doi.org/10.18653/v1/2023.findings-emnlp.743 — verified
- [@gerstenberg2013back] Gerstenberg, T., Bechlivanidis, C., & Lagnado, D. A. (2013). Back on track: Backtracking in counterfactual reasoning. In *Proceedings of the 35th Annual Conference of the Cognitive Science Society* (pp. 2386–2391). Cognitive Science Society. https://escholarship.org/uc/item/95w6b2bn — verified (pass p90)
- [@gerstenberg2017eyetracking] Gerstenberg, T., Peterson, M. F., Goodman, N. D., Lagnado, D. A., & Tenenbaum, J. B. (2017). Eye-tracking causality. *Psychological Science*, 28(12), 1731–1744. https://doi.org/10.1177/0956797617713053 — verified
- [@ghirlanda2017aesops] Ghirlanda, S., & Lind, J. (2017). 'Aesop's fable' experiments demonstrate trial-and-error learning in birds, but no causal understanding. *Animal Behaviour*, 123, 239–247. https://doi.org/10.1016/j.anbehav.2016.10.029 — verified
- [@gomezbeldarrain2005only] Gomez Beldarrain, M., Garcia-Monco, J. C., Astigarraga, E., Gonzalez, A., & Grafman, J. (2005). Only spontaneous counterfactual thinking is impaired in patients with prefrontal cortex lesions. *Cognitive Brain Research*, 24(3), 723–726. https://doi.org/10.1016/j.cogbrainres.2005.03.013 — verified
- [@gong2026think] Gong, N., Li, H., Dong, S., Lian, J., Fu, Y., & Xie, X. (2026). To think or not to think, that is the question for large reasoning models in theory of mind tasks. arXiv:2602.10625. https://arxiv.org/abs/2602.10625 — verified; preprint
- [@gruber2019new] Gruber, R., Schiestl, M., Boeckle, M., Frohnwieser, A., Miller, R., Gray, R. D., Clayton, N. S., & Taylor, A. H. (2019). New Caledonian crows use mental representations to solve metatool problems. *Current Biology*, 29(4), 686–692.e3. https://doi.org/10.1016/j.cub.2019.01.008 — verified
- [@gu2026simpletom] Gu, Y., Tafjord, O., Kim, H., Moore, J., Le Bras, R., Clark, P., & Choi, Y. (2026). SimpleToM: Exposing the gap between explicit ToM inference and implicit ToM application in LLMs. *ICLR 2026*. arXiv:2410.13648. https://arxiv.org/abs/2410.13648 — verified
- [@harris1996children] Harris, P. L., German, T., & Mills, P. (1996). Children's use of counterfactual thinking in causal reasoning. *Cognition*, 61(3), 233–259. https://doi.org/10.1016/S0010-0277(96)00715-9 — verified
- [@hayden2009fictive] Hayden, B. Y., Pearson, J. M., & Platt, M. L. (2009). Fictive reward signals in the anterior cingulate cortex. *Science*, 324(5929), 948–950. https://doi.org/10.1126/science.1168488 — verified
- [@hennefield2018metaanalytic] Hennefield, L., Hwang, H. G., Weston, S. J., & Povinelli, D. J. (2018). Meta-analytic techniques reveal that corvid causal reasoning in the Aesop's Fable paradigm is driven by trial-and-error learning. *Animal Cognition*, 21(6), 735–748. https://doi.org/10.1007/s10071-018-1206-y — verified
- [@hoerl2019thinking] Hoerl, C., & McCormack, T. (2019). Thinking in and about time: A dual systems perspective on temporal cognition. *Behavioral and Brain Sciences*, 42, e244. https://doi.org/10.1017/S0140525X18002157 — verified (online 2018)
- [@hu2025reevaluating] Hu, J., Sosa, F., & Ullman, T. D. (2025). Re-evaluating theory of mind evaluation in large language models. *Philosophical Transactions of the Royal Society B*, 380(1932), 20230499. https://doi.org/10.1098/rstb.2023.0499 — verified
- [@jamali2021single] Jamali, M., Grannan, B. L., Fedorenko, E., Saxe, R., Báez-Mendoza, R., & Williams, Z. M. (2021). Single-neuronal predictions of others' beliefs in humans. *Nature*, 591(7851), 610–614. https://doi.org/10.1038/s41586-021-03184-0 — verified (author correction: Nature 618, E25, 2023, https://doi.org/10.1038/s41586-023-06263-6)
- [@jelbert2014using] Jelbert, S. A., Taylor, A. H., Cheke, L. G., Clayton, N. S., & Gray, R. D. (2014). Using the Aesop's fable paradigm to investigate causal understanding of water displacement by New Caledonian crows. *PLoS ONE*, 9(3), e92895. https://doi.org/10.1371/journal.pone.0092895 — verified
- [@jin2023cladder] Jin, Z., Chen, Y., Leeb, F., Gresele, L., Kamal, O., Lyu, Z., Blin, K., Gonzalez Adauto, F., Kleiman-Weiner, M., Sachan, M., & Schölkopf, B. (2023). CLadder: Assessing causal reasoning in language models. *Advances in Neural Information Processing Systems 36*, 31038–31065. https://doi.org/10.52202/075280-1353 — verified
- [@jin2024large] Jin, Z., Liu, J., Lyu, Z., Poff, S., Sachan, M., Mihalcea, R., Diab, M., & Schölkopf, B. (2024). Can large language models infer causation from correlation? *ICLR 2024*. arXiv:2306.05836. https://arxiv.org/abs/2306.05836 — verified
- [@jones2024comparing] Jones, C. R., Trott, S., & Bergen, B. (2024). Comparing humans and large language models on an experimental protocol inventory for theory of mind evaluation (EPITOME). *Transactions of the Association for Computational Linguistics*, 12, 803–819. https://doi.org/10.1162/tacl_a_00674 — verified
- [@joshi2024llms] Joshi, N., Saparov, A., Wang, Y., & He, H. (2024). LLMs are prone to fallacies in causal inference. *Proceedings of EMNLP 2024*, 10553–10569. https://doi.org/10.18653/v1/2024.emnlp-main.590 — verified
- [@kano2019great] Kano, F., Krupenye, C., Hirata, S., Tomonaga, M., & Call, J. (2019). Great apes use self-experience to anticipate an agent's action in a false-belief test. *PNAS*, 116(42), 20904–20909. https://doi.org/10.1073/pnas.1910095116 — verified
- [@kiciman2024causal] Kıcıman, E., Ness, R., Sharma, A., & Tan, C. (2024). Causal reasoning and large language models: Opening a new frontier for causality. *Transactions on Machine Learning Research*. Preprint arXiv:2305.00050 (2023). https://arxiv.org/abs/2305.00050 — verified (TMLR, August 2024; https://openreview.net/forum?id=mqoxLkX210)
- [@kim2023fantom] Kim, H., Sclar, M., Zhou, X., Le Bras, R., Kim, G., Choi, Y., & Sap, M. (2023). FANToM: A benchmark for stress-testing machine theory of mind in interactions. *Proceedings of EMNLP 2023*, 14397–14413. https://doi.org/10.18653/v1/2023.emnlp-main.890 — verified
- [@kinderman1998theory] Kinderman, P., Dunbar, R., & Bentall, R. P. (1998). Theory-of-mind deficits and causal attributions. *British Journal of Psychology*, 89(2), 191–204. https://doi.org/10.1111/j.2044-8295.1998.tb02680.x — verified
- [@kosinski2024evaluating] Kosinski, M. (2024). Evaluating large language models in theory of mind tasks. *PNAS*, 121(45), e2405460121. https://doi.org/10.1073/pnas.2405460121 — verified
- [@krupenye2016great] Krupenye, C., Kano, F., Hirata, S., Call, J., & Tomasello, M. (2016). Great apes anticipate that other individuals will act according to false beliefs. *Science*, 354(6308), 110–114. https://doi.org/10.1126/science.aaf8110 — verified
- [@kulakova2013processing] Kulakova, E., Aichhorn, M., Schurz, M., Kronbichler, M., & Perner, J. (2013). Processing counterfactual and hypothetical conditionals: An fMRI investigation. *NeuroImage*, 72, 265–271. https://doi.org/10.1016/j.neuroimage.2013.01.060 — verified
- [@kulke2018implicit] Kulke, L., von Duhn, B., Schneider, D., & Rakoczy, H. (2018). Is implicit theory of mind a real and robust phenomenon? Results from a systematic replication study. *Psychological Science*, 29(6), 888–900. https://doi.org/10.1177/0956797617747090 — verified
- [@laurent2015factual] Laurent, V., & Balleine, B. W. (2015). Factual and counterfactual action-outcome mappings control choice between goal-directed actions in rats. *Current Biology*, 25(8), 1074–1079. https://doi.org/10.1016/j.cub.2015.02.044 — verified
- [@laurent2016extinction] Laurent, V., Chieng, B., & Balleine, B. W. (2016). Extinction generates outcome-specific conditioned inhibition. *Current Biology*, 26(23), 3169–3175. https://doi.org/10.1016/j.cub.2016.09.021 — verified
- [@le2019revisiting] Le, M., Boureau, Y.-L., & Nickel, M. (2019). Revisiting the evaluation of theory of mind through question answering. *Proceedings of EMNLP-IJCNLP 2019*, 5871–5876. https://doi.org/10.18653/v1/D19-1598 — verified
- [@leising2008special] Leising, K. J., Wong, J., Waldmann, M. R., & Blaisdell, A. P. (2008). The special status of actions in causal reasoning in rats. *Journal of Experimental Psychology: General*, 137(3), 514–527. https://doi.org/10.1037/0096-3445.137.3.514 — verified
- [@li2023counterfactual] Li, J., Yu, L., & Ettinger, A. (2023). Counterfactual reasoning: Testing language models' understanding of hypothetical scenarios. *Proceedings of ACL 2023 (Vol. 2: Short Papers)*, 804–815. https://doi.org/10.18653/v1/2023.acl-short.70 — verified
- [@limongelli1995comprehension] Limongelli, L., Boysen, S. T., & Visalberghi, E. (1995). Comprehension of cause-effect relations in a tool-using task by chimpanzees (*Pan troglodytes*). *Journal of Comparative Psychology*, 109(1), 18–26. https://doi.org/10.1037/0735-7036.109.1.18 — verified
- [@logan2014modifications] Logan, C. J., Jelbert, S. A., Breen, A. J., Gray, R. D., & Taylor, A. H. (2014). Modifications to the Aesop's fable paradigm change New Caledonian crow performances. *PLoS ONE*, 9(7), e103049. https://doi.org/10.1371/journal.pone.0103049 — verified
- [@machado2003you] Machado, A., & Silva, F. J. (2003). You can lead an ape to a tool, but …: A review of Povinelli's *Folk Physics for Apes: The Chimpanzee's Theory of How the World Works*. *Journal of the Experimental Analysis of Behavior*, 79(2), 267–286. https://doi.org/10.1901/jeab.2003.79-267 — corrected
- [@marticorena2011monkeys] Marticorena, D. C. W., Ruiz, A. M., Mukerji, C., Goddu, A., & Santos, L. R. (2011). Monkeys represent others' knowledge but not their beliefs. *Developmental Science*, 14(6), 1406–1416. https://doi.org/10.1111/j.1467-7687.2011.01085.x — verified
- [@martinordas2008tubes] Martín-Ordás, G., Call, J., & Colmenares, F. (2008). Tubes, tables and traps: Great apes solve two functionally equivalent trap tasks but show no evidence of transfer across tasks. *Animal Cognition*, 11(3), 423–430. https://doi.org/10.1007/s10071-007-0132-1 — verified
- [@mccormack2016development] McCormack, T., O'Connor, E., Beck, S. R., & Feeney, A. (2016). The development of regret and relief about the outcomes of risky decisions. *Journal of Experimental Child Psychology*, 148, 1–19. https://doi.org/10.1016/j.jecp.2016.02.008 — verified
- [@nieuwland2012establishing] Nieuwland, M. S. (2012). Establishing propositional truth-value in counterfactual and real-world contexts during sentence comprehension: Differential sensitivity of the left and right inferior frontal gyri. *NeuroImage*, 59(4), 3433–3440. https://doi.org/10.1016/j.neuroimage.2011.11.018 — verified
- [@nieuwland2012if] Nieuwland, M. S., & Martin, A. E. (2012). If the real world were irrelevant, so to speak: The role of propositional truth-value in counterfactual sentence comprehension. *Cognition*, 122(1), 102–109. https://doi.org/10.1016/j.cognition.2011.09.001 — verified
- [@nyhout2019mature] Nyhout, A., & Ganea, P. A. (2019). Mature counterfactual reasoning in 4- and 5-year-olds. *Cognition*, 183, 57–66. https://doi.org/10.1016/j.cognition.2018.10.027 — verified
- [@ogrady2015ease] O'Grady, C., Kliesch, C., Smith, K., & Scott-Phillips, T. C. (2015). The ease and extent of recursive mindreading, across implicit and explicit tasks. *Evolution and Human Behavior*, 36(4), 313–322. https://doi.org/10.1016/j.evolhumbehav.2015.01.004 — verified
- [@oneill2021new] O'Neill, L., Linder, G., van Buuren, M., & von Bayern, A. M. P. (2021). New Caledonian crows and hidden causal agents revisited. *Animal Behavior and Cognition*, 8(2), 166–189. https://doi.org/10.26451/abc.08.02.06.2021 — verified
- [@penn2007causal] Penn, D. C., & Povinelli, D. J. (2007). Causal cognition in human and nonhuman animals: A comparative, critical review. *Annual Review of Psychology*, 58, 97–118. https://doi.org/10.1146/annurev.psych.58.110405.085555 — verified
- [@penn2007lack] Penn, D. C., & Povinelli, D. J. (2007). On the lack of evidence that non-human animals possess anything remotely resembling a 'theory of mind'. *Philosophical Transactions of the Royal Society B*, 362(1480), 731–744. https://doi.org/10.1098/rstb.2006.2023 — verified
- [@penn2008darwinsa] Penn, D. C., Holyoak, K. J., & Povinelli, D. J. (2008). Darwin's mistake: Explaining the discontinuity between human and nonhuman minds. *Behavioral and Brain Sciences*, 31(2), 109–130. https://doi.org/10.1017/S0140525X08003543 — verified
- [@perner1985john] Perner, J., & Wimmer, H. (1985). "John thinks that Mary thinks that..." Attribution of second-order beliefs by 5- to 10-year-old children. *Journal of Experimental Child Psychology*, 39(3), 437–471. https://doi.org/10.1016/0022-0965(85)90051-7 — verified
- [@povinelli2000folk] Povinelli, D. J. (2000). *Folk Physics for Apes: The Chimpanzee's Theory of How the World Works*. Oxford University Press. ISBN 978-0-19-857220-6. — verified
- [@povinelli2020more] Povinelli, D. J., & Henley, T. (2020). More rope tricks reveal why more task variants will never lead to strong inferences about higher-order causal reasoning in chimpanzees. *Animal Behavior and Cognition*, 7(3), 392–418. https://doi.org/10.26451/abc.07.03.08.2020 — verified
- [@prakash2026language] Prakash, N., Shapira, N., Sharma, A. S., Riedl, C., Belinkov, Y., Rott Shaham, T., Bau, D., & Geiger, A. (2026). Language models use lookbacks to track beliefs. *ICLR 2026*. https://doi.org/10.48550/arXiv.2505.14685 — verified
- [@qin2019counterfactual] Qin, L., Bosselut, A., Holtzman, A., Bhagavatula, C., Clark, E., & Choi, Y. (2019). Counterfactual story reasoning and generation. *Proceedings of EMNLP-IJCNLP 2019*, 5042–5052. https://doi.org/10.18653/v1/D19-1509 — verified
- [@rafetseder2010counterfactual] Rafetseder, E., Cristi-Vargas, R., & Perner, J. (2010). Counterfactual reasoning: Developing a sense of "nearest possible world". *Child Development*, 81(1), 376–389. https://doi.org/10.1111/j.1467-8624.2009.01401.x — verified
- [@rafetseder2013counterfactual] Rafetseder, E., Schwitalla, M., & Perner, J. (2013). Counterfactual reasoning: From childhood to adulthood. *Journal of Experimental Child Psychology*, 114(3), 389–404. https://doi.org/10.1016/j.jecp.2012.10.010 — verified
- [@redshaw2016children] Redshaw, J., & Suddendorf, T. (2016). Children's and apes' preparatory responses to two mutually exclusive possibilities. *Current Biology*, 26(13), 1758–1762. https://doi.org/10.1016/j.cub.2016.04.062 — verified
- [@redshaw2024can] Redshaw, J., & Suddendorf, T. (2024). Can chimpanzees conceive of mutually exclusive future possibilities? A comment on: 'Chimpanzees prepare for alternative possible outcomes' (2023), by Engelmann et al. *Biology Letters*, 20(6), 20230409. https://doi.org/10.1098/rsbl.2023.0409 — corrected (title completed: the published title ends "(2023), by Engelmann et al.")
- [@riemer2025position] Riemer, M., Ashktorab, Z., Bouneffouf, D., Das, P., Liu, M., Weisz, J. D., & Campbell, M. (2025). Position: Theory of mind benchmarks are broken for large language models. *ICML 2025* (position track). arXiv:2412.19726. https://arxiv.org/abs/2412.19726 — verified
- [@riggs1998errors] Riggs, K. J., Peterson, D. M., Robinson, E. J., & Mitchell, P. (1998). Are errors in false belief tasks symptomatic of a broader difficulty with counterfactuality? *Cognitive Development*, 13(1), 73–90. https://doi.org/10.1016/S0885-2014(98)90021-1 — verified
- [@rips2010two] Rips, L. J. (2010). Two causal theories of counterfactual conditionals. *Cognitive Science*, 34(2), 175–221. https://doi.org/10.1111/j.1551-6709.2009.01080.x — verified (pass p90)
- [@rips2013inference] Rips, L. J., & Edwards, B. J. (2013). Inference and explanation in counterfactual reasoning. *Cognitive Science*, 37(6), 1107–1135. https://doi.org/10.1111/cogs.12024 — verified (pass p90)
- [@rutz2016tool] Rutz, C., Sugasawa, S., van der Wal, J. E. M., Klump, B. C., & St Clair, J. J. H. (2016). Tool bending in New Caledonian crows. *Royal Society Open Science*, 3(8), 160439. https://doi.org/10.1098/rsos.160439 — verified
- [@samson2004left] Samson, D., Apperly, I. A., Chiavarino, C., & Humphreys, G. W. (2004). Left temporoparietal junction is necessary for representing someone else's belief. *Nature Neuroscience*, 7(5), 499–500. https://doi.org/10.1038/nn1223 — verified
- [@santamaria2005counterfactual] Santamaría, C., Espino, O., & Byrne, R. M. J. (2005). Counterfactual and semifactual conditionals prime alternative possibilities. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 31(5), 1149–1154. https://doi.org/10.1037/0278-7393.31.5.1149 — verified (pass p90)
- [@sap2022neural] Sap, M., Le Bras, R., Fried, D., & Choi, Y. (2022). Neural theory-of-mind? On the limits of social intelligence in large LMs. *Proceedings of EMNLP 2022*, 3762–3780. https://doi.org/10.18653/v1/2022.emnlp-main.248 — verified
- [@sclar2023minding] Sclar, M., Kumar, S., West, P., Suhr, A., Choi, Y., & Tsvetkov, Y. (2023). Minding language models' (lack of) theory of mind: A plug-and-play multi-character belief tracker. *Proceedings of ACL 2023 (Vol. 1: Long Papers)*, 13960–13980. https://doi.org/10.18653/v1/2023.acl-long.780 — verified
- [@seed2006investigating] Seed, A. M., Tebbich, S., Emery, N. J., & Clayton, N. S. (2006). Investigating physical cognition in rooks, *Corvus frugilegus*. *Current Biology*, 16(7), 697–701. https://doi.org/10.1016/j.cub.2006.02.066 — verified
- [@seed2009chimpanzees] Seed, A. M., Call, J., Emery, N. J., & Clayton, N. S. (2009). Chimpanzees solve the trap problem when the confound of tool-use is removed. *Journal of Experimental Psychology: Animal Behavior Processes*, 35(1), 23–34. https://doi.org/10.1037/a0012925 — verified
- [@shapira2023well] Shapira, N., Zwirn, G., & Goldberg, Y. (2023). How well do large language models perform on faux pas tests? *Findings of ACL 2023*, 10438–10451. https://doi.org/10.18653/v1/2023.findings-acl.663 — verified
- [@shapira2024clever] Shapira, N., Levy, M., Alavi, S. H., Zhou, X., Choi, Y., Goldberg, Y., Sap, M., & Shwartz, V. (2024). Clever Hans or neural theory of mind? Stress testing social reasoning in large language models. *Proceedings of EACL 2024 (Vol. 1)*, 2257–2273. https://doi.org/10.18653/v1/2024.eacl-long.138 — verified
- [@sloman2005do] Sloman, S. A., & Lagnado, D. A. (2005). Do we "do"? *Cognitive Science*, 29(1), 5–39. https://doi.org/10.1207/s15516709cog2901_2 — verified
- [@steiner2012road] Steiner, A. P., & Redish, A. D. (2012). The road not taken: Neural correlates of decision making in orbitofrontal cortex. *Frontiers in Neuroscience*, 6, 131. https://doi.org/10.3389/fnins.2012.00131 — verified
- [@steiner2014behavioral] Steiner, A. P., & Redish, A. D. (2014). Behavioral and neurophysiological correlates of regret in rat decision-making on a neuroeconomic task. *Nature Neuroscience*, 17(7), 995–1002. https://doi.org/10.1038/nn.3740 — verified
- [@strachan2024testing] Strachan, J. W. A., Albergo, D., Borghini, G., Pansardi, O., Scaliti, E., Gupta, S., Saxena, K., Rufo, A., Panzeri, S., Manzi, G., Graziano, M. S. A., & Becchio, C. (2024). Testing theory of mind in large language models and humans. *Nature Human Behaviour*, 8(7), 1285–1295. https://doi.org/10.1038/s41562-024-01882-z — verified
- [@street2026llms] Street, W., Siy, J. O., Keeling, G., Baranes, A., Barnett, B., McKibben, M., Kanyere, T., Lentz, A., Agüera y Arcas, B., & Dunbar, R. I. M. (2026). LLMs achieve adult human performance on higher-order theory of mind tasks. *Frontiers in Human Neuroscience*, 19, 1633272. https://doi.org/10.3389/fnhum.2025.1633272 — verified (preprint arXiv:2405.18870, 2024)
- [@suddendorf2017preparatory] Suddendorf, T., Crimston, J., & Redshaw, J. (2017). Preparatory responses to socially determined, mutually exclusive possibilities in chimpanzees and children. *Biology Letters*, 13(6), 20170170. https://doi.org/10.1098/rsbl.2017.0170 — verified
- [@sweis2018mice] Sweis, B. M., Thomas, M. J., & Redish, A. D. (2018). Mice learn to avoid regret. *PLoS Biology*, 16(6), e2005853. https://doi.org/10.1371/journal.pbio.2005853 — verified
- [@taylor2007spontaneous] Taylor, A. H., Hunt, G. R., Holzhaider, J. C., & Gray, R. D. (2007). Spontaneous metatool use by New Caledonian crows. *Current Biology*, 17(17), 1504–1507. https://doi.org/10.1016/j.cub.2007.07.057 — verified
- [@taylor2009new] Taylor, A. H., Hunt, G. R., Medina, F. S., & Gray, R. D. (2009). Do New Caledonian crows solve physical problems through causal reasoning? *Proceedings of the Royal Society B*, 276(1655), 247–254. https://doi.org/10.1098/rspb.2008.1107 — verified
- [@taylor2010complex] Taylor, A. H., Elliffe, D., Hunt, G. R., & Gray, R. D. (2010). Complex cognition and behavioural innovation in New Caledonian crows. *Proceedings of the Royal Society B*, 277(1694), 2637–2643. https://doi.org/10.1098/rspb.2010.0285 — verified
- [@taylor2012new] Taylor, A. H., Miller, R., & Gray, R. D. (2012). New Caledonian crows reason about hidden causal agents. *PNAS*, 109(40), 16389–16391. https://doi.org/10.1073/pnas.1208724109 — verified
- [@tebbich2007nontoolusing] Tebbich, S., Seed, A. M., Emery, N. J., & Clayton, N. S. (2007). Non-tool-using rooks, *Corvus frugilegus*, solve the trap-tube problem. *Animal Cognition*, 10(2), 225–231. https://doi.org/10.1007/s10071-006-0061-4 — verified
- [@trott2023large] Trott, S., Jones, C. R., Chang, T. H., Michaelov, J. A., & Bergen, B. K. (2023). Do large language models know what humans know? *Cognitive Science*, 47(7), e13309. https://doi.org/10.1111/cogs.13309 — verified
- [@ullman2023large] Ullman, T. D. (2023). Large language models fail on trivial alterations to theory-of-mind tasks. arXiv:2302.08399. https://doi.org/10.48550/arXiv.2302.08399 — verified; preprint
- [@vanduijn2023theory] van Duijn, M. J., van Dijk, B., Kouwenhoven, T., de Valk, W., Spruit, M. R., & van der Putten, P. (2023). Theory of mind in large language models: Examining performance of 11 state-of-the-art models vs. children aged 7-10 on advanced tests. *Proceedings of CoNLL 2023*, 389–402. https://doi.org/10.18653/v1/2023.conll-1.25 — verified
- [@vanhoeck2013counterfactual] Van Hoeck, N., Ma, N., Ampe, L., Baetens, K., Vandekerckhove, M., & Van Overwalle, F. (2013). Counterfactual thinking: An fMRI study on changing the past for a better future. *Social Cognitive and Affective Neuroscience*, 8(5), 556–564. https://doi.org/10.1093/scan/nss031 — verified (online 2012)
- [@vanhoeck2015cognitive] Van Hoeck, N., Watson, P. D., & Barbey, A. K. (2015). Cognitive neuroscience of human counterfactual reasoning. *Frontiers in Human Neuroscience*, 9, 420. https://doi.org/10.3389/fnhum.2015.00420 — verified
- [@visalberghi1994lack] Visalberghi, E., & Limongelli, L. (1994). Lack of comprehension of cause-effect relations in tool-using capuchin monkeys (*Cebus apella*). *Journal of Comparative Psychology*, 108(1), 15–22. https://doi.org/10.1037/0735-7036.108.1.15 — verified
- [@waldmann2005seeing] Waldmann, M. R., & Hagmayer, Y. (2005). Seeing versus doing: Two modes of accessing causal knowledge. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 31(2), 216–227. https://doi.org/10.1037/0278-7393.31.2.216 — verified
- [@waldmann2012rats] Waldmann, M. R., Schmid, M., Wong, J., & Blaisdell, A. P. (2012). Rats distinguish between absence of events and lack of evidence in contingency learning. *Animal Cognition*, 15(5), 979–990. https://doi.org/10.1007/s10071-012-0524-8 — verified
- [@weir2002shaping] Weir, A. A. S., Chappell, J., & Kacelnik, A. (2002). Shaping of hooks in New Caledonian crows. *Science*, 297(5583), 981. https://doi.org/10.1126/science.1073433 — verified
- [@wilson2023recursive] Wilson, R., Hruby, A., Perez-Zapata, D., van der Kleij, S. W., & Apperly, I. A. (2023). Is recursive "mindreading" really an exception to limitations on recursive thinking? *Journal of Experimental Psychology: General*, 152(5), 1454–1468. https://doi.org/10.1037/xge0001322 — verified
- [@wimpenny2009cognitive] Wimpenny, J. H., Weir, A. A. S., Clayton, L., Rutz, C., & Kacelnik, A. (2009). Cognitive processes associated with sequential tool use in New Caledonian crows. *PLoS ONE*, 4(8), e6471. https://doi.org/10.1371/journal.pone.0006471 — verified
- [@wu2023hitom] Wu, Y., He, Y., Jia, Y., Mihalcea, R., Chen, Y., & Deng, N. (2023). Hi-ToM: A benchmark for evaluating higher-order theory of mind reasoning in large language models. *Findings of EMNLP 2023*, 10691–10706. https://doi.org/10.18653/v1/2023.findings-emnlp.717 — verified
- [@wu2024reasoning] Wu, Z., Qiu, L., Ross, A., Akyürek, E., Chen, B., Wang, B., Kim, N., Andreas, J., & Kim, Y. (2024). Reasoning or reciting? Exploring the capabilities and limitations of language models through counterfactual tasks. *Proceedings of NAACL 2024 (Long Papers)*, 1819–1862. https://doi.org/10.18653/v1/2024.naacl-long.102 — verified
- [@yu2023ifqa] Yu, W., Jiang, M., Clark, P., & Sabharwal, A. (2023). IfQA: A dataset for open-domain question answering under counterfactual presuppositions. *Proceedings of EMNLP 2023*, 8276–8288. https://doi.org/10.18653/v1/2023.emnlp-main.515 — verified
- [@zecevic2023causal] Zečević, M., Willig, M., Dhami, D. S., & Kersting, K. (2023). Causal parrots: Large language models may talk causality but are not causal. *Transactions on Machine Learning Research*. arXiv:2308.13067. https://arxiv.org/abs/2308.13067 — verified (TMLR, 2023; https://openreview.net/forum?id=tv46tCzs83)
- [@zhu2024language] Zhu, W., Zhang, Z., & Wang, Y. (2024). Language models represent beliefs of self and others. *ICML 2024*. arXiv:2402.18496. https://arxiv.org/abs/2402.18496 — verified

### Seed-list corrections

- Street et al.: the journal version is *Frontiers in Human Neuroscience* 19:1633272
  (2026; DOI with 2025 volume prefix), with ten authors including Agüera y Arcas and
  Dunbar; the 2024 arXiv preprint (2405.18870) is the source of the per-order
  percentages reported here.
- Kıcıman et al.: published in *TMLR* (2024); the 2023 date is the arXiv preprint.
- "Van Hoeck et al. 2015, SCAN" conflates two works: Van Hoeck et al. 2013, *SCAN*
  8(5):556–564 (online 2012), and Van Hoeck, Watson & Barbey 2015, *Frontiers in Human
  Neuroscience* 9:420. Both are cited.
- Taylor et al.'s trap-tube study is *Proc. R. Soc. B* 276:247–254 (2009; online 2008).
- Ghirlanda & Lind is *Animal Behaviour* 123:239–247 (2017; online 2016).
- Penn & Povinelli's comparative review is *Annual Review of Psychology* 58 (2007;
  online 2006).
- Ullman 2023 remains an arXiv preprint; no peer-reviewed version was found.
- All other seeds were confirmed as stated (Kosinski 2024; Strachan et al. 2024;
  Shapira et al. 2024; Sap et al. 2022; Gandhi et al. 2023; Kim et al. 2023; Trott et
  al. 2023; Prakash et al. 2026; CLadder; Corr2Cause; Causal parrots; Binz & Schulz
  2023; Li, Yu & Ettinger 2023; CRASS; Blaisdell et al. 2006; Leising et al. 2008;
  Dwyer et al. 2009; Povinelli 2000; Gruber et al. 2019; Jelbert et al. 2014; Hayden et
  al. 2009; Abe & Lee 2011; Steiner & Redish 2014; Camille et al. 2004; Kulakova et al.
  2013; Nieuwland & Martin 2012). No seed was dropped. Engelmann et al. 2021 (*Current
  Biology*, chimpanzees and alternative possibilities) was considered but could not be
  verified in this pass and is not cited.
