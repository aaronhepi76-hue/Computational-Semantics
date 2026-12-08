---
title: "Symbolic cognition across minds and machines: integrated synthesis"
status: reviewed
date: 2026-12-08
sources: ["ch00", "ch01", "ch02", "ch03", "ch04", "ch05", "ch06", "ch07", "ch08", "ch09", "ch10", "ch11", "ch12", "ch13", "note01", "note02", "note03", "note04", "note05", "note06", "note07", "note08", "note09", "note10", "note11", "note12", "note13", "note14", "note15", "note16", "note17", "note18", "note19", "note20", "note21"]
method: LLM-assisted synthesis, see workflows/report.js
---

# Animals compute symbols, humans compose them, networks approximate them

**Discrete symbolic structure is real in biological minds, but the evidence places it
unevenly across species, ages and Marr levels, and its most decisively manipulated proofs,
which are of variables and operations rather than of a discrete vocabulary, come from
animals rather than from language, where the tradition first looked.** Of the 424 findings
graded in this review's evidence matrix, 22 earn the top grade; of the 11 among them that
are positive biological evidence, 8 come from animals (path integration, the insect heading
ring attractor, time-compensated sun compasses, transitive inference in monkeys, role-swap
playbacks in primates and ravens, referential alarm calls, rule neurons and number
neurons); human language's own computational-level structure is not rated as a matrix row,
so this count compares decisive manipulations, not the overall strength of evidence.
Animals and pre-linguistic infants run **specialised calculators whose variables are
discrete but whose values are mostly analog**, and none has been shown to compose its
variables across domains or to extend nested sequences more than one or two items beyond
training.
What humans add is **an operation that combines the outputs of separately evolved systems
and embeds structures in structures**; a public symbol system helps build some concepts in
childhood, but the adult abilities tested so far (reorientation, structure-dependent
arithmetic, belief attribution) survive the loss or blocking of language, on thin and
unreplicated evidence that is absent for reasoning in general. Language models meet the
classical criteria for reasoning only in part: they fail in a recurrent pattern (converse
relations, novel structures, greater depth, renamed or improbable variants) where a
procedure over variables would not, and **every guarantee of truth-preserving inference in
an artificial system reviewed here comes from an explicit discrete component**, as a
guarantee requires, since it is by definition relative to a formal specification; for
performance alone, absorption of the symbolic function into learned components cannot be
excluded (Section 5.5). The evidence is consistent with, but does not establish, a weaker
symbolic thesis than the classical one: that systematic generalisation needs symbolic
structure somewhere in the system, not necessarily innate or hand-built. The thesis is
testable only where that structure is identified independently of success, by the
mechanistic conditions of Section 6, which no trained mechanism yet meets. [Marr:C/A/I]

## Executive summary

The brief asks how discrete symbolic representations work with and without language, where
the boundary between genuine reasoning and non-reasoning processes lies, and how modern
language models and hybrid systems fare against that boundary. This report answers from
fourteen reviewed chapters, twenty-one research notes and a 424-row evidence matrix, and it
reports the counter-evidence alongside the support (charter §4.2). Each answer below is
developed in a later section.

**What counts as a symbol.** The review uses seven criteria from Chapter 00 (discreteness,
substrate independence, operations over variables, role–filler independence, hierarchy and
recursion, systematicity and productivity, truth-preserving inference) and adds Gallistel's
addressable read/write memory. The most consequential refinement is to split discreteness
into three: of *variables* (D1, distinct registers with distinct roles), of *values* (D2,
finitely differentiated values per register) and of the *vehicle* (D3, countable cells or
modules). D3 settles nothing about format, and D1 without D2 is common. [Marr:A] The
linking inference is that format is fixed by the state differences to which downstream
operations are sensitive, not by the hardware's grain.

**The strongest proofs.** Graded by the matrix, the decisive evidence is concentrated in
animals (in the sense of replicated manipulations of the controlling variable; see Section
2 for how the matrix rates human language) and in the computational and algorithmic
levels. Among computational-level results the ant odometer manipulated with stilts and
stumps [@wittlinger2006ant], which also fixes the procedure as stride integration, and the
modality independence of language, inferred from a shared left-lateralised network for
speech and sign [@trettenbrein2021functional], are the clearest A-grade results. At the
algorithmic level monkeys' transitive inference survives reward–order conflict
[@jensen2019reward], baboons respond to role-reversed social interactions with call
familiarity held constant [@cheney1995responses], and children's numeral learning passes
through discrete knower levels [@lecorre2007one]. At the implementational level the insect
heading ring attractor [@seelig2015neural; @kim2017ring] and rule-selective neurons in
monkeys and crows [@wallis2001single; @veit2013abstract] lead. Pre-linguistic infants'
only A-grade row is the approximate number system's ratio signature, which fixes an analog
format; the approximate addition, subtraction and ratio comparison it also records are
operations over magnitudes like those credited to animals, but each rests on a single
study. No artificial system has an A row except as a failure profile, an existence proof,
a method or a hybrid. Positive A-grade evidence bearing on memory comes only from insects,
rodents and monkey number neurons, and it shows readable and writable registers (the
path-integration vector, the heading bump, tuned number units whose memory reading
Gallistel disputes); retrieval by address and a located long-term store are untested or B
everywhere. [Marr:C/A/I]

**Symbols without language.** Insects, birds and mammals compute vectors, headings,
intervals, numerosities and orders over variables that enter several operations and
extrapolate to unencountered values, using dedicated circuits; the central complex of
insects is the clearest case traced from function through algorithm to identified cells
[@lyu2022building; @westeinde2024transforming]. Associative accounts fail where a
manipulation changes the computed variable while holding reinforcement history constant
(stilts, clock shifts, reward–order conflict, role swaps and, with unresolved exceptions in
rats, cycle-to-trial ratios), and they
survive where it does not (pigeon same/different judgements track display entropy
[@young1997entropy], and infant rule learning failed a 30-laboratory replication
[@visser2026manybabies]). [Marr:C/A]

**What language and recursion add.** The best-supported human additions are structure
dependence and a modality-independent combinatorial system for language; an ordered numeral
list, which children use to bootstrap exact cardinality and, years later, the successor
function [@davidson2012learning; @cheung2017infinity]; spontaneous induction of
centre-embedding and its generalisation to novel depths in human adults
[@ferrigno2020recursive; @dedhe2023cognitive], whereas trained macaques extended mirror
sequences only one item beyond the trained length (two in one monkey)
[@jiang2018production] and trained monkeys and crows, the crows on par with young children
on novel pairings, were tested only at the trained depth [@ferrigno2020recursive;
@liao2022recursive], a difference that pooled data across ages and species show to be
graded [@dedhe2026flexibility]; structured counterfactual inference, met by adults on four
of its five diagnostics across separate studies, with multi-step propagation not shown
without an explicit procedure; and an attitude-embedding format for mentalising. [Marr:A] On the language–thought
relation the evidence favours a prior or non-linguistic medium for the vehicle of adult
thought, with a public symbol system building particular concepts in development; the
necessity evidence is convergent but thin, strongest for reorientation and arithmetic,
weaker for deduction and absent for reasoning in general. [Marr:A/I]

**The architectural boundary.** Six necessary conditions, not shown to be jointly
sufficient, are stated in Section 5: variables with bindings, role–filler independence,
structure-sensitive composition, truth-preserving inference over a structured model,
systematic generalisation that degrades only with the algorithm's own complexity, and a
readable and writable store for intermediate results. Networks trained end to end fail the
joint test at novel roles and structures, converse relations, greater length or depth, and
renamed variants; GPT-4's zero-shot Blocksworld success fell from 210 of 600 to 1 of 600
under structure-preserving renaming [@valmeekam2023planning] (no human baseline on the
renamed domain exists). Where the gap has closed on length, compound-divergence and structural
splits, the successful system contains explicit structure (a grammar, stack, executor or
sound checker), which on the symbolic camp's reading does the compositional work; lexical
splits were largely closed by pretraining alone. LLM-Modulo
designs are sound relative to their verifiers' models and incomplete, and their guarantees
are relative to an unverified translation from natural language. [Marr:C/A] The
impossible-languages argument survives only in a narrowed form: "equal facility" for
possible and impossible languages is false as stated [@kallini2024mission], but graded
model preferences do not isolate structure dependence and fail to replicate across nine
languages [@ziv2026biasless]. [Marr:A]

**Mechanistic tests.** Compiled transformers prove that continuous hardware can implement
discrete variables, rules and binding exactly [@weiss2021thinking; @lindner2023tracr].
Trained networks contain approximate symbol-like mechanisms (binding identifiers, pointer
lookbacks, filler-invariant abstract variables), but no mechanism in a pretrained language
model has been shown to meet all ten criteria (K1–K10) that would license the claim that
it compiles a discrete symbolic circuit. Under five stated assumptions, among them that
the network solves the task, unconstrained (non-linear) alignment maps can align any
network with any algorithm for that task; the proof is an existence proof that, its
authors note, guarantees neither that such a map can be learned nor that it generalises.
Empirically, such maps aligned randomly initialised language models with an algorithm for
a task they could not perform, but with disjoint training and test names no alignment was
found for the randomly initialised model, whereas the trained model aligned
[@sutter2025nonlinear]. Implementation claims are therefore informative only relative to a
constrained class of maps, which causal-abstraction theorists, for explanation, restrict to
maps that predict on unobserved inputs [@geiger2025causalb]. [Marr:A/I]

**Confidence.** Only 5.2% of matrix rows are A-grade and 34.2% are graded C (contested,
failed or open to a well-supported alternative reading). The
review is LLM-assisted, some sources were read only as abstracts, three items on neural
memory remain open, and searches end on 7 December 2026 (Section 9).

## 1. The criteria for symbolhood and their Marr levels

The report follows Marr's three levels of analysis [@marr1982vision]: the computational
level states what function is computed and why, the algorithmic level which
representations and procedures compute it, and the implementational level how they are
physically realised. Every substantive claim is tagged [Marr:C], [Marr:A] or [Marr:I], and
claims that cross levels state the linking inference. Chapter 00 sets out the criteria and
their diagnostics in its Table 2; this section states only what the rest of the report
needs. The computational theory of mind and the language
of thought are distinct theses, the second adding a combinatorial, language-like format to
the first [@rescorla2015computational]. [Marr:C] The present-day statement of the format
lists six properties: discrete constituents, role–filler independence, predicate–argument
structure, logical operators, inferential promiscuity and abstract content
[@quiltydunn2023best]. [Marr:A] Commentators object that the evidence does not
discriminate a language of thought from other formats [@attah2023evidence], risks
unfalsifiability [@pereplyotchik2023evidence] and, for object files, concerns perceptual
working memory rather than perception, which Block holds is iconic [@block2023perception];
and if the properties are diagnostic rather than constitutive, their clustering itself
needs explaining [@mcgrath2023properties]. The review screened 312 works citing the
proposal, that commentary or the reply and found no analysis of the properties'
co-occurrence across tasks, so the cluster is a hypothesis, not a finding. [Marr:A]

Table 1 maps each criterion onto Marr's levels as the review applies them. The codes in the
first column are those used in the evidence matrix and the comparison table of Section 8,
except SI, which the matrix does not code separately.

Table 1. Criteria of symbolhood by Marr level.

| Criterion (code) | Computational diagnostic | Algorithmic diagnostic | Implementational diagnostic |
|---|---|---|---|
| Discreteness (D) | One quantity enters several computations as one register | Ratio-independent capacity limit; index survives feature loss | Load signal that counts individuals, not content; D3 alone uninformative |
| Substrate independence (SI) | Same function computed in physically different systems | Same representation from different input formats or modalities | One algorithm realised in different hardware; format-invariant codes |
| Operations over variables (V) | Generalisation outside the training space | Rule blind to similarity; types tracked apart from tokens | Filler-invariant rule codes; indirection |
| Role–filler independence (RF) | Same filler in a new role at no cost; converse available | Spontaneous role coding; relational-complexity limits | Role codes general over fillers; causal reassignment |
| Hierarchy and recursion (H) | Structure dependence; unseen depths | Dependencies paired, not counted | Responses scaling with constituents |
| Systematicity and productivity (S) | Held-out combinations and lengths | Survives changes to the training distribution | Alignment transfers to disjoint fillers |
| Truth-preserving inference (I) | Same inference whatever the content | Deduction signatures; states shifted by logical intervention | Content-independent deduction network; in hybrids, a discrete verifier |
| Addressable memory (M) | Stored quantities read back for new computations | Retrieval by address; indirection | An identified store that is written, read and rewritten |

[Marr:C/A/I]

Substrate independence is supported where one computation is met in different hardware:
path integration in insects and mammals, by different algorithms (Section 3.1), language in
speech and sign [@trettenbrein2021functional], and discrete programs compiled into
Transformer weights [@weiss2021thinking; @lindner2023tracr]. The linking inference runs
from distinct physical realisations [Marr:I] to one function characterised independently
of them [Marr:C]. [Marr:C/I]

Three linking rules govern how the levels are combined, and most disagreements in the
literature break one of them. First, a behavioural result is computational when it says
which function is computed and algorithmic when its signature (an error profile, a capacity
limit, a generalisation outside the training set) constrains format and procedure; the
inference runs in one direction only, since invariant success is consistent with a
procedure over variables without proving one. [Marr:C/A] Second, neural findings count
against a symbolic claim only if they bear on the algorithm, and Churchland and Sejnowski's
point that neural data constrain the search for algorithms is epistemic, not a denial that
algorithms can be specified apart from their realisation [@churchland1988perspectives;
@pylyshyn1984computation]. [Marr:A/I] Third, because unconstrained mappings threaten to
make any system implement any automaton, as Putnam argued [@putnam1988representation]
(Chalmers replied by requiring counterfactual-supporting causal structure
[@chalmers1996rock], and Geiger, Harding and Icard read the non-linear alignment result of
Section 6 as a triviality argument that survives that requirement [@geiger2025causalb]),
claims that a network implements an algorithm are informative only relative to a stated
class of alignment maps [@geiger2025causala; @geiger2025causalb]. [Marr:A/I]

The three-way split of discreteness does most of the work in later sections. The insect
heading bump lies over a fixed set of columns (D3), yet downstream circuits read it as a
continuous phasor, adding phasors to add vectors [@lyu2022building], so heading is a
discrete register with an analog value. [Marr:A/I] Mammalian grid cells form a few
discrete modules [@stensola2012entorhinal], each module's population activity lies on a
continuous torus [@gardner2022toroidal], and the modules jointly form an error-correcting,
digit-structured code [@fiete2008grid; @sreenivasan2011grid], a reading limited to
movement on surfaces, since grid fields lack global periodicity in flying bats and are
irregular in rats in a cubic lattice [@ginosar2021locally; @grieves2021irregular].
[Marr:A/I] Discrete values
(D2) are therefore not necessary for variables and operations, and discrete hardware is not
evidence of discrete format. The classical systematicity argument [@fodor1988connectionism]
and its network-side critiques [@aizawa1997explaining; @cummins1996systematicity] are
treated in Chapter 01; this report uses Hadley's strong systematicity, generalisation of a
known constituent to a new syntactic position [@hadley1994systematicity], as the
operational criterion S.

## 2. The strongest empirical proofs, graded by strength and Marr level

The evidence matrix grades each finding A (replicated across laboratories or species with a
manipulation that identifies the controlling variable), B (a strong single study, or a
replicated finding with caveats) or C (contested, or a failed replication). Of 424 rows, 22
are A (5.2%), 257 B (60.6%) and 145 C (34.2%); by status, 35 are established, 147
replicated with caveats, 113 single studies, 118 contested and 11 failed replications. The
22 A rows reduce to 19 independent findings, because four rows on the language and
multiple-demand networks describe one cluster. Of the A rows, 3 mark a limit or a method
(the infant approximate-number signature, a formal diagnostic for hierarchy, and the
probing method), 2 are failure profiles of networks, 1 is an existence proof, 1 is hybrid engineering, 4 are
the language-network cluster, and 11 are positive biological evidence: 8 from animals, one
from the modality independence of the language network in signers and speakers, one from
children's numeral learning and one from deaf signers' access to language.

Table 2 gives the strongest findings at each level, with paradigm, authors and grade.

Table 2. The strongest proofs, by Marr level.

