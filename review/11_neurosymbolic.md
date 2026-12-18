---
title: "Neurosymbolic architectures and the LLM-Modulo framework"
chapter: "11"
status: reviewed
date: 2026-12-07
sources: ["11", "20"]
method: LLM-assisted synthesis, see workflows/chapters.js
---

# Neurosymbolic architectures and the LLM-Modulo framework

This chapter addresses the architectural half of research question RQ4: which
architectural properties does reliable reasoning need, and how do large language models
(LLMs) fare? Chapter 09 set out the criteria and the generalisation failures of networks
trained end to end. This chapter asks one question of every system it reviews: *in which
component does truth-preserving inference with a guarantee take place, and what exactly
is guaranteed?*

An inference is *truth-preserving* when its conclusion holds in every model in which its
premises hold. A procedure is *sound* relative to a formal model when every output it
returns is correct in that model, and *complete* when it returns a correct output whenever
one exists. A *neurosymbolic* system here couples a trained network with a component whose
operations are discrete, formally specified and applied uniformly to every input of the
right type: a plan validator, classical planner, theorem prover, satisfiability-modulo-theories
(SMT) solver, proof-assistant kernel, program interpreter, or search over a formally
defined state space. A *large reasoning model* (LRM) is a pretrained transformer language
model further trained, usually by reinforcement learning, to emit long sequences of
intermediate tokens before answering.

The chapter argues five theses.

1. Run on their own, GPT-4-generation LLMs produce valid plans only a minority of the
   time, and their residual success depends on the names of actions and predicates, which a
   procedure over the domain model would ignore. In the tests reviewed, chain-of-thought
   prompting and self-critique did not repair this, because the model does not verify; one
   contrary prompting result has not been tested on obfuscated domains, and its
   comparisons are not shown to use the same instances. [Marr:C/A] (link:
   success that a structure-preserving renaming destroys cannot come from a procedure
   over the domain model; Section 2)
2. Reasoning models (o1, the only ones evaluated on PlanBench in the sources reviewed)
   narrowed the gap but still collapse as plans lengthen and give no guarantee [Marr:C];
   their intermediate tokens are weak evidence about the algorithm [Marr:C/A] (link: an
   answer that survives corruption of the trace does not depend on the trace being a valid
   derivation; Section 4).
3. In every high-performing hybrid reviewed, LLM-Modulo included, the guarantee belongs to
   the symbolic component and holds only relative to a formal statement or model; the
   translation of the natural-language problem into that statement or model is the one
   link nothing formally verifies against the original problem. [Marr:C/A]
4. The neurosymbolic taxonomies (Kautz; Garcez and Lamb) classify engineering
   architectures, not theories of the mind; every system reviewed puts an explicit
   symbolic module, not neurally implemented symbols, in charge of its guaranteed step.
   [Marr:A]
5. Training against rule-based checkers moves the symbolic test from inference to training
   and fits thesis 3. The 2025 natural-language olympiad proofs replace the checker with
   learned self-verification and human graders; they are the most direct challenge to
   thesis 1's claim that the model does not verify, but mostly not peer-reviewed and
   unguaranteed. The boundary is qualified, not withdrawn. [Marr:C/A]

**Levels, status and framing.** Soundness and completeness are properties of an
input–output function relative to a specification [Marr:C]; which component performs the
inference is algorithmic [Marr:A]. As in Chapter 09, a benchmark result is tagged
[Marr:C] when it reports which input–output function a system computes; where a sentence
uses it as evidence about representations or procedures, the tag is [Marr:C/A] and the
sentence states the linking inference. For the hybrids, claims about which component
performs which step rest on the systems' known construction and on component ablations,
and are tagged [Marr:A]; so is a sentence that reports a hybrid's results together with
the component each result is credited to, the construction being the link. A sentence
that reports scores alone is tagged [Marr:C]. The engineering evidence bears on human reasoning only
through the linking argument of Section 11. Preprints are marked "(preprint)"; blogs, journalism and technical reports "(non-peer-reviewed)". Claims that
prompting, self-critique or intermediate tokens produce reasoning are stated once as
targets, and the weight falls on the tests. Where a source (the journal version of
DreamCoder; one passage in Kautz) adds an inference framing outside this review's scope,
only its structural claims are reported.

## 1. Why classical planning is a diagnostic test bed

**Thesis.** Classical planning is a diagnostic test bed because correctness is decided
mechanically by simulation and the domain model fixes the semantics independently of the
names used, so renaming can separate competence over the model from retrieval of familiar
plans; contamination of long-published domains is the remaining confound. [Marr:C]

In classical, STRIPS-style planning [@fikes1971strips; @ghallab2004automated], a domain is
a set of action schemas with preconditions and effects over predicates; a problem gives an
initial state and a goal; a plan is a sequence of ground actions reaching the goal. The
Planning Domain Definition Language (PDDL) writes these down, and VAL, the validator built
for the International Planning Competitions (IPC), checks a plan against PDDL semantics,
including the temporal features and continuous effects of PDDL2.1 [@howey2004val;
@fox2003pddl21]. Two formal facts matter. Plan existence for propositional STRIPS is
PSPACE-complete (as hard as any problem solvable in polynomial memory)
[@bylander1994computational], whereas checking a given plan only requires
simulating it, so verification is easier than generation as a property of the *problem*.
And classical planners such as Fast Downward [@helmert2006fast] are sound, and complete
under a complete search configuration. [Marr:C]

PlanBench turned these facts into a benchmark [@valmeekam2023planbench]. Built from
IPC-style domains (Blocksworld, Logistics and obfuscated variants) in PDDL with
natural-language renderings, it tests plan generation, cost-optimal planning, plan
verification, execution reasoning, replanning, plan reuse and generalisation. Its purpose
is to separate planning from retrieval of familiar plans by using validator-decided
tasks. [Marr:C]

**Open problem.** PlanBench's domains are few and long published; a procedurally generated
family of novel domains with matched PDDL semantics would show whether the results below
survive when contamination is excluded by construction.

## 2. Autonomous planning: name-dependence as an algorithmic diagnostic

**Thesis.** Run autonomously with standard prompts, GPT-4-generation LLMs produce valid
plans only a minority of the time, and their success collapses when names are obfuscated
with the logical structure fixed. Because the manipulation preserves the domain model, the
collapse is evidence about the procedure, not merely about difficulty. [Marr:C/A] (link:
the invariance argument below)

GPT-4 averaged about 12% valid plans across the domains of the "critical investigation";
on 600 Blocksworld instances it solved 210 zero-shot, 206 one-shot and 214 with
chain-of-thought prompting [@valmeekam2023planning]. *Mystery Blocksworld* renames actions
and predicates ("pickup" becomes "attack", "ontable" becomes "planet"), leaving the domain
identical for a classical planner. GPT-4 then solved 1 of 600 zero-shot and 26 of 600
one-shot, and none zero-shot with random alphanumeric names; with PDDL-style prompts it
solved 106 Blocksworld and 3 Mystery instances [@valmeekam2023planning]. [Marr:C]

The linking inference is the core of the argument. A procedure over the domain model
applies its operations to variables bound to whatever names the domain uses; renaming is a
structure-preserving transformation, so that procedure's success would be invariant under
it. A large Blocksworld–Mystery gap therefore shows that residual success depends on the
familiar vocabulary, not on the action schemas: the planning analogue of the role–filler
and out-of-distribution diagnostics of Chapter 09. [Marr:C/A] (link: the invariance
argument just stated)

Of 50 human participants given Blocksworld, 39 (78%) produced a valid plan, 35 of them
optimal; no human baseline on Mystery Blocksworld was collected. Participants shown GPT-4
suggestions (48) did not differ significantly from unassisted ones (49) in accuracy, time
or cognitive load, and 3 accepted incorrect suggestions [@valmeekam2023planning]: an
automation-bias risk without measured benefit. [Marr:C] CogEval, which adapted planning
tasks from human and animal cognitive-map experiments for eight LLMs, converges: apparent
competence only on simple graph structures, invalid trajectories and loops elsewhere, and
no support for emergent planning ability [@momennejad2023evaluating]. [Marr:C/A] (link:
trajectories through edges the graph does not contain cannot be produced by search over
the given graph)

**Challenges and responses.** (i) *Obfuscation is unfair to LLMs.* Only a human baseline
on Mystery Blocksworld could test this, and none exists. (ii) *Better prompting plans
autonomously.* AoT+ prompting reports results on Blocksworld, Logistics and two inductive
benchmarks that match or beat prior methods, LLM-Modulo included, "all autonomously",
exceeding the 78% human Blocksworld baseline only with GPT-4 or Claude (82%)
[@sel2025llms]. [Marr:C] The comparisons are not shown to be like for like: the paper does
not report which instances it evaluated; its GPT-4 LLM-Modulo figures (82% Blocksworld,
70% Logistics) equal Valmeekam and colleagues' results on 50 instances per domain that
GPT-4 had already failed, a harder selection if they were carried over; and the human
baseline gave each participant one random instance from the 600-instance set
[@sel2025llms; @valmeekam2023planning]. [Marr:C] The challenge stands nonetheless: AoT+,
which uses no external verifier, matched or beat the paper's own LLM-Modulo runs. No test
of it on obfuscated domains or long plans, and no reply from the Kambhampati group, was
found; the relevant counter-evidence is that
chain-of-thought gains depend on problem-specific demonstrations and decay with size, and
that performance tracks exemplar–query similarity (Section 3) [@stechly2024chain;
@verma2024brittle]. [Marr:C/A] (link: success tied to the demonstrated subclass and sizes
is not produced by a procedure over the domain model, as argued in Section 3) (iii)
*Fine-tuning on optimal plans works.* It
improves planning, but a model fine-tuned on 3–7-block Blocksworld solved 96.3% in
distribution and 34.2% of 8–20-block instances, and one trained on 1–2-package Logistics
99.8% against 10.8% on 3–5 packages (preprint) [@bohnet2024exploring]: the drop expected of
a procedure tied to its training sizes rather than one iterating over a variable. [Marr:C/A]
(link: a loop over a variable extends to any bound, so a sharp drop just beyond the
trained sizes counts against it) (iv) *Transformers can learn to search.* Searchformer,
trained on A* search dynamics, solved 93.7% of unseen Sokoban puzzles optimally with up to 26.8% fewer search steps than the A* it was trained on
[@lehnert2024beyond] [Marr:C], a real challenge to any claim that networks cannot learn
search behaviour. The response is that the point concerns guarantees: Searchformer's
outputs carry none [Marr:C], and verifiable training traces do not make traces faithful
(Section 4). [Marr:C/A] (link: as in Section 4, an answer that survives corruption of the
training traces does not depend on the trace being a valid derivation)

Most of the PlanBench evidence comes from the benchmark's authors. Of the independent
studies above, CogEval and Bohnet and colleagues agree that performance drops on harder or
out-of-distribution structures, whereas AoT+ reports that prompting alone exceeds the human
baseline on standard Blocksworld with two models, though on an unreported instance set
not shown to match the baseline's; the dispute over autonomous planning is therefore open
for unobfuscated, in-distribution instances, and the evidence against autonomous planning
is strongest where names or sizes depart from the familiar. [Marr:C]

**Open problem.** Would humans given Mystery Blocksworld with its PDDL description show
the same name-dependence, or would their success track the domain model?

## 3. Prompted procedures and self-critique: the gains come from sound tests

**Thesis.** Chain-of-thought demonstrations do not teach a general procedure in context,
and self-critique lowered accuracy in most domains tested because the LLM does not verify.
Most of the gain of iterative prompting comes from the verifier, and only when it is a
sound external procedure. [Marr:C/A] (link: an LLM verifier whose accept/reject outputs
diverge widely from the verification function is not executing a verification procedure)

