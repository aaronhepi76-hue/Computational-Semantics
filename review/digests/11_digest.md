---
title: "Digest of Chapter 11"
status: reviewed
date: 2026-12-07
sources: ["11"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 11: Neurosymbolic architectures and the LLM-Modulo framework

## Thesis

Run on their own, GPT-4-generation LLMs produce valid plans only a minority of the time,
and their residual success depends on the names of actions and predicates, which a
procedure over the domain model would ignore; chain-of-thought prompting and self-critique
did not repair this, because the model does not verify; one contrary prompting result is
untested on obfuscated domains and not shown to use the same instances as its
comparisons. [Marr:C/A] Reasoning models (o1)
narrowed the gap but still collapse as
plans lengthen and give no guarantee [Marr:C], and their intermediate tokens are weak
evidence about the algorithm [Marr:C/A] (link: an answer that survives corruption of the
trace does not depend on the trace being a valid derivation). In every high-performing hybrid reviewed, the
guarantee belongs to a discrete symbolic component and holds only relative to a formal
statement or model whose translation from the natural-language problem nothing verifies.
[Marr:C/A] The taxonomies classify engineering architectures, not theories of mind, and
every system reviewed puts an explicit symbolic module, not neurally implemented symbols,
in charge of its guaranteed step. [Marr:A]
Verifiable-reward training moves the symbolic test from inference to training, and the
2025 natural-language olympiad proofs are the most direct challenge to the claim that the
model does not verify, but are mostly non-peer-reviewed and unguaranteed: the boundary is
qualified, not withdrawn. [Marr:C/A]

## Key claims

1. **Planning is a diagnostic test bed.** Plan existence for propositional STRIPS is
   PSPACE-complete while checking a plan only requires simulation; classical planners are
   sound [@bylander1994computational; @helmert2006fast; @howey2004val]; PlanBench uses
   validator-decided tasks [@valmeekam2023planbench]. [Marr:C] Established; contamination
   of long-published domains remains a confound.
2. **Name-dependence.** GPT-4 averaged about 12% valid plans; Blocksworld success fell from
   210 of 600 to 1 of 600 zero-shot under structure-preserving renaming, so residual
   success depends on vocabulary, not action schemas [@valmeekam2023planning]. [Marr:C/A]
   Replicated with caveats: mostly the benchmark authors; CogEval converges
   [@momennejad2023evaluating]; contested for unobfuscated in-distribution instances, on
   unreported instance sets [@sel2025llms].
3. **Chain-of-thought teaches no general procedure.** GPT-4 rose from 3.8% to 59.3% only
   with a subclass-specific demonstration, and accuracy decayed beyond demonstrated
   goal-stack heights [@stechly2024chain]; ReAct performance was insensitive to trace
   content (preprint) [@verma2024brittle]. [Marr:C/A] (link: a procedure acquired from
   the demonstration would extend beyond the demonstrated sizes) Single study, plus a
   preprint.
4. **Gains come from sound tests.** GPT-4 self-critique lowered accuracy in three of four
   domains (graph colouring 16% to 2%), with false-negative rates above 95% in two; a sound
   verifier raised Blocksworld into the mid-80s, and resampling until the sound verifier
   accepted kept most of the gain [@stechly2025self]; intrinsic self-correction failed
   independently [@huang2024large]. [Marr:C]; [Marr:C/A] (link: a gain that survives
   reduction of feedback to a sound accept/reject test comes from the test) Replicated with
   caveats (GPT-4-generation models only).
5. **o1 on PlanBench.** o1-preview solved 97.8% of Blocksworld and 52.8% of Mystery
   Blocksworld but 23.63% of larger instances, detected unsolvability poorly, and was far
   slower than Fast Downward (preprint) [@valmeekam2024llms]; pairing it with verifiers
   guarantees outputs [@valmeekam2025systematic]. [Marr:C] Single study; established for
   o1 only.
6. **Intermediate tokens are not reliably derivations.** Corrupted A* traces supported
   about the same accuracy as valid ones and GRPO raised accuracy without raising trace
   validity [@valmeekam2025beyond]; correct traces led to correct answers in 28% of cases
   [@bhambri2025interpretable]; chain-of-thought explanations omit features that change
   the answer [@turpin2023language], and reasoning models rarely acknowledge hints they
   used (preprint) [@chen2025reasoning]. [Marr:C/A] (link: an answer that survives
   corruption of the trace does not depend on the trace being a valid derivation)
   Replicated with caveats.
7. **LLM-Modulo is sound and incomplete.** Soundness is inherited from the hard critics,
   completeness depends on the generator [@kambhampati2024position]; VAL back-prompting
   solved 82%, 70% and 10% of 50 instances per domain that GPT-4 had failed one-shot,
   every plan correct [@valmeekam2023planning]. [Marr:C]; [Marr:A] Guarantee established by construction;
   other case studies are preprints with no peer-reviewed replication by another group
   found [@gundawar2024robusta; @gundawar2024robustb] [corrected by verifier].
8. **Relocating the LLM buys completeness where the solver is complete.** As translator
   or code-writer feeding a complete solver: LLM+P 85–100% in five of seven domains
   (preprint) [@liu2023llmp]; SMT travel planning 93.9% against 10% for o1-preview
   [@hao2025large]; ToS and AutoToS 100% [@katz2024thought; @cao2026automating]. As
   model-writer, GPT-4's corrected PDDL models let Fast Downward find valid plans for 95%
   of Household and 100% of Logistics tasks, every failure coming from goal translation,
   against 48% and 33% with VAL back-prompting; the paper reports no planner configuration
   and claims no completeness, so the guarantee is soundness of returned plans
   [@guan2023leveraging]. Where LLM code replaces search, the guarantee disappears
   [@silver2024generalized]; where it guides search, errors cost only efficiency
   [@correa2025classical]. [Marr:A] Replicated with caveats
   (mostly cross-study comparisons; the model-writer study's comparison with VAL
   back-prompting is the one head-to-head test).
9. **The translation link is unverified.** GPT-4o PDDL problem files: 96.1% parsed, 94.4%
   solvable, 24.8% semantically correct [@zuo2025planetarium]; in the model-writer study,
   goal translation caused every planner failure [@guan2023leveraging]. [Marr:C] Single
   studies.
10. **Mathematics.** AlphaGeometry's constructions added 11 to the engine's 14 (25 of 30)
    [@trinh2024solving]; Wu's method with the engine solves 21 of the same 30 unaided
    (preprint) [@sinha2024wus]. AlphaProof's soundness is "guaranteed by Lean's kernel", on
    expert-formalised statements [@hubert2025olympiad]. [Marr:A]; [Marr:C] Single studies,
    unreplicated on newly formalised problems.
11. **Logic, vision, program synthesis.** Logic-LM, LINC and SatLM are faithful to the
    parsed specification, not the problem; refinement repairs syntax, not semantics
    [@pan2023logiclm; @olausson2023linc; @ye2023satlm]. NS-VQA and NS-CL execute
    symbolically; perception and parsing are unverified [@yi2018neuralsymbolic;
    @mao2019neurosymbolic]. Induction and transduction solve different ARC problems
    [@li2025combining]; each scored about 40% alone in 2024, only an ensemble competed,
    and 49% of the ARC-AGI-1 private set had yielded to 2020 brute-force search
    (non-peer-reviewed report) [@chollet2024arc]; a synthesised program is guaranteed only
    to fit the demonstrations. [Marr:A]; [Marr:C] Replicated with caveats.
12. **Taxonomies classify engineering.** Kautz's six types and Garcez and Lamb's "third
    wave" sort architectures by where the symbolic component sits [@kautz2022third;
    @garcez2023neurosymbolic]; Kautz disavows implementation-level modelling. [Marr:A]
    Established as classification.
