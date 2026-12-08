---
id: "11"
slug: neurosymbolic_planning
title: "Neurosymbolic architectures, planning verification, and the LLM-Modulo framework"
cluster: C
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, PubMed, alphaXiv, Crossref, OpenAlex, arXiv API, PMLR proceedings pages, PubMed Central full text]
queries: ["PlanBench extensible benchmark planning reasoning about change", "On the planning abilities of large language models critical investigation", "Mystery Blocksworld obfuscation", "chain of thoughtlessness CoT planning", "self-verification limitations LLM reasoning planning", "GPT-4 doesn't know it's wrong iterative prompting", "self-critiquing plans LLM", "LLMs still can't plan can LRMs o1 PlanBench", "systematic evaluation planning scheduling reasoning model o1 TMLR", "stop anthropomorphizing intermediate tokens", "(How) do reasoning models reason Annals", "beyond semantics reasonless intermediate tokens", "LLM-Modulo frameworks position ICML", "LLM-Modulo travel planning", "compound LLM architectures LLM-modulo scheduling", "VAL plan validation PDDL", "LLM+P optimal planning proficiency", "LLM construct PDDL world models human correction", "TravelPlanner benchmark", "formal verification tools real-world planning SMT", "thought of search soundness completeness", "automating thought of search", "generalized planning PDDL pretrained LLM", "LLM-generated heuristics classical planning", "Planetarium text to PDDL", "LLMs as planning formalizers survey", "AlphaGeometry olympiad geometry", "AlphaGeometry2", "Wu's method IMO-AG-30", "AlphaProof Nature olympiad formal reasoning", "FunSearch program search", "Logic-LM symbolic solvers", "LINC first-order logic provers", "SatLM", "PAL program-aided", "faithful chain-of-thought", "neuro-symbolic concept learner", "neural-symbolic VQA", "DreamCoder wake-sleep library learning", "ARC Prize 2024 technical report", "ARC Prize 2025 technical report", "combining induction and transduction ARC", "Kautz third AI summer neurosymbolic taxonomy", "Neurosymbolic AI 3rd wave Garcez Lamb", "next decade in AI Marcus", "neurocompositional computing", "Searchformer beyond A*", "LLMs can plan only if we tell them", "exploring and benchmarking planning capabilities LLMs", "CogEval cognitive maps planning LLMs", "LLMs cannot self-correct reasoning yet", "autoformalization large language models", "Lample Charton symbolic mathematics critique Davis", "Pass p90 (2026-12-07): Chollet 2019 arXiv v2 full text (secs. II.2, III.1.4); ARC Prize 2024 report arXiv v2 full text (secs. 3.1, 3.3, 4.2); Sel et al. 2025 arXiv full text (sec. 5.1, Tables 3 and 5); Valmeekam et al. 2023 arXiv v2 full text (secs. 4, 5.2, Tables 1 and 4); Guan et al. 2023 arXiv v2 full text (secs. 4.3, 5.1-5.3, Tables 1 and 2); Marcus 2020 arXiv v3 secs. 2.1.2-2.1.4; Kautz 2022 author-hosted PDF pp. 119-120; Crossref: Bengio LeCun Hinton Deep learning for AI (record found, full text not retrieved, not used); OpenReview forum K3KrOsR6y9 (not retrievable)"]
related_topics: ["01", "08", "09", "10", "12", "13"]
---

# Neurosymbolic architectures, planning verification, and the LLM-Modulo framework

## Scope

This note covers the planning and neurosymbolic part of research question RQ4 (charter
section 3). It has three parts. (i) The empirical case, built mainly by Subbarao
Kambhampati's group, that large language models (LLMs) and "large reasoning models" (LRMs)
do not plan or verify plans reliably when run autonomously: PlanBench, Mystery
Blocksworld, chain-of-thought (CoT) and self-critique failures, and evaluations of o1-style
models. (ii) Architectures in which an LLM proposes and a sound symbolic component checks
or solves: LLM-Modulo, LLM+P, LLM-built PDDL world models, solver-backed logical reasoning
(Logic-LM, LINC, SatLM), proof-assistant-backed mathematics (AlphaGeometry, AlphaProof),
program search with evaluators (FunSearch, Thought of Search, ARC program synthesis),
earlier neurosymbolic vision systems (NS-VQA, NS-CL) and library-learning program synthesis
(DreamCoder). (iii) Taxonomies and programmatic statements (Kautz; Garcez and Lamb; Marcus;
Smolensky). Throughout, the note asks one question of each system: in which component does
truth-preserving inference with a guarantee take place, and what exactly is guaranteed?

Left to other notes: the general criteria for genuine reasoning and the broad OOD-failure
literature, including the "illusion of thinking" dispute (09); formal versus functional
competence and LLMs as theories of language (10); whether networks internally implement
symbolic algorithms (causal abstraction, compiled circuits) (12); neural implementations of
binding and addressable memory such as tensor-product representations (08); classical
computational theory of mind, physical symbol systems and Marr's levels (01); unresolved
debates inside the symbolic camp in general (13).

Framing note (charter section 4.1). LLMs and LRMs appear here as components whose outputs
are tested, or as targets of refutation. Claims that prompting, self-critique or
intermediate-token generation produce reasoning are each stated in one sentence, and the
weight is on the tests that refute them. Two sources mix in out-of-scope framings: the
journal version of DreamCoder describes its learner as "Bayesian program learning"
[@ellis2023dreamcoder], and Kautz mentions a possible probabilistic extension of his
preferred architecture [@kautz2022third]. Only their structural claims (a symbolic DSL that
grows by abstraction; a symbolic engine embedded in a larger system) are reported; the
inference framing is out of scope.

Verification note. Bibliographic records were checked by the author of this note against
Crossref, OpenAlex, the arXiv API, PMLR proceedings pages, PubMed Central full text or
publisher metadata. Quantitative claims were checked against abstracts, full texts or (where
marked) tables. Status in Sources remains `unverified` until the verifier runs, as the
protocol requires. Several seed landmarks needed correction (details in Sources): the "Stop
anthropomorphizing" paper is arXiv:2504.09762 v2 onward (v1 of that identifier is the
preprint of the Annals paper "(How) do reasoning models reason?") and its revised version
appears as an ICML 2026 position paper; the o1 scheduling study was published in TMLR 2025
under a new title; Kautz 2022 has two DOIs in AI Magazine 43(1) (the Wiley record, pp.
105-125, is used here); AlphaProof has a peer-reviewed paper (Hubert et al., Nature 2025).

## Key findings

### KQ1. PlanBench and the planning failures of LLMs and LRMs run autonomously

#### Takeaway
On planning problems drawn from the International Planning Competition tradition, where
correctness is mechanically checkable, LLMs run on their own produce valid plans only a
minority of the time, and their success collapses when action and predicate names are
obfuscated while the logical structure is held fixed. CoT demonstrations and self-critique
do not repair this: CoT helps only when the demonstrations are tailored to a narrow problem
class and small sizes, and self-critique lowers accuracy because the model cannot verify.
LRMs such as o1 made a large jump on small instances and obfuscated variants, but accuracy
still falls sharply with problem size, unsolvable instances are poorly recognised, and no
output carries a correctness guarantee.

#### Findings

1. PlanBench is an extensible benchmark built from IPC-style domains of classical,
   STRIPS-style planning [@fikes1971strips; @ghallab2004automated] (Blocksworld,
   Logistics and obfuscated variants), written in PDDL with natural-language renderings,
   with test cases for plan generation and for related competences (cost-optimal planning,
   plan verification, reasoning about plan execution, replanning, plan reuse and
   generalisation, robustness to goal reformulation). Its stated purpose is to separate
   planning from retrieval of common-sense plans, by using tasks whose correctness a plan
   validator decides. [Marr:C] [Evidence:computational] [@valmeekam2023planbench]
2. In autonomous mode, GPT-4 averaged about 12% valid plans across the domains of the
   "critical investigation". On 600 Blocksworld instances it solved 210 zero-shot (34.6%)
   and 206 one-shot (34.3%); CoT gave 214 (35.6%). [Marr:A] [Evidence:computational]
   [@valmeekam2023planning]
3. Mystery Blocksworld renames actions and predicates (for example "pickup" becomes
   "attack", "ontable" becomes "planet") so that the domain is identical for a classical
   planner. GPT-4 then solved 1 of 600 zero-shot (0.16%) and 26 of 600 one-shot (4.3%); with
   random alphanumeric names, 0 zero-shot. With PDDL-style prompts GPT-4 solved 106
   Blocksworld instances but 3 Mystery instances. The authors conclude that the residual
   success is tied to surface patterns rather than to the domain model. [Marr:A]
   [Evidence:computational] [@valmeekam2023planning]
4. A human baseline (Blocksworld only) found that 39 of 50 participants (78%) produced a
   valid plan, and 35 of those 39 produced an optimal one. No human baseline on Mystery
   Blocksworld was reported. [Marr:C] [Evidence:behavioural] [@valmeekam2023planning]
5. A between-subjects study (49 unassisted, 48 shown GPT-4 plan suggestions) found no
   significant differences in accuracy, time or cognitive load; 3 of the 48 accepted
   incorrect suggestions, 2 submitting them as their plans. LLM suggestions therefore add an
   automation-bias risk without measured benefit. [Marr:C] [Evidence:behavioural]
   [@valmeekam2023planning]
6. CoT target: demonstrations of intermediate steps are said to let an LLM learn a procedure
   in context [@wei2022chain]. Refutation: on 261 Blocksworld "table-to-stack" problems,
   GPT-4 rose from 3.8% zero-shot to 59.3% with a demonstration specific to that subclass,
   gained almost nothing from a general PDDL progression-proof demonstration (6.9%), and
   gained less from a domain-wide universal Blocksworld algorithm (51.3% for GPT-4, 37.1% for
   GPT-4-Turbo and Claude-3-Opus); with every prompt, accuracy decayed as the goal-stack
   height grew past the heights shown in the examples [corrected by verifier]. Scalable
   versions of last-letter concatenation and multi-step arithmetic showed the same pattern,
   and in arithmetic every single-step operation was computed correctly while long problems
   still failed, so the failure is not error accumulation in the primitive steps. [Marr:A]
   [Evidence:computational] [@stechly2024chain]
7. A parallel test of ReAct prompting [@yao2023react] in sequential decision-making
   found performance insensitive to the content of the interleaved "reasoning
   traces" and driven instead by similarity between the exemplar and the query (preprint).
   [Marr:A] [Evidence:computational] [@verma2024brittle]
8. Self-critique target: LLMs are said to improve by iteratively critiquing their own
   outputs [@madaan2023selfrefine]. Refutation: with GPT-4 as generator, verifier and critic
   on Game of 24, graph colouring, Blocksworld and Mystery Blocksworld, self-critique lowered
   accuracy in three of the four domains (for example, graph colouring from 16% to 2% in the
   paper's Table 1; in Blocksworld it rose from 40% to 55%, still well below the
   sound-verifier conditions), because the LLM verifier rejected most correct answers
   (false-negative rates above 95% in graph colouring and Mystery Blocksworld) and its
   critiques hallucinated constraint violations. Replacing the LLM verifier with a sound one
   raised accuracy (Blocksworld to the mid-80s with error-specific feedback), the level of
   detail in the sound verifier's feedback mattered little in most domains (Blocksworld was
   the exception: 60% with binary feedback against 87% with first-error feedback), and simply
   resampling the original prompt until the sound verifier accepted (k = 15) kept most of
   the gain [corrected by verifier]. [Marr:A] [Evidence:computational] [@stechly2025self;
   @stechly2023gpt4; @valmeekam2023large]
9. Independent convergent result from outside the planning community: across reasoning
   benchmarks, "intrinsic" self-correction without external feedback does not improve, and
   sometimes degrades, LLM answers. [Marr:A] [Evidence:computational] [@huang2024large]
10. A cognitive-science-derived protocol (CogEval), using planning tasks adapted from human
    and animal cognitive-map experiments across eight LLMs, found apparent competence only on
    simple graph structures and systematic failures elsewhere: hallucinated invalid
    trajectories and loops. The authors conclude the data do not support emergent planning
    ability. [Marr:A] [Evidence:computational] [@momennejad2023evaluating]
11. LRMs. On PlanBench, o1-preview solved 97.8% of the 600 Blocksworld instances (the best
    LLM, LLaMA 3.1 405B, 62.6%), 52.8% of Mystery Blocksworld (no LLM exceeded 5%) and 37.3%
    of a randomised-name variant given with full PDDL. On 110 larger instances (6 to 20
    blocks, plans of 20 to 40 steps) it solved 23.63%, with performance falling quickly past
    about 28 steps. On deliberately unsolvable instances it correctly reported
    unsolvability in 27% (Blocksworld) and 16% (randomised Mystery) of cases, and it also
    wrongly declared some solvable instances unsolvable. Fast Downward solved 600 of 600
    instances on each of the standard Blocksworld, Mystery Blocksworld and
    randomised-Mystery sets with a guarantee, in about 0.27 s on average; no planner run is
    reported on the 110 larger or the unsolvable instances. The authors call o1's gain a "quantum
    improvement" that does not saturate the benchmark and carries no guarantee (preprint).
    [Marr:A] [Evidence:computational] [@valmeekam2024llms]
12. The extended o1 study (published in TMLR) adds scheduling benchmarks and shows that
    pairing o1 with external verifiers ("LRM-Modulo") guarantees the correctness of whatever
    the combined system outputs while also raising performance. [Marr:A]
    [Evidence:computational] [@valmeekam2025systematic]