*Target:* demonstrations of intermediate steps let an LLM acquire a procedure in context
[@wei2022chain]. *Refutation:* on 261 Blocksworld "table-to-stack" problems, GPT-4 rose
from 3.8% zero-shot to 59.3% with a demonstration specific to that subclass, gained almost
nothing from a general PDDL progression-proof demonstration (6.9%), and less from a
domain-wide Blocksworld algorithm (51.3% for GPT-4; 37.1% for GPT-4-Turbo and
Claude-3-Opus). With every prompt, accuracy decayed as goal-stack height grew beyond the
heights shown [@stechly2024chain]. Scalable last-letter concatenation and multi-step
arithmetic showed the same pattern; in arithmetic every single-step operation was correct
while long problems failed, so the failure is not accumulated error in primitive steps
[@stechly2024chain]. [Marr:C] The linking inference: a procedure acquired from the
demonstration would extend beyond the examples as a loop over a variable extends to any
bound; decay with height shows that what was acquired is tied to the demonstrated
instances. [Marr:C/A] A
parallel test of ReAct prompting [@yao2023react] found performance insensitive to the
content of the interleaved "reasoning traces" and driven by exemplar–query similarity
(preprint) [@verma2024brittle]. [Marr:C/A] (link: if varying the content of a trace leaves
performance unchanged, that content is not an input the answer depends on)

*Target:* LLMs improve by critiquing their own outputs [@madaan2023selfrefine].
*Refutation:* with GPT-4 as generator, verifier and critic on Game of 24, graph colouring,
Blocksworld and Mystery Blocksworld, self-critique lowered accuracy in three of four
domains (graph colouring from 16% to 2%); Blocksworld rose from 40% to 55%, still well
below the sound-verifier conditions [@stechly2025self]. The LLM verifier rejected most
correct answers (false-negative rates above 95% in graph colouring and Mystery Blocksworld)
and reported violations that were not there. [Marr:C] A sound verifier raised Blocksworld
into the mid-80s; the detail of its feedback mattered little except in Blocksworld (60%
binary against 87% first-error); and simply resampling the original prompt until the sound
verifier accepted (k = 15) kept most of the gain [@stechly2025self]; two earlier workshop
papers from the same group report the same pattern (preprints) [@stechly2023gpt4;
@valmeekam2023large]. [Marr:C] Independently, "intrinsic"
self-correction without external feedback failed to improve, and sometimes degraded,
answers across reasoning benchmarks [@huang2024large]. [Marr:C]

The resampling ablation is the key control: a sound accept/reject test without
informative feedback preserves most of the gain, so most of the gain comes from the test,
not the LLM's use of critique. Blocksworld is the exception: the 27-point gain of
first-error over binary feedback shows that there the generator used the content of the
sound verifier's feedback. The usual rationale for self-critique also fails: the
verification–generation asymmetry of Section 1 belongs to problems, and a system profits
from it only if it runs a verification procedure, which the LLM does not. [Marr:C/A]
(link: a complexity asymmetry in the problem is exploited only by an algorithm that
executes the cheaper check)

**Challenge.** These studies used GPT-4-generation models. The 2025 proof pipelines of
Section 10, including one that prompts frontier models to verify and revise their own
proofs (preprint) [@huang2025winning], are the most direct challenge to generalising them.
[Marr:C]

**Open problem.** How much of a verifier-loop gain survives reduction to accept/reject
across verifiers of graded soundness (sound, LLM-based, learned against a sound checker)?

## 4. Reasoning models on planning, and the status of intermediate tokens

**Thesis.** The LRMs evaluated (o1-preview and o1-mini) jumped on PlanBench, obfuscated
variants included. What persisted is the absence of a guarantee, collapse as plans lengthen
and weak detection of unsolvability [Marr:C]; intermediate tokens need not be derivations
[Marr:C/A] (link: an answer that survives corruption of the trace does not depend on the
trace being a valid derivation).

o1-preview solved 97.8% of the 600 Blocksworld instances (best LLM, LLaMA 3.1 405B:
62.6%), 52.8% of Mystery Blocksworld (no LLM above 5%) and 37.3% of a randomised-name
variant given with full PDDL. On 110 larger instances (6–20 blocks, 20–40-step plans) it
solved 23.63%, falling quickly beyond about 28 steps. It reported unsolvability correctly
for 27% (Blocksworld) and 16% (randomised Mystery) of unsolvable instances, and declared
some solvable instances unsolvable. Fast Downward solved all 600 instances in each of the
Blocksworld, Mystery Blocksworld and randomised-Mystery sets, with guaranteed correctness,
in about 0.27 s on average; the paper reports no planner run on the 110 larger instances or
on the unsolvable ones. o1-preview averaged 40 to 111 s per instance, depending on the
domain, at a reported $42.12 per 100 instances (preprint) [@valmeekam2024llms].
[Marr:C] The authors call this a "quantum improvement" that does not saturate the
benchmark. The journal version adds scheduling and shows that pairing o1 with external
verifiers ("LRM-Modulo") guarantees the correctness of the combined system's outputs while
raising performance [@valmeekam2025systematic]. [Marr:A] An independent pilot on six IPC
domains with about ten problems each found better constraint adherence than GPT-4 but
redundant actions and weak generalisation in spatially complex domains (preprint; workshop
poster) [@wang2024planning]. [Marr:C] No peer-reviewed PlanBench evaluation of reasoning
models later than o1 was found; results for later models exist only in model cards or
unverified preprints, so the persistent limits named in the thesis are established for o1
only. [Marr:C]

The jump shows that the boundary is not fixed by the label "LLM"; it does not show which
procedure produced the gains. Transformers trained from scratch on formally verifiable A*
traces still produced invalid traces when reaching correct solutions; models trained on
corrupted traces unrelated to the problem performed about as well, sometimes generalising
better out of distribution; reinforcement learning with group relative policy optimisation
(GRPO) raised accuracy without raising trace validity; and trace length did not track
instance complexity [@valmeekam2025beyond]. In maze tasks, trace length tracked distance
from the training distribution more than complexity (preprint) [@palod2025performative].
In trace distillation, correct traces led to correct answers in only 28% of cases, and the
best-performing traces were rated least interpretable [@bhambri2025interpretable]. Other
groups find that chain-of-thought explanations omit features that change the answer
[@turpin2023language] and that reasoning models acknowledged hints they used in fewer than
20% of cases in many settings (preprint) [@chen2025reasoning]. [Marr:C/A] (link: if
corrupted traces support the same accuracy as valid ones, the answer does not depend on
the trace being a valid derivation)

Kambhampati and colleagues conclude that calling intermediate tokens "reasoning" or
"thinking" traces is not a harmless metaphor: it implies human-like steps and an
interpretable window on the computation, which these results do not support, and it leads to
questionable research (position paper) [@kambhampati2025stopa]. A companion paper
attributes reasoning-model gains to generate-and-test against verifiers in training and
inference [@kambhampati2025reasoning]; LLMs, on this view, are approximate knowledge
sources without guarantees, best used inside systems with external, model-based
verification [@kambhampati2024large]. [Marr:C/A]

**Challenge and response.** The tokens are not idle. Under standard complexity
conjectures, a linear number of intermediate steps (with projected pre-norm) lets a
transformer recognise every regular language, which it cannot when answering immediately,
while staying within the context-sensitive languages; a polynomial number (with
generalised pre-norm) gives exactly the class P [@merrill2024expressive]. [Marr:C/A]
(link: the theorems relate classes of computable functions to what a fixed architecture
can realise with a given budget of serial steps) Meaningless filler tokens can replace
chain-of-thought on some parallelisable 3SUM-like tasks, though learning to use them needs
dense supervision [@pfau2024lets]. [Marr:C/A] (link: if meaningless tokens support the
accuracy that a chain of thought supports, the gain comes from the computation that the
extra token positions allow, not from what the tokens say) The tokens can thus serve as
external serial
working memory, which in principle makes a reasoning model a sequential machine with a
scratchpad (the results bound what the tokens can add, not what a trained model uses them
for); the open question is whether what is written is a derivation the answer depends on,
and the corrupted-trace and distillation results suggest that often it is not. [Marr:C/A]
(link: the expressivity results are formal; the behavioural results bear on the procedure
through the corrupted-trace inference stated above)
The dispute over reasoning-model collapse on puzzles of growing size
[@shojaee2025illusion] and the expressivity results are reviewed in Chapter 09; Chapter 12
sets out the criteria that a mechanistic test of what the tokens do would have to meet.

**Open problem.** Does an LRM trained on validator-filtered traces generalise to longer
plans and new names at a classical planner's rate when contamination is excluded?

## 5. LLM-Modulo: generate, test, critique

**Thesis.** LLM-Modulo makes the LLM a candidate generator inside a loop of sound critics.
Every returned plan has passed the hard critics, so the system is sound relative to their
models, and incomplete, because success depends on the generator proposing a valid
candidate. [Marr:C/A]

Named after SAT Modulo Theories [@nieuwenhuis2006solving], the framework's
"Generate-Test-Critique" architecture [@kambhampati2024position] has the LLM generate
candidates (and help acquire domain models, extract critics and reformulate
representations); *hard critics* check causal, temporal and resource correctness (for
PDDL, a VAL-based critic); *soft critics*, possibly LLM-based, check style and preferences;
*constructive critics* suggest repairs; *reformulators* translate candidates into each
critic's representation; and a *meta-controller* compiles critiques into the next prompt.
The authors state the guarantee exactly: "the soundness of the LLM-modulo framework is
inherited from the soundness of the correctness (hard) critics", while "the completeness
of the system depends on the LLM's ability to generate all potentially relevant
candidates" [@kambhampati2024position]. [Marr:C] Humans are kept out of the inner loop:
experts help build the critics' models and users refine specifications, but neither
iteratively prompts the LLM, which the authors regard as infeasible and a source of
"Clever Hans" effects, in which the human unwittingly supplies the solution
[@kambhampati2024position; @valmeekam2023planning]. They position the framework against
both the claim that LLMs plan given the right prompt and the view that LLMs are mere format
translators, a one-directional pipeline given "the undeserved badge of neuro-symbolic
architecture" [@kambhampati2024position]. [Marr:A]

**Table 1. LLM-Modulo and related verifier-loop case studies.**

| Study | Domain | Generator | Sound component | Result | Status |
|---|---|---|---|---|---|
| VAL back-prompting [@valmeekam2023planning] | Blocksworld, Logistics, Mystery; 50 instances each that GPT-4 had failed one-shot; up to 15 rounds | GPT-4 | VAL | 82%, 70%, 10%; every returned plan correct | peer-reviewed |
| LPG seeding [@valmeekam2023planning] | same | GPT-4 plan as seed | LPG local-search planner | less search than empty or random seeds in Blocksworld and Logistics; in Mystery little gain over random and more steps than empty; every plan correct | peer-reviewed |
| Travel planning [@gundawar2024robusta] | TravelPlanner validation, 180 queries | GPT-4-Turbo, GPT-3.5-Turbo | binary critics from hard constraints plus a format critic | final pass 4.4% to 20.6% and 0% to 5% | workshop preprint |
| Scheduling [@gundawar2024robustb] | four scheduling domains | several LLMs | "a complete set of sound verifiers" | substantial gains; "can never output any fallacious output" | preprint |
| LRM-Modulo [@valmeekam2025systematic] | planning and scheduling | o1 | external verifiers | guaranteed outputs; higher performance | peer-reviewed (journal) |

[Marr:C/A] (link: the generator and sound-component columns describe the known
construction, an algorithmic matter; the result column is computational)

On TravelPlanner (1,225 queries over a sandbox of about four million records), GPT-4-based
agents had reached a 0.6% final pass rate [@xie2024travelplanner]; in the LLM-Modulo study,
chain-of-thought, ReAct and Reflexion prompting with GPT-3.5-Turbo gave 0%, 0.6% and 0%,
and GPT-4-Turbo wrote most critic functions with minimal correction (workshop preprint)
[@gundawar2024robusta]. [Marr:C]

