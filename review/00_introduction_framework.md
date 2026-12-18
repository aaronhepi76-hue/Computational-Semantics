---
title: "Introduction: what makes a representation symbolic, and Marr's levels"
chapter: "00"
status: reviewed
date: 2026-12-07
sources: ["01", "02", "03", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15", "16", "17", "18", "20", "21"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Introduction: what makes a representation symbolic, and Marr's levels

## 1. The question and the frame

This review asks one question of three kinds of system. When a human adult, a non-human
animal or pre-linguistic infant, or an artificial network not built to reason solves a
problem, does it compute over discrete symbolic representations? If so, which properties
of symbolhood does the evidence establish, and at which level of analysis?

The frame is the classical computational theory of mind (CTM) and the Language of Thought
(LoT) hypothesis. Its lineage runs from Turing's machine over a finite alphabet
[@turing1937computable] and McCulloch and Pitts's logical nets of all-or-none neurons
[@mcculloch1943logical], through Chomsky's case against stimulus–response accounts of
novel sentences [@chomsky1959review] and Newell and Simon's physical symbols, composed
into expressions that processes create, copy and transform [@newell1976computer;
@newell1980physical], to Fodor's argument that computation needs a representational medium
distinct from natural language [@fodor1975language]. A *symbol* here is an internal
vehicle of that kind. External tokens (words, pictures, scale models) are symbols in
another sense, which gap note 21 diagnoses by kind-level extension, reference to the
depicted object rather than the token, and representation of the token as both object and
sign [@waxman1995words; @preissler2004pictures; @deloache1987rapid] (Chapters 05 and 07).
[Marr:A]

The thesis of this chapter is that "symbolic" names a bundle of properties that can
dissociate, so every claim in the review must say which property, and which level, it
concerns. The CTM (cognition is computation over mental symbols) and the LoT (mental
representations have compositional syntax and semantics) are distinct theses
[@rescorla2015computational; @rescorla2019language]; Chalmers accepts a representational
LoT and rejects the computational one [@chalmers2023computational]. Quilty-Dunn, Porot and
Mandelbaum (QDPM) made the bundle a method: no single property is necessary, the LoT is a
cluster of six properties, and the evidence is their co-occurrence across independently
probed systems, from object perception to infant, animal and automatic adult inference
[@quiltydunn2023best]. They allow several LoTs alongside iconic, analog and map-like
formats, and a typology of LoTs has been called for [@mandelbaum2022problems]; Dehaene and
colleagues likewise hypothesise several domain-specific languages of thought, each
composing a few discrete primitives recursively [@dehaene2022symbols]. [Marr:A]
Commentators objected that the evidence then fails to discriminate an LoT from other
formats [@attah2023evidence], risks unfalsifiability [@pereplyotchik2023evidence], and,
for object files, concerns perceptual working memory rather than perception, which Block
holds is iconic [@block2023perception]; and if the properties are diagnostic rather than
constitutive, their clustering itself needs explaining [@mcgrath2023properties]. The reply
recasts the LoT as a working hypothesis with specified empirical questions
[@quiltydunn2023language]. The open problem is whether the properties co-occur more often
than chance. No such analysis was located: a search on 7 December 2026 of the 312 works that
OpenAlex lists as citing the target article, McGrath and colleagues' commentary or the reply,
screened by title and abstract, found none, and the nearest item argues philosophically,
without a statistical test, that the signature properties of icons cluster in early vision
[@quiltydunn2026visual]. [Marr:A]

## 2. Levels of analysis and the pitfalls of crossing them

**Thesis.** Three level schemes are in use and they correspond only roughly. The errors
documented in this literature are errors of level-crossing, so the review tags each
substantive claim with its Marr level and states the linking inference whenever a claim
crosses levels.

Marr and Poggio first proposed four levels [@marr1976understanding]. Marr's canonical
three are the computational theory (what is computed, why it is appropriate and the logic
of the strategy), representation and algorithm (in which format and by which procedure),
and hardware implementation [@marr1982vision]. Pylyshyn's symbol level is fixed by the
*functional architecture*, the primitive operations and resources: two algorithms are
*strongly equivalent* only if they share it, as complexity profiles such as reaction-time
curves reveal, and cognitive impenetrability (immunity to the subject's beliefs and goals)
diagnoses what belongs to it [@pylyshyn1980computation; @pylyshyn1984computation].
Newell's *knowledge level*, whose medium is knowledge and whose law is the principle of
rationality, sits above the symbol level and is "radically incomplete": it does not
determine behaviour uniquely [@newell1982knowledge]. The alignment in Table 1 is inexact,
because Marr's computational level specifies a task-specific function, whereas the
knowledge level describes an agent's overall rationality. [Marr:C]

Table 1. Level schemes and their rough correspondence.

| Scheme | Upper level | Middle level | Lower level |
|---|---|---|---|
| Marr (1982) | Computational theory | Representation and algorithm | Hardware implementation |
| Pylyshyn (1984) | Semantic (knowledge) level | Symbol level, fixed by the functional architecture | Physical or biological level |
| Newell (1982) | Knowledge level | Symbol level | Levels below the symbol level |

Five pitfalls are documented.

1. *Implementational connectionism.* Appeals to neural plausibility, parallelism or
   graceful degradation concern implementation, so a network that implements a classical
   architecture supports classicism at the algorithmic level [@fodor1988connectionism].
   Broadbent had held that distributed models address only the implementational level
   [@broadbent1985question]; Rumelhart and McClelland replied that they address the
   algorithmic level [@rumelhart1985levels]. Pinker and Prince's implementational,
   eliminative and revisionist kinds of connectionism classify hybrids throughout the
   review [@pinker1988language]. [Marr:A/I]
2. *From model fit to algorithm.* A model with LoT-structured inductive biases that fits
   behaviour does not show that people's representations are so structured; the inference
   "problematically crosses levels of analysis" [@griffiths2023hazards]. The missing link,
   as QDPM concede, is independent behavioural evidence of the model's algorithmic reality
   [@quiltydunn2023best]. [Marr:C/A]
3. *From neural data to algorithm.* Standard neuroscience methods failed to recover the
   known architecture of a simulated microprocessor [@jonas2017could]. Linguistic and
   neural primitives differ in grain and ontology [@poeppel2005defining], links between
   them are mostly correlational rather than integrated or explanatory
   [@embick2015towards], and reverse inference from activation to process weakens as
   regional selectivity falls [@poldrack2006cognitive]. Gap note 15 adds that evidence
   dissociating deduction's inferential core from the language network
   [@coetzee2022dissociating; @kean2026evidence] can show at most that language is not
   necessary for that core, not which format deduction uses, since format is individuated
   by operations, not location; frontal lesions that impair deduction while language is
   preserved show the converse, that language is not sufficient for it
   [@reverberi2009cortical; @monti2012logic]. [Marr:A/I]
4. *From computation to implementation.* Gallistel and King argue that computing over an
   open-ended input space needs an addressable read/write memory, so the brain must write
   quantities into memory and read them back [@gallistel2009memory]. [Marr:C/I] The
   linking inference derives a hardware requirement from the function and holds only if
   cognition needs unbounded, unanticipated access to stored values. Critics contest the
   further step to a digital, addressable, molecular store: Dayan's review says the book
   "coyly forswears a solution of its own, bar the Conradian possibility that something
   close to the molecular heart of neurons might be involved" [@dayan2009neurocomputational],
   and Piccinini and Bahar argue that neural computation is *sui generis*, neither digital
   nor analog [@piccinini2013neural]. [Marr:I] Only the review's opening paragraph could be
   read. Its doubt that brains show a clean Turing-style separation of processor and
   read/write memory, and its argument that biologically plausible network models "can
   dispense with anything resembling read/write memory", are known only as an encyclopedia
   reports them [@rescorla2015computational]; its further objections could not be checked.
   [Marr:A/I] Gallistel replies that the argument concerns what is stored, a readable
   quantity, not whether synapses are needed for its expression (in a jointly written review
   he grants that synaptic strength may govern memory "accessibility or retrievability"
   [@queenan2017research]), and that a coding hypothesis for stored quantities is much
   easier to formulate if the engram is cell-intrinsic than if it is synaptic
   [@gallistel2017coding]. [Marr:C/I]
5. *Implementation claims about networks.* Causal abstraction formalises the
   algorithm–implementation relation as agreement under interventions between a high-level
   causal model and a network, through an alignment map [@geiger2025causala].
   Unconstrained maps threaten to trivialise the relation, as Putnam's argument did for
   automata [@putnam1988representation], which Chalmers answered by requiring
   counterfactual-supporting causal structure [@chalmers1996rock]. Sutter and colleagues
   prove that, under five stated assumptions (countable inputs, input-injective and
   output-surjective layers, matchable orderings of algorithm and network, and a network
   that solves the task), non-linear maps can align any network with any algorithm for the
   task; the proof is an existence proof and, as the authors note, guarantees neither that
   such a map can be learned from limited data nor that it generalises. Empirically, they
   aligned a randomly initialised language model, which could not perform the task, with an
   algorithm for it at 100% interchange-intervention accuracy (every swap of aligned internal states
   between inputs changed the output as the algorithm predicts), but with disjoint training
   and test names no alignment was found for the random model, whereas the trained model
   still aligned, perfectly with non-linear maps and reasonably well with linear ones
   [@sutter2025nonlinear]. The class of admissible maps is therefore part of the
   hypothesis; Geiger, Harding and Icard, who read the result as a triviality argument that
   survives Chalmers's requirement, accept that bare implementation is this weak and would
   restrict the class, when the aim is explanation, to maps that support prediction on
   unobserved inputs [@geiger2025causalb]. [Marr:A/I]

Level autonomy is itself challenged. Churchland and Sejnowski keep Marr's three levels of
analysis but find many levels of organisation in the nervous system, and so many levels of
implementation, each with its own task description, so that "the notion of the algorithmic
level is as oversimplified as the notion of the implementation level". They grant that an
algorithm can run on different machines and is, "in that sense, and that sense alone",
independent of its implementation, but hold that neural data constrain the search for
algorithms, and they recommend a co-evolutionary research strategy in which research at
each level provides "constraints, corrections, and inspiration" for research at the others.
They also judge symbol-processing models based on the digital computer "unpromising" as a
bridge to neuroscience, because those models did not relate to neural signal processing
[@churchland1988perspectives]. Pitfall 4's *sui generis* neural computation presses the
same way. [Marr:A/I] The linking inference from these points to the constraint of
algorithm by implementation is epistemic: neural data narrow the search for an algorithm
without denying that it can be specified apart from its realisation. In reply, arguments
from neural plausibility bear on the implementation, not the cognitive architecture
[@fodor1988connectionism]; strong equivalence gives algorithmic claims their own criteria
[@pylyshyn1984computation]; and the algorithmic level is defended as the
bridge through which behaviour and brain constrain each other [@love2015algorithmic], best
reached by decomposing behaviour first [@krakauer2017neuroscience]. [Marr:A/I] Two
operating rules follow. Behavioural data count as algorithmic evidence when they constrain
format and procedure (error profiles, capacity signatures, generalisation outside the
training set). Neural findings count against a symbolic claim only if they bear on the
algorithm; a neural implementation of variable binding supports the LoT. The open problem
is that no source gives a quantitative criterion for when a network or a brain implements
a given algorithm (Chapter 12).

## 3. The criteria of symbolhood

Table 2 gives, for each criterion, a diagnostic at each level and what would count against
it. By the first operating rule, a behavioural test is computational when it asks which
function is computed and algorithmic when its signature constrains format and procedure,
so the algorithmic column includes behavioural signatures. Each subsection gives the
definition, the strongest evidence, the main challenge and the open problem.

Table 2. Criteria of symbolhood and their diagnostics.

| Criterion | Computational (behavioural) | Algorithmic (representational) | Implementational (neural) | Evidence against |
|---|---|---|---|---|
| Discreteness of variables (D1), values (D2), vehicle (D3) | One quantity enters several computations as one register | Ratio-independent limit; all-or-none loss; index survives feature loss | Load signal counting individuals, not content | Graded precision; ratio-dependent decline; load scaling with information |
| Substrate independence | Same function in physically different systems | Same representation from different input formats | One algorithm in different hardware; format-invariant codes | Causal role tied to one notation or vehicle |
| Operations over variables; type and token | Generalisation outside the training space | Default rule blind to similarity; individuals tracked apart from kinds | Filler-invariant rule codes; indirection | Similarity-bound generalisation |
| Role–filler independence | Same filler in a new role at no cost | Spontaneous role coding; relational-complexity limits | Role codes general over fillers; causal reassignment | Only conjunctive codes |
| Hierarchy and recursion | Structure dependence; non-trivial composition | Dependencies paired, not counted; unseen depths | Responses scaling with constituents | Linear or count-based generalisation |
| Systematicity and productivity | *aRb* with *bRa*; held-out combination and length splits | Survives changes to the training distribution | Alignment transfers to disjoint fillers | Only with matched training or scaffolds |
| Inferential promiscuity and truth preservation | Same inference whatever the content | Deduction signatures; states shifted by logical intervention | Deduction network independent of content; in hybrids, a discrete verifier | Content-bound inference; minimal non-logical models suffice |

### 3.1 Discreteness

**Definition.** Turing's tokens come from a finite alphabet [@turing1937computable].
Goodman's notational schemes require syntactic disjointness and finite differentiation;
dense schemes are non-notational, and he likens notation to digital instruments without
equating them [@goodman1968languages]. Lewis draws the analog/digital line by
decomposition, primitive magnitudes against differentiated multi-digit ones
[@lewis1971analog; see also @maley2011analog]. QDPM's discrete constituents can be deleted
independently: removing SQUARE from "that is a pink square object" leaves the rest intact,
whereas an icon encodes colour and shape holistically [@quiltydunn2023best]. [Marr:A]

**Three kinds of discreteness.** Gap note 14 separates discreteness of *variables* (D1:
distinct registers, each with its own role), of *values* (D2: finitely many differentiated
values per register) and of the *vehicle* (D3: countable cells, columns or modules). D3 is
an implementational fact and settles nothing about format. [Marr:I] The insect heading
bump lies over a fixed set of columns [@seelig2015neural; @hulse2021connectome], but
downstream circuits read it as a continuous phasor, summing phasors to add vectors
[@lyu2022building] and comparing shifted copies to steer [@westeinde2024transforming], so
heading is a D1 register with an analog value. [Marr:A/I] The linking inference is that
format is fixed by the state differences to which downstream operations are sensitive.
Grid cells form a few discrete modules [@stensola2012entorhinal], each module's joint
activity lies on a continuous torus [@gardner2022toroidal], and theoretical analyses show
the combined code to be "fully combinatorial in capacity" [@fiete2008grid] and
error-correcting for analog variables [@sreenivasan2011grid]: an analog-valued but
digit-structured code. [Marr:A/I] The recordings fix the modules and each module's
continuous state; capacity and error correction are derived from the code's structure, not
measured in its readout. The usual rationale for digital values is that noise can be
removed by restoring each value to the nearest legal state, so a code that corrects errors
without D2 removes that reason for making D2 necessary, as gap note 14 concludes.
[Marr:C/A] Gallistel's magnitude symbols are discrete tokens that stand for continuous
quantities [@gallistel2009memory], and he argues that a combinatorial code for stored
quantities is more plausible than a rate code [@gallistel2017coding]. Reading them as D1
tokens, gap note 14 qualifies notes 03 and 04, which judged magnitude codes to fail
discreteness: they fail D2, not D1 (Chapters 03, 04 and 08). [Marr:A] Object files
(Chapters 05 and 08) are read in the same terms. An index that persists after its features
are lost is D1 evidence, a discrete variable. A ratio-independent limit of about three
items in infants, with all-or-none loss above it, is D2 evidence for the set of indexes (a
few all-or-none states with failure above them), and it is contested below. The features
bound to an index may be graded, and no D3 claim is made. [Marr:A]

**Diagnostics.** Gap note 16 pairs each object-file signature with a continuous foil. For
D2, infants discriminate 1 from 2, 2 from 3 and 1 from 3 hidden objects but not 1 from 4,
a ratio-independent failure [@feigenson2005limits]; semi-free-ranging rhesus monkeys chose
the larger hidden set at 3 versus 4 but not at 4 versus 8, in a paradigm without
independent replication [@hauser2000spontaneous]. Outside that paradigm the signature is
task-dependent: trained rhesus monkeys [@cantlon2006shared], great apes
[@hanus2007discrete; @cacchione2014phylogenetic] and naive baboons
[@barnard2013inherently] show ratio-dependence through the small range, and the two-system
reply is that tasks select systems, the set-size limit appearing when items are introduced
one at a time and tracked as individuals [@feigenson2004core] [corrected by verifier].
Visual memories can "terminate suddenly
and completely" [@zhang2009sudden], change-detection receiver-operating characteristics
(hits against false alarms) are straight lines of slope 1 [@rouder2008assessment],
self-reported guesses track estimated guess rates [@adam2017clear], and with a stimulus
for which guesses form a banded pattern that low-precision memories cannot produce,
guessing was confirmed [@ngiam2023distinguishing]. For D1, six-month-olds did not notice
when a hidden object changed shape but were surprised when it vanished
[@kibbe2011infants]. [Marr:A] Multivariate EEG tracks the number of individuated items
whatever their features [@thyer2022storage], and inferior intraparietal activity is fixed
at about four objects whatever their complexity [@xu2006dissociable]. [Marr:A/I] A load
signal invariant to content but sensitive to the number of individuals is what a set of
bare pointers predicts.

**Evidence against.** Continuous-resource models make precision fall as load rises
[@bays2008dynamic; @ma2014changing], treat apparent guesses as very-low-precision memories
[@vandenberg2012variability] or posit one memory-strength signal
[@schurgin2020psychophysical]. Bays and colleagues read independent feature errors in
six-item arrays as inconsistent with any upper limit on the number of objects held
[@bays2011storage], and capacity counts confound response criterion with memory
[@williams2022count]. The slot camp cites banded guessing and a discrete limit once
stimulus-specific precision is modelled [@pratte2017accounting], and monkey recordings
suggest discrete hemifield slots holding divisible resources [@buschman2011neural].
[Marr:A/I] The self-reported guesses and banded guessing of the diagnostics are the slot
camp's further replies [@adam2017clear; @ngiam2023distinguishing]. Gap note 16 reads the
dispute as one about discrete content rather than the index, since discrete pointers could
index items whose features are stored with graded precision [@buschman2011neural;
@thyer2022storage]. That reading is an inference: the shared-resource account and the
critique of count-based capacity estimates also contest the D2 reading of the set of
indexes, a fixed number of all-or-none pointers, so the D1 reading is better supported
than the D2 reading, which remains contested, though neither is settled. [Marr:A] *Open
problem:* whether readers of the grid code are sensitive to module-wise phase, and whether
all the object-file signatures co-occur in one non-human species.

### 3.2 Substrate independence and the formality condition

**Definition.** Substrate independence is the multiple realisability of psychological
kinds, which licenses describing an algorithm apart from its hardware [@fodor1974special].
It does not deny that symbols are physical: for Newell and Simon they are physical
patterns [@newell1976computer], and for Gallistel physical carriers of information forward
in time [@gallistel2017learning; @gallistel2009memory]. The claim is that causal role
depends on form, not medium. Fodor's *formality condition* states it: mental processes
access only the formal properties of representations, and content matters because syntax
is arranged to mirror semantic relations [@fodor1980methodological]. [Marr:A]

**Diagnostics.** Computational: behaviour can fix the abstract structure a representation
must have, whatever realises it; path integration implies structures isomorphic to
two-dimensional coordinates under addition [@piantadosi2024formalising]. [Marr:C]
Algorithmic: object-specific preview benefits transfer from a picture to the corresponding
word but not to an associate [@quiltydunn2023best]. [Marr:A] Implementational: some human
medial temporal neurons respond to different pictures of one person and to the person's
written and spoken name [@quiroga2005invariant; @quianquiroga2009explicit]; discrete
programs can be compiled exactly into transformer weights [@weiss2021thinking;
@lindner2023tracr]; and modular addition has several trained realisations, the "Clock" and
"Pizza" circuits, between which small changes in hyperparameters and initialisation select
in different networks [@zhong2023clock]. [Marr:A/I] This confirms multiple realisability,
but the algorithm found in one trained network need not be the one another system
computing the same function uses.

**Evidence against.** A causal role tied to a notation would tell against the criterion.
Distinct human medial temporal neurons carry symbolic and nonsymbolic number
[@kutter2018single], but separate populations count against the criterion only if the
computation reads the notation-specific codes rather than a shared one, and medial
temporal neurons also code arithmetic rules independently of notation
[@kutter2022neuronal]. [Marr:A/I] A preprint argues that the classical LoT is ruled out at
the hardware level, leaving a nonclassical LoT encoded nondigitally
[@piccinini2025neural]; by section 3.1, this contests digital values and vehicles (D2,
D3), not discrete variables with form-dependent roles (D1). [Marr:I] *Open problem:* no
intervention has shown that a neural variable keeps its causal role when the notation of
its input changes.

### 3.3 Operations over variables and the type/token distinction

**Definition.** Marcus's algebraic mind has three parts: operations over variables that
apply uniformly to all instances of a type, including novel ones; structured
representations that keep role and filler distinct; and representations of individuals
distinct from those of kinds [@marcus2001algebraic]. The last is the type/token
distinction, whose perceptual case is object files and visual indexes, which pick out
individuals by spatiotemporal continuity and bind features to them
[@kahneman1992reviewing; @pylyshyn1989role]. How the distinction is implemented neurally
remains an outstanding question [@kazanina2023neural]. [Marr:A]

**Diagnostics.** Computational: generalisation outside the training space. Humans extend
universally quantified mappings such as identity to items whose features never occurred in
training; Marcus argued that back-propagation networks cannot, because weights from
features never active in training are never adjusted [@marcus1998rethinking]. [Marr:C/A]
The link to the algorithm is that only a mapping defined over a variable, not over trained
features, reaches such items. Algorithmic: in inflection a default rule applies whenever
memory fails, so novel and unusual-sounding verbs take *-ed* whatever their similarity to
known verbs, while irregular forms are graded by similarity [@prasada1993generalisation;
@pinker1999words; @marcus1995german]. [Marr:A] Double dissociations between regular and
irregular forms are linked to separable systems by the hypothesis that the rule depends on
procedural and the lexicon on declarative memory [@ullman1997neural]. [Marr:A/I]
Implementational candidates include monkey prefrontal neurons that encode abstract
same/different rules applied to new pictures [@wallis2001single], models in which one
prefrontal stripe holds a pointer that gates another [@kriete2013indirection], and
transformer heads in several open language models that map tokens to abstract variables,
linearly decodable on token sets disjoint from training (about 98% accuracy in the one
model in which decoding was reported) though also carrying token-specific information, a
result not yet replicated outside its laboratory [@yang2025emergent]. [Marr:A/I] An
earlier workshop paper from another group reported an "abstraction head" in two- and
three-layer transformers trained from scratch on digit templates, but identified it from
attention maps alone, with no ablation, patching or decoding, and some models solved a
variant of the task without it; it neither tests nor replicates the mechanism in
pretrained models [@alsaeedi2025emergence]. [Marr:A/I]

**Evidence against.** Seven-month-olds were reported to generalise ABA or ABB patterns to
new syllables [@marcus1999rule]. A meta-analysis of 63 experiments found a small but
statistically robust overall effect (g = 0.25), with learning most likely from meaningful
stimuli [@rabagliati2019profile]; a close four-lab replication found no effect
[@geambasu2023robustness]; and ManyBabies 3, a registered conceptual replication in 30
laboratories with 650 infants analysed, found no effect, with Bayes factors favouring the
null (BF01 = 29.72 for the rule-learning term), no evidence of learning in 30 of 31
samples, and no rule learning in the subset matching the original design (19
seven-month-old English learners tested by head-turn preference) [@visser2026manybabies].
Note 05, which records ManyBabies 3, thus supersedes note 01's record of one failed
replication. A preregistered retest of one participating laboratory's infants about six
months later again found no rule learning, extending the null to 11 to 18 months; its
authors leave open both that infants do not reliably generalise repetition-based relations
in this task and that the task "does not provide a sensitive or reliable assay"
[@wagner2026stability]. The ManyBabies 3 authors argue that their stimulus changes are
unlikely to explain the null, since a symbolic rule should generalise over any
discriminable tokens, while conceding that "some unidentified property of our stimuli or
design" cannot be ruled out; they state that the null challenges the claim that infants
learn abstract rules but does not settle whether rule learning requires symbolic
representations [@visser2026manybabies]. No published reply by Marcus or his co-authors to
either replication was located in a search on 7 December 2026; the training-space argument
does not rest on the infant result [@marcus1998rethinking; @lake2018generalization].
[Marr:A] By note 05's assessment, the strongest remaining infant evidence for operations
over variables consists of three single studies, none independently replicated in a search
of their citing works on 7 December 2026. Seven-month-olds (14 per experiment) generalised
a repetition pattern over word-level repetition patterns, but only when the word patterns
had adjacent repetitions [@kovacs2014hierarchical]; 7- and 12-month-olds learned a rule
over *same* but not over *different* [@hochmann2018infants] [Marr:A]; and in a
high-density EEG study, after ABA or AAB syllable structures were paired with arbitrary
pictures, five-month-olds (150 tested across three experiments, 32 to 34 analysed in each)
expected the structure-appropriate picture for novel words and, in one experiment of 34
infants, in the reversed order, picture before structure, which the authors read as a
bidirectional symbol–referent mapping over abstract variables, "beyond conditioned
associations" [@kabdebon2019symbolic] [Marr:A/I]. All three rest on identity relations,
so none settles whether a rule over variables or an identity-based perceptual primitive is
at work [@endress2009perceptual]. [Marr:A] In inflection, McClelland and Patterson
argue for gradual acquisition, graded phonological and semantic sensitivity and a single
integrated mechanism [@mcclelland2002rules]; Pinker and Ullman reply that a concatenation
rule applies whenever lexical memory fails, with neuropsychological dissociations as
support [@pinker2002past; @ullman1997neural]. Within the rule-based camp, regular verbs
show phonological "islands of reliability", which a model of many stochastic rules
captures better than an analogical model [@albright2003rules]. [Marr:A] *Open problem:*
whether infants extract algebraic rules from meaningful stimuli under multi-lab
conditions.

### 3.4 Role–filler independence and variable binding

**Definition.** Roles are typed independently of their fillers, and fillers keep their
identity across roles: JOHN is the same constituent as agent or as patient
[@quiltydunn2023best]. Hummel argues that this needs dynamic binding of independent codes,
which conjunctive codes violate [@hummel2011getting]. Tensor-product representations bind
fillers to roles by the tensor product and superpose the bindings [@smolensky1990tensor];
Fodor and McLaughlin replied that their constituents are not tokened and so play no causal
role [@fodor1990connectionism], and Martin and Doumas deny that they are compositional in
the required sense [@martin2020tensors]. [Marr:A/I] Gap note 17 infers that discrete
combinatorics, which Kako lists separately from argument structure among the core
syntactic properties [@kako1999elements], is not role–filler independence, which requires
the *same* item in different roles across instructions. A flat template mapping positions
to roles can meet that requirement without hierarchy, as in a bonobo's comprehension of
word-order reversals [@savagerumbaugh1993language], which one re-analysis attributes to a
non-hierarchical strategy [@truswell2017dendrophobia]. [Marr:A]

**Diagnostics.** Computational: a familiar filler in a role never occupied in training
should cost nothing, which is Hadley's *strong* systematicity [@hadley1994systematicity]
and the template of held-out-primitive splits [@lake2018generalization]. [Marr:C]
Algorithmic: observers searching two-person scenes for an actor slowed when the actor's
event role switched, although role was irrelevant to the task [@hafri2018encoding]; and
relational complexity has a soft limit near four bound roles [@halford1998processing;
@halford2005variables]. [Marr:A] Implementational: in left mid-superior temporal cortex,
neighbouring subregions carried role-specific information about the identity of the agent
and of the patient, decoded on a withheld verb while role-neutral noun decoding was at
chance (the advantage over role-neutral decoding was significant in the patient subregion
and a trend in the two agent subregions), and the authors suggest that they "may function
like topographically defined data registers" [@frankland2015architecture]. The paper
reports no test of whether one filler code generalises across roles, and its internal
replication found the agent region's selectivity weaker. Among 3,109 human medial temporal neurons, largely separate stimulus
and context populations combined through co-firing, with only 50 neurons coding specific
stimulus–context combinations [@bausch2026distinct], which note 08 reads as an analogue of
role–filler independence; and macaque prefrontal delay activity decomposes into subspaces,
each holding a location at one ordinal rank, that generalise to novel sequences
[@xie2022geometry]. [Marr:A/I] Role codes that generalise over fillers, and filler codes
over roles, are what separately stored variables and values predict.

**Evidence against.** Conjunctive codes are common: human hippocampal neurons code the
conjunction of an episode's elements rather than any one element
[@kolibius2023hippocampal], and an exploratory preprint reanalysis of the temporal-cortex
data, which calls the evidence on role selectivity "equivocal", argues that the bindings
are distributed and non-orthogonal, "quite unlike the data registers of a computer"
[@lalisse2021distributed]. All of this neural evidence is correlational (Chapter 08). In
language models, entity-binding mechanisms are symbol-like in function but continuous in
format [@feng2024language] (Chapter 12). [Marr:A/I] *Open problem:* whether any neural
code preserves filler identity across roles under causal intervention.

### 3.5 Hierarchical compositionality and recursion

**Definition.** Compositionality holds that the content of a complex representation is a
function of the contents of its parts and their mode of combination, with constituents
contributing the same content in every context [@fodor1988connectionism; @fodor2008lot].
In biolinguistics, Merge forms the set {X, Y} from two syntactic objects without modifying
them and reapplies to its own outputs, yielding unbounded hierarchy; linear order is
imposed only at externalisation [@everaert2015structures; @chomsky1995minimalist].
Recursion here is a recursively defined procedure in the Gödel–Turing sense, so embedding
in outputs is a sufficient but not a necessary diagnostic [@watumull2014recursion]; the
term's senses attach partly to different Marr levels [@fitch2010three;
@lobina2011recursion]. Composition is trivial when a combination means the conjunction of
separately interpreted parts, and non-trivial when one part modifies another
[@schlenker2023abcd]. [Marr:C]

**Diagnostics.** Computational: rules refer to hierarchy, not linear order. Children front
the main-clause auxiliary, not the first one [@crain1987structure]; negative-polarity
items such as *ever* are licensed by c-command, a relation defined over the tree, not by
precedence [@everaert2015structures]; and adult learners prefer structural to surface
similarity [@culbertson2014language]. [Marr:C] Algorithmic: A^n^B^n^ strings can be
recognised with a single counter, so hierarchy requires evidence that dependents are
paired from the outside in [@jager2012formal; @corballis2007recursion], and recursion
requires generalisation to depths beyond training. Description length (the length of the
shortest expression in a recursive language) predicts the errors of French adults,
preschoolers and Munduruku adults on geometric sequences [@amalric2017language] and memory
for binary sequences [@planton2021theory]. [Marr:A] Implementational: activation in
inferior frontal and posterior temporal cortex rises with constituent size, even with
pseudowords [@pallier2011cortical]; cortical activity tracks phrases and sentences
independently of acoustic cues and word predictability [@ding2016cortical]; and left
inferior frontal (Broca's area) activation grew with accuracy when German speakers learned
rules of Italian or Japanese, but not "unreal" rules defined over the linear order of
words: negation after the third word, questions formed by reversing the word string, an
article agreeing with the last noun, and a past-tense suffix on the second word from the
right [@musso2003broca]. Only three of the six unreal rules count word positions, and the
unreal rules were learned to similar accuracy (91.6% and 94% against 97%), though with
slower responses, so the contrast is neural, not one of attainable accuracy. [Marr:I] A system that builds constituents predicts
responses that scale with them, but such links are correlational [@embick2015towards], and
the last two findings are contested. A model of word vectors that never combines words
reproduces the phrase- and sentence-rate peaks [@frank2018lexical], and sentences
differing in structure by one affix were tracked alike [@kalenkovich2022frequency]; in
reply, reversing words within phrases abolishes the response although lexical regularities
are kept [@lo2022hierarchy]. The rule-learning studies are few, small adult samples from
one research circle (eight participants analysed in each of Musso and colleagues' two
studies), and a similar Broca's-area effect appears for non-linguistic visuospatial
sequences [@tettamanti2009syntax], which fits a structure-sensitive computation but
weakens the claim that the boundary is specific to language. [Marr:A/I]

**Evidence against.** Children's occasional structure-dependence errors have been
attributed to surface co-occurrence and taken to tell against an innate constraint
[@ambridge2008structure]; that argument concerns the source of structure dependence, not
its existence, and the reply is that the relevant input is present but too rare to suffice
[@legate2002empirical]. Two macaques trained on repeat and mirror grammars at lengths 2
and 3 only then produced mirror-symmetric sequences, which require a supra-regular grammar
(one beyond finite-state power), above chance on untrained length-4 sequences; only one
monkey was tested on length 5 and trained on a two-rule program. Length-4 training (about
10,000 trials per monkey) came after these tests; the paper reports 10,000 to 25,000
training trials before performance reached about 60% correct on length 4, without saying
which trials that range counts. Even after that training the monkeys relied on ordinal
memory, whereas most
children aged 5 to 6 learned after five demonstrations and chunked the sequences
[@jiang2018production]; monkeys, unlike children and adults in two cultures, induced
centre-embedded sequences only with additional exposure [@ferrigno2020recursive].
[Marr:A] Jiang and colleagues locate the human difference in the "speed and learning
strategy" of acquisition [@jiang2018production], and the camp replies that embedded
outputs do not show a recursive procedure [@watumull2014recursion]. Recurrent language
models track long-distance agreement in four languages, even in nonsensical sentences
[@gulordava2018colorless], and GPT-2 scored 83.0% against a human 88.6% on a benchmark of
67 syntactic minimal-pair paradigms [@warstadt2020blimp]. [Marr:C] These scores say which
input–output function the models compute. They tell against the hierarchy criterion only
through a linking inference: structure-sensitive behaviour reached by a learner without
built-in hierarchy would show that the behaviour does not require built-in hierarchical
representations. [Marr:C/A] The reply is that islands and negative-polarity licensing
remain hardest [@warstadt2020blimp], that in nested number agreement, once a three-word
phrase lengthened the embedded dependency, GPT-2 and RoBERTa models tested zero-shot fell
below chance on the embedded verb in one (GPT-2) or both (RoBERTa) incongruent conditions
while staying above chance on the main dependency [@lakretz2022transformers], and that gap
note 20 found no causal study showing a mechanism for nested dependencies in any trained
language model. [Marr:C/A] That failure is challenged: on the same stimuli a
70-billion-parameter model, also below chance zero-shot, beat human error rates in every
condition with two-shot prompts, as it did with eight-shot prompts, and a reanalysis put
first-encounter human performance on the hardest structures not clearly above chance
[@lampinen2024can]. Critics reply that
prompting need not make the comparison with humans fair [@dentella2025language]; no reply
by Lakretz and colleagues was located. In its agreement experiment, a preprint (not peer
reviewed) found most of 12 open models below chance at intermediate depths of
centre-embedding where human participants were mostly above chance; one of Lampinen's
own eight-shot prompts brought the best two to parity with humans, not beyond (its
authors, Lampinen among them, describe his result as superiority on shallow
centre-embedding and theirs as a test at greater depths; that the two need not conflict
is an inference), and a small model fine-tuned on depths 1 to 5 rose from 0.49 to 0.73
mean accuracy but generalised only weakly to depths 6 and 7; in its sentence-completion
task, by contrast, proprietary post-trained models outperformed humans at depths 2 to 4
before converging with them from depth 5 [@zhang2026humanlike]. [Marr:C] So the
below-chance result holds for zero-shot evaluation of the models tested, not for
transformers as such, and neither failure nor superiority can be stated without naming
the model, the prompt, the task and the depth. Most sequential networks generalised question
formation by a linear rule, and only tree-structured models showed a consistent
hierarchical bias [@mccoy2020syntax]. At about a child's input, LSTMs and transformers
trained on child-directed speech favoured a linear rule for English yes/no questions
[@yedetore2023poor], and networks trained on child-sized corpora did not acquire parasitic
gaps or across-the-board extraction [@lan2024large]. There are two partial, contested
exceptions. Encoder–decoder transformers pretrained on 5 million words of English
child-directed speech, which the authors call "a developmentally plausible amount of data"
and which is below the 8.5 million words that Yedetore and colleagues place near the lower
end of a three-year-old's input [@yedetore2023poor], and then fine-tuned on examples
consistent with both rules, moved the main auxiliary in 0.73 of question-formation test
items in the best (eight-layer) model and 0.49 with two layers: a majority, not a
consistent, hierarchical preference. Simple Wikipedia and web text needed 100 million
words, and Wikipedia 1 billion, to reach "well over 50%"; on passivisation every corpus
brought models near ceiling, so that task showed little advantage for child-directed
data; and only English, two transformations and one model family were tested
[@mueller2023plant]. Children aged 3 to 5, by contrast, "unerringly" hypothesised
structure-dependent rules [@crain1987structure], and on gap note 20's reading the two
child-scale studies, from overlapping authors, point in opposite directions. Language
models also acquired filler–gap dependencies and island constraints from adult-directed
text, the smallest from 90 million tokens of Wikipedia, about an eight-year-old's input by
the authors' estimate in their manuscript [@wilcox2024using] (Chapters 02 and 10).
[Marr:C/A] The linking inference is that the generalisation a learner reaches from given
input is evidence about its inductive bias. *Open problem:* no cross-species test has
separated centre-embedding from counting while requiring generalisation to unseen depth
under matched training.

### 3.6 Systematicity and productivity

**Definition.** Productivity is the capacity for unboundedly many thoughts from finite
means, under a competence/performance idealisation. Systematicity is the fact that the
capacity to think *aRb* goes with the capacity to think *bRa*, and systematicity of
inference is the uniform treatment of inferences of one logical form
[@fodor1988connectionism]. Hadley's weak systematicity covers novel combinations of parts
in familiar positions, his strong systematicity parts in novel positions
[@hadley1994systematicity]. Fodor and McLaughlin require that an architecture make
systematicity *nomologically necessary*; an architecture that merely permits it does not
explain it [@fodor1990connectionism]. [Marr:C/A] The facts are computational-level
explananda; the explanation is a claim about representational format.

**Diagnostics.** Computational: held-out combination and length splits. Algorithmic:
systematicity that survives changes to the training distribution (the nomological
requirement). Implementational: an alignment fitted on some fillers transfers to disjoint
ones, and interventions on a constituent's subspace change behaviour as the symbolic model
predicts, making the constituent causally efficacious [@geiger2025causala] (Chapter 12).
[Marr:A/I]

**Evidence against.** Cummins argues that stating the systematicity of thought as a datum
already assumes that thoughts have language-like structure, and that systematic capacities
abound outside language (whoever can imagine two objects can imagine them with their
locations switched), so parallel arguments would call for representations sharing
structure with space, music or colour, not for one LoT [@cummins1996systematicity;
@cummins2012precis]; this was checked against Cummins's later précis and verbatim
quotations of the 1996 text, not the paywalled original. Maps are systematic too
[@camp2007thinking]. Aizawa argues that connectionism, qua connectionism, has no
explanation of systematicity, but that the argument sets "such a high explanatory standard
that not even Classicism can explain the systematicity of thought"
[@aizawa1997explaining], and his monograph examines the explanatory standard of each
systematicity argument [@aizawa2003systematicity]. Hadley, answering Aizawa's companion
critique of Hadley and Hayward's connectionist model [@aizawa1997exhibiting], replies that
Aizawa "adopts a standard of explanation that many accepted scientific explanations could
not meet" [@hadley1997explaining]; if he is right, the standard defeats neither side, an
inference Hadley does not draw. Johnson argues that even language's systematicity is
unclear, and doubts Cummins's spatial example (a small box can be imagined inside a large
sphere but not the reverse) [@johnson2004systematicity]; QDPM no longer rest their case on
systematicity [@quiltydunn2023best]. McLaughlin replies that, properly explicated, thought
is systematic, so any non-classical alternative must still meet the challenge
[@mclaughlin2009systematicity], and Fodor and McLaughlin's nomological criterion is the
camp's statement of the explanatory standard [@fodor1990connectionism]; no classicist
reply addressed to Aizawa's 1997 article was located. [Marr:C/A] A transformer
meta-trained on a stream of compositional tasks matched human systematicity and errors in
instruction learning, and its authors claim to have addressed Fodor and Pylyshyn's
challenge [@lake2023human]; a peer-reviewed re-test found that it "struggles to learn
rules that are even slightly out of distribution" and behaves unsystematically on many
within-distribution problems, and concluded that the challenge "remains unmet"
[@goodale2026fodor]. Gap note 20 qualifies note 09's catalogue of failures: by 2023 the
main compositional benchmarks were solved near ceiling, but each method that did so added
an explicit compositional scaffold, such as an induced grammar or a prompted decomposition
[@qiu2022improving; @zhou2023least; @drozdov2023compositional], and a preprint shows that
uncontrolled lexical exposure inflates compositional scores [@kim2022uncontrolled].
[Marr:C/A] These are behavioural results; they bear on the architecture through the
nomological criterion, since generalisation that fails outside the training distribution,
or that needs an added scaffold, shows that the trained architecture does not by itself
make systematicity necessary. The classical criterion is also stricter than human
performance, since people err in these tasks too [@lake2023human]; the camp treats such
errors as performance errors over a systematic competence. Griffiths and colleagues argue
more broadly that modern networks combine ideas, produce novelty and learn quickly, which
"potentially undermines" the argument that human cognition is symbolic, and ask whether
such networks implement symbolic systems or approximate them subsymbolically
[@griffiths2026whither]; the symbolic reply rests on nomological necessity
[@fodor1990connectionism]. [Marr:A] *Open problem:* whether any trained architecture shows
strong systematicity that survives arbitrary changes to its training distribution.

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
predict [@mandelbaum2016attitude]. [Marr:A] Implementational, in brains: a deduction
network recruited independently of the language network. Imaging is contested. Monti and
colleagues find connective-based inference in frontal "core" regions outside the language
network [@monti2007functional; @monti2009boundaries], regions that deductive but not
non-deductive load engages [@coetzee2018core], whereas a meta-analysis of
28 studies (382 participants) finds left inferior frontal gyrus consistently recruited and
Monti's core regions not, while conceding that its data give no "definitive evidence" of
syntactic processing [@prado2011brain] (Chapter 07). Monti and Osherson attribute the
inferior frontal activations of individual studies to baselines that do not filter
reading and to a deep opercular site proposed for articulatory planning
[@monti2012logic]; they do not discuss the meta-analysis. Imaging of this kind shows
whether the language network is engaged, not whether it is needed. [Marr:I] A frontal-lesion study shows that
language is not sufficient for deduction: patients with left lateral or medial frontal
lesions were impaired on elementary deduction and right frontal patients were not, the left lateral
patients only when working memory was also impaired and the medial patients regardless,
with a loss of metadeductive sensitivity [@reverberi2009cortical]; Monti and Osherson
describe these patients as having preserved language and conclude that linguistic
resources are "not sufficient" for deductive inference [@monti2012logic]. No aphasic group
is reported, so the study does not test whether deduction proceeds without language.
[Marr:A/I]
The necessity claim rests on two sources. In 15 healthy adults, inhibiting left BA 44
impaired linguistic reasoning but not deduction, a result its authors call "preliminary
causal evidence" that needs a larger sample [@coetzee2022dissociating]; and two men with severe
agrammatic aphasia performed like controls on rule induction and above age norms on matrix
reasoning, but neither was given a purely deductive task, since the syllogism task was
used only in the authors' fMRI study of healthy adults, where the language network did not
respond to deductive difficulty [@kean2026evidence]. [Marr:I] Two cases are a small
sample, and in a group of 107 left-hemisphere stroke patients those with aphasia were
disproportionately impaired on relational matrix items [@baldo2010relational], so, on gap
note 15's reading, two selected cases and a group disagree on one task family. The
authors reply that profound aphasia is rare, that evidence of intact cognition in such
cases is "precious and important, even if it comes from a handful of participants", and
that dissociations outweigh lesion associations because stroke damage does not respect
functional boundaries [@kean2026evidence]. [Marr:A/I] The inferential
core of deduction therefore does not appear to require the language network, on one
small stimulation study, which inhibited one region of the network, and an indirect
two-patient lesion result, with the imaging contested; neither line has been
independently replicated;
purely deductive reasoning in severe aphasia is untested. Language regions may still serve
verbal encoding, content-laden reasoning and the generation of conclusions
[@goel2000dissociation; @reverberi2007neural]. The necessity claim is an inference across
these literatures, not a replicated result of any one method, and by pitfall 3 even an
established dissociation would show only that language is not necessary. [Marr:A/I]
Implementational, in engineered systems: in every neurosymbolic architecture of Chapter
11, guaranteed truth-preserving
inference is carried by a discrete component such as a plan validator or proof kernel, the
network proposes, and nothing guarantees that the formalisation matches the problem as
posed [@kambhampati2024position; @hubert2025olympiad]. This is an architectural fact, not
a psychological one. [Marr:A/I] The clearest challenge comes from outside these
architectures: a language model writing natural-language proofs without a formal checker
was announced in July 2025 as scoring 35 of 42 at the International Mathematical Olympiad,
with proofs graded by the competition's coordinators [@luong2025advanced]
(non-peer-reviewed). Such proofs carry no guarantee, and independent grading of more than
5,000 model-written proofs found a substantial gap between correct final answers and valid
proofs [@dekoninck2025open] (Chapter 11). [Marr:C]

**Evidence against.** Carey finds no good evidence for nonlinguistic disjunctive syllogism
[@carey2023nonlinguistic]. With four cups, which remove a "maybe A, maybe B" strategy,
2.5-year-olds fail and 3-year-olds succeed [@mody2016emergence], and early success may
rest on minimal representations of possibility without logical structure
[@leahy2020acquisition]. [Marr:A] Humans, like language models, reason more accurately
when content supports the inference [@lampinen2024language] [Marr:C], so invariance must
be calibrated against human performance before a content effect is read as evidence
against a form-driven procedure. [Marr:C/A] Fodor's own worry was that belief fixation
depends on global properties of a belief system, whereas classical computation is defined
over local syntax [@fodor2000mind]; Pinker, Ludwig and Schneider, and Samuels replied
[@pinker2005mind; @ludwig2008fodor; @samuels2010classical]. Gap note 18 changes the
worry's status. Abduction [@bylander1991computational] and coherence maximisation
[@thagard1998coherence] are NP-hard in general, which formalises globality for those
problems but not isotropy (that any belief may bear on any other), and under the widely
accepted invariance thesis (complexity classes do not depend on the reasonable model of
computation chosen) such limits bind every architecture, not only an LoT
[@frixione2001tractable; @vanrooij2003tractable]. [Marr:C] *Open problem:* whether infants
or animals use discrete OR and NOT, tested with a paradigm whose predictions differ
between disjunctive syllogism and a "maybe A, maybe B" strategy over minimal
representations of possibility.

## 4. Scope, framing exclusions and the honesty clause

The review covers human reasoning, non-human animals and pre-linguistic infants, and
non-reasoning artificial systems with neurosymbolic systems that add symbolic components,
from within classical computational cognitive science, biolinguistics and the LoT
tradition. Under the charter's exclusions it frames none of these systems as Bayesian
inference, predictive processing, free-energy minimisation, connectionist pattern matching
or next-token prediction, and it adopts no narrative on which scaling statistical
correlation yields reasoning. Associationist and statistical models appear only briefly,
as targets of symbolic-camp refutations. Hybrids that implement binding in neural hardware
are in scope as implementational theories; where a source pairs a representational result
with a probabilistic inference model, only the representational result is reported.

The exclusions govern framing, not facts. Where a landmark symbolic claim has met a
notable empirical or replication challenge, the review says so, cites the challenge and
gives the camp's response where one exists, as section 3 has done for infant rule
learning, the past tense, slot models, neural role registers, frequency-tagged syntax,
macaque recursion, syntax in language models, the explanatory standard of systematicity,
meta-learned systematicity, the deduction network and nonlinguistic disjunction, and
section 2 for level autonomy and addressable memory. Where no response was located, the
text says so.

## 5. Roadmap of Chapters 01 to 13

Chapters 01 and 02 state the classical and biolinguistic claims, Chapters 03 to 07 test
them in animals, infants and humans, Chapter 08 turns to the brain, Chapters 09 to 12 test
artificial systems, and Chapter 13 maps the camp's internal disputes (Table 3).

Table 3. Roadmap: each chapter's question, the criteria most at stake and the main levels.

| Chapter | Question | Criteria | Levels |
|---|---|---|---|
| 01 Classical foundations | What do the CTM, the LoT, the algebraic mind and the computational brain claim? | Variables; read/write memory | C, A |
| 02 Biolinguistics | Is structure dependence the core of syntax? | Hierarchy; recursion | C, I |
| 03 Animal calculators | Do navigation, timing and geometry use magnitude symbols? | Discreteness (D1 vs D2) | C, A, I |
| 04 Animal number and inference | Is animal number discrete; do animals infer? | Discreteness; logical operators | A |
| 05 Infant core knowledge | Which infant primitives and effects replicate? | Object files; variables; logic | A |
| 06 Comparative syntax | Which animals show hierarchy or non-trivial composition? | Hierarchy; role–filler independence | C, A |
| 07 Human singularity | How do language, recursion and bootstrapping combine core systems? | Productivity; promiscuity | C, A |
| 08 Implementation | How are symbols, binding and memory realised in brains? | Vehicle; binding; memory | I |
| 09 Reasoning boundary | What does reasoning require, and where do networks fail? | Systematicity; variables | C, A |
| 10 Formal and functional competence | Are language models theories of competence? | Structure dependence | C, A |
| 11 Neurosymbolic architectures | Where do guarantees reside in hybrids? | Truth preservation | A |
| 12 Mechanistic tests | When does continuous hardware implement a discrete algorithm? | All | A, I |
| 13 Internal debates | Modularity, memory, recursion, nativism, formats, one LoT or many | Discreteness; promiscuity | C, A, I |

## Summary

- Symbolhood is a bundle of separable properties, each tested at each level; no analysis
  of whether they co-occur more often than chance was located. [Marr:A]
- Model fit, neural location and unconstrained alignment maps each fail, alone, to
  identify an algorithm; every inference between levels needs a stated linking hypothesis.
  Churchland and Sejnowski's challenge to level autonomy grants formal independence and
  holds a single algorithmic level oversimplified; its constraint of algorithm by
  implementation is epistemic, since neural data narrow the search for algorithms without
  denying that an algorithm can be specified apart from its realisation. [Marr:A/I]
- Discreteness splits into variables, values and vehicle: magnitude codes meet the first
  and fail the second, the grid code is digit-structured with analog values, and vehicle
  discreteness never settles format. Object files give D1 evidence (an index survives the
  loss of its features) and contested D2 evidence for the set of indexes (a
  ratio-independent limit near three with all-or-none loss); the features bound to an
  index may be graded. The continuous-resource accounts contest the D2 reading and discrete
  content; the D1 reading is better supported, though not settled. [Marr:A/I]
- The architectural argument for operations over variables stands independently of infant
  rule learning, which failed close and 30-laboratory replications and a six-month
  follow-up despite a small positive meta-analytic effect; no reply by the original
  authors was located, and the strongest remaining infant results, three single studies
  including one EEG study, await independent replication and, all resting on identity
  relations, do not separate a rule over variables from a perceptual identity detector.
  [Marr:A]
- Neural evidence for role–filler independence is correlational and mixed: the
  temporal-cortex role registers are role-specific, untested across roles and read as
  distributed by a preprint reanalysis, and no causal reassignment test has been
  reported. [Marr:A/I]
- Structure dependence is established in human behaviour; its neural correlates are
  correlational and partly contested, and macaques trained on short sequences produce
  supra-regular sequences one length (in one monkey two) beyond training, so on these
  sequence tasks the human advantage documented so far lies in the speed and strategy of
  acquisition. At about a child's input, learners without built-in hierarchy generalised
  linearly or failed to acquire the constructions tested, with two partial, contested
  exceptions: a majority (0.73), not consistent, hierarchical preference after
  pretraining on 5 million words of child-directed speech and synthetic fine-tuning, and
  filler–gap and island learning from adult-directed text at about an eight-year-old's
  input. Zero-shot below-chance nested agreement in transformers was removed by two-shot
  or eight-shot prompts in larger models in one study; in a preprint it recurred at
  intermediate depths in most of 12 models, and prompting brought the best two to parity
  with humans, not beyond (the other ten were not compared individually), so it holds
  only for the models, prompts and depths tested. [Marr:C/A]
- No trained network has been shown to meet the nomological criterion of systematicity;
  near-ceiling benchmark successes rely on explicit compositional scaffolds, and claims
  that meta-learning meets the challenge have not survived re-testing. Aizawa argues that
  the argument's explanatory standard is one classicism cannot meet either, Hadley that the
  standard is too strict for accepted science; no classicist reply to Aizawa was located.
  [Marr:C/A]
- Guaranteed truth preservation resides in the discrete components of engineered hybrids,
  and discrete logical operators in infants and animals are unestablished. One stimulation
  study of 15 adults and two aphasic patients, who were given no purely deductive task, suggest that
  the inferential core of deduction does not require the language network; frontal-lesion
  data show only that language is not sufficient for it, and the imaging evidence is
  contested. Fodor's globality worry is now partly formal but, given the invariance
  thesis, binds every architecture. [Marr:C/A]

## Open questions

- Do the six QDPM properties co-occur more often than chance? No such analysis was located
  (7 December 2026). Code a fixed set of paradigms on all six and test for clustering
  against a null of independence.
- Are readers of the grid code sensitive to module-wise phase? Perturb one module's phase
  and test whether decoded position shifts as a digit-structured code or a single
  magnitude predicts.
- Do all the object-file signatures, including banded guessing, co-occur when one battery
  is given to a single non-human species and to infants?
- Does a filler code trained on one role decode the same filler in the other role (the
  cross-role test the temporal-cortex study did not report), and does perturbing a neural
  role code (a temporal-cortex agent subregion, a prefrontal rank subspace) change which
  filler takes which role without degrading the filler?
- Do infants extract algebraic rules from meaningful stimuli in a preregistered multi-lab
  study, and do the three strongest single studies (the EEG evidence for a bidirectional
  structure–label mapping at five months, hierarchical repetition patterns and the
  abstract *same* relation) replicate in other laboratories, with designs that separate a
  variable-based rule from an identity detector?
- Do infants and monkeys use a discrete disjunctive syllogism, in four-cup designs with
  confidence measures that separate it from a "maybe A, maybe B" strategy over minimal
  representations of possibility?
- Do people with severe aphasia solve nonverbal, purely deductive tasks, and does
  inhibiting left BA 44 spare deduction in a larger, independent sample? The aphasia
  evidence cited for the necessity claim is two patients tested on rule induction and
  matrix reasoning only, and the stimulation evidence is one study of 15 adults.
- Can a trained network be shown, by proof or by ablations across arbitrary changes to its
  training distribution, to be strongly systematic by architecture?
- Which class of alignment maps, and which accuracy threshold, make "network N implements
  algorithm H" non-trivial? A theorem or tests on compiled ground-truth models could
  decide.

## Relation to the semantics and harness (non-evidential)

This section relates the evidence above to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and to the harness (`semantics/spec/`,
`src/fable_harness/`). It is non-evidential (ADR-0006): it adds no empirical claim and
cites only keys cited above. CFS "does not prove that any human, machine, institution or
lineage belongs to the classes defined" (Part 0, "What this document does not claim"),
so evidence can motivate, test or constrain a definition, not confirm or refute it.
"Spec NN" and "Research NN" are the files numbered NN in `semantics/spec/` and
`semantics/research/`; CFS-S01 to CFS-S12 (Spec 01) are candidates awaiting author
approval. The CFS grain ℓ "indexes the part–whole level at which an organization is
read" (Part XIV, "Indices, not primitives"); it is not a Marr level, and CFS maps it to
none.

### Bearing on the Claude Fable Semantics

- **Part IV, "Transports"; Part V, (F1) and (F2); Part III, "Scope, and a question that
  can be wrong".** Draws on section 2, pitfall 5 [@sutter2025nonlinear;
  @geiger2025causalb]. *Non-trivial assumption.* CFS constrains each port map π_w only
  in its inputs (ports "exposed by the anchor"), not its form, and for a contract's
  restriction "supplies no rule that certifies it". Pitfall 5 makes the admissible map
  class part of the hypothesis, so a CFS fidelity claim about a network is only as
  informative as the maps and contract it admits. Candidate CFS-S10's claim that (F1) is
  strictly stronger than whole-model causal abstraction (unchecked, audit 05 L3-06)
  would not make it non-trivial.
