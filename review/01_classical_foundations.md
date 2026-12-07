---
title: "Classical foundations: the computational theory of mind, the Language of Thought, the algebraic mind and the computational brain"
chapter: "01"
status: reviewed
date: 2026-12-07
sources: ["01", "13", "18", "05", "08", "15", "17", "20", "21"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Classical foundations: the computational theory of mind, the Language of Thought, the algebraic mind and the computational brain

This chapter reconstructs the classical symbolic tradition and asks how far its strands
form one theory. Its thesis is that they converge on one *algorithmic-level* picture of
explicit, central human thought but rest on distinct arguments pitched at different
levels of analysis. The picture has five parts: discrete tokens of finitely many types;
processes sensitive to the tokens' form; operations over variables that apply to any
instance of a type; roles bound to fillers without loss of identity; and complex
representations built hierarchically from parts. It is not claimed for every system: the
Language of Thought revival allows non-recursive languages of thought, and Carey gives
core cognition an iconic format (Sections 7 and 9). The strands diverge on seven
questions (Table 4), most sharply on how many languages of thought there are, whether
classical computation reaches central cognition, what physically stores a symbol and how
much associative machinery a symbolic mind contains (Chapter 13).

The chapter uses Marr's levels throughout [@marr1982vision]. A *computational-level*
claim [Marr:C] says what function is computed and why; an *algorithmic-level* claim
[Marr:A] says which representations and procedures compute it; an
*implementational-level* claim [Marr:I] says how these are physically realised. Most of
the tradition's central claims are algorithmic, and several of its weakest inferences
cross levels without stating a linking hypothesis (Table 1 maps the strands).

**Table 1.** The lineage and the level at which each strand argues.

| Strand | Core thesis | Main level | Principal argument or evidence | Chapters |
|---|---|---|---|---|
| Turing; Newell and Simon | Effective computation and general intelligence are rule-governed manipulation of physical tokens | C/A | Formal analysis; the physical symbol system hypothesis | 00 |
| Fodor; Fodor and Pylyshyn | Thought has combinatorial syntax and semantics, and processes are sensitive to it | A | Productivity, systematicity, inferential coherence; the argument from computation | 09, 12, 13 |
| Pinker | Evolved computational organs; regular inflection is a rule over a variable | C/A | Default generalisation; dissociations in inflection | 02, 13 |
| Marcus | Operations over variables, structured representations, individuals vs kinds | A | Generalisation outside the training space | 05, 09 |
| Gallistel and King | Computation over open-ended inputs requires addressable read/write memory | C→I | The nature of computation; animal timing and caching | 03, 08 |
| Spelke; Carey | Core systems with characteristic limits; discontinuity by bootstrapping | C/A | Infant and comparative paradigms | 05, 07 |
| Dehaene and colleagues | Many recursive languages of thought compress domains into mental programs | A | Description length predicts behaviour and brain activity | 06, 07 |
| Quilty-Dunn, Porot and Mandelbaum | LoT formats are a cluster of six co-occurring properties | A | Abduction across perception, infancy, animals and reasoning | 04, 05, 13 |

## 1. The lineage: from effective computation to the physical symbol system

**Thesis.** The classical notion of a symbol conjoins four separable ideas: discrete
tokens from a finite inventory; processes defined over the tokens' form rather than
their content; physical patterns that designate and compose; and multiple realisability,
which licenses describing the algorithm apart from its hardware. The computational
theory of mind (CTM) and the Language of Thought (LoT) hypothesis are distinct theses
built from these ideas, and evidence must be assigned to the component it bears on.

Turing defined effective computation as the behaviour of a machine with finitely many
internal states that reads, writes and erases tokens from a finite alphabet on an
unbounded tape, modelled on a clerk computing with paper, and showed that a universal
machine can simulate any other from its description [@turing1937computable] [Marr:C/A].
Its read/write tape became Gallistel and King's architectural requirement (Section 6).
McCulloch and Pitts showed that nets of idealised all-or-none neurons compute the
functions of propositional logic [@mcculloch1943logical] [Marr:A/I]; the linking
inference, that the logical function is the algorithmic description of the idealised
net, is the root of the "implementational" reading of neural networks.

Chomsky's review of Skinner argued that stimulus–response association cannot explain how
speakers produce and understand novel sentences governed by abstract structure
[@chomsky1959review] [Marr:C]. This pattern, a competence that outruns any associative
history, is the template Fodor and Pylyshyn, Pinker and Marcus later reuse (Chapter 02).
Newell, Shaw and Simon began treating programs as psychological hypotheses
[@newell1958elements] [Marr:A]. Newell and Simon then stated the physical symbol system
hypothesis, "A physical symbol system has the necessary and sufficient means for general
intelligent action": symbols are physical patterns that occur as components of
expressions, and processes create, modify, copy and destroy expressions
[@newell1976computer] [Marr:C/A]. Newell defined designation (X designates Y relative to
a process P if, when P takes X as input, its behaviour depends on Y) and identified
symbol systems with universal machines [@newell1980physical] [Marr:A].

Two philosophical theses made this programme a psychology. Fodor's "special sciences"
argument holds that psychological kinds are multiply realisable, so psychological laws
need not map onto physical kinds [@fodor1974special] [Marr:A/I]. The linking claim is
negative: implementational facts do not individuate algorithmic kinds, which is the
warrant for "substrate independence". Fodor's *formality condition* holds that mental
processes have access only to the formal, non-semantic properties of representations;
content is causally relevant only because syntax is arranged to mirror semantic
relations [@fodor1980methodological] [Marr:A]. This is the sense in which a symbol's
causal role "depends on its form".

**Challenge.** CTM (cognition as Turing-style computation over mental symbols) and the
LoT (mental representations with compositional syntax and semantics) are logically
distinct [@rescorla2015computational; @rescorla2019language]. Chalmers accepts a
*representational* LoT, which posits structured representations, and rejects a
*computational* LoT, which adds classical, formality-condition computation over them
[@chalmers2023computational] [Marr:A]. The bundle can therefore come apart: a system
could have structured representations without classical computation, or compute over
discrete tokens without full role–filler independence.

**Open problem.** Do structured representations without structure-sensitive processes
suffice for systematic generalisation? A network whose representations decode into
constituents, but whose behaviour does not change when those constituents are
intervened on, is the test case (Section 3; Chapter 12).

## 2. Levels of analysis and the discipline of crossing them

**Thesis.** Marr's three levels are the right tagging scheme, and Pylyshyn's functional
architecture and strong equivalence supply the criteria for algorithmic-level claims.
Most of the tradition's disputes concern which level a piece of evidence reaches. Three
level-crossing errors are documented, and the symbolic camp both commits and diagnoses
them.

Marr's canonical scheme has three levels: the computational theory (what is computed,
why it is appropriate, and the logic of the strategy), representation and algorithm, and
hardware implementation [@marr1982vision]; an earlier, non-peer-reviewed memorandum with
Poggio had four [@marr1976understanding]. Shagrir adds to the computational level the
environmental constraints that make a function appropriate [@shagrir2010marr]; Poggio
adds learning as a level [@poggio2012levels].

Pylyshyn gives the algorithmic level its criteria. The *functional architecture*
(primitive operations and resources) fixes the symbol level; two algorithms are
*strongly equivalent* only if they run on the same functional architecture, assessed by
complexity equivalence such as matching reaction-time profiles; and cognitive
impenetrability, immunity to the subject's beliefs and goals, diagnoses what belongs to
that architecture [@pylyshyn1980computation; @pylyshyn1984computation] [Marr:A].
Newell's *knowledge level*, above the symbol level, has the principle of rationality as
its law (an agent acts to attain its goals given its knowledge) and is "radically
incomplete", since some behaviour may be describable only at the symbol level
[@newell1982knowledge] [Marr:C]. It only roughly matches Marr's computational
level, which specifies a task-specific function.

Three pitfalls are named in the literature.

1. *Treating implementation as refutation.* Fodor and Pylyshyn argue that appeals to
   neural plausibility, parallelism or graceful degradation concern implementation, not
   cognitive architecture, so a network that implements a classical architecture
   supports classicism at the algorithmic level [@fodor1988connectionism] [Marr:A/I];
   the same dispute divided Broadbent from Rumelhart and McClelland
   [@broadbent1985question; @rumelhart1985levels]. (The label "implementational
   connectionism" is Pinker and Prince's, not Fodor and Pylyshyn's
   [@pinker1988language].)