| Level | Finding | Paradigm and key papers | Grade | What it establishes |
|---|---|---|---|---|
| C/A | Path integration | Desert ants walk home after outbound paths; legs lengthened with stilts or shortened to stumps at the feeder overshoot or undershoot as a stride integrator predicts; sloped channels; gerbils and flies [@muller1988path; @wittlinger2006ant; @wohlgemuth2001ant; @mittelstaedt1980homing; @kim2017idiothetic] | A | A stored vector computed from self-motion, read out for a new computation |
| C (from I) | Modality independence of language | Lesion, imaging and meta-analysis of signers (23 studies, 316 signers) [@hickok1996neurobiology; @petitto2000speechlike; @trettenbrein2021functional; @matchin2022cortical] | A | One combinatorial system across speech and sign |
| C | Structure dependence in children | Elicited yes/no questions with relative-clause subjects [@crain1987structure]; challenge [@ambridge2008structure] | B | No structure-independent errors; the source of the constraint is contested |
| C/A | Reversal curse (failure) | Fine-tuning on "A is B" about fictitious entities, querying "B is A" [@berglund2024reversal; @allenzhu2025physics; @kitouni2024factorization] | A | Stored relations in networks lack role–filler independence |
| C/A | Probability sensitivity (failure) | Shift-cipher decoding with fixed rule, varying output probability (GPT-4: 51% versus 13%) [@mccoy2024embers; @wu2024reasoning] | A | Accuracy tracks features a rule ignores |
| A | Transitive inference against value | Two 7-item lists joined by one linking pair; reward–order conflict [@gazes2012cognitive; @jensen2015implicit; @jensen2019reward] | A | Implied list order, not accumulated reward value, drives choice in rhesus monkeys |
| A | Role-swap playbacks | Causally inconsistent call sequences against controls with the same call pair [@cheney1995responses; @bergman2003hierarchical; @slocombe2010chimpanzees; @massen2014ravens] | A | Untrained listeners bind individuals to ordered roles |
| A | Time-compensated sun compass | Clock shift in pigeons; 6-hour shifts of tethered monarchs [@schmidtkoenig1960sun; @mouritsen2002virtual; @froy2003illuminating; @merlin2009antennal] | A | A heading computed from azimuth and time by a compensating function |
| A | Knower levels | Give-a-number tasks across languages and cultures [@wynn1992children; @lecorre2007one; @sarnecka2008counting; @piantadosi2014children] | A | Discrete stages in learning numeral meanings |
| A | Referential alarm calls | Habituation transfer by referent across acoustically different calls; prime–probe; search-image playback [@cheney1988assessment; @zuberbuhler1999conceptual; @suzuki2018alarm; @suzuki2020other] | A | Listeners represent what a call designates, not its acoustics |
| I | Ring attractor for heading | Imaging and perturbation of the *Drosophila* ellipsoid body [@seelig2015neural; @kim2017ring; @green2017neural; @turnerevans2017angular; @giraldo2018sun] | A | A discrete set of cells holds an analog heading variable |
| I | Rule neurons | Single units coding abstract rules in monkey prefrontal cortex and crow endbrain [@wallis2001single; @bongard2010basic; @veit2013abstract] | A | Operations coded apart from operands |
| I | Language versus multiple-demand networks | Individual-subject localisers; arithmetic, working memory, cognitive control, music; lesion follow-up [@fedorenko2011functional; @fedorenko2013broad; @fedorenko2012language; @woolgar2018fluid] | A (non-engagement only) | Language network separable from reasoning networks |
| I | Compilation into transformers | RASP and Tracr programs compiled into weights [@weiss2021thinking; @lindner2023tracr; @smolensky2025mechanisms] | A | Continuous hardware can implement discrete rules exactly |
| I | Number neurons | Numerosity-tuned single units in monkey prefrontal and parietal cortex, with monotonic summation coding in LIP [@nieder2002representation; @nieder2003coding; @sawamura2002numerical; @roitman2007monotonic; @nieder2016neuronal] | A | Abstract number held as a variable; tuning graded (crow number neurons are graded B) |

[Marr:C/A/I]

Rows are listed at the level of the function they fix. For C/A rows the algorithmic
conclusion follows from the first linking rule of Section 1 (an error profile or
generalisation signature constrains format and procedure); for the path-integration row,
the over- and undershoots fix the procedure as stride integration. For modality
independence the inference runs from a shared substrate [Marr:I] to a computation
characterised independently of input format [Marr:C].

The table carries four lessons. First, **positive A-grade evidence for discrete variables
and operations over them (D1, V) is mostly animal**; its values are mostly analog
(discrete reference in alarm calls and categorical rule states aside), and none of it
shows a language-like format. Humans contribute the modality-independence row, children's
knower levels, deaf signers' access to language and the language-network locus cluster,
while the other positive A-grade biological rows come from insects, rodents, birds and
non-human primates. [Marr:C] Two classic behavioural cases of the tradition, structure
dependence in children's questions and infant rule learning, are graded B and C. This
partly reflects how the matrix was built: human language is not rated as a row for its own
computational-level structure, which the matrix's language domain takes as given, so human
evidence enters mainly through development, imaging and lesions, where most rows are B. It
also reflects the grading rule, since an A grade needs a manipulation that identifies the
controlling variable, and such manipulations (stilts, clock shifts, reward–order conflict,
perturbation of identified cells) are more often possible in animals. The animal lead is a
lead in replicated manipulations that identify the controlling variable, not a finding
that symbols are better evidenced in animals than in human language. [Marr:C] Second,
**apart from children's knower levels, which show an ordered list of discrete number
symbols, the human A-grade evidence is about hierarchy and the locus of operations, not
about their format**: arithmetic, advanced mathematics and code do not engage the language
network [@fedorenko2011functional; @monti2012thought; @amalric2016origins;
@ivanova2020comprehension], and deduction probably does not, on imaging that group-level
studies contest [@monti2009boundaries; @prado2011brain]; this bears on where operations
run, not on whether they are symbolic. [Marr:I] Third, **pre-linguistic infants' only
A-grade row is the approximate number system**, whose grade rests on its ratio signature,
which the matrix reads as identifying an analog format [@xu2000large; @xu2005number]. The
approximate addition, subtraction and ratio comparison the row also records are operations
over analog magnitudes like those credited to animals, but each rests on a single study
[@mccrink2004large; @mccrink2007ratio]. The other best-replicated infant effect, the
object-index set-size limit, is graded B [@feigenson2003tracking]. Both are signature
limits, which mark format but are limits, not demonstrations of operations. [Marr:A] Fourth,
**no row in the matrix's domain on the neural implementation of memory reaches A**: the ring
attractor holds a working register, but the best evidence for a long-term stored, readable
quantity is the cell-intrinsic interval engram in cerebellar Purkinje cells
[@johansson2014memory; @jirenhed2017learned], engram capture
[@liu2012optogenetic; @ramirez2013creating] and invariant concept cells
[@quianquiroga2009explicit], all B. [Marr:I]

Criteria coverage is correspondingly uneven. Animals have A-grade coverage for
discreteness, operations over variables, role–filler binding, systematicity, inference and
read/write registers (not retrieval by address), but not for hierarchy. Adults have
A-grade coverage only for hierarchy and, through locus results, for operations and
inference; language-learning children add discreteness and operations over variables
(knower levels) and role–filler structure and hierarchy (the language-deprivation
false-belief row, whose participants include adult signers) [@lecorre2007one;
@pyers2009language]. Pre-linguistic infants have no positive A-grade coverage for any
criterion. Their one A row, the approximate number system, is counted above among the rows
that mark a limit, and it enters the criteria only in that capacity: its grade rests on the
ratio signature, which fixes an analog format and so counts against discrete values for
infant number (D2), and its bearing on operations is confined to approximate arithmetic
and ratio comparison over analog magnitudes, which rest on single studies
[@xu2005number; @mccrink2004large; @mccrink2007ratio]. The matrix's criteria-coverage
table now lists the row under operations over variables as a limit, not as positive A
support, in agreement with its text. The infant entries of Table 7 carry the same reading. Systematicity has positive
A support only in animals (rule neurons and transitive inference), and read/write
registers only in insects, rodents and monkey number neurons, whose memory reading
Gallistel disputes. [Marr:C/A/I]

The six strongest bodies of counter-evidence are equally important for the overall
judgement. (1) Trained networks acquire variable-like, binding-like and hierarchical
mechanisms under some conditions (Section 6). (2) Infant algebraic rule learning
[@marcus1999rule] failed a close four-laboratory replication [@geambasu2023robustness] and
ManyBabies 3 (839 infants tested, 650 analysed, 30 laboratories, BF01 = 29.72)
[@visser2026manybabies]. (3) The approximate number system, the best-replicated core
system, has an analog value format [@xu2005number; @beck2012generality], so number is
symbolic in the sense of variables and operations, not of a discrete vocabulary; a rival
proposal treats its contents as rational numbers [@clarke2021number]. (4) Meta-learning
yields human-like systematic generalisation on a novel instruction task [@lake2023human];
a re-test finds the meta-learned network unable to learn rules even slightly out of
distribution and unsystematic on many within-distribution problems [@goodale2026fodor],
and a position paper (preprint) finds the success confined to a narrow meta-learning
set-up [@woydt2025fodor]; no reply by Lake and Baroni was located, so the challenge stands
but is contested. (5) Language models learn impossible languages less readily than
possible ones in some studies, so the strong impossibility claim is false, while the narrow
claim is untested (Section 5.3). (6) Reasoning models trained with verifiable rewards made
large gains on competition mathematics [@guo2025deepseekr1], an experimental system
without a formal verifier produced gold-level olympiad proofs (non-peer-reviewed company
blog) [@luong2025advanced], and language models trained on adult-directed text acquire
filler–gap dependencies and island constraints, with some failures [@wilcox2024using].
These are contested on whether reasoning is added and on matched data (Sections 5.2 and
5.4). [Marr:C/A]

## 3. Symbols without language: what animals and infants compute

### 3.1 Specialised calculators in animals

The comparative evidence describes a family of **specialised calculators**: dedicated
systems that hold a few variables, apply a small fixed repertoire of operations to them,
and generalise to values never encountered, within their domain. Path integration is the
clearest case. Desert ants, gerbils and flies keep a running estimate of their displacement
from home and return along a straight path after a tortuous outbound trip; when the ant's
legs are lengthened or shortened at the feeder, the home run overshoots or undershoots by
the amount a stride integrator predicts, and ants trained in sloped channels home by the
summed horizontal projections of the slopes [@wittlinger2006ant; @wohlgemuth2001ant;
@mittelstaedt1980homing; @kim2017idiothetic]; the over- and undershoots fix the procedure
as stride integration. [Marr:C/A] The insect central complex then
shows how the computation is done: a bump of activity over a ring of columns holds heading
[@seelig2015neural; @kim2017ring], downstream circuits add phasor-like vectors
[@lyu2022building], and goal-directed steering compares the current heading with a stored
goal heading in identified neurons [@mussellspires2024converting;
@westeinde2024transforming]. [Marr:C/A/I] The linking inference is that the same
quantity (heading) is written once and read by several downstream operations, which is
what a register is, and that its value is read as continuous, so the register is D1 but
not D2. Novice desert ants use the integrator on their earliest excursions
[@grob2017role; @fleischmann2018early], which fits an inborn function form, but innateness
has not been tested directly; bumblebees hold stored vectors in parallel with the running
one [@patel2024parallel]. [Marr:C/A]

The time-compensated sun compass adds a second variable. Clock-shifted pigeons deflect
their homing bearings by the angle the shifted clock predicts [@schmidtkoenig1960sun], and
tethered monarch butterflies advanced or delayed by six hours turn south-east or north-west
instead of south-west [@mouritsen2002virtual]; disrupting the circadian clock or the
antennal clocks disrupts the compensation [@froy2003illuminating; @merlin2009antennal].
[Marr:C/A/I] Honeybees that have seen the sun only in the afternoon signal morning azimuths
they have never seen, which its authors read as an innate pattern of solar movement filled
by experience [@dyer1994development]; this is a single study, and because the morning
estimate is a constant azimuth with a switch near noon, parametric filling by experience is
untested. [Marr:C/A] In vertebrates the same computational description is
met by a different algorithm: the entorhinal grid code is multi-module and
error-correcting, analog-valued within each module [@stensola2012entorhinal;
@gardner2022toroidal; @fiete2008grid], and its disruption impairs path integration in mice
[@gil2018impaired]. [Marr:A/I] Birds offer a contrasting profile. Path integration is
reported only at short range, in walking geese from one laboratory
[@vonsaintpaul1982geese], and early in development, in young pigeons from one laboratory's
series without established independent replication [@wiltschko1985pigeon;
@wiltschko1999orientierungssystem]; the matrix grades it C. GPS-tracked shearwaters home
from hundreds of kilometres with no loss of accuracy as trip length or tortuosity grows,
which the authors conclude path integration cannot account for [@padget2019shearwaters]. No bird study has
manipulated the odometer and predicted a specific over- or undershoot, as the stilts test
does. Experienced birds home by a map calculator that extrapolates beyond experienced
values in reed warblers [@kishkinev2015eurasian; @kishkinev2021navigation]; and
first-time migrants typically run an inherited, open-loop vector
[@helbig1991inheritance]. [Marr:C]

Other calculators handle intervals, geometry and episodes. Timed responding is
scale-invariant [@gibbon1977scalar]. [Marr:C] Rats reorient by the shape of an enclosure
when featural cues would solve the task [@cheng1986purely]; chicks reared without exposure
to rectangular enclosures still use geometry [@chiandetti2008innate]; chicks, fish and
rhesus monkeys also reorient by geometry while using features [@vallortigara1990geometric;
@sovrano2002modularity; @gouteux2001rhesus]; and in disoriented mice geometry, not
features, sets hippocampal map alignment trial by trial [@keinath2017environmental].
[Marr:A/I] The linking inference is that an alignment set by geometry, which predicts
search on each trial, ties a boundary-geometry computation to identified hippocampal
states. Strict encapsulation does not survive the use of features alongside geometry, and
the geometric module is contested on three further fronts. Features can overshadow or
block shape learning, effects that an associative cue-competition model, stated here only
as the target, reproduces [@pearce2004transfer; @miller2007learning]; panoramic image
matching reproduces rotational errors [@sturzl2008information; @wystrach2009ants]; and
rearing alters the weight fish give to geometry [@brown2007growing], one of the experience
effects offered among five reasons to doubt the module [@twyman2010five].
Cheng himself proposed a modified modularity [@cheng2005geometric; @cheng2008whither]. The
camp's response separates the layout of extended boundaries from surface features, which
serve as beacons [@lee2010modular], notes that chick rearing has no effect
[@chiandetti2008innate], and answers view matching for vertebrates with the geometric
alignment of mouse hippocampal maps, while granting that it may suit insects
[@keinath2017environmental; @cheng2013years]. [Marr:A] Scrub jays recover caches by what
was stored where and when [@clayton1998episodic], and chickadee hippocampal
activity carries cache-specific "barcodes" that could serve as content-independent
addresses [@chettih2024barcoding]. [Marr:C/A/I] On the review's analysis, barcodes meet the
first of Gallistel's demands for an addressable store, but keyed retrieval, indirection and
persistence remain untested. [Marr:A/I]

### 3.2 Number, logic and relations in animals

Number is an abstract variable in animals: rhesus monkeys trained to order numerosities 1
to 4 ordered untrained values 5 to 9 [@brannon1998ordering], monkeys perform approximate
addition on novel sums [@cantlon2007basic; @flombaum2005rhesus], and rats appear to use one
accumulator for counting and timing [@meck1983mode]. [Marr:C/A] A target article argues
that such results can be explained at least in part by continuous magnitudes
[@leibovich2017sense]; tuning invariant to area, density and modality, and Clarke and
Beck's rebuttal [@clarke2021number], answer it without settling it. [Marr:A] Number-tuned
neurons in monkey prefrontal and parietal cortex are the strongest implementational
evidence for variable-like states (A) [@nieder2002representation; @nieder2016neuronal],
with convergent crow evidence graded B [@ditz2015neurons], and rule neurons code an
operation apart from its operands in monkeys and crows [@wallis2001single;
@bongard2010basic; @veit2013abstract]. [Marr:A/I] The value format is analog, with
ratio-dependent precision, so these are D1 registers without D2 values. [Marr:A] Two
qualifications matter. Convolutional networks trained only for object recognition
[@nasr2019number], and untrained ones [@kim2021visual], also contain number-tuned units.
Re-tests with larger image samples find such units at low but non-zero rates, find them
not needed for numerosity readout in trained networks, and find decoding in untrained
networks tracking low-level image statistics [@chapalain2025encoding;
@truong2026reassessing] (the second a preprint); they weaken this challenge to an inborn
code without removing it. A reply from a group that includes a co-author of the
untrained-network result, applying the original, uncorrected criterion, again finds such
units (7.7% of an untrained network's last convolutional layer, 5.7% of a trained one's),
holds that their selectivity is real and argues that learning refines it,
while reporting that unit-level selectivity does not separate trained from untrained
networks (preprint) [@cho2026learning]. On either reading, tuning alone does not diagnose a
symbolic code. [Marr:A/I] And no animal has induced a
successor function: exact labels appear only after training with arbitrary tokens, and the
nearest case is a single grey parrot that, taught the labels for seven and eight and their
order relative to six, inferred which sets they named, which Pepperberg and Carey read as
cardinal meaning built from ordinal position on a count list [@pepperberg2012grey].
[Marr:A] One subject's inference over a trained list falls short of an open-ended
successor function.

A second, contested signature points to discrete object indexes in animals. Rhesus monkeys
choosing between sets of apple slices placed one at a time succeed with 3 versus 4 but
fail 4 versus 8, a set-size rather than a ratio limit [@hauser2000spontaneous;
@hauser2003spontaneous]. Chicks with contour, area and spacing equated, and guppies, show
the same pattern [@rugani2008discrimination; @agrillo2012evidence], and crows and monkeys
hold about four items with largely independent hemifield capacities
[@balakhonov2017crows; @buschman2011neural; @hahn2021working], in memory tasks that do not
test numerical choice. Against this, trained
monkeys and apes show ratio dependence with no small-number break [@cantlon2006shared;
@hanus2007discrete]. Several rhesus studies, including the approximate-addition study
above [@flombaum2005rhesus], were co-authored by Marc Hauser, whom the US Office of
Research Integrity found to have committed research misconduct, though not in these works
[@ori2012findings], and no independent replication of the semi-free-ranging paradigm was
found. The matrix grades the signature C. [Marr:A]