13. An independent pilot evaluation of o1-preview and o1-mini on six IPC domains (Barman,
    Blocksworld, Floortile, Grippers, Tyreworld, Termes), with a small set of problems per
    domain, found better constraint adherence than GPT-4 but suboptimal plans with redundant
    actions and weak generalisation in spatially complex domains (preprint; NeurIPS 2024
    workshop poster) [corrected by verifier]. [Marr:A] [Evidence:computational]
    [@wang2024planning]
14. On intermediate tokens. Transformers trained from scratch on formally verifiable A*
    traces still produced invalid traces when reaching correct solutions; models trained on
    corrupted traces unrelated to the problem performed about as well as models trained on
    correct traces and sometimes generalised better out of distribution; GRPO post-training
    raised solution accuracy without raising trace validity; and trace length did not track
    the computational complexity of the instance. [Marr:A] [Evidence:computational]
    [@valmeekam2025beyond]
15. Kambhampati and colleagues argue that calling intermediate tokens "reasoning" or
    "thinking" traces is not a harmless metaphor: it implies that the tokens resemble the
    steps a human would take and give an interpretable window into the model's computation,
    which the evidence of finding 14 does not support, and it leads to questionable research
    (position paper; ICML 2026 version of arXiv:2504.09762). [Marr:A] [Evidence:theoretical] [@kambhampati2025stopa;
    @kambhampati2025reasoning]
16. Kambhampati's general thesis, stated for a cognitive-science readership, is that LLMs
    act as approximate knowledge sources without guarantees, that planning and
    self-verification are forms of reasoning they cannot perform alone, and that the
    productive use of LLMs in planning is inside systems with external model-based
    verification. [Marr:C] [Evidence:theoretical] [@kambhampati2024large;
    @kambhampati2025reasoning]

#### Inferences
- The obfuscation manipulation (finding 3) is the planning analogue of the role-filler and
  OOD tests of 09: a system that computed over the domain model would be indifferent to the
  names, because the PDDL semantics is unchanged. The large gap between Blocksworld and
  Mystery Blocksworld for LLMs is therefore evidence about the algorithmic level, not merely
  about difficulty.
- The self-verification result (finding 8) undercuts the most common rationale for
  self-critique, namely that verification is computationally easier than generation. That
  asymmetry is a property of problems (for propositional STRIPS, plan existence is
  PSPACE-complete [@bylander1994computational], whereas checking a given plan only requires
  simulating it), not of a particular solver. A system gains from the asymmetry only if it
  actually runs a verification procedure; the evidence is that the LLM does not.
- o1's gains (finding 11) show that the boundary is not fixed by "LLM" versus "non-LLM"
  branding. The steady properties across model generations are the absence of a
  correctness guarantee, collapse with plan length, and weak detection of unsolvability.

#### Gaps
- No human baseline for Mystery Blocksworld or for the 20-40-step Blocksworld instances was
  found; claims that obfuscation is unfair to LLMs (as opposed to humans) cannot be tested on
  the published data.
- I found no published PlanBench evaluation by the Kambhampati group of the 2025-2026
  generation of reasoning models beyond o1 in a peer-reviewed venue; results for later
  models exist only in model cards or preprints I could not verify.

### KQ2. LLM-Modulo and verifier-based planning architectures

#### Takeaway
The LLM-Modulo framework is a generate-test-critique loop: the LLM proposes candidate plans
(and helps acquire domain models, extract critics and reformulate representations), a bank
of critics checks each candidate, and a meta-controller back-prompts the LLM. Any plan it
returns has passed the hard (model-based) critics, so the system is sound with respect to
those critics' models; it is not complete, because termination and success depend on the LLM
eventually proposing a valid candidate. Related designs move the LLM to other positions:
translator into PDDL for a complete planner (LLM+P), author of a PDDL world model that humans
and validators correct (Guan et al.), author of search code whose soundness and completeness
are checked by tests (Thought of Search), author of heuristics that a symbolic search uses,
or author of generalised-planner programs validated on training tasks [corrected by verifier].

#### Findings

17. LLM-Modulo is named after SAT Modulo Theories [@nieuwenhuis2006solving]. Its
    architecture is "Generate-Test-Critique": the LLM generates candidates; hard critics
    check causal, temporal and resource correctness (for PDDL problems, a VAL-based critic);
    soft critics (which may be LLM-based) check style and preferences; constructive critics
    may suggest repairs; reformulator modules translate candidates into each critic's
    representation; and a meta (back-prompt) controller compiles critiques into the next
    prompt. The authors state that "the soundness of the LLM-modulo framework is inherited
    from the soundness of the correctness (hard) critics" and that "the completeness of the
    system depends on the LLM's ability to generate all potentially relevant candidates".
    [Marr:A] [Evidence:theoretical] [@kambhampati2024position]
18. The design deliberately excludes humans from the inner loop: domain experts help build
    the models the critics use, and end users refine incomplete specifications, but neither
    iteratively prompts the LLM, which the authors regard as both infeasible and a source of
    "Clever Hans" effects. [Marr:A] [Evidence:theoretical] [@kambhampati2024position;
    @valmeekam2023planning]
19. The sound verifier is VAL, the plan validator built for the International Planning
    Competitions, which checks a plan against PDDL semantics (including PDDL2.1 temporal
    features and continuous effects) [@howey2004val; @fox2003pddl21]. With VAL back-prompting
    (up to 15 rounds, 50 previously failed instances per domain), GPT-4 reached 41/50 (82%) on
    Blocksworld and 35/50 (70%) on Logistics, but only 5/50 (10%) on Mystery Blocksworld; any
    plan returned was correct by the model. [Marr:A] [Evidence:computational]
    [@valmeekam2023planning; @kambhampati2024position]
20. Feeding GPT-4 plans to the local-search planner LPG as seed plans reduced LPG's search
    relative to empty or random seeds in Blocksworld and Logistics, but not in Mystery
    Blocksworld, where the LLM seed gave only a meagre reduction relative to a random seed
    and more search steps than an empty one; every final plan was correct because LPG is
    sound: the LLM supplied a heuristic starting point, the planner supplied correctness
    [corrected by verifier]. [Marr:A] [Evidence:computational] [@valmeekam2023planning]
21. Travel planning. TravelPlanner provides 1,225 queries, a sandbox of about four million
    records and hard and common-sense constraints; GPT-4-based agents reached 0.6% final pass
    rate [@xie2024travelplanner]. In the LLM-Modulo instantiation (validation set, 180
    queries, sole-planning mode, at most 10 back-prompting rounds), the final pass rate rose
    from 4.4% to 20.6% for GPT-4-Turbo and from 0% to 5% for GPT-3.5-Turbo, where CoT, ReAct
    and Reflexion with GPT-3.5-Turbo gave 0%, 0.6% and 0%. Critics were binary, built from the
    benchmark's hard constraints (plus a JSON-format critic) with common-sense constraints
    repurposed as style critics; GPT-4-Turbo could write most critic functions with minimal
    correction (workshop preprint). [Marr:A] [Evidence:computational]
    [@gundawar2024robusta]
22. A later evaluation of LLM-Modulo on four scheduling domains pairs the LLM with "a
    complete set of sound verifiers" and states that the system "can never output any
    fallacious output", with substantial gains across models (preprint). [Marr:A]
    [Evidence:computational] [@gundawar2024robustb]
23. LLM+P uses the LLM only to translate a natural-language problem into a PDDL problem file
    (given a human-written domain file and one in-context example), calls Fast Downward
    [@helmert2006fast] to find a correct or optimal plan, and translates the plan back. On
    seven IPC-derived domains (20 tasks each) the authors summarise LLM+P as returning optimal
    plans for most problems; their table shows correct plans for 85-100% of tasks in five
    domains (using the non-optimal LAMA configuration where the optimal search timed out),
    20% in Termes and 0% in Floortile, and optimal plans for about 46% of all tasks, whereas
    GPT-4 planning directly failed to produce even feasible plans for most; most LLM+P
    failures came from mis-specified problem files [corrected by verifier] (preprint). [Marr:A]
    [Evidence:computational] [@liu2023llmp]
24. Guan et al. use GPT-4 to write a PDDL domain model, translate it into natural language
    for non-expert users, and fold corrective feedback from PDDL validators and humans back
    into the model, after which sound domain-independent planners plan. GPT-4 produced
    high-quality models for over 40 actions; human effort is spent once on the model rather
    than on every plan. The abstract says the corrected models "successfully solve 48
    challenging planning tasks". In the experiments (27 Household and 21 Logistics tasks, with
    goals translated into PDDL by GPT-4), Fast Downward with the LLM-acquired model found
    valid plans for 95% of Household and 100% of Logistics tasks, the failures being
    goal-translation errors, against 15% and 0% for GPT-4 planning alone and 48% and 33% for
    GPT-4 back-prompted by VAL with the same model (at most 8 feedback rounds). The paper
    claims the planners' correctness guarantee (soundness); it does not report the Fast
    Downward configuration and makes no completeness claim [corrected by verifier].
    [Marr:A] [Evidence:computational] [@guan2023leveraging]
25. Translation is the unverified link. Planetarium checks generated PDDL problem files for
    semantic equivalence with ground truth: for GPT-4o, 96.1% were parseable and 94.4%
    solvable, but only 24.8% were semantically correct. A planner run on such a file returns
    a valid plan for the wrong problem. [Marr:C] [Evidence:computational]
    [@zuo2025planetarium]
26. A survey of "LLMs as planning formalizers" positions LLMs as tools for formalising and
    refining planning specifications for off-the-shelf planners, rather than as planners.
    Among the challenges it identifies are whether parsable, solvable generated
    specifications align with user goals, the repair of semantic (as opposed to syntactic)
    errors in generated models, and training-data leakage in benchmarks for generated
    models [corrected by verifier]. [Marr:A] [Evidence:review] [@tantakoun2025llms]
27. Thought of Search (ToS) argues that most LLM-planning methods abandon both soundness and
    completeness while being computationally wasteful, and instead has the LLM write the
    successor function and goal test as code, which a standard search algorithm then uses;
    on four representative search problems from the LLM-planning literature this solved
    entire datasets with 100% accuracy using only a few LLM calls (originally with a human
    in the loop). AutoToS removes the human, using generic and domain-specific unit tests as
    feedback, and again reaches 100% with few calls. [Marr:A] [Evidence:computational]
    [@katz2024thought; @cao2026automating]
28. LLMs as authors of reusable symbolic artefacts: GPT-4 synthesised Python "generalised
    planners" for PDDL domains, with the programs automatically debugged against training
    tasks using execution and VAL feedback (two training tasks often sufficed); across seven
    domains the programs solved most evaluation tasks in five and few in Miconic and Spanner
    [@silver2024generalized]; and LLM-written domain-dependent heuristic functions, selected
    on training tasks and used inside greedy best-first search, solved more unseen and larger
    test tasks than state-of-the-art domain-independent heuristics [@correa2025classical]. In
    the heuristic work every returned plan is found by symbolic search over the PDDL model;
    the generalised planners are symbolic programs validated on training tasks, but their
    plans for new tasks carry no guarantee [corrected by verifier]. [Marr:A]
    [Evidence:computational]
29. Formalising a travel-planning query as constraint satisfaction and handing it to sound
    and complete SMT solvers [@demoura2008z3] reached a 93.9% success rate on TravelPlanner
    (against 10% for o1-preview planning directly), generalised to unseen constraints and a
    new international dataset, and could return the unsatisfiable core of infeasible queries
    and suggest repairs. [Marr:A] [Evidence:computational] [@hao2025large]

#### Inferences
- The LLM-Modulo guarantee is soundness relative to the critics' models, not soundness
  relative to the world or the user's intent; findings 24 and 25 show that the models
  themselves are now often LLM-generated and are the weakest point.
- Completeness is the price of LLM-Modulo's flexibility. Where a problem fits a
  representation with a complete solver (PDDL, SMT), LLM+P, ToS and the SMT pipeline give
  completeness as well, and the evidence (findings 23, 27, 29) is that their success rates
  are much higher than generate-and-test with an LLM generator.
- The ToS and heuristic-synthesis results suggest a division of labour that is classical in
  spirit: the LLM contributes domain knowledge once, as an inspectable symbolic artefact
  (code, heuristic, model), and the search that uses it carries the guarantee. This is
  Newell and Simon's heuristic-search picture of intelligence [@newell1976computer] with a
  new source for the heuristics.

#### Gaps
- No controlled study was found that measures how often LLM-acquired critics or domain
  models are wrong in ways that VAL-style checking cannot detect (silent model errors), as
  opposed to syntactic errors.
- The LLM-Modulo travel and scheduling studies remain preprints or workshop papers; I found no
  peer-reviewed replication by another group using the same critic bank.

### KQ3. Other neurosymbolic systems: mathematics, logic, vision, program synthesis

#### Takeaway
Across domains the same pattern recurs. In AlphaGeometry the language model proposes only
auxiliary constructions, and all deduction is done by a symbolic engine; in AlphaProof every
proof is a Lean term checked by Lean's kernel; in FunSearch a programmatic evaluator scores
LLM-proposed programs; in Logic-LM, LINC, SatLM and PAL the LLM writes a formal
specification or program and a solver or interpreter derives the answer; in NS-VQA and NS-CL
a symbolic program is executed over a structured scene representation; in DreamCoder and ARC
program synthesis, candidate programs in a domain-specific language are executed and checked
against examples. The guarantee in each case belongs to the symbolic component and is
relative to the formal statement it is given.

#### Findings