2. *Inferring algorithm from model fit.* Griffiths, Kumar and McCoy argue that inferring
   a LoT from the success of models built on logical formulas or programs
   "problematically crosses levels of analysis" [@griffiths2023hazards] [Marr:C/A]. Love
   argues that the algorithmic level should be the bridge through which behaviour and
   brain data constrain each other [@love2015algorithmic].
3. *Inferring algorithm from neural data alone.* Standard neuroscience methods applied
   to a simulated microprocessor failed to recover its known architecture
   [@jonas2017could] [Marr:I/A]. Krakauer and colleagues argue that, in most cases,
   neural implementation is best investigated after behavioural decomposition
   [@krakauer2017neuroscience]; Poeppel and Embick name the *granularity mismatch* and
   *ontological incommensurability* between linguistic and neural primitives
   [@poeppel2005defining].

The camp's own debates supply cases. Martins and Boeckx charge Berwick and Chomsky's
argument that Merge, being atomic, arose in a single step [@berwick2016why] with
treating simplicity at the computational level as simplicity at the genetic and neural
level [@martins2019language] [Marr:C/I]; Berwick and Chomsky answer that the proposed
intermediate operations fail formally [@berwick2019all] [Marr:C], so the two arguments
sit at different levels and are not strictly incompatible (Chapter 02). Pietraszewski
and Wertz diagnose the modularity debate as confusing a "module" at the level of
mechanism with a faculty at the intentional level [@pietraszewski2022why] [Marr:C/A].

**Challenge.** Churchland and Sejnowski argue that there are many levels of
organisation, not three, and that implementation constrains algorithm
[@churchland1988perspectives] [Marr:A/I] (checked only against a generic abstract).
Piccinini and Bahar argue that neural computation is *sui generis*, neither digital nor
analog, and that theories relying on non-neural notions of computation should be
replaced or reinterpreted [@piccinini2013neural] [Marr:I]. Both press on level autonomy.
The classical response, from Pylyshyn's criteria, is that strong equivalence is defined
over behavioural complexity profiles, so algorithmic claims stay testable without
settling the hardware question [@pylyshyn1984computation].

**Operating rules.** Behavioural signatures count as algorithmic evidence when they
discriminate between candidate representations or procedures, as strong equivalence
requires: generalisation outside the training space, role-switch costs, feature-swap
errors, complexity scaled by description length and reaction-time profiles. Success on a
task, or a model's fit to it, does not by itself identify an algorithm (pitfall 2).
Neural findings count against a symbolic algorithm only if they bear on the algorithm; a
neural implementation of variable binding supports a symbolic theory (Chapter 08).

**Open problem.** Can strong-equivalence criteria distinguish a classical implementation
from a non-classical approximation inside the same network? This is now an empirical
question for mechanistic interpretability (Chapter 12).

## 3. Fodor's Language of Thought and the systematicity argument

**Thesis.** Fodor's case for a LoT has two independent legs, an argument from the
computational character of cognition and one from the systematicity and productivity of
thought. The second became a dilemma for connectionism, reformulated for forty years and
still contested. Its live form is not whether networks can represent structure but
whether systematic generalisation follows from a system's architecture rather than its
training regime.

*The argument from computation.* Fodor argued that the only remotely plausible models of
perception, concept learning and choice are computational, and that computation
presupposes a medium of representation distinct from any natural language, which
preverbal infants and animals must therefore have [@fodor1975language] [Marr:C/A]. Its
corollary, concept nativism, is taken up in Section 7.

*The argument from systematicity.* In *Psychosemantics* and with Pylyshyn, Fodor states
the LoT as the thesis that mental representations have combinatorial syntax and
semantics and that mental processes are sensitive to that structure
[@fodor1987psychosemantics; @fodor1988connectionism] [Marr:A]. Four phenomena support
it: *productivity* (finite means yield unboundedly many thoughts, under a
competence–performance idealisation); *systematicity* (the capacity to think *aRb* goes
with the capacity to think *bRa*); *compositionality* (constituents contribute the same
content across contexts); and *systematicity of inference* (inferences of the same
logical form are handled alike). A network whose representations are nodes or activity
patterns lacks constituents, so either it does not explain systematicity or it
implements a classical architecture, one with structured representations and
structure-sensitive processes, and is "at best" an implementation theory
[@fodor1988connectionism] [Marr:A/I]. *LOT 2* restates that cognitive processes are
computations, not associations [@fodor2008lot] [Marr:C/A].

*The tensor-product exchange.* Smolensky proposed a subsymbolic level, neither
implementation nor elimination, at which rule-governed competence is an approximate
description of parallel soft-constraint satisfaction [@smolensky1988proper] [Marr:A].
His tensor-product representations bind fillers to roles by the tensor product and
superpose the bindings, giving fully distributed vectors that contain no explicit token
of their parts [@smolensky1990tensor] [Marr:A]. Fodor and McLaughlin replied that when
such a representation of *John loves Mary* is tokened, its constituents' vectors are not
tokened and play no causal role, so they cannot explain systematicity; if they are made
causally efficacious, the network implements a classical architecture. Moreover, nothing
in the architecture makes systematicity *nomologically necessary*: a network could be
built to represent *aRb* but not *bRa* [@fodor1990connectionism] [Marr:A]. Van Gelder
offered "functional compositionality", in which constituents are recoverable by decoding
rather than literally present, as a non-classical alternative
[@vangelder1990compositionality].

Hadley made the point empirical: networks showed *weak* systematicity, generalisation to
novel combinations whose parts appeared in the same syntactic positions in training, but
not *strong* systematicity, generalisation to parts in novel positions
[@hadley1994systematicity] [Marr:A]. Lake and Baroni's SCAN benchmark confirmed the
pattern: sequence-to-sequence networks failed when a primitive seen only in isolation
(such as "jump") had to be used in new compositional contexts [@lake2018generalization]
[Marr:A] (Chapter 09).

**Challenges to the argument itself.** Cummins argued that systematicity is not peculiar
to language-like schemes, so it does not uniquely favour a LoT
[@cummins1996systematicity] [Marr:A]; this characterisation rests on secondary report,
since the text could not be checked. Aizawa's monograph holds each systematicity and
productivity argument to an explicit explanatory standard and asks how far classical,
connectionist and tensor-product theories meet it [@aizawa2003systematicity]. Johnson
argues that the systematicity of language, on which the argument for thought leans, is
unclear or false on any non-trivial reading [@johnson2004systematicity] [Marr:A]. The
symbolic camp answers in two ways. McLaughlin explicates systematicity so as to show
that thought is systematic, so that any non-classical alternative must meet the
challenge [@mclaughlin2009systematicity] [Marr:A]; and Quilty-Dunn, Porot and Mandelbaum
move the evidential weight onto a cluster of other properties (Section 9).

**The modern challenge.** Lake and Baroni reported that a standard transformer trained
by "meta-learning for compositionality" on a stream of generated compositional tasks
matched human systematicity and error patterns in an instruction-learning task, and
presented this as successfully addressing Fodor and Pylyshyn's challenge
[@lake2023human] [Marr:A]. Goodale and Mascarenhas re-tested the model: it "struggles to
learn rules that are even slightly out of distribution" and behaves unsystematically on
many within-distribution problems, so the challenge "remains unmet" [@goodale2026fodor]
[Marr:A]; a preprint position paper agrees [@woydt2025fodor]. Both replies hold that
systematicity which depends on the training distribution does not meet the challenge, in
effect Fodor and McLaughlin's nomological-necessity criterion: a curriculum generated
from symbolic grammars shows that systematicity can be trained, not that it follows from
the architecture.