Transitive inference in rhesus monkeys is the decisive case against an associative account
of ordered relations. When two separately learned seven-item lists were joined by a single
linking pair, monkeys ordered all fourteen items; when reward magnitudes were set so that
maximising expected reward conflicted with list order, they still chose by order, and a
reward-prediction learner failed critical test pairs that monkeys and humans passed
[@gazes2012cognitive; @jensen2015implicit; @jensen2019reward]. [Marr:A] Gazes and
colleagues concede that very large value manipulations control some pairings
[@gazes2012cognitive]. The linking
inference is that list linking is an operation on an ordered structure with no
value-transfer analogue. The order is coded as positions on a continuum, so the
representation is ordinal-positional rather than a discrete linked list, and in pigeons
reinforcement accounts remain competitive. [Marr:A]

Logical inference is patchier. Inference by exclusion (choosing the baited cup after being
shown only that the other cup is empty) is shown in great apes of four species, with noise
attraction and cue learning ruled out [@call2004inferences]; the disjunctive syllogism is
contested in primates, with positive reports [@ferrigno2021reasoning] and failures or
alternative readings [@engelmann2023chimpanzees; @jones2025contrasting]; and structured
counterfactual inference is undemonstrated, since signals of foregone reward in monkey
cortex supply components, not the inference [@hayden2009fictive]. [Marr:C/A] Causal
knowledge in rooks and chimpanzees mostly fails to transfer across trap apparatus
[@seed2006investigating; @seed2009chimpanzees], although New Caledonian crows chained
separately learned tool stages into a novel sequence on the first trial, which the authors
read as transfer of an abstract causal rule [@taylor2010complex]; and the claim that rats
distinguish seeing
from doing [@blaisdell2006causal] is contested [@dwyer2009causal]. [Marr:C] Relational
matching in crows and baboons [@smirnova2015crows; @obozova2015analogical;
@fagot2011generalized] erodes the claim that only humans represent relations, but Penn,
Holyoak and Povinelli's relational reinterpretation hypothesis, that only humans reuse
relational structure across domains [@penn2008darwinsa], is unrefuted on cross-domain reuse.
[Marr:C/A]

Role–filler binding is documented within the social domain. Baboons hearing a lower-ranking
female's grunt answered by a higher-ranking female's fear bark respond more than to the same
calls made consistent by a third female's grunts, and more to rank reversals between than
within families [@cheney1995responses; @bergman2003hierarchical]; chimpanzees look longer at
scream sequences that violate dominance relations though these are less salient
[@slocombe2010chimpanzees]; ravens respond to violations in their own and a neighbouring
group [@massen2014ravens]. [Marr:A] Because the anomalous call pair is present in test and
control alike, call familiarity is excluded, and the listener must bind individuals to
ordered roles relative to a stored rank order. Over arbitrary signs, trained dolphins
interpret novel instructions whose word order assigns object and goal
[@herman1984comprehension]; the sea-lion evidence is weaker, its own researchers read it
as learned conditional discriminations [@schusterman1988artificial] and later, by the report
of edited-volume chapters, as complex associative learning [@schusterman2002cognitive;
@cook2021mind], and Herman, defending the dolphin work, granted that the sea-lion evidence
was "lacking or weak" [@herman1989procrustean]; that judgement, about whether the signs
were attached to concepts, predates the 1992 report of the sea lion's responses to
reordered signs [@gisiner1992sequence], and the 2002 chapter still calls her
position-based sign classes "evidence of syntactic comprehension"
[@schusterman2002cognitive]. [Marr:A] Referential alarm calls
complete the picture: vervets and Diana monkeys transfer habituation between acoustically
different calls with the same referent, not across referents
[@cheney1988assessment; @zuberbuhler1999conceptual], and Japanese tits hearing a snake alarm
approach a stick only when it moves like a snake [@suzuki2018alarm], so a call retrieves a
referent-specific representation. [Marr:C/A] This is discrete reference in perception, not
word-like production.

### 3.3 Pre-linguistic infants

Infant core knowledge comprises domain-specific systems for objects, places, number, forms
and agents, shared with animals and marked by signature limits [@spelke2007core;
@carey2009origin]. [Marr:C] The object-index system is the clearest infant case of discrete
structure. Infants of 12 to 14 months search for one, two or three hidden objects but fail at
four, even against two, and fail 1 versus 4; in cracker choice, 10- and 12-month-olds fail
3 versus 6, so the limit is on set size, not ratio [@feigenson2002representations; @feigenson2003tracking; @feigenson2005limits].
[Marr:A] Six-month-olds ignore a hidden object's change of shape but notice its
disappearance, so an index persists when its features are lost
[@kibbe2011infants; @kibbe2013object]. [Marr:A] By the review's linking inference the
first result supports discrete values for the set of indexes (contested by
continuous-resource accounts of working memory [@bays2008dynamic; @vandenberg2012variability;
@schurgin2020psychophysical]) and the second discrete variables (shown by one research
group). The limit is not a ceiling on structure: infants track two sets of two as a
hierarchy of sets of individuals [@feigenson2004infants]. [Marr:A]

The approximate number system distinguishes 8 from 16 but not 8 from 12 at six months with
continuous variables controlled [@xu2000large; @xu2005number], is cross-modal at birth at a
3:1 ratio [@izard2009newborn] and supports approximate arithmetic at nine months
[@mccrink2004large]; event-related potentials dissociate a ratio-sensitive parietal
component for large sets from a component tracking small cardinal values
[@hyde2011neural]. [Marr:A/I] Infants' surprise at "1 + 1 = 1" [@wynn1992addition] failed
a three-experiment replication [@wakeley2000young; reply in @wynn2000findings], can be
produced by familiarity-plus-quantity preferences [@cohen2002infants], and has a
meta-analytic d = +0.34, probably inflated by publication bias but positive after
correction [@christodoulou2017babies]; on the camp's own reading it reflects object files,
not number concepts. [Marr:C/A] Toddlers reorient by surface distance and sense, not length or angle
[@hermer1994geometric; @lee2012navigation], and a separate form system codes shape but is
blind to sense [@dillon2013core]. [Marr:A] Infants were reported to encode goals and expect
efficient action [@woodward1998infants], but the goal evidence is contested: in a
reanalysis of 30 nine-month-olds tested after Woodward (1998), looking and gaze tracked the
familiar path of the hand [@sirois2023pupil], a two-laboratory replication of goal-based
anticipation found that infants anticipate paths, not goals [@ganglmayer2019infants], and
ManyBabies 4 (37 laboratories, 567 infants) found no preference for helpers over
hinderers [@lucca2025infants]. [Marr:C] Separately, seven-month-olds represent abstract
agent and patient roles in social interactions in one study [@papeo2024abstract]. [Marr:A]

The domain-general claims are the weakest. Behavioural rule learning over novel syllables
[@marcus1999rule] has a meta-analytic g = 0.25 [@rabagliati2019profile] but failed a close
four-laboratory replication [@geambasu2023robustness], ManyBabies 3 found no effect in 650
analysed infants, including the subset matching the original design
[@visser2026manybabies], and a follow-up extends the null to 11 to 18 months
[@wagner2026stability]. [Marr:C] No reply by Marcus or co-authors was located (search of 7
December 2026). The remaining positive evidence for operations over variables is three
single studies (label–structure binding at five months [@kabdebon2019symbolic],
repetition-of-repetition patterns at seven months [@kovacs2014hierarchical] and a *same*
rule without *different* [@hochmann2018infants]), all resting on identity relations that a
perceptual identity detector, present at birth [@gervain2008neonate], could supply
[@endress2009perceptual]. [Marr:A] The non-social analogue of role coding, Leslie and
Keeble's launching reversal [@leslie1987infants], did not replicate at six months
[@meewis2026evidence], and pre-verbal disjunctive syllogism
[@cesanaarlotti2018precursors] is contested by evidence that exclusion in search appears
only at 17 to 20 months [@feiman2022development] and a four-cup disjunctive syllogism only
at about 3 years [@mody2016emergence]. [Marr:C/A] Infant data alone therefore do not
decide whether domain-general symbols are built later or present but masked. Looking-time
methods face a further, unanswered challenge that surprise responses may be subcortical
[@haith1998put; @blumberg2023protracted]. [Marr:I] No multi-laboratory study has yet
tested the core systems' signature limits; the failures cluster in paradigms that infer
abstract or social content from small looking-time differences. [Marr:C]

### 3.4 Why associative accounts fail, and where they do not

Across these cases a single pattern separates the decisive refutations of associative
accounts from the inconclusive ones: **an associative account fails when a manipulation
changes the computed variable while holding reinforcement history constant, and behaviour
follows the computation without new reinforcement**. [Marr:A] Table 3 lists the cases.

Table 3. Where associative accounts fail and where they survive.

| Case | Manipulation | Result | Verdict on the associative account |
|---|---|---|---|
| Ant odometer | Stilts or stumps after training | First home run over- or undershoots as computed [@wittlinger2006ant] | Fails: no new pairing occurred |
| Sun compass | Clock shift | Deflection equals computed angle [@schmidtkoenig1960sun; @mouritsen2002virtual] | Fails: a fixed beacon predicts no deflection |
| Bee ephemeris | Afternoon-only rearing | Unseen morning azimuths, as a step-like estimate (single study) [@dyer1994development] | Fails: values never reinforced |
| Transitive inference | Reward–order conflict; list linking | Order wins; Q-learning fails test pairs [@jensen2019reward] | Fails in rhesus monkeys; competitive in pigeons |
| Social roles | Same call pair, consistent versus inconsistent context | Response to role violation [@cheney1995responses] | Fails: familiarity held constant |
| Timing acquisition | Cycle-to-trial (C/T) ratio, number of trials | Acquisition tracks C/T, not trial count [@balsam2009temporal; @harris2026information] | Mostly fails; unresolved exceptions |
| Same/different | Display entropy | Pigeon and baboon choices track entropy [@young1997entropy; @fagot2001discriminating] | Survives for array tasks |
| Invisible displacement | Blinded, associative controls | Secure only in great apes; dogs use adjacency [@call2001object; @jaakkola2014animals] | Survives outside great apes |
| Infant rule learning | Multi-laboratory replication | Null [@visser2026manybabies] | Survives: the evidence against it did not replicate |

[Marr:C/A]

The timing case shows how the argument works quantitatively. In 14 groups of rats with C/T
ratios from 1.5 to 300, trials to acquisition followed the C/T ratio, a measure of how
informative the conditioned stimulus is about the timing of reinforcement, and the authors
conclude that animals encode rates of reinforcement [@harris2026information;
@balsam2009temporal]; they concede that evidence outside pigeons had been equivocal, and a
conflict between rat datasets is unresolved. [Marr:C/A] On the review's reading, the
informativeness argument survives the separate contest over whether individual learning
curves are steps [@gallistel2004learning; @harris2011acquisition], because it does not
depend on curve shape. [Marr:A] The
counter-cases matter as much. In same/different tasks with arrays, pigeons' and baboons'
behaviour tracks a perceptual-variability statistic, and transfer grows with the number of
training exemplars, which Katz and Wright read as a quantitative species difference
[@katz2006same]. [Marr:A] Nutcrackers searching between two landmarks interpolate a halfway
point but are not shown to extrapolate [@kamil1999how], and honeybees take novel shortcuts
[@menzel2005honey] where laboratory rats fail a novel-shortcut test adapted from a child
paradigm [@grieves2013cognitive]. [Marr:C] The anti-associationist case is strong
for path integration, compass computation, timing and transitive inference in monkeys; it
is weak or absent for infant rule learning, for invisible displacement outside great apes
and for array-based same/different judgements.

### 3.5 What the calculators are, and what they lack

The synthesis across Chapters 03 to 05 is that animal and infant symbols are **variables
without a vocabulary**: distinct registers (D1) holding mostly analog values, with
function forms that are in some cases inborn, partial insulation from other systems,
operations that reach unencountered values only within their domain, and, so far as tested,
no cross-domain or recursive composition. [Marr:C/A] Object indexes are the exception on
values, giving exact small cardinalities without a cardinal symbol, in infants and, on
contested evidence, in several animal species. The read/write memory
the calculators require remains unlocated: insect long-term vectors need a store distinct
from the integrator, by the review's inference, and its substrate is unknown. [Marr:A/I]
This profile vindicates the classical claim against associationism in the domains where it
was tested by decisive manipulations. It is consistent with Spelke's and Carey's
core-knowledge picture of domain-specific systems and gives no positive support to a
domain-general algebraic learner in infancy, though infant data cannot exclude one that is
present but masked (Section 3.3). [Marr:A] It does not support the stronger claim that infants and animals possess a
language-like format with logical operators and inferential promiscuity; the matrix's
infant and animal rows on logical operators are contested. [Marr:A]

## 4. What language and recursion add

### 4.1 Merge and structure dependence

The biolinguistic proposal is that a single recursive operation, Merge, which forms an
unordered set from two syntactic objects, generates the hierarchical structures of every
human language, and that this operation, with its interfaces, may be the only uniquely
human and uniquely linguistic component of the language faculty [@hauser2002faculty;
@chomsky1995minimalist; @everaert2015structures; @collins2016formalization]. [Marr:C] Merge
is a computational-level hypothesis: it fixes the class of structures, not how they are
built in real time or where. Its strongest behavioural consequence is structure
dependence. Children of three to five forming yes/no questions from sentences with
relative-clause subjects front the main-clause auxiliary and never produce the canonical
error that fronting the linearly first auxiliary would give [@crain1987structure]; later
work found occasional auxiliary-doubling errors that track input co-occurrence
[@ambridge2008structure], which bears on the source of the constraint, not on its
existence. [Marr:C/A] The modality independence of the language network across speech and
sign is the strongest A-grade human result [@hickok1996neurobiology;
@trettenbrein2021functional], and new sign languages acquire hierarchical and segmented
structure within a generation of child learners [@senghas2004children;
@sandler2005emergence]. [Marr:C/I]

Neural evidence for constituent building is convergent but disputed in detail. Activity in
left inferior frontal and posterior temporal regions scales with constituent size
[@pallier2011cortical], intracranial recordings show phrase-structure building
[@nelson2017neurophysiological], and cortical tracking at phrase and sentence rates appears
with no acoustic cue to the boundaries [@ding2016cortical]. [Marr:I] Whether the tracking
reflects hierarchy or lexical properties is contested [@frank2018lexical;
@kalenkovich2022frequency], with a reply that hierarchy, not lexical regularity, drives it
[@lo2022hierarchy]. [Marr:I] A sub-region of Broca's area responds to Merge in minimal
phrases [@zaccarella2015merge], but across the language network syntax is not selectively
localised relative to word meaning [@fedorenko2020lack]. [Marr:I] The linking inference
from these responses to Merge is that scaling with the number of open constituents tracks
the algorithm's stack depth; it supports hierarchical processing without identifying the
operation.

The comparative evidence sharpens what is uniquely human. Discrimination-based artificial
grammar learning has shown no supra-regular competence in any non-human species
[@fitch2004computational; @tencate2012revisiting], and birdsong is regular
[@berwick2011songs]. [Marr:C] Trained animals do produce nested sequences: two macaques
trained on lengths two and three produced mirror sequences of untrained length four, and
the one monkey tested at length five also succeeded [@jiang2018production]. In the bracket
paradigm three macaques induced centre-embedding after additional exposure, which the
authors read as showing that "the capacity itself is not unique to humans"
[@ferrigno2020recursive], and two carrion crows transferred it to never-seen pairings "on
par with" children aged 3–4 [@liao2022recursive]; a pooled reanalysis across ages,
populations and species describes hierarchical reasoning as graded rather than "an
all-or-none capability" [@dedhe2026flexibility]. [Marr:A] Only the macaques of the
mirror-sequence study were tested beyond the trained length, after extensive training, and
they went one item beyond it (two in one monkey); the bracket studies tested transfer only
at the trained depth. Neither reaches the depths needed to separate a stack-like procedure
from bounded sequence memory. The mirror-sequence authors place the human advantage in
"speed and learning strategy" and note, as a limit on grammar class rather than depth,
that both grammars tested "may be accommodated by a simple 'stack'"
[@jiang2018production]; human adults, by contrast, induce centre-embedding spontaneously
and generalise to novel depths [@dedhe2023cognitive]. [Marr:A] Animals combine meaningful calls (Japanese tits
[@suzuki2016experimental]; bonobos [@berthet2025extensive]) and bind individuals to
relational roles, but only within structures of fixed arity and depth: no composed unit has
been shown re-entering a further combination of the same kind. [Marr:A] Language-trained
apes did not break this ceiling: Nim's utterances were not productive [@terrace1979ape;
@yang2013ontogeny], and Kanzi parsed coordinated constituents flatly
[@truswell2017dendrophobia]. [Marr:C/A] The uniqueness of Merge over meaning-bearing units
is therefore unrefuted, but three auxiliary claims have weakened: a sharp regular versus
supra-regular boundary, a uniquely human connecting tract [@berwick2016why;
@becker2025long], and a categorical geometric
signature, since the geometric regularity effect is a graded human advantage over baboons
and macaques [@sablemeyer2026comparing; @li2026continuity] and crows show it in part
[@schmidbauer2025crows]. [Marr:C/A] The core claim survives partly because it is defined
where sequence data cannot reach.

### 4.2 Bootstrapping new concepts