The results locate the contributions: in the VAL and LPG studies the LLM supplies a
candidate or a starting point and the sound symbolic component supplies correctness
[@valmeekam2023planning]. The Mystery row shows the design's limit: where the generator
has no useful prior, a sound verifier cannot create success, only prevent error. [Marr:A] And the guarantee is soundness relative to the
critics' models, not to the world or the user's intent; as those models are increasingly
LLM-written (Section 6), they become the weakest point. [Marr:C]

**Challenges and responses.** (i) *It is only generate-and-test.* Katz and colleagues
argue that placing an LLM inside the search loop (they discuss Tree of Thoughts and
related designs) gives up soundness and completeness and wastes computation, and that the
LLM should write the search components once [@katz2024thought]. The LLM-Modulo authors
accept incompleteness in exchange for flexibility and expressiveness beyond PDDL
[@kambhampati2024position]. The two positions agree on where the guarantee must live and
disagree on how much search the LLM should drive, and on whether completeness is worth
that flexibility. [Marr:A] (ii) *The evidence is thin.* The travel and scheduling studies
are preprints or workshop papers, with no peer-reviewed replication by another group
using the same critic bank found [corrected by verifier], and most travel queries
still fail; formalise-and-solve does far better on the same benchmark (Section 6).
[Marr:C]

**Open problem.** For a fixed domain, how does the probability that the generator proposes
no valid plan within k rounds grow with plan length, compared with a classical planner?

## 6. Relocating the LLM: formaliser, model-writer and code-writer

**Thesis.** Where the problem fits a representation with a complete solver, moving the LLM
from generator to translator or author of a symbolic artefact buys completeness as well as
soundness, provided the solver runs in a complete configuration (the model-writer study
does not report one), and success rates rise far above generate-and-test (mostly in
comparisons across studies; the model-writer study's comparison with VAL back-prompting on
the same tasks is the one head-to-head test). The guarantee then attaches to an LLM-written formal object
that nothing checks against the original problem. [Marr:C/A]

*Translator.* LLM+P has the LLM translate a natural-language problem into a PDDL problem
file, given a human-written domain file and one example, calls Fast Downward, and
translates the plan back. On seven IPC-derived domains of 20 tasks, it produced correct
plans for 85–100% of tasks in five domains (with a non-optimal configuration where optimal
search timed out), 20% in Termes and 0% in Floortile, and optimal plans for about 46% of
all tasks; GPT-4 planning directly mostly failed to produce feasible plans. Most failures
came from mis-specified problem files, such as missing initial conditions (preprint)
[@liu2023llmp]. [Marr:A]

*Model-writer.* Guan and colleagues had GPT-4 write a PDDL domain model, rendered it in
natural language for non-experts, and folded corrections from validators and humans back
in before a domain-independent planner planned. GPT-4's initial models (41 actions in
three domains) contained 59 errors as annotated by PDDL experts, and correcting the 56
factual ones took 59 feedback messages. On 48 tasks (27 Household, 21 Logistics) whose
goals GPT-4 translated into PDDL, Fast Downward with the LLM-acquired model found valid plans for 95% of Household and
100% of Logistics tasks, every failure a goal-translation error, against 15% and 0% for
GPT-4 alone and 48% and 33% for GPT-4 back-prompted by VAL; human effort went once into
the model, not into every plan [@guan2023leveraging]. [Marr:A] The paper claims the
planners' "correctness guarantee" but reports no search configuration and claims no
completeness, so the guarantee is soundness of returned plans for the corrected model and
the GPT-4-translated goals [@guan2023leveraging]. [Marr:C]

*The unverified link.* Planetarium checks generated PDDL problem files for semantic
equivalence with ground truth: for GPT-4o, 96.1% parsed and 94.4% were solvable, but only
24.8% were semantically correct [@zuo2025planetarium]. A planner run on such a file returns
a valid plan for the wrong problem. [Marr:C] A survey positions LLMs as formalisers of
specifications for off-the-shelf planners, not as planners, and lists among the open
challenges whether parsable, solvable specifications match user goals, the repair of
semantic rather than syntactic errors, and benchmark data leakage [@tantakoun2025llms].
[Marr:A]

*Code-writer.* Thought of Search (ToS) has the LLM write the successor function and goal
test as code for a standard search algorithm, arguing that most LLM-planning methods
abandon soundness and completeness and waste computation. On four representative
search problems this solved entire datasets with 100% accuracy using a few LLM calls,
originally with a human in the loop [@katz2024thought]; AutoToS replaces the human with
generic and domain-specific unit tests and again reaches 100% [@cao2026automating]. The
search is sound and complete if the code is correct, which unit tests check only as far as
they reach. GPT-4 also synthesised Python "generalised planners" for PDDL domains,
debugged against training tasks with execution and VAL feedback; they solved most
evaluation tasks in five of seven domains and few in Miconic and Spanner, and their plans
for new tasks carry no guarantee [@silver2024generalized]. LLM-written domain-dependent
heuristics, selected on training tasks and used in greedy best-first search, solved more
unseen and larger tasks than state-of-the-art domain-independent heuristics, every plan
being found by symbolic search [@correa2025classical]. [Marr:A] The two contrast cases
sharpen the thesis: where the LLM-written program replaces search, as in the generalised
planners, the guarantee disappears; where it only guides search, as a heuristic does, its
errors cost efficiency, never validity. [Marr:A]

*Formaliser for a solver.* Encoding a travel-planning query as constraint satisfaction
for sound and complete SMT solvers [@demoura2008z3] reached 93.9% on TravelPlanner, against
10% for o1-preview planning directly; it generalised to unseen constraints and a new
international dataset, and returned the unsatisfiable core of infeasible queries with
suggested repairs [@hao2025large]. [Marr:A]

The division of labour is classical: the LLM contributes domain knowledge once, as an
inspectable symbolic artefact, and the search that uses it carries the guarantee, as in
Newell and Simon's heuristic search over symbol structures [@newell1976computer]. [Marr:A]

**Challenge.** Relocation moves error to where it is silent: a wrong but parsable model
yields correct answers to the wrong question, and solver feedback cannot repair semantic
errors. The response is to spend human effort once on model correction
[@guan2023leveraging; @kambhampati2024position]. The model-writer study itself shows a
second unverified link: in its planner runs, every failure came from GPT-4's translation of
the goals into PDDL [@guan2023leveraging]. No controlled study
measures how often LLM-written domain models are wrong in ways validators cannot detect.
[Marr:C]

**Open problem.** What fraction of errors in LLM-written PDDL *domain* models are semantic
and validator-invisible? Planetarium-style equivalence checking of domains would answer it.

## 7. Mathematics: AlphaGeometry, AlphaProof and FunSearch

**Thesis.** In the mathematical systems every deduction or certification is performed by a
symbolic engine, proof kernel or program evaluator, relative to a formal statement that,
for the competition targets, humans wrote. The learned component addresses the step
classical provers found hardest: generating new terms (constructions, tactics, programs)
that create infinite branching. [Marr:A]

*AlphaGeometry.* A language model trained from scratch on 100 million synthetic theorems
and proofs is paired with a symbolic engine combining a deductive database
[@chou2000deductive] and an algebraic-reasoning module. The model proposes auxiliary
constructions, the "exogenous terms" that create infinite branching, while "all deduction
proof steps" go to the engine. On IMO-AG-30 (30 geometry problems from the International
Mathematical Olympiad, IMO) it solved 25, against 10 reported for the previous best method
(Wu's method, an algebraic procedure that reduces geometric statements to polynomial
equations) and 18 for the engine with human-designed heuristics. The ablation locates the
contributions: the deductive database alone solved 7, algebraic reasoning raised this to
14, and the model's constructions added 11. GPT-4 writing natural-language proofs solved
none. Problems were hand-translated into a specialised geometry language, which cannot
express inequality and combinatorial problems [@trinh2024solving]. [Marr:A] A
re-examination of the same 30 problems shifts the credit further toward symbols: Wu's
method alone solves 15 (of the 26 that could be translated into the software used for it,
against the 10 reported above); Wu's method with the deductive database and algebraic
reasoning solves 21 of the 30 on a laptop CPU with a five-minute limit per problem, with no
learned component; and AlphaGeometry plus Wu's method solves 27 of the 30 (preprint;
workshop paper) [@sinha2024wus]. AlphaGeometry 2 extended the language (coverage of
2000–2024 IMO geometry problems from 66% to 88%), strengthened the engine and replaced the
language model, raising the solve rate on those problems from 54% to 84% (preprint)
[@chervonyi2025gold]. [Marr:A]

*AlphaProof.* AlphaProof is a reinforcement-learning agent inspired by AlphaZero, in the
line of AlphaGo's Monte Carlo tree search with policy and value networks
[@silver2016mastering], that searches for proofs in Lean 4 [@demoura2021lean]. A
Gemini-based formaliser turned about 1 million natural-language problems into about 80
million formal statements for practice, and a test-time procedure generates and learns from
variants of the hardest problems. At IMO 2024 it solved three of the five non-geometry
problems, including the hardest; with AlphaGeometry 2 solving the geometry problem, the
combined score was silver-medal-equivalent, after multi-day computation
[@hubert2025olympiad]. [Marr:A]
The paper states the guarantee and its limits: soundness is "guaranteed by Lean's kernel";
each proof or disproof gets a final independent kernel check "assuming the soundness of
the Lean kernel and the declared axioms"; and the IMO problems, like the evaluation
benchmarks, were "manually formalized in Lean by experts" [@hubert2025olympiad]. Errors in
autoformalised practice statements therefore cannot yield an unsound proof of a target;
they only affect what is practised. [Marr:C]

*Autoformalisation*, which these systems avoid by hand-formalising targets, is a real
bottleneck: an early study translated 25.3% of competition problems perfectly into
Isabelle/HOL [@wu2022autoformalization]; Draft-Sketch-Prove showed that LLM-written proof sketches guide
an automated prover from 20.9% to 39.3% on competition problems, the prover certifying the
proof [@jiang2023draft]. *FunSearch* pairs a pretrained LLM with a "systematic evaluator"
in evolutionary program search, finding cap-set constructions larger than the best known
and new online bin-packing heuristics [@romeraparedes2024mathematical]; the evaluator
certifies that a discovered object meets the specification, while a heuristic's generality
beyond the evaluated instances is empirical. [Marr:A]

**Challenges.** The geometry and AlphaProof evaluations used benchmarks the developers
built or had experts formalise, and no independent replication of the IMO 2024 AlphaProof
results on newly formalised problems was found. [Marr:C]

**Open problem.** At matched compute on a fresh, independently translated problem set, how
much of AlphaGeometry's learned constructor can Wu's method or Gröbner bases replace?

## 8. Logic, vision and program synthesis

**Thesis.** In solver-backed logic, neurosymbolic vision and program synthesis, the answer
is faithful to a formal parse or program, not to the problem as stated. The residual error
lies in the unverified step that produces the parse or program (semantic mistranslation in
logic, perception and parsing in vision, generalisation beyond the demonstrations in
program synthesis), and solver feedback cannot detect it. [Marr:C/A]

