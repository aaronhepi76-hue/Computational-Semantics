---
title: "Classical foundations: the computational theory of mind, the Language of Thought, the algebraic mind and the computational brain"
chapter: "01"
status: reviewed
date: 2026-12-07
sources: ["01", "13", "18", "05", "08", "15", "17", "20", "21"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Classical foundations: the computational theory of mind, the Language of Thought, the algebraic mind and the computational brain

This chapter reconstructs the classical symbolic tradition from its sources and asks how
far its strands form one theory. The thesis is that they converge on a single
*algorithmic-level* picture of explicit, central human thought but rest on distinct
arguments pitched at different levels of analysis. The shared picture has five parts: discrete tokens of finitely many types;
processes sensitive to the tokens' form; operations over variables that apply to any
instance of a type; roles bound to fillers without loss of identity; and complex
representations built hierarchically from parts. The picture is not claimed for every
system: the revival of the Language of Thought allows non-recursive languages of thought,
and Carey assigns core cognition an iconic format (Sections 7 and 9). The strands diverge
on seven questions (Table 4), most sharply on how many languages of thought there are,
whether classical computation reaches global, central cognition, what physically stores a
symbol and how much associative machinery a symbolic mind contains (Chapter 13).

The chapter uses Marr's levels throughout [@marr1982vision]. A *computational-level*
claim [Marr:C] says what function is computed and why; an *algorithmic-level* claim
[Marr:A] says which representations and procedures compute it; an
*implementational-level* claim [Marr:I] says how these are physically realised. Most of
the tradition's central claims are algorithmic, and several of its weakest inferences
cross levels without stating a linking hypothesis. Table 1 orients the reader.

**Table 1.** The lineage and the level at which each strand argues.

| Strand | Core thesis | Main level | Principal argument or evidence | Treated further in |
|---|---|---|---|---|
| Turing; Newell and Simon | Effective computation and general intelligence consist in rule-governed manipulation of physical tokens | C/A | Formal analysis; the physical symbol system hypothesis | Chapter 00 |
| Fodor; Fodor and Pylyshyn | Thought has a combinatorial syntax and semantics, and processes are sensitive to it | A | Productivity, systematicity, inferential coherence; the argument from computation | Chapters 09, 12, 13 |
| Pinker | The mind is a system of evolved computational organs; regular inflection is a rule over a variable | C/A | Default generalisation, dissociations in inflection | Chapters 02, 13 |
| Marcus | Operations over variables, structured representations, individuals vs kinds | A | Generalisation outside the training space | Chapters 05, 09 |
| Gallistel and King | Computation over an open-ended input space requires an addressable read/write memory | C→I | Argument from the nature of computation; animal timing and caching | Chapters 03, 08 |
| Spelke; Carey | Core systems with characteristic limits; conceptual discontinuity by bootstrapping | C/A | Infant and comparative paradigms | Chapters 05, 07 |
| Dehaene and colleagues | Many recursive "languages of thought" compress domains into mental programs | A | Minimum description length predicts behaviour and brain activity | Chapters 06, 07 |
| Quilty-Dunn, Porot and Mandelbaum | Language-of-thought formats are a cluster of six co-occurring properties | A | Abduction across perception, infancy, animals and reasoning | Chapters 04, 05, 13 |

## 1. The lineage: from effective computation to the physical symbol system

**Thesis.** The classical notion of a symbol is a conjunction of four separable ideas:
discrete tokens drawn from a finite inventory; processes defined over the tokens' form
rather than their content; physical patterns that designate and compose; and multiple
realisability, which licenses describing the algorithm apart from its hardware. The
computational theory of mind (CTM) and the Language of Thought (LoT) hypothesis are
distinct theses built from these ideas, and a review must say which component a given
piece of evidence bears on.

Turing defined effective computation as the behaviour of a machine with finitely many
internal states that reads, writes and erases tokens from a finite alphabet on an
unbounded tape, modelled on a clerk computing with paper, and showed that a universal
machine can simulate any other from its description [@turing1937computable] [Marr:C/A].
This supplied form-driven operations on discrete tokens and the read/write tape that
Gallistel and King later treat as an architectural requirement (Section 6). McCulloch and Pitts showed that nets of idealised all-or-none
neurons compute the functions of propositional logic [@mcculloch1943logical]
[Marr:A/I]; the linking inference is that the logical function is the algorithmic
description of the idealised net, the root of the "implementational" reading of neural
networks.

Chomsky's review of Skinner argued that stimulus–response association cannot explain how
speakers produce and understand novel sentences governed by abstract structure
[@chomsky1959review] [Marr:C]. This pattern, a competence that outruns any associative
history, is the template Fodor and Pylyshyn, Pinker and Marcus later reuse (Chapter 02).
Newell, Shaw and Simon began treating programs as psychological hypotheses
[@newell1958elements] [Marr:A]. Newell and Simon then stated the physical symbol system
hypothesis: "A physical symbol system has the necessary and sufficient means for general
intelligent action". Symbols are physical patterns that occur as components of
expressions, and processes create, modify, copy and destroy expressions
[@newell1976computer] [Marr:C/A]. Newell defined designation (X designates Y relative to
a process P if, when P takes X as input, its behaviour depends on Y) and identified
symbol systems with universal machines [@newell1980physical] [Marr:A].

Two philosophical theses made this programme a psychology. Fodor's "special sciences"
argument holds that psychological kinds are multiply realisable, so
psychological laws need not map onto physical kinds [@fodor1974special] [Marr:A/I]. The
linking claim is negative: implementational facts do not individuate algorithmic kinds.
This is the warrant for "substrate independence". Fodor's *formality condition* holds
that mental processes have access only to the formal, non-semantic properties of
representations; content is causally relevant only because syntax is arranged to mirror
semantic relations [@fodor1980methodological] [Marr:A]. This is the sense in which a
symbol's causal role "depends on its form".

**Challenge.** CTM (cognition is Turing-style computation over mental symbols) and the
LoT (mental representations have compositional syntax and semantics) are logically
distinct [@rescorla2015computational; @rescorla2019language]. Chalmers separates a
*representational* LoT, which posits structured representations, from a *computational*
LoT, which adds classical, formality-condition computation over them; he accepts the
first and rejects the second [@chalmers2023computational] [Marr:A]. The bundle can
therefore come apart: a system could have structured representations without classical
computation, or compute over discrete tokens without full role–filler independence.

**Open problem.** Do structured representations without structure-sensitive processes
suffice for systematic generalisation? A network whose representations decode into
constituents, but whose behaviour does not change when those constituents are
intervened on, is the test case (Section 3; Chapter 12).

## 2. Levels of analysis and the discipline of crossing them

**Thesis.** Marr's three levels are the right tagging scheme, and Pylyshyn's notions of
functional architecture and strong equivalence supply the criteria for algorithmic-level
claims. Most of the tradition's disputes are about which level a piece of evidence
reaches. Three level-crossing errors are documented in the literature, and the symbolic
camp both commits and diagnoses them.

Marr's canonical scheme has three levels: the computational theory (what is computed, why
it is appropriate, and the logic of the strategy), representation and algorithm, and
hardware implementation [@marr1982vision]; an earlier, non-peer-reviewed memorandum with
Poggio had four [@marr1976understanding]. Shagrir argues that the computational level
includes the environmental constraints that make a function appropriate
[@shagrir2010marr]; Poggio adds learning as a level [@poggio2012levels].

Pylyshyn gives the algorithmic level its criteria. The *functional architecture*, the
primitive operations and resources, fixes the symbol level. Two algorithms are *strongly
equivalent* only if they run on the same functional architecture, assessed by complexity
equivalence such as matching reaction-time profiles; cognitive impenetrability, immunity
to the subject's beliefs and goals, diagnoses what belongs to the functional architecture [@pylyshyn1980computation; @pylyshyn1984computation]
[Marr:A]. Newell's *knowledge level* sits above the symbol level; its law is the principle of
rationality, that an agent acts to attain its goals given its knowledge, and Newell called
it "radically incomplete", since some behaviour may be describable only at the symbol
level
[@newell1982knowledge] [Marr:C]. It corresponds only roughly to Marr's computational
level, which specifies a task-specific function rather than an agent's overall
rationality.

