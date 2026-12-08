---
title: "The reasoning boundary: criteria, and the failures of subsymbolic systems"
chapter: "09"
status: reviewed
date: 2026-12-07
sources: ["09", "19", "20"]
method: LLM-assisted synthesis, see workflows/chapters.js
---

# The reasoning boundary: criteria, and the failures of subsymbolic systems

This chapter addresses research question RQ4: which architectural properties are necessary
for genuine reasoning, and how do large language models (LLMs) and other subsymbolic
networks fare against them? "Subsymbolic" names networks whose representations are
distributed activation vectors rather than discrete symbol tokens, the usage Smolensky's
proposal made current [@smolensky1988proper]. The chapter argues four theses.

1. The symbolic criteria for reasoning (operations over variables, systematicity and
   productivity, truth-preserving inference over structured models, generalisation outside
   the training distribution) converge on one test: a rule-governed system behaves the
   same on every value of a rule's variables and every structure the rule generates, and
   degrades only with the algorithm's own complexity.
2. Networks trained end to end fail that test in a recurrent pattern: at novel role-filler
   combinations, novel structures, converse relations, longer or deeper instances, and
   perturbed or obfuscated variants. Formal results explain part of it.
3. Where the gap has closed, the successful system almost always contains explicit
   compositional structure (a grammar, parser, decomposition, executor, sound checker or
   address-like embedding). Structural generalisation remains hard without it.
4. LLM successes on canonical theory-of-mind and causal-counterfactual items do not
   survive structure-sensitivity and coherence diagnostics; imposed symbolic procedures
   restore much of the gap.

Each thesis is contested, and the strongest results against each are reported.
Neurosymbolic architectures and planning are treated in Chapter 11, syntax in language
models in Chapter 10, circuits in Chapter 12, neural binding in Chapter 08, animal causal
cognition in Chapter 04, and human counterfactual and mentalising development in
Chapter 07. Statistical accounts of what the systems do appear only as targets of
refutation.

**Marr-level convention.** A behavioural or benchmark result is tagged [Marr:C] when it
reports which input-output mapping a system computes. When a sentence uses such a result as
evidence about the representations or procedures that produce the mapping, it is tagged
[Marr:C/A] and the sentence names the linking inference. The usual inference is this: when
a task fixes the function to be computed, and a system's behaviour varies with a factor
that the function ignores (a token's frequency, a variable's name, an item's position in
training), the system's procedure is not one that computes that function over variables.
The inference runs in one direction only: invariant success shows that the procedure is
consistent with one over variables, not that it is one (Section 2). For hybrids, the
algorithmic claim rests on their known construction. [Marr:A] alone marks claims about
procedures that rest on construction, formal analysis or argument, and probes and
ablations of a trained network's activations; where an intervention on activations is
aligned with an explicit causal model, the tag is [Marr:A/I] and the alignment is the
linking inference. The convention is a rule for tagging that states the review's linking
inference; it is not itself a claim about cognition and carries no tag.

## 1. The criteria: what the symbolic tradition says reasoning requires

**Thesis.** The symbolic tradition does not define reasoning by success on a task but by
the form of the competence that produces success. Its criteria are cumulative, and each
predicts a specific test outside the training distribution.

**Systematicity, productivity and inferential coherence.** Fodor and Pylyshyn argued that
cognition is *systematic* (a mind that can entertain *aRb* can entertain *bRa*),
*productive* (finite means yield unboundedly many thoughts), *compositional* and
*inferentially coherent* (one inference applies to every instance of a logical form), and
that only a combinatorial syntax and semantics with structure-sensitive operations
explains these facts; networks without constituent structure could at best implement such
an architecture [@fodor1988connectionism]. The systematicity facts are computational-level
explananda; the explanation is a claim about representational format, so the argument
crosses levels by inference to the best explanation. [Marr:C/A] Fodor and McLaughlin
sharpened the demand: an architecture must make systematicity a lawful consequence of its
structure, not a property it merely permits; replying to Smolensky's subsymbolic proposal
[@smolensky1988proper], they argued that tensor-product representations lack causally
efficacious constituents and so fail the demand [@fodor1990connectionism]; the dispute is
whether an implementational encoding preserves algorithmic-level constituency. [Marr:A/I]
Hadley distinguished weak, quasi- and strong systematicity; strong systematicity requires
correct processing of known words in syntactic positions in which they never occurred
during training
[@hadley1994systematicity]. Strong systematicity is the template for every later "held-out
primitive" split. [Marr:C]

**Operations over variables and the training space.** Marcus made the boundary precise.
Humans freely extend universally quantified one-to-one mappings (identity, reduplication,
"if *x* then *f(x)*") to arbitrary new items, whereas multilayer networks trained by
back-propagation, with each input unit trained independently, cannot extend such mappings
to feature values outside the *training space*, the set of values seen in training
[@marcus1998rethinking]. *The Algebraic Mind* set out three requirements: representations
of abstract relations between variables, recursively structured representations, and a
distinction between individuals and kinds [@marcus2001algebraic]. [Marr:C/A] Operations
over variables presuppose *variable binding*: an instance is assigned to a variable or
role, kept distinct from it, and every operation defined over the variable applies
uniformly to whatever instance is bound, including novel ones [@marcus2001algebraic].
[Marr:A] The training-space distinction is the in-distribution versus out-of-distribution
(OOD) boundary used throughout; infant evidence is reviewed in Chapter 05.

**Format properties.** The language-of-thought (LoT) revival rests the case on six
clustering format properties: discrete constituents, role-filler independence,
predicate-argument structure, logical operators, *inferential promiscuity* (a
representation can enter any inference its logical form licenses, whatever task formed it)
and abstract content, while granting that minds also contain iconic and associative
formats [@quiltydunn2023best; @quiltydunn2023language]. [Marr:A]

**Structured world models.** Lake, Ullman, Tenenbaum and Gershman added that human-like
learning needs causal models that support explanation, and compositionality with
learning-to-learn for rapid generalisation to new tasks [@lake2017building]. [Marr:C/A]
Chollet defined intelligence as skill-acquisition efficiency relative to priors and
experience, arguing that skill on a fixed task can be bought with unlimited data or
priors, so only novel tasks measure it (preprint) [@chollet2019measure]. [Marr:C]
Marcus's later essays and trade book, used here only as statements of criteria, extend
these demands to deep learning [@marcus2018deep; @marcus2020next; @marcus2019rebooting].
[Marr:C]

**Truth-preserving inference.** A valid rule takes true premises only to true
conclusions; a mechanism with access only to the form of representations respects this
because their syntax mirrors semantic relations (the formality condition; Chapter 01)
[@fodor1980methodological], and inferential coherence is the behavioural face of the same
claim [@fodor1988connectionism]. [Marr:C/A] With the structured-model criterion, this has
a precise consequence: a system that reasons over a model should treat two histories that
reach the same state alike, distinguish histories that reach different states, and
compose valid steps without accumulating error. [Marr:C]

**Table 1. Criteria and the tests they predict.**

| Criterion | Source | Operational test | Signature of a rule-governed system |
|---|---|---|---|
| Strong systematicity | @hadley1994systematicity; @fodor1988connectionism | Known item in a role or position never seen in training | No cost relative to seen combinations |
| Productivity | @fodor1988connectionism | Longer or deeper instances generated by the same rules | Accuracy limited by resources, not by training length |
| Operations over variables | @marcus1998rethinking; @marcus2001algebraic | Values outside the training space | Same mapping for novel values |
| Role-filler independence | @quiltydunn2023best | Converse relations; same words in swapped roles | Symmetric competence across directions and roles |
| Inferential promiscuity and coherence | @quiltydunn2023best; @fodor1988connectionism | Same logical form under new content or task framing | Invariance to content and framing |
| Truth-preserving inference | @fodor1980methodological; @fodor1988connectionism | Validity of each intermediate step; longer chains of valid steps | Every step valid in virtue of form; no error compounding with chain length |
| Structured world model | @lake2017building | Different paths to one state; small detours | Same treatment of equivalent states; robustness to detours |
| Efficient acquisition | @chollet2019measure | Novel tasks from few examples | Human-like sample efficiency on new tasks |

[Marr:C/A]

**Challenge and reply.** Johnson argued that the systematicity claim for language is
either false or ill defined, because words belong to several linguistic kinds
[@johnson2004systematicity]. The camp's later strategy rests the LoT on converging
evidence for the six format properties rather than on systematicity alone
[@quiltydunn2023best]. The benchmarks below make systematicity operational through
held-out combinations but do not answer Johnson's argument about kinds. [Marr:C]

**Open problem.** No source gives an agreed graded threshold for strong systematicity;
benchmarks use binary splits, and inferential coherence has no dedicated benchmark.

## 2. Diagnostics that separate an algorithm from surface regularities

**Thesis.** A system that implements an algorithm over variables is invariant to every
change that leaves the algorithm's inputs and structure unchanged, changes its answer with
every change that alters them, and degrades only with the algorithm's own complexity;
failing any of these tests is evidence against the algorithm. The battery adds four tests
developed for causal and mental-state problems (sensitivity to relevant change, structure
sensitivity, coherence across queries, capacity-shaped limits) to the out-of-distribution
tests for compositional tasks, so one battery serves all three domains. [Marr:C/A]

**Table 2. Diagnostic battery.**

| Diagnostic | Manipulation | Prediction for an algorithm | Representative paradigms |
|---|---|---|---|
| D1 Productivity | Train short, test long or deep | Resource-limited accuracy | SCAN length; PCFG productivity; Chomsky-hierarchy tasks; puzzle size [@lake2018generalization; @hupkes2020compositionality; @deletang2023neural; @dziri2023faith] |
| D2 Novel role-filler combination | Item in an unseen role; converse query | No cost | SCAN add-jump; COGS; SLOG; reversal; Winoground [@kim2020cogs; @li2023slog; @berglund2024reversal; @thrush2022winoground] |
| D3 Invariance to irrelevant change | Change numbers, names, option order; add irrelevant clauses | No change | GSM-Symbolic; GSM-IC; token bias [@mirzadeh2025gsmsymbolic; @shi2023large; @jiang2024peek] |
| D4 Sensitivity to small relevant change | Alter a premise while keeping the surface | Answer follows the premise | Perturbed false-belief vignettes [@ullman2023large] |
| D5 Counterfactual task variant | Change a parameter the same algorithm handles | Equal accuracy, or cost explained by real complexity | Base-9 arithmetic; permuted alphabets [@wu2024reasoning; @lewis2024using] |
| D6 Obfuscated content | Replace content words, keep logic | No change | Fictional ontologies; Mystery Blocksworld; nonsense causal variables [@saparov2023language; @valmeekam2023planbench; @jin2024large] |
| D7 Structure sensitivity | Same surface, different causal or syntactic structure | Answer changes with structure | Common cause versus chain [@binz2023using; @waldmann2005seeing] |
| D8 Coherence of the implied model | Different paths to one state; several queries on one model | Same state treated alike; consistent answers | Myhill-Nerode metrics; multi-question ToM [@vafa2024evaluating; @kim2023fantom] |
| D9 Step validity | Check intermediate steps, not only answers | Valid steps that compose | Proof parsing; trace validity [@saparov2023language; @valmeekam2025beyond] |
| D10 Capacity-shaped limits | Vary depth, time and aids | Monotone decline, improved by aids | Recursive mentalising [@wilson2023recursive] |
| D11 Human comparison | Same items, same format | Model profile matches a reasoner known to have the competence | Instruction learning; counterfactual analogies; ARC-AGI-2 [@lake2019human; @lewis2024using; @chollet2025arcagi] |

[Marr:C/A]

Three qualifications govern the battery. First, the diagnostics are graded: a system can
pass one family and fail another on the same task. Second, behavioural invariance is
necessary but not sufficient evidence of a symbolic algorithm; whether internal variables
mediate behaviour is the subject of Chapter 12. [Marr:A] Third, humans are not ideal
logicians. LLMs, like humans, are more accurate on syllogisms, inference and Wason
selection problems when content supports the logical answer, and on the Wason task humans
performed much worse than large models [@lampinen2024language]. [Marr:C] The symbolic camp
invokes the competence-performance distinction, so the relevant contrast is robustness to
manipulations that leave the problem unchanged: humans stay accurate on counterfactual
letter-string alphabets where GPT models decline sharply [@lewis2024using], and
every ARC-AGI-2 task was solved by at least two non-expert humans (organisers' report, not
peer-reviewed) [@chollet2025arcagi].
[Marr:C/A] Whether human and model content effects share a cause is untested.

**Open problem.** No study applies the full battery to the same models with human controls
on identical items, and the size of a drop that counts as failure is not standardised.

## 3. The first test case: the past tense

**Thesis.** The past-tense debate established the pattern that recurs with modern models:
a network can fit the in-distribution data, and the dispute moves to the generalisation
profile on novel and atypical items, the behaviour from which each side infers whether a
rule over a stem variable is computed. The empirical question remains contested.
[Marr:C/A]

Rumelhart and McClelland's pattern associator learned English past tenses without an
explicit rule [@rumelhart1986learning]. Pinker and Prince argued that its mishandling of
novel and unusual stems and homophones showed that it could not represent the stem as a
variable, and that it owed its U-shaped learning curve to a change in its training input
[@pinker1988language]. [Marr:C/A] Marcus and colleagues analysed 11,521 irregular past-tense utterances from 83
children: overregularisation errors were rare (median 2.5% of irregular forms), roughly
constant from age two into school age, preceded by a period of correct use, and
uncorrelated with the proportion of regular verbs in parental speech, which they took to
exclude a single network switching from rote to rule-like behaviour in response to input
statistics [@marcus1992overregularization]. [Marr:C/A] The German *-s* plural behaves as the
default (it applies to names, borrowings, novel and unusual words) although few nouns take
it, so its default status cannot come from type frequency [@marcus1995german;
@pinker1999words]. [Marr:C/A] Pinker and Ullman's words-and-rules theory assigns regulars to
a combinatorial rule system and irregulars to associative lexical memory, citing
developmental, neuropsychological and processing dissociations; McClelland and Patterson
replied in the same issue that the evidence supports the connectionist predictions of
gradual acquisition, graded phonological and semantic sensitivity and a single integrated
mechanism [@pinker2002past; @mcclelland2002rules]. The neuropsychological dissociations
are implementational evidence, and the developmental and processing dissociations
behavioural evidence, used to infer two algorithmic systems; either inference holds only
if a single mechanism cannot produce the same dissociations, which is what the reply
denies. [Marr:A/I]

The modern round repeated the pattern. Kirov and Cotterell argued that encoder-decoder
networks "obviate most" of Pinker and Prince's criticisms [@kirov2018recurrent]. Replies
from computational linguistics found the networks' fit to human nonce-word judgements
unstable across runs and, in aggregate, worse than an older rule-based model
[@corkery2019encoder]; on German plurals, such networks generalised the most frequently
produced plural class but did not show speakers' variability or their regular-like
extension of two other suffixes to atypical nouns [@mccurdy2020inflecting]; a mismatch in
generalisation profile counts against the networks as models of the speakers' procedure.
[Marr:C/A] On the developmental side, Maratsos argued that low overall overregularisation
rates are expected even if overregularisation is a genuine grammatical alternative, so low
rates do not by themselves fix the procedure that produces the forms, and reported substantial
overregularisation periods in three longitudinal children
[@maratsos2000overregularizations]. [Marr:C/A]

**Open problem.** Whether minority-default generalisation and the dissociation profile can
be produced by a single learned mechanism trained on child-realistic input remains
unsettled; the decisive items are novel, atypical and minority-class forms.

## 4. Systematic generalisation benchmarks: the failures