30. AlphaGeometry pairs a language model, trained from scratch on 100 million synthetic
    theorems and proofs, with a symbolic engine combining a deductive database (DD)
    [@chou2000deductive] and an algebraic-reasoning module (AR). The model is fine-tuned to
    propose auxiliary constructions (new points), the "exogenous terms" that create infinite
    branching, while "all deduction proof steps" are delegated to DD + AR. On IMO-AG-30 it
    solved 25 of 30 problems; the previous best (Wu's method) solved 10, and the strongest
    baseline (DD + AR + human-designed heuristics) 18. Proofs are human-readable. [Marr:A]
    [Evidence:computational] [@trinh2024solving]
31. AlphaGeometry's ablation locates the contributions: DD alone solved 7, adding AR raised
    this to 14, and the language model's constructions added 11 more. GPT-4 asked for full
    natural-language proofs solved 0 of 30. Problems were translated into a specialised
    geometry language, and inequality and combinatorial geometry problems cannot be
    translated. [Marr:A] [Evidence:computational] [@trinh2024solving]
32. Re-examining IMO-AG-30, Sinha et al. found Wu's algebraic method alone solves 15
    problems; Wu's method plus DD + AR solves 21 on a CPU laptop in five minutes per problem,
    and AlphaGeometry plus Wu's method solves 27 (preprint, "work in progress"). [Marr:A]
    [Evidence:computational] [@sinha2024wus]
33. AlphaGeometry2 extended the geometry language (coverage of IMO 2000-2024 geometry
    problems from 66% to 88%), strengthened the symbolic engine and replaced the language
    model with a Gemini-based one, raising the solve rate on those problems from 54% to 84%
    (preprint). [Marr:A] [Evidence:computational] [@chervonyi2025gold]
34. AlphaProof is an AlphaZero-inspired agent, descended from AlphaGo's combination of
    Monte Carlo tree search with policy and value networks [@silver2016mastering], that
    searches for formal proofs in Lean 4 [@demoura2021lean] [corrected by verifier]. A Gemini-based formaliser converted about
    1 million natural-language problems into about 80 million formal Lean statements for
    reinforcement-learning practice; for the hardest problems a test-time procedure generates
    and learns from related variants. At IMO 2024 it solved three of the five non-geometry
    problems, including the hardest, which with AlphaGeometry 2 on the geometry problem gave
    a silver-medal-equivalent score after multi-day computation. [Marr:A]
    [Evidence:computational] [@hubert2025olympiad]
35. AlphaProof's guarantee and its limits are explicit in the paper: soundness is
    "guaranteed by Lean's kernel", every proof or disproof undergoes a final independent
    kernel check "assuming the soundness of the Lean kernel and the declared axioms", the five
    IMO 2024 non-geometry problems were "manually formalized in Lean by experts" after
    release, and the evaluation benchmarks were also manually formalised. Errors in
    autoformalised training statements cannot produce an unsound proof of a target
    statement; they only affect what is practised. [Marr:C] [Evidence:formal]
    [@hubert2025olympiad]
36. Autoformalisation is the bottleneck these systems avoid by hand-formalising targets: an
    early LLM study translated 25.3% of competition problems perfectly into Isabelle/HOL
    [@wu2022autoformalization], and Draft-Sketch-Prove showed that LLM-written formal proof
    sketches guide an automated prover (20.9% to 39.3% on competition problems), with the
    prover, not the sketch, certifying the proof [@jiang2023draft]. [Marr:A]
    [Evidence:computational]
37. FunSearch pairs a pretrained LLM with a "systematic evaluator" in an evolutionary search
    over programs; it found cap-set constructions larger than the best known and new online
    bin-packing heuristics. The evaluator, not the LLM, certifies that a discovered object
    meets the specification. [Marr:A] [Evidence:computational]
    [@romeraparedes2024mathematical]
38. Logic-LM has the LLM translate a problem into one of four formal languages, each with a
    deterministic solver (logic programming with Pyke, first-order logic with Prover9,
    constraint satisfaction with python-constraint, SMT with Z3), and uses solver error
    messages for self-refinement. Across ProofWriter, PrOntoQA, FOLIO, LogicalDeduction and
    AR-LSAT it reported average gains of 39.2% over standard prompting and 18.4% over CoT.
    Self-refinement raised the rate of executable formalisations, but accuracy plateaued
    because solver errors expose syntactic, not semantic, mistranslations; execution rates
    were near-complete on synthetic datasets and much lower on the expert-written FOLIO and
    AR-LSAT. Advantages over CoT grew with required reasoning depth. [Marr:A]
    [Evidence:computational] [@pan2023logiclm]
39. LINC casts the LLM as a semantic parser into first-order logic and Prover9 as the
    reasoner, aggregating several sampled formalisations by majority vote. On ProofWriter,
    15.5B-parameter StarCoder+ with LINC beat GPT-3.5 and GPT-4 with CoT by 38 and 10 points;
    GPT-4 with LINC beat GPT-4 CoT by 26 points on ProofWriter and was comparable on FOLIO.
    LINC and CoT fail on different items, so their failure modes are complementary.
    [Marr:A] [Evidence:computational] [@olausson2023linc]
40. SatLM has the LLM write a declarative specification and an automated theorem prover
    derive the answer, which "can guarantee the correctness of the answer with respect to the
    parsed specification" [@ye2023satlm]; PAL offloads solution steps to a Python
    interpreter [@gao2023pal]; Faithful CoT pairs an LLM translator with a deterministic
    solver so that the reasoning chain is by construction a faithful explanation of the
    answer [@lyu2023faithful]. [Marr:A] [Evidence:computational]
41. NS-VQA recovers a structural scene representation from an image and a program from a
    question, then executes the program symbolically on the scene, reaching 99.8% on CLEVR
    [@johnson2017clevr] with high data efficiency and a fully inspectable execution trace.
    [Marr:A] [Evidence:computational] [@yi2018neuralsymbolic]
42. NS-CL learns visual concepts, word meanings and semantic parsing jointly from images
    paired with questions and answers, by executing symbolic programs over an object-based
    latent scene representation; it generalises to new attributes, compositions, scenes and
    program domains. Kautz cites it as the prototype of his "Neuro | Symbolic" category.
    [Marr:A] [Evidence:computational] [@mao2019neurosymbolic; @kautz2022third]
43. DreamCoder solves tasks by writing programs in a domain-specific language that it
    extends with new symbolic abstractions, alternating with training a network to guide
    program search. It rediscovered basics of functional programming, vector algebra and
    classical physics laws, building multi-layered, interpretable libraries reusable on new
    tasks. [Marr:A] [Evidence:computational] [@ellis2021dreamcoder; @ellis2023dreamcoder]
44. ARC. ARC-AGI was designed to measure skill acquisition on novel tasks
    [@chollet2019measure]. ARC Prize 2024 raised the private-set state of the art from 33% to
    55.5%, driven by "deep learning-guided program synthesis and test-time training"
    [@chollet2024arc]; inductive program synthesis (inferring a Python program) and
    transduction (directly predicting outputs) solve different problems, with induction
    better at precise computation and composing multiple concepts, and their ensemble
    approaches human-level performance on ARC [@li2025combining]. In 2025 the top
    Kaggle score on ARC-AGI-2 was 24%, and the report identifies per-task "refinement loops"
    (iterative program optimisation guided by a feedback signal) as the defining theme, with
    frontier-model performance constrained by knowledge coverage (non-peer-reviewed
    technical reports) [@chollet2026arc]. [Marr:A] [Evidence:computational]
45. Program synthesis over a symbolic DSL links this engineering literature to the
    "languages of thought" programme in cognitive science, in which human concept learning
    is modelled as finding short programs in a mental language (cross-reference 01, 06).
    [Marr:C/A] (link: the claim that one program-description format underlies both)
    [Evidence:review] [@dehaene2022symbols; @ellis2023dreamcoder]

#### Inferences
- In every high-performing system here, the component that performs deduction or
  validation is symbolic, discrete and rule-governed, and the neural component supplies
  candidates (constructions, tactics, programs, formalisations) to it. The neural
  component's errors cost completeness or efficiency, not soundness, except where the
  neural component writes the formal statement itself.
- The AlphaGeometry ablation and Sinha et al. jointly show that the symbolic engine does the
  majority of the solving on IMO-AG-30 and that a stronger symbolic method (Wu's) closes much
  of the gap; the learned component's distinctive contribution is the search over
  auxiliary constructions, a generative step that classical geometry provers handled with
  hand-written heuristics.

#### Gaps
- AlphaGeometry, AlphaGeometry2 and AlphaProof were evaluated on benchmarks constructed by
  their developers or hand-formalised by experts. I found no independent replication of the
  IMO 2024 AlphaProof results on newly formalised problems.
- No peer-reviewed version of the AlphaGeometry2 report was found; the Sinha et al. note
  appeared only as a workshop paper (NeurIPS 2024 MATH-AI workshop), not in a journal or
  main-track proceedings [corrected by verifier].

### KQ4. Taxonomies and programmatic statements

#### Takeaway
Kautz's six-way taxonomy distinguishes neurosymbolic systems by where the symbolic
component sits (subroutine, coroutine, training-data generator, template inside the network,
or engine embedded in a neural controller). Garcez and Lamb present neurosymbolic AI as a
"third wave" defined by principled integration of learning with symbolic knowledge
representation and reasoning. Marcus argues for hybrid architectures with explicit symbolic
operations over variables. Smolensky proposes compositional structure realised inside neural
vector computation. Kambhampati's LLM-Modulo adds a generate-test-critique design in which
the symbolic part is a bank of verifiers rather than a solver.

#### Findings

46. Kautz names six designs: (1) "Symbolic Neuro symbolic", the standard pipeline from
    symbol inputs to symbol outputs; (2) "Symbolic[Neuro]", a neural pattern-recognition
    subroutine inside a symbolic problem solver, with AlphaGo (Monte Carlo tree search with a
    neural evaluation function [@silver2016mastering]) as prototype; (3) "Neuro | Symbolic",
    a network converting non-symbolic input into a symbolic structure processed by a symbolic
    reasoner, with NS-CL as example; (4) "Neuro: Symbolic → Neuro", a network trained on
    data generated by symbolic rules, with Lample and Charton's symbolic integration
    [@lample2020deep] as example; (5) "Neuro_{Symbolic}", symbolic rules turned into
    templates for network structure, such as tensor-product representations and logic tensor
    networks; and (6) "Neuro[Symbolic]", a symbolic reasoning engine embedded inside a neural
    engine, which he judges most promising. [Marr:A] [Evidence:review] [@kautz2022third]
47. Kautz explicitly limits the cognitive claim of Neuro[Symbolic]: although inspired by
    dual-process models, "it certainly does not model the brain at what Marr called the
    implementation level" and "may even differ at the algorithmic level". He also proposes
    that System 1 could be trained on the symbolic engine's input-output pairs and invoke it
    less often over time. [Marr:A/I] (link: the claim disavows implementational and
    possibly algorithmic equivalence) [Evidence:theoretical] [@kautz2022third]
48. Garcez and Lamb define the "third wave" as integrating neural learning with symbolic
    knowledge representation and logical reasoning "in a principled way", arguing from 20
    years of neural-symbolic computing that such integration addresses trust, safety,
    interpretability and accountability; the earlier methodological statement names
    representation, extraction, reasoning and learning as the main characteristics of a
    neural-symbolic system, calling the representation of symbolic knowledge in networks
    its "cornerstone" [corrected by verifier].
    [Marr:A] [Evidence:review] [@garcez2023neurosymbolic; @garcez2019neuralsymbolic]
49. Marcus's programme (non-peer-reviewed) proposes four steps toward robust AI: hybrid
    neurosymbolic architectures, large-scale abstract knowledge, reasoning over that
    knowledge, and cognitive models; it rests on his earlier argument that operations over
    variables must be represented explicitly [@marcus2020next; @marcus2001algebraic]. Kautz
    notes that Marcus and Davis are "in violent agreement" with deep learning researchers
    about the need to understand how to combine neural and symbolic approaches [@kautz2022third;
    @marcus2019rebooting]. [Marr:C/A] [Evidence:theoretical]
50. Smolensky and colleagues propose "neurocompositional computing", in which compositional
    structure is represented and processed within neural vector spaces (tensor-product
    representations), as the resolution of the "Central Paradox of Cognition"; this places
    symbols at the representational level of a neural system rather than in a separate
    module (cross-reference 08, 12). [Marr:A/I] (link: the claim that vector operations
    implement symbolic composition) [Evidence:theoretical] [@smolensky2022neurocompositional]
51. Kambhampati et al. position LLM-Modulo against two extremes: claims that LLMs plan with
    the right prompting, and the view that LLMs are only format translators for external
    solvers, noting that this one-directional pipeline has been given "the undeserved badge
    of neuro-symbolic architecture"; in their view LLMs contribute candidate plans, domain models and critics, while correctness comes
    from verifiers. [Marr:A] [Evidence:theoretical] [@kambhampati2024position]
52. The formal-linguistic versus functional-competence dissociation of Mahowald et al. gives
    a cognitive-science rationale for the same division of labour: LLMs as interfaces to
    language and specialised modules for reasoning (cross-reference 10). [Marr:C]
    [Evidence:review] [@mahowald2024dissociating]

#### Inferences
- Mapping the systems onto Kautz's scheme: AlphaGo and AlphaProof are Symbolic[Neuro]
  (search and kernel-checked proof in charge, network as policy and value); NS-VQA and NS-CL
  are Neuro | Symbolic; LLM+P, Logic-LM, LINC, SatLM and PAL are pipelines of the Neuro |
  Symbolic type with language rather than pixels as input; AlphaGeometry is Symbolic[Neuro]
  (the symbolic engine runs; the model is called at branching points) and also uses Neuro:
  Symbolic → Neuro training (synthetic proofs generated by the engine). LLM-Modulo does not
  fit cleanly: the LLM is a generator inside a symbolic test loop, so it is closest to
  Symbolic[Neuro] with the neural part as a candidate generator rather than an evaluator.
- Kautz's disavowal (finding 47) matters for this review: these taxonomies classify
  engineering architectures, and none of them is offered as an algorithmic-level theory of
  human reasoning. Their bearing on cognitive science is indirect, through the claim that
  reliable reasoning requires a component with symbolic, verifiable operations.

#### Gaps
- No empirical comparison was found that holds a task fixed and compares Kautz's six
  architecture types head-to-head.

### KQ5. Where reasoning lives, and what the symbolic component guarantees

#### Takeaway
In every architecture reviewed, truth-preserving inference with a guarantee is performed by
a discrete symbolic component: a plan validator, a classical planner, a first-order prover, an
SMT solver, a proof-assistant kernel, a deterministic program executor or a search procedure
over a code-defined state space. The neural component contributes proposals and
translations. The guarantees are of three kinds: soundness of returned outputs (LLM-Modulo,
FunSearch, AlphaProof), soundness and completeness relative to a formal model (LLM+P with
Fast Downward, ToS, SMT pipelines), and faithfulness of the answer to a formal specification
(Logic-LM, LINC, SatLM, Faithful CoT). None of them guarantees that the formal model or
specification matches the natural-language problem; that step remains the unverified
interface.

#### Findings

53. Location of the guarantee, system by system [Marr:C] [Evidence:formal]:

    | System | Neural role | Symbolic role | Guarantee | Relative to | Unverified link |
    |---|---|---|---|---|---|
    | LLM-Modulo (VAL critic) [@kambhampati2024position] | generate candidate plans; help write models and critics; reformulate | hard critics (VAL, constraint checkers); meta-controller | soundness of returned plans; no completeness | critics' domain models | LLM-built or human-built models and critics |
    | LLM+P [@liu2023llmp] | NL to PDDL problem file; plan to NL | Fast Downward search | correct, and optimal with optimal configuration; complete within time bound | human domain file plus LLM problem file | problem-file translation (finding 25) |
    | Guan et al. [@guan2023leveraging] | write PDDL domain model; translate goals; mediate feedback | PDDL validators; Fast Downward (configuration not reported) | soundness of returned plans for the corrected model; completeness not claimed [corrected by verifier] | corrected model and LLM-translated goals | residual model errors; goal translation |
    | ToS / AutoToS [@katz2024thought; @cao2026automating] | write successor and goal-test code | BFS/DFS over code-defined space | sound and complete if code is correct | code, checked by unit tests | test coverage |
    | SMT travel planner [@hao2025large] | formalise query as constraints | SMT solver | sound and complete for satisfiability; unsat cores | formal encoding | query formalisation |
    | AlphaGeometry [@trinh2024solving] | propose auxiliary constructions | DD + AR deduction | each step is a rule application in the engine | translated statement; engine's rule set | manual translation |
    | AlphaProof [@hubert2025olympiad] | propose tactics; autoformalise practice problems | Lean kernel | proof term type-checks | formal statement; kernel and axioms | manual formalisation of targets |
    | FunSearch [@romeraparedes2024mathematical] | propose programs | evaluator | discovered constructions meet the specification | evaluator's specification | none for the object; heuristics' generality is empirical |
    | Logic-LM / LINC / SatLM [@pan2023logiclm; @olausson2023linc; @ye2023satlm] | NL to formal logic or constraints | Pyke, Prover9, python-constraint, Z3 | answer follows from formal premises | parsed specification | semantic parse |
    | NS-VQA / NS-CL [@yi2018neuralsymbolic; @mao2019neurosymbolic] | perception; question parsing | program executor | execution is deterministic and transparent | recovered scene and program | perception and parsing |
    | DreamCoder / ARC synthesis [@ellis2021dreamcoder; @li2025combining] | guide program search | DSL interpreter; check on examples | consistency with training examples | demonstration pairs | generalisation to test inputs |

54. Soundness in LLM-Modulo is inherited from the hard critics and completeness depends on
    the generator, by the framework's own account; Thought of Search was proposed precisely
    because most LLM-planning methods give up both. [Marr:C] [Evidence:theoretical]
    [@kambhampati2024position; @katz2024thought]
55. Proof assistants give the strongest guarantee in this set, but only for the formal
    statement: AlphaProof's IMO targets were formalised by humans, and its own
    autoformaliser produced the practice corpus, not the targets. [Marr:C] [Evidence:formal]
    [@hubert2025olympiad]
56. Where the LLM writes the formal statement, guarantees attach to the wrong object when it
    errs: Planetarium's 24.8% semantic correctness for syntactically valid, solvable PDDL,
    Logic-LM's semantic mistranslations that solver feedback cannot repair, and LLM+P's
    failures from missing initial conditions are all of this kind. [Marr:C]
    [Evidence:computational] [@zuo2025planetarium; @pan2023logiclm; @liu2023llmp]
57. The cost asymmetry is large: on PlanBench, Fast Downward solved 600 of 600 instances on
    each of the standard Blocksworld, Mystery Blocksworld and randomised-Mystery sets with a
    guarantee, in about 0.27 s on average (no planner run is reported on the 110 larger or
    the unsolvable instances), against 40 to 111 s per instance and a reported $42.12 per
    100 instances for o1-preview without a guarantee. [Marr:A] [Evidence:computational]
    [@valmeekam2024llms]

#### Inferences
- The guarantee always lives in a component whose operations are discrete, formally
  specified and apply uniformly to any input of the right type, that is, in the component
  that meets the charter's criteria for symbolic computation (operations over variables,
  structure-sensitive inference). The evidence of this note is architectural rather than
  psychological: it shows where engineers must put such a component to obtain reliability,
  which is consistent with, but does not by itself establish, the classical claim that
  minds that reason reliably contain one [@fodor1988connectionism; @newell1976computer].
- What the neural component adds, in every case examined, is the generative step that the
  symbolic component cannot do efficiently on its own: auxiliary constructions, tactic
  choice, candidate plans, heuristics, natural-language-to-formal translation. These are
  exactly the steps (exogenous term generation, choice of representation) that classical AI
  also found hardest to automate.

#### Gaps
- No source quantified, across systems, how much of end-to-end error comes from the
  formalisation step versus the generator's failure to propose a valid candidate.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| valmeekam2023planbench | PlanBench: IPC-style planning tasks checked by a plan validator | LLMs (GPT-3 to GPT-4 era) | Domains and test cases (generation, verification, replanning, generalisation) | LLM performance "falls quite short" on plan generation and related tasks | Planning competence can be tested by mechanical validity, separating it from common-sense retrieval | C/A | replicated (re-run on later models by the same group: valmeekam2024llms) |
| valmeekam2023planning | Autonomous vs LLM-Modulo planning; Mystery Blocksworld | GPT-4, GPT-3.5 and earlier; 50 human participants | Obfuscate names with structure fixed; VAL back-prompting; LPG seeding | ~12% autonomous average; Blocksworld 34.6% vs Mystery 0.16% zero-shot; VAL loop 82% BW, 10% Mystery; humans 78% on BW | Success depends on surface names, not on the domain model; correctness comes from the verifier | A | replicated (same group, later models) |
| stechly2024chain | CoT demonstrations of graded specificity on scalable problems | GPT-4, Claude-3-Opus, GPT-4-Turbo | Prompt generality; problem size beyond examples | Gains only with narrow prompts; decay with size; arithmetic steps correct but long problems fail | No in-context acquisition of a general procedure | A | single study (NeurIPS 2024) |
| stechly2025self | Self-critique vs sound external verification | GPT-4 | LLM vs sound verifier; feedback detail; resampling ablation | Self-critique lowers accuracy; sound verifier raises it; resampling keeps most gains | Verification must be performed by a sound procedure; the LLM does not verify | A | replicated in direction (huang2024large) |
| valmeekam2024llms | PlanBench on LRMs | o1-preview, o1-mini; 10 LLMs | Standard, obfuscated, larger and unsolvable instances | 97.8% BW, 52.8% Mystery; 23.63% on 20-40-step plans; poor unsolvability detection | Large gains without guarantees; collapse with length | A | single study (preprint); extended in valmeekam2025systematic |
| valmeekam2025beyond | Training on correct vs corrupted A* traces | Transformers trained from scratch | Trace semantics corrupted; RL post-training | Corrupted traces perform similarly; trace validity does not track accuracy | Intermediate tokens need not be derivations | A | single study (TMLR) |
| kambhampati2024position | LLM-Modulo generate-test-critique architecture | n/a (framework) | n/a | Soundness from hard critics; completeness from generator | Guarantees must live in a symbolic verifier | A | contested (see Challenges) |
| gundawar2024robusta | LLM-Modulo on TravelPlanner | GPT-4-Turbo, GPT-3.5-Turbo | Critic banks (format, hard, common-sense) | 4.4% to 20.6% final pass (GPT-4-Turbo) | Critics convert unconstrained generation into sound output | A | single study (workshop preprint) |
| liu2023llmp | LLM translates to PDDL; classical planner plans | GPT-4 | LLM-as-planner vs LLM+P | LLM+P correct on 85-100% of tasks in five of seven domains and 0-20% in two; optimal on about 46% of tasks; LLM alone mostly infeasible [corrected by verifier] | Planning belongs to the symbolic search | A | single study (preprint) |
| zuo2025planetarium | Semantic equivalence of generated PDDL | GPT-4o and others | Parseable vs solvable vs semantically correct | 96.1% / 94.4% / 24.8% for GPT-4o | Translation is the unverified interface | C | single study (NAACL 2025) |
| katz2024thought | LLM writes successor and goal-test code for sound, complete search | GPT-4-class LLMs | Code-defined search vs LLM-in-the-loop search | 100% on four datasets with few calls | Soundness and completeness come from search over a formal state space | A | replicated (automated version, cao2026automating) |
| trinh2024solving | AlphaGeometry: LM proposes constructions, DD + AR deduces | n/a (IMO-AG-30) | Ablation of AR and LM | 25/30; DD 7, DD+AR 14, +LM 25; GPT-4 0 | Deduction is symbolic; learning addresses exogenous term generation | A | contested (sinha2024wus: symbolic baseline 21/30) |
| hubert2025olympiad | AlphaProof: RL search over Lean proofs | n/a (IMO 2024, formal benchmarks) | Autoformalised practice; test-time RL | 3/5 non-geometry IMO 2024 problems; kernel-checked | Guarantee from the proof kernel relative to human-formalised statements | A/C | single study |
| pan2023logiclm | LLM formalises; solver infers; solver errors drive refinement | GPT-3.5, GPT-4 | Standard vs CoT vs solver | +39.2% vs standard, +18.4% vs CoT on average | Inference faithful to formalisation; semantic parse is the weak point | A | replicated in direction (olausson2023linc) |
| olausson2023linc | LLM as semantic parser; Prover9 as reasoner | StarCoder+, GPT-3.5, GPT-4 | LINC vs CoT | +38 / +10 points over GPT-3.5 / GPT-4 CoT on ProofWriter | Small model plus prover beats large model reasoning in text | A | replicated in direction (pan2023logiclm) |
| yi2018neuralsymbolic | NS-VQA: scene graph plus program execution | n/a (CLEVR) | Symbolic executor vs end-to-end nets | 99.8% CLEVR; data-efficient; transparent | Structured representations plus symbolic execution generalise and are inspectable | A | replicated (mao2019neurosymbolic extends) |
| ellis2021dreamcoder | Wake-sleep library learning over a DSL | n/a (multiple programming and graphics domains) | Library growth plus learned search guidance | Rediscovers functional-programming and physics concepts | Concept growth as accretion of symbolic abstractions | A | single study (journal version ellis2023dreamcoder) |
| chollet2024arc | ARC Prize 2024 | Competition entries | Novel abstract tasks | 33% to 55.5% via program synthesis and test-time training | Few-shot novelty favours program search with checking | A | single study (non-peer-reviewed report) |

## Challenges and responses

1. **o1-class models narrowed the gap.** o1-preview's jump to 97.8% on Blocksworld and
   52.8% on Mystery Blocksworld [@valmeekam2024llms] challenges any reading of the 2023
   results as a fixed architectural ceiling. Response from the same group: accuracy still
   falls sharply with plan length, unsolvability is poorly detected, cost is high, and there
   is no guarantee; combining LRMs with verifiers (LRM-Modulo) is still needed for
   correctness [@valmeekam2024llms; @valmeekam2025systematic]. They also argue that the
   intermediate tokens behind the gains need not be derivations [@valmeekam2025beyond;
   @kambhampati2025stopa]. A related dispute over reasoning-model collapse on puzzles
   [@shojaee2025illusion] is covered in 09.
2. **Prompting without verifiers.** AoT+ prompting reports state-of-the-art results on
   Blocksworld, Logistics and two inductive-reasoning benchmarks "all autonomously", matching
   or outperforming prior methods including LLM-Modulo, and exceeding the 78% human
   Blocksworld baseline only with GPT-4 or Claude (82%) [corrected by verifier]
   [@sel2025llms]. The instance sets behind these comparisons differ or are not reported.
   Sel et al. say their setups "closely follow" Valmeekam et al. and that they ran LLM-Modulo
   with its code base, but they do not state how many or which instances they evaluated.
   Their GPT-4 LLM-Modulo figures (82% Blocksworld, 70% Logistics) equal Valmeekam et al.'s
   results on 50 instances per domain that GPT-4 had already failed in one-shot mode, and
   the human baseline gave each of 50 participants one instance drawn from the
   600-instance set [@sel2025llms; @valmeekam2023planning]. The equal 82% Blocksworld scores
   of AoT+ and LLM-Modulo with GPT-4 are therefore not a like-for-like comparison
   [corrected by verifier]. A Google DeepMind study reports that many-shot
   in-context learning and, more strongly, fine-tuning on optimal plans improve planning, but
   its out-of-distribution probes show steep drops on larger instances (a model fine-tuned on
   3-7-block Blocksworld solved 96.3% in distribution and 34.2% of 8-20-block instances;
   trained on 1-2-package Logistics, 99.8% against 10.8% on 3-5 packages) (preprint)
   [corrected by verifier] [@bohnet2024exploring]. Response: no direct reply by the
   Kambhampati group was found. The relevant published counter-evidence is that CoT-style gains in Blocksworld depend on
   problem-specific demonstrations and decay with size [@stechly2024chain], and that
   performance tracks exemplar-query similarity [@verma2024brittle]; whether AoT+ survives
   obfuscation and scaling to 20-40-step instances has not, to my knowledge, been tested.
3. **Transformers can learn to search.** Searchformer, trained on A* search dynamics, solved
   unseen Sokoban puzzles optimally 93.7% of the time with up to 26.8% fewer search steps than
   the A* used for training (COLM 2024) [@lehnert2024beyond]. This is a challenge to the claim
   that networks cannot plan. Response: training on formally verifiable traces does not make
   the traces faithful (corrupted traces work about as well) [@valmeekam2025beyond], and
   Searchformer's outputs still carry no guarantee; the symbolic camp's point is about the
   locus of guarantees, not about whether search behaviour can be approximated.
4. **The symbolic component may be doing even more than claimed.** For AlphaGeometry, Wu's
   method plus DD + AR reached 21/30 without any learned component, and combining it with
   AlphaGeometry reached 27/30 (preprint) [@sinha2024wus]. This complicates the attribution of
   AlphaGeometry's success to learning, in the direction that strengthens the symbolic
   reading. A further qualification: the IMO-AG-30 problems were translated into a
   specialised language by the developers [@trinh2024solving].
5. **Is LLM-Modulo "really" neurosymbolic or just generate-and-test?** Katz et al. argue
   that LLM-in-the-loop methods (they discuss Tree of Thoughts and related designs) sacrifice
   soundness and completeness and waste compute, and that LLMs should instead write the search
   components once [@katz2024thought]. LLM-Modulo keeps soundness but not completeness
   [@kambhampati2024position]. The two positions agree on where the guarantee must live and
   disagree on how much search the LLM should be trusted to drive.
6. **Translators are not reasoners, but translation is hard.** Logic-LM and LINC show large
   gains [@pan2023logiclm; @olausson2023linc], but semantic mistranslation remains the main
   error source [@pan2023logiclm; @zuo2025planetarium]. This challenges strong readings of
   "faithful reasoning": the reasoning is faithful to the parse, not to the problem.
   Response: Guan et al. and the LLM-Modulo authors move human effort to one-off model
   correction [@guan2023leveraging; @kambhampati2024position]; AlphaProof keeps targets
   human-formalised [@hubert2025olympiad].
7. **Symbolic-camp critique of a Neuro: Symbolic → Neuro claim.** Lample and Charton
   reported a sequence model outperforming computer algebra systems on symbolic integration
   [@lample2020deep]. Davis replied (non-peer-reviewed) that the system handles only a
   limited subset of problems and that the test set has built-in biases, so the claim to
   outperform Mathematica "needs to be very much qualified" [@davis2019use].
8. **Failed and partial results inside the neurosymbolic camp.** LLM-Modulo with VAL lifted
   Mystery Blocksworld to only 10% [@valmeekam2023planning]: when the generator has no useful
   prior for a domain, a sound verifier cannot create success, only prevent error. The
   travel-planning gains (20.6%) leave most queries unsolved [@gundawar2024robusta], and a
   pure formalise-and-solve SMT approach reports much higher success on the same benchmark
   [@hao2025large].

## Internal debates

- **Explicit symbolic modules versus neural implementation of symbols.** Marcus calls for
  hybrid architectures with explicit symbol manipulation [@marcus2020next;
  @marcus2001algebraic]; Smolensky argues for compositional structure realised in neural
  vector computation [@smolensky2022neurocompositional]; Garcez and Lamb emphasise
  principled injection and extraction of symbolic knowledge in networks
  [@garcez2023neurosymbolic; @garcez2019neuralsymbolic]. The systems reviewed here
  (LLM-Modulo, LLM+P, AlphaProof, Logic-LM) are all of the explicit-module kind; none uses
  neurally implemented symbols for its guaranteed step. Fodor and Pylyshyn allowed
  connectionism only as an implementation of a classical architecture
  [@fodor1988connectionism]; in the modular systems the neural component is not an
  implementation of the symbolic one but a separate proposal generator, which is a different
  relation from the one they discussed (cross-reference 08, 13).
- **What role for the LLM?** Kambhampati et al. reject the "translator only" view and give
  LLMs roles as generators of candidates, models and critics [@kambhampati2024position];
  LLM+P, LINC and Logic-LM confine the LLM to translation [@liu2023llmp;
  @olausson2023linc; @pan2023logiclm]; ToS and heuristic synthesis confine it to writing
  symbolic artefacts once [@katz2024thought; @correa2025classical]. These are disagreements
  about where approximate knowledge enters, not about where guarantees come from.
- **Soundness only, or soundness and completeness?** LLM-Modulo accepts incompleteness for
  flexibility and expressiveness beyond PDDL [@kambhampati2024position]; Katz et al. insist
  on both properties and on efficiency [@katz2024thought].
- **Program synthesis as the core of intelligence.** Chollet's formalism treats the
  "intelligent system" as a program-synthesis engine whose output is a "skill program", and
  he says it "encourages interest in program synthesis" [@chollet2019measure, sec. II.2.3,
  p. 42]. He calls ARC "perhaps best understood as a program synthesis benchmark" and
  sketches a hypothetical solver that searches a DSL hard-coding Core Knowledge priors and
  ranks candidate programs by simplicity or likelihood, a criterion that "may be trained" on
  earlier solutions [@chollet2019measure, sec. III.1.4, pp. 52-53]. The ARC Prize 2024
  report recasts this as using "deep learning models to guide a discrete program search
  process", attributing the detailed proposal to a 2020 talk, and reports that such
  guided synthesis did not yet decisively beat brute-force DSL search (both in the 40%
  range) [@chollet2024arc, sec. 3.1] [corrected by verifier]. On ARC, program induction and
  direct neural transduction solve different problems and do best as an ensemble
  [@li2025combining; @chollet2024arc, sec. 3.3] [corrected by verifier]; Kautz instead favours a symbolic
  engine embedded in a neural controller that learns to call it less often
  [@kautz2022third]. Both place discrete programs at the centre; they differ on whether
  expertise means compiling symbolic results into the network (Kautz's Neuro: Symbolic →
  Neuro) or growing a symbolic library (DreamCoder) [@ellis2021dreamcoder].
- **Do these architectures say anything about minds?** Kautz disclaims implementational
  and possibly algorithmic fidelity [@kautz2022third]; Kambhampati frames LLM-Modulo as
  engineering but invokes the System 1 / System 2 analogy [@kambhampati2024position]. Within
  the symbolic tradition, the program-synthesis line connects most directly to cognitive
  theory through the "language of thought as programs" view [@dehaene2022symbols]
  (cross-reference 01, 13).

## Open questions

- If Mystery Blocksworld and its 20-40-step variants were given to human participants with
  the PDDL domain description, would humans show the same name-dependence as LLMs, or would
  their performance track the domain model? (A matched human study would settle whether the
  obfuscation test is diagnostic of symbolic planning in humans as well as machines.)
- For LLM-acquired PDDL models and critics, what fraction of errors are semantic (model
  admits invalid plans or forbids valid ones) and are not detectable by validators? A study
  using Planetarium-style equivalence checking on LLM-written domain models, not only problem
  files, would answer this.
- Does an LRM trained on validator-filtered traces generalise to plan lengths and
  obfuscations outside its training distribution at the rate a classical planner does, when
  contamination is controlled by generating new domains? A benchmark of procedurally
  generated novel domains with matched PDDL semantics would test it.
- Can the completeness gap of LLM-Modulo be bounded? For a fixed domain, an experiment
  could measure the probability that the generator never proposes a valid plan within k
  rounds as a function of plan length, against the completeness of a classical planner.
- In AlphaGeometry-style systems, how much of the learned constructor's contribution can be
  replaced by stronger symbolic methods (Wu's method, Gröbner bases) under equal compute? An
  ablation at matched compute budgets on a fresh, independently translated problem set would
  settle it.
- In Kautz's Neuro: Symbolic → Neuro regime, does a network trained on a symbolic engine's
  outputs acquire the engine's systematic generalisation, or only its in-distribution
  behaviour? Training on solver outputs and testing on held-out structural compositions
  (cross-reference 09) would test it.

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual items R54, R55 and R56 of
`workflows/residuals_triage_2026-12-07.json`. No new works were added, so no `_p90`
verification file was created. The checks are recorded in place in the existing records:
`bibliography/verification/11_neurosymbolic_planning_p2.json` (Chollet 2019, fidelity
changed from supported to partially for the internal-debates claim as first stated; ARC
Prize 2024 report, full-text detail added), `_p3` (Marcus 2020 and Kautz 2022, passages for
the new use below added), `_p1` (Guan et al. 2023, fidelity changed from supported to
partially; Valmeekam et al. 2023, instance-set detail added) and `_p4` (Sel et al. 2025,
instance-set detail added). Finding 24, the Guan et al. row of the table in finding 53,
Challenge 2 and the internal-debates entry on program synthesis were corrected in place.

**R54 (check). Chollet (2019) as a source for program search, and the reading of hybrids.**

- *What Chollet (2019) says (full text, arXiv:1911.01547 v2).* Intelligence is "a measure of
  its skill-acquisition efficiency over a scope of tasks, with respect to priors,
  experience, and generalization difficulty" [@chollet2019measure, sec. II.2.1, p. 27].
  [Marr:C] The formalism separates the "intelligent system", which Chollet identifies with
  a program-synthesis engine, from the "skill program" it outputs, and he says it
  "encourages interest in program synthesis" and proposes a metric that "penalises
  excessive reliance on experience or priors" [@chollet2019measure, sec. II.2.3, p. 42].
  He calls ARC "perhaps best understood as a program synthesis benchmark" and sketches a
  "hypothetical ARC solver": a DSL that hard-codes the Core Knowledge priors, generation of
  candidate programs that reuse earlier subprograms, and selection of the top three
  candidates "based on a criterion such as program simplicity or program likelihood (such
  a criterion may be trained on solution programs previously generated using the ARC
  training set)"; he adds that selecting the simplest program that fits the training pairs
  is not expected to generalise well [@chollet2019measure, sec. III.1.4, pp. 52-53].
  [Marr:A] [Evidence:theoretical]
- *What the 2024 report adds.* The ARC Prize 2024 report says that in 2019 Chollet
  suggested ARC "could be solved by leveraging deep learning models to guide a discrete
  program search process", and that this approach was described in detail in a 2020 talk.
  It reports that "deep learning-guided program synthesis does not currently decisively
  beat DSL-based brute-force program search", both scoring in the 40% range
  [@chollet2024arc, sec. 3.1]. [Marr:A] [Evidence:computational]
- *Outcome.* The earlier citation of both works for "discrete program search guided by
  learned intuition" was partially supported. The 2019 text supports program synthesis
  over a DSL with a candidate-ranking criterion that may be trained. In that passage it
  does not mention deep learning. The guidance-by-deep-learning reading is the 2024
  report's retrospective summary. The phrase "learned intuition" appears in neither source.
  The internal-debates entry was rewritten with section references and the guidance claim
  attributed to the 2024 report [corrected by verifier]. Chapter 11's "Compile or accrete?"
  sentence carries the same wording. The chapter stage should apply the same
  attribution. Chapter 09's "efficient program acquisition from minimal priors" is close to
  the "penalises excessive reliance on ... priors" passage. But Chollet's definition is
  stated relative to priors, and ARC deliberately assumes Core Knowledge priors
  [@chollet2019measure, sec. III.1.2], so "relative to priors" is the safer wording. Note 09
  is not edited here.
- *Counter-evidence to the program-synthesis reading (charter section 4.2).* Chollet wrote
  that ARC "does not appear to be approachable by any existing machine learning technique
  (including Deep Learning)" [@chollet2019measure, sec. III.1.4, p. 52]. By 2024
  transduction-only submissions (test-time-trained networks predicting outputs directly)
  scored around 40%, as did induction-only ones, and "only an ensemble of both can compete
  for the state of the art" [@chollet2024arc, sec. 3.3; @li2025combining]. The organisers
  also report that 49% of the ARC-AGI-1 private set was solved by at least one 2020
  brute-force program-search entry. They conclude that much of the dataset is "overly
  susceptible" to brute-force search and "does not carry a useful signal towards AGI"
  [@chollet2024arc, sec. 4.2]. Response from the program-synthesis side, in the same
  report: deep-learning-guided search is expected "to pull away from brute-force search",
  and ARC-AGI-2 was built in answer to these weaknesses [@chollet2024arc, secs. 3.1 and
  4.2]. [Marr:A] [Evidence:computational]
- *The Chapter 11 Section 10 sentence on reading the hybrids.* No verified source states
  the dichotomy in the terms used by note 20's internal-debates entry and Chapter 11
  ("symbols needed" versus "engineering conveniences that learned components may absorb").
  The framing, and the chapter's verdict that the first reading holds for guarantees while
  the second cannot be excluded for performance, are the review's inference and should be
  labelled so. Verified sources anchor each reading. Vindication: Marcus cites AlphaGo,
  where "Deep learning alone produces weaker play", Google Search with its Knowledge
  Graph, and OpenAI's Rubik's-cube solver as hybrids. He writes that the continued use of the
  Knowledge Graph "speaks both to the value of symbols and the value of hybrids"
  [@marcus2020next, sec. 2.1.2, pp. 17-18]. Absorption: Kautz's Neuro: Symbolic → Neuro
  design trains a network on a symbolic system's input-output pairs; of Lample and
  Charton's integrator he writes that the network "so thoroughly absorbed its lessons that
  it could simply guess the correct answer" [@kautz2022third, p. 119; @lample2020deep]. He
  proposes that a System 1 network trained on a solver's input/output pairs could "learn to
  invoke System 2 less frequently" [@kautz2022third, p. 120]. Marcus also reports the
  opposing view at second hand. He reports that Hinton likened hybrid models to "obsolete
  gasoline engines in the era of electric cars". He quotes Bengio's bet that "deep learning variants can
  achieve the form of symbolic-like computation which humans may actually perform but using
  a substrate very different from GOFAI" [@marcus2020next, secs. 2.1.3-2.1.4, pp. 20, 22].
  Symbolic camp's response: Davis replies that Lample and Charton's system handles "only a
  quite limited subset" of problems and that its test set has built-in biases
  [@davis2019use]. Marcus replies that one "can't take it for granted that any given neural
  network offers an alternative" to symbol manipulation. He says this can be settled only by
  mapping the network's components onto symbolic operations [@marcus2020next, sec. 2.1.4,
  p. 22]. Marcus (2020) and Davis (2019) are non-peer-reviewed. [Marr:A]
  [Evidence:theoretical]

