---
title: "Glossary of technical terms"
project: Symbolic cognition across minds and machines
status: reviewed
date: 2026-12-08
sources: ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"]
method: "LLM-assisted, see workflows/report.js"
---

# Glossary of technical terms

This glossary defines the technical terms on which the literature review relies, as the
review's chapters (`review/00` to `review/13`) and the research notes behind them use them.
It is a reference aid, not a source of evidence: every empirical claim it mentions is argued,
with its full evidence and qualifications, in the chapters it points to.

**How to read an entry.** Each entry gives (1) a short definition in the
sense used in this review; where a term is contested, the entry says whose usage it follows
and names the rival usage; (2) the Marr level or levels the term concerns, as a tag
(`[Marr:C]` computational, `[Marr:A]` algorithmic or representational, `[Marr:I]`
implementational); a combined tag such as `[Marr:A/I]` is followed by the inference that
links the levels; (3) one or more key citations; (4) where relevant, a short note on
the evidential status, including failed replications and live challenges (charter §4.2); and
(5) the chapters where the term matters, main chapters first. Purely methodological terms
carry the level of the claims they are used to test. Chapter numbers refer to the files in
`review/`. Cross-references to other entries are in *italics*. Abbreviations are listed at
the end.

**Conventions.** "Symbolic" in this review names a bundle of separable properties, not a single
property (Chapter 00), so entries for those properties say which one is meant. Statistical and
associationist models appear only as the targets of the refutations described (charter §4.1).
Several chapters number their criteria, and the labels must not be confused: **D1–D3** are the
three kinds of *discreteness* (labelled in Chapters 00, 03, 05 and 08; Chapters 04 and 13 draw
the same distinction without the labels); **D1–D11** in Chapter 09 are an unrelated diagnostic
battery for algorithms (productivity, novel role–filler combination, invariance to irrelevant
change, and so on); **T1–T4** in Chapter 03 are tests for an animal symbol (persistence,
appropriate operations, indexed storage, the charter properties); **C1–C8** in Chapter 10 are
conditions that a model of linguistic competence must meet; and **K1–K10** in Chapter 12 are
conditions under which continuous hardware demonstrably compiles a discrete symbolic circuit.
Entries are alphabetised letter by letter, ignoring case, spaces and hyphens; a few closely
related terms are defined inside a parent entry and listed separately as cross-references.

## A

**Algebraic rule (operation over variables).** A mapping defined over variables that applies
uniformly to every instance of a type, including instances whose features never occurred in
training; with structured role–filler representations and the *type/token distinction*, it
is one of the three parts of Marcus's "algebraic mind" [@marcus2001algebraic]. [Marr:A] Its
behavioural diagnostic is generalisation outside the training space (see *Out-of-distribution
generalisation*), which bears on the algorithm through the linking inference that only a
mapping defined over a variable, not over trained features, reaches untrained items
[@marcus1998rethinking] [Marr:C/A]. *Status:* the infant evidence first offered for it
[@marcus1999rule] failed a close four-laboratory replication, the 30-laboratory ManyBabies
3 and a one-laboratory follow-up to 18 months [@geambasu2023robustness; @visser2026manybabies;
@wagner2026stability]; the training-space argument does not rest
on it, and the remaining infant studies are single studies resting on identity
(same/different) relations, which an identity-detecting perceptual primitive could also
explain [@hochmann2018infants; @kabdebon2019symbolic; @endress2009perceptual]. *Chapters:* 00,
01, 05, 09, 13 (also 04, 12).

**Analog magnitude.** A representation of a quantity (number, duration, distance, rate) by a
value from a dense ordered set, read by monotonic covariation, with discriminability that
falls with the ratio of the quantities compared [@gallistel2000nonverbal]. [Marr:A] Gallistel
counts magnitudes as symbols on a functional criterion, because they enter computations that
respect the arithmetic of what they represent [@gallistel2009memory]; Beck argues that they
fail the *Generality Constraint* and so carry non-conceptual content [@beck2012generality].
In this review's terms a magnitude code meets discreteness of variables (D1) but fails
discreteness of values (D2) (see *Discreteness*). *Chapters:* 03, 04, 05, 13 (also 00, 08).

**Analogy (structure mapping).** Mapping a source onto a target by aligning their relational
structure rather than their surface features; Gentner's structure-mapping models supply an
algorithm for it [@gentner1997analogical]. [Marr:A] It is one of the modelling devices of
*Quinian bootstrapping* and the only sub-step of it with an implemented algorithm
[@gentner2010bootstrapping; @carey2009origin]; Rey argues that analogy presupposes the
expressive power that bootstrapping is meant to create [@rey2014innate]. Infants generalised
same/different relations from four exemplars but not one, with signatures of analogical
comparison [@ferry2015prelinguistic], and relations between relations are tested by
relational matching (see *Same/different relations*). *Status:* in language models analogy is
the most contested reasoning case: zero-shot GPT-3 matched or exceeded humans on most
letter-string analogies [@webb2023emergent], but on counterfactual alphabets that leave the
rules unchanged human accuracy held while model accuracy fell [@lewis2024using;
@lewis2025evaluating]; Webb and colleagues reply that models that write and execute code
generalise to such variants [@webb2025evidence], which the symbolic camp reads as a hybrid
whose symbolic component is the interpreter. *Chapters:* 07, 09, 13 (also 01, 04, 05, 08).

**Approximate number system (ANS).** The core system that represents the number of a set as
an *analog magnitude*, so that discrimination depends on the ratio of the numbers (for
example, six-month-olds discriminate 8 from 16 dots but not 8 from 12), present at birth and
shared with many animals [@feigenson2004core; @xu2000large; @izard2009newborn]. [Marr:A] It
is a discrete register (D1) holding an analog value (not D2): symbolic in the sense of a
variable that enters type-specific operations, such as ordering and approximate arithmetic
on untrained values, not in the sense of a discrete vocabulary; contrast the *object
tracking system*. Chapter 04 calls the animal version the magnitude system. *Chapters:* 05,
04, 13 (also 07).

**Artificial grammar learning (AGL).** A paradigm that exposes a learner to strings generated
by a grammar and tests whether it discriminates or produces new grammatical strings
[@fitch2012artificial]. [Marr:C/A] Because A^n^B^n^ can be recognised with a single counter,
discriminating it from (AB)^n^ shows no constituent structure, and evidence of nesting needs
each A paired with its B from the outside in [@jager2012formal; @corballis2007recursion]; this
pairing requirement is the link between levels, turning a property of the grammar into a
behavioural signature of the process that must track it. AGL
tasks also blur the senses of *recursion* [@lobina2011recursion]. *Status:*
discrimination-based AGL has shown no supra-regular competence in any non-human species, and
the founding tamarin result [@fitch2004computational] has not been independently replicated.
*Chapters:* 06 (also 04, 10).

**Assembly calculus.** A model of neural computation in which assemblies (large populations
of neurons whose joint activity stands for an item) undergo "project", "associate" and
"merge" operations realisable with random connectivity, Hebbian plasticity and inhibition; its
authors argue it can in principle carry out arbitrary computations, and an English parser has
been built in it [@papadimitriou2020brain; @mitropolsky2021biologically]. [Marr:A/I] The
operations are algorithmic primitives and the claim is that the stated neural mechanisms
realise them. It is in scope as an implementational theory of symbolic computation (charter
§4.1); its "merge" is an assembly operation, not linguistic *Merge*, and whether it preserves
*role–filler independence* is not addressed in the sources. *Chapters:* 08.

**Associative learning (as a target).** The class of accounts, engaged in this review only as
targets of refutation (charter §4.1), on which learning is the trial-by-trial growth of a
connection strength driven by the pairing or co-occurrence of items: the Rescorla–Wagner rule in
conditioning, value transfer in transitive inference, transitional probabilities in infant
segmentation and paired-associate learning of sequences [@balsam2009temporal;
@saffran1996statistical; @rey2012centreembedded]. [Marr:A] Each chapter states its specific
target in one sentence before giving the refutation. *Status:* some specified targets are
clearly defeated, as when monkeys linked two separately learned lists after one linking pair
[@gazes2012cognitive] (see *Transitive inference*, *Informativeness*); others remain live, as
for centre-embedded orders in baboons and crows [@rey2012centreembedded; @rey2023associative]
and for first-order same/different tasks (see *Same/different relations*); and Rescorla's own
work inside associative learning recast conditioning as the learning of relations among events
[@rescorla1968probability; @rescorla1988pavlovian]. *Chapters:* 03, 04, 06 (also 01, 02, 05, 07,
08, 13).

**Attitude-embedding format.** A representational format in which one propositional attitude
takes another as its argument ("John thinks that Mary thinks that *p*"); Chapter 07 proposes
this format, not mentalising depth, as a candidate uniquely human capacity, because adult
depth is capacity-limited like recursion elsewhere [@wilson2023recursive]. [Marr:A]
Complement syntax is argued to help build the format in development [@devilliers2007interface]
without running it in adults. *Status:* uniqueness is untested, since no animal study tests
second-order attitudes. *Chapters:* 07 (also 09).

## B

**Binding by synchrony (LISA, DORA).** Implementational theories that bind roles to fillers
by synchronous firing: LISA combines distributed units for meaning with localist units for
structure and performs analogical access, mapping, inference and schema induction
[@hummel1997distributed]; DORA learns explicit relational predicates from unstructured
examples, using time to keep roles and fillers independent [@doumas2008theory]. [Marr:A/I]
The algorithmic claim (role and filler codes kept separate and bound dynamically) is linked to
a proposed neural mechanism (co-firing), so these models preserve *role–filler independence*
by construction. Penn, Holyoak and Povinelli cite them as the mechanism of human relational
reasoning (see *Relational reinterpretation hypothesis*); no neural signature specific to them
has been confirmed. *Chapters:* 08 (also 02, 04).

**Binding ID.** A vector that a language model adds to the representations of an entity and
an attribute so that bound pairs share it; found in every sufficiently large Pythia and LLaMA
model tested, binding IDs form a continuous subspace in which distance tracks
discriminability [@feng2024language]. [Marr:A/I] They are read as content-independent
role–filler indices by the linking inference that swapping them under intervention changes
which attribute is retrieved, as a binding variable predicts. *Status:* symbol-like in
function but continuous in format; with many entities, models mix positional binding with
lexical and reflexive mechanisms [@gurarieh2026mixing]. *Chapters:* 12 (also 00, 13).

**Bootstrapping (Quinian).** Carey's mechanism for building new conceptual primitives: public
symbols, such as the memorised ordered count list, are first learned as placeholders whose
meanings are fixed only by their interrelations, and analogy, induction and thought experiment
then give them content drawn from core-system representations, yielding a system more expressive
than its inputs [@carey2009origin; @carey2011precis]. [Marr:C/A] The mechanism is specified at
the computational level; algorithmic detail exists only for its analogical step (see *Analogy*)
and for the integer case [@gentner1997analogical; @piantadosi2012bootstrapping]. *Status:*
critics in the line of Fodor's argument that learning cannot increase expressive power (see
*Concept nativism*) argue that bootstrapping can select only among hypotheses already
expressible [@rey2014innate], and that "the next word denotes one more" cannot single out the
natural numbers from deviant sequences [@rips2006giving; @rips2008numerical]; Carey replies that
bootstrapping is extended in time, so the placeholder list and enriched representations of one
to four are both built before they are aligned [@carey2015theories]. In the integer case the
successor function arrives about two years after the cardinal-principle transition, so the
single-induction story did not survive [@cheung2017infinity; @carey2019ontogenetic]. *Chapters:*
07, 13, 01 (also 05).

**Broca's area (BA 44, BA 45).** The left inferior frontal region comprising Brodmann areas 44
(pars opercularis) and 45 (pars triangularis), part of the left fronto-temporal network that
responds to hierarchical syntax. [Marr:I] The Leipzig programme locates *Merge* in
ventral-anterior BA 44, where two-word phrases activated more than word lists
[@zaccarella2015merge; @friederici2006brain], and Broca's area was recruited by rules stated
over hierarchy but not by rules stated over linear positions [@tettamanti2002neural;
@musso2003broca] (see *Impossible language*). *Status:* the BA 44 hypothesis is contested, not
refuted: language-selective and domain-general regions lie side by side within Broca's area,
which makes group-level activations ambiguous [@fedorenko2012language]; in Chinese, phrases
engaged BA 45 rather than BA 44 [@zhu2022distinct]; and non-rigid visuo-spatial rules engaged
BA 44 too, so it is selective for hierarchy but not for language [@tettamanti2009syntax]. Neural
signatures index a parser's operations, not Merge itself. *Chapters:* 02, 10 (also 00, 01, 07,
13).