13. **RLVR moves the test into training.** R1-Zero's AIME pass@1 rose from 15.6% to 77.9%
    with rule-based rewards [@guo2025deepseekr1]; outputs carry no guarantee at inference.
    Whether it adds procedures or reweights the base model's is contested
    [@yue2025does; @liu2025prorl; @wen2026reinforcement]. [Marr:C/A] Contested.
14. **Where the guarantee lives.** In every architecture, guaranteed truth-preserving
    inference is performed by a discrete symbolic component; network errors cost
    completeness or efficiency, not soundness, except where the network writes the formal
    object. [Marr:A] This is consistent with, but does not establish, the classical claim
    that reliable minds contain such a component [@fodor1988connectionism;
    @newell1976computer]. [Marr:A] Established for the systems reviewed; the link to minds
    is an inference.

## Strongest evidence

| Paradigm | Population or system | Manipulation | Result | Keys | Marr |
|---|---|---|---|---|---|
| Mystery Blocksworld | GPT-4 | Structure-preserving renaming of actions and predicates | 210/600 to 1/600 zero-shot; 26/600 one-shot | [@valmeekam2023planning] | [Marr:C]; [Marr:C/A] |
| Self-critique versus sound verifier | GPT-4 on four domains | LLM vs sound verifier; binary vs first-error feedback; resampling control | Self-critique hurt in 3/4; sound verifier mid-80s; resampling keeps most gain | [@stechly2025self] | [Marr:C]; [Marr:C/A] |
| Corrupted-trace training | Transformers trained from scratch on A* traces | Valid vs corrupted traces; GRPO | Similar accuracy; GRPO raised accuracy, not trace validity | [@valmeekam2025beyond] | [Marr:C/A] |
| o1 on PlanBench | o1-preview | Standard, obfuscated, larger instances | 97.8%, 52.8%, 23.63%; Fast Downward solved all 600 standard and obfuscated instances, guaranteed, in about 0.27 s (no planner run reported on larger or unsolvable instances) | [@valmeekam2024llms] (preprint) | [Marr:C] |
| AlphaGeometry ablation and re-examination | AlphaGeometry; Wu's method | Removing components | Engine 14, constructions +11 (25/30); Wu plus engine 21/30; combined 27/30 | [@trinh2024solving; @sinha2024wus] (latter preprint) | [Marr:A] |
| Semantic equivalence of PDDL | GPT-4o | Equivalence check against ground truth | 94.4% solvable, 24.8% correct | [@zuo2025planetarium] | [Marr:C] |