**R55 (check). AoT+ and LLM-Modulo, both at 82% on Blocksworld with GPT-4.**

- *Outcome: the instance sets differ or are unreported, so the direct comparison was
  removed from Challenge 2 [corrected by verifier].* Valmeekam et al. tested VAL
  back-prompting on "a subset of the failed instances in the one-shot natural language
  prompt configuration using GPT-4": 50 failed instances per domain, at most 15 rounds,
  giving 41/50 (82%) on Blocksworld, 35/50 (70%) on Logistics and 5/50 (10%) on Mystery
  Blocksworld. Their human baseline gave each of 50 participants one Blocksworld instance
  "picked at random, from the set of 600 instances", and 39 (78%) produced a valid plan
  [@valmeekam2023planning, Sections 4 and 5.2, Table 4]. Sel et al. say their setups
  "closely follow" Valmeekam et al. and that "For LLM-Modulo frameworks, we use their
  code-base to evaluate their performance on various LLMs". Neither the main text nor
  Appendix A states how many or which Blocksworld and Logistics instances were evaluated
  [@sel2025llms, sec. 5.1]. In the GPT-4 column of their Table 3, LLM-Modulo scores 82%
  (Blocksworld) and 70% (Logistics) and CoT 35% and 14%. These equal Valmeekam et al.'s
  figures on the 50 previously failed instances (Table 4) and on 600 and 200 instances
  (Table 1: 214/600, 35.6%; 28/200, 14%). The paper does not say whether these cells were
  re-run or carried over. Several other cells (for example, LLM-Modulo with Claude at 19% on
  Blocksworld, AoT+ with GPT-4o at 73%) are odd percentages, which a 50-instance set cannot
  produce. So at least those cells come from a different, unreported set. The
  AoT+ 82% and the LLM-Modulo 82% are therefore not shown to be on the same instances. If
  the LLM-Modulo figure is Valmeekam et al.'s, it was obtained on instances GPT-4 had
  already failed, a harder selection. [Marr:A] [Evidence:computational] [@sel2025llms;
  @valmeekam2023planning]