The best-characterised human addition beyond syntax is the construction of exact
number. Children learn the meanings of "one", "two", "three" and sometimes "four" one at a
time over a year or more, then induce the cardinal principle for all the numbers in their
count list [@wynn1992children; @lecorre2007one; @sarnecka2008counting], and the same
knower-level stages appear in a farming-foraging society [@piantadosi2014children]. [Marr:A]
Carey's Quinian bootstrapping explains the induction as a mapping between the ordered,
initially meaningless count list and enriched parallel individuation [@carey2009origin;
@carey2011precis], and a computational model shows the cardinal principle can be learned as
a recursive program over symbolic primitives [@piantadosi2012bootstrapping]. [Marr:C/A] The
successor function arrives later: children generalise "plus one" to every number in their
list and judge that every number has a successor only at about 5.5 to 6 years, two years
after the cardinal-principle transition, and productive count-list morphology predicts it
[@davidson2012learning; @cheung2017infinity; @schneider2020children]. [Marr:A] These three
studies come from one laboratory and its collaborators, and the morphology evidence is
correlational.

What builds exact number is an **ordered list of discrete number symbols, not natural
language grammar**. Each Tsimane' adult's switch from exact to approximate matching was
bounded by that person's own count range [@pitt2022exact]; verbal interference produces
analog estimation in English speakers [@frank2012verbal]; Nicaraguan homesigners immersed
in a numerate culture fail exact matching above about three, and their number gestures do
not act as cardinal summaries [@spaepen2011number; @spaepen2013generating]; and in a
study of 30 deaf and 10 hearing Nicaraguan adults, "even an unconventional, iconic system"
of number signs sufficed, and precise quantity tracking was acquired in adulthood
[@flaherty2011numerosity]. [Marr:A] Exact arithmetic facts are then stored in a
language-specific code, while approximate facts transfer across languages
[@dehaene1999sources; @spelke2001language]. [Marr:A/I] Cross-cultural evidence is
contested: Pirahã and Mundurukú adults fail exact tasks above three to five
[@gordon2004numerical; @pica2004exact], but Warlpiri- and Anindilyakwa-speaking children
matched English-speaking peers on set reproduction and non-verbal addition
[@butterworth2008numerical], and Gelman and Butterworth argue that numerical concepts have
an origin independent of language [@gelman2005number]. [Marr:C]

Fodor's objection is that no learning process can increase expressive power, so that
bootstrapping either presupposes the concepts it builds or is not learning
[@fodor1975language; @fodor2008lot; @rips2006giving; @rey2014innate]. Carey concedes,
conditionally, that if the initial state already had expressive power sufficient for
arithmetic, this episode would not increase it, while adding that her critics have offered
no evidence that it does [@carey2015theories]; Margolis and Laurence defend a rationalist
learning account [@margolis2008learn]. [Marr:C] The dispute is unresolved because it turns
on a definition of expressive power the two sides do not share. Beyond number, the review
found conceptual change in children's concepts of weight and density, heat and temperature
and the shape of the earth [@smith1985differentiation; @wiser1983heat;
@vosniadou1992mental], and evidence that early theories are suppressed rather than
replaced in adults [@shtulman2012scientific]. [Marr:C/A] These cases widen the base of the
bootstrapping debate without settling it. The successor-function studies above are the
review's main evidence on unbounded abstraction: judging that every number has a successor
is a commitment to an infinite set, but it comes late, from one laboratory and its
collaborators, and its link to count-list morphology is correlational
[@cheung2017infinity]. [Marr:A]

### 4.3 Cross-domain composition

The brief's central conjecture is that recursive syntax and bootstrapping combine isolated
core modules into an open-ended system. The strongest form, that natural language is the
online medium that combines outputs of separate modules in adults, failed its own test.
Verbal shadowing once abolished adults' combination of landmark and geometry in
reorientation [@hermervazquez1999sources], but the effect did not survive varied or
load-matched conditions [@ratliff2008language; @hupbach2007spatial], and people with severe
aphasia combined geometry and landmarks [@bek2010language]. [Marr:A] The developmental form
survives: language that signals the relevance of a landmark helps children combine the two
[@shusterman2011cognitive], and Nicaraguan signers whose language lacked consistent
left–right terms struggled with spatial conjunctions [@pyers2010evidence]. [Marr:A] Labels
also act online as selective tools, as in faster discrimination across a Russian colour
boundary that verbal interference removes [@winawer2007russian]. [Marr:A] Whether language
creates or merely amplifies frames of spatial reference remains contested
[@haun2011plasticity; @abarbanell2021unraveling; @kisa2026neither]. [Marr:A]

Two further observations qualify the conjecture. First, cross-domain composition is
evident in human recursive mental programs: adults' memory for geometric shapes and
sequences tracks the minimum description length of a program in a language of geometric
primitives with repetition and embedding [@amalric2017language; @planton2021theory;
@sablemeyer2022language]. [Marr:C/A] This supports a human-specific compositional format
behaviourally, but whether the label "language of thought" fits these programs is disputed
in the journal's published peer-review exchange (not peer-reviewed articles)
[@sablemeyer2026author; @groen2026elife], and baboons learned geometric features without
composing them (preprint) [@dighierobrecht2026testing]. [Marr:A] Second, a
structure-building code shared by language and other domains is an inference, not a
result. Cross-domain structural priming from arithmetic to language
[@scheepers2011structural] failed a large-sample, partly preregistered replication
[@tooley2026lack], and regional overlap shows a shared locus rather than a shared code.
[Marr:A] The best-supported formulation is therefore that humans possess an operation that
reuses structure across contents, that its products can be built with the help of public
symbols, and that whether the operation is Merge itself remains open.

### 4.4 Counterfactual inference and recursive mentalising

Structured counterfactual inference, which holds a model fixed except for an
intervened-on variable and propagates the change through its dependencies, is met by
adults on four of its five diagnostics, across separate studies: people judging whether one
billiard ball caused another's
motion spontaneously look to where the second ball would have gone
[@gerstenberg2017eyetracking], and adults answer correctly when only counterfactual reasoning
gives the right answer [@rafetseder2013counterfactual]. [Marr:C/A] Children answer
counterfactual questions about a clear, novel causal structure at four or five
[@nyhout2019mature] but find tasks hard well into the school years when counterfactual and
basic conditional reasoning give different answers [@rafetseder2013counterfactual].
[Marr:A] Multi-step propagation has not been shown in adults reasoning without an explicit
procedure: no study reports adult accuracy by number of causal steps; diamond-structure
answers are mixed, since most fit reasoning along the untouched path but the authors read
them as local rather than whole-model updating [@gerstenberg2013back]; and the only adult
data on longer structures come from two causal-inference experts following reasoning
guidelines [@chen2025counterbench]. Adults also sometimes reason by backtracking
[@rips2010two; @gerstenberg2013back]. [Marr:A] In animals only components are shown:
cortical signals of foregone reward [@hayden2009fictive] and contested evidence that rats
distinguish observing from intervening [@blaisdell2006causal; @dwyer2009causal]. [Marr:C/I]

For mentalising, the evidence separates depth from format. Adults' depth of embedded
intentional states is capacity-limited, and recursive mindreading may not be an exception
to general limits on recursive thinking [@kinderman1998theory; @wilson2023recursive], so
depth is not the uniquely human property. [Marr:A] The format is a stronger candidate.
Mastery of sentential complements predicts false-belief understanding
[@devilliers2002complements], although German-speaking children understood "want that"
complements well before "think that" and false belief [@perner2003want], and in English
and Cantonese 4-year-olds the complement effect vanished once general language
comprehension was controlled [@cheung2004relative]; first-cohort Nicaraguan signers whose language had few mental-state terms failed low-verbal
false-belief tasks and improved as their language developed; deaf children of hearing
parents are delayed while those of deaf parents are not; and homesigners pass perspective
taking but fail false belief [@pyers2009language; @schick2007language; @woolfe2002signposts;
@gagne2017visible]. [Marr:A] This is the matrix's A-grade evidence that a shared symbol
system builds an explicit concept in development. The grade rests on the replicated delay
in deaf children of hearing parents, measured against deaf children of deaf parents; the
claim of a sensitive period rests on small adult samples confounded with schooling.
[Marr:A] Adults, however, perform false-belief
tasks under verbal interference as well as under matched non-verbal interference
[@dungan2012matched], and three agrammatic patients, each a single case, passed them
[@varley2000evidence; @varley2001severe; @apperly2006intact], which suggests that once
built, the concept runs without online language. [Marr:A/I] The
review's verdict is that the best candidates for uniquely human operations are an
attitude-embedding format (a proposition represented as the content of someone's belief or
desire, embeddable under further attitudes) and structured counterfactual inference, and that for both the
case rests partly on the absence of animal tests. [Marr:A]

### 4.5 The precise state of the language–thought debate

Five positions are in play, and the evidence assigns each a different verdict (Table 4).
The adult evidence comes mainly from imaging, which shows that the language network is not
engaged by arithmetic, music, code or theory of mind, nor, on contested imaging, by
deduction [@fedorenko2011functional; @monti2012thought; @ivanova2020comprehension;
@shain2023evidence; @monti2009boundaries], and from the preservation of abilities after
language loss. [Marr:I] Imaging shows engagement, not necessity, so
the necessity claims rest on the lesion and interference evidence summarised in the table.

Table 4. Positions on language and thought.

| Position | Proponents | Adult evidence | Developmental evidence | Verdict |
|---|---|---|---|---|
| (a) I-language is the instrument of thought | Chomsky, Berwick, Watumull [@chomsky2017language; @watumull2024language] | Undecided: depends on whether I-language is the localised network | Undecided | Not refuted; converges with (b) and (d) only if a shared structure-building code exists and is Merge |
| (b) A language of thought precedes natural language | Fodor, Pinker, Gallistel [@fodor1975language] | Reorientation and structure-dependent arithmetic survive aphasia [@bek2010language; @varley2005agrammatic]; deduction weaker [@coetzee2022dissociating; @kean2026evidence] | Partial | Supported for adult processing of reorientation and arithmetic on thin evidence, more weakly for deduction; not for reasoning in general |
| (c) Natural language is the adult online combinator | Carruthers; Spelke in 2003 [@carruthers2002cognitive; @spelke2003makes] | Shadowing effects fail under controls | Not applicable | Not supported |
| (c-dev) A public symbol system builds concepts in development | Spelke, Carey, de Villiers [@spelke2022babies] | Not applicable | False belief, exact number, possibly spatial conjunction | Supported for specific concepts; confounded with schooling |
| (d) Several non-linguistic languages of thought | Dehaene and colleagues [@dehaene2022symbols] | Description-length fits, amodality | Not tested in deprivation | Format supported; uniqueness graded |
| (e) Words as optional tools and attentional handles | Jackendoff [@jackendoff1996language] | Exact number, colour labels | Not applicable | Compatible with (b) and (d) |

[Marr:A/I]

Stated precisely, the evidence supports a **two-part view**. For the abilities tested,
mature human thought does not appear to need the machinery of natural language; the
evidence does not extend to reasoning in general. Landmark–geometry reorientation and
structure-dependent arithmetic survive the loss or blocking of language, on convergent
evidence that is thin in each line and not independently replicated: one small lesion
series for reorientation, one lesion study of three men for arithmetic
[@varley2005agrammatic] and one algebra case [@klessinger2007algebra]. [Marr:A/I] Formal
deduction has weaker support: one stimulation study of 15 adults whose authors call it
preliminary [@coetzee2022dissociating], two aphasic men given no purely deductive task
[@kean2026evidence], and imaging whose interpretation is contested, with one group reporting
deduction outside the language network [@monti2009boundaries; @monti2012logic] and a
meta-analysis of 28 studies with 382 participants reporting left inferior frontal
involvement [@prado2011brain]. [Marr:A/I] Frontal lesions that spare language impair
deduction [@reverberi2009cortical], which shows only that language is not sufficient for
it. Belief attribution, algebra, event semantics and visual recursion survive in single
cases or single studies [@varley2000evidence; @apperly2006intact;
@martins2015representing]. And not all reasoning survives: in a group of 107 patients,
aphasic patients were impaired on relational matrix items [@baldo2010relational], although
in 80 patients fluid intelligence tracked damage to the multiple-demand network, not the
language network [@woolgar2018fluid]. [Marr:A/I] Some human concepts (explicit false
belief, exact large cardinalities, possibly flexible spatial conjunctions) are built with
the help of a shared symbol system, and for false belief that help appears to need to
arrive in childhood, on small samples confounded with schooling. [Marr:A]

The best fit is therefore (b) or (d) for the vehicle of adult thought, (c-dev) for the
acquisition of particular concepts and (e) for online use. [Marr:A] Two cautions follow.
The dissociation evidence has not moved the symbolic camp: Fodor, Pinker and Gallistel held
(b) before it, Dehaene's group places human-specific competence in non-linguistic languages
of thought, and Chomsky keeps (a) [@chomsky2017language], while Watumull argues that the
dissociation studies test the use of linguistic competence, not the competence itself
[@watumull2024language]. And the dissociations show that the adult abilities tested do
not require the language network; they do not show that thought lacks language-like
constituent structure, which is what the language-of-thought hypothesis asserts. [Marr:A]

### 4.6 Role–filler binding in adults

Adults encode event roles even when they are task-irrelevant: observers searching
two-person scenes for an actor slowed when the actor's role switched [@hafri2018encoding].
Relational complexity has a soft limit near four bound roles [@halford1998processing;
@halford2005variables]. [Marr:A] In left mid-superior temporal cortex, neighbouring
subregions carry role-specific codes for agent and patient, decoded on a withheld verb,
which the authors suggest may function like data registers [@frankland2015architecture].
The linking inference from role-specific regional codes [Marr:I] to role registers
[Marr:A] needs a test of whether one filler code generalises across roles; none was
reported, the internal replication found the agent region's selectivity weaker, no
replication by another laboratory was found, and a preprint reanalysis reads the bindings
as distributed and spatially overlapping rather than register-like
[@lalisse2021distributed]. [Marr:A/I]

## 5. The architectural boundary of genuine reasoning

### 5.1 Necessary conditions

The symbolic tradition defines reasoning not by success on a task but by the form of the
competence that produces success. Synthesising Chapters 01, 08, 09 and 11, the review
states the boundary as six necessary conditions (Table 5). The review does not claim that
they are jointly sufficient. Each is a property of the mechanism, each has a behavioural
test, and each failure has a recognisable signature.

Table 5. Necessary conditions for genuine reasoning.

| Condition | Definition | Behavioural test | Failure signature |
|---|---|---|---|
| N1. Variables with bindings | States stand for a role and take any value of a type; operations are defined over the role, not its values [@marcus2001algebraic] | Identical treatment of trained and untrained values | Accuracy that varies with a value's frequency or familiarity |
| N2. Role–filler independence | A filler occupies any role at no cost beyond the structure's complexity; a relation's converse is available when its logical form licenses it [@quiltydunn2023best] | Novel role–filler combinations; converse queries | Direction-dependent retrieval |
| N3. Structure-sensitive composition | Operations apply to constituents, not linear positions or counts, and compose hierarchically where the domain requires [@fodor1988connectionism; @everaert2015structures] | Held-out structures and depths | Linear or count-based generalisation |
| N4. Truth-preserving inference over a structured model | Transitions preserve truth whatever the content, over a model of objects, relations and states that is updated and queried coherently | Renaming, obfuscation, coherence across queries | Collapse when content changes but logical form does not |
| N5. Systematic generalisation outside the training distribution | Performance degrades only with the algorithm's own complexity [@hadley1994systematicity; @marcus1998rethinking] | Length, compound-divergence and structural splits | Collapse just beyond trained lengths or depths |
| N6. A readable and writable store for intermediate results | Bound values are kept across steps and read back, as serial computations of unbounded size require [@gallistel2009memory] | Step counts beyond what a fixed-depth computation covers | Error that grows with the number of serial steps |

[Marr:C/A]

These six conditions converge on one test. **A rule-governed system behaves the same on
every value of a rule's variables and every structure the rule generates, and degrades only
with the algorithm's own complexity.** [Marr:C/A] The inference runs one way: failing the
test is evidence against a procedure over variables, while passing it is consistent with
one without proving it. Two caveats keep the conditions honest. First, they describe
competence: adult humans show content effects in deduction, and some network errors
resemble human ones [@lampinen2024language; @lake2019human], so whether "human-like" errors
count for or against a model depends on whether the comparison is with idealised
competence or measured performance. [Marr:C/A] Second, the conditions are architectural in
the sense that they must be met *somewhere in the system*; they do not say that each must
be innate or built by hand into a network's weights. A guarantee of soundness, as opposed
to sound behaviour on the cases tested, additionally requires a component whose outputs are
checked against a formal model (Section 5.5).

### 5.2 Formal versus functional competence

Mahowald, Fedorenko and colleagues distinguish formal linguistic competence (knowledge of
the rules and regularities of a language) from functional competence (using language to
reason, plan and model the world), and ground the distinction in the human dissociation
between the language network and the multiple-demand and theory-of-mind networks
[@mahowald2024dissociating; @fedorenko2013broad; @fedorenko2024language]. [Marr:C/I] The
dissociation has a direct consequence for evaluating language models: **fluent text alone
does not show reasoning**. The linking inference runs from the human implementational
dissociation to a claim about any system: because formal competence occurs in humans
without functional competence, success at the first cannot certify the second, so
reasoning needs independent evidence from out-of-distribution, binding and planning tests
(Sections 5.4 and 5.5). It licenses only this claim of insufficiency, not that fluency
carries no evidential weight. [Marr:C/I]