- **Part XVI, Derivation 9, "Output descriptions do not determine accounts".** Draws on
  section 3.2 [@zhong2023clock]. *Test case.* The Clock and Pizza circuits are one
  function learned as different algorithms, an instance of Part 0's "Two systems with
  identical outputs and different internal routes are different organizations here".
  Its proof is one line, so the case illustrates it without supporting it.
- **Part IV, "The primitive layer and the simulation layer"; Part XVI, Derivation 10.**
  Draws on section 3.1 [@kibbe2011infants; @feigenson2005limits]. *Analogy only.* CFS
  fixes "the form of this layer, not its inventory" and says Derivation 10 "is not a
  claim that any actual infant, animal, or program has been shown to instantiate it".
  The D1 evidence illustrates that form; the contested D2 evidence concerns inventory,
  which CFS does not fix.

### Bearing on the harness

- **Spec 00 §1.2 (an LLM proposes CFS-IR, a solver kernel decides); `check_account` in
  `src/fable_harness/kernel/f2_a_nc_nv.py`.** Draws on section 3.7
  [@kambhampati2024position; @hubert2025olympiad]. *Motivates; non-trivial assumption.*
  The kernel (M1–M2) is implemented, ahead of the specs' required sign-off (audit 05
  L4-02); the MCP driver is pending (M4). As the chapter says of hybrids,
  `check_account` certifies the IR it is given, not that IR's match to the problem. Of
  Spec 02 §3.4's mitigations, the baseline echo exists as
  `validate_and_echo_organization` (`kernel/algebra_checks.py`); the relabelling gate
  (`mcp/metamorphic.py`, M4) is unbuilt beyond configuration fields such as
  `random_relabelling_trials` in `KernelResourceCaps`. Audit 05 L9-05 finds two results
  cited for them overstated.