Logic-LM translates a problem into one of four formal languages, each with a
deterministic solver (Pyke for logic programming, Prover9 for first-order logic,
python-constraint, Z3 for SMT), and refines the translation from solver error messages.
Across ProofWriter, PrOntoQA, FOLIO, LogicalDeduction and AR-LSAT it reported average
relative gains of 39.2% over standard prompting and 18.4% over chain-of-thought, growing
with reasoning depth. Refinement raised the rate of executable formalisations, but
accuracy plateaued because solver errors expose syntactic, not semantic, mistranslations;
execution rates were near-complete on synthetic datasets and much lower on the
expert-written FOLIO and AR-LSAT [@pan2023logiclm]. [Marr:A] LINC casts the LLM as a
semantic parser into first-order logic and Prover9 as reasoner, with a majority vote over
sampled formalisations. On ProofWriter, the 15.5-billion-parameter StarCoder+ with LINC
beat GPT-3.5 and GPT-4 using chain-of-thought by 38 and 10 points; GPT-4 with LINC beat
GPT-4 with chain-of-thought by 26 points on ProofWriter and was comparable on FOLIO; the two
methods failed on different items [@olausson2023linc]. [Marr:A] SatLM has an automated
theorem prover derive the answer from an LLM-written declarative specification, which
"can guarantee the correctness of the answer with respect to the parsed specification"
[@ye2023satlm]; PAL offloads steps to a Python interpreter [@gao2023pal]; Faithful CoT
pairs an LLM translator with a deterministic solver so that the reasoning chain is by
construction a faithful explanation of the answer [@lyu2023faithful]. [Marr:A] A small
model with a prover thus beats far larger models reasoning in text on the synthetic
ProofWriter, but the advantage shrinks on the expert-written FOLIO, where translation is
harder. Where translation succeeds, the inference step benefits from being symbolic; but
it is faithful "with respect to the parsed specification", not to the problem. [Marr:C/A]

*Vision.* NS-VQA recovers a structured scene representation from an image and a program
from a question, then executes the program symbolically, reaching 99.8% on CLEVR, a
synthetic benchmark of compositional questions about rendered scenes of simple objects
[@johnson2017clevr], with high data efficiency and an inspectable execution trace
[@yi2018neuralsymbolic]. The Neuro-Symbolic Concept Learner (NS-CL) learns visual
concepts, word meanings and semantic parsing jointly by executing symbolic programs over an
object-based scene representation, and generalises to new attributes, compositions, scenes
and program domains [@mao2019neurosymbolic]. Execution is deterministic; perception and
parsing are not verified. [Marr:A]

*Program synthesis.* DreamCoder writes programs in a domain-specific language (DSL) that
it extends with new symbolic abstractions, alternating with training a network to guide
search; it rediscovered basic functional-programming concepts, vector algebra and
classical physical laws, building multi-layered, interpretable, reusable libraries
[@ellis2021dreamcoder; @ellis2023dreamcoder]. [Marr:A] The Abstraction and Reasoning
Corpus (ARC) was designed to measure skill acquisition on novel tasks, and Chollet called
it "perhaps best understood as a program synthesis benchmark" (preprint)
[@chollet2019measure, sec. III.1.4]. The ARC Prize 2024 raised the private-set state of the
art from 33% to 55.5%, driven by "deep learning-guided program synthesis and test-time
training" (non-peer-reviewed report) [@chollet2024arc]. [Marr:C] A peer-reviewed analysis
found that inductive program synthesis and transduction (predicting outputs directly with a
network) solve *different* problems, induction excelling at precise computation and
composing concepts, and that their ensemble approaches human-level performance
[@li2025combining]. [Marr:A] In 2025 the top competition score on ARC-AGI-2 was 24%, with
per-task "refinement loops" (iterative program optimisation guided by feedback) the
defining theme (non-peer-reviewed report) [@chollet2026arc]. [Marr:C] A synthesised
program is guaranteed only to fit the
demonstration pairs. [Marr:C] Program synthesis over a DSL is where this literature touches the
"languages of thought" programme, in which human concept learning is modelled as finding
short programs in a mental language [@dehaene2022symbols] (Chapters 01 and 07). [Marr:C/A]
(link: that one program-description format underlies both; the engineering results do not
test it)

**Challenges and responses.** Chollet had judged that ARC "does not appear to be
approachable by any existing machine learning technique (including Deep Learning)"
[@chollet2019measure, sec. III.1.4]. By 2024, transduction-only entries (networks trained
at test time to predict outputs) and induction-only entries each scored around 40%, and
"only an ensemble of both can compete for the state of the art" (non-peer-reviewed report)
[@chollet2024arc, sec. 3.3]; the two solve different problems [@li2025combining].
[Marr:C] This qualifies any claim that discrete program search alone suffices on few-shot
novelty, but neither method subsumes the other, so transduction does not replace program
search either. [Marr:A] A second qualification weakens ARC-AGI-1 as evidence for either
side: 49% of its private set had been solved by at least one 2020 brute-force
program-search entry, so much of it is "overly susceptible" to brute force and "does not
carry a useful signal towards AGI", and guided synthesis had not yet decisively beaten
brute-force search over a DSL [@chollet2024arc, secs. 3.1 and 4.2]. The organisers'
response is that guided search is expected "to pull away from brute-force search" and
that ARC-AGI-2 was built in answer [@chollet2024arc, secs. 3.1 and 4.2]. [Marr:C]

**Open problem.** What share of solver-backed reasoning errors is semantic
mistranslation? Equivalence checking of FOLIO formalisations would measure it.

## 9. Taxonomies: where the symbolic component sits

**Thesis.** The taxonomies sort engineering architectures by where the symbolic component
sits; they are not theories of human reasoning. The programmatic statements divide on
whether symbols belong in an explicit module or inside a network's representations, and
every system above takes the first option for its guaranteed step. [Marr:A]

Kautz distinguishes six designs [@kautz2022third]: (1) `Symbolic Neuro symbolic`, the
standard pipeline from symbolic inputs to symbolic outputs; (2) `Symbolic[Neuro]`, a
neural subroutine inside a symbolic problem solver, prototypically AlphaGo's tree search
with a neural evaluation function [@silver2016mastering]; (3) `Neuro | Symbolic`, a network
that converts non-symbolic input into a structure for a symbolic reasoner, such as NS-CL;
(4) `Neuro: Symbolic → Neuro`, a network trained on data generated by symbolic rules, such
as Lample and Charton's symbolic integration [@lample2020deep]; (5) `Neuro_{Symbolic}`,
symbolic rules as templates for network structure, such as tensor-product representations
and logic tensor networks; and (6) `Neuro[Symbolic]`, a symbolic engine embedded in a
neural one, which he judges most promising. [Marr:A] He limits the cognitive claim of
type 6 explicitly: though inspired by dual-process models, "it certainly does not model the
brain at what Marr called the implementation level" and "may even differ at the
algorithmic level"; he also proposes that the fast neural system could
be trained on the engine's input–output pairs and call it less often over time
[@kautz2022third]. [Marr:A/I] (link: the claim disavows implementational and possibly
algorithmic equivalence with human cognition)

**Table 2. The systems of Sections 5–8 in Kautz's scheme.**