On functional competence, the evidence is patchy. Language models pass canonical
theory-of-mind batteries [@kosinski2024evaluating], and GPT-4 matched adults overall (89% against 90%) on true/false verification of
mental-state statements of orders two to six [@street2026llms], but successes
fail under premise-relevant perturbations (preprint) [@ullman2023large] and on adversarial
conversational tests [@kim2023fantom]. [Marr:C] On causal inference over explicit
structure, GPT-4 scored 62.03% on CLadder against a random baseline of 49.27%, with a
formal-steps prompt raising it to 70.40% [@jin2023cladder], and fine-tuned models did well
in distribution on Corr2Cause (best F1 94.74) but all dropped under perturbation, by up to
62.30 points under variable renaming [@jin2024large]. [Marr:C/A] The linking inference is that collapse under renaming
reveals a procedure keyed to variable tokens rather than variable roles, which fails N1 and
N4. On letter-string analogies with permuted alphabets, 136 human participants scored 0.753
while GPT-3, GPT-3.5 and GPT-4 scored 0.488, 0.350 and 0.452 [@lewis2024using]; Webb and
colleagues, who had reported emergent analogical reasoning [@webb2023emergent], replied
that models executing code generalise to these variants [@webb2025evidence], which the
symbolic camp reads as a hybrid whose interpreter is the symbolic component. [Marr:C/A]

On formal competence, the symbolic objection is that Mahowald et al.'s notion includes
statistical regularities of strings, so success on strings does not establish an
I-language, a generative procedure [@katzir2023large]. [Marr:C] The decisive test the
review identifies is matched data, because the poverty-of-the-stimulus argument concerns
what children acquire from children's input [@legate2002empirical; @pullum2002empirical].
From child-sized input, networks in one study prefer a linear yes/no-question rule
[@yedetore2023poor], networks fail across-the-board extraction and parasitic gaps
[@lan2024large], and only
tree-structured models generalise hierarchically [@mccoy2020syntax]. [Marr:C/A] The
complicating evidence is real: language models trained on adult-directed text, the
smallest on about 90 million tokens (about eight years of a child's input on the authors'
estimate), acquire filler–gap dependencies and island constraints with some failures,
which the authors take as evidence against the poverty-of-the-stimulus argument for this
structure only [@wilcox2024using], and
pretraining on 5 million words of child-directed speech induced a majority (0.73), not a
consistent, hierarchical preference in question formation [@mueller2023plant]. [Marr:C/A]
The review's conditions for a model to count as a theory of linguistic competence
(matched-data generalisation, a correctly shaped possible/impossible asymmetry, a
competence–performance separation, grammaticality independent of likelihood, verified
structure mapped to derivations, compositional form–meaning mapping) are, as of the
literature reviewed, not met for the first on across-the-board extraction and parasitic
gaps, contested for yes/no question formation and islands, and unshown for the rest.
[Marr:C/A]

### 5.3 Impossible languages, with the complicating evidence

Moro defines impossible languages as rule systems no human language uses, such as rules
over linear positions rather than hierarchy [@moro2008boundaries; @moro2016impossible].
[Marr:C] His argument runs from human brains to machines. Adults taught rules of real
languages and "unreal" rules defined over linear order (word positions, string reversal,
agreement with the last noun) recruited Broca's area only for the real rules
[@musso2003broca; @tettamanti2002neural], and a polyglot savant and controls failed a
word-counting rule [@smith1993learning]. [Marr:A/I] With Greco and Cappa, Moro argues that
"the existence of impossible languages for humans does not have any equivalent for LLM",
making them unsuitable models of the human language faculty [@moro2023large]. [Marr:C/I]
A non-peer-reviewed essay put the claim as "equal facility" [@chomsky2023noam], linking it
to a study in which recurrent networks learned number agreement as readily in unnatural as
in natural structures [@mitchell2020priorless]. [Marr:C] The human evidence is thinner
than often cited: the imaging studies are small (14 participants in Tettamanti et al.;
eight analysed per language in Musso et al.) and come from one research circle;
participants learned the unreal rules to 91.6–94% accuracy, only more slowly; only the
word-counting rule defeated
every learner; BA44 also responds to non-rigid visuo-spatial rules
[@tettamanti2009syntax]; and no human study has used a matched contrast between
constituency- and count-defined dependencies. [Marr:A/I] The clearest human contrast is
therefore neural and in processing speed, not learnability.

On the model side, GPT-2 learned a natural rule earlier and more robustly than shuffled
and count-based "hop" variants [@kallini2024mission], so the claim of "equal facility" is
false as stated. [Marr:A] But four lines of work prevent this from becoming evidence of a
human-like boundary. Hunter shows that the hop languages confound counting with adjacency
and grants humans some success with count-based rules [@hunter2025kallini]; across nine
languages only 28 of 54 possible–impossible pairs went in the expected direction
[@ziv2026biasless]; model biases are weaker than humans' [@yang2025anything]; and difficulty
tracks complexity and locality rather than structure dependence [@bowers2026studies], with
gaps narrowing at larger scale in a preprint [@jia2026scaling]. [Marr:A] Milway objects,
in a non-peer-reviewed manuscript, that treating impossibility as a gradient of learning difficulty misreads a difference of
kind as one of degree [@milway2024modern], while Kallini and Potts defend gradient notions
of learnability [@kallini2026language], and Futrell and Mahowald note that Musso et al.'s
participants also learned the impossible variants [@futrell2026fight]. [Marr:C/A] The
status is: **the strong form ("models learn anything equally well") is false; the narrow
form (models lack a human-shaped, constituency-versus-count asymmetry) is untested in
models and humans alike; and whether impossibility is a difference of kind or degree is
disputed.** A learning-speed difference in a model is not, in any case, the analogue of
human neural selectivity. [Marr:A/I]

### 5.4 Out-of-distribution failures

The oldest test of the boundary is inflection, and it anchors Pinker's words-and-rules
account. Pinker and Prince argued that Rumelhart and McClelland's past-tense pattern
associator, described here only as the target, had no variable for "stem", so it could not
apply the regular suffix to arbitrary stems [@pinker1988language]. On the words-and-rules
account the regular form is a default rule over that variable, and irregulars are stored
in an associative lexicon [@pinker1999words]. German *-s* plurals and *-t* participles
behave as defaults although they apply to a small minority of nouns and verbs, so default
status does not come from type frequency [@marcus1995german]. [Marr:A] Encoder–decoder
networks were later said to answer the critique [@kirov2018recurrent], but their fit to
speakers' nonce-word judgements was unstable across runs [@corkery2019encoder], and on
German plurals they did not reproduce speakers' extension of minority suffixes to atypical
nouns [@mccurdy2020inflecting]. [Marr:C/A] McClelland and Patterson reply that a single
integrated mechanism can produce the dissociations [@mcclelland2002rules], and whether
minority-default generalisation can be learned by one mechanism from child-realistic input
remains open. [Marr:A/I]

The out-of-distribution evidence is the backbone of the boundary. On SCAN, a
sequence-to-sequence network reached 99.8% on a random split but 20.8% when test commands
were longer than training ones and 1.2% when a primitive seen only in isolation had to be
composed [@lake2018generalization]; on COGS, models scored 96–99% in distribution and
16–35% on generalisation [@kim2020cogs]. [Marr:C] Pretraining and better training largely
solved the lexical splits [@furrer2020compositional; @csordas2021devil] (the first a
preprint), but structural
generalisation remains hard: on SLOG every Transformer variant scored 0% on deeper centre
embedding while a structured parser scored 99.5–100% [@li2023slog]. [Marr:C] Every method
near ceiling on the length, compound-divergence and structural splits contains an explicit
grammar, parser, decomposition or executor [@zhou2023least; @drozdov2023compositional;
@qiu2022improving]. [Marr:C/A] On the symbolic camp's reading the scaffold does the
compositional work, but in least-to-most prompting the pretrained network itself parses
commands and composes primitives from a few exemplars, and whether executing a supplied
procedure counts as systematicity is unresolved. [Marr:C/A] In a test of 20,910 models on
formal-language tasks across the Chomsky hierarchy, only networks augmented with a stack
or tape generalised on context-free and context-sensitive tasks, while LSTMs also handled
counter tasks (a single study) [@deletang2023neural]. [Marr:C/A]

Pretrained and reasoning-tuned language models show the same signature at a higher
threshold. Models fine-tuned on "A is B" about fictitious entities assigned the correct
converse no higher likelihood than a random name, and GPT-4 answered celebrity-to-parent
questions 79% of the time but parent-to-celebrity 33% [@berglund2024reversal], a failure of
N2 that persists across scale [@allenzhu2025physics]; changing the training objective or
the representational design, as in reverse training, mitigates it
[@golovneva2024reverse; @wang2025reversal]. [Marr:C/A] GPT-4 decoded a shift cipher with
51% accuracy when the plaintext was probable and 13% when it was not, with rule and shift fixed [@mccoy2024embers], and performed
substantially below default on counterfactual variants such as arithmetic in other bases
[@wu2024reasoning], a failure of N1 if the variants are as hard for a rule-follower as the
defaults, which no human benchmark on the same variants has tested; a reasoning-tuned model
substantially outperformed earlier models on rare variants but still did better on
high-probability items (preprint) [@mccoy2024language]. [Marr:C/A] Accuracy on templated mathematics problems
dropped by up to 65% when one irrelevant clause was added [@mirzadeh2025gsmsymbolic], and
compositional tasks such as multi-digit multiplication degrade with depth
[@dziri2023faith]. [Marr:C] On world models, sequence models trained on taxi routes predict
next moves well while their implied maps fail coherence tests [@vafa2024evaluating], though
a model trained on synthetic Othello games acquired a linearly decodable board state
[@li2023emergent]. [Marr:C/A] On ARC-AGI-2, a benchmark built for efficient acquisition of
novel tasks, frontier systems scored 0.9–3.0% in May 2025 on tasks each solved by at least
two humans (preprint) [@chollet2025arcagi]; the 2025 competition winner reached 24% with
test-time training, and the organisers name per-task refinement loops as the year's theme
(non-peer-reviewed technical report) [@chollet2026arc]. [Marr:C]

Formal results explain part of this pattern. Under standard assumptions, a single pass of
a log-precision Transformer lies in the circuit class TC0 and cannot compute inherently
serial functions for unbounded inputs [@merrill2023parallelism; @hahn2020theoretical], while
a polynomial number of intermediate steps extends its power to P [@merrill2024expressive].
[Marr:A] This is the representational half of the boundary, and it is a version of N6:
intermediate steps supply a serial, readable buffer. The learning half is that training on
a finite distribution tends to select interpolants correct only on the training region,
even when a general algorithm is representable [@abbe2023generalization;
@liu2023transformers]. [Marr:A]

The gap has narrowed most for reasoning models trained by reinforcement learning with
verifiable rewards (RLVR), in which a sound symbolic checker supplies the reward:
DeepSeek-R1-Zero's accuracy on the 2024 American Invitational Mathematics Examination rose
from 15.6% to 77.9% [@guo2025deepseekr1]. [Marr:C] Whether RLVR adds reasoning or reweights
the base model's existing capacities is contested, since base models beat their RLVR
descendants when many samples are allowed [@yue2025does]; against this, prolonged RL beat
the base model at all k on tasks the base never solved, though on some mathematics tasks
the boundary fell or stayed level [@liu2025prorl], and a chain-of-thought-aware metric
indicates that RLVR extends the reasoning boundary [@wen2026reinforcement]. [Marr:C/A]
Natural-language olympiad proofs at gold-medal level, certified by IMO coordinators
(company blog) [@luong2025advanced], are the most direct challenge to the claim that
learned self-verification is unreliable; they are non-peer-reviewed and carry no
guarantee. Independent full-proof grading on the 2025 USA Mathematical Olympiad found no
publicly available reasoning model above 30% and most below 5% (preprint)
[@petrov2025proof], but it graded public models, not the systems behind the gold-level
scores, so it shows how often final answers and valid proofs diverge, not that those
results are wrong. [Marr:C] These results qualify,
without withdrawing, the boundary.

### 5.5 Planning, verification and LLM-Modulo

Classical planning gives the cleanest test of N4 because validity is decidable against a
formal domain model. Run autonomously, GPT-4 produced valid plans for about 12% of
instances across domains, and its zero-shot Blocksworld success with natural-language
prompts fell from 210 of 600 to 1 of 600 when action and predicate names were replaced by
unrelated words with the structure unchanged, and to 0 of 600 with random strings
[@valmeekam2023planning]; the renamed domain, Mystery Blocksworld, is part of the PlanBench
suite, whose paper reports the one-shot counterpart, 206 of 600 against 26 of 600
[@valmeekam2023planbench]. [Marr:C/A] The linking inference is that
a procedure over the domain model is invariant to renaming, so residual success did not
come from one. Chain-of-thought gains were subclass-specific: on 261 table-to-stack
problems GPT-4 rose from 3.8% to 59.3% with a demonstration for that subclass, gained almost
nothing from a general demonstration, and decayed as stack height exceeded the heights
shown [@stechly2024chain]. [Marr:C/A] Self-critique lowered accuracy in three of four
domains, graph colouring falling from 16% to 2%, because the model rejected most correct
answers [@stechly2025self]. [Marr:C] The reasoning model o1-preview solved 97.8% of
Blocksworld and 52.8% of Mystery Blocksworld but 23.63% of larger instances, falling
quickly beyond about 28 steps, and detected unsolvability poorly; a classical planner (Fast
Downward) solved all 600 instances of the standard and obfuscated sets with a guarantee, in
about 0.27 s on average, and the paper reports no planner run on the larger or unsolvable
instances (preprint) [@valmeekam2024llms]. [Marr:C] Answers also
survive corrupted reasoning traces [@valmeekam2025beyond], so intermediate tokens are not
reliably derivations on which answers depend. [Marr:C/A] Three qualifications apply. Most
PlanBench evidence comes from the benchmark's authors, and no human baseline on Mystery
Blocksworld exists, so whether humans would also depend on familiar names is untested
[@valmeekam2023planning]. Prompting alone (AoT+), with no external verifier, matched or
beat LLM-Modulo runs on standard Blocksworld and Logistics, though on an instance set not
shown to match [@sel2025llms]. A Transformer trained on A* search dynamics solved 93.7% of
unseen Sokoban puzzles optimally, without guarantees [@lehnert2024beyond]. The dispute over
autonomous planning is therefore open for unobfuscated, in-distribution instances, and the
evidence against it is strongest where names or sizes depart from the familiar. [Marr:C]

Kambhampati's LLM-Modulo architecture places the language model in a generate-test loop
with sound external critics that check each candidate against a formal model
[@kambhampati2024position]. It is **sound relative to its hard critics' models and
incomplete**, since nothing guarantees the generator proposes a solution. [Marr:A] With
VAL as the hard critic and up to 15 rounds, GPT-4 reached 82%, 70% and 10% on 50
Blocksworld, Logistics and Mystery Blocksworld instances each that it had failed one-shot,
and every returned plan was correct [@valmeekam2023planning]. The Mystery figure marks the
design's limit: a sound critic prevents error but cannot create success where the
generator has no useful prior. [Marr:C/A] On TravelPlanner the loop raised GPT-4-Turbo's
final pass rate from 4.4% to 20.6% (workshop preprint) [@gundawar2024robusta], and with o1
as generator external verifiers again supplied the guarantee [@valmeekam2025systematic].
[Marr:C] Two challenges stand. Katz and colleagues argue that the LLM should write search
components once rather than sit inside the loop [@katz2024thought], and the LLM-Modulo
authors accept incompleteness in exchange for flexibility beyond formal planning languages
[@kambhampati2024position]. The AoT+ result above is the second: its instance sets are not
reported, and it has not been tested on obfuscated domains or long plans [@sel2025llms].
[Marr:A] Formalise-and-solve designs add completeness where a complete solver applies
[@liu2023llmp] (preprint): translating travel-planning queries into constraints for an
SMT solver reached 93.9% on TravelPlanner against 10% for o1-preview planning directly,
and returned the unsatisfiable core of infeasible queries [@hao2025large]. [Marr:C/A] Solver-backed logical
reasoning is the one A-grade hybrid row in the matrix [@pan2023logiclm; @olausson2023linc],
and in geometry a neural model proposing constructions for a symbolic deduction engine
solved 25 of 30 olympiad problems [@trinh2024solving]; a later preprint reports that Wu's
classical algebraic method with the deduction engine, and no learned component, solves 21
of the same 30, and 27 of the 30 when combined with the neural system [@sinha2024wus].
[Marr:C/A]

The weak point of every hybrid is the translation from natural language into the formal
statement. In one benchmark of LLM-written planning problems, 96.1% parsed and 94.4% were
solvable but only 24.8% were semantically correct [@zuo2025planetarium], so a planner
returns a valid plan for the wrong problem; in a model-writer design every planner failure
came from GPT-4's translation of goals [@guan2023leveraging]. [Marr:C] Across planning,
mathematics, logic and program synthesis, **guaranteed truth-preserving inference is
performed by a discrete symbolic component, relative to a formal statement whose
translation from natural language is unverified**; where an LLM-written program replaces
the symbolic search, the guarantee disappears. [Marr:C/A] This is consistent with, but does
not establish, the classical claim that reliable reasoning needs a symbolic component: for
guarantees, only formally specified components have supplied them; for performance alone,
absorption of the symbolic function into learned components cannot be excluded, because a
score does not identify the component that produced it. [Marr:C/A]

### 5.6 Where the boundary lies