Russin, McGrath and Williams reply that metalearning, including large-scale pretraining
understood as metalearning, can let networks without built-in symbolic components
reproduce the behavioural signatures of compositionality in some cases; such networks
may pass the first horn of the dilemma, and their success need not mean mere
implementation of a classical architecture [@russin2024frege] [Marr:C/A]. Griffiths and
colleagues argue that modern networks combine ideas, produce novelty and learn quickly,
potentially undermining the classical argument, and ask whether they *implement* or
*approximate* symbolic systems [@griffiths2026whither] [Marr:A]. Pavlick argues that
recent empirical trends undermine the assumption that large language models lack
symbolic structure, making this an empirical question about their representations and
processing algorithms [@pavlick2023symbols] [Marr:A]. The classical reply to all three
is the same criterion: behavioural success shows that systematicity can be induced,
whereas mechanistic evidence that constituents are tokened and causally used would meet
the criterion and would then count as implementation (Chapter 12). Smolensky and
colleagues' "neurocompositional computing", which encodes compositional structure in
continuous vectors, is the test case [@smolensky2022neurocompositional] [Marr:A/I]: its
linking inference is implementational, so on Fodor and Pylyshyn's terms such evidence
would make it a vindication of classicism.

*Binding as the crux.* Hummel argues that symbolic processing needs explicit, dynamic
role–filler binding, which conjunctive codes such as tensor products violate
[@hummel2011getting] [Marr:A]. In a simulation and two behavioural experiments, Martin
and Doumas found that tensor products violate variable–value independence while human
judgements do not [@martin2020tensors] [Marr:A/I]: a binding scheme proposed for neural
implementation is excluded at the algorithmic level when its predictions diverge from
human judgements. Positively, neighbouring subregions of left mid-superior temporal
cortex carried information about the agent and the patient of described events, with
codes that generalised across sentences, and "may function like topographically defined
data registers" [@frankland2015architecture] [Marr:A/I], on the linking hypothesis that
role-specific spatial codes realise role variables. This single fMRI study did not
report a test of whether the *same* filler carries a common code across roles, as
role–filler independence requires, and a preprint reanalysis found the role encodings
"non-orthogonal, and therefore spatially overlapping" [@lalisse2021distributed], which
sits uneasily with separate registers.

**Open problem.** Can any trained network show strong systematicity that survives
arbitrary changes to its training distribution? And is human systematicity itself
graded, or are human errors performance errors over a systematic competence, as the
classical reply holds (Chapters 09 and 12)?

## 4. Pinker: evolved computational organs, and words and rules

**Thesis.** Pinker joins the CTM to evolutionary design; his most testable contribution
is the words-and-rules theory, in which regular inflection applies a rule over a
variable and irregular inflection retrieves stored forms. Its algorithmic core, a
default rule over a variable, has survived better than its neural mapping and than the
developmental and genetic evidence once offered for a grammar module. Its associative
half is contested from inside the rule camp, its neuropsychological support from outside
it.

Pinker holds that "the human mind is a naturally selected system of organs of
computation" [@pinker1997mind; @pinker2005mind] [Marr:C/A], with language a
species-specific evolved computational faculty [@pinker1994language]. With Prince he
targeted Rumelhart and McClelland's past-tense network, a single pattern associator over
sound-feature-encoded stems with no rules [@rumelhart1986learning], arguing that it had
no variable for "stem", so it could not apply the regular suffix to arbitrary stems or
give homophonous verbs different past forms, and that its U-shaped learning curve came
from changes in the training input; their division of connectionism into
implementational, eliminative and revisionist kinds is used later for hybrid models
[@pinker1988language] [Marr:A].

In *Words and Rules*, regular inflection concatenates *-ed* to the variable "verb stem";
irregular forms are memorised pairs; a retrieved irregular blocks the rule; and the rule
applies by default whenever memory fails, as with novel or unusual-sounding verbs, verbs
derived from nouns ("flied out") and names [@pinker1999words] [Marr:A]. Three bodies of
evidence supported it. Adults' ratings of irregular past tenses of novel verbs depended
on similarity to existing irregular families, but ratings of regular forms did not
[@prasada1993generalisation] [Marr:A]. Marcus and colleagues documented 21 circumstances
in which the English regular suffix applies as the default, and showed that German
participle *-t* and plural *-s* behave as defaults although they apply to a small
minority of verbs and nouns, so default status does not depend on type frequency
[@marcus1995german] [Marr:A]. Ullman and colleagues reported that posterior aphasia and
Alzheimer's disease impair irregular forms more, and anterior aphasia and Parkinson's
disease regular forms more, mapping the lexicon to declarative and the rule to
procedural memory [@ullman1997neural] [Marr:A/I], on the linking inference that a double
dissociation between two behavioural classes shows two separable computations whose
lesion sites locate them.

**Challenges from single-mechanism researchers.** McClelland and Patterson argued that
one integrated mechanism, sensitive jointly to phonology and semantics, explains the
data [@mcclelland2002rules; @joanisse1999impairments] [Marr:A]; Pinker and Ullman
replied in the same exchange [@pinker2002past]. The empirical challenge was sharper: in
ten nonfluent aphasic patients the apparent regular-verb disadvantage in production
disappeared when phonological complexity was controlled, and patients were as poor at
hearing that *man/manned* differ as that the non-morphological pair *men/mend* differ
[@bird2003deficits] [Marr:A]. The dual-route camp replied with matched items. In twenty
aphasic patients, frontal lesions produced a regular deficit and temporal lesions the
reverse, with frequency, phonological complexity and articulatory difficulty held
constant [@ullman2005neural] [Marr:A/I]. Four patients with left inferior frontal damage
were slowest to detect the regular past–stem difference (*hugged/hug*), an effect that
did not correlate with their general phonological impairment [@tyler2002phonology]
[Marr:A]. A lesion study found partial persistence: six of twelve stroke patients showed
a regular disadvantage with unmatched items, three with closely matched ones
[@meteyard2013lesions] [Marr:I].

**Challenges from inside the rule camp.** Longworth and colleagues found no consistent
association between striatal dysfunction and a selective regular-past deficit
[@longworth2005basal] [Marr:I], which weakens the procedural-memory mapping without
touching the algorithmic claim. Albright and Hayes found that ratings of novel regular
pasts, not only irregulars, depend on the stem's phonological shape; a model with
multiple stochastic rules and no analogical route fit best [@albright2003rules]
[Marr:A]. Embick and Marantz argue that every past tense is built by the grammar as Verb
plus [past], irregulars additionally consulting stored lists of stems, and reject
storage of irregulars as unanalysed wholes [@embick2005cognitive] [Marr:A]. Yang's
Tolerance Principle fixes each rule's productivity by the number of exceptions it
tolerates [@yang2016price] [Marr:A]. The most direct challenge to the neuropsychological
evidence thus came from single-mechanism researchers and met partial replies, while
challenges from inside the rule camp target the associative half and the neural mapping
(gap note 18 corrects an earlier note here).

**The developmental and genetic arguments.** The 1990s case for a grammar module ran
from a selective behavioural dissociation [Marr:A] to a genetically specified module
[Marr:I], and it fails at the first step. The KE family's inherited disorder includes a
striking articulatory impairment and broad intellectual, linguistic and orofacial
deficits, and "provides no support for the existence of 'grammar genes'"
[@varghakhadem1995praxic] [Marr:A]. In Williams syndrome the reported regular–irregular
split failed to replicate once verbal mental age was controlled [@thomas2001past], and
syntax and morphology are no better than nonverbal ability predicts [@brock2007language]
[Marr:A]; what survives is knowledge of scope, c-command and De Morgan's laws
[@musolino2010uncovering] [Marr:C/A]. The residual case is van der Lely's claim that at
least one subgroup of children with specific language impairment is impaired
specifically in grammar [@vanderlely2005domain] [Marr:A]; no independent large
replication of the subgroup criteria was located, and it is not a clean double
dissociation. Pinker and Jackendoff cited selection on *FOXP2* against the
recursion-only view of the language faculty [@pinker2005faculty; @enard2002molecular],
but Neanderthals carry both derived changes [@krause2007derived] and a reanalysis of
global genomes found no evidence of recent selection [@atkinson2018evidence] [Marr:I],
so the genetic argument no longer discriminates between piecemeal adaptation and the
recursion-only view (Chapter 02).

**Open problem.** In aphasic patients selected without regard to their inflectional
profile, does a regular deficit survive phonological matching, and how often? A
preregistered multi-site study with shared items would settle it. Internally: do
similarity effects on regulars come from multiple stochastic rules or from an
associative component?

