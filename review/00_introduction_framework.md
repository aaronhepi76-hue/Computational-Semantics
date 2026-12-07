---
title: "Introduction: what makes a representation symbolic, and Marr's levels"
chapter: "00"
status: draft
date: 2026-12-07
sources: ["01", "02", "03", "05", "07", "08", "09", "11", "12", "13", "14", "15", "16", "17", "18", "20", "21"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Introduction: what makes a representation symbolic, and Marr's levels

## 1. The question and the frame

This review asks one question of three kinds of system. When a human adult, a non-human
animal or pre-linguistic infant, or an artificial network not built to reason solves a
problem, does it compute over discrete symbolic representations? If so, which properties
of symbolhood does the evidence establish, and at which level of analysis?

The frame is the classical computational theory of mind (CTM) and the Language of Thought
(LoT) hypothesis. Its lineage runs from Turing's machine, which reads and writes tokens of
a finite alphabet [@turing1937computable], and McCulloch and Pitts's nets of all-or-none
neurons computing logical functions [@mcculloch1943logical], through Chomsky's case that
stimulus–response association cannot explain novel sentences [@chomsky1959review] and
Newell and Simon's Physical Symbol System Hypothesis, on which symbols are physical
patterns composed into expressions that processes create, copy and transform
[@newell1976computer; @newell1980physical], to Fodor's argument that computation
presupposes a representational medium distinct from any natural language
[@fodor1975language].

The thesis of this chapter is that "symbolic" names a bundle of properties that can
dissociate, so every claim in the review must say which property, and which level, it
concerns. [Marr:A] The CTM (cognition is computation over mental symbols) and the LoT
(mental representations have compositional syntax and semantics) are distinct theses
[@rescorla2015computational; @rescorla2019language]; Chalmers accepts a representational
LoT and rejects the computational one [@chalmers2023computational]. Quilty-Dunn, Porot
and Mandelbaum (QDPM) made the bundle a method: no single property is necessary, the LoT
is a cluster of six properties, and the evidence is their co-occurrence across
independently probed systems, from object perception to infant, animal and automatic
adult inference [@quiltydunn2023best]. They allow several LoTs alongside iconic, analog
and map-like formats, and Mandelbaum and colleagues call for a typology of LoTs
[@mandelbaum2022problems]. Commentators objected that the evidence then fails to
discriminate an LoT from other formats [@attah2023evidence] and risks unfalsifiability
[@pereplyotchik2023evidence]; the reply recasts the LoT as a working hypothesis with
specified empirical questions [@quiltydunn2023language]. The open problem is the one the
cluster method creates: whether the properties co-occur more often than chance, which no
study has tested.

## 2. Levels of analysis and the pitfalls of crossing them

**Thesis.** Three level schemes are in use and they correspond only roughly. The errors
documented in this literature are errors of level-crossing, so the review tags each
substantive claim with its Marr level and states the linking inference whenever a claim
crosses levels.

Marr and Poggio first proposed four levels [@marr1976understanding]. Marr's canonical
three are the computational theory (what is computed, why it is appropriate and the logic
of the strategy), representation and algorithm (in which format and by which procedure),
and hardware implementation [@marr1982vision]. Shagrir argues that the "why" includes the
environmental constraints that make a function appropriate [@shagrir2010marr], and Poggio
adds learning as a level [@poggio2012levels]. Pylyshyn's symbol level is fixed by the
functional architecture: two algorithms are *strongly equivalent* only if they run on the
same primitive operations and resources, which is assessed by complexity profiles such as
reaction-time curves, and cognitive impenetrability (immunity to the subject's beliefs
and goals) diagnoses what belongs to that architecture
[@pylyshyn1980computation; @pylyshyn1984computation]. Newell's *knowledge level*, whose
medium is knowledge and whose law is the principle of rationality, sits above the symbol
level and is "radically incomplete": it does not determine behaviour uniquely
[@newell1982knowledge]. Table 1 aligns the schemes. The alignment is inexact, because
Marr's computational level specifies a task-specific function, whereas the knowledge level
describes an agent's overall rationality. [Marr:C]

Table 1. Level schemes and their rough correspondence.

| Scheme | Upper level | Middle level | Lower level | What fixes the middle level |
|---|---|---|---|---|
| Marr (1982) | Computational theory | Representation and algorithm | Hardware implementation | Format and procedure |
| Pylyshyn (1984) | Semantic (knowledge) level | Symbol level | Physical or biological level | Functional architecture: strong equivalence, cognitive impenetrability |
| Newell (1982) | Knowledge level | Symbol level | Levels below the symbol level | Symbol structures and the processes over them |

Five pitfalls are documented.

1. *Implementational connectionism.* Appeals to neural plausibility, parallelism or
   graceful degradation concern implementation, so a network that implements a classical
   architecture supports classicism at the algorithmic level [@fodor1988connectionism;
   compare @broadbent1985question; @rumelhart1985levels]. Pinker and Prince's
   implementational, eliminative and revisionist kinds classify hybrids throughout the
   review [@pinker1988language]. [Marr:A]
2. *From model fit to algorithm.* A model with LoT-structured inductive biases that fits
   behaviour does not show that people's representations are so structured; the inference
   "problematically crosses levels of analysis" [@griffiths2023hazards], as QDPM concede
   [@quiltydunn2023best]. [Marr:C]
3. *From neural data to algorithm.* Standard neuroscience methods (lesions, tuning curves,
   correlations, dimensionality reduction) failed to recover the known architecture of a
   simulated microprocessor [@jonas2017could]. Linguistic and neural primitives differ in
   grain and ontology [@poeppel2005defining], links between them are mostly correlational
   rather than integrated or explanatory [@embick2015towards], and reverse inference from
   activation to process weakens as regional selectivity falls [@poldrack2006cognitive].
   Gap note 15 adds that the dissociation of deduction from the language network licenses
   a claim of non-necessity, not a claim about format, because format is individuated by
   the operations defined over it, not by location [@monti2012logic; @kean2026evidence].
   [Marr:I]
4. *From computation to implementation.* Gallistel and King argue that computing over an
   open-ended input space needs an addressable read/write memory, so the brain must write
   quantities into memory and read them back [@gallistel2009memory]. [Marr:C/I] The
   linking inference imposes an architectural requirement, derived from the function, on
   the hardware. It is valid only if cognition needs unbounded, unanticipated access to
   stored values, and critics mostly contest the further step to digital, addressable,
   molecular storage [@dayan2009neurocomputational; @piccinini2013neural].
5. *Implementation claims about networks.* Causal abstraction formalises the
   algorithm–implementation relation as agreement under interventions between a high-level
   causal model and a network, through an alignment map [@geiger2025causala].
   Unconstrained non-linear maps make the relation nearly trivial, as Putnam's argument
   did for automata [@sutter2025nonlinear; @putnam1988representation; @chalmers1996rock],
   so the class of admissible maps is part of the hypothesis. Geiger, Harding and Icard
   propose restricting it, when the aim is explanation, to maps that support prediction on
   unobserved inputs [@geiger2025causalb]. [Marr:A/I]

Level autonomy is itself challenged: levels of organisation may be many and may co-evolve
[@churchland1988perspectives], and neural computation may be neither digital nor analog
but *sui generis* [@piccinini2013neural]. The camp answers that the algorithmic level is
the bridge through which behaviour and brain constrain each other [@love2015algorithmic],
and that behavioural decomposition should in most cases come first
[@krakauer2017neuroscience]. [Marr:A/I] Two operating rules follow. Behavioural data count
as algorithmic evidence when they constrain format and procedure (error profiles,
capacity signatures, generalisation outside the training set). Neural findings count
against a symbolic claim only if they bear on the algorithm; a neural implementation of
variable binding supports the LoT. The open problem is that no source gives a quantitative
criterion for when a network or a brain implements a given algorithm (Chapter 12).

## 3. The criteria of symbolhood

Table 2 gives, for each criterion, a diagnostic at each level and what would count
against it. The subsections define each criterion and give the strongest evidence, the
main challenge and the open problem.

Table 2. Criteria of symbolhood and their diagnostics.

| Criterion | Computational (behavioural) | Algorithmic (representational) | Implementational (neural) | Evidence against |
|---|---|---|---|---|
| Discreteness of variables (D1), values (D2), vehicle (D3) | One quantity enters several computations as one register | Ratio-independent limit; all-or-none loss; index survives loss of features | Load signal that counts individuals, not content | Graded precision; ratio-dependent decline; load scaling with total information |
| Substrate independence | Same function in physically different systems | Same representation reached from different input formats | One algorithm in different hardware; format-invariant codes | Causal role tied to one notation or vehicle |
| Operations over variables; type and token | Generalisation outside the training space; default rule when memory fails | Generalisation blind to similarity; individuals tracked apart from kinds | Filler-invariant rule codes; indirection | Similarity-bound generalisation; failure on novel values |
| Role–filler independence | Same filler in a new role at no cost | Spontaneous role coding; relational-complexity limits | Role codes general over fillers and vice versa; causal reassignment | Only conjunctive codes; filler altered by its role |
| Hierarchy and recursion | Structure dependence; non-trivial composition | Dependencies paired, not counted; generalisation to unseen depth | Responses scaling with constituents, not position or transition statistics | Linear or count-based generalisation; depth bounded by training |
| Systematicity and productivity | *aRb* goes with *bRa*; held-out combination and length splits | Systematicity that survives changes to the training distribution | Alignment transfers to disjoint fillers; constituents causally efficacious | Systematicity only with matched training or external scaffolds |
| Inferential promiscuity and truth preservation | Same inference whatever the content | Deduction signatures at the moment of inference; states shifted by logical intervention | A discrete component carries the guarantee | Content-bound inference; minimal non-logical models suffice |

### 3.1 Discreteness

**Definition.** Turing's tokens come from a finite alphabet [@turing1937computable].
Goodman's notational schemes require syntactic disjointness and finite differentiation of
characters; schemes dense throughout are non-notational, as in analog measurement, though
Goodman likens notation to digital instruments rather than equating the two
[@goodman1968languages]. Lewis draws the analog/digital line by decomposition, primitive
magnitudes against differentiated multi-digit ones [@lewis1971analog; see also
@maley2011analog]. QDPM's discrete constituents can be deleted independently: removing
SQUARE from "that is a pink square object" leaves the rest intact, whereas an icon encodes
colour and shape holistically [@quiltydunn2023best]. [Marr:A]

**Three kinds of discreteness.** Gap note 14 separates discreteness of *variables* (D1:
distinct registers, each with its own role), of *values* (D2: finitely many
differentiated values per register) and of the physical *vehicle* (D3: countable cells,
columns or modules). D3 settles nothing about format. [Marr:I] The insect heading bump
lies over a fixed set of columns [@seelig2015neural; @hulse2021connectome], but downstream
circuits read it as a continuous phasor, summing phasors to add vectors
[@lyu2022building] and comparing shifted copies to steer [@westeinde2024transforming], so
heading is a D1 register with an analog value. [Marr:A/I] The linking inference is that
format is fixed by which state differences downstream operations are sensitive to. Grid
cells form a few discrete modules [@stensola2012entorhinal] whose joint code is "fully
combinatorial in capacity" [@fiete2008grid] and error-correcting for analog variables
[@sreenivasan2011grid], while each module's state lies on a continuous torus
[@gardner2022toroidal]. The code is analog-valued but digit-structured, and because it
corrects errors without D2 it weakens the case for D2 as a necessary condition of
symbolhood. [Marr:A] Gallistel's magnitude symbols are likewise D1 tokens for continuous
quantities [@gallistel2017coding]. This qualifies notes 03 and 04, which judged magnitude
codes to fail discreteness: they fail D2, not D1 (Chapters 03 and 08). Object files
(Chapters 05 and 08) split the same way, into a discrete index whose bound features may be
stored with graded precision [@buschman2011neural; @thyer2022storage]. [Marr:A]

**Diagnostics.** Gap note 16 pairs each object-file signature with a continuous foil.
Infants discriminate 1 from 2, 2 from 3 and 1 from 3 hidden objects but not 1 from 4, a
ratio-independent failure [@feigenson2005limits]. Visual memories can "terminate suddenly
and completely" [@zhang2009sudden], change-detection ROCs are straight lines of slope 1
[@rouder2008assessment], and guesses form a banded pattern that low-precision memories
cannot produce [@ngiam2023distinguishing; @adam2017clear]. Six-month-olds ignored a hidden object's
change of shape but not its disappearance [@kibbe2011infants]. [Marr:A] Multivariate EEG
tracks the number of individuated items whatever their features [@thyer2022storage], and
inferior intraparietal activity is fixed at about four objects whatever their complexity
[@xu2006dissociable]. [Marr:A/I] A load signal invariant to content but sensitive to the
number of individuals is what a set of bare pointers predicts.

**Evidence against.** Continuous-resource models make precision fall as load rises
[@bays2008dynamic; @ma2014changing], treat apparent guesses as very-low-precision
memories [@vandenberg2012variability], posit one memory-strength signal
[@schurgin2020psychophysical] or read independent feature errors as a shared resource
[@bays2011storage], and capacity counts confound response criterion with memory
[@williams2022count]. The slot camp cites banded guessing and a discrete limit
once stimulus-specific precision is modelled [@pratte2017accounting], and monkey
recordings suggest discrete hemifield slots holding divisible resources
[@buschman2011neural]. [Marr:A] The dispute concerns discrete content, not the index. *Open problem:* whether downstream readers of the grid code are sensitive to
module-wise phase.

### 3.2 Substrate independence and the formality condition

**Definition.** Substrate independence is the multiple realisability of psychological
kinds, which licenses describing an algorithm apart from its hardware
[@fodor1974special]. It does not deny that symbols are physical: for Newell and Simon they
are physical patterns [@newell1976computer], and for Gallistel physical carriers of
information forward in time that enter operations appropriate to what they encode
[@gallistel2017learning; @gallistel2009memory]. The claim is that causal role depends on
form, not medium. Fodor's *formality condition* states it: mental processes access only
the formal properties of representations, and content matters because syntax is arranged
to mirror semantic relations [@fodor1980methodological]. [Marr:A]

**Diagnostics.** Computational: behaviour can fix the structure a representation must
have, whatever realises it; path integration implies structures isomorphic to
two-dimensional coordinates under addition [@piantadosi2024formalising]. [Marr:C]
Algorithmic: independence from input format. Object-specific preview benefits transfer
from a picture to the corresponding word but not to an associate [@quiltydunn2023best],
and some human medial temporal neurons respond to different pictures of one person and to
the person's written and spoken name [@quiroga2005invariant; @quianquiroga2009explicit].
[Marr:A/I] Implementational: discrete programs can be compiled exactly into transformer
weights [@weiss2021thinking; @lindner2023tracr], and one function has several trained
realisations, such as the "Clock" and "Pizza" circuits for modular addition
[@zhong2023clock]. [Marr:A/I] This confirms multiple realisability, but it also means that
one successful alignment cannot show that *the* algorithm has been found.

**Evidence against.** A causal role tied to a notation tells against the criterion at the
algorithmic level. Symbolic and nonsymbolic number are carried by distinct human medial
temporal neurons [@kutter2018single], although arithmetic rules are coded independently
of notation [@kutter2022neuronal]. [Marr:A/I] A preprint argues that the classical LoT is
ruled out at the hardware level, leaving a nonclassical LoT encoded nondigitally
[@piccinini2025neural]; by the analysis in 3.1, this contests digital values and vehicles
(D2, D3), not discrete variables with form-dependent roles (D1). [Marr:I] *Open problem:*
no intervention has shown that a neural variable keeps its causal role when the notation
of its input changes.

### 3.3 Operations over variables and the type/token distinction

**Definition.** Marcus's algebraic mind has three parts: operations over variables that
apply uniformly to all instances of a type, including novel ones; structured
representations that keep role and filler distinct; and representations of individuals
distinct from those of kinds [@marcus2001algebraic]. The last is the type/token
distinction. Object files and visual indexes are its perceptual case: they pick out
individuals by spatiotemporal continuity and bind features to them
[@kahneman1992reviewing; @pylyshyn1989role]. How the distinction is implemented neurally
remains an outstanding question [@kazanina2023neural]. [Marr:A]

**Diagnostics.** Computational: generalisation outside the training space. Marcus argued
that multilayer networks trained by back-propagation fail to extend identity to items with
features never active in training, because the weights feeding those units are never
adjusted, whereas humans extend such universally quantified mappings freely
[@marcus1998rethinking]. [Marr:A] In inflection a default rule applies whenever memory
fails: novel and unusual-sounding verbs take *-ed* whatever their similarity to known
verbs, while irregular forms are graded by similarity
[@prasada1993generalisation; @pinker1999words; @marcus1995german]. [Marr:A] Double
dissociations between regular and irregular forms are linked to separable systems by the
hypothesis that the rule depends on procedural and the lexicon on declarative memory
[@ullman1997neural]. [Marr:A/I] Implementational candidates include prefrontal neurons
that encode an abstract
same/different rule over novel pictures [@wallis2001single], models in which one
prefrontal stripe holds a pointer that gates another [@kriete2013indirection], and
transformer heads whose variable codes can be decoded on disjoint tokens
[@yang2025emergent], a result not yet replicated outside its laboratory. [Marr:A/I]

**Evidence against.** Seven-month-olds were reported to generalise ABA or ABB patterns to
new syllables [@marcus1999rule]. A meta-analysis found a small-to-medium effect, strongest
for meaningful stimuli [@rabagliati2019profile]; a close four-lab replication found no
effect [@geambasu2023robustness]; and ManyBabies 3, a registered replication in 30
laboratories with 650 infants analysed, found no effect and no evidence of learning in 30
of 31 samples [@visser2026manybabies]. Note 05's record, which includes ManyBabies 3, thus
supersedes the single failed replication recorded in note 01. Regular verbs also show
"islands of reliability" better modelled by many stochastic rules than by one default
[@albright2003rules; compare @mcclelland2002rules]. The camp responds that the training-space argument does not rest
on the infant result [@marcus1998rethinking; @lake2018generalization]; the strongest
remaining infant evidence is neural generalisation of arbitrary labels to new tokens at
five months [@kabdebon2019symbolic]. [Marr:A] *Open problem:* whether infants extract
algebraic rules from meaningful stimuli under multi-lab conditions.

### 3.4 Role–filler independence and variable binding

**Definition.** Roles are typed independently of their fillers, and fillers keep their
identity across roles: JOHN is the same constituent as agent or as patient
[@quiltydunn2023best]. Hummel argues that this needs dynamic binding of independent codes,
which conjunctive codes violate [@hummel2011getting]. Tensor-product representations bind
fillers to roles by the tensor product and superpose the bindings [@smolensky1990tensor];
Fodor and McLaughlin replied that their constituents are not tokened and so play no causal
role [@fodor1990connectionism], and Martin and Doumas deny that they are compositional in
the required sense [@martin2020tensors]. [Marr:A/I] Gap note 17 adds that discrete
combinatorics is not role–filler independence, which requires the *same* item in
different roles across instructions, and that a flat template mapping positions to roles
can meet the criterion without hierarchy [@kako1999elements]. [Marr:A]

**Diagnostics.** Computational: a familiar filler in a role never occupied in training
should cost nothing. This is Hadley's *strong* systematicity [@hadley1994systematicity]
and the template of held-out-primitive splits [@lake2018generalization]. [Marr:C]
Algorithmic: observers searching two-person scenes for an actor slowed when the actor's
event role switched, although role was irrelevant to the task [@hafri2018encoding]; and
role bindings processed in parallel have a soft limit near four, with four-way
interactions at the limit of adult capacity
[@halford1998processing; @halford2005variables]. [Marr:A] Implementational: neighbouring
subregions of left mid-superior temporal cortex carry the identity of agent and patient
and "may function like topographically defined data registers"
[@frankland2015architecture]; among 3,109 human medial temporal neurons, largely separate
content and context populations combined through co-firing, with only 50 conjunctive
neurons [@bausch2026distinct]; and macaque prefrontal delay activity decomposes into
subspaces, each holding a location at one ordinal rank, that generalise to novel sequences
[@xie2022geometry]. [Marr:A/I] Role codes that generalise over fillers, and filler codes
over roles, are what separately stored variables and values predict.

**Evidence against.** Conjunctive codes are common: hippocampal neurons code the
conjunction of an episode's elements rather than any one element
[@kolibius2023hippocampal], and a preprint reanalysis of the temporal-cortex data found
overlapping, tensor-like encodings [@lalisse2021distributed]. All of the neural evidence is
correlational; a decisive test would perturb a role code and change which filler takes
which role without degrading the filler (Chapter 08). In language models, entity-binding
mechanisms are symbol-like in function but continuous in format [@feng2024language]
(Chapter 12). [Marr:A/I] *Open problem:* whether any neural code preserves filler identity
across roles under causal intervention.

### 3.5 Hierarchical compositionality and recursion

**Definition.** Compositionality holds that the content of a complex representation is a
function of the contents of its parts and their mode of combination, with constituents
contributing the same content in every context
[@fodor1988connectionism; @fodor2008lot]. In biolinguistics, Merge forms the set {X, Y}
from two syntactic objects without modifying them and reapplies to its own outputs,
yielding unbounded hierarchy; linear order is imposed only at externalisation
[@everaert2015structures; @chomsky1995minimalist]. Recursion here is a recursively defined
procedure in the Gödel–Turing sense, so embedding in outputs is a sufficient but not a
necessary diagnostic [@watumull2014recursion]; the term's senses attach partly to
different Marr levels [@fitch2010three; @lobina2011recursion]. Composition is trivial
when a combination means the conjunction of separately interpreted parts, and non-trivial
when one part modifies another [@schlenker2023abcd]. [Marr:C]

**Diagnostics.** Computational: rules refer to hierarchy, not linear order. Children
front the main-clause auxiliary, not the first one [@crain1987structure];
negative-polarity items are licensed by c-command, not precedence
[@everaert2015structures]; and adult learners prefer structural to surface similarity
[@culbertson2014language]. [Marr:C] Algorithmic: A^n^B^n^ strings can be recognised with a
single counter, so hierarchy requires evidence that dependents are paired from the outside
in [@jager2012formal; @corballis2007recursion], and recursion requires generalisation to
depths beyond training. Description length in a recursive language predicts the errors of
French adults, preschoolers and Munduruku adults [@amalric2017language] and memory for
binary sequences [@planton2021theory]. [Marr:A] Implementational: activation rises with
constituent size, in inferior frontal and posterior temporal cortex even with pseudowords
[@pallier2011cortical]; cortical activity tracks phrases and sentences independently of
acoustic cues and word predictability [@ding2016cortical]; and Broca's area activation grew
when learners acquired rules found in real languages but not rules that violate them
[@musso2003broca]. [Marr:I] These links are correlational [@embick2015towards].

**Evidence against.** Children's occasional structure-dependence errors have been
attributed to surface co-occurrence [@ambridge2008structure]. Two extensively trained
macaques produced and extended mirror-symmetric sequences, though children learned faster
[@jiang2018production], and monkeys given additional exposure generated recursive
sequences [@ferrigno2020recursive]. [Marr:A] The camp replies that the human difference
lies in speed and strategy of acquisition, and that embedded outputs do not show a
recursive procedure [@watumull2014recursion]. Most sequential networks, including ones
trained on a child's quantity of child-directed speech, generalised question formation in
line with a linear rule, and only tree-structured models showed a consistent hierarchical
bias [@mccoy2020syntax; @yedetore2023poor] (Chapters 02 and 10). [Marr:A] *Open problem:*
no cross-species test has separated centre-embedding from counting while requiring
generalisation to unseen depth under matched training.

### 3.6 Systematicity and productivity

**Definition.** Productivity is the capacity for unboundedly many thoughts from finite
means, under a competence/performance idealisation. Systematicity is the fact that the
capacity to think *aRb* goes with the capacity to think *bRa*, and systematicity of
inference is the uniform treatment of inferences of one logical form
[@fodor1988connectionism]. Hadley's weak systematicity covers novel combinations of parts
in familiar positions, his strong systematicity parts in novel positions
[@hadley1994systematicity]. Fodor and McLaughlin require that an architecture make
systematicity *nomologically necessary*, not merely trainable case by case
[@fodor1990connectionism]. [Marr:C/A] The facts are computational-level explananda; the
explanation is a claim about representational format.

**Diagnostics.** Computational: held-out combination and length splits. Algorithmic:
systematicity that survives changes to the training distribution, which is the force of
the nomological requirement. Implementational: an alignment fitted on some fillers
transfers to disjoint fillers and lengths, and interchange interventions on a
constituent's subspace change behaviour as the symbolic model predicts, which makes the
constituent causally efficacious in the interventionist sense [@geiger2025causala]
(Chapter 12). [Marr:A/I]

**Evidence against.** Critics argue that systematicity is not peculiar to language-like
schemes [@cummins1996systematicity; @aizawa2003systematicity] and that even language's
systematicity is unclear [@johnson2004systematicity]. Maps are systematic too
[@camp2007thinking], and QDPM no longer rest their case on systematicity
[@quiltydunn2023best]; McLaughlin replies that the challenge stands
[@mclaughlin2009systematicity]. A transformer
meta-trained on a stream of compositional tasks matched human systematicity and errors in
instruction learning [@lake2023human]; a re-test found that it "struggles to learn rules
that are even slightly out of distribution" and that the challenge "remains unmet"
[@goodale2026fodor]. Gap note 20 qualifies note 09's catalogue of failures. By 2023 the
main compositional benchmarks were solved near ceiling, but each method that did so added
an explicit compositional scaffold, such as an induced grammar or a prompted
decomposition [@qiu2022improving; @zhou2023least; @drozdov2023compositional], and a
preprint shows that uncontrolled lexical exposure inflates compositional scores
[@kim2022uncontrolled]. [Marr:A] The classical criterion is also stricter than human
performance. The camp treats human errors as performance errors over a systematic
competence; challengers ask whether modern networks implement symbolic systems or
approximate them [@griffiths2026whither]. *Open problem:* whether any trained architecture shows strong
systematicity that survives arbitrary changes to its training distribution.

### 3.7 Inferential promiscuity, logical operators and truth preservation

**Definition.** Beliefs, unlike subdoxastic states, are available for inference with an
unlimited range of other beliefs [@stich1978beliefs]. QDPM adopt this *inferential
promiscuity* and add *logical operators*: discrete NOT, AND, OR and IF constituents that
support operations sensitive to logical form alone [@quiltydunn2023best]. Truth
preservation is the computational-level property that a valid rule takes true premises
only to true conclusions; the formality condition explains how a mechanism blind to
content can respect it, because syntax mirrors semantics [@fodor1980methodological].
[Marr:C/A]

**Diagnostics.** Computational: the same inference whatever the content, tested with
fictional ontologies [@saparov2023language], irrelevant changes to names, numbers and
clauses [@mirzadeh2025gsmsymbolic] and counterfactual variants of a task
[@wu2024reasoning]. [Marr:C] Algorithmic: 12- and 19-month-olds looked longer at outcomes
inconsistent with a disjunctive syllogism, with pupil dilation and gaze to the ambiguous
object at the moment of deduction [@cesanaarlotti2018precursors]; and implicit attitudes
shift under logical intervention and argument, which an associative structure does not
predict [@mandelbaum2016attitude]. [Marr:A] Implementational, in engineered systems: in
every neurosymbolic architecture reviewed in Chapter 11, guaranteed truth-preserving
inference is carried by a discrete component such as a plan validator or a proof kernel,
the network supplies proposals, and nothing guarantees that the formal statement matches
the problem as posed [@kambhampati2024position; @hubert2025olympiad]. This is an
architectural fact, not a psychological one. [Marr:A/I]

**Evidence against.** Carey finds no good evidence for nonlinguistic disjunctive
syllogism [@carey2023nonlinguistic]. With four cups, which remove a "maybe A, maybe B"
strategy, 2.5-year-olds fail and 3-year-olds succeed [@mody2016emergence], and early
success may rest on minimal representations of possibility without logical structure
[@leahy2020acquisition]. Humans, like language models, reason more accurately when content
supports the inference [@lampinen2024language], so invariance must be calibrated against
human performance. [Marr:A] Fodor's own worry was that belief fixation depends on global
properties of a whole belief system, whereas classical computation is defined over local
syntactic properties [@fodor2000mind]; Pinker, Ludwig and Schneider, and Samuels replied
[@pinker2005mind; @ludwig2008fodor; @samuels2010classical]. Gap note 18 changes the
worry's status. Abduction [@bylander1991computational] and coherence maximisation
[@thagard1998coherence] are NP-hard in general, which formalises globality for those
problems but not isotropy, and under the widely accepted invariance thesis such limits
bind every architecture, not only an LoT [@frixione2001tractable; @vanrooij2003tractable].
[Marr:C] *Open problem:* whether infants or animals use discrete OR and NOT, tested with a
paradigm whose predictions differ between disjunctive syllogism and sequential simulation
of possibilities.

## 4. Scope, framing exclusions and the honesty clause

The review covers human reasoning, non-human animals and pre-linguistic infants, and
non-reasoning artificial systems together with the neurosymbolic architectures that pair
them with symbolic components, from within classical computational cognitive science,
biolinguistics and the LoT tradition. Under the charter's exclusions it frames none of
these systems as Bayesian inference, predictive processing, free-energy minimisation,
connectionist pattern matching or next-token prediction, and it adopts no narrative on
which scaling statistical correlation yields reasoning. Associationist and statistical
models appear only briefly, as targets of symbolic-camp refutations. Hybrids that
implement binding in neural hardware are in scope as implementational theories; where a
source pairs a representational result with a probabilistic inference model, only the
representational result is reported.

The exclusions govern framing, not facts. Where a landmark symbolic claim has met a
notable empirical or replication challenge, the review says so, cites the challenge and
gives the camp's response where one exists, as section 3 has done for infant rule
learning, slot models, nonlinguistic disjunction and macaque recursion.

## 5. Roadmap of Chapters 01 to 13

Table 3 maps each chapter to its question, the criteria of section 3 most at stake, and
the levels at which its evidence mainly lies. Chapters 01 and 02 state the classical and
biolinguistic claims, Chapters 03 to 07 test them in animals, infants and humans, Chapter
08 turns to the brain, Chapters 09 to 12 test artificial systems, and Chapter 13 maps the
camp's internal disputes.

Table 3. Roadmap.

| Chapter | Question | Criteria most at stake | Levels |
|---|---|---|---|
| 01 Classical foundations | What do the CTM, the LoT, the algebraic mind and the computational brain claim? | Variables; read/write memory | C, A |
| 02 Biolinguistics | Is structure dependence the core of syntax, and how is hierarchy implemented? | Hierarchy; recursion | C, I |
| 03 Animal calculators | Do navigation, timing and geometry run on specialised magnitude symbols? | Discreteness (D1 vs D2); substrate independence | C, A, I |
| 04 Animal number, relations, inference | Is animal number analog or discrete; do animals infer? | Discreteness; variables; logical operators | A |
| 05 Infant core knowledge | Which primitives and formats do infants have, and which effects replicate? | Discreteness (object files); variables; logic | A |
| 06 Comparative syntax | Which animals show hierarchy, recursion or non-trivial composition? | Hierarchy; role–filler independence | C, A |
| 07 Human singularity | How do language, recursion and bootstrapping combine core systems? | Productivity; promiscuity | C, A |
| 08 Implementation | How are symbols, binding and memory realised in brains? | Vehicle discreteness; binding; memory | I |
| 09 Reasoning boundary | What does reasoning require, and where do networks fail? | Systematicity; variables | C, A |
| 10 Formal and functional competence | Are language models theories of linguistic competence? | Hierarchy; structure dependence | C, A |
| 11 Neurosymbolic architectures | Where do guarantees reside in hybrid systems? | Truth preservation | A |
| 12 Mechanistic tests | When does continuous hardware implement a discrete algorithm? | All, at the algorithm–implementation boundary | A, I |
| 13 Internal debates | Modularity, memory, recursion, nativism, formats, one LoT or many, language and thought | Discreteness; promiscuity | C, A, I |

## Summary

- Symbolhood is a bundle of separable properties, each to be tested at each level; the
  cluster method makes their co-occurrence the evidence, which has not yet been tested
  against chance. [Marr:A]
- Discreteness must be split into discreteness of variables, values and vehicle.
  Navigation magnitude codes meet the first and fail the second, the grid code corrects
  errors without discrete values, and vehicle discreteness never settles format.
  [Marr:A/I]
- The object-file system passes the best-developed battery of discreteness diagnostics;
  the continuous-resource challenge bears on stored content, not on the index. [Marr:A]
- The architectural argument for operations over variables stands independently of
  infant rule learning, whose behavioural effect failed close and 30-laboratory
  replications. [Marr:A]
- Neural evidence for role–filler independence is correlational and mixed, and no
  causal reassignment test has been run. [Marr:A/I]
- No trained network has been shown to meet the nomological criterion of systematicity;
  near-ceiling benchmark successes rely on explicit compositional scaffolds. [Marr:C/A]
- Fodor's globality worry is now partly formal, but the intractability results bind every
  architecture and are not specific to symbolic computation. [Marr:C]
- Model fit, neural location and unconstrained alignment maps each fail, on their own, to
  identify an algorithm; every inference between levels needs a stated linking
  hypothesis. [Marr:A/I]

## Open questions

- Do the six QDPM properties co-occur more often than chance? Code a fixed set of
  paradigms (object files, event roles, disjunctive inference, implicit attitudes) on all
  six and test for clustering against a null of independence.
- Are readers of the grid code sensitive to module-wise phase? Perturb one module's phase
  and test whether decoded position shifts as a digit-structured code or a single
  recombined magnitude predicts.
- Does the full battery of discreteness diagnostics, including banded guessing, hold
  within one non-human species and in infants?
- Does perturbing a neural role code (a temporal-cortex agent subregion, a prefrontal rank
  subspace) change which filler is assigned to which role without degrading the filler?
- Do infants extract algebraic rules from meaningful stimuli in a preregistered multi-lab
  study?
- Do infants and monkeys use a discrete disjunctive syllogism? Use four-cup designs with
  confidence measures whose predictions differ from those of sequential simulation of
  possibilities.
- Can a trained network be shown, by proof or by ablations across arbitrary changes to its
  training distribution, to be strongly systematic by architecture?
- Which class of alignment maps makes "network N implements algorithm H" non-trivial? A
  theorem, or tests on compiled ground-truth models, could fix the class and an accuracy
  threshold.