- *Honesty note.* The correction removes a like-for-like claim. It does not remove the
  challenge: Sel et al. still report AoT+ matching or beating their own LLM-Modulo runs
  across four benchmarks and several models without an external verifier [@sel2025llms].
  The symbolic camp's response stands as stated in Challenge 2: no direct reply was found.
  The relevant counter-evidence is that CoT-style gains depend on problem-specific
  demonstrations and decay with problem size, and that AoT+ has not been tested on Mystery
  Blocksworld or on 20-40-step instances [@stechly2024chain; @verma2024brittle].
  The OpenReview discussion of Sel et al. could not be retrieved (access challenge), so any
  clarification given there was not checked.

**R56 (check). The guarantee for LLM-built PDDL models (Guan et al.).**

- *Outcome: completeness is not confirmed; the guarantee is soundness of returned plans for
  the corrected model [corrected by verifier].* Full text (arXiv:2305.14909 v2, the NeurIPS
  2023 paper) read. The abstract says the framework "enjoys the correctness guarantee
  offered by the external planners". Section 4.3 describes using "a standard
  domain-independent planner to reliably find a satisficing or even optimal plan". The
  experiments in Section 5.3 use Fast Downward, but the paper does not report its search
  configuration or time limits and makes no completeness claim. So the planner's
  guarantee, as reported, is that a returned plan is valid for the corrected domain model
  and the GPT-4-translated goal. [Marr:C] [Evidence:formal] [@guan2023leveraging]