- **Spec 02 §2.6; `PortMapEntry` in `src/fable_harness/ir/transport.py` (M1).** Draws on
  section 2, pitfall 5 [@sutter2025nonlinear]. *Non-trivial assumption.* A finite
  `value_map` can encode any function, so π is unconstrained in pitfall 5's sense; only
  the exposure check limits its inputs (L5-02: conflicting entries pass the IR). The
  solver "never infers Org_{ℓ,β}(o) from neural weights" (Spec 00 §1.3); neural
  probing is deferred to Slice 2 (Gap 4).
- **Spec 02 §1.2 typed IR (`StrictModel`, `ExprDAG_FlatSSA`; M1).** Draws on section 3.6
  [@qiu2022improving; @zhou2023least; @fodor1990connectionism]. *Motivates; constrains
  interpretation.* Near-ceiling compositional generalisation came only with explicit
  scaffolds; the IR is one, though `StrictModel` coerces some ill-typed input (L5-11).
  By the nomological criterion, the combined system's systematic behaviour is owed to
  the scaffold, not evidence that the driving model is systematic.
- **Spec 03 §7; `KernelResourceCaps` in `kernel/f1_portfolio.py` (M2; candidate
  CFS-S12).** Draws on section 3.7 [@frixione2001tractable; @vanrooij2003tractable].
  *Motivates.* Research 02's Theorem C-1 (a reduction audit 05's L3 lane found sound)
  makes deciding finite-domain (F1) Π₂ᴾ-complete. By the invariance argument, that
  limit binds any driver, so budgets ending in "timeout" are apt; L7-03 (a fast path
  ignores the budget), L3-04 and L3-05 qualify the envelope.