**Thesis.** Across controlled benchmarks, standard sequence networks trained from scratch
succeed when test items recombine familiar material in familiar ways ("mix-and-match"),
and fail, often near zero, when the test requires a known operation on a primitive in a
new role, a longer output, or an unfamiliar structure. The boundary tracks Marcus's
training-space distinction: accuracy depends on whether a role or structure occurred in
training, a factor that a procedure over variables would ignore. [Marr:C/A]

SCAN maps commands such as "jump twice after walk left" to action sequences. Recurrent
sequence-to-sequence networks reached 99.8% on a random split but at best 20.8% when test
commands required longer action sequences than training, and at best 1.2% on the add-jump
split, in which "jump" occurs only in isolation during training [@lake2018generalization].
[Marr:C] The failure does not depend on a new word: networks generalised to "jump around
right" only after extensive training on the template "X around right", so success tracked
exposure to the template rather than the separately learned functions of "around" and
"right" that the mapping composes [@loula2018rearranging]. [Marr:C/A] CFQ
(Compositional Freebase Questions) maps English questions to database queries; its
maximum-compound-divergence (MCD) splits hold the distribution of atoms fixed while
maximising the divergence of their combinations, and three standard architectures failed,
with a strong negative correlation between compound divergence and accuracy
[@keysers2020measuring]. COGS maps English sentences to logical forms: Transformers and
long short-term memory networks (LSTMs) reached 96–99% in distribution but 16–35% on
generalisation items such as a noun moved from subject to object position or deeper
recursion, with high seed sensitivity [@kim2020cogs]. [Marr:C] Decomposing
compositionality into five tests on an artificial task generated by a probabilistic
context-free grammar (PCFG) revealed distinct strength profiles across architectures
[@hupkes2020compositionality]. Grounded modular networks with the correct layout
generalised to unseen object pairs where generic models did not [@bahdanau2019systematic];
baselines on grounded SCAN (gSCAN) failed when interpretation required systematic rules
[@ruis2020benchmark]; and natural-language-inference models trained on MNLI, including
BERT, performed very poorly on HANS, a controlled set on which lexical-overlap and
constituent heuristics give the wrong answer, which its authors read as evidence that the
models had adopted those heuristics [@mccoy2019right]. [Marr:C/A]

The human baseline is the essential comparison. Adults learning a novel instruction
language from a few examples applied familiar functions to novel inputs and composed
concepts beyond the demonstrations, while showing three inductive biases: mutual
exclusivity, one-to-one mapping and iconic concatenation [@lake2019human]. [Marr:C/A]

Two facts complicate the failure record. Configuration matters: relative positional
encodings, embedding scaling, early stopping on proper validation sets and Universal
Transformer variants raised COGS from 35% to 81% and PCFG productivity from 50% to 85%,
and gave 100% on a re-split SCAN length task whose training outputs run to 26 tokens (20%
at the standard 22-token cutoff), differences invisible on random in-distribution splits [@csordas2021devil;
@ontanon2022making]. [Marr:C] The same authors note that length generalisation was then
solved only by hybrid neurosymbolic approaches [@csordas2021devil]. And structured systems
solve the canonical splits: a neural controller emitting traces for a symbolic stack
machine reached 100% on SCAN and on context-free parsing [@chen2020compositional]; a model
that synthesises an explicit rule system outperformed neural meta-learning on SCAN and the
human instruction task [@nye2020learning]; and only networks with a stack or tape
generalised on context-free and context-sensitive formal-language tasks
[@deletang2023neural]. In these systems the procedure is known by construction, which links
their success to the structure they contain. [Marr:C/A] The symbolic camp reads the configuration results as
confirming that only OOD splits diagnose systematicity, and the hybrid results as showing
that explicit structure closes the gap, an inference, since a different learner could in
principle find the same solution.

**Open problem.** Few benchmarks report human performance on exactly the same splits, and
no benchmark isolates role-filler independence for multi-place relations in a fully
crossed design at scale.

## 5. The benchmark challenge: SCAN, CFQ and COGS largely solved

**Thesis.** The failures of Section 4 are failures of networks trained from scratch. By
2023 at least one method built on a pretrained Transformer had reached 95% or more on
every SCAN split (including length and MCD), on the CFQ MCD splits and on the COGS
generalisation set. This is the strongest counter-evidence on the compositional benchmarks
themselves. Pretraining alone suffices for lexical recombination, but every method near
ceiling on the hard splits (SCAN length and MCD, CFQ MCD, the whole COGS generalisation
set) contains an explicit compositional component; the residual dispute is whether a
network that executes a supplied decomposition procedure is itself systematic. [Marr:C/A]

Pretraining alone helps lexical recombination but not length or compound divergence.
Fine-tuned T5 reached 99.5% on SCAN add-jump, but 2.0% on SCAN length (T5-11B), 9.1–15.4%
on SCAN MCD, and a mean of 40.9% on CFQ MCD (42.1% with a modified intermediate
representation), the best CFQ results at the time (preprint) [@furrer2020compositional].
Rewriting target logical forms into intermediate representations closer to the input
structure gave large gains on CFQ (preprint) [@herzig2021unlocking]; a later comparison
lists T5-3B rising from 49.5% to 83.9% on CFQ MCD with such representations
[@drozdov2023compositional]. [Marr:C]

**Table 3. Methods that largely solve the compositional benchmarks.**

| Method | Benchmark and result | Explicit compositional component | Source |
|---|---|---|---|
| Least-to-most prompting (code-davinci-002) | SCAN length 99.7%, same on other splits; standard prompting 16.7%, chain of thought 16.2% | Prompted decomposition into sub-commands; Python-style expression language; post-processing expander | @zhou2023least |
| Dynamic least-to-most prompting (Codex) | CFQ MCD mean 95.0%; COGS 99.2% | Prompted constituency parse; exemplar selection covering sub-structures; bottom-up assembly | @drozdov2023compositional |
| CSL data augmentation for T5 | SCAN add-jump 99.7, length 99.2, MCD 99.4; COGS 99.5 (T5 alone: SCAN length 14.4, MCD 15.4, COGS 89.8) | Induced quasi-synchronous context-free grammar that samples training pairs | @qiu2022improving |
| NQG-T5 | 100% on SCAN splits | Quasi-synchronous grammar parser | @shaw2021compositional |
| AM parser | Solves COGS | Compositional graph-algebra semantic parser | @weissenhorn2022compositional |

[Marr:C/A]

The details show where the compositional work is done; for these hybrids the procedure
is known by construction and visible in the outputs. In least-to-most prompting the model decomposes each command into sub-commands, then maps them to expressions such as
`("TURN RIGHT" + "RUN") * 4`, which a script expands into actions; all thirteen errors on
SCAN length were compositional ("twice" or "thrice" misapplied after "around", "after"
read as "and") [@zhou2023least]. [Marr:C/A] Dynamic least-to-most prompting has the model
parse each input into a constituent tree, selects exemplars covering the parsed
sub-structures and builds outputs bottom-up; CFQ was preprocessed with 52 hand-written
mappings from Freebase properties to readable names, zero-shot generation scored 0%, and
the COGS figure used a variable-free output format and appended missing closing
parentheses before scoring (97.8% without that fix) [@drozdov2023compositional]. The
authors flag possible leakage of test data into pretraining but argue against memorisation
[@drozdov2023compositional]. [Marr:C/A] Augmentation without an explicit grammar helps less.
Fragment-swapping reached 87% on SCAN jump and 82% on around-right
[@andreas2020good; @furrer2020compositional]; a recombine-and-resample learner, which
learns recombinations "without appeal to latent symbolic structure", was tested on SCAN
only on those two splits (best 88% and 82%) [@akyurek2021learning]; and the authors of the
grammar-based method report that it outperformed both [@qiu2022improving]. Multiset
tagging with latent permutations, which tags each input token with a multiset of output
tokens and then predicts their order, was the first model without a tree-structured
component to reach high accuracy on COGS deeper recursion [@lindemann2023compositional];
its tagging-and-permutation procedure is built-in output structure, though not a grammar.
[Marr:C/A]

Scale has not so far substituted for the scaffold. On compositional semantic parsing, with
encoder-decoders up to 11B and decoders up to 540B parameters, fine-tuning showed flat or
negative OOD scaling curves, and in-context learning, though it scaled positively, was
outperformed by much smaller fine-tuned models; prompt tuning could outperform fine-tuning
and scaled more positively, which the authors read as room for further gains
[@qiu2022evaluating]. In-context compositional generalisation weakened
with fictional words and required examples that cover the needed structures [@an2023how].
[Marr:C]

Meta-learning offers the other route. Lake and Baroni trained a standard Transformer on a
stream of instruction-learning episodes, each generated from a different grammar; the
resulting model (meta-learning for compositionality, MLC) matched or exceeded human
systematicity and error patterns on a novel instruction task and improved SCAN and COGS
results, which the authors present as meeting Fodor and Pylyshyn's challenge
[@lake2023human; @lake2019compositional]. [Marr:C/A] Goodale and Mascarenhas found that
the MLC model struggles with rules even slightly outside its meta-training distribution
and behaves unsystematically on many within-distribution problems, so its behaviour
depends on the meta-training distribution, which the target rules ignore; they conclude
that the challenge "remains unmet" [@goodale2026fodor]. A preprint position paper argues
that MLC succeeds only under a narrow definition of the meta-learning set-up
[@woydt2025fodor]. [Marr:C/A] A further point, an inference not found in a published reply, is that explicit
grammars generate the meta-training episodes, so a symbolic generator supplies the
systematicity.

**The symbolic camp's reading.** Each system near ceiling on the hard splits contains a
component that represents compositional structure and sits outside the trained network's weights or is
imposed on its outputs; when that component is removed (T5 alone on SCAN length; standard
or chain-of-thought prompting), SCAN length accuracy falls to between 2% and 17%, so, on
this reading, the procedure in the scaffold is doing the compositional work. [Marr:C/A]

**The residual challenge.** On the evidence of its intermediate outputs, in least-to-most
prompting the pretrained network itself parses commands, maps primitives and composes them
from a few exemplars; only the decomposition schema and output notation are supplied, and
the errors are the network's own. Whether executing a supplied procedure counts as
systematicity in Fodor and Pylyshyn's sense is unresolved, and no reply to the prompting
results by the camp's principal figures was located. [Marr:C/A] Theory presses the point. Russin, McGrath and
Williams argue that metalearning, including pretraining so understood, can let networks
without built-in symbolic components reproduce the behavioural signatures of
compositionality in some cases, passing the first horn of Fodor and Pylyshyn's dilemma
without merely implementing a classical architecture [@russin2024frege]. [Marr:C/A]
Smolensky and colleagues hold that the issue is how compositional structure is encoded in
vectors, not whether networks can have it [@smolensky2022neurocompositional], a proposal
that links the implementational and algorithmic levels by construction. [Marr:A/I] Pavlick
argues that recent empirical trends undermine the objections from language models' lack
of symbolic structure and grounding, that whether they model human language understanding
turns on the representations and algorithms behind their behaviour, and that ruling them
out is premature [@pavlick2023symbols]. Commenting on Lake
and colleagues, Botvinick and colleagues accepted their list of ingredients but argued that
machines should build and exploit their own models with minimal hand engineering
[@botvinick2017building]. A fairly generic situated agent generalised well to never-seen instructions, more so with more object-word
experience, an egocentric frame and varied visual input, which its authors read as
suggesting that richly varied experience may raise networks' propensity to generalise
systematically, generalisation to never-seen instructions being the behavioural mark of
such a procedure [@hill2020environmental]. [Marr:C/A] The camp's response to these positions
is that compositional structure remains the target whatever its source
[@lake2017building], and that systematicity which depends on the training distribution
does not meet Fodor and Pylyshyn's challenge [@goodale2026fodor; @fodor1990connectionism];
symbolic linguists also dispute the relevance of language models to linguistic theory on
grounds of acquisition data and impossible languages (Chapter 10). [Marr:C/A]

**Open problem.** Prompted execution of a procedure and lexical familiarity have not been
separated; full lexical replacement on COGS structural cases would do so (Open questions).

## 6. What remains hard: structural generalisation, ReCOGS, SLOG and lexical exposure

**Thesis.** Once lexical recombination is largely solved, the residual failures are
structural: deeper recursion, new argument positions for modified noun phrases, and
outputs longer than any in training. The symbolic camp adds a measurement reply, that
pretrained models have already seen the "novel" words. Both replies, the structural and
the lexical, have limits. [Marr:C/A]

Sequence-to-sequence models, including pretrained ones, "achieve very low accuracy in
generalizing to linguistic structures that were not seen in training", a limitation that
"can often be overcome by neurosymbolic models that have linguistic knowledge built in"
[@yao2022structural]. On unmodified COGS, T5-base, T5-large and T5-xxl scored 96–97% on
lexical cases (T5-xl 82.9%), but on structural cases T5-base scored 5.3%, T5-large 0%,
T5-xl 0.1% and T5-xxl 0.6% (preprint) [@kim2022uncontrolled]. [Marr:C] SLOG adds seventeen
structural cases: aggregate exact match was 27.1% for a Transformer trained from scratch,
40.6% for T5, 40.1% for LLaMA and 70.8% for the AM parser; on deeper centre embedding
every Transformer variant scored 0% and the AM parser 99.5–100%, and on outputs longer
than any in training Transformers scored 0% [@li2023slog]. The structured parser has its
own failures: 0% on long-movement *wh*-questions, which the authors attribute to its
decoder's restriction to projective trees (a non-projective decoder reached 36%), and 0%
on relative clauses with an extracted indirect object, which they attribute to supertags
rare in training [@li2023slog]. [Marr:C/A]

The output format matters. With variable-free logical forms, T5 rose to 72.7% and LLaMA to
71.3% overall on SLOG, so the 40.6% figure applies to the original format only; deeper
centre embedding stayed at 7.8% and 9.4% [@li2023slog]. [Marr:C] ReCOGS
makes the format point general: some apparently impossible COGS splits trace to incidental
features of its logical forms, and after semantically equivalent reformatting even
baseline models gain traction, while ReCOGS remains "very challenging"; the variable-free
translation cannot represent some COGS meanings [@wu2023recogs]. [Marr:C] In a
single-author preprint, hand-written flat RASP programs (RASP is a language whose programs
compile into Transformer layers), with 19 rules plus masking and run in the RASP
interpreter, reached near-perfect scores on most COGS and ReCOGS_pos structural splits
(for example pp_recursion 98.4 and cp 99.9; obj_pp_to_subj_pp 100 on COGS but 92.2 on
ReCOGS_pos) [@bruns2025exploring]. This shows that a Transformer-expressible procedure
exists, not that training finds it. [Marr:A]

The lexical-exposure reply is a measurement argument. Retesting T5-base on COGS, Kim,
Linzen and Smolensky found 83.3% on the original items, 64–69% when "novel" words were
replaced by unseen character strings, and about 6% to 32% when they were given new
embeddings; in T5-small under the random-initialisation novel-embedding condition, the
pretrained model (27.9%) did worse than the model without pretraining (74.9%)
[@kim2022uncontrolled]. [Marr:C] In Hupkes and colleagues' taxonomy, pretrained models
face a train-test shift of uncontrolled source [@hupkes2023taxonomy]. Contamination
evidence in mathematics is mixed: a freshly written mirror of a grade-school benchmark
found drops of up to 8% for some model families but little overfitting for frontier
models, with all models broadly generalising to the new problems, gaps correlating with a
model's likelihood of the original items (r² = 0.36), and contamination judged unlikely to
be the full explanation [@zhang2024careful];
evaluation on competitions held after model release found strong signs of contamination on
an earlier competition [@balunovic2025matharena]. [Marr:C] Kim and colleagues tie their
criterion to Fodor and Pylyshyn and to Marcus [@kim2022uncontrolled]; in Marcus's terms, a
value novel to the benchmark may lie inside the pretrained model's training space. [Marr:C]