## Challenges and responses

- **Obfuscation is unfair to LLMs.** Only a human Mystery Blocksworld baseline could test
  this; none exists. Status: open.
- **Prompting plans autonomously.** AoT+ matches or beats the LLM-Modulo runs in the same
  paper and exceeds the 78% human Blocksworld baseline with GPT-4 or Claude (82%)
  [@sel2025llms]. The comparisons are not shown to be like for like: Sel et al. report no
  instance set, their GPT-4 LLM-Modulo figures equal results on 50 instances GPT-4 had
  already failed, and the human baseline used random instances from 600
  [@valmeekam2023planning]. [Marr:C] Untested on obfuscated or long plans; no reply found;
  counter-evidence: chain-of-thought gains depend on problem-specific demonstrations and
  decay with size, and ReAct performance tracks exemplar–query similarity
  [@stechly2024chain; @verma2024brittle]. [Marr:C/A] (link: success tied to the
  demonstrated subclass and sizes is not produced by a procedure over the domain model)
  Status: open for unobfuscated, in-distribution instances.
- **Fine-tuning works.** 96.3% in distribution, 34.2% on larger Blocksworld (preprint)
  [@bohnet2024exploring]: a procedure tied to training sizes. [Marr:C/A]
- **Transformers can learn search.** Searchformer solved 93.7% of unseen Sokoban puzzles
  optimally with fewer search steps than A* [@lehnert2024beyond]. Response: its outputs
  carry no guarantee and traces need not be faithful. Status: real challenge to "networks
  cannot learn search"; the guarantee point stands. [Marr:C/A]