### Tensions and counter-evidence

- *Strongest constraint on CFS.* Under pitfall 5 [@sutter2025nonlinear] it is open
  whether (F1) over every grouping blocks trivial alignments, and whether an
  analyst-fitted alignment is the "non-declared transport" that Attack A (Part XV)
  requires.
- *Constrains the rationale.* Checker-free natural-language olympiad proofs
  [@luong2025advanced] (not peer reviewed) cut against any claim that a discrete
  verifier is needed for capability. The harness's case rests on guarantees, whose value
  the proof-validity gap [@dekoninck2025open] illustrates.
- *Genuine tension.* The guarantee the chapter locates in discrete components needs a
  sound verifier. Audit 05 L7-01 (critical): the default finite path of candidate
  CFS-S01's NC++ check in `check_account` certifies a joint "bell beside tide" account
  that CFS Part V ("What (E) excludes") rejects, and the verdict changes when π is
  rewritten equivalently. L7-02: an edit that empties one factor lets a circular factor
  pass NC-2b'. L4-01: `strict_baseline` certifies both "p because p" and bell beside
  tide. Until fixed, M2 non-circularity verdicts carry no such guarantee.
- *Genuine tension.* Research 03 §2.5 has a 3-slot tracker, a Slice 2 template
  "Mirroring the ~3-item infant object-file limit"; the chapter reports that slot (D2)
  reading as contested [@bays2011storage; @williams2022count].