## 5. Marcus: the algebraic mind

**Thesis.** Marcus specifies the machinery of symbol manipulation at the algorithmic
level and defends it chiefly by an in-principle argument about generalisation outside
the training space. His developmental evidence has a mixed replication record, including
a failed close replication, on which the architectural argument does not depend.

*The Algebraic Mind* defends three hypotheses [@marcus2001algebraic] [Marr:A]: the mind
represents abstract relationships between variables and applies operations over them
uniformly to all instances of a type, including novel ones; it has structured,
hierarchical representations that keep role and filler distinct; and it distinguishes
individuals from kinds, so that a particular entity can be tracked independently of its
category. Marcus allows that the machinery may be implemented in neural networks,
proposing registers that store variable–instance bindings inside or between cells, and
declines Pinker and Prince's distinction between eliminative and implementational
connectionism [@marcus2001algebraic], although the earlier paper's title names its
target as "eliminative connectionism", networks that dispense with variables
[@marcus1998rethinking].

The central argument distinguishes generalisation *inside* the training space from
generalisation *outside* it. Humans extend universally quantified one-to-one mappings,
such as identity, to items with features never seen in training. Multilayer networks
trained by back-propagation do not, because the weights feeding an output unit whose
feature was never active in training are never adjusted; in Marcus's simulations they
failed to extend identity to novel items [@marcus1998rethinking; @marcus2001algebraic]
[Marr:A]. The argument concerns networks without operations over variables, not any
network that implements them; SCAN later extended it (Section 3).

The developmental support was the rule-learning study. Seven-month-olds familiarised
with ABA or ABB syllable strings looked longer at test strings of new syllables that
followed the other pattern; Marcus and colleagues argued that the novel test syllables
exclude counting, transitional-probability and simple-network accounts [@marcus1999rule]
[Marr:A]. *Replication record.* A meta-analysis of 20 reports (1,318 infants, 63
experiments) found a small-to-medium overall effect (g = 0.25), with p-curve evidence of
evidential value, which the authors read as statistically robust evidence that infants
can learn abstract repetition rules; learning was most likely from meaningful stimuli
such as speech, and the authors call the findings "messy, and occasionally
contradictory" [@rabagliati2019profile]. A close four-laboratory replication with the
original stimuli, run as a registered report (N = 96), found no difference in looking
time between consistent and inconsistent test patterns [@geambasu2023robustness]. No
published response from Marcus was located (Chapter 05); the failure weakens a
developmental claim, not the architectural one. Marcus has since applied the same
criteria to argue for hybrid neurosymbolic artificial systems in a non-peer-reviewed
preprint [@marcus2020next] (Chapter 11).

**Open problem.** Does the rule-learning effect exist with meaningful stimuli under
preregistered, multi-laboratory conditions? Independently, does any learned system
extend an identity mapping to novel feature values as a consequence of its architecture?

## 6. Gallistel and King: from the nature of computation to the memory of the brain

**Thesis.** Gallistel and King argue top-down, from computation theory to a constraint
on neural hardware, in the tradition's most explicit computational-to-implementational
inference. The critics reviewed here mostly leave its computational premise untouched
but contest its implementational conclusion: digital, addressable and probably molecular
storage.

*The Organization of Learning* had recast animal learning as the computation and storage
of quantities such as positions, durations and numbers [@gallistel1990organization]
[Marr:C/A] (Chapter 03). Gallistel and King then argue in five steps
[@gallistel2009memory]. (a) A representation is a functioning homomorphism, and symbols
are physical carriers of Shannon information. (b) Because possible inputs are
open-ended, computation needs compact procedures operating on symbols, not look-up
tables, which explode combinatorially. (c) Carrying information forward for later,
unanticipated computation requires an addressable read/write memory, like a Turing
machine's tape. (d) Architectures that store information only in connection weights or
reverberating activity lack such a memory and function as finite-state machines. (e)
Neuroscience must therefore look for a read/write mechanism. [Marr:C→I] The linking
inference is explicit: an architectural requirement derived from the computation is
imposed on the hardware.

Scrub jays recover caches according to what was cached, where and when, avoiding
perishable food after long delays [@clayton1998episodic] [Marr:A], which Gallistel and
King read as bound records written and later read. Gallistel and Matzel conclude that
the properties of long-term potentiation do not explain the fundamental properties of
associative learning [@gallistel2013neuroscience] [Marr:I]. Gallistel's "coding
question" asks how spikes carry quantities and write them into engrams; he argues that
rate codes are energetically inefficient and that a coding hypothesis is much easier to
formulate for a cell-intrinsic engram [@gallistel2017coding] [Marr:I]. The empirical
anchor is a study in which ferret cerebellar Purkinje cells, trained by direct
parallel-fibre stimulation with interneurons blocked, learned an adaptively timed
response without temporally patterned input [@johansson2014memory] [Marr:I]. His sketch
of a number code in polynucleotides rather than plastic synapses is a feasibility
conjecture, not a demonstration [@gallistel2018finding; @gallistel2021physical].

**Challenges.** Dayan's review was critical of the book's architectural argument
[@dayan2009neurocomputational]; its detailed objections could not be checked against the
text and are not relied on here. Piccinini and Bahar's *sui generis* view of neural
computation blocks direct inference from digital Turing architecture to neural mechanism
[@piccinini2013neural] [Marr:I], and a recent preprint by Piccinini argues that the
evidence supports only a non-classical LoT encoded non-digitally [@piccinini2025neural].
Engram research offers a rival reading. In mice under protein-synthesis-inhibitor
amnesia, engram cells lacked synaptic strengthening, yet optogenetic activation still
retrieved the memory; retrieval correlated with retained engram-specific connectivity,
and the authors propose that this connectivity "may be crucial for memory information
storage" while strengthened synapses contribute to retrieval [@ryan2015engram] [Marr:I].
Josselyn and Tonegawa say such findings "are beginning to define an engram as the basic
unit of memory" [@josselyn2020memory] [Marr:I]. Langille and Gallistel contrast memory
as reinstated activity with memory in intracellular structures [@langille2020locating].

**Responses and convergence.** The amnesia result cuts both ways for Gallistel: it
supports his negative premise, that synaptic strength is not the store, but Ryan and
colleagues locate the retained information in connectivity, not inside cells. A second
answer from the symbolic camp is that the needed ingredients already exist in neural
circuits: Kazanina and Poeppel propose single cell types in the rodent hippocampal
navigation system (border, object and head-direction cells) as candidate primitives and
binding operations for a neural LoT [@kazanina2023neural] [Marr:A/I], and Frankland and
Greene review "distinct, but complementary" map-like and sentence-like neural
representations [@frankland2020concepts]. The critics reviewed here contest the
inference to *digital, addressable, molecular* storage, not the premise that cognition
needs unbounded, unanticipated access to stored quantities (Chapter 08).

**Open problem.** Is a learned quantity, such as an interval, stored cell-intrinsically
in a readable code? A write–read experiment that alters a putative intracellular
substrate and measures the quantity read back in behaviour would settle it.

## 7. Core knowledge, concept nativism and bootstrapping

**Thesis.** The developmental wing of the tradition adds a claim about origins:
cognition starts from a few innate, domain-specific core systems with characteristic
limits. Whether new primitives can be learned from them divides Fodor from Carey, and
the dispute is stalled on a definition rather than on data (evidence in Chapters 05 and
07).

Spelke and Kinzler propose four core systems (objects, actions, number and space), with
a possible fifth for social partners, each domain- and task-specific, shared with other
animals, present in infancy, persistent into adulthood and marked by characteristic
limits [@spelke2007core] [Marr:C/A]. Spelke's monograph lists six domains and holds that
uniquely human knowledge arises by *composing* the outputs of separate core systems
[@spelke2022babies]. Carey distinguishes core cognition, innate input analysers with
conceptual content and, she conjectures, an iconic format, from explicit conceptual
systems, and argues that genuinely new primitives such as the integer concept are built
by Quinian bootstrapping: placeholder symbols such as the memorised count list acquire
meaning from their interrelations and then by analogy and induction [@carey2009origin]
[Marr:A].