**Built by versus run in language.** The distinction, central to Chapter 07, between
whether a representation is *built by* language in development (tested by language
deprivation, emerging sign languages and training) and whether it is *run in* language in
mature thought (tested by aphasia, verbal interference and adult neuroimaging). [Marr:A]
The two kinds of evidence can come apart: for false belief, adults deprived of a shared
language in childhood failed false-belief tasks [@gagne2017visible; @morgan2006nicaraguan],
whereas an adult with severe agrammatic aphasia passed them [@apperly2006intact].
See also *Verbal interference*. *Chapters:* 07, 13 (also 10).

## C

**Call combination.** The production of two or more meaningful animal calls in sequence under
ordering constraints, tested for whether receivers process the combination as a unit and
whether its meaning is a non-trivial function of its parts (see *Compositionality*). [Marr:A]
The best case is the Japanese tit ABC-D sequence: receivers scan and approach to ABC-D but
rarely to D-ABC, and mob when the sequence comes from one loudspeaker but not from two, which
its authors read as "core-Merge" [@suzuki2016experimental; @suzuki2022experimental].
*Status:* nearly all cases fit trivial compositionality, the ABC-D case is a single binary
combination, and no case shows a combination re-entering a larger one; biolinguists deny that
combining two calls is Merge [@bolhuis2018meaningful; @beckers2024evidence], and formal
semanticists treat ABC-D as the one "important exception" while rival analyses of it remain
open [@schlenker2023abcd; @schlenker2024minimal]. *Chapters:* 06 (also 00, 01, 04, 07).

**Cardinal principle.** See *Successor function*.

**Causal abstraction.** A formal relation between a high-level causal model (for example, a
symbolic algorithm) and a low-level causal model (for example, a neural network) that holds
when, under maps between their states and between their interventions, the two agree on the
effects of a specified set of interventions [@rubenstein2017causal; @beckers2019abstracting;
@geiger2025causala]. [Marr:A/I] It formalises Marr's algorithm–implementation relation as a
family of relations indexed by the class of admissible alignment maps, so a claim that
"network N implements algorithm H" is informative only relative to a stated map class
[@geiger2025causalb]; the link between levels is always the alignment map together with an
interventional test (see *Interchange intervention*, *Non-linear representation dilemma*).
*Chapters:* 12, 00 (also 08, 10, 13).

**c-command.** See *Structure dependence*.

**Central complex.** A set of midline neuropils in the insect brain that holds heading as a
single bump of activity on a *ring attractor*, rotates it by angular velocity, represents
two-dimensional vectors as sinusoidal activity profiles that downstream circuits add, stores a
goal angle and compares heading with goal to steer [@seelig2015neural; @lyu2022building;
@westeinde2024transforming; @hulse2021connectome]. [Marr:A/I] Dynamical signatures (persistence
of an artificially written bump, uniqueness of the bump) link the recorded activity to the
attractor algorithm [@kim2017ring]. *Status:* the clearest case of a computation traced
through an identified algorithm to identified cells; whether it meets the *read/write memory*
criterion is unsettled, and no long-term vector store has been located. *Chapters:* 03 (also
00).

**Centre-embedding.** Embedding of a constituent inside another so that dependencies nest
(A1 A2 B2 B1), as in "the rat the cat chased ran". [Marr:C] Behavioural evidence for it requires
showing that dependents are paired from the outside in, not merely matched in number
[@corballis2007recursion; @jager2012formal] [Marr:A]. *Status:* two macaques trained on mirror
sequences of lengths 2 and 3 transferred above chance to an untrained length, but only after
thousands of training trials and with accuracy falling by ordinal position, whereas most
children aged 5 to 6 learned after five demonstrations and chunked [@jiang2018production];
rhesus macaques induced centre-embedding in a bracket task only after additional exposure,
and two crows transferred it to never-seen pairings within the trained depth
[@ferrigno2020recursive; @liao2022recursive]; no animal study has gone far enough beyond the
trained depth to separate a stack-like procedure from bounded sequence memory. Transformer
language models fell below chance on nested agreement zero-shot [@lakretz2022transformers],
but with few-shot prompts a large model beat human error rates on the same stimuli
[@lampinen2024can], and a preprint finds prompted models at parity with humans at greater
depths [@zhang2026humanlike]; the results hold only for the models, prompts, tasks and depths
tested, and no intervention study shows a mechanism for nested dependencies. *Chapters:* 06,
09, 10, 12 (also 00, 02, 07).

**Chain of thought (intermediate tokens).** Text that a language model emits before its answer,
either elicited by prompts containing worked steps or trained into *reasoning models*.
[Marr:C/A] The review treats it as weak evidence about the algorithm, by the linking inference
that an answer that survives corruption of the trace does not depend on the trace being a valid
derivation: models trained on corrupted traces unrelated to the problem performed about as
well as those trained on valid ones, and reinforcement learning raised accuracy without raising
trace validity [@valmeekam2025beyond]; chain-of-thought explanations omit features that change
the answer [@turpin2023language]; and prompted chain of thought improved planning only with
problem-specific exemplars, gains that decayed as problems grew [@stechly2024chain]. Kambhampati
and colleagues argue, in a position paper, that calling such tokens "reasoning" traces is a
misleading metaphor [@kambhampati2025stopa]. *Chapters:* 11, 09.

**Chomsky hierarchy (supra-regular).** The ordering of rule systems by generative power:
finite-state (regular) grammars, context-free grammars (recognisable by a finite-state
machine with a stack) and context-sensitive grammars, with a subregular hierarchy below the
regular level [@chomsky1956three; @jager2012formal]. [Marr:C] A pattern is *supra-regular*
if no finite-state grammar generates it; a grammar *weakly* generates strings and *strongly*
generates structures, and matching the strings does not show that the same structures are
assigned. Chomsky-hierarchy level predicted length generalisation across network
architectures in one large study [@deletang2023neural]. *Chapters:* 06, 02, 09 (also 00, 10).

**Cognitive map.** The term has two usages. In Tolman's, a "comprehensive" rather than
"strip" map inferred from rats taking new paths, not described as metric or allocentric
[@tolman1948cognitive]; in O'Keefe and Nadel's, an allocentric metric representation, with the
novel shortcut as its test [@okeefe1978hippocampus]. [Marr:C] Chapter 03 argues that the
dispute is not between symbols and associations, since both camps posit stored vectors and
*path integration*, but over whether vectors and places are integrated in one metric frame
supporting arbitrary vector subtraction. *Status:* Bennett argued that simpler explanations of
shortcutting were always available [@bennett1996animals]; a unified metric map in bees remains
contested, and laboratory rats do not reliably meet the shortcut criterion. *Chapters:* 03, 08.

**Competence and performance.** Competence is the knowledge of an idealised speaker-hearer;
performance is the use of that knowledge in real time under limits of memory and attention
[@chomsky1965aspects]. [Marr:C] A processing failure is therefore not by itself evidence
against a grammar, but no agreed procedure classifies a failure as one or the other
independently of the theory under test; the same problem arises for language models, where
recovery of errors with added resources is the proposed test. *Chapters:* 02, 10 (also 00,
01, 09).

**Compiled transformer (RASP, Tracr).** A transformer whose weights are set by compiling a
discrete program rather than by training: RASP maps attention and feed-forward computation
onto programming primitives [@weiss2021thinking], and Tracr compiles RASP programs into
standard decoder-only transformers whose algorithm is known by construction
[@lindner2023tracr]. [Marr:A/I] Compilation realises each program variable and operation in
determinate components, so it proves that transformer hardware can host discrete variables,
production rules and variable binding exactly. *Status:* a computability result, not
evidence that training finds such solutions; its methodological use is as ground truth for
calibrating discovery methods. *Chapters:* 12 (also 00, 09).

**Compositional generalisation benchmarks (SCAN, CFQ, COGS, SLOG).** Controlled tests of whether
a learner applies known operations to known parts in new combinations: SCAN maps commands to
action sequences, with length and "add-jump" (primitive seen only in isolation) splits
[@lake2018generalization]; CFQ's maximum-compound-divergence splits hold the distribution of
primitives fixed while maximising the divergence of their combinations [@keysers2020measuring];
COGS maps sentences to logical forms, with lexical and structural generalisation items
[@kim2020cogs]; SLOG adds structural cases such as deeper centre embedding [@li2023slog], and
ReCOGS reformats COGS after showing that some apparently impossible splits traced to incidental
features of its logical forms [@wu2023recogs]. [Marr:C] Results are used as evidence about
procedures through the linking inference that accuracy varying with a factor the computed
function ignores counts against a procedure over variables [Marr:C/A]. *Status:* by 2023 methods
built on pretrained transformers reached 95% or more on every SCAN split, the CFQ MCD splits and
the COGS generalisation set, the strongest counter-evidence on these benchmarks; pretraining
alone suffices for lexical recombination, but every method near ceiling on the hard splits adds
an explicit grammar, parser, decomposition or executor [@qiu2022improving;
@drozdov2023compositional], and structural generalisation remains the hard core
[@yao2022structural]. The camp's further reply, that pretrained models have already seen the
"novel" words, rests on a preprint [@kim2022uncontrolled]. *Chapters:* 09 (also 01, 06, 10, 12).

**Compositionality.** The principle that the content of a complex representation is a
function of the contents of its parts and their mode of combination, with each constituent
contributing the same content in every context [@fodor1988connectionism; @fodor2008lot].
[Marr:C] Composition is *trivial* when a combination means the conjunction of separately
interpreted parts and *non-trivial* when one part modifies another [@schlenker2023abcd], a
distinction that decides most claims of compositional animal *call combinations*. This is the
classical, concatenative usage, in which constituents are tokened in the whole; van Gelder's
rival *functional* compositionality requires only that constituents be recoverable by
decoding [@vangelder1990compositionality], and "compositional generalisation" in machine
learning names a behavioural test, not a property of representations (see *Compositional
generalisation benchmarks*). *Hierarchical*
compositionality adds that complex representations are built by recursive operations (see
*Merge*, *Recursion*). *Chapters:* 00, 01, 06, 09 (also 02, 07, 08, 10, 12).

**Computational theory of mind (CTM).** The thesis that cognition is computation over mental
symbols, descended from Turing's machine over a finite alphabet and Newell and Simon's
physical symbols [@rescorla2015computational]. [Marr:C/A] (The thesis says both what cognition
computes and that it computes it by operations over symbols.) It is distinct from the *language
of thought* hypothesis, which adds that mental representations have compositional syntax and
semantics; one can accept a representational LoT while rejecting the computational thesis
[@rescorla2019language]. *Chapters:* 00, 01 (also 08).

**Concept nativism.** Fodor's position that, if learning is hypothesis formation and
confirmation, the learner must already be able to represent the hypothesis, so learning
cannot increase expressive power and most lexical concepts are innate or acquired
non-inferentially [@fodor1975language; @fodor1981present; @fodor2008lot]. [Marr:C] Its main
rival inside the symbolic camp is *Quinian bootstrapping*; Chapter 13 judges the dispute
stalled chiefly on the definition of expressive power: Carey concedes, conditionally, that
her critics "could turn out to be right" that the initial state already expresses arithmetic,
while noting that they offer no evidence for it [@carey2015theories].
*Chapters:* 01, 13 (also 07).

**Conjunctive coding.** A code in which a unit or pattern stands for a particular combination
of elements (a filler in a role, an item at a position, a whole episode), so that the code for
the combination contains no separately reusable code for each element. [Marr:A/I] Hummel argues
that conjunctive codes, tensor products included, violate *role–filler independence*, which
needs dynamic binding of independent codes [@hummel2011getting]; the link between levels is
that a neural code general over fillers would show independence, and one specific to
combinations would not. *Status:* conjunctive codes are common in the neural evidence (human
hippocampal neurons code whole episodes [@kolibius2023hippocampal]) and coexist with role codes
that generalise over fillers; the response is that the two kinds of code may serve different
functions, episodic pattern separation as against generalisable roles [@frankland2020two].
*Chapters:* 08, 00 (also 01, 06).

**Connectionism (implementational, eliminative, revisionist; subsymbolic).** Modelling cognition
with networks of simple units passing activation over weighted connections. Pinker and Prince's
division, used in this review to classify hybrids, separates *implementational* connectionism,
which implements a classical architecture, *eliminative* connectionism, which dispenses with
variables and rules, and *revisionist-symbol-processing* connectionism, which keeps symbols but
lets the network implementation revise parts of the symbolic theory [@pinker1988language].
[Marr:A/I] Fodor and Pylyshyn argue that appeals to neural plausibility concern implementation,
so a network that implements a classical architecture supports classicism at the algorithmic
level [@fodor1988connectionism]; that is the link between levels. Smolensky's rival usage
posits a *subsymbolic* level, at which rule-governed competence approximately describes
parallel soft-constraint satisfaction [@smolensky1988proper] (see *Tensor-product
representation*), and Marcus declines the dichotomy, testing one symbol-manipulation hypothesis
at a time [@marcus2001algebraic]. Only implementational theories of symbol binding are in scope
as explanations (charter §4.1). *Chapters:* 00, 01, 09 (also 08, 12, 13).

