---
title: "Classical foundations: the computational theory of mind, the Language of Thought, the algebraic mind and the computational brain"
chapter: "01"
status: reviewed
date: 2026-12-07
sources: ["01", "13", "18", "05", "06", "07", "08", "15", "17", "20", "21"]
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
core cognition an iconic format (Sections 7 and 9). For the core-knowledge strand the
convergence is the chapter's inference, not Spelke's statement: her texts commit her to
abstract core concepts and to composition of core outputs through language, and she
places productive composition in natural language (Section 7). The strands diverge on
seven questions (Table 4), most sharply on how many languages of thought there are,
whether classical computation reaches central cognition, what physically stores a symbol
and how much associative machinery a symbolic mind contains (Chapter 13).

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

**Challenge.** Churchland and Sejnowski keep Marr's three levels of analysis but add
many levels of organisation, from molecules and synapses to maps and systems, and hence
many levels of implementation, each with its own task description, so that "the notion
of the algorithmic level is as oversimplified as the notion of the implementation
level". They grant that an algorithm is formally independent of its implementation "in
that sense, and that sense alone", but hold that neural data constrain theories by
narrowing the search for algorithms, and recommend a "coevolutionary" research strategy
in which work at each level constrains and corrects the others. They also judge
symbol-processing models based on the digital computer "unpromising" as a bridge to
neuroscience, because those models did not relate to what was known of signal
processing in nervous systems [@churchland1988perspectives] [Marr:A/I]. Their linking
claim is epistemic: neural data narrow the search for algorithms, not that an algorithm
cannot be specified apart from its realisation. Piccinini and Bahar argue that neural
computation is *sui generis*, neither digital nor analog, and that theories relying on
non-neural notions of computation should be replaced or reinterpreted
[@piccinini2013neural] [Marr:I], which presses on level autonomy more strongly. The classical response, from Pylyshyn's
criteria, is that strong equivalence is defined over behavioural complexity profiles, so
algorithmic claims stay testable without settling the hardware question
[@pylyshyn1984computation], and that appeals to neural plausibility bear on the
implementation, not the cognitive architecture [@fodor1988connectionism]. Love's
proposal that the algorithmic level is the bridge between behaviour and brain data
(pitfall 2) [@love2015algorithmic] grants, on the chapter's reading, the epistemic point
while keeping the algorithmic level.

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

