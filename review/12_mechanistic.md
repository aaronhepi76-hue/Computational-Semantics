---
title: "Mechanistic tests: causal abstraction and compiled symbolic circuits"
chapter: "12"
status: reviewed
date: 2026-12-07
sources: ["12", "19", "20", "05", "08"]
method: LLM-assisted synthesis, see workflows/chapters.js
---

# Mechanistic tests: causal abstraction and compiled symbolic circuits

## 12.1 The question, and why behaviour cannot settle it

Research question RQ5 asks under what conditions mechanistic evidence shows that
continuous hardware implements a discrete symbolic algorithm, and what limits such evidence
has. The chapter defends three theses. First, causal abstraction gives a precise, testable
sense to "network N implements algorithm H", and so formalises the relation between Marr's
algorithmic and implementational levels [@marr1982vision; @geiger2025causala], a relation
that, on this chapter's reading, Marr left informal. Second, compiled programs and discovered circuits
show that transformer and recurrent hardware *can* realise discrete variables, role–filler
bindings and pointer-like retrieval, and that trained networks sometimes *do*; but every
such finding is approximate, model-dependent, mixed with heuristic pathways or bounded in
depth. Third, the formal limits of the method make an implementation claim informative only
relative to a stated class of alignment maps, so the claim that continuous hardware
*demonstrably* compiles a discrete symbolic circuit requires a conjunction of criteria
(Section 12.9) that no mechanism in a pretrained language model has yet been shown to meet.

**Level mapping.** Following Geiger et al. [@geiger2025causala], the chapter treats the
input–output function of a task as the computational level [Marr:C], a high-level causal
model whose variables take discrete values (in effect, a program) as the algorithmic level
[Marr:A], and a network's real-valued activations and weights as the implementational
level [Marr:I]. Causal abstraction is the bridge between A and I, so claims of the form
"N implements H" are tagged [Marr:A/I]; the linking inference is always the alignment map
together with an interventional test. The mapping is a modelling choice. Activation
geometry can also be read as representational format, which is an algorithmic-level
property [@davies2024cognitive; @engels2025language] (the first is a preprint), and
Section 12.10 shows that this choice changes what some findings mean.

**Behaviour underdetermines the algorithm.** A transformer with far fewer layers than the
sequence length can exactly simulate any finite-state automaton through "shortcut"
solutions: logarithmic depth always suffices and constant depth is common. Standard
training finds these shortcuts, and they are brittle out of distribution
[@liu2023transformers]. [Marr:C/A] One computational-level function (the automaton's
transition behaviour) thus has at least two algorithmic realisations, a step-by-step
recurrence and a parallel shortcut, and they differ in exactly the out-of-distribution
behaviour on which the symbolic camp's arguments turn. Zhou et al.'s RASP-Generalisation
Conjecture makes a complementary point. A decoder-only transformer is *likely* to generalise
in length when the task's output function has a short program in RASP-L (a restricted
language whose operations map onto transformer components) and the training data rule out
shorter programs that fail out of distribution; reformatting addition and parity to admit
such programs produced strong length generalisation. The authors call the conjecture
phenomenological, not mechanistic: short programs predict behaviour without being shown to
be the learned mechanism [@zhou2024algorithms]. [Marr:C/A] The computational-level evidence
of Chapters 09 and 10 therefore cannot by itself decide which algorithm a network runs. The
inference from C to A needs a test that reaches inside.

**Decodability underdetermines use.** The first such tests were probes, classifiers trained
to read a property from activations, which show that information is decodable, not that
the network uses it. Expressive probes reach high accuracy on control tasks with random
labels [@hewitt2019designing]; removing a decodable property may leave behaviour unchanged
[@elazar2021amnesic]; and Belinkov's review presents interventions as the advance that tests
use [@belinkov2022probing]. [Marr:A/I] Linking inference: a correlation between an
activation pattern (I) and a property is evidence for a variable in the algorithm (A) only
if changing the pattern changes behaviour as the algorithm predicts.

**The symbolic camp posed the question first.** Fodor and Pylyshyn allowed that
connectionist networks might serve as a theory of implementation of a classical
architecture, in which case they would leave the classical account of the algorithm and its
representations intact [@fodor1988connectionism]; the label "implementational
connectionism" is not theirs. Marcus held that whether a given network implements symbol
manipulation is an empirical question, to be tested one symbol-manipulation hypothesis at a
time rather than through an implementational/eliminative dichotomy
[@marcus2001algebraic]. [Marr:A/I] Gallistel and King argued that computation requires
symbols carried forward in time by an addressable read/write memory [@gallistel2009memory].
[Marr:C/A] Linking inference: the argument runs from a computational requirement
(remembered values enter computations not fixed when they were learned) to an algorithmic
architecture (values written to and later read from addresses); that architectural claim,
unlike their further claim about its neural medium, can be checked in an artificial
substrate (Section 12.5; Chapter 08). Mechanistic interpretability thus tests hypotheses
the classical tradition stated. Networks are treated here as physical systems whose causal organisation
is tested against explicit symbolic programs; no account of their behaviour in terms of
learned statistics is offered (charter §4.1).

## 12.2 Causal abstraction: from structural equations to implementation

**Thesis.** Causal abstraction gives "N implements H" a precise meaning: a high-level causal
model of the algorithm and a low-level causal model of the network agree on the effects of
a specified set of interventions, under maps between their states and between their
interventions. Because the definition is parameterised by
those maps, it turns Marr's informal realisation relation into a *family* of relations
indexed by the class of admissible maps. [Marr:A/I]

The theory began with structural equation models. Rubenstein et al. defined an *exact
transformation* between two causal models: under a map between their variables and a
surjective, order-preserving map between *specified sets* of interventions, the models agree
on the effect of every intervention in those sets. Exactness depends on which
interventions are modelled, since enlarging the set can break it; exact transformations
were proved for marginalisation, for aggregating micro- into macro-variables (a linear
case) and for passing from dynamical models to their equilibria [@rubenstein2017causal]. [Marr:A/I] Beckers and Halpern ordered stricter notions
(uniform transformation, abstraction, strong abstraction) and identified *constructive
abstraction*, in which each high-level variable corresponds to a cell of a partition of
the low-level variables, the case later carried over to neural networks
[@beckers2019abstracting]. Graded versions followed [@beckers2019approximate;
@rischel2021compositional; @massidda2023causal]. [Marr:A/I] These graded notions are the
formal basis for any claim that a network *approximately* implements a symbolic algorithm,
which, as later sections show, is the only kind of claim the data support for pretrained
models.

Geiger et al. (JMLR 2025) generalised the theory for neural networks
[@geiger2025causala]. They generalised hard and soft interventions to *interventionals*
(functionals from old mechanisms to new ones), defined bijective *translations* of the
low-level state space and recursive and distributed interchange interventions, and defined
*interchange intervention accuracy* (IIA), the share of interchange interventions on which
the network's output matches the high-level model's counterfactual output, as a special
case of approximate abstraction. They showed that the main interpretability methods, from
activation and path patching, causal mediation and causal tracing to concept erasure,
sparse autoencoders, distributed alignment search and steering, are special cases of
causal abstraction analysis. They formalised the linear representation hypothesis as the
restriction of translations to rotations, but deliberately did not build linearity into the
theory, citing non-linear "onion" representations in recurrent networks
[@csordas2024recurrent]. They state that mechanistic interpretability targets what Marr
called the algorithmic level. [Marr:A/I] Table 12.1 summarises the notions.

| Notion | Source | What must agree | Role in this chapter |
|---|---|---|---|
| Exact transformation | [@rubenstein2017causal] | Effects of every intervention in specified sets, under variable and intervention maps | Base notion; exactness is relative to the intervention set |
| Uniform transformation; abstraction; strong abstraction | [@beckers2019abstracting] | Deterministic agreement; interventions fixed by the state map; all potential interventions | Block distribution-hiding and selective choice of interventions |
| Constructive abstraction | [@beckers2019abstracting; @geiger2025causala] | Each high-level variable is a cell of a partition of low-level variables | The formal form of "this variable lives in these units" |
| Approximate and compositional abstraction; soft interventions | [@beckers2019approximate; @rischel2021compositional; @massidda2023causal] | Agreement up to a stated error | Graded implementation claims |
| Distributed abstraction with interventionals; IIA | [@geiger2025causala] | Agreement under interventions on translated (for example rotated) subspaces | Current mechanistic practice |

**Implementation and triviality.** Putnam argued that, on a bare mapping account, every
ordinary open system implements every finite automaton [@putnam1988representation];
Chalmers replied by requiring decomposed, counterfactual-supporting causal structure
[@chalmers1996rock]. Geiger, Harding and Icard argue that implementation is best analysed
as causal abstraction ("abstraction-under-translation"), refining Chalmers's account; that
the content of an internal vehicle depends on which algorithm it implements; and that
further mapping constraints are needed when the goal is explanation that generalises to
unobserved inputs [@geiger2025causalb]. [Marr:A/I] A rival analysis holds that computation
is a matter of mechanism and does not reduce to causal structure
[@piccinini2015physical]. Section 12.8 shows why the choice of constraints has become
pressing.

**Real networks are rarely exact abstractions of one algorithm.** Pîslar, Magliacane and
Geiger model a network as switching among several simple high-level models depending on
the input, and on GPT-2 small fine-tuned on two toy tasks report a trade-off between
hypothesis strength (the share of inputs explained) and faithfulness (IIA)
[@pislar2025combining]. [Marr:A/I] A single symbolic program covering every input is a
stronger hypothesis than a patchwork of local programs, and the patchwork is closer to what
Section 12.6 finds.

*Open problem.* The neural-network work uses only deterministic models, and no source
states an IIA threshold above which "implements" is licensed [@geiger2025causala]; reported
values run from near-perfect on toy models to partial on large ones. Until a threshold is
justified, "N implements H" is a graded claim whose grade must be reported.

## 12.3 Interventions: the method and its first results

**Thesis.** Interchange interventions turn the abstraction relation into an experiment,
and show that trained networks can realise parts of symbolic causal structures, including
tree-structured natural-logic models, always relative to a hypothesis stated in advance.
This hypothesis-driven ("what-then-where") method suits the symbolic camp's practice of
specifying an algorithm before seeking its realisation. [Marr:A/I]

The basic test runs the network on a *base* input and overwrites a candidate internal
representation with the value it takes on a *source* input. It then checks whether the
output changes exactly as the high-level model predicts when the aligned variable is
overwritten in the same way [@geiger2025causala]. Consider hierarchical equality, a task
on which distributed alignment search has been demonstrated [@geiger2024finding]: given
two pairs of objects, answer "true" if both pairs are equal or both are unequal. A symbolic
model has two intermediate Boolean variables, one for whether each pair is equal, and an
output that compares them. Patching the representation aligned with the first variable from
a source input whose first pair differs in equality should flip the output exactly when the
model says it should. High IIA over many base–source pairs is evidence that the
representation plays that variable's causal role.

An early application found that, on subsets of MoNLI, the causal dynamics of a BERT-based
inference model fine-tuned on MoNLI mirrored a monotonicity algorithm for lexical
entailment and negation, so that the model at least partly embeds it; models trained only
on general-purpose inference data failed on negation [@geiger2020neural]. A BERT-based
model trained on MQNLI, a corpus generated from a tree-structured natural-logic causal
model, realised parts of that model's causal structure, whereas a simpler baseline did not
[@geiger2021causal]. [Marr:A/I]
*Interchange intervention training* (IIT) reverses the direction. It trains a network to
match the counterfactual behaviour of a causal model under aligned interchange
interventions, and zero IIT loss guarantees that the causal model is an abstraction of the
network; it beat multi-task training and data augmentation on MNIST-PVR, ReaSCAN and
MQNLI [@geiger2022inducing]. [Marr:A/I] IIT compiles a symbolic causal structure into a
network by training rather than by hand (Section 12.4).

*Distributed alignment search* (DAS) learns, by gradient descent, a rotation of activation
space so that high-level variables align with linear subspaces rather than with disjoint
sets of neurons. It found structure that neuron-aligned search missed
[@geiger2024finding]. *Boundless DAS* scaled the method to a 7-billion-parameter
instruction-tuned model (Alpaca). On a simple numerical reasoning task the model was found
to implement a causal model with two interpretable Boolean variables, and the alignment was
robust to changes in inputs and instructions [@wu2023interpretability]. [Marr:A/I]
Benchmarks now compare methods. Multi-task DAS gave the best disentangling of entity
attributes on RAVEL (Llama2-7B) [@huang2024ravel] and outperformed linear probing on CausalGym, where the mechanisms
for negative polarity item licensing and filler–gap dependencies were learned in discrete
stages [@arora2024causalgym]. On MIB, supervised DAS was best at localising causal
variables, and sparse-autoencoder features were no better than raw neurons
[@mueller2025mib]. [Marr:A/I] Earlier interventional methods include causal mediation
analysis [@vig2020investigating], causal tracing [@meng2022locating] and causal scrubbing
(non-peer-reviewed) [@chan2022causal]; surveys are [@mueller2026quest; @sharkey2025open].

*Challenge and open problem.* The power of DAS is also its weakness. A learned rotation is
a learned alignment map, and Section 12.8 shows that the expressiveness of the map class
decides whether success is informative. The natural-logic results remain single studies on
fine-tuned encoders. No study in the sources reviewed here tests whether a modern
pretrained model realises a natural-logic causal model with negation and quantification
under generalisation tests.

## 12.4 Compiled programs: existence proofs and calibrated instruments