- **Tokens are not idle.** Intermediate steps raise expressivity
  [@merrill2024expressive]; filler tokens substitute on some tasks [@pfau2024lets].
  Response: this bounds what tokens can add, not how models use them. Status: open.
  [Marr:C/A]
- **"Only generate-and-test."** An LLM in the search loop gives up soundness and
  completeness [@katz2024thought]; LLM-Modulo accepts incompleteness for flexibility
  [@kambhampati2024position]. Both agree where the guarantee lives. [Marr:A]
- **Relocation silences error.** A wrong but parsable model answers the wrong question;
  response: correct the model once by hand [@guan2023leveraging]. In that study, goal
  translation remained a second unverified link, causing every planner failure. Status:
  unmeasured. [Marr:C]
- **Developer-built benchmarks.** AlphaProof's IMO 2024 results are unreplicated on
  newly formalised problems. [Marr:C]
- **Transduction and brute force on ARC.** Chollet (2019) expected no existing
  machine-learning technique to approach ARC (preprint) [@chollet2019measure]; by 2024
  transduction-only and induction-only entries each scored about 40% and only an ensemble
  competed, and 49% of the ARC-AGI-1 private set had yielded to 2020 brute-force search
  (non-peer-reviewed report) [@chollet2024arc]. Transduction solves problems induction
  does not [@li2025combining], qualifying the sufficiency of program search; neither
  subsumes the other. Response: guided search is expected to pull away from brute force,
  and ARC-AGI-2 was built in answer [@chollet2024arc]. Status: open. [Marr:C]; [Marr:A]
- **Type 4 training.** A sequence model outperformed computer algebra on integration
  [@lample2020deep]; Davis replies the claim "needs to be very much qualified"
  (non-peer-reviewed) [@davis2019use]. Transfer of systematic generalisation is untested.
  [Marr:C]
- **2025 olympiad proofs.** Coordinator-certified 35 of 42 without a formal verifier
  [@luong2025advanced; @bechard2025openai] and learned self-verification pipelines
  [@huang2025winning; @shao2025deepseekmathv2] sit uneasily with a strong reading of
  claim 4; no symbolic-camp reply found. Limits: computational-level facts about six
  problems; not peer-reviewed, one resting on journalism; independent grading of public
  models shows answers and valid proofs diverging [@dekoninck2025open; @petrov2025proof;
  @balunovic2025matharena]. Status: boundary qualified, not withdrawn. [Marr:C/A]

## Debates touched

- **Explicit module or neural implementation?** Every system uses an explicit module for
  its guaranteed step, siding with Marcus's call for explicit operations over variables
  [@marcus2020next; @marcus2001algebraic] over symbols inside networks
  [@smolensky2022neurocompositional]. Fodor and Pylyshyn allowed networks only as
  implementations [@fodor1988connectionism]; here the network is a separate proposal
  generator, a different relation. [Marr:A]
- **What role for the LLM?** Generator (LLM-Modulo), translator (LLM+P, LINC, Logic-LM) or
  one-off author (ToS): designs disagree on where approximate knowledge enters, not where
  guarantees come from. [Marr:A]
- **Compile or accrete?** Chollet (2019) sketches program synthesis over a DSL with a
  ranking criterion that may be trained (preprint) [@chollet2019measure]; the
  deep-learning-guidance reading is the ARC Prize 2024 report's, which found guided
  synthesis not yet decisively ahead of brute-force search (non-peer-reviewed report)
  [@chollet2024arc]; DreamCoder grows symbolic libraries
  [@ellis2021dreamcoder]; Kautz proposes training the network on the engine's outputs
  [@kautz2022third]. [Marr:A]