Three pitfalls follow, each named in the literature.

1. *Treating implementation as refutation.* Fodor and Pylyshyn argue that appeals to
   neural plausibility, parallelism or graceful degradation concern the implementation,
   not the cognitive architecture; a network that implements a classical architecture
   supports classicism at the algorithmic level [@fodor1988connectionism] [Marr:A/I]. The
   same dispute divided Broadbent from Rumelhart and McClelland
   [@broadbent1985question; @rumelhart1985levels]. (The label "implementational
   connectionism" is Pinker and Prince's, not Fodor and Pylyshyn's
   [@pinker1988language].)
2. *Inferring algorithm from model fit.* Griffiths, Kumar and McCoy argue that inferring
   a LoT from the success of models built on logical formulas or programs
   "problematically crosses levels of analysis" [@griffiths2023hazards] [Marr:C/A]. Love
   argues that the algorithmic level should be the bridge through which behaviour and
   brain data constrain each other [@love2015algorithmic].
3. *Inferring algorithm from neural data alone.* Standard neuroscience methods applied to
   a simulated microprocessor failed to recover its known architecture
   [@jonas2017could] [Marr:I/A]. Krakauer and colleagues argue that, in most cases, neural
   implementation is best investigated after behavioural decomposition
   [@krakauer2017neuroscience]. Poeppel and Embick name the *granularity mismatch* and
   *ontological incommensurability* between linguistic and neural primitives
   [@poeppel2005defining].

The symbolic camp's own debates supply a computational-to-implementational case. Berwick
and Chomsky argue that Merge, binary set formation, is atomic, so it arose in a single
step [@berwick2016why]. Martins and Boeckx reply that this treats simplicity at the
computational level as simplicity at the genetic and neural level
[@martins2019language] [Marr:C/I]; Berwick and Chomsky answer that the proposed
intermediate operations fail formally [@berwick2019all] [Marr:C]. The two arguments sit
at different levels and are not strictly incompatible (Chapter 02). Pietraszewski and
Wertz diagnose the modularity debate similarly, as confusing a "module" at the level of
mechanism with a faculty at the intentional level [@pietraszewski2022why] [Marr:C/A].

**Challenge.** Churchland and Sejnowski argue that there are many levels of organisation,
not three, and that implementation constrains algorithm [@churchland1988perspectives]
[Marr:A/I]; their article could be checked only against a generic abstract. Piccinini
and Bahar argue that neural computation is neither digital nor analog but *sui generis*,
and that theories relying on non-neural notions of computation should be replaced or
reinterpreted [@piccinini2013neural] [Marr:I]. Both press on level autonomy. The
classical response, drawn from Pylyshyn's criteria, is that strong equivalence is defined
over behavioural complexity profiles, so algorithmic claims remain testable without
settling the hardware question [@pylyshyn1984computation].

**Operating rules.** Behavioural signatures count as algorithmic evidence when they
discriminate between candidate representations or procedures, as strong equivalence
requires: generalisation outside the training space, role-switch costs, feature-swap
errors, complexity scaled by description length, and reaction-time profiles. Success on a
task, or a model's fit to it, does not by itself identify an algorithm (pitfall 2).
Neural findings count against a symbolic algorithm only if they bear on the algorithm,
and a neural implementation of variable binding supports, rather than refutes, a symbolic
theory (Chapter 08).

**Open problem.** Can strong-equivalence criteria distinguish a classical implementation
from a non-classical approximation inside the same network? This is now an empirical
question for mechanistic interpretability (Chapter 12).

## 3. Fodor's Language of Thought and the systematicity argument

**Thesis.** Fodor's case for a LoT has two independent legs: an argument from the
computational character of cognition, and an argument from the systematicity and
productivity of thought. The second leg became a dilemma for connectionism that has been
reformulated for forty years and is still contested. Its live form is no longer whether
networks can represent structure, but whether systematic generalisation follows from a
system's architecture rather than from its training regime.

*The argument from computation.* Fodor argued that the only remotely plausible models of
perception, concept learning and choice are computational, and that computation
presupposes a medium of representation distinct from any natural language, which must
therefore exist in preverbal infants and in animals [@fodor1975language] [Marr:C/A]. A
corollary is concept nativism: if concept learning is hypothesis formation and
confirmation, the learner must already be able to represent the hypothesis (Section 7).

*The argument from systematicity.* In *Psychosemantics* and with Pylyshyn, the LoT is the
thesis that mental representations have combinatorial syntax and semantics and that
mental processes are sensitive to that structure [@fodor1987psychosemantics;
@fodor1988connectionism] [Marr:A]. Four phenomena support it: *productivity* (finite means
yield unboundedly many thoughts, under a competence–performance idealisation);
*systematicity* (the capacity to think *aRb* goes with the capacity to think *bRa*);
*compositionality* (constituents contribute the same content across contexts); and
*systematicity of inference* (inferences of the same logical form are handled alike). A
network whose representations are nodes or activity patterns lacks constituents, so
either it does not explain systematicity or it implements a classical architecture, one
with structured representations and structure-sensitive processes, and is "at best" an
implementation theory [@fodor1988connectionism]
[Marr:A/I]. *LOT 2* puts compositionality at the centre and repeats that cognitive
processes are computations, not associations [@fodor2008lot] [Marr:C/A].

*The tensor-product exchange.* Smolensky proposed a subsymbolic level, neither
implementation nor elimination, at which rule-governed competence is an approximate
higher-level description of parallel soft-constraint satisfaction
[@smolensky1988proper] [Marr:A]. His tensor-product representations bind fillers to roles
by the tensor product and superpose the bindings, giving fully distributed vectors that
contain no explicit token of their parts [@smolensky1990tensor] [Marr:A]. Fodor and
McLaughlin replied that when such a representation of *John loves Mary* is tokened, its
constituents' vectors are not tokened and play no causal role, so they cannot explain
systematicity; if they are made causally efficacious, the network implements a classical architecture. Moreover, nothing in the
architecture makes systematicity *nomologically necessary*: a network could be
built to represent *aRb* but not *bRa* [@fodor1990connectionism] [Marr:A]. Van Gelder
offered "functional compositionality", in which constituents are recoverable by decoding
rather than literally present, as a non-classical alternative
[@vangelder1990compositionality]. McLaughlin later explicated systematicity so as to show
that thought is systematic, and hence that any non-classical alternative must meet the
challenge [@mclaughlin2009systematicity] [Marr:A].

Hadley made the point empirical. *Weak* systematicity is generalisation to novel
combinations whose parts appeared in the same syntactic positions in training; *strong*
systematicity is generalisation to parts in novel positions; existing networks showed
only the weak kind [@hadley1994systematicity] [Marr:A]. Lake and Baroni's SCAN benchmark
confirmed the pattern: sequence-to-sequence networks failed when a primitive seen only in
isolation (such as "jump") had to be used in new compositional contexts
[@lake2018generalization] [Marr:A] (Chapter 09).

**Challenges to the argument itself.** Cummins argued that systematicity is not peculiar
to language-like schemes, so it does not uniquely favour a LoT
[@cummins1996systematicity]; this characterisation rests on secondary report, since the
text could not be checked. Aizawa's monograph holds each systematicity and productivity
argument to an explicit explanatory standard and asks how far classical, connectionist
and tensor-product theories meet it [@aizawa2003systematicity]. Johnson argues that the
systematicity of language, on which the argument for thought leans, is unclear or false
on any non-trivial reading [@johnson2004systematicity] [Marr:A]. The symbolic camp has
answered in two ways: McLaughlin's explication defends the challenge directly
[@mclaughlin2009systematicity], and Quilty-Dunn, Porot and Mandelbaum move the evidential
weight off systematicity onto a cluster of other properties (Section 9).