**Core knowledge (core systems).** A small set of innate, domain-specific systems, each
defined by what it represents and by characteristic *signature limits*, that are task-specific,
shared with other animals, present in infancy and persistent into adulthood; Spelke lists
objects, places, number, forms, agents and social beings [@spelke2007core; @spelke2022babies].
[Marr:C] Carey's "core cognition" is the output of innate input analysers with rich conceptual
content, which she conjectures is iconic in format [@carey2009origin]. *Status:* whether core
systems are perceptual or conceptual is unresolved, and the camp divides over whether later
flexibility comes mainly from combining their outputs (Spelke) or from building new
primitives out of them (Carey). *Chapters:* 05, 01, 07 (also 00, 02, 03, 04, 13).

**Counterfactual inference (structured).** Inference that supposes an antecedent contrary to
fact, holds the rest of a structured causal or role model fixed, propagates the change to
unobserved consequences and keeps the factual and supposed worlds together; it is distinguished
from a *foregone-outcome representation*, which encodes the value of an unchosen option,
displayed or learned, as one more outcome variable [@byrne2005rational]. [Marr:C/A] (The
inference is defined by what it computes, and behavioural diagnostics are read as showing
whether a structured model is held fixed and updated.) Chapter 07 treats it as the strongest
candidate for a uniquely human inferential operation. *Status:* the animal literature documents
its components but has never tested the operation itself; in human adults four of the five
diagnostics are met, only across separate studies; multi-step propagation has not been shown
without an explicit procedure (only two trained experts following reasoning guidelines are
shown propagating over longer structures), and answers sometimes backtrack to causes.
*Chapters:* 07, 09 (also 04, 12).

**Count list.** See *Bootstrapping*; *Successor function*.

## D

**Dead reckoning.** See *Path integration*.

**Discrete infinity.** The property, taken as the explanandum of biolinguistics, that finite
means yield an unbounded set of discretely distinct, hierarchically structured expressions;
on the Minimalist account it follows from *Merge* applying to its own outputs. [Marr:C]
Huybregts argues that infinite generation cannot be reached by a stepwise extension of a
finite proto-language [@huybregts2019infinite]. *Chapters:* 02.

**Discreteness (D1, D2, D3).** The review separates discreteness of *variables* (D1: distinct
registers, each with its own role), of *values* (D2: finitely many differentiated values per
register) and of the *vehicle* (D3: countable cells, columns or modules); the value
criterion follows Goodman's requirements on notational schemes and Lewis's analysis of the
analog/digital line [@goodman1968languages; @lewis1971analog]. [Marr:A] for D1 and D2;
D3 is [Marr:I] and settles nothing about format, because format is fixed by the state
differences to which downstream operations are sensitive. Magnitude codes meet D1 and fail
D2, the grid code is digit-structured with analog values, and object files give D1 evidence
and contested D2 evidence for the set of indexes. Chapters 04 and 13 draw the same three-way
distinction without the labels. *Chapters:* 00, 03, 05, 08, 13 (also 04).

**Disjunctive syllogism (and exclusion).** The inference "A or B; not A; therefore B".
Inference by *exclusion* selects an option because its alternative has been ruled out, and
two-cup tasks can be solved by avoiding the empty cup without the syllogism; four-cup tasks
separate them [@mody2016emergence; @call2004inferences]. [Marr:A] *Status:* preverbal
infants' looking and pupil responses have been read as the syllogism
[@cesanaarlotti2018precursors], but early success may rest on minimal representations of
possibility without logical structure [@leahy2020acquisition]; Carey finds no good evidence
for a nonlinguistic disjunctive syllogism [@carey2023nonlinguistic], and primates largely
fail the converse inference. *Chapters:* 04, 00, 05 (also 01, 07, 13).

**Dissociation (single and double).** A single dissociation is the impairment of one capacity
with another spared; a double dissociation adds a second patient or group with the reverse
pattern. [Marr:A/I] The inference to separable components requires that damage subtract
components without creating new processes [@shallice1988neuropsychology]; the link runs from a
lesion–behaviour pattern [Marr:I] to separable computations [Marr:A]. A necessity claim, that a
capacity does not need a given system, needs only a well-documented single dissociation, the
capacity spared with the system lost. *Status:* a network simulation produced a double
dissociation without separate modules [@plaut1995double], and Van Orden and colleagues argue
that the inference presupposes modularity [@vanorden2001double]; Davies replies that it is an
inference to the best explanation, strengthened by lesion location and converging methods
[@davies2010double]. The developmental double dissociation once offered for a grammar module
has not survived intact (see *Modularity (Fodorian) and
informational encapsulation*). *Chapters:* 13, 07, 10, 01, 02 (also 00, 05, 09).

**Distributed alignment search (DAS).** A method that learns, by gradient descent, a rotation
of a network's activation space so that the variables of a high-level causal model align with
linear subspaces rather than with disjoint sets of neurons, and then tests the alignment
with *interchange interventions* [@geiger2024finding; @wu2023interpretability]. [Marr:A/I]
*Status:* it found structure that neuron-aligned search missed, but a learned rotation is a
learned alignment map, so its results are informative only with the controls that the
*non-linear representation dilemma* requires. *Chapters:* 12.

## E

**E-language.** See *I-language and E-language*.

**Engram.** The physical trace of a memory; in the engram-cell programme, the cells active
during learning whose later reactivation is sufficient for retrieval [@liu2012optogenetic;
@josselyn2015finding]. [Marr:I] In the programme's pivotal experiment, engram cells under
retrograde amnesia induced by a protein-synthesis inhibitor lacked the learning-induced
increases in synaptic strength and spine density, yet their optogenetic activation still
produced retrieval [@ryan2015engram], which Queenan, Ryan, Gazzaniga and Gallistel jointly read
as showing that synaptic strength does not store the information [@queenan2017research]; on
Chapter 08's reading of the synaptic-plasticity sources, those theorists do not share that
reading (see *Synaptic plasticity hypothesis*). *Status:* the programme has mostly tested
categorical content and has not shown how a quantity is written into or read from an ensemble,
so connectivity-based and molecular storage remain undiscriminated. *Chapters:* 08 (also 01,
13).

**Ephemeris function.** The learned function from time of day to the sun's azimuth that a sun
compass requires. Honeybees that had seen the sun only in the late afternoon danced, on an
overcast morning, as if the sun lay about 180 degrees from its evening azimuth
[@dyer1994development]; on Gallistel's reading the learner has an innate function form whose
parameters experience sets [@gallistel2000replacement]. [Marr:C/A] (Behaviour fixes the
function computed; an innate form with learned parameters is a claim about how it is
represented and acquired.) *Status:* the innate form
and landscape-anchored storage are shown, the parametric component awaits a direct test, and
no neural store of the ephemeris has been found. *Chapters:* 03.

**Externalisation.** The mapping of internally generated hierarchical structures onto a
sensory–motor modality (speech or sign), at which linear order is imposed; on the
biolinguistic account it is ancillary to the internal computation that serves thought
[@berwick2016why; @everaert2015structures]. [Marr:C] Chapter 06 treats birdsong as a model of
externalisation, not of *Merge*. *Chapters:* 02, 06, 07 (also 10, 13).

**External symbol.** See *Symbol*.

## F

**Faculty of language, broad and narrow (FLB, FLN).** Hauser, Chomsky and Fitch's distinction
between the faculty of language in the broad sense (sensory–motor and conceptual–intentional
systems plus computational mechanisms for recursion) and in the narrow sense, hypothesised to
include only recursion and the interface mappings and to be uniquely human
[@hauser2002faculty]. [Marr:C] Pinker and Jackendoff challenged the recursion-only hypothesis
[@pinker2005faculty], and Fitch, Hauser and Chomsky replied [@fitch2005evolution]. *Status:*
a research proposal; whether a language lacks embedding does not bear on it, because the
recursion at issue is a property of the procedure [@watumull2014recursion]. *Chapters:* 02,
13 (also 06).

**False-belief task (theory of mind, recursive mentalising).** A test of whether a subject
attributes to another agent a belief that differs from reality: in the unexpected-transfer
paradigm the subject predicts where a character who did not see an object moved will look for
it [@wimmer1983beliefs]. Second-order versions ("John thinks that Mary thinks...") are passed
at about 5 to 7 years, depending on method [@perner1985john; @miller2009children], and
*recursive mentalising* is the attribution of attitudes nested further (see *Attitude-embedding
format*). [Marr:A] *Status:* infant anticipatory-looking false-belief effects failed a
preregistered adult replication and a two-laboratory direct replication [@kulke2018implicit;
@kampis2021twolab], which Baillargeon and colleagues argue need not undercut the original
claims, and violation-of-expectation findings use a different measure
[@baillargeon2018interpreting]. Language models solve canonical vignettes
[@kosinski2024evaluating; @strachan2024testing] but have kept the false-belief answer when a
premise changed and the surface did not (preprint) [@ullman2023large]. Whether false belief is
built by or run in language is set out under *Built by versus run in language*. *Chapters:* 07,
09, 13, 10 (also 00, 01, 05).

**Filler–gap dependency and island.** A filler–gap dependency links a displaced phrase to the
position where it is interpreted (as in *which book* ... *read* __); an island is a structure
that blocks such a dependency. [Marr:C] *Status:* language models trained on adult-directed
text, the smallest on about 90 million tokens, acquired filler–gap dependencies, their
unboundedness and island constraints, with some failures [@wilcox2024using], whereas networks
trained on child-sized corpora did not acquire parasitic gaps or across-the-board extraction
[@lan2024large]; the case for islands is contested. *Chapters:* 02, 10 (also 00, 09, 12).

**Fixed-parameter tractability.** See *Tractable-cognition thesis*.

**FLN, FLB.** See *Faculty of language, broad and narrow*.

**Formality condition.** Fodor's principle that mental processes have access only to the
formal (syntactic) properties of representations, content mattering because syntax is
arranged to mirror semantic relations [@fodor1980methodological]. [Marr:A] It explains how a
mechanism blind to content can be *truth-preserving*, and it is the classical statement of
*substrate independence*. *Chapters:* 00, 01 (also 09).

**Formal versus functional competence.** In Mahowald and colleagues' usage, *formal
linguistic competence* is "the knowledge of rules and statistical regularities of language"
(phonotactics, productive morphology, syntax), and *functional linguistic competence* is the
set of non-language-specific capacities needed to use language in the world (formal
reasoning, world knowledge, situation modelling and social reasoning)
[@mahowald2024dissociating]. [Marr:C] Chapter 10 argues that formal competence in this sense
includes statistical regularities whereas an *I-language* does not, so evidence for formal
competence in a language model is not evidence that it has a grammar. *Chapters:* 10 (also
00, 02, 11).

**Frame problem.** See *Globality and isotropy*.

**Frequency tagging.** A neural method in which words are presented at a fixed rate so that
syllable, phrase and sentence rates differ (about 4, 2 and 1 Hz), and cortical tracking at the
phrase and sentence rates, present only for a language the listener knows, is read as building
of constituents [@ding2016cortical]. [Marr:I] *Status:* a word-level vector model that never
combines words reproduces the spectra [@frank2018lexical], and the method cannot by itself
separate syntactic constituency from rule-based chunking; Chapter 02 rates it weak evidence
for constituency. *Chapters:* 02 (also 00).

**Functioning homomorphism.** Gallistel's definition of representation: a structure-preserving
mapping from a represented domain to a representing system that the animal's behaviour
exploits, as when a brain integrating velocity stands in a functioning homomorphism to
displacement [@gallistel1990organization; @gallistel2009memory]. [Marr:C] Symbols, on this
view, are the physical carriers of information in such a mapping. *Chapters:* 01, 03.

## G

**Generality Constraint.** Evans's constraint on conceptual thought, in the form Beck applies to
analog magnitudes and Chapter 04 states: a thinker who can think that *a* is *F* and that *b* is
*G* can also think that *a* is *G* and that *b* is *F* (roughly, conceptual constituents
recombine freely). [Marr:A] Beck argues that *analog magnitudes* violate it and so carry
non-conceptual content [@beck2012generality]; Chapter 04 uses cross-domain recombination as its
test for animals. *Chapters:* 04, 13.

