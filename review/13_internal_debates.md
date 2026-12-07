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
@fodor2005reply] [Marr:C/A]. Evolutionary psychology supplied the
adaptationist argument [@tooby1992psychological]. Sperber extended modularity to central
thought and argued that flexibility emerges from competition among modules for resources
[@sperber1994modularity; @sperber2005modularity]; Barrett proposed an "enzymatic"
architecture of devices drawing on a common pool, and with Kurzban argued that critics
attack properties modularists never required [@barrett2005enzymatic;
@barrett2006modularity]; Carruthers made NL sentences the medium that integrates module
outputs, which Machery argued does not explain content flexibility, and Carruthers replied [@carruthers2006architecture;
@machery2008massive; @carruthers2008fodor] [Marr:A].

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
problem", a problem of inductive relevance [@fodor1987modules]. The logical version is widely regarded as
solved, the epistemological one is not, and there is no complexity proof of the frame
problem as such [@shanahan2016frame] [Marr:C]. There are proofs for the well-defined
problems a global belief-fixation process must solve (Table 13.1). A problem is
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
unless P = NP or the polynomial hierarchy collapses. "Isotropy" is not, because relevance
has no agreed formal definition [Marr:C]. Second, the results bind every architecture. By
the *invariance thesis* (widely accepted, though a thesis rather than a theorem),
complexity classes hold up to a polynomial factor across reasonable machine models,
networks included, and polynomial parallelism cannot make an exponential cost polynomial
[@frixione2001tractable; @vanrooij2003tractable] [Marr:C]. Haselager and van Rappard argue
that the frame problem arises for network models too [@haselager1998connectionism]
[Marr:A]. Samuels argues that tractability gives no reason to prefer massive modularity,
and Rich and colleagues prove that massive modularity only relocates intractability to the
evolutionary level, since finding a tractable modular architecture is itself intractable
[@samuels2005complexity; @rich2020how] [Marr:C]. A related theorem limits acquisition by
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
relevance itself; no complexity result exists for a model of revision that builds in a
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
trait [@gopnik1990feature; @gopnik1991familial], and Ullman and Gopnik read affected members'
failure to overregularise as a rule deficit compensated by memory [@ullman1999inflectional]
[Marr:A]. Vargha-Khadem and colleagues found that the phenotype
"transcends impaired generation of syntactical rules", including a striking articulatory
impairment and intellectual and orofacial praxic deficits, so the family "provides no
support for the existence of 'grammar genes'" [@varghakhadem1995praxic]; affected members
have "remarkably similar profiles" to adult aphasics, though the aphasics did better on
several tests, and the authors suggest a common impairment in sequencing movement or
procedural learning, or alternatively an articulation deficit separate from a general
developmental delay [@watkins2002behavioural] [Marr:A]; they also show abnormalities in motor and
speech regions including the caudate [@varghakhadem2005foxp2] [Marr:I]. The causal mutation
is in FOXP2 [@lai2001forkhead], an entry point into speech and language pathways rather than
a gene for grammar [@marcus2003foxp2] [Marr:I].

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
specialisation (innate module or modularisation) open. The decisive test is causal: does disrupting a
putative domain-general medium abolish cross-domain combination while sparing single-domain
inference?

## 3. Recursion and the faculty of language

**Thesis.** The faculty-of-language exchange is a dispute among nativists about how many
generative components are uniquely human and linguistic. On the "capacity" reading of
recursion the Pirahã data cannot decide it, and the recent-selection premise of the genetic
critique has collapsed without strengthening the recursion-only hypothesis.