- Checked, no tension: failed infant rule-learning replications [@visser2026manybabies]
  (CFS claims nothing about infants) and the level-autonomy challenge (CFS pairs
  substrate independence with "physical obligations", Part I).

### Candidate follow-ups for the semantics area

- `semantics/research/`: settle both pitfall-5 questions, testing whether arbitrary port
  maps let an untrained target satisfy (E).
- `semantics/spec/`: before Gap 4, declare the admissible class of π, with prediction
  on unobserved inputs as one candidate [@geiger2025causalb]; add compiled models
  [@lindner2023tracr] as witnesses with known transports.
- Spec 03, Suite W4: add a Clock/Pizza-style Derivation 9 witness; W4-01 cannot detect
  differing I/O tables (audit 05 L8-04).
- Research 03 §2.5: mark the tracker as the slot reading; add a graded-precision
  variant.
- `semantics/audit/`: probe whether the driver's IR stays invariant under irrelevant
  content changes [@saparov2023language; @mirzadeh2025gsmsymbolic] (M4 gate).

## Review log

### Evidence and honesty review

- 3.1: removed the attribution of "D1 tokens for continuous quantities" to `gallistel2017coding`, which its verification record rejects; the magnitude-symbol usage is now cited to `gallistel2009memory`, the 2017 paper is cited for its combinatorial-code claim, and the D1 reading is credited to gap note 14.
- 3.1: "the dispute concerns discrete content, not the index" was stated as settled; it is now gap note 16's inference. Bays et al.'s rejection of any item limit is restored, and the summary bullet is narrowed to match.
- 3.1: Kibbe and Leslie wording changed from "ignored" to the abstract's "did not notice"; the Adam et al. and Ngiam et al. findings are now described separately.
- 3.3: "The camp responds" replaced. Note 01 located no Marcus reply, so the chapter now says so and states the training-space point as independent.
- 3.3: the meta-analysis is reported as its record corrects it (small but statistically robust, g = 0.25). ManyBabies 3 now includes its Bayes-factor null. The Kabdebon et al. result is marked as a single study, with note 05's caveat about identity detectors.
- 3.3: McClelland and Patterson's single-mechanism claim is now stated, not left as "compare", with Pinker and Ullman's reply; the Albright and Hayes result is stated as rules against an analogical model.
- 3.3: Wallis et al. now names monkeys. The Yang et al. decoding figure is restricted to the one model reported, and its token-specific leakage is added.
- 3.4: the flat-template and role–filler distinction is no longer attributed to Kako (1999), which only lists the four properties; it is gap note 17's inference, supported by the Kanzi data and Truswell's re-analysis. The Bausch et al. role–filler reading is credited to note 08.
- 3.5: the frequency-tagging challenge to Ding et al. was restored, with the reply. The caveat on the impossible-rule fMRI studies (small samples from one research circle; a parallel non-linguistic effect) was added.
- 3.5: the Jiang et al. claims are now scoped (training trials; length five in one monkey). "Speed and strategy" is credited to Jiang et al., not "the camp". Ambridge et al. now has its reply.
- 3.5: restored the language-model syntax successes from note 20 (agreement in nonsense sentences; the minimal-pair benchmark), with the reply (islands, nested-dependency failures) and Mueller and Linzen's depth and child-directed-speech result. Separated McCoy et al. from the child-directed-speech study.
- 3.6: Fodor and McLaughlin's criterion is now worded as its record corrects it ("merely permits", not "trainable"). McLaughlin's reply is narrowed to what the record supports. Lake and Baroni's claim and the full Goodale and Mascarenhas finding are stated. Griffiths et al. (2026) is restored as a challenge ("potentially undermines"), with the nomological-necessity reply.
- 3.7: added the natural-language IMO 2025 result (non-peer-reviewed) as the clearest challenge to verifier-carried guarantees, with the proof-validity gap. "Sequential simulation of possibilities" was replaced by the verified "maybe A, maybe B" and minimal-possibility alternatives, here and in Open questions.
- 2: pitfall 4 now gives Dayan's verified point and Gallistel's reply, in place of the general "critics mostly contest" claim. Pitfall 5 now gives Sutter et al.'s proof and their disjoint-names caveat. Pitfall 1 now states the Broadbent and Rumelhart–McClelland exchange.
- 3.2: the Clock/Pizza inference is rewritten: the paper shows different networks learning different algorithms, not alternative readings of one network.
- 1: added Block's objection that the object-file evidence concerns perceptual working memory.
- Summary and section 4: systematicity is now "has not been shown to meet", not "does not meet". Intractability is conditioned on the invariance thesis. The honesty paragraph lists the challenges now covered. The ManyBabies 3 statistical wording is now "Bayes-factor analysis", which also clears a framing-term warning.
- Spot-checked 22 landmark claims against abstracts (OpenAlex and PubMed), including Rabagliati et al., Visser et al., Bausch et al., Frankland and Greene, Xie et al., Ferrigno et al., Kolibius et al., Pallier et al., Rouder et al., Thyer et al., Kibbe and Leslie, Halford et al., Geambașu et al., Kabdebon et al., Sutter et al., Lampinen et al., Jiang et al., Gallistel (2017), Griffiths et al. (2026), Musso et al., Ding et al. and Xu and Chun.