**The modern challenge.** Lake and Baroni reported that a standard transformer trained by
"meta-learning for compositionality" on a stream of generated compositional tasks matched
human systematicity and error patterns in an instruction-learning task, and presented
this as successfully addressing Fodor and Pylyshyn's challenge [@lake2023human]
[Marr:A]. Goodale and Mascarenhas re-tested the model. They found that it "struggles to
learn rules that are even slightly out of distribution" and behaves unsystematically on
many within-distribution problems, and concluded that the challenge "remains unmet"
[@goodale2026fodor] [Marr:A]. A preprint position paper reaches the same conclusion
[@woydt2025fodor]. Both replies hold that learned systematicity which depends on the
training distribution does not meet the challenge, which is in effect Fodor and
McLaughlin's nomological-necessity criterion: a curriculum generated from symbolic
grammars shows that systematicity can be trained, not that it follows from the
architecture.

The challengers have not conceded. Russin, McGrath and Williams argue that metalearning,
including large-scale pretraining understood as metalearning, can let networks without
built-in symbolic components reproduce the behavioural signatures of compositionality in
some cases; such networks may pass the first horn of the dilemma, and success need not
mean mere implementation of a classical architecture [@russin2024frege] [Marr:C/A].
Griffiths and colleagues argue that modern networks combine ideas, produce novelty and
learn quickly, which potentially undermines the classical argument, and ask whether such
networks *implement* symbolic systems or *approximate* them [@griffiths2026whither].
Pavlick argues that recent empirical trends undermine the assumption that large language
models lack symbolic structure, so that the question is an empirical one about their
representations and processing algorithms [@pavlick2023symbols] [Marr:A]. The classical
reply to all three is the same criterion: behavioural success shows that systematicity
can be induced, whereas mechanistic evidence that constituents are tokened and causally
used would meet the criterion and would then count as implementation (Chapter 12).
Smolensky and colleagues' "neurocompositional computing", which encodes compositional
structure in continuous vectors, is the test case [@smolensky2022neurocompositional]
[Marr:A/I]. Its linking inference is implementational: on Fodor and Pylyshyn's terms it
would vindicate classicism if the encoded constituents were shown to be tokened and
causally used.

*Binding as the crux.* Hummel argues that symbolic processing needs explicit, dynamic
role–filler binding, which conjunctive codes such as tensor products violate
[@hummel2011getting]. Martin and Doumas report a simulation and two behavioural
experiments in which tensor products violate variable–value independence while human
judgements do not [@martin2020tensors] [Marr:A/I]; the linking inference is that a
binding scheme proposed for neural implementation is excluded at the algorithmic level
when its predicted judgements diverge from human ones. On the positive side, two
neighbouring subregions of left mid-superior temporal cortex carried information about
the agent and the patient of described events, with codes that generalised across
sentences; the regions "may function like topographically defined data registers"
[@frankland2015architecture] [Marr:A/I]. The linking hypothesis is that role-specific
spatial codes realise role variables. This single fMRI study did not report a test of
whether the *same* filler carries a common code across the two roles, which role–filler
independence requires, and a preprint reanalysis of its data concluded that the role
encodings are "non-orthogonal, and therefore spatially overlapping"
[@lalisse2021distributed], which sits uneasily with separate registers.

**Open problem.** Can any trained network show strong systematicity that survives
arbitrary changes to its training distribution? Conversely, is human systematicity
itself graded, or are human errors performance errors over a systematic competence, as
the classical reply holds? Chapters 09 and 12 take up both questions.

## 4. Pinker: evolved computational organs, and words and rules

**Thesis.** Pinker joins the CTM to evolutionary design, and his most testable
contribution is the words-and-rules theory: regular inflection applies a rule over a
variable, irregular inflection retrieves stored forms. Its algorithmic core, a default
rule over a variable, has survived better than its neural mapping and better than the
developmental and genetic evidence once offered for a grammar module. Its associative
half is contested from inside the rule camp, and its neuropsychological support from
outside it.

Pinker holds that "the human mind is a naturally selected system of organs of
computation" [@pinker1997mind; @pinker2005mind] [Marr:C/A], with language a
species-specific evolved computational faculty [@pinker1994language]. His early critique
with Prince targeted Rumelhart and McClelland's past-tense network, a single pattern
associator over sound-feature-encoded stems with no rules [@rumelhart1986learning]. They
argued that it had no variable for "stem", so it could not apply the regular suffix to
arbitrary stems or give homophonous verbs different past forms, and that its U-shaped
learning curve came from changes in the training input. They also distinguished
implementational, eliminative and revisionist connectionism, a classification later
chapters use for hybrid models [@pinker1988language] [Marr:A].

In *Words and Rules*, regular inflection concatenates *-ed* to the variable "verb stem";
irregular forms are memorised pairs; a retrieved irregular blocks the rule; and the rule
applies by default whenever memory fails, as with novel or unusual-sounding verbs, verbs
derived from nouns ("flied out") and names [@pinker1999words] [Marr:A]. Three bodies of
evidence supported it. When adults rated past tenses of novel verbs, acceptability of
irregular forms depended on similarity to existing irregular families, but acceptability
of regular forms did not [@prasada1993generalisation] [Marr:A]. Marcus and colleagues
documented 21 circumstances in which the English regular suffix applies as the default,
and showed that German participle *-t* and plural *-s* behave as defaults although they
apply to a small minority of verbs and nouns; default status therefore does not depend on
type frequency [@marcus1995german] [Marr:A]. Ullman and colleagues reported that
posterior aphasia and Alzheimer's disease impair irregular forms more, and anterior
aphasia and Parkinson's disease regular forms more, and mapped the lexicon to declarative
and the rule to procedural memory [@ullman1997neural] [Marr:A/I]. The linking inference is
that a double dissociation between two behavioural classes shows two separable
computations, and lesion site locates them.

**Challenges from single-mechanism researchers.** McClelland and Patterson argued that
one integrated mechanism, sensitive jointly to phonology and semantics, explains the data
[@mcclelland2002rules; @joanisse1999impairments]; Pinker and Ullman replied in the same
exchange [@pinker2002past]. The empirical challenge was sharper: in ten nonfluent aphasic
patients, the apparent regular-verb disadvantage in production
disappeared when phonological complexity was controlled, and patients were as poor at
hearing that *man/manned* differ as that the non-morphological pair *men/mend* differ
[@bird2003deficits] [Marr:A]. The dual-route camp replied with matched items. In twenty
aphasic patients, frontal lesions produced a regular deficit and temporal lesions the
reverse, with frequency, phonological complexity and articulatory difficulty held
constant [@ullman2005neural] [Marr:A/I]. Four patients with left inferior frontal damage
were slowest to detect the regular past–stem difference (*hugged/hug*), and this effect
did not correlate with their general phonological impairment [@tyler2002phonology]
[Marr:A]. A lesion study found partial persistence: six of twelve stroke patients showed
a regular disadvantage with unmatched items, three with closely matched ones
[@meteyard2013lesions] [Marr:I].

**Challenges from inside the rule camp.** Longworth and colleagues found no consistent
association between striatal dysfunction and a selective regular-past deficit
[@longworth2005basal] [Marr:I], which weakens the procedural-memory mapping without
touching the algorithmic claim. Albright and Hayes found that ratings of novel regular
pasts, not only irregulars, depend on the stem's phonological shape; a model with
multiple stochastic rules and no analogical route fit best [@albright2003rules] [Marr:A].
Embick and Marantz argue that every past tense is built by the grammar as Verb plus
[past], irregulars additionally consulting stored lists of stems; they reject storage of
irregulars as unanalysed wholes [@embick2005cognitive] [Marr:A]. Yang's Tolerance
Principle fixes each rule's productivity by the number of exceptions it tolerates
[@yang2016price] [Marr:A]. The two kinds of challenge differ in target: the most direct
empirical challenge to the neuropsychological evidence came from single-mechanism
researchers and met partial replies, whereas the challenges from inside the rule camp
target the associative half and the neural mapping (gap note 18 corrects an earlier note
on this point).