Hauser, Chomsky and Fitch (HCF) hypothesised that FLN "only includes recursion" and is the
only uniquely human component of language [@hauser2002faculty] [Marr:C]. Pinker and
Jackendoff replied that much uniquely human grammar is not recursive (phonology, morphology,
case, agreement, words), that a gene selected in the human lineage and other evidence tell
against the hypothesis, and that language is "a complex adaptation for communication which
evolved piecemeal" [@pinker2005faculty]; Fitch, Hauser and Chomsky answered that the critics
blur FLN and FLB, and Jackendoff and Pinker replied [@fitch2005evolution;
@jackendoff2005nature] [Marr:C]. Behind the exchange lie two architectures: Minimalism's
single engine, Merge, feeding the interfaces [@chomsky1995minimalist] (Chapter 02), and Jackendoff's
*Parallel Architecture*, with phonology, syntax and semantics as separate generative
components linked by interface rules, plus Culicover and Jackendoff's *Simpler Syntax*
[@jackendoff2002foundations; @culicover2005simpler; @jackendoff2011human] [Marr:C/A].
Hierarchical computation outside language (§8.5) and a proposed Universal Generative Faculty
shared by language, mathematics and music sit uneasily with FLN being *language*-specific,
though not with its being human-specific [@tettamanti2009syntax; @hauser2017universal]
[Marr:A/I].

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
[Marr:C/I]. The gap note shows that the premise of recent selection has gone, while
selection on the human lineage before the split from Neanderthals is neither established nor
excluded. Neanderthals carry both derived
changes, placing them before the common ancestor of some 300,000 to 400,000 years ago
[@krause2007derived] (questioned by @coop2008timing); a regulatory change remains a candidate
for a later sweep [@maricic2013recent]; and a reanalysis of hundreds of genomes found no
evidence of recent selection, the original signal "appears to have been due to sample
composition" [@atkinson2018evidence; @fisher2019human] [Marr:I]; humanised mice show altered
striatal circuits [@enard2009humanized; @fisher2017evolution] [Marr:I]. The argument's first
premise (the KE phenotype affects non-recursive grammar) survives, but the phenotype is
centred on orofacial sequencing, which HCF placed in FLB; so the genetic argument no longer
discriminates between the hypotheses. Its inferential chain was long: gene [Marr:I] to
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
objects, not from FOXP2, which they place on the externalisation side, so the collapse of the
FOXP2 sweep (§3) neither supports nor dates single-step Merge. Hauser and colleagues find "a
poverty of evidence" on ancestral computation [@hauser2014mystery] [Marr:C].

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

The objections form three families [Marr:C]. *Circularity*: Rey argues that bootstrapping
selects only among already expressible hypotheses, doubts that evidence about children can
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
rejecting the assumption that acquisition must be explicable by content
[@shea2011acquiring; @shea2011new]; Carey replies that new primitives can be learned by easy
and hard routes [@carey2014learning; @carey2015theories] [Marr:A]. A model that composes a
preselected set of primitive operations was claimed to make bootstrapping well founded (its
inference framing is out of scope); Rips and colleagues reply that its learned concept is not
discontinuous with its primitives, so it "accords better with" Fodor, and that its partial
knowledge fits infinitely many non-standard meanings [@piantadosi2012bootstrapping;
@rips2013statistical] [Marr:C/A]. Two further routes to number compete: composition of
core-system outputs by NL semantics [@spelke2017core] and a LoT shared by geometry and
arithmetic [@dehaene2025origins] [Marr:C/A].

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
(Chapter 07), their interpretation is not. What would decide it is a formal specification of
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
perception–working-memory border). Decisive tests: whether the ANS supports exact substitution or division into ratios where
approximate and exact answers diverge; whether object-file features are lost independently in
perception as well as in working memory.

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
[@sablemeyer2021sensitivity] [Marr:A]. The comparative gap note qualifies it: baboons show "a
small contribution of the LoT representations" at slow presentation, and humans, unlike
baboons, used self-pacing to look longer at complex shapes [@sablemeyer2026comparing];
macaques and baboons carry reliable "symbolic" feature weights, comparable to preschoolers
in one task version and correlated (0.71) with a rotation-invariant visual model, and the
authors conclude that "what appears to be symbolic representation may largely emerge from
rotation-invariant encoding" [@li2026continuity]; and on two shape tasks large-data vision networks predict human
performance better than the symbolic model, though they fall short on geometric drawings
[@pajot2026neural] [Marr:A]. A crow result [@schmidbauer2025crows] is contested by a
re-analysis favouring a perceptual model (preprint) [@sablemeyer2025response]. Because the
CNN diagnostic is itself under strain, the strongest support for the format claim comes from
tests less exposed to it: a regularity effect appears in congenitally blind adults exploring
shapes by touch, where a symbolic model outpredicts a visual CNN [@adriano2025sensitivity],
and baboons trained on perpendicularity and parallelism still show no regularity effect
(preprint) [@dighierobrecht2026testing] [Marr:A]. Neither is decisive: the first still
rests on a model comparison, and the second is not yet peer reviewed.