**Thesis.** Discrete symbolic programs can be compiled exactly into transformer weights.
Compilation settles a computability question (the architecture can host discrete variables,
production rules and variable binding) but not a learnability question (whether training
finds such solutions). Its second value is methodological: compiled models supply known
ground truth against which discovery methods can be calibrated. [Marr:A/I]

RASP (Restricted Access Sequence Processing) maps attention and feed-forward computation
onto programming primitives. RASP programs were written for histograms, sorting and Dyck
languages; a RASP program bounds the number of layers and heads needed; and transformers can
be trained to mimic a RASP solution [@weiss2021thinking]. Tracr compiles RASP programs into
the weights of standard decoder-only transformers, giving models whose algorithm is known by
construction. These have been used as ground truth for evaluating interpretability methods
and to study superposition [@lindner2023tracr]. *Transformer Programs* go the other way:
modified transformers are trained by gradient descent and then converted automatically into
discrete, human-readable Python programs. They performed on par with standard transformers
of comparable size on in-context learning, sorting, Dyck recognition, named-entity
recognition and text classification [@friedman2023learning]. Smolensky et al. built a
Production System Language (PSL) for abstract symbol processing, with compilers that
implement PSL programs in transformers that are fully mechanistically interpretable by
construction. PSL is Turing-universal, and the authors stress that the result addresses
computability, not learnability [@smolensky2025mechanisms]. [Marr:A/I] IIT belongs in the
same family, compiling through the training objective [@geiger2022inducing].

Compilation also bounds the inference from structural failure to impossibility. In a
single-author preprint, hand-written flat RASP programs (19 rules plus masking, with no
tree-structured rules), run in the RASP interpreter, reached near-perfect scores on most
COGS and ReCOGS_pos structural splits (for example pp_recursion 98.4 and cp 99.9;
obj_pp_to_subj_pp 100 on COGS but 92.2 on ReCOGS_pos) [@bruns2025exploring]. [Marr:C/A]
Linking inference: the program's procedure (A) is known by construction, so its scores (C)
show that a transformer-expressible procedure without recursive tree rules computes most of
these mappings; they do not show that training finds it. Structural failures of trained
transformers on compositional benchmarks (Chapter 09) are therefore evidence about what
training finds without structural priors, not proof that no transformer can compute the
mapping (the qualification note 20 draws). [Marr:C/A] Linking inference: a benchmark
failure (C) shows which function a trained model computes, and bears on procedures (A)
only for the procedures that training reached.

Formal expressivity results bound what a transformer can compute with a given number of
serial steps. Under standard complexity conjectures, a linear number of intermediate generated
steps (with projected pre-norm) gives a transformer the ability to recognise all regular
languages, which transformers answering immediately lack, while keeping it within the
context-sensitive languages; a polynomial number of steps (with generalised pre-norm) gives
exactly the class P [@merrill2024expressive]. [Marr:C/A] Linking inference: the theorem
relates classes of functions (C) to procedures realisable by a fixed architecture with a
given budget of serial steps (A). Section 12.7 asks whether this serial budget explains
the absence of recursive mechanisms in trained models.

Ground truth exposes the gap between constructed and discovered circuits. Hard-coded
circuits pass formal hypothesis tests for behaviour preservation, localisation and
minimality, whereas circuits discovered in trained transformers satisfy them only to
varying degrees [@shi2024hypothesis]. [Marr:A/I] Neuroscience lacks such a calibrated
instrument: standard analysis methods applied to a microprocessor whose algorithm is fully
known failed to recover it [@jonas2017could]. [Marr:A/I]

*Challenge and open problem.* Few studies test whether discovery methods recover
the exact algorithm of a compiled model after compression or fine-tuning, so the
calibration of the instruments used in Sections 12.5 to 12.7 is partial.

## 12.5 Discovered circuits in networks trained on algorithmic tasks

**Thesis.** In small networks trained on algorithmic tasks, exact algorithms can be read off
weights and activations, confirmed by targeted ablation and in the limit turned into proofs:
the clearest cases of discrete procedures realised in continuous hardware by training. But
one function yields different algorithms across runs, so a successful analysis identifies
*an* algorithm in *a* network, not *the* algorithm for the task. [Marr:A/I]

Small transformers that "grok" modular addition (generalise abruptly after long training)
have been fully reverse-engineered. They use discrete Fourier transforms and trigonometric
identities to turn addition into rotation about a circle, confirmed by analysis of weights
and activations and by ablations in Fourier space. Training splits into memorisation,
circuit formation and cleanup [@nanda2023progress]. Small changes to hyperparameters and
initialisation, however, yield the "Clock" algorithm in some networks, a different "Pizza"
algorithm in others, and parallel implementations of several procedures in yet others
[@zhong2023clock]: different networks trained on one task learn different algorithms,
which is a separate problem from one network admitting alternative explanations (Section
12.8). [Marr:A/I] For finite-group composition, one study reported
a representation-theoretic algorithm learned consistently across networks, but with an
arbitrary choice of representations [@chughtai2023toy]. A later complete reverse
engineering of networks trained on the permutation groups S5 and S6 found a coset-based
algorithm and explicitly disputes the earlier description of the same problem
[@stander2024grokking]. [Marr:A/I] Mechanistic understanding can become proof. For small
transformers trained on Max-of-K, computer-assisted proofs of accuracy lower bounds
transferred across 151 random seeds; shorter proofs seemed to require more mechanistic
understanding, and more faithful understanding gave tighter bounds [@gross2024compact]. [Marr:A/I]

Closer to classical symbol processing, a transformer trained to dereference variables
through assignment chains up to four deep passed through three phases: random constants,
then a shallow heuristic favouring early assignments, then a systematic dereferencing
mechanism. Causal interventions showed that it uses the residual stream as an addressable
memory, with attention heads routing information across token positions
[@wu2025transformers]. [Marr:A/I] Linking inference: interventions on residual-stream
positions (I) behave as reads and writes at addresses (A), the organisation Gallistel and
King hold to be required for computation [@gallistel2009memory], here realised by a circuit
in an artificial substrate (Chapter 08). For a
transformer trained on tree path-finding, the analysis suggests a depth-bounded recurrent
mechanism that runs in parallel and stores intermediate results in selected token positions
[@brinkmann2024mechanistic]. Transformers learn implicit two-hop composition and comparison
over stored facts only through grokking, and then generalise systematically out of
distribution for comparison but not for composition, which the authors trace to the
generalising circuit's configuration [@wang2024grokking]. [Marr:A/I]

Evidence of compositional structure is more indirect. Pruning studies find *structural
compositionality*: models often solve sub-routines with modular subnetworks that can be
ablated while the others keep working [@lepori2023break]. Vision transformers fine-tuned
on same–different judgements show a perceptual stage that stores disentangled object
features and a relational stage that compares them, with somewhat abstract relation
representations [@lepori2024doors]. Transformers become more tree-like over training under
an unsupervised tree projection [@murty2023characterizing], and with very long training
they generalise hierarchically ("structural grokking"), with tree-structuredness predicting
the best depth [@murty2023grokking]. [Marr:A/I]

*Challenge and open problem.* Algorithmic-task networks are small, trained on one task and
analysed exhaustively, which is why they yield exact algorithms and why their lessons
transfer only partly to pretrained language models. Seed dependence is the deeper problem.
Each network runs a determinate algorithm, but if a task is solved by Clock in one run and
Pizza in another, no claim of the form "this architecture solves this task with algorithm
H" holds without further constraints on training (Section 12.10).

## 12.6 Variables, binding and retrieval in pretrained language models

**Thesis.** Pretrained language models contain mechanisms for which there is
interventional evidence bearing on two classical criteria for symbolic computation:
operations over filler-invariant variables, and role–filler binding with pointer-like
retrieval. Their format is continuous,
their reliability graded and they are often mixed with other pathways: symbol-like in
function before they are symbolic in the classical sense. [Marr:A/I]

**Copying and routing.** Induction heads implement the copying rule [A][B] … [A] → [B].
They form at the same point in training as a sharp rise in in-context learning, with causal
evidence in small attention-only models and correlational evidence in larger ones
(non-peer-reviewed) [@olsson2022incontext; for the circuit framework see
@elhage2021mathematical]. [Marr:A/I] The
indirect-object-identification (IOI) circuit in
GPT-2 small comprises 26 attention heads in 7 functional classes; its authors report that
faithfulness, completeness and minimality support the explanation but leave gaps
[@wang2023interpretability]. It reproduces in a
larger GPT-2, and about 78% of its in-circuit heads are reused for a different task
(Colored Objects), where adjusting four heads raised accuracy from 49.6% to 93.7%
[@merullo2024circuit]. Automated circuit discovery recovered all five component types of a
known greater-than circuit, selecting 68 of 32,000 edges [@conmy2023automated;
@hanna2023gpt2]. A few heads transport a compact "function vector" representing a
demonstrated task, which triggers the task when inserted elsewhere and can to some extent
be summed with others to compose tasks [@todd2024function]. [Marr:A/I]

**Binding.** Language models bind entities to attributes with *binding ID* vectors added to
entity and attribute representations. The mechanism was found in every sufficiently large
Pythia and LLaMA model tested, and the binding IDs form a continuous subspace in which
distance tracks discriminability [@feng2024language]. Binding information has been
localised to a low-rank subspace [@dai2024representational], and fine-tuning strengthens
the entity-tracking circuit rather than replacing it [@prakash2024finetuning]. [Marr:A/I]
Positional binding does not scale cleanly. As the number of bound entities grows, it
becomes noisy in middle positions, and models supplement it with a lexical mechanism
(retrieval via the bound counterpart) and a reflexive mechanism (a direct pointer). A
causal model mixing all three matched the models' output distributions with 95% agreement
across nine models and ten tasks [@gurarieh2026mixing]. [Marr:A/I] Binding in these models
is a mixture of index schemes, not a single symbolic index.

**Belief tracking.** The binding machinery extends to mental-state attribution. In
CausalToM stories (two characters, two
opaque containers, explicit instructions on how beliefs form), Llama-3-70B-Instruct and
other high-performing models bind each character–object–state triple by co-locating
ordering IDs in low-rank subspaces. Binding and answer "lookbacks" then retrieve the answer
state's ID and its value; when a sentence states that one character can or cannot observe
the other, a visibility lookback updates the observer's belief. The analysis used 80
correctly answered items, evidence that the mechanism generalises to BigToM is only
preliminary, because BigToM lacks the structure for causal analysis and not all the
experiments run on the authors' own dataset could be replicated on it [corrected by
verifier], and most smaller models did not solve the task reliably
[@prakash2026language]. [Marr:A/I] Linking inference: interchange interventions on residual
streams (I) align with a pointer-dereference causal model (A). Belief status is also
linearly decodable, and manipulating it changes theory-of-mind performance
[@zhu2024language], although such representations are brittle to prompt variation, and
targeted activation edits correct some wrong inferences [@bortoletto2025brittle].
[Marr:A/I]