**The developmental and genetic arguments.** The 1990s case for a grammar module ran from
a selective behavioural dissociation [Marr:A] to a genetically specified module
[Marr:I]. It fails at the first step, because the dissociations proved not to be
selective. The KE family's inherited disorder includes a striking articulatory impairment
and broad intellectual, linguistic and orofacial deficits, and "provides no support for
the existence of 'grammar genes'" [@varghakhadem1995praxic] [Marr:A]. In Williams
syndrome the reported regular–irregular split failed to replicate once verbal mental age
was controlled [@thomas2001past], and syntax and morphology are no better than nonverbal
ability predicts [@brock2007language] [Marr:A]; what survives is knowledge of scope,
c-command and De Morgan's laws [@musolino2010uncovering] [Marr:C/A]. The rule camp's
residual developmental case is narrower: van der Lely argues that specific language
impairment is heterogeneous and that at least one subgroup has an impairment specific to
grammar [@vanderlely2005domain] [Marr:A], but no independent large replication of the
subgroup criteria was located, and the case is not a clean double dissociation.
Pinker and Jackendoff cited selection on *FOXP2* against the recursion-only view of the
language faculty [@pinker2005faculty; @enard2002molecular], but Neanderthals carry both
derived changes [@krause2007derived] and a reanalysis of global genomes found no evidence
of recent selection [@atkinson2018evidence] [Marr:I]. The genetic argument no longer
discriminates between piecemeal adaptation and the recursion-only view (Chapter 02).

**Open problem.** In aphasic patients selected without regard to their inflectional
profile, does a regular deficit survive phonological matching, and in what proportion? A
preregistered multi-site study with shared items would settle the conflict between the
matched-item studies. Internally, do similarity effects on regulars come from multiple
stochastic rules or from an associative component?

## 5. Marcus: the algebraic mind

**Thesis.** Marcus specifies the machinery of symbol manipulation at the algorithmic
level and defends it chiefly by an in-principle argument about generalisation outside the
training space. The developmental evidence he offered has a mixed replication record,
including a failed close replication, but the architectural argument does not depend on
it.

*The Algebraic Mind* defends three hypotheses [@marcus2001algebraic] [Marr:A]. First, the
mind represents abstract relationships between variables and applies operations over
variables uniformly to all instances of a type, including novel ones. Second, it has a
mechanism for structured, hierarchical representation that keeps role and filler
distinct. Third, it distinguishes representations of individuals from representations of
kinds, so that a particular entity can be tracked independently of its category. Marcus
allows that the machinery may be implemented in neural networks, proposing registers that
store variable–instance bindings inside or between cells, and declines Pinker and Prince's
distinction between eliminative and implementational connectionism
[@marcus2001algebraic], although the earlier paper's title names its target as
"eliminative connectionism", networks that dispense with variables
[@marcus1998rethinking].

The central argument distinguishes generalisation *inside* the training space from
generalisation *outside* it. Humans extend universally quantified one-to-one mappings,
such as identity, to items with features never seen in training. Multilayer networks
trained by back-propagation do not, because the weights feeding an output unit whose
feature was never active in training are never adjusted; in Marcus's simulations they
failed to extend identity to novel items [@marcus1998rethinking; @marcus2001algebraic]
[Marr:A]. The argument concerns networks without operations over variables, not any
network that implements them; SCAN later extended it (Section 3).

The developmental support was the rule-learning study. Seven-month-olds familiarised with
ABA or ABB syllable strings looked longer at test strings of new syllables that followed
the other pattern; Marcus and colleagues argued that the novel test syllables exclude
counting, transitional-probability and simple-network accounts [@marcus1999rule]
[Marr:A]. *Replication record.* A meta-analysis of 20 reports (1,318 infants, 63
experiments) found a small-to-medium overall effect (g = 0.25), with p-curve evidence of
evidential value, which the authors read as statistically robust evidence that infants
can learn abstract repetition rules. Learning was most likely from meaningful stimuli
such as speech, and the authors call the findings "messy, and occasionally contradictory"
[@rabagliati2019profile]. A close four-laboratory replication with the original stimuli,
run as a registered report (N = 96), found no difference in looking time between
consistent and inconsistent test patterns [@geambasu2023robustness]. No published
response from Marcus was located (Chapter 05). The case is two-layered: the
architectural argument does not depend on the infant result, so the failed replication
weakens a developmental claim, not the architectural one. Marcus has since applied the same criteria to argue for hybrid neurosymbolic
artificial systems in a non-peer-reviewed preprint [@marcus2020next] (Chapter 11).

**Open problem.** Does the rule-learning effect exist with meaningful stimuli under
preregistered, multi-laboratory conditions? Independently, does any learned system
extend an identity mapping to novel feature values as a consequence of its architecture?

## 6. Gallistel and King: from the nature of computation to the memory of the brain

**Thesis.** Gallistel and King argue top-down, from computation theory to a constraint on
neural hardware. This is the tradition's most explicit computational-to-implementational
inference. The critics reviewed here mostly leave its computational premise untouched;
its implementational conclusion, digital, addressable and probably molecular storage, is
contested.

*The Organization of Learning* had recast animal learning as the computation and storage
of quantities such as positions, durations and numbers [@gallistel1990organization]
[Marr:C/A] (Chapter 03). Gallistel and King then argue in five steps
[@gallistel2009memory]. (a) A representation is a functioning homomorphism, and symbols
are physical carriers of information in Shannon's sense. (b) Because the space of
possible inputs is open-ended, computation needs compact procedures that operate on
symbols, not look-up tables, which suffer combinatorial explosion. (c) Carrying
information forward in time for later, unanticipated computation requires an addressable
read/write memory, like a Turing machine's tape. (d) Architectures that store
information only in connection weights or reverberating activity lack such a memory and
function as finite-state machines. (e) Neuroscience must therefore look for a read/write
mechanism. [Marr:C→I] The linking inference is explicit: an architectural requirement
derived from the computation is imposed on the hardware.

Scrub jays recover caches according to what was cached,
where and when, avoiding perishable food after long delays [@clayton1998episodic]
[Marr:A], which Gallistel and King read as bound records written and later read.
Gallistel and Matzel conclude that the properties of long-term potentiation do not
explain the fundamental properties of associative learning [@gallistel2013neuroscience]
[Marr:I]. Gallistel's "coding question" asks how quantities are carried by spikes and
written into engrams; he argues that rate codes are energetically inefficient and that a
coding hypothesis is much easier to formulate if the engram is cell-intrinsic
[@gallistel2017coding] [Marr:I]. The empirical anchor is a study of ferret cerebellar
Purkinje cells which, trained by direct parallel-fibre stimulation with interneurons
blocked, learned an adaptively timed response without temporally patterned input
[@johansson2014memory] [Marr:I]. His sketch of a number code in polynucleotides rather
than plastic synapses is a feasibility conjecture, not a demonstration
[@gallistel2018finding; @gallistel2021physical].

**Challenges.** Dayan's review was critical of the book's architectural argument
[@dayan2009neurocomputational]; its detailed objections could not be checked against the
text and are not relied on here. Piccinini and Bahar's *sui generis* view of neural
computation blocks direct inference from digital Turing architecture to neural mechanism
[@piccinini2013neural] [Marr:I]. A recent preprint by Piccinini argues that the evidence
supports only a non-classical LoT encoded non-digitally [@piccinini2025neural]. Engram
research offers a rival reading of the key data. In mice under
protein-synthesis-inhibitor amnesia, engram cells lacked synaptic strengthening, yet
optogenetic activation still retrieved the memory; retrieval correlated with retained
engram-specific connectivity, and the authors propose that this connectivity "may be
crucial for memory information storage" while strengthened synapses contribute to
retrieval [@ryan2015engram] [Marr:I]. Josselyn and Tonegawa's review says such findings
"are beginning to define an engram as the basic unit of memory" [@josselyn2020memory].
Langille and Gallistel set out the contest between memory as reinstated activity and
memory in intracellular structures [@langille2020locating].

**Responses and convergence.** For Gallistel's position the amnesia result cuts both
ways: it supports his negative premise, that synaptic strength is not the store, but Ryan
and colleagues locate the retained information in connectivity rather than inside cells.
A second answer from the symbolic camp is that the needed ingredients already exist in
neural circuits. Kazanina and Poeppel point to single cell types in the rodent
hippocampal navigation system (border, object and head-direction cells) as candidate
primitives and binding operations for a neural LoT [@kazanina2023neural] [Marr:A/I], and
Frankland and Greene review "distinct, but complementary" map-like and sentence-like
neural representations [@frankland2020concepts]. The critics reviewed here contest the
inference to *digital, addressable, molecular* storage, not the premise that cognition
needs unbounded, unanticipated access to stored quantities (Chapter 08).