*One syntax or many?* The research note observed that "many LoTs" is ambiguous between many
vocabularies over one shared syntax and genuinely different syntaxes. Bracketing in arithmetic
primes relative-clause attachment and the reverse, across languages
[@scheepers2011structural; @scheepers2019hierarchical; @pozniak2018cross]; music and action
structure prime across domains while flat sequences do not [@vandecavey2016domain]; and visual
recursion is acquired as well under heavy verbal interference [@martins2015representing]
[Marr:A]. This favours a shared structure-building code, at least for bracketing, and so the
"shared syntax" reading; but most priming studies vary attachment side rather than depth, and
most replications share an author.

**Status and open problem.** An open programme: the format claim is supported by MDL fits and
the tactile result, and uniqueness survives as a difference of degree, spontaneity and use of
time. Decisive tests: transfer of a recursive primitive across domains at the level of
description length, and cross-decoding of abstract structure between domains.

## 8. The relation between natural language and thought

**Thesis.** On present evidence, mature thought is not run in NL: its inferential operations
in arithmetic, deduction, belief attribution, spatial conjunction and visual recursion survive
the loss or blocking of language, though relational reasoning shows lesion counter-evidence
(§8.1). But some concepts are built with a public symbol system, sometimes only in childhood.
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

The landmark result for (c), that verbal but not rhythmic shadowing blocked adults' conjunction
of geometric and featural cues [@hermervazquez1999sources], held with incidental but not
explicit instructions, was matched by spatial shadowing, and vanished in a larger room
[@ratliff2008language; @hupbach2007spatial]; people with severe aphasia integrated the cues
like controls even under verbal load, and shadowing prose and non-words had similar effects
[@bek2010language; @bek2013dual] [Marr:A]. The proponents' response has been to recast (c)
as a developmental claim (§8.4) [@spelke2017core]; no direct reply to the room-size failures
was located. Belief attribution follows the same pattern: verbal
shadowing disrupted false-belief reasoning in 81 adults [@newton2007thinking], but a non-verbal
task matched for working-memory load impaired it equally in two experiments of 72 adults each,
though the authors add that linguistic resources may still contribute [@dungan2012matched],
and a fully non-verbal paradigm showed no belief-specific effect
[@forgeotdarc2011belief] [Marr:A]. A weak form of (c) survives: lexical codes serve as optional
memory and selection aids, in exact matching of large sets [@frank2012verbal],
single-dimension categorisation [@lupyan2009extracommunicative; @lupyan2013linking] and colour
discrimination [@winawer2007russian], whose lateralised variant failed to replicate
[@witzel2011lateralized] [Marr:A]. This is Jackendoff's in-camp position: overt language
"cannot be the vehicle that the mind uses for reasoning", but inner speech gives attention a
"handle" on abstract thought [@jackendoff1996language] [Marr:C/A]. The lesion counter-evidence
remains: aphasic patients are disproportionately impaired on relational items of Raven's
matrices and on card sorting [@baldo2005problem; @baldo2010relational; @baldo2015impaired]
[Marr:A/I]; the reply is that fluid-intelligence loss tracks MD rather than language damage
[@woolgar2018fluid] and that inner speech may maintain task goals. The overlap is unresolved.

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
to their non-habitual frame [@haun2011plasticity] [Marr:A]. Language and culture are
confounded throughout.

### 8.2 Deduction without language: the contested imaging record