**Limits of both replies.** Kim and colleagues' result is a preprint with no peer-reviewed
replication located. ReCOGS, the variable-free gains and the RASP construction mean that
structural failures do not show that no Transformer can compute the mapping: since a
Transformer-expressible procedure exists, failures of trained models are evidence about
what training finds without structural priors, not about what the architecture can
represent. [Marr:C/A]

**Open problem.** Do reasoning-trained models exceed 50% on SLOG's deeper centre embedding
zero-shot in the variable-free format? No peer-reviewed evaluation of 2025–2026 models on
SLOG or ReCOGS structural cases was found.

## 7. Hierarchical generalisation

**Thesis.** How a model generalises beyond training data that do not decide between a
linear and a hierarchical analysis is taken as evidence of its inductive bias, the linking
inference for the behavioural results in this section. On that test, standard
sequence architectures trained at child scale prefer the linear rule, and hierarchical
generalisation emerges in vanilla architectures mostly only with pretraining beyond child
input, very long training or particular objectives. There are two exceptions near child
scale: deeper encoder-decoder Transformers pretrained on 5 million words of child-directed
speech, below estimates of a three-year-old's input, generalised hierarchically only by
majority on question formation (they were almost always correct on passivisation, where
models pretrained on every corpus were near ceiling from 10 million words), and language
models learned filler-gap dependencies and islands from adult-directed text of
late-childhood size. The evidence is contested, and the dispute turns on the quantity and
kind of data. [Marr:C/A]

On English question formation and tense reinflection, every architectural factor varied
changed how models generalised, but only tree-structured models consistently generalised
hierarchically across both tasks; two of the nine sequential variants preferred the
hierarchical rule on question formation alone [@mccoy2020syntax]. LSTMs and Transformers
trained on 8.5 million words of child-directed speech, which the authors place near the
lower end of the input American children receive by age 3, captured its surface
statistics but generalised yes/no-question formation in a way "more consistent with an
incorrect linear rule", and the authors conclude that human-like generalisation from text
alone requires stronger biases [@yedetore2023poor]. Networks trained on
child-sized corpora also did not acquire, or adequately approximate, parasitic gaps and
across-the-board extraction; one model improved considerably when the data were enriched
with these constructions, which the authors tentatively read as support for the argument
from the poverty of the stimulus [@lan2024large]. On the section's linking inference,
these models did not learn the hierarchical analyses from child-sized input. [Marr:C/A] Structure dependence in human syntax is
reviewed in Chapter 02, and the poverty-of-stimulus debate in Chapter 10.