- *Further correction from the full text.* Finding 24 had followed the abstract's
  "successfully solve 48 challenging planning tasks". The 48 tasks are 27 Household and 21
  Logistics tasks. Goals were translated into PDDL by GPT-4. Fast Downward with the
  LLM-acquired model found valid plans in 95% of Household and 100% of Logistics tasks,
  "the failures were only due to goal translation errors". GPT-4 planning alone reached 15%
  and 0%, and GPT-4 back-prompted by VAL with the LLM-acquired model reached 48% and 33%
  with at most 8 feedback rounds (Table 2). GPT-4's initial models for the three domains
  (41 actions) contained 59 errors as annotated by PDDL-expert graduate students, 53 of them
  in the 22-action Household model (Table 1). Correcting the 56 factual errors took 59
  feedback messages (Sections 5.1 and 5.2). Finding 24 and the
  finding 53 table row now give these figures and name goal translation as a second
  unverified link [corrected by verifier]. [Marr:A] [Evidence:computational]
  [@guan2023leveraging]

## Addendum: editorial sync (2026-12-08)

- Finding 57 (LLM-assisted; consistency with Chapter 11 Section 4 and evidence-matrix row E10-06): "Fast Downward solved every instance with a guarantee in a fraction of a second, against tens of seconds" replaced by 600 of 600 on each of the standard Blocksworld, Mystery Blocksworld and randomised-Mystery sets with a guarantee, in about 0.27 s on average, no planner run reported on the 110 larger or the unsolvable instances, against 40 to 111 s per instance for o1-preview (`valmeekam2024llms` record in `bibliography/verification/11_neurosymbolic_planning_p1.json`; arXiv 2409.13373 v1, Table 2 and the guarantees paragraph, re-read).
- Finding 11 (LLM-assisted; same sources and consistency target as finding 57): "Fast Downward solved every instance with a guarantee in about 0.27 s on average" replaced by 600 of 600 on each of the standard Blocksworld, Mystery Blocksworld and randomised-Mystery sets with a guarantee, in about 0.27 s on average, no planner run reported on the 110 larger or the unsolvable instances (`valmeekam2024llms` record in `bibliography/verification/11_neurosymbolic_planning_p1.json`; arXiv 2409.13373 v1, Table 2 and the guarantees paragraph).

## Sources