### Argument, levels and coverage review

- 1: defined the review's sense of "symbol" (internal vehicle) and set aside the external-token sense, using gap note 21's criteria (kind extension, reference, dual representation) with verified keys; note 21 was previously unused.
- 1: added Dehaene et al.'s many-languages-of-thought hypothesis (note 01, section F) and McGrath et al.'s point that diagnostic properties need a mechanism for their clustering.
- 2: corrected pitfall tags (1: [Marr:A] to [Marr:A/I]; 2: [Marr:C] to [Marr:C/A], with the missing link stated; 3: [Marr:I] to [Marr:A/I]); the gap note 15 point is now worded as necessity versus format.
- 2: removed the repeated Piccinini and Bahar citation from the level-autonomy paragraph (it now refers to pitfall 4); Love and Krakauer et al. are no longer called "the camp"; defined interchange-intervention accuracy; cut the Shagrir and Poggio sentence for length.
- 3: added a paragraph explaining, from operating rule 1, why Table 2's algorithmic column lists behavioural signatures; Table 2 now gives a brain-level diagnostic for logical inference and splits the variables row into training-space (computational) and similarity-blind default (algorithmic) tests.
- 3.1: grid-code claims retagged [Marr:A/I] with the linking inference (recordings fix the modules and toroidal states; capacity and error correction are theoretical results); the argument against the necessity of D2 now states its premise and is tagged [Marr:C/A].
- 3.1: removed the duplicated index-versus-content sentence; added the rhesus 3-versus-4 and 4-versus-8 result from note 16, flagged as unreplicated; defined receiver-operating characteristics; retagged the monkey-slot evidence [Marr:A/I]; magnitude-code cross-reference corrected to Chapters 03, 04 and 08; open problem extended to co-occurrence across species.
- 3.2: the face-and-name neurons moved from the algorithmic to the implementational diagnostic; the Kutter et al. evidence now states when notation-specific populations would count against substrate independence.
- 3.3: Marcus's training-space diagnostic retagged [Marr:C/A] with its linking inference; the default rule labelled as the algorithmic diagnostic; Kabdebon et al. (EEG) tagged [Marr:A/I].
- 3.5: defined c-command, supra-regular grammar and description length; stated the linking inference for neural constituent-size effects and tagged the contested-neural paragraph [Marr:A/I].
- 3.6: the Griffiths et al. (2026) challenge, previously untagged, now has a Marr tag.
- 3.7: added the missing brain-level diagnostic (a deduction network independent of language, contested between Monti and Osherson and Coetzee et al. on one side and Prado et al. on the other), bounded by pitfall 3; defined isotropy and the invariance thesis.
- Summary: merged the discreteness and object-file bullets; added a bullet on hierarchy and recursion; merged truth preservation with globality. Open questions: made the discreteness-battery question testable within one population.
- Length: tightened wording throughout. The chapter is still above its 3,500-5,000-word target (about 6,300 words including tables and citation keys), because the challenges restored by the evidence review were kept.