**Geometric regularity effect.** The finding that humans detect an intruder much more easily
among regular quadrilaterals (right angles, parallel sides, symmetry) than irregular ones, in
every human group tested, whereas baboons showed no effect after training
[@sablemeyer2021sensitivity]. [Marr:A] Dehaene's group reads it as the mark of a discrete,
compositional shape code. *Status:* offered as "a putative signature of human singularity",
it must now be restated as a graded human advantage. Two trained crows detected intruders
better with greater regularity from their first test trials, with larger deviants than in the
baboon study [@schmidbauer2025crows], although a preprint re-analysis by the authors of the
original contrast found the crows fitted by a perceptual model, not the symbolic one
[@sablemeyer2025response]; macaques and baboons carried reliable weights on a Euclidean model
[@li2026continuity]; and the model-comparison diagnostic is itself under strain, since large
vision networks predicted human performance better than the symbolic model in some tasks
[@pajot2026neural]. *Chapters:* 06, 07 (also 01, 03, 04, 13).

**Geometric reorientation.** The use of the shape of an enclosure to recover heading after
disorientation; rats and young children make rotational errors, choosing the geometrically
equivalent corner despite distinctive features, which Cheng attributed to "a purely geometric
module" [@cheng1986purely; @hermer1994geometric]. [Marr:A] *Status:* the evidence supports a
specialised, early-available computation over boundary geometry but refutes strict
encapsulation, since chicks, fish and monkeys also use features. In adults, verbal
shadowing was reported to block the conjunction of landmark and geometry
[@hermervazquez1999sources], but the effect depends on instructions and room size
[@ratliff2008language], and people with severe aphasia conjoined them like controls
[@bek2010language]; this necessity evidence is convergent but thin in each line.
*Chapters:* 03, 05, 07, 13 (also 01, 10).

**Globality and isotropy (frame problem, invariance thesis).** Fodor's two properties of central
belief fixation: it is *Quinean* or global (confirmation depends on properties of the whole
belief system, such as simplicity) and *isotropic* (anything may be relevant to anything); since
classical computation is sensitive only to local syntax, he argued that central cognition
resists classical computation [@fodor1983modularity; @fodor2000mind]. [Marr:C] The argument
joins a computational claim (the function computed depends on the whole belief set) to an
algorithmic one (classical processes access only local syntax) [Marr:C/A]. Fodor also used the
*frame problem* to support isotropy: originally the logical problem of stating an action's
effects without listing its non-effects [@mccarthy1969philosophical], recast as the problem of
determining what is relevant to update [@dennett1984cognitive]. The *invariance thesis*, widely
accepted but not a theorem, holds that complexity classes are preserved up to a polynomial
factor across reasonable models of computation, networks included [@frixione2001tractable;
@vanrooij2003tractable]. [Marr:C] *Status:* complexity results formalise globality for specific
problems, such as abduction and coherence maximisation [@bylander1991computational;
@thagard1998coherence], and by the invariance thesis such limits bind every architecture, not
only a classical one; isotropy remains unformalised. The logical frame problem is widely
regarded as solved, the epistemological one is not, and there is no complexity proof of the
frame problem as such [@shanahan2016frame] (see *Tractable-cognition thesis*). *Chapters:* 01,
13 (also 00).

**Global neuronal workspace.** A proposed architecture of long-distance neurons that, when
mobilised into a coherent state, make one representation available to many specialised
processes, said to be needed for novel combinations of operations [@dehaene1998neuronal;
@dehaene2001towards]. [Marr:A/I] (The algorithmic role of broadcast is assigned to identified
long-range neurons.) It enters this review only as a candidate domain-general
medium for *massive modularity* debates (charter §4.3). *Status:* a preregistered adversarial
test of it as a theory of conscious access confirmed some predictions and not others
[@cogitate2025adversarial]; its proponents reply that the design could not test the theory's
central claim [@naccache2025gnw]. The test did not ask whether broadcast is needed for
cross-domain combination. *Chapters:* 13, 01.

**Grid cells (grid code).** Medial entorhinal neurons that fire at the vertices of a
triangular lattice tiling the environment [@hafting2005microstructure]. They form a few
discrete modules [@stensola2012entorhinal], each module's population state lies on a
continuous torus [@gardner2022toroidal], and theoretical analyses show the combined code to be
combinatorial in capacity and error-correcting [@fiete2008grid; @sreenivasan2011grid]: an
analog-valued but digit-structured code. [Marr:A/I] The modules and toroidal states are
recorded; capacity and error correction are derived from the code's structure, not measured
in its readout. *Status:* the digit-structured reading holds, if at all, for movement on open
surfaces; the generating mechanism and periodicity in three dimensions are contested.
*Chapters:* 03, 08, 00 (also 13).

**Grokking.** Abrupt generalisation by a network trained far past the point of fitting its
training data. [Marr:A/I] Small transformers that grokked modular addition were fully reverse
engineered (see *Mechanistic interpretability*) [@nanda2023progress]; transformers learned
implicit two-hop composition and comparison over stored facts only through grokking, and then
generalised out of distribution for comparison but not for composition [@wang2024grokking]; and
vanilla transformers trained very long generalised hierarchically ("structural grokking")
[@murty2023grokking]. The review reads it as one route by which training finds exact discrete
procedures in continuous hardware, the link being that the procedure is identified in the
weights by analysis and ablation; but one task yields different algorithms in different networks
[@zhong2023clock], and independent analyses of one group-composition problem disagreed
[@stander2024grokking]. *Chapters:* 12, 09.

## H

**Head-direction cell.** See *Ring attractor*.

**Hierarchical generalisation.** See *Poverty of the stimulus*.

## I

**Iconic format.** A format in which a representation encodes features holistically and lacks
a canonical decomposition into discrete constituents, so that one feature (say, shape) cannot
be deleted while the rest (say, colour) is left intact [@fodor2007revenge;
@quiltydunn2023best]. [Marr:A] It contrasts with *discursive* (language-like) format. Carey
conjectures that core cognition is iconic [@carey2009origin]; Block holds that perception is
iconic and that the language-like evidence concerns perceptual working memory
[@block2023perception]; Quilty-Dunn and Green argue for perceptual pluralism with discursive
*object files* [@quiltydunn2020perceptual]. *Chapters:* 00, 01, 13 (also 05, 07).

**Identity detector.** See *Same/different relations*.

**I-language and E-language.** An I-language is an internal, individual and intensional
generative procedure that pairs hierarchical structures with sound and meaning; an E-language
is a set of utterances considered apart from any mind [@chomsky1986knowledge]. [Marr:C]
Corpora and string statistics bear on E-language; acquisition, judgements of possibility and
neural recruitment bear on I-language. An I-language is not an algorithm in Marr's sense,
since it has no temporal properties, so neural tests of it must pass through a theory of
parsing or production. *Chapters:* 02, 10 (also 05, 07, 13).

**Impossible language.** In Moro's sense, a logically possible rule system that no human
grammar instantiates and that the language faculty does not acquire, paradigmatically a rule
stated over linear positions or word counts rather than over hierarchical constituents
[@moro2008boundaries; @moro2016impossible]. [Marr:C] *Status:* behaviourally, only a word-counting
rule defeated every learner tested, in a small study [@smith1993learning]; adults learned other
"unreal" rules stated over linear order, including count-based ones, to high accuracy, though
more slowly and without the *Broca's area* increase seen for real rules, so the clearest human
contrast is neural [@musso2003broca] [Marr:I]; language
models learned count-based rules more slowly than structure-based ones
[@kallini2024mission]. The popular claim that models learn possible and impossible languages
"with equal facility" is false, while the narrow form (an asymmetry between matched
constituency-based and count-based non-adjacent dependencies) has not been tested in models or
in humans. *Chapters:* 10, 02 (also 09).

**Incommensurability.** The term has two unrelated uses in the review. (1) In Carey's account of
conceptual change, successive conceptual systems are *locally incommensurable* when the later
contains concepts not expressible in the earlier, built by differentiation, coalescence or
change of ontological kind, as distinct from *enrichment*, new beliefs over existing concepts
[@carey1991knowledge; @carey2009origin] [Marr:C]; Rips and Hespos ask why systems linked by a
bootstrapped translation are incommensurable at all [@rips2011rebooting] (see *Bootstrapping*).
(2) Poeppel and Embick's *ontological incommensurability* problem is that linguistic primitives
(features, Merge, phrases) may not map onto neural primitives (neurons, oscillations, columns);
with the *granularity mismatch* it is an obstacle to any *linking hypothesis* between
linguistics and neuroscience [@poeppel2005defining; @poeppel2012maps] [Marr:C/I]. *Chapters:*
07, 13 (sense 1); 02, 01, 08 (sense 2).

**Indirection.** Storage of an address (a pointer) in place of content, so that a variable is
bound to a value by reference and fillers can be held separately from roles. In a
prefrontal–basal ganglia model one prefrontal "stripe" holds a pointer that gates another
[@kriete2013indirection], and a network with an external key–value memory generalised learned
rules to novel entities [@webb2021emergent]. [Marr:A/I] (The models assign the algorithmic role
of a pointer to identified network components.) Gallistel's *read/write memory*
requires indirection (storing an address as a value). *Status:* indirection preserves
*role–filler independence* in models, but no neural signature specific to it is confirmed, and
Chapter 03 finds it untested in the animal calculators. *Chapters:* 08, 12 (also 00, 03).

**Inductive bias.** The preferences of a learner that decide which hypothesis it adopts when the
data fit more than one. [Marr:A] The review's linking inference is that the generalisation a
learner reaches from given input, such as a linear or a hierarchical rule on ambiguous data, is
evidence about its inductive bias [Marr:C/A] (see *Poverty of the stimulus*). Griffiths, Kumar
and McCoy separate inductive biases from representations: a model whose structured biases fit
behaviour does not show that the learner's representations are so structured, an inference that
"problematically crosses levels of analysis" [@griffiths2023hazards] [Marr:C/A]. Four-year-olds'
failure at relational matching was reversed by eight trials of training that changed their
inductive biases [@kroupin2022find], so some animal failures may reflect bias rather than
incapacity, a possibility untested in animals. *Chapters:* 02, 10, 09 (also 00, 01, 04, 13).

**Inferential promiscuity.** Stich's term for the availability of beliefs, unlike subdoxastic
states, for inference with an unlimited range of other beliefs [@stich1978beliefs];
Quilty-Dunn, Porot and Mandelbaum make it one of the six *language of thought* properties,
as automatic inference by rules built into the architecture, independent of natural language
[@quiltydunn2023best]. [Marr:C/A] The behavioural diagnostic is the same inference whatever
the content; reading content-invariance as evidence of a form-driven procedure requires
calibration against human performance, since humans also reason better when content supports
the inference. *Chapters:* 00, 07 (also 01, 09, 12).

**Informativeness.** In Gallistel and colleagues' account of conditioning, the information
that a conditioned stimulus carries about the timing of the unconditioned stimulus, a
timescale-invariant quantity that governs the speed of acquisition; in pigeon autoshaping,
acquisition depends on the ratio of intertrial interval to trial duration, not their absolute
values [@gibbon1977trial; @balsam2009temporal; @ward2013information]. [Marr:C] The target is
contiguity-based associative learning, in which a connection strength grows trial by trial
with stimulus pairing. *Status:* the quantitative argument mostly holds, with unresolved
exceptions; the further claim that individual learning curves are steps is contested and
partly revised by Gallistel. Informativeness is an information-theoretic measure and in scope
(charter §4.1). *Chapters:* 03 (also 08).

**Interchange intervention (IIA, IIT).** The basic experiment of *causal abstraction*: run the
network on a base input, overwrite a candidate internal representation with the value it takes
on a source input, and check whether the output changes as the high-level model predicts when
the aligned variable is overwritten the same way [@geiger2025causala]. [Marr:A/I]
*Interchange intervention accuracy* (IIA) is the share of such interventions on which the
network's output matches the high-level model's counterfactual output; *interchange
intervention training* (IIT) trains a network to match those outputs
[@geiger2022inducing]. *Status:* no source states an IIA threshold above which "implements" is
licensed, so implementation claims are graded. *Chapters:* 12 (also 00, 10).

**Interfaces (conceptual–intentional, sensory–motor).** In the Minimalist Program, the two
systems to which the outputs of *Merge* are mapped: the conceptual–intentional interface
(thought and interpretation) and the sensory–motor interface (speech or sign), reached by an
ancillary mapping at *externalisation* [@chomsky1995minimalist; @everaert2015structures;
@berwick2016why]. [Marr:C] The Strong Minimalist Thesis treats language as an optimal solution
to interface conditions (Chapter 02), and the faculty of language in the narrow sense is
hypothesised to comprise only recursion and the interface mappings [@hauser2002faculty]. A rival
usage: in Jackendoff's Parallel Architecture, phonology, syntax and semantics are separate
generative components linked by interface rules, so interfaces connect several generative
systems rather than receive the output of one [@jackendoff2002foundations] [Marr:C/A] (the
architecture states both what is generated and how the components interact in processing). A
third use: Hauser's "promiscuous interfaces", mappings that combine representations from
different domains, are one of his four proposed uniquely human capacities, stated in a
non-peer-reviewed essay [@hauser2009possibility]. *Chapters:* 02, 06, 13 (also 07).