The lookback should be read narrowly (the qualification is note 19's). It is a genuine
role–filler binding with retrieval by reference, but it operates on
stories in which visibility is *stated* and belief-formation rules are *given*. The
behavioural failures on perturbed false-belief vignettes involve *inferring* perceptual
access from world knowledge (for example, that a transparent container can be seen into);
in the original study, on GPT-3.5, answers ignored the altered premise (preprint)
[@ullman2023large]. Reasoning-trained models are more robust to new modifications of this
kind than that GPT-3.5 model and than one model run with its reasoning switched off, but no
model fully solved the transparent-container and "in"-to-"on" transfer variants, and the
authors read the gains as robustness rather than a new theory-of-mind ability
[@dehaan2026evaluating]. [Marr:C/A] Linking inference: an input–output failure under a
premise-relevant change (C) is evidence that the procedure (A) does not compute perceptual
access. The mechanism and the failures are therefore compatible: binding and retrieval are
present, the inference that fixes what an agent can perceive is not shown, and whether
higher-order beliefs reuse the lookback recursively is untested (Chapter 07). [Marr:A]
Robustness appears when the structured state is supplied from outside: an explicit
decoding-time tracker of graph-structured belief states, including nested ones, gave large
zero-shot gains and was robust on out-of-distribution story structures
[@sclar2023minding] (Chapter 11). [Marr:C/A] Linking inference: the tracker's procedure (A)
is known by design, so the behavioural gains (C) can be credited to the structured state it
supplies.

**Abstract variables.** The strongest emergent-symbol finding concerns algebraic rule
induction. The task is to continue ABA or ABB sequences built from arbitrary tokens, a
paradigm first used to argue for rule learning over variables in seven-month-old infants
[@marcus1999rule]. (The infant looking-time effect itself has failed close and
multi-laboratory replications [@geambasu2023robustness; @visser2026manybabies] [Marr:C],
although an earlier meta-analysis had found a small overall effect, strongest with
meaningful, communicative stimuli such as speech [@rabagliati2019profile]; ManyBabies 3
found no moderation by procedure, so that profile does not restore the effect
[@visser2026manybabies] [corrected by verifier].
The available symbolic-camp response cites newborn neural sensitivity to repetition
structure [@gervain2008neonate] [Marr:I], but a neural response to repetition does not by
itself identify a variable-based rule rather than an identity detector at the algorithmic
level; no reply by the original authors to the multi-laboratory null was found; see
Chapter 05.) Yang et al. stated a three-stage mechanism as a hypothesis before reporting
any result. They drew its first stage from the relational cross-attention of the
Abstractor, an architecture proposed earlier by authors including two of theirs
[@altabaa2024abstractors], its second from induction heads [@olsson2022incontext] and its
binding assumption from binding IDs [@feng2024language]. In 13 open models (GPT-2,
Gemma-2, Qwen2.5, Llama-3.1) they found it [@yang2025emergent]:

- *symbol abstraction heads* map tokens to abstract variables on the basis of their
  relations;
- *symbolic induction heads* perform induction over those variables;
- *retrieval heads* output the token bound to the predicted variable.

The evidence combined causal mediation (patching contexts in which the same token occupies
different roles), attention and representational-similarity analyses, and ablations. The
mediation was designed from the hypothesis, to isolate the hypothesised heads at the
positions where each stage should act; which heads realise each stage was found
empirically, by thresholding head-level mediation scores with permutation tests. Rivals
within the same family of mechanisms were tested: symbolic induction heads and standard
induction heads were disjoint sets (prefix-matching and mediation scores correlated at
r = 0.11). In Llama-3.1 70B, the only model for which decoding was reported, linear
decoders read the abstract variable from head outputs with about 98% accuracy on token sets
disjoint from training. The mechanism was robust in Gemma-2, Qwen2.5 and Llama-3.1, equivocal in GPT-2
models (which also performed poorly), and present for analogies. The variables were not
perfectly abstract: head outputs carried some token-specific information alongside an
abstract subspace, and abstract-variable structure was weaker on error trials. The authors
leave open "the extent to which language models precisely implement symbolic processes, as
opposed to merely approximating these processes" [@yang2025emergent]. [Marr:A/I]
Follow-ups sharing an author report that networks trained from scratch on abstract sequence tasks develop the
same signatures, more strongly with greater data diversity, even in modified transformers
and multilayer perceptrons (preprint) [@li2026drives], and that vision–language models bind
features through a content-independent spatial indexing scheme [@assouel2025visual].
[Marr:A/I]
An earlier workshop paper from a different group, presented in January 2025 before Yang
et al.'s first preprint, reports an "abstraction head" in small transformers trained from
scratch on digit sequences that instantiate length-8 templates over three variables:
positions in later instantiations attend to "the corresponding next position in the first
instantiation" [@alsaeedi2025emergence]. [Marr:A/I] Most two- and three-layer runs
completed held-out templates, written in the training digits, almost perfectly (one
two-layer run reached at most 60%); one-layer models failed on the final token, though they
succeeded on a separate variable-matching measure [@alsaeedi2025emergence].
[Marr:C] The head was identified from
the attention maps of selected heads alone, with no ablation, patching, decoding or
statistical test; in a variant task some models succeeded without developing it;
and the authors limit the result to "very simplified experiments based on sequences of
numbers" in models of one to three layers [@alsaeedi2025emergence]. Linking inference:
where a component attends (I) is read as a template-matching step (A) without an
intervention to license the step, so the paper shows neither that the head is needed nor
what it encodes. Yang et al.'s later versions cite it as complementary work on smaller
models trained on synthetic tasks [@yang2025emergent].

**Role–filler structure as tensor products.** Tensor-product representations encode
structure as sums of role ⊗ filler bindings [@smolensky1990tensor]. Decomposition networks
showed that RNN autoencoder representations of sequences and trees are closely approximated
by such representations, whereas four sentence encoders trained on natural text were
largely approximated by a bag of words [@mccoy2019rnns]; role-learning networks discover
the role scheme automatically [@soulos2020discovering]. A 2026 preprint reports that
replacing a large language model's entire representation-generating process with a
closed-form symbolic structure left behaviour largely unchanged in arithmetic, logic, code
and language, and that targeted interventions on that structure changed behaviour as
predicted [@mccoy2026emergent]. [Marr:A/I]

**World states and arithmetic: the counter-cases.** A sequence model trained on legal
Othello moves acquired a board-state representation that interventions could edit to change
its predictions [@li2023emergent], linear once squares are coded as "mine/theirs"
[@nanda2023emergent]. [Marr:A/I] Metrics based on the Myhill–Nerode theorem (are sequences
leading to the same state treated alike, and those leading to different states
distinguished?) give a mixed verdict: models in navigation and logic puzzles have far less
coherent world models than standard diagnostics suggest, and in Othello the model trained
on synthetic games recovered the true world model while the model trained on championship
games did not [@vafa2024evaluating]. [Marr:C/A] Linking inference: the metrics are computed
from the model's outputs (C), and they test whether the state the model implicitly tracks
(A) matches the true automaton. Arithmetic in pretrained
models has received three conflicting descriptions: a helix-based "Clock" algorithm
verified with causal interventions (preprint) [@kantamneni2025language]; an unordered "bag
of heuristics" of sparse neurons, each keyed to a numerical input pattern
[@nikankin2025arithmetic]; and (non-peer-reviewed) parallel low-precision and exact
ones-digit pathways joined by lookup-table features reused in many non-arithmetic
contexts, while the model's own verbal account describes the school carry algorithm it
does not use [@lindsey2025biology]. [Marr:A/I]

Table 12.2 lists the principal mechanisms; the "principal limit" column is this chapter's
reading of the reported evidence.

| Mechanism | Symbolic property | Principal limit | Status |
|---|---|---|---|
| Modular-addition Fourier circuit [@nanda2023progress] | Exact discrete procedure | Algorithm varies with run [@zhong2023clock] | Replicated in some runs |
| Variable dereferencing [@wu2025transformers] | Addressable read/write memory | One synthetic task, trained from scratch | Single study |
| IOI circuit [@wang2023interpretability] | Role assignment by a circuit | Illusion shown on IOI (alongside a success case guided by the prior circuit analysis) [@makelov2024subspace]; non-linear maps align an IOI algorithm with randomly initialised Pythia models, though no alignment was found for them when training and test names were disjoint [@sutter2025nonlinear] | Replicated; reused |
| Binding IDs [@feng2024language] | Content-independent role–filler indices | Continuous; mixed schemes [@gurarieh2026mixing] | Replicated, refined |
| Lookbacks [@prakash2026language] | Pointer-like retrieval of beliefs | Stated visibility only; higher orders untested | Single study |
| Symbol abstraction heads [@yang2025emergent] | Filler-invariant variables (model specified in advance) | Token leakage; no IIA under DAS; non-symbolic rivals untested; one laboratory (an earlier independent report of a related head in small from-scratch models rests on attention maps only [@alsaeedi2025emergence]) | Single study |
| Tensor-product structure [@mccoy2019rnns] | Role–filler composition | Task-dependent; LLM extension a preprint | Replicated (role learning) |
| Othello board state [@li2023emergent] | Structured state variables | Coherence depends on training data [@vafa2024evaluating] | Replicated |
| Arithmetic [@nikankin2025arithmetic] | (counter-case) | Heuristic mixture, not one algorithm | Contested |

*Challenge and open problem.* For the strongest finding, symbol abstraction heads, no
replication outside the original laboratory and no IIA for the full three-stage
architecture under a DAS-style alignment with generalisation tests were found in the
sources reviewed; the evidence is patching-based mediation plus representational analyses.
The independent report of an "abstraction head" does not change this. It is earlier and
weaker, not a replication: small models trained from scratch, a different task (digit
templates rather than ABA/ABB with arbitrary tokens) and attention maps without causal
tests, with no test of the three-stage mechanism in pretrained models
[@alsaeedi2025emergence]. By its description, a head that attends from a later
instantiation to the corresponding next template position in the first resembles Yang
et al.'s symbolic induction heads more than
their symbol abstraction heads: the queries and keys of the former fitted an encoding of
position within the example better than one of the previous variable, whereas the latter
abstract over relations between tokens. Neither paper tests the correspondence (this
inference is the chapter's own, following note 12) [@alsaeedi2025emergence;
@yang2025emergent]. [Marr:A/I]
The high-level model was specified in advance, as the paper reports it, but informally (in
words and a schematic, without value sets or an alignment map, and with no preregistration
reported), and no non-symbolic rival (memorised token roles, positional heuristics, a
heuristic mixture) was specified or tested in the study [@yang2025emergent]. Section 12.9
asks which of these mechanisms pass explicit criteria.

## 12.7 Syntactic agreement and number units: candidate compiled circuits for grammar

**Thesis.** Subject–verb agreement is the best-studied case in which causal interventions
show that language models *use* hierarchical information rather than merely encode it. The
mechanisms found are candidates for compiled grammatical circuits: sparse, gated and partly
localisable. They are also construction-specific and capacity-limited, and in the sources
reviewed no recursive mechanism has been shown, one that keeps two or more nested
long-range dependencies apart. [Marr:A/I] The causal studies and the gap on nesting are
documented in note 20. The below-chance failure on nesting has an identified mechanism
behind it only for the LSTM. [Marr:A/I] For transformers it is a zero-shot result, confined
to some conditions, that a short prompt removed in a larger model on the stimuli tested;
on deeper centre-embeddings a preprint (not peer reviewed) finds it in most of 12 models,
with prompting bringing the best two to parity with humans, not beyond
[@zhang2026humanlike]. [Marr:C]

**The computational-level profile, briefly.** Chapter 10 reviews the behavioural record.
LSTMs tracked subject–verb agreement across intervening material when trained with explicit
number supervision, with errors rising sharply under a plain language-modelling objective
[@linzen2016assessing]; LSTM language models later tracked agreement in nonsensical
"colorless green" sentences in four languages [@gulordava2018colorless]. On BLiMP, GPT-2
scored 83.0% against a human 88.6%, with island effects hardest [@warstadt2020blimp].
[Marr:C] Recurrent neural network grammars, which build explicit syntactic structure, beat
matched LSTMs on negative polarity item licensing and filler–gap dependencies
[@wilcox2019structural]. [Marr:C/A] Linking inference: when an architecture that represents
trees outperforms one that does not on the same data, the tree representation is doing
work.

**Probing evidence and its limits.** A linear transformation of ELMo and BERT embeddings
makes squared distance approximate parse-tree distance [@hewitt2019structural], and
individual attention heads track specific syntactic relations [@manning2020emergent].
[Marr:A/I] The critiques of Section 12.1 apply with full force. On Jabberwocky sentences,
syntactically well formed but meaningless, two syntactic probes did worse in every setting;
for one probe, unlabelled attachment fell by 15.4 points on average, and although the
probes mostly still beat baselines, their lead shrank substantially (by 53% for BERT with
one probe) [@maudslay2021syntactic]. Models pretrained on shuffled word order did
surprisingly well on some parametric syntactic probes, though non-parametric minimal-pair
tests showed them markedly worse [@sinha2021masked]. [Marr:A/I] Probe success can arise
without word-order-sensitive syntax, so the evidential weight must rest on interventions.

**Causal evidence: number units, syntax units and mediation.** In a trained LSTM language
model, Lakretz et al. ablated units one at a time and then interpreted those whose ablation
mattered, so the mechanism was found by search, not specified in advance. Two long-range
"number units", one for singular and one for plural, were the only units whose ablation
brought agreement in incongruent conditions to around chance; ablating the singular unit,
for example, dropped accuracy from 87.2% to 54.2%. A separate "syntax unit" tracked the subject–verb dependency
and had outlier weights onto the number units' input and forget gates. Short-range units
encoded the most recent noun and were not syntax-sensitive [@lakretz2019emergence].
[Marr:A/I] Linking inference: if a single physical unit (I) is necessary for agreement
across intervening material, and another unit gates when that unit is written and kept,
then the network realises a small algorithm (A) of the form *store the subject's number when
the dependency opens; retain it while it is open; read it at the verb*. On this chapter's
reading it is the closest published analogue of a compiled grammatical circuit in a trained
network. Causal mediation analysis of transformer language models found two distinct
agreement mechanisms depending on the sentence's syntactic structure, and larger models did
not necessarily show stronger syntactic preferences [@finlayson2021causal]. Counterfactual
interventions (AlterRep) on BERT's representation of whether a word lies inside a relative
clause changed agreement predictions in the direction English grammar predicts
[@ravfogel2021counterfactual]. Distributed interchange interventions indicate that language
models converge on similar abstract analyses across English filler–gap constructions, with
additional factors (frequency, filler type, context) that standard theory does not predict
[@boguraev2025causal]. [Marr:A/I]

**Nested dependencies: the limit.** The sparse mechanism, once identified, carries a
prediction: a single pair of long-range number units can hold one open dependency at a
time, so it should fail when a second long-range dependency is embedded inside the first.
It does. LSTM language models scored below chance on the embedded long-range dependency,
where human participants stayed above chance, though only marginally (Italian materials);
elsewhere, human and model error patterns were remarkably similar
[@lakretz2021mechanisms]. [Marr:C] Transformer language models were
near-perfect on short embedded dependencies, significantly better than the earlier
recurrent-network and human results. When a three-word prepositional phrase lengthened the
embedded dependency, the causal GPT-2 models fell below chance on it in one incongruent
condition (a singular inner noun between plural nouns), and the masked RoBERTa models in
both incongruent conditions; every model stayed above chance on the main, longer
dependency, and the Italian transformers were set aside as under-trained
[@lakretz2022transformers]. [Marr:C] Linking inference: for the LSTM, the failure was
predicted from the unit-level mechanism, so the behavioural result (C) corroborates the
algorithmic account (A) of a single-slot store [Marr:C/A]. The transformer study ran no
ablation, probe or intervention, and its authors call the mechanisms of syntactic
processing in transformers "poorly understood" [@lakretz2022transformers]; causal mediation
analysis of GPT-2 covered agreement across object relative clauses only with short inner
dependencies [@finlayson2021causal]. No transformer mechanism that predicts the failure was reported in
the sources reviewed, so the transformer result is behavioural evidence only. No
causal-intervention study in the sources reviewed has found a recursive mechanism, one that
keeps two or more nested long-range dependencies separate, in any trained language model;
searches of the works citing these studies found none either (note 20), which is a search
result, not proof of absence. [Marr:A/I]

*Challenge: zero-shot versus prompted evaluation.* Lampinen notes that the human
participants of the 2021 study had instructions and substantial training while the models
were evaluated zero-shot, and re-tested the long-nested stimuli of the transformer study
with the same likelihood scoring. Evaluated zero-shot, Chinchilla (70B) was also worse than
chance in two difficult conditions, reproducing the original pattern in a larger model.
Each test sentence was then preceded by a prompt of grammatical example sentences whose
nouns, verbs and prepositions did not occur in the test items: one of three two-shot
prompts (two short nested sentences) or one of three eight-shot prompts (eight sentences
of varying length, mostly nested, some simple, at most two of the long type). With the
two-shot prompts it beat the human error rates in every condition (pooled over the three
prompts; with single prompts, in almost every condition); with the eight-shot prompts it
beat them in every condition with each prompt; and a 7B model also outperformed humans
with both prompt types. Under the eight-shot prompts a further plural prefix, a deeper
nesting not tested in humans, raised the model's error in the hardest condition to 0.39
but left it below the human error rate in the easier condition without the prefix. A
reanalysis of the human data (55 participants) found that on first encounter after
training humans were not clearly above chance on the hardest structures, and their
learning over repeated trials was only marginal. Lampinen lists the limits himself: humans
were tested in Italian and the models in English, humans flagged violations while models
chose a verb form, and whether such models could learn these structures from a human-like
amount of language experience "remains to be seen". The study is behavioural and reports
no mechanism [@lampinen2024can]. [Marr:C] *Response.* No reply by Lakretz and colleagues
was found. Critics of human-like grammatical competence in language models reply in
general terms that trying several prompts may help models answer correctly, but that it is
not clear such practice makes the comparison with humans fair [@dentella2025language].

*Later test (preprint, not peer reviewed).* A preprint whose authors include Lampinen took
his eight-shot prompt (one of his three) to new synthetic centre-embedded sentences of
total depth 1 to 10, 12 open-weight language models and 42 English-speaking online
participants who chose between two verb forms. Where the nouns' numbers varied at random,
humans were above chance at 56 of 65 positions (mean accuracy 0.67); zero-shot, most models
were below chance at most intermediate depths, especially beyond total depth three, and
the best reached 0.59. With the eight-shot prompt accuracy rose in all models but one, but
the drop at intermediate depths persisted, and the two best models (Llama 3 70B and
Gemma 3) were statistically indistinguishable from humans, with no significant gain over
them [@zhang2026humanlike]. [Marr:C] The authors describe Lampinen's result as models
outperforming humans on shallow, ecologically realistic centre-embedding and present
their own as a test at greater depths; they do not compare the two results directly.
The models, stimuli, human samples and tasks differ, so, on this chapter's inference,
prompted parity here does not contradict prompted superiority on the long-nested
stimuli. In the preprint's sentence-completion task, by contrast, proprietary
post-trained models outperformed humans at depths 2 to 4 and converged with them from
depth 5, a gap whose cause the authors leave open [@zhang2026humanlike]. [Marr:C] The study
examined no mechanism, and no reply to it was found. The below-chance transformer result
therefore holds for zero-shot evaluation of the models tested, not for transformers as
such; prompted superiority over humans in agreement judgements holds for the long-nested
stimuli and, on the preprint's evidence, was not found at greater depths, where
prompting gave parity.

The contrast with humans matters for Chapter 02. On this chapter's reading, above-chance
degradation with depth is what a recursive procedure under a performance limit should
produce, whereas below-chance performance is what a non-recursive mechanism that
systematically writes the wrong value should produce. [Marr:C/A] The contrast is
suggestive rather than decisive, and weaker for transformers than for the LSTM. The human
margin above chance was small and, on first encounter, in doubt; the human–model
comparisons did not match instructions or training (nor, for the transformers, language);
and for a larger transformer the below-chance profile disappeared under a short prompt
[@lakretz2021mechanisms; @lampinen2024can]. In a different paradigm, English sentences of
total depth 1 to 10 judged by forced choice, the human side of the contrast reappears:
online participants were above chance at 56 of 65 positions, while most models,
zero-shot, were below chance at most intermediate depths (on average at 23 of 65
positions), though under Lampinen's eight-shot prompt the best two models matched them
(preprint, not peer reviewed) [@zhang2026humanlike]. [Marr:C] Only for the LSTM does an
identified mechanism stand behind the below-chance profile.

**Why a candidate, and why only a candidate.** Two features make the LSTM mechanism a
strong candidate. Its causal evidence uses naturally occurring units, so the worry about
dormant pathways (Section 12.8) is smaller than for learned subspaces, where linear
alignment search can "find" an agreement feature through one direction that discriminates
the input and another that steers the output, a *parasite feature* [@sutter2026parasite].
And the mechanism made a prediction that was then confirmed: a single-slot store should
fail on nested long-range agreement, and it did [@lakretz2021mechanisms]. How it was found
qualifies it. The task it serves (a number feature carried across a dependency span) comes
from grammar, but its algorithmic model (two number units, a gating syntax unit, a single
slot) was read off the network after units were ablated one at a time
[@lakretz2019emergence]. Like the modular-addition circuit (Section 12.5), it was therefore
identified after the fact, not specified before the search; the nesting result tests a
prediction derived from it, which is not the same as prior specification. Two further
features limit it: it does not generalise across depth, and in transformer language models
different constructions are handled by different mechanisms [@finlayson2021causal], so no
single rule has been shown. [Marr:A/I] Section 12.9 scores it against explicit criteria.

*Two readings and the open problem.* Two readings remain open (note 20 states both):
these mechanisms are a bounded approximation to a symbolic grammar, as a performance
system would be, or a different, non-recursive solution that coincides with grammar on
common constructions. [Marr:A] The expressivity results of Section 12.4 leave open that a
transformer's serial budget, rather than its training, limits recursion in a single pass
[@merrill2024expressive]; but LSTMs, which take one serial step per word, fail in the same
below-chance way [@lakretz2021mechanisms], so the serial budget cannot be the whole
explanation. [Marr:C/A] Nor did the prompted transformer need added serial steps: its
gains came from two or eight in-context example sentences, with verb forms still scored by
likelihood in a single pass [@lampinen2024can], so at the depths tested the serial budget was not what kept
the zero-shot Chinchilla model below chance (this inference is the chapter's own).
[Marr:C/A] On the reading of below-chance performance given above, the LSTM profile, which
its identified mechanism predicts, tilts toward the second reading without settling the
question. For transformers the behavioural evidence no longer tilts clearly either way: the
below-chance profile is a zero-shot result that a short prompt removed in a larger model,
and the prompted success is itself behavioural and shows no recursive mechanism
[@lakretz2022transformers; @lampinen2024can]. At greater depths a preprint (not peer
reviewed) finds the zero-shot profile in most of 12 models and prompted parity with
humans, not superiority, again with no mechanism examined [@zhang2026humanlike]. [Marr:C]
Deciding requires interventions that look for separate, or recursively reused, components
for each of two nested dependencies (Open questions).

## 12.8 The limits of mechanistic evidence

**Thesis.** Every positive mechanistic claim is informative only relative to a stated
hypothesis class: the alignment map can do the explanatory work, interventions can recruit
pathways unused on natural inputs, several algorithms can fit equally well, and the real
mechanism may be a mixture or a shortcut that passes the standard tests. None of these
limits refutes causal abstraction; together they fix what an implementation claim must
include. [Marr:A/I]

**Triviality: the non-linear representation dilemma.** Sutter et al. proved that if
alignment maps are unconstrained, any network can be mapped to any algorithm with perfect
IIA, assuming countable inputs, input-injective and output-surjective layers, matchable
partial orders and a network that solves the task. Empirically, non-linear maps reached
over 80% IIA on *randomly initialised* multilayer perceptrons for hierarchical equality and
near-perfect IIA on randomly initialised Pythia models for IOI; patterns seen with linear
DAS disappeared with more powerful maps, and linear maps tracked task competence more
closely. The theorem is an existence proof, not a guarantee of learnability or
generalisation, as the authors note: when training and test used disjoint sets of names,
no alignment could be found for the randomly initialised Pythia model (410M parameters),
whereas the trained model still aligned, perfectly with non-linear maps and reasonably
well with linear ones [@sutter2025nonlinear]. [Marr:A/I] The
last result is the key to the response. Geiger, Harding and Icard read the dilemma as a
triviality argument stronger than Putnam's, one that survives Chalmers's causal and
counterfactual requirements. They accept a minimal notion of implementation and argue that
an implementation claim is *explanatory* only under further constraints on admissible maps,
motivated by goals such as prediction on unobserved inputs and under further learning
[@geiger2025causalb; @chalmers1996rock]; the JMLR theory already treats the choice of
translation as part of the hypothesis [@geiger2025causala]. The response concedes that
linearity, or some other constraint, is a substantive assumption, and linearity can fail
for real features. The smallest gated recurrent networks trained to repeat sequences
represent position by magnitude rather than direction ("onion" representations), while
larger ones have linear representations [@csordas2024recurrent], and some language-model
features are irreducibly multi-dimensional, such as circular codes for days and months
[@engels2025language]. [Marr:A/I] Format assumptions therefore cut both ways: failure to
find a linear alignment is weak evidence that a variable is absent, as success with an
unconstrained map is weak evidence that it is present.

**Illusions and parasites.** A subspace intervention can make a model behave as if a
feature had been changed by activating a dormant parallel pathway, through a direction
causally disconnected from outputs on natural inputs, as shown in a worked example, IOI and
factual recall [@makelov2024subspace]. The same authors add that this does not make
subspace patching intrinsically unfit for interpretability, and show a success case on IOI,
where prior manual circuit analysis guides the intervention. The DAS authors reply that the criterion
would also class intuitive, desirable explanations as illusions, and that the reported cases
are artefacts of training and evaluation choices (preprint) [@wu2024reply]. No agreed test
has resolved the dispute. Even with linear maps, DAS can find *parasite features*: one
direction discriminates the input and another steers the output, as demonstrated for
syntactic agreement and two-digit addition [@sutter2026parasite]. [Marr:A/I]

**Non-identifiability and multiplicity.** Exhaustive enumeration on Boolean functions and
small multilayer perceptrons found that several circuits replicate the behaviour, that a
circuit admits several interpretations, that several algorithms align with the network, and
that one algorithm aligns with different subspaces. This held whether the search began
from circuits ("where-then-what") or from algorithms ("what-then-where")
[@meloux2025everything]. This differs from the multiplicity of Section 12.5, where
different *networks* learned different algorithms [@zhong2023clock] and independent
analyses of one group-composition problem disagreed [@stander2024grokking]. [Marr:A/I]
Multiplicity across networks is the familiar point, which the classical view accepts, that
one computational-level function has many algorithmic realisations [@liu2023transformers].
Non-identifiability within one network is a different problem: the implementation
underdetermines which algorithm is ascribed to it. Both mean that a single successful
alignment does not show that *the* algorithm has been found. The identifiability authors suggest that predictive and manipulability standards
may suffice for some purposes, with multi-criterion frameworks for stronger claims
[@meloux2025everything; @vilas2024position].

**Shortcuts that pass the tests.** For the ABA/ABB task, training data in which tokens keep
fixed roles cannot distinguish reading the role from the pattern from memorising each
token's role. A 6-layer transformer trained from scratch switched to the memorised-role
solution while standard interventions on the variable still succeeded; with the same
amount of training, 12-layer transformers mostly kept reading the pattern, and pretrained
Gemma 2 and Llama 3.1 kept reading it after fine-tuning with fixed roles (preprint)
[@zhang2026emergent]. [Marr:A/I] Interventional success on an abstract variable
is thus compatible with a non-abstract mechanism unless the design separates the two.

**Simplification, metric fragility and intractability.** Simplified proxies of
transformers (SVD projections, clusters) matched the model in distribution but diverged on
systematic-generalisation tests, sometimes generalising worse and sometimes better
[@friedman2024interpretability]. Activation-patching results change with the corruption
method and metric [@zhang2024best]; circuit faithfulness scores are highly sensitive to
minor ablation choices [@miller2024transformer]; causal-tracing localisation does not
predict where editing works best [@hase2023localization]; and many circuit-discovery
queries are NP-hard and inapproximable, though more modest ones are tractable
[@adolfi2025computational]. [Marr:A/I]

**Mixtures and incoherence.** Addition in pretrained models receives "one algorithm",
"heuristic bag" and "mixed pathways" descriptions (Section 12.6), binding mixes three
schemes [@gurarieh2026mixing], world-model coherence depends on training data
[@vafa2024evaluating], and grokked composition fails out of distribution
[@wang2024grokking]. These results support the claim of Chapter 09 that local symbol-like
mechanisms do not amount to truth-preserving inference over a structured world model.
[Marr:A/I]

Table 12.3 collects the limits and the safeguards each motivates.

| Limit | What it threatens | Safeguard | Key sources |
|---|---|---|---|
| Non-linear representation dilemma | Claims with unconstrained maps | Constrained map class; random-network and disjoint-filler controls | [@sutter2025nonlinear; @geiger2025causalb] |
| Illusions; parasite features | Subspace-intervention claims | On-manifold checks | [@makelov2024subspace; @wu2024reply; @sutter2026parasite] |
| Non-identifiability | Uniqueness of the found algorithm | Pre-specified rival models; multiple criteria | [@meloux2025everything; @vilas2024position] |
| Different algorithms across runs | Generality of a finding | Seed and model sweeps | [@zhong2023clock; @stander2024grokking] |
| Shortcuts that pass interventions | Abstract-variable claims | Training designs that vary token roles | [@zhang2026emergent; @liu2023transformers] |
| Format assumptions (non-linear, multi-dimensional) | Negative findings | Test several map classes and report all | [@csordas2024recurrent; @engels2025language] |
| Metric fragility; simplification illusions | Faithfulness scores; proxies | Agreed benchmarks; out-of-distribution tests | [@zhang2024best; @miller2024transformer; @friedman2024interpretability; @mueller2025mib] |
| Intractability | Exhaustive discovery | Hypothesis-driven, modest queries | [@adolfi2025computational] |

*Open problem.* No published principle yet bounds the complexity of alignment maps so that
random networks never reach high IIA while trained networks that solve the task do. A
description-length penalty on the map is a natural candidate; whether it works is a question
a theorem or a systematic sweep could settle.

## 12.9 Criteria: when continuous hardware demonstrably compiles a discrete symbolic circuit

**Thesis.** "Compiles" can be given a definite sense by analogy with Tracr. A discrete
symbolic program is compiled into a network when each of its variables is realised in a
determinate component (a set of units, or a subspace at a given position and layer), each
of its operations is realised by determinate components (heads, feed-forward blocks), and
interventions on those components have exactly the effects the program predicts. In
causal-abstraction terms, the program is a constructive or distributed abstraction of the
network under a stated alignment [@beckers2019abstracting; @geiger2025causala].
"Demonstrably" means that the evidence also excludes the trivialising alternatives of
Section 12.8. The criteria are this chapter's synthesis, each tied to motivating sources; no
source states them jointly. [Marr:A/I]

*Criteria that make the high-level model symbolic and the claim testable.*

- **K1. Prior, discrete, symbolic high-level model.** The program (variables, value sets,
  operations) is specified before the search, together with rivals: alternative algorithms,
  heuristic mixtures and shortcuts. To count as *symbolic*, its operations must be defined
  over variables and apply to any value in their domain, and where structure is claimed it
  must bind fillers to roles: the charter's algebraic rule governance and the LoT
  properties [@geiger2025causala; @meloux2025everything; @quiltydunn2023best].
- **K2. A constrained, reported alignment class, with controls.** The map class (identity,
  linear, or a class of bounded and independently justified complexity) is stated, and the
  same procedure fails on a randomly initialised network and on control tasks
  [@sutter2025nonlinear; @hewitt2019designing; @arora2024causalgym].
- **K3. Interventional faithfulness.** High IIA under interchange interventions on each
  aligned variable singly and jointly, and on intermediate variables (recursive and
  distributed interchange), not just behavioural or probe accuracy
  [@geiger2025causala; @geiger2022inducing; @belinkov2022probing].

*Criteria that exclude the trivialising alternatives.*

- **K4. Generalisation of the alignment.** An alignment fitted on one set of fillers
  transfers to disjoint fillers, lengths and distributions, on splits that are *fair* in
  that the training data suffice to support the required generalisation
  [@geiger2019posing]: the mechanistic counterpart of Marcus's test outside the training
  space (Chapter 09), and what separated trained from random networks in the dilemma
  [@marcus2001algebraic; @sutter2025nonlinear; @yang2025emergent;
  @friedman2024interpretability].
- **K5. On-manifold use.** The aligned component carries the variable on natural inputs,
  and intervention effects do not route through dormant or parasite pathways
  [@makelov2024subspace; @sutter2026parasite].
- **K6. Exclusion of mixtures and shortcuts.** One program, or an explicitly stated
  switching combination, accounts for all inputs in the domain, and training designs
  separate reading roles from relations from memorising them [@nikankin2025arithmetic;
  @gurarieh2026mixing; @pislar2025combining; @zhang2026emergent].

*Criteria specific to discreteness and recursion.*

- **K7. Categorical causal role of values.** Moving the aligned representation from the
  region of one value to that of another changes the output categorically, and the
  approximation error due to graded structure (binding IDs whose distance tracks
  discriminability, positional indices that become noisy in middle positions) is measured
  as the departure from an exact discrete abstraction [@feng2024language;
  @gurarieh2026mixing; @beckers2019approximate]. The criterion does not require discrete
  hardware; it requires that behaviour depend on the variable's value class, not on graded
  distances within it.
- **K8. Recursion where recursion is claimed.** The alignment holds at depth two or more,
  with separate components for each embedded instance or one component reused under
  recursive interchange interventions. Failure with depth is *capacity-shaped* (graceful
  and above chance, as trained human performance on nested agreement was, if narrowly;
  and improved by added resources such as serial steps), not *item-shaped* or below
  chance, and any comparison with human performance is made under matched conditions
  (instructions, training or examples, language, response type), since an unmatched
  comparison can reverse the verdict [@geiger2025causala; @lakretz2021mechanisms;
  @lakretz2022transformers; @lampinen2024can; @merrill2024expressive]. Note 19 uses
  the same capacity-versus-item distinction to separate structured inference from
  retrieval in mentalising.

*Criteria that make the evidence demonstrative.*

- **K9. Convergence and robustness.** Weights, activations, ablations and interventions
  agree; the finding holds across seeds and models or the variation is explained; in the
  limit, a compact proof of behaviour follows from the mechanism [@nanda2023progress;
  @gross2024compact; @zhong2023clock; @stander2024grokking].
- **K10. Calibration on compiled ground truth.** The discovery pipeline recovers the known
  program of a compiled model, ideally after compression or fine-tuning
  [@lindner2023tracr; @shi2024hypothesis; @jonas2017could].

**How the criteria fix the Marr relation.** K2 is where the relation between the
algorithmic and implementational levels is fixed. Causal abstraction makes that relation a
family indexed by the map class, and the dilemma shows the index cannot be dropped
[@sutter2025nonlinear]. Geiger, Harding and Icard propose that admissible maps are those
that support prediction on unobserved inputs and under further learning, which makes K4 the
principled way to choose the index [@geiger2025causalb]. [Marr:A/I] Linking inference: a map
class earns its place when the abstraction it licenses predicts behaviour on inputs not used
to fit it, so the choice of index is disciplined by the same out-of-distribution standard
the symbolic camp applies to behaviour.

**Applying the criteria.** On the reported evidence, compiled models satisfy the criteria by
construction within their compiled domain and are the reference for K10. The
modular-addition circuit was reverse-engineered rather than specified in advance, so it
meets K1 only after the fact; Fourier-space ablations give a form of K3, and weights,
activations and ablations converge within a run, but K9 fails across runs, where the
variation is documented rather than explained [@zhong2023clock]. Symbol abstraction heads
come with an explicit discrete model which, unlike the modular-addition circuit's, was
specified before the search, as the paper reports it: a three-stage hypothesis drawn from
the Abstractor, induction heads and binding IDs, with mediation designed to isolate the
hypothesised heads [@yang2025emergent; @altabaa2024abstractors]. It therefore meets the
prior and symbolic clauses of K1, with two limits: "prior" means prior in design and
report, since no preregistration is reported, and the model is stated in words and a
schematic rather than as a causal model with value sets and an alignment map. The rivals
clause of K1 is met only within the same family of mechanisms (symbolic induction heads
were separated from standard induction heads) and stays open for non-symbolic shortcuts,
which the study did not specify. The heads partly meet K4 (disjoint-token decoding in one
model); K2 with random controls, K3 as IIA under DAS and K5 were not found reported; and K6
is open: standard interventions cannot by themselves exclude memorised roles, although in
a later preprint pretrained Gemma 2 and Llama 3.1 kept reading the pattern under
fixed-role fine-tuning [@zhang2026emergent]. Binding IDs meet K1 and, through swap
interventions, a form of K3, but fall short of K6 and K7. The LSTM agreement mechanism was
identified post hoc by single-unit ablation [@lakretz2019emergence], so, like the
modular-addition circuit, it meets K1 only after the fact; Lakretz et al. then used it to
predict, and confirmed, failure on nested long-range agreement [@lakretz2021mechanisms],
which is a prediction test, not prior specification. It meets a form of K3 (necessity
shown by unit ablation) and plausibly K5, and fails K8. In transformer language models
agreement is split across construction-specific mechanisms [@finlayson2021causal], against
the single-program clause of K6, and K8 is not shown. [Marr:A/I] Zero-shot, the
transformers tested fell below chance on the lengthened embedded dependency in one or both
incongruent conditions while staying above chance on the main one; a larger model given
two-shot or eight-shot prompts had lower error than the humans in every tested condition,
and under the eight-shot prompts its error rose at a deeper nesting yet stayed below the
human rate in an easier condition [@lakretz2022transformers; @lampinen2024can]. [Marr:C]
On synthetic centre-embeddings of total depth 1 to 10, a preprint (not peer reviewed)
found most of 12 models below chance at intermediate depths zero-shot, and with
Lampinen's eight-shot prompt the best two at parity with humans, not beyond
[@zhang2026humanlike]. [Marr:C] No mechanism behind any of these profiles was examined.
[Marr:A/I] The verdict: continuous hardware
*can* compile a discrete symbolic circuit, as compiled models show; trained networks have
been shown to satisfy subsets of the criteria; no mechanism in a pretrained language model
has been shown to satisfy all ten.

## 12.10 What positive findings mean for the symbolic camp

**Thesis.** Positive mechanistic findings support three readings. The *vindication*
reading concerns the algorithmic level: networks reach abstract reasoning only by building
variables, binding and indirection, so symbol processing of some form is necessary. The
*challenge* reading concerns origins: such mechanisms emerge from training without being
built in, which weakens strong nativist claims. The *deflationary* reading holds that what
emerges is approximate, mixed and brittle: neither a full symbolic system nor evidence
against the need for one. The first two answer different questions and are compatible.
[Marr:A/I]

Yang et al. state the first two readings themselves: their emergent architecture is at
odds with claims that networks need innately configured symbol-processing mechanisms, yet
can be read as vindicating the claim that symbol processing of some form is necessary for
human-like reasoning [@yang2025emergent]. [Marr:A/I]

**The vindication reading.** On the classical view, a network that learns to implement
variables, binding and rules has become a symbolic system at the algorithmic level, the
case Fodor and Pylyshyn and Marcus anticipated (Section 12.1). The trained networks that
solve abstract-rule and binding tasks do so with mechanisms that have the functional signature of variables:
filler-invariant representations [@yang2025emergent], content-independent indices
[@feng2024language] and pointer-like retrieval [@prakash2026language]. In variable
dereferencing, systematic performance arrives when a shallow heuristic phase gives way to
an addressable-memory mechanism [@wu2025transformers]. Where such mechanisms are missing or
partial, networks fail where the symbolic camp predicts: below chance on nested agreement
in LSTMs and, evaluated zero-shot and in some conditions, in transformers
[@lakretz2021mechanisms; @lakretz2022transformers] (though a two-shot or eight-shot prompt
lets a larger transformer beat the human error rates on those stimuli [@lampinen2024can],
and at greater depths a preprint, not peer reviewed, finds zero-shot failure in most of 12
models and prompted parity with humans, not superiority [@zhang2026humanlike]), without
coherent world models in
navigation, logic puzzles and championship-trained Othello (though the synthetic-data
Othello model recovered the true one) [@vafa2024evaluating], and with heuristic arithmetic
[@nikankin2025arithmetic]. [Marr:C/A] Linking inference: where the mechanism (A) is known
to be absent or partial, as for the LSTM's single-slot store, the behavioural failure (C) it
predicts is observed; the transformer nesting failure has no identified mechanism behind it
and is behavioural evidence only.

**The challenge reading.** Networks without built-in symbols learned equality, ABA-type
sequential equality from positive examples only, and hierarchical equality zero-shot, which
the authors take to show that essential aspects of symbolic reasoning can emerge from
non-symbolic learning [@geiger2023relational]. [Marr:C/A] Linking inference: success
outside the training distribution (C) is read as evidence that the networks' procedure (A)
computes the relation without built-in symbols. Pruning results are read as obviating the
need for specialised symbolic mechanisms [@lepori2023break]. Pavlick argues that such
internal evidence undermines the objection that language models lack symbolic structure,
and that whether they can model adult human language understanding is first an empirical
question [@pavlick2023symbols]. [Marr:A/I] The premise that nothing symbolic was built in
is weaker than it looks (this inference is the chapter's own). The built-in features Yang
et al. themselves list (discrete token slots, key–query similarity, and indirection through
keys separate from retrieved values) [@yang2025emergent] resemble the addressable
read/write memory classical theorists require [@gallistel2009memory] (Chapter 08).
[Marr:A] The strongest counter to this reply is the from-scratch result, in which symbolic
signatures appear even in multilayer perceptrons and grow with data diversity; it is still
a preprint [@li2026drives]. [Marr:A/I] An earlier, independent workshop paper reports an
"abstraction head", which its authors read as template matching, emerging in two- and
three-layer transformers trained from scratch on digit templates, identified from
attention maps only [@alsaeedi2025emergence]. [Marr:A/I] It is weak convergent evidence
that attention heads of this kind can emerge in small transformers trained on abstract
patterns; it does not show that the head is needed or what it encodes
[@alsaeedi2025emergence]. [Marr:A/I] It does not bear on whether pretrained models
implement filler-invariant variables, and it leaves the reply above untouched, since its
models are transformers with the same built-in token slots and key–query indirection
(this inference is the chapter's own). [Marr:A] No peer-reviewed reply from the nativist
side addressing symbol abstraction heads, binding IDs or the abstraction-head report was
found; the classical positions above are inferred from earlier texts.

**The deflationary reading.** What emerges is approximate, mixed and brittle. Abstract
variables carry token-specific information and weaken on error trials [@yang2025emergent];
binding mixes three schemes [@gurarieh2026mixing]; memorised-role shortcuts pass standard
interventions (preprint) [@zhang2026emergent]; and arithmetic and world models receive the
mixed verdicts of Sections 12.6 and 12.8. A philosophical synthesis of mechanistic findings
argues that they make the picture of language models as mere imitators "increasingly
untenable", but only once the findings are integrated within a theoretical account of
understanding [corrected by verifier], yet finds that
the internal organisations they reveal diverge from human cognition in their "parallel
exploitation of heterogeneous mechanisms" [@beckmann2025mechanistic]. [Marr:A/I] On this
reading the mechanisms are neither a full symbolic system nor evidence against the need for
one.

**Why the readings do not conflict.** The vindication reading asks whether a symbolic
algorithm is needed and present; the challenge reading asks whether it must be built in.
Evidence can support the first and the second at once. [Marr:A] Chapter 13 keeps the two
theses apart in the debate over nativism and bootstrapping. The nativist side cannot lean on the original
infant paradigm alone, since its behavioural effect is contested
[@geambasu2023robustness; @visser2026manybabies] (Chapter 05). [Marr:C]

**The systematicity objection, now testable.** Smolensky held that symbolic descriptions
are approximate higher-level descriptions of subsymbolic processing [@smolensky1988proper],
and proposed tensor-product binding for distributed role–filler structure
[@smolensky1990tensor]. Fodor and McLaughlin replied that tensor-product constituents are
not tokened when the vector is, so they cannot be causally efficacious as systematicity
requires, and that an architecture which merely *permits* systematicity, without making it
nomologically necessary, does not explain it [@fodor1990connectionism]. The
neurocompositional programme holds that compositionality and continuity can be realised
together [@smolensky2022neurocompositional], and approximate abstraction
[@beckers2019approximate; @geiger2025causala] gives formal content to Smolensky's
"approximate higher-level description". [Marr:A/I] Mechanistic evidence bears on both halves
of the reply. On causal efficacy: if interchange interventions on a role or filler subspace
change behaviour exactly as the symbolic model predicts, the constituent is causally
efficacious in the interventionist sense, whether or not it is tokened as a separate
physical part; whether that sense meets the classical requirement is open. On nomological
necessity the evidence cuts the other way. Clock in one run and Pizza in another
[@zhong2023clock], symbol abstraction robust in some model families and equivocal in GPT-2
[@yang2025emergent], and memorised-role shortcuts under fixed-role training
[@zhang2026emergent] show that the architecture permits these mechanisms without
guaranteeing them. By Fodor and McLaughlin's standard, then, the architecture alone does
not yet explain the resulting systematic behaviour; the dependence on data diversity
[@li2026drives] places the explanation in architecture and training regime together.
[Marr:A] This inference is the chapter's own.

**Scoring against the LoT properties.** The LoT revival lists six properties that recur
across cognitive science and that, its authors say, help specify the cluster of features a
deep-network implementation of a LoT should aim for; they allow that the mind may contain
several formats [@quiltydunn2023best]. Table 12.4 is this chapter's assessment of the
reported mechanistic evidence against them.

| LoT property | Mechanistic evidence | Assessment |
|---|---|---|
| Discrete constituents | Binding IDs; abstract variables; number units [@feng2024language; @yang2025emergent; @lakretz2019emergence] | Discrete-like in causal role; continuous in format |
| Role–filler independence | Binding IDs, lookbacks, tensor-product structure [@feng2024language; @prakash2026language; @mccoy2019rnns] | Supported, with mixtures at scale [@gurarieh2026mixing] |
| Predicate–argument structure | IOI roles; entity–attribute binding [@wang2023interpretability; @feng2024language] | Partial, task-specific |
| Logical operators | Monotonicity and negation in fine-tuned encoders [@geiger2020neural; @geiger2021causal] | Weak; not shown in modern pretrained models |
| Inferential promiscuity | Circuit reuse; function-vector composition [@merullo2024circuit; @todd2024function] | Little direct evidence |
| Abstract content | Disjoint-token decoding with token leakage [@yang2025emergent] | Partial |

**Which level do activations belong to?** If activations are implementation
[@geiger2025causala], "binding IDs form a continuous subspace" [@feng2024language] is a fact
about how a discrete variable is realised. If activation geometry is representational format
[@davies2024cognitive; @engels2025language] (the first a preprint), the same finding is
evidence for a graded format at the algorithmic level, bearing on the analog-versus-discrete debate of Chapter 13.
[Marr:A/I] Criterion K7 decides between them: if behaviour depends only on value class, the
continuous subspace is implementation; if it depends on graded distance, the format is
graded. The reported evidence on binding leans toward the second, since discernibility
tracks distance in the binding subspace [@feng2024language] and positional indices become
noisy in middle positions [@gurarieh2026mixing]. Measuring the departure from an exact
discrete abstraction [@beckers2019approximate] would show whether this is a graded format
or noise around discrete values. [Marr:A/I]

*Open problem.* None of the three readings has been tested on a mechanism that meets the
criteria of Section 12.9. Until one is, the vindication reading rests on partial
abstractions, the challenge reading partly on preprints and on attention maps without
causal tests, and the deflationary reading on
documented failures that a better-trained or differently evaluated network might not show,
as a prompted larger transformer already does not on the long-nested agreement stimuli
[@lampinen2024can]; at greater depths, though, a preprint (not peer reviewed) finds the
zero-shot failure in most of 12 models and only parity with humans under Lampinen's
eight-shot prompt [@zhang2026humanlike].

## Summary

- [Marr:A/I] Causal abstraction gives a precise, testable sense to "network N implements
  algorithm H" (agreement on the effects of specified interventions under maps between
  states and interventions), and so formalises Marr's algorithmic–implementational relation
  as a family of relations indexed by the class of admissible alignment maps.
- [Marr:A/I] Compiled programs (RASP, Tracr, PSL) prove that transformer hardware can
  implement discrete variables, production rules and variable binding exactly; Transformer
  Programs and interchange-intervention training show that constrained or supervised
  training can yield such structure. Compilation is a computability result, not evidence
  that standard training finds such solutions.
- [Marr:A/I] Trained networks contain mechanisms with the functional signature of symbols
  (exact algorithms in small networks, addressable-memory dereferencing, binding IDs,
  pointer-like lookbacks, filler-invariant abstract variables), but these are approximate,
  mixed with other pathways and dependent on seed, model and training data.
- [Marr:A/I] Causal interventions show that language models use hierarchical information
  for agreement through sparse, gated, construction-specific mechanisms; the LSTM
  mechanism was identified post hoc, by single-unit ablation, but correctly predicted its
  own failure on nested agreement. [Marr:C] Evaluated zero-shot, LSTM and transformer
  language models fall below chance on nested long-range dependencies (transformers in one
  or both incongruent conditions of the embedded dependency, while above chance on the
  main one), where trained humans stayed narrowly above chance; with two-shot or
  eight-shot prompts a larger transformer beat the human error rates on those stimuli, and
  a reanalysis finds first-encounter human performance on the hardest structures not
  clearly above chance; on synthetic centre-embeddings of total depth 1 to 10 a preprint
  (not peer reviewed) finds most of 12 models below chance at intermediate depths
  zero-shot and, with Lampinen's eight-shot prompt, the best two at parity with humans,
  not beyond. [Marr:A/I] Only
  the LSTM failure has an identified mechanism behind it, and in the sources reviewed no
  recursive mechanism has been shown in any trained language model.
- [Marr:A/I] The non-linear representation dilemma, interpretability illusions, parasite
  features, non-identifiability and role-memorising shortcuts make implementation claims
  informative only relative to a stated map class, with controls and generalisation tests.
- [Marr:A/I] Ten criteria (K1–K10) jointly license the claim that continuous hardware
  demonstrably compiles a discrete symbolic circuit; compiled models meet them by
  construction, and no mechanism in a pretrained language model has been shown to meet all.
- [Marr:A/I] Whether a continuous activation subspace implements a discrete variable or is
  a graded algorithmic-level format is settled by criterion K7 (dependence on value class
  versus graded distance), not by convention; the reported evidence on binding leans
  toward a graded format.
- [Marr:A] Positive findings support a vindication reading (symbolic machinery is needed and
  present) and a challenge reading (it can be acquired rather than innate), which answer
  different questions and are compatible; a deflationary reading follows from the
  documented approximations and failures.

## Open questions

- **Generalisation of published alignments.** For IOI, binding IDs and symbol abstraction
  heads, does a linearly aligned high-level model with high IIA on training fillers keep
  high IIA on disjoint fillers, lengths and compositions? A pre-registered test across these
  mechanisms would show how many meet K4.
- **A principled bound on alignment maps.** A split with disjoint training and test names
  separated a randomly initialised from a trained Pythia model in one experiment
  [@sutter2025nonlinear]. Is there, beyond such generalisation tests, a complexity bound
  on alignment maps, such as a description-length penalty, under which randomly
  initialised networks never reach high IIA but trained networks that solve the task do?
  A theorem or a systematic sweep over map classes would decide it.
- **Independent replication of symbol abstraction heads.** Do these heads appear in models
  trained by other groups and for other rule types (AAB, ABC), and do they pass DAS-style
  IIA with random-network controls, on-manifold checks against parasite pathways, and
  tests against non-symbolic rivals (memorised roles, positional heuristics) specified in
  advance alongside the three-stage model? The one independent report found, of a related
  "abstraction head" in small transformers trained from scratch on digit templates, rests
  on attention maps alone [@alsaeedi2025emergence]; whether that head is needed, what it
  encodes and which of the three stages, if any, it corresponds to are untested.
- **Roles versus relations.** When training data hold token roles fixed, which conditions
  make models read roles from relations rather than memorise them, and can an
  interventional test separate the two without a behavioural out-of-distribution test
  (the shortcut preprint's design supplies the setup)?
- **Nested agreement, serial budget and prompting.** Can causal intervention find, in any
  trained language model, a mechanism that keeps two nested long-range agreement
  dependencies separate, with both predicted above chance and ablation of separate
  components (or recursive interchange on a reused one) breaking each selectively? Does
  allowing intermediate generated steps turn below-chance failure into capacity-shaped
  degradation? When a two-shot or eight-shot prompt lets a larger transformer beat the
  human error rates on the long-nested stimuli [@lampinen2024can], or brings models to
  parity with humans at greater depths (preprint, not peer reviewed)
  [@zhang2026humanlike], does interchange intervention find separate or reused components
  for the two dependencies, or a non-recursive mechanism? A human–model comparison matched
  for instructions, training, language and response type would show whether a human
  advantage survives.
- **Value class or graded distance.** For binding IDs and abstract-variable subspaces, does
  moving the aligned representation along the subspace switch the retrieved filler
  categorically, or produce confusion graded by distance? Measuring the departure from an
  exact discrete abstraction under such interventions would decide whether these are
  discrete variables in continuous hardware or a graded format (criterion K7).
- **Logical operators and promiscuity.** Do interchange interventions on natural-logic
  tasks (negation, quantification) in modern pretrained models find aligned variables that
  meet K4–K6, and does the same aligned operator serve inferences across unrelated tasks?
- **Higher-order beliefs.** Does the lookback mechanism, or another, implement second- and
  third-order beliefs, so that interventions on a first-order belief ID change higher-order
  answers as a recursive pointer model predicts?
- **A common standard for minds and machines.** Can causal abstraction be applied with the
  same criteria to neural recordings from animals and networks performing a matched
  abstract-rule task? A paired study would test whether the A-to-I standard transfers
  across substrates.

## Relation to the semantics and harness (non-evidential)

This section relates the chapter's evidence to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006) and adds no empirical claims or keys. CFS "does
not prove that any human, machine, institution or lineage belongs to the classes defined"
(Part 0, "What this document does not claim"), so findings cannot prove or refute its
definitions. Marr tags describe the evidence; the part–whole grain index ℓ is not a Marr
level. Spec n and Audit n are in `semantics/spec/` and `semantics/audit/`.

### Bearing on the Claude Fable Semantics

1. **Part V, "Fidelity at a standard"; Part XIV, "Declared inputs".** Draws on §12.2:
   exactness relative to intervention sets [@rubenstein2017causal]; IIA, a share with no
   justified threshold [@geiger2025causala] [Marr:A/I]. *Analogy.* CFS fidelity is
   likewise contract-relative; a graded claim's standard (w, 𝒦, ε) is a declared input
   CFS does not supply, so the threshold problem stays open.
2. **Part IV, "Representation is derived".** Draws on the non-linear representation
   dilemma and its reply (§12.8) [@sutter2025nonlinear; @geiger2025causalb] [Marr:A/I].
   *Shows an assumption is non-trivial.* The dilemma makes the admissible map class the
   hard part of "N implements H". In CFS it falls between Org_ℓ(o), "supplied by the
   physical module, not by the semantics", and the transport's maps, which CFS does not
   bound (Tensions). (R) also needs production and directed provenance, so a fitted
   alignment is at best the auditor's declared transport, which "does not make an
   occurrence represent anything" (Audit 01, M2).
3. **Part XVI, Derivations 2 and 9.** Draws on shortcuts (§12.1) [@liu2023transformers],
   Clock and Pizza (§12.5) [@zhong2023clock], non-identifiability (§12.8)
   [@meloux2025everything] and a verbal account of an unused carry algorithm (§12.6;
   non-peer-reviewed) [@lindsey2025biology] [Marr:A/I]. *Test cases, idealised as exact.*
   Derivation 9 covers one function by different routes and "attribution from emitted
   text"; Derivation 2 calls candidates a contract cannot separate "the same answers, by
   different parts", and a claim that they "really" differ must supply a separating
   change.
4. **Part XVI, Derivation 3.** Draws on fixed-role shortcuts (§12.8; preprint)
   [@zhang2026emergent] [Marr:A/I]. *Conditional test case.* If training counts as
   selection (Part IV, "Provenance"; CFS does not classify gradient training), fixed-role
   data admit two survivors differing where roles change. Which survived varied with depth
   and pretraining, as "a population restriction ... may already fix a value" allows.
5. **Part XIII, "Recursive capacity".** Draws on lookbacks (§12.6) [@prakash2026language]
   and K8 (§12.9) [@lakretz2021mechanisms] [Marr:A/I]. *Analogy only.* A format with
   agent, attitude and content places "gives breadth", and depth "only if that place
   accepts the format's own outputs". Lookbacks show first-order breadth, depth untested;
   (RC) concerns scrutinised targets, not syntactic embedding.

### Bearing on the harness

6. **`ThetaInterface` (spec 02 §2.7.1; `src/fable_harness/ir/primitives.py`, M1); Gap 4
   deferral (spec 00 §1.3).** Draws on Table 12.3 and §12.9 [Marr:A/I]. *Motivates.*
   The solver "never infers" Org_ℓ,β(o) "from neural weights", and DAS probing awaits
   Slice 2; the limits support that deferral (uncited there).
7. **`GradedStandardFS`, `evaluate_fs_standard` (`ir/verdicts.py`, M1); per-class (FS) in
   spec 02 §3.3 (Tool 8) and spec 03 §6.2 (M3–M4, pending).** Draws on metric fragility
   (§12.8) [@zhang2024best; @miller2024transformer] [Marr:A/I] and condition-specific
   below-chance agreement (§12.7) [@lakretz2022transformers] [Marr:C]. *Motivates;
   constrains.* Declaring the standard (metric) and the contract (corruption and ablation
   edits) exposes the fragility without removing it; per-class error exposes failures a
   pooled score hides. M2's `check_account` (`kernel/f2_a_nc_nv.py`) checks exact
   fidelity only.
8. **`ScopeAndNormalLedger`, `classify_ledger_transition` (`ir/primitives.py`, M1).**
   Draws on the illusion dispute (§12.8) [@makelov2024subspace; @wu2024reply] [Marr:A/I].
   *Test case; constrains.* "Restricting a claim to normal conditions fixed in
   advance is not a narrowing after failure" (Part III, "Scope, and a question that can be
   wrong"). Adopting K5's natural-input restriction only after an illusion appears is a
   new index; the guard misses this when the failing pair is swapped, or an exclusion
   added, under one contract id (Audit 05, L5-03; a spec gap too).
9. **`verify_f1_portfolio` (`kernel/f1_portfolio.py`, M2); witness suites (spec 03 §8; W6
   pending).** Draws on K3 (§12.9) [@geiger2025causala], intractable discovery (§12.8)
   [@adolfi2025computational] and Tracr calibration (§12.4) [@lindner2023tracr;
   @shi2024hypothesis] [Marr:A/I]. *Analogy.* (F1) over every grouping parallels joint
   interchange. Deciding (F1) is Π₂ᴾ-complete per candidate CFS-S12; as with discovery,
   cost must be bounded (cluster factorization; caps, which the finite path ignores:
   Audit 05, L7-03). Witnesses, like Tracr, calibrate partly: W4-01 passes a mutant
   with a different I/O table (L8-04).

### Tensions and counter-evidence

- **Map class (genuine tension; the strongest).** Each π_w is "one map ... from a fixed set
  of ports" (Part IV, "Transports"), with no stated bound; `PortMapEntry` (spec 02
  §2.6) accepts any finite `value_map`, and `DeclaredIndices` has no map-class field.
  Unconstrained maps can align a task-solving network with any algorithm, under stated
  assumptions (an existence proof); random networks aligned too, but with disjoint names
  no alignment was found for a random one (§12.8). Whether (F1) blocks this is untested,
  and (R)'s provenance clause would deny a random network representation, not fidelity.
  Onion and circular codes (§12.8) [@csordas2024recurrent; @engels2025language] cut
  against fixing linearity.
- **Illusions and parasites (constrains).** A transport is "checked only by what changes
  when things are changed" (Part 0), yet interventions can succeed through dormant or
  parasite pathways, even under linear maps (§12.8) [@makelov2024subspace;
  @sutter2026parasite], with no agreed test [@wu2024reply]. Which edits a contract admits
  is "a substantive, criticizable part of the claim" with no certifying rule (Part III),
  so CFS inherits the dispute.
- **Graded values (constrains).** Values are "classes of physical states" that no admitted
  response tells apart (Part IV, "Representation is derived"); binding evidence leans
  graded (§12.6, §12.10) [@feng2024language; @gurarieh2026mixing], and networks rarely
  realise one exact program (§12.2) [@pislar2025combining]. Network claims would mostly be
  graded, "a claim at a new index" (Part V).

### Candidate follow-ups for the semantics area

- `semantics/research/`: trivial faithful transports from random networks under (F1)
  and (F2); a map-class index; normal conditions for intervention contracts; a
  Derivation 3 witness on fixed-role training.
- `semantics/audit/`: check candidate CFS-S10's CA-2 against one abstraction definition
  (L3-06); compare (FS) with approximate abstraction [@beckers2019approximate] and
  switching models [@pislar2025combining].
- `semantics/spec/`: Slice 2 with K1–K10, random-network and disjoint-filler controls,
  per-class IIA via `GradedStandardFS`.

Proposals cite primary sources, not this section.

## Review log

### Evidence and honesty review

- Spot-checked 26 landmark claims against abstracts (arXiv, OpenAlex, PubMed, ACL Anthology), among them Lakretz 2019/2021/2022, Sutter 2025, Yang 2025, Feng, Gur-Arieh, Prakash 2026, Merullo, Conmy, Wang IOI, Gross, Bruns, Wu 2025, Zhang 2026, Makelov, Meloux, Li and Webb, Lepori, Csordás, Stander, Liu, Nikankin, Vafa, Geiger 2020/2023 and Finlayson; all keys verified or corrected.
- 12.1: thesis now says no pretrained-model mechanism "has yet been shown to meet" the criteria; Davies and Khakzar marked as a preprint (also in 12.10).
- 12.2: Geiger et al. "generalised" (not "replaced") hard and soft interventions to interventionals, per note 12 finding 4.
- 12.3: RAVEL winner corrected to multi-task DAS on Llama2-7B (verification record); "untested" for natural-logic tests in modern models restated as not found in the sources reviewed.
- 12.4: compiled models described as supplying known ground truth, not "the only" ground truth.
- 12.5: Gross et al.'s proof-length claim hedged ("seemed to require"), per the abstract; Brinkmann et al. restated as what the analysis "suggests", per the abstract.
- 12.6: thesis softened from "meet" two criteria to interventional evidence "bearing on" them; added the IOI authors' own statement that their criteria leave gaps; restored Bortoletto et al.'s finding that activation edits correct errors.
- 12.6: restored the subsymbolic success from note 19 (de Haan et al.: reasoning models more robust to Ullman-style modifications), with its limits and the authors' robustness-not-ability reading.
- 12.6: added the symbolic camp's available response to the failed infant rule-learning replications (newborn neural evidence, which does not decide variable versus identity detector; no author reply found), per note 05.
- 12.6: Table 12.2 IOI row now records Makelov et al.'s IOI success case alongside the illusion; "no group has replicated" restated as "no replication was found".
- 12.7: restored that human and LSTM error patterns were otherwise remarkably similar (Lakretz 2021 abstract) and that transformers beat earlier recurrent-network and human results on short embedded dependencies (Lakretz 2022 abstract); the below-chance contrast and the "favours the second reading" conclusion are now stated as suggestive, not decisive, given the narrow human margin.
- 12.7: Finlayson et al.'s construction-specific mechanisms attributed to transformer language models.
- 12.8: added Makelov et al.'s own caveat that subspace patching is not intrinsically unfit; Zhang and Sheng restated with the 6-layer model and the 12-layer models that mostly kept reading the pattern (abstract).
- 12.9: K8 no longer attributes resource-driven improvement to human nested-agreement data; symbol-abstraction-head K6 status restated as open, with the pretrained-model result that cuts against the shortcut worry.
- 12.10: Wu et al.'s three phases no longer read as "learned only when"; Vafa et al.'s incoherence claim qualified by the synthetic-data Othello model that recovered the true world model.
- Summary: compilation proofs separated from Transformer Programs and IIT (trained, not compiled); nested-agreement bullet notes the narrow human margin.
- Framing check against charter §4.1: no excluded framing found in the evidential text; no change needed.

### Argument, levels and coverage review

- Front matter: status set to reviewed.
- 12.1: Fodor–Pylyshyn and Marcus claims tagged [Marr:A/I]; Gallistel and King retagged from [Marr:C/I] to [Marr:C/A] with the C-to-A linking inference, since only the architectural claim is testable in networks.
- 12.1: "converse point" (Zhou et al.) corrected to "complementary point"; preprint marker for Davies and Khakzar made grammatical (also in 12.10).
- 12.2: thesis restated as a definition of "N implements H"; Rubenstein et al. sentence tightened.
- 12.4: process language about note 20 recast as the substantive inference; open-problem sentence that repeated the thesis removed.
- 12.5: "the classical claim that a mind runs a determinate algorithm has no analogue" corrected: each network runs a determinate algorithm; what fails is any architecture-level claim.
- 12.6: added the missing linking inference for the [Marr:C/A] perturbation evidence (Ullman; de Haan et al.); infant replication evidence tagged [Marr:C] and newborn neural evidence [Marr:I], with the I-to-A gap stated.
- 12.6: Othello interventions kept [Marr:A/I]; Vafa et al.'s output-based Myhill–Nerode metrics retagged [Marr:C/A] with linking inference.
- 12.7: probing claims retagged [Marr:A] to [Marr:A/I] for consistency with the chapter's level mapping; nested-agreement results retagged [Marr:C/A] with linking inference (LSTM failure predicted by the unit mechanism; transformer result behavioural only).
- 12.7: "scored" paragraph no longer applies criteria K5 and others before Section 12.9 defines them; restated as reasons the LSTM mechanism is a candidate and its limits; duplicated narrow-human-margin caveat removed from the two-readings paragraph; LSTM serial processing stated accurately.
- 12.8: corrected the conflation of non-identifiability with multiple realisability: multiplicity across networks is one function with many algorithms; non-identifiability is underdetermination within one network.
- 12.8: "same models and task" for the three arithmetic descriptions corrected to the same task across pretrained models; thesis condensed.
- 12.9: K4 now requires fair generalisation splits (added Geiger et al. 2019, verified, from note 12); modular-addition K9 failure qualified (variation documented, not explained); symbol-abstraction-head K1 restated (rival shortcut models tested only in a later preprint); agreement scoring separates the LSTM mechanism from construction-specific transformer mechanisms (K6).
- 12.10: vindication paragraph no longer repeats 12.1; the built-in-features reply moved after the challenge reading it answers and marked as the chapter's inference; challenge-reading behavioural evidence tagged [Marr:C/A] with linking inference; vindication failures tagged [Marr:C/A].
- 12.10: added the deflationary-reading paragraph the thesis promised but the section lacked, with Beckmann and Queloz (corrected; note 12), reported with both halves of their verdict.
- 12.10: drew the conclusion criterion K7 licenses for binding IDs (discernibility tracks distance, so the evidence leans to a graded format), consistent with 12.9's "fall short of K7".
- Summary: nested-agreement bullet split into [Marr:A/I] mechanism and [Marr:C] behaviour, LSTM and transformer results distinguished; added a bullet on K7 and the level of activations.
- Open questions: added a K7 question (categorical switch versus graded confusion); two questions tightened.
- Coverage: brief checked clause by clause (causal abstraction, intervention methods, RASP, Tracr, Transformer Programs, the six named circuit families, the six named limits, criteria, both readings, agreement and number units with the nesting limit, notes 19 and 20); no gap found beyond the additions above.
- Length: tightened several passages; prose remains near the upper end of the 6,000–9,000-word target.

### Honesty and verification pass (2026-12-07)

- 12.4 (R60, R57): Bruns restated with the common wording (hand-written flat RASP programs, 19 rules plus masking, run in the RASP interpreter; near-perfect on most COGS and ReCOGS_pos structural splits, with obj_pp_to_subj_pp 100 on COGS but 92.2 on ReCOGS_pos); "near-perfect on the structural splits" removed; retagged [Marr:C/A] with linking inferences for the program's scores and for benchmark failures.
- 12.6 (R57): Sclar et al.'s belief-tracker gains retagged from [Marr:A] to [Marr:C/A] with the linking inference (procedure known by design, gains are behavioural).
- 12.6 (R63): Yang et al.'s three-stage model now stated as a hypothesis specified before any result, drawn from the Abstractor [@altabaa2024abstractors] (new verified key), induction heads and binding IDs; head search designed from it, heads per stage found empirically; within-family rival tested (symbolic vs standard induction heads, r = 0.11); authors' open question on precise implementation versus approximation added.
- 12.6 (R63): Table 12.2 symbol-abstraction row and the section's challenge paragraph record that the model was prior but informal (no value sets, alignment map or preregistration) and that no non-symbolic rival was specified or tested.
- 12.7 (R59): LSTM mechanism stated as found by single-unit ablation search (confirmed from the lakretz2019emergence record), so identified post hoc; "Why a candidate" rewritten: its high-level model no longer said to come from grammar rather than the analysis; the nesting result is a confirmed prediction, not prior specification.
- 12.7 (R64, check corrected): Lakretz et al. (2022) narrowed per the full text: below chance on the lengthened embedded dependency only in one incongruent condition (causal GPT-2) or both (masked RoBERTa); all models above chance on the main dependency; Italian transformers set aside; the study ran no ablation, probe or intervention and calls transformer mechanisms "poorly understood"; Finlayson et al. covered only short inner dependencies.
- 12.7 (R64, check confirmed): mechanism statement kept as "no transformer mechanism that predicts the failure was reported in the sources reviewed"; the universal "no published causal-intervention study has found" restated as a search result over the sources reviewed.
- 12.7 (R64, source added): new challenge paragraph on Lampinen (2024): zero-shot Chinchilla also below chance in two conditions, but a two-shot prompt beat human error rates in every condition; human reanalysis not clearly above chance on first encounter; author's own caveats; no Lakretz reply found; general reply from Dentella et al. (2025) on fair prompting comparisons; conclusion that the below-chance transformer result holds for zero-shot evaluation only.
- 12.7 (R64): thesis, human-contrast paragraph and two-readings paragraph revised: the contrast is weaker for transformers than for the LSTM; the tilt toward a non-recursive solution now holds only for the LSTM, whose mechanism predicts it; added the chapter's inference that the prompted gains needed no added serial steps.
- 12.9 (R63): symbol abstraction heads now meet K1's prior and symbolic clauses (prior in design and report; informal model), with the rivals clause met only within the mechanism family and open for non-symbolic shortcuts.
- 12.9 (R59): LSTM agreement mechanism now meets K1 only after the fact, like the modular-addition circuit; the 2021 nesting result described as a prediction test.
- 12.9 (R64): K8 now requires matched human–model comparison conditions and cites Lampinen; trained-human margin made explicit; transformer K8 status stated as not shown (below chance zero-shot, below human error with a two-shot prompt, no mechanism examined).
- 12.10 (R64): vindication-reading failure list restricted to LSTMs and zero-shot transformers with the prompted counter-result; linking inference limited to cases with an identified mechanism; open-problem paragraph notes that a prompted larger transformer already avoids the nested-agreement failure.
- Summary (R59, R64): agreement bullet rewritten (post hoc LSTM mechanism with confirmed prediction; condition-specific, zero-shot below-chance transformer result; Lampinen's prompted result and human reanalysis; recursive-mechanism gap stated for the sources reviewed).
- Open questions (R63, R64): replication question adds non-symbolic rivals specified in advance; nested-agreement question adds the mechanism a two-shot prompt recruits and a matched human–model comparison.
- Digest updated to match (thesis, claims 5, 10, 12 and 13, evidence table, challenges, debates, criteria verdicts, open questions; R57 retags for Bruns and Sclar et al.).
- Adversarial check of this pass: transformer below-chance result scoped to some conditions wherever restated (12.7 thesis, 12.9 K8 status, 12.10 vindication list, digest thesis and verdict row); "a short prompt removes" narrowed to a larger model (12.7, digest); the serial-budget inference limited to the zero-shot Chinchilla model; Marr tags split where mechanism (A/I) and behaviour (C) were joined under one tag (12.7 thesis, 12.9, Summary); citation added for the "poorly understood" quotation; digest wording on the human reanalysis aligned with the chapter ("not clearly above chance").

### Honesty and verification pass, round 2 (2026-12-07)

- 12.6 (S05, source added): new paragraph after the follow-ups on Al-Saeedi and Härmä (2025) [@alsaeedi2025emergence] (new verified key): an earlier workshop paper from a different group reporting an "abstraction head" in one- to three-layer transformers trained from scratch on digit templates, with its method limits (attention maps of selected heads only, no ablation, patching, decoding or statistical test; a variant task solved without the head; test digits shared with training; authors' own limits) and a linking inference for reading attention (I) as a template-matching step (A); Yang et al.'s later versions cite it as complementary work.
- 12.6 (S05): Table 12.2 symbol-abstraction row keeps "one laboratory" and "Single study" and adds that an earlier independent report of a related head in small from-scratch models rests on attention maps only.
- 12.6 (S05): challenge paragraph keeps "no replication outside the original laboratory ... in the sources reviewed" and states why the new paper is earlier and weaker, not a replication (small from-scratch models, different task, no causal tests, no test of the three-stage mechanism in pretrained models), with the chapter's inference, following note 12, that its head resembles symbolic induction heads more than symbol abstraction heads; the correspondence is untested.
- 12.10 (S05): challenge reading adds the paper as weak convergent evidence that template-matching heads emerge from training on abstract patterns, noting (chapter's inference) that its models are transformers, so the built-in-features reply applies unchanged; the no-reply sentence now covers it; the open problem says the challenge reading rests partly on attention maps without causal tests.
- Open questions (S05): replication question records the one independent report found and what it leaves untested (necessity, content, correspondence to the three stages).
- Digest updated to match (claim 10, symbol-abstraction challenge, nativism debate, replication open question); no claim is rephrased as "no other group has reported such heads".
- Adversarial check of this pass: 12.6 one-layer result scoped to the final-token task (the record notes success on variable matching); the head's attention described as going to the corresponding *next* template position, as quoted, in the induction-head comparison; 12.10 and digest no longer call the head "template-matching" as fact (the authors' reading, unlicensed without an intervention), the convergent-evidence claim is narrowed to small transformers and to heads of this kind, its limits (necessity, content) are restated, and the Marr tags are split so the evidence sentence is [Marr:A/I] and the built-ins inference [Marr:A]; the digest marks "leaves the built-ins reply untouched" as the chapter's inference.

### Honesty and verification pass, round 3 (2026-12-07)

- 12.7 (T06, check corrected): the challenge paragraph was re-checked against the published full text of Lampinen (2024) (ACL Anthology 2024.cl-4.8; arXiv 2210.15303 v3 compared). The main experiments used three two-shot and three eight-shot prompts whose nouns, verbs and prepositions do not occur in the test items ("shared no words" corrected). Chinchilla beat the human error rates in every condition with the two-shot prompts pooled (in almost every condition with single two-shot prompts) and with each eight-shot prompt; the 7B model did so with both prompt types; the deeper-nesting result is now attributed to the eight-shot prompts, under which it was run.
- 12.7 (T06, source added): new paragraph on the preprint `zhang2026humanlike` (not peer reviewed; Lampinen is a co-author): his eight-shot prompt applied at total depths 1 to 10; zero-shot, most of 12 models below chance at intermediate depths where 42 English-speaking adults were above chance; with the prompt, the two best models at parity with humans, not superiority; the authors' reading that the two results are compatible; no mechanism and no reply. The paragraph's conclusion now scopes prompted superiority to the long-nested stimuli.
- 12.7 (T06): thesis, human-contrast paragraph and two-readings paragraph add the preprint's qualification (charter section 4.2: in its English paradigm the human side of the contrast reappears zero-shot, and prompting gives parity); the serial-budget sentence now says two or eight in-context example sentences.
- 12.9 (T06): K8 transformer status names both prompt types, places the deeper-nesting result under the eight-shot prompts and adds the preprint's prompted parity at depths 1 to 10.
- 12.10 (T06): the vindication-reading parenthesis and the open-problem paragraph add the preprint's qualification.
- Summary and Open questions (T06): the nested-agreement bullet and question name both prompt types and the preprint's prompted parity at greater depths.
- Digest updated to match (thesis, claim 13 and its strength line, nested-agreement challenge, recursion debate, verdict rows for language models and humans, open question).

### Adversarial check, round 3 (2026-12-07)

- 12.7 challenge (T06): "a prompt of grammatical nested sentences" corrected to "grammatical example sentences", and the eight-shot prompts described as "mostly nested, some simple": Lampinen's section 3.3 says their examples were nested or "basic sentences with only a single noun and verb" (lampinen2024can record, adversarial-check entry).
- 12.7 challenge (T06): the deeper-nesting sentence now names the condition ("the hardest condition", error 0.39, Table B1) and the comparison ("below the human error rate in the easier condition without the prefix"), replacing "in that condition ... in an easier one".
- 12.7 later test (T06): "statistically indistinguishable from humans, not better" now reads "with no significant gain over them", the preprint's own finding (Llama 3 70B's estimate is above the human mean, p = 0.087).
- 12.7 later test (T06): the reconciliation is no longer attributed to the authors; they do not compare the two results directly, and "does not contradict" is marked as the chapter's inference, with the models added to the listed differences.
- 12.7 later test (T06, charter section 4.2): added the preprint's sentence-completion result (proprietary post-trained models outperformed humans at depths 2 to 4 and converged from depth 5, a gap whose cause the authors leave open), and the paragraph's conclusion is scoped to agreement judgements ("was not found at greater depths" rather than "not at greater depths"); quotation in the zhang2026humanlike record.
- Digest: nested-agreement challenge updated the same way (mostly nested prompts; reconciliation marked as the chapter's inference, models added; completion-task result); the humans verdict row and the nested-agreement open question now say "preprint, not peer reviewed"; over-long thesis and strength lines rewrapped.

### Editorial pass (2026-12-08)

- E01, Table 12.2 (IOI row): "random-network triviality on IOI" now states the result and its limit: non-linear maps align an IOI algorithm with randomly initialised Pythia models, though not when training and test names are disjoint.
- E01, 12.8 (triviality): the existence-proof sentence now says the theorem guarantees neither learnability nor generalisation, as the authors note, and names the model of the disjoint-names test (Pythia, 410M parameters), checked against the arXiv full text (App. I.2.3).
- E01, Open questions: the alignment-bound question now starts from the disjoint-names split that separated a random from a trained model in one experiment.
- E01, digest: the non-linear representation dilemma challenge now gives the assumptions (among them a network that solves the task) and the existence-proof status before the random-network result.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group A (E01; LLM-assisted), against the sutter2025nonlinear record and arXiv 2507.08802 v2 (Theorem 1, App. F, Sec. 7, App. I.2.3 and Fig. 12: Pythia-410m, layer 12). The 12.8 paragraph and the Open question hold against the source.

- Table 12.2 (IOI row): "though not when training and test names are disjoint" now "though no alignment was found for them when training and test names were disjoint", as the authors report it, so that a failed search is not stated as an impossibility.
- Digest, non-linear representation dilemma: "unconstrained maps align any network" now "can align" (the theorem is existential), and the status "no principled bound exists" now "no principled bound has been established", which the chapter's Open question leaves open.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

- 2026-12-08 (LLM-assisted adversarial check): item 1 dropped the claim that declaring a standard "matches" the open threshold problem; it now says the standard is a declared input CFS does not supply (Part XIV), so the problem stays open; the CFS-S10 note moved to the follow-ups.
- Item 2: removed the claim that the dilemma puts the hard part in Org_ℓ(o) (Audit 01, M2 says a fitted alignment is not Org_ℓ); the map-class problem now falls between Org_ℓ(o) and the transport's maps, which CFS does not bound.
- Item 3: Clock and Pizza moved here from "Checked, not found" (the claim that they do not differ at untested inputs is not made in the chapter); bearing marked as idealised to exact fidelity, which Derivation 2 assumes.
- Item 4: "depth and pretraining decided" softened to "which survived varied with depth and pretraining" (preprint evidence).
- Item 5: added that (RC) concerns scrutinised targets, not syntactic embedding, so the nested-agreement link is an analogy only.
- Item 6: the Gap 4 deferral (spec 00 §1.3) is no longer presented as warranted by the chapter's limits, which the spec does not cite; the limits are now said to support keeping it.
- Item 7: metric fragility now said to be exposed, not removed, by declaring the standard and the contract's edits; bearing "constrains" added; check_account located in kernel/f2_a_nc_nv.py.
- Item 8: L5-03 now noted as a gap in spec 02 §2.7.2 as well as the code.
- Item 9: CFS-S12's Π₂ᴾ-completeness is labelled as the candidate's statement; the budget point now attaches to the caps it concerns (L7-03).
- Tensions: added "Illusions and parasites (constrains)" (dormant and parasite pathways pass change-based checks; CFS supplies no rule for which edits a contract admits); map class marked as the strongest tension; added that (R)'s provenance clause would block representation, not fidelity, for a random network; the "Checked, not found" bullet removed ("CFS claims nothing about machines" misstated Part 0; Clock and Pizza went to item 3).
- Graded values: added the §12.10 locus for the graded-binding reading; follow-ups gained normal conditions for intervention contracts. Section kept under 1,000 words; no change outside the section and this log.
- Editorial alignment (2026-12-08): the editorial pass (item E01) restated Sutter et al.'s result in §12.8 and Table 12.2 (an existence proof assuming a network that solves the task; random networks aligned, but no alignment found for a random model with disjoint names); the map-class tension no longer says unconstrained maps "trivialise IIA" but states the theorem's key assumption, its existence-proof status, the random-network alignment and the disjoint-names result. To stay within 1,000 words, item 4's quotation of Part IV was replaced by its locus, item 5's Part XIII quotation paraphrased, and item 6's "Slice 2 would need K1–K10" dropped (the follow-ups keep it) (LLM-assisted).

### Claim check against notes and sources, chapters 12 and 13 (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `prakash2026language`: lead L03, corrected: the BigToM caveat now gives the authors' reason (BigToM lacks the structure for causal analysis, and not all experiments could be replicated on it; arXiv 2505.14685v3, Appendix M), as note 19 records.
- 2026-12-18, `visser2026manybabies`: lead L04, corrected: the parenthesis on the infant replications now gives the camp's meta-analytic evidence (rabagliati2019profile, small effect strongest with meaningful stimuli) and why it does not restore the effect (no moderation by procedure in ManyBabies 3), as note 05 and chapter 05 record.
- 2026-12-18, `beckmann2025mechanistic`: lead L17, corrected: the abstract says mechanistic findings render the mere-imitator picture "increasingly untenable", and only once integrated within a theoretical account of understanding; the chapter had 'untenable' without the qualification.