The debates note recorded deduction's independence from the language network as
replicated: connective-based inferences recruit frontal "core" regions distinct from the
language regions used by matched linguistic inferences, with shared frontoparietal support
areas [@monti2007functional; @monti2009boundaries]; the core regions track deductive load, and inhibiting left BA 44 impaired linguistic reasoning but not
deduction [@coetzee2018core; @coetzee2022dissociating]; algebra dissociates from NL syntax
[@monti2012thought]; and the language network is not engaged during logical reasoning, which
people with severe aphasia perform normally [@kean2026evidence] [Marr:I]. The gap note adds
the omitted literature. Content-laden syllogisms recruit left temporal
cortex [@goel2000dissociation; @goel2003explaining] within a "fractionated" reasoning system
[@goel2007anatomy]; generating conclusions recruits left BA 44 [@reverberi2007neural;
@reverberi2010conditional]; and a meta-analysis of 28 studies (382 participants) places left
inferior frontal gyrus in the deductive network and finds Monti's core regions not
consistently active [@prado2010recomposing; @prado2011brain; @wang2020deductive] [Marr:I].
Monti and Osherson reply that language only encodes verbal premises, that opposing baselines
do not remove reading, that the frontal site is deep operculum linked to rehearsal, and that
left prefrontal patients with intact language fail deduction; they concede that *generating*
conclusions may draw on comprehension while effortful *evaluation* does not [@monti2012logic;
@reverberi2009cortical] [Marr:A/I]. Individual localisers, which show language-selective and
MD regions interleaved in Broca's area, and the weakness of reverse inference where
selectivity is low, favour the reply for the inferential core [@fedorenko2012language;
@poldrack2006cognitive] [Marr:I].

The step from network non-overlap [Marr:I] to "the LoT is not natural language" [Marr:A]
needs four premises: NL representations would be computed in the localised language network
(*locus*; reasonable for lexical-syntactic form–meaning mapping, not established for an
abstract syntax shared by NL and thought, §8.5); absence of activation means absence of use (*null*), which lesion tests strengthen;
group activations are language-selective (*selectivity*), which localiser data undercut; and
different networks imply different formats (*format individuation*). The last is the weakest:
a format is individuated by the operations defined over it, not by location. The
dissociations therefore license a *necessity* claim, that the inferential core of adult
deduction, arithmetic and belief attribution does not require the perisylvian network, not a
claim that the LoT lacks NL-like constituent structure.

*Correction.* The note's "replicated" holds for the inferential core, in Monti's paradigm
and in aphasia, not for deduction as a whole: language regions serve verbal encoding,
content-laden reasoning and conclusion generation, and the core does not need them (an
inference from both literatures, not a result any single study has shown) [Marr:A/I].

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
it. For false belief the pattern is crossed [Marr:A]. In single-case studies, adults with
severe agrammatic aphasia kept first-order false belief [@varley2000evidence] and, in one
patient, a non-verbal second-order task, a result its authors say does not rule out a role
for mental-state semantics [@apperly2006intact]. By contrast, four adult homesigners passed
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

Agrammatic patients solve bracketed arithmetic, though with Arabic notation intact, so they
show independence from grammar rather than from every symbol code [@varley2005agrammatic]
[Marr:A/I]. Posterior temporal lesions slow recursive-rule extraction in vision, with visual
and linguistic embedding accuracies correlated [@martins2019recursive] [Marr:I], on the
authors' reading of a slower accumulation rate as less efficient rule extraction [Marr:A].
Cross-domain priming (§7) indicates a shared structure-building code [Marr:A]; for recursion
the lesion data agree, placing a shared resource in posterior temporal cortex, a syntax hub,
but advanced mathematics avoids the language network [@amalric2019distinct] [Marr:I]. The
parsimonious reading is a hierarchical code that language uses but does not own (gap-note
inference). If that
code is Merge, (a) and (b) converge on a language-independent recursive LoT, and their
dispute turns on whether "language" names the generative procedure or the perisylvian
network; if language-specific syntax is a separate specialisation, (b) holds. The evidence
does not yet decide.

