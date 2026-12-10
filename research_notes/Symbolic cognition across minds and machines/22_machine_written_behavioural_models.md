---
id: "22"
slug: machine_written_behavioural_models
title: "Accuracy of machine-written behavioural models of systems, and detection of their errors without a reference"
cluster: E
status: verified
created: 2026-12-10
method: LLM-assisted literature search; see workflows/
tools: [web search, alphaXiv, arXiv API, Crossref, OpenAlex]
queries:
  - "Large language models as planning domain generators"
  - "generating consistent PDDL domains with large language models"
  - "leveraging environment interaction for automated PDDL translation"
  - "planning in the dark LLM-symbolic planning pipeline without experts"
  - "on the limit of language models as planning formalizers"
  - "Text2World symbolic world model generation benchmark"
  - "can language models serve as text-based world simulators"
  - "code world models Monte Carlo tree search; WorldCoder"
  - "LLM-SR; LLM-SRBench scientific equation discovery memorization"
  - "evaluating LLM-generated PDDL domain without ground truth (2025-2026)"
  - "repairing LLM-generated specifications deterministic diagnosis"
  - "inaccurate descriptions LLM-generated code comments test execution"
  - "bugs introduced by LLMs translating code"
  - "SelfCheckGPT; semantic entropy; self-consistency; LM vs LM cross examination; chain-of-verification"
  - "LLMs cannot find reasoning errors; when can LLMs correct their own mistakes"
  - "autoformalization symbolic equivalence semantic consistency; nl2spec"
  - "consistency-based hallucination detection limits; correlated errors LLMs; great models think alike"
  - "calibrated language models must hallucinate; hallucination is inevitable"
  - "truth maintenance system Doyle; assumption-based TMS de Kleer; why and where provenance; provenance semirings"
  - "knowledge conflicts parametric vs contextual; ClashEval; context-faithful prompting; context-aware decoding"
  - "verifiability generative search engines; ALCE citations; attribution AIS; RAGTruth; FActScore"
  - "spotlighting indirect prompt injection provenance"
  - "provenance-aware memory invalidation LLM agents"
related_topics: ["09", "11", "20", "23", "24", "25", "26"]
---

# Accuracy of machine-written behavioural models of systems, and detection of their errors without a reference

## Scope