Fodor's argument runs the other way. If concept learning is hypothesis formation and
confirmation, the hypothesis must already be expressible, so no learning process can
increase expressive power; *LOT 2* extends this to complex concepts and makes
acquisition a non-cognitive biological process [@fodor1975language; @fodor1998concepts;
@fodor2008lot] [Marr:C]. Rips and colleagues argue that bootstrapping's inductive step
cannot pick out the natural numbers over deviant sequences [@rips2006giving] [Marr:C].
Margolis and Laurence reply that, given a suitable initial representational system, the
induction can yield larger integer concepts without further principles
[@margolis2008learn]. Rey presses the circularity objection but ends ecumenically:
learning can raise the child's psychological, though not semantic, expressive power
[@rey2014innate]. Carey replies that new primitives in a LoT can be learned
[@carey2014learning], Beck that computational constraints can endow initially empty
symbols with new conceptual roles and contents [@beck2017bootstrapping] [Marr:A], and
Weiskopf and Shea change what counts as learning [@weiskopf2008origins;
@shea2011acquiring]. The objections concern what a hypothesis space can contain
[Marr:C], Carey's evidence which representations children use and in what order
[Marr:A], so developmental data cannot settle the issue until both sides share a formal
definition of expressive power, which neither has supplied (Chapter 13).

**Open problem.** Can bootstrapping be stated as an algorithm whose output language
provably has greater expressive power than its input, under a definition that both
nativists and bootstrapping theorists accept?

## 8. Dehaene and colleagues: symbols and mental programs

**Thesis.** Dehaene's group proposes that humans have *many* recursive languages of
thought, each discretising a domain into a few primitives composed into programs. The
strongest evidence is algorithmic: minimum description length (MDL) in a specified
language predicts error, reaction-time and neural decoding profiles. The uniqueness
claim is much weaker, and comparative work since 2021 has made it graded rather than
categorical.

Dehaene and colleagues present this as a *hypothesis* about human singularity: the
languages, akin to programming languages, compress structures in mathematics, music and
shape into "mental programs" of nested repetitions with variations, relying on circuits
distinct from classical language areas [@dehaene2022symbols] [Marr:C/A]. By pitfall 2, a
description-length fit fixes only an inductive bias; the algorithmic claim rests on fits
that discriminate between candidate languages and on process signatures (error and
anticipation profiles, decodable codes for the primitives).

Adults, preschoolers and Munduruku adults, who have a restricted geometric lexicon and
little schooling, predicted the next location in octagon sequences using hierarchically
combined primitives of symmetry and rotation, with errors tracking the shortest
expression in the proposed language [@amalric2017language] [Marr:A]. Description length
in a language of nested repetitions predicted subjective complexity and violation
detection for auditory and visual binary sequences in five experiments
[@planton2021theory] [Marr:A]. In magnetoencephalography, lower-MDL spatial sequences
produced fewer errors and more anticipation, and codes for the language's primitives
were decodable [@alroumi2021mental] [Marr:A/I], on the linking inference that decodable
primitive codes realise those primitives. In a Logo-like shape language the simplest
programs generate the fundamental geometric shapes of human cultures, and two
experiments confirmed its description-length predictions, with complexity adding across
repetition, concatenation and embedding [@sablemeyer2022language] [Marr:A]
(representational result only). Advanced mathematical reflection in professional
mathematicians recruited regions separate from the language network
[@amalric2016origins] [Marr:I], and the group now argues that exact number may originate
in a language of thought shared by geometry and arithmetic [@dehaene2025origins]
[Marr:C/A].

**The uniqueness claim and its qualification.** In an intruder task among
quadrilaterals, a geometric regularity effect appeared in every human group regardless
of age, education and culture but not in baboons, whose performance ventral-visual
network models predicted; humans needed a symbolic model [@sablemeyer2021sensitivity]
[Marr:A]. Later work qualifies it. On slow-paced trials of a delayed match-to-sample
task, baboons showed "a small contribution of the LoT representations ... though weaker
than in humans" [@sablemeyer2026comparing] [Marr:A]. Four rhesus macaques and four olive
baboons showed reliable symbolic feature weights, which roughly tripled with rotated
shapes, exceeded those of preschoolers tested with unrotated shapes, and correlated with
a rotation-invariant visual model; the authors conclude for graded continuity,
suggesting that apparent symbolic representation "may largely emerge" from
rotation-invariant encoding [@li2026continuity] [Marr:A]. Large vision networks predict
human performance on two shape tasks better than the symbolic model, though not on
geometric drawings [@pajot2026neural] [Marr:A], and late dorsal parietal and prefrontal
signals were captured by discrete geometric features or by bigger vision networks
[@sablemeyer2026geometric] [Marr:A/I], on the linking inference that a model whose
features capture a region's signals describes its code. If large networks can fit human
data, a network fit cannot by itself mark a non-symbolic code in baboons. A reported
regularity effect in two crows [@schmidbauer2025crows] is contested by a preprint
re-analysis from the group whose uniqueness claim it challenged, which favours a
perceptual model [@sablemeyer2025response]; no reply from the crow authors was located.

Diagnostics independent of model comparison therefore weigh more, and two
still favour a structural reading of the human effect. Congenitally blind adults show it
in touch, which a visual model cannot explain (a symbolic model also outperformed a
visual network on their data) [@adriano2025sensitivity]; and baboons trained to
categorise perpendicularity and parallelism did not thereby acquire it (a preprint)
[@dighierobrecht2026testing] [Marr:A]. In sequence production, macaques learned
mirror-symmetric spatial sequences only after 10,000 to 25,000 trials, whereas
preschoolers learned faster by chunking, so "human uniqueness may lie in the speed and
learning strategy" [@jiang2018production] [Marr:A]; monkeys generalised centre-embedded
sequences only with additional exposure [@ferrigno2020recursive] (Chapter 06).

The upshot divides the hypothesis. Its *format* component, that human representations of
geometry and sequence are compressed programs in a recursive language, survives on MDL
fits, additive composition and amodality, though large vision networks now rival the
symbolic model on some human shape data. Its *uniqueness* component is best stated as a
difference in degree, spontaneity and use of time; the categorical version is retired
pending better non-human tests.

**Open problem.** Is the human advantage in recursive mental programs categorical or a
matter of acquisition rate? Matched training curves for humans and several primate
species on MDL-graded tasks, with spontaneous transfer as the criterion, would decide
it; transfer of a recursive primitive from geometry to tone sequences would test the
"many languages" claim.

## 9. The LoT revival: Quilty-Dunn, Porot and Mandelbaum

**Thesis.** The current defence of the LoT replaces the systematicity argument with an
abductive argument from six properties that cluster across perception, development,
comparative cognition and reasoning. This makes the hypothesis more tractable and more
pluralist, and exposes it to the objection that the cluster does not discriminate LoT
formats from their rivals.

Quilty-Dunn, Porot and Mandelbaum define six core properties [@quiltydunn2023best]
[Marr:A]:

1. *discrete constituents* for individuals and features: deleting SQUARE from "that is a
   pink square object" leaves the rest intact, whereas an icon encodes colour and shape
   holistically;
2. *role–filler independence*: roles are typed independently of their fillers, which
   keep their identity across roles;
3. *predicate–argument structure*: truth-evaluable predication in the vehicle itself;
4. *logical operators*: discrete constituents for NOT, AND, OR and IF that support
   operations sensitive to logical form;