Table 13.2. Positions on language and thought, reconciled

| Position | Adult processing ("run in") | Development ("built by") | Reconciled status |
|---|---|---|---|
| (a) I-language as instrument of thought | Depends on whether the generative procedure is the language network | Undecided | Not refuted; converges with (b) if the shared code is Merge |
| (b) LoT prior to NL | Strong for necessity across arithmetic, deduction, belief, spatial conjunction, visual recursion | Partial: some concepts need a symbol system | Supported for adult processing; incomplete developmentally |
| (c) NL as online medium | Weak: shadowing effects fail under matched or varied conditions | — | Strong form unsupported; lexical codes as optional tools supported |
| (c-dev) NL builds representations | — | Strong for false belief, with a sensitive period; exact number built by any count list | Supported for specific concepts; constructor often a public notation |

*Corrections.* The research note held that "the adult dissociation evidence is robust and
has moved most of the camp toward (b)". "Robust" holds only with qualifications: the
dissociations replicate across methods and laboratories for arithmetic, deduction and belief
in acquired aphasia, but lesion series are small, all patients had pre-morbid language, the
deduction imaging is contested, and relational reasoning shows lesion counter-evidence. "Most
of the camp" has no source: Fodor, Pinker and Gallistel held (b) before this evidence, Chomsky
keeps (a) [@chomsky2017language; @watumull2024language], Spelke's later work still frames core
knowledge as input to composition [@spelke2024precis], and no survey of the camp exists.

**Status and open problem.** (b) for the vehicle of adult thought plus (c-dev) for particular
concepts best fits the evidence. The decisive missing experiment gives late-L1 and homesigning
adults the deduction, bracketed-arithmetic and second-order false-belief tasks on which aphasic
adults succeed, and tests whether aphasia impairs generating conclusions while sparing their
evaluation.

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
stimulation, with interneurons blocked, learned an adaptively timed response without patterned
input, so the timing memory is cell-intrinsic [@johansson2014memory]; the interval is
triggered by one volley and read twice per trial [@gallistel2022quantitative] [Marr:I].
Gallistel argues that a quantity code is easier to formulate if the engram is intracellular
and molecular, sketching a number code he finds easier to imagine in polynucleotides
[@gallistel2017coding; @gallistel2018finding; @gallistel2021physical] [Marr:I]. On the other
side, mouse *engram cells* (cells active during learning whose reactivation retrieves the
memory) under protein-synthesis-inhibitor amnesia lacked synaptic
strengthening yet supported optogenetically restored retrieval, which correlated with retained
engram-specific connectivity; Ryan and colleagues propose that this connectivity "may be
crucial" for storage while strengthened synapses contribute to natural retrieval
[@ryan2015engram; @josselyn2020memory] [Marr:I]. Both camps cite this result: circuit
theorists for storage in connectivity, Gallistel for storage outside synaptic strength
[@langille2020locating; @trettenbrein2016demise]. A review co-written by Gallistel and Ryan
treats connectivity and intracellular storage as possibly complementary
[@queenan2017research], and Colaço and Najenson find a real sense in which the two models are
rivals and an equally real sense in which they can be integrated [@colaco2023memory]
[Marr:I]. Within the symbolic tradition, assembly and
population-code theorists realise symbols in circuits [@papadimitriou2020brain;
@kazanina2023neural] [Marr:A/I] (Chapter 08).

The gap notes separate the levels. Hippocampal "barcodes" in a food-caching bird, unique
sparse patterns for each cache reactivated at retrieval, are read in the gap note as
content-independent indexing at the algorithmic level, silent on where the record is stored
[@chettih2024barcoding] [Marr:A/I]; and a transformer trained to
dereference variables uses its residual stream as an addressable memory, a circuit realisation
in an artificial substrate [@wu2025transformers] [Marr:A/I]. Addressability is thus an
algorithmic property that circuit codes can have; the claim that values are written in
molecules is implementational and stands or falls separately.

