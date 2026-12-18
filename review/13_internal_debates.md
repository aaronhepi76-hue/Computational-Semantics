---
title: "Internal debates of the symbolic camp"
chapter: "13"
status: reviewed
date: 2026-12-07
sources: ["13", "18", "14", "15", "16", "17", "21", "01", "02", "05", "06", "07", "08", "09", "12", "20"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Internal debates of the symbolic camp

## Introduction

Every position in this chapter accepts the commitments that define the symbolic tradition
(Chapter 00): discrete symbols whose causal role depends on their form, rules over
variables, role–filler independence and hierarchical composition. The disagreements concern
how many symbolic systems a mind contains and how they communicate; which are innate and
whether learning can add primitives; whether natural language is the medium of thought, its
constructor or its outlet; whether memory is written in molecules or circuits; and whether
systematic networks vindicate the classical claim or undermine it.

The chapter defends three claims. First, most of these debates are no longer about
*whether* cognition is symbolic but about the number, format and interfaces of symbolic
systems. Second, much of the remaining disagreement arises when an argument at one of
Marr's levels is answered with evidence from another; where this happens the chapter states
the linking inference. Third, several status lines recorded in the research notes are
contradicted by evidence elsewhere, mostly in the gap-research notes; the chapter follows
the evidence and says so, and Table 13.3 (§12), which maps all the debates, marks each
correction.

Single-mechanism network models and associative learning theories appear only as the
targets of the refutations at issue (charter §4.1). The global neuronal workspace appears
only as a candidate domain-general broadcast medium. Where a source pairs a
language-of-thought model with an excluded inference framing, only its structural claims
are reported. Abbreviations: LoT, language of thought; NL, natural language; FLN and FLB,
the faculty of language in the narrow and broad sense; ANS, approximate number system;
MD, multiple-demand.

## 1. Architecture (I): the globality argument and the complexity of central processes

**Thesis.** Fodor argued that belief fixation is global and therefore beyond classical
computation. The formal results that have since made the argument precise turn its moral
around: well-defined global problems are intractable for *every* architecture, so they
tell no more against a classical central system than against massive modularity, a
workspace or a network. What remains open is whether the parameters that confine the
intractability are small in real cognition.

### 1.1 Positions and the landmark exchange

Fodor divided the mind into transducers; *input systems* (perception, sentence parsing)
that are domain-specific, mandatory, fast, *informationally encapsulated* (unable to
consult most of what the organism believes) and shallow in output; and *central systems*
for belief fixation, which are "Quinean" (confirmation depends on the whole belief system)
and "isotropic" (anything may be relevant to anything) [@fodor1983modularity] [Marr:A].
He later argued that classical computation is sensitive only to local, syntactic
properties, whereas abduction depends on global ones such as simplicity relative to a whole
theory, and that massive modularity cannot help because something domain-general must
still route inputs to modules [@fodor2000mind] [Marr:C/A]. The argument joins a
computational-level claim (the function computed depends on the whole belief set) to an
algorithmic-level one (classical processes access only local syntax).

*Massive modularity* holds that the mind, central cognition included, consists largely of
specialised computational systems. Pinker, for whom the mind is "a naturally selected system
of organs of computation", replied that his claim does not commit him to a Turing-machine
architecture, that Fodor equates abduction with science rather than common sense, that
biological specialisation differs from Fodor's encapsulated modules, and that evolution
constrains theories of mind; Fodor kept his objections [@pinker1997mind; @pinker2005mind;
@fodor2005reply] [Marr:C/A]. Evolutionary psychology supplied the adaptationist argument
[@tooby1992psychological]. Sperber extended modularity to central thought and argued that
flexibility emerges from competition among modules for resources [@sperber1994modularity;
@sperber2005modularity]; Barrett proposed an "enzymatic" architecture of devices drawing on
a common pool, and with Kurzban argued that critics attack properties modularists never
required [@barrett2005enzymatic; @barrett2006modularity]; Carruthers made NL sentences the
medium that integrates module outputs, which Machery argued does not explain content
flexibility, and Carruthers replied [@carruthers2006architecture; @machery2008massive;
@carruthers2008fodor] [Marr:A].

Between the poles, Samuels's "Library Model", a general processor operating over innate,
domain-specific bodies of information, fits the evolutionary arguments as well as massive
modularity does [@samuels1998evolutionary] [Marr:A]. Inside the classical camp, Ludwig and
Schneider argue that Fodor's official argument is self-defeating and a reconstruction
unsound, Samuels that problems of relevance are not special to classical computation, and
Schneider builds a computational central system modelled on the global workspace
[@ludwig2008fodor; @samuels2010classical; @schneider2011language] [Marr:C/A]. Pietraszewski
and Wertz call the whole debate ill-posed, because Fodorian modules are intentional-level
constructs and evolutionary psychology's are functional-level descriptions of mechanisms
[@pietraszewski2022why] [Marr:C/A].

### 1.2 What the complexity results show

The *frame problem* began as the logical problem of stating an action's effects without
listing its non-effects [@mccarthy1969philosophical; @pylyshyn1987robot]; Dennett recast it
as the problem of determining what is relevant to update [@dennett1984cognitive]; and Fodor
used it to support isotropy [@fodor1983modularity; @fodor2000mind] and called it "Hamlet's
problem", a problem of inductive relevance [@fodor1987modules]. The logical version is
widely regarded as solved, the epistemological one is not, and there is no complexity proof
of the frame problem as such [@shanahan2016frame] [Marr:C]. There are proofs for the
well-defined problems a global belief-fixation process must solve (Table 13.1). A problem is
*intractable* when no polynomial-time algorithm solves it unless P = NP or a related
conjecture fails, and *fixed-parameter tractable* in a parameter *k* when its
super-polynomial cost depends only on *k*, so that it is solved quickly whenever *k* is
small.

Table 13.1. Complexity of the central problems behind the globality argument [Marr:C]

| Problem | Result | Tractable cases | Sources |
|---|---|---|---|
| Abduction: most plausible composite explanation of all data | NP-hard; sources are incompatible hypotheses, cancellation, maximum plausibility | A restricted class | [@bylander1991computational] |
| Logic-based propositional abduction | Complete for the second level of the polynomial hierarchy; some prioritised versions at the third | Essentially only when the knowledge base cannot express both causal links and conflicts | [@eiter1995complexity; @nordh2008what; @fellows2012parameterized] |
| Belief revision: does a formula follow from the revised base? | Π2P-complete for most operators; Dalal's lower | Horn bases; small updates for model-based operators | [@eiter1992complexity] |
| Coherence as constraint satisfaction | NP-hard (from MAX-CUT) | Fixed-parameter tractable in the number of negative constraints | [@thagard1998coherence; @millgram2000coherence; @vanrooij2003tractable] |
| Truth-table consistency | 138 independent beliefs exceed the history of the universe | "Minimal" rationality | [@cherniak1984computational; @cherniak1986minimal] |

Three conclusions follow. First, "globality" is formalised for specific problems: if
belief fixation computes any of these functions over unrestricted inputs, it is intractable
unless P = NP or the polynomial hierarchy collapses. "Isotropy" is not, because, on this
chapter's assessment (not a claim of a cited source), relevance has no agreed formal
definition, and no complexity result was found for a model of revision that builds in a
relevance relation [Marr:C]. Second, the results bind every architecture. By
the *invariance thesis* (widely accepted, though a thesis rather than a theorem),
complexity classes hold up to a polynomial factor across reasonable machine models,
networks included, and polynomial parallelism cannot make an exponential cost polynomial
[@frixione2001tractable; @vanrooij2003tractable] [Marr:C]. Haselager and van Rappard argue
that the frame problem arises for network models too [@haselager1998connectionism]
[Marr:A]. The central computations of probabilistic rivals to classical models are also
intractable and are not rescued by approximation [@kwisthout2011bayesian] [Marr:C], a
result stated here only as a limit on those rivals. Samuels argues that tractability gives
no reason to prefer massive modularity [@samuels2005complexity], and Rich and colleagues
prove that massive modularity, like adaptive-toolbox and resource-rational proposals, only
relocates intractability from the cognitive to the evolutionary level: finding a tractable
architecture of each kind is itself intractable, whereas adapting a classically rational
architecture, whose run-time computation is the intractable part, is tractable
[@rich2020how] [Marr:C]. A related theorem limits acquisition by
learning, not run-time computation: even under idealised conditions, no learning mechanism
can in polynomial time, for arbitrary data distributions, learn a bounded program that
behaves human-like non-negligibly better than chance unless NP ⊆ BPP
[@vanrooij2024reclaiming] [Marr:C]. Third, the parameterised
*tractable-cognition thesis* (a capacity is tractable if it is fixed-parameter tractable
in parameters that are small in the inputs actually met) turns pessimism into a
measurable question, such as how many incoherence relations a real revision involves
[@vanrooij2008tractable; @vanrooij2019cognition] [Marr:C].

**Challenges and responses.** The workspace answer to Fodor holds that relevance is
assessed in parallel by specialists competing for broadcast, so no serial search is needed
[@shanahan2005applying] [Marr:A]. Because the theorems are computational-level and
architecture-invariant, this algorithmic proposal still owes a tractability proof for the
function it computes (an inference from the formal results, not a published refutation). A
Fodorian can reply that the theorems concern idealised exact problems while his worry was
relevance itself; no complexity result was found for a model of revision that builds in a
relevance relation [Marr:C].

**Status and open problem.** The research note's decisive test, "a tractable classical
algorithm for relevance-sensitive belief revision ... or a proof that none exists", is
half-decided: unless P = NP, no architecture has a tractable exact algorithm for the general
problems. Open are whether real revision stays within tractable parameter ranges and whether
some formal relevance relation makes relevance-sensitive revision provably intractable or
fixed-parameter tractable.

## 2. Architecture (II): the empirical tests of modularity

**Thesis.** The evidence supports a mixed architecture, with specialised systems at the
input level and probably for some content domains alongside a domain-general network. The
developmental and genetic evidence for innate, grammar-specific modules has weakened
markedly; encapsulation is graded by processing stage; and the best-known evidence for
content-specific central modules establishes a replicated effect but not the module.

### 2.1 What dissociations can show

The inference from a *double dissociation* (group 1 impaired on X but not Y, group 2 the
reverse) to separable components requires that damage subtract components without creating
new processes [@shallice1988neuropsychology] [Marr:A]. Coltheart makes domain-specificity the
defining property of a module, leaving innateness and Fodor's other properties as separate
empirical questions [@coltheart1999modularity]. A network simulation, the target model,
produced a double dissociation without separate modules [@plaut1995double]; Van Orden and
colleagues argue that the inference presupposes modularity [@vanorden2001double], and Davies
replies that it is an inference to the best explanation strengthened by lesion location and
converging methods [@davies2010double] [Marr:A]. Marcus adds that overlapping deficits are
predicted by modules derived from shared ancestors ("descent with modification")
[@marcus2006cognitive] [Marr:A/I]. In each case the link runs from a lesion–behaviour
pattern [Marr:I] to separable computations [Marr:A].

### 2.2 Developmental dissociations and the grammar module

In the 1990s the strongest case for an innate grammar module was a developmental double
dissociation: grammar impaired and intelligence spared in specific language impairment
(SLI), the reverse in Williams syndrome (WS). Neither half survives intact [Marr:A].

Gopnik described a "feature-blind" grammar in the KE family, inherited as a single dominant
trait [@gopnik1990feature; @gopnik1991familial], and Ullman and Gopnik read affected
members' failure to overregularise as a rule deficit compensated by memory
[@ullman1999inflectional] [Marr:A]. Vargha-Khadem and colleagues found that the phenotype
"transcends impaired generation of syntactical rules", including a striking articulatory
impairment and intellectual and orofacial praxic deficits, so the family "provides no
support for the existence of 'grammar genes'" [@varghakhadem1995praxic]; affected members
have "remarkably similar profiles" to adult aphasics, though the aphasics did better on
several tests, and the authors suggest a common impairment in sequencing movement or
procedural learning, or alternatively an articulation deficit separate from a general
developmental delay [@watkins2002behavioural] [Marr:A]; they also show abnormalities in
motor and speech regions including the caudate [@varghakhadem2005foxp2] [Marr:I]. The causal
mutation is in FOXP2 [@lai2001forkhead], an entry point into speech and language pathways
rather than a gene for grammar [@marcus2003foxp2] [Marr:I].

For SLI, Ullman, himself a dual-route theorist, attributes it to a deficit of
fronto-basal-ganglia procedural memory affecting grammar and non-linguistic skills alike
[@ullman2005specific; @ullman2020neurocognition] [Marr:A/I]. Van der Lely argues that one
subgroup, grammatical SLI, has a grammar-specific deficit, citing a boy with normal
nonverbal performance and severe grammatical impairment, a selective event-related
potential (ERP) abnormality to syntactic violations and
failure to build filler–gap dependencies [@vanderlely1998evidence; @vanderlely2005domain;
@fonteneau2008electrical; @marinis2007online] [Marr:A]; no large independent replication of
the subgroup criteria was located. In 173 twin pairs, tense marking and
phonological short-term memory were each heritable with minimal overlap
[@bishop2006distinct] [Marr:A/I]: separable components, not a grammar module. Most SLI has a
multifactorial basis [@bishop2006what], and the CATALISE consensus dropped the nonverbal
discrepancy criterion [@bishop2017phase].

For WS, Clahsen and Almazan reported four children with intact syntax and regulars but
error-prone irregulars [@clahsen1998syntax; @bellugi2000neurocognitive]; the irregular deficit
failed to replicate in 21 participants once verbal mental age was controlled, although the WS
group generalised less to novel strings [@thomas2001past], and WS language is no better than
nonverbal ability predicts
[@karmiloffsmith1997language; @brock2007language] [Marr:A]. What survives matters: people
with WS know scope, c-command (a relation defined over hierarchical constituent structure,
not linear order) and De Morgan's laws, and reflexive binding is intact while
pronoun constraints and raising are delayed [@musolino2010uncovering; @perovic2007complex]
[Marr:C/A], structure-dependent principles developing despite low general ability.
Karmiloff-Smith adds that WS infants show the reverse of the adult profile, so end states do
not reveal starting states [@paterson1999cognitive]; that developmental inference needs a
"residual normality" assumption that is often violated [@thomas2002developmental]; and that
modules emerge by "modularisation" [@karmiloffsmith1992beyond; @karmiloffsmith1998development]
[Marr:A]. The residual case for a grammar module is a contested subgroup, separable
heritable components and delayed structure-dependent principles; none is a clean double
dissociation [Marr:A].

### 2.3 Encapsulation of the parser

The parser was Fodor's paradigm input module. For vision, Pylyshyn argued that early vision
is cognitively impenetrable, and Firestone and Scholl found no claimed top-down effect
compelling once a few pitfalls were controlled [@pylyshyn1999vision; @firestone2016cognition;
@mandelbaum2018seeing] [Marr:A]. Language gives a graded picture [Marr:A]. Both meanings of
an ambiguous word are briefly active even in biasing context [@swinney1979lexical], though
context can make access selective or reorder it [@tabossi1988accessing; @duffy1988lexical].
*Garden paths* (temporary misanalyses of locally ambiguous sentences) predicted by *minimal
attachment*, the preference for the analysis with the fewest phrase-structure nodes
[@frazier1978sausage; @frazier1982making], and
regardless of the animacy of a reduced-relative head [@ferreira1986independence] supported an
autonomous parser; a constraint-based model, the target, motivated contrary animacy results
[@trueswell1994semantic], which a further re-run did not reproduce [@clifton2003use].

The decisive interactive challenge came from inside the camp. Altmann and Steedman showed
that a two-referent context shifts attachment, in a symbolic, "weakly" interactive model in
which context selects among analyses the parser proposes [@altmann1988interaction]; Clifton
and Ferreira replied, and Britt found the effect only for verbs with optional arguments
[@clifton1989ambiguity; @britt1994interaction]. A two-referent visual display eliminated
garden-path looks [@tanenhaus1995integration; @spivey2002eye]. Five-year-olds' final
interpretations followed verb bias alone, though their eye movements showed an emerging
sensitivity to the scene, a pattern the authors read as support for a constraint-based
lexicalist account rather than an autonomous parser [@snedeker2004developing]; and the
garden-path looks appeared only with a preview of a display containing few objects
[@ferreira2013language]. ERP evidence for an encapsulated first
syntactic stage, which reads an early negativity [Marr:I] as the signature of a syntax-first
computation [Marr:A], is uncertain rather than refuted [@friederici2002towards;
@steinhauer2012early]. Lexical access looks modular, and structure generation is compatible
with autonomy, although no study has separated its time course from that of selection;
selection among generated structures draws on discourse and the visual scene within a few
hundred milliseconds [Marr:A].

### 2.4 The social-contract exchange

Few people choose the falsifying cards in the abstract Wason selection task, but many do for
some thematic contents [@wason1968reasoning; @griggs1982elusive] [Marr:A]. Cheng and Holyoak
proposed learned permission schemas [@cheng1985pragmatic; @cheng1989natural]; Cosmides
proposed evolved social-contract algorithms with a cheater detector, reporting facilitation
for unfamiliar contracts and cheater-detecting choices for "switched" ones
[@cosmides1989logic; @cosmides1992cognitive] [Marr:C/A]; choices shift with the perspective
taken [@gigerenzer1992domain; @manktelow1991social]. The sharpest challenge came from a
modularist: Sperber, Cara and Girotto derived selections from relevance-guided comprehension
and elicited correct performance in non-deontic domains [@sperber1995relevance]; Fiddick,
Cosmides and Tooby replied that domain-specific systems "override content-general relevance
factors" [@fiddick2000interpretation]; Sperber and Girotto rejoined that the task "should be
discontinued" [@sperber2002use] [Marr:A]. Fodor called the effect "a materials artifact" of
deontic logical form, and Beaman replied [@fodor2000why; @beaman2002why]; Carlisle and Shafir
obtained the pattern without any cheater context [@carlisle2005questioning]. For the module:
performance rises only when violations reveal intentional cheating
[@cosmides2010adaptive]; Shiwiar horticulturalists detect cheaters as well as Harvard
students [@sugiyama2002cross]; patient R.M., with bilateral limbic damage, was selectively
impaired on social contracts relative to matched precautions [@stone2002selective]
[Marr:A/I]; and imaging dissociates the two rule types [@fiddick2005social;
@ermer2006theory] [Marr:I].

*Correction.* The research note marked the paradigm "contested (interpretation)". The gap
note separates two claims: the content effect recurs across studies, cultures and methods
and is replicated, although no preregistered replication was located; the inference to a
cheater-detection module is contested, and its neural support rests on one patient, not
replicated as a lesion finding, and two imaging studies. Even granted, it shows domain-specific
inference, which the Library Model and Fodor's modest modularity accommodate, not that all
central cognition is modular [@samuels1998evolutionary] [Marr:A].

### 2.5 The domain-general medium

Imaging shows both predictions at once [Marr:I]: a few regions are highly specialised (faces,
places, bodies, visual words, other minds; the specificity of language regions Kanwisher
treats as unresolved) [@kanwisher2010functional], and frontoparietal MD regions respond in
the same voxels to arithmetic, working memory and inhibition, beside the specialised ones
[@fedorenko2013broad; @duncan2010multiple]. In 80 patients, MD-weighted but not
language-weighted damage predicted loss of fluid intelligence [@woolgar2018fluid] [Marr:I].
Reading these data as a mixed architecture [Marr:A] assumes that selective regions run
specialised computations and that shared voxels run one shared computation rather than
co-located distinct ones; the lesion result, which tests necessity, supports the second
assumption more directly than the imaging (an inference, not the study's claim). The
global neuronal workspace posits long-distance neurons that, when mobilised into a
coherent state, make one representation available to many specialised processes, and is
said to be needed for "novel combinations of operations" [@dehaene1998neuronal;
@dehaene2001towards; @mashour2020conscious] [Marr:A/I]. A preregistered adversarial test of
it as a theory of conscious access (256 participants) confirmed some of its predictions but
found a general lack of "ignition" at stimulus offset and limited prefrontal representation
of certain conscious dimensions; proponents reply that onset ignition and frontal–sensory
synchronisation validate key predictions and that the design could not test the theory's
central claim [@cogitate2025adversarial; @naccache2025gnw] [Marr:I]. The test did
not ask whether broadcast is needed for cross-domain combination. Barrett's pool, Sperber's
competition and the workspace all posit a shared medium, so the live question is whether it
has a domain-general syntax or is a bulletin board (an inference in the debates note) [Marr:A];
no study has tested whether MD regions carry role-bound content.

**Status.** Unresolved but narrowed to a mixed architecture, with the origin of
specialisation (innate module or modularisation) open. The decisive test is causal: does
disrupting a putative domain-general medium abolish cross-domain combination while sparing
single-domain inference?

## 3. Recursion and the faculty of language

**Thesis.** The faculty-of-language exchange is a dispute among nativists about how many
generative components are uniquely human and linguistic. On the "capacity" reading of
recursion the Pirahã data cannot decide it, and the recent-selection premise of the genetic
critique is unsupported, so the genetic argument no longer discriminates between the
hypotheses; this does not strengthen the recursion-only hypothesis.

Hauser, Chomsky and Fitch (HCF) hypothesised that FLN "only includes recursion" and is the
only uniquely human component of language [@hauser2002faculty] [Marr:C]. Pinker and
Jackendoff replied that much uniquely human grammar is not recursive (phonology, morphology,
case, agreement, words), that a gene selected in the human lineage and other evidence tell
against the hypothesis, and that language is "a complex adaptation for communication which
evolved piecemeal" [@pinker2005faculty]; Fitch, Hauser and Chomsky answered that the critics
blur FLN and FLB, and Jackendoff and Pinker replied [@fitch2005evolution;
@jackendoff2005nature] [Marr:C]. Behind the exchange lie two architectures: Minimalism's
single engine, Merge, feeding the interfaces [@chomsky1995minimalist] (Chapter 02), and
Jackendoff's *Parallel Architecture*, with phonology, syntax and semantics as separate
generative components linked by interface rules, plus Culicover and Jackendoff's *Simpler
Syntax* [@jackendoff2002foundations; @culicover2005simpler; @jackendoff2011human]
[Marr:C/A]. Hierarchical computation outside language (§8.5) [@tettamanti2009syntax]
[Marr:A/I] and a Universal Generative Faculty proposed by Hauser and Watumull as the source
of expressive power in language, mathematics, morality and music [@hauser2017universal]
[Marr:C] sit uneasily with FLN being *language*-specific, though not with its being
human-specific; the second is stated only at the level of the paper's title, since neither
its text nor an abstract could be checked.

*Pirahã.* Everett reported that Pirahã lacks embedding, number and quantifiers and argued
that this falsifies HCF [@everett2005cultural; @everett2009piraha]; Nevins, Pesetsky and
Rodrigues found "strong syntactic and semantic evidence" for embedded clauses in Everett's
own earlier data [@nevins2009piraha; @nevins2009evidence]; a corpus study found "no
unambiguous evidence" of recursive embedding, "plausibly consistent" with a finite-state
language though not uniquely so [@futrell2016corpus] [Marr:C]. Watumull and colleagues argue
that HCF's recursion is a recursively specified generative function, so a language without
embedded outputs would not falsify FLN [@watumull2014recursion; @fitch2010three] [Marr:C].

*The genetic premise.* Pinker and Jackendoff cited evidence of recent selection on FOXP2
[@enard2002molecular; @pinker2005faculty]; HCF assigned FOXP2 to FLB [@fitch2005evolution]
[Marr:C/I]. The gap note shows that the premise of recent selection on FOXP2 in modern
humans is unsupported, while selection on the human lineage before the split from
Neanderthals is neither established nor excluded. Neanderthals carry both derived
changes, placing them before the common ancestor of some 300,000 to 400,000 years ago
[@krause2007derived] (questioned on gene-flow and contamination grounds by
@coop2008timing); a human-derived regulatory change remains a candidate for a later sweep
[@maricic2013recent]; and a reanalysis of hundreds of genomes found no
evidence of recent selection, the original signal "appears to have been due to sample
composition" [@atkinson2018evidence; @fisher2019human] [Marr:I]; humanised mice show altered
striatal circuits [@enard2009humanized; @fisher2017evolution] [Marr:I]. The argument's first
premise (the KE phenotype affects non-recursive grammar) survives, but the phenotype is
centred on orofacial sequencing, which HCF placed in FLB; so the genetic argument no longer
discriminates between piecemeal adaptation and the recursion-only hypothesis. Its
inferential chain was long: gene [Marr:I] to
phenotype [Marr:A] to the content of FLN [Marr:C].

**Status and open problem.** Unresolved and partly definitional; Minimalism versus the
Parallel Architecture is a live question of grammatical architecture, and Pirahã is
empirically unsettled and, on the capacity reading, not decisive. What would decide FLN is a
human-specific, language-specific computation that is not recursive combination (for example
in morphophonology); for Pirahã, independent elicitation with scope diagnostics.

## 4. The evolution of language: gradual adaptation or single-step Merge

**Thesis.** Both camps agree that the faculty as a whole evolved in many steps; they disagree
about whether the core combinatorial operation can be decomposed, and their main arguments
sit at different Marr levels and are not strictly incompatible.

Pinker and Bloom argued that grammar is "a complex mechanism tailored to the transmission of
propositional structures through a serial interface" and so evolved by selection; Jackendoff
and Progovac proposed intermediate stages [@pinker1990natural; @jackendoff1999possible;
@progovac2015evolutionary] [Marr:C]. Bolhuis, Tattersall, Chomsky and Berwick hold that the
property to explain is hierarchical structure built by one operation forming the set {a, b},
which likely emerged some 70,000 to 100,000 years ago [@bolhuis2014language;
@berwick2016why] [Marr:C]. They infer the date from the archaeological record of symbolic
objects, not from FOXP2, which they place on the externalisation side, so the failure of the
recent FOXP2 sweep premise (§3) neither supports nor dates single-step Merge. Hauser and
colleagues find "a poverty of evidence" on ancestral computation [@hauser2014mystery]
[Marr:C].

Martins and Boeckx argue that inferring a single step from the atomicity of Merge treats
computational simplicity as implementational (genetic, neural) simplicity, and propose two
steps: external Merge yielding nested, context-free dependencies, then internal Merge
yielding crossing, mildly context-sensitive ones [@martins2019language] [Marr:C/I]. Berwick
and Chomsky reply that this rests on "a serious misunderstanding of binary set formation as
well as formal language theory" and that binary set formation cannot be decomposed, while
agreeing that language evolution involved many steps [@berwick2019all] [Marr:C]. Martins and
Boeckx's point is that an operation atomic in a computational description can have a
multi-step implementational history; Berwick and Chomsky's is that no weaker *operation*
generates the intermediate structures. Both can be true. Comparative data bear only
indirectly: trained macaques and crows generate centre-embedded bracket sequences
[@ferrigno2020recursive; @liao2022recursive], contested for the crows by an associative
account [@rey2023associative] (Chapter 06) [Marr:A]. These studies test nested sequences
only; none reviewed here tests crossing dependencies, the contrast the 2019 exchange turns
on, in any species (an inference from the notes).

**Status and open problem.** Unresolved. The formal question is well posed: is there a
coherent operation weaker than binary set formation that yields nested but not crossing
dependencies? Its empirical counterparts are a non-human system with that profile, or genes
tied to hierarchical structure building, of which none has been found.

## 5. Concept nativism versus bootstrapping

**Thesis.** The dispute has narrowed to whether learning can increase expressive power under
a definition both sides accept. Until it is fixed, developmental evidence cannot settle
the dispute; cases beyond number widen the empirical base but strengthen the
underdetermination objection in principle.

Fodor argued that if learning is hypothesis formation and confirmation, the learner must
already represent the hypothesis, so learning cannot increase expressive power and most
lexical concepts are innate or acquired non-inferentially [@fodor1975language;
@fodor1981present; @fodor1998concepts; @fodor2008lot] [Marr:C]. Carey holds that the
initial state includes innate conceptual representations, that development includes
discontinuities yielding more powerful systems, and that *Quinian bootstrapping* produces
them: public symbols are learned as placeholders whose meanings are fixed by their
interrelations, and analogy, induction and thought experiment then give them content,
yielding new primitives [@carey2004bootstrapping; @carey2009origin; @carey2011precis;
@carey2011concept] [Marr:A].

The objections form three families [Marr:C]. *Circularity*: Fodor's argument above,
applied to Carey's proposal, is that analogy and bootstrapping presuppose the expressive
power they are meant to explain, since an analogy must be understood and bootstrapping
confirms only hypotheses that are already expressible [@fodor1975language;
@fodor1981present; @fodor2008lot]; the application to Carey is the research note's, not a
verified statement of Fodor's. Fodor also reviewed *The Origin of Concepts* in the *Times
Literary Supplement* in 2010; the review could not be verified, so what it says is known only
from others' summaries and is not relied on here. Rey argues that bootstrapping selects only
among already expressible hypotheses, doubts that evidence about children can
bear on the logico-semantic question of expressive power, and concludes that learning can
raise psychological but not semantic expressive power [@rey2014innate]. *Underdetermination*:
Rips and colleagues argue that "the next word denotes one more" cannot pick out the natural
numbers from cyclic and other deviant sequences [@rips2006giving; @rips2008numerical;
@rips2008children]. *Incommensurability*: Rips and Hespos ask why systems linked by a
bootstrapped translation are incommensurable, and whether bootstrapping separates meaning
change from belief change [@rips2011rebooting]. A rival nativism posits an innate generative
basis (ONE plus a successor-like operation) [@leslie2008generative], which Carey criticises
for lacking ontogenetic evidence [@carey2009number].

Replies either reconceive learning or deny that acquisition must be explicable by content.
Margolis and Laurence argue that, given a suitable initial system, induction can support
larger integer concepts, and that strong rationalist nativism is compatible with robust
learning [@margolis2008learn; @margolis2011learning; @laurence2024building]; Weiskopf treats
concept learning as coming to token a new representation under epistemically sensitive
control [@weiskopf2008origins]; Beck argues that computational constraints give initially
empty symbols new conceptual roles [@beck2017bootstrapping]; Buijsman that hypotheses about
number can be tested without the target concepts [@buijsman2021acquiring]; De Benedetto and
Poth propose iterated hybridisation of representational domains
[@debenedetto2025bootstrapping] [Marr:C/A]. Shea argues that Carey sidesteps the paradox by
rejecting the assumption that acquisition must be explicable by content [@shea2011acquiring;
@shea2011new]; Carey replies that new primitives can be learned by easy and hard routes
[@carey2014learning] [Marr:A]. Carey's 2015 answer to the circularity critics, among whom
she lists Fodor's review, Rey, and Rips and colleagues, takes three versions of the
challenge in turn [@carey2015theories, pp. 154–157] [Marr:A]. Analogy needs structures that
already exist, but bootstrapping is extended in time, so the memorised count list, at first
a "meaningless placeholder structure", and enriched representations of one to four are both
built before they are aligned. The child's induction needs only the ability to subtract one
or two individuals from small sets and "is not yet the successor function". Constraints on
induction are "everybody's problem". She also concedes, conditionally, that her critics
"could turn out to be right" that the initial state can already express arithmetic, while
adding that they provide no evidence for it, and that in that case she would no longer claim
that this episode increases expressive power
[@carey2015theories, p. 134]. The replies move the dispute from which contents a system can
express [Marr:C] to which representations exist at each step of learning [Marr:A]. A model
that composes a preselected set of primitive operations was claimed to make bootstrapping
well founded (its inference framing is out of scope); Rips and colleagues reply that its
learned concept is not discontinuous with its primitives, so it "accords better with" Fodor,
and that its partial knowledge fits infinitely many non-standard meanings
[@piantadosi2012bootstrapping; @rips2013statistical] [Marr:C/A]. Two further routes to
number compete: composition of core-system outputs by NL semantics [@spelke2017core] and a
LoT shared by geometry and arithmetic [@dehaene2025origins] [Marr:C/A].

*Beyond number.* The gap note on conceptual change supplies non-integer cases [Marr:A]:
5- to 7-year-olds mix "heavy" with "heavy for its size", which Smith, Carey and Wiser read as
one undifferentiated weight/density concept that splits only at 8 to 9 years
[@smith1985differentiation]; preschoolers' concepts of living things are embedded in an
intuitive psychology, with an intuitive biology built later [@carey1985conceptual]; and
children's acceptance of numbers between 0 and 1 goes with the induction that numbers can be
divided indefinitely [@smith2005never]. In 82 six-year-olds, executive functions predicted
gains from training on vitalist biology but not on animal facts, and vocabulary the reverse
[@bascandziev2018role] [Marr:A], so conceptual construction draws on domain-general
resources. Each case is coordinated change across a set of beliefs, so the cases widen the
evidence but press Rips and Hespos's second puzzle (gap-note inference) [Marr:C].

How much bootstrapping must add depends on the starting point. Pinker treats word meanings
as assemblies of a modest set of innate primitives, against Fodor's extreme nativism
[@pinker2007stuff]; Spelke places core knowledge between perception and explicit concepts,
whereas Carey now places it on the perceptual side [@spelke2024precis; @carey2024role]
[Marr:C]. The levels diverge: Rey's and Rips's objections concern what a hypothesis space
can contain [Marr:C], Carey's evidence concerns which representations children use and when
[Marr:A], and an algorithm exists only for the analogical sub-step, in structure-mapping
models [@gentner1997analogical], and for the integer case [@piantadosi2012bootstrapping]
[Marr:A]. Outside number, concepts such as density or *alive* have no axiomatisation against
which a deviant interpretation could be tested, so underdetermination is weaker in practice
and stronger in principle (gap-note inference) [Marr:C].

**Status and open problem.** Unresolved; the developmental facts are largely agreed
(Chapter 07), their interpretation is not. By Carey's conditional concession, the number case
also turns on an open empirical question: which logical and numerical resources are present
before the count list is learned. What would decide it is a formal specification of
bootstrapping that provably yields greater expressive power than its inputs without
presupposing it, or a proof that none exists, under a definition both Carey and Rey accept.

## 6. Formats: analog magnitudes, iconic and discursive representation

**Thesis.** Pluralism about formats is now widely accepted inside the camp (no survey
measures how widely), and the remaining disputes are local: which systems use which format.
The gap evidence sharpens them by distinguishing three kinds of discreteness and by testing
object files directly.

Gallistel and Gelman treat non-verbal magnitudes as symbols for real numbers
[@gallistel2000nonverbal]; Carey treats the ANS as analog, probably iconic (her "guess") and
inexact, with exact
small-set representation limited to three or four items [@carey2009origin]; Beck argues that
analog magnitudes violate the Generality Constraint (roughly, that conceptual constituents
recombine freely with one another) and so have nonconceptual content
[@beck2012generality; @beck2015analogue]; Clarke and Beck argue that the ANS represents
natural and rational, but not irrational, numbers [@clarke2021number; @clarke2021numbers]
[Marr:A]. For perception, Fodor held that icons lack canonical decomposition
[@fodor2007revenge]; Quilty-Dunn and Green argue for *perceptual pluralism* with discursive,
slot-structured object files [@quiltydunn2020perceptual; @green2021object]; Block holds that
perception is constitutively iconic and that the LoT-like evidence concerns perceptual
working memory, "a discursive envelope" around iconic remnants [@block2023border;
@block2023perception] [Marr:A]. In the imagery debate, Pearson and Kosslyn argue that at least
one depictive format exists, against Pylyshyn's tacit-knowledge account
[@pylyshyn2002mental; @pearson2015heterogeneity] [Marr:A/I]. Maley argues that analog need
not mean continuous [@maley2011analog] [Marr:A].

*Three kinds of discreteness.* The gap note on navigation codes distinguishes *variable
discreteness* (distinct registers, each with its role), *value discreteness* (each register
takes disjoint, finitely differentiated values, after Goodman's syntactic requirements on
notational schemes, as opposed to dense ones) and
*vehicle discreteness* (cells, columns and modules are countable parts) [@lewis1971analog;
@goodman1968languages] [Marr:A]. Vehicle discreteness is implementational and settles nothing
about format [Marr:I]. Magnitude codes fail value discreteness but meet variable discreteness:
numerosity, heading and home vector are distinct registers read by type-specific operations
[Marr:A]. Gallistel's "magnitude symbol" is a variable-discrete token for a continuous
quantity, and he argues that stored quantities are more plausibly carried by a combinatorial
than a rate code [@gallistel2009memory; @gallistel2017coding] [Marr:A/I]. The grid code shows
the categories coming apart: a few discrete modules with distinct scales
[@stensola2012entorhinal], combined with combinatorial capacity [@fiete2008grid] and error
correction for analog variables [@sreenivasan2011grid], each carrying a continuous phase. It
is analog-valued but digit-structured, provided that downstream readers decode the modules
separately, as residue-code analyses assume but no experiment has shown; otherwise the
modules are discreteness of the vehicle only [Marr:A/I]. Since the code corrects errors
without discrete values, the usual rationale for value discreteness, robust storage, is met
without it (gap-note inference) [Marr:C/A]. On this analysis part of the
Gallistel–Carey dispute dissolves: both treat magnitudes as variable-discrete, and they differ
on value format and on systematic recombination with arbitrary predicates, where Beck's
argument bites (gap-note inference).

*Object files tested directly.* Features of one object are forgotten independently
[@fougnie2011object; @markov2021realworld]; storage can use content-independent pointers
[@thyer2022storage]; same-dimension features compete while different dimensions are stored in
parallel [@wheeler2002binding] [Marr:A]; and an electrophysiological load index tracks
objects, not features [@luria2011shape] [Marr:A/I], if its amplitude indexes the number of
items stored. This favours the multiple-slots view over whole-object iconic
storage, though Block's reply (working memory, not perception) is untouched. A further split
divides discrete *indexes* from discrete *content*: all-or-none signatures
[@zhang2008discrete; @rouder2008assessment] sit beside evidence for a graded shared resource
[@bays2011storage], and a hybrid of discrete pointers indexing graded feature content fits
both [@buschman2011neural] [Marr:A/I].

**Status and open problem.** Active, with local disputes (ANS content, the
perception–working-memory border). Decisive tests: whether the ANS supports exact
substitution or division into ratios where approximate and exact answers diverge; whether
object-file features are lost independently in perception as well as in working memory.

## 7. One language of thought or many

**Thesis.** "Many languages of thought" is a research programme with an empirical signature.
Its claim about the *format* of human representations survives; its claim that these formats
are categorically absent in other primates must be restated as a graded difference.

Fodor's LoT is a single amodal system [@fodor1975language; @fodor2008lot]. Dehaene and
colleagues propose "multiple internal languages of thought", each discretising a domain with a
small symbol set and recursive composition into "mental programs"; minimum description length
(MDL, the length of the shortest program generating a stimulus) predicts behaviour and brain
activity, in circuits distinct from the language areas [@dehaene2022symbols] [Marr:A/I].
Quilty-Dunn, Porot and Mandelbaum find six LoT properties (discrete constituents, role–filler
independence, predicate–argument structure, logical operators, inferential promiscuity,
abstract content) across perception, development and comparative cognition, while granting
many formats [@quiltydunn2023best; @quiltydunn2023language; @mandelbaum2022problems]; Camp and
Rescorla argue that maps are a distinct combinatorial format [@camp2007thinking;
@rescorla2009cognitive]; and a review of the neural evidence finds distinct but complementary
map-like and sentence-like codes [@frankland2020concepts] [Marr:A/I].

*Correction.* The research note stated that "non-human primate data fit simpler non-symbolic
models". The original evidence was a geometric regularity effect in all human groups tested,
absent in baboons, whose data a convolutional network (CNN) captured
[@sablemeyer2021sensitivity] [Marr:A]. The comparative gap note qualifies it: baboons show
"a small contribution of the LoT representations" at slow presentation, and humans, unlike
baboons, used self-pacing to look longer at complex shapes [@sablemeyer2026comparing];
macaques and baboons carry reliable "symbolic" feature weights, comparable to preschoolers
in one task version and correlated (0.71) with a rotation-invariant visual model, and the
authors conclude that "what appears to be symbolic representation may largely emerge from
rotation-invariant encoding" [@li2026continuity]; and on two shape tasks large-data vision
networks predict human performance better than the symbolic model, though they fall short on
geometric drawings [@pajot2026neural] [Marr:A]. A crow result [@schmidbauer2025crows] is
contested by a re-analysis favouring a perceptual model (preprint)
[@sablemeyer2025response]. Because the CNN diagnostic is itself under strain, the strongest
support for the format claim comes from tests less exposed to it: a regularity effect
appears in congenitally blind adults exploring shapes by touch, where a symbolic model
outpredicts a visual CNN [@adriano2025sensitivity], and baboons trained on perpendicularity
and parallelism still show no regularity effect (preprint) [@dighierobrecht2026testing]
[Marr:A]. Neither is decisive: the first still rests on a model comparison, and the second
is not yet peer reviewed.

*One syntax or many?* The research note observed that "many LoTs" is ambiguous between many
vocabularies over one shared syntax and genuinely different syntaxes. Bracketing in
arithmetic was reported to prime relative-clause attachment across languages
[@scheepers2011structural; @scheepers2019hierarchical; @pozniak2018cross], and left- or
right-branching equations and adjective–noun–noun compounds to prime each other in both
directions [@scheepers2014bidirectional] [corrected by verifier]; music
and action structure were reported to prime across domains while flat sequences did not
[@vandecavey2016domain] [Marr:A]. A dual-task result, that visual recursion is acquired as
well under heavy verbal interference [@martins2015representing], has also been cited for this
reading, but it bears on a different question: it shows recursion
without verbal resources and does not test whether vision and language share one code. Its
authors later wrote that the same machinery might still serve both domains through a
domain-general code, and that whether recursion is domain-specific or domain-general
"remained an open question" [@martins2017cognitive] [Marr:A]. The priming line is now contested. In a
large-sample replication by an independent group, arithmetic primes built on the original
stimuli did not shift relative-clause attachment in two replication experiments (273
calculus students; the in-person experiment preregistered) or with an exponent prime (108
students): shifts were 1–2 percentage points against 5–15 in the original, and Bayes
factors favoured the model without a prime effect by 1.5 to 14.4 times [@tooley2026lack];
in a doctoral dissertation from a second laboratory (not journal peer reviewed), arithmetic
primes used as filler trials produced no arithmetic-to-language priming (42.4% versus 42.2%
high attachment, p = .95) [@lau2023representation] [Marr:A]. Only arithmetic-to-language
attachment priming was retested; the language-to-arithmetic direction and the music and
action primes have not been. The replicators do not call the published positive results
false positives; they argue that publication bias
has probably inflated them and that the effect may be real but smaller and more fragile than
reported. No reply by Scheepers and colleagues or other structural-priming researchers was
located (searched 7 December 2026). On the gap note's assessment, the moderators reported
for the original study (no priming in psychology students or after reminders of operator
precedence) [@tooley2026lack; @lau2023representation] do not obviously explain the null, since the
replication sampled calculus students, its reported instructions contain no such reminder,
and the null held online and in person. Priming licenses the claim of a shared structural
representation [Marr:A] only if the behavioural effect is robust, so it no longer supports
the "shared syntax" reading. The dual-task result does not test that reading either, and in
40 adults, exploratory correlations of auditory with visual recursion (auditory iteration
also correlated with visual recursion), with the Tower of Hanoi loading on a shared
component, which their authors read as suggesting domain-general recursive machinery,
included no linguistic task [@martins2017cognitive] [Marr:A]. What
remains bearing on a code shared with language is one exploratory lesion correlation (§8.5)
and the untested music and action primes. No verified evidence currently establishes one
syntax shared across domains; the "shared syntax" reading is an inference, not a result.
Most priming studies also vary attachment side rather than depth, and most positive
replications share an author.

**Status and open problem.** An open programme: the format claim is supported by MDL fits and
the tactile result, and uniqueness survives as a difference of degree, spontaneity and use of
time; the "shared syntax" reading has lost its arithmetic-priming support, is not tested by
the dual-task result and otherwise rests on one exploratory lesion correlation and the
unretested music and action primes; no verified evidence establishes it, so it is an
inference rather than a result. Decisive tests: transfer of a recursive primitive
across domains at the level of description length, cross-decoding of abstract structure
between domains, including language, and a high-powered, preregistered cross-domain priming
design with many items per condition and a processing measure, as the replicators recommend.

## 8. The relation between natural language and thought

**Thesis.** On present evidence, mature thought is not run in NL. Landmark–geometry
reorientation (spatial conjunction) and structure-dependent calculation survive the loss or
blocking of language on evidence that converges across methods but is thin in each line and
has not been independently replicated; formal deduction does so on weaker evidence (one
stimulation study of 15 adults and two aphasic patients who were given no purely deductive
task, with imaging that reports non-engagement and is contested); belief attribution rests on
three single cases, and visual recursion
on one dual-task study that blocked verbal resources in healthy adults without testing the
language network itself. The necessity claim does not extend to reasoning in general, where
relational reasoning and card sorting show lesion counter-evidence (§8.1), or to the retrieval of exact
arithmetic facts (§8.4). But some concepts are built with a public symbol system, sometimes
only in childhood.
The strong online-medium view is unsupported; Chomsky's view is neither refuted nor
confirmed. The debates note needs three corrections.

Four positions coexist [Marr:C]. (a) The internal language built by Merge is primarily an
instrument of thought [@berwick2016why; @everaert2015structures; @chomsky2017language]; it
"creates thoughts", "primarily for communicating with oneself" [@watumull2024language]; on the
"un-Cartesian" programme, grammar is the format of specifically human propositional thought
[@hinzen2014uncartesian]. (b) A LoT is prior to and independent of NL [@fodor1975language;
@pinker1994language; @quiltydunn2023best], and abstract predicate–argument representation is
evolutionarily ancient, uniqueness lying in a communicable system of comparable power
[@gallistel2011prelinguistic]. (c) NL is the online medium combining core-system or module
outputs [@carruthers2002cognitive; @spelke2003makes], with a developmental variant, (c-dev),
on which NL builds representations that later run without it [@spelke2022babies;
@devilliers2007interface]. Fedorenko, Varley and colleagues, outside the camp's frame, supply
much of the evidence [@fedorenko2016language; @fedorenko2024language].

### 8.1 Is language the online medium?

The landmark result for (c), that verbal but not rhythmic shadowing blocked adults'
conjunction of geometric and featural cues [@hermervazquez1999sources], held with incidental
but not explicit instructions, was matched by spatial shadowing, and vanished in a larger
room [@ratliff2008language; @hupbach2007spatial]; people with severe aphasia integrated the
cues like controls even under verbal load, though in a small lesion series, and shadowing
prose and non-words had similar effects [@bek2010language; @bek2013dual] [Marr:A]. The
proponents' response has been to recast (c) as a developmental claim (§8.4)
[@spelke2017core]; no direct reply to the room-size failures was located. Belief attribution
follows the same pattern: verbal shadowing disrupted false-belief reasoning in 81 adults
[@newton2007thinking], but a non-verbal task matched for working-memory load impaired it
equally in two experiments of 72 adults each, though the authors add that linguistic
resources may still contribute [@dungan2012matched], and a fully non-verbal paradigm showed
no belief-specific effect [@forgeotdarc2011belief] [Marr:A]. A weak form of (c) survives:
lexical codes serve as optional memory and selection aids, in exact matching of large sets
[@frank2012verbal], single-dimension categorisation [@lupyan2009extracommunicative;
@lupyan2013linking] and colour discrimination [@winawer2007russian], whose lateralised
variant failed to replicate [@witzel2011lateralized] [Marr:A]. This is Jackendoff's in-camp
position: overt language "cannot be the vehicle that the mind uses for reasoning", but inner
speech gives attention a "handle" on abstract thought [@jackendoff1996language] [Marr:C/A].
The lesion counter-evidence remains: among 107 left-hemisphere stroke patients, those with
aphasia were disproportionately impaired on the relational items of Raven's matrices, with
the deficit mapped to left middle and superior temporal gyri and inferior parietal lobule
[@baldo2010relational]; stroke patients' card-sorting scores correlated with language
comprehension and naming, and articulatory suppression impaired healthy adults' card sorting
[@baldo2005problem]; and patients with the most profound language deficits are especially
impaired on card sorting [@baldo2015impaired] [Marr:A/I]. That the difference lies in verbal
working memory or inner speech is the authors' suggestion [@baldo2015impaired], not a tested
account; the LoT-first reply is that fluid-intelligence loss tracks MD rather than language
damage [@woolgar2018fluid]. On the same task family the lesion evidence disagrees: two men
with severe agrammatic aphasia performed like 40 age-matched controls on rule induction and
scored above age norms on matrix reasoning [@kean2026evidence] [Marr:A/I], so the
disagreement is between two selected cases and a group, not between formal logic and matrix
reasoning. Kean and colleagues reply that profound aphasia is rare, so that even a handful
of such cases is informative, that patients with milder aphasia may rely on what remains of
the language network, and that associations
between language and cognitive deficits can reflect the proximity of language and other
areas, since stroke damage "does not respect functional boundaries", so that dissociations
weigh more than associations [@kean2026evidence]. Their patients were given no purely
deductive task (§8.2). The necessity claim therefore holds, on convergent but thin evidence
that has not been independently replicated, for reorientation (a small aphasia series, with
dual-task studies from several laboratories whose results are mixed, above) and
structure-dependent arithmetic (one lesion study of three patients, §8.5), and more weakly
for formal deduction (§8.2); it does not hold for reasoning in
general, and the overlap between relational reasoning and language is unresolved.

The linguistic-relativity exchange shows the same online profile; it bears on (b) rather
than (c), since it concerns language-specific categories, not the combination of core-system
outputs (gap-note inference). Pinker's Mentalese rejects strong linguistic determinism
[@pinker1994language] [Marr:C]. Greek and English speakers inspected motion events alike
while the motion unfolded and diverged when preparing descriptions or after it stopped
[@papafragou2008language]; five-month-olds in an English-speaking environment categorised
tight versus loose fit, a distinction Korean marks and English does not
[@hespos2004conceptual]; and six attempts failed to replicate a Mandarin–English difference
in temporal reasoning [@january2007reevaluating] [Marr:A]. Only spatial frames of reference
carry a claim of durable restructuring, and it is contested: Li and Gleitman reproduced the
cross-linguistic pattern in English speakers by manipulating landmarks [@li2002turning],
Levinson and colleagues replied that the relevant frames had not been distinguished
[@levinson2002returning], Tseltal speakers solved egocentric problems easily when the task
had a unique answer [@li2011spatial], and Dutch and Hai||om children could not easily switch
to their non-habitual frame [@haun2011plasticity] [Marr:A]. That last result has a published
critique. In a peer-reviewed conference paper by Abarbanell, Montana and Li and its journal
version by Li and Abarbanell, Tseltal-speaking children used an egocentric frame when
instructed without left/right words; the authors attribute the Hai||om children's failure to
not understanding left/right instructions, and the Dutch children's difficulty possibly to
perseveration due to task order, and conclude that "task constraints, rather than language,
determine which system is easier to use" [@abarbanell2011revisiting; @li2018competing]
(both checked at abstract level only); the allocentric bias earlier
reported in 4-year-olds and great apes [@haun2006cognitive] gave way to egocentric
responding in children of the same age after minor task modifications [@li2019alternative]
[Marr:A]. No point-by-point reply by Haun and colleagues was located, but the group's later work partly
retreats. It calls the earlier allocentric preference "highly sensitive to task design",
finds that German children who knew left-right terms responded more egocentrically, and
concludes that language "may amplify preferences, rather than create them"
[@kisa2026neither]. Returning to the Hai||om about two decades later, it found adults
preferring an egocentric frame while their spatial language stayed mainly geocentric, and
discussed material culture, rather than language, as a key driver, while stating that the
results do not rule out that language shapes spatial cognition [@kisa2026cognitive] [Marr:A];
that study used small, non-preregistered samples and a preference task rather than the
original switching test. On the other side, knowledge of left-right language predicted, and
label training improved, Tseltal-speaking children's left-right perspective taking, although
gesture training helped more robustly [@abarbanell2021unraveling] [Marr:A]. The claim that a
particular language causes a durable difference in spatial competence is therefore contested
and weaker than when it was made; the evidence fits (b), with words and gestures as optional
public tools that may amplify a preference. Language and culture, including schooling and
material culture, are confounded throughout.

### 8.2 Deduction without language: the contested imaging record

The debates note recorded deduction's independence from the language network as replicated:
connective-based inferences recruit frontal "core" regions distinct from the language
regions used by matched linguistic inferences, with shared frontoparietal support areas
[@monti2007functional; @monti2009boundaries]; the core regions track deductive load [@coetzee2018core]; in 15 healthy adults,
inhibiting left BA 44 impaired linguistic reasoning but not deduction, a result its authors
call "preliminary causal evidence" [@coetzee2022dissociating]; algebra dissociates from NL syntax [@monti2012thought]; and in
29 adults, individually localised language regions showed no significant response to
deductive or matrix-reasoning difficulty, though they responded weakly to rule induction
[@kean2026evidence] [Marr:I]. The same study's aphasia evidence is narrower than its abstract
suggests: two men with severe agrammatic aphasia performed like controls on rule induction
and above age norms on matrix reasoning, but the syllogism task was used only in the imaging
study because it uses verbal stimuli, so no purely deductive task was given to people with
severe aphasia, and the authors name non-verbal deductive tasks as a needed extension
[@kean2026evidence] [Marr:A/I]. The gap note adds the omitted literature.
Content-laden syllogisms recruit left temporal cortex [@goel2000dissociation;
@goel2003explaining] within a "fractionated" reasoning system [@goel2007anatomy]; generating
conclusions recruits left BA 44 [@reverberi2007neural; @reverberi2010conditional];
connective-specific inference recruits left inferior frontal gyrus [@prado2010recomposing];
a meta-analysis of 28 studies (382 participants) finds left inferior frontal gyrus
consistently recruited and Monti's core regions not, while conceding that its data give no
"definitive evidence" of syntactic processing [@prado2011brain]; and a later meta-analysis
of 38 articles reads deduction as a succession of stages beginning with the decoding of
linguistic information [@wang2020deductive] [Marr:I]. Monti and Osherson reply that
language's role is "confined to initial encoding of verbally presented materials"
[@monti2012logic, sec. 4]. They argue that Goel and colleagues' baseline, which added a
conclusion unrelated to the premises, let deduction take place before the conclusion
appeared while not adequately filtering reading activity, so that BA 44 activation for
contentful and content-free arguments alike is "not surprising" [@monti2012logic, sec.
1.2.3]; and they place Prado and colleagues' connective-specific site in a medial region of
the inferior frontal gyrus, the "deep frontal operculum", which has been proposed to serve
articulatory planning and linked to subvocal rehearsal, not in the lateral sections
implicated in syntactic tasks [@monti2012logic, sec. 3.2] [Marr:A/I]. They raise two
reconciliations, that effortless inferences rest on comprehension and that *generating* rather than *evaluating* a conclusion
engages linguistic mechanisms, and argue against both: the first "seems inconsistent" with
the lesion data, and the second cannot explain why Prado and colleagues' generation task did
not activate the frontal sections Reverberi and colleagues reported [@monti2012logic, sec.
4]. These section numbers come from the authors' revised manuscript, since the published
text could not be checked. The lesion data, which Monti and Osherson read as showing that
"linguistic resources are not sufficient for deductive inference" [@monti2012logic, sec. 4],
are Reverberi and colleagues', whose prefrontal patients Monti and Osherson describe as
having preserved language skills: left lateral and medial prefrontal patients were impaired
on elementary deduction and right frontal patients were not, the left lateral patients only
when working memory was also impaired and the medial patients regardless, with medial
patients also losing metadeductive sensitivity [@reverberi2009cortical] [Marr:A/I]. Because
these patients kept their language, the study shows that elementary deduction depends on
non-linguistic frontal resources and that language is not sufficient for it; it does not
test whether deduction proceeds without language. Impaired deduction with spared language
[Marr:I] bears on the non-sufficiency of language [Marr:A]; only spared deduction with
impaired or blocked language bears on necessity. Individual
localisers, which show language-selective and MD regions interleaved in Broca's area, and
the weakness of reverse inference where selectivity is low, favour the reply for the
inferential core [@fedorenko2012language; @poldrack2006cognitive] [Marr:I]. The imaging
record is therefore contested. The necessity claim, that the inferential core of deduction
does not require the language network, rests on one stimulation study, in which inhibiting
left BA 44 in 15 healthy adults spared deduction, which its authors call preliminary and
which inhibited one region of the network [@coetzee2022dissociating], and indirectly on two
aphasic patients who succeeded on rule induction and matrix reasoning but were given no
purely deductive task [@kean2026evidence] [Marr:A/I]; neither line has been independently
replicated, and the claim is weaker than the corresponding claims for reorientation and
arithmetic. The imaging in which logical inference recruited regions outside the
perisylvian language areas [@monti2009boundaries] and individually localised language
regions did not respond to deductive difficulty [@kean2026evidence], which the group-level
findings above contest, bears on whether the network is engaged, not on whether it is
needed: it is consistent with the necessity claim without testing it [Marr:I]. Language regions may serve verbal encoding,
content-laden reasoning and conclusion generation [@goel2000dissociation;
@reverberi2007neural] [Marr:A/I].

The step from network non-overlap [Marr:I] to "the LoT is not natural language" [Marr:A]
needs four premises: NL representations would be computed in the localised language network
(*locus*; reasonable for lexical-syntactic form–meaning mapping, not established for an
abstract syntax shared by NL and thought, §8.5); absence of activation means absence of use
(*null*), which lesion tests strengthen; group activations are language-selective
(*selectivity*), which localiser data undercut; and different networks imply different
formats (*format individuation*). The last is the weakest: a format is individuated by the
operations defined over it, not by location. The dissociations therefore license at most a
*necessity* claim, that the inferential core of adult reorientation and arithmetic, on
convergent but thin evidence, and, on weaker evidence, deduction does not require the
perisylvian network (belief attribution resting on three single cases, §8.4), not a claim that the LoT lacks NL-like constituent structure.

*Correction.* The note's "replicated" does not hold for deduction, since neither line that
tests necessity has been independently replicated. The necessity claim covers only the inferential
core, not deduction as a whole: language regions may serve verbal encoding, content-laden
reasoning and conclusion generation. Its direct support is one stimulation study of 15
adults, which its authors call preliminary; its aphasia support is two patients given no
purely deductive task; the imaging in Monti's paradigm and with individual localisers reports
non-engagement, which group-level imaging contests, and bears on engagement, not necessity;
and the prefrontal lesion study bears on
the non-sufficiency of language, not on necessity. The claim is an inference across these
literatures, not a result any single study has shown [Marr:A/I].

### 8.3 Mental logic or mental models

*Mental-logic* theories posit inference schemas over sentence-like representations, including
a natural-deduction system with variables [@rips1994psychology; @braine1998mental];
*mental-model* theory posits structured, iconic representations of possibilities
[@johnsonlaird2010mental; @khemlani2018facts] [Marr:A]. Both are structured-representation
accounts, so this is a format debate like those of §6. The debates note omitted it; the
note on human uniqueness supplies the evidence. A
meta-analysis of twelve theories of the syllogism over six datasets found none adequate
[@khemlani2012theories] [Marr:A], and the deduction meta-analysis most favourable to a
frontal language-region role concedes that its data cannot give "definitive evidence" for
visuospatial or syntactic processing [@prado2011brain] [Marr:I]. By the format-individuation
point above, localisation could not decide the question in any case. Status: unresolved on
behavioural grounds and not decidable by localisation alone.

### 8.4 Built by language, run without it

Aphasia tests whether thought is *run* in language; deprivation tests whether it is *built* by
it. For false belief the pattern is crossed [Marr:A]. In three single-case studies from two
laboratories, adults with severe loss of grammar kept first-order belief reasoning: SA, for
whom propositions were not available at an explicit level, showed theory-of-mind
understanding and simple causal reasoning [@varley2000evidence]; MR, with severe aphasia and
impaired executive function, passed a modified picture theory-of-mind task
[@varley2001severe]; and PH was almost perfect on first-order false belief and on a novel
non-verbal second-order task, a result its authors say does not rule out a role for
mental-state semantics [@apperly2006intact]. Second-order belief therefore rests on one
case. No aphasic patient who failed a belief task with low linguistic demands was found
among the verified sources; patients with left temporo-parietal lesions failed non-verbal
false-belief tasks [@samson2004left; @apperly2004frontal], but whether they were aphasic was
not checked, so they are not counted as counter-cases [Marr:A/I]. By contrast, four adult homesigners passed
perspective taking and false-photograph tasks but failed false belief "even when linguistic
demands were minimized" [@gagne2017visible]; access to sign by about age 10
predicted false-belief performance [@morgan2006nicaraguan; @pyers2009language]; and late
signers show immature temporo-parietal selectivity for mental-state stories
[@richardson2020reduced] [Marr:A/I], on the assumption that selectivity indexes
representational maturity. Exact number differs: arithmetic facts are stored in a
language-specific format [@dehaene1999sources; @spelke2001language], homesigners fail exact
matching of large sets [@spaepen2011number], but "even an unconventional, iconic" count list
lets adults acquire exact tracking [@flaherty2011numerosity] [Marr:A]. The constructor is a
public notation without a sensitive period, not NL grammar. Structure also emerges without
input: homesigners develop the grammatical category Subject [@coppola2005grammatical], and
task-relevant language aids children's landmark search [@shusterman2011cognitive;
@pyers2010evidence] [Marr:A]. Schooling and conversational access confound all the
deprivation data.

Logic raises the same question. Carey finds no good evidence for nonlinguistic reasoning
with the disjunctive syllogism: animals and prelinguistic children "probably do not make
logical inferences" [@carey2023nonlinguistic] [Marr:C]; if so, a strong form of (b) fails for
logical connectives. Against this, 12- and 19-month-olds look longer at outcomes
inconsistent with a disjunctive inference [@cesanaarlotti2018precursors]; but a related
exclusion inference is robust only by 20 months, and its authors favour, without settling,
a leaner reading of the younger infants' success [@feiman2022development] [Marr:A]
(Chapter 05).

### 8.5 Recursion outside language and position (a)

Three men with severe agrammatic aphasia solve bracketed arithmetic, though with Arabic
notation intact, so they show independence from grammar rather than from every symbol code
[@varley2005agrammatic] [Marr:A/I]. In 44 patients with chronic left-hemisphere lesions, a
cohort its authors describe as mildly impaired, posterior temporal lesions slowed
recursive-rule extraction in vision, and visual and two-level linguistic embedding
accuracies correlated in an exploratory analysis [@martins2019recursive] [Marr:I], on the
authors' reading of a slower accumulation rate as less efficient rule extraction [Marr:A].
Arithmetic-to-language priming (§7), once cited for a shared structure-building code, is now
contested by a failed large-sample replication [@tooley2026lack], and the dual-task result (§7) shows
recursion without verbal resources without testing whether the code is shared
[@martins2015representing; @martins2017cognitive]. What bears on a code shared with language
is therefore this one exploratory lesion correlation and the unretested music and action
primes (§7). The posterior temporal overlap
[Marr:I], in a region described as a syntax hub, would support a shared code [Marr:A] only if the same
representations serve both domains, which a correlation in one lesion sample does not show;
advanced mathematics avoids the language network [@amalric2019distinct] [Marr:I]. No
verified evidence currently establishes one syntax shared by language and other domains. A
hierarchical code that language uses but does not own is an inference, which the gap note
marks as its own, not a result. If such a code is Merge, (a) and (b)
converge on a language-independent recursive LoT, and their dispute turns on whether
"language" names the generative procedure or the perisylvian network; if language-specific
syntax is a separate specialisation, (b) holds. The evidence does not yet decide.

Table 13.2. Positions on language and thought, reconciled

| Position | Adult processing ("run in") | Development ("built by") | Reconciled status |
|---|---|---|---|
| (a) I-language as instrument of thought | Depends on whether the generative procedure is the language network; no verified evidence establishes a code shared with language (arithmetic priming contested, music and action primes unretested; the dual-task result shows recursion without language, not sharing; one exploratory lesion correlation) | Undecided | Not refuted; converges with (b) if a shared code exists and is Merge |
| (b) LoT prior to NL | Necessity convergent but thin, not independently replicated, for reorientation (spatial conjunction; one small lesion series, dual-task evidence mixed) and structure-dependent arithmetic (one lesion study of three patients, one algebra case); weaker for deduction (one stimulation study of 15 adults; two aphasic patients given no deductive task; imaging of non-engagement, contested); three single cases for belief attribution; visual recursion survives verbal interference in one dual-task study, which does not test the language network; not for reasoning in general (relational reasoning) or exact-fact retrieval | Partial: some concepts need a symbol system | Supported for adult processing; incomplete developmentally; language-caused frame-of-reference differences contested |
| (c) NL as online medium | Weak: shadowing effects fail under matched or varied conditions | — | Strong form unsupported; lexical codes as optional tools supported |
| (c-dev) NL builds representations | — | Strong for false belief, with a sensitive period; exact number built by any count list | Supported for specific concepts; constructor often a public notation |

*Corrections.* The research note held that "the adult dissociation evidence is robust and
has moved most of the camp toward (b)". "Robust" holds only with qualifications: the
dissociations converge across methods and laboratories for reorientation and
structure-dependent arithmetic, but no necessity result has been independently replicated (one small
lesion series and mixed dual-task evidence; one lesion study of three patients and one
algebra case), the necessity evidence for deduction is one stimulation study of 15 adults
and two patients given no purely deductive task, belief attribution rests on three single
cases, lesion series are small, all patients had pre-morbid language, the deduction imaging is contested, and
relational reasoning shows lesion counter-evidence. "Most
of the camp" has no source: Fodor, Pinker and Gallistel held (b) before this evidence, Chomsky
keeps (a) [@chomsky2017language; @watumull2024language], Spelke's later work still frames core
knowledge as input to composition [@spelke2024precis], and no survey of the camp exists.

**Status and open problem.** (b) for the vehicle of adult thought plus (c-dev) for particular
concepts best fits the evidence. The decisive missing experiments give people with severe
aphasia a non-verbal, purely deductive task, which no study has yet done; give late-L1 and
homesigning adults that task and the bracketed-arithmetic and second-order false-belief tasks
that three and one aphasic adults, respectively, passed; and test whether aphasia impairs generating conclusions
while sparing their evaluation, a reconciliation Monti and Osherson raise and argue against
but that no aphasia study has tested.

## 9. The memory substrate: molecular read/write memory or circuit codes

**Thesis.** The debate has split into an algorithmic question, whether memory is addressable
and content-independent, on which circuit evidence now bears positively, and an
implementational question, where written values are stored, which remains open because no
experiment has yet written and read a quantitative value in either substrate.

Gallistel and King argue that computation needs symbols written to and read from an
addressable memory, which associative plasticity cannot supply [@gallistel2009memory]
[Marr:C/I]; the link runs from a computational requirement (stored quantities enter later
computation) through an algorithmic one (an addressable store) to an implementational
conclusion (not the plastic synapse). Ferret Purkinje cells trained by direct parallel-fibre
stimulation, with interneurons blocked, learned an adaptively timed response without
patterned input, from which the authors conclude that the timing memory is cell-intrinsic
[@johansson2014memory]; the interval
is triggered by one volley and read twice per trial [@gallistel2022quantitative] [Marr:I].
The result has been replicated only within the Lund group's own research line; no
independent replication or dedicated critique was located (searched 7 December 2026). Its
target is the network-timing account, in which different sets of granule cells are active at
different times during the conditioned stimulus [@medina2000timing] [Marr:A/I]. Independent
laboratories call the contribution of granule-cell dynamics to learned timing unresolved
[@raymond2018computational]; in awake mice, with the field's reliance on decerebrate
preparations noted, interneuron activity correlated with conditioned responses, which its
authors call "not mutually exclusive" with the Lund result [@tenbrinke2015evolving], and
removing both parallel-fibre long-term depression and interneuron inhibition severely
impaired but did not abolish conditioning, its authors allowing that an intrinsic mechanism
may depend on optimised synaptic input [@boele2018impact] [Marr:I]. A model that places the
interval memory in parallel-fibre synapses notes that the presence on Purkinje cells of
mGluR7, the receptor implicated in the mechanism, is "highly controversial"
[@mandwal2021biochemical], and an in vitro study from the same research line reproduced
simple-spike suppression but did not observe adaptive timing, which its authors suggest may
reflect recording duration [@gornov2026classical] [Marr:I]. The Lund group's response is a
proof-of-principle passage-of-time model of the Purkinje cell that reproduces the response's
invariance to probe structure, which network-timing models do not [@ricci2023computational],
together with the single-trial analysis above. Gallistel argues that a quantity code is
easier to formulate if the engram is intracellular and molecular, sketching a number code he finds easier to
imagine in polynucleotides [@gallistel2017coding; @gallistel2018finding;
@gallistel2021physical] [Marr:I]. On the other side, mouse *engram cells* (cells active
during learning whose reactivation retrieves the memory) under protein-synthesis-inhibitor
amnesia lacked synaptic strengthening yet supported optogenetically restored retrieval,
which correlated with retained engram-specific connectivity; Ryan and colleagues propose
that this connectivity "may be crucial" for storage while strengthened synapses contribute
to natural retrieval [@ryan2015engram; @josselyn2020memory] [Marr:I]. Both camps cite this
result: circuit theorists for storage in connectivity, Gallistel for storage outside
synaptic strength [@langille2020locating; @trettenbrein2016demise]. A review co-written by
Gallistel and Ryan treats connectivity and intracellular storage as possibly complementary
[@queenan2017research], and Colaço and Najenson find a real sense in which the two models
are rivals and an equally real sense in which they can be integrated [@colaco2023memory]
[Marr:I]. Within the symbolic tradition, assembly and population-code theorists realise
symbols in circuits [@papadimitriou2020brain; @kazanina2023neural] [Marr:A/I] (Chapter 08).

The gap notes separate the levels. Hippocampal "barcodes" in a food-caching bird, unique
sparse patterns for each cache reactivated at retrieval, are read in the gap note as
content-independent indexing at the algorithmic level, silent on where the record is stored
[@chettih2024barcoding] [Marr:A/I]; and a transformer trained to
dereference variables uses its residual stream as an addressable memory, a circuit realisation
in an artificial substrate [@wu2025transformers] [Marr:A/I]. Addressability is thus an
algorithmic property that circuit codes can have; the claim that values are written in
molecules is implementational and stands or falls separately.

**Status and open problem.** Unresolved. The Purkinje work is closest to Gallistel's standard,
but it lacks independent replication, the relative contribution of cell-intrinsic and
network timing is unresolved, no molecular code for a learned quantity has been shown, and
the engram programme has
manipulated associative content without writing a quantity [@queenan2017research;
@langille2020locating]. The
decisive experiment identifies the state storing a learned interval and shows that altering it
shifts the expressed interval predictably, independently of connectivity.

## 10. The place of association inside symbolic architectures

**Thesis.** The dual-route Words-and-Rules model is the best-known symbolic account of where
association sits, but it faces three distinct challenges: to its neuropsychological evidence,
mainly from single-mechanism researchers; to its associative half, from inside the rule camp;
and to its neural mapping, also from inside. The research note's status line conflated them.
Separately, the infant evidence that the hybrid view cites for rules over variables has
weakened.

Gallistel and Gibbon recast conditioning as the learning of temporal intervals and their
reciprocals, rates, which drive behaviour through decision processes, and contrast this with
the associative conceptual framework [@gallistel2000time] [Marr:C/A]. Gallistel and Matzel
argue that the properties of long-term potentiation "do not explain the fundamental
properties" of associative learning and call for a change of conceptual framework
[@gallistel2013neuroscience] [Marr:I]. Gallistel thus treats associative-learning phenomena
as data and rejects the associative framework as their explanation, not association as a
phenomenon; the link runs from what is learned (quantities) [Marr:C/A] to the need for a
store of quantities, which long-term potentiation is argued not to provide [Marr:I]. Pinker
and Prince's analysis of a pattern-associator past-tense model, the target, found failures
that a rule plus a memorised lexicon avoids, and Words and Rules keeps a rule ("add -ed to a
Verb") with an associative memory for irregulars [@pinker1988language; @pinker1999words;
@pinker2002past] [Marr:A]. The regular suffix applies as a default in 21 circumstances where
memory access fails, and German *-t* and *-s* behave as defaults despite applying to a
minority of words, so default status does not depend on type frequency [@marcus1995german]
[Marr:A]. Marcus endorses hybrids of algebraic rules and learned statistics
[@marcus2001algebraic] [Marr:A].

*The neuropsychological evidence.* Ullman and colleagues mapped irregulars onto declarative
memory and the rule onto fronto-basal-ganglia procedural circuits, from opposite deficits in
posterior versus anterior aphasia and Alzheimer's versus Parkinson's disease
[@ullman1997neural; @ullman2004contributions] [Marr:A/I]. A single-system network was the
target of the challenge [@joanisse1999impairments]: Bird and colleagues found that ten
nonfluent patients' regular-verb disadvantage vanished with phonologically matched items, and
that the patients heard the *man/manned* and *men/mend* contrasts equally poorly
[@bird2003deficits; @braber2005relationship; @lambonralph2005what] [Marr:A]. Replies: in 20
patients the dissociation held "even when ... phonological complexity, articulatory
difficulty, and other factors were held constant" [@ullman2005neural]; four frontal patients
were slowest on *hugged/hug* relative to matched pairs, unrelated to their phonological deficit
[@tyler2002phonology]; and priming dissociated the forms [@marslenwilson1997dissociating;
@tyler2002dissociations] [Marr:A/I]. A lesion study found partial survival, three of twelve
patients keeping the deficit with closely matched items [@meteyard2013lesions] [Marr:I]. The
dispute concerns item matching and patient selection.

*The associative half.* Albright and Hayes found that ratings of novel regular pasts depend on
stem phonology, and a model of multiple stochastic rules without analogy fit best
[@albright2003rules]; Embick and Marantz derive every past tense in the grammar, irregulars
consulting memorised stem lists rather than being stored as unanalysed wholes
[@embick2005cognitive]; Yang's Tolerance Principle derives productivity from the number of
exceptions a rule tolerates [@yang2016price] [Marr:A]. The Embick and Marantz
characterisation rests on the authors' 2000 draft, since the published comment could not be
accessed; in the draft, deriving an irregular requires both syntactic computation and
consultation of a memorised list, which they call "a dual system view", the lists are
organised by phonological similarity and sensitive to frequency, and the absence of
*kep*-type errors in non-fluent aphasia, which Ullman and colleagues take to challenge affixation of irregulars
[@ullman2005neural], is read as a prediction of their account [@embick2005cognitive]
[Marr:A]. Ullman and Walenski replied in the same issue [@ullman2005moving]; its text could
not be accessed, so its content is not reported. No specific dual-route reply to
Albright and Hayes was located; the research note observes that the dual-route model allows
some regular forms to be stored [@pinker2002past], one way stem-similarity effects on regulars
could arise (the note's inference, not a checked claim of the source). The aphasic data bear
on whether regulars and irregulars dissociate, not on whether irregulars are stored or derived
by minor rules.

*The neural mapping.* Striatal dysfunction showed no consistent association with a selective
regular deficit [@longworth2005basal] [Marr:I]. The declarative/procedural model replies that
its procedural system includes the frontal component, Broca's area among it
[@ullman2004contributions]. Intracranial recordings in Broca's area show
lexical, grammatical and phonological stages at about 200, 320 and 450 ms
[@sahin2009sequential] [Marr:A/I], as a separate grammatical computation predicts, though the
timing does not show that the stage applies a rule rather than retrieving a form. The
algorithmic claim (a rule over a variable plus stored exceptions) is separable from the
basal-ganglia claim, and this challenge weakens only the second.

*The infant leg.* Marcus cites infant rule learning as key evidence for operations over
variables [@marcus1999rule], but the looking-time effect is not currently robust. A
meta-analysis of 63 experiments had found a small-to-medium overall effect (g = 0.25) not
attributable to publication bias, with learning most likely from meaningful stimuli
[@rabagliati2019profile]; but a close, preregistered four-lab replication with the original
stimuli found no effect [@geambasu2023robustness], and a 30-lab registered-report conceptual
replication found strong evidence for the null, with no effect in 30 of 31 samples
[@visser2026manybabies] [Marr:A]; no reply by Marcus or his co-authors was located.
Newborns detect identity relations in speech [@gervain2008neonate], which alone does not
separate a rule over variables from a perceptual identity detector. The strongest remaining
infant evidence for operations over variables is three single studies, one neural and two
behavioural, each awaiting independent replication (Chapter 05; none was located among
their citing works, searched 7 December 2026). In high-density EEG, 150 five-month-olds
were tested across three experiments, with 32 to 34 analysed in each: labels predicted by
ABA or AAB syllable structure were expected for new words and, in one experiment of 34
infants, in the reversed order, which the authors read as a bidirectional symbol–referent
mapping over abstract variables "beyond conditioned associations" [@kabdebon2019symbolic]
[Marr:A/I]. Seven-month-olds (14 per experiment) generalised a repetition pattern over
word-level repetition patterns, but only when the word patterns had adjacent repetitions
(p = .044; the joint analysis of both experiments was marginal) [@kovacs2014hierarchical]
[Marr:A]; and 7- and 12-month-olds learned a rule over *same* but
not over *different* [@hochmann2018infants] [Marr:A]. All three rest on identity relations,
so none settles whether a rule over variables or identity-based perceptual primitives is at
work [@endress2009perceptual] [Marr:A].

**Status and open problem.** The research note judged that "the strongest current challenges
... come from inside the rule camp, not from associationism". As stated, this is not supported
(gap note). Reconciled status: unresolved; the dissociation evidence is contested on
phonological grounds with partial replies; the associative component and the procedural
mapping are contested from inside the rule camp; and the infant evidence for algebraic rules is
weaker than when the hybrid view was formulated, now resting on three single studies of
identity relations, not independently replicated (one, Kabdebon and Dehaene-Lambertz's EEG
study, replicated its canonical-order effect within the study [@kabdebon2019symbolic]). A
preregistered multi-site study of unselected nonfluent patients with shared matched items
would settle the first dispute.

## 11. Neurosymbolic integration and what emergent circuits mean

**Thesis.** The Fodor–Pylyshyn dilemma has returned in empirical form. On present evidence
meta-learned systematicity does not meet the classical criterion, and neither side can yet
claim the emergent circuits found in trained networks, because the methods that establish
implementation have documented failure modes.

Fodor and Pylyshyn argued that a network either implements a classical architecture, and is
then an implementation theory, or fails to explain systematicity and productivity
[@fodor1988connectionism] [Marr:A/I]. Smolensky treats symbolic competence as a higher-level
description of parallel constraint satisfaction, with tensor-product binding of fillers to
roles [@smolensky1988proper; @smolensky1990tensor]; Fodor and McLaughlin replied that
tensor-product constituents are not tokened, so cannot be causally efficacious, and
systematicity is not a nomological consequence of the architecture [@fodor1990connectionism;
@mclaughlin2009systematicity] [Marr:A]. The integrated and "neurocompositional" programmes hold
that compositionality and continuity can coexist [@smolensky2006harmonic;
@smolensky2022neurocompositional] [Marr:A/I]; Hummel, and Martin and Doumas, argue that tensor
products violate role–filler independence [@hummel2011getting; @martin2020tensors]. The
fMRI data at issue reported role-specific patterns for agent and patient in left
mid-superior temporal cortex, with role-neutral noun decoding at chance; the paper reported
no test of whether one filler code generalises across roles [@frankland2015architecture]
[Marr:A/I]. An exploratory preprint reanalysis of those data, not addressed to these
critiques, argues that the bindings are distributed and "non-orthogonal, and therefore
spatially overlapping", as a tensor-derived model predicts, while calling the evidence on
role selectivity "equivocal" [@lalisse2021distributed] [Marr:A/I].

The same dispute recurs as a question of system design. Marcus advocates a hybrid,
knowledge-driven, reasoning-based approach centred on cognitive models (a non-peer-reviewed
essay) [@marcus2020next], continuing his claim that algebraic rules over variables must be
part of the architecture [@marcus2001algebraic]; the emergence readings below hold that such
machinery need not be built in [Marr:A]. Architectures that pair networks with symbolic
planners and verifiers are reviewed in Chapter 11.

*Correction: replies to meta-learned systematicity.* The target is a report that a standard
network meta-trained on tasks generated from many grammars matched human systematic
generalisation [@lake2023human] [Marr:A]. The debates note found no peer-reviewed classical
reply; three other notes record one. Goodale and Mascarenhas (*TACL*, 2026) found that the
model "struggles to learn rules that are even slightly out of distribution" and is
unsystematic on many within-distribution problems, so the challenge "remains unmet"
[@goodale2026fodor]; a position paper (preprint) finds the success confined to a narrow
meta-learning set-up [@woydt2025fodor] [Marr:A]. No reply by Lake and Baroni was located. A
further point, an inference rather than a published reply, is that the training stream is
sampled from explicit grammars, so the systematicity is supplied by a symbolic generator. On
the other side, Griffiths and colleagues argue that modern networks combine ideas, produce
novelty and learn quickly, which "potentially undermines" the symbolic argument, and ask
whether they implement or approximate symbolic systems [@griffiths2026whither]. Pavlick
takes it for granted that symbolic structure is needed to explain human cognition and asks
whether networks without built-in inductive biases can learn to implement it; she argues
that recent empirical trends undermine the objection that language models lack symbolic
structure, while saying that her goal is "not to argue per se in favour of one side", and
calls the question whether learned implementations are true symbols or "mere
implementations" a distraction for now [@pavlick2023symbols] [Marr:A]. On Fodor and
Pylyshyn's own terms, a demonstrated learned implementation of tokened, causally used
constituents would implement the classical architecture rather than refute it, so her
position concerns where the symbols come from, not a rival architecture (the debates note's
inference).

*Emergent circuits.* In 13 open language models an ABA-versus-ABB task is solved by heads that
map tokens to abstract variables, heads that induce over them and heads that retrieve the bound
token, though the variables carry some token-specific information [@yang2025emergent]
[Marr:A/I]. The mechanism has not been replicated outside its laboratory (Chapter 12). An
earlier workshop paper by an independent group reported a related "abstraction head" in two-
and three-layer transformers trained from scratch on digit templates, identified from
attention maps alone, with no ablation, patching or decoding, and some runs solved a variant
of the task without it; it neither tests nor replicates the three-stage mechanism in
pretrained models [@alsaeedi2025emergence] [Marr:A/I]. The authors of the 13-model study
give both readings: at odds with innate symbol processors, yet vindicating the claim that
symbol processing of some form is necessary, since the network built
its own; Geiger and colleagues suggest that "essential aspects of symbolic reasoning can
emerge from data-driven, nonsymbolic learning processes" [@geiger2023relational], and others
read modular subnetworks as "obviating the need for specialized symbolic mechanisms"
[@lepori2023break] [Marr:A]. Causal abstraction, also developed by Geiger and colleagues,
is a method rather than an emergence thesis: interchange interventions test whether a
network's representations have the causal properties of the variables of a symbolic causal
model [@geiger2021causal; @geiger2025causala] [Marr:A/I]. Entity–attribute "binding IDs" form a
continuous subspace [@feng2024language], which raises §6's question of format versus vehicle in
a new substrate. The methods have limits (Chapter 12) [Marr:A/I]: subspace interventions can
create "interpretability illusions", disputed by the method's authors in a preprint reply
[@makelov2024subspace; @wu2024reply]; under five stated assumptions, among them that the
network solves the task, unconstrained non-linear alignment can map any network to any
algorithm for the task (an existence proof, with no guarantee that the map is learnable or
generalises); empirically, such maps also aligned randomly initialised networks that could
not perform the task, but with disjoint training and test names an alignment was found for
the trained network and not for a randomly initialised one [@sutter2025nonlinear], while
Geiger, Harding and Icard restrict the maps admissible for explanation to those that
predict on unobserved inputs [@geiger2025causalb]; several circuits and
algorithms can fit one behaviour [@meloux2025everything]; and fixed-role training data let a
memorised-role solution pass standard intervention tests in a small transformer, while
pretrained models fine-tuned on such data kept reading the pattern (preprint)
[@zhang2026emergent]. By Fodor and McLaughlin's criterion, what would count is evidence that
constituents are tokened and causally used, which, since Fodor and Pylyshyn accepted
implementations of a classical architecture, would vindicate the classical algorithm.
The inference runs from interventions on activations [Marr:I] to tokened constituents
[Marr:A], and is only as strong as the constraints on the alignment map.

**Status and open problem.** Unresolved: the meta-learning challenge has an unanswered
peer-reviewed classical reply, the emergent circuits admit both readings, and whether "learned"
counts as "symbolic" is disputed. The open problem is whether ablating a constrained-located
role or filler subspace selectively abolishes generalisation to novel combinations.

## 12. The map reconciled

Table 13.3 gives the reconciled status of each debate; *corrected* or *refined* marks a
departure from the debates note's status line, and *added* a debate the note omitted.

Table 13.3. Internal debates of the symbolic camp

| Debate (§) | Main positions | Landmark exchange | Stakes (Marr) | What would decide it | Reconciled status |
|---|---|---|---|---|---|
| Globality (§1) | Central cognition resists computation (Fodor); computational central system (Ludwig, Schneider, Samuels); massive modularity (Pinker, Sperber, Carruthers) | Fodor 2000 / Pinker 2005 | Tractable flexible belief fixation (C) | Size of tractability parameters; a formal relevance relation | Globality formalised and binds every architecture, probabilistic rivals included; massive modularity relocates intractability to evolution; isotropy open (*refined*) |
| Modularity tested (§2) | Massive modularity; Library Model (Samuels); modularisation (Karmiloff-Smith) | Cosmides 1989 / Sperber et al. 1995; Vargha-Khadem et al. 1995 | Number and origin of specialised systems (A/I) | Disrupting a general medium abolishes cross-domain combination | Mixed architecture; grammar-module dissociations weakened; encapsulation graded; social-contract effect replicated, module contested (*corrected*) |
| FLN (§3) | Recursion only, Minimalism (Hauser, Chomsky, Fitch); Parallel Architecture (Pinker, Jackendoff, Culicover) | *Cognition* 2005; *Language* 2009 (Pirahã) | What is uniquely human and linguistic (C) | Non-recursive human- and language-specific computation | Unresolved, partly definitional; FOXP2 recent-selection premise unsupported, earlier selection neither established nor excluded, genetic argument no longer discriminates (*refined*) |
| Evolution (§4) | Gradual (Pinker, Bloom, Jackendoff; Martins, Boeckx); single-step Merge (Berwick, Chomsky) | 2019 exchange | Saltation or series (C vs I) | Operation weaker than set formation; nested-only systems | Unresolved; arguments at different levels |
| Concepts (§5) | Nativism (Fodor, Rey; Leslie, Gelman, Gallistel); bootstrapping (Carey, Beck); rationalist learning (Margolis, Laurence) | Rips et al. 2006 / Margolis and Laurence 2008; Rey 2014 / Carey 2014, 2015 | Can learning raise expressive power? (C) | Formal account under an agreed definition | Unresolved; turns on a definition of expressive power not yet shared and, by Carey's conditional concession, on which resources precede the count list; base widened beyond number (*refined*) |
| Formats (§6) | Magnitudes as real-valued symbols (Gallistel, Gelman); analog ANS (Carey, Beck); rational ANS (Clarke, Beck); pluralism (Quilty-Dunn, Green); iconic perception (Block) | *BBS* 2021; Block 2023 | How many formats; borders (A) | ANS exact substitution; feature loss in perception | Pluralism widely accepted; three discreteness notions (*refined*) |
| One LoT or many (§7) | One Mentalese (Fodor); many LoTs (Dehaene, Mandelbaum, Camp) | 2022 programme papers | Shared syntax (A); uniqueness (C) | Cross-domain transfer; cross-decoding; high-powered priming replication | Format claim supported; uniqueness graded; cross-domain priming contested after a failed large-sample replication; no verified evidence for one syntax shared across domains (*corrected*) |
| Language and thought (§8) | (a) Chomsky, Berwick, Watumull; (b) Fodor, Pinker, Gallistel; (c) Carruthers, Spelke | Fedorenko et al. 2024 / Watumull 2024; Monti and Osherson 2012 / Prado et al. 2011 | Vehicle of adult thought; constructor of concepts (A) | Late-L1 adults on aphasia-tested tasks | (b) for adult vehicle plus (c-dev); "robust" qualified; necessity convergent but thin, not independently replicated, for reorientation and arithmetic, weaker for deduction (one stimulation study of 15 adults; two aphasic patients given no deductive task; prefrontal lesions show only non-sufficiency), three single cases for belief, not for reasoning in general; "most of the camp" unsupported; deduction imaging contested and bearing on engagement, not necessity; language-caused frame-of-reference differences contested (*corrected*) |
| Deduction format (§8.3) | Mental logic (Rips, Braine); mental models (Johnson-Laird, Khemlani) | 2012 meta-analysis | Format of deduction (A) | Behavioural signatures separating schemas from models | Unresolved; not decidable by localisation (*added*) |
| Memory (§9) | Molecular (Gallistel, King); engram connectivity (Tonegawa, Josselyn, Ryan) | Langille and Gallistel 2020 | Addressability (A); substrate (I) | Write test for a learned interval; independent Purkinje replication | Unresolved; addressability separated from substrate; cell-intrinsic timing not independently replicated (*refined*) |
| Association (§10) | Associative framework rejected as explanation (Gallistel); dual route (Pinker, Ullman); hybrid (Marcus); multiple or minor rules (Albright, Hayes, Yang); grammar plus stored stem lists (Embick, Marantz; from their 2000 draft) | Bird et al. 2003 / Ullman et al. 2005; Albright and Hayes 2003 | Where association sits (A); mapping (I) | Multi-site matched-item aphasia study | Three challenges distinguished; infant rule evidence not robust, three single studies remain, none independently replicated (one replicated within its study) (*corrected*) |
| Implementation (§11) | Implementation only (Fodor, Pylyshyn, McLaughlin); integrated levels (Smolensky); built-in hybrid (Marcus); learned implementation (Pavlick); emergence from non-symbolic learning, tested by causal abstraction (Geiger and colleagues) | Fodor and McLaughlin 1990; Lake and Baroni 2023 / Goodale and Mascarenhas 2026 | Level theory or rival architecture (A/I) | Causal tokening under constrained alignment | Unresolved; peer-reviewed classical reply exists; emergent-head mechanism unreplicated outside one laboratory (*corrected*) |

Three cross-cutting observations follow. First, much of the disagreement arises when an
argument at one Marr level is answered with evidence from another: intentional versus
functional modules (§1), computational atomicity versus implementational history (§4),
objections about hypothesis spaces versus developmental evidence (§5), vehicle versus format
discreteness (§6), network location versus format (§8.2), addressability versus substrate
(§9), and activations as implementation or as format (§11). In several cases (§4, §8.5, §9)
the opposed positions can be compatible at different levels (an inference from the notes
that neither side has conceded). Second, the strongest challenges often come from inside the
camp (Ludwig and Schneider, Sperber, Altmann and Steedman, Albright and Hayes, Embick and
Marantz, Longworth, Ullman on SLI), but not always: the most direct challenges to the aphasic
evidence for the dual route and to the systematicity argument came from single-mechanism
researchers. Third, the gap research turned many "what would decide it" clauses into
feasible designs.

## Summary

- [Marr:C] Fodor's globality argument is now a family of conditional complexity theorems for
  abduction, coherence and belief revision that bind every architecture, probabilistic
  rivals included; massive modularity, like adaptive-toolbox and resource-rational
  proposals, only relocates intractability to the evolutionary level; the open question is
  the size of tractability parameters, and isotropy remains unformalised.
- [Marr:A] The empirical tests support a mixed architecture: developmental dissociations no
  longer show a grammar module, parser encapsulation fails for selection among structures
  and is open for structure generation, and the social-contract effect is replicated while
  the module is contested.
- [Marr:C/I] The faculty-of-language and Merge-evolution debates concern the number and
  history of generative components; the FOXP2 recent-sweep premise [Marr:I] is unsupported
  (earlier selection is neither established nor excluded), so the genetic argument no longer
  discriminates and does not support single-step Merge, and the evolution exchange sets a
  computational-level against an implementational-level argument.
- [Marr:C/A] Nativism versus bootstrapping turns on a definition of expressive power not yet
  shared; until it is, developmental data, now extended beyond number, cannot settle it.
  Carey answers the circularity objection by extending bootstrapping in time and concedes,
  conditionally, that the number case depends on which resources precede the count list.
- [Marr:A] Pluralism about formats is widely accepted; separating variable, value and
  vehicle discreteness localises the remaining disputes, and the "many LoTs" format claim
  survives while its claim of categorical human uniqueness must be graded; cross-domain
  structural priming, once cited for a shared syntax, is contested after arithmetic-to-language
  priming failed a large-sample replication (the music and action primes are untested), and
  the dual-task result shows recursion without language, not a shared code, so no verified
  evidence currently establishes one syntax shared across domains.
- [Marr:A/I] On present evidence, reorientation and structure-dependent arithmetic do not
  require the perisylvian language network (convergent across methods but thin, and not
  independently replicated), formal deduction more weakly so (one stimulation study of 15
  adults, called preliminary by its authors; two aphasic patients given no purely deductive
  task; imaging that reports non-engagement and is contested; the prefrontal lesion data show
  only that language is not sufficient), and belief attribution only in three single cases; visual recursion survives verbal interference in one
  dual-task study, which does not test the language network; the necessity claim
  does not extend to reasoning in general (relational reasoning is the counter-case) or to
  exact-fact retrieval; the deduction imaging record is contested;
  some concepts are built with a public symbol system; effects of a particular language are
  mostly online, and a language-caused difference in spatial frames of reference is
  contested; network non-overlap licenses only a necessity claim, which cannot decide mental
  logic versus mental models.
- [Marr:A/I] Addressable memory is an algorithmic property that circuit codes can realise; a
  molecular store for learned values is a separate, open implementational claim, and the
  cell-intrinsic Purkinje timing result closest to it lacks independent replication.
- [Marr:A/I] The dual route faces three distinct challenges and the infant looking-time
  evidence for algebraic rules failed two multi-lab replications, leaving three single
  studies of identity relations, none independently replicated (one replicated its
  canonical-order effect within the study); Gallistel rejects the associative framework, not
  associative phenomena; meta-learned systematicity has a peer-reviewed classical reply;
  emergent circuits, unreplicated outside one laboratory, admit vindicating and deflationary
  readings until implementation is established with constrained methods.

## Open questions

- How many incoherence constraints does naturalistic belief revision involve, and is
  revision under some formal relevance relation provably intractable or fixed-parameter
  tractable (§1)?
- Does selective disruption of the MD network abolish cross-domain conjunction (geometry plus
  colour in reorientation) while sparing each single-domain inference, and do MD regions carry
  cross-decodable agent and patient roles (§2)?
- Does a second patient with orbitofrontal or temporal-pole damage show R.M.'s selective
  social-contract deficit on a task other than the selection task (§2)?
- Can a human-specific, language-specific computation that is not recursive combination be
  shown in morphophonology, and do independent field teams using scope diagnostics find
  embedded clauses in Pirahã (§3)?
- Is there a coherent operation weaker than binary set formation that generates nested but
  not crossing dependencies, and does any non-human species compute exactly that class (§4)?
- Can bootstrapping be stated as an algorithm whose output provably exceeds its input in
  expressive power, under a definition Carey and Rey both accept, for the integers and for
  density, and which logical and numerical resources are present before the count list is
  learned (§5)?
- Does the ANS support exact substitution or division into ratios where approximate and exact
  answers diverge, and are object-file features lost independently in perception (§6)?
- Does a recursive primitive learned in geometry transfer to tone sequences in description
  length, and does cross-domain structural priming, including the music and action primes and
  priming of embedding depth, survive a high-powered preregistered design with many items per
  condition and a processing measure; does any cross-decoding or transfer design that
  includes a linguistic recursion task show one structural code shared by language and
  another domain (§7)?
- Does an independent stimulation study, larger than 15 adults and inhibiting language
  regions beyond BA 44, again spare deduction?
- Do people with severe aphasia succeed on a non-verbal, purely deductive task, which no
  study has yet given them; do late-L1 and homesigning adults match aphasic adults on that
  task, bracketed arithmetic and non-verbal second-order false belief; and does severe aphasia
  impair generating deductive conclusions but not evaluating them, as a reconciliation that
  Monti and Osherson argue against would predict (§8)?
- Why do two selected cases of severe aphasia score above age norms on matrix reasoning while
  aphasic patients in a group of 107 stroke patients are impaired on relational matrix items,
  and does the difference survive matched items and lesion sites (§8.1)?
- Retested on Haun and colleagues' instructed frame-switching test, rather than a preference
  task, with instructions that avoid left/right words, do Hai||om children switch to an
  egocentric frame as Tseltal-speaking children did (§8.1)?
- Where the number of mental models a sentential problem requires and the number of schema
  applications its derivation requires diverge, which predicts errors and latencies, also in
  severe aphasia (§8.3)?
- Do agrammatic patients with spared posterior temporal cortex succeed on visual recursion,
  and do patients with posterior temporal lesions fail on bracketed arithmetic (§8.5)?
- Does an independent laboratory reproduce cell-intrinsic adaptive timing in Purkinje cells,
  and does altering a specific intracellular state shift the learned interval predictably,
  independently of synaptic connectivity (§9)?
- In a preregistered multi-site study of unselected nonfluent patients, does a regular-past
  deficit survive phonological matching and extend to regular plural and third-person *-s*
  (§10)?
- Does an independent laboratory replicate any of the three remaining infant results (the
  bidirectional EEG mapping at 5 months, hierarchical repetition patterns at 7 months, a rule
  over *same* but not *different*), and does any survive a design that separates a rule over
  variables from identity-based perceptual primitives (§10)?
- In networks that generalise systematically, does ablating a role or filler subspace, located
  with constrained alignment and role-swapping controls, selectively abolish generalisation to
  novel role–filler combinations (§11)?

## Relation to the semantics and harness (non-evidential)

This section relates the chapter's evidence to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006) and cites only keys used above. CFS "does not prove that any
human, machine, institution or lineage belongs to the classes defined" (Part 0, "What this document does not claim"), so evidence cannot confirm or
refute its definitions. Marr tags describe the evidence; the grain index ℓ is not a Marr
level. CFS-S01 to CFS-S12 are candidates awaiting author approval. Finding ids are from
`semantics/audit/05_owner_additions_audit.md`.

### Bearing on the Claude Fable Semantics

1. **Part XVI, Derivations 2 ("Indistinguishable on the contract") and 9 ("Output
   descriptions do not determine accounts").** Draws on §2.1's double dissociation without
   modules [@plaut1995double] and §11's findings that several circuits fit one behaviour
   [@meloux2025everything] and a memorised-role solution passed standard intervention
   tests [@zhang2026emergent] [Marr:A/I]. *Supplies test cases.* The several-circuits
   finding instantiates Derivation 9 ("no function of the projection agrees with the claim
   on both"). The lesion and intervention cases, behaviour under edits, fall under
   Derivation 2: "the contract does not contain the distinction. The remedy is a finer
   contract", such as §11's role-swapping controls.
2. **Part IV, "Provenance"; Part XVI, Derivation 3 ("Selected transports are
   underdetermined ...").** Draws on §11: meta-learned systematicity [@lake2023human]
   "struggles to learn rules that are even slightly out of distribution" and is
   unsystematic on many within-distribution problems [@goodale2026fodor] [Marr:A].
   *Supplies a test case.* "A learner that retains among candidate transports by a
   condition is a selection process", and for a population that reads aspects or
   composes, what a history leaves open "lies at new kinds of change". The
   out-of-distribution failures fit this; the within-distribution ones bear instead on
   what the population reads and on a retention condition that "need not require
   fidelity".
3. **Part X, "Deployment", "Construction" and "Newness".** Draws on §5: Fodor's argument
   [@fodor1975language], Rey's psychological versus semantic expressive power
   [@rey2014innate] and Carey's conditional concession [@carey2009origin;
   @carey2015theories, p. 134] [Marr:C/A]. *Shows an assumption is non-trivial.* (New)
   asks only that c not be ≡_ℓ to a content in RepSet_{<e}, those "deployable in some
   nontrivial use respect"; the baseline never uses expressive power, so (New) could hold
   if Fodor and Rey are right. Rey's claim that bootstrapping selects among already
   expressible hypotheses bears on Build instead, since "Construction is not selection".
4. **Part II, "Kinds are edit-signatures".** Draws on §10's default rule, applying where
   memory access fails, whatever its type frequency [@marcus1995german;
   @pinker1999words] [Marr:A]. *Supplies a test case.* "A rule application has a signature
   invariant under interventions on the world and variable under edits to the rule";
   edits blocking retrieval probe this, with contested neuropsychological support (§10).

### Bearing on the harness

5. **Complexity envelope and timeout contract
   (`semantics/spec/03_verification_kernel_and_witness_spec.md` §7.1–7.3;
   `KernelResourceCaps`, `verify_f1_portfolio` in
   `src/fable_harness/kernel/f1_portfolio.py`, M2).** Draws on Table 13.1
   [@eiter1995complexity; @eiter1992complexity] and the invariance and tractable-cognition
   theses [@frixione2001tractable; @vanrooij2003tractable; @vanrooij2008tractable;
   @vanrooij2019cognition] [Marr:C]. *Motivates a design choice and constrains it.*
   `semantics/research/02_solver_algorithms_z3_clingo.md` §6.1 (Theorem C-1, outside the
   baseline) puts deciding (F1) at the second level of the polynomial hierarchy, with
   abduction and belief revision; unless P = NP no solver removes the worst case, so only
   small parameters help. This motivates the "timeout" that "MUST NEVER be coerced" into a
   verdict, and cluster factorization (candidate CFS-S12). Audit lanes L6 and L7 found no
   unknown-to-verdict path, but `try_finite_verify_f1_portfolio`
   (`src/fable_harness/kernel/finite_eval.py`) ignores the budget (L7-03), and the §7.2
   treewidth bound is an unproved sketch (L3-04).
6. **`PortMapEntry` (`semantics/spec/02_cfs_ir_and_driver_protocol_spec.md` §2.6;
   `src/fable_harness/ir/transport.py`, M1) and `check_account`
   (`src/fable_harness/kernel/f2_a_nc_nv.py`, M2).** Draws on §11 [@geiger2021causal;
   @geiger2025causala; @sutter2025nonlinear] [Marr:A/I]. *Constrains.* Each π_w is any
   `value_map` or `expr_map` over exposed anchor ports, so §11's limits on alignment maps
   apply. `evaluate_provenance` (`src/fable_harness/ir/primitives.py`) marks declared
   transports, which that spec's §2.7.3 bars from (R), (G) and (EK); `CandidateAccountIR`
   carries no provenance, so Account verdicts, like (E), ignore how π was produced. The
   default finite NC++ verdict changes under an equivalent rewrite of π (L7-01,
   critical).
7. **W4-01 (`semantics/spec/03_verification_kernel_and_witness_spec.md` §8.4;
   `tests/fable_harness/test_w4_kernel.py`).** *Supplies a test case* for Derivation 9
   (item 1) [@meloux2025everything] [Marr:A/I]. The test checks only the intervention half
   and passes a mutant whose I/O table differs (L8-04).

### Tensions and counter-evidence

- **(E) does not bound π (genuine, open; the strongest constraint).** Part IV,
  "Transports", lets π_w be any map from exposed ports; Attack A (Part XV) counts only
  counterexamples "with a non-declared transport". §11 reports that, under stated
  assumptions, unconstrained alignment can map a task-solving network to any algorithm for
  the task (an existence proof) and aligned random networks, though with disjoint names
  only the trained network was found to align [@sutter2025nonlinear]. CFS's resource is
  provenance ("A declared transport does not make an occurrence represent anything", Part
  IV, "Representation is derived"), not a bound, so Account verdicts under declared maps
  may come cheap. Candidate CFS-S10, that (F1) is stricter than causal abstraction, is
  unchecked on its abstraction side (L3-06).
- **Lesions as deletion edits (constrains).** "A deleted component imposes the full
  relation on its ports" (Part II, "Organizations"); a reassigned component "belongs to a
  new candidate" (Part VI, "Redundant routes"). Reading a lesion so presupposes
  subtraction without new processes, which §2.1–2.2 report as contested
  [@shallice1988neuropsychology; @thomas2002developmental] [Marr:A]. This limits
  application, not definitions.
- **Relevance stays declared (constrains).** The epistemological frame problem is unsolved
  (§1.2) [@shanahan2016frame] [Marr:C]; CFS "records the restriction and supplies no rule
  that certifies it" (Part III, "Scope, and a question that can be wrong"). The kernel
  checks fidelity on the contract it is given (`QuestionIR.contract_pairs`,
  `src/fable_harness/ir/question.py`, M1) and leaves choosing it to the driver (MCP server
  pending, M5), analogous only to the relocation in [@rich2020how].

### Candidate follow-ups for the semantics area

- `semantics/research/`: does (F1) over all groupings block unconstrained alignment, or
  must a bound on π, such as prediction on unobserved inputs [@geiger2025causalb], be
  declared? How do (New) and Build relate to expressive power (Carey's integer case)?
- `semantics/spec/`: a Derivation 2 witness separating memorised from variable-bound roles
  only under a role-swap contract; tie the W4-01 I/O check to both organizations (L8-04).
- `semantics/audit/`: prove or relabel item 5's treewidth bound (L3-04); recheck the
  finite (F1) path's deadline (L7-03).

## Review log

### Evidence and honesty review

- §1.2: re-attributed Fodor's use of the frame problem for isotropy to fodor1983modularity and fodor2000mind; fodor1987modules now supports only "Hamlet's problem" and inductive relevance (verification record: the isotropy link is not documented for the 1987 essay).
- §1.1: completed Pinker's reply to Fodor (four points, per the pinker2005mind record) and stated Carruthers's reply to Machery.
- §1.2: restored "for arbitrary data distributions" and "binds acquisition, not run-time computation" to the van Rooij et al. 2024 learning theorem.
- §2.2: restored the Watkins et al. qualifications (aphasics did better on several tests; alternative articulation-deficit reading), the lower novel-string generalisation in Thomas et al. 2001, and the absence of an independent G-SLI replication.
- §2.3: Snedeker and Trueswell now report the children's emerging sensitivity to the scene and the authors' constraint-based reading; the Ferreira et al. 2013 preview result is stated precisely.
- §2.4: the replicated social-contract effect now notes that no preregistered replication was located and that the R.M. lesion finding is unreplicated.
- §2.5: COGITATE result restated per its abstract (some predictions confirmed; limited prefrontal representation of certain conscious dimensions) with the proponents' full reply.
- §3, Table 13.3, Summary: "FOXP2 premise" narrowed to the recent-selection premise; ancient selection on the human lineage is neither established nor excluded (note 18).
- §6, Table 13.3, Summary: "majority position" replaced by "widely accepted", since no survey exists (the same standard the chapter applies to "most of the camp"); Carey's iconic format marked as her guess; the value-discreteness gloss now matches Goodman's disjointness and finite differentiation rather than "finitely many values".
- §7: li2026continuity now carries the authors' own conclusion that apparent symbolic weights may arise from rotation-invariant encoding; pajot2026neural limited to two shape tasks; frankland2020concepts described as a review; removed the contradiction of calling a symbolic-versus-CNN comparison a test "that does not rely on model comparison".
- §8: thesis and Summary hedged to "on present evidence", naming relational reasoning as the counter-case; added the proponents' developmental response to the reorientation failures; Dungan and Saxe sample and caveat stated; Monti et al.'s shared support areas restored.
- §8.4: the aphasia false-belief evidence is now stated as two single-case studies, with the second-order result in one patient and the authors' caveat; homesigner sample (four) stated.
- §8.5: carey2023nonlinguistic restated per its abstract (no good evidence of nonlinguistic disjunctive-syllogism reasoning), not "may lack symbols for connectives".
- §9: Ryan et al.'s hedge ("may be crucial") restored; the Queenan et al. and Colaço and Najenson positions stated as their sources give them; the barcode reading marked as the gap note's inference.
- §10: corrected a misrepresentation. kabdebon2019symbolic was cited for "identity relations rather than rule generalisation", but its authors claim a mapping over abstract variables "beyond conditioned associations". It is now reported as the camp's remaining (unreplicated) response. The Rabagliati et al. meta-analysis is now reported with its overall effect (g = 0.25), and the missing reply from Marcus's group is stated.
- §10: added the declarative/procedural reply to Longworth et al. and the absence of a dual-route reply to Albright and Hayes; Embick and Marantz no longer labelled "rules only" in Table 13.3 (verification records: they keep memorised stem lists).
- §11: marked lalisse2021distributed and wu2024reply as preprints and stated the former's equivocal role-selectivity caveat; added Sutter et al.'s held-out-name result and Zhang et al.'s finding that pretrained models kept reading the pattern.
- Cross-cutting observations: "proved compatible" softened to "can be compatible", marked as an inference.
- Spot-checked against Crossref/OpenAlex abstracts: kabdebon2019symbolic, rabagliati2019profile, visser2026manybabies, carey2023nonlinguistic, vanrooij2024reclaiming, cogitate2025adversarial, thomas2001past, li2026continuity, goodale2026fodor, atkinson2018evidence, stone2002selective, gagne2017visible, rich2020how, sugiyama2002cross, apperly2006intact, berwick2019all.
- Framing (charter §4.1): no sentence uses an excluded explanatory framing; single-mechanism and network models appear only as targets or as reported challenges with the camp's reply, and no scaling or deflationary narrative appears. No change needed.

### Argument, levels and coverage review

- Introduction: replaced the inline list of corrections with a pointer to Table 13.3, which marks each *corrected*, *refined* or *added* status; the mental-logic debate is now labelled an addition, not a correction.
- §1.1: tightened Pinker's reply (all four points kept); the computational/algorithmic link in Fodor's argument is stated explicitly.
- §1.2: defined *fixed-parameter tractable* at first use and restated the tractable-cognition thesis with it; compressed the frame-problem history (adding mccarthy1969philosophical and pylyshyn1987robot) and the van Rooij et al. learning theorem with both qualifications kept; tagged the Fodorian reply [Marr:C]; shortened the status line.
- §2.2: Ullman's SLI account now names fronto-basal-ganglia procedural memory, stating the A/I link; defined ERP and c-command; tagged the residual-case sentence [Marr:A]; trimmed the KE and opening sentences.
- §2.3: defined *garden paths* and *minimal attachment*; stated the I-to-A linking inference behind the ERP evidence; aligned the structure-generation claim with the Summary (compatible with autonomy, time course not separated from selection).
- §2.5: added the linking premise from shared voxels [Marr:I] to a mixed architecture [Marr:A] and noted that the lesion result bears on it more directly; the bulletin-board point is now marked as the debates note's inference; status line no longer repeats the thesis.
- §3: added the Chapter 02 cross-reference for Minimalism; the hierarchical-computation sentence now points to §8.5 instead of repeating its evidence.
- §4: "none in the notes" replaced by "none of the studies reviewed here"; tightened the crossing-dependency sentence.
- §5: thesis tightened; added a *Beyond number* paragraph from the conceptual-change gap note (smith1985differentiation, carey1985conceptual, smith2005never, bascandziev2018role); the claim that algorithms exist only for the analogical sub-step and the integer case now carries citations (gentner1997analogical, piantadosi2012bootstrapping); the underdetermination point now covers density as well as *alive* and is tagged [Marr:C].
- §6: glossed the Generality Constraint; removed a redundant quotation; stated the conditional linking premise for reading the grid code as digit-structured and tagged the robustness point [Marr:C/A]; stated the assumption behind the CDA load index (A/I link); tagged Maley [Marr:A]; status line no longer repeats the thesis.
- §7: added the Sablemeyer et al. 2026 self-pacing result, which the status line ("degree, spontaneity and use of time") relied on without support.
- §8: thesis now separates the unsupported online-medium view from Chomsky's position and announces three corrections.
- §8.1: added the linguistic-relativity exchange from the language-and-thought note (pinker1994language, papafragou2008language, hespos2004conceptual, january2007reevaluating, li2002turning, levinson2002returning, li2011spatial, haun2011plasticity), placed under (b) with the culture confound stated.
- §8.2: the *locus* premise is now qualified for an abstract syntax shared by language and thought; added a correction limiting the debates note's "replicated" to the inferential core of deduction.
- §8.3: shortened the provenance sentence.
- §8.4: moved the Carey 2023 logic point here from §8.5 and balanced it with the infant counter-evidence (cesanaarlotti2018precursors, feiman2022development) and a Chapter 05 cross-reference.
- §8.5: rewrote with explicit linking inferences (lesion [Marr:I] to rule extraction [Marr:A]; priming as evidence of a shared code [Marr:A]); added amalric2019distinct; the hierarchical-code reading is marked as the gap note's inference.
- §9: glossed *engram cells*; tagged colaco2023memory [Marr:I]; added the Chapter 08 cross-reference; compressed the barcode sentence.
- §10: thesis now separates the infant leg from the three dual-route challenges; tagged Marcus's hybrid [Marr:A]; merged the Embick–Marantz sentences; trimmed the infant leg and the status line.
- §11: added Marcus's built-in hybrid position (marcus2020next, marked non-peer-reviewed) with a Chapter 11 cross-reference; the correction now says the debates note found no reply while three other notes record one; stated the I-to-A linking inference from interventions to tokened constituents; shortened the status line.
- §12 and Table 13.3: the Concepts status no longer says the sides "converged on the definition"; the Language-and-thought row limits "replicated" to the inferential core; the Implementation row adds the built-in hybrid; the table legend explains *added*; compressed the cross-cutting observations.
- Summary: still eight bullets, each with Marr levels; bullet 3 is now [Marr:C/I] and states the levels set against each other; the concepts bullet notes evidence beyond number; the language bullet adds that effects of a particular language are mostly online.
- Open questions: compressed; the §5 question now covers density; the §8.3 question contrasts model counts with schema-application counts; added a §8.5 question on posterior temporal lesions.
- Length: net prose reduced by about 550 words after the additions, to about 10,100 words excluding tables and citation keys.

### Honesty and verification pass (2026-12-07)

- R58 (restore), §1.2, Table 13.3, Summary: restored Kwisthout, Wareham and van Rooij (2011) as a limit on probabilistic rivals only, and completed Rich et al.: massive modularity, like adaptive-toolbox and resource-rational proposals, relocates intractability to the evolutionary level, while adapting a classically rational architecture is tractable.
- R17 (consistency), §3 thesis and text, §4, Table 13.3, Summary: the FOXP2 recent-selection premise is now "unsupported" rather than "gone" or "collapsed"; Coop et al.'s gene-flow and contamination grounds and the human-derived regulatory candidate (maricic2013recent) are stated; the genetic argument no longer discriminates between piecemeal adaptation and the recursion-only view.
- R23 (check), §3: hauser2017universal kept to its title-level claim (a Universal Generative Faculty as the source of expressive power in language, mathematics, morality and music), with morality restored and the text-unchecked status stated; tettamanti2009syntax now carries the hierarchical-computation point alone.
- R08 (source, unverifiable), §5, Table 13.3, Summary, Open questions: the circularity objection rests on fodor1975language, fodor1981present, fodor2008lot and rey2014innate; Fodor's 2010 TLS review is mentioned as unverified and not cited; added Carey's three-part reply and her conditional concession (carey2015theories, pp. 134, 154–157) and the resulting open question about resources present before the count list.
- R01 (source), §7, §8.5, Table 13.2, Table 13.3, Summary, Open questions: added the failed large-sample replication of arithmetic-to-language priming (tooley2026lack; lau2023representation), the replicators' position, the absence of a reply from Scheepers and colleagues, and the untested music and action primes; cross-domain priming lowered from supportive evidence to contested, and the shared-code reading now rests on dual-task and lesion evidence.
- R41 (consistency), §8 thesis, §8.1, Table 13.2, Table 13.3, Summary: aphasic reorientation marked as a small lesion series; Baldo et al.'s relational-reasoning deficit given with sample (107) and lesion sites, the verbal-working-memory account marked as the authors' suggestion, the MD reply kept; the necessity claim is limited to reorientation, formal deduction and arithmetic, not reasoning in general.
- R07 (source), §8.1, Table 13.2, Table 13.3, Summary, Open questions: added the critique of haun2011plasticity (abarbanell2011revisiting, li2018competing, li2019alternative), the Haun group's later position (kisa2026neither, kisa2026cognitive, with their limits) and the counter-evidence (abarbanell2021unraveling); language-caused frame-of-reference differences are now contested.
- R24 (consistency) and R25 (check), §8.2, §8 status, Open questions: Monti and Osherson's reply restated point by point with section locators from the authors' revised manuscript (baseline, deep frontal operculum, encoding-only role); "left prefrontal patients" corrected to prefrontal patients with preserved language, and the lesion data cited to reverberi2009cortical, not monti2012logic; the "concession" corrected to two reconciliations they raise and argue against; Prado et al.'s meta-analysis now carries its "definitive evidence" caveat; the common statement (imaging contested; lesion, stimulation and aphasia data support a necessity claim for the inferential core; "replicated" as an inference across two literatures) is stated.
- R47 (source), §9, Table 13.3, Summary, Open questions: johansson2014memory is now reported as replicated only within the Lund research line, with no independent replication or dedicated critique located; added the network-timing target (medina2000timing), independent qualified readings (raymond2018computational, tenbrinke2015evolving, boele2018impact), the mGluR7 controversy (mandwal2021biochemical), the in vitro null (gornov2026classical) and the Lund reply (ricci2023computational).
- R16 (check), §10, Table 13.3, Summary: "Gallistel rejects association altogether" replaced by two separately cited claims: conditioning recast as learning intervals and rates set against the associative framework (gallistel2000time), and LTP not explaining associative learning, with a call for a new framework (gallistel2013neuroscience); the Table 13.3 cell no longer says "None".
- R62 (check, unverifiable), §10, Table 13.3: the Embick and Marantz characterisation is flagged as resting on their 2000 draft; added the draft's "dual system view", the *kep* exchange with ullman2005neural and the existence of Ullman and Walenski's reply (ullman2005moving, content not reported).
- R61 (consistency), §10: kabdebon2019symbolic now carries the sample (150 five-month-olds), the bidirectional symbol–referent reading, its status as the strongest remaining infant evidence from a single unreplicated study, and the unresolved rule-versus-identity-detector question.
- R15 (check), §11: added frankland2015architecture with the uniform wording (role-specific agent and patient patterns; no cross-role test reported); the lalisse2021distributed reanalysis is described as exploratory, preprint, with its "equivocal" quotation.
- R65 (check), §11, Table 13.3: Pavlick restated in her own terms (symbols taken as needed; whether networks can learn to implement them; "mere implementation" a distraction for now) with the classical response; geiger2023relational quoted on emergence; causal abstraction (geiger2021causal, geiger2025causala) described as a test method; the Implementation cell now reads "learned implementation (Pavlick); emergence from non-symbolic learning, tested by causal abstraction (Geiger and colleagues)".
- R29 (consistency): checked; the chapter already uses the canonical key berwick2016why and cites none of the other duplicated works, so no change was needed.
- Adversarial check of this pass: §5 marks the application of Fodor's argument to Carey as the research note's and gives Carey's "not ... a shred of evidence" qualifier; §7 drops "first" (Lau's 2023 null predates the replication), flags lau2023representation as a doctoral dissertation, adds the untested language-to-arithmetic direction and cites the moderators; Summary and digest limit the failed replication to arithmetic-to-language priming; §8.1 limits li2019alternative to children, adds the Dutch perseveration explanation and states that Kısa et al. do not rule out a role for language; §8.2 attributes the baseline and deep-operculum points to Monti and Osherson ("not surprising", not "explains") and restores "preserved language skills"; §9 adds the in vitro authors' recording-duration explanation and restates the ricci2023computational model as a proof of principle; §10 attaches "a dual system view" to computation plus list consultation, as in the draft; §11 and digest give geiger2023relational's "suggest".
- Length: prose grew by about 2,100 words to about 12,200 (excluding tables, citation keys and Marr tags), above the 7,000–10,000 target, because this pass adds challenges, failed replications and replies; no evidential content was cut to compensate.

### Honesty and verification pass, round 2 (2026-12-07)

- S12 (check, corrected), §7, §7 status, Open questions: the dual-task result (martins2015representing) is no longer listed as evidence for one shared syntax; it is reported as recursion without verbal resources, with its authors' later statement that sharing "remained an open question" and their non-linguistic recursion correlations (martins2017cognitive, new); the "shared syntax" reading is now stated to have no verified support and to be an inference; cross-decoding "including language" added to the decisive tests and the open question.
- S12 (check, corrected), §8.5, Table 13.2 row (a): the shared-code case no longer "rests on dual-task and lesion evidence"; martins2019recursive is given with its sample (44 chronic left-hemisphere patients, described as mildly impaired) and as an exploratory correlation, with the linking inference from posterior temporal overlap to a shared code stated; the hierarchical-code reading is marked as an inference, not a result.
- S09 (check, corrected), §8.1, §8.2: kean2026evidence restated from the full-text check: two men with severe agrammatic aphasia matched controls on rule induction and exceeded age norms on matrix reasoning, and no purely deductive task was given to them; the fMRI result is stated as no language-network response to deductive or matrix-reasoning difficulty (weak response to rule induction); the disagreement with baldo2010relational is placed between two selected cases and a group, with Kean and colleagues' reply that dissociations weigh more than associations.
- S16 (consistency, resolved), §8.2, §8.2 correction, Table 13.3: reverberi2009cortical is now cited for the non-sufficiency of language (patients with preserved language impaired; medial patients' metadeductive loss added), not as lesion support for necessity; the necessity claim for deduction now rests on coetzee2022dissociating, the imaging non-response and the two-patient aphasia data, and is stated to be weaker than for reorientation and arithmetic.
- S17 (consistency, resolved), §8 thesis, §8.1, §8.2 premises paragraph, §8.5, Table 13.2 row (b), §8 corrections, Table 13.3, Summary: the necessity claim is now replicated only for reorientation and structure-dependent arithmetic (three agrammatic patients stated), weaker for formal deduction, and single-case or single-study for belief attribution and visual recursion; exact-fact retrieval is excluded alongside reasoning in general; "replicate ... for arithmetic, deduction and belief" corrected.
- S09 and S17, §8 status and Open questions: the decisive missing experiment now begins with a non-verbal, purely deductive task in severe aphasia, which no study has given; the deduction task is no longer described as one "on which aphasic adults succeed"; added an open question on two selected aphasic cases above norms on matrix reasoning versus a group impaired on relational items.
- S18 (consistency, resolved), §10, §10 status, Table 13.3, Summary, Open questions: "The remaining infant evidence is neural" removed as false; the strongest remaining infant evidence is now three unreplicated single studies (kabdebon2019symbolic with 150 tested, 32 to 34 analysed per experiment and the reversed-order result from 34; kovacs2014hierarchical; hochmann2018infants), all resting on identity relations (endress2009perceptual), with the citing-work search date; the open question covers all three.
- S05 (source, added), §11, Table 13.3, Summary: stated that the Yang et al. mechanism is unreplicated outside its laboratory and added the earlier, independent and weaker workshop report of a related "abstraction head" in small transformers trained from scratch, identified from attention maps alone, which neither tests nor replicates the mechanism (alsaeedi2025emergence).
- Digest 13: thesis, claims 13, 14, 17 and 18, the deduction evidence row, the deduction, relational-reasoning and priming challenges, the verdict rows for infants, language models, hierarchical recursion and truth-preserving inference, Debates touched and Open questions aligned with the above.
- Adversarial check of this pass: §7 now reports the martins2017cognitive correlations as exploratory, notes that auditory iteration also correlated with visual recursion and that the Tower of Hanoi only loaded on a shared component; the §7 status line and §8.5 name the unretested music and action primes alongside the lesion correlation, and §8.5 and Table 13.2 row (a) limit the failed replication to arithmetic priming; §8.2 no longer cites monti2009boundaries for a non-response to deductive difficulty (its design contrasts inference types, not load) and notes that the group-level imaging contests the localiser null; the §8 thesis, Table 13.2 row (b) and Summary say that the visual-recursion study blocked verbal resources without testing the language network (S17); the §8 status gives the three and one aphasic adults who passed bracketed arithmetic and second-order false belief; §10 adds kovacs2014hierarchical's p = .044 and marginal joint analysis; digest claim 13, the priming challenge, the hierarchical-recursion verdict and Debates touched aligned.

### Honesty and verification pass, round 3 (2026-12-07)

Outcomes of `workflows/residuals3_items_2026-12-07.json` for this chapter (items T01, T02,
T03 and T04; statements settled in note 15, Round 3; LLM-assisted).

- T02 (consistency), §8 thesis, §8.1 end, §8.2 premises paragraph, Table 13.2 row (b), §8 corrections, Table 13.3 Language-and-thought row, Summary: "replicated across methods", "Necessity replicated" and "the dissociations replicate across methods and laboratories" replaced by convergent but thin evidence that has not been independently replicated, with each line's sample (one small lesion series and mixed dual-task evidence for reorientation; one lesion study of three patients and one algebra case for arithmetic).
- T01 (consistency), §8.2: the stimulation result carries its sample (15 healthy adults) and the authors' "preliminary causal evidence"; the necessity sentence no longer counts imaging as support for necessity: it rests on the one stimulation study (one region inhibited) and indirectly on the two patients, neither independently replicated, while the imaging bears on engagement and is consistent with the claim without testing it; the *Correction* paragraph no longer says the note's "replicated" holds for the inferential core "in Monti's paradigm and under stimulation" and states that no line has been independently replicated. Thesis, Table 13.2 row (b), Table 13.3 and Summary give the stimulation sample.
- T04 (check), §8.4: "adults with severe agrammatic aphasia kept first-order false belief [@varley2000evidence]" replaced by the three single cases from two laboratories (SA, MR via `varley2001severe`, PH) with their tasks, second-order belief resting on PH alone, no aphasic counter-case found among verified sources, and the left temporo-parietal patients (`samson2004left`, `apperly2004frontal`) not counted because their aphasia status was not checked; "two single cases" for belief attribution corrected to three in the thesis, §8.2, Table 13.2, the corrections paragraph, Table 13.3 and Summary.
- T03 (check), §7 status and §8.5: already match note 15's S12 (the dual-task result does not test a shared code; one exploratory lesion correlation and the unretested music and action primes bear on it; regional overlap is a shared locus; "parsimonious" is the gap note's reading of an inference); no change.
- Open questions: an independent, larger stimulation study added.
- Digest: thesis, the language-and-thought claims, the deduction evidence row, the deduction challenge, the verdict row and the open questions aligned.

- Sync stage (T11, proposed by the group that re-read Kabdebon and Dehaene-Lambertz 2019), §10 status, Table 13.3 (Association row) and Summary: "three unreplicated single studies" replaced by three single studies "not independently replicated", with the note that one, the EEG study, replicated its canonical-order effect within the study (experiment 2, 34 infants analysed for the visual label; `kabdebon2019symbolic` record, pass p92); the reversed-order result rests on experiment 3 alone, as §10 already says. Digest: the thesis and the operations-over-variables verdict row changed the same way.

### Adversarial check, round 3 (2026-12-07)

Independent check of the round-3 fix to group A (items T01 to T04; LLM-assisted).

- T03, §8.5: "is the gap note's parsimonious reading" misattributed the phrase; note 15 (KQ7) calls the domain-general reading its own inference, not parsimonious. Now "is an inference, which the gap note marks as its own, not a result". The round-3 log line above, which recorded §8.5 as already matching, is superseded on this point.
- T01, §8.2 *Correction*: "no line of evidence has been independently replicated" was too broad (non-engagement is reported by two laboratories, though contested); now "neither line that tests necessity has been independently replicated", and the imaging there "reports" non-engagement and is said to bear on engagement, not necessity.
- T01, §8 thesis and Summary: "imaging that shows non-engagement and is contested" now "reports non-engagement".
- T02, §8 corrections paragraph: "no line has been independently replicated" now "no necessity result", since the cross-laboratory convergence the sentence grants is real.
- Digest: the deduction challenge's "no line independently replicated" now "neither necessity line independently replicated".

### Editorial pass (2026-12-08)

- E06, §1.2: "relevance has no agreed formal definition" is now marked as the chapter's own assessment, not a claim of a cited source, and joined to the note's finding that no complexity result was found for a model of revision that builds in a relevance relation.
- E01, §11: Sutter et al.'s result now gives the key assumption (a network that solves the task), its existence-proof status and the disjoint-names result in the same terms as Chapters 00 and 12 and the report, and adds Geiger, Harding and Icard's reply [@geiger2025causalb].
- E06 and E01, digest: key claim 1 marks the relevance claim as the chapter's assessment; the interpretability-methods challenge adds the alignment result and the reply.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group A (E01, E06; LLM-assisted), against the sutter2025nonlinear record, arXiv 2507.08802 v2 (Theorem 1, App. F, Sec. 7, App. I.2.3) and note 18 (finding 34, inference (a), Gaps).

- §11: the sentence on Sutter et al. now also reports that non-linear maps aligned randomly initialised networks that could not perform the task, so that the disjoint-names result (trained network aligned, random one not) no longer stands alone and the challenge is not understated.
- §1.2, Challenges and responses: "no complexity result exists for a model of revision that builds in a relevance relation" now "no complexity result was found", matching the Gaps of note 18 and the corrected first conclusion of §1.2 (a search result, not a proof of absence).
- Digest, interpretability methods: "unconstrained non-linear alignment maps any network" now "can map", marked as an existence proof, with the random-network alignment added before the disjoint-names result; the restriction of admissible maps to those that predict on unobserved inputs is now attributed to Geiger, Harding and Icard rather than stated as settled.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

Independent adversarial check of the relation section, 2026-12-08 (LLM-assisted).

- Item 1: separated the cases; the several-circuits finding instantiates Derivation 9, while the lesion and intervention cases (behaviour under edits) fall under Derivation 2.
- Item 2: quoted §11's out-of-distribution finding exactly and replaced "within-distribution failures fall outside it" with what those failures bear on (population, retention condition).
- Item 3: (G) also needs Build, so "(G) could hold" became "(New) could hold"; replaced "CFS takes no side" with "the baseline never uses expressive power"; tied Rey's objection to Build.
- Item 5: the no-unknown-to-verdict result is from audit lanes L6 and L7, not L6 alone; added "unless P = NP"; marked the treewidth bound and budget defects with L3-04 and L7-03.
- Item 6: stated that `CandidateAccountIR` carries no provenance, so Account verdicts ignore how π was produced; kept L7-01.
- Item 7: shortened; named the test file and L8-04.
- Tension 1: added §11's held-out-names qualification of the alignment result, rephrased Attack A by quotation, and marked it as the strongest constraint.
- Tension 3: the kernel checks fidelity on a supplied contract, not relevance; named `QuestionIR.contract_pairs` and marked the MCP server pending (M5).
- Removed "Checked, not tensions" to keep the section under 1,000 words; genuine tensions are listed, and ℓ versus Marr is stated in the opening.
- Replaced "Spec", "Research" and "Audit" shorthands with full `semantics/` paths; labelled CFS-S01 to CFS-S12 as candidates in the opening.
- Editorial alignment (2026-12-08): the editorial pass (item E01) restated Sutter et al.'s result in §11 (assumptions including a network that solves the task, an existence proof, random networks aligned, an alignment found for the trained and not a random network with disjoint names) and added Geiger, Harding and Icard's reply; Tension 1 now states the result in those terms instead of "any network to any algorithm", and the first follow-up names their predictive restriction (`geiger2025causalb`, now cited in §11) as one candidate bound on π. E06 (§1.2, relevance) does not touch Tension 3, which draws on the unchanged frame-problem sentence. For length: "Part IV, Transports" paraphrased more briefly, item 7 points to item 1, the audit follow-up points to item 5's findings (LLM-assisted).

### Claim check against notes and sources, chapters 12 and 13 (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `scheepers2011structural`: lead L18, corrected: the reverse direction of priming was attributed to the arithmetic-to-relative-clause papers; it belongs to scheepers2014bidirectional (equations and adjective-noun-noun compounds), now cited for it.