Set against N1–N6, the evidence locates the shortfall of networks trained end to end at two
points: what a single forward pass can represent, and what training on a finite
distribution selects. [Marr:A] Networks
trained end to end fail the joint test in a recurrent pattern; the remedies that work
(stacks, tapes, index embeddings, grammars, decompositions, executors, sound checkers)
supply, on the symbolic reading, what symbolic theories posit: addressable memory and
variables that range over positions or values independently of training frequency.
[Marr:A] This is consistent with the **weaker symbolic thesis**, that systematic
generalisation needs symbolic structure somewhere in the system. The thesis is testable
only if "symbolic structure" is identified mechanistically rather than inferred from
success, since otherwise every network success could be read as acquired structure and
every failure as evidence that structure is needed. It then predicts that any system
passing the N1–N6 test contains, under a constrained alignment class, variables that
generalise to disjoint fillers and play a categorical causal role (conditions K2, K4 and K7
of Section 6); a system that passed the behavioural test while no constrained alignment,
calibrated on compiled ground truth (K10), found such variables would refute it.
[Marr:A/I] The evidence does not license the stronger thesis, that no trained network can
acquire such structure: reverse-training mitigations, the Othello board state, structural
grokking [@murty2023grokking], the hierarchical bias induced by child-directed speech and
meta-learning show networks acquiring some of it under special conditions. Some used far
more data or training than humans receive (pretrained sequence-to-sequence models,
structural grokking); some came near child scale but only partially (a majority 0.73
hierarchical preference on question formation after 5 million words of child-directed
speech [@mueller2023plant]; filler–gap dependencies and islands from about 90 million
tokens of adult-directed text, about eight years of a child's input on the authors'
estimate [@wilcox2024using]); and meta-learned systematicity held only within its
meta-training distribution [@goodale2026fodor]. [Marr:C/A] Surface-string manipulation and genuine algorithmic
implementation are therefore distinguished not by the system's label but by which of the
six conditions a mechanism meets, and testing that requires looking inside.

## 6. Mechanistic tests: when continuous hardware compiles a discrete circuit

Causal abstraction gives a precise sense to "network N implements algorithm H": under an
alignment map between H's variables and N's states, swapping the aligned states between
inputs (an interchange intervention) changes N's output exactly as swapping the variables
changes H's output, and interchange-intervention accuracy measures how often it does
[@geiger2021causal; @geiger2025causala]. [Marr:A/I] This formalises Marr's
algorithmic–implementational relation, but as a family of relations indexed by the class
of admissible maps. Sutter and colleagues prove that, under five stated assumptions
(countable inputs, input-injective and output-surjective layers, matchable orderings of
algorithm and network, and a network that solves the task), non-linear maps can align any
network with any algorithm for the task at perfect interchange-intervention accuracy; the
proof is an existence proof and, as the authors note, guarantees neither that such a map
can be learned from limited data nor that it generalises. Empirically, they aligned
randomly initialised Pythia language models, which could not perform the task, with an
algorithm for it at 100% interchange-intervention accuracy; with disjoint sets of names in
training and test, however, no alignment was found for the randomly initialised model,
whereas the trained model still aligned, perfectly with non-linear maps and reasonably
well with linear ones [@sutter2025nonlinear]. [Marr:A/I] Geiger, Harding and Icard accept
that bare implementation is this weak and answer that, for explanation, admissible maps
are those that support prediction on unobserved inputs and under further learning
[@geiger2025causalb]. The class of maps is therefore part of the hypothesis, just as
Putnam's argument made it part of any claim that a physical system implements an automaton
[@putnam1988representation].

Chapter 12 states ten conditions (K1–K10) that jointly license the claim that continuous
hardware demonstrably compiles a discrete symbolic circuit. In short: a discrete symbolic
model stated in advance, with rivals (K1); a constrained alignment class tested against
random-model and control-task baselines (K2); high interchange-intervention accuracy (K3);
an alignment that generalises to disjoint fillers and greater lengths (K4); interventions
that stay on the network's own activation manifold (K5); exclusion of mixtures of
mechanisms and of shortcuts (K6); a categorical causal role for the aligned values, with
behaviour depending on value class rather than graded distance (K7); for recursion,
capacity-shaped failure and a matched human comparison (K8); convergence across seeds and
models (K9); and calibration of the method on compiled ground truth (K10). [Marr:A/I] K7
is the condition that separates a discrete variable from a graded algorithmic-level
format, and K4 is the mechanistic counterpart of systematicity.

The evidence divides into three tiers. **Compiled models meet the conditions by
construction**: programs in RASP and Tracr compile into Transformer weights that implement
discrete variables, production rules and binding exactly [@weiss2021thinking;
@lindner2023tracr], and a production-system language has been compiled into Transformer
computations for in-context learning [@smolensky2025mechanisms]. [Marr:A/I] This is a
computability result: it shows that the hardware can carry symbols, not that training finds
such solutions. **Trained networks
meet subsets.** Small networks trained on modular addition implement exact,
reverse-engineered algorithms, but different seeds and architectures find different ones
[@nanda2023progress; @zhong2023clock]. [Marr:A/I] Language models track entities with
binding identifiers [@feng2024language], mix several binding mechanisms
[@gurarieh2026mixing], and a hypothesis-first study of 13 open models found heads that map
tokens to abstract variables, induce over them and retrieve their bound tokens, with the
variables decoded at about 98% accuracy on disjoint tokens in Llama-3.1 70B; the variables
were not perfectly abstract, and the result comes from one laboratory
[@yang2025emergent]. [Marr:A/I] For syntax, ablating either of two number units
in an LSTM language model brought agreement in incongruent conditions to around chance
(87.2% to 54.2% for one unit), and the mechanism correctly predicted the model's own
failure on nested agreement [@lakretz2019emergence; @lakretz2021mechanisms]; causal
mediation in Transformers found sparse, structure-dependent agreement mechanisms
[@finlayson2021causal; @boguraev2025causal]. [Marr:A/I] **No mechanism in a pretrained
language model has been shown to meet all ten conditions**, and no recursive mechanism has
been shown in any trained language model. [Marr:A/I]

The probing caution is an A-grade method row in the matrix: probing classifiers can decode
properties a network does not use, so decoding needs control tasks and causal follow-up
[@hewitt2019designing; @elazar2021amnesic; @ravichander2021probing]. [Marr:A/I] Subspace
interventions can produce interpretability illusions [@makelov2024subspace], answered by
a reply on what such interventions can show (preprint) [@wu2024reply]; aligned features can be
parasitic on others [@sutter2026parasite]; and several distinct mechanisms can fit the
same behaviour [@meloux2025everything]. [Marr:A/I] On binding, the reported evidence leans
toward a graded format under K7. [Marr:A/I]

The positive findings support two readings that answer different questions and are
compatible: a **vindication** reading, that symbolic machinery is needed and turns up even
in networks trained without it, and a **challenge** reading, that it can be acquired
rather than innate [@pavlick2023symbols; @smolensky2022neurocompositional]. A
**deflationary** reading follows from the documented approximations and failures.
[Marr:A] None of the three readings has yet been tested on a mechanism that meets K1–K10.
Until one is, the vindication reading rests on partial abstractions, the challenge reading
partly on preprints and on attention maps without causal tests, and the deflationary
reading on failures that a better-trained or differently evaluated network might not show:
a prompted larger Transformer already does not show one such failure on nested agreement
[@lampinen2024can], although at greater depths a preprint finds the failure in most of 12
models and only parity with humans under prompting [@zhang2026humanlike]. [Marr:A/I] Whether a network implementing binding vindicates or refutes the classical view
depends on whether constituents must be causally efficacious tokens
[@fodor1990connectionism] or may be graded [@smolensky1988proper]. [Marr:A/I] One
biological comparison is instructive, on this review's reading: the insect head-direction
and steering circuit is the clearest case in which an algorithm over a register has been traced
to identified cells and tested by perturbation in an animal [@seelig2015neural;
@kim2017ring; @westeinde2024transforming], and it too shows a discrete set of cells
carrying an analog value. [Marr:A/I]

## 7. Unresolved debates inside the symbolic camp

Table 6 maps the camp's internal debates, condensed from Chapter 13. Each row gives the
main positions and proponents, the landmark exchange, the evidence that would decide it
and its status.

Table 6. Internal debates of the symbolic camp.

| Debate | Positions and proponents | Landmark exchange | Decisive evidence | Status |
|---|---|---|---|---|
| Globality of central cognition | Central cognition resists computation (Fodor); computational central system (Samuels); massive modularity (Pinker, Sperber, Carruthers) | [@fodor2000mind] / [@pinker2005mind]; [@samuels2010classical] | Size of tractability parameters; a formal relevance relation | Globality formalised as intractability [@thagard1998coherence; @vanrooij2003tractable], which binds every architecture, probabilistic rivals included; massive modularity relocates it to evolution |
| Massive modularity versus a domain-general algebraic workspace | Massive modularity (Cosmides, Tooby, Pinker); library model (Samuels); modularisation (Karmiloff-Smith); domain-general workspace: global neuronal workspace (Dehaene), multiple-demand system (Duncan) [@dehaene1998neuronal; @duncan2010multiple] | [@cosmides1989logic] / [@sperber1995relevance]; [@varghakhadem1995praxic] | Disrupting a general medium abolishes cross-domain combination | Mixed architecture; social-contract effect replicated [@sugiyama2002cross], module contested; grammar-module dissociations weakened; encapsulation graded [@swinney1979lexical; @tanenhaus1995integration] |
| What is unique to language (FLN) | Recursion only (Hauser, Chomsky, Fitch); Parallel Architecture (Pinker, Jackendoff) | [@hauser2002faculty] / [@pinker2005faculty]; [@fitch2005evolution]; Pirahã [@everett2005cultural] / [@nevins2009piraha] | A non-recursive computation specific to humans and language | Unresolved, partly definitional; the FOXP2 recent-selection premise is unsupported [@atkinson2018evidence] |
| Evolution of language | Gradual (Pinker, Jackendoff; Martins, Boeckx); single-step Merge (Berwick, Chomsky) | [@berwick2016why] / [@martins2019language]; [@berwick2019all] | An operation weaker than set formation; nested-only systems | Unresolved; arguments at different levels |
| Origin of concepts | Nativism (Fodor, Rey); bootstrapping (Carey, Beck); rationalist learning (Margolis, Laurence) | [@rips2006giving] / [@margolis2008learn]; [@rey2014innate] / [@carey2015theories] | A formal account of expressive power both sides accept | Unresolved; turns on an unshared definition |
| Formats | Real-valued magnitude symbols (Gallistel); analog number system (Carey, Beck); rational contents (Clarke, Beck); pluralism (Quilty-Dunn); iconic perception (Block) | [@clarke2021number]; [@block2023border] | Exact substitution in the number system; independent feature loss in perception | Pluralism widely accepted inside the camp (no survey measures how widely); three notions of discreteness |
| One language of thought or many | One Mentalese (Fodor); many (Dehaene) | [@quiltydunn2023best]; [@dehaene2022symbols] | Cross-domain transfer and cross-decoding; a high-powered priming replication | Format supported; uniqueness graded; cross-domain priming failed replication [@tooley2026lack] |
| Language and thought | (a) Chomsky; (b) Fodor, Pinker, Gallistel; (c) Carruthers, Spelke; (d) Dehaene; (e) Jackendoff | [@fedorenko2024language] / [@watumull2024language]; [@monti2012logic] / [@prado2011brain] | Late first-language learners on aphasia-tested tasks | (b) or (d) for the adult vehicle, (c-dev) for particular concepts, (e) for online use; necessity thin, not replicated (Section 4.5) |
| Format of deduction | Mental logic (Rips, Braine); mental models (Johnson-Laird, Khemlani) | [@khemlani2012theories] | Behavioural signatures separating schemas from models | Unresolved; not decidable by localisation |
| Molecular addressable memory versus circuit engrams | Molecular store (Gallistel, King); engram connectivity (Tonegawa, Josselyn, Ryan) | [@langille2020locating]; [@ryan2015engram] | A write test for a learned interval; independent replication of the Purkinje result | Unresolved; addressability separated from substrate |
| Role of association | Associative framework rejected (Gallistel); dual route (Pinker, Ullman); hybrid (Marcus); minor rules (Albright, Hayes) | [@ullman1997neural] / [@bird2003deficits]; [@albright2003rules] | A multi-site matched-item aphasia study | Three challenges distinguished; infant rule evidence not robust |
| Implementation | Implementation only (Fodor, Pylyshyn, McLaughlin); integrated levels (Smolensky); built-in hybrid (Marcus); learned implementation (Pavlick); emergence tested by causal abstraction (Geiger) | [@fodor1990connectionism]; [@lake2023human] / [@goodale2026fodor] | Causal tokening under constrained alignment (Section 6) | Unresolved; emergent-head result unreplicated outside one laboratory |

[Marr:C/A/I]

The brief names two debates. On **massive modularity versus a domain-general algebraic
workspace**, Pinker's modular computational theory of mind holds that "the human mind is a
naturally selected system of organs of computation" [@pinker1997mind; @pinker2005mind], and the evidence
favours a mixed architecture. The specialised calculators of Section 3 are modules in the
sense of dedicated computation, and the human ability to compose their outputs (Section 4)
is the domain-general component; reorientation supports specialised computation more
securely than encapsulation (Section 3.1), and the strongest test (does disrupting a
general medium abolish cross-domain combination?) was run with language as the candidate
medium, which, when blocked or lost, did not abolish the combination. [Marr:A] The other
candidate media have not been tested this way. The global neuronal workspace posits
long-distance neurons that make one representation available to many specialised
processes [@dehaene1998neuronal]; a preregistered adversarial test addressed conscious
access, not cross-domain combination [@cogitate2025adversarial; @naccache2025gnw]; and
damage to the multiple-demand network, not the language network, predicts loss of fluid
intelligence [@woolgar2018fluid]. Whether such a medium has a domain-general syntax or is
only a shared bulletin board is untested. [Marr:A/I] Globality cuts both ways: belief
fixation formalised as coherence maximisation is intractable in the general case on any
architecture unless its parameters are small [@thagard1998coherence;
@vanrooij2003tractable], so it counts against neither modular nor central accounts in
particular, and massive modularity relocates the intractability to evolution. [Marr:C] On
**molecular addressable memory versus neural circuit abstraction**, three claims must be
separated. That learned quantities are stored as readable symbols is well supported
behaviourally (path integration, interval timing, cache memory) [@gallistel2009memory].
[Marr:C] That associative synaptic weights cannot be those symbols rests on coding
arguments and dissociations, not proof. [Marr:I] That the symbols are intracellular
molecules is least supported. [Marr:I] The best evidence for a cell-intrinsic store is the
Purkinje-cell interval engram, replicated only within one laboratory network
[@johansson2014memory; @jirenhed2017learned]; the RNA transfer of sensitisation in
*Aplysia* [@bedecarrats2018rna] is unreplicated and read by critics as nociceptive
sensitisation [@walters2018nociceptive]; engram studies show that tagged ensembles suffice
to express memories, and one dissociates retrieval from synaptic potentiation
[@ryan2015engram]; and the synaptic answer to molecular turnover, PKMζ maintenance, faces
normal memory in knockouts [@volk2013pkm; @lee2013prkcz], answered by compensation from
other kinases [@tsokas2016compensation]. [Marr:I] The opposed positions can be compatible
at different levels, since addressability is an algorithmic property and substrate an
implementational one, but neither side has conceded this. A cross-cutting observation from
Chapter 13 applies to most rows: much of the disagreement arises when an argument at one
Marr level is answered with evidence from another.

## 8. Integrated comparison across systems