**Open problem.** Is a learned quantity, such as an interval, stored cell-intrinsically
in a readable code? A write–read experiment that alters a putative intracellular
substrate and measures the quantity read back in behaviour would settle it.

## 7. Core knowledge, concept nativism and bootstrapping

**Thesis.** The developmental wing of the tradition adds a claim about origins: cognition
starts from a few innate, domain-specific core systems with characteristic limits.
Whether new primitives can be learned from them divides Fodor from Carey, and the
dispute is stalled on a definition rather than on data. This section is brief; Chapters
05 and 07 develop the evidence.

Spelke and Kinzler propose four core systems, for objects, actions, number and space, with
a possible fifth for social partners. Each is domain-specific and task-specific, shared
with other animals, present in infancy, persistent into adulthood, and marked by
characteristic limits [@spelke2007core] [Marr:C/A]. Spelke's monograph lists six domains and
holds that uniquely human knowledge arises by *composing* the outputs of separate core
systems [@spelke2022babies]. Carey distinguishes
core cognition, innate input analysers whose representations have conceptual content and,
she conjectures, an iconic format, from explicit conceptual systems. She argues that
genuinely new primitives, such as the integer concept, are built by Quinian bootstrapping:
placeholder symbols such as the memorised count list acquire meaning from their
interrelations and then by analogy and induction [@carey2009origin] [Marr:A].

Fodor's argument runs the other way. If concept learning is hypothesis formation and
confirmation, the hypothesis must already be expressible, so no learning process can
increase expressive power; *LOT 2* extends this to complex concepts and makes acquisition
a non-cognitive biological process [@fodor1975language; @fodor1998concepts; @fodor2008lot]
[Marr:C]. Rips and colleagues argue that bootstrapping's inductive step cannot pick out the
natural numbers over deviant sequences [@rips2006giving] [Marr:C]. Margolis and Laurence
reply that, given a suitable initial representational system, the induction can yield
larger integer concepts without further principles [@margolis2008learn]. Rey presses the
circularity objection but ends ecumenically: learning can raise the child's psychological,
though not semantic, expressive power [@rey2014innate]. Carey replies that new primitives
in a LoT can be learned [@carey2014learning], and Beck interprets bootstrapping so that
computational constraints endow initially empty symbols with new conceptual roles and
contents [@beck2017bootstrapping] [Marr:A]. Weiskopf and Shea offer further replies that
change what counts as learning [@weiskopf2008origins; @shea2011acquiring]. The objections
are pitched at the computational level (what a hypothesis space can contain), Carey's
evidence at the algorithmic level (which representations children use, in what order),
so developmental data cannot settle the issue until both sides share a formal definition
of expressive power, which neither has supplied (Chapter 13).

**Open problem.** Can bootstrapping be stated as an algorithm whose output language
provably has greater expressive power than its input, under a definition that both
nativists and bootstrapping theorists accept?

## 8. Dehaene and colleagues: symbols and mental programs

**Thesis.** Dehaene's group proposes that humans have *many* recursive languages of
thought, each of which discretises a domain with a few primitives and composes them into
programs. The strongest evidence is algorithmic: minimum description length (MDL) in a
specified language predicts error, reaction-time and neural decoding profiles. The claim
that these languages are uniquely human is much weaker, and comparative work since 2021
has turned it from a categorical claim into a graded one.

Dehaene and colleagues present this as a *hypothesis* about human singularity: the
languages, akin to programming languages, compress structures in mathematics, music and
shape into "mental programs" that encode nested repetitions with variations, and rely on
circuits distinct from classical language areas [@dehaene2022symbols] [Marr:C/A]. MDL
here is an information-theoretic measure of a representation. By the standard of Section 2 (pitfall 2), a fit of
description length to behaviour fixes only an inductive bias; the algorithmic claim rests
on fits that discriminate between candidate languages and on process signatures such as
error and anticipation profiles and decodable codes for the language's primitives.

Adults, preschoolers and Munduruku adults, who have a restricted geometric lexicon and little schooling, predicted the next
location in octagon sequences using primitives of symmetry and rotation combined
hierarchically, with errors tracking the shortest expression in the proposed language
[@amalric2017language] [Marr:A]. Description length in a language of nested repetitions
predicted subjective complexity and violation detection for auditory and visual binary
sequences in five experiments [@planton2021theory] [Marr:A]. In magnetoencephalography,
lower-MDL spatial sequences produced fewer errors and more anticipation, and codes
specific to the language's primitives were decodable [@alroumi2021mental] [Marr:A/I]; the
linking inference is that decodable primitive codes realise the language's primitives.
In a Logo-like shape language the simplest programs generate the fundamental geometric
shapes of human cultures, and two experiments confirmed its description-length
predictions, with complexity adding across repetition, concatenation and embedding
[@sablemeyer2022language] [Marr:A] (representational result only). Advanced mathematical
reflection in professional mathematicians recruited regions separate from the language
network [@amalric2016origins] [Marr:I], and the group now argues that exact number may
originate in a language of thought shared by geometry and arithmetic
[@dehaene2025origins] [Marr:C/A].

**The uniqueness claim and its qualification.** In an intruder task among quadrilaterals,
a geometric regularity effect appeared in every human group regardless of age, education
and culture but not in baboons; ventral-visual-pathway network models predicted baboon
performance and a symbolic model was needed for humans [@sablemeyer2021sensitivity]
[Marr:A]. Gap note 17 qualifies its reading as a signature of human singularity. On
slow-paced trials of a delayed
match-to-sample task, baboons showed "a small contribution of the LoT representations ...
though weaker than in humans" [@sablemeyer2026comparing] [Marr:A]. In a match-to-sample
task, four rhesus macaques and four olive baboons showed reliable symbolic feature
weights; with rotated shapes these roughly tripled and exceeded those of preschoolers
tested with unrotated shapes, and they correlated with a rotation-invariant visual model.
The authors conclude for graded continuity, suggesting that apparent symbolic representation "may largely emerge" from
rotation-invariant encoding [@li2026continuity] [Marr:A]. Large vision networks predict
human performance on two shape tasks better than the symbolic model, though they fall
short on geometric drawings [@pajot2026neural] [Marr:A]; in imaging, late dorsal parietal
and prefrontal signals were captured by discrete geometric features or by bigger vision
networks [@sablemeyer2026geometric] [Marr:A/I], the linking inference being that a model
whose features capture a region's signals describes the code that region carries. If large
networks can fit human data, a network fit cannot by itself mark a non-symbolic code in
baboons, which weakens the diagnostic the original contrast relied on. A reported
regularity effect in two crows [@schmidbauer2025crows] is contested by a preprint
re-analysis, by the group whose uniqueness claim the crow study challenged, which favours
a perceptual model [@sablemeyer2025response]; no reply from the crow authors was
located.

Diagnostics that do not rest on model comparison therefore carry more weight, and two
such results still favour a structural reading of the human effect. Congenitally blind
adults show it in touch, which a visual model cannot explain (a symbolic model also
outperformed a visual network on their data) [@adriano2025sensitivity]; and baboons
trained to categorise perpendicularity and parallelism did not thereby acquire it (a
preprint) [@dighierobrecht2026testing] [Marr:A]. In sequence production, macaques learned to produce mirror-symmetric spatial sequences only after 10,000
to 25,000 trials, whereas preschoolers learned faster by chunking, so "human uniqueness
may lie in the speed and learning strategy" [@jiang2018production] [Marr:A]; monkeys
generalised centre-embedded sequences only with additional exposure
[@ferrigno2020recursive] (Chapter 06).

The upshot divides the hypothesis. Its *format* component, that human representations
of geometry and sequence are compressed programs in a recursive language, survives and is
supported by MDL fits, additive composition and amodality, although large vision networks
now rival the symbolic model on some human shape data. Its *uniqueness* component is
best stated as a difference in degree, spontaneity and use of time, with the categorical
version retired pending better non-human tests.

**Open problem.** Is the human advantage in recursive mental programs categorical or a
matter of acquisition rate? Matched training curves for humans and several primate
species on MDL-graded tasks, with spontaneous transfer as the criterion, would decide it.
Whether a recursive primitive learned in geometry transfers to tone sequences, at the
level of description length, would test the "many languages" claim.