This note asks how often language models are wrong when they write a formal or
semi-formal description of how a system behaves (planning domain models in PDDL, state
transition rules, executable simulators, equations, temporal-logic or logical
specifications, and behavioural statements about source code), which kinds of error
occur, and which methods find those errors when no reference model written by a person
is available. It also covers how systems keep facts of different provenance apart
(measured data, supplied documents, the model's own knowledge) and whether marking
provenance changes outcomes.

It extends note 11, which already records PlanBench, LLM-Modulo, the VAL back-prompting
results, Guan et al.'s LLM-built PDDL models (59 annotated errors in 41 actions),
Planetarium's problem-file result (GPT-4o: 94.4% solvable, 24.8% semantically correct),
Logic-LM, LINC, SatLM, Thought of Search and the self-critique failures
[@guan2023leveraging; @zuo2025planetarium; @stechly2025self; @kambhampati2024position].
Those findings are cited, not repeated. Note 11's open question on what fraction of
errors in LLM-written domain models are semantic and invisible to validators is the
main target of KQ1 and KQ3 here. The software-testing side (test oracles, Daikon-style
invariant mining, nl2postcond, Clover, the specification-intent gap) belongs to note 23;
this note cites it only where a behavioural model, not a test, is the output. Problem
formulation is note 24; formalisation of philosophical claims is note 26.

Per the run rules, machine systems are described only by what they did and how it was
measured. No claim is made about how any model works internally. Several 2025-2026 items
are preprints; the version read is dated in Sources.

## Key findings

### KQ1. Error rates and error types when a language model writes a domain model, simulator or specification, measured against expert or equivalence ground truth

#### Takeaway
Wherever an equivalence check or expert reference exists, the same pattern recurs: the
large majority of machine-written models parse and many run, but a much smaller fraction
behave like the intended system. Plan-set equivalence for single PDDL actions was about
25% for the best 2024 open model; component F1 for preconditions and effects stayed below
60% for the best 2025 reasoning model on 101 domains; a GPT-4 text-world simulator was
right on about 60% of non-trivial transitions, which its authors project would fall below
1% over ten steps if errors compounded (a calculation, not a measured multi-step run)
[corrected by verifier]; and
executable multi-agent world models matched the authored structure in about one case in
five. The dominant errors are semantic (missing or wrong preconditions and effects,
wrong initial or goal facts), and accuracy falls as descriptions become more natural and
as the number of steps grows. Results in the opposite direction exist: on templated
descriptions of familiar domains, the strongest models formalise complete PDDL well and
outperform direct planning, including on name-obfuscated domains.

#### Findings

1. **Action-level PDDL reconstruction with plan-set equivalence.** Oswald et al. asked
   seven models (StarCoder and the LLaMA-2 family, base and chat) to rewrite single
   actions of nine domains from natural-language descriptions and judged a rewritten
   action correct when the 100 lowest-cost plans of each domain version validated in the
   other ("heuristic domain equivalence", a necessary but not sufficient condition for
   equivalence). The best model (LLaMA-2-70B) produced heuristically equivalent domains
   in 24.84% of cases, although about 94% of its outputs passed syntax and semantic-type
   checks; most valid-but-wrong outputs made the test problems unsolvable. Base models beat
   their chat-tuned versions, and the authors call the overall level "moderate"
   (ICAPS 2024). [Marr:A] [Evidence:computational] [@oswald2024large]
2. **Syntactic distance is a poor proxy.** In the same study, action reconstruction
   error (symmetric difference of precondition and effect sets) correlated only loosely
   with equivalence: some low-distance outputs were inequivalent and some equivalent
   outputs differed textually. [Marr:A] [Evidence:computational] [@oswald2024large]
3. **Full-domain generation over 101 domains.** Text2World collected 264 PDDL domains
   and annotated 103 with natural-language descriptions that omit explicit
   preconditions and effects (two senior reviewers, Fleiss kappa 0.82; n-gram
   contamination check reported as low). Across 16 models, the best (DeepSeek-R1) stayed
   below 60% F1 on both preconditions and effects zero-shot. Executability rose with
   validator-driven correction (GPT-4o-mini 48.5% to 72.3% with three rounds) but
   component F1 rose much less. In the annotated error sample, "incomplete modelling"
   made up 58.24% of semantic errors (missing or wrong preconditions 29.67%, effects
   28.57%), redundant specification 17.58% and contradicting the description 14.29%.
   When descriptions stated preconditions and effects explicitly, scores improved
   consistently but modestly for most models (for example, GPT-4o precondition F1 49.3 to
   55.3 zero-shot), which the authors read as evidence that inferring action dynamics from
   abstract text is a weak point; component F1 stayed at or below about 65% even with
   concrete descriptions, so translation into PDDL was not error-free either (Findings of
   ACL 2025) [corrected by verifier]. The authors also report that LLM-based error detection agreed poorly with
   annotators (Cohen's kappa 0.10), which is why they moved to execution-based metrics.
   [Marr:A] [Evidence:computational] [@hu2025text2world]
4. **Complete PDDL from descriptions of graded naturalness.** Huang and Zhang had models
   write both domain and problem files for BlocksWorld, Logistics, Barman (100 problems
   each, three levels of naturalness) and Mystery BlocksWorld, then checked plans with VAL
   against the true model. Strong models formalised well on templated text (for example,
   GPT-4o 89% correct as formaliser against 29% as direct planner on heavily templated
   BlocksWorld, and 60% against 33% on natural BlocksWorld; 70% against 0% on Mystery
   BlocksWorld) [corrected by verifier]. Performance fell as descriptions became more
   natural; Llama-3.1 models up to 405B produced no solvable PDDL, while Gemma-2 models
   were poor on BlocksWorld and Logistics but near-perfect on heavily templated Mystery
   BlocksWorld [corrected by verifier]; and the remaining errors of strong models were semantic:
   wrong action effects, preconditions or parameters, and wrong initial or goal facts in
   the problem file. A reasoning model sometimes did better as a direct planner on the
   harder domains (ACL 2025). [Marr:A] [Evidence:computational] [@huang2025limit]
5. **Step-level simulation from rules.** On BYTESIZED32-State-Prediction (76,369 JSON
   state transitions from 31 of the 32 human-written BYTESIZED32 text games; balanced
   test subset of 2,954),
   GPT-4 predicted non-trivial ("dynamic") transitions correctly at best 59.9% of the
   time; action-driven changes reached 77.1% and environment-driven changes 49.7%; game
   progress 92.1%. Errors concentrated on properties needing arithmetic, common-sense and
   scientific knowledge. The authors calculate that if single-step errors compound,
   accuracy would fall below 1% after ten steps (0.599^10); this is a projection, not a
   measured multi-step result [corrected by verifier]. Four human annotators scored about 80% on a hard subset where GPT-4 scored
   50% (ACL 2024). [Marr:A] [Evidence:computational; behavioural] [@wang2024can]
6. **Executable but structurally different world models.** For 44 multi-agent scenarios
   formalised as partially observable stochastic games, 134 of 135 generated models in the
   reference-backed track passed a strict mechanical audit, but mean permutation-invariant
   structural F1 against the authored reference was 0.366 and only 28 of 134 matched it
   exactly. Naming the country in cultural scenarios changed the generated structure for
   most models while barely moving automated semantic scores (preprint, v1 2026-11-10).
   [Marr:A] [Evidence:computational] [@djaffal2026evaluating]
7. **Domain size and expert error counts.** Guan et al.'s expert-annotated errors were
   concentrated in the largest model (53 of 59 errors in the 22-action Household domain),
   the only direct evidence found that error counts grow with model size; it is a single
   generation per domain, not a scaling study. [Marr:A] [Evidence:computational]
   [@guan2023leveraging]
8. **Equations written with prior knowledge.** LLM-SR has a language model propose
   equation skeletons, which are fitted to data, and reported gains over symbolic
   regression baselines (ICLR 2025) [@shojaee2025llmsr]. LLM-SRBench then argued that
   standard equation benchmarks reward recall of textbook laws, built 239 problems that
   transform known laws into unfamiliar forms or are synthetic, and found the best
   system reached 31.5% symbolic accuracy (ICML 2025). [Marr:A] [Evidence:computational]
   [@shojaee2025llmsrbench]
9. **Formal statements in mathematics and temporal logic.** Codex translated 25.3% of
   sampled competition problems perfectly into Isabelle/HOL [@wu2022autoformalization].
   nl2spec maps natural-language requirements to LTL and reports that many first
   translations are wrong; its design response is to expose sub-formula-to-phrase
   alignments for users to edit (CAV 2023) [@cosler2023nl2spec]. Li et al. report a
   large gap between pass@1 and pass@k for autoformalised statements, so correct
   formalisations are often present among samples but not selected (NeurIPS 2024)
   [@li2024autoformalize]. [Marr:A] [Evidence:computational]
10. **Code world models with execution feedback.** When models write Python simulators
    and debug them against unit tests and recorded trajectories, accuracy rises: GIF-MCTS
    beat baselines on an 18-environment benchmark and the resulting code models supported
    planning (NeurIPS 2024) [@dainese2024generating]; WorldCoder built gridworld and
    task-planning models by writing code checked against its own interaction history
    (NeurIPS 2024) [@tang2024worldcoder]. These results depend on observed transitions,
    which act as the reference. [Marr:A] [Evidence:computational]
11. **Benchmark references can themselves be wrong.** A 2026 re-examination found two
    rendering defects in Planetarium that made 50% (3,086 instances) of its floor-tile
    split inconsistent with the reference formalisations, and released a corrected split
    (preprint, v1 2026-10-15). Ground truth in this literature is written by people and
    needs its own checks. [Marr:A] [Evidence:computational] [@vaccarino2026repairing]
12. **Planning claims of agent systems.** With tasks posed in natural language but
    grounded in a hidden PDDL model across five domains, four models, six prompting
    strategies and three agent architectures, the best configuration solved 78% of
    solvable tasks offline but 40% online, and unsolvable tasks were recognised in under
    10% of episodes; variation was larger across models than across prompting strategies
    (preprint, v1 2026-10-15). [Marr:A] [Evidence:computational]
    [@mirolopezfeliu2026testing]

#### Inferences
- Across studies, "parses" and "executes" overstate correctness by a large factor:
  94% valid against 25% equivalent [@oswald2024large]; 134/135 valid against 28/134
  exact [@djaffal2026evaluating]; Planetarium's 94.4% solvable against 24.8% correct for
  problem files (note 11). The gap is the class of errors a validator cannot see.
- The direction of the error is mostly omission (missing preconditions and effects,
  missing environment dynamics) rather than invention of spurious structure, on the two
  studies that counted error types [@hu2025text2world; @wang2024can].
- Evidence on task size is thin and indirect: projected compounding over steps
  [@wang2024can], concentration of errors in the largest hand-checked domain
  [@guan2023leveraging], and decline with naturalness [@huang2025limit]. No study varied
  domain size systematically while holding description style fixed.

#### Gaps
- No study found reports error rates for LLM-written domain models on genuinely novel
  domains with full equivalence checking (as opposed to plan-set heuristics or F1 against
  text). Text2World reports a low contamination estimate but uses public domains.
- Oswald et al.'s results are for 2023-era open models; the 2026 follow-up by the same
  group (feedback-guided search over model space) reports methods, but its abstract gives
  no comparable equivalence rate (workshop preprint) [@oswald2026model].

### KQ2. Behavioural descriptions extracted from supplied documents or code, compared with descriptions from the model's own knowledge

#### Takeaway
Supplying the governing text helps but does not remove errors. Given rules, GPT-4 simulated
transitions better than without them, and rules the model itself extracted from game code
worked about as well as rules written by people. Descriptions of supplied code are wrong
at substantial rates: about a fifth of GPT-4's Java comments contained demonstrably false
behavioural statements, and code translations were correct in 2.1% to 47.3% of cases
across models. On the knowledge side, closed-book generation is wrong more often than
grounded generation, but grounding introduces its own failure: models adopt wrong
supplied content, overriding a correct answer they would otherwise give, more than 60%
of the time in one benchmark.

#### Findings

13. **Rules versus no rules in simulation.** Removing the game rules from context lowered
    GPT-4's action-driven dynamic accuracy (full-state prediction) from 76.1% with
    LLM-generated rules and 77.1% with human-written rules to 70.8% [corrected by verifier];
    rules generated by an LLM from the game's source code performed comparably to
    human-written rules [@wang2024can]. This is the only within-study comparison found of
    the same behavioural task with supplied description, model-extracted description and
    no description. [Marr:A] [Evidence:computational]
14. **Behavioural claims in code comments.** Of 540 method-level Java comments generated
    by StarCoder, GPT-3 and GPT-4 and checked by hand against the code and the methods it
    calls (a second author labelled a subset; the first author's labels matched the
    discussed final labels in 87% of cases) [corrected by verifier], at least half of
    StarCoder's, a third of GPT-3's and a fifth of GPT-4's contained statements that
    contradicted the method's intent or misdescribed its behaviour. Nine existing
    code-comment consistency detectors showed no statistically significant relationship
    with accuracy on 141 unambiguously labelled GPT-3 comments (preprint, 2024).
    [Marr:A] [Evidence:computational] [@kang2024identifying]
15. **Behaviour preserved across translation.** Across 1,700 code samples and five
    languages, LLM translations that preserved behaviour (by tests) ranged from 2.1% to
    47.3%; manual analysis found 15 bug categories (ICSE 2024). [Marr:A]
    [Evidence:computational] [@pan2024lost]
16. **Formal specifications from code and intent.** Note 23 records the software
    evidence: nl2postcond postconditions are mostly correct by test-based metrics and
    caught 64 Defects4J bugs [@endres2024large]; user-intent formalisation in
    verification-aware languages can be judged only against intent, which needs people
    [@lahiri2024evaluating]; Clover's consistency checks among code, docstring and
    annotation reject adversarial mismatches [@sun2023clover]. Not repeated here.
    [Marr:A] [Evidence:computational]
17. **Closed-book factual precision.** FActScore splits long generations into atomic facts
    and checks each against a knowledge source; biographies written by ChatGPT from its
    own knowledge scored 58% (EMNLP 2023). [Marr:A] [Evidence:computational]
    [@min2023factscore]
18. **Grounded generation still errs.** RAGTruth annotated almost 18,000 responses from
    several LLMs given retrieved context at word level and found unsupported or
    contradictory claims across models and tasks (ACL 2024) [@niu2024ragtruth]. Human
    audit of four generative search engines found 51.5% of sentences fully supported by
    their citations and 74.5% of citations supporting their sentence (Findings of EMNLP
    2023) [@liu2023evaluating]. [Marr:A] [Evidence:computational]
19. **Conflicts between supplied and remembered facts.** When context contradicts
    memorised facts, earlier QA models over-relied on memory [@longpre2021entity]. Later
    LLMs were "highly receptive" to coherent counter-evidence yet showed confirmation bias
    when given mixed evidence (ICLR 2024) [@xie2024adaptive]. On 1,200 questions with
    perturbed retrieved content in six domains, six models adopted incorrect retrieved
    content over their own correct prior more than 60% of the time, less so as the
    perturbation became more blatant (NeurIPS 2024) [@wu2024clasheval]. Models weighed the
    relevance of a document heavily and largely ignored features people use to judge
    credibility, such as scientific references (ACL 2024) [@wan2024what]. [Marr:A]
    [Evidence:computational]

#### Inferences
- The question "document-grounded or self-knowledge?" has no single answer. Grounding
  lowers omission and invention when the source is right (finding 13), but makes the
  output inherit source errors and does not stop misdescription of the source itself
  (findings 14, 15, 18, 19).
- Model-extracted rules from code performing like human rules (finding 13) is evidence
  that extraction from code can be accurate enough for a downstream task; finding 14 is
  evidence that unaided descriptions of code are often wrong. They differ in task
  (rules for a simulator versus free-text comments) and in checking method.

#### Gaps
- No controlled study was found that gives the same behavioural-model task three ways
  (from measured traces, from a supplied document, from model knowledge only) with
  equivalence-checked accuracy for each.
- Kang et al. is a preprint.

### KQ3. Detecting errors without a reference: measured hit and false-alarm rates

#### Takeaway
Reference-free detectors work best where they turn a semantic question into a check
against something that is not the generator's own opinion: execution against observations,
solver-backed equivalence between samples, or tests derived from the description and run
on the code. Agreement across samples of one model detects confabulation-type errors with
useful accuracy (SelfCheckGPT: AUC-PR 93.4 for non-factual sentences against a 73.0
base rate) but by construction misses errors a model makes consistently, and these are a
large and model-dependent share (16% to 77% of hallucinations in one 2026 analysis).
Asking a model to find its own errors performs poorly in planning and reasoning; ungrounded
critique of specifications broke 11.8% of correct ones; and different models' errors are
correlated, which weakens cross-model disagreement as a check.

#### Findings

20. **Agreement across samples (positive).** SelfCheckGPT samples several passages and
    scores each sentence by its consistency with the samples. On 238 GPT-3 WikiBio
    passages (1,908 sentences: 39.9% major-inaccurate, 33.1% minor-inaccurate, 27.0%
    accurate), sentence-level AUC-PR for non-factual sentences was 93.42 (prompt variant)
    and 92.50 (NLI), against a random baseline of 72.96 and 83.21 for GPT-3's own token
    probabilities; for the harder major-inaccurate-only task, 53.19 against 29.72 random
    (EMNLP 2023). [Marr:A] [Evidence:computational] [@manakul2023selfcheckgpt]
21. **Agreement over meanings.** Semantic entropy clusters sampled answers by meaning and
    flags high-dispersion questions; the authors report detection of "confabulations"
    (arbitrary, sample-dependent errors) across datasets and models without task-specific
    data, and state that it does not address errors a model makes systematically (Nature
    2024). [Marr:A] [Evidence:computational] [@farquhar2024detecting]
22. **Agreement for selection, not detection.** Majority voting over sampled reasoning
    paths raised accuracy on arithmetic and commonsense benchmarks [@wang2023selfconsistency];
    LINC applies the same vote to formalisations [@olausson2023linc]. For autoformalised
    statements, choosing among k candidates by prover-checked logical equivalence plus
    back-translation similarity gave 0.22 to 1.35 times relative improvement on MATH and
    miniF2F [@li2024autoformalize]. [Marr:A] [Evidence:computational]
23. **Agreement cannot see consistent errors (negative).** Partitioning hallucinations
    by answer agreement across four models and three QA datasets, a 2026 study found a
    high-agreement regime that is harder for agreement-based detection (an apparent
    detectability gap of 0.35 to 0.46 AUC, which the authors treat as partly definitional
    because the regime-defining and gap-measuring statistics are strongly coupled; the
    asymmetry persisted under dispersion measures with regimes frozen), with that regime
    making up 16% to 77% of hallucinations depending on the model (preprint, workshop;
    v1 2026-09-25) [@darshan2026detectability] [corrected by verifier]. A second
    study concludes that detection techniques "detect consistency, not correctness"
    (EACL 2026, per arXiv v1 2026-01-31) [@ganesh2026rethinking]. [Marr:A]
    [Evidence:computational]
24. **Cross-examination and verification questions.** An examiner LM questioning the
    generating LM to expose inconsistencies outperformed baselines for factual claims on
    four benchmarks (EMNLP 2023) [@cohen2023lm]. Chain-of-Verification, where the model
    answers its own verification questions independently, reduced hallucinated list items
    and long-form errors (Findings of ACL 2024) [@dhuliawala2024chain]. Both were tested on
    world-knowledge facts, not on behavioural models. [Marr:A] [Evidence:computational]
25. **Self-critique (negative).** Note 11 records that GPT-4 acting as verifier rejected
    most correct answers in two of four reasoning and planning domains (false-negative
    rates of 95.8% in graph colouring and 97.1% in Mystery Blocksworld, against 20.7% and
    15.5% in Game of 24 and Blocksworld) and that self-critique lowered accuracy below
    standard prompting in three of the four domains, Blocksworld rising modestly
    [@stechly2025self] [corrected by verifier], and that intrinsic
    self-correction did not improve reasoning answers [@huang2024large]. Tyen et al.
    separate the two steps: models were poor at locating the first logical error in
    reasoning traces even in unambiguous cases but corrected well once given the location
    (Findings of ACL 2024) [@tyen2024llms]. A TACL survey concludes that no prior work
    shows successful self-correction with feedback from prompted LLMs alone, except in
    tasks suited to it, and that many positive reports used unfair evaluations
    [@kamoi2024when]. [Marr:A] [Evidence:computational; review]
26. **Ungrounded critique of specifications regresses them.** Across five benchmarks in
    SMT-LIB2, MiniZinc and PDDL, LLM-based diagnosis of runnable-but-wrong specifications
    turned 11.8% of initially correct specifications wrong; replacing it with
    deterministic, formalism-specific diagnosis and accepting a rewrite only when the
    diagnosed error weight strictly fell cut regressions to 1.3% and raised answer
    accuracy by 12.9 points over zero-shot formalisation and 8.7 over LLM-diagnostic
    repair (preprint, v1 2026-10-15). [Marr:A] [Evidence:computational]
    [@vaccarino2026repairing]
27. **Consistency checks inside generated domains.** Smirnov et al. check generated PDDL
    actions for internal consistency during generation; the authors state that the checks
    "can't guarantee absolute correctness" but reduce expected human correction
    (preprint) [@smirnov2024generating]. [Marr:A] [Evidence:computational]
28. **Execution against observations.** Refining LLM-written PDDL by an "exploration
    walk" metric computed from interaction with the environment, without human input,
    gave a 66% average task solve rate on 10 domains against 29% for GPT-4 planning with
    chain-of-thought (NeurIPS 2024) [@mahdavi2024leveraging]. This removes the human but
    not the reference: the environment's transition behaviour is the oracle. [Marr:A]
    [Evidence:computational]
29. **Generating many candidates and ranking without experts.** Huang, Lipovetzky and
    Cohn generate a library of candidate action schemas to cover alternative readings of
    ambiguous text, then filter and rank schemas and plans with a semantic validation
    module, and report better planning than direct LLM planning without an expert
    (AAAI 2025) [@huang2025planning]. NL2Plan reports that staged extraction beat direct
    generation with a validator on seven domains, five of them new (workshop preprint)
    [@gestrin2024nl2plan]. Neither reports equivalence-checked model accuracy. [Marr:A]
    [Evidence:computational]
30. **Testing a description by running it.** "Document testing" has an LLM write tests
    from a comment and runs them on the code; on 141 GPT-3 comments, test pass rates
    differed significantly between accurate and inaccurate comments (p = 0.002), and a
    correctness estimator built from pass and fail counts reached ROC-AUC of about 0.67
    for comments that misdescribe behaviour (other inaccuracy types excluded), where nine
    consistency baselines showed no significant relation (preprint) [corrected by verifier]
    [@kang2024identifying]. [Marr:A] [Evidence:computational]
31. **Disagreement between models is not independent evidence.** Across more than 350
    LLMs, models agreed on the same wrong answer 60% of the time when both erred on one
    leaderboard, and larger, more accurate models had more correlated errors (ICML 2025)
    [@kim2025correlated]. Error similarity also rises with capability and biases
    LLM-as-judge scores toward similar models (ICML 2025) [@goel2025great]. This repeats
    for language models Knight and Leveson's finding that independently written program
    versions fail together more often than independence predicts (note 23)
    [@knight1986experimental]. [Marr:A] [Evidence:computational]

#### Inferences
- Measured hit rates exist mainly for factual sentences (finding 20) and code comments
  (finding 30); no study was found reporting hit and false-alarm rates of reference-free
  detectors specifically for errors in LLM-written PDDL domains or simulators.
- The detectors with the best reported behaviour change the evidence source (environment
  transitions, a solver, the code itself) rather than asking the generator again. Where
  only the generator or similar models are consulted, errors that are consistent across
  samples or models pass (findings 23, 31).

#### Gaps
- False-alarm rates are rarely reported as such; AUC-PR and ROC-AUC are given instead,
  which hide the operating point.
- No head-to-head comparison of sample agreement, round-trip translation, cross-model
  disagreement and execution checks on the same set of machine-written behavioural
  models was found.

### KQ4. Keeping facts of different provenance apart and combining them

#### Takeaway
Classical AI and databases have mature, formally specified machinery: truth maintenance
systems record why each belief is held; the assumption-based TMS labels each datum with
the minimal assumption sets supporting it, so contexts can be compared without
recomputation; and database provenance distinguishes why-, where- and how-provenance with
an algebraic semantics. In language-model systems the evidence that marking provenance
changes outcomes is real but narrow: spotlighting input provenance cut indirect
prompt-injection success from above 50% to below 2%; framing context as a narrator's
statement raised faithfulness to context; and citation requirements are only partly met.
No study was found that marks provenance inside machine-written behavioural models and
measures the effect on model accuracy.

#### Findings

32. **Justification-based truth maintenance.** Doyle's TMS records for each belief the
    justifications that support it and revises beliefs when a supporting assumption is
    retracted (dependency-directed backtracking) (Artificial Intelligence, 1979).
    [Marr:A] [Evidence:formal] [@doyle1979truth]
33. **Assumption-based truth maintenance.** de Kleer's ATMS labels each datum with the
    minimal consistent sets of assumptions from which it follows and records nogoods
    (inconsistent assumption sets), so that many alternative contexts can be held and
    compared at once (Artificial Intelligence, 1986). This is the classical device for
    keeping measured facts, documented facts and conjectures in separate assumption
    sets while still deriving their joint consequences. [Marr:A] [Evidence:formal]
    [@dekleer1986assumption]
34. **Database provenance.** Buneman, Khanna and Tan distinguish why-provenance (which
    source tuples justify an output) from where-provenance (where a value was copied
    from) (ICDT 2001) [@buneman2001why]; provenance semirings give a single algebraic
    annotation framework covering these and others (PODS 2007) [@green2007provenance].
    [Marr:C] [Evidence:formal]
35. **Marking provenance in LLM input (positive).** Spotlighting transforms untrusted
    input (delimiting, datamarking or encoding) to give "a reliable and continuous signal
    of its provenance"; with GPT-family models, indirect prompt-injection success fell from
    above 50% to below 2% with little task cost (preprint) [@hines2024defending].
    Reframing context as a narrator's statement ("opinion-based prompts") raised
    faithfulness to supplied context under knowledge conflict (Findings of EMNLP 2023)
    [@zhou2023context]. A decoding method contrasting outputs with and without context
    improved faithfulness to context and helped override conflicting prior knowledge
    (NAACL 2024) [@shi2024trusting]. [Marr:A] [Evidence:computational]
36. **Citation as provenance (mixed).** ALCE built automatic metrics for citation quality
    and found considerable room for improvement in the best systems (EMNLP 2023)
    [@gao2023enabling]; the AIS framework defines when a statement is attributable to a
    source (Computational Linguistics 2023) [@rashkin2023measuring]; and audited systems
    cited unsupported sentences often (finding 18) [@liu2023evaluating]. [Marr:A]
    [Evidence:computational]
37. **Provenance graphs for agent memory.** PACMI stores memories and new evidence in a
    provenance graph with typed dependency edges and propagates validity changes in the
    manner of a TMS; on its own 100-case benchmark it reached the highest final-answer
    accuracy, but removing cascading propagation raised errors from 3 to 11 without
    reaching significance (preprint, v1 2026-10-05). [Marr:A] [Evidence:computational]
    [@wang2026pacmi]
38. **Human source monitoring.** In people, attributing a memory to its source is a
    separate judgement from remembering its content, made at retrieval from qualitative
    features and prone to systematic misattribution (Psychological Bulletin 1993). This is
    the human counterpart of the provenance problem; cross-reference note 15 for
    language and thought. [Marr:A] [Evidence:review] [@johnson1993source]

#### Inferences
- The classical systems keep provenance outside the content, as labels attached and
  propagated by rule. The LLM-side interventions in finding 35 mark provenance in the
  input text and then rely on the model to respect it; their measured effects concern
  instruction-following and faithfulness, not the correctness of a behavioural model.
- No combination of an ATMS-style label store with machine-written domain models was
  found in the peer-reviewed literature.

#### Gaps
- No experiment was found that writes the same behavioural model with and without
  per-clause provenance labels (measured, documented, model-supplied) and compares
  equivalence-checked accuracy or the speed of expert review.

### KQ5. Is an expert in the loop necessary, and how strong is the evidence?

#### Takeaway
The evidence is strong that correctness relative to intent cannot be certified without
some reference outside the generator: an environment that can be executed, a trusted
reference model, a solver over a trusted specification, or a person who knows the intent.
It is not evidence that the reference must be a human expert. Expert-free pipelines that
use environment interaction or solver checks report large gains, but each replaces the
expert with another reference, and none has shown equivalence-checked correctness on
novel domains. Formal impossibility results bound what a generator alone can achieve;
they are disputed in how much they say about practice.

#### Findings

39. **Formal limits.** By Rice's theorem, no algorithm decides non-trivial semantic
    properties of arbitrary programs (note 23) [@rice1953classes]. For generators, Xu,
    Jain and Kankanhalli argue from learning theory that a computable LLM cannot learn
    all computable ground-truth functions and so will err on some inputs (preprint)
    [@xu2024hallucination]; Kalai and Vempala prove that a generator meeting a calibration
    condition must produce false "arbitrary facts" at a rate close to the fraction of
    facts seen exactly once in training (STOC 2024) [@kalai2024calibrated]. [Marr:C]
    [Evidence:formal]
40. **Counter-argument to the formal limits.** Suzuki et al. argue that diagonal and
    computability arguments do not explain practical failures and prove that errors can
    be made negligible in probability given sufficient training data quality and quantity
    (preprint, v3 2026-05-15). [Marr:C] [Evidence:formal] [@suzuki2025hallucinations]
41. **Architectural argument.** The LLM-Modulo position states that soundness comes from
    the hard critics and that experts build the models critics use, but should not be in
    the inner loop [@kambhampati2024position] (note 11). Guan et al. needed PDDL experts to
    find the 59 errors in GPT-4's models [@guan2023leveraging]. [Marr:A]
    [Evidence:theoretical; computational]
42. **Expert-free results.** Environment feedback [@mahdavi2024leveraging], candidate
    libraries with semantic ranking [@huang2025planning], AutoToS unit tests
    [@cao2026automating] (note 11) and deterministic diagnosis
    [@vaccarino2026repairing] all report gains without an expert. Each uses a reference
    other than the generator (environment, sound validator, test generator, formal
    diagnosis rules). [Marr:A] [Evidence:computational]
43. **Ambiguity of intent.** Huang, Lipovetzky and Cohn's motivation is that a single
    expert's reading of an ambiguous description may not match the user's intent
    [@huang2025planning]; Djaffal et al. argue that open-ended multi-agent situations
    may admit several plausible formalisations with no unique ground-truth model, and
    attribute the larger variation across games than across models to this
    (an interpretation, not a tested result) [corrected by verifier] [@djaffal2026evaluating]. Where intent is
    under-determined, no reference-free check can choose, and the expert is replaced by
    the user, not removed. [Marr:C] [Evidence:theoretical]

#### Inferences
- The strongest supported claim is "a reference outside the generator is necessary", not
  "an expert is necessary". Whether environment interaction can replace the expert
  depends on whether the environment exists and can be run, which is not the case when a
  model of a system is wanted before the system is built.
- The formal results are about generators in isolation and do not bound pipelines that
  include sound external checks.

#### Gaps
- No study measured expert effort with and without automated pre-checking on the same
  machine-written models.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| oswald2024large | Action-level NL-to-PDDL reconstruction, plan-set equivalence | 7 open LLMs, 9 domains | Description class (base, flipped, random); model size; base vs chat | Best 24.84% heuristically equivalent; about 94% valid syntax and types | Validity of form greatly exceeds correctness of behaviour | A | single study |
| hu2025text2world | Full-domain NL-to-PDDL benchmark, component F1 | 16 LLMs and reasoning models, 101 test domains | Abstract vs concrete descriptions; correction rounds | Best <60% F1 on preconditions and effects; 58% of semantic errors are incomplete modelling | Errors are mainly omitted dynamics | A | single study |
| huang2025limit | Complete domain and problem files from text of graded naturalness | 10+ LLMs; 4 domains, 100 problems each | Naturalness level; obfuscation; formaliser vs planner | Formaliser beats planner for strong models; falls with naturalness | Name-obfuscation robustness of formalising | A | single study |
| wang2024can | LLM as text-world transition function | GPT-4, GPT-3.5; 4 human annotators | Rules supplied, LLM-extracted, absent; full vs diff output | 59.9% dynamic transitions; <1% after 10 steps projected (not measured); humans 80% vs 50% | Step-level behavioural rules are unreliable without external execution | A | single study |
| djaffal2026evaluating | NL to stochastic-game world models | 5 LLMs, 44 scenarios, 410 generations | Reference-backed, situational, cultural tracks | 134/135 valid, 28/134 exact, F1 0.366 | Executability insufficient for structural fidelity | A | single study (preprint) |
| kang2024identifying | Accuracy of generated code comments; document testing | 540 comments from 3 LLMs (Java) | Detector type | GPT-4 about 1/5 inaccurate; consistency detectors n.s.; document testing AUC 0.67 | Description of supplied code is error-prone; execution-based check helps | A | single study (preprint) |
| manakul2023selfcheckgpt | Sample-agreement hallucination detection | GPT-3 WikiBio, 1,908 sentences | Agreement measure | AUC-PR 93.4 vs 73.0 random (non-factual) | Agreement detects inconsistent errors | A | replicated (widely re-used as baseline) |
| darshan2026detectability | Partition of hallucinations by agreement | 4 models, 3 QA datasets | Agreement regime | 16-77% of hallucinations in the high-agreement regime | Consistent errors evade agreement checks | A | single study (preprint) |
| vaccarino2026repairing | Repair of runnable-but-wrong specifications | 5 benchmarks (SMT-LIB2, MiniZinc, PDDL) | LLM vs deterministic diagnosis | Regressions 11.8% vs 1.3%; +12.9 points | Formal diagnosis outperforms ungrounded critique | A | single study (preprint) |
| kim2025correlated | Error correlation across models | >350 LLMs | Architecture, provider, accuracy | 60% agreement when both wrong; correlation rises with accuracy | Cross-model disagreement is weak independent evidence | A | single study |
| dekleer1986assumption | Assumption-based truth maintenance | Formal system | n/a | Label = minimal assumption sets; nogoods | Provenance kept as symbolic labels outside content | A | established (textbook) |

## Challenges and responses

- **Challenge: strong models formalise well.** On templated BlocksWorld and Mystery
  BlocksWorld, GPT-4o as formaliser reached 89% and 70% correct, and reasoning models
  led Text2World [@huang2025limit; @hu2025text2world]. *Response in the literature:*
  the same papers show the decline with naturalness and the sub-60% F1 on abstract
  descriptions, and equivalence-based studies show a large gap between validity and
  correctness [@oswald2024large; @djaffal2026evaluating]. Both results stand; they
  measure different conditions.
- **Challenge: expert-free pipelines work.** Environment-feedback and candidate-ranking
  pipelines report large gains with no human in the loop
  [@mahdavi2024leveraging; @huang2025planning; @gestrin2024nl2plan]. *Response:* each uses
  an external reference (environment, validator, tests), and none reports
  equivalence-checked model accuracy; the LLM-Modulo position already places experts in
  model construction rather than in the loop [@kambhampati2024position].
- **Challenge: the formal inevitability results are uninformative about practice**
  [@suzuki2025hallucinations]. *Response:* the necessity claim in KQ5 does not rest on
  them; it rests on the measured gaps and on Rice-type limits for semantic checking of a
  candidate against intent (note 23). No direct reply from the inevitability authors to
  Suzuki et al. was found.
- **Challenge: self-evaluation can help.** Cross-examination and chain-of-verification
  reduced factual errors [@cohen2023lm; @dhuliawala2024chain]. *Response:* those gains
  are on world-knowledge facts; on planning and logical tasks, verification by the model
  itself failed [@stechly2025self; @tyen2024llms], and surveys find positive results
  often rest on unfair evaluation [@kamoi2024when].

## Internal debates

- **Where the reference comes from.** One position holds that soundness must come from
  sound external critics and expert-built models [@kambhampati2024position]; another
  holds that interaction with the environment or ensembles of interpretations can replace
  the expert [@mahdavi2024leveraging; @huang2025planning]. The disagreement is over
  whether an executable environment counts as an expert surrogate.
- **Agreement as evidence.** Proponents of sample agreement treat dispersion as a sign of
  error [@manakul2023selfcheckgpt; @farquhar2024detecting]; critics show agreement
  measures consistency, not correctness [@ganesh2026rethinking; @darshan2026detectability].
- **Theory of inevitability.** Learning-theoretic and calibration arguments that errors
  cannot be eliminated [@xu2024hallucination; @kalai2024calibrated] against the argument
  that such results do not bear on practical error rates [@suzuki2025hallucinations].

## Open questions

- For LLM-written PDDL domains of novel systems, what fraction of errors survive parsing,
  validation and plan-set heuristics but are revealed by full equivalence checking? A
  benchmark of procedurally generated domains with exact equivalence checks would answer
  it (note 11's open question).
- Does sample agreement or cross-model disagreement detect errors in machine-written
  domain models at a useful operating point? Hit and false-alarm rates on a labelled set
  of generated domains would settle it.
- Does attaching per-clause provenance labels (measured, documented, model-supplied) to a
  generated model change its equivalence-checked accuracy or the time an expert needs to
  find its errors? A randomised comparison with expert reviewers would test it.
- How does error rate scale with the number of actions and predicates when description
  style is held fixed? A dose-response study over generated domains of controlled size
  would answer it.

## What would settle it

- An equivalence-checked benchmark of LLM-written domain models and simulators for
  systems created after the models' training cut-off, with error types annotated, run
  across sizes and description styles. Low error rates there would weaken the KQ1
  conclusion; persistent semantic error rates would strengthen it.
- A head-to-head study of reference-free detectors (sample agreement, round-trip
  translation, cross-model disagreement, solver equivalence across samples, execution
  against recorded traces) on the same labelled set of generated behavioural models,
  reporting hits and false alarms at fixed thresholds.
- A demonstration that an expert-free pipeline whose only reference is a natural-language
  description reaches expert-level equivalence on novel systems would refute the
  necessity claim of KQ5 as stated; failure of all such pipelines while environment-backed
  ones succeed would confirm that the external reference, not the expert as such, is the
  necessary element.
- A controlled experiment marking provenance inside generated models, measuring accuracy
  and review effort, would answer KQ4's open question in either direction.

## Sources

- [@buneman2001why] Buneman, P., Khanna, S., & Tan, W.-C. (2001). Why and where: a characterization of data provenance. In *Database Theory: ICDT 2001*, LNCS 1973, 316-330. Springer. doi:10.1007/3-540-44503-x_20. verified
- [@cao2026automating] Reused key from note 11 (AutoToS). Cao, D., Katz, M., Kokel, H., Srinivas, K., & Sohrabi, S. (2026). Automating Thought of Search: a journey towards soundness and completeness. *Proceedings of ICAPS 2026*, 36(1), 591-600. doi:10.1609/icaps.v36i1.42877. verified (references.bib)
- [@cohen2023lm] Cohen, R., Hamri, M., Geva, M., & Globerson, A. (2023). LM vs LM: detecting factual errors via cross examination. In *Proceedings of EMNLP 2023*, 12621-12640. doi:10.18653/v1/2023.emnlp-main.778. verified
- [@cosler2023nl2spec] Cosler, M., Hahn, C., Mendoza, D., Schmitt, F., & Trippel, C. (2023). nl2spec: interactively translating unstructured natural language to temporal logics with large language models. In *Computer Aided Verification (CAV 2023)*, LNCS 13965, 383-396. Springer. doi:10.1007/978-3-031-37703-7_18. verified
- [@dainese2024generating] Dainese, N., Merler, M., Alakuijala, M., & Marttinen, P. (2024). Generating code world models with large language models guided by Monte Carlo tree search. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 60429-60474. doi:10.52202/079017-1933. arXiv:2405.15383. corrected
- [@darshan2026detectability] Darshan, P., A, P., Karthick T, S., Moharir, M., & Yamshchikov, I. P. (2026). The detectability gap: hidden heterogeneity in hallucination detection across language models. arXiv:2609.35860 (v1 2026-09-25; GlobalSouthAI workshop at NeurIPS 2026). Preprint. verified
- [@dekleer1986assumption] de Kleer, J. (1986). An assumption-based TMS. *Artificial Intelligence*, 28(2), 127-162. doi:10.1016/0004-3702(86)90080-9. verified
- [@dhuliawala2024chain] Dhuliawala, S., Komeili, M., Xu, J., Raileanu, R., Li, X., Celikyilmaz, A., & Weston, J. (2024). Chain-of-verification reduces hallucination in large language models. In *Findings of ACL 2024*, 3563-3578. doi:10.18653/v1/2024.findings-acl.212. verified
- [@djaffal2026evaluating] Djaffal, S., Jamal, A., Madhugiri Devaraja, G., Pal, A., & Heitzig, J. (2026). Evaluating LLM-generated world models for neuro-symbolic reasoning. arXiv:2611.14419 (v1 2026-11-10). Preprint. verified
- [@doyle1979truth] Doyle, J. (1979). A truth maintenance system. *Artificial Intelligence*, 12(3), 231-272. doi:10.1016/0004-3702(79)90008-0. verified
- [@endres2024large] Reused key from note 23 (nl2postcond, FSE 2024). Endres, M., Fakhoury, S., Chakraborty, S., & Lahiri, S. K. (2024). *Proceedings of the ACM on Software Engineering*, 1(FSE), 1889-1912. doi:10.1145/3660791. verified
- [@farquhar2024detecting] Farquhar, S., Kossen, J., Kuhn, L., & Gal, Y. (2024). Detecting hallucinations in large language models using semantic entropy. *Nature*, 630(8017), 625-630. doi:10.1038/s41586-024-07421-0. verified
- [@ganesh2026rethinking] Ganesh, P., Shokri, R., & Farnadi, G. (2026). Rethinking hallucinations: correctness, consistency, and prompt multiplicity. arXiv:2602.00723 (v1 2026-01-31; to appear at EACL 2026 per arXiv comment). verified
- [@gao2023enabling] Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling large language models to generate text with citations. In *Proceedings of EMNLP 2023*, 6465-6488. doi:10.18653/v1/2023.emnlp-main.398. arXiv:2305.14627. corrected
- [@gestrin2024nl2plan] Gestrin, E., Kuhlmann, M., & Seipp, J. (2024). NL2Plan: robust LLM-driven planning from minimal text descriptions. arXiv:2405.04215 (v2 2025-10-01); ICAPS 2024 Workshop on Human-Aware and Explainable Planning. Preprint / workshop paper. verified
- [@goel2025great] Goel, S., Struber, J., Auzina, I. A., Chandra, K. K., Kumaraguru, P., Kiela, D., Prabhu, A., Bethge, M., & Geiping, J. (2025). Great models think alike and this undermines AI oversight. In *ICML 2025*. arXiv:2502.04313. verified
- [@green2007provenance] Green, T. J., Karvounarakis, G., & Tannen, V. (2007). Provenance semirings. In *Proceedings of PODS 2007*, 31-40. doi:10.1145/1265530.1265535. verified
- [@guan2023leveraging] Reused key (NeurIPS 2023, 79081-79094, doi:10.52202/075280-3459). verified
- [@hines2024defending] Hines, K., Lopez, G., Hall, M., Zarfati, F., Zunger, Y., & Kiciman, E. (2024). Defending against indirect prompt injection attacks with spotlighting. arXiv:2403.14720 (v1 2024-03-20). Preprint. verified
- [@hu2025text2world] Hu, M., Chen, T., Zou, Y., Lei, Y., Chen, Q., Li, M., Mu, Y., Zhang, H., Shao, W., & Luo, P. (2025). Text2World: benchmarking large language models for symbolic world model generation. In *Findings of ACL 2025*, 26043-26066. doi:10.18653/v1/2025.findings-acl.1337. verified
- [@huang2024large] Reused key (ICLR 2024). verified (references.bib)
- [@huang2025limit] Huang, C., & Zhang, L. (2025). On the limit of language models as planning formalizers. In *Proceedings of the 63rd Annual Meeting of the ACL (Volume 1: Long Papers)*, 4880-4904. doi:10.18653/v1/2025.acl-long.242. arXiv:2412.09879 (v4 2025-05-31). corrected
- [@huang2025planning] Huang, S., Lipovetzky, N., & Cohn, T. (2025). Planning in the dark: LLM-symbolic planning pipeline without experts. *Proceedings of the AAAI Conference on Artificial Intelligence*, 39(25), 26542-26550. doi:10.1609/aaai.v39i25.34855. verified
- [@johnson1993source] Johnson, M. K., Hashtroudi, S., & Lindsay, D. S. (1993). Source monitoring. *Psychological Bulletin*, 114(1), 3-28. doi:10.1037/0033-2909.114.1.3. verified
- [@kalai2024calibrated] Kalai, A. T., & Vempala, S. S. (2024). Calibrated language models must hallucinate. In *Proceedings of STOC 2024*, 160-171. doi:10.1145/3618260.3649777. verified
- [@kambhampati2024position] Reused key. Kambhampati, S., Valmeekam, K., Guan, L., Verma, M., Stechly, K., Bhambri, S., Saldyt, L. P., & Murthy, A. B. (2024). Position: LLMs can't plan, but can help planning in LLM-Modulo frameworks. *Proceedings of ICML 2024*, PMLR 235, 22895-22907. verified (references.bib)
- [@kamoi2024when] Kamoi, R., Zhang, Y., Zhang, N., Han, J., & Zhang, R. (2024). When can LLMs actually correct their own mistakes? A critical survey of self-correction of LLMs. *Transactions of the ACL*, 12, 1417-1440. doi:10.1162/tacl_a_00713. verified
- [@kang2024identifying] Kang, S., Milliken, L., & Yoo, S. (2024). Identifying inaccurate descriptions in LLM-generated code comments via test execution. arXiv:2406.14836 (v1 2024-06-21). Preprint. verified
- [@kim2025correlated] Kim, E., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. In *ICML 2025*. arXiv:2506.07962. verified
- [@knight1986experimental] Reused key from note 23. Knight, J. C., & Leveson, N. G. (1986). An experimental evaluation of the assumption of independence in multiversion programming. *IEEE Transactions on Software Engineering*, SE-12(1), 96-109. doi:10.1109/TSE.1986.6312924. verified
- [@lahiri2024evaluating] Reused key from note 23. Lahiri, S. K. (2024). Evaluating LLM-driven user-intent formalization for verification-aware languages. FMCAD 2024. TU Wien Academic Press. doi:10.34727/2024/isbn.978-3-85448-065-5_19. verified
- [@li2024autoformalize] Li, Z., Wu, Y., Li, Z., Wei, X., Zhang, X., Yang, F., & Ma, X. (2024). Autoformalize mathematical statements by symbolic equivalence and semantic consistency. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 53598-53625. doi:10.52202/079017-1697. arXiv:2410.20936. corrected
- [@liu2023evaluating] Liu, N. F., Zhang, T., & Liang, P. (2023). Evaluating verifiability in generative search engines. In *Findings of EMNLP 2023*, 7001-7025. doi:10.18653/v1/2023.findings-emnlp.467. verified
- [@longpre2021entity] Longpre, S., Perisetla, K., Chen, A., Ramesh, N., DuBois, C., & Singh, S. (2021). Entity-based knowledge conflicts in question answering. In *Proceedings of EMNLP 2021*, 7052-7063. doi:10.18653/v1/2021.emnlp-main.565. arXiv:2109.05052. corrected
- [@mahdavi2024leveraging] Mahdavi, S., Aoki, R., Tang, K., & Cao, Y. (2024). Leveraging environment interaction for automated PDDL translation and planning with large language models. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 38960-39008. doi:10.52202/079017-1230. arXiv:2407.12979. verified
- [@manakul2023selfcheckgpt] Manakul, P., Liusie, A., & Gales, M. J. F. (2023). SelfCheckGPT: zero-resource black-box hallucination detection for generative large language models. In *Proceedings of EMNLP 2023*, 9004-9017. doi:10.18653/v1/2023.emnlp-main.557. verified
- [@min2023factscore] Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P. W., Iyyer, M., Zettlemoyer, L., & Hajishirzi, H. (2023). FActScore: fine-grained atomic evaluation of factual precision in long form text generation. In *Proceedings of EMNLP 2023*, 12076-12100. doi:10.18653/v1/2023.emnlp-main.741. verified
- [@mirolopezfeliu2026testing] Miro-Lopez-Feliu, O., Miró López-Feliu, O., Gimenez-Abalos, V., Vazquez-Salceda, J., Carballo Araruna, V., & Alvarez-Napagao, S. (2026). Testing the planning claims of LLM-based agents against formal semantics. arXiv:2610.22469 (v1 2026-10-15; arXiv lists six author entries). Preprint. verified
- [@niu2024ragtruth] Niu, C., Wu, Y., Zhu, J., Xu, S., Shum, K., Zhong, R., Song, J., & Zhang, T. (2024). RAGTruth: a hallucination corpus for developing trustworthy retrieval-augmented language models. In *Proceedings of the 62nd Annual Meeting of the ACL (Volume 1: Long Papers)*, 10862-10878. doi:10.18653/v1/2024.acl-long.585. arXiv:2401.00396. corrected
- [@olausson2023linc] Reused key (EMNLP 2023, doi:10.18653/v1/2023.emnlp-main.313). verified (references.bib)
- [@oswald2024large] Oswald, J., Srinivas, K., Kokel, H., Lee, J., Katz, M., & Sohrabi, S. (2024). Large language models as planning domain generators. *Proceedings of ICAPS 2024*, 34(1), 423-431. doi:10.1609/icaps.v34i1.31502. verified
- [@oswald2026model] Oswald, J., Obolensky, D., Varha, V., Dragovic, V., Srinivas, K., Kokel, H., Katz, M., & Sohrabi, S. (2026). Model space reasoning as search in feedback space for planning domain generation. arXiv:2604.08712 (v3 2026-04-21); ICLR 2026 Workshop on World Models. Preprint / workshop paper. verified
- [@pan2024lost] Pan, R., Ibrahimzada, A. R., Krishna, R., Sankar, D., Wassi, L. P., Merler, M., Sobolev, B., Pavuluri, R., Sinha, S., & Jabbarvand, R. (2024). Lost in translation: a study of bugs introduced by large language models while translating code. In *Proceedings of ICSE 2024*, 1-13. doi:10.1145/3597503.3639226. verified
- [@rashkin2023measuring] Rashkin, H., Nikolaev, V., Lamm, M., Aroyo, L., Collins, M., Das, D., Petrov, S., Tomar, G. S., Turc, I., & Reitter, D. (2023). Measuring attribution in natural language generation models. *Computational Linguistics*, 49(4), 777-840. doi:10.1162/coli_a_00486. verified
- [@rice1953classes] Reused key from note 23. Rice, H. G. (1953). Classes of recursively enumerable sets and their decision problems. *Transactions of the American Mathematical Society*, 74(2), 358-366. doi:10.1090/S0002-9947-1953-0053041-6. verified
- [@shi2024trusting] Shi, W., Han, X., Lewis, M., Tsvetkov, Y., Zettlemoyer, L., & Yih, W.-t. (2024). Trusting your evidence: hallucinate less with context-aware decoding. In *Proceedings of NAACL 2024 (Volume 2: Short Papers)*, 783-791. doi:10.18653/v1/2024.naacl-short.69. corrected
- [@shojaee2025llmsr] Shojaee, P., Meidani, K., Gupta, S., Barati Farimani, A., & Reddy, C. K. (2025). LLM-SR: scientific equation discovery via programming with large language models. *ICLR 2025*. arXiv:2404.18400. verified
- [@shojaee2025llmsrbench] Shojaee, P., Nguyen, N.-H., Meidani, K., Barati Farimani, A., Doan, K. D., & Reddy, C. K. (2025). LLM-SRBench: a new benchmark for scientific equation discovery with large language models. *ICML 2025*. arXiv:2504.10415. verified
- [@smirnov2024generating] Smirnov, P., Joublin, F., Ceravola, A., & Gienger, M. (2024). Generating consistent PDDL domains with large language models. arXiv:2404.07751. Preprint. verified
- [@stechly2025self] Reused key (ICLR 2025; arXiv:2402.08115). verified (references.bib)
- [@sun2023clover] Reused key from note 23. Sun, C., Sheng, Y., Padon, O., & Barrett, C. (2024). Clover: closed-loop verifiable code generation. In *AI Verification (SAIV 2024)*, LNCS 14846, 134-155. Springer. doi:10.1007/978-3-031-65112-0_7. verified
- [@suzuki2025hallucinations] Suzuki, A., He, Y., Tian, F., & Wang, Z. (2025). Hallucinations are inevitable but can be made statistically negligible. arXiv:2502.12187 (v3 2026-05-15). Preprint. verified
- [@tang2024worldcoder] Tang, H., Key, D., & Ellis, K. (2024). WorldCoder, a model-based LLM agent: building world models by writing code and interacting with the environment. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 70148-70212. doi:10.52202/079017-2243. arXiv:2402.12275. corrected
- [@tyen2024llms] Tyen, G., Mansoor, H., Cărbune, V., Chen, P., & Mak, T. (2024). LLMs cannot find reasoning errors, but can correct them given the error location. In *Findings of ACL 2024*, 13894-13908. doi:10.18653/v1/2024.findings-acl.826. verified
- [@vaccarino2026repairing] Vaccarino, G., La Malfa, E., Min, D., Zhang, H., Lanzi, P. L., Cheng, L., Wooldridge, M. J., Yu, P. S., & Bernardini, S. (2026). Repairing LLM-generated specifications with deterministic diagnosis. arXiv:2610.22568 (v1 2026-10-15). Preprint. verified
- [@wan2024what] Wan, A., Wallace, E., & Klein, D. (2024). What evidence do language models find convincing? In *Proceedings of ACL 2024*, 7468-7484. doi:10.18653/v1/2024.acl-long.403. verified
- [@wang2023selfconsistency] Wang, X., Wei, J., Schuurmans, D., Le, Q., Chi, E., Narang, S., Chowdhery, A., & Zhou, D. (2023). Self-consistency improves chain of thought reasoning in language models. *ICLR 2023*. arXiv:2203.11171. verified
- [@wang2024can] Wang, R., Todd, G., Xiao, Z., Yuan, X., Côté, M.-A., Clark, P., & Jansen, P. (2024). Can language models serve as text-based world simulators? In *Proceedings of ACL 2024 (Short Papers)*, 1-17. doi:10.18653/v1/2024.acl-short.1. verified
- [@wang2026pacmi] Wang, Y., Liu, J., Zhang, J., Wu, Z., Duan, Y., Zheng, M., & Cai, T. (2026). PACMI: provenance-aware cascading memory invalidation for long-term LLM agents. arXiv:2610.05732 (v1 2026-10-05). Preprint. verified
- [@wu2022autoformalization] Reused key (NeurIPS 2022, 32353-32368, doi:10.52202/068431-2344). verified
- [@wu2024clasheval] Wu, K., Wu, E., & Zou, J. (2024). ClashEval: quantifying the tug-of-war between an LLM's internal prior and external evidence. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 33402-33422. doi:10.52202/079017-1053. arXiv:2404.10198. corrected
- [@xie2024adaptive] Xie, J., Zhang, K., Chen, J., Lou, R., & Su, Y. (2024). Adaptive chameleon or stubborn sloth: revealing the behavior of large language models in knowledge conflicts. *ICLR 2024*. arXiv:2305.13300. verified
- [@xu2024hallucination] Xu, Z., Jain, S., & Kankanhalli, M. (2024). Hallucination is inevitable: an innate limitation of large language models. arXiv:2401.11817 (v2 2025-02-13). Preprint. verified
- [@zhou2023context] Zhou, W., Zhang, S., Poon, H., & Chen, M. (2023). Context-faithful prompting for large language models. In *Findings of EMNLP 2023*, 14544-14556. doi:10.18653/v1/2023.findings-emnlp.968. verified
- [@zuo2025planetarium] Reused key. Zuo, M., Piedrahita Velez, F., Li, X., Littman, M., & Bach, S. (2025). Planetarium: a rigorous benchmark for translating text to structured planning languages. In *Proceedings of NAACL 2025 (Volume 1: Long Papers)*, 11223-11240. doi:10.18653/v1/2025.naacl-long.560. verified (references.bib)

### Seed check

- guan2023leveraging: confirmed (existing key). kambhampati2024position: confirmed
  (ICML 2024, existing key). stechly2025self: confirmed; published at ICLR 2025, not 2024
  (existing key). Oswald et al. 2024: confirmed, ICAPS 2024. Wu et al. 2022: confirmed,
  NeurIPS 2022 (existing key). Pan et al. 2023 Logic-LM: confirmed, Findings of EMNLP 2023
  (existing key; cited in note 11, not re-cited here). Olausson et al. 2023 LINC: confirmed,
  EMNLP 2023. Manakul, Liusie & Gales 2023: confirmed, EMNLP 2023. Doyle 1979: confirmed,
  Artificial Intelligence 12. de Kleer 1986: confirmed, Artificial Intelligence 28.