Table 7 brings the evidence together. Each cell gives a verdict, the Marr level of the
evidence and its strength on the matrix scale (A, B or C; "none" where no study meeting
the review's standards was located).

Table 7. Symbolic criteria across five kinds of system.

| System | Discreteness | Operations over variables | Role–filler binding | Hierarchical recursion | Systematic OOD generalisation | Truth-preserving inference | Addressable memory |
|---|---|---|---|---|---|---|---|
| Adult humans | Met: discrete numeral lists needed for exact large sets; object indexes · A/I · B | Met: default rules, algebra, successor function; run outside the language network · C/A, I · A for locus, B for signatures | Met up to about four arguments; role codes contested · A/I · B | Met: structure dependence, modality-independent syntax, spontaneous centre-embedding · C/A/I · A | Met, with content effects; novel depths · C/A · B | Met, with content effects; deduction partly language-independent (thin) · A/I · B | Implied by behaviour; no store located · C/I · B behaviour, C substrate |
| Pre-linguistic infants | Object indexes D1 (one group), D2 by inference (contested); number D1 not D2 · A · A for the analog number format (ratio signature; a limit that counts against D2, not positive support for discreteness), B otherwise | Domain-specific (approximate arithmetic); domain-general rules failed replication · A · the approximate-number row is A for its ratio signature, but its arithmetic and ratio components are single studies; C for domain-general rules | Index–feature binding (one group); agent–patient roles (single study) · A · B/C | Two-level sets; repetition of repetitions (single study) · A · C | Number cross-modal at birth; new-token rules null · A · B and C | First-year disjunctive syllogism contested; exclusion in search appears only at 17–20 months, after language onset · A · C | Index persists after feature loss; addressing untested · A · C |
| Non-human animals | D1 met with analog values; discrete reference in alarm calls · A/I · A; small-set object-index signature contested · A · C | Met within domains: path integration, transitive inference, rule neurons · C/A/I · A; path integration in birds shown only at short range or in development · C · C | Met for social roles over fixed-arity relations; not across domains · A · A | Not shown: macaques' nested outputs one or two items beyond trained length; monkeys and crows tested only at trained depth; graded across species · A · B | Within domains: transitive inference, rule neurons (A); ephemeris, untrained numerosities (B); no cross-domain reuse · C/A · A within, B absence | Transitive inference, exclusion; disjunction contested; counterfactuals undemonstrated · A · A/C | Stored vectors, heading registers and number-tuned units (read/write registers), caches · C/A · A for registers in insects, rodents and monkeys (memory reading of monkey units disputed); barcodes · I · B; retrieval by address untested; no long-term store at A; substrate unlocated |
| LLMs | Discrete tokens at the interface; internal variables approximate and graded · A/I · B | Partial; accuracy tracks probability and familiarity · C/A · A (failure profile) | Fails for stored relations (reversal curse); partial in context (binding identifiers) · C/A/I · A failure, B mechanism | Partial: sparse, construction-specific mechanisms; no recursive mechanism shown · A/I · B | Lexical splits largely solved; structural, length and novel-task splits fail · C/A · B | Not guaranteed; collapses under renaming; local steps often valid · C/A · B | No addressable store in weights; intermediate steps act as a serial buffer · A · B (formal) |
| LLM-Modulo and neurosymbolic systems | Met in the symbolic component by construction · A · A (construction) | Met in solver or verifier, relative to the formal statement · A · A for solver-backed logic | Met in the formal representation · A · B | Met where a grammar, parser, stack or tape is supplied · C/A · B | Restored on structural splits with explicit structure; bounded by translation · C/A · B | Sound relative to verifier models, incomplete; translation unverified · C/A · A logic, B planning | Met by construction (stacks, tapes, external stores) · A · B |

[Marr:C/A/I]

Human cells report competence inferred from performance; measured human deduction shows
content effects like those of language models, and on the Wason selection task humans
performed much worse than large models [@lampinen2024language]. What separates them in the
evidence reviewed is robustness to manipulations that leave the problem unchanged, such as
renaming and counterfactual alphabets [@lewis2024using]. [Marr:C/A]

Read across rows, the table shows five profiles. Animals have discrete variables, operations
and role binding within domains, at A strength, but neither hierarchy nor cross-domain
reuse has been shown.
Infants have signature limits and domain-specific operations, with the domain-general claims
failing replication. Adult humans add hierarchy and, on inferential evidence, cross-domain
composition, with the necessity evidence for language-independent thought thin. Language
models show partial, approximate versions of every property, with A-grade failure profiles
on role binding and operations over variables, while hybrids meet the criteria in their
symbolic components by construction and inherit an unverified translation step. Read down
columns, the criterion with the sharpest boundary is hierarchical recursion, not shown
outside humans and hybrids at the standard of spontaneous generalisation to unseen depths;
the criterion with the weakest implementational evidence everywhere is addressable memory,
demanded by every symbolic architecture and, as a long-term store, located at the
implementational level in no biological system. [Marr:C/A/I]

## 9. Limitations of this review

**Framing exclusions.** The charter (§4.1) excludes the probabilistic-inference,
prediction-based, connectionist pattern-matching and text-prediction framings of
intelligence that it names, and engages statistical or associationist models only where
symbolic cognitive scientists offer refutations. This shapes what the review can conclude.
It can report where associative accounts fail under decisive manipulations and where they
survive, but it does not evaluate rival frameworks on their own terms, so it cannot say
whether a rival explains the surviving cases better. The honesty clause (§4.2) was applied
to report counter-evidence, failed replications and network successes, and the
verification pass re-checked claims on both sides, but asymmetric scrutiny remains a risk
because the search plan was organised around the camp's own questions.

**LLM-assisted method.** Notes, chapters, the evidence matrix and this report were drafted
by LLM agents under human direction, with adversarial review passes and bibliographic
verification of every cited work. LLM agents can misread sources, compress qualifications and carry an error
from a note into a chapter; the review logs record corrections of exactly these kinds. The
grades in the evidence matrix are the review's judgements, not a formal meta-analysis.

**Verification limits.** The bibliography holds 2,204 entries: 2,154 verified, 49
corrected and 1 unverifiable, with one further record excluded as not found; only verified
and corrected entries are cited here. The fidelity of the notes' claims to their sources
was recorded as supported for 1,792 entries, partially supported for 369, misrepresented
for 8 and not checked for 35. The bibliography includes 79
preprints, 49 non-peer-reviewed works and one retracted paper, cited only as retracted.
Several sources are known only from abstracts or were never read in full: the sea-lion
studies of Herman (1989), Gisiner and Schusterman (1992) and Schusterman and Gisiner (1988)
are known from abstracts, and the 1997 sea-lion chapter is unread, so whether the sea lion
represented roles cannot be settled; two exchanges on bat grid cells are known from
abstracts only; Dayan's review of Gallistel and King was read only for its opening
paragraph; the full texts of two deduction papers [@monti2009boundaries;
@reverberi2009cortical] and the published reply of Monti and Osherson
[@monti2012logic] were not reached; two of the three aphasic false-belief cases are counted
from their abstracts; and the figures of the launching-replication study come from the
submitted version. Three items on neural implementation and memory were left incomplete
when the verification pass ended (round-2 items S01, S06 and S08): (S01) no rejoinder by
the PKMζ-knockout authors to the compensation account was located or checked; (S06) the
network-model critiques of Gallistel and King's argument are known only through an
encyclopedia's report [@rescorla2015computational], used in no chapter, and no reply by
Gallistel to them was located; and (S08) whether Raymond and Medina's review of cerebellar
timing [@raymond2018computational] is independent of the laboratory whose work it assesses
is unresolved, since Medina has modelled network timing [@medina2000timing] and
co-authored with the Lund group. These items bear on the memory row of Table 6 and on the
addressable-memory column of Table 7.

**Scope and length.** The fourteen chapters run from 13,000 to 19,134 words, longer than
the targets set for them (3,500 to 10,000 words), and the chapter digests run 2,378 to 3,661
words against a target of 1,200 to 2,000; this is an accepted deviation, made to keep
counter-evidence and qualifications that shorter texts would have dropped.

**Literature cut-off.** Searches ran to 7 December 2026 and include preprints through 2026.
Fast-moving areas (reasoning models, mechanistic interpretability, impossible-language
studies) will have moved since, and several of the most direct challenges (olympiad proofs,
emergent symbolic heads, scaling of impossible-language gaps) rest on preprints or single
laboratories.

## 10. Conclusion

The brief asked for the strongest evidence for discrete symbols, how they work with and
without language, and where the boundary of genuine reasoning lies. **The most decisive
evidence for discrete variables and operations over them comes from comparative
manipulations**: animals compute with variables and operations that the associative
accounts tested fail to predict under decisive manipulations, but in specialised
calculators whose values are mostly analog and whose operations do not travel across
domains; this is a lead in manipulations that identify the controlling variable, not a
finding that symbols are better evidenced in animals than in human language. **What humans
add is composition**: hierarchy that generalises to unseen depths, an operation that reuses
structure across contents (whose shared code is inferred, not shown), structured
counterfactuals (whose multi-step propagation is not yet shown) and an attitude-embedding
format, built in part with the help of public
symbols, but, for the adult abilities tested and on thin evidence, not running on natural
language. On the review's synthesis, **the boundary of genuine reasoning is architectural
but not tied to a substrate**: it is crossed only by a system that contains variables with
bindings, role–filler independence, structure-sensitive composition, truth-preserving
inference over a model, distribution-independent generalisation and a readable store,
whether these are built in, compiled or, in part, learned; the review argues that these
conditions are jointly necessary, not that they are sufficient. Language models meet these
conditions partially and approximately; hybrids meet them in their symbolic components and
inherit an unverified translation. The open problems are correspondingly precise: an
independent test of an addressable store, a matched constituency-versus-count contrast in
humans and models, multi-laboratory tests of the infant claims that remain single studies,
and a mechanism in a trained network that meets all ten conditions for compiling a
discrete circuit. [Marr:C/A/I]

## Relation to the semantics and harness (non-evidential)

This section relates the report to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and to the symbolic harness (`semantics/spec/`,
`src/fable_harness/`). Under ADR-0006 it is non-evidential: it adds no empirical claim,
cites only works cited above and synthesises the fourteen chapters' relation sections. CFS is a definitional semantics, not a theory of
human or animal cognition: it "does not prove that any human, machine, institution or
lineage belongs to the classes defined" (Part 0, "What this document does not
claim"). Evidence can bear on its definitions, never prove or refute
them. The candidates CFS-S01 to CFS-S12
(`semantics/spec/01_cfs_strengthening_proposals.md`) await author approval and are kept
apart from the baseline. Harness milestones M1 (CFS-IR, Z3 compiler) and M2 (kernel core)
are implemented, ahead of the specs' required sign-off (audit 05, L1-01); M3 to M5 are
only specified. Marr tags describe the cited evidence, never the CFS grain index ℓ. Specs
00 to 03 are in `semantics/spec/`; audit 05 and audit 03 are
`semantics/audit/05_owner_additions_audit.md` and `semantics/audit/03_repo_crosswalk.md`.

### Bearing on the Claude Fable Semantics

1. **Value individuation.** *Locus:* Part IV, "Representation is derived"; Part II,
   "Organizations". *Report claim:* Executive summary, Section 3.1: format is fixed by
   the state differences downstream operations are sensitive to, and the heading register
   is D1 without D2 [@lyu2022building; @seelig2015neural; @kim2017ring]. *Bearing:*
   analogy only. *Argument:* CFS individuates values alike: "two states are one value when
   no admitted response of the containing organization tells them apart under its normal
   conditions". Port values may be "paths, functions, fields" (Part
   II), so CFS neither requires D2 nor excludes analog values. [Marr:A]
2. **Decisive manipulations.** *Locus:* Part 0, "What this document does not claim";
   Derivation 9. *Report claim:* Section 3.4, Table 3: associative accounts fail when a
   manipulation changes the computed variable with reinforcement history held constant
   [@wittlinger2006ant; @schmidtkoenig1960sun; @jensen2019reward; @balsam2009temporal],
   and survive for array same/different tasks and infant rule learning [@young1997entropy;
   @visser2026manybabies]. *Bearing:* supplies a test case. *Argument:* By Derivation 9,
   when two systems share an input–output projection and differ on an account claim, "no
   function of the projection agrees with the claim on both". Stilts and clock shifts play
   the part of its separating edit, an edit to an internal port; the survivors are test
   cases too.
3. **Selection histories and novel inputs.** *Locus:* Part IV, "Provenance"; Derivation 3,
   corollary and "Consequence". *Report claim:* Section 5.4: SCAN 99.8% against 20.8% and
   1.2% [@lake2018generalization]; failures from one irrelevant clause or a less probable
   output under a fixed rule [@mirzadeh2025gsmsymbolic; @mccoy2024embers]. *Bearing:*
   constrains. *Argument:* Derivation 3 puts what a history leaves open "at new kinds of
   change" only for populations that depend on pairs "only through an aspect" or compose.
   Length and composition splits fit; failures under a fixed rule show that the rule
   cannot be assumed to be the aspect trained models read, and "The population ... is part
   of the claim". Chapters 09, 10 and 12 agree that CFS does not classify gradient
   training, so the derivation reaches trained networks only conditionally.
4. **Identification versus production.** *Locus:* Part III, "The respect is the query";
   Part VII, "Identification". *Report claim:* Section 6: probes decode properties a
   network does not use [@hewitt2019designing; @elazar2021amnesic]. *Bearing:* analogy
   only. *Argument:* Of identification and production, "the first answer is not the
   second"; information and fidelity "come apart in both directions".
5. **The class of maps.** *Locus:* Part IV, "Transports"; Part V, (E); Part XV, Attack A;
   candidate CFS-S10. *Report claim:* Sections 1 (third linking rule) and 6:
   implementation claims are informative only relative to a stated class of alignment
   maps; under stated assumptions, including a network that solves the task, non-linear
   maps can align it with any algorithm for the task (an existence proof); random models
   aligned too, but with disjoint names an alignment was found only for the trained model
   [@putnam1988representation; @geiger2025causala; @geiger2025causalb;
   @sutter2025nonlinear]. *Bearing:* genuine tension (cuts against).
   *Argument:* Each port is computed by "one map π_w from a fixed set of ports of D", with
   no bound on the map. By the third rule, an Account under an unrestricted declared map
   may come cheap. The baseline guards with provenance, not (E): "A declared transport
   does not make an occurrence represent anything" (Part IV), and Attack A admits only a
   counterexample "with a non-declared transport". Neither (E) nor (R) bounds the map
   class. CFS-S10's claim that (F1) is strictly stronger than whole-model causal
   abstraction is unchecked on its abstraction side (audit 05, L3-06).
6. **Newness and bootstrapping.** *Locus:* Part X, "Newness"; Part IV, "Provenance"; Part
   XV, Attack D. *Report claim:* Section 4.2: the Fodor–Carey dispute "turns on a
   definition of expressive power the two sides do not share" [@fodor1975language;
   @rey2014innate; @carey2015theories]; a model learns the cardinal principle as a
   recursive program over symbolic primitives [@piantadosi2012bootstrapping]. *Bearing:*
   supplies a test case. *Argument:* "A notation that makes known contents tractable is
   not new content at that grain" resembles Carey's conditional concession and moves the
   dispute to a declared grain without settling it. If the model retains a program among
   candidates, Part IV classes the output as selected, so the episode tests, without
   refuting, Attack D's rewriting of construction as selection (chapter 07).
7. **Ownership in hybrids.** *Locus:* Part X, "Ownership"; Part XII, "System boundary and
   continuity". *Report claim:* Sections 5.4 and 5.6: every method near ceiling on
   structural splits contains an explicit grammar, parser, decomposition or executor
   [@zhou2023least]; the weaker thesis puts structure "somewhere in the system".
   *Bearing:* constrains. *Argument:* Outside work "remains an outside contribution
   however it is executed inside", and "where the boundary is drawn decides". Boundaries
   are "declared before the attribution", but CFS gives no rule for drawing them, so
   attributions to hybrids are only as good as the declared boundary.
8. **Reason use and emitted text.** *Locus:* Part IX, "Reason use"; Derivation 9. *Report
   claim:* Section 5.5: answers survive corrupted reasoning traces [@valmeekam2025beyond];
   Section 5.2: fluent text alone does not show reasoning [@mahowald2024dissociating].
   *Bearing:* shows an assumption is non-trivial. *Argument:* A response unchanged when
   the represented connection is reversed "has not used the reason, whatever reasons are
   reported for it", and Derivation 9 extends this to "attribution from emitted text".
9. **Post-hoc narrowing.** *Locus:* Part III, "Scope, and a question that can be wrong";
   Part XIII, "Barriers". *Report claim:* Section 5.6: the weaker thesis is testable only
   if structure is identified mechanistically; the stronger is not licensed, as networks
   acquire some structure [@murty2023grokking; @goodale2026fodor]. *Bearing:* supports, on
   method only. *Argument:* "a narrowing adopted after a failure is a new claim at a new
   index" bars reading every success as acquired structure and every failure as a need for
   it, and "A finite list of failures is not a barrier proof".
10. **Scoring by class.** *Locus:* Part V, "Fidelity at a standard"; candidate CFS-S08.
    *Report claim:* Section 5.4: near-ceiling random splits beside length and composition
    splits far below them [@lake2018generalization; @kim2020cogs]. *Bearing:* motivates.
    *Argument:* A pooled score would hide this pattern, the hazard behind the rule that
    "Scoring each contrast class separately is what stops a rare contrast from being
    bought with a common one". The splits illustrate the rule; they do not test (FS).

### Bearing on the harness