## 9. The LoT revival: Quilty-Dunn, Porot and Mandelbaum

**Thesis.** The current defence of the LoT replaces the classical argument from
systematicity with an abductive argument from a cluster of six properties found across
perception, development, comparative cognition and reasoning. This makes the hypothesis
more empirically tractable and more pluralist. It also exposes it to the objection that
the cluster does not discriminate LoT formats from their rivals.

Quilty-Dunn, Porot and Mandelbaum define six core properties [@quiltydunn2023best]
[Marr:A]:

1. *discrete constituents*: separable constituents for individuals and features, so that
   deleting SQUARE from "that is a pink square object" leaves the other constituents
   intact, whereas an icon encodes colour and shape holistically;
2. *role–filler independence*: roles are typed independently of their fillers, and
   fillers keep their identity across roles;
3. *predicate–argument structure*: truth-evaluable predication instantiated in the
   vehicle itself;
4. *logical operators*: discrete constituents for NOT, AND, OR and IF that support
   operations sensitive to logical form;
5. *inferential promiscuity*: automatic inference by rules built into the architecture,
   independent of natural language (the term comes from Stich [@stich1978beliefs]);
6. *abstract conceptual content*: symbols for categories that carry no particular sensory
   detail.

Their method departs from Fodor's in three ways. No single property is necessary: the
LoT is a homeostatic property cluster, and co-occurrence of independently probed
properties is the evidence. Systematicity and productivity are set aside as the main
argument, granting that maps can be compositional [@camp2007thinking]. And several LoTs,
some non-recursive, are allowed alongside icons, analog magnitudes and maps. The LoT is "the best game in town", not the only one
[@quiltydunn2023best] [Marr:A].

*Evidence by domain.* In perception, object files show independent loss of features in
visual working memory, feature-swap errors and persistence through feature change; the
object-specific preview benefit transfers from a picture to the corresponding word but
not to an associate [@quiltydunn2023best; @kahneman1992reviewing; @green2021object]
[Marr:A]. Observers searching two-person scenes for a target actor were slower when the
actor's event role switched between trials, although role was irrelevant to the task, so
agent and patient roles are extracted rapidly and spontaneously from vision
[@hafri2018encoding] [Marr:A]. In infancy, 12- and 19-month-olds looked longer at outcomes
that violated a disjunctive-syllogism inference, with adult-like oculomotor signatures
[@cesanaarlotti2018precursors] [Marr:A]. Baboons have been reported to reason by
disjunctive syllogism in a food-choice task, although only four of nine trained animals
reached testing and one condition was not above chance [@ferrigno2021reasoning]
[Marr:A]. Implicit biases respond to logical interventions and argument, which Mandelbaum
takes to show propositionally structured beliefs [@mandelbaum2016attitude] [Marr:A].
Concept-learning curves are best fit by representational languages with the full Boolean
connectives plus first-order but not second-order quantification
[@piantadosi2016logical] [Marr:C]. Only this representational result is used, and by the
standard of Section 2 it fixes an inductive bias rather than an algorithm; the revival's
authors concede that such models need independent behavioural evidence of algorithmic
reality. They argue that deep image classifiers lack object individuation, global shape
and inter-object relations, making "no claims about in-principle limitations"
[@quiltydunn2023best].

**Challenges.** Table 2 summarises the main objections among the thirty commentaries.

**Table 2.** Principal commentary objections to the LoT revival and the replies.

| Objection | Commentators | Reply or status |
|---|---|---|
| The evidence fits other formats too; the hypothesis may be unfalsifiable; it engages straw opponents | Attah and Machery; Pereplyotchik; Madva [@attah2023evidence; @pereplyotchik2023evidence; @madva2023stop] | LoT recast as a working hypothesis with stated empirical questions [@quiltydunn2023language] |
| The LoT is at best a sometimes-useful abstraction over processes that fall short of it | Roskies and Allen [@roskies2023language] | Open |
| Perception is iconic; object-file evidence concerns perceptual working memory, which holds iconic remnants "in a discursive envelope" | Block [@block2023perception] | Object-file properties are hard for holistic icons to explain; vision is compositional [@green2021object; @hafri2023compositionality] |
| No good evidence of non-linguistic logical inference; infant LoT incomplete; sortal kinds may depend on word learning | Carey; Hochmann; Xu; Kaufmann and Newen [@carey2023nonlinguistic; @hochmann2023incomplete; @xu2023core; @kaufmann2023animal] | Disjunctive syllogism kept as a working hypothesis; unresolved |
| Discrete constituents and logical operators fit human cognition poorly | Lupyan [@lupyan2023language] | Open |
| Inferring a LoT from model fit crosses levels of analysis | Griffiths, Kumar and McCoy [@griffiths2023hazards] | Anticipated in the target article, which concedes (its note 5) that such models need independent behavioural evidence of algorithmic reality [@quiltydunn2023best] |
| Are the properties diagnostic or constitutive? On the answer turns whether deep networks are rivals or implementations | McGrath, Russin, Pavlick and Feiman [@mcgrath2023properties] | Open |
| The case supports a representational, not a computational, LoT | Chalmers [@chalmers2023computational] | Reply not documented here; the target article's evidence concerns structured representation |

The infant evidence is the least secure. In a four-cup task that removes a non-logical
"maybe A, maybe B" strategy, 2.5-year-olds fail and 3-year-olds succeed
[@mody2016emergence] [Marr:A], and Leahy and Carey propose that early success can rest on
minimal representations of possibility that need not have logical structure
[@leahy2020acquisition] [Marr:A]. Supportive commentaries hold that older arguments
remain potent against deflationary views [@antony2023never] and that, assuming language
structures thought, linguistic structure can generate hypotheses about distinctively
human traits [@dupre2023linguistic]. The authors' reply recasts the LoT as a working
hypothesis [@quiltydunn2023language], and Mandelbaum and twelve co-authors call for a
typology of LoTs that differ across systems, developmental stages and species
[@mandelbaum2022problems] [Marr:A].

On the cluster strategy a single signature is weak alone, and co-occurrence across
independently identified systems carries the weight. Logical operators are the least
secure property in non-linguistic minds (Chapters 04 and 05); object files are the
best-studied case (Chapter 05).

**Open problem.** Do the six properties co-occur more often than chance across
independently defined systems? Coding a fixed set of paradigms on all six and testing for
clustering against a null of independence would answer the abductive argument directly.
A second test addresses Block: probe independent feature loss and feature swaps at
presentation durations and masks that exclude working-memory encoding.

## 10. Modularity, globality and the complexity of central processes

**Thesis.** The founder of the LoT was also the most prominent sceptic about the reach of
classical computation into central cognition. Fodor's globality argument is an internal
problem for the symbolic camp, not an external refutation. Computational-complexity
theory has since made half of it formal: the central problems Fodor had in mind are
intractable in general. Because complexity classes are invariant across reasonable
machine models (by the widely accepted Invariance thesis, which is not a theorem), these
limits bind every architecture, not only classical ones. The live question has become
which parameters keep the problems tractable in practice.

*Fodor's argument.* *The Modularity of Mind* divides the architecture into transducers,
modular input systems and non-modular central systems [@fodor1983modularity] [Marr:A].
Input systems, such as perception and language parsing, are domain-specific, mandatory,
fast and informationally encapsulated. Central belief fixation is "Quinean", because
confirmation depends on the whole belief system, and "isotropic", because anything may be
relevant to anything. *The Mind Doesn't Work That Way* adds the argument proper.
Classical computation is sensitive only to local, syntactic properties of
representations, whereas abductive belief fixation depends on global properties such as
simplicity and conservatism relative to a whole theory. So the CTM covers only the modular
part of the mind. Massive modularity cannot help, because something domain-general must
route inputs to modules [@fodor2000mind] [Marr:C/A].