- **Necessity or convenience?** The dichotomy and verdict are the review's inference.
  Anchors: Marcus on AlphaGo and the Knowledge Graph for the first reading
  (non-peer-reviewed) [@marcus2020next]; Kautz on Lample and Charton's network that
  "absorbed its lessons", and on a network that calls the engine less often rather than
  never, for the second [@kautz2022third; @lample2020deep], a reading
  Hinton's and Bengio's views, reported at second hand by Marcus, also favour; replies
  from Davis and Marcus [@davis2019use; @marcus2020next].
  Verdict, on the evidence reviewed: a symbolic component is needed for guarantees; for
  performance alone, absorption by learned components cannot be excluded. [Marr:C/A]
- **Modularity.** The formal–functional dissociation motivates modular division of
  labour [@mahowald2024dissociating]. [Marr:C/A]

## Verdicts on the criteria

| Criterion | Population or system | Verdict | Marr |
|---|---|---|---|
| Truth-preserving inference | GPT-4-generation LLMs | Not met: about 12% valid plans; self-verification unreliable | [Marr:C/A] |
| | o1 | Improved, unguaranteed; collapses with plan length | [Marr:C] |
| | RLVR models; natural-language olympiad systems | High performance, no guarantee at inference | [Marr:C/A] |
| | Hybrids (LLM-Modulo, LLM+P, ToS, SMT, AlphaGeometry, AlphaProof, Logic-LM, LINC) | Met in the symbolic component, relative to a formal statement; translation unverified | [Marr:C/A] |
| | Generalised planners | No guarantee for new tasks | [Marr:A] |
| | Humans | 78% valid Blocksworld plans; name-invariance and guarantees untested | [Marr:C] |
| Operations over variables | GPT-4 | Residual success tied to vocabulary and demonstrated instances | [Marr:C/A] |
| | Symbolic components | Uniform over inputs of the right type, by construction | [Marr:A] |
| Role–filler binding | GPT-4 | Fails the planning analogue (Mystery gap) | [Marr:C/A] |
| Systematic OOD generalisation | GPT-4; fine-tuned LLMs | Fails under renaming and beyond trained sizes | [Marr:C/A] |
| | o1 | Partial: 52.8% Mystery, 23.63% on larger instances | [Marr:C] |
| | NS-CL; SMT planner; LLM-written heuristics | Generalise to new compositions, constraints or larger tasks | [Marr:A] |
| | Type 4 networks | Untested | [Marr:C] |
| Discreteness | Guaranteed components | Discrete, formally specified, in every system | [Marr:A] |
| Addressable memory | LRMs | Not assessed; tokens can serve as external serial working memory in principle | [Marr:A] |
| Hierarchical recursion | All | Not addressed in this chapter | n/a |

## Open questions

- Do humans given Mystery Blocksworld with its PDDL show LLM-like name-dependence?
- On one reported instance set, how do AoT+, LLM-Modulo and humans compare?
- Does an LRM trained on validator-filtered traces match a classical planner on longer
  plans and new names in novel domains?
- How fast does LLM-Modulo's k-round failure rate grow with plan length?
- How much verifier-loop gain survives accept/reject feedback across verifiers of graded
  soundness?
- What fraction of errors in LLM-written PDDL models, goal translations, critics and
  FOLIO formalisations is semantic and validator-invisible?
- How many AlphaGeometry solutions survive replacing its learned constructor with Wu's
  method at matched compute?
- Does a type 4 network generalise to held-out structural compositions, and so absorb
  the symbolic component for that task?
- On a benchmark that resists brute force, does guided program search beat brute-force
  search and transduction?
- What fraction of gold-level natural-language olympiad proofs pass the Lean kernel?
- Does training on olympiad proofs with corrupted steps leave accuracy unchanged?
- Does RLVR yield instances the base never solves at any k, via a new mechanism?