1. **Solver-decided design.** *Locus:* spec 00 §1.2; `check_account` in
   `src/fable_harness/kernel/f2_a_nc_nv.py` (M2, implemented). *Report claim:* Section
   5.5: guaranteed inference comes from a discrete component relative to a formal
   statement; LLM-Modulo is sound relative to its critics and incomplete
   [@kambhampati2024position; @valmeekam2023planning; @pan2023logiclm]. *Bearing:*
   motivates the design. *Argument:* The language model writes CFS-IR and a kernel decides
   (Z3; Clingo is M3, pending), placing guarantees where the report finds them. The design
   inherits the limits: soundness relative to the encoding (a derivation's receipt "covers
   the contract within the derivation's stated scope", Part IX, "Receipts") and no
   completeness: a sound critic "cannot create success where the generator has no useful
   prior" (Mystery Blocksworld, 10%).
2. **Baseline echo.** *Locus:* spec 02 §3.4, item 1; `validate_and_echo_organization` in
   `src/fable_harness/kernel/algebra_checks.py` (implemented; its MCP tool is M4,
   pending). *Report claim:* Section 5.5: 96.1% of generated problems parsed but 24.8%
   were semantically correct [@zuo2025planetarium]; in a model-writer design every planner
   failure came from translation [@guan2023leveraging]. *Bearing:* cuts against.
   *Argument:* Spec 02 says the echo "Closes the Planetarium/Logic-LM autoformalization
   gap", but it echoes the model's own organization against no independent target. Audit
   05 calls this overstated (L9-05) and finds that an empty replacement edit flips the
   inferred respect to "production" (L5-01); audit 03 (Challenge 1) asks for equivalence
   checks against hand-formalised references.
3. **Metamorphic relabelling gate.** *Locus:* spec 02 §3.4, item 2 (M4;
   `mcp/metamorphic.py` not built); the `run_metamorphic_relabelling_trials` field of
   `CheckAccountInput` (`src/fable_harness/ir/mcp_schemas.py`). *Report claim:* Section
   5.5: zero-shot Blocksworld success fell from 210 of 600 to 1 of 600 when names were
   replaced [@valmeekam2023planning]. *Bearing:* constrains. *Argument:* The evidence concerns the
   language model's sensitivity to names, but the gate permutes finished IR, so it tests
   the kernel's equivariance (Derivation 8), not the driver's translation. Audit 03
   (Challenge 5) asks to test the language model. The trial count is stored; no trial
   runs.
4. **Typed counterexamples.** *Locus:* spec 02 §3.4, item 3; `VerdictEnvelope`
   (`src/fable_harness/ir/verdicts.py`) and `extract_minimal_failing_subset`
   (`src/fable_harness/kernel/f1_portfolio.py`). *Report claim:* Section 5.5:
   self-critique lowered accuracy in three of four domains [@stechly2025self]; a solver
   returned the unsatisfiable core of infeasible queries [@hao2025large]. *Bearing:*
   constrains. *Argument:* The report favours external checking over self-critique, and a
   minimal failing subset parallels an unsatisfiable core. It does not report that typed
   feedback raises accuracy; audit 05 (L9-05) finds spec 02's "proved ... (87% vs 60%)"
   generalises a single-domain contrast. Their case is diagnosability.
5. **Timeouts and caps.** *Locus:* spec 03 §7.3 (a timeout "MUST NEVER be coerced" into a
   verdict); `KernelResourceCaps` in `src/fable_harness/kernel/f1_portfolio.py`; candidate
   CFS-S12. *Report claim:* Section 7: coherence maximisation is intractable in general on
   any architecture unless parameters are small [@thagard1998coherence;
   @vanrooij2003tractable]. *Bearing:* analogy only. *Argument:*
   `semantics/research/02_solver_algorithms_z3_clingo.md` §§6.1 and 6.3 put deciding (F1)
   at Π2P-completeness and seek tractability in small parameters, as the report does for
   coherence; CFS says a tractability claim "carries a resource index" (Part VIII,
   "Recoding"). Audit 05: the finite (F1) path ignores the time budget (L7-03), and the
   asserted fixed-parameter bound is unproved (L3-04).
6. **No organizations from weights.** *Locus:* spec 00 §1.3 (Gap 4 deferred);
   `evaluate_provenance` in `src/fable_harness/ir/primitives.py` (an M3 item, built
   early), which returns "unsettled" without a `ThetaInterface`. *Report claim:* Section
   6: no mechanism in a pretrained language model meets all of K1–K10, and several
   mechanisms can fit one behaviour [@meloux2025everything]. *Bearing:* motivates the
   design. *Argument:* Declining to infer organizations from weights fits this evidence.
   But `PortMapEntry` (`src/fable_harness/ir/transport.py`) accepts any finite value table
   or IR expression over its source ports, so the map-class tension reaches the harness.
7. **Narrowing guard.** *Locus:* spec 02 §2.7.2, `ScopeAndNormalLedger`; the `ledger`
   argument of `check_account`. *Report claim:* Section 5.6, the testability condition on
   the weaker thesis. *Bearing:* analogy only. *Argument:* Requiring a new `contract_id`
   after a post-failure narrowing enforces the same discipline, but audit 05 finds the
   guard bypassable (L5-03).
8. **Graded standards.** *Locus:* spec 02 §2.7.5 (CFS-S08); `GradedStandardFS` and
   `evaluate_fs_standard` in `src/fable_harness/ir/verdicts.py`. *Report claim:* the
   Section 5.4 splits [@lake2018generalization; @kim2020cogs]. *Bearing:* motivates.
   *Argument:* Per-split reporting needs per-class standards, but `check_account` checks
   exact fidelity only and never calls `evaluate_fs_standard`.
9. **Accuracy without a checker at inference.** *Locus:* spec 02 §3.4, "Grounding
   Empirical Literature Mitigations". *Report claim:* Sections 5.4 and 5.5: RLVR, whose
   checker supplies only the training reward [@guo2025deepseekr1]; gold-level proofs
   (company blog, no guarantee) [@luong2025advanced]; AoT+ prompting [@sel2025llms]; a
   search-trained Transformer [@lehnert2024beyond]. *Bearing:* cuts against an accuracy
   rationale. *Argument:* Though contested, these leave the guarantee (Section 5.5) as the
   rationale for an external kernel.
10. **Slot-tracker witness.** *Locus:*
    `semantics/research/03_witnesses_and_part_xv_workbench.md` §2.5; spec 03 §8.1, row
    W1-08 (M3, pending). *Report claim:* Section 3.3: the infant three-item limit supports
    discrete index values, contested by continuous-resource accounts
    [@feigenson2003tracking; @bays2008dynamic; @schurgin2020psychophysical]. *Bearing:*
    constrains. *Argument:* The note's tracker is "Mirroring the ~3-item infant
    object-file limit"; given the contest it is a formal stress test, not an infant model.
    Derivation 10 "is not a claim that any actual infant, animal, or program has been
    shown to instantiate it".

### Tensions and counter-evidence

- **Strongest against CFS: the map class (genuine tension, open).** CFS item 5 and harness
  item 6, as chapters 00, 12 and 13 also judge. Other chapters' strongest constraints
  (complexity, 01; neural linking, 02 and 08; graded discrimination, 04; the slot reading,
  05) limit applications; this one bears on (E).
- **Strongest against the harness: translation (cuts against; chapters 09 and 10 agree).**
  Every hybrid's weak point is the unverified translation into the formal statement
  (Section 5.5) [@zuo2025planetarium; @guan2023leveraging]. Writing CFS-IR is such a
  translation; the kernel checks the IR, not its fidelity to the problem (chapters 09 and
  10), and cannot supply proposals the generator lacks (harness items 1 and 2).
- **Graded formats (constrains).** Number neurons and the infant approximate number system
  have analog values with ratio-dependent precision [@nieder2002representation;
  @xu2005number], and binding leans graded under K7 [@feng2024language]. CFS relations are
  sets; graded information needs "a measure over the admitted states, which the semantics
  takes as a declared input" (Part VII, "Identification"); "A claim at a standard is a
  claim at a new index" (Part V). `PairWeight` weights contract pairs, not states
  (chapters 04 and 08).
- **The checker is not yet sound against CFS (genuine tension).** Audit 05: the default
  finite NC++ path certifies a "bell beside tide" account the Z3 path refutes, and flips
  when π is rewritten from `value_map` to `expr_map` (L7-01, critical); emptying one
  factor lets a circular factor pass (L7-02); `strict_baseline` certifies "p because p"
  (L4-01); CFS-S04 masking in `derive_roles` misses a real dependence (L4-03); the default
  `strengthened_v1` awaits decision (L4-10).
- **Networks acquire structure (against strong readings only).** Reverse training, the
  Othello board state and meta-learning, within limits [@golovneva2024reverse;
  @li2023emergent; @lake2023human; @goodale2026fodor], bar reading Derivations 3 and 10 as
  barriers; so does Part XIII, "Barriers".
- **Disagreements among chapters.** Chapters 00, 07, 08, 09, 10 and 11 put the MCP modules
  in M4, with spec 00 §4.2; chapters 01, 02, 06 and 13 say M5, with audit 05 (lane L5).
  This section follows spec 00. Chapters 03, 04, 05 and 08
  note that `evaluate_provenance` marks every induced transport undirected, though Part
  IV, "Targets and directed provenance", allows directed induced provenance; no audit 05
  finding covers this.
- **Checked, no tension.** Infant non-replications [@visser2026manybabies] and the
  language–thought dispute [@varley2000evidence; @dungan2012matched] bear on no CFS claim:
  CFS claims no system's membership (Part 0), and "Any carrier may bear an organization"
  (Part I).

### Candidate follow-ups for the semantics area

- *Research:* does (F1) under declared maps, on contracts with held-out changes, block
  alignments like those in [@sutter2025nonlinear], and what does CFS-S10 need on its
  abstraction side?
- *Research:* classify gradient training and RLVR under Part IV; whether ratio-dependent
  formats need a declared measure over states.
- *Spec:* driver-side relabelling tests on natural-language input; echo equivalence checks
  against hand-formalised references.
- *Spec:* wire `evaluate_fs_standard` into `check_account`; driver evaluations on unseen
  depths and disjoint names (Section 5.4).
- *Audit:* an erratum for spec 02 §3.4 items 1 and 3 (L9-05); induced directedness in
  `evaluate_provenance`; consistent M4/M5 labels; spec 02's Mystery Blocksworld
  percentages against Section 5.5's zero-shot and one-shot counts; research 03 §2.5's
  "Mirroring" wording.

## Method and review note

This report is LLM-assisted. It was synthesised from the fourteen reviewed chapters, their
digests, the evidence matrix and the verified research notes, citing only bibliography
entries whose verification status is verified or corrected. The draft was then reviewed
independently through three lenses: framing and honesty, citation fidelity, and argument
and completeness. Each reviewer's findings were checked against the chapters, the evidence
matrix and the verification records before being applied, and 13 were applied in
modified form where the chapters or matrix differed from the proposed wording. The record
of that review is `workflows/report_outcomes_2026-12-08.json`: it gives the per-lens issue
counts (framing and honesty 27 issues, 10 of them major; citation fidelity 25, 10 major;
argument and completeness 29, 14 major; 81 in all, 34 major), the reviser's record of the
issues applied (75, a figure the file does not reconcile with the 81 raised) and of those
applied in modified form, and the final check. The individual review issues are kept in
the workflow run record, not in the repository. The
section "Relation to the semantics and harness (non-evidential)" was added afterwards by a
separate stage under ADR-0006, is non-evidential, and was then independently checked by an
adversarial checking stage; after the editorial pass of 2026-12-08 (below), its statements
of the non-linear alignment result (Sections 1 and 6) and of the Blocksworld renaming
figures (Section 5.5) were aligned with the corrected text, in that section only. Major changes made in revision:

- The animal-versus-human headline now says that the matrix does not rate human language's own structure, that A grades favour manipulable paradigms, and that the animal lead concerns variables and operations, not a discrete vocabulary.
- The claim that adult thought does not run on natural language is limited to the abilities tested, on thin and unreplicated evidence.
- The weaker symbolic thesis is stated as consistent with, not supported by, the evidence, with the mechanistic conditions that would make it testable.
- The six conditions for reasoning are stated as jointly necessary, not sufficient, in Sections 5.1 and 10.
- Recursion evidence now separates the macaques' transfer beyond the trained length from the bracket studies' transfer at the trained depth, and adds the continuity readings and pooled graded evidence.
- Addressable-memory grades are corrected: A-grade evidence shows read/write registers (insects, rodents, monkey number neurons), not retrieval by address.
- Infants' one A-grade row (approximate number) is reported, with its arithmetic components flagged as single studies.
- Challenges were added for infant goal encoding, infant arithmetic, sentential complements, the continuous-magnitude reading of number, three-dimensional grid codes, the bee ephemeris and the object-tracking signature in animals.
- Counter-evidence on the artificial side was added: prolonged RL and boundary-extending RLVR results, the scope of the USAMO grading, the ARC Prize 2025 results, AoT+ prompting, Searchformer, and the reasoning-model follow-up on counterfactual variants.
- Coverage was added for the brief's named topics: Marr's levels defined, substrate independence in Table 1, bird path integration, geometric reorientation and its challenges, the past-tense debate, Moro's own statement of the impossible-languages argument, LLM-Modulo results, domain-general workspace candidates, and adult role–filler binding.
- Citation errors were corrected: the exclusion paradigm, causal transfer in crows, untrained number-tuned networks, monkey versus crow number neurons, the Chomsky–Watumull attribution, the language-of-thought commentaries, the Délétang result, the TravelPlanner citation, the Corr2Cause figures and the impossible-language study details.
- Preprints and non-peer-reviewed sources are now flagged consistently.
- Final check (2026-12-08): all 34 major issues (the major issues counted per lens in `workflows/report_outcomes_2026-12-08.json`) confirmed applied (the modified forms hold against Chapters 03, 04, 06, 11 and 13 and matrix rows E01-21, E02-07, E04-08, E04-29 and E04-30); changes made: the opening now says no animal extends nested sequences more than one or two items beyond training (not "levels"); Section 2 adds the infants' A-grade criteria coverage (discreteness and operations over magnitudes, from the approximate number row; withdrawn in the editorial pass below); Section 3.1 attributes the shearwater conclusion to its authors and separates the fish rearing result from Twyman and Newcombe's review; Section 4.5 limits the dissociation sentence to the adult abilities tested; Section 4.6 adds the weaker internal replication and the preprint reanalysis of the role codes [@lalisse2021distributed]; Section 7 cites Pinker's own 2005 summary for the quoted thesis; and Section 8 says hierarchy and cross-domain reuse are not shown in animals rather than absent.
- Editorial pass (2026-12-08): The non-linear alignment result [@sutter2025nonlinear] is now stated the same way in the Executive summary, Sections 1 and 6 and Chapters 00, 12 and 13: under five stated assumptions, among them a network that solves the task, unconstrained maps can align any network with any algorithm for the task; the proof is existential, and with disjoint training and test names no alignment was found for the randomly initialised model while the trained model aligned (Section 6 had said that no alignment was found at all), followed by Geiger, Harding and Icard's reply [@geiger2025causalb]. The Blocksworld drop from 210 to 1 of 600 (zero-shot) is now cited to [@valmeekam2023planning] alone, which reports it, with PlanBench [@valmeekam2023planbench] cited for its own one-shot figures (206 against 26 of 600). This note now points to `workflows/report_outcomes_2026-12-08.json` for the per-lens issue counts, the reviser's applied and modified-form record and the final check, and says that the individual review issues are kept in the workflow run record. Section 3.2 now reports [@cho2026learning] as Chapter 04 does, as a reply that re-finds number-tuned units in untrained networks and defends their selectivity, not as a re-test that weakens the challenge, and adds [@truong2026reassessing] among the re-tests. Section 2 and Table 7 now read the infant approximate-number row (E04-08) one way, as the matrix does: an A grade for the ratio signature, which marks an analog limit and counts against discrete values, with its arithmetic components single studies, so that pre-linguistic infants have no positive A-grade coverage for any criterion. Sync after the adversarial checks (LLM-assisted): Section 4.4, the Executive summary and the Conclusion now say that adults meet four of the five diagnostics of structured counterfactual inference, across separate studies, and that multi-step propagation has not been shown in adults reasoning without an explicit procedure (no study reports accuracy by number of causal steps; diamond-structure answers are mixed [@gerstenberg2013back]; the only adult data on longer structures come from two causal-inference experts following reasoning guidelines [@chen2025counterbench]), where Section 4.4 had called it the least tested (Chapter 07). Section 5.5 now limits the classical planner's guaranteed success to the 600 instances of each standard and obfuscated set, about 0.27 s on average, with no planner run reported on the larger or unsolvable instances [@valmeekam2024llms], and gives Wu's method with the deduction engine as 21 of the same 30 problems and the combination as 27 of the 30 [@sinha2024wus] (Chapter 11). Section 5.2 now gives the linear yes/no rule from child-sized input as one study and, among the conditions for a model of competence, lists yes/no question formation as contested with islands, not as unmet, as Chapter 10 does. Section 3.2 adds that the crow and monkey working-memory capacity results are memory tasks that do not test numerical choice, as Chapter 04 now says beside the Hauser co-authorship caveat. Section 2 now says that the matrix's criteria-coverage table lists the infant approximate-number row as a limit, in agreement with its text, since the table was corrected in this sync. Changes in the chapters that this report summarises without restating: Chapter 02 lists Musso et al.'s six unreal rules by language, so the count of three count-based rules can be checked; Chapter 04's rhesus parallel to Carey's account points to the Hauser co-authorship caveat and to the lack of independent replication of the semi-free-ranging paradigms; Chapter 06 says the crows' raised depth of three pairs was trained before testing, so it is not transfer beyond training; Chapter 10 reports yes/no question formation as contested rather than not met, names the comparator in Kallini et al.'s deterministic-shuffle result, marks the modularity convergence as its own inference and attributes the interpretable-theory argument to both Rawski papers; Chapter 01's arrow-form Marr tags were replaced by [Marr:C/I] with the linking inference stated.
- Adversarial check, editorial pass (2026-12-08; LLM-assisted), each item checked against the verification records and the primary texts (arXiv 2507.08802 v2, Theorem 1, App. F, Sec. 7 and App. I.2.3; arXiv 2305.15771 Table 1; PlanBench Tables 1 and 2): the Executive summary now also reports that non-linear maps aligned randomly initialised language models with an algorithm for a task they could not perform, so that the disjoint-names result does not stand alone, and says "no alignment was found" for the random model rather than "could not be aligned", as the authors put it; Section 6 reorders its sentence so that "could not perform" attaches to the models and "100%" to the alignment; Section 2 says that the matrix's criteria-coverage table lists the approximate-number row under operations over variables (qualified as operations over analog magnitudes only) while its text counts no positive infant A row, and that this report follows the text; Section 3.2 says the reply applied the original, uncorrected criterion, as Chapter 04 does; this note gives the number of issues applied in modified form (13, from the reviser's record) and marks the final check's Section 2 infant-coverage change as withdrawn by the editorial pass.