**Status and open problem.** Unresolved. The Purkinje work is closest to Gallistel's standard,
but no molecular code for a learned quantity has been shown, and the engram programme has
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

Gallistel rejects association altogether, recasting conditioning as computation of rates and
intervals [@gallistel2000time; @gallistel2013neuroscience] [Marr:C/I]. Pinker and Prince's
analysis of a pattern-associator past-tense model, the target, found failures that a rule plus
a memorised lexicon avoids, and Words and Rules keeps a rule ("add -ed to a Verb") with an
associative memory for irregulars [@pinker1988language; @pinker1999words; @pinker2002past]
[Marr:A]. The regular suffix applies as a default in 21 circumstances where memory access
fails, and German *-t* and *-s* behave as defaults despite applying to a minority of words, so
default status does not depend on type frequency [@marcus1995german] [Marr:A]. Marcus endorses
hybrids of algebraic rules and learned statistics [@marcus2001algebraic] [Marr:A].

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
exceptions a rule tolerates [@yang2016price] [Marr:A]. No specific dual-route reply to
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
variables [@marcus1999rule], but the looking-time effect is not currently robust. A meta-analysis of 63 experiments had found a small-to-medium overall effect
(g = 0.25) not attributable to publication bias, with learning most likely from meaningful
stimuli [@rabagliati2019profile]; but a close, preregistered four-lab replication with the
original stimuli found no effect [@geambasu2023robustness], and a 30-lab registered-report
conceptual replication found strong evidence for the null, with no effect in 30 of 31 samples
[@visser2026manybabies] [Marr:A]; no reply by Marcus or his co-authors was located. The
remaining infant evidence is neural. Newborns detect identity relations in
speech [@gervain2008neonate], which alone does not separate a rule over variables from a
perceptual identity detector; and in EEG, 5-month-olds who heard ABA or AAB triplets paired
with arbitrary pictures expected the matching picture for new words and in reversed order,
which the authors read as a bidirectional mapping over abstract variables "beyond conditioned
associations" [@kabdebon2019symbolic] [Marr:A/I]. That result awaits independent replication
(Chapter 05).

**Status and open problem.** The research note judged that "the strongest current challenges
... come from inside the rule camp, not from associationism". As stated, this is not supported
(gap note). Reconciled status: unresolved; the dissociation evidence is contested on
phonological grounds with partial replies; the associative component and the procedural
mapping are contested from inside the rule camp; and the infant evidence for algebraic rules is
weaker than when the hybrid view was formulated. A preregistered multi-site study of unselected
nonfluent patients with shared matched items would settle the first dispute.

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
products violate role–filler independence [@hummel2011getting; @martin2020tensors]; a
preprint reanalysis of fMRI role data, not addressed to these critiques, finds role bindings
"non-orthogonal, and therefore spatially overlapping", as a tensor-derived model predicts,
while calling the evidence on role selectivity equivocal [@lalisse2021distributed]
[Marr:A/I].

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
whether they implement or approximate symbolic systems [@griffiths2026whither]; Pavlick argues
that negative conclusions about language models' symbolic structure are premature
[@pavlick2023symbols] [Marr:A].