5. *inferential promiscuity* (Stich's term [@stich1978beliefs]): automatic inference by
   rules built into the architecture, independent of natural language;
6. *abstract conceptual content*: category symbols that carry no particular sensory
   detail.

Their method departs from Fodor's in three ways: no single property is necessary, since
the LoT is a homeostatic property cluster whose evidence is the co-occurrence of
independently probed properties; systematicity and productivity are set aside as the
main argument, granting that maps can be compositional [@camp2007thinking]; and several
LoTs, some non-recursive, coexist with icons, analog magnitudes and maps. The LoT is
"the best game in town", not the only one [@quiltydunn2023best] [Marr:A].

*Evidence by domain.* In perception, object files show independent loss of features in
visual working memory, feature-swap errors and persistence through feature change; the
object-specific preview benefit transfers from a picture to the corresponding word but
not to an associate [@quiltydunn2023best; @kahneman1992reviewing; @green2021object]
[Marr:A]. Observers searching two-person scenes for a target actor were slowed when the
actor's event role switched between trials, although role was task-irrelevant, so vision
extracts agent and patient roles rapidly and spontaneously [@hafri2018encoding]
[Marr:A]. In infancy, 12- and 19-month-olds looked longer at outcomes that violated a
disjunctive-syllogism inference, with adult-like oculomotor signatures
[@cesanaarlotti2018precursors] [Marr:A]. Baboons have been reported to reason by
disjunctive syllogism in a food-choice task, although only four of nine trained animals
reached testing and one condition was not above chance [@ferrigno2021reasoning]
[Marr:A]. Implicit biases respond to logical interventions and argument, which
Mandelbaum takes to show propositionally structured beliefs [@mandelbaum2016attitude]
[Marr:A]. Concept-learning curves are best fit by representational languages with the
full Boolean connectives plus first-order but not second-order quantification
[@piantadosi2016logical] [Marr:C]; only this representational result is used, and by
pitfall 2 it fixes an inductive bias rather than an algorithm (see Table 2). Quilty-Dunn
and colleagues argue that deep image classifiers lack object individuation, global shape
and inter-object relations, making "no claims about in-principle limitations"
[@quiltydunn2023best].

**Challenges.** Table 2 summarises the main objections among thirty commentaries.

**Table 2.** Principal commentary objections and replies.

| Objection | Commentators | Reply or status |
|---|---|---|
| The evidence fits other formats; the hypothesis may be unfalsifiable; its opponents are straw men | Attah and Machery; Pereplyotchik; Madva [@attah2023evidence; @pereplyotchik2023evidence; @madva2023stop] | LoT recast as a working hypothesis with stated empirical questions [@quiltydunn2023language] |
| The LoT is at best a sometimes-useful abstraction over processes that fall short of it | Roskies and Allen [@roskies2023language] | Open |
| Perception is iconic; object-file evidence concerns perceptual working memory, which holds iconic remnants "in a discursive envelope" | Block [@block2023perception] | Object-file properties are hard for holistic icons to explain; vision is compositional [@green2021object; @hafri2023compositionality] |
| No good evidence of non-linguistic logical inference; infant LoT incomplete; sortal kinds may depend on word learning | Carey; Hochmann; Xu; Kaufmann and Newen [@carey2023nonlinguistic; @hochmann2023incomplete; @xu2023core; @kaufmann2023animal] | Disjunctive syllogism kept as a working hypothesis; unresolved |
| Discrete constituents and logical operators fit human cognition poorly | Lupyan [@lupyan2023language] | Open |
| Inferring a LoT from model fit crosses levels of analysis | Griffiths, Kumar and McCoy [@griffiths2023hazards] | Anticipated in the target article, which concedes (its note 5) that such models need independent behavioural evidence of algorithmic reality [@quiltydunn2023best] |
| Are the properties diagnostic or constitutive? On the answer turns whether deep networks are rivals or implementations | McGrath, Russin, Pavlick and Feiman [@mcgrath2023properties] | Open |
| The case supports a representational, not a computational, LoT | Chalmers [@chalmers2023computational] | Reply not documented here; the target article's evidence concerns structured representation |

The infant evidence is the least secure. In a four-cup task that removes a non-logical
"maybe A, maybe B" strategy, 2.5-year-olds fail and 3-year-olds succeed
[@mody2016emergence] [Marr:A], and Leahy and Carey propose that early success can rest
on minimal representations of possibility that need not have logical structure
[@leahy2020acquisition] [Marr:A]. Two commentaries are supportive, one defending older
arguments against deflationary views [@antony2023never], one deriving hypotheses about
distinctively human traits from linguistic structure [@dupre2023linguistic]. Mandelbaum
and twelve co-authors call for a typology of LoTs across systems, developmental stages
and species [@mandelbaum2022problems] [Marr:A]. Logical operators are the least secure
property in non-linguistic minds, object files the best studied (Chapters 04 and 05).

**Open problem.** Do the six properties co-occur more often than chance across
independently defined systems? Coding a fixed set of paradigms on all six and testing
against a null of independence would answer the abductive argument directly; probing
feature loss and swaps at durations and masks that exclude working-memory encoding would
answer Block.

## 10. Modularity, globality and the complexity of central processes

**Thesis.** Fodor's globality argument, posed by the LoT's founder, is an internal
problem for the symbolic camp, not an external refutation. Complexity theory has made
half of it formal: the central problems he had in mind are intractable in general and,
by the widely accepted but unproven Invariance thesis, for every architecture. The live
question is which parameters keep them tractable in practice.

*Fodor's argument.* *The Modularity of Mind* divides the architecture into transducers,
modular input systems (domain-specific, mandatory, fast and informationally
encapsulated) and non-modular central systems [@fodor1983modularity] [Marr:A]. Central
belief fixation is "Quinean" (confirmation depends on the whole belief system) and
"isotropic" (anything may be relevant to anything). *The Mind Doesn't Work That Way*
argues that classical computation is sensitive only to local, syntactic properties,
whereas abduction depends on global properties such as simplicity and conservatism
relative to a whole theory, so the CTM covers only the modular mind; massive modularity
cannot help, because something domain-general must route inputs to modules
[@fodor2000mind] [Marr:C/A].

*Replies inside the camp.* Pinker replied that his CTM does not claim Turing-machine
architecture, that Fodor equates abduction with science rather than common sense, and
that biological specialisation differs from encapsulated modules [@pinker2005mind]
[Marr:C/A]; Fodor held his ground [@fodor2005reply]. Ludwig and Schneider find the
official globality argument self-defeating and a reconstructed version unsound
[@ludwig2008fodor]. Samuels denies that relevance is a special difficulty for classical
computationalism [@samuels2010classical] and proposes a "library model", a
domain-general processor over innate domain-specific bodies of information
[@samuels1998evolutionary] [Marr:A]; Schneider models a central system on the global
workspace [@schneider2011language]. Carruthers integrates module outputs through
natural-language sentences [@carruthers2006architecture; @carruthers2002cognitive]
[Marr:A], which Machery argues does not explain the flexibility of thought
[@machery2008massive]. Shanahan and Baars propose that specialists competing for global
broadcast solve the relevance problem without serial search [@shanahan2005applying]
[Marr:A].

*The formal results.* The frame problem began in logic-based AI as how to state an
action's effects without listing its non-effects [@mccarthy1969philosophical]; Dennett
recast it as how a system determines what is relevant to update [@dennett1984cognitive;
@pylyshyn1987robot], and Fodor called it "Hamlet's problem", one of inductive relevance
[@fodor1987modules]. The technical problem is regarded as largely solved, the
epistemological one as a genuine threat to classical computationalists
[@shanahan2016frame] [Marr:C]. No complexity proof of the frame problem as such was
located, but specific central problems have been classified (Table 3).

**Table 3.** Complexity results bearing on Fodor's globality argument. All are
computational-level results [Marr:C].

| Problem | Result | Source |
|---|---|---|
| Abduction: find the most plausible composite hypothesis explaining all data | NP-hard in general, owing to incompatibility and cancellation among hypotheses and maximum plausibility; a restricted class is tractable | [@bylander1991computational] |
| Logic-based abduction over propositional theories | Decision problems complete for the second level of the polynomial hierarchy; prioritisation raises some to the third | [@eiter1995complexity] |
| Tractable abduction | Essentially requires a knowledge-base language unable to express both causal links and conflicts between hypotheses; parameterised maps of which parameters help | [@nordh2008what; @fellows2012parameterized] |
| Belief revision: does a formula follow from a revised base? | Π2P-complete for most operators analysed (Dalal's lower); Horn bases and small updates lower most but not all | [@eiter1992complexity] |
| Coherence as constraint satisfaction | NP-hard (reduction from MAX-CUT); coherence usable only approximately as a standard of justification | [@thagard1998coherence; @millgram2000coherence] |
| Parameterised coherence | Polynomial with positive constraints only; fixed-parameter tractable in the number of negative constraints and in the target coherence value; not so in the number of positive constraints unless P = NP | [@vanrooij2003tractable] |
| Consistency checking | A truth-table test of 138 independent beliefs would outlast the universe; rationality must be "minimal" | [@cherniak1984computational; @cherniak1986minimal] |

The tractable-cognition thesis restricts cognitive capacities to tractable functions;
van Rooij's fixed-parameter version allows super-polynomial cost confined to parameters
that are small in the inputs a system actually meets [@frixione2001tractable;
@vanrooij2008tractable; @vanrooij2019cognition] [Marr:C]. Complexity classes hold up to
a polynomial factor across reasonable machine models, neural networks included (the
Invariance thesis), and parallelism is widely believed to give at most a polynomial
speed-up [@frixione2001tractable; @vanrooij2003tractable] [Marr:C]. Haselager and van
Rappard argue that the frame problem arises for network models too
[@haselager1998connectionism] [Marr:A]. The central computations of probabilistic rivals
to classical models are also intractable and not rescued by approximation
[@kwisthout2011bayesian], a result stated here only as a limit on those rivals.

Massive modularity does not escape either. Samuels argues that tractability gives no
reason to prefer it over a rationalist architecture with a general processor
[@samuels2005complexity], and Rich and colleagues prove that it, like adaptive-toolbox
proposals, relocates intractability from cognition to evolution: finding a tractable
modular architecture is itself intractable [@rich2020how] [Marr:C]. Van Rooij and
colleagues prove that learning from data a bounded program that behaves in a human-like
way non-negligibly better than chance is intractable unless NP ⊆ BPP, even under
idealised conditions and for polynomial-time programs; the limit binds acquisition, not
run-time computation [@vanrooij2024reclaiming] [Marr:C].

*What the formal results do and do not show.* They formalise "globality" for specific
problems: when a belief's acceptability depends on its fit with a whole set, on the best
overall explanation or on what survives revision, the general problem is NP-hard or
harder. They do not formalise "isotropy", because relevance has no agreed formal
definition. Fodor's argument becomes a family of conditional theorems (if belief
fixation computes these functions over unrestricted inputs, it is intractable unless
P = NP), and by invariance they bind every algorithm: a classical central processor, a
global workspace, a massively modular system and a network alike. The frame problem is
no special embarrassment for the LoT, and the workspace proposal still needs a
tractability proof for the function it computes.

*Empirical bearings on architecture.* Highly selective regions coexist with a
frontoparietal "multiple-demand" network responsive across arithmetic, working memory
and inhibition [@fedorenko2013broad; @duncan2010multiple] [Marr:I]; in 80 patients with
focal lesions, damage weighted by multiple-demand maps, but not language maps, predicted
loss of fluid intelligence [@woolgar2018fluid] [Marr:I]. Reading these findings as
architecture [Marr:A] assumes that selectivity reflects the function computed, which by
pitfall 3 needs the behavioural decomposition the lesion result partly supplies. The
global neuronal workspace, the best-developed candidate broadcast medium
[@dehaene2001towards; @mashour2020conscious], is under challenge: a preregistered
adversarial collaboration confirmed some of its predictions but found a general absence
of ignition at stimulus offset and limited prefrontal representation of some conscious
content [@cogitate2025adversarial]; its proponents reply that other analyses validate
key predictions and that the design could not test the central claim [@naccache2025gnw]
[Marr:I]. The social-contract effect in the Wason selection task, the main experimental
support for massive modularity, recurs across studies and cultures [@cosmides1989logic;
@sugiyama2002cross]; the inference to a cheater-detection module is contested
[@sperber1995relevance; @carlisle2005questioning] and defended
[@fiddick2000interpretation; @stone2002selective] [Marr:A], with lesion evidence from a
single patient. Specialised and general systems coexist; their origin and number are
open (Chapter 13).

**Open problem.** How many active incoherence constraints does naturalistic belief
revision involve? If few, fixed-parameter coherence algorithms make globality tractable
in practice. Formally: can a relevance relation be defined for which relevance-sensitive
belief revision is provably intractable, or fixed-parameter tractable in a plausible
parameter?

## 11. Convergence and divergence

**Thesis.** The strands converge on one algorithmic picture of explicit, central human
thought (discrete constituents, operations over variables, role–filler binding,
hierarchical composition) and diverge, inside the camp, on its scope, plurality and
realisation (Table 4).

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
logic, theory of mind, music and navigation, with little or no engagement of the
language network in non-linguistic tasks [@fedorenko2016language] [Marr:A/I]; logical
inference alone recruited frontal "core" regions, though it shared frontoparietal
support areas with linguistic inference [@monti2009boundaries] [Marr:I]; and the
language network is not engaged during formal logical reasoning [@kean2026evidence]
[Marr:I]. The verbal-shadowing result for language as glue [@hermervazquez1999sources]
appeared with incidental learning but not explicit instructions, and not in a larger
room [@ratliff2008language; @hupbach2007spatial]; people with severe aphasia integrated
geometric and landmark cues normally [@bek2010language]; and verbal interference with
adult false-belief reasoning was matched by an equally demanding non-verbal load
[@dungan2012matched] and had no specific effect in a non-verbal cartoon paradigm
[@forgeotdarc2011belief] [Marr:A]. This evidence is replicated across methods and
laboratories for arithmetic, deduction and belief attribution (gap note 15 withdraws an
earlier note's "robust" and "most of the camp"), but most lesion series are small, all
concern adults who had language before injury, and there is lesion counter-evidence for
relational reasoning and single-dimension categorisation [@baldo2010relational;
@lupyan2013linking]. The LoT-first reply is that fluid-intelligence loss tracks
multiple-demand rather than language damage [@woolgar2018fluid], that the
relational-reasoning deficits fit a role for inner speech in maintaining task goals
rather than thought formatted in natural language [@jackendoff1996language], and that
the categorisation effect concerns selecting a dimension, which a label can cue; the
lesion overlap between left temporal cortex and relational reasoning remains
unexplained. The inference from network non-overlap [Marr:I] to format [Marr:A] licenses
only the conclusion that thought does not use the language network's computations, not
that it lacks language-like constituent structure. The Chomskyan reply adds that
dissociation studies test performance, not competence [@watumull2024language].

**Open problem.** Does the association between left temporal lesions and
relational-reasoning deficits survive when task goals are cued non-verbally throughout?
If it does, the inner-speech reply fails; if not, the adult dissociation evidence stands
without this exception.

## Summary

- [Marr:A] The classical strands converge on one algorithmic picture of explicit,
  central human thought (discrete constituents, structure-sensitive processes,
  operations over variables, role–filler binding, hierarchical composition), argued from
  different premises at different levels.
- [Marr:A] On Fodor and McLaughlin's nomological-necessity criterion the systematicity
  challenge is unmet: learned systematicity depends on training regimes, and the one
  peer-reviewed re-test of the leading claim found failures slightly out of
  distribution. Marcus's training-space argument stands apart from the infant
  rule-learning effect, which failed a close multi-laboratory replication.
- [Marr:A/I] The default rule over a variable at the core of words and rules has
  outlasted its associative half (contested inside the rule camp), its procedural-memory
  mapping and the developmental and genetic case for a grammar module; single-mechanism
  researchers contest the dissociation evidence, which has met partial replies.
- [Marr:C→I] Gallistel and King's premise, that cognition needs unbounded access to
  stored quantities, is largely untouched by the critics reviewed here; their conclusion
  of digital, addressable, molecular storage is undemonstrated and contested.
- [Marr:A] LoT formats are best supported for human geometry and sequence
  (description-length fits, additive composition, amodality), though large vision
  networks rival the symbolic model on some shape data and human uniqueness is graded.
  The revival stands or falls on whether its six properties cluster across independently
  identified systems; logical operators are the least secure.
- [Marr:C] Complexity theory formalises the globality half of Fodor's problem, not the
  isotropy half, for abduction, coherence and belief revision, and its limits bind every
  architecture. Nativism versus bootstrapping is stalled at this level for want of a
  shared definition of expressive power.
- [Marr:A/I] Adult dissociations show that arithmetic, deduction and belief attribution
  do not use the language network's computations, not that thought lacks language-like
  constituent structure; lesion counter-evidence on relational reasoning is unexplained.
- [Marr:C/A/I] Several of the tradition's weakest inferences cross levels without a
  stated link: from a computational premise to molecular memory (Section 6), from
  behavioural dissociations to a genetic grammar module (Section 4), from model fit to
  algorithm (Sections 2, 8, 9) and from network non-overlap to format (Section 11).

## Open questions

- Can a trained network be shown, by proof or ablation, to generalise strongly across
  arbitrary changes of its training distribution?
- In a network that generalises systematically, does intervention on a putative role or
  filler subspace selectively abolish generalisation to novel role–filler combinations?
- Does cross-role decoding of the same filler, extending the Frankland and Greene
  paradigm, reveal a code that preserves filler identity across agent and patient?
- In unselected aphasic patients, does a regular-past deficit survive phonological
  matching and extend to plural and third-person *-s*?
- Does the infant rule-learning effect replicate with meaningful stimuli in a
  preregistered multi-laboratory study?
- Can a learned interval be read out from a cell-intrinsic store, independently of
  synaptic connectivity, in a write–read experiment?
- Do the six LoT properties co-occur across independently defined systems more often
  than a null of independence predicts?
- Under matched training on description-length-graded tasks, is the human advantage over
  other primates in spontaneous transfer categorical or one of acquisition rate?
- How many active incoherence constraints does naturalistic belief revision involve, and
  is relevance-sensitive revision, under some formal relevance relation, provably
  intractable or fixed-parameter tractable?
- Can bootstrapping be specified as an algorithm whose output provably exceeds its input
  in expressive power, under a definition both sides accept?
- Does the lesion association between left temporal cortex and relational reasoning
  survive non-verbal cueing of task goals?

## Review log

### Evidence and honesty review

- Section 2: sourced the classical reply on level autonomy to Pylyshyn's strong-equivalence criteria [@pylyshyn1984computation].
- Section 3 thesis: "has survived forty years" replaced by "reformulated for forty years and still contested" (status was stated as settled).
- Section 3: "both replies apply" the nomological criterion softened to what note 20 records (both hold that training-dependent systematicity does not meet the challenge).
- Section 3: restored Griffiths and colleagues' claim that modern networks potentially undermine the classical argument, and added the classical reply to Russin, Griffiths and Pavlick.
- Section 3: Martin and Doumas stated as a simulation plus two behavioural experiments (per abstract), not as bare argument.
- Section 3: Frankland and Greene caveat reworded to "did not report a test" of a common cross-role filler code (full text checked: no cross-role analysis reported).
- Section 4: added the rule camp's residual developmental case (grammatical SLI subgroup) with its unreplicated status [@vanderlely2005domain].
- Section 5: "weak replication record" changed to "mixed"; restored the meta-analysis's own conclusion (statistically robust evidence, per verification record) and the registered-report status of the failed replication.
- Section 6: "widely granted" and "most critics" (no survey) narrowed to "the critics reviewed here"; restored Ryan et al.'s hedge "may be crucial for memory information storage".
- Section 7: Spelke and Kinzler's systems corrected from "agents" to "actions", as in the source abstract.
- Section 8: Li et al. restated with sample (four macaques, four baboons) and the rotation result per the verification record; noted that the crow re-analysis comes from the challenged group and is unanswered; stated that large-network fits weaken the model-comparison diagnostic; qualified the format claim accordingly.
- Section 9: added Ferrigno et al.'s attrition (four of nine baboons tested) and a condition not above chance.
- Table 2: "Conceded" (Griffiths) reattributed to the target article's own note 5; "Accepted in effect" (Chalmers) replaced by "reply not documented", since the reply body was not read.
- Section 10: Invariance thesis flagged as a thesis in the section thesis; added Machery's objection to Carruthers [@machery2008massive]; separated the frame-problem status [@shanahan2016frame] from the review's own negative search claim.
- Section 10: COGITATE result restated with the confirmed predictions and the GNW proponents' actual reply; Wason "replicated" now cites cross-cultural recurrence [@sugiyama2002cross] and notes the single-patient lesion evidence.
- Section 11: added the LoT-first reply to the lesion and categorisation counter-evidence and the unexplained residue [@woolgar2018fluid; @jackendoff1996language]; added a second null on language-specific belief interference [@forgeotdarc2011belief].
- Summary: systematicity, Gallistel and King, Marcus and Dehaene bullets aligned with the corrected section text.
- Spot-checked against abstracts or full text online (OpenAlex, Europe PMC, PMC): Rabagliati et al., Geambașu et al., Goodale and Mascarenhas, Lake and Baroni, Frankland and Greene, Ullman et al. 2005, Woolgar et al., Meteyard et al., Ryan et al., Johansson et al., Varley et al., Li et al., Sablé-Meyer et al. 2021 and 2026, Ferrigno et al. 2020 and 2021, Cesana-Arlotti et al., Pinker 2005, Rich et al.

### Argument, levels and coverage review

- Introduction, Section 11 and Summary: convergence restricted to explicit, central human thought, citing non-recursive LoTs (Section 9) and Carey's iconic core (Section 7); "four questions" corrected to the seven in Table 4.
- Section 1: open problem rewritten as a settleable test (decodable constituents versus intervention on them).
- Section 2: operating rules now count behavioural signatures as algorithmic evidence only when they discriminate between candidate algorithms; task success or model fit alone does not (pitfall 2).
- Section 2: Marr/Poggio passage compressed; the Merge exchange introduced as the camp's own level-crossing case.
- Section 3: smolensky1990tensor retagged A/I to A; tags added for Cummins, Griffiths and colleagues, and Hummel; linking inferences stated for Martin and Doumas and for Frankland and Greene.
- Section 3: modern challenge reorganised so that one classical criterion answers Russin, Griffiths and Pavlick, with neurocompositional computing as the implementational test case.
- Section 3: repetition removed (McLaughlin's explication stated once; concept-nativism corollary left to Section 7).
- Section 3: Frankland caveat extended with a preprint reanalysis finding the role encodings spatially overlapping [@lalisse2021distributed] (note 08, added to sources).
- Section 4: thesis restated to match gap note 18 (algorithmic core survives; associative half contested inside the camp, neuropsychological support from outside); tags added or corrected for tyler2002phonology, yang2016price and McClelland and Patterson.
- Section 4: developmental and genetic argument given its linking inference (selective behavioural dissociation [Marr:A] to genetic module [Marr:I]) and the step at which it fails.
- Section 6: uncited claim about Gallistel's reading of the amnesia result replaced by the chapter's own two-sided analysis; Josselyn and Tonegawa tagged.
- Section 7: level analysis added (objections at C, Carey's evidence at A); thesis now says the dispute is stalled on a definition of expressive power.
- Section 8: pitfall-2 linking sentence added for MDL fits; Planton et al. modality stated; Sablé-Meyer et al. 2022 restated with its two confirming experiments, which ground "additive composition"; Pajot et al. and Sablé-Meyer et al. 2026 tagged A or given a linking inference; Adriano et al. rephrased so the diagnostic does not rest on model comparison.
- Section 9: ferrigno2021reasoning and leahy2020acquisition tagged A; piantadosi2016logical retagged C as an inductive-bias result; ambiguous "They argue" attributed to Quilty-Dunn and colleagues; duplicated cluster-strategy and reply sentences removed.
- Section 10: thesis condensed with the Invariance thesis still flagged as unproven; linking inference added from regional selectivity [Marr:I] to architecture [Marr:A]; Invariance repetition reduced; Carruthers tagged.
- Section 11: Table 4 "How much association?" row corrected (no associative lexicon for Gallistel, Albright and Hayes, Embick and Marantz; an associative memory for Pinker; rules plus statistics for Marcus); language–thought evidence retagged by evidence type (Monti tag added); non-settleable open problem replaced by a lesion test with non-verbal goal cueing.
- Summary: cut from eleven to eight bullets, each a conclusion with its Marr level, including a C/A/I bullet listing the unlinked cross-level inferences.
- Open questions: eleven items, each settleable by an experiment or proof; one added on language and thought.
- Style: prose cut from about 9,750 to about 9,000 words (excluding citation keys and tags) without removing evidence, honesty caveats or any original citation key; Table 1 compressed; prior reviewer's softened phrasings retained.
- Front matter: status set to reviewed.
