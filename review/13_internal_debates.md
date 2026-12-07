---
title: "Internal debates of the symbolic camp"
chapter: "13"
status: draft
date: 2026-12-07
sources: ["13", "18", "14", "15", "16", "17", "21", "01", "02", "05", "06", "07", "08", "09", "12", "20"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Internal debates of the symbolic camp

## Introduction

Every position examined in this chapter accepts the four commitments that define the
symbolic tradition (Chapter 00): discrete symbols whose causal role depends on their form,
rules that apply to variables, the binding of fillers to roles without loss of identity,
and hierarchical composition. The disagreements begin one step further on. How many
symbolic systems does a mind contain, and how do they exchange information? Which are
innate, and can learning add new primitives? Is natural language the medium of human
thought, its constructor or only its outlet? Are the symbols of memory written in molecules
or in circuits? Do networks that come to behave systematically vindicate the classical
claim or undermine it?

The chapter defends three claims. First, most of these debates are no longer about
*whether* cognition is symbolic but about the number, format and interfaces of symbolic
systems. Second, a large share of the remaining disagreement arises when an argument
pitched at one of Marr's levels is answered with evidence from another: a
computational-level claim about which function is computed is met with implementational
evidence about where it is computed, or an implementational simplicity is read as a
computational one. Where this happens the chapter says so and states the linking
inference. Third, the research notes on which the chapter rests record a status line for
each debate, and several of those lines are contradicted by evidence gathered elsewhere,
mostly in the gap-research notes. Where that happens the chapter follows the evidence and
says so. The corrections concern the empirical status of the social-contract effect
(§2.4), the comparative evidence for many languages of thought (§7), the robustness of the
language–thought dissociations and the claim that the camp has moved toward a
language-independent language of thought (§8), the place of the mental-logic versus
mental-models debate (§8.3), the infant evidence for algebraic rules and the sources of
the challenges to the dual-route model of inflection (§10), and the replies to
meta-learned systematicity (§11).

Each section states a thesis and then gives the positions and their proponents, the
landmark exchange, the strongest evidence, the stakes and their Marr level, what would
decide the issue and its present status. Table 13.3 (§12) maps all the debates.
Single-mechanism network models and associative learning theories enter only as the
targets of the refutations at issue (charter §4.1). The global neuronal workspace enters
only as a candidate domain-general broadcast medium, not as a theory of consciousness.
Where a source pairs a language-of-thought model with an inference framing that the
charter excludes, only its structural claims are reported.

Abbreviations used throughout: LoT, language of thought; FLN and FLB, the faculty of
language in the narrow and broad sense; ANS, approximate number system; MD,
multiple-demand (network); GNW, global neuronal workspace; NL, natural language.

## 1. Architecture (I): Fodor's globality argument and the complexity of central processes

**Thesis.** Fodor argued that belief fixation is global and therefore beyond classical
computation. The argument has since been partly formalised, and the formal results turn
its moral around. Well-defined global problems are intractable for *every* architecture,
so they tell no more against a classical central system than against massive modularity,
a global workspace or a network. What remains open is an empirical question: are the
parameters that confine the intractability small in real cognition?

### 1.1 Positions and the landmark exchange

In *The Modularity of Mind*, Fodor divided the mind into transducers; *input systems*
(perception and sentence parsing) that are domain-specific, mandatory, fast,
*informationally encapsulated* (unable to consult most of what the organism believes),
shallow in output and subject to characteristic breakdowns; and *central systems* for
belief fixation, which are "Quinean" (the confirmation of a belief depends on the whole
belief system) and "isotropic" (anything may be relevant to anything)
[@fodor1983modularity] [Marr:A]. In *The Mind Doesn't Work That Way* he argued that
classical computation is sensitive only to local, syntactic properties of
representations, whereas abductive belief fixation depends on global properties such as
simplicity and conservatism relative to a whole theory. Massive modularity cannot rescue
the computational theory, he added, because something domain-general must still route
each input to the right module (the "input problem") [@fodor2000mind] [Marr:C/A]. The
argument crosses levels: a computational-level claim about the function that belief
fixation computes (one whose value depends on the whole belief set) is joined to an
algorithmic-level claim about what classical processes can access (local syntax).

*Massive modularity* is the hypothesis that the mind, central cognition included,
consists largely or wholly of specialised computational systems. Pinker described the
mind as "a naturally selected system of organs of computation"; answering Fodor, he
denied that his computational claim commits him to a Turing-machine architecture, argued
that Fodor equates abduction with the cumulative achievement of science rather than with
common sense, and held that evolution does constrain theories of mind. Fodor replied in
the same issue and kept his objections [@pinker1997mind; @pinker2005mind;
@fodor2005reply] [Marr:C/A]. Evolutionary psychology supplied the adaptationist argument
for content-specific mechanisms [@tooby1992psychological]. Sperber extended modularity to
central thought, with a metarepresentational module, and argued that flexibility emerges
from context-sensitive competition among modules for resources [@sperber1994modularity;
@sperber2005modularity] [Marr:A]. Barrett proposed an "enzymatic" architecture in which
specialised devices pick items from a common pool by template matching and return their
products to it; Barrett and Kurzban argued that many anti-modularity arguments attack
properties, such as rigid encapsulation, that modularists never required
[@barrett2005enzymatic; @barrett2006modularity] [Marr:A]. Carruthers made natural-language
sentences the medium that integrates the outputs of conceptual modules; Machery argued
that this does not explain the flexibility of content, and Carruthers replied to him and
to other critics [@carruthers2003fodor; @carruthers2006architecture; @machery2008massive;
@carruthers2008fodor] [Marr:A].

Between the poles, Samuels's "Library Model", in which a domain-general processor
operates over innate, domain-specific bodies of information, fits the evolutionary
arguments as well as massive modularity does [@samuels1998evolutionary] [Marr:A]. Fodor's
argument has also been attacked from inside the classical camp. Ludwig and Schneider
argue that its official form is self-defeating and that a reconstructed version is
unsound; Samuels argues that the problems of cognitive relevance are not special
difficulties for classical computation; and Schneider builds a language of thought with a
computational central system modelled on the global workspace [@ludwig2008fodor;
@samuels2010classical; @schneider2011language] [Marr:C/A]. Pietraszewski and Wertz go
further: they call the massive-modularity debate ill-posed, because Fodorian modularity is
an intentional-level construct while evolutionary psychology's modules are
functional-level descriptions of mechanisms [@pietraszewski2022why] [Marr:C/A].

### 1.2 What the complexity results show

The *frame problem* began as a technical problem in logic-based artificial intelligence:
how to state the effects of an action without listing all its non-effects
[@mccarthy1969philosophical]. Dennett recast it as the epistemological problem of how a
system determines what is relevant to update [@dennett1984cognitive]; Pylyshyn's collection
placed the versions side by side [@pylyshyn1987robot]; and Fodor used it to support the
isotropy of central processes [@fodor1983modularity; @fodor1987modules; @fodor2000mind].
The technical problem is widely regarded as solved and the epistemological one is not,
and there is no complexity proof of the frame problem as such [@shanahan2016frame]
[Marr:C].

There are, however, proofs for the well-defined problems that a "global" belief-fixation
process would have to solve. *Computational complexity theory* classifies problems by how
the resources needed to solve them grow with input size; a problem is *intractable* when no
polynomial-time algorithm solves it unless P = NP (or a related conjecture fails). Table
13.1 collects the results.

Table 13.1. Complexity of the central problems behind the globality argument [Marr:C]

| Problem | Result | Tractable cases | Sources |
|---|---|---|---|
| Abduction: the most plausible composite hypothesis that explains all the data | NP-hard; main sources are incompatible hypotheses, cancellation between hypotheses and the maximum-plausibility requirement | A restricted class | [@bylander1991computational] |
| Logic-based abduction over propositional theories | Complete for the second level of the polynomial hierarchy under basic minimality criteria; prioritisation raises some versions to the third | Essentially only when the knowledge-base language cannot express both causal links and conflicts between hypotheses; parameterised maps exist | [@eiter1995complexity; @nordh2008what; @fellows2012parameterized] |
| Belief revision and update: does a formula follow from the revised base? | Π2P-complete for most operators analysed; Dalal's operator lower | Horn bases (most operators); small updates (model-based operators) | [@eiter1992complexity] |
| Coherence as constraint satisfaction | NP-hard, by reduction from MAX-CUT | Polynomial with positive constraints only; fixed-parameter tractable in the number of negative constraints | [@thagard1998coherence; @millgram2000coherence; @vanrooij2003tractable] |
| Truth-table test of consistency | 138 logically independent beliefs could not be checked in the history of the universe | "Minimal" rationality: avoid blatant, not all, inconsistency | [@cherniak1984computational; @cherniak1986minimal] |

Three conclusions follow. First, the results formalise "globality" for specific
problems. If belief fixation computes any of these functions over unrestricted inputs, no
algorithm computes it in polynomial time unless P = NP or the polynomial hierarchy
collapses; Fodor's argument becomes a family of conditional theorems [Marr:C]. "Isotropy"
is not formalised, because relevance has no agreed formal definition [Marr:C].

Second, the results bind every architecture. By the *invariance thesis* (widely accepted,
though a thesis rather than a theorem) complexity classifications hold up to a polynomial
factor across reasonable machine models, neural networks included, and a polynomial number
of parallel processors cannot turn an exponential cost into a polynomial one
[@frixione2001tractable; @vanrooij2003tractable] [Marr:C]. Haselager and van Rappard argue
on independent grounds that the frame problem arises for network models as it does for
classical ones [@haselager1998connectionism] [Marr:A]. Samuels argues that tractability
gives no reason to prefer massive modularity to an architecture with a general processor,
and Rich and colleagues prove that massive modularity, like adaptive-toolbox proposals,
only relocates intractability from the cognitive to the evolutionary level, since finding a
tractable modular architecture is itself intractable [@samuels2005complexity;
@rich2020how] [Marr:C]. A related result limits acquisition rather than run-time: learning
from data a bounded-size program that behaves human-like non-negligibly better than
chance is intractable even under idealised conditions unless NP ⊆ BPP, although the
learned program itself may run in polynomial time [@vanrooij2024reclaiming] [Marr:C].

Third, the parameterised *tractable-cognition thesis* (a capacity is tractable if its
super-polynomial cost can be confined to parameters that are small in the inputs the
system actually meets) turns Fodor's pessimism into a measurable question
[@frixione2001tractable; @vanrooij2008tractable; @vanrooij2019cognition] [Marr:C]. For
coherence the parameter is the number of incoherence relations active in a revision; for
abduction it is whether the belief base expresses both causal chains and conflicts; for
revision it is Horn form and the size of the update.

**Challenges and responses.** The workspace answer to Fodor holds that relevance is
assessed in parallel by specialists competing for global broadcast, so that no serial
search of the belief base is needed [@shanahan2005applying] [Marr:A]. It is an
algorithmic proposal. Because the theorems are computational-level and architecture
invariant, its tractability for whatever function it computes still has to be shown;
parallel assessment does not by itself escape a computational-level bound. This is an
inference from the formal results, not a published refutation. A defender of Fodor can
reply that the theorems concern exact solutions to idealised problems, while his worry
concerned relevance itself; no complexity result was located for a model of belief
revision that builds in a relevance relation.

**Status and open problem.** The research note on these debates listed as a decisive test
"a tractable classical algorithm for relevance-sensitive belief revision over a realistic
belief base, or a proof that none exists". The formal literature half-decides it: for the
general problems there is no tractable exact algorithm for any architecture unless P = NP.
The open half is empirical and formal: whether real belief revision stays inside tractable
parameter ranges, and whether a relevance relation can be defined for which
relevance-sensitive revision is provably intractable or provably fixed-parameter
tractable.

## 2. Architecture (II): the empirical tests of modularity

**Thesis.** The empirical record supports a mixed architecture: specialised systems at the
input level, and probably for some content domains, alongside a domain-general network.
The developmental and genetic evidence once offered for innate, grammar-specific modules
has weakened markedly; encapsulation is graded by processing stage rather than a property
of a whole input system; and the best-known evidence for content-specific central modules
establishes a replicated effect but not the module.

### 2.1 What dissociations can show

The main empirical route to modules is the *double dissociation*: one patient group
impaired on task X but not task Y, another the reverse. The inference to separable
components requires that damage subtract components without creating new processes and
that the remaining system be transparent to the damage [@shallice1988neuropsychology]
[Marr:A]. Coltheart defines a system as modular "when and only when it is domain-specific",
leaving Fodor's other properties, innateness among them, as separate empirical questions
for each proposed module [@coltheart1999modularity] [Marr:A]. A network simulation showed
that a double dissociation can follow damage to a system without separate modules
[@plaut1995double]; this is the target model. Van Orden and colleagues argue that inferring
modules from dissociations presupposes modularity [@vanorden2001double]; Davies replies that
the inference is to the best explanation, not a deduction, and that lesion location and
converging methods raise its force [@davies2010double] [Marr:A]. Marcus adds that partly
overlapping deficits are what modules derived from shared ancestral modules ("descent with
modification") predict, so overlap refutes only modules that owe nothing to one another
[@marcus2006cognitive] [Marr:A/I]. In all these cases the linking inference runs from a
lesion–behaviour pattern [Marr:I] to separable computations [Marr:A], and its validity
depends on the assumptions just listed.

### 2.2 Developmental dissociations and the grammar module

In the 1990s the strongest case for an innate grammar module was a developmental double
dissociation: grammar impaired with intelligence spared in specific language impairment
(SLI), grammar spared with intelligence impaired in Williams syndrome (WS). Neither half
survives in its original form [Marr:A].

*The KE family.* Gopnik described a "feature-blind" grammar in a three-generation family
with inherited dysphasia, argued that affected members learned inflected forms as
unanalysed items, and linked the disorder to a single dominant gene [@gopnik1990feature;
@gopnik1991familial]. Affected members failed to produce overregularisations or novel
regular pasts but produced novel irregularisations, which Ullman and Gopnik read as a
deficit of rules compensated by memory [@ullman1999inflectional] [Marr:A]. Vargha-Khadem
and colleagues found that the phenotype "transcends impaired generation of syntactical
rules", with a striking articulatory impairment and intellectual and orofacial praxic
deficits, so that the family "provides no support for the existence of 'grammar genes'"
[@varghakhadem1995praxic] [Marr:A]. Affected members and adult stroke aphasics had
remarkably similar profiles, and the authors suggest a common impairment in sequencing
movement or in procedural learning [@watkins2002behavioural] [Marr:A]; affected members
show structural and functional abnormalities in motor and speech regions including the
caudate nucleus [@varghakhadem2005foxp2] [Marr:I]. The causal mutation lies in the forkhead
domain of FOXP2 [@lai2001forkhead], which Marcus and Fisher treat as an entry point into
the cascades that contribute to speech and language, not as a gene for grammar
[@marcus2003foxp2] [Marr:I].

*Specific language impairment.* Ullman, himself a dual-route theorist, proposed that SLI is
not specific to language: his procedural deficit hypothesis attributes it to abnormal
fronto-basal-ganglia procedural memory that affects grammar and non-linguistic skills
alike [@ullman2005specific; @ullman2020neurocognition] [Marr:A/I]. Van der Lely argues
that SLI is heterogeneous and that one subgroup, grammatical SLI, has a deficit specific
to grammar. Her evidence is a boy with normal auditory and nonverbal performance and a
severe grammatical impairment, children who lacked the regular-over-irregular advantage,
an ERP abnormality selective to syntactic violations, and cross-modal priming at the verb
rather than at the gap of wh-questions [@vanderlely1998evidence; @vanderlely2001past;
@vanderlely2005domain; @fonteneau2008electrical; @marinis2007online] [Marr:A]. In 173 twin
pairs, deficits in verb tense marking and in phonological short-term memory were each
heritable but showed minimal overlap [@bishop2006distinct] [Marr:A/I]. That shows
separable heritable components, not a grammar module; Bishop concludes that most SLI has a
multifactorial basis [@bishop2006what], and the CATALISE consensus replaced "SLI" with
"developmental language disorder", dropping the nonverbal-discrepancy criterion
[@bishop2017phase].

*Williams syndrome.* Clahsen and Almazan reported four children with WS whose syntax and
regular inflection were intact while their irregulars were error-prone, the mirror image
of SLI [@clahsen1998syntax; @bellugi2000neurocognitive] [Marr:A]. The irregular deficit
did not replicate in 21 participants once verbal mental age was controlled
[@thomas2001past] [Marr:A], and reviews conclude that syntax, morphology and pragmatics in
WS are no better than nonverbal ability predicts [@karmiloffsmith1997language;
@brock2007language]. What survives is narrower but still significant: individuals with WS
know scope, c-command and De Morgan's laws, falling slightly below mental-age controls only
on the relation between them, and reflexive binding is intact while pronoun constraints
and raising are delayed [@musolino2010uncovering; @perovic2007complex] [Marr:C/A]. These
are structure-dependent principles developing in a population of low general ability.
Karmiloff-Smith's developmental critique adds that WS infants show the reverse of the
adult profile, so adult end states do not reveal infant starting states
[@paterson1999cognitive]; that inferring modules from developmental deficits needs a
"residual normality" assumption that is often violated [@thomas2002developmental]; and
that modules emerge by "modularisation" from domain-relevant biases
[@karmiloffsmith1992beyond; @karmiloffsmith1994precis; @karmiloffsmith1998development]
[Marr:A].

*Verdict.* The two cases most cited for a grammar module in the 1990s no longer support a
double dissociation between grammar and general intelligence. The residual developmental
case consists of a contested grammar-specific subgroup, separable heritable components and
the preserved but delayed structure-dependent principles of WS. None is a clean double
dissociation. The genetic leg is discussed in §3.

### 2.3 Encapsulation of the parser

Fodor's paradigm input module was the sentence parser, which gives the encapsulation
question a second test domain besides vision. For vision, Pylyshyn argued that early
vision is cognitively impenetrable, Firestone and Scholl judged none of hundreds of
claimed top-down effects compelling once a few pitfalls were controlled, and Mandelbaum
identified the perception–cognition border with the modularity border
[@pylyshyn1999vision; @firestone2016cognition; @mandelbaum2018seeing] [Marr:A]. Language
gives a more graded picture [Marr:A]. Cross-modal priming showed both meanings of an
ambiguous word facilitated immediately after it, even in a biasing context, with only the
appropriate meaning active a few syllables later [@swinney1979lexical]; context could make
access selective when it primed a salient feature of the dominant meaning, or reorder the
availability of meanings without preventing access [@tabossi1988accessing;
@duffy1988lexical]. For syntax, the two-stage "sausage machine" and eye-movement evidence
for minimal attachment and late closure [@frazier1978sausage; @frazier1982making], and
garden paths on reduced relatives regardless of the animacy of the head noun
[@ferreira1986independence], supported an initially autonomous parser. A constraint-based
lexicalist model was the target of the opposing studies: immediate animacy effects
appeared with stronger materials [@trueswell1994semantic], though a further re-run found
difficulty at the *by*-phrase regardless of animacy [@clifton2003use].

The decisive interactive challenge came from inside the symbolic camp. Altmann and
Steedman showed that a context supplying two referents for a noun phrase shifts
prepositional-phrase attachment, against minimal attachment; their model is symbolic and
"weakly" interactive, with context choosing among analyses that the parser proposes
[@altmann1988interaction]. Clifton and Ferreira replied that the data fit the garden-path
theory, and Britt found the context effect only for verbs with optional arguments
[@clifton1989ambiguity; @britt1994interaction]. In the visual-world paradigm, a display
with two apples eliminated the garden-path looks that a one-apple display produced for
"Put the apple on the towel in the box" [@tanenhaus1995integration; @spivey2002eye]; but
five-year-olds relied on verb bias in their final interpretations, although their eye
movements showed an emerging sensitivity to the scene [@snedeker2004developing], and
garden-path looks depended on a preview of the display [@ferreira2013language]. The ERP
case for an encapsulated first syntactic stage (an early left-anterior negativity) is
uncertain rather than refuted: a review raised serious doubts about its reliability while
stating that it does not falsify it [@friederici2002towards; @steinhauer2012early]
[Marr:A/I].

The resulting picture is that lexical access and structure generation look modular, while
selection among the structures generated draws on discourse, world knowledge and the visual
scene within a few hundred milliseconds [Marr:A]. Encapsulation is graded by processing
stage, not a property of the whole input system. No study separates, within one paradigm,
the time course of structure generation from that of selection.

### 2.4 Content-specific reasoning: the social-contract exchange

The main experimental support for content-specific central modules comes from the Wason
selection task, in which few people choose the falsifying cards for an abstract
conditional but many do for some thematic contents [@wason1968reasoning;
@griggs1982elusive] [Marr:A]. Cheng and Holyoak proposed learned *pragmatic reasoning
schemas* for permission and obligation [@cheng1985pragmatic]. Cosmides proposed evolved
social-contract algorithms with a cheater detector, reporting facilitation for unfamiliar
social contracts and, for "switched" contracts, choices that detect cheaters rather than
logical falsifiers [@cosmides1989logic; @cosmides1992cognitive] [Marr:C/A]; Cheng and
Holyoak replied that permission schemas explain these data [@cheng1989natural]. Card
choices shift with the perspective a participant takes, as cheater detection predicts
[@gigerenzer1992domain; @manktelow1991social] [Marr:A].

The sharpest challenge came from a modularist. Sperber, Cara and Girotto argued that
selections in all true versions of the task follow from relevance-guided comprehension,
and elicited correct performance in non-deontic domains [@sperber1995relevance] [Marr:A].
Fiddick, Cosmides and Tooby replied that domain-specific systems "override
content-general relevance factors" where the theories diverge, and proposed that
specialised systems pre-empt general ones when inputs fit their conditions
[@fiddick2000interpretation] [Marr:C/A]; Sperber and Girotto rejoined that the replies
mixed the selection task with a simpler categorisation task and that use of the task
"should be discontinued" [@sperber2002use]. Fodor argued that deontic and indicative
conditionals differ in logical form, making the effect "a materials artifact", and Beaman
replied [@fodor2000why; @beaman2002why] [Marr:C/A]. Carlisle and Shafir obtained the
pattern attributed to cheater detection without any cheater-detection context
[@carlisle2005questioning] [Marr:A]. On the other side, performance rises only when
violations of social-exchange rules would reveal intentional cheating
[@cosmides2010adaptive]; Shiwiar hunter-horticulturalists detect cheaters as well as Harvard
undergraduates [@sugiyama2002cross]; patient R.M., with bilateral orbitofrontal,
temporal-pole and amygdala damage, was worse on social contracts than on precautions
matched for form and difficulty [@stone2002selective] [Marr:A/I]; and imaging studies found
different activations for the two rule types, with theory-of-mind regions engaged only by
social exchange [@fiddick2005social; @ermer2006theory; @fiddick2004domains] [Marr:I].

*Correction to the note's status line.* The research note on the debates listed the
paradigm as "contested (interpretation)". The gap note shows that this conflates two
claims. The content effect itself recurs across studies, cultures and methods and should
be counted as replicated; what is contested is the inference to a dedicated
cheater-detection module, with evidence on both sides, and the neural dissociation rests
on one patient and two imaging studies. Even granted, a social-exchange specialisation
shows domain-specific inference, which Samuels's Library Model and Fodor's modest
modularity can accommodate; it does not show that all central cognition is modular
[@samuels1998evolutionary] [Marr:A]. Karmiloff-Smith's alternative, on which domain-specific
predispositions give development a "kickstart" and modules emerge through development, is
the main rival to innate modules here as in §2.2 [@karmiloffsmith1992beyond].

### 2.5 The domain-general medium

Functional imaging shows both camps' predictions at once [Marr:I]. A few cortical regions
are highly specialised for one process (faces, places, bodies, visually presented words,
thinking about other people's thoughts; Kanwisher treats the specificity of language
regions as still unresolved) [@kanwisher2010functional], and frontoparietal
*multiple-demand* regions respond in the same voxels to arithmetic, working memory and
inhibition, often directly beside the specialised regions [@fedorenko2013broad;
@duncan2010multiple]. In 80 patients with focal lesions, damage weighted by multiple-demand
maps, but not by language maps, predicted loss of fluid intelligence, with the reverse
pattern for verbal fluency [@woolgar2018fluid] [Marr:I].

The best-developed proposal for a domain-general medium layered on modular processors is
the global neuronal workspace: many specialised networks work in parallel, and long-distance
"workspace" neurons, when mobilised into a coherent brain-scale state, make one
representation available to many processes; durable maintenance and "novel combinations of
operations" are said to require it [@dehaene1998neuronal; @dehaene2001towards;
@mashour2020conscious] [Marr:A/I]. A preregistered adversarial collaboration that tested
the theory as an account of conscious access (256 participants, with intracranial
recordings from epilepsy patients) confirmed some predictions but found no "ignition" at
stimulus offset and limited prefrontal representation of some content; the theory's
proponents reply that onset ignition, independent of task relevance, and frontal–sensory
synchronisation validate key predictions, and that the design could not test its central
claim [@cogitate2025adversarial; @naccache2025gnw] [Marr:I]. For the present debate only
the broadcast architecture matters, and the collaboration did not test whether broadcast
is needed for cross-domain combination.

The research note's own inference is worth keeping: Barrett's common pool, Sperber's
competition for resources and the workspace all posit a shared medium accessed by
specialised processors, so the live disagreement is less "modular versus general" than
whether the shared medium has a domain-general syntax (a LoT) or is merely a bulletin
board [Marr:A]. No study has tested whether multiple-demand regions carry role-bound
structured content rather than control signals.

**Status of the architecture debate.** Unresolved, but narrowed. Specialised systems exist
at the input level (lexical access, structure generation) and probably for some content
domains; the developmental route to innate, encapsulated modules is much weaker than in
the 1990s; complexity results bind every architecture and favour none (§1). The evidence
favours a mixed architecture of specialised and general systems, with the origin of
specialisation (innate module or developmental modularisation) open. The open problem is
causal: does disrupting a putative domain-general medium abolish cross-domain combination
while leaving each single-domain inference intact?

## 3. Recursion and the faculty of language

**Thesis.** The 2005 exchange over the faculty of language is a dispute among nativists
about how many generative components are uniquely human and uniquely linguistic, not about
whether grammar is symbolic. On the "capacity" reading of recursion, the Pirahã data cannot
decide it, and the genetic premise of the critique of the recursion-only hypothesis has
collapsed without strengthening that hypothesis.

Hauser, Chomsky and Fitch (HCF) distinguished FLB (sensory-motor, conceptual–intentional
and computational mechanisms) from FLN, and hypothesised that FLN "only includes recursion"
and is the only uniquely human component, possibly evolved for reasons other than language
[@hauser2002faculty] [Marr:C]. Pinker and Jackendoff, who share the commitment to an
innately specified generative faculty, replied that the hypothesis ignores non-recursive
but uniquely human aspects of grammar (phonology, morphology, case, agreement, the
properties of words), conflicts with evidence on speech perception, the vocal tract and a
gene selected in the human lineage, and is motivated by the Minimalist Program; language is
"a complex adaptation for communication which evolved piecemeal" [@pinker2005faculty]
[Marr:C]. Fitch, Hauser and Chomsky answered that the critics blur FLN and FLB, that few of
the original arguments depended on Minimalism, and that adaptive stories about the past
cannot replace hypotheses about mechanism; Jackendoff and Pinker replied
[@fitch2005evolution; @jackendoff2005nature] [Marr:C].

Behind the exchange lie two grammatical architectures. Minimalism posits a single
syntactic engine, Merge, feeding the sound and meaning interfaces [@chomsky1995minimalist].
Jackendoff's *Parallel Architecture* treats phonology, syntax and semantics as separate
generative components linked by interface rules, and Culicover and Jackendoff's *Simpler
Syntax* posits only as much syntactic structure as sound–meaning mapping requires
[@jackendoff2002foundations; @culicover2005simpler] [Marr:C/A]. Jackendoff argues that a
constraint-based parallel architecture integrates better with the rest of cognition, citing
the redundancy of lexicon and rules and the ubiquity of combinatorial structure outside
language and in non-humans [@jackendoff2011human] [Marr:C/A]. Evidence that hierarchical
computation is not confined to language (structure-dependent arithmetic in agrammatic
aphasia, non-rigid rules in Broca's area for visuo-spatial material, a proposed Universal
Generative Faculty shared by language, mathematics, morality and music) sits uneasily with
FLN being *language*-specific, though not with its being *human*-specific, which HCF
allowed [@varley2005agrammatic; @tettamanti2009syntax; @hauser2017universal] [Marr:A/I].

*Pirahã.* Everett reported that Pirahã lacks embedding, numbers, quantifiers and relative
tenses, attributed this to a cultural constraint on communication, and argued that it
falsifies HCF [@everett2005cultural; @everett2009piraha] [Marr:C]. Re-analysing Everett's
own earlier descriptions, Nevins, Pesetsky and Rodrigues found "strong syntactic and
semantic evidence" for embedded clauses and no evidence for a lack of quantifiers
[@nevins2009piraha; @nevins2009evidence]. A corpus of natural Pirahã speech showed "no
unambiguous evidence" for recursive embedding and was "plausibly consistent" with a
finite-state language, though not uniquely so [@futrell2016corpus] [Marr:C]. Watumull and
colleagues argue that HCF's "recursion" is recursion in the Gödel–Turing sense, a
recursively specified generative function, so the absence of embedded outputs in one
language would not falsify FLN; Fitch distinguishes three senses of the term
[@watumull2014recursion; @fitch2010three] [Marr:C].

*The genetic premise.* Pinker and Jackendoff cited the finding that FOXP2 carries
amino-acid changes and a polymorphism pattern suggesting recent selection
[@enard2002molecular; @pinker2005faculty]; Fitch, Hauser and Chomsky assigned FOXP2 to FLB,
and Jackendoff and Pinker replied that selection for language is more likely than
selection for orofacial praxis [@fitch2005evolution; @jackendoff2005nature] [Marr:C/I].
The gap evidence removes the premise. Neanderthal DNA carries both derived changes, on the
haplotype linked to the sweep, which places them before the common ancestor of some
300,000 to 400,000 years ago [@krause2007derived], although Coop and colleagues question
that inference [@coop2008timing]; a human-specific regulatory change was proposed as a
candidate for a later sweep [@maricic2013recent]; and a reanalysis of hundreds of
globally distributed genomes found no evidence of recent positive or balancing selection,
the original signal "appears to have been due to sample composition"
[@atkinson2018evidence; @fisher2019human] [Marr:I]. Mice carrying the human substitutions
show altered striatal circuits, consistent with Fisher's view that such genes are entry
points into neural mechanisms rather than genes "for" language [@enard2009humanized;
@fisher2017evolution] [Marr:I]. The argument had two premises: the KE phenotype affects
non-recursive grammar, and the normal allele was selected recently. The second is now
unsupported; the first survives, but the phenotype is centred on orofacial sequencing,
which HCF already placed in FLB. The genetic argument therefore no longer discriminates
between the piecemeal and recursion-only hypotheses. The linking inference was always
long: from a gene [Marr:I] through a phenotype [Marr:A] to the content of FLN [Marr:C].

**Status and open problem.** Unresolved and partly definitional. The dispute between
Minimalism and the Parallel Architecture is a live question of grammatical architecture;
the Pirahã facts are empirically unsettled and, on the capacity reading of FLN, not
decisive. What would decide FLN is a demonstration of a human-specific, language-specific
computation that is not recursive combination, for example in morphophonology; for
Pirahã, independent elicitation of embedded clauses with semantic diagnostics such as the
scope of negation or quantifiers.

## 4. The evolution of language: gradual adaptation or single-step Merge

**Thesis.** The disagreement over whether Merge arose in one step is narrower than it
looks. Both camps agree that the language faculty as a whole evolved in many steps; they
disagree about whether the core combinatorial operation can be decomposed, and the two main
arguments are pitched at different Marr levels and are not strictly incompatible.

Pinker and Bloom argued that grammar is "a complex mechanism tailored to the transmission
of propositional structures through a serial interface" and meets the criteria of complex
design for attribution to natural selection; Jackendoff proposed a sequence of
intermediate stages and Progovac a gradualist "evolutionary syntax"
[@pinker1990natural; @jackendoff1999possible; @progovac2015evolutionary] [Marr:C]. Bolhuis,
Tattersall, Chomsky and Berwick hold, following the Strong Minimalist Thesis, that the
property to be explained is hierarchical structure built by one operation forming the set
{a, b}, which they argue likely emerged some 70,000 to 100,000 years ago and has not changed
since [@bolhuis2014language; @berwick2016why] [Marr:C]. They infer the date from the
archaeological record of symbolic objects, not from FOXP2, which they place on the side of
externalisation [@bolhuis2014language; @berwick2016why]; the collapse of the FOXP2
recent-sweep evidence (§3) therefore weakens the gradualist genetic argument without
supporting, or undermining, single-step Merge. Hauser and colleagues argue that four
decades of work have produced "a poverty of evidence" on the computations of early
ancestors [@hauser2014mystery] [Marr:C].

The landmark exchange is between Martins and Boeckx and Berwick and Chomsky. Martins and
Boeckx argue that inferring a single evolutionary step from the atomicity of Merge treats
simplicity at the computational level as simplicity at the implementational (genetic and
neural) level, and sketch two steps: external Merge yielding nested, context-free
dependencies, then internal Merge yielding crossing, mildly context-sensitive ones
[@martins2019language] [Marr:C/I]. Berwick and Chomsky reply that this rests on "a serious
misunderstanding of binary set formation as well as formal language theory", that the
two-step scenario does not work, and that binary set formation cannot be decomposed, while
agreeing that language evolution as a whole involved many steps [@berwick2019all]
[Marr:C]. The two arguments are at different levels. Martins and Boeckx's point is that an
operation atomic in a computational description can have a multi-step implementational
history; Berwick and Chomsky's is that no weaker *operation* generates the intermediate
structures. Both can be true.

Comparative evidence bears only indirectly. Trained macaques and carrion crows can
generate centre-embedded bracket sequences [@ferrigno2020recursive; @liao2022recursive], a
result an associative account contests for the crows [@rey2023associative] (Chapter 06)
[Marr:A]. These studies test nested sequences only; none of the comparative studies in the
notes tests crossing dependencies, so the contrast on which the 2019 exchange turns has
not been probed in any non-human species (an inference from the notes).

**Status and open problem.** Unresolved; the camps agree on a many-step faculty and differ
on whether Merge itself could be split. The formal question is well posed: is there a
coherent operation weaker than binary set formation that yields unbounded hierarchy for
nested but not crossing dependencies? The empirical counterpart is a non-human system that
computes nested but not crossing dependencies, or genetic evidence tying a few
human-specific changes to hierarchical structure building; no gene has yet been linked to
structure building as such.

## 5. Concept nativism versus bootstrapping

**Thesis.** The dispute has narrowed to one question: can learning increase expressive
power, under a definition of expressive power that both sides accept? Until that
definition is fixed, developmental evidence cannot settle the issue. The cases of
conceptual change beyond number widen the empirical base but strengthen the
underdetermination objection in principle.

Fodor's argument is that if concept learning is hypothesis formation and confirmation, the
learner must already be able to represent the hypothesis, so no learning process can
increase expressive power; most lexical concepts are therefore innate or acquired by a
non-inferential, biological process [@fodor1975language; @fodor1981present;
@fodor1998concepts; @fodor2008lot] [Marr:C]. Carey's *The Origin of Concepts* defends
three theses: the initial state includes innate conceptual representations; development
includes discontinuities yielding systems more powerful than their sources; and *Quinian
bootstrapping* is a mechanism of discontinuity [@carey2009origin; @carey2011precis;
@carey2011concept] [Marr:A]. In bootstrapping, public symbols (number words, numerals,
other notations) are first learned as placeholders whose meanings are fixed mainly by their
relations to one another; analogy, induction, thought experiment and limiting-case analysis
then give the placeholder structure content drawn from existing representations, yielding
new primitives [@carey2009origin; @carey2004bootstrapping] [Marr:A].

The objections fall into three families. *Circularity*: Rey argues that analogy and
bootstrapping can select only among hypotheses that are already expressible, a selection
problem made vivid by Goodman's "grue" and the poverty of the stimulus; he doubts that any
evidence about how concepts are manifested in children can bear on the logico-semantic
issue of expressive power, and ends ecumenically: learning can raise psychological but not
semantic expressive power [@rey2014innate] [Marr:C]. *Underdetermination*: Rips, Asmuth and
Bloomfield argue that the inductive step of number bootstrapping ("the next word denotes
one more") cannot pick out the natural numbers from non-equivalent sequences, such as
cyclic ones, and that the restrictions needed to make it work make it unnecessary
[@rips2006giving; @rips2008numerical; @rips2008children] [Marr:C]. *Incommensurability*:
Rips and Hespos ask why, if bootstrapping supplies a translation between old and new
systems, the systems are incommensurable, and whether it distinguishes meaning change from
belief change [@rips2011rebooting] [Marr:C]. A rival nativism holds that number concepts
require exact equality and an innate generative basis (ONE plus a successor-like operation)
[@leslie2008generative] [Marr:C]; Carey replies that such proposals lack ontogenetic
evidence [@carey2009number].

The replies divide in two. Some keep learning rational but change what counts as
learning. Margolis and Laurence argue that the inductive inference can support larger
integer concepts given a suitable initial system, that Fodor fails to show concept
learning impossible, and, in a recent monograph, that a strongly nativist rationalism is
compatible with robust learning [@margolis2008learn; @laurence2002radical;
@margolis2011learning; @laurence2024building] [Marr:C/A]. Weiskopf treats concept learning
as coming to token a new representation under epistemically sensitive control
[@weiskopf2008origins]; Beck argues that internal and external computational constraints
can give initially empty symbols new conceptual roles and hence new contents
[@beck2017bootstrapping]; Buijsman argues that empirically motivated hypotheses about number
can be tested without possessing the target concepts [@buijsman2021acquiring]; and De
Benedetto and Poth propose iterated hybridisation of representational domains as an answer
to both circularity and specification [@debenedetto2025bootstrapping] [Marr:A]. Others deny
that acquisition must be explicable by content: Shea argues that Carey sidesteps Fodor's
paradox by rejecting that assumption [@shea2011acquiring; @shea2011new] [Marr:C]. Carey
replies that new primitives can be learned, by easy and hard routes, and that conceptual
role partly determines content [@carey2014learning; @carey2015theories] [Marr:A].

A computational model of number-word learning that composes a preselected set of
primitive operations claimed to make bootstrapping well founded and to answer the
underdetermination critique (its inference framing is outside this review's scope); Rips
and colleagues reply that the learned concept is not discontinuous with the primitives, so
the model "accords better with" Fodor's claim, and that its partial knowledge is consistent
with infinitely many non-standard meanings [@piantadosi2012bootstrapping;
@rips2013statistical] [Marr:C/A]. Two non-bootstrapping routes to number are also on the
table: Spelke's composition of core-system outputs by the semantics of natural language
[@spelke2017core], and a language of thought shared by geometry and arithmetic with
primitives of repetition, concatenation and recursive embedding [@dehaene2025origins]
[Marr:C/A].

Two further disagreements determine how much bootstrapping has to do. Pinker holds that
word meanings are assemblies of a modest set of innate primitives in a LoT, against Fodor's
extreme nativism [@pinker2007stuff] [Marr:C/A]. And Spelke places core knowledge between
perception and explicit concepts, while Carey now places it on the perceptual side of the
perception–cognition divide [@spelke2022babies; @spelke2024precis; @carey2024role]
[Marr:C]; the more perceptual the starting point, the more bootstrapping must add.

*Marr levels.* Rey's and Rips's objections concern the computational level, what the
learner's hypothesis space can contain; Carey's evidence is algorithmic, which
representations children use and in what order. Bootstrapping is specified at the
computational level with representational commitments, and an algorithm exists only for
the analogical sub-step and the integer case. Outside number, concepts such as density or
*alive* have no axiomatisation against which a deviant interpretation could be tested, so
underdetermination is weaker in practice and stronger in principle (gap-note inference).

**Status and open problem.** Unresolved. The developmental facts are largely agreed
(Chapter 07); their interpretation is not. What would decide the issue is a formal
specification of bootstrapping that provably yields a system of greater expressive power
than its inputs without presupposing it, or a proof that none exists, under a definition of
expressive power both Carey and Rey accept.

## 6. Formats: analog magnitudes, iconic and discursive representation

**Thesis.** Pluralism about representational formats is now the majority position inside
the camp, and the remaining disputes are local: which systems use which format. The gap
evidence sharpens these disputes by distinguishing three kinds of discreteness and by
testing the format of object files directly.

Gallistel and Gelman propose that a non-verbal counting process represents countable
quantities by magnitudes with scalar variability, the same magnitudes that represent
durations, so that "the primitive machinery for arithmetic processing works with real
numbers" [@gallistel2000nonverbal] [Marr:A]. Carey holds that the ANS is analog and iconic,
approximate rather than exact, and that exact representation of small sets is limited to
about three or four items, which is why integers must be bootstrapped [@carey2009origin]
[Marr:A]. Beck argues that analog magnitude states violate the Generality Constraint
because they do not recombine systematically, so their content is nonconceptual
[@beck2012generality; @beck2015analogue] [Marr:A]. Clarke and Beck argue that the ANS
represents numbers, natural and rational but not irrational, which places them between
Gallistel and Gelman and Carey [@clarke2021number; @clarke2021numbers] [Marr:C/A]. Maley
argues that analog need not mean continuous [@maley2011analog]. For perception, Fodor held
that iconic representations lack a canonical decomposition into constituents
[@fodor2007revenge]; Quilty-Dunn argues for *perceptual pluralism*, with iconic
representations alongside discursive object representations, and Green and Quilty-Dunn
argue that object files store separate features in separate slots
[@quiltydunn2020perceptual; @green2021object] [Marr:A]. Block argues that perception is
constitutively iconic and nonpropositional and that the LoT-like evidence concerns
perceptual working memory, with remnants of iconic percepts "in a discursive envelope"
[@block2023border; @block2023perception] [Marr:A]. In the older imagery debate, Pylyshyn
attributed the depictive properties of images to tacit knowledge, while Pearson and
Kosslyn argue that humans use at least one depictive format [@pylyshyn2002mental;
@pearson2015heterogeneity] [Marr:A/I].

*Three kinds of discreteness.* The gap note on vertebrate navigation separates
*variable discreteness* (a finite set of distinct registers, each with its own role),
*value discreteness* (each register takes one of finitely many differentiated values) and
*vehicle discreteness* (cells, columns and modules are countable parts) [Marr:A]. On
Lewis's and Goodman's accounts, analog representation is representation by primitive or
nearly primitive magnitudes, or by schemes dense throughout [@lewis1971analog;
@goodman1968languages]. Vehicle discreteness is an implementational fact and settles
nothing about format [Marr:I]. Magnitude codes such as the approximate number magnitude fail
value discreteness but meet variable discreteness: numerosity, heading and home vector are
distinct registers read by type-specific operations [Marr:A]. Gallistel's "magnitude
symbol" is a variable-discrete token for a continuous quantity, and he argues that stored
quantities are more plausibly carried by a combinatorial code than by a rate code
[@gallistel2009memory; @gallistel2017coding] [Marr:A/I]. The grid code shows the
categories can come apart: position is carried by a few discrete modules, each with its own
scale [@stensola2012entorhinal], combined like a residue number system with combinatorial
capacity [@fiete2008grid] and error correction for analog variables
[@sreenivasan2011grid], while each module's value is a continuous phase. It is analog-valued
but digit-structured [Marr:A/I]. One consequence, an inference from the gap note, is that
part of the Gallistel–Carey disagreement dissolves: they agree that magnitudes are
variable-discrete and disagree about value format and about systematic recombination with
arbitrary predicates, which is where Beck's Generality Constraint argument bites.

*Object files tested directly.* Features of one object fail independently in memory:
when one feature is entirely forgotten, the other is often still reported
[@fougnie2011object; @markov2021realworld]; storage can use content-independent pointers
[@thyer2022storage]; same-dimension features compete while different dimensions are stored
in parallel [@wheeler2002binding]; and a neural index of load tracks the number of objects
regardless of their number of features [@luria2011shape] [Marr:A]. These results favour the
multiple-slots view against whole-object iconic storage. Block's reply, that they concern
working memory rather than perception, is not touched by them. A further disagreement
divides discrete *indexes* from discrete *content*: all-or-none signatures in visual working
memory [@zhang2008discrete; @rouder2008assessment] sit beside evidence for a shared,
graded resource [@bays2011storage], and a hybrid in which discrete pointers index items
whose features are stored with graded precision fits both [@buschman2011neural;
@thyer2022storage] [Marr:A/I].

**Status and open problem.** Active, with pluralism widely accepted
[@quiltydunn2020perceptual; @fodor2007revenge; @pearson2015heterogeneity]; the disputes
concern which systems use which format, the content of the ANS and the border between
perception and working memory. Decisive tests: whether ANS representations support exact
substitution, or division yielding ratios, where approximate and exact answers diverge;
and whether object-file features are lost independently when load is manipulated in
perception rather than in working memory.

## 7. One language of thought or many

**Thesis.** "Many languages of thought" is now a research programme with an empirical
signature, but its two components have fared differently. The claim about the *format* of
human representations survives; the claim that these formats are categorically absent in
other primates must be restated as a graded difference.

Fodor's LoT is a single amodal system [@fodor1975language; @fodor2008lot]. Dehaene and
colleagues propose "multiple internal languages of thought", each discretising a domain
(geometry, number, music, sequences) with a small set of symbols and recursive composition
into "mental programs"; minimum description length (MDL), the length of the shortest
program that generates a stimulus in such a language, predicts behaviour and brain
activity, and the languages rely on circuits distinct from the classical language areas
[@dehaene2022symbols; @dehaene2025origins] [Marr:A/I]. Quilty-Dunn, Porot and Mandelbaum
identify six LoT properties (discrete constituents, role–filler independence,
predicate–argument structure, logical operators, inferential promiscuity, abstract
content), find them across perception, development, comparative and social cognition, and
grant that the mind may contain many formats [@quiltydunn2023best;
@quiltydunn2023language]; Mandelbaum and colleagues stress diversity of LoTs across systems,
stages and species [@mandelbaum2022problems] [Marr:A]. Camp argues that maps are a
combinatorial format different from sentences, and Rescorla that cognitive maps may be a
non-logical format of Mentalese [@camp2007thinking; @rescorla2009cognitive] [Marr:A]; a
review of neural evidence finds map-like and sentence-like codes in distinct regions
[@frankland2020concepts] [Marr:I].

*Correction from the comparative gap note.* The research note on the debates stated that
"non-human primate data fit simpler non-symbolic models". The original evidence was a
geometric regularity effect, easier detection of intruders among regular quadrilaterals, in
all human groups tested and absent in baboons, whose data a convolutional network (CNN)
captured [@sablemeyer2021sensitivity] [Marr:A]. Later work qualifies this. In a slow-paced
delayed match-to-sample task, baboons show "a small contribution of the LoT
representations ... though weaker than in humans" [@sablemeyer2026comparing]; macaques and
baboons in a match-to-sample task carry "symbolic" feature weights comparable to
preschoolers, weights that correlate with a rotation-invariant visual model
[@li2026continuity]; and large-data vision networks now predict human quadrilateral data
better than the symbolic model [@pajot2026neural] [Marr:A]. A report of the effect in two
carrion crows [@schmidbauer2025crows] is contested by a re-analysis favouring a perceptual
model (preprint) [@sablemeyer2025response]. The comparative claim should therefore be
graded. The CNN-versus-symbolic diagnostic is itself under strain, so the stronger evidence
for the format claim comes from diagnostics that do not depend on model comparison: a
symbolic model predicts the tactile regularity effect in congenitally blind adults better
than a visual CNN [@adriano2025sensitivity], and baboons trained to categorise
perpendicularity and parallelism still show no regularity effect (preprint)
[@dighierobrecht2026testing] [Marr:A].

*One syntax or many?* The research note observed that "many LoTs" is ambiguous between
many vocabularies over one shared combinatorial syntax and genuinely different syntaxes.
Evidence gathered for the language–thought question bears on this. Bracketing in arithmetic
primes relative-clause attachment in sentences and the reverse, with replications across
languages [@scheepers2011structural; @scheepers2019hierarchical; @pozniak2018cross], and
music and structured action descriptions prime attachment across domains while matched
non-hierarchical sequences do not [@vandecavey2016domain] [Marr:A]. Adults acquire visual
recursive rules as well under heavy verbal interference as without it
[@martins2015representing] [Marr:A]. These results favour a shared hierarchical
structure-building code across domains, at least for bracketing, which supports the "many
vocabularies, shared syntax" reading over strict plurality. Most priming studies, however,
vary attachment side rather than depth of embedding, and most replications share an author.

**Status and open problem.** Open, and recently formulated as a programme. The format
claim is supported by MDL fits and by the tactile result; the uniqueness claim survives as
a difference in degree, spontaneity and use of time. Decisive tests: whether learning a
recursive primitive in one domain transfers to another at the level of description
length, and whether abstract structure can be cross-decoded between domains.

## 8. The relation between natural language and thought

**Thesis.** The evidence supports a two-part view. Mature human thought is not run in
natural language: its inferential operations in arithmetic, deduction, belief attribution,
spatial conjunction and visual recursion survive the loss or blocking of language. But some
concepts are built with the help of a public symbol system, sometimes only in childhood.
The strong view that NL is the online medium of cross-domain thought is not supported;
Chomsky's view that the internal generative procedure is the instrument of thought is
neither refuted nor confirmed. Two parts of the research note's status line need
correction.

Four positions coexist inside the camp [Marr:C]. (a) The internal language, built by
Merge, is primarily an instrument of thought, with externalisation for communication
secondary [@berwick2016why; @everaert2015structures; @chomsky2017language]; a rejoinder to
Fedorenko and colleagues holds that language "creates thoughts", "primarily for
communicating with oneself" [@watumull2024language], and the "un-Cartesian" programme takes
grammar to be the format of specifically human propositional thought
[@hinzen2014uncartesian]. (b) A LoT is prior to and independent of NL
[@fodor1975language; @pinker1994language; @quiltydunn2023best]; Gallistel extends this
across species, holding that abstract predicate–argument representations are evolutionarily
ancient and that what is unique to humans is a communicable symbol system of comparable
power [@gallistel2011prelinguistic]. (c) NL is the online medium that combines the outputs
of encapsulated core systems or modules [@carruthers2002cognitive; @spelke2003makes]. A
developmental variant, (c-dev), holds that acquiring NL or particular constructions builds
representations that later run without it [@spelke2022babies; @devilliers2007interface].
Fedorenko, Varley and colleagues, outside the camp's theoretical frame, supply much of the
evidence and conclude that language is not a prerequisite for complex thought, "including
symbolic thought" [@fedorenko2016language; @fedorenko2024language].

### 8.1 Is language the online medium?

The landmark result for (c) was that adults performing verbal, but not rhythmic,
shadowing failed to conjoin geometric and featural cues to reorient
[@hermervazquez1999sources] [Marr:A]. It was found with incidental learning but not with
explicit instructions; spatial shadowing also disrupted feature use; and in a larger room
neither secondary task impeded it [@ratliff2008language; @hupbach2007spatial]. People with
severe agrammatic or global aphasia integrated landmark and geometric cues like controls,
even under a concurrent verbal task, and in healthy adults shadowing prose and shadowing
non-word syllables had similar effects [@bek2010language; @bek2013dual] [Marr:A]. The
pattern repeats for belief attribution. Verbal shadowing disrupted non-verbal false-belief
reasoning in 81 adults [@newton2007thinking], but in two experiments with 72 adults each a
non-verbal task matched for working-memory load impaired it equally, "suggesting that
language is not specifically necessary for adult theory of mind" [@dungan2012matched], and
in a fully non-verbal paradigm verbal shadowing had no belief-specific effect
[@forgeotdarc2011belief] [Marr:A].

What survives is a weak form of (c): lexical codes are optional online tools where a word
serves as a memory code or a selection cue [Marr:A]. Verbal interference makes exact
matching of large sets approximate, mainly at encoding [@frank2012verbal]; it and aphasia
impair single-dimension categorisation in proportion to naming impairment
[@lupyan2009extracommunicative; @lupyan2013linking]; a colour-category advantage is
abolished by verbal but not spatial load [@winawer2007russian], although its lateralised
variant failed to replicate [@witzel2011lateralized]. This is Jackendoff's position inside
the camp: overt language "cannot be the vehicle that the mind uses for reasoning", but
inner speech gives attention a "handle" on relational and abstract aspects of thought
[@jackendoff1996language] [Marr:C/A]. The lesion counter-evidence has not gone away: among
107 left-hemisphere stroke patients, those with aphasia were disproportionately impaired on
relational items of Raven's matrices, mapped to left temporal and inferior parietal cortex,
and patients with the most profound core language deficits are especially impaired on
card sorting [@baldo2005problem; @baldo2010relational; @baldo2015impaired] [Marr:A/I]. The
reply is that fluid-intelligence loss tracks multiple-demand rather than language damage
[@woolgar2018fluid] and that the deficits are compatible with a role for inner speech in
maintaining task goals; the lesion overlap is real and unresolved.

### 8.2 Deduction without language: the contested imaging record

The research note recorded the evidence that deduction does not use the language network
as replicated: connective-based inferences recruit frontal "core" deduction regions
distinct from the language regions that matched linguistic inferences recruit
[@monti2007functional; @monti2009boundaries]; the core regions track deductive but not
non-deductive load, and theta-burst inhibition of left BA 44 impaired linguistic reasoning
but not deduction [@coetzee2018core; @coetzee2022dissociating]; algebra dissociates from
NL syntax [@monti2012thought]; and the language network is not engaged during inductive or
deductive reasoning, which people with severe aphasia perform normally [@kean2026evidence]
[Marr:I]. The gap note adds the competing literature that the earlier notes omitted.
Content-laden syllogisms recruit a left temporal system and content-free ones a parietal
system [@goel2000dissociation; @goel2003explaining]; Goel's review describes a fractionated
system reconfigured by task and content [@goel2007anatomy]; generating conclusions from
propositional premises recruits left BA 44 and 6 and BA 40 [@reverberi2007neural;
@reverberi2010conditional]; modus tollens recruits left inferior frontal gyrus more than
relational arguments do [@prado2010recomposing]; and a meta-analysis of 28 studies (382
participants) places left inferior frontal gyrus in a left frontoparietal deductive network
and finds that Monti's core regions were not consistently activated
[@prado2011brain; @wang2020deductive] [Marr:I].

Monti and Osherson reply that language is confined to encoding verbal premises into
non-verbal representations; that the opposing baselines allow deduction before the
conclusion appears and do not remove reading; that the frontal site reported is deep
frontal operculum, linked to subvocal rehearsal rather than syntax; and that left prefrontal
patients with preserved language fail elementary deduction [@monti2012logic;
@reverberi2009cortical] [Marr:A/I]. They concede an open alternative: effortless
inferences or the *generation* of conclusions may draw on language comprehension while
effortful *evaluation* does not. Two methodological points favour the reply for the
inferential core. With individual functional localisers, language-selective and
multiple-demand regions lie side by side within Broca's area, which group averaging blurs
[@fedorenko2012language]; and reverse inference from activation to process is weak where
regional selectivity is low [@poldrack2006cognitive] [Marr:I].

The step from network non-overlap [Marr:I] to "the LoT is not natural language" [Marr:A]
needs four linking premises, set out in the gap note: that NL representations would be
computed in the functionally localised language network (*locus*); that absence of
differential activation means absence of use (*null*), which lesion tests strengthen by
testing necessity; that group-level activations are language-selective (*selectivity*),
which individual-localiser data undercut; and that computations in different networks have
different formats (*format individuation*). The last premise is the weakest: at the
algorithmic level a format is individuated by the operations defined over it, not by its
location, and separate networks could realise isomorphic formats. The dissociations
therefore license a *necessity* claim, that the inferential core of adult deduction,
arithmetic and belief attribution does not require the computations of the perisylvian
language network. They do not license the claim that the LoT lacks NL-like constituent
structure.

### 8.3 Mental logic or mental models: the format of deduction

Inside the symbolic camp, the question of what format deduction uses has its own debate.
*Mental-logic* theories posit a repertoire of inference schemas applied to sentence-like
representations, including a natural-deduction system with variables that models human
proof [@rips1994psychology; @braine1998mental]; *mental-model* theory posits structured,
iconic representations of possibilities [@johnsonlaird2010mental; @khemlani2018facts]
[Marr:A]. Both are structured-representation accounts, so the debate is a format debate of
the kind in §6, not a dispute over whether deduction is symbolic. A meta-analysis of twelve
theories of syllogistic reasoning over six datasets found that none gives an adequate
account [@khemlani2012theories] [Marr:A]. The imaging literature was partly framed as a test
between visuospatial (model-based) and syntactic (rule-based) processing, and the
meta-analysis that most favours a role for left inferior frontal cortex concedes that its
data cannot give "definitive evidence" for either [@prado2011brain] [Marr:I]. The research
notes do not record a resolution, and by the format-individuation premise above, network
location could not supply one. The status is unresolved on behavioural grounds and not
decidable by localisation alone.

### 8.4 Built by language, run without it

Aphasia tests whether thought is *run* in language in adults who built their concepts with
it; language deprivation tests whether concepts are *built* by it. Together they give a
crossed pattern for false belief [Marr:A]. Adults with severe aphasia keep first- and
second-order false-belief reasoning [@varley2000evidence; @apperly2006intact], while adult
homesigners, deaf people who never acquired a conventional language, pass perspective
taking and false-photograph tasks but fail false-belief tasks "even when linguistic demands
were minimized" [@gagne2017visible]. Among 22 deaf Nicaraguans who learned sign at
different ages, access by about age 10 strongly predicted false-belief performance
[@morgan2006nicaraguan], first-cohort signers improved as their mental-state vocabulary
grew [@pyers2009language], and deaf children with delayed exposure to sign show
temporo-parietal selectivity for theory-of-mind stories like that of younger children
[@richardson2020reduced] [Marr:A/I]. The linking assumption in the last case is that
regional selectivity indexes the maturity of belief representation. Exact number shows a
different profile. Exact arithmetic facts are stored in a language-specific format and
transfer poorly across languages, whereas approximate facts transfer [@dehaene1999sources;
@spelke2001language]; homesigners fail exact matching above small sets
[@spaepen2011number]; but a memorised count list, "even an unconventional, iconic system",
lets adults acquire exact tracking [@flaherty2011numerosity] [Marr:A]. What builds exact
number is a public notation, not NL grammar, and without a sensitive period. Structure
emerges without input elsewhere: isolated homesigners develop the grammatical category
Subject [@coppola2005grammatical], and task-relevant language aids young children's
landmark search [@shusterman2011cognitive; @pyers2010evidence] [Marr:A]. These inferences
are limited by confounds: homesigners and late signers also lack schooling and
conversational access to mental-state talk, and they have gesture systems with linguistic
properties.

### 8.5 Recursion outside language and the fate of position (a)

Agrammatic patients solve bracketed, structure-dependent arithmetic, though they kept
Arabic notation, so the result shows independence from grammar rather than from every
symbol code [@varley2005agrammatic] [Marr:A/I]. Advanced mathematics engages a network
distinct from the language network [@amalric2019distinct] [Marr:I]. Lesions of posterior
temporal cortex, a hub for syntax, slow the extraction of recursive rules in vision, and
visual and linguistic embedding accuracies correlate [@martins2019recursive] [Marr:I], and
cross-domain structural priming (§7) suggests a shared structure-building code [Marr:A].
If that shared code is the operation Chomsky calls Merge, positions (a) and (b) converge on
a language-independent recursive LoT, and their dispute becomes partly terminological,
turning on whether "language" names the generative procedure or the perisylvian network
that Fedorenko localises. If language-specific syntax is a separate specialisation, (b)
holds and recursion is shared only abstractly. The present evidence does not decide
between these. Against (b), Carey argues that non-linguistic creatures may lack mental
symbols for logical connectives [@carey2023nonlinguistic] [Marr:C].

Table 13.2. Positions on language and thought, reconciled with the evidence

| Position | Adult processing ("run in") | Development ("built by") | Reconciled status |
|---|---|---|---|
| (a) I-language as instrument of thought | Undecided: depends on whether the generative procedure is the language network | Undecided | Not refuted; converges with (b) if the shared structure-building code is Merge |
| (b) LoT prior to and independent of NL | Strong for necessity: arithmetic, deduction, belief, spatial conjunction, event semantics and visual recursion survive aphasia or interference | Partial: some structure emerges without input, but some concepts are not reached without a symbol system | Supported for adult processing; incomplete as a developmental account |
| (c) NL as online combinatorial medium | Weak: shadowing effects fail under matched or varied conditions; aphasic patients combine without language | Not applicable | Strong form not supported; weak form (lexical codes as optional tools) supported |
| (c-dev) NL builds representations | Not applicable | Strong for false belief, with a sensitive period; for exact number the constructor is any count list, without one | Supported for specific concepts; the constructor is often a public symbol system rather than NL grammar |

*Corrections to the research note's status line.* The note held that "the adult
dissociation evidence is robust and has moved most of the camp toward (b)". The first
clause is defensible only with qualifications: the dissociations are replicated across
methods and laboratories for arithmetic, deduction and belief attribution in adults with
acquired aphasia, but most lesion cases are small series, all are adults with pre-morbid
language, the imaging literature on deduction is contested (§8.2), and there is lesion
counter-evidence for relational reasoning and dimension-selective categorisation. The
second clause has no source. Fodor, Pinker and Gallistel held (b) before the dissociation
evidence existed; Chomsky keeps (a) [@chomsky2017language; @watumull2024language];
Spelke's later work still frames core knowledge as input to composition
[@spelke2022babies; @spelke2024precis]; and no survey of the camp exists. The chapter
therefore replaces it with the named positions of Table 13.2.

**Status and open problem.** (b) for the vehicle of adult thought plus (c-dev) for the
acquisition of particular concepts best fits the evidence. The decisive missing experiment
is to give adults who acquired a first language late, or never, the propositional
deduction, bracketed arithmetic, algebra and non-verbal second-order false-belief tasks on
which aphasic adults succeed; and to test whether severe aphasia impairs the generation of
deductive conclusions while sparing their evaluation.

## 9. The memory substrate: molecular read/write memory or circuit codes

**Thesis.** The debate has separated into an algorithmic question, whether memory is
addressable and content-independent, on which circuit-level evidence now bears positively,
and an implementational question, where written values are stored, which remains open
because no experiment has yet written and read a quantitative value in either proposed
substrate.

Gallistel and King argue that computation requires symbols written to and read from an
addressable memory that carries information forward in time, which associative synaptic
plasticity cannot supply [@gallistel2009memory] [Marr:C/I]. The linking inference runs from
a computational requirement (quantities must be stored and retrieved for later
computation) through an algorithmic one (an addressable read/write store) to an
implementational conclusion (the store is not the plastic synapse). Gallistel and Matzel
argue that long-term potentiation does not explain the properties of associative learning
[@gallistel2013neuroscience]. The strongest support is that ferret cerebellar Purkinje cells
trained by direct parallel-fibre stimulation, with interneurons blocked, learned an
adaptively timed response without temporally patterned input, so the timing memory is
intrinsic to the cell [@johansson2014memory] [Marr:I]; the stored interval is triggered by
a single volley and read independently twice on each trial [@gallistel2022quantitative].
Gallistel argues that a coding hypothesis for quantities is much easier to formulate if
the engram is intracellular and molecular, and sketches a fixed-point number code he finds
easier to imagine in polynucleotides than in plastic synapses [@gallistel2017coding;
@gallistel2018finding; @gallistel2021physical] [Marr:I].

On the other side, engram cells in mice retained memory under amnesia induced by a
protein-synthesis inhibitor: optogenetic activation restored retrieval although synaptic
strengthening was absent, retrieval correlated with retained engram-cell-specific
connectivity, and Ryan and colleagues propose that this connectivity pattern stores the
memory while strengthened synapses serve its natural retrieval [@ryan2015engram]; Josselyn
and Tonegawa's review treats the engram as "the basic unit of memory"
[@josselyn2020memory] [Marr:I]. Both camps cite the same result: circuit theorists as
evidence for storage in connectivity, Gallistel as evidence that synaptic strength is not
the store. Langille and Gallistel stage the contest and list unresolved questions for each
side [@langille2020locating; @trettenbrein2016demise], and some argue that the rivalry
depends on the explanandum [@colaco2023memory; @queenan2017research] [Marr:I]. Inside the
symbolic tradition, circuit theorists realise symbols in assemblies or population codes
[@papadimitriou2020brain; @kazanina2023neural] [Marr:A/I].

The gap notes add two points that separate the levels. Hippocampal "barcodes" in a
food-caching bird support content-independent indexing of episodes at the algorithmic
level, but they are population activity patterns and say nothing directly about where the
record is stored [@chettih2024barcoding] [Marr:A/I]. And a transformer trained to
dereference variables through assignment chains uses its residual stream as an addressable
memory, a circuit realisation of read/write memory in an artificial substrate, not in
neurons [@wu2025transformers] [Marr:A/I]. Addressability is therefore an algorithmic
property that circuit codes can have. Gallistel's further claim, that the values are
written in a molecular code, is implementational and stands or falls separately.

**Status and open problem.** Unresolved. The Purkinje-cell work comes closest to the
read/write standard, but no molecular code for a learned quantity has been demonstrated,
and the engram programme has shown content-specific erasure and false memories for
associative content but has not written a quantitative value [@gallistel2018finding;
@langille2020locating]. The decisive experiment is a write test: identify the state that
stores a learned interval and show that altering it shifts the expressed interval
predictably, independently of synaptic connectivity.

## 10. The place of association inside symbolic architectures

**Thesis.** The dual-route Words-and-Rules model remains the best-known symbolic account of
where association sits, but it faces three distinct challenges that must be kept apart:
empirical challenges to its neuropsychological evidence, which come mainly from
single-mechanism researchers; theoretical challenges to its associative half, which come
from inside the rule camp; and challenges to its neural mapping, which also come from
inside. The research note's status line conflated them.

At one pole, Gallistel rejects associative learning wholesale, recasting conditioning as
the computation of rates and time intervals [@gallistel2000time; @gallistel2013neuroscience]
[Marr:C/I]. In the middle, Pinker and Prince's analysis of a pattern-associator model of
the English past tense, the target, identified failures that a symbolic rule plus a
memorised lexicon avoids, and Pinker's Words and Rules theory keeps both a rule ("add -ed
to a Verb") and an associative memory for irregulars [@pinker1988language;
@pinker1999words; @pinker2002past] [Marr:A]. Marcus and colleagues identified 21
circumstances in which the English regular suffix applies as the default whenever memory
access fails, and showed that German participle *-t* and plural *-s* behave as defaults
although they apply to a small minority of words, so default status does not depend on
type frequency [@marcus1995german] [Marr:A]. Marcus endorses hybrids of algebraic rules
and learned statistics [@marcus2001algebraic] [Marr:A].

*Challenge 1: the neuropsychological evidence.* Ullman and colleagues reported that
posterior aphasia and Alzheimer's disease impair irregulars more than regulars, and
anterior aphasia and Parkinson's disease the reverse, mapping irregulars onto declarative
memory and the rule onto a fronto-basal-ganglia procedural system [@ullman1997neural;
@ullman2004contributions] [Marr:A/I]. A single-system network in which phonological and
semantic damage produced the dissociation was the target of the challenge
[@joanisse1999impairments]. Bird and colleagues found that ten nonfluent aphasic patients'
regular-verb disadvantage disappeared when phonological complexity was controlled, and that
the patients were equally poor at hearing that *man/manned* and *men/mend* differ
[@bird2003deficits]; error analyses and a further patient series pointed the same way
[@braber2005relationship; @lambonralph2005what] [Marr:A]. The replies are substantial. In
20 aphasic patients, frontal patients were more impaired on regulars and temporal patients
on irregulars "even when measures of frequency, phonological complexity, articulatory
difficulty, and other factors were held constant" [@ullman2005neural]; four patients with
left inferior frontal damage were slowest at detecting *hugged/hug* compared with
phonologically matched pairs, with no correlation with their general phonological deficit
[@tyler2002phonology]; and priming dissociations separated regular and irregular forms
[@marslenwilson1997dissociating; @tyler2002dissociations] [Marr:A/I]. A lesion study found
partial survival: six of twelve patients showed a regular disadvantage, three kept it with
closely matched items [@meteyard2013lesions] [Marr:I]. The disagreement concerns item
matching and patient selection; the regular deficit can survive matching in some patients.

*Challenge 2: the associative half.* Albright and Hayes found that wug-test ratings of
novel regular pasts depend on the phonological shape of the stem, which a single default
rule does not predict; a purely analogical model also failed, and a model with multiple
stochastic rules and no analogy fit best [@albright2003rules] [Marr:A]. Embick and Marantz
argue from Distributed Morphology that every past tense is built by the grammar, irregulars
consulting stored lists of stems rather than being retrieved as wholes, so the aphasic
dissociations do not decide against a single grammar [@embick2005cognitive]; Yang's
Tolerance Principle derives the productivity of all rules from the number of exceptions they
tolerate [@yang2016price] [Marr:A]. The aphasic evidence bears on whether regular and
irregular forms dissociate, not on whether irregulars are stored or derived by minor rules,
so it does not decide this internal debate.

*Challenge 3: the neural mapping.* In patients with subcortical stroke, Parkinson's disease
or Huntington's disease, Longworth and colleagues found no consistent association between
striatal dysfunction and a selective regular-past deficit [@longworth2005basal] [Marr:I].
Intracranial recordings in Broca's area show distinct lexical, grammatical and phonological
stages at about 200, 320 and 450 ms, which the authors describe as a sequence predicted on
computational grounds [@sahin2009sequential] [Marr:A/I]; a temporally distinct inflection
stage is what a separate grammatical computation predicts, but it does not by itself show
that the stage applies a rule rather than retrieving a stored form. The algorithmic claim
(a rule over a variable plus stored exceptions) is thus separable from the implementational
claim that the rule runs in basal-ganglia circuits, and challenge 3 weakens the second
without touching the first.

*Correction: the infant leg.* Marcus cites infant rule learning as key evidence for
operations over variables [@marcus1999rule; @marcus2001algebraic]. The infant note records
that the looking-time effect is not currently robust: a close four-lab replication found no
effect [@geambasu2023robustness], a 30-lab registered replication found strong evidence for
the null [@visser2026manybabies], and a meta-analysis had found the effect concentrated in
meaningful stimuli [@rabagliati2019profile] [Marr:A]. Neural measures in newborns and young
infants show sensitivity to repetition structure [@gervain2008neonate;
@kabdebon2019symbolic], which shows detection of identity relations rather than
generalisation of an algebraic rule (Chapter 05). No published reply by the original
authors to the multi-lab replication was located.

**Status and open problem.** The research note judged that "the strongest current
challenges ... come from inside the rule camp, not from associationism". The gap note shows
that this is not supported as stated: the most direct empirical challenge to the
neuropsychological evidence came from single-mechanism researchers and met partial replies,
while the challenges from inside the rule camp target the associative component and the
neural mapping. The reconciled status is: unresolved; the dissociation evidence is contested
on phonological grounds with partial replies; the associative component and the procedural
mapping are contested from inside the rule camp; and the infant evidence for algebraic rules
is weaker than when the hybrid view was formulated. A preregistered multi-site study of
unselected nonfluent patients with shared, phonologically matched items would settle the
first dispute; testing whether stem-similarity effects on regulars survive control of
lexical frequency would bear on the second.

## 11. Neurosymbolic integration and what emergent circuits mean

**Thesis.** The Fodor–Pylyshyn dilemma has returned in empirical form. The classical
criterion (systematicity must be a consequence of architecture, with constituents that are
tokened and causally efficacious) is now tested against meta-learned networks and against
mechanistically analysed circuits. On present evidence the meta-learned systematicity does
not meet it, and neither side can yet claim the emergent circuits, because the methods that
establish implementation have documented failure modes.

Fodor and Pylyshyn argued that systematicity and productivity require constituent
structure and structure-sensitive processes, so a network either implements a classical
architecture, and is then only an implementation theory, or fails to explain them
[@fodor1988connectionism] [Marr:A/I]. Smolensky treats rule-governed competence as an
approximate higher-level description of parallel soft-constraint satisfaction, and his
tensor-product representations bind fillers to roles as superimposed vectors
[@smolensky1988proper; @smolensky1990tensor] [Marr:A/I]. Fodor and McLaughlin replied that
tensor-product constituents are not tokened when the complex is, so they cannot be causally
efficacious and systematicity is not explained as a nomological consequence of the
architecture; McLaughlin later restated the challenge [@fodor1990connectionism;
@mclaughlin2009systematicity] [Marr:A]. Smolensky and Legendre's integrated architecture
and the later "neurocompositional" programme hold that compositionality and continuity can
be realised together [@smolensky2006harmonic; @smolensky2022neurocompositional] [Marr:A/I].
At the implementational level Hummel argues that symbolic processing needs explicit,
dynamic role–filler binding, and Martin and Doumas that tensor products violate
role–filler independence [@hummel2011getting; @martin2020tensors]; a reanalysis from the
Smolensky side finds that a superposition model derived from tensor products decodes
fMRI role data better than a localist model [@lalisse2021distributed] [Marr:A/I]. Kazanina
and Poeppel argue that the neural ingredients for a LoT are available
[@kazanina2023neural] [Marr:I].

*Meta-learned systematicity: correction to the status line.* The target is Lake and
Baroni's report that a standard network meta-trained on a stream of compositional tasks
generated from different grammars matched human systematic generalisation in an
instruction-learning task [@lake2023human] [Marr:A]. The research note on the debates
recorded that no peer-reviewed reply from the classical camp had been located. The notes on
classical foundations, the reasoning boundary and the counter-evidence register record one:
Goodale and Mascarenhas (*TACL*, 2026) found that the model "struggles to learn rules that
are even slightly out of distribution" and behaves unsystematically on many
within-distribution problems, and concluded that the challenge "remains unmet"
[@goodale2026fodor] [Marr:A]. A position paper (preprint) argues that the success holds only
under a narrowly defined meta-learning set-up [@woydt2025fodor]. The chapter follows that
evidence. A further point, an inference rather than a published reply, is that the
meta-training stream is produced by sampling explicit grammars, so the systematicity is
supplied by a symbolic generator. No reply by Lake and Baroni to Goodale and Mascarenhas was
located. The honesty clause requires the other side too: Griffiths and colleagues argue
that modern networks now combine ideas, produce novelty and learn quickly, which
"potentially undermines" the symbolic argument, and pose the question whether such networks
implement symbolic systems or approximate them [@griffiths2026whither]; Pavlick argues that
negative conclusions about the symbolic structure of language models are premature
[@pavlick2023symbols] [Marr:A].

*Emergent circuits.* In 13 open language models, an abstract-rule task (ABA versus ABB
with arbitrary tokens) is solved by heads that map tokens to abstract variables, heads that
induce over those variables, and heads that retrieve the token bound to the predicted
variable; the variables carried some token-specific information alongside an invariant
subspace [@yang2025emergent] [Marr:A/I]. The authors state both readings: the result is at
odds with claims that networks need innately configured symbol processors, yet it can be
read as vindicating the claim that symbol processing of some form is necessary, since the
network developed its own [@yang2025emergent]. Other work reads emergent relational
reasoning as showing that symbolic mechanisms need not be built in [@geiger2023relational;
@lepori2023break] [Marr:A/I]. Language models bind entities to attributes with "binding ID"
vectors forming a continuous subspace [@feng2024language], which raises the question of
whether activations belong to the implementation or to the representational format, the
question of §6 in a new substrate.

The methods that would decide between the readings have documented limits (Chapter 12)
[Marr:A/I]. Subspace interventions can activate dormant pathways and create an
"interpretability illusion", which the method's authors dispute [@makelov2024subspace;
@wu2024reply]; with unconstrained non-linear alignment maps, under stated assumptions any
network can be mapped to any algorithm [@sutter2025nonlinear]; several circuits and
algorithms can align with the same behaviour [@meloux2025everything]; and training data in
which tokens keep fixed roles can let a memorised-role solution pass standard intervention
tests (preprint) [@zhang2026emergent]. By Fodor and McLaughlin's criterion, the evidence that
would count is that constituents are tokened and causally used, for example that
intervening on a role or filler subspace selectively changes generalisation to novel
role–filler combinations. Fodor and Pylyshyn already allowed that a network implementing a
classical architecture would be acceptable as implementation, so a positive finding of that
kind would vindicate the classical algorithm rather than refute it, provided the
implementation relation is constrained enough to be non-trivial.

**Status and open problem.** Unresolved. The meta-learning challenge has a peer-reviewed
classical reply that stands unanswered; the emergent-circuit evidence admits both readings;
and whether "learned" counts as "symbolic" is itself disputed. The open problem is to show,
with constrained alignment maps and role-swapping controls, whether ablating a putative
role or filler subspace selectively abolishes generalisation to novel combinations.

## 12. The map reconciled

Table 13.3 summarises the debates. The status column is the reconciled one; where it
departs from the research note's status line, the departure is marked.

Table 13.3. Internal debates of the symbolic camp: positions, stakes and reconciled status

| Debate (section) | Main positions (proponents) | Landmark exchange | Stakes (Marr level) | What would decide it | Reconciled status |
|---|---|---|---|---|---|
| Globality and central processes (§1) | Central cognition resists classical computation (Fodor); central system is computational (Ludwig, Schneider, Samuels); massive modularity (Pinker, Sperber, Carruthers, Barrett) | Fodor 2000 / Pinker 2005 / Fodor 2005 | Whether flexible belief fixation is computable tractably (C) | Size of tractability parameters in real revision; a formal relevance relation | Globality formalised for specific problems and binds every architecture; isotropy unformalised; empirical half open (*refined*) |
| Modularity tested (§2) | Massive modularity (Tooby, Cosmides, Carruthers); Library Model (Samuels); modest modularity (Fodor); modularisation (Karmiloff-Smith) | Cosmides 1989 / Sperber et al. 1995 / Fiddick et al. 2000; Vargha-Khadem 1995 | Number and origin of specialised systems (A/I) | Causal test of a domain-general medium for cross-domain combination | Mixed architecture; grammar-module dissociations weakened; encapsulation graded; social-contract effect replicated, module contested (*corrected*) |
| FLN and grammatical architecture (§3) | Recursion only, Minimalism (Hauser, Chomsky, Fitch); many components, Parallel Architecture (Pinker, Jackendoff, Culicover) | *Cognition* 2005 exchange; Pirahã exchange 2009 | What is uniquely human and linguistic (C) | A non-recursive human- and language-specific computation; Pirahã field elicitation | Unresolved, partly definitional; FOXP2 premise removed (*updated*) |
| Evolution of Merge (§4) | Gradual adaptation (Pinker, Bloom, Jackendoff, Progovac; Martins, Boeckx); single-step Merge (Berwick, Chomsky, Bolhuis) | Martins and Boeckx 2019 / Berwick and Chomsky 2019 | Saltation or graded series (C vs I) | An operation weaker than binary set formation; nested-only systems in other species | Unresolved; arguments at different Marr levels, not strictly incompatible |
| Concepts (§5) | Radical nativism (Fodor, Rey); innate generative basis (Leslie, Gelman, Gallistel); bootstrapping (Carey, Beck); rationalist learning (Margolis, Laurence); content-inexplicable acquisition (Shea) | Rips et al. 2006 / Margolis and Laurence 2008; Rey 2014 / Carey 2014 | Can learning raise expressive power? (C) | Formal account of expressive-power increase under an agreed definition | Unresolved; converged on the definition of expressive power |
| Formats (§5–6) | Magnitudes as symbols for reals (Gallistel, Gelman); analog nonconceptual ANS (Carey, Beck); rational ANS (Clarke, Beck); perceptual pluralism (Quilty-Dunn, Green); iconic perception (Block) | *BBS* 2021 (Clarke and Beck); Block 2023 | How many formats, and where the borders lie (A) | ANS exact substitution; independent forgetting of object-file features in perception | Pluralism accepted; disputes local; discreteness split into variable, value and vehicle (*refined*) |
| One LoT or many (§7) | One Mentalese (Fodor); many LoTs (Dehaene, Mandelbaum, Camp) | *TiCS* 2022; *Cognitive Science* 2022 | Shared syntax or many (A); human uniqueness (C) | Cross-domain transfer of primitives; cross-decoding of structure | Open programme; format claim supported; uniqueness graded, not categorical (*corrected*) |
| Language and thought (§8) | (a) instrument of thought (Chomsky, Berwick, Watumull); (b) LoT-first (Fodor, Pinker, Gallistel); (c) online medium (Carruthers, Spelke); (c-dev) built by language | Fedorenko et al. 2024 / Watumull 2024; Hermer-Vazquez 1999 / Ratliff and Newcombe 2008; Goel and Prado / Monti and Osherson 2012 | Vehicle of adult thought (A); constructor of concepts (A) | Late-L1 and homesigning adults on aphasia-tested tasks; generation vs evaluation in aphasia | (b) for the adult vehicle plus (c-dev) for particular concepts; "robust" qualified; "most of the camp" unsupported (*corrected*) |
| Rules vs models in deduction (§8.3) | Mental logic (Rips, Braine); mental models (Johnson-Laird, Khemlani, Byrne) | Khemlani and Johnson-Laird 2012 meta-analysis | Format of deduction (A) | Behavioural signatures that separate schemas from models | Unresolved; neither adequate for syllogisms; not decidable by localisation (*added*) |
| Memory substrate (§9) | Molecular read/write (Gallistel, King); engram connectivity (Tonegawa, Josselyn, Ryan); assemblies (Papadimitriou) | Langille and Gallistel 2020 | Where written values are stored (I); addressability (A) | Write test for a learned interval | Unresolved; addressability separated from substrate (*refined*) |
| Association (§10) | None (Gallistel); dual route (Pinker, Ullman); hybrid (Marcus); rules only (Albright, Hayes, Yang, Embick, Marantz) | Pinker and Prince 1988; Bird et al. 2003 / Ullman et al. 2005; Albright and Hayes 2003 | Whether and where association sits (A); neural mapping (I) | Multi-site matched-item aphasia study; similarity effects under frequency control | Unresolved; three challenges distinguished; infant rule evidence not robust (*corrected*) |
| Implementation and emergent circuits (§11) | Networks as implementation (Fodor, Pylyshyn, McLaughlin); integrated levels (Smolensky, Legendre); emergence (Pavlick, Geiger) | Fodor and McLaughlin 1990; Lake and Baroni 2023 / Goodale and Mascarenhas 2026 | Theories of a level or rival architectures (A/I) | Causal tokening of constituents under constrained alignment | Unresolved; peer-reviewed classical reply to meta-learning exists (*corrected*) |

Three cross-cutting observations follow from the table.

*Level confusions account for much of the disagreement.* Pietraszewski and Wertz locate the
massive-modularity dispute in a confusion of intentional and functional levels (§1). Martins
and Boeckx's challenge to single-step Merge distinguishes computational atomicity from
implementational history (§4). Rey's objection to bootstrapping is computational while
Carey's evidence is algorithmic (§5). The step from network non-overlap to the format of
thought needs four premises (§8.2). Vehicle discreteness is not format discreteness (§6);
addressability is not substrate (§9); and whether activations in a network belong to the
implementation or to the format decides what an emergent circuit shows (§11). In each case
the debate became more tractable once the levels were separated, and in several cases
(§4, §8.5, §9) the apparently opposed positions turned out to be compatible at different
levels.

*The strongest challenges often come from inside the camp, but not always.* The challenges
to Fodor's globality argument (Ludwig and Schneider, Samuels), to the cheater-detection
module (Sperber), to parser encapsulation (Altmann and Steedman), to the associative half
and the neural mapping of the dual route (Albright and Hayes, Embick and Marantz,
Longworth) and to the grammar-specific reading of SLI (Ullman) all came from theorists who
share the symbolic commitment. The most direct challenges to the aphasic dissociations for
inflection, and to meta-learned systematicity's critics, came from outside it, and the
status lines must say so.

*Several decisive experiments are specified and feasible.* The gap research turned many
"what would decide it" clauses into concrete designs: a write test for a stored interval;
late-L1 adults on aphasia-tested reasoning tasks; preregistered multi-site aphasia studies
with shared items; ablation of role subspaces in systematically generalising networks;
measurement of active incoherence constraints in real belief revision. The internal
debates are therefore less philosophical than they were.

## Summary

- [Marr:C] Fodor's globality argument is now a family of conditional complexity theorems
  for abduction, coherence and belief revision; the theorems bind every architecture,
  massive modularity and workspace proposals included, so the question has moved from
  architecture to the size of tractability parameters, while isotropy remains
  unformalised.
- [Marr:A] The empirical tests support a mixed architecture of specialised and
  domain-general systems: developmental dissociations no longer support a grammar module
  dissociated from general intelligence, encapsulation of the parser holds for structure
  generation but not for selection, and the social-contract effect is replicated while the
  dedicated module is contested.
- [Marr:C] The faculty-of-language and evolution debates are disputes among nativists about
  the number and history of generative components; the FOXP2 recent-sweep premise has
  collapsed, which weakens the gradualist genetic argument without supporting single-step
  Merge, and the Merge-evolution exchange pits a computational-level against an
  implementational-level argument.
- [Marr:C] Concept nativism versus bootstrapping turns on a definition of expressive power
  that both sides have yet to share; developmental data cannot settle it until they do.
- [Marr:A] Pluralism about formats is the majority view; separating variable, value and
  vehicle discreteness, and testing object files directly, localises the remaining
  disputes; the "many languages of thought" format claim survives while its claim of
  categorical human uniqueness must be graded.
- [Marr:A/I] Mature thought is not run in natural language in the sense of requiring the
  perisylvian language network, but some concepts are built with a public symbol system;
  network non-overlap licenses only a necessity claim, not a claim about format, and the
  mental-logic versus mental-models debate is unresolved and not decidable by localisation.
- [Marr:A/I] Addressable memory is an algorithmic property that circuit codes can realise;
  whether learned values are written in molecules is a separate, open implementational
  question awaiting a write test.
- [Marr:A] The dual-route model faces three distinct challenges and weaker infant support
  than before; meta-learned systematicity has a peer-reviewed classical reply; emergent
  circuits admit both vindicating and deflationary readings until implementation is
  established with constrained methods.

## Open questions

- In naturalistic belief revision, how many incoherence constraints are active per
  revision? If the number is small and bounded, fixed-parameter algorithms for coherence
  would make the globality problem tractable in practice (§1).
- Can a formal relevance relation be defined for which relevance-sensitive belief revision
  is provably intractable, or provably fixed-parameter tractable in a cognitively plausible
  parameter (§1)?
- Does selective disruption of the multiple-demand network, by lesion or stimulation,
  abolish cross-domain conjunction (for example geometry plus colour in reorientation)
  while leaving each single-domain inference intact (§2)?
- Do multiple-demand regions carry role-bound content, as shown by cross-condition decoding
  of agent and patient roles across content domains (§2)?
- Does a second patient with orbitofrontal or temporal-pole damage replicate R.M.'s
  selective social-contract deficit on a task other than the selection task (§2)?
- Within one visual-world experiment, does structure generation, measured by anticipatory
  looks licensed only by syntax, precede and resist the referential context that later
  selects among structures (§2)?
- Can a human-specific, language-specific computation that is not recursive combination be
  demonstrated in morphophonology, falsifying "FLN is recursion" (§3)? Do independent field
  teams using scope diagnostics find embedded clauses in Pirahã (§3)?
- Is there a formally coherent operation weaker than binary set formation that generates
  nested but not crossing dependencies, and does any non-human species compute nested but
  not crossing dependencies (§4)?
- Can bootstrapping be stated as an algorithm whose output language provably has greater
  expressive power than its input, under a definition that Carey and Rey both accept (§5)?
- Does the ANS support exact substitution, or division yielding ratios, in tasks where
  approximate and exact answers diverge; and are object-file features forgotten
  independently in perception as well as in working memory (§6)?
- Does learning a recursive primitive in geometry transfer to tone sequences at the level
  of description length, and does cross-domain structural priming survive manipulation of
  embedding depth in an independent laboratory (§7)?
- Do adults who acquired a first language late, or never, solve propositional deduction,
  bracketed arithmetic and non-verbal second-order false-belief tasks at the level of
  aphasic adults; and does severe aphasia impair the generation of deductive conclusions
  while sparing their evaluation (§8)?
- Which behavioural signature separates inference schemas from mental models in sentential
  reasoning, and does it hold in patients with severe aphasia (§8.3)?
- Can a learned interval stored in a Purkinje cell be read out, and shifted by altering a
  specific intracellular state, independently of synaptic connectivity (§9)?
- In unselected nonfluent aphasic patients, does a regular-past deficit survive
  phonological matching in a preregistered multi-site study, and does it extend to regular
  plural and third-person *-s* matched for phonology (§10)?
- In networks that generalise systematically, does ablating a putative role or filler
  subspace, located with constrained alignment maps and role-swapping controls, selectively
  abolish generalisation to novel role–filler combinations (§11)?