*Emergent circuits.* In 13 open language models an ABA-versus-ABB task is solved by heads that
map tokens to abstract variables, heads that induce over them and heads that retrieve the bound
token, though the variables carry some token-specific information [@yang2025emergent]
[Marr:A/I]. The authors give both readings: at odds with innate symbol processors, yet
vindicating the claim that symbol processing of some form is necessary, since the network built
its own; others read emergent relational reasoning as showing that symbolic mechanisms need not
be built in [@geiger2023relational; @lepori2023break]. Entity–attribute "binding IDs" form a
continuous subspace [@feng2024language], which raises §6's question of format versus vehicle in
a new substrate. The methods have limits (Chapter 12) [Marr:A/I]: subspace interventions can
create "interpretability illusions", disputed by the method's authors in a preprint reply
[@makelov2024subspace; @wu2024reply]; unconstrained non-linear alignment can map any network to
any algorithm under stated assumptions, although with held-out names an alignment was found
for the trained network and not for a random one [@sutter2025nonlinear]; several circuits and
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
| Globality (§1) | Central cognition resists computation (Fodor); computational central system (Ludwig, Schneider, Samuels); massive modularity (Pinker, Sperber, Carruthers) | Fodor 2000 / Pinker 2005 | Tractable flexible belief fixation (C) | Size of tractability parameters; a formal relevance relation | Globality formalised and binds every architecture; isotropy open (*refined*) |
| Modularity tested (§2) | Massive modularity; Library Model (Samuels); modularisation (Karmiloff-Smith) | Cosmides 1989 / Sperber et al. 1995; Vargha-Khadem et al. 1995 | Number and origin of specialised systems (A/I) | Disrupting a general medium abolishes cross-domain combination | Mixed architecture; grammar-module dissociations weakened; encapsulation graded; social-contract effect replicated, module contested (*corrected*) |
| FLN (§3) | Recursion only, Minimalism (Hauser, Chomsky, Fitch); Parallel Architecture (Pinker, Jackendoff, Culicover) | *Cognition* 2005; *Language* 2009 (Pirahã) | What is uniquely human and linguistic (C) | Non-recursive human- and language-specific computation | Unresolved, partly definitional; FOXP2 recent-selection premise removed (*refined*) |
| Evolution (§4) | Gradual (Pinker, Bloom, Jackendoff; Martins, Boeckx); single-step Merge (Berwick, Chomsky) | 2019 exchange | Saltation or series (C vs I) | Operation weaker than set formation; nested-only systems | Unresolved; arguments at different levels |
| Concepts (§5) | Nativism (Fodor, Rey; Leslie, Gelman, Gallistel); bootstrapping (Carey, Beck); rationalist learning (Margolis, Laurence) | Rips et al. 2006 / Margolis and Laurence 2008; Rey 2014 / Carey 2014 | Can learning raise expressive power? (C) | Formal account under an agreed definition | Unresolved; turns on a definition of expressive power not yet shared; base widened beyond number (*refined*) |
| Formats (§6) | Magnitudes as real-valued symbols (Gallistel, Gelman); analog ANS (Carey, Beck); rational ANS (Clarke, Beck); pluralism (Quilty-Dunn, Green); iconic perception (Block) | *BBS* 2021; Block 2023 | How many formats; borders (A) | ANS exact substitution; feature loss in perception | Pluralism widely accepted; three discreteness notions (*refined*) |
| One LoT or many (§7) | One Mentalese (Fodor); many LoTs (Dehaene, Mandelbaum, Camp) | 2022 programme papers | Shared syntax (A); uniqueness (C) | Cross-domain transfer; cross-decoding | Format claim supported; uniqueness graded (*corrected*) |
| Language and thought (§8) | (a) Chomsky, Berwick, Watumull; (b) Fodor, Pinker, Gallistel; (c) Carruthers, Spelke | Fedorenko et al. 2024 / Watumull 2024; Monti and Osherson 2012 / Prado et al. 2011 | Vehicle of adult thought; constructor of concepts (A) | Late-L1 adults on aphasia-tested tasks | (b) for adult vehicle plus (c-dev); "robust" qualified; "most of the camp" unsupported; deduction "replicated" only for the inferential core (*corrected*) |
| Deduction format (§8.3) | Mental logic (Rips, Braine); mental models (Johnson-Laird, Khemlani) | 2012 meta-analysis | Format of deduction (A) | Behavioural signatures separating schemas from models | Unresolved; not decidable by localisation (*added*) |
| Memory (§9) | Molecular (Gallistel, King); engram connectivity (Tonegawa, Josselyn, Ryan) | Langille and Gallistel 2020 | Addressability (A); substrate (I) | Write test for a learned interval | Unresolved; addressability separated from substrate (*refined*) |
| Association (§10) | None (Gallistel); dual route (Pinker, Ullman); hybrid (Marcus); multiple or minor rules (Albright, Hayes, Yang); grammar plus stored stem lists (Embick, Marantz) | Bird et al. 2003 / Ullman et al. 2005; Albright and Hayes 2003 | Where association sits (A); mapping (I) | Multi-site matched-item aphasia study | Three challenges distinguished; infant rule evidence not robust (*corrected*) |
| Implementation (§11) | Implementation only (Fodor, Pylyshyn, McLaughlin); integrated levels (Smolensky); built-in hybrid (Marcus); emergence (Pavlick, Geiger) | Fodor and McLaughlin 1990; Lake and Baroni 2023 / Goodale and Mascarenhas 2026 | Level theory or rival architecture (A/I) | Causal tokening under constrained alignment | Unresolved; peer-reviewed classical reply exists (*corrected*) |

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
  abduction, coherence and belief revision that bind every architecture; the open question is
  the size of tractability parameters, and isotropy remains unformalised.