**Intermediate tokens.** See *Chain of thought*.

**Interval timing (scalar variability).** The storage and use of durations, rates and times of
day as magnitudes whose variability grows in proportion to the timed interval (a form of
Weber's law), so that response distributions superpose when rescaled and decisions use ratios
of remembered to elapsed time [@gibbon1977scalar]. [Marr:A] Scalar properties show
systematic exceptions; whether interval timers have an innate architecture is assumed rather
than tested in the sources reviewed. See also *Purkinje cell interval memory*. *Chapters:* 03,
08, 13 (also 01, 04).

**Invariance thesis.** See *Globality and isotropy*.

## L

**Language network.** A left fronto-temporal set of regions, defined in each participant by the
contrast between sentences and nonword lists, that responds little or not at all to arithmetic,
working memory, cognitive control or music [@fedorenko2011functional; @fedorenko2016language].
[Marr:I] It is separable from the *multiple-demand network* and the *theory-of-mind network*.
*Status:* the claim that reasoning does not require it is a necessity claim graded by evidence
that is thin for each capacity (for deduction, one stimulation study of 15 adults and two
aphasic patients given no purely deductive task [@coetzee2022dissociating; @kean2026evidence]),
while in a group of 107 left-hemisphere stroke patients those with aphasia were
disproportionately impaired on relational matrix items [@baldo2010relational]; the imaging
record on deduction is contested. *Chapters:* 10, 07, 13, 02 (also 00, 01).

**Language of thought (LoT).** The hypothesis that thought is carried out in a mental
medium, distinct from any natural language, whose representations have combinatorial syntax
and semantics and whose processes are sensitive to that structure [@fodor1975language;
@fodor1988connectionism]. [Marr:A] The revival by Quilty-Dunn, Porot and Mandelbaum treats
the LoT as a cluster of six properties (discrete constituents, *role–filler independence*,
predicate–argument structure, logical operators (discrete constituents for NOT, AND, OR and
IF that support operations sensitive to logical form alone), *inferential promiscuity* and
abstract
conceptual content), none necessary, evidenced by their co-occurrence across independently
probed systems, and allows several LoTs alongside iconic, analog and map-like formats
[@quiltydunn2023best]; Dehaene and colleagues hypothesise several domain-specific languages of
thought [@dehaene2022symbols]. *Status:* no analysis of whether the six properties co-occur
more often than chance was located, and commentators doubt that the cluster discriminates an
LoT from other formats [@attah2023evidence]; discrete logical operators in infants and animals
are unestablished (see *Disjunctive syllogism*) [@carey2023nonlinguistic]. *Chapters:* 01, 00,
13, 07 (also 04, 05, 06, 12).

**Large reasoning model (LRM).** See *Reasoning model*.

**Linking hypothesis.** A stated inference that connects a claim at one Marr level with
evidence at another, such as an alignment map plus interventions (algorithm to network) or
an error signature (behaviour to algorithm). Embick and Poeppel classify links between
linguistic theory and neural data as correlational, integrated or explanatory
[@embick2015towards], and Poeppel and Embick name the granularity mismatch between their
units [@poeppel2005defining]. [Marr:C/A/I] The review requires one for every claim that
crosses levels, since model fit, neural location and unconstrained alignment maps each fail,
alone, to identify an algorithm [@griffiths2023hazards; @jonas2017could]. *Chapters:* 00, 08,
12, 02 (all chapters).

**LLM-Modulo.** Kambhampati and colleagues' "Generate-Test-Critique" framework, named after
SAT Modulo Theories, in which a large language model generates candidate plans inside a loop
of critics: sound *hard critics* (for planning, a plan validator) check correctness, soft
critics check style, and a meta-controller turns critiques into the next prompt
[@kambhampati2024position]. [Marr:C/A] Its guarantee is stated exactly: the system is sound
relative to its hard critics' models and incomplete, since success depends on the generator
proposing a valid candidate; nothing verifies that the formal model matches the problem as
posed. *Chapters:* 11 (also 00, 09).

**Logical operators.** See *Language of thought*.

**Long-term potentiation (LTP).** See *Synaptic plasticity hypothesis*.

## M

**Marr's levels.** Marr's three levels of analysis: the computational theory (what is
computed, why it is appropriate, and the logic of the strategy), representation and algorithm
(in which format and by which procedure), and hardware implementation [@marr1982vision].
[Marr:C/A/I] The review tags every substantive claim with its level and states the linking
inference whenever a claim crosses levels. Pylyshyn's symbol level and Newell's knowledge
level correspond only roughly to Marr's (see *Strong equivalence*), and Churchland and
Sejnowski's challenge to level autonomy is read as epistemic: neural data constrain the
search for an algorithm without denying that it can be specified apart from its realisation.
*Chapters:* 00, 01 (all chapters).

**Massive modularity.** The thesis that the mind, central cognition included, consists
largely of specialised computational systems [@pinker1997mind; @sperber1994modularity;
@carruthers2006architecture]. [Marr:A] Fodor objected that something domain-general must
still route inputs to modules [@fodor2000mind]; Samuels's "Library Model", a general processor
over innate domain-specific bodies of information, fits the evolutionary arguments as well
[@samuels1998evolutionary]. Its main experimental support, the social-contract effect in the
Wason selection task, recurs across studies and cultures [@cosmides1989logic], but the
inference to a cheater-detection module is contested [@sperber1995relevance] and defended
[@fiddick2000interpretation]. *Status:* Chapter 13 reads the record as supporting a mixed
architecture, with the origin of specialisation open. *Chapters:* 13, 01.

**Mechanistic interpretability (discovered circuit).** The reverse engineering of a trained
network's internal computation into components (attention heads, neurons, subspaces) and their
interactions, a *circuit*, tested by targeted ablation and intervention. Geiger and colleagues
show that its standard methods (activation and path patching, causal tracing, sparse
autoencoders, *distributed alignment search*) are special cases of *causal abstraction*, and
state that it targets Marr's algorithmic level [@geiger2025causala]. [Marr:A/I] The link
between levels is an alignment of network components with the variables of a candidate
algorithm, tested by intervention. In small transformers trained on modular addition a full
algorithm (discrete Fourier transforms turning addition into rotation) was read off weights and
activations [@nanda2023progress]. *Status:* one function yields different algorithms across
training runs, so an analysis identifies *an* algorithm in *a* network [@zhong2023clock];
discovery methods are calibrated against *compiled transformers*. *Chapters:* 12 (also 01, 09,
10, 11).

**Mental logic and mental models.** Two symbolic accounts of human deduction that agree on a
structured format and disagree on the procedure: *mental-logic* theories posit inference
schemas, including natural deduction with variables, over sentence-like representations
[@rips1994psychology; @braine1998mental]; *mental-model* theory posits structured, iconic
representations of possibilities [@johnsonlaird2010mental; @khemlani2018facts]. [Marr:A]
*Status:* a meta-analysis of twelve theories of the syllogism over six datasets found none
adequate [@khemlani2012theories], and localisation cannot decide a format question, so the
debate is unresolved. *Chapters:* 13, 07.

**Mental program and minimum description length (MDL).** In Dehaene and colleagues' account, a
mental program is an expression in one of several internal languages of thought, each
discretising a domain with a few primitives composed recursively; the psychological complexity
of a stimulus tracks its minimum description length, the length of its shortest expression in
that language [@dehaene2022symbols; @amalric2017language; @planton2021theory]. [Marr:C/A]
(Complexity measured in behaviour is predicted from expression length in a hypothesised internal
language.) MDL is an information-theoretic measure and in scope (charter §4.1). *Status:* the
format claim is well supported behaviourally; imaging shows regularity features but not their
composition, and uniqueness to humans is graded rather than categorical. *Chapters:* 07, 01, 06
(also 00, 13).

**Merge (External, Internal).** The Minimalist structure-building operation that "just forms
the set containing X and Y", leaving both unchanged, and reapplies to its own outputs,
yielding unbounded hierarchy, with linear order imposed only at *externalisation*
[@chomsky1995minimalist; @everaert2015structures]. [Marr:C] *External Merge* combines
distinct objects ({read, that book}); *Internal Merge* re-merges a term of an object ({which
book, John read which book}) and is the source of displacement. It is a computational-level
hypothesis that fixes no algorithm, so neural "merge" signatures index a parser's operations,
not Merge itself. *Status:* only linguistic argument distinguishes External from Internal
Merge, and its uniqueness to humans is unrefuted partly because it is defined where sequence
data cannot reach. *Chapters:* 02, 06, 13, 07 (also 08, 10).

**Meta-learning for compositionality (MLC).** Lake and Baroni's method of training a standard
transformer on a stream of instruction-learning episodes, each generated from a different
grammar; the resulting model matched or exceeded human systematicity and error patterns on a
novel instruction task, which its authors present as meeting Fodor and Pylyshyn's challenge
[@lake2023human]. [Marr:C/A] Behaviour is read as evidence about procedure by the linking
inference that dependence on the meta-training distribution, which the target rules ignore,
counts against a procedure over variables. *Status:* a peer-reviewed re-test found that the
model struggles with rules slightly outside its meta-training distribution and behaves
unsystematically on many within-distribution problems, so the challenge "remains unmet"
[@goodale2026fodor]; a preprint position paper argues that MLC succeeds only under a narrow
definition of the meta-learning set-up [@woydt2025fodor]; no reply by Lake and Baroni was
located. The review adds, as its own
inference, that explicit grammars generate the meta-training episodes, so a symbolic
generator supplies the systematicity. *Chapters:* 09, 13 (also 00, 01).

**Modularity (Fodorian) and informational encapsulation.** Fodor's division of the mind into
input systems (perception, sentence parsing) that are domain-specific, mandatory, fast,
*informationally encapsulated* (unable to consult most of what the organism believes) and
shallow in output, and central systems for belief fixation that are not [@fodor1983modularity].
[Marr:A] This is Fodor's usage. Rival usages are weaker: Coltheart makes domain specificity the
one defining property [@coltheart1999modularity], and massive modularists mean specialised,
dissociable systems that need not be encapsulated, arguing that critics attack properties they
never required [@barrett2006modularity]. *Status:* in the review's evidence encapsulation is
graded, not strict (see *Geometric reorientation*, *Specialised calculator*), and the
developmental double dissociation once offered for a grammar module has not survived.
*Chapters:* 13, 01 (also 02, 03, 05).

**Multiple-demand (MD) network.** Frontal and parietal regions that respond across many
demanding tasks (arithmetic, working memory, inhibition), often directly beside
language-selective regions [@duncan2010multiple; @fedorenko2013broad]. [Marr:I] In 80
patients, damage weighted towards these regions, but not towards language regions, predicted
loss of fluid intelligence [@woolgar2018fluid]. *Chapters:* 10, 13 (also 01, 07).

**Mystery Blocksworld.** A version of the Blocksworld planning domain in which actions and
predicates are renamed ("pickup" becomes "attack") while the domain model stays identical for
a classical planner; GPT-4 solved 1 of 600 instances zero-shot, against 210 of 600 in the
original domain [@valmeekam2023planning]; the renamed domain is part of the PlanBench suite,
whose paper reports the one-shot counterpart, 26 against 206 of 600 [@valmeekam2023planbench].
[Marr:C/A] The collapse is
evidence about procedure, not merely difficulty, by the linking inference that a procedure over
the domain model would ignore names. *Status:* no human baseline on the renamed domain was
collected; the reasoning model o1-preview solved 52.8% of Mystery instances against 97.8% of
standard ones (preprint) [@valmeekam2024llms], narrowing but not closing the gap. *Chapters:*
11, 09.

## N

**Neurosymbolic architecture.** A system that couples a trained network with a component whose
operations are discrete, formally specified and applied uniformly to every input of the right
type: a plan validator, classical planner, theorem prover, satisfiability-modulo-theories
solver, proof-assistant kernel, program interpreter or search over a formally defined state
space (Chapter 11's definition). [Marr:A] The taxonomies of Kautz and of Garcez and Lamb
classify engineering architectures, not theories of the mind [@kautz2022third;
@garcez2023neurosymbolic]. *Status:* in every system reviewed an explicit symbolic module, not
neurally implemented symbols, carries the guaranteed step, relative to a formal statement whose
translation from the problem as posed nothing verifies (see *Truth preservation*, *Soundness
and completeness*); natural-language olympiad proofs that replace the checker with learned
self-verification are the most direct challenge, but they are mostly not peer reviewed and
carry no guarantee. *Chapters:* 11 (also 00, 09).

**Nomological necessity (of systematicity).** Fodor and McLaughlin's requirement that an
architecture make systematicity a lawful consequence of its structure, not a property it
merely permits; an architecture that only permits it does not explain it
[@fodor1990connectionism]. [Marr:C/A] (A lawful pattern of capacities must follow from how the
architecture's representations are structured.) It is the symbolic camp's criterion against learned
systematicity that depends on training regimes. *Status:* Aizawa argues that the standard is so
high that classicism fails it too [@aizawa1997explaining]; no classicist reply addressed to
that article was located. *Chapters:* 00, 01 (also 09, 12, 13).

**Non-linear representation dilemma.** Sutter and colleagues' result that, if alignment maps
in *causal abstraction* are unconstrained, any network that solves the task can be mapped to
any algorithm for it with perfect *interchange intervention* accuracy under five stated
assumptions (an existence proof, with no guarantee that the map is learnable or
generalises); non-linear maps aligned randomly initialised networks with algorithms for
tasks they could not perform [@sutter2025nonlinear]. [Marr:A/I] (An alignment map relates a
network's activations to an algorithm's variables.) Geiger, Harding and Icard reply that
implementation claims are explanatory only under constraints on admissible maps motivated
by prediction on unobserved inputs [@geiger2025causalb], so the map class is part of the
hypothesis. With disjoint training and test names, no alignment was found for the randomly
initialised model, whereas the trained model still aligned, perfectly with non-linear maps
and reasonably well with linear ones. *Chapters:* 12 (also 00, 13).

**Number neurons.** Neurons tuned to a preferred numerosity, with tuning that abstracts over
modality and format when area, density and shape are controlled, found in monkey prefrontal
and parietal cortex and in the independently evolved pallium of crows
[@nieder2002representation; @ditz2015neurons]. [Marr:I] Reading them as variable-like states
is an algorithmic inference [Marr:A/I]: they are the strongest implementational evidence for
such states in non-human brains, but their format is graded tuning and they leave storage and
role binding open. *Status:* number-tuned units reported in trained and untrained artificial
networks [@nasr2019number; @kim2021visual] challenge the inference from tuning to an innate
code; re-tests weaken that challenge without removing it, and support the conclusion that
tuning alone does not diagnose a symbolic code. *Chapters:* 04 (also 08).

## O

**Object file (visual index, FINST).** A mid-level representation that picks out an
individual by spatiotemporal continuity and binds its features to it, so that the individual
can be tracked through changes in its features [@kahneman1992reviewing; @pylyshyn1989role;
@green2021object]. [Marr:A] An index that survives the loss of its features is evidence for a
discrete variable (D1) [@kibbe2011infants]; a ratio-independent limit near three items with
all-or-none loss is evidence for discrete values (D2) of the set of indexes
[@feigenson2005limits; @rouder2008assessment]; and load signals that count individuals whatever
their features fit bare pointers [@thyer2022storage]. *Status:* the D2 reading is contested by
continuous-resource models of working memory [@bays2008dynamic]; Block holds that this
evidence concerns perceptual working memory, not perception [@block2023perception].
*Chapters:* 05, 08, 00 (also 01, 04, 13).

**Object tracking system (OTS; parallel individuation).** The core system that represents
small sets exactly through a few (about three or four) object indexes held in parallel,
without a symbol for cardinality; its signature limit depends on set size, not ratio
[@feigenson2004core; @carey2009origin]. [Marr:A] In Carey's account it supplies the content
of the first number words. *Status:* in animals it is supported in birds and fish but is
task-dependent, and in primates rests mainly on one laboratory's semi-free-ranging paradigm,
without independent replication [@hauser2000spontaneous]; trained rhesus monkeys and great
apes show ratio dependence with no small-number discontinuity [@cantlon2006shared;
@hanus2007discrete], and continuous-resource models contest the item limit itself (see *Object
file*). *Chapters:* 05, 04, 07 (also 13).

**Out-of-distribution generalisation (training space).** Generalisation to inputs outside the
training space: roles, structures, lengths or feature values that never occurred in training.
Marcus's distinction between interpolation inside and extrapolation outside the training space
underlies the symbolic camp's diagnostic, since a procedure over variables is indifferent to
whether a role or structure was trained [@marcus1998rethinking; @lake2018generalization].
[Marr:C] Results bear on procedures through that linking inference [Marr:C/A]. This is
Marcus's sense; in machine-learning usage the term covers any shift between training and test
distributions, and for pretrained models whose training data are unknown a value novel to a
benchmark may lie inside the training space, so out-of-distribution status is estimated by
construction rather than verified; a preprint reports that such uncontrolled lexical exposure
inflates compositional-generalisation scores [@kim2022uncontrolled]. Chapter 09
argues that the symbolic criteria for reasoning converge on one test: behaviour invariant to
a rule's variable values and to irrelevant change, degrading only with the algorithm's own
complexity. *Chapters:* 09, 00, 01, 12 (also 10, 11).

## P

**Parallel individuation.** See *Object tracking system*.

**Path integration (dead reckoning).** Computing position from a running sum of self-motion,
by integrating compass direction with a distance measure into a home vector (the
straight-line displacement from the start) [@muller1988path; @gallistel1990organization].
[Marr:C] Desert ants measure distance by stride integration, so ants on stilts overshoot the
nest [@wittlinger2006ant], and the systematic errors of the ant's approximation identify its
algorithm [Marr:A]. *Status:* the clearest behavioural case of a stored quantity with
appropriate operations; in mammals the same computation runs on a different algorithm, a
hippocampal–entorhinal system with *grid cells*. In birds path integration is reported only at
short range and early in development, each by one laboratory, while experienced birds home by
a map and first-time migrants run an inherited vector (see *Vector calculator and map
calculator*). *Chapters:* 03, 08 (also 00).

**PDDL and VAL (plan validation).** The Planning Domain Definition Language writes down a
classical planning domain (action schemas with preconditions and effects) and problem (initial
state and goal); VAL checks a plan against PDDL semantics [@fox2003pddl21; @howey2004val].
[Marr:C] Because plan existence for propositional STRIPS planning is PSPACE-complete while
checking a given plan only requires simulating it, verification is easier than generation as
a property of the problem [@bylander1994computational]. Validator-decided tasks are what make
planning a diagnostic test bed (see *LLM-Modulo*, *Mystery Blocksworld*). *Chapters:* 11.

**Physical symbol system hypothesis.** Newell and Simon's thesis that "a physical symbol
system has the necessary and sufficient means for general intelligent action", where symbols
are physical patterns occurring as components of expressions, and processes create, modify,
copy and destroy expressions [@newell1976computer]. [Marr:C/A] Penn, Holyoak and Povinelli
argue that animals approximate only its lower rungs (see *Relational reinterpretation
hypothesis*). *Chapters:* 01, 00 (also 04, 07).

**PKMζ.** Protein kinase M zeta, proposed by the synaptic-plasticity camp as the molecule that
maintains late-phase long-term potentiation and long-term memory despite protein turnover.
[Marr:I] *Status:* knockout mice lacking it showed normal learning and memory, and the
inhibitory peptide used in earlier erasure experiments still reversed long-term potentiation in
them [@volk2013pkm]; its proponents answer
with compensation by a related isoform [@tsokas2016compensation] and evidence that its
interaction with the anchoring protein KIBRA maintains memory [@tsokas2024kibra].
*Chapters:* 08.

**Pointer.** See *Indirection*; *Object file*.

**Poverty of the stimulus (POS; hierarchical generalisation).** The argument that the constraint
that rules refer to hierarchy is not learned, because the decisive evidence is absent or too
rare in children's input (the data premise) and a learner without a hierarchical bias would fail
(the learner premise) [@chomsky1980rules; @pullum2002empirical; @legate2002empirical]. [Marr:C]
The learner premise is tested by *hierarchical generalisation*: whether a learner trained on
data consistent with both a linear and a hierarchical rule (as in English yes/no question
formation, where the main-clause auxiliary is fronted) adopts the hierarchical one. The linking
inference is that the rule a learner adopts on ambiguous data reveals its inductive bias
[Marr:C/A]. *Status:* the data premise remains disputed. Most sequential networks generalised
linearly and only tree-structured models showed a consistent hierarchical bias
[@mccoy2020syntax]; in one study, networks trained at about a child's input favoured the
linear rule [@yedetore2023poor], with a partial, contested exception showing a majority, not consistent,
hierarchical preference [@mueller2023plant]. The learner premise has grown stronger for most
learners and constructions tested at child scale [@yedetore2023poor; @lan2024large] but is
contested at its edges [@wilcox2024using; @mueller2023plant], and pretrained models and
transformers trained far past fitting their data generalised hierarchically, with more data than
children receive [@mueller2022coloring; @murty2023grokking]. *Chapters:* 02, 10, 09 (also 00).

**Probe (probing classifier).** A classifier trained to read a property from a network's
activations; high accuracy shows that the information is decodable, not that the network uses
it, and expressive probes reach high accuracy on control tasks with random labels
[@hewitt2019designing]. [Marr:A/I] (A probe asks whether an algorithmic variable can be decoded
from activations.) Interventions, not probes, test use (see *Interchange
intervention*). *Chapters:* 12, 10.

**Productivity.** The capacity for unboundedly many thoughts or sentences from finite means,
under a competence–performance idealisation [@fodor1988connectionism]. [Marr:C] Its
behavioural tests are length and depth splits (train short, test long or deep), with
resource-limited rather than structure-limited accuracy expected of an algorithm; in animal
communication, productivity requires combinatorial diversity matching a rule's prediction
rather than rote reproduction. *Chapters:* 00, 01, 06, 09 (also 07, 13).

**Purkinje cell interval memory.** The finding that single cerebellar Purkinje cells, trained
with interneurons blocked and with an unpatterned conditioned-stimulus input, learn a pause in
firing timed to the trained interval, so that the timing mechanism appears "intrinsic to the
cell itself" [@johansson2014memory; @johansson2015activation]. [Marr:I] It is the strongest
support for Gallistel's claim of cell-intrinsic storage of quantities. *Status:* replicated
only within one research network; independent laboratories treat the contribution of
granule-cell network timing as unresolved, and the storing state is unidentified.
*Chapters:* 08, 01, 13 (also 03).

## R

**Read/write memory (addressable).** In Gallistel and King's argument, a memory into which
values can be written, stored indefinitely and later read by address for computations not
anticipated when they were learned, like a Turing machine's tape; they contrast register
architectures that have one with finite-state architectures that carry information forward
only in which state they are in [@gallistel2009memory]. [Marr:C/I] The linking inference runs
from a computational requirement through an algorithmic architecture to an implementational
necessity, and its last step is an engineering argument, not a deduction. *Status:* Chapter 08
finds declining support across its three parts: stored readable quantities (well supported
behaviourally), synaptic weights cannot be those symbols (argument and dissociation, not
proof), and the symbols are intracellular molecules (least supported) [@gallistel2017coding;
@queenan2017research]. *Chapters:* 08, 01, 03, 13 (also 00, 12).

**Reasoning model (large reasoning model, LRM; RLVR).** A pretrained transformer language model
further trained, usually by reinforcement learning, to emit long sequences of intermediate
tokens before answering (Chapter 11's *large reasoning model*). When the reward comes from a
sound symbolic checker (answer match, unit tests or a proof kernel), the training is
reinforcement learning with verifiable rewards (RLVR), generate-and-test with a sound test
[@guo2025deepseekr1; @lambert2024tulu]. [Marr:C/A] (Profiles of success and failure on tasks
are read as evidence about the procedure the model runs.) *Status:* these models are where the
reasoning gap has narrowed most, but whether reinforcement adds procedures or reweights
existing ones is contested: base models beat their RLVR descendants at large numbers of
samples [@yue2025does], whereas prolonged training and a trace-aware metric indicate an
extended boundary [@liu2025prorl; @wen2026reinforcement]. Their intermediate tokens are weak
evidence about the algorithm (see *Chain of thought*), and on planning their success still
collapses as plans lengthen. *Chapters:* 09, 11.

**Recursion.** In the biolinguistic usage, a recursively defined procedure in the Gödel–Turing
sense, so that embedding in a system's outputs is a sufficient but not a necessary diagnostic
[@watumull2014recursion]. [Marr:C] The rival usage, common in comparative and artificial-grammar
work, identifies recursion with self-embedded structure (see *Centre-embedding*) in a system's
outputs or processing. The term's senses (a property of the grammar, of processing operations
and of neural implementation) attach to different Marr levels [@fitch2010three;
@lobina2011recursion]; behaviourally, a recursive procedure requires generalisation to depths
beyond training [Marr:A]. *Chapters:* 02, 06, 07, 13 (also 00, 09, 10, 12).

**Recursive mentalising.** See *False-belief task*; *Attitude-embedding format*.

**Relational matching.** See *Same/different relations*.

**Relational reinterpretation hypothesis.** Penn, Holyoak and Povinelli's thesis that animals
approximate only the lower rungs of a *physical symbol system*: they represent perceptually
grounded first-order relations but not higher-order, role-governed relations systematically
recombinable across domains [@penn2008darwinsa]. [Marr:A] *Status:* unrefuted where it
predicts an absence (cross-domain reuse of role-governed structure has not been shown) and
eroded where it denies animals relational representation, since first-order and some
higher-order relations and within-domain role binding are not uniquely human. *Chapters:*
04, 07.

**Ring attractor.** A recurrent circuit whose stable states form a ring, so that it maintains
a single bump of activity whose position represents an angular variable such as heading; local
excitation with global inhibition enforces a single bump [@kim2017ring; @seelig2015neural].
[Marr:A/I] Persistence of an artificially written bump and an internally organised,
ring-shaped state space are the signatures linking recorded activity to the attractor
algorithm, in the insect *central complex* and in the population activity of rodent
head-direction cells [@taube1990head; @peyrache2015internally; @chaudhuri2019intrinsic].
*Chapters:* 03, 08.

**Role–filler independence.** The property that roles (agent, patient, argument places) are
typed independently of their fillers and that fillers keep their identity across roles: JOHN is
the same constituent as agent or as patient [@quiltydunn2023best]. [Marr:A] It requires
dynamic binding of independent codes, which conjunctive codes violate [@hummel2011getting];
its computational diagnostic is a familiar filler in a role never occupied in training at no
cost (strong *systematicity*) [@hadley1994systematicity], and relational complexity has a soft
limit near four bound roles [@halford1998processing]. It does not require hierarchy: a flat
template mapping positions to roles can meet it [@truswell2017dendrophobia]. *Status:* neural
role codes [@frankland2015architecture] coexist with conjunctive codes, and all the neural
evidence is correlational. *Chapters:* 00, 01, 06, 08, 09, 12 (also 02, 03, 04, 07, 13).

## S

**Same/different relations (relational matching, identity detector).** A first-order relation
holds between items in one display (same, different); a relation between relations is judged in
relational matching-to-sample (choose BB for AA, EF for CD). [Marr:A] In infants, a rule over
*same* was learned but not one over *different* [@hochmann2018infants], which fits an identity
detector, a perceptual primitive, better than a general relational algebra
[@endress2009perceptual]. *Status:* first-order relations are learned from bees to apes, but
non-relational alternatives remain live, since pigeon and baboon responding to multi-icon arrays
tracks display entropy, the variability of the collection [@wasserman2010same]; relations
between relations are robust only in apes, corvids, parrots and trained baboons
[@fagot2011generalized], and spontaneous two-item relational matching in birds, as in hooded
crows trained only on identity matching, is the strongest evidence against a categorical
discontinuity [@smirnova2015crows]. *Chapters:* 04, 05 (also 00, 08, 13).

**Signature limit.** A characteristic limit of a core system that reveals its format, such as
the ratio-dependent discrimination of the *approximate number system* and the set-size limit of
the *object tracking system* [@feigenson2004core; @spelke2007core]. [Marr:A] The format is
inferred from the limit's shape (ratio-dependent decline indicating analog values; a
ratio-independent ceiling with all-or-none loss indicating discrete values). *Status:* the
best-replicated infant effects, though not every core system has a format-diagnosing limit.
*Chapters:* 05 (also 04).

**Soundness and completeness.** A procedure is *sound* relative to a formal model when every
output it returns is correct in that model, and *complete* when it returns a correct output
whenever one exists. [Marr:C] Which component performs the check is an algorithmic question
[Marr:A]. In *LLM-Modulo* the system is sound relative to its hard critics' models and
incomplete [@kambhampati2024position]; in formal theorem proving the proof kernel is the sound
component, on expert-formalised statements [@hubert2025olympiad]. Soundness is always relative
to a formal statement, so it does not cover the translation from the problem as posed (see
*Truth preservation*). *Chapters:* 11 (also 09).

**Specialised calculator.** Chapter 03's term, after Gallistel's "adaptively specialized
learning modules" [@gallistel2000replacement], for a system with (i) domain-specific inputs and
variables, (ii) innately specified function forms whose free parameters experience sets, and
(iii) limited access by other systems. [Marr:C/A] *Status:* the first component is well
supported; the second is shown for some innate forms but assumed rather than tested for the
path integrators and interval timer; the third holds only partially, since desert ants combine
path integration and views by weighted summation [@wehner2016steering]; no such system is known
to compose its variables across domains or recursively. *Chapters:* 03 (also 04, 08).

**Strong equivalence (functional architecture, knowledge level).** Pylyshyn's criterion that
two algorithms are strongly equivalent only if they run on the same *functional architecture*,
the primitive operations and resources, as complexity profiles such as reaction-time curves
reveal [@pylyshyn1984computation]. [Marr:A] Newell's *knowledge level*, whose medium is
knowledge and whose law is the principle of rationality, sits above the symbol level and does
not determine behaviour uniquely [@newell1982knowledge] [Marr:C]. These schemes correspond
only roughly to *Marr's levels*. *Chapters:* 00, 01.

**Structural priming (cross-domain).** Facilitation of a syntactic structure by prior processing
of an analogous structure in another domain, as when bracketed equations were reported to prime
relative-clause attachment [@scheepers2011structural; @vandecavey2016domain]. [Marr:A] It was
cited as evidence for a structure-building code shared by language and other domains. *Status:*
the first large independent replication of the arithmetic-to-language effect failed
[@tooley2026lack]; the replicators do not call the published effects false positives but suggest
that they are smaller and more fragile than reported. Cross-domain priming is therefore
contested, and no verified evidence establishes one syntax shared across domains. *Chapters:*
07, 13 (also 10).

**Structure dependence (c-command).** The property that grammatical rules refer to hierarchical
structure, never to linear position: English yes/no questions front the main-clause auxiliary,
not the linearly first one, and children aged 3 to 5 did not produce structure-independent
errors [@crain1987structure; @everaert2015structures]. [Marr:C] Likewise, negative-polarity
items such as *anybody* need a *c-commanding* licenser (a node c-commands its sister and
everything its sister contains), not merely a preceding one [@everaert2015structures]. It is the
biolinguistic programme's best-supported computational-level claim. *Status:* the child result
is contested by an account attributing occasional errors to surface co-occurrence
[@ambridge2008structure], which concerns the source of structure dependence rather than its
existence; its neural correlates are correlational and partly contested, and whether it is
learned is the subject of the *poverty of the stimulus* argument. *Chapters:* 02, 00, 10, 07, 13
(also 01, 09).

**Substrate independence (multiple realisability).** The multiple realisability of
psychological kinds, which licenses describing an algorithm apart from its hardware
[@fodor1974special]. [Marr:A] It does not deny that symbols are physical; it holds that their
causal role depends on form, not medium (see *Formality condition*). Compiled transformers and
distinct trained circuits for one function confirm multiple realisability in engineered
systems [@lindner2023tracr; @zhong2023clock] [Marr:A/I], but the algorithm found in one system
need not be the one another uses. *Chapters:* 00, 01 (also 12).

**Successor function (cardinal principle, knower levels).** The rule that every number *n* has
a next number *n* + 1, named by the next word of the count list. [Marr:C] It differs from the
*cardinal principle*, that the last word of a count denotes the cardinality of the counted set.
In the Give-a-Number task children learn the exact meanings of "one", "two" and "three" or
"four" one at a time (subset-knower levels) over many months before they grasp the cardinal
principle (cardinal-principle knowers) [@wynn1990children; @wynn1992children] [Marr:A], and
grasping it does not yet give the successor function [@davidson2012learning]. Children
generalise the successor function to all numbers, and judge that every number has a
successor, at about 5.5 to 6 years, roughly two years after the cardinal principle
[@cheung2017infinity]; Carey and Barner now locate it in the productive
structure of the count list and in exact counting algorithms that also implement Hume's
principle (one-to-one correspondence guarantees equal number) [@carey2019ontogenetic] [Marr:A].
*Status:* no animal has been shown to induce it. *Chapters:* 07, 04 (also 13).

**Symbol.** In this review, an internal vehicle: a discrete physical token whose causal role in
computation depends on its form, which processes compose into expressions and create, copy and
transform [@newell1976computer; @fodor1980methodological], and which carries information
forward in time [@gallistel2009memory]. [Marr:A] "Symbolic" names a bundle of separable
properties (discreteness, substrate independence, operations over variables, role–filler
independence, hierarchical compositionality, systematicity and productivity, inferential
promiscuity), so a claim must say which it concerns. External tokens (words, pictures, scale
models) are symbols in another sense, diagnosed by kind-level extension, reference to the
depicted object, and representation of the token as both object and sign
[@deloache1987rapid; @preissler2004pictures]. Usage divides inside the camp: Gallistel calls
any physical carrier of information in a *functioning homomorphism* a symbol, analog
magnitudes included [@gallistel2009memory], whereas the notion descended from Turing and
Goodman requires discrete values; the review keeps these apart (see *Discreteness*, *Analog
magnitude*). Smolensky's "subsymbolic" usage contrasts distributed activation vectors with
discrete symbol tokens [@smolensky1988proper] (see *Connectionism*). *Chapters:* 00, 01, 05, 07
(also 03, 04, 09, 12).

**Synaptic plasticity hypothesis.** The hypothesis that memories are stored as changes in the
strength of synaptic transmission, for which long-term potentiation (LTP), the
activity-dependent strengthening of synaptic transmission, is the standard model. [Marr:I] It is
the main rival to Gallistel's intracellular *read/write memory*: Gallistel and Matzel argue that
the properties of LTP do not explain the behavioural properties of learning
[@gallistel2013neuroscience] [Marr:C/I] (the link: a storage mechanism must support the
behavioural properties of learning it is said to explain). Engram studies show that synaptic
potentiation and depression can switch tagged memories off and on, but one pivotal experiment
dissociated retrieval from synaptic potentiation (see *Engram*). Defenders answer the
protein-turnover problem with maintenance molecules (see *PKMζ*) and read the unreplicated
*Aplysia* RNA-transfer result as consistent with synaptic storage [@langille2018synaptic]; a
review co-authored by one of that result's authors calls it the strongest challenge to date to
the hypothesis and finds the field still without conclusive proof that memories reside at
synapses [@abraham2019plasticity]. *Status:* because the engram programme has mostly tested
categorical content, Chapter 08 finds connectivity-based and molecular storage undiscriminated.
*Chapters:* 08 (also 01, 03, 13).

**Systematicity.** The fact that the capacity to think *aRb* goes with the capacity to think
*bRa*; *systematicity of inference* is the uniform treatment of inferences of one logical form
[@fodor1988connectionism]. [Marr:C] Hadley's *weak* systematicity covers novel combinations of
parts in familiar positions, his *strong* systematicity parts in positions they never occupied
in training [@hadley1994systematicity]; the explanation of either is a claim about
representational format [Marr:A] (see *Nomological necessity*). *Status:* Cummins argues that
the datum presupposes language-like structure [@cummins1996systematicity]; a meta-trained
network was claimed to match human systematicity [@lake2023human], but a peer-reviewed re-test
found it fails slightly out-of-distribution rules and concluded that the challenge "remains
unmet" [@goodale2026fodor]. *Chapters:* 00, 01, 09 (also 06, 10, 12, 13).

## T

**Tensor-product representation (TPR).** Smolensky's scheme in which a binding is the outer
product of a role vector and a filler vector and a structure is the sum of its bindings, with
exact unbinding when role vectors are linearly independent, at the cost of dimension that grows
multiplicatively [@smolensky1990tensor]. [Marr:A/I] (Vector operations realise the algorithmic
operations of binding and unbinding.) It is in scope as an implementational
theory of symbol binding (charter §4.1). *Status:* Fodor and McLaughlin replied that its
constituents are not tokened and so are not causally efficacious [@fodor1990connectionism],
and Martin and Doumas deny that it is compositional in the required sense
[@martin2020tensors]. *Chapters:* 08, 01, 12 (also 00, 09, 10, 11, 13).

**Theory of mind.** See *False-belief task*; *Theory-of-mind network*.

**Theory-of-mind (ToM) network.** A set of regions engaged in reasoning about others'
mental states, including a temporo-parietal region that responds specifically to them
[@saxe2003people]. [Marr:I] With
regions defined in each participant, it is distinct from the *language network*, and it
tracked mental-state content however conveyed, whereas the language network tracked linguistic
input [@paunov2022differential]. *Chapters:* 10, 07.

**Tractable-cognition thesis (intractability, fixed-parameter tractability).** The thesis that
cognitive capacities are restricted to tractable functions. A problem is *intractable* when no
polynomial-time algorithm solves it unless P = NP or a related conjecture fails, and
*fixed-parameter tractable* in a parameter *k* when its super-polynomial cost depends only on
*k*; van Rooij's parameterised version holds that a capacity is tractable if it is
fixed-parameter tractable in parameters that are small in the inputs actually met
[@frixione2001tractable; @vanrooij2008tractable; @vanrooij2019cognition]. [Marr:C] With the
*invariance thesis* it turns Fodor's globality worry into measurable questions (see *Globality
and isotropy*). *Status:* whether real belief revision stays within tractable parameter ranges
is open, and no complexity result was found for a model of revision that builds in a
relevance relation. *Chapters:* 13, 01 (also 00, 12).

**Transitive inference.** Inferring an untrained relation (B > D) from trained adjacent pairs
(A > B, B > C, C > D, D > E), reported in many vertebrates and in wasps
[@vonfersen1991transitive; @vasconcelos2008transitive; @tibbetts2019transitive].
[Marr:A] Value-transfer accounts, the associative target, hold that training leaves B with more
reinforcement value than D. *Status:* in rhesus monkeys measured item values did not predict
choices, and monkeys linked two separately learned lists after a single linking pair, which no
item value can produce [@gazes2012cognitive]: the clearest defeat of a specified associative
target in Chapter 04. *Chapters:* 04.

**Truth preservation.** The computational-level property of a valid rule that it takes true
premises only to true conclusions; the *formality condition* explains how a mechanism blind to
content can respect it [@fodor1980methodological]. [Marr:C] *Status:* in every neurosymbolic
system reviewed, guaranteed truth preservation is carried by a discrete component such as a
plan validator or proof kernel, relative to a formal statement whose translation from the
problem as posed nothing verifies [@kambhampati2024position; @hubert2025olympiad]; this is an
architectural fact, not a psychological one [Marr:A]. *Chapters:* 00, 11, 09 (also 12).

**Type/token distinction.** The representation of individuals (tokens) distinct from that of
kinds (types), the third part of Marcus's algebraic mind [@marcus2001algebraic]; its perceptual
case is the *object file* [@kahneman1992reviewing]. [Marr:A] How it is implemented neurally
remains an open question [@kazanina2023neural]. *Chapters:* 00, 01, 05 (also 04, 08).

## V

**Variable binding.** The assignment of a value (filler) to a variable (role) such that
operations defined over the variable can read and use the value; Marcus states the requirement
as registers storing variable–instance bindings, with instructions defined over all register
values [@marcus2001algebraic]. [Marr:A] Implementational families include *tensor-product
representations*, *vector-symbolic architectures*, *binding by synchrony*, *indirection*, the
*assembly calculus* and neural blackboards [Marr:A/I], each proposing a neural or vector
mechanism that realises the algorithmic operation; they divide on *role–filler
independence*, and none has a confirmed neural signature specific to it. In language models,
*binding IDs* are the best-characterised case [@feng2024language]. *Chapters:* 08, 12, 04, 01,
00 (also 02, 05, 07, 09, 10, 13).

**Vector calculator and map calculator.** Chapter 03's distinction: a *vector calculator* stores
a direction and a distance or duration and executes them by compass and odometer or clock,
continuing on course after passive displacement; a *map calculator* computes position from at
least two environmental coordinates, compares them with stored goal values and derives a
course, compensating for displacement and extrapolating beyond experienced values
[@kishkinev2021navigation]. [Marr:C/A] Extrapolation is the signature of an operation over
variables applied to unencountered values. First-time migrant birds typically run an
inherited, heritable vector [@helbig1991inheritance], read-only and executed open loop; it is
not a register in the read/write sense. *Chapters:* 03.

**Vector-symbolic architecture (VSA; holographic reduced representation).** A family of
schemes that bind and superpose distributed vectors with fixed-width operations: holographic
reduced representations bind by circular convolution and decode approximately with a clean-up
memory [@plate1995holographic], and VSAs generalise this to algebras of binding, bundling and
permutation [@kanerva2009hyperdimensional; @kleyko2022vector]. [Marr:A] Spiking
implementations link them to neural hardware, as in the Spaun model [@eliasmith2012large]
[Marr:A/I]. *Status:* binding is multiplicative, so these schemes are open to the objection
raised against *tensor-product representations* that they do not keep fillers independent of
roles. *Chapters:* 08.

**Verbal interference (verbal shadowing).** A dual-task method in which participants repeat
heard speech or perform another verbal task during a non-verbal task; impairment beyond that
caused by a non-verbal secondary task of matched load is read as evidence that the task is run
in language (see *Built by versus run in language*). [Marr:A] *Status:* adults who shadowed
speech, but not a rhythm, failed to conjoin landmark and geometry in reorientation
[@hermervazquez1999sources], but the effect appears with incidental and not explicit
instructions, not in a larger room, and a spatial secondary task impedes feature use at least as
much [@ratliff2008language]; verbal shadowing but not tapping impaired non-verbal false belief
[@newton2007thinking], but a load-matched non-verbal rhythm task impaired it equally
[@dungan2012matched], and in a non-verbal cartoon paradigm shadowing had no specific effect
[@forgeotdarc2011belief]; visual recursion was acquired equally well under verbal and non-verbal
interference [@martins2015representing]. Chapter 13 keeps only a weak form: words serve as
optional memory and selection aids, as in exact matching of large sets [@frank2012verbal].
*Chapters:* 07, 13 (also 01, 03, 05, 10).

**Violation-of-expectation (VOE) paradigm.** A method in which longer looking at an impossible
than at a possible outcome is taken to show that the outcome violated a represented
expectation; pupil, gaze, event-related potential and exploration measures now supplement
looking time [@margoni2024violation]. [Marr:C] It supplies most of the infant evidence on core
knowledge. *Status:* it faces the general objection that "rich interpretation" of looking
time is too costly [@haith1998put], and many infant claims based on it are single-laboratory.
*Chapters:* 05 (also 07).

**Visual index.** See *Object file*.

## W

**Weak and strong generative capacity.** See *Chomsky hierarchy*.

**Words and rules (default inflection).** Pinker's account of inflection as two systems: a
default rule (add *-ed*) that applies whenever lexical memory fails, blind to similarity, and
memorised irregular forms graded by similarity to known verbs [@pinker1999words;
@prasada1993generalisation; @marcus1995german]. [Marr:A] Double dissociations are linked to
separable systems by the hypothesis that the rule depends on procedural and the lexicon on
declarative memory [@ullman1997neural] [Marr:A/I]. *Status:* the mechanism is contested by
accounts of gradual acquisition and a single integrated mechanism [@mcclelland2002rules].
*Chapters:* 00, 01, 09, 13.

**World model (structured).** An internal model of a domain's states, causal structure and
transitions that supports explanation, prediction and inference; Lake and colleagues hold that
human-like learning needs causal models of this kind [@lake2017building]. [Marr:C/A] A coherent
state model treats sequences that reach the same state alike and distinguishes those that reach
different states, the Myhill–Nerode criterion behind Vafa and colleagues' metrics; the link
between levels is that these output-based metrics (C) test whether the state the model tracks
(A) matches the true automaton [@vafa2024evaluating]. *Status:* transformers trained on taxi
routes produced valid next turns but implied maps with impossible streets and broke down under
small detours [@vafa2024evaluating], whereas a model trained only on legal Othello moves
developed a board representation that interventions could edit [@li2023emergent;
@nanda2023emergent], although on the same metrics a model trained on championship rather than
synthetic games did not recover the true state structure [@vafa2024evaluating]; structured state
can emerge under dense coverage of a state space but is not implied by next-step accuracy.
*Chapters:* 09, 12.
## Abbreviations

| Abbreviation | Expansion | Entry |
|---|---|---|
| AGL | artificial grammar learning | Artificial grammar learning |
| ANS | approximate number system | Approximate number system |
| BA | Brodmann area | Broca's area |
| CFQ | Compositional Freebase Questions | Compositional generalisation benchmarks |
| COGS | Compositional Generalization Challenge Based on Semantic Interpretation | Compositional generalisation benchmarks |
| CTM | computational theory of mind | Computational theory of mind |
| DAS | distributed alignment search | Distributed alignment search |
| FLB, FLN | faculty of language, broad and narrow | Faculty of language |
| HRR | holographic reduced representation | Vector-symbolic architecture |
| IIA, IIT | interchange intervention accuracy, training | Interchange intervention |
| LLM | large language model | LLM-Modulo; Reasoning model |
| LoT | language of thought | Language of thought |
| LRM | large reasoning model | Reasoning model |
| LTP | long-term potentiation | Synaptic plasticity hypothesis |
| MD | multiple-demand | Multiple-demand network |
| MDL | minimum description length | Mental program and minimum description length |
| MLC | meta-learning for compositionality | Meta-learning for compositionality |
| OTS | object tracking system | Object tracking system |
| PDDL | Planning Domain Definition Language | PDDL and VAL |
| POS | poverty of the stimulus | Poverty of the stimulus |
| RLVR | reinforcement learning with verifiable rewards | Reasoning model |
| ToM | theory of mind | Theory-of-mind network |
| TPR | tensor-product representation | Tensor-product representation |
| VOE | violation of expectation | Violation-of-expectation paradigm |
| VSA | vector-symbolic architecture | Vector-symbolic architecture |

## Review note

LLM-assisted; independently checked on 2026-12-08 against review chapters 00 to 13 and
`bibliography/references.bib` (every cited key is `verified` or `corrected`). One line per
change:

- Conventions: the D1–D3 labels are now said to be used in Chapters 00, 03, 05 and 08, with 04 and 13 drawing the distinction unlabelled.
- How to read an entry: "one to three sentences" and "one-sentence note" relaxed to "short", matching the entries.
- Algebraic rule: added the 18-month follow-up.
- Artificial grammar learning, Bootstrapping, and twelve other entries with combined tags (Computational theory of mind, Counterfactual inference, Ephemeris function, Global neuronal workspace, Indirection, Mental program, Nomological necessity, Non-linear representation dilemma, Probe, Reasoning model, Tensor-product representation, Variable binding): the linking inference is now stated.
- Built by versus run in language: chapter pointer corrected; cross-reference to *Verbal interference* added.
- Centre-embedding: status rewritten to cover the monkey, crow and transformer results, the preprint, and the absence of a mechanism.
- Cognitive map: the two rival usages and the challenge to the strong usage added.
- Compositional generalisation benchmarks: ReCOGS, the near-ceiling results and the preprint on lexical exposure added.
- Compositionality: the rival functional usage and the machine-learning usage added.
- Engram: the synaptic-plasticity camp's dissent added.
- Generality Constraint: attribution corrected to Evans, in the form Beck applies.
- Geometric regularity: status updated with the preprint re-analysis, the Euclidean-model weights in macaques and baboons, and the strain on model comparison.
- Global neuronal workspace: the proponents' reply to the adversarial test added.
- Impossible language: the earlier impossible-language learning study and a link to *Broca's area* added.
- Language network: the stroke-patient result linking aphasia to relational-reasoning impairment added.
- Massive modularity: the cheater-detection evidence and its challenges added.
- Modularity: rival, weaker usages (Coltheart's domain specificity; the massive-modularity usage) added.
- Mystery Blocksworld: missing human baseline and the reasoning-model result (preprint) added.
- Object tracking system: status extended with the absence of a small-number discontinuity in trained monkeys and apes.
- Out-of-distribution generalisation: machine-learning usage noted; the lexical-exposure source marked as a preprint.
- Poverty of the stimulus: the pretraining and structural-grokking results added.
- Reasoning model: retitled to include large reasoning models; status balanced with the results for an extended boundary.
- Recursion, Structural priming and Symbol: rival usages or the replicators' view added.
- Chapter pointers corrected: Central complex, Discrete infinity, Discreteness, Functioning homomorphism, Geometric regularity, Globality and isotropy, Indirection, Ring attractor, Signature limit, Specialised calculator, Symbol.
- Associative learning (as a target): added a second Rescorla source used in Chapter 03.
- Dissociation: cross-reference corrected to the full *Modularity* headword.
- Globality and isotropy: cross-reference to *Tractable-cognition thesis* added.
- New entries for terms used in two or more chapters: Analogy; Associative learning; Broca's area; Call combination; Chain of thought; Conjunctive coding; Connectionism; Dissociation; False-belief task; Grokking; Incommensurability; Inductive bias; Interfaces; Mechanistic interpretability; Mental logic and mental models; Meta-learning for compositionality; Neurosymbolic architecture; Same/different relations; Soundness and completeness; Synaptic plasticity hypothesis; Tractable-cognition thesis; Verbal interference; World model.
- New cross-reference headwords: Count list; External symbol; Fixed-parameter tractability; Head-direction cell; Identity detector; Intermediate tokens; Large reasoning model; Long-term potentiation; Pointer; Recursive mentalising; Relational matching; Theory of mind; Weak and strong generative capacity.
- Abbreviations: BA, LLM, LRM, LTP and MLC added.
- Front matter: status set to reviewed.