*Replies inside the camp.* Pinker replied that his CTM does not claim Turing-machine
architecture, that Fodor equates abduction with science rather than common sense, that
biological specialisation differs from encapsulated modules, and that Fodor's dismissal
of evolution is unsound [@pinker2005mind] [Marr:C/A]; Fodor held his ground
[@fodor2005reply]. Ludwig and
Schneider argue that the official globality argument is self-defeating and a
reconstructed version unsound [@ludwig2008fodor]. Samuels argues that the problems of
relevance are not special difficulties for classical computationalism
[@samuels2010classical], and proposes a "library model", a domain-general processor over
innate domain-specific bodies of information [@samuels1998evolutionary] [Marr:A].
Schneider models a computational central system on the global workspace approach
[@schneider2011language]. Carruthers recovers flexibility in a massively modular
architecture through natural-language sentences that integrate module outputs
[@carruthers2006architecture; @carruthers2002cognitive], though Machery argues that this
does not explain how a massively modular mind could show the flexibility of human thought
[@machery2008massive]. Shanahan and Baars propose that specialists competing for global
broadcast solve the relevance problem without serial search [@shanahan2005applying]
[Marr:A].

*The formal results.* The frame problem began as a technical problem in logic-based AI,
how to state the effects of an action without listing its non-effects
[@mccarthy1969philosophical]. Dennett recast it as the problem of how a system determines
what is relevant to update [@dennett1984cognitive; @pylyshyn1987robot], and Fodor called
it "Hamlet's problem", a problem of inductive relevance [@fodor1987modules]. The technical
problem is regarded as largely solved; the epistemological one remains a genuine threat
for classical computationalists [@shanahan2016frame] [Marr:C]. This review located no
complexity proof of the frame problem as such, but specific central problems have been
classified (Table 3).

**Table 3.** Complexity results bearing on Fodor's globality argument. All are
computational-level results [Marr:C].

| Problem | Result | Source |
|---|---|---|
| Abduction: find the most plausible composite hypothesis explaining all data | NP-hard in general; incompatibility and cancellation among hypotheses and the maximum-plausibility requirement are the sources; a restricted class is tractable | [@bylander1991computational] |
| Logic-based abduction over propositional theories | Decision problems complete for the second level of the polynomial hierarchy; prioritisation raises some to the third | [@eiter1995complexity] |
| Tractable abduction | Essentially requires a knowledge-base language unable to express both causal links and conflicts between hypotheses; parameterised maps of which parameters help | [@nordh2008what; @fellows2012parameterized] |
| Belief revision: does a formula follow from a revised base? | Π2P-complete for most operators analysed; Dalal's operator lower; Horn bases and small updates lower most but not all operators | [@eiter1992complexity] |
| Coherence as constraint satisfaction | NP-hard (reduction from MAX-CUT); coherence usable only approximately as a standard of justification | [@thagard1998coherence; @millgram2000coherence] |
| Parameterised coherence | Polynomial with positive constraints only; fixed-parameter tractable in the number of negative constraints and in the target coherence value; not so in the number of positive constraints unless P = NP | [@vanrooij2003tractable] |
| Consistency checking | A truth-table test of 138 independent beliefs could not finish in the history of the universe; rationality must be "minimal" | [@cherniak1984computational; @cherniak1986minimal] |

Further results and theses generalise the point. The tractable-cognition thesis restricts
cognitive capacities to tractable functions, and van Rooij's fixed-parameter version
counts a function as tractable if its super-polynomial cost is confined to parameters
that are small in the inputs a system actually meets [@frixione2001tractable;
@vanrooij2008tractable; @vanrooij2019cognition] [Marr:C]. By the Invariance thesis,
complexity classifications hold up to a polynomial factor across reasonable machine
models, including neural networks, and parallelism is widely believed to give at most a
polynomial speed-up [@frixione2001tractable; @vanrooij2003tractable] [Marr:C]. Haselager
and van Rappard argue that the frame problem arises for network models as well as
classical ones [@haselager1998connectionism] [Marr:A]. The same limit binds the
probabilistic rivals of classical models, whose central computations are also
intractable and not rescued by approximation [@kwisthout2011bayesian]; this is stated
only as a result that limits those rivals.

Massive modularity does not escape either. Samuels argues that tractability gives no
reason to prefer it over a rationalist architecture with a general processor
[@samuels2005complexity]. Rich and colleagues prove that massive modularity, like
adaptive-toolbox proposals, only relocates intractability from cognition to evolution:
finding a tractable modular architecture is itself intractable [@rich2020how] [Marr:C].
Van Rooij and colleagues prove that learning, from data, a bounded program that behaves
in a human-like way non-negligibly better than chance is intractable unless NP ⊆ BPP,
even under idealised conditions and even if the learned program runs in polynomial time;
the limit binds acquisition by learning, not run-time computation
[@vanrooij2024reclaiming] [Marr:C].

*What the formal results do and do not show.* They formalise "globality" for specific
problems: when the acceptability of a belief depends on its fit with a whole set, on the
best overall explanation or on what survives revision, the general problem is NP-hard or
harder. They do not formalise "isotropy", because relevance has no agreed formal
definition. Fodor's argument thus becomes a family of conditional theorems: if belief
fixation computes these functions over unrestricted inputs, it is intractable unless
P = NP. The step from these computational-level theorems to every algorithm is licensed
by the Invariance thesis, so they bind a classical central processor, a global workspace,
a massively modular system and a network alike. The frame problem is not a special
embarrassment for the LoT, and the workspace proposal would still need a tractability
proof for the function it computes.

*Empirical bearings on architecture.* The brain shows both highly selective regions and a
frontoparietal "multiple-demand" network whose voxels respond across arithmetic, working
memory and inhibition [@fedorenko2013broad; @duncan2010multiple] [Marr:I]; in 80 patients
with focal lesions, damage weighted by multiple-demand maps, but not language maps,
predicted loss of fluid intelligence [@woolgar2018fluid] [Marr:I]. Reading these findings
as architecture [Marr:A] assumes that a region's selectivity reflects the function it
computes; by pitfall 3 that needs behavioural decomposition, which the lesion result
partly supplies. The global neuronal workspace, the best-developed candidate for a
domain-general broadcast medium [@dehaene2001towards; @mashour2020conscious], is under
challenge: a preregistered adversarial collaboration confirmed some of its predictions
but found a general absence of ignition at stimulus offset and limited prefrontal
representation of some conscious content [@cogitate2025adversarial]; its proponents
reply that other analyses validate key predictions and that the design could not test
the theory's central claim [@naccache2025gnw] [Marr:I]. The social-contract content effect in the Wason selection
task, the main experimental support for massive modularity, recurs across studies and
cultures [@cosmides1989logic; @sugiyama2002cross]; the inference to a cheater-detection
module is contested [@sperber1995relevance; @carlisle2005questioning] and defended
[@fiddick2000interpretation; @stone2002selective] [Marr:A], the lesion evidence resting
on a single patient. The architecture is mixed: specialised and general systems coexist,
with the origin and number of specialisations open (Chapter 13).

**Open problem.** The remaining half of Fodor's problem is empirical: how many active
incoherence constraints does a naturalistic belief revision involve? If few, fixed-parameter
coherence algorithms make globality tractable in practice. The formal half
asks whether a relevance relation can be defined for which relevance-sensitive belief
revision is provably intractable, or fixed-parameter tractable in a plausible parameter.

## 11. Convergence and divergence

**Thesis.** The strands converge on one algorithmic picture of explicit, central human
thought and diverge on its scope, its plurality and its realisation. The convergence is
substantive: for that domain every strand above endorses discrete constituents,
operations over variables, role–filler binding and hierarchical composition at Marr's
algorithmic level, although the revival allows non-recursive LoTs elsewhere and Carey
gives core cognition an iconic format. The divergences are equally substantive and are
internal to the camp (Table 4).

**Table 4.** Where the classical strands diverge, with the chapter that develops each
debate.