- [Marr:A] The empirical tests support a mixed architecture: developmental dissociations no
  longer show a grammar module, parser encapsulation fails for selection among structures and
  is open for structure generation, and the social-contract effect is replicated while the
  module is contested.
- [Marr:C/I] The faculty-of-language and Merge-evolution debates concern the number and
  history of generative components; the FOXP2 recent-sweep premise [Marr:I] has collapsed
  without supporting single-step Merge, and the evolution exchange sets a computational-level
  against an implementational-level argument.
- [Marr:C] Nativism versus bootstrapping turns on a definition of expressive power not yet
  shared; until it is, developmental data, now extended beyond number, cannot settle it.
- [Marr:A] Pluralism about formats is widely accepted; separating variable, value and vehicle
  discreteness localises the remaining disputes, and the "many LoTs" format claim survives
  while its claim of categorical human uniqueness must be graded.
- [Marr:A/I] On present evidence, mature thought does not require the perisylvian language
  network (relational reasoning is the main counter-case), some concepts are built with a
  public symbol system, and effects of a particular language are mostly online; network
  non-overlap licenses only a necessity claim, which cannot decide mental logic versus mental
  models.
- [Marr:A/I] Addressable memory is an algorithmic property that circuit codes can realise; a
  molecular store for learned values is a separate, open implementational claim.
- [Marr:A/I] The dual route faces three distinct challenges and the infant looking-time
  evidence for algebraic rules failed two multi-lab replications; meta-learned systematicity
  has a peer-reviewed classical reply; emergent circuits admit vindicating and deflationary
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
  density (§5)?
- Does the ANS support exact substitution or division into ratios where approximate and exact
  answers diverge, and are object-file features lost independently in perception (§6)?
- Does a recursive primitive learned in geometry transfer to tone sequences in description
  length, and does cross-domain priming of embedding depth replicate in an independent
  laboratory (§7)?
- Do late-L1 and homesigning adults match aphasic adults on propositional deduction,
  bracketed arithmetic and non-verbal second-order false belief, and does severe aphasia
  impair generating deductive conclusions but not evaluating them (§8)?
- Where the number of mental models a sentential problem requires and the number of schema
  applications its derivation requires diverge, which predicts errors and latencies, also in
  severe aphasia (§8.3)?
- Do agrammatic patients with spared posterior temporal cortex succeed on visual recursion,
  and do patients with posterior temporal lesions fail on bracketed arithmetic (§8.5)?
- Does altering a specific intracellular state shift a Purkinje cell's learned interval
  predictably, independently of synaptic connectivity (§9)?
- In a preregistered multi-site study of unselected nonfluent patients, does a regular-past
  deficit survive phonological matching and extend to regular plural and third-person *-s*
  (§10)?
- Does an independent laboratory replicate the EEG evidence that 5-month-olds map abstract
  syllable structures bidirectionally onto arbitrary labels (§10)?
- In networks that generalise systematically, does ablating a role or filler subspace, located
  with constrained alignment and role-swapping controls, selectively abolish generalisation to
  novel role–filler combinations (§11)?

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