| System | Kautz type | Reason |
|---|---|---|
| AlphaGo, AlphaProof | 2 | search and kernel-checked proof in charge; network as policy and value |
| AlphaGeometry | 2, trained as type 4 | engine runs and calls the model at branching points; model trained on engine-generated proofs |
| NS-VQA, NS-CL | 3 | perception to symbolic scene, then symbolic execution |
| LLM+P, Logic-LM, LINC, SatLM, PAL | 3 | language as input; LLM translates, solver infers |
| LLM-Modulo | closest to 2 | symbolic test loop in charge; network generates rather than evaluates |
| LLM-built PDDL models, ToS, LLM-written heuristics, generalised planners | none cleanly | LLM writes artefacts once (for the PDDL models it also translates each task's goal); search or execution runs without it |

[Marr:A]

Garcez and Lamb present neurosymbolic AI as a "third wave" integrating neural learning
with symbolic knowledge representation and reasoning "in a principled way", arguing from
two decades of neural-symbolic computing that this addresses trust, safety,
interpretability and accountability [@garcez2023neurosymbolic]; their earlier statement
names representation, extraction, reasoning and learning as the main characteristics of a
neural-symbolic system, with representation of symbolic knowledge in networks its
"cornerstone" [@garcez2019neuralsymbolic]. [Marr:A] Marcus calls for hybrid architectures
with abstract knowledge and reasoning over it (non-peer-reviewed essay) [@marcus2020next],
on the ground that operations over variables must be represented explicitly
[@marcus2001algebraic]. [Marr:C/A] (link: the computational demand to generalise
universally quantified functions beyond the training space is, on his argument, met only
by explicit operations over variables) Smolensky and colleagues' "neurocompositional
computing" instead represents compositional structure within neural vector spaces through
tensor-product representations, placing symbols at the representational level of a
network rather than in a separate module [@smolensky2022neurocompositional] (Chapters 08
and 12). [Marr:A/I] (link: that vector operations implement symbolic composition) The
dissociation between formal linguistic and functional competence supplies a
cognitive-science rationale for the modular division of labour: LLMs as interfaces to
language, specialised modules for reasoning [@mahowald2024dissociating] (Chapter 10).
[Marr:C/A] (link: a dissociation between two competences, in human brains and in LLM
behaviour, is taken to favour separate components for them)

Three internal debates follow. *Explicit module or neural implementation?* Every system
reviewed is of the explicit-module kind; none uses neurally implemented symbols for its
guaranteed step. Fodor and Pylyshyn allowed connectionism only as an implementation of a
classical architecture [@fodor1988connectionism], but in these systems the network is a
separate proposal generator, not an implementation of the symbolic component: a different
relation from the one they discussed (Chapter 13). *What role for the LLM?* Generator of
candidates, models and critics (LLM-Modulo), translator (LLM+P, LINC, Logic-LM) or one-off
author of artefacts (ToS): the designs disagree about where approximate knowledge enters,
not about where guarantees come from. *Compile or accrete?* Chollet's formalism treats
the intelligent system as a program-synthesis engine and sketches an ARC solver that
searches a DSL hard-coding Core Knowledge priors, ranking candidates by a criterion that
"may be trained" on earlier solutions (preprint) [@chollet2019measure, secs. II.2.3 and
III.1.4]; guidance of that search by deep learning is the ARC Prize 2024 report's later
reading (non-peer-reviewed report) [@chollet2024arc, sec. 3.1]. On ARC, induction does
best in an ensemble with transduction (Section 8), and DreamCoder grows a library of
symbolic abstractions [@ellis2021dreamcoder]; Kautz instead proposes training the network
on the engine's results so that it calls the engine less often [@kautz2022third]. All put
discrete programs at the centre; they differ on whether expertise accrues as symbolic
abstractions or as network weights trained on symbolic outputs, the type 4 regime whose
transfer is untested (below). [Marr:A]

**Challenge from the type 4 regime.** Lample and Charton reported a sequence model
outperforming computer algebra systems on symbolic integration [@lample2020deep]. Davis
replied that it handles only a limited subset of problems and that the test set has
built-in biases, so the claim to outperform Mathematica "needs to be very much qualified"
(non-peer-reviewed commentary) [@davis2019use]. Whether training on an engine's outputs
transfers its systematic generalisation has not been tested directly. [Marr:C]

**Open problem.** On a fixed task with a formal ground truth and held-out structural
compositions (Chapter 09), which of Kautz's six types generalises best when compared head
to head?

## 10. The strongest challenges: verifiable-reward training and the 2025 olympiad proofs

**Thesis.** Training against a rule-based checker moves the symbolic test from inference
to training, where it shapes the policy but guarantees nothing at test time. The 2025
olympiad results split into formal systems, guaranteed by the Lean kernel or a geometry
engine, and natural-language systems judged by human graders; the latter are the most
direct challenge to the unreliability of LLM self-verification, but mostly
non-peer-reviewed and unguaranteed. [Marr:C/A]

*Reinforcement learning with verifiable rewards (RLVR).* DeepSeek-R1-Zero was trained with
GRPO on a pretrained base using only rule-based accuracy and format rewards; learned reward
models were avoided because the policy exploits their errors ("reward hacking"). On the
2024 American Invitational Mathematics Examination (AIME), pass@1 (the share of problems
solved by a single sample; pass@k counts a problem solved if any of k samples is correct)
rose from 15.6% to 77.9%, and DeepSeek-R1 reached 79.8% [@guo2025deepseekr1]. The
authors credit the base model's "substantial potential" together with hard questions, a
reliable verifier and sufficient compute; their supplement notes the base model's exposure
to reasoning-trace data and reports a control on an earlier base model meant to show that
reasoning strategies develop without it [@guo2025deepseekr1]. [Marr:C/A] GRPO was
introduced with DeepSeekMath (preprint) [@shao2024deepseekmath], and the term RLVR
comes from the Tülu 3 paper [@lambert2024tulu]. Earlier work instead trained *learned*
verifiers to rank sampled solutions (preprint) [@cobbe2021training] or reward models from
about 800,000 step-level labels [@lightman2024lets]. [Marr:A]

The structural point for this chapter: the RLVR reward is a symbolic checker (answer
match, unit tests or a proof kernel), so training is generate-and-test with a sound test,
the LLM-Modulo structure moved from inference to training. [Marr:A] The checker guarantees
the correctness of *rewarded* training outputs; at inference the model's outputs carry no
guarantee unless a checker runs again, as in LRM-Modulo [@valmeekam2025systematic].
Whether RLVR adds procedures or reweights the base model's is contested. For
reweighting: base models win at large k in pass@k comparisons [@yue2025does]; random
rewards help one model family through a clipping bias [@shao2025spurious]; a single
training example gives large gains, mostly format correction [@wang2025reinforcement]; in
small models pretrained from scratch on controlled data mixtures, RL converges on one
pretraining distribution's format [@zhao2025echo]; and RL improved a base model only if it
already showed behaviours such as verification and backtracking, which priming, even with
wrong answers, could supply [@gandhi2025cognitive]. Against this, prolonged RL solves some
tasks the base never solved at any k, although on others, notably in mathematics, the
boundary stayed level or narrowed [@liu2025prorl], and a chain-of-thought-aware metric
shows RLVR extending the boundary [@wen2026reinforcement]. Chapter 09 reviews this
evidence. Most of it is
behavioural [Marr:C], and it bears on procedures only through an inference: if the base
model solves a problem at some k, a procedure that solves it was already available to
sampling, so pass@k bounds what RL changes without identifying it. [Marr:C/A] No study
compares the internal procedures of a base model and its RLVR descendant; Chapter 12 sets
out the methods such a comparison would need.

*The olympiad results.* Table 3 separates what the symbolic component guarantees from
what the network contributes.

**Table 3. Olympiad-level mathematical systems: locus of verification and status.**

| System | Network contributes | Symbolic guarantee | Correctness established by | Result | Status |
|---|---|---|---|---|---|
| AlphaGeometry [@trinh2024solving] | auxiliary constructions | deduction engine; each step a rule application | engine, on hand-translated statements | 25/30 IMO-AG-30 | peer-reviewed |
| Wu + deduction engine [@sinha2024wus] | nothing | algebraic method plus engine | engine | 21/30; 27/30 with AlphaGeometry | preprint; workshop |
| AlphaGeometry 2 [@chervonyi2025gold] | constructions | strengthened engine | engine | 84% of 2000–2024 IMO geometry | preprint |
| AlphaProof [@hubert2025olympiad] | tactics; autoformalised practice | Lean kernel | kernel, on expert-formalised targets | 3/5 non-geometry, IMO 2024 | peer-reviewed |
| Seed-Prover [@chen2025seedprover] | proof search; lemmas | Lean kernel; geometry engine | kernel, on expert-formalised targets | 4/6 IMO 2025 by deadline, 5/6 after | preprint |
| Aristotle [@achim2025aristotle] | Lean search; informal lemmas | Lean kernel; geometry solver (outside Lean) | kernel and solver, on hand-formalised statements | formally verified gold-equivalent, IMO 2025 | preprint |
| Gemini Deep Think [@luong2025advanced] | natural-language proofs | none | IMO coordinators | 35/42, IMO 2025 | non-peer-reviewed (company blog) |
| OpenAI experimental model [@bechard2025openai] | natural-language proofs | none | three former IMO medallists | 35/42, IMO 2025 | non-peer-reviewed (journalism) |
| Huang–Yang pipeline [@huang2025winning] | proofs; learned self-critique and revision | none | the authors' own assessment | 5/6 IMO 2025 with each of three models | preprint |
| DeepSeekMath-V2 [@shao2025deepseekmathv2] | proofs; learned proof verifier as reward | none | the authors' mathematical experts | gold-level IMO 2025; 118/120 Putnam 2024, with scaled test-time compute | preprint |

[Marr:C/A] (link: the "network contributes" and "symbolic guarantee" columns locate
components, an algorithmic matter; the result and correctness columns are computational)

Seed-Prover's fifth IMO 2025 proof came after the deadline, three of its proofs needed a
"heavy" setting that runs for days, and it proved 121 of 155 formalised past IMO problems
[@chen2025seedprover]. The Gemini model worked
within the 4.5-hour limit, and its blog notes that the coordinators' certification of the
proofs "does not extend to validating our system, processes, or underlying model"
[@luong2025advanced]; the OpenAI model worked in two 4.5-hour
sessions without tools or the internet [@bechard2025openai]. The Huang–Yang paper offers
its verbatim proofs as the primary evidence, without independent grading; GPT-5 was
released after the competition, the first Gemini solutions to two problems used general
hints (later reproduced without them), and MathArena's independent, human-graded
best-of-32 results for the same three models were 31.6%, 21.4% and 38.1%
[@huang2025winning]. [Marr:C] Independent full-proof grading shows a
persistent gap: the Open Proof Corpus, more than 5,000 human-evaluated LLM proofs, found
final-answer accuracy and proof validity diverging, with only 59.5% of one model's correct
answers backed by a correct proof [@dekoninck2025open]; expert full-proof grading on the
2025 USA Mathematical Olympiad, within hours of its release, found no model above 30% and
most below 5% (preprint) [@petrov2025proof]; and MathArena reported top models below 40%
on IMO 2025 at the time of its evaluation [@balunovic2025matharena]. [Marr:C] These
evaluations graded publicly available models (MathArena's included the three models of
the Huang–Yang pipeline), not the experimental systems behind the coordinator-certified
and journalist-reported scores. They show how often final answers and valid proofs
diverge in general; they do not show that those two results are wrong. [Marr:C]

**Separating guarantee from contribution.** In the formal systems every guarantee comes
from the Lean kernel or a geometry engine, relative to expert-written statements, and the
network contributes search guidance. In the natural-language systems nothing symbolic
checks the proof: correctness is established afterwards by human graders or the authors,
and the generate–verify–revise loops of the Huang–Yang pipeline and DeepSeekMath-V2 use a
learned verifier, not a sound one. [Marr:A]

**Assessment (honesty clause).** These are real results that the symbolic camp must
answer. A coordinator-certified 35 of 42 at the IMO is competition-level natural-language
proof without an external formal verifier, and pipelines with learned self-verification
sit uneasily with a strong reading of Section 3, whose evidence came from GPT-4-generation
models. No published reply from the symbolic camp addressing them specifically was found.
Three limits hold nonetheless. Gold-medal scores are computational-level facts about one
competition: they show what was computed on six problems, not which procedure computed it
or how reliably on unseen problems, and the independent grading shows answers and valid
proofs diverging [Marr:C]; inferring a reliable verification *algorithm* from them would
cross from C to A without a linking argument. The strongest natural-language claims are
not peer-reviewed, and one rests on journalism. And no result shows that learned
self-verification carries a guarantee. The boundary is therefore qualified, not
withdrawn: learned self-verification has reached competition-level performance on
natural-language proofs, and sound guarantees still come only from symbolic checkers.
[Marr:C/A] The trace critique of Section 4 undercuts the inference from readable traces to
a human-like algorithm but does not touch these scores.

**How to read the hybrids.** The results also bear on whether the hybrids of Sections 5–8
show that a symbolic component is needed or are engineering conveniences that learned
components may absorb. This dichotomy and the verdict below are the review's inference; no
verified source states them in these terms. For the first reading, Marcus cites AlphaGo,
where "Deep learning alone produces weaker play", and Google's continued use of its
Knowledge Graph, which "speaks both to the value of symbols and the value of hybrids"
(non-peer-reviewed essay) [@marcus2020next, sec. 2.1.2]. For the second, Kautz says that
Lample and Charton's network, trained on a symbolic system's outputs, "so thoroughly
absorbed its lessons that it could simply guess the correct answer", and proposes that a
network trained on a solver's input/output pairs could "learn to invoke System 2 less
frequently", which reduces the symbolic component's use without removing it, in the design
he judges most promising (Section 9) [@kautz2022third; @lample2020deep]; Marcus reports,
at second hand, Hinton likening hybrid models to "obsolete gasoline engines in the era of electric cars" and
Bengio's bet that "deep learning variants can achieve the form of symbolic-like computation
which humans may actually perform but using a substrate very different from GOFAI"
[@marcus2020next, secs. 2.1.3–2.1.4]. The symbolic camp replies that Lample and Charton's
system handles "only a quite limited subset" of problems (non-peer-reviewed commentary)
[@davis2019use], and that one "can't take it for granted that any given neural network
offers an alternative" to symbol manipulation until its components are mapped onto
symbolic operations [@marcus2020next, sec. 2.1.4]. [Marr:A] The review's verdict, on the
evidence reviewed: the first reading holds for guarantees, since no learned component in
Sections 5–10 supplies one; for performance alone the second cannot be excluded, since the
natural-language olympiad systems scored at competition level without a symbolic checker,
in results that are mostly not peer-reviewed (Table 3). [Marr:C/A]
(link: in every system reviewed a guarantee is secured by a formally specified component,
an algorithmic fact; a performance score is a computational-level fact that does not
identify the component that produced it)

**Open problem.** What fraction of the natural-language IMO 2025 proofs claimed at gold
level pass the Lean kernel once formalised?

## 11. Synthesis: where truth-preserving inference happens

**Thesis.** In every architecture reviewed, truth-preserving inference with a guarantee is
performed by a discrete symbolic component; the network contributes proposals and
translations; and nothing guarantees that the formal statement or model matches the
natural-language problem. [Marr:C/A]

**Table 4. Location of the guarantee, system by system.**

| System | Neural role | Symbolic role | Guarantee | Relative to | Unverified link |
|---|---|---|---|---|---|
| LLM-Modulo with VAL; LRM-Modulo [@kambhampati2024position; @valmeekam2025systematic] | candidate plans; help write models and critics | hard critics; meta-controller | soundness of returned plans; no completeness | critics' domain models | model and critic construction |
| LLM+P [@liu2023llmp] | natural language to PDDL problem and back | Fast Downward | correct (optimal in optimal configuration); complete within time bound | human domain file plus LLM problem file | problem-file translation |
| LLM-built PDDL models [@guan2023leveraging] | write domain model; translate goals; mediate feedback | validators; Fast Downward (configuration not reported) | soundness of returned plans; completeness not claimed | corrected domain model and LLM-translated goals | residual model errors; goal translation |
| ToS / AutoToS [@katz2024thought; @cao2026automating] | successor and goal-test code | uninformed search over code-defined space | sound and complete if code correct | code, checked by unit tests | test coverage |
| LLM-written heuristics [@correa2025classical] | heuristic code | greedy best-first search over the PDDL model | every returned plan valid in the model | human-written PDDL model | none for validity; heuristic quality affects only search effort |
| Generalised planners [@silver2024generalized] | planner program | program execution; VAL only while debugging on training tasks | none for new tasks | training tasks | the program's generality |
| SMT travel planner [@hao2025large] | query to constraints | SMT solver | sound and complete for satisfiability; unsatisfiable cores | formal encoding | query formalisation |
| AlphaGeometry [@trinh2024solving] | auxiliary constructions | deduction engine | each step a rule application | translated statement; rule set | manual translation |
| AlphaProof [@hubert2025olympiad] | tactics; practice autoformalisation | Lean kernel | proof term type-checks | formal statement; kernel and axioms | manual formalisation of targets |
| FunSearch [@romeraparedes2024mathematical] | programs | evaluator | objects meet the specification | evaluator's specification | heuristics' generality |
| Logic-LM, LINC, SatLM [@pan2023logiclm; @olausson2023linc; @ye2023satlm] | natural language to logic or constraints | Pyke, Prover9, python-constraint, Z3 | answer follows from formal premises | parsed specification | semantic parse |
| NS-VQA, NS-CL [@yi2018neuralsymbolic; @mao2019neurosymbolic] | perception; question parsing | program executor | deterministic, transparent execution | recovered scene and program | perception and parsing |
| DreamCoder, ARC synthesis [@ellis2021dreamcoder; @li2025combining] | guide program search | DSL interpreter; check on examples | consistency with demonstrations | demonstration pairs | generalisation to test input |

[Marr:C/A] (link: the role columns locate components, an algorithmic matter; the
guarantee columns state what is computed relative to what)

RLVR-trained models and the natural-language olympiad systems (Section 10) have no row:
nothing symbolic checks their outputs at inference. The formal provers of Table 3
(Seed-Prover, Aristotle) share AlphaProof's row. Where a row has a guarantee, it is of one
of four kinds: soundness of returned outputs (LLM-Modulo and LRM-Modulo, LLM-built PDDL
models, LLM-written heuristics, AlphaGeometry, AlphaProof, FunSearch); soundness, and
completeness where the solver is complete, relative to a formal model (LLM+P, ToS, the SMT
pipeline); faithfulness of the answer to a formal specification or parse (Logic-LM, LINC,
SatLM, Faithful CoT, NS-VQA, NS-CL); and consistency with demonstrations only (DreamCoder, ARC synthesis). The
generalised planners have none for new tasks. None covers the match between formal
statement and problem. Where the LLM writes the statement and errs, the guarantee
attaches to the wrong object, as with Planetarium's 24.8% semantic correctness, Logic-LM's
unrepairable semantic mistranslations, LLM+P's missing initial conditions and the
goal-translation errors behind every planner failure in the model-writer study
[@zuo2025planetarium; @pan2023logiclm; @liu2023llmp; @guan2023leveraging]. [Marr:C] The
network's contribution,
in every case, is the generative step the symbolic component cannot perform efficiently
alone (constructions, tactics, candidate plans, heuristics, translation into a formal
language), the steps classical AI also found hardest to automate; its errors cost
completeness or efficiency, not soundness, except where it writes the formal object (the
statement, domain model, critic or search code) against which the guarantee is defined.
[Marr:A]

**The linking argument to minds.** The guarantee always lives in a component whose
operations are discrete, formally specified and uniform over inputs of the right type,
the component that meets the criteria for symbolic computation of Chapters 00 and 09.
This evidence is architectural, not psychological: it shows where engineers have had to
put such a component to obtain guarantees, and Section 10 suggests that
competition-level performance, without guarantees, can be reached without one. That is consistent with, but does not establish,
the classical claim that minds which reason reliably contain one [@fodor1988connectionism;
@newell1976computer]. [Marr:A] (link: from an engineering necessity in artificial systems
to a constraint on cognitive architecture, which needs the further premise that human
reasoning carries guarantees of the same kind; the human baselines of Section 2 do not
supply it) The architectures say nothing about the implementational level, as Kautz's
disavowal makes explicit for his own design [@kautz2022third]. [Marr:I]

## Summary

- Run autonomously, GPT-4 averaged about 12% valid plans across domains; its Blocksworld
  success fell from 210 of 600 to 1 of 600 under structure-preserving renaming, so its
  residual success did not come from a procedure over the domain model; a specialised
  prompting method reports more on standard Blocksworld but is untested on renamed or
  larger instances, and its comparisons with the verifier loop and the human baseline are
  not shown to use the same instances. [Marr:C/A]
- Chain-of-thought gains were subclass-specific and decayed beyond demonstrated sizes;
  self-critique lowered accuracy in three of four domains because the LLM rejected most
  correct answers; verifier-loop gains come mostly from sound external tests, as the
  resampling control shows. [Marr:C/A]
- The reasoning models evaluated on PlanBench (o1) gained greatly but still collapse with
  plan length, detect unsolvability poorly and give no guarantee [Marr:C]; intermediate
  tokens can in principle serve as working memory, but because answers survive corrupted
  traces they are not reliably derivations on which answers depend [Marr:C/A].
- LLM-Modulo is sound relative to its hard critics' models and incomplete;
  formalise-and-solve designs add completeness and succeed far more often where a
  complete solver applies. [Marr:C/A]
- Across planning, mathematics, logic, vision and program synthesis, guaranteed
  truth-preserving inference is performed by a discrete symbolic component, relative to a
  formal statement or model whose translation from natural language is unverified (in
  the model-writer study, every planner failure came from GPT-4's goal translation); where
  an LLM-written program replaces the symbolic search, the guarantee disappears.
  [Marr:C/A]
- On ARC, program search and direct transduction solve different problems, and each
  scored about 40% alone in 2024 [Marr:C], so neither method subsumes the other [Marr:A];
  much of ARC-AGI-1 yields to brute-force search, which weakens it as evidence for either
  side (non-peer-reviewed report). [Marr:C]
- The taxonomies classify engineering architectures; every system reviewed puts an
  explicit symbolic module, not neurally implemented symbols, in charge of its guaranteed
  step. The evidence is consistent with, but does not establish, the classical claim that
  reliable reasoning needs a symbolic component. [Marr:A]
- Reading the hybrids as showing that a symbolic component is needed, or as conveniences
  that learned components may absorb, is the review's dichotomy, with Marcus and Kautz as
  anchors for the two readings. The review's verdict, on the evidence reviewed: a symbolic
  component is needed for guarantees, which only formally specified components supplied;
  for performance alone absorption cannot be excluded, since a score does not identify the
  component that produced it. [Marr:C/A]
- RLVR puts a symbolic checker into training but gives no guarantee at inference; the
  2025 natural-language olympiad proofs are the most direct challenge to the unreliability
  of learned self-verification, but are largely non-peer-reviewed and unguaranteed, and
  independent grading of publicly available models shows answers and valid proofs
  diverging. [Marr:C/A]

## Open questions

- Do human participants given Mystery Blocksworld and its 20–40-step variants, with the
  PDDL description, show the name-dependence of LLMs, or does their success track the
  domain model?
- On one reported instance set that includes Mystery Blocksworld and 20–40-step plans, how
  do AoT+ prompting, LLM-Modulo and human participants compare?
- On procedurally generated planning domains with no published instances, does an LRM
  trained on validator-filtered traces generalise to longer plans and obfuscated names at
  the rate of a classical planner?
- On a fixed domain, how fast does the probability that an LLM-Modulo generator proposes
  no valid plan within k rounds grow with plan length?
- Across verifiers of graded soundness (sound, LLM-based, learned against a sound
  checker), how much of a verifier-loop gain survives when feedback is reduced to
  accept/reject?
- What fraction of errors in LLM-written PDDL domain models, goal translations and
  critics, and in first-order formalisations of expert-written logic problems such as
  FOLIO, are semantic and undetectable by validators or solvers, as measured by
  equivalence checking against ground truth?
- At matched compute on a fresh, independently translated geometry set, how many
  AlphaGeometry solutions survive when the learned constructor is replaced by Wu's method
  or Gröbner-basis methods?
- Does a network trained on a symbolic engine's input–output pairs (Kautz's type 4)
  generalise to held-out structural compositions defined by the engine's grammar? The
  answer would bear, for that task, on whether learned components can absorb the symbolic
  one (Section 10).
- On a few-shot benchmark that resists brute-force search, does deep-learning-guided
  program search beat both brute-force DSL search and transduction?
- What fraction of natural-language olympiad proofs claimed at gold level pass the Lean
  kernel once formalised?
- Does training a frontier-scale model on olympiad proofs with corrupted intermediate
  steps leave final-answer accuracy unchanged, as with A* traces?
- On a problem family defined by a formal grammar, does RLVR yield a model that solves
  instances its base model never solves at any k, and does causal analysis (Chapter 12)
  show a new mechanism rather than reweighting?

## Relation to the semantics and harness (non-evidential)

This section relates the chapter's evidence to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006): it adds no empirical claim and cites only keys used above. CFS
defines classes and "does not prove that any human, machine, institution or lineage
belongs to the classes defined" (Part 0, "What this document does not claim"); evidence
cannot prove or refute its definitions. Marr tags describe the evidence; the grain index ℓ
is part–whole, not a Marr level. "Spec" and "Audit" name files in `semantics/spec/` and
`semantics/audit/`.

### Bearing on the Claude Fable Semantics

1. **Part IX, "Bearing".** Draws on Section 3 [@stechly2025self] [Marr:C/A]. *Supplies a
   test case.* A representation "only *that* a ground tells against a target, without how,
   is a signal with a target". A sound accept/reject verdict is such a signal; on a
   natural reading of (K1), the LLM critic's violations "that were not there" lack
   bearing. Resampling against the bare signal kept most of the gain; first-error detail
   added 27 points only in Blocksworld. CFS claims nothing about which helps.
2. **Part IX, "Reason use"; Part XVI, Derivation 9, "Output descriptions do not determine
   accounts".** Draws on content-insensitive ReAct traces [@verma2024brittle] (Section 3),
   corrupted traces [@valmeekam2025beyond] and unacknowledged hints [@chen2025reasoning]
   (Section 4) [Marr:C/A]. *Analogy; candidate test cases.* A response that "stays as it
   was when the represented connection is reversed, has not used the reason, whatever
   reasons are reported for it"; Derivation 9 covers "attribution from emitted text". Text
   and dependence come apart here, but these manipulations only approximate the clause's
   per-response edits of represented objections.
3. **Part IX, "Receipts".** Draws on Table 4 (Section 11): unit-tested code
   [@cao2026automating], programs fitting demonstrations [@li2025combining],
   kernel-checked proofs [@hubert2025olympiad] [Marr:C/A]. *Supplies test cases.* "A
   receipt from tests covers the pairs tested; a receipt from a derivation ... covers the
   contract within the derivation's stated scope; neither stands in for the other."
4. **Part III, "Scope, and a question that can be wrong".** Draws on Planetarium's 24.8%
   semantic correctness [@zuo2025planetarium], goal-translation failures
   [@guan2023leveraging] and solver-invisible mistranslation [@pan2023logiclm]
   (Sections 6, 8, 11) [Marr:C]. *Shows an assumption is non-trivial.* A question "may
   fail to pick out its alleged target", and exposing that "is another question with its
   own contract". The evidence locates much error there; an Account verdict concerns the
   encoded question.
5. **Part X, "Ownership"; Part III, "Contracts have provenance".** Draws on keeping humans
   out of LLM-Modulo's loop against "Clever Hans" effects [@kambhampati2024position;
   @valmeekam2023planning] and expert-formalised IMO statements [@hubert2025olympiad]
   (Sections 5, 7) [Marr:A]. *Analogy; supplies test cases.* "a decisive question ...
   remains an outside contribution"; a found question needs a constructed contract "with
   the witness". On a boundary excluding the formalisers, the provers' target questions
   were supplied, not found.