- [@bohnet2024exploring] Bohnet, B., Nova, A., Parisi, A. T., Swersky, K., Goshvadi, K., Dai, H., Schuurmans, D., Fiedel, N., & Sedghi, H. (2024). Exploring and benchmarking the planning capabilities of large language models. arXiv:2406.13094. preprint. verified (verifier: arXiv record matches, 9 authors, Google DeepMind; OpenReview shows the ICLR 2025 submission was rejected, no peer-reviewed version found; challenge claim qualified against Tables 2 and 4)
- [@bylander1994computational] Bylander, T. (1994). The computational complexity of propositional STRIPS planning. Artificial Intelligence, 69(1-2), 165-204. doi:10.1016/0004-3702(94)90081-7. verified (verifier: Crossref match; PSPACE-completeness of plan existence restated with this citation in Helmert 2006, JAIR 26)
- [@cao2026automating] Cao, D., Katz, M., Kokel, H., Srinivas, K., & Sohrabi, S. (2026). Automating Thought of Search: A journey towards soundness and completeness. Proceedings of the International Conference on Automated Planning and Scheduling, 36(1), 591-600. doi:10.1609/icaps.v36i1.42877 (preprint arXiv:2408.11326; student abstract at AAAI 2025, doi:10.1609/aaai.v39i28.35240). verified (verifier: Crossref match for the ICAPS and AAAI student-abstract DOIs)
- [@chervonyi2025gold] Chervonyi, Y., Trinh, T. H., Olšák, M., Yang, X., Nguyen, H., Menegali, M., Jung, J., Kim, J., Verma, V., Le, Q. V., & Luong, T. (2025). Gold-medalist performance in solving olympiad geometry with AlphaGeometry2. arXiv:2502.03544. preprint. verified (verifier: arXiv record, v3 December 2025; no peer-reviewed version found; claim checked against abstract)
- [@chollet2019measure] Chollet, F. (2019). On the measure of intelligence. arXiv:1911.01547. preprint. verified (verifier: arXiv record; claim checked against abstract; full text v2 read in the 2026-12-07 pass, secs. II.2.3 and III.1.4; internal-debates use corrected)
- [@chollet2024arc] Chollet, F., Knoop, M., Kamradt, G., & Landers, B. (2024). ARC Prize 2024: Technical report. arXiv:2412.04604. preprint, non-peer-reviewed technical report. verified (verifier: arXiv record; figures checked against abstract; full text v2 read in the 2026-12-07 pass, secs. 3.1, 3.3 and 4.2)
- [@chollet2026arc] Chollet, F., Knoop, M., Kamradt, G., & Landers, B. (2026). ARC Prize 2025: Technical report. arXiv:2601.10904. preprint, non-peer-reviewed technical report. verified (verifier: arXiv record, v1 15 January 2026; figures checked against abstract)
- [@chou2000deductive] Chou, S.-C., Gao, X.-S., & Zhang, J.-Z. (2000). A deductive database approach to automated geometry theorem proving and discovering. Journal of Automated Reasoning, 25(3), 219-246. doi:10.1023/A:1006171315513. verified (verifier: Crossref match; AlphaGeometry cites it as the deductive-database engine, ref. 10)
- [@correa2025classical] Corrêa, A. B., Pereira, A. G., & Seipp, J. (2025). Classical planning with LLM-generated heuristics: Challenging the state of the art with Python code. Advances in Neural Information Processing Systems 38 (NeurIPS 2025), 47040-47078. doi:10.52202/085713-1401 (preprint arXiv:2503.18809). verified (verifier: Crossref match; claim checked against abstract)
- [@davis2019use] Davis, E. (2019). The use of deep learning for symbolic integration: A review of (Lample and Charton, 2019). arXiv:1912.05752. preprint, non-peer-reviewed commentary. verified (verifier: arXiv record, v2 13 December 2019; claim checked against abstract)
- [@dehaene2022symbols] Dehaene, S., Al Roumi, F., Lakretz, Y., Planton, S., & Sablé-Meyer, M. (2022). Symbols and mental programs: A hypothesis about human singularity. Trends in Cognitive Sciences, 26(9), 751-766. doi:10.1016/j.tics.2022.06.010. verified (verifier: Crossref match; claim checked against abstract)
- [@demoura2008z3] de Moura, L., & Bjørner, N. (2008). Z3: An efficient SMT solver. In Tools and Algorithms for the Construction and Analysis of Systems (TACAS 2008), Lecture Notes in Computer Science 4963, 337-340. doi:10.1007/978-3-540-78800-3_24. verified (verifier: Crossref match; Springer page confirms LNCS 4963)
- [@demoura2021lean] de Moura, L., & Ullrich, S. (2021). The Lean 4 theorem prover and programming language. In Automated Deduction - CADE 28, Lecture Notes in Computer Science 12699, 625-635. doi:10.1007/978-3-030-79876-5_37. verified (verifier: Crossref match; Springer page confirms LNCS 12699; AlphaProof cites it as its Lean 4 reference)
- [@ellis2021dreamcoder] Ellis, K., Wong, C., Nye, M., Sablé-Meyer, M., Morales, L., Hewitt, L., Cary, L., Solar-Lezama, A., & Tenenbaum, J. B. (2021). DreamCoder: Bootstrapping inductive program synthesis with wake-sleep library learning. Proceedings of the 42nd ACM SIGPLAN International Conference on Programming Language Design and Implementation (PLDI 2021), 835-850. doi:10.1145/3453483.3454080. verified (verifier: Crossref match; abstract reports library learning over eight domains including equation discovery)
- [@ellis2023dreamcoder] Ellis, K., Wong, L., Nye, M., Sablé-Meyer, M., Cary, L., Anaya Pozo, L., Hewitt, L., Solar-Lezama, A., & Tenenbaum, J. B. (2023). DreamCoder: Growing generalizable, interpretable knowledge with wake-sleep Bayesian program learning. Philosophical Transactions of the Royal Society A, 381(2251), 20220050. doi:10.1098/rsta.2022.0050. verified (verifier: Crossref match, article number 20220050; claim checked against abstract; inference framing out of scope; structural claims only)
- [@fikes1971strips] Fikes, R. E., & Nilsson, N. J. (1971). STRIPS: A new approach to the application of theorem proving to problem solving. Artificial Intelligence, 2(3-4), 189-208. doi:10.1016/0004-3702(71)90010-5. verified (verifier: Crossref match)
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. Cognition, 28(1-2), 3-71. doi:10.1016/0010-0277(88)90031-5. verified (verifier: Crossref match; implementation reading checked against the concluding section "Connectionism as a theory of implementation")
- [@fox2003pddl21] Fox, M., & Long, D. (2003). PDDL2.1: An extension to PDDL for expressing temporal planning domains. Journal of Artificial Intelligence Research, 20, 61-124. doi:10.1613/jair.1129. verified (verifier: Crossref match; claim checked against abstract)
- [@gao2023pal] Gao, L., Madaan, A., Zhou, S., Alon, U., Liu, P., Yang, Y., Callan, J., & Neubig, G. (2023). PAL: Program-aided language models. Proceedings of the 40th International Conference on Machine Learning, PMLR 202, 10764-10799. (arXiv:2211.10435). verified (verifier: PMLR page matches title, authors and pages)
- [@garcez2019neuralsymbolic] d'Avila Garcez, A., Gori, M., Lamb, L. C., Serafini, L., Spranger, M., & Tran, S. N. (2019). Neural-symbolic computing: An effective methodology for principled integration of machine learning and reasoning. Journal of Applied Logics (IfCoLog), 6(4), 611-631 (per OpenAlex). arXiv:1905.06088. verified (verifier: City Research Online record of the accepted version confirms Journal of Applied Logics 6(4), 611-631; arXiv record matches; finding 48 qualified against the text)
- [@garcez2023neurosymbolic] d'Avila Garcez, A., & Lamb, L. C. (2023). Neurosymbolic AI: The 3rd wave. Artificial Intelligence Review, 56(11), 12387-12406. doi:10.1007/s10462-023-10448-w. verified (verifier: Crossref match; claim checked against abstract and introduction)
- [@ghallab2004automated] Ghallab, M., Nau, D., & Traverso, P. (2004). Automated planning: Theory and practice. San Francisco: Morgan Kaufmann (Elsevier). ISBN 978-1-55860-856-6 (chapter DOIs under 10.1016/B978-155860856-6). verified (verifier: Library of Congress LCCN 2003064381 and Open Library match, Elsevier/Morgan Kaufmann 2004; background reference for the classical planning formalism)
- [@guan2023leveraging] Guan, L., Valmeekam, K., Sreedharan, S., & Kambhampati, S. (2023). Leveraging pre-trained large language models to construct and utilize world models for model-based task planning. Advances in Neural Information Processing Systems 36, 79081-79094. doi:10.52202/075280-3459 (arXiv:2305.14909). verified (verifier: Crossref match; claim checked against abstract; full text v2 read in the 2026-12-07 pass, secs. 4.3, 5.2, 5.3 and Table 2; finding 24 and the finding 53 table row corrected)
- [@gundawar2024robusta] Gundawar, A., Verma, M., Guan, L., Valmeekam, K., Bhambri, S., & Kambhampati, S. (2024). Robust planning with LLM-Modulo framework: Case study in travel planning. arXiv:2405.20625. preprint (workshop paper, marked "under review"). verified (verifier: arXiv record; figures checked against Table 1 and Section 4.3)
- [@gundawar2024robustb] Gundawar, A., Valmeekam, K., Verma, M., & Kambhampati, S. (2024). Robust planning with compound LLM architectures: An LLM-Modulo approach. arXiv:2411.14484. preprint. verified (verifier: arXiv record; no peer-reviewed version found)
- [@hao2025large] Hao, Y., Chen, Y., Zhang, Y., & Fan, C. (2025). Large language models can solve real-world planning rigorously with formal verification tools. Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (NAACL 2025), Volume 1, 3434-3483. doi:10.18653/v1/2025.naacl-long.176. verified (verifier: Crossref match; claim checked against abstract)
- [@helmert2006fast] Helmert, M. (2006). The Fast Downward planning system. Journal of Artificial Intelligence Research, 26, 191-246. doi:10.1613/jair.1705. verified (verifier: Crossref and JAIR records match)
- [@howey2004val] Howey, R., Long, D., & Fox, M. (2004). VAL: Automatic plan validation, continuous effects and mixed initiative planning using PDDL. 16th IEEE International Conference on Tools with Artificial Intelligence (ICTAI 2004), 294-301. doi:10.1109/ICTAI.2004.120. verified (verifier: Crossref match)
- [@huang2024large] Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. International Conference on Learning Representations (ICLR 2024). arXiv:2310.01798. verified (verifier: OpenReview ICLR 2024 poster record and arXiv record match; claim checked against abstract)
- [@hubert2025olympiad] Hubert, T., Mehta, R., Sartran, L., Horváth, M. Z., Žužić, G., Wieser, E., Huang, A., Schrittwieser, J., Schroecker, Y., Masoom, H., Bertolli, O., Zahavy, T., et al. (39 authors) (2025). Olympiad-level formal mathematical reasoning with reinforcement learning. Nature, 651(8106), 607-613 (published online 12 November 2025). doi:10.1038/s41586-025-09833-y. PMCID PMC12999475. verified (verifier: Crossref match, 39 authors; print issue dated 19 March 2026; claims checked against PMC full text)
- [@jiang2023draft] Jiang, A. Q., Welleck, S., Zhou, J. P., Li, W., Liu, J., Jamnik, M., Lacroix, T., Wu, Y., & Lample, G. (2023). Draft, sketch, and prove: Guiding formal theorem provers with informal proofs. International Conference on Learning Representations (ICLR 2023). arXiv:2210.12283. verified (verifier: OpenReview ICLR 2023 record, notable top 5%, forum SMa9EAovKMC; arXiv record matches)
- [@johnson2017clevr] Johnson, J., Hariharan, B., van der Maaten, L., Fei-Fei, L., Zitnick, C. L., & Girshick, R. (2017). CLEVR: A diagnostic dataset for compositional language and elementary visual reasoning. 2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 1988-1997. doi:10.1109/CVPR.2017.215. verified (verifier: Crossref match)
- [@kambhampati2024large] Kambhampati, S. (2024). Can large language models reason and plan? Annals of the New York Academy of Sciences, 1534(1), 15-18. doi:10.1111/nyas.15125. verified (verifier: Crossref match; claim checked against the arXiv version, arXiv:2403.04121)
- [@kambhampati2024position] Kambhampati, S., Valmeekam, K., Guan, L., Verma, M., Stechly, K., Bhambri, S., Saldyt, L., & Murthy, A. (2024). Position: LLMs can't plan, but can help planning in LLM-Modulo frameworks. Proceedings of the 41st International Conference on Machine Learning, PMLR 235, 22895-22907. (arXiv:2402.01817). verified (verifier: PMLR page matches title, authors and pages; quotations checked against full text)
- [@kambhampati2025reasoning] Kambhampati, S., Stechly, K., & Valmeekam, K. (2025). (How) do reasoning models reason? Annals of the New York Academy of Sciences, 1547(1), 33-40. doi:10.1111/nyas.15339 (preprint: arXiv:2504.09762 v1). verified (verifier: Crossref match)
- [@kambhampati2025stopa] Kambhampati, S., Stechly, K., Valmeekam, K., Saldyt, L., Bhambri, S., Palod, V., Gundawar, A., Samineni, S. R., Kalwar, D., & Biswas, U. (2025). Stop anthropomorphizing intermediate tokens as reasoning/thinking traces! arXiv:2504.09762 v2 (27 May 2025). preprint; a revised version (v3 onward; author order changed and Gundawar no longer an author) is labelled "Position" and appears in the ICML 2026 Position Paper Track, https://openreview.net/forum?id=nP7rL36vYj. verified (verifier: arXiv v2 author list matches; ICML 2026 record confirmed on OpenReview; note on revised author list amended)
- [@katz2024thought] Katz, M., Kokel, H., Srinivas, K., & Sohrabi, S. (2024). Thought of Search: Planning with language models through the lens of efficiency. Advances in Neural Information Processing Systems 37, 138491-138568. doi:10.52202/079017-4395. verified (verifier: Crossref match; claim checked against abstract)
- [@kautz2022third] Kautz, H. (2022). The third AI summer: AAAI Robert S. Engelmore Memorial Lecture. AI Magazine, 43(1), 105-125. doi:10.1002/aaai.12036 (a second record exists: 43(1), 93-104, doi:10.1609/aimag.v43i1.19122). verified (verifier: Crossref match for both DOIs; taxonomy and quotations checked against the author-hosted Wiley PDF, pp. 118-120; type-4 and System 1 training passages re-read in the 2026-12-07 pass, pp. 119-120)
- [@lample2020deep] Lample, G., & Charton, F. (2020). Deep learning for symbolic mathematics. International Conference on Learning Representations (ICLR 2020). arXiv:1912.01412. verified (verifier: OpenReview and dblp list it at ICLR 2020; arXiv record matches; claim checked against abstract and Kautz p. 119)
- [@lehnert2024beyond] Lehnert, L., Sukhbaatar, S., Su, D., Zheng, Q., McVay, P., Rabbat, M., & Tian, Y. (2024). Beyond A*: Better planning with transformers via search dynamics bootstrapping. First Conference on Language Modeling (COLM 2024). https://openreview.net/forum?id=SGoVIC0u0f (preprint arXiv:2402.14083; an earlier five-author version was a poster at the ICLR 2024 LLMAgents workshop). corrected (verifier: was listed as an arXiv preprint; OpenReview shows the COLM 2024 paper with the same seven authors, surname spelled McVay; figures checked against the abstract)
- [@li2025combining] Li, W.-D., Hu, K., Larsen, C., Wu, Y., Alford, S., Woo, C., Dunn, S. M., Tang, H., Zheng, W.-L., Pu, Y., & Ellis, K. (2025). Combining induction and transduction for abstract reasoning. International Conference on Learning Representations (ICLR 2025). https://proceedings.iclr.cc/paper_files/paper/2025/hash/35ee921eb17e9b4c3e73b6e2ae0d55ba-Abstract-Conference.html (arXiv:2411.02272; the updated arXiv version adds Naim, M., Nguyen, D., & Tavares, Z. for 14 authors). corrected (verifier: author list had been taken from the arXiv version; the ICLR 2025 paper has 11 authors; claim checked against abstract)
- [@liu2023llmp] Liu, B., Jiang, Y., Zhang, X., Liu, Q., Zhang, S., Biswas, J., & Stone, P. (2023). LLM+P: Empowering large language models with optimal planning proficiency. arXiv:2304.11477. preprint (no peer-reviewed version found). verified (verifier: arXiv record, v3; finding 23 qualified against Table I)
- [@lyu2023faithful] Lyu, Q., Havaldar, S., Stein, A., Zhang, L., Rao, D., Wong, E., Apidianaki, M., & Callison-Burch, C. (2023). Faithful chain-of-thought reasoning. Proceedings of the 13th International Joint Conference on Natural Language Processing and the 3rd Conference of the Asia-Pacific Chapter of the ACL (IJCNLP-AACL 2023), Volume 1, 305-329. doi:10.18653/v1/2023.ijcnlp-main.20. verified (verifier: Crossref match; claim checked against abstract)
- [@madaan2023selfrefine] Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., et al. (2023). Self-Refine: Iterative refinement with self-feedback. Advances in Neural Information Processing Systems 36, 46534-46594. doi:10.52202/075280-2019. verified (verifier: Crossref match, 16 authors; cited as refutation target; claim checked against abstract)
- [@mahowald2024dissociating] Mahowald, K., Ivanova, A. A., Blank, I. A., Kanwisher, N., Tenenbaum, J. B., & Fedorenko, E. (2024). Dissociating language and thought in large language models. Trends in Cognitive Sciences, 28(6), 517-540. doi:10.1016/j.tics.2024.01.011. verified (verifier: Crossref and PubMed PMID 38508911 match; claim checked against abstract)
- [@mao2019neurosymbolic] Mao, J., Gan, C., Kohli, P., Tenenbaum, J. B., & Wu, J. (2019). The neuro-symbolic concept learner: Interpreting scenes, words, and sentences from natural supervision. International Conference on Learning Representations (ICLR 2019, oral). arXiv:1904.12584. verified (verifier: OpenReview ICLR 2019 record rJgMlhRctm and arXiv record; claim checked against abstract)
- [@marcus2001algebraic] Marcus, G. F. (2001). The algebraic mind: Integrating connectionism and cognitive science. Cambridge, MA: MIT Press. doi:10.7551/mitpress/1187.001.0001. verified (verifier: Crossref monograph record matches)
- [@marcus2019rebooting] Marcus, G., & Davis, E. (2019). Rebooting AI: Building artificial intelligence we can trust. New York: Pantheon. non-peer-reviewed trade book. verified (verifier: Library of Congress LCCN 2019005842 and Open Library match, ISBN 9781524748258; claim checked via Kautz's summary, p. 118)
- [@marcus2020next] Marcus, G. (2020). The next decade in AI: Four steps towards robust artificial intelligence. arXiv:2002.06177. preprint, non-peer-reviewed essay. verified (verifier: arXiv record matches; claim checked against abstract; secs. 2.1.2-2.1.4, pp. 17-22, read in the 2026-12-07 pass)
- [@momennejad2023evaluating] Momennejad, I., Hasanbeig, H., Vieira Frujeri, F., Sharma, H., Jojic, N., Palangi, H., Ness, R., & Larson, J. (2023). Evaluating cognitive maps and planning in large language models with CogEval. Advances in Neural Information Processing Systems 36, 69736-69751. doi:10.52202/075280-3056. verified (verifier: Crossref match, eight authors in this order, Crossref lists "Frujeri, Felipe Vieira"; claim checked against abstract and discussion)
- [@newell1976computer] Newell, A., & Simon, H. A. (1976). Computer science as empirical inquiry: Symbols and search. Communications of the ACM, 19(3), 113-126. doi:10.1145/360018.360022. verified (verifier: Crossref match)
- [@nieuwenhuis2006solving] Nieuwenhuis, R., Oliveras, A., & Tinelli, C. (2006). Solving SAT and SAT Modulo Theories: From an abstract Davis-Putnam-Logemann-Loveland procedure to DPLL(T). Journal of the ACM, 53(6), 937-977. doi:10.1145/1217856.1217859. verified (verifier: Crossref match; the LLM-Modulo position paper itself cites Nieuwenhuis & Oliveras, SAT 2006, for the name)
- [@olausson2023linc] Olausson, T. X., Gu, A., Lipkin, B., Zhang, C. E., Solar-Lezama, A., Tenenbaum, J. B., & Levy, R. (2023). LINC: A neurosymbolic approach for logical reasoning by combining language models with first-order logic provers. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP 2023), 5153-5176. doi:10.18653/v1/2023.emnlp-main.313. verified (verifier: Crossref match; figures checked against full text)
- [@pan2023logiclm] Pan, L., Albalak, A., Wang, X., & Wang, W. Y. (2023). Logic-LM: Empowering large language models with symbolic solvers for faithful logical reasoning. Findings of the Association for Computational Linguistics: EMNLP 2023, 3806-3824. doi:10.18653/v1/2023.findings-emnlp.248. verified (verifier: Crossref match; figures checked against full text; 39.2% and 18.4% are average relative gains over the three base LLMs and five datasets)
- [@romeraparedes2024mathematical] Romera-Paredes, B., Barekatain, M., Novikov, A., Balog, M., Kumar, M. P., Dupont, E., Ruiz, F. J. R., Ellenberg, J. S., Wang, P., Fawzi, O., Kohli, P., & Fawzi, A. (2024). Mathematical discoveries from program search with large language models. Nature, 625(7995), 468-475 (published online 14 December 2023; Crossref issue year 2023). doi:10.1038/s41586-023-06924-6. verified (verifier: Crossref match; claim checked against abstract)
- [@sel2025llms] Sel, B., Jia, R., & Jin, M. (2025). LLMs can plan only if we tell them. International Conference on Learning Representations (ICLR 2025), 78024-78064. https://proceedings.iclr.cc/paper_files/paper/2025/hash/c1e67cde895c3c91edb43569ad0df260-Abstract-Conference.html (arXiv:2501.13545). verified (verifier: ICLR 2025 proceedings metadata and OpenReview poster record K3KrOsR6y9 match; challenge claim qualified against Table 3; full text re-read in the 2026-12-07 pass: evaluated instance set not reported, LLM-Modulo comparison in Challenge 2 corrected)
- [@shojaee2025illusion] Shojaee, P., Mirzadeh, I., Alizadeh, K., Horton, M., Bengio, S., & Farajtabar, M. (2025). The illusion of thinking: Understanding the strengths and limitations of reasoning models via the lens of problem complexity. Advances in Neural Information Processing Systems 38 (NeurIPS 2025), 119605-119646. doi:10.52202/085713-3603. verified (verifier: Crossref match, which lists "Alizadeh vahid, Keivan"; arXiv:2506.06941 comment "NeurIPS 2025"; claim checked against abstract; dispute covered in 09)
- [@silver2016mastering] Silver, D., Huang, A., Maddison, C. J., Guez, A., Sifre, L., van den Driessche, G., et al. (2016). Mastering the game of Go with deep neural networks and tree search. Nature, 529(7587), 484-489. doi:10.1038/nature16961. verified (verifier: Crossref match, 20 authors; finding 34 reworded because the paper describes AlphaGo, not AlphaZero)
- [@silver2024generalized] Silver, T., Dan, S., Srinivas, K., Tenenbaum, J. B., Kaelbling, L. P., & Katz, M. (2024). Generalized planning in PDDL domains with pretrained large language models. Proceedings of the AAAI Conference on Artificial Intelligence, 38(18), 20256-20264. doi:10.1609/aaai.v38i18.30006. verified (verifier: Crossref match; finding 28 qualified against Table 1)
- [@sinha2024wus] Sinha, S., Prabhu, A., Kumaraguru, P., Bhat, S., & Bethge, M. (2024). Wu's method can boost symbolic AI to rival silver medalists and AlphaGeometry to outperform gold medalists at IMO geometry. arXiv:2404.06405. preprint ("work in progress"); a version titled "Wu's method boosts symbolic AI to rival silver medalists and AlphaGeometry to outperform gold medalists at IMO geometry" appeared at the NeurIPS 2024 MATH-AI workshop, https://openreview.net/forum?id=aKRtC45gle. verified (verifier: arXiv and OpenReview records; figures checked against abstract)
- [@smolensky2022neurocompositional] Smolensky, P., McCoy, R. T., Fernandez, R., Goldrick, M., & Gao, J. (2022). Neurocompositional computing: From the Central Paradox of Cognition to a new generation of AI systems. AI Magazine, 43(3), 308-322. doi:10.1002/aaai.12065. verified (verifier: Crossref match; claim checked against abstract)
- [@stechly2023gpt4] Stechly, K., Marquez, M., & Kambhampati, S. (2023). GPT-4 doesn't know it's wrong: An analysis of iterative prompting for reasoning problems. arXiv:2310.12397. preprint (NeurIPS 2023 workshop paper). verified (verifier: arXiv record; OpenReview lists it at the FMDM workshop, NeurIPS 2023)
- [@stechly2024chain] Stechly, K., Valmeekam, K., & Kambhampati, S. (2024). Chain of thoughtlessness? An analysis of CoT in planning. Advances in Neural Information Processing Systems 37, 29106-29141. doi:10.52202/079017-0917. verified (verifier: Crossref match; finding 6 qualified against Table 1)
- [@stechly2025self] Stechly, K., Valmeekam, K., & Kambhampati, S. (2025). On the self-verification limitations of large language models on reasoning and planning tasks. International Conference on Learning Representations (ICLR 2025). arXiv:2402.08115. verified (verifier: OpenReview ICLR 2025 poster record, id 4O0v4s3IzY; finding 8 qualified against Tables 1-2)
- [@tantakoun2025llms] Tantakoun, M., Muise, C., & Zhu, X. (2025). LLMs as planning formalizers: A survey for leveraging large language models to construct automated planning models. Findings of the Association for Computational Linguistics: ACL 2025, 25167-25188. doi:10.18653/v1/2025.findings-acl.1291 (arXiv:2503.18971; arXiv author order Tantakoun, Zhu, Muise). verified (verifier: Crossref match; finding 26 rewritten against full text)
- [@trinh2024solving] Trinh, T. H., Wu, Y., Le, Q. V., He, H., & Luong, T. (2024). Solving olympiad geometry without human demonstrations. Nature, 625(7995), 476-482. doi:10.1038/s41586-023-06747-5 (author correction: Nature 627, E8, doi:10.1038/s41586-024-07115-7). PMCID PMC10794143. verified (verifier: Crossref match, including the author correction; figures checked against PMC full text, Table 1)
- [@valmeekam2023large] Valmeekam, K., Marquez, M., & Kambhampati, S. (2023). Can large language models really improve by self-critiquing their own plans? arXiv:2310.08118. preprint (NeurIPS 2023 workshop paper). verified (verifier: arXiv record; OpenReview lists it at the FMDM workshop, NeurIPS 2023)
- [@valmeekam2023planbench] Valmeekam, K., Marquez, M., Olmo, A., Sreedharan, S., & Kambhampati, S. (2023). PlanBench: An extensible benchmark for evaluating large language models on planning and reasoning about change. Advances in Neural Information Processing Systems 36 (Datasets and Benchmarks), 38975-38987. doi:10.52202/075280-1693 (first released 2022 as arXiv:2206.10498 under the title "Large language models still can't plan"). verified (verifier: Crossref and arXiv records match; claim checked against full text)
- [@valmeekam2023planning] Valmeekam, K., Marquez, M., Sreedharan, S., & Kambhampati, S. (2023). On the planning abilities of large language models: A critical investigation. Advances in Neural Information Processing Systems 36, 75993-76005. doi:10.52202/075280-3320 (arXiv:2305.15771). verified (verifier: Crossref and arXiv records match; figures checked against Tables 1, 2 and 4 and Section 5; LPG claim in finding 20 qualified; back-prompting instance set and human-baseline sampling re-checked in the 2026-12-07 pass, Sections 4 and 5.2)
- [@valmeekam2024llms] Valmeekam, K., Stechly, K., & Kambhampati, S. (2024). LLMs still can't plan; can LRMs? A preliminary evaluation of OpenAI's o1 on PlanBench. arXiv:2409.13373. preprint. verified (verifier: arXiv record; figures checked against Tables 1-4)
- [@valmeekam2025beyond] Valmeekam, K., Palod, V., Stechly, K., Gundawar, A., & Kambhampati, S. (2026). Beyond semantics: The unreasonable effectiveness of reasonless intermediate tokens. Transactions on Machine Learning Research. https://openreview.net/forum?id=gDE7YcRC3F (preprint arXiv:2505.13775, 2025). corrected (was listed as 2025 with venue taken from the arXiv comment; OpenReview shows TMLR acceptance published May 2026)
- [@valmeekam2025systematic] Valmeekam, K., Stechly, K., Gundawar, A., & Kambhampati, S. (2025). A systematic evaluation of the planning and scheduling abilities of the reasoning model o1. Transactions on Machine Learning Research. https://openreview.net/forum?id=FkKBxp0FhR (published form of arXiv:2410.02162, "Planning in strawberry fields"). verified (verifier: OpenReview TMLR record, published April 2025; claim checked against abstract)
- [@verma2024brittle] Verma, M., Bhambri, S., & Kambhampati, S. (2024). On the brittle foundations of ReAct prompting for agentic large language models. arXiv:2405.13966. preprint. verified (verifier: arXiv record; no peer-reviewed version found)
- [@wang2024planning] Wang, K., Li, J., Bhatt, N. P., Xi, Y., Liu, Q., Topcu, U., & Wang, Z. (2024). On the planning abilities of OpenAI's o1 models: Feasibility, optimality, and generalizability. arXiv:2409.19924. preprint (a version was a poster at the NeurIPS 2024 LanGame workshop, https://openreview.net/forum?id=qgvQx30Z0R). verified (verifier: arXiv record matches, 7 authors; no archival peer-reviewed version found; finding 13 qualified against Table 1 and Section 4.1)
- [@wei2022chain] Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E. H., Le, Q. V., & Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. Advances in Neural Information Processing Systems 35, 24824-24837. doi:10.52202/068431-1800. verified (verifier: Crossref match; cited as refutation target; the paper claims CoT facilitates length generalisation beyond exemplar lengths)
- [@wu2022autoformalization] Wu, Y., Jiang, A. Q., Li, W., Rabe, M. N., Staats, C., Jamnik, M., & Szegedy, C. (2022). Autoformalization with large language models. Advances in Neural Information Processing Systems 35, 32353-32368. doi:10.52202/068431-2344. verified (verifier: Crossref match; claim checked against abstract)
- [@xie2024travelplanner] Xie, J., Zhang, K., Chen, J., Zhu, T., Lou, R., Tian, Y., Xiao, Y., & Su, Y. (2024). TravelPlanner: A benchmark for real-world planning with language agents. Proceedings of the 41st International Conference on Machine Learning, PMLR 235, 54590-54613. (arXiv:2402.01622). verified (verifier: PMLR page matches title, authors and pages)
- [@yao2023react] Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2023). ReAct: Synergizing reasoning and acting in language models. International Conference on Learning Representations (ICLR 2023). arXiv:2210.03629. verified (verifier: OpenReview ICLR 2023 record, notable top 5%; arXiv v3 is the camera-ready; cited as refutation target)
- [@ye2023satlm] Ye, X., Chen, Q., Dillig, I., & Durrett, G. (2023). SatLM: Satisfiability-aided language models using declarative prompting. Advances in Neural Information Processing Systems 36, 45548-45580. doi:10.52202/075280-1974. verified (verifier: Crossref match; quotation checked against abstract)
- [@yi2018neuralsymbolic] Yi, K., Wu, J., Gan, C., Torralba, A., Kohli, P., & Tenenbaum, J. B. (2018). Neural-symbolic VQA: Disentangling reasoning from vision and language understanding. Advances in Neural Information Processing Systems 31, 1031-1042. (arXiv:1810.02338). verified (verifier: NeurIPS proceedings metadata matches pages 1031-1042; arXiv record; claim checked against abstract)
- [@zuo2025planetarium] Zuo, M., Piedrahita Velez, F., Li, X., Littman, M. L., & Bach, S. H. (2025). Planetarium: A rigorous benchmark for translating text to structured planning languages. Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (NAACL 2025), Volume 1, 11223-11240. doi:10.18653/v1/2025.naacl-long.560. verified (verifier: Crossref and ACL Anthology records match; figures checked against abstract)