**Challenges to the argument itself.** Cummins made two arguments
[@cummins1996systematicity; @cummins2012precis] [Marr:A]. First, the systematicity of
thought cannot serve as a datum for the LoT: stated as "anyone who can think that John
loves Mary can think that Mary loves John", it already assumes that thoughts have
language-like structure, and what is patently systematic is language. Second,
systematic capacities abound outside language (whoever can imagine two objects can
imagine them with their locations switched), and since there is, he says, "something to
be said for" explaining a systematic domain by representations that share its
structure, parallel arguments would equally call for structure-sharing representations
of music, space and colour, not only a language-like one.
This characterisation was checked against Johnson's verbatim quotations of the 1996 text
and Cummins's own later précis; the full text was not accessible. Johnson, himself a
critic of the argument, doubts the spatial example: one can imagine a small box inside a
large sphere but not the reverse [@johnson2004systematicity]. Aizawa set the argument
beside explanatory arguments from the history of science and concluded that
connectionism "qua Connectionism" has no explanation of systematicity, but that the
argument "sets such a high explanatory standard that not even Classicism can explain the
systematicity of thought" [@aizawa1997explaining] [Marr:A]; his monograph holds each
systematicity and productivity argument to an explicit explanatory standard and asks how
far classical, connectionist and tensor-product theories meet it
[@aizawa2003systematicity]. Hadley, answering Aizawa's companion critique of Hadley and
Hayward's network [@aizawa1997exhibiting], replied that Aizawa "adopts a standard of
explanation that many accepted scientific explanations could not meet"
[@hadley1997explaining]; if so, the standard defeats neither connectionist nor classical
explanations (the chapter's inference). Johnson argues that the systematicity of
language, on which the argument for thought leans, is unclear or false on any
non-trivial reading [@johnson2004systematicity] [Marr:A]. The symbolic camp answers in
two ways. McLaughlin explicates systematicity so as to show that thought is systematic,
so that any non-classical alternative must meet the challenge
[@mclaughlin2009systematicity] [Marr:A], and Fodor and McLaughlin's criterion makes
systematicity a nomological consequence of constituent structure with
structure-sensitive operations, which on their account a classical architecture meets
[@fodor1990connectionism]; Quilty-Dunn, Porot and Mandelbaum instead move the evidential
weight onto a cluster of other properties and grant that maps can be systematic
(Section 9). No classicist reply addressed to Aizawa's 1997 article was located.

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
human judgements. Positively, role-specific patterns were reported for the agent and the
patient of described events in neighbouring subregions of left mid-superior temporal
cortex: classifiers trained on sentences with four verbs identified agent and patient in
sentences with a withheld verb, role-neutral classifiers for noun identity were at
chance, and the authors suggest the subregions "may function like topographically
defined data registers" [@frankland2015architecture] [Marr:A/I], on the linking
hypothesis that role-specific spatial codes realise role variables. A supplementary
experiment in the same paper replicated the pattern, with weaker selectivity in the agent
region; no replication by another laboratory was located. The paper did not report a
test of whether one filler code generalises across roles, as role–filler independence
requires, and a preprint reanalysis argues that the bindings are distributed and
non-orthogonal, calling the role-selectivity evidence "equivocal"
[@lalisse2021distributed] (preprint), which sits uneasily with separate registers.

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
plus [past], irregulars additionally consulting memorised lists of stems, which they
call "a dual system view"; the lists are organised by phonological similarity and
sensitive to frequency, and what they reject is storage of irregular pasts as unanalysed
wholes [@embick2005cognitive] [Marr:A] (checked against the authors' 2000 draft; the
published comment was not accessible). The exchange runs both ways: the target article
reports that no non-fluent aphasic produced *kep* for *keep* and that two made
stem-reading errors that affix omission cannot explain, results that "pose a challenge
for the view that irregulars undergo morpho-phonological affixation"
[@ullman2005neural] [Marr:A/I], while the draft reads that absence as a prediction of
Distributed Morphology, since readjustment accompanies an overt affix
[@embick2005cognitive]. Ullman and Walenski replied in the same issue
[@ullman2005moving], but the reply's text could not be read and its content is not
reported. Yang's Tolerance Principle fixes each rule's productivity by the number of
exceptions it tolerates [@yang2016price] [Marr:A]. The most direct challenge to the
neuropsychological evidence thus came from single-mechanism researchers and met partial
replies, while challenges from inside the rule camp target the associative half
(whole-form storage of irregulars, in Embick and Marantz's case, rather than memory for
irregulars as such) and the neural mapping (gap note 18 corrects an earlier note here).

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
recursion-only view of the language faculty [@pinker2005faculty; @enard2002molecular].
The premise of recent selection on *FOXP2* in modern humans is now unsupported. Both
derived changes are shared with Neanderthals [@krause2007derived], a reading questioned
on gene-flow and contamination grounds [@coop2008timing], and a reanalysis of global
genomes found no evidence of recent selection, the original signal "appears to have been
due to sample composition" [@atkinson2018evidence] [Marr:I]. A human-derived regulatory
change in intron 8 remains a candidate for a later sweep [@maricic2013recent] [Marr:I],
and ancient selection on the human lineage is neither established nor excluded. The
genetic argument therefore no longer discriminates between piecemeal adaptation and the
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
time between consistent and inconsistent test patterns [@geambasu2023robustness].
ManyBabies 3, a registered-report conceptual replication in 30 laboratories (650 infants
analysed, 5 to 12 months), also found no rule-learning effect, with Bayes factors favouring
the null (BF01 = 29.72 for the rule-learning term) and no rule learning in the subset that
matched the original design; its authors concede that "some unidentified property of our
stimuli or design" cannot be ruled out [@visser2026manybabies]. A preregistered retest of
one participating laboratory's infants about six months later again found no rule
learning, and its authors leave open that the task is not a sensitive or reliable assay
[@wagner2026stability] [corrected by verifier]. No published response from Marcus was
located (Chapter 05); the failures weaken a developmental claim, not the architectural one. Marcus has since applied the same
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
Neuroscience must therefore look for a read/write mechanism. [Marr:C/I] The linking
inference is explicit and runs from the computational level to the implementational
one: an architectural requirement derived from the computation, an addressable
read/write memory, is imposed on the hardware, on the premise that whatever a
computation must store and later read has to be physically realised by a mechanism that
writes and reads it.

Scrub jays recover caches according to what was cached, where and when, avoiding
perishable food after long delays [@clayton1998episodic] [Marr:A], which Gallistel and
King read as bound records written and later read. Gallistel and Gibbon recast
conditioning as the learning of intervals between events and of their reciprocals,
rates, which drive behaviour through decision processes, and set this against the
associative conceptual framework [@gallistel2000time] [Marr:C/A]. Gallistel and Matzel
conclude that the properties of long-term potentiation do not explain the fundamental
properties of associative learning, and argue for a change in the conceptual framework
of research on learning mechanisms [@gallistel2013neuroscience] [Marr:I]. The linking
inference is that if what is learned is a quantity [Marr:C/A], the mechanism must store
quantities [Marr:I]; neither work rejects associative-learning phenomena as data, only
the associative framework as their explanation. Gallistel's "coding question" asks how
spikes carry quantities and write them into engrams; he argues that rate codes are
energetically inefficient and that a coding hypothesis is much easier to formulate for a
cell-intrinsic engram [@gallistel2017coding] [Marr:I]. The empirical anchor is a study
in which cerebellar Purkinje cells of decerebrate ferrets, trained by direct
parallel-fibre stimulation with interneurons blocked, learned an adaptively timed
response without temporally patterned input [@johansson2014memory] [Marr:I]. It has been
extended only within the same group [@johansson2015activation; @jirenhed2017learned]; no
independent replication or dedicated critique was located. Its target is the
network-timing account, in which different granule cells are active at different times
during the conditioned stimulus [@medina2000timing] [Marr:A/I]. Independent laboratories
treat the relative contribution of the two as unresolved [@raymond2018computational],
noting the field's reliance on decerebrate preparations and reporting interneuron
activity in awake mice that "may seem at odds" with the Purkinje result but is "not
mutually exclusive" with it [@tenbrinke2015evolving] [Marr:I]. A model that places the
interval memory in parallel-fibre synapses calls the presence on Purkinje cells of
mGluR7, the receptor the group links to read-out, "highly controversial"
[@mandwal2021biochemical] [Marr:A/I], and an in vitro study from the same line did not observe adaptive timing, which its
authors suggest recording duration may explain [@gornov2026classical] [Marr:I]. On the
group's side stand an earlier finding that one or two mossy-fibre impulses suffice for a
normally timed response [@jirenhed2011time] and, as its reply to network timing, a
passage-of-time model that reproduces the response's invariance to probe structure
[@ricci2023computational] [Marr:I]. Gallistel's sketch of a number code in
polynucleotides rather than plastic synapses is a feasibility conjecture, not a
demonstration [@gallistel2018finding; @gallistel2021physical].

**Challenges.** Dayan's review is verified only in its opening paragraph, which says the
book "coyly forswears a solution of its own, bar the Conradian possibility that
something close to the molecular heart of neurons might be involved"
[@dayan2009neurocomputational]; its further objections could not be checked and are not
relied on here, and its reported doubt that brains display a clean Turing-style
separation of central processor and read/write memory is cited only as an encyclopedia's
characterisation [@rescorla2015computational] [Marr:A/I]. The reply from Gallistel's
side is that the argument concerns what must be stored, a readable quantity, not whether
synapses take part in expressing it; with colleagues he grants that synaptic strength
may govern a memory's "accessibility or retrievability" [@queenan2017research]
[Marr:C/I]. Piccinini and Bahar's *sui generis* view of neural computation blocks direct
inference from digital Turing architecture to neural mechanism [@piccinini2013neural]
[Marr:I], and a recent preprint by Piccinini argues that the evidence supports only a
non-classical LoT encoded non-digitally [@piccinini2025neural]. Engram research offers a
rival reading. In mice under protein-synthesis-inhibitor amnesia, engram cells lacked
synaptic strengthening, yet optogenetic activation still retrieved the memory; retrieval
correlated with retained engram-specific connectivity, and the authors propose that this
connectivity "may be crucial for memory information storage" while strengthened synapses
contribute to retrieval [@ryan2015engram] [Marr:I]. Josselyn and Tonegawa say such
findings "are beginning to define an engram as the basic unit of memory"
[@josselyn2020memory] [Marr:I]. Langille and Gallistel contrast memory as reinstated
activity with memory in intracellular structures [@langille2020locating].

**Responses and convergence.** On the chapter's own reading, for which no response from
Gallistel was located, the amnesia result cuts both ways for him: it supports his
negative premise, that synaptic strength is not the store, but Ryan and colleagues
locate the retained information in connectivity, not inside cells. No direct reply to
the result from the synaptic-plasticity camp was located either; reviews engage it only
in passing, one noting that whether other synapses in the circuit escaped the
protein-synthesis inhibitor "is not yet known" and that believers in synaptic storage
could read the connectivity result as keeping synapses somewhere in the circuit as the
storage units [@abraham2019plasticity] [Marr:I], and a commentary from the
retrieval-failure tradition reads the amnesia as a state-dependent retrieval deficit
[@gisquetverrier2016commentary]. A second answer from the symbolic
camp is that the needed ingredients already exist in neural circuits: Kazanina and
Poeppel propose single cell types in the rodent hippocampal navigation system (border,
object and head-direction cells) as candidate primitives and binding operations for a
neural LoT [@kazanina2023neural] [Marr:A/I], and Frankland and Greene review "distinct,
but complementary" map-like and sentence-like neural representations
[@frankland2020concepts]. The critics reviewed here contest the inference to *digital,
addressable, molecular* storage, not the premise that cognition needs unbounded,
unanticipated access to stored quantities (Chapter 08).

**Open problem.** Is a learned quantity, such as an interval, stored cell-intrinsically
in a readable code? A write–read experiment that alters a putative intracellular
substrate and measures the quantity read back in behaviour would settle it.

## 7. Core knowledge, concept nativism and bootstrapping

**Thesis.** The developmental wing of the tradition adds a claim about origins:
cognition starts from a few innate, domain-specific core systems with characteristic
limits. Whether new primitives can be learned from them divides Fodor from Carey, and
the dispute is stalled chiefly on a definition rather than on data, although Carey
grants that on number it partly turns on what the initial state can express (evidence in
Chapters 05 and 07).

Spelke and Kinzler propose four core systems (objects, actions, number and space), with
a possible fifth for social partners, each domain- and task-specific, shared with other
animals, present in infancy, persistent into adulthood and marked by characteristic
limits [@spelke2007core] [Marr:C/A]. Spelke's monograph lists six domains and holds that
uniquely human knowledge arises by *composing* the outputs of separate core systems
[@spelke2022babies], through the combinatorial semantics of natural language
[@spelke2003makes]. These texts state that core systems capture abstract concepts, that
infants combine numerical magnitudes by operations of addition and subtraction, and that
they see others' actions as goal-directed [@spelke2007core; @spelke2022babies]
[Marr:C/A]; no passage endorsing operations over variables or role–filler binding as
such was located (the 2003 chapter and the monograph's full text were not read).
Counting the core-knowledge strand in the convergence of Section 11 is therefore the
chapter's inference from these commitments, and Spelke places productive composition in
language rather than in a language-independent LoT. Carey distinguishes core cognition,
innate input analysers with conceptual content and, she conjectures, an iconic format,
from explicit conceptual systems, and argues that genuinely new primitives such as the
integer concept are built by Quinian bootstrapping: placeholder symbols such as the
memorised count list acquire meaning from their interrelations and then by analogy and
induction [@carey2009origin] [Marr:A].

Fodor's argument runs the other way. If concept learning is hypothesis formation and
confirmation, the hypothesis must already be expressible, so no learning process can
increase expressive power [@fodor1975language]; lexical concepts lack semantic
structure, so virtually all of them must be innate [@fodor1981present]; and *LOT 2*
extends this to complex concepts and makes acquisition a non-cognitive biological
process [@fodor1998concepts; @fodor2008lot] [Marr:C]. Applied to bootstrapping, the
circularity objection holds that the analogies and placeholder structures it relies on
presuppose the expressive power they are meant to create [@rey2014innate] [Marr:C].
Fodor's 2010 review of *The Origin of Concepts* in the *Times Literary Supplement* could
not be verified, so the objection rests here on his verified works and on Rey. Rips and colleagues argue that bootstrapping's inductive
step cannot pick out the natural numbers over deviant sequences [@rips2006giving]
[Marr:C]. Margolis and Laurence reply that, given a suitable initial representational
system, the induction can yield larger integer concepts without further principles
[@margolis2008learn]. Rey presses the circularity objection but ends ecumenically:
learning can raise the child's psychological, though not semantic, expressive power
[@rey2014innate]. Carey answers three versions of the challenge [@carey2015theories]
[Marr:A]. Analogy needs pre-existing structures, but bootstrapping is extended in time,
so the count list (a placeholder) and enriched representations of one to four are both
built before they are aligned; the induction needs only the ability to subtract one or
two individuals from small sets, not the successor function; and constraints on
induction (Goodman's problem) are everybody's problem, here supplied by the aligned
structures. She also argues that new primitives in a LoT can be learned
[@carey2014learning], Beck that computational constraints can endow initially empty
symbols with new conceptual roles and contents [@beck2017bootstrapping] [Marr:A], and
Weiskopf and Shea change what counts as learning [@weiskopf2008origins;
@shea2011acquiring]. Carey concedes conditionally that her critics could turn out to be
right that the initial state already has expressive power sufficient for arithmetic, in
which case she would no longer claim that this episode increases expressive power,
while adding that they have offered no evidence for it [@carey2015theories]
[Marr:C/A]. The objections concern what a hypothesis space can contain [Marr:C], Carey's
evidence which representations children use and in what order [Marr:A], so
developmental data cannot by themselves settle the issue until both sides share a formal
definition of expressive power, which neither has supplied (Chapter 13); on number, the
dispute also turns on an open empirical question, which logical and numerical resources
are present before the count list is learned.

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

Diagnostics independent of model comparison therefore weigh more, and two still favour a
structural reading of the human effect. Congenitally blind adults show it in touch,
which a visual model cannot explain (a symbolic model also outperformed a visual network
on their data) [@adriano2025sensitivity]; and baboons trained to categorise
perpendicularity and parallelism did not thereby acquire it (a preprint)
[@dighierobrecht2026testing] [Marr:A]. In sequence production, two macaques trained on
repeat and mirror grammars with spatial sequences of lengths 2 and 3 only then produced
mirror-symmetric sequences above chance on untrained length-4 sequences, in rewarded
test blocks; only one monkey was tested on length 5, and only that monkey was trained on
a two-rule program, which it generalised to untrained shapes. Length-4 training (about
10,000 trials per monkey) came after these tests; the paper reports 10,000 to 25,000
training trials before performance reached about 60% correct on length 4, without saying
which trials that range counts. Even after that training the monkeys relied on ordinal
memory, whereas most children aged 5 to 6 learned after five demonstrations by chunking.
The authors note that both grammars tested "may be accommodated by a simple 'stack'" and
conclude that "human uniqueness may lie in the speed and learning strategy"
[@jiang2018production] [Marr:A]; monkeys generalised centre-embedded sequences only with
additional exposure [@ferrigno2020recursive] (Chapter 06).

*The language-of-thought label for the imaging result.* The study's peer review
questions the step from its late parietal and prefrontal signals to a language of
thought. The eLife assessment rates the evidence for shape-regularity representation in
dorsal parietal and prefrontal cortex "solid" but notes that it "does not directly
demonstrate that these circuits overlap with those involved in mathematical reasoning"
[@groen2026elife]. Reviewer #3 judged that calling these representations a distinct
"language of thought" "doesn't seem supportable by the current findings", because a
language combines elements by rule and the study shows geometric elements without
evidence "for combining them into meaningful strings" [@anonymous2026reviewer]
[Marr:A/I]. The authors, answering the first-round reviews, define "symbolic" as relying
on discrete, exact, rule-based features, concede that "the present experiments do not
directly probe this format of a representation" and call the LoT account their
hypothesis [@sablemeyer2026author]; no reply to the revised objection was located, and
the published article still proposes a distinct "language of thought" for shape
[@sablemeyer2026geometric]. The evidence for composition in this programme therefore
comes from the behavioural and MEG studies above, not from this imaging result.

The upshot divides the hypothesis. Its *format* component, that human representations of
geometry and sequence are compressed programs in a recursive language, survives on MDL
fits, additive composition and amodality, though large vision networks now rival the
symbolic model on some human shape data, and on one reviewer's reading the brain-level
shape result gives evidence of discrete geometric features but not of their
rule-governed combination, a format its authors concede they did not probe. Its
*uniqueness* component is best stated as a difference in degree, spontaneity
and use of time; the categorical version is retired pending better non-human tests.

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
[Marr:A]. On the decisive converse test, baboons inferred B when A was false but failed to
infer that B was false when A was true, the pattern of 2.5- to 4-year-olds and of an
inclusive "or" rather than the full syllogism [@gautam2021monkeys]; great apes likewise did
worse on the converse, and their performance broke down once reversed control trials were
added [@jones2025contrasting] (Chapter 04) [corrected by verifier]. Implicit biases respond to logical interventions and argument, which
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
independently defined systems? No such analysis was located: a search of the 312 works
that OpenAlex lists as citing the target article, McGrath and colleagues' commentary or
the authors' reply (screened by abstract or title in December 2026), with a semantic and
a web search, found none, and the nearest item, an
argument that the signature properties of icons cluster in early vision, is
philosophical rather than a statistical test [@quiltydunn2026visual] [Marr:A]. Coding a
fixed set of paradigms on all six and testing against a null of independence would
answer the abductive argument directly; probing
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
and resource-rational proposals, only relocates intractability from the cognitive to
the evolutionary level: finding a tractable modular architecture is itself intractable
[@rich2020how] [Marr:C]; the resource-rational part is reported only as a limit on
that rival framework. Van Rooij and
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
realisation (Table 4). For the core-knowledge strand the convergence is the chapter's
inference: Spelke's texts state abstract core concepts, arithmetic combination of
magnitudes and composition of core outputs through language, not operations over
variables or role–filler binding as such, so the convergence holds for explicit,
language-using adult thought rather than for prelinguistic core knowledge (Section 7).

**Table 4.** Where the classical strands diverge, with the chapter that develops each
debate.

| Question | Position A | Position B | Current status |
|---|---|---|---|
| One LoT or many? | A single amodal Mentalese [@fodor1975language; @fodor2008lot] | Many domain LoTs or a typology [@dehaene2022symbols; @mandelbaum2022problems]; maps as a distinct systematic format [@camp2007thinking] | Open research programme; "many" is ambiguous between many vocabularies over one syntax and genuinely different syntaxes (Chapter 13) |
| Does classical computation reach central cognition? | No: central processes are global [@fodor2000mind] | Yes, with qualifications [@pinker2005mind; @ludwig2008fodor; @samuels2010classical] | General problems intractable for every architecture; parameterisation open (Section 10) |
| What stores a symbol? | Molecular, addressable read/write memory [@gallistel2009memory; @gallistel2017coding] | Engram connectivity or neural-circuit codes [@ryan2015engram; @kazanina2023neural] | Unresolved; no molecular code for a learned quantity demonstrated (Chapter 08) |
| How much association? | Gallistel: none as explanatory framework, conditioning being recast as the learning of intervals and rates that drive decisions, set against the associative framework [@gallistel2000time], and LTP not explaining the properties of associative learning [@gallistel2013neuroscience]; Albright and Hayes: more rules in place of an associative lexicon [@albright2003rules]; Embick and Marantz: grammar plus memorised, similarity-organised, frequency-sensitive stem lists in place of whole-form storage of irregulars [@embick2005cognitive] (checked against the 2000 draft) | An associative memory for irregulars beside a default rule [@pinker1999words]; rules combined with learned statistics [@marcus2001algebraic] | Unresolved (Sections 4 and 6) |
| Analog or discrete formats? | Magnitudes as symbols for reals [@gallistel2000nonverbal] | Analog, iconic or rational-number content [@carey2009origin; @clarke2021number]; perception wholly iconic [@block2023border] | Pluralism widely accepted; the border is disputed [@quiltydunn2020perceptual; @fodor2007revenge] (Chapter 13) |
| Language and thought | A LoT prior to language [@fodor1975language; @gallistel2011prelinguistic] | Language as instrument of thought [@berwick2016why; @watumull2024language]; language as combinatorial glue [@spelke2003makes; @carruthers2002cognitive] | Adult dissociations favour a LoT independent of the language network for reorientation and structure-dependent arithmetic, on convergent but thin evidence that no laboratory has independently replicated; for deduction the evidence is thinner and contested (imaging that other imaging contests, one stimulation study of 15 adults, two aphasic patients given no purely deductive task), with qualifications (below; Chapter 07) |
| Networks: rival or implementation? | Implementation at best [@fodor1988connectionism; @fodor1990connectionism] | Integrated levels [@smolensky1988proper; @smolensky2022neurocompositional] | Turns on whether constituents are causally tokened (Chapter 12) |

The language–thought row needs qualification. Three men with severe agrammatic aphasia
solved recursive, structure-dependent bracket equations [@varley2005agrammatic], and one
further patient with severe aphasia judged and simplified algebraic expressions
[@klessinger2007algebra] [Marr:A]; a review reports that global aphasics retain
arithmetic, logic, theory of mind, music and navigation, with little or no engagement of
the language network in non-linguistic tasks [@fedorenko2016language] [Marr:A/I];
logical inference alone recruited frontal "core" regions, though it shared
frontoparietal support areas with linguistic inference [@monti2009boundaries] [Marr:I];
in healthy adults (23 for the syllogism task) the language network did not respond to
deductive difficulty [@kean2026evidence]; and in 15 healthy adults inhibiting left BA 44
impaired linguistic but not deductive reasoning, a result its authors call "preliminary
causal evidence" [@coetzee2022dissociating] [Marr:I]. The imaging bears on whether the
language network is engaged, and for deduction it is contested (below); only the
stimulation and lesion data test whether it is needed. The lesion evidence for
deduction is thinner: two men with severe agrammatic aphasia performed like age-matched
controls (40 in all) on rule induction and above age norms on matrix reasoning, but no
purely deductive task was given to people with severe aphasia, since the syllogism task
was used only in the fMRI study [@kean2026evidence] [Marr:I]. The authors acknowledge
that the aphasia component "includes only two participants" and that the findings should
be extended to non-verbal, purely deductive tasks; they reply that profound aphasia is
rare, that intact cognition in such cases is "precious and important, even if it comes
from a handful of participants", and that dissociations weigh more than lesion
associations because stroke damage does not respect functional boundaries
[@kean2026evidence]. The imaging evidence is itself contested: content-based syllogisms
recruit a left temporal system [@goel2000dissociation] and a meta-analysis of 28 studies
found a left frontoparietal deductive system including left inferior frontal gyrus
[@prado2011brain], while Monti and Osherson reply that language serves only the initial
encoding of verbally presented premises [@monti2012logic] [Marr:I] (Chapter 07). The
verbal-shadowing result for language as glue [@hermervazquez1999sources] appeared with
incidental learning but not explicit instructions, and not in a larger room
[@ratliff2008language; @hupbach2007spatial], and in a further study only when
instructions were unclear and extraneous visual information was present [@bek2013dual];
people with severe aphasia reoriented using landmark and geometric cues like controls,
even under a concurrent verbal task, in a small lesion series [@bek2010language]
[Marr:A]. For belief attribution the lesion evidence is three single cases of severe
grammatical impairment from two laboratories, two with first-order tasks
[@varley2000evidence; @varley2001severe] and one, PH, with first-order and non-verbal
second-order tasks [@apperly2006intact], and in healthy adults
verbal interference with false-belief reasoning was matched by an equally demanding
non-verbal load [@dungan2012matched] and had no specific effect in a non-verbal cartoon
paradigm [@forgeotdarc2011belief] [Marr:A]. The evidence is therefore of unequal
strength (gap note 15 withdraws an earlier note's "robust" and "most of the camp"), and
no lesion, dual-task or stimulation result for necessity has been independently
replicated. For landmark-geometry reorientation it is
convergent but thin: one small lesion series, and dual-task evidence that is mixed, since
the verbal-shadowing effect appeared in the original study and later only under some
conditions, matched by non-verbal loads. For structure-dependent arithmetic it is also
convergent but thin: one lesion study of three patients, with algebra in one further
case, and imaging of arithmetic in general [@fedorenko2011functional], of algebraic
syntax in one study [@monti2012thought] and of advanced mathematics, whose mathematical
content engaged regions outside the language areas [@amalric2016origins;
@amalric2019distinct], rather than of bracketed arithmetic as such. For formal deduction the direct test of necessity is one stimulation
study of 15 adults, with indirect lesion support from one study of two patients given no
purely deductive task, beside imaging that other imaging studies contest; belief
attribution (three single cases) and algebra (one case) are single-case extensions, not
part of the common claim. Most lesion series are small, all concern adults who had
language before injury, and the claim extends neither to reasoning in general nor to the
retrieval of exact arithmetic facts, which are acquired in a language-specific format
[@dehaene1999sources; @spelke2001language] [Marr:A]. In 107 left-hemisphere stroke
patients, those with aphasia were disproportionately impaired on the relational items of
Raven's matrices, with left temporal and inferior parietal lesions
[@baldo2010relational]; card-sorting performance tracked language comprehension and
naming [@baldo2005problem]; and people with aphasia are selectively impaired on
single-dimension categorisation, in a series of twelve [@lupyan2013linking] [Marr:A/I].
Kean and colleagues' two patients, whose lesions included left temporal cortex, scored
above age norms on matrix reasoning, so two selected cases and a group disagree on one
task family; on gap note 15's reading the open question is why the cases differ from the
group, not why logic differs from matrix reasoning [@kean2026evidence;
@baldo2010relational] [Marr:A/I]. That the relational and card-sorting deficits lie in
verbal working memory or inner speech is the Baldo group's suggestion
[@baldo2015impaired], not a tested account; on it, the deficits fit a role for inner
speech in maintaining task goals rather than thought formatted in natural language
[@jackendoff1996language]. The LoT-first reply is that fluid-intelligence loss tracks
multiple-demand rather than language damage [@woolgar2018fluid], and that the
categorisation effect concerns selecting a dimension, which a label can cue; the lesion
overlap between left temporal cortex and relational reasoning remains unexplained. The
inference from network non-overlap [Marr:I] to format [Marr:A] licenses only the
conclusion that thought does not use the language network's computations, not that it
lacks language-like constituent structure. The Chomskyan reply adds that dissociation
studies test performance, not competence [@watumull2024language].

**Open problem.** Does the association between left temporal lesions and
relational-reasoning deficits survive when task goals are cued non-verbally throughout?
If it does, the inner-speech reply fails; if not, the adult dissociation evidence stands
without this exception.

## Summary

- [Marr:A] The classical strands converge on one algorithmic picture of explicit,
  central human thought (discrete constituents, structure-sensitive processes,
  operations over variables, role–filler binding, hierarchical composition), argued from
  different premises at different levels; for the core-knowledge strand this is the
  chapter's inference, since Spelke places productive composition in language.
- [Marr:A] On Fodor and McLaughlin's nomological-necessity criterion the systematicity
  challenge is unmet: learned systematicity depends on training regimes, and the one
  peer-reviewed re-test of the leading claim found failures slightly out of
  distribution. Aizawa argues that the argument's explanatory standard is so high that
  classicism fails it too, and Hadley that it is a standard many accepted scientific
  explanations could not meet. Marcus's training-space argument stands apart from the
  infant rule-learning effect, which failed a close four-laboratory replication and a
  30-laboratory registered replication (ManyBabies 3) [corrected by verifier].
- [Marr:A/I] The default rule over a variable at the core of words and rules has
  outlasted its associative half (contested inside the rule camp), its procedural-memory
  mapping and the developmental and genetic case for a grammar module; single-mechanism
  researchers contest the dissociation evidence, which has met partial replies.
- [Marr:C/I] Gallistel and King's computational premise, that cognition needs unbounded
  access to stored quantities, is largely untouched by the critics reviewed here; their
  implementational conclusion of digital, addressable, molecular storage, reached by
  imposing on the hardware the addressable read/write memory that the premise requires,
  is undemonstrated and contested, and its empirical anchor, cell-intrinsic interval
  timing in Purkinje cells, comes from one research group, with no independent
  replication located and the contribution of
  network timing treated as unresolved by independent laboratories.
- [Marr:A] LoT formats are best supported for human geometry and sequence
  (description-length fits, additive composition, amodality), though large vision
  networks rival the symbolic model on some shape data, an eLife reviewer judges the
  "language of thought" label for the brain-level shape result unsupported because it
  gives no evidence of rule-governed combination (the authors concede the format was not
  probed), and human uniqueness is graded. The revival stands
  or falls on whether its six properties cluster across independently identified
  systems, which no located study has tested; logical operators are the least secure.
- [Marr:C] Complexity theory formalises the globality half of Fodor's problem, not the
  isotropy half, for abduction, coherence and belief revision, and its limits bind every
  architecture. Nativism versus bootstrapping is stalled at this level for want of a
  shared definition of expressive power and, on number, on what the initial state can
  express, which Carey concedes is open.
- [Marr:A/I] Adult dissociations, convergent across lesion and dual-task or imaging
  methods but thin in each and not independently replicated, indicate that
  landmark-geometry reorientation and structure-dependent arithmetic do not use the
  language network's computations, not that thought lacks language-like constituent
  structure or that language is unnecessary for reasoning in general or for exact
  arithmetic facts. For formal deduction the evidence is contested imaging, one
  stimulation study of 15 adults and two aphasic patients who were given no purely
  deductive task; belief attribution rests on three single cases. Lesion
  counter-evidence on relational reasoning and card sorting is unexplained, and the
  inner-speech account of it is untested.
- [Marr:C/A/I] Several of the tradition's weakest inferences cross levels without a
  stated link: from a computational premise to molecular memory (Section 6), from
  behavioural dissociations to a genetic grammar module (Section 4), from model fit to
  algorithm (Sections 2, 8, 9), from regional shape signals to a language of thought
  (Section 8) and from network non-overlap to format (Section 11).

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
- Does adaptively timed Purkinje-cell learning without patterned input replicate in an
  independent laboratory, in awake animals, with granule-cell timing controlled?
- Do the six LoT properties co-occur across independently defined systems more often
  than a null of independence predicts? (No such analysis was located.)
- Under matched training on description-length-graded tasks, is the human advantage over
  other primates in spontaneous transfer categorical or one of acquisition rate?
- How many active incoherence constraints does naturalistic belief revision involve, and
  is relevance-sensitive revision, under some formal relevance relation, provably
  intractable or fixed-parameter tractable?
- Can bootstrapping be specified as an algorithm whose output provably exceeds its input
  in expressive power, under a definition both sides accept?
- Which logical and numerical resources do children have before they learn the count
  list, and do they suffice to express the integers?
- Does any measure of shape-regularity coding show geometric primitives combined by rule
  into larger expressions, as a language of thought requires, rather than discrete
  features alone?
- Does the lesion association between left temporal cortex and relational reasoning
  survive non-verbal cueing of task goals?
- Do people with severe aphasia perform like controls on non-verbal, purely deductive
  tasks, and do more than two such patients match controls on matrix reasoning? Does
  inhibiting left BA 44 spare deduction in a larger sample in another laboratory, and does
  structure-dependent calculation survive severe agrammatism in an independent series?

## Relation to the semantics and harness (non-evidential)

This section relates the chapter's evidence to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006): it adds no empirical claim and cites only keys used above.
CFS "does not prove that any human, machine, institution or lineage belongs to the
classes defined" (Part 0, "What this document does not claim"), so nothing here confirms
or refutes a CFS definition. Marr tags describe the cited evidence only.

### Bearing on the Claude Fable Semantics

1. **Part XVI, Derivation 9, "Output descriptions do not determine accounts"; Part III,
   "The respect is the query".** Draws on pitfall 2 (Section 2) [@griffiths2023hazards]
   and Section 3's causal-use criterion [@fodor1990connectionism] [Marr:A]. *Analogy;
   supplies a test case.* As fit does not fix an algorithm, "no function of the
   projection" settles an account claim for systems sharing an input–output projection.
   Section 1's open problem (decodable constituents whose intervention leaves behaviour
   unchanged) splits as Part III splits identification from production: "the first
   answer is not the second".
2. **Part XVI, Derivation 3, corollary "what the history reaches".** Draws on Section
   5's training-space argument [@marcus1998rethinking; @marcus2001algebraic] and Section
   3's strong systematicity [@hadley1994systematicity] [Marr:A]. *Analogy only.* For a
   population reading only aspects of changes, history fixes values wherever an aspect
   occurred; what it leaves open "lies at new kinds of change", like generalisation
   outside the training space. Neither text settles whether back-propagation is CFS
   selection or induction (Part IV, "Provenance").
3. **Part IV, "Representation is derived".** Draws on Section 6: what physically stores
   a symbol is contested [@gallistel2009memory; @ryan2015engram] [Marr:C/I]. *Constrains
   (a non-trivial assumption).* Which organization an occurrence instantiates "is
   supplied by the physical module, not by the semantics"; Section 6 leaves that open
   for brains, and CFS inherits the question.
4. **Part X, "Newness".** Draws on Section 7: the Fodor–Carey dispute stalls without a
   shared definition of expressive power [@fodor1975language; @carey2015theories]; Rey
   allows psychological but not semantic gains [@rey2014innate] [Marr:C]. *Supplies a
   test case.* Part X parallels Rey: a notation making known contents tractable "is not
   new content at that grain" but can satisfy (G) at the carrier's grain. (New) measures
   no expressive power, only whether an earlier repertoire content recodes the new one
   at grain ℓ, so (G) does not decide between Fodor and Carey.
5. **Part V, "Why fidelity ranges over every grouping"; candidate CFS-S12.** Draws on
   Table 3 (Section 10): belief revision (most operators) and logic-based abduction sit
   at the polynomial hierarchy's second level [@eiter1992complexity;
   @eiter1995complexity] [Marr:C]. *Constrains use, not definition.* By candidate
   CFS-S12 (awaiting author approval;
   `semantics/spec/01_cfs_strengthening_proposals.md`), deciding (F1) is Π2P-complete,
   the same level. "A claim about tractability carries a resource index" (Part VIII,
   "Recoding").

### Bearing on the harness

6. **`connected_clusters_gamma`, `verify_f1_portfolio`
   (`src/fable_harness/kernel/f1_portfolio.py`, M2; spec 03 §3.2–3.3, §7.3).** Draws on
   the fixed-parameter response (Section 10) [@vanrooij2008tractable] [Marr:C].
   *Supports (motivates a design choice), by analogy.* Cluster factoring confines
   exponential cost to cluster size, and a timeout must "NEVER be coerced" into a
   verdict (§7.3), though the finite fast path ignores the budget (Audit 05, L7-03). The
   treewidth "FPT envelope" (§7.2) is an unproved sketch (Audit 05, L3-04), not
   implemented.
7. **`derive_roles` (`src/fable_harness/kernel/roles.py`, M1), interventional masking of
   candidate CFS-S04 (spec 03 §2.3).** Draws on Sections 1 and 3 (intervention over
   decoding) and pitfall 3 [@jonas2017could] [Marr:I/A]. *Supports; constrains.* This
   follows that preference, yet on its own Collider Trap the rule misses a genuine
   dependence when no edit sets the masking port (Audit 05, L4-03); as with the
   microprocessor (analogy only), available interventions bound what a test finds.
8. **CFS-IR (`src/fable_harness/ir/`, M1; spec 02 §2.1–2.2) and the 12-tool driver
   protocol (spec 02 §3; MCP server pending, M5).** Draws on Sections 1–3 [Marr:A].
   *Supports (motivates a design choice).* By analogy with Section 1, closed sorts and
   node types are processed by form ("closed structural dispatch", spec 03 §1.1).
   Training-dependent systematicity [@lake2018generalization; @goodale2026fodor] and
   Marcus's preprint [@marcus2020next] motivate checking structure outside the model; by
   Derivation 9 ("attribution from emitted text"), a certified IR shows what the model
   emitted, not how it computed.

### Tensions and counter-evidence

- **Complexity (the strongest constraint).** By the unproven Invariance thesis, Section
  10's results bind every architecture [@frixione2001tractable] [Marr:C], the harness
  kernel included. Under candidate CFS-S12, an account whose active components form one
  large coupled cluster (analogy only to Fodor's globality [@fodor2000mind]) may end in
  "timeout" (item 6).
- **Induced systematicity (cuts against).** Metalearning and evidence of symbolic
  structure in large models [@lake2023human; @russin2024frege; @pavlick2023symbols]
  [Marr:A] weaken item 8's motivation; the classical reply (Section 3) concerns
  architecture, not external checking.
- **Relevance (constrains).** Isotropy lacks a formal definition; the frame problem's
  epistemological form threatens classicists [@shanahan2016frame] [Marr:C]. CFS takes
  "what makes a restriction appropriate" as a declared input (Part XIV) and "supplies no
  rule that certifies it" (Part III, "Scope, and a question that can be wrong");
  `ScopeExclusion` (`src/fable_harness/ir/question.py`) stores an uncertified rationale,
  and a post-failure exclusion passes the narrowing guard (Audit 05, L5-03): relevance
  is relocated, not solved.
- **Description length (constrains unclaimed uses).** Description length predicts errors
  and judged complexity (Section 8) [@amalric2017language; @planton2021theory;
  @sablemeyer2022language] [Marr:A], though by pitfall 2 such fits fix an inductive
  bias. CFS separates encoding from content ("Preserving content is not preserving
  tractability", Part VIII, "Recoding"), so a CFS model of human performance would need
  a declared resource index.
- **Clean edits (constrains).** CFS edits replace specified sets of components (Part II,
  "Organizations"); the aphasia confound dispute [@bird2003deficits; @ullman2005neural]
  [Marr:A/I] contests whether a lesion struck one component, so lesions do not map
  cleanly onto edits.
- **False friends.** CFS's derived roles (Part II, "Roles are derived") are input,
  output and observation roles, not role–filler binding [@hummel2011getting;
  @martin2020tensors]; its kinds are edit-signature classes, not Marcus's; ℓ resembles
  levels of organisation [@churchland1988perspectives] (analogy only), not Marr levels.

### Candidate follow-ups for the semantics area

- `semantics/research/`: test whether (New) expresses Fodor's and Carey's positions once
  expressive power is defined.
- `semantics/audit/`: research 02 §6.1 cites [@bylander1991computational;
  @nordh2008what], abduction results in Section 10, for "single-step constraint
  satisfaction" (L3-05); resolve L3-04 and L3-05 before CFS-S12 reaches the author.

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

### Honesty and verification pass (2026-12-07)

- Introduction, Section 7, Section 11 thesis and Summary (R28 check, corrected): the core-knowledge strand's place in the convergence labelled as the chapter's inference; Spelke's verified commitments stated (abstract core concepts, arithmetic combination of magnitudes, composition through language) [@spelke2007core; @spelke2022babies; @spelke2003makes]; convergence limited to explicit, language-using adult thought.
- Section 2 (R10 check, corrected): Churchland and Sejnowski restated from the full text (Marr's levels kept, many levels of organisation and implementation, formal independence conceded "in that sense alone", coevolution as research strategy, epistemic linking claim); hedge "checked only against a generic abstract" removed; classical replies from Fodor and Pylyshyn and Love added.
- Section 3 (R10 check, confirmed): Cummins's two arguments stated (question-begging datum; systematicity outside language calls for structure-sharing representations) with Johnson's doubt about the spatial example and the précis [@cummins2012precis]; hedge "rests on secondary report" replaced by the actual basis of the check.
- Section 3 and Summary (R14 source, added): Aizawa's 1997 thesis that the argument's standard defeats classicism too [@aizawa1997explaining], with Hadley's reply to Aizawa's companion paper [@hadley1997explaining; @aizawa1997exhibiting]; monograph kept for the explanatory-standard treatment; "without auxiliary hypotheses" not used; Fodor and McLaughlin's criterion added as the classical answer; no classicist reply to Aizawa located.
- Section 3 (R15 check, confirmed): Frankland and Greene restated in the common wording (role-specific patterns, held-out-verb generalisation, role-neutral decoding at chance, internal supplementary replication only, no cross-role test reported) and the reanalysis as a preprint calling the evidence "equivocal".
- Section 4 (R62 check, unverifiable): Embick and Marantz restated from the 2000 draft ("a dual system view"; similarity-organised, frequency-sensitive stem lists; rejection of whole-form storage), flagged as draft-based; Ullman and Walenski's reply cited for existence only [@ullman2005moving]; rule-camp challenge narrowed accordingly.
- Section 4 (R17 consistency): FOXP2 stated in the common form (recent-sweep premise unsupported; Coop et al.'s gene-flow and contamination reply; Maricic et al.'s intron-8 candidate; ancient selection neither established nor excluded) [@coop2008timing; @maricic2013recent].
- Section 6 and Table 4 (R16 check, corrected): "learning recast as computation" now cited to Gallistel and Gibbon [@gallistel2000time]; Gallistel and Matzel used only for LTP not explaining associative learning and the call for a new framework; "None" read as "none as explanatory framework"; linking inference stated.
- Section 6 (R09 check, unverifiable): Dayan limited to the verified opening-paragraph quotation; the separation doubt cited only as the encyclopedia's characterisation [@rescorla2015computational]; further objections stated as unchecked; Gallistel-side response added [@queenan2017research].
- Section 6 and Summary (R47 source, added): Purkinje intrinsic-timing result qualified (same-group extensions only; no independent replication or dedicated critique located; network-timing target; independent laboratories treat the granule-cell contribution as unresolved; mGluR7 localisation disputed; in vitro timing not observed) with the Lund group's replies [@medina2000timing; @raymond2018computational; @tenbrinke2015evolving; @mandwal2021biochemical; @gornov2026classical; @jirenhed2011time; @ricci2023computational]; open question added.
- Section 6 (R27 check, corrected): the two-sided reading of the amnesia result labelled as the chapter's inference; no direct synaptic-camp reply or Gallistel response located; passing engagements added [@abraham2019plasticity; @gisquetverrier2016commentary].
- Section 7, thesis and Summary (R08 source, unverifiable): circularity objection kept on Fodor's verified works and Rey, adding [@fodor1981present]; Fodor's 2010 review mentioned in prose as unverifiable and not cited; Carey's three-part reply and conditional concession added [@carey2015theories]; thesis and Summary now note the open empirical question about the initial state; open question added.
- Section 8, Summary and Open questions (R11 source, added): new paragraph with the eLife assessment (mathematics overlap not directly shown) [@groen2026elife], Reviewer #3's objection to the "language of thought" label [@anonymous2026reviewer] and the authors' concession [@sablemeyer2026author]; format component qualified; regional signals to LoT added to the cross-level Summary bullet; open question on rule-governed combination added.
- Section 8 (R44 consistency): Jiang et al. stated in the common form (two macaques, transfer to untrained length 4; length 5 and two-rule embedding in one monkey; children within a few demonstrations).
- Section 9, Summary and Open questions (R26 check, confirmed): "no such analysis was located" stated with the search scope; nearest item [@quiltydunn2026visual] identified as philosophical.
- Section 10 (R58 restore): Rich et al. now include resource-rational proposals, reported only as a limit on that rival framework; the Kwisthout result was already stated.
- Section 11 and Summary (R41 consistency): aphasia evidence restated in the common form (reorientation under verbal load in a small series; normal formal logic; relational Raven's items in 107 patients; card sorting [@baldo2005problem]); inner-speech account attributed to the Baldo group as untested [@baldo2015impaired]; necessity claim limited to reorientation, arithmetic, formal deduction and belief attribution.
- Front matter: notes 06 and 07 added to sources (Carey's reply; Jiang et al. full-text details).
- Length: the additions bring the prose to about 11,200 words (excluding citation keys and tags), above the 9,000-word target; the new challenges, replies and hedges were compressed but not cut.

### Adversarial check of the honesty pass (2026-12-07)

- Section 2 (R10): Churchland and Sejnowski's judgement that digital-computer symbol-processing models are "unpromising" as a bridge to neuroscience restored from the note 01 addendum, so the challenge is stated in full; the repeated Love sentence shortened to a cross-reference to pitfall 2.
- Section 3 (R10): Cummins's structure-sharing premise restored to his own hedge ("something to be said for") instead of "best explained", and "rather than a single LoT" softened to "not only a language-like one", as in the précis.
- Section 4 (R62): the exchange inside the rule camp added from the note 13 addendum: the target's no-*kep* result as a challenge to affixation of irregulars [@ullman2005neural], with Embick and Marantz's draft reading of it as predicted.
- Section 6 (R47, R27): ten Brinke et al.'s "may seem at odds" restored beside "not mutually exclusive"; Gornov et al.'s own explanation (recording duration) added; the Lund side's 2011 finding no longer called a reply to later critiques; Abraham, Jones and Glanzman no longer presented as a synaptic-camp review, and their note that synaptic believers can read the connectivity result as compatible added.
- Section 7 (R08): the circularity objection applied to bootstrapping now carries its source [@rey2014innate] and a tag; Carey's conditional concession reported with her remark that the critics offer no evidence for it.
- Section 8 and Summary (R11): the brain-level shape result attributed to Reviewer #3's reading and the authors' concession, not stated as what the study shows.
- Section 9 (R26): search scope stated as OpenAlex citation links plus a semantic and a web search.
- Table 4 (R16, R62): the "How much association?" cell split by author, so "none as explanatory framework" applies to Gallistel only and Embick and Marantz keep their frequency-sensitive list memory.
- Digest: claim 17 and the recursion verdict attribute the shape-result reading to Reviewer #3 with the authors' concession; the rule-camp entry adds the no-*kep* exchange; the Purkinje entry adds "may seem at odds" and the in vitro authors' explanation; "no independent replication" reworded to "none located".
- Length: these corrections add about 250 words (prose now about 11,450 words excluding citation keys and tags), still above the 9,000-word target.

### Honesty and verification pass, round 2 (2026-12-07)

- S09 (check, corrected), Section 11, Table 4, Summary and Open questions: "patients with severe aphasia perform logic tasks normally" replaced by the full-text result [@kean2026evidence]: two men with severe agrammatic aphasia performed like 40 age-matched controls on rule induction and above age norms on matrix reasoning, and no purely deductive task was given to people with severe aphasia (the syllogism task was used only in the fMRI study, where the language network did not respond to deductive difficulty); the authors' reply on rare cases and dissociations added.
- S09, Section 11: the disagreement between the two patients' above-norm matrix reasoning and the 107-patient relational-matrix deficit [@baldo2010relational] stated as gap note 15 reads it (two selected cases versus a group on one task family); open question added on non-verbal, purely deductive tasks and on matrix reasoning in more than two such patients.
- S09 and S17, Section 11: with the deduction claim now resting partly on imaging, the contested imaging literature added in brief [@goel2000dissociation; @prado2011brain] with Monti and Osherson's reply [@monti2012logic] (Chapter 07); inhibition of left BA 44 sparing deduction added [@coetzee2022dissociating].
- S13 (consistency), Section 8: Jiang et al. restated in the verifier's resolution (repeat and mirror grammars trained at lengths 2 and 3 only; above-chance transfer to untrained length 4 in rewarded test blocks; length 5 and a two-rule program in one monkey; about 10,000 length-4 training trials per monkey after the tests; 10,000 to 25,000 trials before about 60% correct on length 4, of unspecified scope; ordinal memory persisting while children chunk; the authors' note that a simple stack may accommodate both grammars). "Trained ... over 10,000 to 25,000 trials transferred" removed as wrong in order.
- S17 (consistency), Section 11: "replicated across methods and laboratories for reorientation, arithmetic, formal deduction and belief attribution" replaced by the verifier's tiers: replicated for landmark-geometry reorientation and structure-dependent arithmetic; formal deduction on contested imaging, one stimulation study and one two-patient lesion study; belief attribution (two single cases [@varley2000evidence; @apperly2006intact], with the healthy-adult dual-task nulls) and algebra (one case [@klessinger2007algebra]) as single-case extensions outside the common claim.
- S17, Section 11: scope now excludes the retrieval of exact arithmetic facts as well as reasoning in general [@dehaene1999sources; @spelke2001language]; Varley et al. stated as three patients; a further conditional shadowing failure added [@bek2013dual]; Fedorenko and Varley marked as a review.
- S17, Table 4 and Summary: the language–thought status and Summary bullet restricted to reorientation and structure-dependent arithmetic as replicated, with deduction on thinner evidence and belief attribution on two single cases.
- S06 and S08 (not verified in round 2): no change, as instructed; the Gallistel and King network-model critics and the Raymond and Medina characterisation stay as they were.
- Digest: claim 20 split by tier with strength labels, the recursion and truth-preserving verdicts corrected, a challenge entry on the two-patient aphasia evidence with the authors' reply, and an open question added.
- Length: these changes add about 480 words (prose now about 11,900 words excluding citation keys and tags), above the 9,000-word target, because each qualification, challenge and reply is required by the honesty clause.

### Adversarial check of the round-2 pass (2026-12-07)

- Section 8 (S13): "length 5 and a two-rule program were tested in one monkey" corrected to the verifier's statement (only monkey G was tested on length 5, and only it was trained on the two-rule program, which it generalised to untrained shapes); "Even then" made explicit as after the length-4 training.
- Section 11 (S17): the arithmetic tier no longer says "replicated across methods and laboratories" without an imaging citation; it now names its basis as in the verifier's statement (one lesion study of three patients, with imaging of advanced mathematics from another laboratory [@amalric2016origins; @amalric2019distinct]), and the reorientation tier names a small lesion series and dual-task studies from more than one laboratory.
- Section 11 (S09): Kean et al.'s own limitation ("includes only two participants"; findings to be extended to non-verbal, purely deductive tasks) added before their reply; "like 40 age-matched controls" restated as "like age-matched controls (40 in all)", since the controls were split across rule sets; Klessinger's case stated as a patient with severe aphasia and the belief-attribution cases as severe grammatical impairment, as their records describe them.
- Table 4: the deduction clause now lists contested imaging and the stimulation study beside the two patients.
- Digest: claim 20 cites the arithmetic imaging and labels deduction contested on the imaging side; the two-patient challenge entry is retitled to the aphasia evidence, adds the authors' acknowledgement, and separates Monti and Osherson's reply from the contested imaging it answers; the truth-preserving verdict marks the imaging as contested; the recursion verdict says "generalise centre-embedded sequences", as the chapter does.

### Honesty and verification pass, round 3 (2026-12-07)

- T02 (consistency), Section 11: "It is replicated for landmark-geometry reorientation ... and for structure-dependent arithmetic" replaced: no line has been independently replicated; reorientation rests on one small lesion series and mixed dual-task evidence (the shadowing effect appeared in the original study and later only under some conditions, matched by non-verbal loads); structure-dependent arithmetic on one lesion study of three patients, one algebra case and imaging of arithmetic in general (`fedorenko2011functional`, added) and of advanced mathematics, not of structure-dependent arithmetic as such (note 15, Round 3, T02).
- T02, Summary and Table 4: "Replicated adult dissociations" replaced by "convergent ... but thin ... not independently replicated"; the Table 4 status says the same.
- T01 (consistency), Section 11: the stimulation result now carries its sample (15 healthy adults) and the authors' "preliminary causal evidence"; a sentence states that the imaging shows non-engagement and only the stimulation and lesion data test necessity; the deduction tier names the stimulation study as the only direct test.
- T04 (check), Section 11, Summary and digest: belief attribution now rests on three single cases from two laboratories (`varley2000evidence`, `varley2001severe`, added, and `apperly2006intact`), second-order in PH only, instead of "two single cases".
- Open questions and digest: added independent, larger tests of the stimulation and agrammatic-arithmetic results.
- Digest: claim 20's status for arithmetic and reorientation changed from "Replicated with caveats" to "Convergent but thin; not independently replicated", the stimulation sample added, and belief attribution given as three single cases.
- Sync stage (residual of the adversarial check), digest claim 20: "imaging of advanced mathematics, not of structure-dependent arithmetic as such" now lists, as Section 11 does, imaging of arithmetic in general, of algebraic syntax in one study (`monti2012thought`) and of advanced mathematics, not of bracketed arithmetic as such.

### Adversarial check, round 3 (2026-12-07)

Independent check of the round-3 fix to group A (items T01, T02 and T04; LLM-assisted).

- T01, Section 11: "The imaging shows that the language network is not engaged" stated contested imaging as settled; it now says the imaging bears on engagement and, for deduction, is contested, and that only stimulation and lesion data test necessity.
- T02, Section 11: "no line has been independently replicated" was too broad, since non-engagement of the language network by arithmetic and mathematics is found across laboratories; it now says no lesion, dual-task or stimulation result for necessity has been independently replicated.
- T02, Section 11: the arithmetic tier omitted the one imaging study of algebraic syntax (`monti2012thought`), the closest imaging test of structure-dependent calculation; it is now cited, and the contrast is with bracketed arithmetic as such (no deflation of the imaging line).
- Checked without change: the T04 count (three single cases, two laboratories; first-order theory of mind in SA and MR, first-order and non-verbal second-order false belief in PH, as Apperly et al. 2006 describe PH as "a third" case after Varley and colleagues' two); the stimulation sample and quotation against the full text of `coetzee2022dissociating` (Europe PMC PMC9856203: N = 15, "preliminary causal evidence", "larger and more diverse sample"); every key cited in the round-3 additions is verified in `references.bib`.

### Editorial pass (2026-12-08)

- E15, Section 6: the arrow tag [Marr:C→I] replaced by the protocol's combined form [Marr:C/I]; the linking inference is now stated in words (the addressable read/write memory that the computation requires is imposed on the hardware, on the premise that what a computation must store and later read has to be realised by a mechanism that writes and reads it).
- E15, Summary: the Gallistel and King bullet's [Marr:C→I] replaced by [Marr:C/I]; the bullet now names the premise as computational and the conclusion as implementational and states the link between them.
- Digest: the four [Marr:C→I] tags (thesis, key claim 14, the discreteness and addressable-memory verdicts) replaced by [Marr:C/I] with the link stated.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group C (item E15; LLM-assisted).

- Checked without change: no arrow-form Marr tag remains in the chapter or digest; the Section 6 and Summary tags are [Marr:C/I], each with the linking inference stated in words (the addressable read/write memory the computation requires is imposed on the hardware), matching the protocol's combined form; the four digest conversions state the same link.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

Adversarial check of the relation section, 2026-12-08 (LLM-assisted).

- Item 1: Section 1's decode-versus-intervene problem re-anchored to Part III, "The respect is the query" (identification versus production), which fits it better than Derivation 9's two-system case; the reaction-time aside dropped.
- Item 2: the phrase "a population that reads aspects of its inputs" is Part 0's (grievance 3), not Derivation 3's; replaced by a paraphrase of the corollary.
- Item 4: the Rey parallel now quotes Part X, "Newness" (a tractability-making notation is "not new content at that grain" but can satisfy (G) at the carrier's grain).
- Item 5: the Π2P-completeness of deciding (F1) attributed to candidate CFS-S12 in spec 01; the Invariance clause moved to Tensions.
- Item 6: spec sections corrected to spec 03 §3.2–3.3 and §7.3; L7-03 (the finite fast path in `verify_f1_portfolio` ignores the budget) now cited here; the treewidth envelope marked as not implemented (L3-04).
- Item 8: "model-driven kernel" replaced by the 12-tool driver protocol (spec 02 §3; MCP server pending, M5); the metalearning counter-evidence moved to Tensions; Derivation 9's "attribution from emitted text" added as a limit on what a certified IR shows.
- Tensions: new first item names the strongest constraint (Section 10's complexity results under the Invariance thesis, with candidate CFS-S12); the induced-systematicity counter-evidence gets its own item.
- Tensions, relevance: Audit 05 L5-03 cited (a post-failure `ScopeExclusion` passes the narrowing guard).
- Tensions, description length: the claim about "a model of human explanation" overreached (Section 8 concerns sequence and shape encoding); restated as a constraint on uses CFS does not claim, anchored to Part VIII, "Recoding".
- Tensions, clean edits: "(K) presupposes declared edits" replaced by Part II's replaced-component sets and stated consequence; tag for `ullman2005neural` aligned with the evidential part ([Marr:A/I]).
- Follow-ups: the Derivation 3 item dropped for length; the closing sentence dropped. The section stays within 1,000 words; nothing outside the section and this log changed.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `geambasu2023robustness`: lead 10, corrected: added ManyBabies 3 (visser2026manybabies) and Wagner follow-up (wagner2026stability) to Section rule-learning and to summary bullet; chapter had only the four-lab replication, while note 05 records the 30-lab registered null (honesty clause).
- 2026-12-18, `ferrigno2021reasoning`: lead 11, corrected: added the converse-test failure (gautam2021monkeys) and great apes' reversed-control breakdown (jones2025contrasting) after the baboon disjunctive-syllogism claim; note 04 records them as the decisive challenge.
- 2026-12-18, `geambasu2023robustness`: follow-on, digest 01 item 13 and its rule-learning challenge brought level with lead 10's correction (visser2026manybabies, wagner2026stability, the authors' concessions).
- 2026-12-18, `ferrigno2021reasoning`: follow-on, digest 01's criteria verdict now adds the baboons' converse-test failure (gautam2021monkeys), as in lead 11's correction.