### Bearing on the harness

6. **`check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py`, M2); "certified" (spec 02
   §2.7.6).** Draws on LLM-Modulo's stated guarantee [@kambhampati2024position]
   (Section 5) [Marr:C/A]. *Motivates; constrains.* The guarantee sits in a symbolic
   checker, as in every high-performing hybrid reviewed; "certified" holds "relative to
   declared indices". But soundness is "inherited" from the checker, and the default
   finite NC++ path certifies a joint "bell beside tide" account (π as a value map) that
   Part V, "What (E) excludes, and what it does not", rejects (Audit 05, L7-01, critical;
   L4-12); `strict_baseline`, spec 01 §6's mode without candidate CFS-S01, certifies
   "p because p", which Part V also rejects (L4-01).
7. **`define_organization`, `pose_question`, `propose_account` (spec 02 §3.3; models in
   `src/fable_harness/ir/mcp_schemas.py`, M1; server M4, pending);
   `validate_and_echo_organization` (`src/fable_harness/kernel/algebra_checks.py`, M1).**
   Draws on Section 11: network errors cost "completeness or efficiency, not soundness,
   except where it writes the formal object" [@zuo2025planetarium; @liu2023llmp] [Marr:A].
   *Constrains; cuts against a spec claim.* Here the LLM writes D, C, the query and the
   candidate. Spec 02 §3.4 says the baseline echo "closes" the Planetarium gap; echoing
   Sol_D(1, b0) exposes the encoding but checks it against no intended target, leaving
   that to its LLM author (Section 3). L9-05 flags spec 00's Planetarium overstatement.