### Honesty and verification pass (2026-12-07)

- R26 (check, confirmed), section 1, Summary and Open questions: "which no study has tested" and "untested" replaced by "no such analysis was located", with the 7 December 2026 search of 312 citing works and the nearest item (`quiltydunn2026visual`, a philosophical cluster argument for icons, not a statistical test).
- R24 (consistency), pitfall 3: the dissociation is now that of deduction's inferential core, cited to lesion, stimulation and aphasia data (`reverberi2009cortical`, `coetzee2022dissociating`, `kean2026evidence`) instead of the `monti2012logic` review.
- R09 (check, unverifiable), pitfall 4: Dayan's verified point is now the opening-paragraph quotation; the separation doubt is attributed only to the encyclopedia's report (`rescorla2015computational`), and the review's further objections are said to be unchecked. Gallistel's what-is-stored response is added with `queenan2017research`.
- R10 (check, corrected), section 2: "levels of organisation may be many and co-evolving" replaced by what Churchland and Sejnowski say (Marr's three levels kept; many levels of organisation and implementation; independence granted "in that sense alone"; co-evolution as a research strategy), with the linking inference that the constraint is epistemic and the symbolic replies (`fodor1988connectionism`, `pylyshyn1984computation`, `love2015algorithmic`). Summary bullet on levels extended to match.
- R42 (consistency), 3.1 and Summary: object files now carry explicit readings (index persisting after feature loss is D1; a ratio-independent limit near three with all-or-none loss is contested D2 evidence for the set of indexes; graded features; no D3 claim). The diagnostics are labelled D1 or D2, the slot replies (`adam2017clear`, `ngiam2023distinguishing`) are named in the dispute, and the summary bullet now says the continuous-resource accounts contest D2 and content, not D1.
- R13 (source, no reply found), 3.3 and Summary: "No reply by Marcus has been located" now gives the search date (7 December 2026) and covers the co-authors; the ManyBabies 3 authors' own discussion (stimulus defences answered, an unidentified property conceded, network-versus-symbol question left open) and the six-month follow-up null (`wagner2026stability`) are added.
- R61 (consistency), 3.3 and Open questions: Kabdebon and Dehaene-Lambertz is now given in the common wording (150 five-month-olds, novel words and reversed order, the authors' "beyond conditioned associations" reading, strongest remaining infant evidence by note 05, single study awaiting independent replication, variable rule versus identity detector unsettled); an open question on its replication is added.
- R15 (check, confirmed), 3.4, Summary and Open questions: Frankland and Greene now reported as role-specific codes (role-neutral noun decoding at chance), with no cross-role test reported and weaker agent selectivity in the internal replication; the Lalisse and Smolensky preprint now carries its "equivocal" qualification and its distributed, non-orthogonal reading. An open question on the cross-role test is added.
- R67 (check, corrected), 3.5: Musso et al.'s unreal rules are listed as the paper gives them; only three of six count word positions; the unreal rules were learned to 91.6-94% against 97%, so the contrast is neural, not learnability; eight participants analysed per study.
- R44 (consistency), 3.5: Jiang et al. now in the common wording (transfer above chance to untrained length 4; length 5 and the two-rule embedding in one monkey only; most children after five demonstrations; "speed and learning strategy" quoted).
- R21 (consistency), 3.5 and Summary: child-scale evidence now in the common statement (linear rule from child-directed speech, `yedetore2023poor`; no parasitic gaps or ATB from child-sized corpora, `lan2024large`; two contested exceptions, `mueller2023plant` with the amount not shown to be child-sized and `wilcox2024using` with its 90-million-token adult-directed input as given in the authors' manuscript).
- R57 (consistency), 3.5, 3.6 and 3.7: behavioural benchmark results keep [Marr:C] for the function computed; where used as evidence about representation or procedure they are tagged [Marr:C/A] with the linking inference stated (hierarchy criterion; inductive bias from generalisation; nomological criterion for systematicity; content effects before reading procedure).
- R10 and R14 (check, corrected; source, added), 3.6 and Summary: Cummins's argument is stated (question-begging datum; systematic capacities outside language) with the check's basis (`cummins2012precis`, verbatim quotations in `johnson2004systematicity`); the classicism-does-no-better thesis is attributed to `aizawa1997explaining`, `aizawa2003systematicity` kept for the explanatory-standard treatment only, Hadley's reply (`hadley1997explaining`) given as answering Aizawa's companion paper (`aizawa1997exhibiting`), the "without auxiliary hypotheses" wording avoided as unconfirmed, and the camp's nomological-criterion response added with "no classicist reply located". Johnson's doubt about Cummins's spatial example is added.
- R24 (consistency), 3.7 and Summary: the deduction network is now stated as contested imaging (`monti2007functional`, `monti2009boundaries` against `prado2011brain`, 382 participants) plus a necessity claim for the inferential core from lesion, stimulation and aphasia data, with language regions possibly serving encoding, content-laden reasoning and conclusion generation (`goel2000dissociation`, `reverberi2007neural`); "replicated" is marked as an inference across literatures.
- R29 (consistency): no change needed; the chapter and digest already use the canonical key `musso2003broca` and cite none of the other duplicated keys.
- Section 4: the honesty paragraph now lists the challenges added in this pass and states that the text says so where no response was located.
- Front matter: notes 06 (Monti et al. 2007) and 10 (Lan et al.; Wilcox et al.) added to `sources`. Length: the body grew from about 6,400 to about 7,800 words (including tables and citation keys), further above the 3,500-5,000 target, because each added challenge, reply and "no reply located" statement is required by the honesty clause.

### Adversarial check of the honesty and verification pass (2026-12-07)

- R09, pitfall 4: tags split (Piccinini and Bahar [Marr:I]; Dayan's separation doubt [Marr:A/I]; Gallistel's what-is-stored reply [Marr:C/I], as note 08's addendum tags it). The encyclopedia's report that Dayan (with Donahoe) argues network models "can dispense with anything resembling read/write memory" is added, cited only to `rescorla2015computational`.
- R10, section 2 and Summary: Churchland and Sejnowski's "the notion of the algorithmic level is as oversimplified as the notion of the implementation level" and their judgement that digital symbol-processing models are "unpromising" as a bridge to neuroscience are restored from the record and note 01's addendum; the co-evolution wording now quotes "constraints, corrections, and inspiration" (research at one level for the others) instead of "each level corrects the others". The Summary no longer calls the challenge to level autonomy "epistemic" as a whole; only the constraint of algorithm by implementation is.
- R15, 3.4: the role-specific advantage over role-neutral decoding is now reported as significant in the patient subregion and a trend in the two agent subregions, as note 08's addendum gives it.
- R13, 3.3: Wagner et al.'s second reading (the task "does not provide a sensitive or reliable assay") is added as the response the texts leave open to the camp.
- R61, 3.3, Summary and digest: note 05 names three strongest remaining infant results (`kovacs2014hierarchical`, `hochmann2018infants`, `kabdebon2019symbolic`), each a single study awaiting replication; "the strongest remaining infant evidence ... is a single EEG study" overstated the note and is corrected.
- R67, 3.5 and digest: the faster reaction times for the real rules (note 02 addendum) are added; "not learnability" narrowed to "not one of attainable accuracy".
- R24, 3.7: "prefrontal patients with preserved language were impaired" (Monti and Osherson's gloss) replaced by what note 15 finding 23 and the record give: medial frontal patients impaired even with working memory spared, left lateral patients only with working-memory deficits, right frontal patients not.
- R42, Summary: "not the D1 reading" softened to "the D1 reading is better supported, though not settled", matching section 3.1.
- R14, digest: the classicism-does-no-better thesis is now cited to `aizawa1997explaining` alone and attributed to Aizawa, with `aizawa2003systematicity` kept for the explanatory-standard treatment.
- R21, 3.5: the Wilcox et al. sizes (GRNN trained on 90 million tokens of English Wikipedia, "comparable to a 8-year-old" at about 11 million words a year) were re-checked against the authors' LingBuzz 006327 manuscript; they are not yet in note 10 or the `wilcox2024using` record.
- R21, Summary and digest (thesis, verdict): "most learners ... generalised linearly" misdescribed Lan et al., whose networks failed to acquire parasitic gaps and ATB extraction rather than generalising linearly; now "generalised linearly or failed to acquire the constructions tested".
- Length: the body is now about 7,950 words including tables and citation keys.

### Honesty and verification pass, round 2 (2026-12-07)

- S05 (source, added), 3.3 and digest verdicts: after the Yang et al. variable heads ("not yet replicated outside its laboratory", which stays accurate), an earlier, independent and weaker report is added (`alsaeedi2025emergence`: an "abstraction head" in two- and three-layer transformers trained from scratch on digit templates, identified from attention maps alone, no causal tests, some models solving a variant without it; not a replication).
- S09 (check, corrected), 3.7, Summary, Open questions and digest: "people with severe aphasia performed logic tasks normally" replaced by the full-text result (`kean2026evidence`): two men with severe agrammatic aphasia matched controls on rule induction and exceeded age norms on matrix reasoning, with no purely deductive task given (syllogisms used only in the fMRI study); the authors' reply on rare cases and dissociations and the group counter-evidence (`baldo2010relational`) added; an open question on nonverbal, purely deductive tasks in severe aphasia added.
- S10 (check, confirmed), 3.3 and digest: the ManyBabies 3 wording is kept as Bayes factors favouring the null and now gives the checked figure (BF01 = 29.72 for the rule-learning term) and the null in the subset matching the original design (19 infants).
- S13 (consistency), 3.5, Summary and digest: Jiang et al. now in the verifier's statement (training on repeat and mirror grammars at lengths 2 and 3 only; above-chance transfer to untrained length 4; length 5 and the two-rule program in one monkey; about 10,000 length-4 training trials per monkey after the tests; the 10,000 to 25,000 range before about 60% correct on length 4 of unspecified scope; ordinal memory persisting, children chunking). "After 10,000 to 25,000 training trials ... transferred" removed as wrong in order.
- S14 (consistency), 3.5, Summary and digest: "an amount not shown to be child-sized" replaced by the reported size (5 million words of CHILDES, "a developmentally plausible amount of data", below the 8.5 million words `yedetore2023poor` place near the low end of a three-year-old's input), with both qualifiers (0.73 main-auxiliary accuracy in the best, eight-layer model, a majority, not consistent, preference; passivisation near ceiling from every corpus), "well over 50%" for the larger corpora, the scope (English, two tasks, one model family) and the contrast with children (`crain1987structure`); "contested exceptions" is now "partial, contested exceptions".
- S15 (consistency), 3.5, Summary and digest: the Lakretz et al. result is scoped (zero-shot GPT-2 and RoBERTa; below chance on the embedded verb in one or both incongruent conditions of Long-Nested; above chance on the main dependency), and the challenge (`lampinen2024can`), the reply (`dentella2025language`; none from Lakretz et al.) and the new preprint (`zhang2026humanlike`, not peer reviewed: zero-shot failure at intermediate depths in most of 12 models, prompted parity, not superiority, weak transfer to untrained depths after fine-tuning) are added, with the conclusion that the failure holds only for the models, prompts and depths tested.
- S16 (consistency), pitfall 3, 3.7, Summary and digest: `reverberi2009cortical` is no longer cited as lesion support for the necessity claim; it now shows that language is not sufficient for deduction (patients with preserved language impaired; `monti2012logic`), with its pattern stated (left lateral patients only with working-memory deficits, medial patients regardless, with lost metadeductive sensitivity). The necessity claim now rests on `coetzee2022dissociating` and the two-patient `kean2026evidence` result, and "replicated" is replaced by an inference across thin, convergent evidence.
- S18 (consistency), 3.3, Summary, Open questions and digest: the three strongest infant studies are given in the verifier's common statement (Kovács and Endress, 14 per experiment, adjacent repetitions only; Hochmann et al., *same* but not *different*; Kabdebon and Dehaene-Lambertz, 150 tested across three experiments, 32 to 34 analysed in each, reversed order from 34 infants in one experiment), with the point that all rest on identity relations and so none separates a variable rule from a perceptual identity detector (`endress2009perceptual`). "150 five-month-olds" is no longer presented as the analysed sample. The open question now asks for replication of all three.
- S06 (source, not verified in round 2): no change, as instructed; Gallistel and King's network-model critics remain reported only through the encyclopedia's attribution in pitfall 4.
- Length: the body (sections 1 to 5, Summary and Open questions) is now about 8,840 words including tables and citation keys, up from about 7,950, because each added qualification, challenge and reply is required by the honesty clause.

### Adversarial check of the honesty and verification pass, round 2 (2026-12-07)

- S13, 3.5 and digest: "length 5 and a two-rule program were tested in one monkey" now says, as note 07's round-2 statement does, that one monkey was tested on length 5 and trained on the two-rule program; "Even then" now reads "Even after that training".
- S15, 3.5, Summary, review log and digest: the preprint's zero-shot failure is in "most of 12" models (on average 23 of 65 positions below chance), not all 12; humans were "mostly" above chance (56 of 65 positions); prompting brought only the best two models to human parity. The fine-tuned model's rise from 0.49 to 0.73 mean accuracy, reported in note 20 (D6) beside its weak transfer to depths 6 and 7, is restored. The digest marks the preprint as not peer reviewed.
- S09, 3.7 and digest: the challenge (two cases; the group result of `baldo2010relational`) now precedes Kean et al.'s reply, as in note 15's Challenge 12, and the reply quotes the authors on evidence from such cases rather than on the cases themselves; the fMRI study is marked as one of healthy adults.
- S16, 3.7: "Lesion data show" narrowed to "A frontal-lesion study shows", since the non-sufficiency point rests on `reverberi2009cortical` alone.
- Checked without change: S05, S10, S14 and S18 against notes 12, 05 and 20 and their records; every key cited in the round-2 additions is verified or corrected in `references.bib`; S06 is correctly left unchanged (not verified in round 2). Length: the body is now about 8,870 words including tables and citation keys.

### Honesty and verification pass, round 3 (2026-12-07)

- T01 (consistency), 3.7: the deduction-imaging sentence now adds that deductive but not non-deductive load engages the core regions (`coetzee2018core`), gives Monti and Osherson's reply on baselines and the deep frontal operculum with the note that it does not discuss the meta-analysis (`monti2012logic`), and states that imaging shows engagement, not necessity (note 15, Round 3, T01).
- T01, 3.7: the stimulation result now carries its sample (15 healthy adults) and the authors' "preliminary causal evidence", from the full-text check of `coetzee2022dissociating`; the conclusion now says the study inhibited one region of the network and that neither line has been independently replicated.
- T01, Summary, Open questions and digest: the stimulation study's sample added; the open question now also asks for an independent, larger stimulation test.
- Sync stage (T06, proposed by the group that re-read Lampinen 2024 and corrected by its adversarial check), 3.5: Chinchilla beat human error rates "with two-shot prompts, as it did with eight-shot prompts" (the published paper used three prompts of each kind; `lampinen2024can` record, pass p92); the preprint's parity result now names Lampinen's own eight-shot prompt and adds that its authors, Lampinen among them, describe his result as superiority on shallow centre-embedding and theirs as a test at greater depths, marking "the two need not conflict" as an inference rather than the authors' statement; the preprint's sentence-completion result (proprietary post-trained models above humans at depths 2 to 4, converging from depth 5) is added, and the closing clause now names the task as well as the model, the prompt and the depth (`zhang2026humanlike` record, adversarial check).
- Sync stage (T06), Summary: "removed by a two-shot prompt" now "removed by two-shot or eight-shot prompts"; "prompting brought only the best two to human parity" now "brought the best two to parity with humans, not beyond (the other ten were not compared individually)", since the preprint compared only the top two models with humans (Table S23).
- Sync stage (T06), digest: the language-model challenge and the hierarchical-recursion verdict carry the same corrections, with the preprint's co-authorship, its prompt and the completion-task result.
- Sync stage (T11, proposed by the group that re-read Kabdebon and Dehaene-Lambertz 2019), digest thesis and operations-over-variables verdict: "unreplicated" replaced by "not independently replicated", with the note that the EEG study replicated its canonical-order effect within the study (experiment 2, 34 infants; `kabdebon2019symbolic` record, pass p92). The chapter body already said "none independently replicated" and needed no change.

### Editorial pass (2026-12-08)

- E01, section 2, pitfall 5: "Unconstrained maps make the relation nearly trivial" now "threaten to trivialise the relation", with Chalmers's reply to Putnam stated; Sutter et al.'s result now gives the five assumptions (among them a network that solves the task), that the proof is existential with no guarantee of learnability or generalisation (the authors' note, checked in the arXiv full text), and that with disjoint names the trained model still aligned (perfectly with non-linear maps, reasonably with linear ones) while the random model did not; Geiger, Harding and Icard's reply now says they read it as a triviality argument that survives Chalmers's requirement and accept that bare implementation is this weak.
- E01, digest: key claim 6 and the random-network row of Strongest evidence carry the same assumptions, existence-proof status and disjoint-names result (trained model aligned, random model not).

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group A (E01; LLM-assisted), against the sutter2025nonlinear record and arXiv 2507.08802 v2 (Theorem 1, App. F, Sec. 7, App. I.2.3 and Fig. 12).

- Section 2, pitfall 5: the sentence on the random network reordered so that "could not perform" attaches to the model and "at 100% interchange-intervention accuracy" to the alignment (it read as a task the model could not perform at 100%).
- Digest, key claim 6: "a random model could not be aligned" now "no alignment was found for a random model", as the authors report it ("we cannot find an alignment"), so that a failed search is not stated as an impossibility.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" (ADR-0006); the evidential part is unchanged.

### Relation check

- 2026-12-08, CFS, Part IV "Transports": "requires only that each port map π_w read ports the anchors expose" replaced by a closer paraphrase (π_w is constrained in its inputs, the ports "exposed by the anchor", not its form).
- 2026-12-08, CFS, Derivation 10 item: dropped the "fail separately" quotation, which the cited evidence did not bear on; "how many things a layer holds, which CFS leaves to the system" replaced by "inventory, which CFS does not fix"; heading now names Part XVI.
- 2026-12-08, CFS, Derivation 9 item and opening: shortened; the Churchland and Sejnowski comparison for the grain ℓ removed as an interpretive claim CFS does not make (ℓ is stated to be no Marr level).
- 2026-12-08, harness, kernel item: added that M1–M2 were built ahead of the specs' required sign-off (audit 05 L4-02); the relabelling gate is marked as unbuilt (`mcp/metamorphic.py`, M4) beyond configuration fields.
- 2026-12-08, harness, `PortMapEntry` item: added that only the exposure check limits π_w's inputs and that conflicting `value_map` entries pass the IR (audit 05 L5-02).
- 2026-12-08, harness, typed-IR item: added that `StrictModel` coerces some ill-typed input (audit 05 L5-11).
- 2026-12-08, harness, complexity item: reworded so that Theorem C-1 is attributed to Research 02 and its soundness to audit 05's L3 lane.
- 2026-12-08, tensions: added pitfall 5 as the strongest constraint on CFS, with the two open questions it raises ((F1) over every grouping; whether a fitted alignment is a "non-declared transport" under Attack A).
- 2026-12-08, tensions: the olympiad-proof item relabelled from "genuine tension" to "constrains the rationale" and marked as not peer reviewed, as the chapter reports it.
- 2026-12-08, tensions, NC++ item: added audit 05 L4-01 (`strict_baseline` certifies "p because p" and bell beside tide).
- 2026-12-08, follow-ups: the first item points to the two pitfall-5 questions; the Attack A clause moved to the tensions.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `hauser2000spontaneous`: lead 8, corrected: the rhesus set-size result was given with only its missing replication; note 16's ratio-dependent results in trained rhesus, great apes and naive baboons added, with the two-system reply (tasks select systems).
- 2026-12-18, `hauser2000spontaneous`: follow-on, digest 00 item 10 brought level with lead 8's correction (ratio-dependent primate results and the two-system reply added).