Five results challenge the conclusion. Pretrained sequence-to-sequence models (T5, BART
and multilingual variants) generalised hierarchically on question formation and
passivisation in English and German, "though only after exposure to much more language
data than human learners receive" [@mueller2022coloring]. Vanilla Transformers generalised
hierarchically after training far past the point of fitting the training data ("structural
grokking"), with an inverted-U dependence on depth [@murty2023grokking]. The
language-modelling objective, unlike sequence-to-sequence or classification objectives,
consistently produced hierarchical generalisation on synthetic data [@ahuja2025learning]
(its probabilistic interpretation is out of scope). [Marr:C] The result closest to child
scale is Mueller and Linzen's. T5-style encoder-decoder Transformers were pretrained on 5
million words of child-directed speech (CHILDES), an amount the authors call
"developmentally plausible" and below the 8.5 million words Yedetore and colleagues place
near the lower end of a three-year-old's input [@yedetore2023poor]; they were then
fine-tuned on examples consistent with both a linear and a hierarchical rule and tested
where the two diverge. On question formation the best (eight-layer) model moved the main
auxiliary in 0.73 of generalisation items, against 0.49 for a two-layer one; Simple
Wikipedia and web text (C4) needed 100 million words, and Wikipedia 1 billion, to reach
"well over 50%" (C4 scored 0.67 at 100 million words). On passivisation the
child-directed model moved the object in 0.99 of items, but models pretrained on every
corpus were at or near ceiling from 10 million words, so that task shows little advantage
for child-directed data. Only English, two transformations and T5-like models were
tested, each configuration was pretrained once, and the child-directed pretraining length
was the checkpoint at which the transformation tasks scored best [@mueller2023plant].
[Marr:C] On the section's linking inference, the rule a pretrained model adopts on
ambiguous fine-tuning data is evidence of the bias pretraining induced (no representation
was examined), and depth and simpler input, not only quantity, shape that bias. The result
is in tension with Yedetore and colleagues' finding at a similar scale, from overlapping
authors, though on question formation a mean accuracy of 0.73 is a majority preference,
not consistent hierarchical generalisation, and both set-ups add task training that
children do not receive (the synthetic fine-tuning set here, declarative-question pairs in
Yedetore and colleagues' second experiment). [Marr:C/A] Language models also acquired
filler-gap dependencies, their unboundedness and island constraints, which the authors
take as evidence against the poverty-of-stimulus argument for this particular structure;
their smallest-data model,
trained on about 90 million tokens of adult-directed Wikipedia text (about eight years of
a child's input on the authors' estimate), performed as well as GPT-3, though the authors
report acquisition failures in some cases and weaker effects for left-branch, subject and
sentential-subject islands (data sizes as given in the authors' 2021 manuscript)
[@wilcox2024using]. On the section's linking inference, these constraints were learned
from input of late-childhood size, though from adult-directed text. [Marr:C/A]

The symbolic camp's response draws on the data requirement, which Mueller and colleagues
state themselves, and on the child-scale results [@yedetore2023poor; @lan2024large]. It
answers the pretraining and, arguably, the training-time results; Lan and colleagues answer
Wilcox and colleagues by showing that related wh-movement constructions are not acquired
from child-sized corpora [@lan2024large]. It does not answer the objective result, whose
survival at child-scale natural input is untested. No reply specific to the
child-directed-speech result was located; the comparison the camp draws is with children,
who between ages 3 and 5 "unerringly hypothesize structure-dependent rules"
[@crain1987structure], though children occasionally make structure-dependence errors,
which Ambridge and colleagues take as evidence against an innate constraint (Chapter 02)
[@ambridge2008structure]. Set against that near-categorical profile (an inference of this
review, not a published reply), a 0.73 majority preference falls short, and the two
child-scale studies from overlapping authors point in opposite directions
[@yedetore2023poor; @mueller2023plant]. [Marr:C/A] Internal hierarchy is
treated in Chapters 10 and 12, but mechanistic results bear on recursion. Intervention
studies show more than correlation: altering BERT's encoding of relative-clause boundaries
shifted its agreement predictions in the direction English grammar predicts
[@ravfogel2021counterfactual], and causal-mediation analysis found distinct agreement
mechanisms for different syntactic structures [@finlayson2021causal]. [Marr:A] The
mechanisms found are sparse and bounded, however. An LSTM language model's long-range
agreement rested on two sparse number units [@lakretz2019emergence]. [Marr:A] As that
sparse mechanism predicts, LSTMs fell below chance on an embedded long-range dependency
where humans were above chance [@lakretz2021mechanisms]; the predicted failure links the
behaviour to the mechanism. [Marr:C/A] Transformers tested zero-shot also fell below
chance on the embedded dependency once three words lengthened it (in one of the two
incongruent conditions for the GPT-2 models, in both for the masked models), while every
model stayed above chance on the main dependency [@lakretz2022transformers], a behavioural
result whose authors call the Transformers' mechanisms for syntactic processing poorly
understood. [Marr:C] That comparison has been challenged: the models were tested zero-shot
and the humans after instruction and training. On the same stimuli a 70B-parameter
decoder-only Transformer was also worse than chance zero-shot in two difficult conditions,
but with two-shot prompts (two short nested sentences) it beat the human error rates in
every condition, as it did with eight-shot prompts (eight sentences of varying length,
mostly nested, at most two of the long type), and under the eight-shot prompts a deeper
nesting not tested in humans raised its error in the hardest condition but left it below
the human error in an easier one; a reanalysis of the (Italian) human data found people
not clearly above chance on the hardest structures at first encounter; this study, too,
reports no mechanism [@lampinen2024can]. [Marr:C] No reply by Lakretz and colleagues was
located; critics of such comparisons answer that prompting choices can change results and
need not make the comparison with humans fairer [@dentella2025language]. [Marr:C] A later
preprint, not peer reviewed, whose authors include Lampinen, qualifies both sides. Across
12 open-weight models and 42 online participants tested in English at total depths of 1 to
10, most models were below chance at most intermediate depths zero-shot, especially when
total depth exceeded three, while humans were above chance at 56 of 65 positions where the
nouns' numbers varied at random (mean accuracy 0.67, against 0.59 for the best model);
with one of the eight-shot prompts from Lampinen's study, accuracy rose in all but one
model, but the drop at intermediate depths persisted and the two best models reached
parity with humans, not superiority. The authors describe Lampinen's result as models
outperforming humans on shallow, ecologically realistic centre-embedding and present
theirs as a test at greater depths, without comparing the two results directly; the
models, stimuli, human samples and tasks differ, so, on this review's inference, prompted
parity there does not contradict prompted superiority on the earlier stimuli. GPT-2 small
fine-tuned on centre-embeddings of depth 1 to 5 rose from 0.49 to 0.73 mean accuracy but
showed only "some limited capacity to generalize this improvement to untrained depths" (6
and 7) [@zhang2026humanlike]. [Marr:C] On the section's linking inference, that weak
transfer gives no evidence of a depth-unbounded procedure. [Marr:C/A] The authors explain
human centre-embedding difficulty by exposure rather than
working-memory limits, a reading reported here, not adopted, and call their results
"largely neutral" on whether human linguistic representations are recursive; no reply was
located, and on this review's reading the study does not target the
competence-performance distinction as such [@chomsky1965aspects]. Neither "Transformers
fail where humans succeed" nor "prompted Transformers outperform humans" holds without
naming the model, the prompt and the depth. [Marr:C] Two readings remain open: a bounded
approximation to a symbolic grammar, as a performance system would be, or a non-recursive
solution that coincides with grammar on common constructions.

**Open problem.** Can causal intervention find, in any trained language model, a mechanism
that keeps two nested long-range dependencies separate?

## 8. Failure modes of pretrained and reasoning-tuned language models

**Thesis.** Under the Section 2 diagnostics, pretrained and reasoning-tuned LLMs show one
signature: accuracy tracks the frequency or probability of task and items, drops when
logically irrelevant details change, fails on converse relations and decays with
compositional depth, and implicit world models pass next-step tests but fail coherence
tests. Frequency, probability, irrelevant details and the direction of a relation are
factors the computed functions ignore, so, on the Introduction's linking inference, the
signature is evidence against procedures defined over variables. On the evidence so far,
reasoning tuning moves the threshold of failure rather than removing the dependence,
though reasoning models are more robust on several of these tests. [Marr:C/A]

### 8.1 Counterfactual, perturbed and probability-dependent variants

Across eleven tasks, including arithmetic in non-decimal bases and code evaluation with
1-based indexing, LLM performance on counterfactual variants was non-trivial but
consistently below the default variants; the authors infer some abstract task-solving
skill combined with frequent reliance on narrow, non-transferable procedures
[@wu2024reasoning]. A general procedure would not depend on which variant is the default,
which links the result to that inference. [Marr:C/A] Across eleven deterministic tasks and
five LLMs, accuracy tracked the probability of the task, the input and the target output; GPT-4 decoded a
shift cipher with 51% accuracy when the output was a high-probability sentence and 13%
when it was low-probability, although probability is irrelevant to the cipher
[@mccoy2024embers]. A follow-up found that OpenAI's o1 substantially outperformed earlier
LLMs, especially on rare variants, yet still performed better and used fewer reasoning
tokens on high-probability items (preprint) [@mccoy2024language]. Dependence on a factor
the cipher ignores is the linking inference to a procedure not defined over the cipher's
variables. [Marr:C/A]

On templated grade-school mathematics problems, accuracy fell when only the numbers
changed, fell further as clauses were added, and dropped by up to 65% when one irrelevant
clause was added [@mirzadeh2025gsmsymbolic], extending an earlier finding of sensitivity
to irrelevant context [@shi2023large]. Success on conjunction-fallacy and syllogism problems
depended largely on superficial token patterns [@jiang2024peek], and few-shot arithmetic
accuracy correlated with operand frequency in pretraining data [@razeghi2022impact]. The
numbers, irrelevant clauses, token patterns and operand frequencies are all factors that
the problems' solutions ignore. [Marr:C/A] A one-sentence problem about Alice's siblings
produced large fluctuations across variants that preserve the problem's structure, and so
its solution, in conventional LLMs, though in later versions of the preprint reasoning
models were more robust [@nezhurina2024alice]. [Marr:C/A] Reasoning models also failed
procedurally generated easy tasks and often failed trivialised versions of famous puzzles
whose originals they solved, reproducing the memorised solutions, so their answers followed
familiarity rather than the changed problem (preprint) [@malek2025frontier]. [Marr:C/A]

Analogy is the most contested case. Zero-shot GPT-3 matched or exceeded humans in most
settings, including letter-string analogies, though students clearly outperformed it on
story analogies [@webb2023emergent]. [Marr:C] On counterfactual variants with permuted
alphabets and non-letter symbols, which leave the analogy rules unchanged, human accuracy
stayed high and relatively constant while GPT models declined sharply
[@lewis2024using; @lewis2025evaluating]; in the first study, overall accuracy was 0.753
for 136 human participants against 0.488, 0.350 and 0.452 for GPT-3, GPT-3.5 and GPT-4
[@lewis2024using]. Dependence on the alphabet, which the rules ignore, is the linking
inference. Lewis and Mitchell note that their participants scored higher
than Webb and colleagues' on the original problems, possibly through differences in
protocol or participant pool [@lewis2024using]. Webb and colleagues replied that LLMs able
to write and execute code generalise to these variants, corroborating emergent analogical
reasoning [@webb2025evidence]. [Marr:C/A] The symbolic camp reads a code-executing LLM as a
hybrid whose symbolic component is the interpreter (Chapter 11); the dispute turns on
whether the abstraction lies in the network or the executed program, on which no
peer-reviewed exchange was found.

### 8.2 Obfuscated vocabularies and the paradox of learning to reason

BERT trained on SimpleLogic, a propositional definite-clause space for which a parameter
setting that simulates correct reasoning exists, reached near-perfect accuracy on its
training distribution but failed on another sampling distribution over the same problems,
having learned features that co-occur with entailment and cannot all be removed jointly
[@zhang2023paradox]; a change of sampling distribution over the same problems is a factor
that the entailment function ignores. This answers the claim that Transformers act as
"soft reasoners" over natural-language rules [@clark2020transformers]. [Marr:C/A] When
chain-of-thought outputs on first-order logic problems over fictional ontologies were
parsed into proofs, GPT-3-class models made individually valid deduction steps but failed
at proof planning, choosing greedily among valid steps [@saparov2023language]; here the
parsed steps, not only the answers, show the procedure. [Marr:C/A] PlanBench's "Mystery
Blocksworld" renames actions and predicates while keeping the domain's logic; LLM plan
generation fell short, the best model averaged about 12% on autonomous generation in
competition-style domains, and o1 improved greatly without saturating the benchmark
(preprint) [@valmeekam2023planbench; @valmeekam2023planning; @valmeekam2024llms]; since
renaming leaves the domain's logic unchanged, the drop is evidence that plan generation
depends on familiar vocabulary. [Marr:C/A] Planning verification is treated in Chapter 11.

### 8.3 Reversal and role-filler independence

Models fine-tuned on statements of the form "A is B" did not answer the converse above
chance, across sizes and families and despite data augmentation, though the converse can
be deduced in context; GPT-4 answered celebrity-to-parent questions 79% of the time and
parent-to-celebrity questions 33% [@berglund2024reversal]. Inverse knowledge search in
controlled pretraining was "virtually 0%" regardless of prompt [@allenzhu2025physics], and
the failure persisted across scale, reversed tokens and naive bidirectional training
[@kitouni2024factorization]. A cost tied to a relation's direction, which the relation's
logic ignores, is evidence against role-filler independence in the learned representation.
[Marr:C/A] In vision and language, DALL·E 2 failed to render binding, coordination and
negation reliably [@leivada2023dalle], and on Winoground, whose caption pairs swap the
roles of the same words, no tested model did much better than chance
[@thrush2022winoground], so the models did not reliably distinguish role assignments over
the same words. [Marr:C/A]

Mitigations bear directly on the binding criterion. Training on reversed strings that
preserve entity spans substantially improved reversal tasks [@golovneva2024reverse], as
did factorisation-agnostic objectives [@kitouni2024factorization]. Wang and Sun conjecture
that the reversal curse is a manifestation of the binding problem, caused by inconsistent
and entangled concept representations; a design based on a joint-embedding predictive
architecture broke the curse without data augmentation or non-causal masking, and added
memory layers that support disentangled concepts further improved generalisation
[@wang2025reversal]; the designs are built to separate concept representations, which links
the behavioural gains to the conjecture. [Marr:C/A] The symbolic camp reads this as confirming that role-filler
independence needs separately addressable concept representations; the challenger reads it
as showing that a network learns them under the right objective.

### 8.4 Multi-step composition

On multi-digit multiplication, logic-grid puzzles and a dynamic-programming problem cast
as computation graphs, LLM accuracy fell from near perfect to near zero as graph depth and
width grew, whether zero-shot, few-shot or fine-tuned; exhaustive fine-tuning gave
near-perfect in-domain but poor OOD accuracy; correct answers correlated with how often
the relevant partial computations appeared in training; and the authors argue formally
that error compounds with the number of steps [@dziri2023faith]; dependence on the
training frequency of partial computations, which the algorithm ignores, links the
behaviour to the procedure. [Marr:C/A] Transformers trained far past overfitting learned
implicit two-hop composition and comparison over stored facts but generalised OOD only for
comparison, which the authors trace to the generalising circuit's configuration across
layers [@wang2024grokking]. [Marr:A] In models trained from scratch, chain-of-thought
performance degraded systematically under shifts in task, length and format, "a brittle
mirage" outside the training distribution [@zhao2025chain]; prompted chain of thought
improved Blocksworld planning only with problem-specific exemplars, and those gains
deteriorated quickly as stack size grew past that of the exemplars [@stechly2024chain].
Length, format and the exemplars' size are factors that the algorithms ignore. [Marr:C/A]

In puzzles of controllable complexity, large reasoning models showed complete accuracy
collapse beyond a threshold, raised their reasoning effort with complexity up to a point
and then reduced it despite remaining budget, and did not benefit from an explicit
algorithm, which the authors read as a failure to use explicit algorithms
[@shojaee2025illusion]. A non-peer-reviewed comment argued that part of the
Tower of Hanoi failure reflected output-token limits and that some river-crossing
instances are unsolvable; in preliminary tests, asking for a generating function gave very
high accuracy on 15-disk instances [@lawsen2025comment]. A replication (preprint) found
the Hanoi failures "not purely" output constraints, with models stumbling at around eight
disks under stepwise prompting, while solvable river-crossing instances with over 100
pairs were solved [@dellibardavarela2025rethinking]. [Marr:C/A] On these replies the
original conclusion stands in part, and independent evidence points the same way: on the
2025 USA Mathematical Olympiad graded as full proofs, no tested reasoning model exceeded
30% and most scored below 5% (preprint) [@petrov2025proof]. [Marr:C]

### 8.5 Implicit world models and novel abstract tasks

Using metrics derived from the Myhill-Nerode theorem (prefixes reaching the same state
should license the same continuations, and prefixes reaching different states should be
distinguished), Vafa and colleagues found that Transformers trained on New York taxi
routes produced almost always valid next turns and supported accurate state probes, yet
failed the compression test, implied maps with impossible streets, and broke down under
small detours [@vafa2024evaluating]; by the metrics' definition, such behaviour is
inconsistent with a coherent state model. [Marr:C/A] The best evidence that sequence training can
yield a structured state is the Othello result: a model trained only on legal moves
developed a board representation that nonlinear probes could read and interventions could
manipulate [@li2023emergent]. [Marr:A] Vafa and colleagues found, on their behavioural
metrics, that this depends on training data: a model trained on synthetic games recovered
the true state structure, while one trained on championship games did not
[@vafa2024evaluating]. [Marr:C/A] Structured state can
thus emerge under dense, diverse coverage of a state space, but next-step accuracy neither
guarantees it nor confers robustness to detours (mechanisms: Chapter 12).

The Abstraction and Reasoning Corpus (ARC) tests few-shot induction of novel abstract
transformations. In 2024 the ARC-AGI-1 private-set state of the art rose from 33% to
55.5%, driven by deep-learning-guided program synthesis and test-time training
[@chollet2024arc]. The same report qualifies the program-synthesis reading: deep-learning
guidance did not decisively beat brute-force search over a domain-specific language (both
scored in the 40% range); transduction-only submissions, in which networks predict outputs
directly, scored about as well as induction-only ones (about 40%), the two solve different
problems [@li2025combining], and only an ensemble of both competed for the state of the
art; and 49% of the private set had been solved by at least one brute-force program-search
entry in 2020, which the organisers take to show that much of ARC-AGI-1 is "overly
susceptible" to brute-force search [@chollet2024arc, secs. 3.1, 3.3 and 4.2]. [Marr:C] The
organisers' response, in the same report, is that they expect deep-learning-guided search
"to pull away from brute-force search", and that ARC-AGI-2 was built in answer to these
weaknesses [@chollet2024arc, secs. 3.1 and 4.2]. On ARC-AGI-2, built for multi-rule, multi-step and contextual composition, frontier systems scored 0.9–3.0% in May 2025 [@chollet2025arcagi]. The 2025
competition winner reached 24% with test-time training and heavy synthetic-data
generation; the organisers name per-task refinement loops (evolutionary program synthesis,
test-time training in weight space, a 7M-parameter recursive network trained without
pretraining) as the theme of the year, and report that frontier commercial models'
reasoning "remains fundamentally constrained to knowledge coverage" [@chollet2026arc]. All
three are organisers' reports, not peer-reviewed. [Marr:C/A] Reading the gains as per-task
search and verification rather than single-pass generalisation is an inference; the report
counts weight-space refinement by small networks among the successes.

**Open problem.** Most of these studies test closed models whose training data are
unknown, so "out of distribution" is estimated by construction rather than verified
against the corpus.

## 9. Formal expressivity and learnability, stated with their assumptions

**Thesis.** Theory explains much of the boundary, given its assumptions. In a single
forward pass with realistic precision, Transformers lie in a small parallel circuit class
and cannot compute some inherently serial functions unless standard complexity conjectures
fail; intermediate steps raise expressive power as their number grows. Expressivity is not
learnability: networks that can represent a general algorithm often learn a length- or
distribution-bound one. [Marr:A]

AC0 and TC0 are the functions computed by constant-depth, polynomial-size circuits with
unbounded fan-in, TC0 adding threshold (majority) gates; NC1 allows logarithmic depth;
L and P are the problems solvable in logarithmic space and polynomial time. Under the
standard conjectures TC0 ≠ NC1 and L ≠ P, problems hard for NC1 or P are inherently serial
and lie outside TC0 [@strobl2024formal]. [Marr:A]

**Table 4. Formal results and their assumptions.**

| Result | Assumptions | What it establishes | What it does not establish |
|---|---|---|---|
| Self-attention cannot model PARITY or Dyck languages unless layers or heads grow with input length; soft attention's confidence decays with length [@hahn2020theoretical] | Fixed number of layers and heads; hard or soft attention | A representational limit for fixed-size models | That trained models fail at short lengths |
| Explicit constructions recognise PARITY and FIRST at arbitrary lengths; layer normalisation restores confidence [@chiang2022overcoming] | Hand-set weights; the confidence restoration needs layer normalisation with ε = 0, not the nonzero ε used in practice | Hahn's limit is not absolute | That training finds it: trained models did not learn PARITY, and length-generalised on FIRST only with attention logits scaled by log n |
| Unique hard-attention Transformers lie in AC0 [@hao2022formal] | Unique hard attention | Subsumes Hahn's hard-attention results | Anything about soft attention |
| Log-precision Transformers lie in uniform TC0; if L ≠ P they cannot solve linear equalities or decide membership in arbitrary context-free grammars with empty productions [@merrill2023parallelism] | Precision logarithmic in input length; single pass; L ≠ P | Single-pass limits on inherently serial computation | Limits on models that generate intermediate steps |
| Bounded-depth log-precision Transformers cannot directly output answers to basic arithmetic and linear-equation tasks unless size grows super-polynomially, but constant-size autoregressive Transformers can by generating derivations [@feng2023towards] | TC0 ≠ NC1 | Derivations add power | That models learn the derivations |
| Constant-depth, constant-precision Transformers without intermediate steps lie in AC0; with T steps they solve any problem with Boolean circuits of size T [@li2024chain] | Constant precision | Serial steps buy circuit size | Learnability |
| With t(n) intermediate steps: O(log n) adds little; linear steps recognise all regular languages and stay within context-sensitive languages; polynomially many give exactly P [@merrill2024expressive] | Standard complexity conjectures; "projected pre-norm" for the linear case, "generalized pre-norm" for the polynomial case | Bounds on what idealised decoders represent as a function of their output length | That training finds the constructions or that deployed chains implement them |
| One Transformer layer cannot compose two functions once domains are large enough [@peng2024limitations] | Communication complexity (one layer); standard conjectures for other compositional tasks at scale | A single-layer limit on composition, visible empirically at small domains | That multi-step generation cannot compose |
| Transformers are Turing complete [@perez2021attention] | Arbitrary-precision rationals, hard attention, unbounded decoding | No contradiction with the bounds above | Anything about finite-precision models |

[Marr:A]

A survey reconciles apparently conflicting results by making precision, attention,
positional-encoding and decoding assumptions explicit [@strobl2024formal]. [Marr:A]
Because precision is implementational and the class bound algorithmic, the circuit results
link the two levels: a numerical resource constrains which algorithms are representable.
[Marr:A/I]

Empirical and learnability results fill in the second half. Across 20,910 trained models
on fifteen tasks, Chomsky-hierarchy level predicted length generalisation: RNNs and
Transformers failed on the non-regular tasks tested, only stack- or tape-augmented
networks generalised on context-free and context-sensitive tasks, and some failures
persisted despite capacity to fit the training data [@deletang2023neural]; failure at
lengths the grammar treats like any other is evidence that the learned solutions were
bound to the training lengths. [Marr:C/A] For
sparse Boolean targets evaluated on an unseen input region, a class of models including
instances of Transformers learns a "min-degree interpolator", offered as an explanation of
length-generalisation failures, with the caveat that the bias may fade in other models or
non-sparse regimes [@abbe2023generalization]; reading this as a formal counterpart of
Marcus's training-space argument is an interpretation. Shallow Transformers simulate
finite-state automata through "shortcut" solutions that training finds and that are
brittle OOD [@liu2023transformers]. The RASP-L conjecture, which its authors call informal
and phenomenological, holds that a decoder-only Transformer is likely to length-generalise
when the task has a short all-length program in a restricted Transformer-like language and
the data rule out shorter in-distribution programs [@zhou2024algorithms;
@huang2025formal]. [Marr:A]

Length generalisation can be engineered. An embedding of each digit's position within its
number let Transformers trained on 20-digit addition reach up to 99% on 100-digit addition
[@mcleish2024transformers], and positional encoding changes length generalisation
substantially [@kazemnejad2023impact; @anil2022exploring]. With the right data format and
position encoding, a standard Transformer extrapolated to 2.5 times the training length on
addition, but success varied widely across random seeds and training-data order
(preprint) [@zhou2024transformers]. [Marr:C] The symbolic reply is that the fix gives each
digit an explicit address, a variable-binding device, and that without it success is
fragile [@zhou2024transformers], a link resting on the fix's known construction.
[Marr:C/A] Meaningless filler tokens can replace chain of thought
on some parallelisable tasks, which its authors take as evidence of computation not
expressed in the tokens' content, but learning to use them requires dense supervision
[@pfau2024lets]. [Marr:C/A]

**The symbolic reading of the intermediate-step results.** In every chain-of-thought
result the extra power comes from serial generation in which each step writes discrete
tokens that later steps read, so the network and its output buffer act as a sequential
machine with a read/write tape: the addressable, serially updated memory the symbolic camp
argues reasoning needs (Chapter 08). This links an algorithmic result to an architectural
claim by interpretation; it is not a finding of the cited papers. [Marr:A/I]

**Open problem.** No result bounds the expressivity of deployed reasoning models (mixtures
of experts, tool use, very long contexts), and the learnability of chain-of-thought
algorithms under realistic training has only partial theory.

## 10. Where the gap has narrowed: verifier-trained reasoning models

**Thesis.** The 2024–2026 reasoning models are where the gap has narrowed most. Their
training places a symbolic checker in the loop; whether reinforcement adds new procedures
or reweights existing ones is contested; and their intermediate tokens are weak evidence
about the algorithm either way. The boundary is qualified, not withdrawn. [Marr:C/A]

DeepSeek-R1-Zero was trained by reinforcement learning on a pretrained base using only
rule-based accuracy and format rewards (neural reward models were avoided because of
reward hacking); its pass@1 (accuracy of a single sample) on the 2024 American
Invitational Mathematics Examination (AIME) rose from 15.6% to 77.9%, and DeepSeek-R1
reached 79.8% [@guo2025deepseekr1]. The authors credit the base model's "substantial potential",
together with hard questions, a reliable verifier and sufficient compute; their
supplementary material notes the base model's exposure to reasoning-trace data and reports
a control meant to show that reasoning strategies develop without it [@guo2025deepseekr1].
In this reinforcement learning with verifiable rewards (RLVR), a term from the Tülu 3
report [@lambert2024tulu], the reward is a sound symbolic checker (answer match, unit
tests or a proof kernel), so training is generate-and-test with a sound test. [Marr:C/A]

Whether RLVR adds reasoning is contested. In pass@k comparisons (the probability that at
least one of k samples is correct), base models beat their RLVR descendants at large k,
from which Yue and colleagues conclude that RLVR does not elicit patterns beyond the base
model [@yue2025does]; random rewards raised one base model
on MATH-500 by 21.4 points against 29.1 for correct rewards, traced to a clipping bias
that amplifies a pretrained behaviour, an effect that often failed to appear for Llama 3 or
OLMo 2
[@shao2025spurious]; a single training example raised another model from 36.0% to 73.6%,
only 8.6 points of it beyond format correction [@wang2025reinforcement]; and in small
models pretrained from scratch, RL converged on the output format of one pretraining
distribution [@zhao2025echo]; and RL improved a base model only if it already showed
behaviours such as verification and backtracking, which priming, even with wrong answers,
could supply [@gandhi2025cognitive].
[Marr:C] Against this, prolonged RL beat the base model at
all k on tasks the base never solved, though on some mathematics tasks the boundary fell
or stayed level [@liu2025prorl], and a chain-of-thought-aware metric indicates that RLVR
extends the reasoning boundary [@wen2026reinforcement]. [Marr:C] Only the clipping-bias
account is mechanistic; no study compares the internal procedures of a base model and its
RLVR descendant.

Olympiad mathematics divides the same way. In formal systems a symbolic engine supplies
correctness: AlphaGeometry's language model proposes auxiliary constructions and a
symbolic engine performs every deduction (25 of 30 hand-translated problems)
[@trinh2024solving], though Wu's algebraic method combined with that engine's deductive
database and algebraic reasoning, with no learned component, solved 21 of the same 30 on a
laptop CPU with a five-minute limit per problem (preprint) [@sinha2024wus]. AlphaProof,
whose proofs are checked by the kernel of the Lean proof assistant, solved three of five
non-geometry problems at the 2024 International Mathematical Olympiad (IMO) from
hand-formalised statements [@hubert2025olympiad]. At IMO 2025, again from hand-formalised
statements, one Lean prover proved four of six problems by the deadline (preprint)
[@chen2025seedprover], and
Aristotle, combining Lean proof search with a separate geometry solver, reported formally
verified gold-medal-equivalent solutions to five (preprint) [@achim2025aristotle]. In
these systems the division of labour between learned proposal and symbolic checking is
known by construction. [Marr:C/A] In natural language,
correctness is established after the fact: a Gemini Deep Think model scored 35 of 42 with
proofs certified by IMO coordinators (company blog) [@luong2025advanced]; an OpenAI model
also scored 35 of 42, graded by former medallists (journalistic report)
[@bechard2025openai]; a verification-and-refinement pipeline solved five of six on its
authors' own assessment (preprint) [@huang2025winning]; and a model trained with a learned
proof verifier as reward reported gold-level performance (preprint)
[@shao2025deepseekmathv2]. [Marr:C] Independent grading of more than 5,000 model-written
proofs found a gap between final-answer accuracy and proof validity; for one model only
59.5% of correct answers came with a correct proof [@dekoninck2025open]. [Marr:C]

The Kambhampati group argues that intermediate tokens should not be read as reasoning
traces [@kambhampati2025stopa; @kambhampati2025reasoning]. Transformers trained on
corrupted traces unrelated to the problem performed about as well as those trained on
valid A* traces, sometimes generalising better OOD, and RL raised answer accuracy without
raising trace validity [@valmeekam2025beyond]; trace length correlated only loosely with
problem complexity (preprint) [@palod2025performative]; and correct distilled traces led
to correct answers in only 28% of cases [@bhambri2025interpretable]. Independent studies
agree that
explanations omit factors that drive answers [@turpin2023language; @chen2025reasoning]
(the second a preprint). If the traces expressed the procedure that produces the answers,
their validity would predict answer accuracy; that it does not is the linking inference.
[Marr:C/A]

**Assessment.** The natural-language olympiad results are the most direct challenge to the
claim that learned self-verification is unreliable (Chapter 11), and no published reply to
them was found. They are computational-level facts about single competitions, announced in
non-peer-reviewed form, and do not show which procedure produced the proofs or how
reliably; the trace critique does not touch them. [Marr:C] Learned self-verification has
reached competition-level performance, but no result shows that it carries guarantees.
[Marr:C/A]

**Open problem.** On a problem family defined by a formal grammar, does RLVR solve
instances the base model never solves at any k, with causal analysis showing a new circuit
rather than reweighting?

## 11. Theory of mind in language models

**Thesis.** Strong theory-of-mind (ToM) claims for LLMs rest on canonical vignettes and
true/false verification of embedded-attitude statements. They fail the sensitivity (D4)
and coherence (D8) diagnostics: answers ignore premise changes that should alter them, and
correct mental-state reports do not carry over to behaviour prediction. Reasoning-trained
models are more robust to some perturbations, and the best-understood internal mechanism
binds explicitly stated beliefs without showing the inference of perceptual access.
[Marr:C/A]

**Target claims.** Eleven LLMs were given forty false-belief tasks with true-belief
controls and reversed versions, scored as solved only if all eight scenarios were correct;
ChatGPT-4 (June 2023) solved 75%, matching six-year-olds in earlier studies, and the
author suggests a ToM-like ability may have emerged as a by-product of language training
[@kosinski2024evaluating]. GPT-4 matched or exceeded 1,907 human participants on indirect
requests, false beliefs and misdirection but struggled on faux pas, traced to a
hyperconservative refusal to commit [@strachan2024testing]. On true/false verification of
orders two to six, GPT-4 scored 89% overall against a human 90%; humans were significantly
better only at order five, and GPT-4's higher order-six score (93% against 82%) was not
significant; the authors read this as ToM capability while refraining from a strong
conclusion [@street2026llms]. [Marr:C]

**Refutations by perturbation and stress test.** Applying Kosinski's set-up to GPT-3.5,
Ullman changed premises while preserving surface form: with a transparent bag of popcorn
labelled "chocolate", the model still assigned 95% probability to the protagonist
believing it contains chocolate, and 87–98% when she cannot read, is told the truth by a
trusted friend or wrote the label herself, and in transfer stories with transparent
containers or "on" in place of "in"; he argues that such outlying failures outweigh
average success (preprint) [@ullman2023large]. A failure under a premise-relevant change
is evidence that the procedure does not compute perceptual access. [Marr:C/A] Stress tests
across six tasks found ToM-consistent behaviour that was not robust, indicating reliance
on shallow heuristics [@shapira2024clever]. FANToM, which asks several questions requiring
the same belief in multi-party conversations, found inconsistent answers ("illusory ToM")
far below humans [@kim2023fantom]; and a preregistered test found GPT-3 sensitive to
characters' beliefs above chance but below humans despite more language exposure than a
human lifetime provides [@trott2023large]. [Marr:C/A] Earlier ToM question-answering
datasets could be solved without belief tracking [@le2019revisiting]; on BigToM, 5,000
template-generated items with 25 control conditions, GPT-4 mirrored human inference
patterns less reliably than humans, and other models struggled [@gandhi2023understanding]. GPT-4 was more than ten points below humans on a benchmark
built to limit contamination [@chen2024tombench]; five LLMs matched
humans on several tasks but erred on pragmatic reasoning from mental states
[@jones2024comparing]; instruction-tuned models often exceeded children aged 7–10
[@vanduijn2023theory]; and on faux-pas tests many seemingly correct answers reflected the
reader's over-interpretation [@shapira2023well]. [Marr:C]

**Literal versus functional ToM.** A position paper separates literal ToM (predicting
another's behaviour or state) from functional ToM (adapting one's behaviour to a partner)
and finds many open-source LLMs strong on the first, weak on the second
[@riemer2025position]; SimpleToM found that models reliably infer characters' awareness
but drop sharply when the same stories require predicting behaviour or judging its
reasonableness [@gu2026simpletom]. [Marr:C/A] A reported representation not used to derive
the next inference does not function as a premise (diagnostic D8). [Marr:A]

**Reasoning models.** In a comparison of five reasoning and four non-reasoning models,
reasoning models did not consistently outperform their counterparts; at Hi-ToM order four,
DeepSeek-R1 scored 0.196 against DeepSeek-V3's 0.608, raising one model's reasoning effort
lowered accuracy from 0.838 to 0.693, and removing multiple-choice options markedly
improved reasoning models, which the authors read as an option-matching shortcut
(preprint) [@gong2026think]. A second study found reasoning models at ceiling on first-
and second-order Sally-Anne items (one exception) and more robust to new Ullman-style
modifications than the GPT-3.5 model in Ullman's study or Claude with thinking switched
off, but no model fully
solved the transparent-container and "in"-to-"on" modifications, and traces sometimes
labelled the item a "classic false-belief test"; the authors read the gains as robustness,
not a new ability [@dehaan2026evaluating]. [Marr:C/A]

**Mechanism.** Belief status from several perspectives is linearly decodable from LLM
activations, and manipulating these representations changes ToM performance
[@zhu2024language]; the representations are brittle to prompt variation
[@bortoletto2025brittle]. [Marr:A] In stories with two characters, two opaque containers and
explicit instructions that beliefs form only from one's own or observed actions,
Llama-3-70B-Instruct and other models bind each character-object-state triple through
ordering IDs in low-rank subspaces; lookback operations retrieve the answer's ordering ID
and then its value, and a sentence stating visibility triggers a lookback that updates the
observer's belief; evidence that the mechanism generalises beyond this task is preliminary
[@prakash2026language]. Interchange interventions at the implementational level align with
a pointer-dereference causal model at the algorithmic level. [Marr:A/I] This is the
role-filler binding with retrieval by reference that the symbolic camp requires, but it
operates where visibility is stated, whereas Ullman's perturbations require inferring
access from world knowledge. Mechanism and failures are therefore compatible. [Marr:A] An
explicit decoding-time tracker maintaining graph-structured belief states, including
nested beliefs, gave large zero-shot gains and robustness to OOD story structures
[@sclar2023minding], whose belief states are explicit by construction. [Marr:C/A]

**Orders of intentionality.** Adults track at least seven levels whether states are
described or observed [@ogrady2015ease], but adult errors rise steeply around fifth order
[@kinderman1998theory], and on stricter tasks level-five accuracy falls to 17% and 15%
(80% on the originals), reaching 45% only with bonuses, unlimited time and a taught
strategy [@wilson2023recursive]: a decline with depth that time and strategy relieve, the
capacity-shaped profile (diagnostic D10) expected of a resource-limited recursive
procedure. [Marr:C/A] The order-six model result comes from fourteen
statements per order in a verification format on which human accuracy is non-monotonic
(82% at order four, 98% at order five), so the two literatures measure different things,
and neither shows an embedding format (Chapter 07). Model accuracy on Hi-ToM falls with
order and depends on answer options [@wu2023hitom; @gong2026think]. [Marr:C/A]

**Limits of the evidence.** The perturbation studies lack human baselines on the same items in the
same format, a real gap in the refutation literature. A review attributes much of the
disagreement to whether evaluators require behaviour-matching or computation-matching
[@hu2025reevaluating]. The strongest defensible claim for current models is robustness on
canonical and lightly perturbed first- and second-order vignettes, with incoherence across
query types. [Marr:C]

**Open problem.** When perceptual access must be inferred from world knowledge, does an
LLM generate an internal visibility variable equivalent to the one an explicit visibility
sentence produces?

## 12. Causal and counterfactual reasoning in language models

**Thesis.** On formally specified problems with nonsense or anti-commonsensical variables,
unscaffolded LLMs perform at or only modestly above chance on interventional and
counterfactual queries, collapse under renaming and paraphrase, and ignore causal structure that humans use. They
transcribe causal graphs almost perfectly but fail at the operations that use them; when
those operations are imposed as an explicit procedure, accuracy rises, which the symbolic
camp reads as locating the competence in the procedure. The profile is not uniform: on
collider judgments some models are more normative than humans. [Marr:C/A]

**Formal and human background.** Pearl's hierarchy distinguishes associational,
interventional and counterfactual queries, and the causal hierarchy theorem shows that
higher-layer queries are generically not answerable from lower-layer information alone
[@bareinboim2022pearls]. [Marr:C] People predict differently for observed and
intervened-on variables in the same causal model [@waldmann2005seeing] and "undo" the link
from an intervened-on effect to its cause, though not consistently for parallel
conditionals [@sloman2005do]; predictions that differ for the same learned model with the
kind of query (diagnostic D7) are evidence that the procedure uses the causal structure.
[Marr:C/A]

**Causal inference over explicit structure.** CLadder poses 10,000 questions over the
three rungs as commonsensical, anti-commonsensical and nonsensical stories; against a
random baseline of 49.27%, GPT-4 scored 62.03%, and a prompt that walks the model through
formal steps raised it to 70.40% [@jin2023cladder]. Step analysis localises the failure:
causal-graph extraction was near perfect (node F1 99.34, edge F1 97.01), but query-type
classification had F1 50.65 and estimand derivation was about 53% correct
[@jin2023cladder]. [Marr:C/A] The small difference between commonsensical and nonsensical
items is not evidence of abstraction, because overall accuracy is only modestly above
chance. Corr2Cause
asks whether a causal relation follows from stated correlations and independences:
seventeen LLMs were near random (GPT-4 F1 29.08 against a uniform-random 20.38);
fine-tuned models did well in distribution (best F1 94.74) but all dropped on perturbed
sets, by up to 39.29 points under paraphrase and up to 62.30 under variable renaming
[@jin2024large]. Collapse under renaming shows a procedure keyed to variable tokens rather
than variable roles (diagnostics D2 and D6). [Marr:C/A] On a seeing-versus-doing task,
GPT-3 gave the same predictions for common-cause and causal-chain structures, so its
normatively correct common-cause answers were likely accidental, and a counterfactual
vignette it had answered correctly, rephrased as a blicket-machine problem, drew wrong
answers and self-contradictory explanations [@binz2023using]. On text published after
training cut-offs, performance dropped significantly [@chi2024unveiling]; models
fine-tuned on synthetic text inferred causation from mention order [@joshi2024llms]; and
ChatGPT hallucinated causal links, more so with chain of thought [@gao2023chatgpt].
[Marr:C/A]

**Challenges.** Kıcıman and colleagues reported 97% on pairwise causal discovery, 92% on a
counterfactual benchmark and 86% on actual-causality vignettes, arguing that memorisation
alone cannot explain this, while noting unpredictable failures and that models work from
variable names rather than data [@kiciman2024causal]. The "causal parrots" reply is that
causal facts in training text suffice for such tasks without the model being a causal
model [@zecevic2023causal]. [Marr:C] A more substantial counter: on collider tasks,
several LLMs gave more normative judgments than humans and lacked the human associative
bias, though only one showed a clear instance of explaining away [@dettki2025large].
[Marr:C] Setting aside that paper's inference framing (out of scope), LLM causal judgments
are not uniformly worse than human ones. [Marr:C]

**Three senses of "counterfactual".** Three tests that the literature runs together need
to be separated: counterfactual *conditionals* (reason within a supposed contrary-to-fact
world); counterfactual *task variants* (Section 8.1, testing whether a procedure is
parameterised); and developmental *nearest-possible-world* tasks (hold reality fixed
except for the changed antecedent). [Marr:C] On the first, models overrode world knowledge
under counterfactual premises largely through lexical cues [@li2023counterfactual]; a
counterfactual question benchmark that challenged models at release [@frohberg2022crass]
later yielded 92% for LLMs [@kiciman2024causal]; and questions with counterfactual
presuppositions yielded F1 57.2 for ChatGPT with chain of thought [@yu2023ifqa]. [Marr:C]
The formal version is CounterBench, 1,200 yes/no queries over deterministic structural
causal models with nonsense variable names: most LLMs were near the 50% random level under
standard prompting (best 68.0%); with the formal-steps prompt GPT-4o reached 75.8%, 86% of
its errors lying in inference rather than graph extraction; an explicit procedure
(extraction, abduction, intervention, forward inference, validation) raised accuracy to
about 90%; two human annotators scored 97.75% on 200 items over structures of five to
nine events, but they were PhD students with expertise in causal inference who had
practice items, reasoning guidelines and a calibration phase, so the figure is a
trained-expert baseline, not untrained adults' performance [@chen2025counterbench].
[Marr:C/A]

Development sharpens the contrast. Four- and five-year-olds reason counterfactually about
a novel causal structure [@nyhout2019mature], whereas a sense of the nearest possible
world develops slowly, still approaching adult levels at 12–14 years
[@rafetseder2010counterfactual; @rafetseder2013counterfactual]; children answer single
counterfactual questions before they can treat alternatives as possibilities
[@beck2006children]. Success with a novel structure, which familiarity cannot supply,
links the first result to an operation over a represented causal structure; the others
date when constraints on that operation mature. [Marr:C/A]
In adults, truth-value effects on the N400 (an
event-related brain potential whose amplitude rises with semantic incongruity) were as
large and as early for counterfactual as for real-world sentences in sufficiently
constraining contexts [@nieuwland2012if]. The N400 result, an implementational measure,
implies that the supposed world is available for semantic evaluation as words are
integrated, an algorithmic claim. [Marr:A/I] People judging whether one billiard ball
caused another's path looked spontaneously to where the second ball would have gone
without the first, more often when asked for causal or counterfactual judgments than
about the outcome alone, and their causal judgments tracked certainty that the outcome
would have differed [@gerstenberg2017eyetracking]; the eye movements are behavioural
evidence that the judgment involves the counterfactual path. [Marr:C/A] No study gives LLMs
nearest-possible-world items with human baselines.

**Cross-system profile.** Adults pass the diagnostics applied to them on causal and
counterfactual problems, though only across separate studies. Untrained adults are
structure-sensitive, but no study reports their accuracy as a function of the number of
causal steps, and their answers sometimes shift with question order toward backtracking
to causes [@gerstenberg2013back] (Chapter 07). The CounterBench human baseline, on
nonsense-name queries over structures of five to nine events, comes from two PhD students
with expertise in causal inference who had practice items and reasoning guidelines
[@chen2025counterbench], so it shows multi-step propagation under an explicit procedure.
Children pass structure sensitivity and hold factual and supposed worlds apart at four to
five years; LLMs approach this profile only when an explicit symbolic procedure or state
is imposed, and even then fall short of that trained human baseline on CounterBench;
animals pass within a trained or ecological domain but transfer poorly (Chapters 04 and
07); the diagnostics carry the linking inference. [Marr:C/A] On the symbolic reading, an inference rather than a finding
of any one study, the missing ingredient in unscaffolded models is an operation over a
structured representation that applies whatever the content. [Marr:A]

**Open problem.** Peer-reviewed results for 2025–2026 reasoning models on the CounterBench
and Corr2Cause renaming tests were not found.

## 13. Synthesis: where the boundary lies

**Thesis.** Set against the criteria of Section 1, the evidence locates the boundary at
two points, what a single forward pass can represent and what training on a finite
distribution selects; it supports a weaker symbolic thesis than the camp's classical one.
[Marr:A]

**Table 5. The criteria against the evidence.**

| Criterion | Strongest evidence of failure | Strongest evidence of success | Status | Marr |
|---|---|---|---|---|
| Strong systematicity (lexical) | SCAN add-jump, COGS lexical splits from scratch | Pretrained T5; MLC; prompted and grammar-augmented methods | Largely solved; inflated by lexical exposure | C/A |
| Productivity and structural generalisation | SCAN length; SLOG centre embedding; Chomsky-hierarchy tasks | Least-to-most; CSL; index embeddings; stack-augmented networks | Near ceiling on the standard splits only with explicit structure | C/A |
| Operations over variables | Counterfactual variants; probability dependence; numeric perturbations | Code-executing models; reasoning models on rare variants | Narrowed; familiarity dependence persists | C/A |
| Role-filler independence | Reversal; Winoground; image binding | Reverse training; joint-embedding design with memory layers | Mitigated; multi-place relations untested | C/A |
| Inferential coherence | Mystery Blocksworld; token bias; irrelevant clauses; unpuzzles | Individually valid deductions over fictional ontologies; humans also show content effects | Local steps survive renaming; invariance to content and framing fails | C/A |
| Structured world model | Myhill-Nerode incoherence; detours | Othello on synthetic data | Can emerge under dense coverage; not implied by next-step accuracy | C/A |
| Causal and counterfactual inference | CLadder, Corr2Cause, CounterBench at or modestly above chance | Imposed procedures; normative collider judgments | Gains come mainly from imposed procedures | C/A |
| Recursive mentalising | Perturbations; incoherence across queries; option matching | Canonical batteries; reasoning models | Robust only on canonical and lightly perturbed items | C/A |
| Sound multi-step inference | Collapse with depth; error compounding; greedy proof planning; proof-validity gaps | Formal provers; natural-language olympiad scores | Guarantees only from symbolic checkers | C/A |
| Efficient acquisition of novel tasks | ARC-AGI-2: frontier systems 0.9–3.0% where each task was solved by at least two humans | 24% in the 2025 competition with per-task refinement; MLC on a novel instruction task | Human advantage persists; gains come from per-task search and training | C |

[Marr:C/A]

The evidence supports a two-part boundary. In representation, a single pass of a
log-precision Transformer cannot compute inherently serial functions for unbounded inputs
under standard conjectures; intermediate steps lift this limit (Section 9). In learning,
even when a general algorithm is representable, training on a finite distribution tends to select interpolants
correct only on the training region, and the remedies that work (stacks, tapes, index
embeddings, grammars, decompositions, executors, checkers) supply, on the symbolic
reading, what symbolic theories posit: addressable memory and variables that range over
positions or values independently of training frequency. [Marr:A] This supports the
symbolic camp's weaker thesis, that systematic generalisation needs symbolic structure
somewhere in the system, while the structure need not be hand-built in the network's
weights. It does not license the stronger thesis that no trained network can acquire such
structure: the reversal mitigations, the Othello result, structural grokking, the
hierarchical bias induced by child-directed speech and meta-learning show networks
acquiring some of it under special conditions, mostly with far more data or training than
humans and within distribution bounds; near child scale, the hierarchical bias reached only
a majority on question formation, and on passivisation, where it reached almost all items,
models pretrained on every corpus were near ceiling from 10 million words. [Marr:C/A]

Five internal debates remain open. (1) *Innate or learned structure:* Fodor and Pylyshyn
and Marcus hold that symbol manipulation over variables must be architectural
[@fodor1988connectionism; @marcus2001algebraic]; Lake and colleagues allow it to be
acquired through learning-to-learn [@lake2017building; @lake2023human]; Chollet defines
intelligence as skill-acquisition efficiency relative to priors, experience and
generalisation difficulty, and sketches an ARC solver that searches over programs in a
language hard-coding Core Knowledge priors [@chollet2019measure, secs. II.2.1 and III.1.4],
so on his account some structure is built in as priors and skills are acquired as programs.
(2) *Implementation versus elimination:* whether a network that implements binding (tensor
products, index embeddings, memory layers) vindicates or refutes the camp depends on
whether constituents must be causally efficacious [@fodor1990connectionism] or may be
graded [@smolensky1988proper], a question the binding diagnosis of the reversal curse
revives [@wang2025reversal] (Chapters 08 and 12). (3) *Where the symbolic component sits:*
in explicit knowledge and reasoning modules, for Marcus [@marcus2020next]; in sound
external verifiers that check LLM candidates, for Kambhampati [@kambhampati2024large]; or
in the serial output buffer that, on the expressivity results, already makes a Transformer
a more powerful sequential device [@merrill2024expressive] (Chapter 11). (4) *Expressivity or learning:* circuit bounds give
the clearest in-principle limits [@merrill2023parallelism; @peng2024limitations], but the
camp's classical argument concerns generalisation outside the training space, which
learnability results address [@marcus1998rethinking; @abbe2023generalization;
@liu2023transformers]. (5) *The human baseline:* idealised competence [@fodor1988connectionism] or
measured performance with content effects and inductive biases [@lake2019human;
@lampinen2024language] decides whether "human-like" errors count for or against a model
(Chapter 13). [Marr:C/A]

## Summary

- The symbolic criteria for reasoning converge on one test: behaviour invariant to a
  rule's variable values and to irrelevant change, degrading only with the algorithm's
  complexity; failing it is evidence against a procedure over variables. [Marr:C/A]
- Networks trained from scratch fail it at novel roles and structures, converse relations,
  greater length or depth, and perturbed or obfuscated variants; pretrained and
  reasoning-tuned LLMs show the same signature with a higher threshold. [Marr:C/A]
- The past-tense and hierarchical-generalisation debates show the recurring pattern:
  networks fit in-distribution data; hierarchical generalisation without built-in
  structure has so far appeared mostly with more data or training than children receive
  or with particular objectives; near child scale, deeper encoder-decoder models
  pretrained on 5 million words of child-directed speech generalised hierarchically only
  by majority on question formation (almost always on passivisation, a task on which
  models pretrained on every corpus were near ceiling from 10 million words), and language
  models learned filler-gap dependencies and islands from adult-directed text of
  late-childhood size; both disputes remain contested. [Marr:C/A]
- SCAN, CFQ and COGS are largely solved; pretraining alone suffices for lexical
  recombination, but every method near ceiling on the length, compound-divergence and
  structural splits contains an explicit grammar, parser, decomposition or executor, and
  lexical exposure inflates pretrained scores; whether a network executing a prompted
  decomposition is itself systematic is unresolved. [Marr:C/A]
- Structural generalisation remains the hard core; format artefacts explain part of the
  earlier failures but not deeper centre embedding. [Marr:C/A]
- Single-pass Transformers lie in small parallel circuit classes under stated precision
  and complexity assumptions; intermediate steps add power; learnability results explain
  why training selects distribution-bound solutions. [Marr:A]
- LLM theory-of-mind and causal-counterfactual successes on canonical items fail
  structure-sensitivity, renaming and coherence diagnostics; imposed symbolic states or
  procedures restore much of the gap. [Marr:C/A]
- Verifier-trained reasoning models narrow the gap most; where guarantees exist, they come
  from symbolic checkers, and the natural-language olympiad results qualify, without
  withdrawing, the claim that sound reasoning needs an external verifier. [Marr:C/A]
- The evidence supports the weaker thesis that systematic generalisation needs symbolic
  structure somewhere in the system, not the stronger thesis that no trained network can
  acquire it. [Marr:A]

## Open questions

- Does MLC-style meta-learning generalise, at human accuracy, to grammars that differ from
  every meta-training grammar in a specified structural respect? A preregistered split
  with human controls on identical items would settle it.
- Does dynamic least-to-most prompting keep its COGS structural-case accuracy when every
  lexical item is replaced by an unseen character string?
- With unlimited output tokens and a correct algorithm in the prompt, does a reasoning
  model's per-step error on Tower of Hanoi stay flat as instance size grows, or rise as
  error compounding predicts?
- Does a model that breaks the reversal curse through disentangled concept representations
  also pass converse inference for three-place relations with novel role assignments in a
  fully crossed design?
- At child-scale input (the 5 to 8.5 million words of child-directed speech used so far),
  does any architecture without explicit hierarchical structure generalise question
  formation consistently hierarchically, beyond the majority preference of deeper
  encoder-decoder models pretrained on child-directed speech, without task-specific
  training children do not receive, and does the language-modelling objective's
  advantage on synthetic data survive at that scale?
- Under which training distributions does next-step accuracy coincide with Myhill-Nerode
  coherence? Varying state-space coverage would yield a learnability curve.
- Do reasoning-trained models pass CounterBench and Corr2Cause renaming tests without an
  imposed procedure, and do adults and models given identical theory-of-mind perturbations
  in identical formats differ in how often answers follow the altered premise?
- On a problem family defined by a formal grammar, does reinforcement learning with
  verifiable rewards solve instances that the base model never solves at any k, and does
  causal analysis of the two models then show a new circuit rather than reweighting of an
  existing one?
- What fraction of gold-claimed natural-language IMO 2025 proofs pass the Lean kernel once
  formalised?

## Relation to the semantics and harness (non-evidential)

This section relates the chapter's evidence to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006), adds no empirical claim and cites only keys used above. CFS
defines classes and "does not prove that any human, machine, institution or lineage
belongs to the classes defined" (Part 0, "What this document does not claim"), so nothing
below tests it as a theory of minds or models. Marr tags describe the evidence; the grain
index ℓ is part–whole, not a Marr level.

### Bearing on the Claude Fable Semantics

1. **Part XVI, Derivation 2, "Consequence".** Draws on configuration effects invisible
   on random splits [@csordas2021devil] [Marr:C]. *Analogy only.* Where a contract does
   not separate candidates, "The remedy is a finer contract"; an OOD split plays that
   part. Trained networks are not shown to meet (F1), (F2) and (A), so are not CFS
   candidates.
2. **Part XVI, Derivation 3 and corollary; Part IV, "Provenance".** Draws on the training
   space [@marcus1998rethinking], distribution-bound interpolants
   [@abbe2023generalization; @liu2023transformers], index embeddings and stacks
   [@mcleish2024transformers; @deletang2023neural] and lexical exposure
   [@kim2022uncontrolled] [Marr:C/A]. *Constrains application.* Failures outside the
   training space resemble what a history leaves open "at new kinds of change" for
   populations that read aspects or compose; index and stack designs resemble a
   population restriction that "may already fix a value that the history never tested".
   But "the population T is part of the claim", H is uncontrolled for pretrained models,
   and CFS does not classify gradient training (nearest case: a selecting "hill-climber").
3. **Part III, "The respect is the query"; Derivation 10.** Draws on accurate state
   probes beside incoherent implied maps [@vafa2024evaluating] [Marr:C/A], belief
   representations whose manipulation changes answers [@zhu2024language] and Othello
   [@li2023emergent] [Marr:A]. *Shows a distinction is non-trivial.* Identifying an
   outcome "answers the identification question; whether the measured part also produces
   the outcome is the production question": probes answer the first, interventions bear
   on the second. The taxi and Othello models are analogues, not instances, of
   Derivation 10's occupancy-only population and of one that adds a component.
4. **Part X, "Ownership"; Part XII, "System boundary and continuity".** Draws on
   Section 5's residual challenge [@zhou2023least] and code-executing models
   [@webb2025evidence] [Marr:C/A]. *Analogy only.* Supplied work "remains an outside
   contribution however it is executed inside"; "where the boundary is drawn decides".
   It concerns owned construction, not systematicity, but makes "somewhere in the
   system" (Section 13) boundary-relative.
5. **Part IX, "Receipts" and "Reason use".** Draws on 59.5% of one model's correct
   answers having correct proofs [@dekoninck2025open] [Marr:C] and explanations omitting
   answer-driving factors [@turpin2023language] [Marr:C/A]. *Supplies test cases.* Test
   and derivation receipts: "neither stands in for the other"; a reason with "no active
   route" into a response "reports on that response".
6. **Part V, "Fidelity at a standard"; candidate CFS-S08.** Draws on T5's 40.6% SLOG
   aggregate against 0% on deeper centre embedding [@li2023slog] [Marr:C]. *Motivates.*
   Per-class scoring "stops a rare contrast from being bought with a common one";
   CFS-S08 (awaiting approval) would also report the uncovered measure.

### Bearing on the harness

7. **`check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py`, M2, implemented).** Draws
   on Section 10 [@hubert2025olympiad; @trinh2024solving] and Section 13, debate (3)
   [@kambhampati2024large] [Marr:C/A]. *Motivates; constrains.* Where guarantees exist
   they come from symbolic checkers, for AlphaProof over hand-formalised statements; the
   kernel checks whatever IR the LLM writes. Its default finite NC++ path certifies a
   joint "bell beside tide" account that its Z3 path refutes (Audit 05, L7-01).
8. **`derive_roles`, `infer_respect` (`src/fable_harness/kernel/roles.py`,
   implemented).** Draws on CLadder's near-perfect graph extraction beside query-type
   F1 50.65 [@jin2023cladder] and CounterBench's imposed procedure
   [@chen2025counterbench] [Marr:C/A]. *Motivates; constrains.* Roles are solver-derived,
   yet the LLM writes edits, contract and query. For a production query `infer_respect`
   returns "production" whenever C contains any relation replacement or deletion (Audit
   05, L5-01); interventional masking (candidate CFS-S04, an unapproved default, L4-10)
   misses a dependence on its Collider Trap (L4-03).
9. **Metamorphic relabelling gate (spec 02 §3.4; `mcp/metamorphic.py`, M4, not
   implemented).** Draws on Mystery Blocksworld [@valmeekam2023planbench;
   @valmeekam2023planning] and Corr2Cause renaming [@jin2024large] [Marr:C/A].
   *Motivates; constrains.* Of (E)'s conjuncts, "None inspects a label" (Part V); the LLM
   does. Only unused trial-count fields and the `RelabellingInvarianceError` type exist
   (§3.4's other grounding is overgeneralised, Audit 05, L9-05). The specified gate
   permutes finished IR; the chapter's failures arise when a model reads renamed content.

### Tensions and counter-evidence

- **Proposals are the weak side (genuine tension; strongest against the harness).** The
  chapter locates failure in what the LLM must write: proof planning and composition
  [@saparov2023language; @dziri2023faith], query types and estimands [@jin2023cladder]
  [Marr:C/A]. The kernel refutes bad proposals but does not make good ones, and a
  mistyped production query can pass `infer_respect` (L5-01).
- **Failures at old kinds of change (constrains item 2).** Accuracy fell when only
  numbers changed [@mirzadeh2025gsmsymbolic], tracked output probability
  [@mccoy2024embers] and failed under a new sampling distribution over the same problems
  [@zhang2023paradox] [Marr:C/A]; the corollary's hypothesis, dependence "only through an
  aspect", cannot be assumed for trained models.
- **Performance without a checker (cuts against).** A natural-language model scored 35
  of 42 at IMO 2025, certified only afterwards (company blog) [@luong2025advanced]
  [Marr:C]: checkers supply guarantees, not necessarily performance.
- **Networks acquire some structure (cuts against strong readings).** Structural grokking
  [@murty2023grokking], MLC [@lake2023human] (contested [@goodale2026fodor]) and reversal
  mitigations [@wang2025reversal] [Marr:C/A] tell against reading Derivations 3 or 10 as
  barriers, as does Part XIII, "Barriers".
- **Mechanism evidence is not (F1) (constrains).** Interventions aligned with a pointer
  model [@prakash2026language] [Marr:A/I] test chosen variables; candidate CFS-S10's
  claim that whole-model abstraction lacks (F1)'s every-grouping condition is unchecked
  mechanically (Audit 05, L3-06); neural probing is deferred (spec 00 §1.3).
- **Checked, not found.** Attack A: no candidate here meets (E). Attack D:
  seed-dependent generalisation [@kim2020cogs; @zhou2024transformers] shows differing
  survivors that Derivation 3 allows.

### Candidate follow-ups for the semantics area

- `semantics/research/`: classify gradient- and RLVR-trained transports under Part IV;
  state H, T and aspects for a pretrained model; compare (F1) with interchange
  interventions.
- `semantics/spec/`: a W-suite pair separated only by a finer contract; relabelling of
  the driver's input.
- `semantics/audit/`: `infer_respect` on mistyped production queries.

Proposals cite primary sources, not this section.

## Review log

### Evidence and honesty review

- Section 1: Fodor and McLaughlin's tensor-product objection no longer cites Smolensky's 1988 subsymbolic paper as the source of tensor products; that paper is cited as the target of the reply, per the verification record.
- Section 1: Chollet's measure paper marked as a preprint.
- Section 2: Lewis and Mitchell's counterfactual-analogy paper marked as a preprint, and the ARC-AGI-2 human-solvability claim marked as an organisers' report, at their first prose use.
- Section 4: Csordás et al.'s 100% on SCAN length restated as a re-split task with 26-token training outputs (20% at the standard 22-token cutoff, checked in the full text); added the authors' own statement that length generalisation was then solved only by hybrid neurosymbolic approaches.
- Section 5: Furrer et al.'s CFQ MCD figure corrected from "a best mean of 40.9%" to 40.9% (42.1% with a modified intermediate representation), per note 20.
- Section 5: augmentation sentence corrected per the verification record: the recombine-and-resample learner was tested on only two SCAN splits (best 88% and 82%) and learns "without appeal to latent symbolic structure"; GECA's figures added; the grammar-based superiority attributed to the CSL authors' report.
- Section 5: "Scale does not substitute for the scaffold" softened to "has not so far"; restored Qiu et al.'s finding that prompt tuning scaled more positively (abstract checked).
- Section 5: "accuracy returns to near zero" without the scaffold corrected to the observed 2–17% on SCAN length, and the linking inference marked as the symbolic camp's reading.
- Section 5: Pavlick restated per the abstract and verification record, adding her argument that recent empirical trends undermine the objections from symbolic structure and grounding; restored Hill et al.'s positive result (strong generalisation to never-seen instructions) with the authors' conclusion; added the symbolic camp's response to these challenges, which was missing.
- Section 6: Kim, Linzen and Smolensky marked as a preprint at first use; SLOG's AM-parser failures now carry their separate attributions (projective decoder for *wh*-movement, rare supertags for indirect-object relatives), per the verification record.
- Section 6: restored GSM1k's finding that all models broadly generalised to the new problems (verification record); "measures Marcus's training-space boundary directly" recast as an interpretation tied to the authors' stated criterion.
- Section 7: McCoy et al. qualified per the verification record (two sequential variants preferred the hierarchical rule on question formation alone); added the intervention evidence that language models causally use relative-clause boundary information and structure-dependent agreement mechanisms (Ravfogel et al.; Finlayson et al.), which note 20 lists as a residual challenge.
- Section 8 thesis: the claim that reasoning tuning only moves the failure threshold is now stated as provisional and notes that reasoning models are more robust on several tests.
- Section 8.1: "replicating" GSM-IC (an earlier study) changed to "extending".
- Section 8.4: Stechly et al.'s gains "vanished" corrected to "deteriorated quickly" (abstract wording); the illusion-of-thinking replication marked as a preprint; "independent evidence agrees" softened to "points the same way".
- Section 10: Chen et al. 2025 (hint acknowledgement) marked as a preprint; the spurious-reward effect "not found" for Llama 3 and OLMo 2 corrected to "often failed to appear" (PMLR abstract via verification record).
- Section 11: Ullman's perturbation result now "is evidence that" (not "shows that") the procedure does not compute perceptual access, matching the note's linking inference; de Haan et al.'s comparison models specified (Ullman's GPT-3.5 and Claude with thinking off).
- Section 12: thesis inference "the competence resides in the procedure" attributed to the symbolic camp's reading, with the collider exception added; the cross-system profile now says LLMs "approach" the profile with imposed procedures and still fall short of humans on CounterBench; the "missing ingredient" convergence marked as an inference.
- Section 13 and Summary: "on the symbolic reading" added to the claim that the working remedies supply what symbolic theories posit; Table 5 cells for world models and causal inference softened to match the notes; "restore most of the gap" changed to "much of the gap", as in note 19.
- Spot-checked against abstracts or full text (Crossref, OpenAlex, arXiv): COGS, SCAN, SLOG, Csordás et al., embers of autoregression, o1 embers, reversal curse, GSM-Symbolic, least-to-most, dynamic least-to-most, Lewis and Mitchell, Webb et al. 2025, Kosinski, Ullman, CLadder, Corr2Cause, CounterBench, SimpleToM, Vafa et al., Kim et al. 2022, Yedetore et al., Murty et al., Mueller et al. 2023, McCoy et al. 2020, Ravfogel et al., Finlayson et al., Hill et al., Pavlick, Lampinen et al., Qiu et al. 2022, DeepSeek-R1, Yue et al., Wen et al., Illusion of Thinking, Rethinking the Illusion of Thinking, Proof or Bluff, McLeish et al., ARC-AGI-2. No framing violations found (statistical accounts appear only as targets; the embers paper's training-objective explanation is reported without adoption).

### Argument, levels and coverage review

- Introduction: Marr-level convention extended to state that invariant success licenses only consistency with an algorithm over variables, and how probe, ablation and intervention evidence on activations is tagged ([Marr:A] versus [Marr:A/I] with the alignment as linking inference).
- Section 1 (coverage of the brief): added a definition of variable binding (Marcus 2001) and a "Truth-preserving inference" paragraph with the formality condition (Fodor 1980, verified), plus a Table 1 row; the brief's "truth-preserving inference" clause was previously only implicit. Added a linking clause to the Fodor and McLaughlin [Marr:A/I] claim; moved Marcus's essays to the world-model paragraph; added Marr tags after Tables 1 and 2.
- Section 2: thesis stated an "if" (sufficient) condition that contradicted the later "necessary but not sufficient" qualification; rewritten as behavioural consequences whose failure is evidence against the algorithm, tagged [Marr:C/A]; removed process references to "gap note 19" and "note 09".
- Section 3: the dissociation argument no longer calls all of Pinker and Ullman's dissociations implementational; neuropsychological (implementational) and developmental and processing (behavioural) evidence are distinguished.
- Section 4: defined CFQ, LSTM, PCFG, gSCAN and MNLI on first use; "IID splits" replaced by "random in-distribution splits".
- Section 5: thesis and "symbolic camp's reading" restricted "every near-ceiling method contains an explicit component" to the hard splits, since fine-tuned T5 reaches 99.5% on SCAN add-jump without a scaffold; "the strongest counter-evidence" restricted to the benchmarks (Section 10 makes a competing superlative); heading changed to "The benchmark challenge"; multiset tagging described as built-in output structure; added Botvinick et al.'s commentary (verified) as the learned-structure challenge to which Lake et al.'s reply responds; open problem no longer duplicates the final Open questions verbatim.
- Section 6: replaced "Gap note 20 qualifies note 09's SLOG summary" with a substantive statement about output format; removed the duplicated RASP inference; tagged the lexical-exposure criterion sentence.
- Section 7: "Three results" corrected to "Four results"; added that the data-quantity reply does not yet answer the language-modelling-objective result; Mueller and Linzen 2023 retagged [Marr:A] for consistency with the other inductive-bias results.
- Section 8: added Malek et al.'s easy-task and trivialised-puzzle failures of reasoning models (note 09, verified preprint), a landmark counterfactual-variant result missing from the chapter; tagged the USAMO proof-grading sentence.
- Section 9: thesis "in proportion to their number" corrected (logarithmic steps add little; linear and polynomial steps differ in kind); added definitions of AC0, TC0, NC1, L and P with the conjectures used; Chiang and Cholak's ε = 0 assumption now attached only to the confidence-restoration result in Table 4; added Zhou et al. 2024's seed and data-order fragility of length generalisation (verified preprint) with the reply that uses it.
- Section 10: defined AIME, pass@1, pass@k, IMO and the Lean kernel; added Gandhi et al.'s finding that RL gains depend on pre-existing behaviours (supports the reweighting reading), Aristotle's formally verified gold-equivalent IMO 2025 result (without it the formal family appeared to fall short of gold), and Palod et al.'s trace-length result; condensed the assessment.
- Section 11: added Le et al. (ToM QA datasets solvable without belief tracking) and BigToM (human comparison with controls), both verified; tagged the probing sentence [Marr:A] under the convention; "Honesty points" renamed "Limits of the evidence".
- Section 12: "near chance" corrected to "at or only modestly above chance" (GPT-4 62.03% against 49.27% on CLadder; best 68.0% on CounterBench); removed "gap note 19" process reference; defined the N400; separated the N400 [Marr:A/I] inference from the eye-tracking result, now tagged [Marr:A] with its comparison condition; condensed the cross-system profile.
- Section 13: added a thesis; Table 5 gained rows for inferential coherence and efficient acquisition (criteria in Table 1 with no row), moved greedy proof planning to sound multi-step inference, and its trailing tag changed from [Marr:A] to [Marr:C/A] to match its rows; "licenses" softened to "supports"; removed a repetition of Section 9; debates condensed.
- Summary: added a bullet for the past-tense and hierarchical-generalisation sections; restricted the near-ceiling claim to the hard splits; "their guarantees come from symbolic checkers" corrected to "where guarantees exist", since the natural-language systems have none.
- Open questions: added a settleable question on whether RLVR creates new procedures (formal-grammar problem family, pass@k at all k, causal circuit comparison).
- Cross-references to Chapters 01, 02, 04, 05, 07, 08, 10, 11, 12 and 13 checked against docs/03_search_plan.md; all match. Prose length after edits is within the 7,000–10,000-word target (keys, tags and tables excluded).

### Honesty and verification pass (2026-12-07)

- R53, Section 2: removed the "(preprint)" flag after Lewis and Mitchell (2024); the verifier found the peer-reviewed CogSci 2024 proceedings version, and the record is now corrected.
- R53, Section 8.1: added Lewis and Mitchell's overall accuracies (136 humans 0.753; GPT-3 0.488, GPT-3.5 0.350, GPT-4 0.452) and the authors' own caveat that their participants scored higher than Webb and colleagues' on the original problems, per the note 09 addendum.
- R54, Section 13 (debate 1): "efficient program acquisition from minimal priors" replaced by Chollet's definition relative to priors, experience and generalisation difficulty, with his program-search ARC solver over Core Knowledge priors cited by section (secs. II.2.1 and III.1.4, full text read by the verifier); no deep-learning-guidance or "learned intuition" claim is attributed to the 2019 paper.
- R54, Section 8.5: added the ARC Prize 2024 report's qualifications of the program-synthesis reading as counter-evidence: deep-learning guidance did not decisively beat brute-force DSL search, transduction-only and induction-only submissions both scored about 40% and only ensembles competed (with Li et al. 2025), and 49% of the private set fell to 2020 brute-force search (secs. 3.1, 3.3, 4.2).
- R60, Section 6: Bruns (2025) restated to the common wording: hand-written flat RASP programs (19 rules plus masking) run in the RASP interpreter reach near-perfect scores on most COGS and ReCOGS_pos structural splits, 92.2 on ReCOGS_pos obj_pp_to_subj_pp; this shows that a Transformer-expressible procedure exists, not that training finds it.
- R21, Section 7 thesis: "only with pretraining far beyond child input" corrected to "mostly only with pretraining beyond child input, very long training or particular objectives", with the child-directed-speech exception stated as a majority preference (amended by the adversarial check below).
- R21, Section 7: Mueller and Linzen (2023) stated with sizes checked in the arXiv full text (2305.19905): 5 million words of CHILDES, which the authors call developmentally plausible; main-auxiliary accuracy 0.73 (best eight-layer model) and 0.49 (two layers); about 100 million words of web text (C4) needed to exceed 50%.
- R21, Section 7: added Lan, Chemla and Katzir (2024; child-sized corpora, parasitic gaps and ATB extraction not acquired) and Wilcox, Futrell and Levy (2024; filler-gap dependencies and islands acquired, smallest model trained on about 90 million tokens of Wikipedia, about eight years of child input on the authors' estimate, sizes checked in the authors' 2021 LingBuzz manuscript); "Four results" became "Five results"; the symbolic camp's response now cites Lan et al. against Wilcox et al. and says no reply to the child-directed-speech result was located.
- R21, Section 13, Summary and Open questions: the acquisition sentence, the past-tense and hierarchical bullet and the child-scale open question now state the child-directed-speech exception as a majority, not consistent, hierarchical preference (amended by the adversarial check below; the open question keeps this wording because it concerns question formation).
- R57, Introduction: the Marr-level convention rewritten per charter section 5.2 and protocol section 3.1: behavioural results are [Marr:C]; used as evidence about procedures they are [Marr:C/A] with the linking inference in the sentence; [Marr:A] alone is kept for construction, formal analysis, argument, probes and ablations.
- R57, Sections 3–13 and Summary: every behavioural result previously tagged [Marr:A] was retagged [Marr:C] where it only reports a mapping (SCAN, COGS, configuration, hierarchical-generalisation, Mueller and Linzen, digit-embedding and Webb results) or [Marr:C/A] with an in-sentence linking inference (the factor the function ignores, known construction of hybrids, the inductive-bias test, or the diagnostic that carries the link); the Lakretz sentence now states that the sparse mechanism predicted the embedded-dependency failure (verification record).
- R57, Table 5: the Marr cells of the six rows whose evidence is behavioural changed from A to C/A.
- Digest: thesis, key claims 2–4 and 9–13, strongest evidence, challenges (format artefacts, hierarchical generalisation, analogy, a new ARC-AGI-1 entry), the innate-or-learned debate, the verdicts and the hierarchical open question updated to match; Marr tags follow the same convention.
- Length: the in-sentence linking inferences and the added evidence raise the prose to about 11,600 words (keys, tags and tables excluded), above the 7,000–10,000-word target; condensation is left to a later editorial pass.
- Not changed here: evidence-matrix rows E08.25 and E08-25 still carry the "(preprint)" flag for Lewis and Mitchell; they belong to the matrix stage.

### Adversarial check of the honesty and verification pass (2026-12-07)

- R21, Section 7: Mueller and Linzen's figures re-read in the arXiv full text (2305.19905 v1, Tables 2 and 3, sec. 7.2) and confirmed; the same tables give passivisation object accuracy 0.99 for the CHILDES-pretrained model, which the pass had omitted. The thesis, the Mueller and Linzen sentence, the Section 13 acquisition sentence, the Summary bullet and the digest now say that the bias reached a majority on question formation but almost all passivisation items, a task on which most models pretrained on larger corpora were also at or near ceiling.
- R21, Section 7: Wilcox, Futrell and Levy's data sizes and the "performed equivalently to GPT-3" statement re-read in the 2021 LingBuzz manuscript (lingbuzz/006327, sec. 3.4) and confirmed; the authors' own qualification that they "find acquisition failures" in some cases, with weaker effects for left-branch, subject and sentential-subject islands, was added. The thesis and Summary now name this result as the second near-child-scale exception, matching the body.
- R57, Section 7: the Lakretz sentence had put the Transformer result inside "As that sparse mechanism predicts"; the mechanism was identified for LSTMs only, and the Transformer study is behavioural. The Transformer clause is now separate, tagged [Marr:C], qualified per the lakretz2022transformers record (below chance in one of two incongruent conditions for GPT-2 models, both for masked models), and notes that its authors call the Transformers' mechanisms poorly understood.
- Honesty (charter section 4.2), Section 7: the Lakretz contrast was stated without its published challenge. Added Lampinen (2024), from the note 20 addendum (C3) and its verification record: with a two-shot prompt a 70B Transformer beat the human error rates in every condition, the human side is marginal on reanalysis, and the study reports no mechanism; the response (no reply by Lakretz and colleagues located; Dentella et al. 2025 on prompting and fair comparison) is given with it.
- R53, Section 8.1: the overall accuracies are now cited to Lewis and Mitchell (2024) alone, the paper they come from; "nearly constant" became "relatively constant", the note addendum's wording.
- R54, Section 8.5: added the organisers' response to the counter-evidence (they expect deep-learning-guided search "to pull away from brute-force search" and built ARC-AGI-2 in answer), per the note 11 addendum (charter section 4.2).
- Length: these corrections add about 250 words; prose is now about 11,850 words (keys, tags, tables and review log excluded), still above the target; condensation remains for the editorial pass.
- Verification layer: the Mueller and Linzen and Wilcox et al. figures are checked against the full texts but are not yet recorded in the mueller2023plant and wilcox2024using verification records; a later verification pass should add them.


### Honesty and verification pass, round 2 (2026-12-07)

- S14, Section 7: "web text needed about 100 million words to exceed 50%" corrected to the verifier's reading of Mueller and Linzen (2023): Simple Wikipedia and C4 needed 100 million words, and Wikipedia 1 billion, to reach "well over 50%" (C4 0.67 at 100 million words; the 10-million-word C4 model is already at about 0.54), per the note 20 addendum (round 2, D1 and D3) and the mueller2023plant record, whose fidelity is now partially.
- S14, Section 7: the Mueller and Linzen sentence now states the design (T5-style models fine-tuned on ambiguous examples and tested where the rules diverge), the size comparison (5 million words, below the 8.5 million words Yedetore et al. place near the lower end of a three-year-old's input), the passivisation qualifier as "every corpus at or near ceiling from 10 million words" (was "most models pretrained on larger corpora"), and the stated limits (English, two transformations, T5-like models, one pretraining run per configuration, checkpoint chosen by task performance), per D1 and D2.
- S14, Section 7: the linking-inference sentence now names the inference (adopted rule on ambiguous data as evidence of the induced bias; no representation examined) and adds that both child-scale set-ups include task training children do not receive (D2); Yedetore et al.'s corpus size (8.5 million words) is stated where their result is reported.
- S14, Section 7 response: "no reply was located" for the child-directed-speech result is kept and now followed by the comparison the camp draws with children (Crain and Nakayama 1987, ages 3 to 5) and, marked as this review's inference, that a 0.73 majority falls short of that near-categorical profile and that the two child-scale studies from overlapping authors point in opposite directions (D2).
- S14, Section 7 thesis, Section 13, Summary and Open questions: the passivisation exception now carries the every-corpus ceiling, and the open question names the 5 to 8.5 million-word scale and the task-training caveat; strength unchanged (majority, not consistent, hierarchical preference).
- S15 (points the note 20 verifier addressed to Chapter 09 and digest 09, D5 and D6), Section 7: the Lakretz et al. (2022) clause now says the models were tested zero-shot and stayed above chance on the main dependency; the Lampinen (2024) challenge now says the 70B model was also worse than chance zero-shot in two difficult conditions before the two-shot prompt.
- S15 (D6, charter section 4.2), Section 7: added the Zhang et al. preprint (2026, not peer reviewed): most of 12 open-weight models below chance at most intermediate depths zero-shot where English-speaking humans were above chance at most positions; with an eight-shot prompt the intermediate-depth drop persisted and the best models reached parity with humans, not superiority; weak transfer of fine-tuning to untrained depths. The authors' exposure-based account of human difficulty is reported, not adopted, with their statement that the results are neutral on recursive representation and this review's reading that the study does not target the competence-performance distinction; "Neither 'Transformers fail where humans succeed' nor 'prompted Transformers outperform humans' holds without naming the model, the prompt and the depth" added.
- Digest: thesis, key claim 9, the hierarchical-generalisation and nested-agreement challenges, the hierarchical-recursion verdict and the child-scale open question updated to match; the nested-agreement challenge no longer says the GPT-2 and RoBERTa result "reverses" with a two-shot prompt (Lampinen did not re-test those models; in a larger model the zero-shot pattern recurs and the prompt removes it).
- Verification layer (S22, no chapter change): the Mueller and Linzen and Wilcox et al. full-text figures flagged as unrecorded in the adversarial check above are now in the mueller2023plant record (note 20, pass p91) and the wilcox2024using record (note 10); the Wilcox et al. figures in Section 7 match the record.
- Length: these changes add about 450 words of prose, above the target; condensation remains for the editorial pass.

### Adversarial check of the honesty and verification pass, round 2 (2026-12-07)

- S14 and S15: every new or changed figure in Section 7 and the digest was checked against the note 20 round-2 addendum (D1-D6) and the mueller2023plant, lakretz2022transformers, lampinen2024can and zhang2026humanlike records (the zhang2026humanlike eight-shot prompt was also confirmed in the arXiv 2612.01176 v2 supplement, S5.4); all cited keys are verified in references.bib. The triage lists Chapter 09 only under S14; S15's D5 and D6 points that name Chapter 09 and digest 09 were applied; S21 and S22 needed no text change (chapter 09 already cites the canonical keys).
- S14, Section 7 thesis, Section 13, Summary and digest (thesis, challenge, verdict): "models pretrained on every corpus were near ceiling" on passivisation now adds "from 10 million words", as in D1 and the record (at 1 million words Wikipedia was at about 0.71), so the summaries no longer overstate the null for child-directed data.
- Honesty (charter section 4.2), Section 7 response and digest challenge: the Crain and Nakayama comparison ("unerringly") was stated without its challenge, which Chapter 02 reports as contested; added that children occasionally make structure-dependence errors, which Ambridge, Rowland and Pine take as evidence against an innate constraint (ambridge2008structure, verified, note 02). The inference that a 0.73 majority falls short of a near-categorical profile is unchanged.
- S15 (D6), Section 7: "especially beyond depth three" now reads "especially when total depth exceeded three" (the record's wording); "no reply has yet appeared" now reads "no reply was located", the review's standard wording for a search result.
- Residual: the 8.5-million-word figure and its age-3 comparison are cited to yedetore2023poor but recorded, with locator (sec. 6.4), in the mueller2023plant record and note 20 D2, not in the yedetore2023poor records, which hold the abstract only; a later verification pass could copy the check there.

### Honesty and verification pass, round 3 (2026-12-07)

- T06, Section 7 (check corrected): the Lampinen (2024) sentence was re-checked against the published full text (ACL Anthology 2024.cl-4.8; arXiv 2210.15303 v3 compared). The main experiments used both two-shot prompts (two short nested sentences) and eight-shot prompts (eight sentences, at most two of the long type), three of each; the sentence now reports both, and adds that the deeper-nesting result was run under the eight-shot prompts and stayed below the human error in an easier condition. The two-shot and eight-shot descriptions are therefore consistent: the preprint used one of Lampinen's own eight-shot prompts (the one printed in his paper), confirmed in its supplement S5.4.
- T06, Section 7 (charter section 4.2): the Zhang et al. preprint (not peer reviewed) is now said to have Lampinen among its authors, its prompt is "one of the eight-shot prompts from Lampinen's study", and the authors' own reconciliation is reported: they describe Lampinen's result as superiority on shallow, realistic centre-embedding and theirs as a test at greater depths, with different stimuli, human samples and tasks, so prompted parity there does not contradict prompted superiority on the earlier stimuli. No reply to either study by Lakretz and colleagues was located.
- T08 (residual of the round-2 adversarial check, resolved): the full-text check of Yedetore et al. (2023) section 6.4 (8.5 million training words "near the lower end" of the 10 to 33 million words American children receive by age 3) is now in the yedetore2023poor records (note 20, pass p92); the Section 7 wording matches it, so no text change.
- Digest: the nested-agreement challenge and the hierarchical-recursion verdict updated to match (both prompt types; the preprint's authorship, depth range, prompt source and reconciliation; not peer reviewed).

### Adversarial check, round 3 (2026-12-07)

- T06, Section 7: the eight-shot prompts are now described as "mostly nested" (Lampinen's section 3.3: nested or single-verb basic sentences).
- T06, Section 7: the reconciliation sentence no longer presents compatibility as the authors' reading; they describe Lampinen's result as superiority on shallow, "ecologically realistic" centre-embedding and test greater depths without comparing the two directly, so "does not contradict" is marked as this review's inference, and the models are added to the differences (Chinchilla against 12 open-weight models). Paragraph rewrapped.
- Digest: the nested-agreement challenge says the same ("its authors read the two results as compatible" replaced).
- Checked without change: the two-shot and eight-shot statements, the 7B, deeper-nesting and reanalysis clauses, and the preprint's figures (56 of 65, 0.67, 0.59, all models but one, parity of the best two) match the published Lampinen paper, arXiv 2612.01176 v2 and the records; the 8.5-million-word statement matches Yedetore et al. section 6.4 (T08).

### Editorial pass (2026-12-08)

Group B of `workflows/editorial_items_2026-12-08.json`, items E09 and, for consistency, E07 (LLM-assisted).

- E09 (a), §10: the denominator for Wu's method is stated: with the deductive database and algebraic reasoning and no learned component it solved 21 of the same 30 IMO-AG-30 problems, on a laptop CPU with a five-minute limit per problem (`sinha2024wus` record; arXiv abstract, v2).
- E09 (b), Introduction, "Marr-level convention": the closing [Marr:C/A] removed; a sentence states that the convention is a tagging rule that states the review's linking inference, not a claim about cognition, and carries no tag.
- E07 (consistency with Chapter 07), §12 cross-system profile: "Adults pass the diagnostics on causal and counterfactual problems" narrowed to the diagnostics applied to adults (structure sensitivity; nonsense variable names, two annotators), across separate studies, with multi-step propagation untested and order-dependent backtracking [@gerstenberg2013back].
- Digest: states none of these matters; no change.
- §12, CounterBench sentence (LLM-assisted; consistency with Chapter 07 §8.3 and matrix row E06-33): "two human annotators scored 97.75% on 200 items" now says they were PhD students with expertise in causal inference who had practice items, reasoning guidelines and a calibration phase, on structures of five to nine events, so the figure is not read as untrained adults' performance (`chen2025counterbench` record; arXiv 2502.11008 v2, §2.2 and Appendix B); digest key claim 17 aligned.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the group B fix to items E09 and, for consistency, E07 (LLM-assisted; `sinha2024wus` and `chen2025counterbench` records, arXiv 2404.06405 v2 and 2502.11008 v2 full text read).

- E07 (consistency), §12 cross-system profile: the fix listed "nonsense variable names, with two annotators" among diagnostics adults pass while saying that propagation through several steps is untested in adults, although CounterBench's items require propagation over structures of five to nine events. The paragraph now separates untrained adults (structure-sensitive; no study reports accuracy by number of steps; order-dependent backtracking) from the CounterBench baseline, two PhD students in causal inference with practice items and reasoning guidelines, which shows multi-step propagation under an explicit procedure; LLMs fall short of "that trained human baseline".
- Digest: key claim 17's human figure now reads "97.75% for two trained annotators with reasoning guidelines".
- E09 (a), §10: "21 of the same 30" matches the arXiv abstract ("21 out of 30"); kept. E09 (b): the tag removal and the added sentence are kept.
- Checked without change: no line in the relation section or the relation sub-sections of this log changed.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

- 2026-12-08: adversarial check of the relation section (ADR-0006; LLM-assisted). Changes:
- Opening: "it is no theory of how minds or models reason" (not a CFS statement) replaced by the consequence of Part 0's "does not prove" clause.
- Derivation 9 analogy dropped for length; Derivation 2 item relabelled "analogy only" (trained networks are not shown to meet (F1), (F2), (A)); T5 example dropped.
- Derivation 3 item relabelled "constrains application"; unsupported "where the failures cluster" removed; Part IV's "hill-climber" clause named as the nearest case for gradient training.
- Ownership item relabelled "analogy only" ("reframes" is not a bearing kind); noted that Part X concerns owned construction, not systematicity.
- Kernel item: "None inspects a label" re-attributed to CFS's (E), not to the kernel; "a trial-count field" corrected to unused trial-count fields; Audit 05 L4-10 cited for the unapproved default mode.
- `infer_respect` statement made precise (production queries, any replacement or deletion), per Audit 05 L5-01's verifier note.
- `check_account` item: "where guarantees exist" restored from the chapter's wording; Section 13, debate (3), located.
- Two-phase scratchpad item removed: "consistent" is not a bearing kind, its "Sections 9–10" citation was mislocated (Section 9 only), and the spec's own rationale differs.
- Tensions: the strongest constraint on the harness (CLadder query-type and estimand failures, the very IR the LLM writes) placed first; added "Failures at old kinds of change" (number, probability and sampling-distribution failures) against assuming Derivation 3's aspect hypothesis for trained models; Attack A check restated.
- Candidate follow-ups merged and shortened; section length kept under 1,000 words. Nothing outside the section and this log changed.