8. **Typed counterexamples (spec 02 §3.4, item 3; `F1Counterexample` in
   `src/fable_harness/ir/verdicts.py`, M1; `extract_minimal_failing_subset` in
   `src/fable_harness/kernel/f1_portfolio.py`, M2).** Draws on Section 3
   [@stechly2025self] [Marr:C]. *Constrains.* The MUST cites "proved ... (`87%` vs `60%`)"
   without item 1's scope (Blocksworld only; resampling kept most of the gain) (L9-05).
   Typed payloads suit diagnosis; the evidence credits accuracy to the check's soundness.
   Lax coercion silently repairs some input type errors (L5-11).
9. **Metamorphic relabelling gate (spec 02 §3.4, item 2; `mcp/metamorphic.py`, M4,
   pending; M1/M2 store a trial count but run no relabelling).** Draws on Section 2
   [@valmeekam2023planning] [Marr:C/A]. *Motivates; constrains.* Name-dependence arose in
   a generator reading renamed domains; the specified gate re-checks a relabelled finished
   candidate, testing the kernel's equivariance (Derivation 8), not the LLM's.

### Tensions and counter-evidence

- **Performance without a checker (strongest; cuts against a performance rationale).** A
  coordinator-certified 35 of 42 at IMO 2025 [@luong2025advanced], learned
  self-verification [@huang2025winning] and verifier-free AoT+ [@sel2025llms], mostly not
  peer-reviewed [Marr:C], challenge the claim that the model does not verify (Sections 2,
  10), on which spec 02 §3.4, item 3, leans. The harness's warrant rests on guarantees,
  which no learned verifier supplied.
- **A sound checker cannot create success (genuine tension).** With VAL, GPT-4 solved 10%
  of previously failed Mystery instances [@valmeekam2023planning] [Marr:A]. No harness
  tool searches for accounts (spec 02 §3.3); where proposals fail, the kernel only
  prevents error, and only as far as it is sound (item 6).
- **Checked, not found.** RLVR (Section 10) rewrites no construction witness as selection
  "without loss" (Part XV, Attack D); expressivity results [@merrill2024expressive] bound
  capacity, not use, and Part XIII's (RC) also asks for "criticism and operative return".

### Candidate follow-ups for the semantics area

- `semantics/audit/`: an erratum to spec 02 §3.4, items 1 and 3, extending L9-05; check
  the Mystery Blocksworld percentages in specs 00 and 02 and
  `semantics/research/01_cfs_ir_and_llm_protocol.md` §6.3 against Section 2's counts.
- `semantics/spec/`: generator-side relabelling; semantic-equivalence checks of
  LLM-written `OrganizationIR` and `QuestionIR` against hand-formalised references; an
  accept/reject-only arm in M4 evaluation.
- `semantics/research/`: whether a validator's first-error message meets (K1).

Proposals cite primary sources, not this section.

## Review log

### Evidence and honesty review