| Question | Position A | Position B | Current status |
|---|---|---|---|
| One LoT or many? | A single amodal Mentalese [@fodor1975language; @fodor2008lot] | Many domain LoTs or a typology [@dehaene2022symbols; @mandelbaum2022problems]; maps as a distinct systematic format [@camp2007thinking] | Open research programme; "many" is ambiguous between many vocabularies over one syntax and genuinely different syntaxes (Chapter 13) |
| Does classical computation reach central cognition? | No: central processes are global [@fodor2000mind] | Yes, with qualifications [@pinker2005mind; @ludwig2008fodor; @samuels2010classical] | General problems intractable for every architecture; parameterisation open (Section 10) |
| What stores a symbol? | Molecular, addressable read/write memory [@gallistel2009memory; @gallistel2017coding] | Engram connectivity or neural-circuit codes [@ryan2015engram; @kazanina2023neural] | Unresolved; no molecular code for a learned quantity demonstrated (Chapter 08) |
| How much association? | None: learning recast as computation [@gallistel2013neuroscience]; more rules, or grammar plus stem lists, in place of an associative lexicon [@albright2003rules; @embick2005cognitive] | An associative memory for irregulars beside a default rule [@pinker1999words]; rules combined with learned statistics [@marcus2001algebraic] | Unresolved (Section 4) |
| Analog or discrete formats? | Magnitudes as symbols for reals [@gallistel2000nonverbal] | Analog, iconic or rational-number content [@carey2009origin; @clarke2021number]; perception wholly iconic [@block2023border] | Pluralism widely accepted; the border is disputed [@quiltydunn2020perceptual; @fodor2007revenge] (Chapter 13) |
| Language and thought | A LoT prior to language [@fodor1975language; @gallistel2011prelinguistic] | Language as instrument of thought [@berwick2016why; @watumull2024language]; language as combinatorial glue [@spelke2003makes; @carruthers2002cognitive] | Adult dissociations favour a LoT independent of the language network, with qualifications (below; Chapter 07) |
| Networks: rival or implementation? | Implementation at best [@fodor1988connectionism; @fodor1990connectionism] | Integrated levels [@smolensky1988proper; @smolensky2022neurocompositional] | Turns on whether constituents are causally tokened (Chapter 12) |

The language–thought row needs qualification. Agrammatic patients solved recursive
bracket equations [@varley2005agrammatic] [Marr:A]; global aphasics retain arithmetic,
logic, theory of mind, music and navigation, with little or no engagement of the language
network during non-linguistic tasks [@fedorenko2016language] [Marr:A/I]; logical
inference alone recruited frontal "core" regions, though logical and linguistic inference
shared frontoparietal support areas [@monti2009boundaries]; and the language network is
not engaged during formal logical reasoning [@kean2026evidence] [Marr:I]. The
verbal-shadowing result for language as glue [@hermervazquez1999sources] appeared with
incidental learning but not explicit instructions, and not in a larger room
[@ratliff2008language; @hupbach2007spatial]; people with severe aphasia integrated
geometric and landmark cues normally [@bek2010language] [Marr:A]. Verbal interference with
adult false-belief reasoning was matched by a non-verbal load of equal working-memory
demand [@dungan2012matched], and in a non-verbal cartoon paradigm verbal shadowing had no
specific effect on belief attribution [@forgeotdarc2011belief] [Marr:A]. Gap note 15
corrects an earlier note that called this evidence "robust" and said it had moved "most
of the camp" toward the LoT-first view; no survey supports a claim about the camp. The
evidence is replicated across methods and laboratories for
arithmetic, deduction and belief attribution, but most lesion series are small, all
concern adults who had language before injury, and there is lesion counter-evidence for
relational reasoning and single-dimension categorisation
[@baldo2010relational; @lupyan2013linking]. The LoT-first reply is that fluid-intelligence
loss tracks multiple-demand rather than language damage [@woolgar2018fluid], that the
relational-reasoning deficits fit a role for inner speech in maintaining task goals
rather than thought formatted in natural language [@jackendoff1996language], and that the
categorisation effect concerns selecting a dimension, which a label can cue. The lesion
overlap between left temporal language cortex and relational reasoning remains
unexplained. The inference from network non-overlap [Marr:I] to format [Marr:A] is valid
only for the conclusion that thought does not use the language network's computations,
not that it lacks language-like constituent structure. The Chomskyan reply adds that
dissociation studies test performance, not competence [@watumull2024language].

**Open problem.** Does the association between left temporal lesions and
relational-reasoning deficits survive when task goals are cued non-verbally throughout?
If it does, the inner-speech reply fails; if not, the adult dissociation evidence stands
without this exception.

## Summary

- [Marr:A] The classical strands converge on one algorithmic-level picture of explicit,
  central human thought (discrete constituents, structure-sensitive processes,
  operations over variables, role–filler binding, hierarchical composition), argued from
  different premises: formal analysis, systematicity, default generalisation, the
  training space, memory architecture, compression and property clustering.
- [Marr:A] On Fodor and McLaughlin's nomological-necessity criterion the systematicity
  challenge is unmet: claims of learned systematicity depend on training regimes, and the
  one peer-reviewed re-test of the leading claim found failures slightly out of
  distribution. The challengers contest the criterion, and whether human systematicity is
  graded is open.
- [Marr:A/I] The default rule over a variable at the core of the words-and-rules account
  has survived better than its associative half (contested inside the rule camp), its
  mapping to procedural memory, and the developmental and genetic case for a grammar
  module; the dissociation evidence is contested by single-mechanism researchers, with
  partial replies.
- [Marr:A] Marcus's argument from generalisation outside the training space does not
  depend on the infant rule-learning effect, which has a small meta-analytic effect but
  failed a close multi-laboratory replication.
- [Marr:C→I] Gallistel and King's premise, that cognition needs unbounded access to
  stored quantities, is largely untouched by the critics reviewed here; their conclusion
  of digital, addressable, molecular storage is undemonstrated and contested.
- [Marr:C] Concept nativism versus bootstrapping is stalled on a definition: neither side
  has supplied a shared formal notion of expressive power.
- [Marr:A] Dehaene's mental-program hypothesis is supported as a claim about the format
  of human representations (description-length fits, additive composition, amodality),
  though large vision networks rival it on some shape data; as a claim of human
  uniqueness it is graded, not categorical.
- [Marr:A] The LoT revival stands or falls on whether its six properties cluster across
  independently identified systems; logical operators are its least secure property in
  non-linguistic minds.
- [Marr:C] Complexity theory formalises the globality half of Fodor's problem for
  abduction, coherence and belief revision, not the isotropy half. The limits bind every
  architecture, so the question is which parameters keep central processes tractable.
- [Marr:A/I] Adult dissociations show that arithmetic, deduction and belief attribution
  do not use the language network's computations, not that thought lacks language-like
  constituent structure; lesion counter-evidence on relational reasoning is unexplained.
- [Marr:C/A/I] Several of the tradition's weakest inferences cross levels without a
  stated link: from a computational premise to molecular memory (Section 6), from
  behavioural dissociations to a genetic grammar module (Section 4), from model fits to
  algorithms (Sections 2, 8, 9) and from network non-overlap to format (Section 11).

## Open questions

- Can any trained network be shown, by proof or ablation, to generalise strongly across
  arbitrary changes of its training distribution?
- In a network that generalises systematically, does intervention on a putative role or
  filler subspace selectively abolish generalisation to novel role–filler combinations?
- Does cross-role decoding of the same filler in agent and patient positions, extending
  the Frankland and Greene paradigm, show a code that preserves filler identity?
- In aphasic patients selected without regard to their inflectional profile, does a
  regular-past deficit survive phonological matching, and does it extend to regular
  plural and third-person *-s*?
- Does the infant rule-learning effect replicate with meaningful stimuli in a
  preregistered multi-laboratory study?
- Can a learned interval be read out from a cell-intrinsic store, independently of
  synaptic connectivity, in a write–read experiment?
- Do the six LoT properties co-occur across independently defined systems more often
  than a null of independence predicts?
- Under matched training on description-length-graded tasks, with spontaneous transfer as
  the criterion, is the human advantage over other primates categorical or a difference in
  acquisition rate?
- How many active incoherence constraints does naturalistic belief revision involve, and
  are they few enough for fixed-parameter coherence algorithms?
- Can a formal relevance relation be defined for which relevance-sensitive belief
  revision is provably intractable, or fixed-parameter tractable in a plausible parameter?
- Can bootstrapping be specified as an algorithm whose output provably exceeds its input
  in expressive power, under a definition both sides accept?
- Does the lesion association between left temporal language cortex and relational
  reasoning survive when task goals are cued non-verbally?

REVIEWLOG_PLACEHOLDER