- Spot-checked claims from 34 sources against arXiv or OpenAlex abstracts or full-text tables (PlanBench critical investigation, o1 on PlanBench, LRM-Modulo, LLM-Modulo position, LLM-Modulo travel planning, CoT in planning, self-verification, Searchformer, AoT+, LLM+P, Logic-LM, LINC, Wu's method, AlphaGeometry, AlphaGeometry 2, AlphaProof, SMT travel planner, Planetarium, corrupted traces, CoT length, trace distillation, hint faithfulness, expressivity, Open Proof Corpus, USAMO grading, Huang–Yang, DeepSeekMath-V2, Seed-Prover, DeepSeek-R1, RLVR pass@k, ProRL, Echo Chamber, ARC Prize 2024, induction and transduction); all 106 keys are verified or corrected, and no misattribution was found.
- Thesis 1: "LLMs rarely produce valid plans" narrowed to GPT-4-generation LLMs and "a minority of the time"; prompting claim limited to the tests reviewed, with the untested contrary AoT+ result noted.
- Thesis 2, Section 4 thesis and Summary: reasoning-model claims restricted to o1, the only reasoning model evaluated on PlanBench in the sources; added note 11's gap that no peer-reviewed PlanBench evaluation of later reasoning models was found.
- Section 2: added that most PlanBench evidence comes from the benchmark's authors and that independent studies split (CogEval and Bohnet et al. on out-of-distribution drops; AoT+ on in-distribution Blocksworld).
- Section 3: thesis "self-critique lowers accuracy" changed to "in most domains tested"; "gains come from the verifier" changed to "most of the gain"; the resampling inference now states the Blocksworld exception (first-error feedback +27 points over binary).
- Section 3: the two NeurIPS 2023 workshop papers (stechly2023gpt4, valmeekam2023large) are now marked as preprints and separated from the ICLR paper.
- Section 4: "tens of seconds" replaced by the Table 2 figures (40 to 111 s per instance); "tokens serve as working memory" changed to "can serve", since the expressivity results bound capacity, not use (also in Summary).
- Section 5: travel-planning LLM-Modulo study marked "(workshop preprint)" inline.
- Section 6: thesis comparison of formalise-and-solve with generate-and-test marked as across studies, not head to head.
- Section 8: "a small model with a prover beats far larger models" limited to ProofWriter; added that GPT-4 with LINC was only comparable to CoT on FOLIO and that Logic-LM executed far less often on expert-written sets.
- Section 10: Echo Chamber result scoped to small models pretrained from scratch; ProRL qualified (boundary level or narrowed on some maths tasks), per the verification records; "Tülu 3 report" changed to "paper" (COLM 2025).
- Section 10: added the blog's statement that IMO certification did not validate the Gemini system or model; USAMO grading given exactly (none above 30%, most below 5%); independent grading identified as concerning publicly available models, not the gold-claiming experimental systems.
- Table 3: Aristotle's targets were hand-formalised and its geometry solver sits outside Lean; DeepSeekMath-V2 graded by the authors' experts, with scaled test-time compute.
- Section 10 assessment: restored note 20's internal debate on whether hybrids show that symbols are needed or are conveniences that learned components may absorb, with the chapter's verdict (guarantees versus performance).
- Summary: "GPT-4-generation LLMs ... about 12%" corrected to GPT-4's cross-domain average; self-critique and verifier-gain bullets aligned with the Section 3 qualifications.
- Framing scan (charter 4.1): no excluded inference, processing, token-prediction, scaling or deflationary framing found outside refuted targets; no change needed.

### Argument, levels and coverage review

- Front matter: status set to reviewed.
- Theses 1–2: retagged; thesis 1 is now [Marr:C/A] with the renaming link stated, and thesis 2 splits performance and absence of guarantee [Marr:C] from the token claim [Marr:A].
- Theses 3–5: thesis 3 now covers formal models as well as statements and says "nothing formally verifies against the original problem". Thesis 4 adds the explicit-module finding of Section 9. Thesis 5 names the part of thesis 1 that is challenged (the claim that the model does not verify).
- Section 1: the thesis no longer says planning separates competence from retrieval "cleanly"; contamination is named as the remaining confound, consistent with the section's open problem. PSPACE-completeness glossed.
- Section 2: the thesis is limited to standard prompts, which removes its contradiction with the AoT+ result (82% with GPT-4) reported in the same section. Tag changed to [Marr:C/A] with the link stated.
- Section 2: CogEval and Bohnet et al. retagged [Marr:C/A] with stated links ("rules out" softened to "counts against"). The closing evidence-split paragraph retagged [Marr:C] and now says where the evidence is strongest.
- Section 3: heading changed from "verification cannot be prompted into existence", which Section 10's prompted Huang–Yang pipeline contradicts, to "the gains come from sound tests". Thesis link stated.
- Section 3: behavioural self-critique and intrinsic self-correction results retagged [Marr:C]; ReAct link stated. The challenge now names the prompted pipeline (preprint) and is tagged.
- Section 4: retagged the thesis (C/A split), LRM-Modulo [Marr:A], Wang et al. [Marr:C] and "established for o1 only" [Marr:C]. Corrupted-trace link stated. Merrill et al. retagged [Marr:C/A] with link, as in Chapter 12. Working-memory sentence tagged.
- Section 4: corrected cross-reference. Chapter 12 contains no mechanistic tests of intermediate tokens, so the pointer now sends the expressivity results to Chapter 09 and the test criteria to Chapter 12.
- Section 5: travel-planning results retagged [Marr:C]. Challenge (i) adds LLM-Modulo's stated reason for accepting incompleteness (flexibility beyond PDDL; note 11, internal debates). Removed a restatement of Table 1.
- Section 6: added the argument that the two contrast cases sharpen the thesis: the guarantee disappears when an LLM-written program replaces search, and heuristic errors cost only efficiency. Challenge tagged.
- Section 7: thesis now includes program evaluators (FunSearch). IMO and Wu's method defined at first use. Removed a closing paragraph that repeated the thesis. Challenges tagged.
- Section 8: thesis no longer calls semantic mistranslation the main residual error in vision and program synthesis; it names the unverified step in each domain. CLEVR defined. Repeated LINC and Logic-LM figures condensed. Challenge clarified and tagged.
- Section 9: thesis now states the module-versus-network split. Table 2 extended (LLM-built PDDL models, generalised planners). Link statements added for Marcus and Mahowald et al.
- Section 9: added note 11's "compile or accrete" debate (Chollet, DreamCoder, Kautz), with the ARC ensemble qualifier. Type-4 challenge tagged. Open problem rephrased as a question.
- Section 10: AIME and pass@k defined. Added gandhi2025cognitive (note 20, finding 61) to the reweighting evidence and split the long sentence. Stated the link from pass@k to procedures. Table 3 retagged [Marr:C/A]. Chapter 12 cross-reference made accurate.
- Section 11, Table 4: added rows for LRM-Modulo, LLM-built PDDL models, LLM-written heuristics and generalised planners, as the brief asks that every architecture be located; retagged [Marr:C/A] with link.
- Section 11, typology: extended to four kinds of guarantee so that every row is classified (AlphaGeometry, NS-VQA, NS-CL, DreamCoder and ARC had been left out). Seed-Prover and Aristotle are assigned to AlphaProof's row.
- Section 11, network errors: the exception now covers LLM-written models, critics and search code as well as statements, consistent with Sections 5 and 6.
- Section 11, linking argument: "where engineers must put such a component to obtain reliability" corrected to "have had to … to obtain guarantees", with Section 10's caveat on performance. Cross-reference corrected from Chapters 01 and 09 to 00 and 09, since Chapter 00 sets out the criteria of symbolhood. Implementational sentence tagged [Marr:I].
- Summary: bullets 1–3 retagged; bullet 1 now carries the AoT+ caveat. Bullet 5 adds the formal-model and generalised-planner contrast; bullet 6 adds the explicit-module finding.
- Open questions: added the verifier-soundness question from Section 3. Merged the FOLIO mistranslation question from Section 8 into the PDDL-model question. Split the compound olympiad question into two.
- Length: about 7,900 words, excluding tables and link parentheticals, within the 5,000–8,000 target.

### Honesty and verification pass (2026-12-07)

Applied the outcomes of `workflows/residuals_verify_outcomes_2026-12-07.json` for triage items R54, R55, R56 and R57 (note 11 addendum; records corrected in place in `bibliography/verification/11_neurosymbolic_planning_p1.json` to `_p4.json`, no `_p90` file for note 11), LLM-assisted. Changes:

- Levels paragraph (R57, consistency): stated the review's Marr-level convention, as in Chapter 09: a benchmark result is [Marr:C] when it reports the input–output function, [Marr:C/A] with the linking inference stated when it is used as evidence about procedures, and claims about which component of a hybrid performs which step are [Marr:A] because they rest on known construction and component ablations.
- Thesis 2, Section 2 (invariance paragraph; Searchformer), Section 3 (chain-of-thought; ReAct), Section 4 (thesis; corrupted traces; filler tokens) and Summary bullet 3 (R57): behavioural results used as evidence about procedures retagged from [Marr:A] to [Marr:C/A], with the link stated where it was missing; the result sentences for chain-of-thought decay, the sound-verifier conditions and Searchformer's scores tagged [Marr:C].
- Table 1 (R57, R55): tag changed from [Marr:A] to [Marr:C/A] with the link (construction columns algorithmic, result column computational); the VAL back-prompting row now says the 50 instances per domain were ones GPT-4 had failed one-shot.
- Section 2, challenge (ii) (R55, checked and corrected): removed the like-for-like "both reach 82%" comparison of AoT+ and LLM-Modulo; stated the instance sets (Sel et al. report none; their GPT-4 LLM-Modulo figures equal Valmeekam et al.'s results on 50 previously failed instances; the human baseline gave each participant one random instance from 600); kept the challenge and added the symbolic camp's counter-evidence [@stechly2024chain; @verma2024brittle], with its link.
- Thesis 1, Section 2 evidence-split paragraph and Summary bullet 1 (R55): the AoT+ result is now described as exceeding the human baseline with two models on instance sets that are unreported or differ, and its comparisons as not shown to use the same instances.
- Section 6, model-writer paragraph (R56, checked and corrected): "the corrected models solved 48 tasks" replaced by the full-text figures (59 errors in 41 actions; 59 feedback messages; valid plans for 95% of Household and 100% of Logistics tasks with Fast Downward, the failures from goal translation; 15% and 0% for GPT-4 alone; 48% and 33% with VAL back-prompting); the guarantee is now stated as soundness of returned plans for the corrected model and the GPT-4-translated goals, with completeness not claimed.
- Section 6 thesis and challenge (R56): completeness made conditional on a complete solver configuration, which the model-writer study does not report; goal translation added as a second unverified link.
- Table 2 (R56): the row for LLM-built PDDL models now notes that the LLM also translates each task's goal.
- Table 4 and Section 11 typology (R56): the LLM-built PDDL models row now reads "soundness of returned plans; completeness not claimed", relative to the corrected model and LLM-translated goals, with goal translation as an unverified link; the row moved from the soundness-and-completeness kind of guarantee to the soundness kind; goal-translation errors added to the examples of guarantees attached to the wrong object.
- Section 8 (R54, checked and corrected): Chollet's description of ARC as "a program synthesis benchmark" cited with its section; ARC scores retagged [Marr:C] and the induction–transduction comparison [Marr:A]; the challenge now gives the counter-evidence to the program-synthesis reading (Chollet's 2019 expectation that no existing machine-learning technique could approach ARC; transduction-only and induction-only entries each about 40%, with only an ensemble competitive; 49% of the ARC-AGI-1 private set solved by 2020 brute-force entries) and the program-synthesis side's response (guided search expected to pull away; ARC-AGI-2) [@chollet2024arc; @li2025combining].
- Section 9, "Compile or accrete?" (R54, checked and corrected): "discrete program search guided by learned intuition" removed; Chollet (2019) now cited with sections for program synthesis over a DSL with a ranking criterion that may be trained, and the deep-learning-guidance reading attributed to the ARC Prize 2024 report (its finding that guided synthesis had not yet decisively beaten brute-force search is reported in Section 8).
- Section 10, reading of the hybrids (R54): the needed-versus-absorbable dichotomy and its verdict are now labelled as the review's inference, given a heading, and anchored in verified sources for each reading [@marcus2020next; @kautz2022third; @lample2020deep], with the opposing views Marcus reports at second hand (Hinton, Bengio) and the symbolic camp's replies [@davis2019use; @marcus2020next]; link stated.
- Summary (R54, R56): new bullets on ARC (neither method subsumes the other; brute-force susceptibility) and on the reading of the hybrids as the review's inference; bullet 5 notes goal translation in the model-writer study.
- Open questions (R54, R55, R56): added a same-instance comparison of AoT+, LLM-Modulo and humans; added goal translations to the error-fraction question; noted the bearing of the type 4 question on absorption; added a question on guided versus brute-force program search on a benchmark that resists brute force.
- Length: about 8,850 words, excluding tables and link parentheticals, above the 8,000-word target because of the counter-evidence and instance-set statements added in this pass.

### Adversarial check of the honesty and verification pass (2026-12-07)

LLM-assisted check of the pass above against note 11's addendum and the `11_neurosymbolic_planning_p1.json` to `_p4.json` records; every key in the chapter and digest is `verified` or `corrected` in `references.bib`, and the chapter cites only `kambhampati2025stopa` (R29). Changes:

- Levels paragraph (R57): the convention now also covers sentences that report a hybrid's results together with the component each result is credited to ([Marr:A], construction as the link) and sentences that report scores alone ([Marr:C]). The pass kept [Marr:A] on hybrid results (LLM+P, Logic-LM, LINC, Guan et al. and others) on the ground that the convention covered them, which as worded it did not, and it had tagged the Section 3 sound-verifier scores [Marr:C].
- Section 4, working-memory sentence (R57): [Marr:A] changed to [Marr:C/A] with the link, matching thesis 2 and Summary bullet 3, which make the same claim.
- Section 2, evidence-split paragraph (R55): "instance sets that are unreported or differ from the baseline's" changed to "an unreported instance set not shown to match the baseline's"; the records establish that the sets are unreported and may differ, not that they differ.
- Section 6 thesis (R56): "in comparisons across studies, not head to head" qualified, since the Guan et al. figures added by the pass include a same-task comparison with VAL back-prompting (48% and 33% against 95% and 100%).
- Section 10, "How to read the hybrids" (R54): restored the hedge "on the evidence reviewed", which the pass had dropped from the verdict; added that Kautz's proposal reduces calls to the engine without removing it, in the design he judges most promising, so that he is not presented as holding the absorption reading outright; marked the olympiad results behind the performance clause as mostly not peer-reviewed.
- Summary, reading of the hybrids (R54): "not excluded for performance alone" attached grammatically to "needed"; rewritten so that the dichotomy is the review's, the verdict carries "on the evidence reviewed", and absorption is the reading not excluded for performance.
- Digest: thesis tag for intermediate tokens changed to [Marr:C/A] with the link, as in thesis 2 (R57); key claim 8 heading limited to complete solvers, the Guan et al. guarantee stated as soundness because no configuration is reported and no completeness claimed (the pass had written that the paper "claims soundness"), and the head-to-head caveat corrected (R56); the AoT+ challenge now says "not shown to be like for like", attributes exemplar–query similarity to the ReAct test, and carries tags and a link (R55); the Compile-or-accrete entry marks the preprint and the non-peer-reviewed report, and the Necessity-or-convenience verdict regains "on the evidence reviewed" with the Kautz qualification (R54).
- Length: about 8,950 words by the same count (tables, citation keys, tags and link parentheticals excluded), above the 8,000-word target for the reasons given in the pass.

### Editorial pass (2026-12-08)

Group B of `workflows/editorial_items_2026-12-08.json`, item E10 and, for consistency, E09 (a) (LLM-assisted; `valmeekam2024llms` full text, arXiv 2409.13373 v1, Table 2, Table 3 and the accuracy, cost and guarantees section, read).

- E10, §4: "Fast Downward solved every instance with a guarantee" restricted to what the source reports: all 600 instances in each of the Blocksworld, Mystery Blocksworld and randomised-Mystery sets, with guaranteed correctness, in about 0.27 s on average; the paper reports no planner run on the 110 larger instances or on the unsolvable ones, so "solved or proved unsolvable" is not claimed.
- E09 (a) (consistency with Chapter 09), §7: the counts for Wu's method alone (15), with the engine (21) and combined with AlphaGeometry (27) now carry their denominator (of the same 30), and "in five minutes per problem" reads "with a five-minute limit per problem".
- Digest: key claim 10 and the o1 and AlphaGeometry rows of the strongest-evidence table aligned.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the group B fix to items E10 and E09 (a) (LLM-assisted; `valmeekam2024llms` and `sinha2024wus` records, arXiv 2409.13373 v1 Tables 2 and 3 and arXiv 2404.06405 v2 full text read).

- E09 (a) (consistency), §7: the fix gave Wu's method alone "15 of the 30", but the paper's footnote says four of the 30 problems could not be translated into JGEX, so its 15 is out of 26 attempted; the sentence now reads "15 (of the 26 that could be translated into the software used for it, against the 10 reported above)". The 21 and 27 remain "of the 30", as in the abstract; an over-long line left by the fix was rewrapped.
- E10, §4: checked against Table 2 (Fast Downward 600/600 on Blocksworld, Mystery Blocksworld one- and zero-shot, and randomised Mystery; 0.265 s) and the guarantees paragraph ("achieve 100% on our dataset ... providing guarantees that their answers are correct"); no planner result is reported for the 110 larger or the 100 unsolvable instances. The fix's wording is exact; kept, with the digest row.
- Checked without change: no line in the relation section or the relation sub-sections of this log changed.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

- 2026-12-08, LLM-assisted adversarial check of the relation section (ADR-0006); changes, one per line:
- Opening: removed "it is no theory of minds or models", which Part 0 does not say; kept the quoted Part 0 disclaimer.
- Item 1: hedged the (K1) reading ("on a natural reading") and made clear that resampling used the bare accept/reject signal.
- Item 2: ReAct traces moved to Section 3 (they are not in Section 4); kind changed from "supplies test cases" to "analogy", because the Reason-use clause concerns represented objections edited response by response; named the Derivation 9 heading.
- Item 3: kind stated as "supplies test cases" (was "consistent").
- Item 4: dropped the Part III quotation about certifying restrictions (it concerns scope, not translation) for "exposing the defect is another question with its own contract"; replaced "most error" by "much error", since the chapter leaves the share in solver-backed logic open; kind changed to "shows an assumption is non-trivial".
- Item 5: Part X quotation restored to its wording ("a decisive question ... remains an outside contribution").
- Item 6: `strict_baseline` corrected: it is spec 01 §6's mode without candidate CFS-S01, not the mode for it; named the Part V heading for bell-beside-tide and "p because p"; L7-01 limited to π written as a value map; added L4-12.
- Item 8: added Audit 05 L5-11 (lax input coercion undercuts typed diagnostics); shortened by reference to item 1's scope.
- Item 9: corrected "`random_relabelling_trials` ... only": M1 also has `CheckAccountInput.run_metamorphic_relabelling_trials`; neither runs relabelling.
- Tensions: the olympiad, learned-self-verification and AoT+ results are now named as the strongest counter-evidence, against the premise that spec 02 §3.4, item 3, leans on; the separate "dominant error" bullet folded into items 4 and 7 and the sound-checker bullet.
- Follow-ups: erratum items aligned with spec 02 §3.4 item numbers; section trimmed to 999 words.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `gundawar2024robusta`: lead 77, corrected: 'unreplicated by other groups' stated more than the search note 11 records; now 'no peer-reviewed replication by another group using the same critic bank found'.
- 2026-12-18, `gundawar2024robusta`: follow-on, digest 11 item 7 and evidence matrix E10 (strongest-in-domain note) narrowed as in lead 77 (no peer-reviewed replication by another group found).
