---
title: "Biolinguistics: Merge, hierarchy and the neurobiology of syntax"
chapter: "02"
status: reviewed
date: 2026-12-07
sources: ["02", "10", "18", "07", "08", "20", "15"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Biolinguistics: Merge, hierarchy and the neurobiology of syntax

The biolinguistic programme treats the human language faculty as a component of the
mind–brain, to be studied like any other biological system. Its central hypothesis is that
the faculty contains a generative procedure that builds an unbounded set of hierarchically
structured expressions from a finite lexicon, and that these expressions serve thought
before, and independently of, their externalisation in sound or sign. In the terms of
Chapter 00, it attributes to humans a symbol system that is discrete, operates over
variables, binds fillers to structural positions and is hierarchically compositional. This
chapter weighs the evidence for the hypothesis at each of Marr's levels [@marr1982vision].

The chapter's thesis is that the evidence is strongly graded by level. At the
computational level, the claim that grammatical rules are stated over hierarchical
structure, never over linear strings, is the programme's best-supported claim. Its
strongest current form concerns the learner rather than the input, although language
models that acquire some hierarchical constraints from adult-directed text, or a majority
(not consistent) hierarchical preference from child-directed speech in deeper networks,
contest it. At the algorithmic level, comprehension builds hierarchical constituents
incrementally: where hierarchical and sequential models are fitted to the same neural
data, the hierarchical ones generally win. At the implementational level, the field agrees
on a left fronto-temporal network but not on which node builds structure, and the
most-cited signature, frequency tagging, faces confounds that are only partly resolved.
Two claims carry less weight than their prominence suggests. The developmental
dissociations once offered for a grammar module have mostly not survived re-analysis. And
the thesis that language is primarily an instrument of thought faces a dissociation
between the language network and reasoning that is consistent in imaging that localises
language regions in individual participants, although in patients it rests on small case
series; the best reply to it concedes that the generative capacity is not exclusively
linguistic.

Sections 1 and 2 set out the object of inquiry and Merge; Section 3 covers structure
dependence, Section 4 the broad and narrow faculty of language (debated in Chapter 13),
Section 5 language and thought, Sections 6 and 7 the neurobiology and the linking problem,
Section 8 impossible languages in human learners (extended to language models in Chapter
10), Section 9 the dissociation evidence, and Section 10 a synthesis by level. Comparative
evidence is in Chapter 06, the composition of core systems in Chapter 07 and neural binding
in Chapter 08.

## 1. The object of inquiry: I-language, competence and discrete infinity

**Thesis.** Biolinguistics defines its object at Marr's computational level, and four
distinctions it draws decide which evidence can bear on that object.

Chomsky argued that finite-state (Markov) models cannot generate English and that
phrase-structure and transformational grammars are required. This put hierarchical rather
than string-based description at the centre of the theory [@chomsky1956three;
@chomsky1957syntactic] [Marr:C]. *Aspects* separated competence, the knowledge of an
idealised speaker-hearer, from performance, the use of that knowledge in real time
[@chomsky1965aspects]. *Knowledge of Language* recast the object of study as an
I-language, an internal, individual and intensional generative procedure, as opposed to an
E-language, a set of utterances considered apart from any mind [@chomsky1986knowledge]
[Marr:C]. Because an I-language is specified as a procedure, it is sometimes read as an
algorithm. It is not one in Marr's sense. It has no temporal properties and says nothing
about the order in which a hearer builds structure, so any neural test of it must pass
through a theory of parsing or production (Section 7).

The explanandum is *discrete infinity*: finite means yield an unbounded set of discretely
distinct, hierarchically structured expressions. "Recursion", in the sense of Hauser,
Chomsky and Fitch (Section 4), is a recursively defined computable function in the sense of
Gödel and Turing. It is not the presence of centre-embedding in a language's attested
outputs [@watumull2014recursion] [Marr:C]. Huybregts argues that infinite generation is the
null hypothesis for any generative procedure. In his view, scenarios in which language
evolved step by step from a finite proto-language confuse performance with competence, weak
with strong generation, and cardinal with ordinal numbers: "infinite generation cannot be
reached with a stepwise approach" [@huybregts2019infinite] [Marr:C]. Table 1 lists the
four distinctions.

Table 1. Four distinctions that govern what counts as evidence.

| Distinction | Terms | Consequence for evidence |
|-------------|-------|--------------------------|
| Competence vs performance | Knowledge vs its use under resource limits | A processing failure is not by itself evidence against the grammar |
| I-language vs E-language | Internal generative procedure vs a set of utterances | Corpora and string statistics bear on E-language; acquisition, judgements of possibility and neural recruitment bear on I-language |
| Weak vs strong generation | Strings generated vs structures assigned | Matching the strings does not show that the same structures are assigned |
| Recursion vs embedding | Recursive procedure vs nested clauses in outputs | A corpus without embedding does not show the absence of a recursive procedure |

The distinctions protect the theory from refutation by data about performance or corpora.
They also raise the bar for confirming it: a neural or behavioural signature confirms a
competence theory only through a linking hypothesis about how competence is put to use.

*Open problem.* There is no agreed procedure that classifies a failure as a performance
error or a competence error independently of the theory under test. Chapter 10 shows that
the same problem arises in evaluating language models.

## 2. Merge: the minimal recursive operation

**Thesis.** Merge is the most economical statement yet of hierarchical compositionality:
hierarchy, discrete infinity and displacement all follow from applying set formation to its
own outputs. It is a computational-level hypothesis that is still being revised, and it
fixes no algorithm or mechanism.

The Minimalist Program reduced phrase-structure building to Merge [@chomsky1995minimalist].
Merge is a dyadic operation that "just forms the set containing X and Y", leaving both
unchanged [@everaert2015structures] [Marr:C]. External Merge combines distinct objects, as
in {read, that book}. Internal Merge re-merges a term of an object, as in {which book, John
read which book}. Internal Merge is the source of displacement, and only the structurally
most prominent copy is pronounced. Merge's outputs map to the conceptual–intentional
interface, with an ancillary mapping to the sensory–motor interface.

Three properties follow from the definition alone [Marr:C]. First, a set can be an input to
Merge, so repetition builds nested sets of unbounded depth, which gives hierarchy and
discrete infinity. Second, sets are unordered, so linear order is not part of the syntactic
object and is imposed only at externalisation. Third, Merge applies to any two objects
whatever their content, so the same object can occupy different positions, and Internal
Merge leaves copies of one object in several positions at once; this gives role–filler
independence. Merge is therefore an operation over variables that yields hierarchical
compositionality by construction (Chapter 00).

The surrounding theory continues to develop. The Strong Minimalist Thesis treats language
as an optimal solution to interface conditions. In the "three factors" framework,
properties that genetic endowment and experience do not explain are to be explained by
general principles such as computational efficiency; the aim is to eliminate "some of the
technology postulated as specific to language" [@chomsky2005three]. Labels, which fix the
category of a built set, are not part of Merge but are assigned afterwards by minimal
search. A set {H, XP} is labelled by the head H, whereas a set {XP, YP} needs movement or a
shared feature, and Chomsky derives movement and EPP-type phenomena (the requirement that a
clause have a subject) from this [@chomsky2013problems]. Later work treats Merge as the
sole structure-building operation, and Chomsky restates it over a workspace, the set of
items already generated, which "determines the current state of the derivation" (p. 16).
Merge maps one workspace to the next, "Merge(X1, … , Xn, WS) = WS′", with n = 2 (p. 20).
Under Minimal Yield, Merge "should construct the fewest possible new items that are
accessible to further operations" (p. 19). The motive is that organic systems "face
conditions of resource restriction that are not relevant for normal recursion" (p. 17)
[@chomsky2021minimalism] [Marr:C]. Chomsky and colleagues' later Cambridge Element, closed
to this review, is quoted by a published review as holding that merged items leave the
workspace because the "computational system seeks to minimize resources" (p. 28)
[@chomsky2023merge; @vangelderen2024review]. Chomsky offers Minimal Yield as "a plausible
candidate for dependence of basic language design on properties of the brain" (p. 19)
[@chomsky2021minimalism]; that link [Marr:C/I] rests on argument, not neural data.
Formalisations make the theory testable. They include Stabler's Minimalist Grammars
[@stabler1997derivational]; Collins and Stabler's treatment of Merge, workspaces and
Transfer (the hand-over of built structure to the interfaces) under the No-Tampering
Condition, which forbids altering the inputs [@collins2016formalization]; and an algebraic
model of Merge that its authors argue is formally coherent [@marcolli2025mathematical]
[Marr:C].

*Challenges and responses.* Usage-based accounts, the target here, hold that sequential
structure has "considerable explanatory power" in language use [@frank2012hierarchical]
and that recursion "emerges gradually by piggybacking on domain-general sequence learning
abilities" [@christiansen2015language] [Marr:A]. The symbolic camp's three replies move
this dispute about processing and learning to the computational level: whatever the
algorithm, it must compute a mapping stated over hierarchy. Structure dependence,
negative-polarity licensing and constrained ambiguity cannot be stated over strings, and
"approximating observational phenomena is very different from formulating an explanatory
account" [@everaert2015structures] [Marr:C]. Infinite generation cannot be reached
stepwise [@huybregts2019infinite]. And recursion is a property of the procedure that
"cannot be learned even in principle" [@watumull2014recursion]. Section 6 adds the
empirical reply. Within the programme, whether labelling belongs to Merge remains open
[@chomsky2013problems; @collins2016formalization]. The workspace formulation builds a
resource restriction into Merge, but the Element's reviewer finds the choice among search
operations arbitrary in places, the dependence of Form Copy on Theta Theory unclear, and
Merge's status as a first-factor (genetic) principle "less clear than before"
[@vangelderen2024review] [Marr:C].

*Open problem.* Only linguistic argument distinguishes External from Internal Merge. No
neural experiment has yet separated them with memory load controlled.

## 3. Structure dependence and the poverty of the stimulus

**Thesis.** That rules refer to hierarchical structure and never to linear position is the
programme's best-supported computational-level claim. The poverty-of-the-stimulus (POS)
argument says that the constraint is not learned. It has been challenged on two premises:
that the decisive evidence is absent from children's input (the data premise), and that a
learner without a hierarchical bias would fail (the learner premise). The data premise
remains disputed. The learner premise has grown stronger for most learners and
constructions tested at child scale, but is contested at its edges.

English yes/no questions front the main-clause auxiliary ("Is the man who is tall __
happy?"), never the linearly first one ("\*Is the man who tall is happy?"). Children learn
this although sentences that distinguish the two rules are rare in their input. Chomsky
gives the example in many works from *Aspects* onward [@chomsky1965aspects;
@chomsky1986knowledge], as Pullum and Scholz catalogue [@pullum2002empirical], and he states
the general argument in the *Rules and Representations* précis [@chomsky1980rules]
[Marr:C]. Negative-polarity *anybody* likewise needs a c-commanding licenser, not a
preceding one (a node c-commands its sister and everything its sister contains). "The book
I bought did not appeal to anybody" is well formed, but "\*The book I did not buy appealed
to anybody" is not, hence "linear order should not enter into the syntactic–semantic
computation" [@everaert2015structures] [Marr:C].

Table 2. Paradigms bearing on structure dependence.

| Study | Population | Result | Marr | Status |
|-------|------------|--------|------|--------|
| Crain & Nakayama 1987, elicited questions | 30 children, 3–5 years | No structure-independent rule | C | contested (Ambridge et al. 2008) |
| Lidz et al. 2003, preferential looking and corpus | Infants of 16–18 months (22 analysed) | Anaphoric *one* read as a constituent | C | contested (Regier & Gahl 2004; Pearl & Lidz 2009) |
| Culbertson & Adger 2014, artificial language | Adults | Structural similarity preferred to surface order | C/A | single study |
| McCoy et al. 2020, sequence-to-sequence networks | 9 sequential models plus tree-structured models | Across architectures, only tree-structured models hierarchical on both tasks | C (to A) | single study |
| Yedetore et al. 2023, child-directed speech | LSTMs, Transformers trained on 8.5 million words of CHILDES | Linear-rule generalisation, convergent with McCoy et al. | C (to A) | single study |
| Mueller & Linzen 2023, child-directed pretraining | T5-style encoder–decoder Transformers of varying depth, pretrained on 5 million words of CHILDES, then fine-tuned on ambiguous examples | Question formation: a majority hierarchical preference (0.73 in the best, eight-layer model; 0.49 with two layers), which web text reached "well over 50%" only at 100 million words; passivisation near ceiling for every corpus; depth matters more than width | C (to A) | single study |
| Wilcox, Futrell & Levy 2024, filler–gap dependencies and islands | Language models trained on adult-directed text, the smallest on 90 million tokens | Filler–gap contingency, unboundedness and islands acquired, with some failures | C (to A) | contested (Lan et al. 2024) |
| Lan, Chemla & Katzir 2024, parasitic gaps and across-the-board movement | Networks on child-sized corpora | Wh-movement not approximated, contesting Wilcox et al. 2024 | C (to A) | single study |

*Evidence from learners.* Crain and Nakayama elicited questions from thirty children aged
three to five, who "unerringly hypothesize structure-dependent rules" that are insensitive
to the semantic properties of noun phrases [@crain1987structure] [Marr:C]. Infants of 16
to 18 months (22 analysed) who heard "Look! A yellow bottle." and then "Do you see another
one?" looked longer at the familiar yellow bottle than at a blue one, so they read *one* as a
noun-bar constituent (a noun with its modifiers, here *yellow bottle*) rather than a bare
noun. In parental speech, about 95% of 792 anaphoric uses of *one* were uninformative and
0.2% unambiguously indicated noun-bar, which suggested that the input could not teach this
(pp. B68–B71) [@lidz2003infants]. In an
artificial-language study, adults saw noun-phrase patterns consistent with two grammars,
one preserving English order and one preserving English structure. They "overwhelmingly
favor[ed] structural similarity over preservation of superficial order"
[@culbertson2014language] [Marr:C/A]. The linking inference is that a learning bias, an
algorithmic-level fact, reveals a constraint on attainable grammars, a computational-level
fact.

*The data premise.* Pullum and Scholz argued that the putatively absent evidence does
occur in corpora [@pullum2002empirical]. Legate and Yang compared its frequency with the
evidence that children use to set other parameters. They found the evidence present but far
too rare to suffice, so the argument "stand[s] unchallenged" [@legate2002empirical]
[Marr:C].

*The learner premise.* Reali and Christiansen's bigram model, the associationist target,
preferred the correct complex question [@reali2005uncovering]. Kam and colleagues showed
that its success was "highly circumscribed": it failed on related English and Dutch
constructions and rested on accidental bigram cues [@kam2008bigrams] [Marr:A]. Berwick,
Pietroski, Yankama and Chomsky argue that three rebuttals of the POS argument fail
[@berwick2011poverty] [Marr:C]. A substitutability learner overgenerates even on strings.
The bigram successes rest on cues such as *who is*. And an ideal-learner model that selects
a hierarchical grammar from child-directed speech [@perfors2011learnability] shows at most
that constituency can be inferred. Berwick and colleagues argue that this is orthogonal to
whether rules are structure-dependent, and that the step from inferring constituency to
structure-dependent rules assumes a contingent, presumably language-specific constraint on
"reasonable" grammars. That model's probabilistic inference framing is
outside this review's scope (charter §4.1). What matters here is its premise that
hierarchical grammars are already in the hypothesis space. None of these models, Berwick
and colleagues add, addresses which sound–meaning pairings a grammar generates. For
anaphoric *one*, Regier and Gahl proposed learning from missing evidence
[@regier2004learning], and Pearl and Lidz answered that success requires domain-specific
restrictions on which data the learner uses [@pearl2009domaingeneral] [Marr:A].

The main developmental challenge is that children occasionally make structure-dependence
errors. Their auxiliary-doubling errors track surface co-occurrence, which Ambridge, Rowland
and Pine take as evidence against an innate constraint [@ambridge2008structure;
@ambridge2014child] [Marr:A]. But children do not systematically produce the canonical
structure-independent error, so the dispute concerns the constraint's source, not its
existence. Within the generative programme, Yang and colleagues argue that children use
Merge-built structures from the earliest stages, while their developmental trajectories
depend on the quantity of input [@yang2017growth] [Marr:C/A]. This account combines a
computational-level constraint with a learning algorithm that is sensitive to frequency.

*Computational tests.* One study trained nine sequential sequence-to-sequence
architectures, and tree-structured ones, on data that were ambiguous between a linear and
a hierarchical rule. Most sequential architectures generalised question formation
linearly. Two preferred the hierarchical rule: a GRU with location-based attention and a
simple recurrent network with content-based attention. Only the tree-structured models
chose the hierarchical rule on both question formation and tense reinflection
[@mccoy2020syntax] [Marr:C]. LSTMs and Transformers trained on child-directed speech
generalised "in a way more consistent with an incorrect linear rule" [@yedetore2023poor]
[Marr:C]. The authors conclude that the results "suggest that human-like generalization
from text alone requires stronger biases than the general sequence-processing biases of
standard neural network architectures" [@yedetore2023poor]. That conclusion, like McCoy
and colleagues' contrast between tree-structured and sequential models, is algorithmic and
rests on a linking inference: the rule a learner adopts on data ambiguous between a linear
and a hierarchical analysis reveals its inductive bias, so, by elimination over the
architectures Yedetore and colleagues tested, the general sequence-processing biases of
LSTMs and Transformers did not suffice to yield the hierarchical rule from this input
[Marr:C/A]; no representation was examined. Their 8.5 million words of child-directed
speech lie, by the authors' estimate, "near the lower end" of the 10 to 33 million words
American children receive by age three [@yedetore2023poor]. In deeper encoder–decoder
Transformers, however, pretraining on child-directed speech induced a partial hierarchical
bias. Mueller and Linzen pretrained T5-style models on 5 million words of English
child-directed speech from CHILDES, which they call "a developmentally plausible amount of
data" and which is below Yedetore and colleagues' figure, and then fine-tuned them on
examples consistent with both a linear and a hierarchical rule. On question formation the
best (eight-layer) model moved the main auxiliary in 0.73 of generalisation items and a
two-layer model in 0.49; depth mattered more than width, and the preference is a majority,
not a consistent, one. Simple Wikipedia and web text needed 100 million words, and
Wikipedia 1 billion, to reach "well over 50%". On passivisation, models pretrained on
every corpus were at or near ceiling from 10 million words, so that task shows little
advantage for child-directed data. Only English, two transformations and T5-like models
were tested, and the pretraining checkpoint was the one at which the syntactic tasks
performed best [@mueller2023plant] [Marr:C]. By the same linking inference, the rule a
pretrained model adopts on ambiguous fine-tuning data reveals the inductive bias that
pretraining induced [Marr:C/A]; no representation was examined. Crain and Nakayama's
children, by contrast, "unerringly" hypothesised structure-dependent rules
[@crain1987structure], and both model set-ups include task training that children do not
receive. On this chapter's inference a 0.73 majority falls short of that near-categorical
profile, and the two child-scale studies, from overlapping authors, point in opposite
directions [@yedetore2023poor; @mueller2023plant] [Marr:C]. No symbolic-camp reply
specific to this study was found, so it remains a partial exception. Lan, Chemla and
Katzir argue that networks trained on child-sized corpora "do not succeed in acquiring or
even adequately approximating wh-movement" in parasitic gaps, where "an otherwise
impossible gap inside an island is made possible by a separate gap elsewhere", and in
across-the-board extraction, where a gap inside one conjunct becomes good "where there is
a gap in the other conjunct as well" (glosses from the authors' manuscript). Enriched data
helped one model, which the authors take as tentative support for the POS argument, a
conclusion about the learner that rests on the same linking inference [@lan2024large]
[Marr:C/A]. This answered Wilcox, Futrell and Levy, who reported that language models
acquire filler–gap dependencies (between a displaced phrase and the position where it is
interpreted) together with their unboundedness and island constraints (structures that
block such dependencies), and who took this as evidence against the POS argument "for this
particular structure" [@wilcox2024using]. Their models saw adult-directed text; the
smallest, trained on 90 million tokens of Wikipedia, had about an eight-year-old's input
by the authors' estimate and did about as well as far larger models, though the authors
also report acquisition failures in some cases (checked against the authors' 2021
manuscript, not the journal version). No published reply by Wilcox and colleagues to Lan
and colleagues was found, so the filler–gap case remains contested. Chapter 10 treats
these studies as tests of models. Here they estimate what a learner without built-in
hierarchy extracts from realistic input.

*The challenge from language models.* Mahowald and colleagues state the challenge in its
strongest form: language models "have already overturned claims about the fundamental
impossibility of acquiring certain linguistic knowledge—including hierarchical structure
and abstract categories—from the statistics of linguistic input alone"
[@mahowald2024dissociating] [Marr:A]. The symbolic camp's reply has two parts. First, the
POS argument as formulated here concerns the input children actually receive, where the
decisive evidence is present but too rare to suffice [@legate2002empirical;
@berwick2011poverty], not acquisition from any input. That reading is this chapter's, and
it covers structure dependence, not the in-principle claim made for recursion
[@watumull2014recursion]. Mahowald and colleagues themselves say that improved models,
"including learning from more realistic kinds and amounts of data", would allow testing
"more general versions" of the argument [@mahowald2024dissociating]. Second, at child
scale most results go the other way for the constructions tested [@yedetore2023poor;
@lan2024large] [Marr:C/A]: the results are behavioural, and they bear on the learner's
biases through the linking inference stated above. The reply does not dispose of the two
partial exceptions above: filler–gap learning from adult-directed text [@wilcox2024using],
and a majority hierarchical preference at child scale in deeper encoder–decoder models
[@mueller2023plant]. The learner premise therefore holds for most learners and
constructions tested at child scale and remains contested at its edges.

The inference has a limit. The failure of most hierarchy-free learners tested so far on
child-like input is evidence, by elimination over those learners, that children's
hypothesis space includes constituent structure [Marr:A]. If the hypotheses are framed
over constituents, the rules a child can attain are stated over structure, which is the
computational-level claim. By Berwick and colleagues' own argument, however, it does
not show that the constraint is specific to language, since hierarchy and structure
dependence are distinct [@berwick2011poverty]. No large multi-site replication of Crain and
Nakayama's design was found.

*Open problem.* Suppose a learner had a child's input and a hierarchical but not
language-specific bias. Would it acquire auxiliary fronting, negative-polarity licensing
and across-the-board constraints together?

## 4. The faculty of language, broad and narrow, and evolution

**Thesis.** The distinction between the broad and narrow faculty of language is a
computational-level research proposal. The evolutionary claims about Merge concern the
origin of a computational object, and the evidence bearing on them is indirect. Chapter 13
(Sections 3 and 4) treats the debate.

Hauser, Chomsky and Fitch separate the faculty of language in the broad sense (FLB) from
the faculty in the narrow sense (FLN). FLB comprises sensory–motor and
conceptual–intentional systems plus computational mechanisms for recursion. FLN is
hypothesised to include "only recursion" and the interface mappings, and to be uniquely
human. Because FLN "may have evolved for reasons other than language", they propose looking
for it in number, navigation and social relations [@hauser2002faculty] [Marr:C]. Pinker and
Jackendoff challenged the recursion-only hypothesis in favour of piecemeal evolution
[@pinker2005faculty]; Fitch, Hauser and Chomsky replied with clarifications
[@fitch2005evolution]. Everett claimed that Pirahã lacks embedding [@everett2005cultural].
Nevins and colleagues found "no evidence ... that Pirahã lacks embedded clauses"
[@nevins2009piraha]. A corpus study found no unambiguous embedding but judged a
regular-language analysis "not the only plausible analysis" [@futrell2016corpus]. On the
definition in Section 1, a language without embedding would not refute the hypothesis in
any case [@watumull2014recursion].

*Why Only Us* draws the evolutionary consequence of Merge's minimality. Berwick and
colleagues attribute the unity of language to a "shared, species-specific computational
ability", "fixed since the origin of language approximately 100 thousand years ago".
Songbirds share vocal learning with humans but lack this ability [@berwick2013evolution]
[Marr:C]. Bolhuis and colleagues hedge their claim: the faculty "is likely to have emerged
quite recently", some 70,000–100,000 years ago, and "does not seem to have undergone
modification since then". They infer the date from the archaeological record of symbolic
objects, not from genetics, and hold that FOXP2 "cannot be regarded as 'the' gene 'for'
language" [@bolhuis2014language]. On this account, so minimal an operation could arise from a
small neural change and then be recruited for externalisation [@berwick2016why;
@chomsky2010simple], with or soon after *Homo sapiens* [@chomsky2017language]. *Why Only
Us* locates the change, "necessarily speculative" (p. 157), in completing a dorsal–ventral
fibre-tract "ring" that carries information from a middle-temporal lexicon "to the areas on
the dorsal side where it is used by Merge" (p. 161). The ring is incomplete in the macaque,
and "The same holds for chimpanzees" (pp. 163–164). The book dates the change to a window
between about 200,000 and 60,000 years ago, "likely before 80,000 years ago", which it
counts as some 5,000–6,000 generations, not "overnight in one generation" (pp. 156–157)
[@berwick2016why] [Marr:I, offered as the implementation of a Marr:C claim]. "One step"
thus means a single small change, not an instantaneous one; Section 6.6 reports a
challenge to the chimpanzee clause. Huybregts reads the restriction of click phonemes to
Khoisan groups as evidence that internal language preceded the population splits and that
externalisation followed them [@huybregts2017phonemic] [Marr:C].

Proponents of the programme acknowledge the evidential gap. Hauser and colleagues write
that animal studies offer "virtually no relevant parallels", that fossils and archaeology
do not reveal computations, that genetics is far from linking genes to linguistic
processes, and that models rest on untested assumptions [@hauser2014mystery] [Marr:C]. The
chain of inference runs from artefacts to symbolic behaviour, from that behaviour to a
symbolic capacity, and from that capacity to a Merge-based I-language, and each link is
indirect.
Section 9 shows that the recent-selection premise of the gradualist rival's genetic
argument is now unsupported, but that this does not support emergence in a single step.

*Open problem.* Testing single-step emergence would need a marker of hierarchical
structure building, archaeological or genetic, that does not also mark externalisation or
symbolic behaviour in general. No such marker is known.

## 5. Language as an instrument of thought

**Thesis.** The claim that language is primarily an instrument of thought, with
externalisation ancillary, rests on an asymmetry argument and on modality independence.
Modality independence is well supported. Identifying the medium of thought with I-language
faces the strongest counter-evidence in this chapter, and the best reply concedes that the
generative capacity is not exclusively linguistic.

Everaert and colleagues argue that structure dependence "only makes sense if solutions that
rely on linear order are not available to the system that computes the mapping to the
conceptual–intentional system". Communicative use "can only be a secondary property,
making externalization (e.g., as speech or sign) an ancillary process"
[@everaert2015structures] [Marr:C]. Their example is "How many mechanics did they ask if
fixed the cars?". The sentence is blocked although it expresses "a perfectly fine thought",
so "communicative efficiency is sacrificed for the sake of internal computational
efficiency", and cases running the other way "seem impossible to find". Chomsky describes each
language as a generative procedure that yields interpreted hierarchical expressions, "a
kind of language of thought". On his account externalisation is ancillary and is where
languages mainly differ, and linear order is a reflex of the sensory–motor system
[@chomsky2017language; @berwick2016why]. Asoulin assembles further arguments for the
same view [@asoulin2016language] [Marr:C].

*Modality independence.* Twenty-three deaf signers with unilateral lesions showed
left-hemisphere dominance for sign, as hearing people do for speech, and their sign
production dissociated from non-linguistic gesture [@hickok1996neurobiology]. Signers
activate left inferior frontal cortex when producing signs [@petitto2000speechlike]. A
meta-analysis of 23 studies with 316 signers found a sign-comprehension hub in Broca's
area that is also engaged by spoken and written language, "a supramodal hub in Broca's area
which computes linguistic information independent of speech"
[@trettenbrein2021functional]. Syntactic complexity in American Sign Language engages left
anterior and posterior superior temporal sulcus (STS) [@matchin2022cortical] [Marr:I].
Learners also create discrete combinatorial structure. The early cohorts of Nicaraguan Sign
Language sequenced event elements "into hierarchically structured expressions according to
principles not observed in gestures accompanying speech" [@senghas2004children]. Al-Sayyid
Bedouin Sign Language developed systematic word order within a generation
[@sandler2005emergence] [Marr:C/A]. Two links lead from these data to the computational
level. One network serves both sign and speech, which suggests a computation defined over
abstract structure rather than over signals [Marr:C/I]. And the hierarchical structure of
an emerging sign language is absent from co-speech gesture in the same manual modality, so
it comes from the learners, not from the modality [Marr:C/A].

*The challenge from dissociation.* Language regions localised in individual participants
show "little or no response" to arithmetic, working memory, cognitive control or music
[@fedorenko2011functional]. Language-selective and domain-general regions lie side by side
within Broca's area [@fedorenko2012language], and comprehending computer code relies
mainly on domain-general regions [@ivanova2020comprehension] [Marr:I]. Patients point the
same way. An agrammatic patient retained causal reasoning and theory of mind
[@varley2000evidence]. Three men with severe agrammatism after large left perisylvian
lesions still solved "problems involving recursiveness and structure-dependent operations
(for example, in generating solutions to bracket equations)" [@varley2005agrammatic].
Logical inference recruits regions outside perisylvian cortex [@monti2009boundaries], and
in professional mathematicians advanced mathematical reflection recruits a network that
spares the language areas [@amalric2016origins]. In the most direct imaging test (29
adults, 17 to 23 per task), individually localised language regions showed no reliable
response to the difficulty of deductive syllogisms or of matrix problems and responded
weakly, though reliably, to rule induction. The lesion arm of the same study is narrower. Two men with severe agrammatic
aphasia and large left inferior frontal and temporal lesions performed like 40 age-matched
controls on rule induction and above age norms on matrix reasoning, but neither was given
a purely deductive task: the syllogism task uses verbal stimuli and was used only in the
imaging study. The authors conclude that "the language of thought is not natural language"
[@kean2026evidence] [Marr:I]. They state that "the aphasia component includes only two
participants" and reply that profound aphasia is rare, that intact cognition in such cases
is "precious and important, even if it comes from a handful of participants", and that
dissociations weigh more than lesion associations because stroke damage "does not respect
functional boundaries" [@kean2026evidence]. The association they discount is reported in a
group: among 107 left-hemisphere stroke patients, those with aphasia were
disproportionately impaired on relational matrix items [@baldo2010relational] [Marr:A/I].
Two selected cases and a group thus disagree about one task family, and purely deductive
reasoning in severe aphasia is untested. Fedorenko and Varley conclude that many aspects
of thought "engage distinct brain regions from, and do not depend on, language"
[@fedorenko2016language]. Only the later review by Fedorenko, Piantadosi and Gibson adds
that language is "primarily a tool for communication" that "reflects, rather than gives
rise to" human cognitive sophistication [@fedorenko2024language]. Mahowald and colleagues'
formal–functional distinction rests on these data, but their "formal competence" includes
statistical regularities and so is not I-language [@mahowald2024dissociating] (Chapter
10). Whether the language network is a natural kind is itself disputed
[@drijvers2025language; @fedorenko2025reply].

*Responses.* Watumull argues that language is not "for" anything but creates thoughts,
"primarily" for communicating with oneself. He also argues that dissociation studies test
performance, not competence, and that function cannot be read off the activity of a
"language network" [@watumull2024language] [Marr:C]. Chomsky's own statement does not
discuss such data; it cites language-area activation for structure-dependent rules as
support [@chomsky2017language]. A further reply is inferred here from the generative
distinctions; no single paper states it. On this reply the thesis concerns the Merge-based
procedure, not the perisylvian network. Recursive calculation that survives agrammatism
[@varley2005agrammatic] then fits a domain-general capacity, such as the Universal
Generative Faculty that Hauser and Watumull propose as "the source of our expressive power
in language, mathematics, morality, and music" [@hauser2017universal]. Neither the full
text nor an abstract of that article was accessible, so nothing beyond this title-level
proposal is attributed to it. The price of this reply is to concede that the capacity is
not exclusively linguistic.

The linking inference needs to be explicit [Marr:A/I]. The dissociations are
implementational: they show which tissue a task engages or needs. The conclusion drawn from
them concerns representational format: reasoning does not use natural-language
representations. The step is valid only if those representations are implemented solely in
the language network. The biolinguistic reply denies exactly that premise, at the cost of
placing the generative procedure partly outside the network that Section 6 localises. The
symbolic camp divides here. A Fodorian language of thought distinct from natural language
[@fodor1975language] can accept the dissociation outright, as Kean and colleagues do.
Chomsky and Berwick instead identify I-language with the instrument of thought. Both reject
the view that language serves only communication (Chapters 07 and 13).

*Open problem.* Does recursive structure in bracket arithmetic or visuo-spatial
hierarchies survive selective lesions of BA44 (Brodmann area 44, the pars opercularis of
Broca's area)? The lesions studied so far were large and perisylvian. And do people with
severe agrammatic aphasia, in more than two cases, solve nonverbal, purely deductive
problems? The two cases tested so far were given rule induction and matrix reasoning, not
such a task.

## 6. The human neurobiology of hierarchical structure

**Thesis.** Independent methods find responses that scale with constituent structure, not
only with word position or transitional statistics. The evidence is strongest at the
algorithmic level, where tree-building parsers predict neural activity better than
sequential models fitted to the same data. At the implementational level the responses
localise to a left fronto-temporal network. The network comprises BA44 and BA45 of the
inferior frontal gyrus (IFG), the posterior superior temporal sulcus and middle temporal
gyrus (pSTS, pMTG), and the anterior temporal lobe (ATL) for meaning. Which node builds
structure is disputed, and frequency tagging faces confounds that are only partly resolved.
Table 3 summarises the paradigms.

Table 3. Neural paradigms for hierarchical structure.

| Paradigm | Key studies | Main result | Main challenge | Marr |
|----------|-------------|-------------|----------------|------|
| Constituent size (fMRI) | Pallier et al. 2011 | Activation rises with constituent size, also for jabberwocky | Anticipation rather than building | I |
| Frequency tagging | Ding et al. 2016; Sheng et al. 2019; Lu et al. 2026; Martorell et al. 2026 (preprint) | Phrase- and sentence-rate responses for a known language, largely structural | Registered null result; prosody; task-defined chunking; lexical modulation | I |
| Intracranial build-up | Nelson et al. 2017; Fedorenko et al. 2016 | Activity builds word by word and drops at phrase closure | No direct replication; structure and lexical probability coded jointly in high gamma (preprint) | A/I |
| Naturalistic model comparison | Brennan et al. 2016; Coopmans et al. 2025; Zacharopoulos et al. 2026 | Hierarchical metrics add predictive power | Linear effects widespread; parser varies | A |
| Minimal phrases (fMRI) | Zaccarella & Friederici 2015; Zaccarella et al. 2017 (two papers) | Ventral-anterior BA44 and pSTS | No syntax-selective region; BA45 in Chinese | I |
| Minimal phrases (intracranial) | Murphy et al. 2022, 2024 | pSTS mosaic; posterior before frontal | One research group | I |

### 6.1 Constituent size

Pallier and colleagues presented twelve-word visual streams built from constituents of
varying size. Activation rose with constituent size in a left-hemisphere network. In the IFG
and posterior temporal cortex the effect survived replacement of content words by
pseudowords (jabberwocky), which suggests abstract frames built from function words and
morphology. The temporal pole, anterior STS and temporo-parietal junction showed the effect
only with real words [@pallier2011cortical] [Marr:I]. Two studies challenge the
interpretation. Matchin and colleagues argue that such IFG and pSTS effects may reflect
top-down anticipation that is "not necessary for building syntactic structure"
[@matchin2017role]. Pattamadilok and colleagues found effects of extracting a tree only at
probe verification, not during online reading [@pattamadilok2016role]. Neither challenge
denies that constituent structure is encoded. Both question whether these regions build it.

### 6.2 Frequency tagging

Ding and colleagues presented monosyllabic words at a fixed rate, so that syllable, phrase
and sentence rates differed (about 4, 2 and 1 Hz). Magnetoencephalography (MEG) and
electrocorticography (ECoG) tracked all three levels.
The higher-level tracking dissociated from acoustics and word predictability and appeared
only for a language the listener knew [@ding2016cortical] [Marr:I]. The result has been
reproduced with EEG [@ding2017characterizing] and with MEG source imaging implicating left
ATL and IFG [@sheng2019cortical]. In stereo-EEG of 20 patients, superior temporal and
inferior frontal sites built phrases and sentences while Heschl's gyrus tracked syllables
[@lu2026intracranial]. Natural sentences yield higher delta-band mutual information
than jabberwocky or word lists [@kaufeld2020linguistic].

Five challenges remain [Marr:I]. First, a word-level vector model, the associationist
target, reproduces the spectra without combining words [@frank2018lexical]. Second, a
registered MEG study in Russian, designed to test that lexical model against the
hierarchical account, found no difference between sentences that differed in structure by
one affix. Its authors describe the result as contradicting the hierarchical account and
consistent with the lexical one, and conclude that the peaks "may stem from non-syntactic
factors" [@kalenkovich2022frequency]. Because it was preregistered, this null result is the most
important negative finding; no published critique of its design is recorded in the notes or
was found among the titles of the 26 works that cite it (OpenAlex, 18 December 2026) [corrected by verifier]. Third, prosody
contributes: prosody aligned with the phrases boosted the peaks, and misaligned prosody
reduced them [@glushko2022overt]. Fourth, phrase-rate entrainment needed two-word phrases
that could actually be built, but it was reduced without repetition of grammatical
category. From this the authors infer that word-level category information is required,
contrary to a purely abstract hierarchical account [@burroughs2021grammatical]. Fifth,
low-frequency responses also track chunks defined by arbitrary task rules
[@jin2020lowfrequency].

Three published results answer the lexical challenge. Reversing words within phrases
preserved lexical regularities but abolished delta-band synchrony in 31 Mandarin speakers
[@lo2022hierarchy]. Pairs of semantically related words produced weaker 1 Hz responses
than sentences, and the authors conclude that tracking reflects multi-word chunks built by
syntactic or task-related rules [@lu2023deltaband]. N-gram statistics do not explain the
tracking either [@ding2017rulebased]. A 2026 MEG preprint, not peer reviewed and read in
abstract, points the same way: crossing Spanish and Basque word orders with words and
pseudowords, it reports that responses "largely synchronize to structural rather than
lexical features", with "certain lexical modulations" [@martorell2026lowfrequency]
[Marr:I]. These answers leave the registered null result, designed against the same
lexical model, unexplained, so the lexical question is answered for their stimuli, not
closed. A published exchange shows that the hierarchical premise is disputed even among
researchers who accept the effect.
Kazanina and Tavano argue that oscillations cannot build structure by chunking, because
phrase durations are irregular and linear chunking misses hierarchy
[@kazanina2023neurala]. Lo and colleagues defended delta-band chunking by questioning the
premise that syntax consists of hierarchical phrase structures [@lo2023linguistic]; Kazanina
and Tavano answered that the construction and dependency grammars invoked are hierarchical
too [@kazanina2023replya]. Ding defended a structure-building account, on which activity
changes "when a new word is added to the structure or the unit closes"
[@ding2023lowfrequency]. These three replies are correspondence, not peer reviewed.

A second 2026 preprint, read in abstract, constrains the opposite, purely structural
reading. Re-analysing an open intracranial (ECoG) dataset, Slaats and Hervais-Adelman
found high-gamma power "sensitive to multi-word estimates of constituency structure and
lexical probability estimates, both in isolation and jointly", with top-down syntactic
information sharing "neural resources with lexical uncertainty" [@slaats2026linguistic]
[Marr:A/I; the link is model comparison of predictors against high gamma at each site]. No
reply was found. The same study finds constituency coded in isolation, in line with the
parser comparisons of Section 6.3 [@nelson2017neurophysiological; @brennan2016abstract].
And a parser may use lexical probability as a cue without the grammar it computes being
probabilistic, since cue weighting belongs to the algorithm and the grammar to the
computational level; that point is this chapter's inference [Marr:C/A].

On balance, a purely lexical account is hard to sustain against the reversal and
paired-word results, and preprint evidence constrains a purely structural reading too. The
task-chunking result cuts both ways: if chunks defined by arbitrary rules yield the same
signature, frequency tagging cannot by itself distinguish syntactic constituency from
domain-general grouping. With the null result and the contribution of prosody, the
paradigm shows that listeners build multi-word units endogenously, not that those units
are hierarchical constituents.

### 6.3 Intracranial dynamics and the comparison of parsers

The strongest evidence comes from fitting hierarchical and sequential models to the same
data. Nelson and colleagues recorded from 12 patients reading in their native English or
French. High-gamma power in superior temporal and inferior frontal sites rose with each word
and "decreased suddenly whenever words could be merged into a phrase". Each word or phrase
added a similar amount of activity, which the authors call "evidence for a merge operation
that applies equally to linguistic objects of arbitrary complexity". Phrase-structure models
beat transition-probability models at most sites except pMTG, and a bottom-up or left-corner
parser fitted best [@nelson2017neurophysiological] [Marr:A/I]. Here node counts from a
parser (the algorithm) are fitted to activity at each site (the implementation). A better
fit selects an algorithm and localises its correlates, but it does not test Merge as such
(Section 7). No direct replication was found, and a preprint re-analysis of an open ECoG
dataset finds constituency and lexical probability coded jointly in high gamma
(Section 6.2).

Other results converge. In ECoG, gamma power rises across a sentence. The rise is smaller
for jabberwocky and word lists and absent for nonword lists, despite the higher memory
demand of lists, which rules out generic load accounts [@fedorenko2016neural].
High-density ECoG of Chinese separates syntactic from semantic patterns in the IFG, with
syntax possibly earlier [@zhu2022distinct] [Marr:I]. EEG decoding shows that the category
of the head verb is reactivated about 600 ms after a verb-phrase boundary, an effect that
conceptual association and predictability do not explain [@zhao2025decoding] [Marr:A/I].
In that study a decoded representation (implementation) reappears where a parser that
builds headed phrases predicts it (algorithm). With naturalistic stimuli the picture is
graded. Hierarchical metrics predicted left temporal fMRI responses beyond Markov metrics,
but linear effects were widespread, including in the IFG [@brennan2016abstract] [Marr:A].
A combined MEG and EEG study found "a large dominance of hierarchical processing"
[@zacharopoulos2026disentangling] [Marr:A].

The parser is not fixed. Parsers that build the same tree differ in when they posit a
node: a top-down parser posits it before its words, a bottom-up parser after all of them,
and a left-corner parser after its first constituent. Top-down node counts fitted MEG
responses to Dutch stories best [@coopmans2025language], and in naturalistic fMRI
comprehension fitted a bottom-up parser and production a top-down one
[@giglio2024diverging] [Marr:A]. One reading is that these are language- or task-specific
algorithms for a single competence grammar, as Marr's framework allows. That is an
interpretation, not a result.

### 6.4 Broca's area and the pars opercularis

The Leipzig programme locates Merge in BA44. In German speakers, two-word phrases
selectively activated ventral-anterior left BA44 relative to word lists, whereas the
adjacent frontal operculum and anterior insula responded equally to both
[@zaccarella2015merge]. Prepositional phrases and sentences engaged BA44 and a smaller pSTS
region [@zaccarella2017building]. A meta-analysis found that, once confounds were removed,
convergence held only in left BA44 and inferior pSTS/STG, regions that tractography links
[@zaccarella2017reviewing] [Marr:I]. Violations of a phrase-structure grammar engaged BA44
in addition to the frontal operculum, which responded to violations of both that grammar
and a local-transition grammar [@friederici2006brain]. BA44 activity rose with
centre-embedding independently of the memory load of dependency distance
[@makuuchi2009segregating]. BA44 tracked structure as meaning was removed, whereas BA45
tracked semantics [@goucha2015language]. Friederici proposes that BA44 and the arcuate
fasciculus "have evolved to subserve the human capacity to process syntax"
[@friederici2017languagea]. Friederici and colleagues describe "a biologically determined
computational cognitive mechanism that yields an unbounded array of hierarchically
structured expressions" [@friederici2017languageb] [Marr:C/I]. Only the correlational
contrasts above link that mechanism to a cortical network.

Two further results bear on what Broca's region computes. Grodzinsky and Santi conclude
that its role in comprehension "is best explained by the syntactic movement account"
[@grodzinsky2008battle] [Marr:A/I]. On this chapter's reading, the region would then
process the filler–gap dependencies that Internal Merge creates, not implement Internal
Merge, which is atemporal (Section 7).
Intracranial probes in Broca's area recorded lexical (about 200 ms), grammatical (about
320 ms) and phonological (about 450 ms) stages during inflection [@sahin2009sequential]
[Marr:A/I]. A distinct grammatical stage
is what a separate computation predicts, but it does not prove that the stage applies a
rule rather than retrieving a stored form.

There are three challenges. In fMRI analysed in individual participants across three
paradigms, "no regions were more strongly engaged by syntactic than lexico-semantic
processing" [@fedorenko2020lack]. Language-selective and domain-general regions lie side
by side within Broca's area [@fedorenko2012language], which makes group-level activations
there ambiguous. And in Chinese, phrases engaged BA45 and pSTG/pMTG, not BA44
[@wu2019universal] [Marr:I]. The responses are also three. Meta-analytic convergence
survives the removal of confounds [@zaccarella2017reviewing]. Wu and colleagues' own causal
modelling found that phrase building modulated the connection from BA44 to pMTG, which they
read as evidence for BA44's primary role. They attribute the BA45 effect to Chinese reliance
on lexico-semantic information within a universal fronto-temporal network
[@wu2019universal]. And ECoG separates syntax from semantics in the IFG
[@zhu2022distinct]. The BA44 hypothesis is contested, not refuted.

### 6.5 Posterior temporal cortex

The rival view places hierarchy in posterior temporal cortex. On this view pMTG houses
"hierarchical lexical-syntactic" structure, and posterior IFG turns it "into
morpho-syntactic sequences, primarily tied to production" [@matchin2020cortical]
[Marr:A/I]; the proposal assigns algorithmic roles to regions on lesion and imaging
evidence. In intracranial recordings, neighbouring pSTS sites a few millimetres apart
responded to lexicality or to phrase structure, but not both. Composition effects appeared
at 210–300 ms, and pars triangularis and the temporal pole encoded the anticipation of
composition [@murphy2022minimal]. Composition and agreement violations raised high gamma
first in pMTG/pSTS (about 300 ms) and then in inferior frontal cortex (about 500 ms)
[@murphy2024multiple] [Marr:I]. In primary progressive aphasia, damage to dorsal tracts
predicted syntactic deficits and damage to ventral tracts did not [@wilson2011syntactic].
In stroke, paragrammatic production was associated with receptive syntactic deficits but
agrammatic production was not, which weakens the classic link between agrammatism and
Broca's area [@matchin2023grammatical] [Marr:I]. Meaning is composed nearby. The ATL and
ventromedial prefrontal regions "appear to compute meaning, not syntactic structure"
[@pylkkanen2019neural]. In left mid-superior temporal cortex, role-specific patterns were
reported for agent and patient (role-neutral noun decoding was at chance), and the authors
propose that these subregions "may function like topographically defined data registers"
[@frankland2015architecture] [Marr:A/I]; here multivoxel codes are read as role variables
(Chapter 08). The paper did not report a test of whether one code generalises across roles,
and a preprint reanalysis, which calls the evidence on role-selectivity "equivocal", argues
that the bindings are distributed and non-orthogonal [@lalisse2021distributed] (preprint).

This review draws two inferences that the authors do not. First, the pSTS mosaic suggests
that some fMRI non-selectivity reflects spatial resolution, which predicts phrase-selective
voxels at higher resolution. Second, assigning linearisation to the IFG fits the thesis
that linear order belongs to externalisation (Section 5).

### 6.6 Development and phylogeny

In newborns the language network is bilateral, and its connectivity within each hemisphere
is immature [@perani2011neural]. An opinion article, read in abstract, proposes that
top-down processes emerge into adolescence "with the increasing functional selectivity and
structural connectivity of the left inferior frontal cortex", and that grammatical
complexity is not fully mastered until at least age seven [@skeide2016ontogeny]. A
cross-sectional study of children aged 3 to 10 and adults ties the dorsal pathway to complex
syntax: accuracy and speed correlated with "the maturational status of the arcuate
fasciculus, that is, the dorsal white matter fiber bundle connecting" Broca's area and
posterior superior temporal gyrus (Broca's area, not specifically BA44)
[@skeide2016brain] [Marr:I]. The human arcuate fasciculus
has expanded temporal projections compared with those of chimpanzees and macaques
[@rilling2008evolution] [Marr:I].

The arcuate fasciculus is the dorsal limb of the fibre ring on which Berwick and Chomsky
place the origin of Merge (Section 4), and their chimpanzee clause is now challenged.
Post-mortem diffusion imaging found a direct, though weaker, arcuate connection into the
middle temporal gyrus in wild and captive chimpanzees [@becker2025long] [Marr:I]. In a
Forum article without new data, the study's first author names Berwick and Chomsky among
those who took absent connectivity as evidence for a human-specific faculty, and argues
that the finding casts "into doubt the idea of a saltatory, human-specific emergence"
[@becker2026arcuate]. That article puts the book's claim in terms of arcuate–middle
temporal connectivity, whereas the book's macaque figure draws the gap between the arcuate
and a superior temporal sulcus fibre, and its chimpanzee clause cites no data of its own
(pp. 163–164) [@berwick2016why]; the challenge is direct but not exactly matched. No reply
by Berwick or Chomsky was found. Their nearest response, that Merge cannot be decomposed
into steps ("no half-Merge") [@berwick2019all], made against Martins and Boeckx's
multistep proposal [@martins2019language], concerns whether a graded substrate implies a
graded operation, not the anatomy [Marr:C/I]. The book's own mechanism, "a small genomic
change in a growth factor for one of the fibers" (p. 164) [@berwick2016why], would fit the
strengthening of a weak pre-existing connection, though not its claim that the chimpanzee
ring is incomplete; that is this chapter's inference. These are correlations between a
substrate and a capacity; Chapter 06 sets them beside comparative behaviour.

### 6.7 Where is structure built?

Table 4. Positions on where hierarchical structure is built.

| Position | Locus | Key evidence | Main difficulty |
|----------|-------|--------------|-----------------|
| BA44 as locus of Merge | Ventral-anterior BA44 with dorsal pathway | Minimal phrases; meta-analysis; embedding vs memory load | No syntax-selective region per individual; BA45 in Chinese |
| Posterior temporal hub | pMTG for hierarchy; IFG for linearisation in production | Lesion-symptom mapping; dorsal tracts | BA44 effects in comprehension |
| Posterior first, frontal second | pSTS/pMTG ~300 ms, then IFG ~500 ms | Intracranial high gamma | One group; minimal phrases only |
| Broca's region for movement | Processing of displacement (filler–gap) dependencies | Comparison of four accounts | Minimal-phrase effects unaddressed |

Sources for Table 4: [@zaccarella2015merge; @zaccarella2017reviewing;
@makuuchi2009segregating; @matchin2020cortical; @matchin2023grammatical;
@murphy2022minimal; @murphy2024multiple; @grodzinsky2008battle].

The field agrees on the network but not on the division of labour within it [Marr:I]. The
dispute does not touch whether hierarchical structure is built, since every position
assumes it is. It does bear on the hypothesis that one evolutionarily recent circuit
implements Merge.

*Open problem.* Is BA44 necessary for building structure, or only for anticipating it?
Focal stimulation or lesion studies would decide, if their comprehension tasks require
structure but do not reward anticipation.

## 7. The linking problem

**Thesis.** By Embick and Poeppel's standard, nearly all the evidence in Section 6 is
correlational, a few studies are integrated, and none is explanatory. Moreover, Merge is
atemporal, so it is not what neural signatures index.

Poeppel and Embick name two obstacles. The *granularity mismatch* problem is that
linguistics and neuroscience carve their domains at different grains. The *ontological
incommensurability* problem is that linguistic primitives, such as features, Merge and
phrases, may not map onto neural primitives, such as neurons, oscillations and columns
[@poeppel2005defining; @poeppel2012maps] [Marr:C/I]. Embick and Poeppel distinguish three
kinds of link [@embick2015towards] [Marr:C/A/I]:

- *correlational* links, where neural computation correlates with the
  computational-representational theory;
- *integrated* links, where neural data decide among such theories;
- *explanatory* links, where neurobiology explains why the theory is as it is.

Results on constituent size, frequency tagging and minimal phrases are correlational.
Coopmans and colleagues tested parsers that "build exactly the same structure but differ in
when syntactic information is added" [@coopmans2025language]. That is an integrated link at
the algorithmic level [Marr:A], but it chooses among parsing strategies, not among theories
of Merge. The other model comparisons of Section 6.3 are integrated in the same limited
sense. No link is yet explanatory.

The "merge" signature of Section 6.3 is a parser's reduce step, not Chomsky's Merge.
Calling both "Merge" confuses levels. The defensible thesis is that comprehension uses an
algorithm that builds hierarchical constituents incrementally, and that the algorithm's
node operations have correlates in left IFG and pSTS/pMTG [Marr:A/I]. Whether those regions
implement Merge, or memory and control for a parser, is open.

There are candidate bridges between the levels [Marr:A/I]:

- Dehaene and colleagues argue that trees "require a specific recursive neural code, as yet
  unidentified by electrophysiology, possibly unique to humans" [@dehaene2015neural].
- Kazanina and Tavano argue that oscillations may serve integration rather than chunking,
  as in the symbolic-connectionist models DORA and VS-BIND, while noting the limits of
  current models [@kazanina2023neurala].
- Martin and Doumas report that a DORA-style model, which binds roles to fillers in time,
  reproduces the cortical tracking of hierarchy [@martin2017mechanism].
- Murphy's ROSE model assigns Representations to single units and ensembles, Operations to
  high gamma, Structures to low-frequency synchronisation and cross-frequency coupling, and
  Encoding to specific low-frequency and phase–amplitude couplings linking pSTS, IFG and
  conceptual hubs [@murphy2024rose].

These are implementational theories of symbolic computation, in scope under the charter
(Chapter 08). None has yet been tested against a rival mechanism that builds the same
structures, which is what an integrated link at the implementational level would require.

*Open problem.* Fitted to the same intracranial recordings, do the oscillatory signatures
of hierarchy favour a model that binds roles to fillers in time over a rival mechanism that
builds the same structures?

## 8. Impossible languages in human brains and minds

**Thesis.** Rules stated over linear order can be learned, sometimes to high accuracy, but
not as natural-language rules are: they are processed more slowly and do not recruit
Broca's area as possible rules do. A word-counting rule defeated a gifted language learner
and his controls alike, though he and one of four controls got an impossible agreement
rule right. The difference thus shows in neural recruitment and processing more than in
accuracy. The neural evidence is
an implementational correlate, and the behavioural evidence bears on the computational and
algorithmic levels. The evidence base is small and partly domain-general, and no human
study of the matched contrast needed for machines was located. It nonetheless fixes the
test that any learner must pass.

An *impossible language*, in Moro's sense, is a logically possible rule system that no
human grammar instantiates and that the language faculty does not acquire. The paradigm
case is a rule stated over linear position or word counts (rigid distances) rather than
over hierarchy (non-rigid positions) [@moro2008boundaries; @moro2016impossible] [Marr:C].

Table 5. Impossible-language studies in human learners.

| Study | Population | Contrast | Result | Status |
|-------|------------|----------|--------|--------|
| Smith, Tsimpli & Ouhalla 1993 | Savant Christopher; 4 linguistics-student controls | Possible, structure-dependent impossible, structure-independent rules | Word-counting rule defeated all; Christopher and one control got a structure-independent agreement rule right; controls, not Christopher at first, learned structure-dependent impossible rules | single study |
| Tettamanti et al. 2002 | 14 adults | Hierarchical vs fixed-position rules | Broca's area selective for hierarchical rules | single study |
| Musso et al. 2003 | German-speaking adults (8 analysed per study) | Real Italian or Japanese rules vs three unreal rules per language (three of six count word positions, two reverse the string, one agrees with the last noun), same lexicon | Unreal rules learned to equally high accuracy but answered more slowly; Broca's activation rose over time only for real rules | single study |
| Tettamanti et al. 2009 | 16 Italian-speaking adults | Rigid vs non-rigid visuo-spatial rules | BA44 for non-rigid rules outside language | single study |
| Srinivas et al. 2025 (proceedings paper) | 120 adults | Hierarchical vs alternating-position grammar, in a language and a shape task | Both learned above chance; hierarchical advantage significant for shapes, not for language | single study |

Tettamanti and colleagues taught 14 adults hierarchical rules and fixed-position rules.
Broca's area was selectively activated by the hierarchical rules, and its activation rose
with proficiency only for them [@tettamanti2002neural] [Marr:I]. Musso and colleagues taught
German speakers "real" rules of Italian or Japanese and "unreal" rules built from the same
lexicon but violating Universal Grammar (UG, the genetically given component of the
language faculty). There were three unreal rules per language, six in all. In Italian
they placed the negation word after the third word, formed questions by reversing the
word string and made the indefinite article agree with the last noun of the phrase; in
Japanese they placed the negation word after the third word, formed questions by
reversing the word string and put the past-tense suffix on the second word counting from
the right (pp. 775–776). Three of the six count word positions (the two negation rules
and the Japanese past tense), two reverse the whole string and one is agreement with the
linearly last noun, so comparisons with count-based impossible languages for language
models hold for half the set. Eight participants were
analysed in each study. Final accuracy was "equally high" for real and unreal rules (97%
against 91.6–94%), but responses were slower for unreal rules (p. 776). "Increase of
activation over time in Broca's area was specific for 'real' language acquisition only,
independent of the kind of language" [@musso2003broca; @marcus2003brocas] [Marr:I]. The
dissociation is therefore one of neural recruitment, not of learnability. When the same
contrast was applied to visuo-spatial sequences, non-rigid rules engaged left BA44 and
rigid rules did not. The authors conclude that "one single 'grammar without words' serves
different higher cognitive functions" [@tettamanti2009syntax] [Marr:I].

Smith, Tsimpli and Ouhalla taught the invented language Epun to Christopher, a polyglot
savant with impaired central cognition, and to four controls [@smith1993learning;
@smith1995mind]. All learners mastered the possible rules. "Structure-independent
operations proved impossible for everyone", among them an emphatic suffix placed on "the
third orthographic word". Structure-dependent but impossible operations "were within the
abilities of the control group but proved beyond Christopher in the initial stages", though
he "made some progress after prolonged exposure". The authors attribute the difference to
central problem solving, which Christopher lacks [Marr:C/A]. A pattern of learning, an
algorithmic-level fact, is here read as a restriction on the faculty's hypothesis space, a
computational-level fact. A common retelling has the controls solving the word-counting
rule as a puzzle. That retelling is wrong: the controls "all admitted to being baffled" by
the rule. The paper itself qualifies the result. Its summary holds clearly only for the
word-counting rule: on an impossible agreement rule that the abstract also classes as
structure-independent, Christopher generalised the pattern correctly and one control "got
the agreement (impossibly) correct", which the authors attribute, for Christopher, to his
sensitivity to morphology. The controls were first-year linguistics undergraduates, and
"controls who were linguistically more naive might have had greater success" with the
word-counting rule. The authors call their predictions "partially confirmed", and so few
controls allow no statistical comparison [@smith1993learning]. These quotations were checked
against a retyped transcription on a university course site, not the publisher's version,
and carry no page numbers.

*Interpretation and strength.* Rules over linear order are either not learned, as with the
word-counting rule, or learned, sometimes to high accuracy, with slower responses and, as
in Musso and colleagues' study, without engaging Broca's area as possible rules do. That fits a
hypothesis space restricted to structure-dependent rules [Marr:C/I], on the linking
assumption that the selective region is the substrate of grammar acquisition.

Two challenges bear on this reading. Futrell and Mahowald, co-authors of Kallini and
colleagues' language-model study (discussed below), cite Musso's subjects as learning the
impossible variant "to a similar level of accuracy and at a similar rate as the real
language" [@futrell2026fight]; the accuracy claim matches the paper, the rate of learning
was not checked here, and reaction times were faster for real rules [@musso2003broca]. And
in a proceedings paper whose peer review was not established, 120 adults in groups of 30
learned either a hierarchical grammar or one whose "constituents" were alternating,
non-adjacent positions, in a language or a shape task. Both grammars were learned above
chance; the hierarchical advantage was significant for shape sequences but not for the
language task (p = 0.21), which the authors call "puzzling" [@srinivas2025pattern]
[Marr:A]. A preprint from the same group reports a comparable hierarchical advantage in
linguistic and non-linguistic tasks and calls the bias domain-general
[@harrigan2026preferential]. The camp's standing reply is that adults learn such patterns
with faculties outside the language system: Smith and colleagues invoke central problem
solving [@smith1993learning], and Hunter grants that, "given a simple enough artificial
grammar-learning experiment, a human may show some success at learning and applying a
count-based rule, perhaps by recruiting other mental faculties to the task" (p. 644)
[@hunter2025kallini]. On that reply the decisive human evidence is the neural and
processing signature, not accuracy.

The visuo-spatial result cuts both ways: BA44 is selective for hierarchy but not for
language, which fits a computation that is domain-general in use yet specific to humans
(Section 4). No response from the Moro circle to this domain-general reading was found.
There is neither a failed nor a direct replication. The samples are small (14
participants in the first study, eight analysed in each of Musso and colleagues'
studies), the behavioural case is one savant with four linguistically trained controls,
and the imaging comes from one research circle. "Unreal" rules may also be harder, or
handled by non-linguistic systems. Smith and colleagues predicted this, so it is
not a confound, but the neural contrast may then index difficulty or general problem
solving rather than the boundary of the faculty.

*The argument about machines.* Moro, Greco and Cappa argue that "the existence of
impossible languages for humans does not have any equivalent for LLM", "making them
unsuitable models of the human language faculty" [@moro2023large]. The strong public form,
that such models "learn humanly possible and humanly impossible languages with equal
facility", comes from a newspaper essay that was not peer reviewed [@chomsky2023noam],
which linked it to recurrent networks that learned agreement equally well in unnatural
structures [@mitchell2020priorless; @bowers2026studies]. A small GPT-2 model was later
reported to struggle "to learn impossible languages when compared to English"
[@kallini2024mission]. Hunter argued that the decisive comparison confounds count-based
versus constituency-based rules with non-adjacent versus adjacent dependencies, leaving
the relevant asymmetry untested [@hunter2025kallini]. Milway, in a manuscript not peer
reviewed, argues that Kallini and colleagues treat impossibility as "a difference in
degree rather than kind", so their results "are inconclusive" [@milway2024modern]
[Marr:C/A]. No reply naming him was found; Kallini and Potts favour gradient notions of
learning [@kallini2026language], and Futrell and Mahowald hold that learning only possible
languages "is not a prerequisite" for a model's biases to be informative
[@futrell2026fight]. Extended to nine languages, the method put only 28 of 54
language–perturbation pairs in the expected direction [@ziv2026biasless]. A
twelve-language study found that GPT-2 small "can largely distinguish" attested from
impossible languages, without perfect separation and with biases "weaker than those found
in human learners" [@yang2025anything] [Marr:A]. The "equal facility" claim is therefore
not true of every impossible language. The human evidence sets the standard at the
computational level, as a claim about the class of attainable grammars [Marr:C]. Hunter's
test of any learner, model or human, is an asymmetry between matched constituency-based
and count-based non-adjacent dependencies, with adjacency and other confounds controlled:
"Rather than any raw measure of successful learning of any single kind of rule, the
critical issue is an asymmetry between count-based and constituency-based rules" (p. 644)
[@hunter2025kallini] [Marr:C/A]. The linking inference is that a computational-level
hypothesis about the class of attainable grammars is tested through an algorithmic-level
contrast in learning between matched rule types. Hunter does not require the asymmetry to
be categorical and specifies no metric. The categorical element in his text belongs to the
hypothesis about the faculty, for which count-based rules are "humanly impossible", and
even that he states comparatively, as a degree of accommodation that "does not hold for
count-based non-adjacent dependencies" (pp. 642, 644) [@hunter2025kallini]. Two further
conditions come from other authors, not from Hunter: measurement across languages
[@ziv2026biasless] and control of complexity and randomness [@bowers2026studies]. The
human contrast, from two small adult studies from one research circle, lies in neural
recruitment [@tettamanti2002neural; @musso2003broca] and, in Musso and colleagues' study,
in response time, with equally high accuracy [@musso2003broca] [Marr:A/I]. To demand a
categorical signature, or one beyond learning curves, is therefore this chapter's own
further condition, inferred from that human evidence and not part of
Hunter's test; it would need a linking hypothesis from neural and processing measures to
the boundary of the faculty. On this reading Hunter's test is compatible with Kallini and
Potts's gradient notion of learning [@kallini2026language]: both sides accept that a
learner may show some success with count-based rules, and they differ on whether the right
asymmetry has been tested and on what it would show about the faculty. No human study
setting a count-defined marker against the same marker at a matched constituency-defined
offset was located; the nearest designs contrast fixed with adjacency-defined positions
[@nowak2017developmental] or contiguous with alternating constituents
[@srinivas2025pattern] [Marr:A]. Chapter 10 (Section 5) assesses the evidence on machines.

*Open problem.* Does the Broca's-area signature replicate with preregistered rules, more
than 40 participants and localisers defined in each participant, in both adults and
children? And is the signature confined to the language network?

## 9. Dissociations and the grammar module

**Thesis.** The developmental evidence once offered for a grammar module was a double
dissociation. Grammar was said to be impaired with intelligence spared in specific language
impairment (SLI) and the KE family, and spared with intelligence impaired in Williams
syndrome. That evidence has not survived in its original form. Four narrower findings
remain: a contested grammatical subgroup of SLI, heritable tense marking that separates
from phonological memory, one savant, and structure-dependent principles that are present
but delayed in Williams syndrome. The last is the strongest; the savant is a single case.
After the 2018 re-analysis, FOXP2 is neutral for Merge. Chapter 13 (Section 2.2) sets
these cases in the wider debate over modularity.

Four methodological points constrain every case below [Marr:A]. Dissociations show
separable components only if the "subtraction" and "transparency" assumptions hold
[@shallice1988neuropsychology]. Double dissociations can arise in networks that have no
modules [@plaut1995double]. Partly overlapping deficits fit modules formed by
"descent-with-modification" [@marcus2006cognitive]. And inferences from developmental
disorders need a "Residual Normality" assumption that is often violated
[@thomas2002developmental].

*The KE family and FOXP2.* Gopnik described a "feature-blind" grammar in a family with an
inherited disorder. Gopnik and Crago argued that abstract morphology was impaired, that
inflected forms were learned as unanalysed items, and that a single dominant gene was
implicated [@gopnik1990feature; @gopnik1991familial]. Affected members produced no
overregularisations or novel regular past forms but did produce novel irregular forms.
Ullman and Gopnik read this as a deficit of rules, compensated by memory
[@ullman1999inflectional] [Marr:A]. But the phenotype "transcends impaired generation of
syntactical rules", including articulatory, intellectual and orofacial praxic deficits,
and "provides no support for the existence of 'grammar genes'", although linguistic
difficulty is prominent [@varghakhadem1995praxic]. Affected members' profiles were
"remarkably similar" to those of stroke patients with aphasia, although the patients
performed better on several tests. The authors propose either a common deficit in
sequencing or procedural learning, or an articulation deficit separate from a general delay
[@watkins2002behavioural] [Marr:A]. Motor-related regions, including the caudate nucleus,
are abnormal [@varghakhadem2005foxp2]. The cause is a point mutation in the forkhead domain
of FOXP2 [@lai2001forkhead]. FOXP2 is specific neither to the brain nor to humans, but it
offers an entry point into the pathways that underlie speech and language
[@marcus2003foxp2] [Marr:I].

Enard and colleagues reported changes in human FOXP2 that "strongly suggest that this gene
has been the target of selection during recent human evolution" [@enard2002molecular].
Pinker and Jackendoff used this against the recursion-only hypothesis, arguing that the
human allele "was a target of natural selection" and that its phenotype affects more than
recursion [@pinker2005faculty]. Fitch, Hauser and Chomsky assigned FOXP2 to FLB
[@fitch2005evolution]. Jackendoff and Pinker replied that selection for language is more
likely than selection for orofacial praxis [@jackendoff2005nature] [Marr:C]. The premise of
recent selection in modern humans then lost its support. Both derived changes were found in
Neanderthals, which suggests that they predate a common ancestor of about 300,000–400,000
years ago [@krause2007derived]; this finding was questioned on grounds of gene flow and
contamination [@coop2008timing]. Atkinson and colleagues then re-analysed hundreds of
genomes from around the world. They found no evidence of recent positive or balancing
selection, and the original signal "appears to have been due to sample composition"
[@atkinson2018evidence] [Marr:I]. A regulatory change derived in modern humans remains a
candidate for a later sweep [@maricic2013recent]. Fisher described this as a revision of the
gene's evolutionary story [@fisher2019human].

The inference was cross-level: facts about a gene, its phenotype and its selection history
were offered as evidence about which computational components evolved [Marr:C/I]. Pinker
and Jackendoff's argument needed both a broad phenotype and recent selection. Recent
selection is now unsupported, the regulatory candidate is untested as a sweep, and ancient
selection on the human lineage is neither established nor excluded. Only the recent-sweep
premise has failed.
The phenotype centres on orofacial sequencing, which Fitch, Hauser and Chomsky had already
placed in FLB. The argument therefore no longer discriminates between the hypotheses. For
single-step Merge, FOXP2 is neutral. A variant shared with Neanderthals cannot mark a change
specific to *Homo sapiens*, but the biolinguistic account places FOXP2 in externalisation
[@berwick2016why] and never dated the faculty by it (Section 4). No gene is linked to
hierarchical structure building as such.

*Williams syndrome.* Bellugi and colleagues reported relative strengths in language and
face processing alongside profound spatial impairment [@bellugi2000neurocognitive].
Clahsen and Almazan reported four children with intact syntax and regular inflection but
error-prone irregular forms [@clahsen1998syntax]. Together these suggested the mirror image
of SLI [Marr:A]. The irregular deficit failed to replicate in 21 participants once verbal
mental age was controlled, although they generalised less to novel strings
[@thomas2001past]. Gender agreement and embedded sentences remain impaired despite high
verbal mental age [@karmiloffsmith1997language]. Syntax, morphology, phonology and
pragmatics are no better than nonverbal ability predicts [@brock2007language]. The
profiles of infants and adults are reversed [@paterson1999cognitive], which supports
"modularisation" from biases that are initially only domain-relevant
[@karmiloffsmith1998development]. People with Williams
syndrome know scope and c-command, entailments and De Morgan's laws, and the relation among
these; they fall slightly below mental-age controls only on that relation, which the
authors attribute to limited processing resources [@musolino2010uncovering]. Reflexive
binding is intact, while pronoun constraints are delayed in younger children and
comprehension of raising is extremely limited [@perovic2007complex] [Marr:C/A]. Task
performance here indicates a grammar that respects c-command, a computational-level fact,
in a population of low general ability; the shortfall on the relation is attributed to an
algorithmic-level limit on resources. It does not show grammar spared relative to
cognition.

*Grammatical SLI.* Van der Lely and colleagues reported a boy with normal auditory and
nonverbal performance and a severe grammatical impairment [@vanderlely1998evidence].
Children with grammatical SLI (G-SLI) lacked the advantage for regular forms that
language-matched controls show [@vanderlely2001past]. Van der Lely argues that at least one
subgroup of SLI is specific to grammar [@vanderlely2005domain] [Marr:A]. ERPs showed a
selective abnormality in grammar-specific responses [@fonteneau2008electrical] [Marr:I]. In
*wh*-questions, 14 G-SLI children showed cross-modal priming at the verb rather than at the
gap. This is consistent with a failure to build filler–gap dependencies, the dependencies
that Internal Merge creates [@marinis2007online] [Marr:A]. Three findings limit the module
reading. In 173 twin pairs, tense marking and phonological memory were each heritable but
showed "minimal phenotypic and etiological overlap", and most SLI is multifactorial
[@bishop2006distinct; @bishop2006what] [Marr:A/I]. This separates two components, but not
grammar from general cognition. The 2017 CATALISE consensus, which
renamed SLI developmental language disorder, dropped the requirement of a gap between
verbal and nonverbal ability [@bishop2017phase]. And Ullman's procedural-deficit
hypothesis holds that SLI is "not specific to language" [@ullman2005specific;
@ullman2020neurocognition] [Marr:A/I]. The subgroup remains contested, and no independent
large replication of its criteria was found.

Christopher (Section 8) supplies the other half of the putative dissociation, but his most
informative result is that the word-counting rule defeated him and his controls alike. The
boundary was less clean for a structure-independent agreement rule, which he and one
control learned [@smith1993learning].

Table 6. Dissociation evidence for a grammar module.

| Case | Original claim | Current evidence | Status |
|------|----------------|------------------|--------|
| KE family | Inherited grammar-specific deficit | Broad phenotype: articulation, praxis, nonverbal deficits | Grammar-specific reading not supported |
| FOXP2 selection | Recent sweep in modern humans | Shared with Neanderthals (questioned); no recent selection (2018); regulatory candidate for a later sweep | Recent-sweep premise unsupported; ancient selection open; neutral for Merge |
| Williams syndrome | Grammar intact, cognition impaired | Irregular deficit not replicated; c-command and reflexive binding present, pronouns delayed, raising very limited | Weak claim survives |
| Grammatical SLI | Grammar-specific subgroup | Case reports, ERP and priming; heterogeneity; procedural account | Contested |
| Christopher | Language learning spared, cognition impaired | Word-counting rule defeats all learners; agreement rule learned by him and one control | Single case |

*Open problem.* Suppose children with G-SLI and individuals with Williams syndrome were
matched on verbal and nonverbal ability and tested on one battery. Would they show a
crossed pattern on structure dependence and c-command? And does any allele affect
hierarchical structure building without affecting articulation or general cognition?

## 10. Synthesis: the evidence by level

Table 7 assembles the verdicts. The strength ratings are this chapter's judgements.

Table 7. Biolinguistic claims by Marr level.

| Claim | Level | Strength | Principal qualification |
|-------|-------|----------|-------------------------|
| Rules are structure-dependent | C | Strong | Data premise disputed; hierarchy vs language-specific constraint unseparated |
| Learners need hierarchy in their representations | A | Strong for most learners and constructions tested at child scale; contested at the edges | Evidence behavioural (C), bearing on A through the linking inference that the rule a learner adopts on ambiguous data reveals its inductive bias; filler–gap and island learning by models trained on adult-directed text (Wilcox et al. 2024); a majority (0.73), not consistent, hierarchical preference on question formation in deeper networks pretrained on 5 million words of child-directed speech (Mueller & Linzen 2023); "overturned" claim from models trained at scale; developmental replications sparse |
| Comprehension builds constituents incrementally | A | Strong where models are compared | Parser varies; linear effects widespread |
| A left fronto-temporal network computes structure | I | Strong for the network, contested for nodes | BA44 vs pMTG; no syntax-selective region per individual |
| Frequency tagging indexes constituency | I | Weak; strong only for endogenous multi-word units | Registered null; prosody; task chunking; structure and lexical probability coded jointly in intracranial high gamma (preprint) |
| Possible/impossible boundary has a neural correlate | I (to C) | Weak to moderate | Two small convergent studies from one circle, unreplicated; unreal rules learned to high accuracy, so the contrast is neural, not one of learnability; BA44 effect also non-linguistic; no matched-offset human study |
| The core system is modality-independent | C/I | Strong | Region-level overlap and lateralisation; no constituent-size test in sign |
| A grammar module dissociates in development | A | Weak | KE broad; Williams grammar not intact; G-SLI contested |
| Language is primarily an instrument of thought | C | Contested | Dissociation from reasoning, consistent in imaging with individually localised language regions; in patients small case series (for logic, two cases given no purely deductive task), against group counter-evidence on relational matrix items; reply concedes domain-generality |
| Merge emerged in one recent step | C | Weak, untestable at present | Evidence indirect; FOXP2 neutral; a direct, weaker arcuate–middle temporal connection in chimpanzees challenges the proposed substrate (no reply) |

The more a claim concerns the form of the computation, the better it is supported. The
more it concerns where the computation runs, when it arose and how specific it is to
language, the weaker the support. The best-supported claims concern properties that
Chapter 00 uses to define symbolic representation: hierarchical compositionality, with
rules stated over structural rather than linear positions. The programme has thus
established a computational-level fact about human cognition more securely than the
biological story told about that fact.

## Summary

- Grammatical rules are stated over hierarchical structure, not linear order. The
  strongest current form of the poverty-of-the-stimulus argument concerns the learner:
  most networks without built-in hierarchy trained at child scale chose a linear rule for
  yes/no questions and failed on parasitic gaps and across-the-board extraction. Models
  that learned filler–gap dependencies and islands from adult text (the smallest on about
  an eight-year-old's input) and deeper Transformers pretrained on 5 million words of
  child-directed speech, which showed a majority (0.73), not a consistent, hierarchical
  preference on question formation, contest it, and the claim that language models have
  "overturned" impossibility claims about acquiring hierarchical structure is answered
  only for the constructions tested at child scale. [Marr:C]; learner evidence [Marr:C],
  bearing on [Marr:A] through the linking inference that the rule a learner adopts on
  ambiguous data reveals its inductive bias.
- Merge, binary set formation applied to its own outputs, yields hierarchy, discrete
  infinity and role–filler independence by construction. It is atemporal and fixes no
  algorithm. Chomsky now restates it over a workspace with a resource restriction built in,
  a formulation whose reviewer finds parts of it unsettled. [Marr:C]
- Comprehension builds hierarchical constituents incrementally. Where hierarchical and
  sequential models are compared on the same neural data, hierarchical models generally
  win, but linear effects are widespread and the parsing strategy varies. [Marr:A]
- Structure building is implemented in a left fronto-temporal network. Whether BA44 or
  posterior temporal cortex builds structure is unresolved, and frequency tagging alone
  cannot separate constituency from rule-based chunking; an intracranial preprint suggests
  that structure and lexical probability are coded jointly. [Marr:I]
- Nearly all neural evidence is correlational in Embick and Poeppel's sense. Neural
  "merge" signatures index parser operations, not Merge. [Marr:A/I]
- The core system is modality-independent: sign and speech share a left-lateralised
  network, and learners of emerging sign languages create hierarchical structure absent
  from co-speech gesture. [Marr:I]; emergence [Marr:C/A]
- FLN/FLB is a research proposal. The emergence of Merge in one recent step is weakly
  supported and untestable at present, because the evidence is archaeological and
  indirect. A direct, weaker arcuate connection to middle temporal cortex reported in
  chimpanzees challenges the book's claim that the tract ring proposed as its substrate is
  incomplete there; no reply was found. [Marr:C]; tract evidence [Marr:I]
- Rules over linear order are learned differently from possible rules: sometimes to equal
  accuracy, but with slower responses and without the Broca's-area increase. A
  word-counting rule defeated a savant and his controls, though he and one of four
  controls got an impossible agreement rule right. The evidence is small, unreplicated and
  partly domain-general, and no matched-offset human study was located, but it fixes the
  test any learner must pass: an asymmetry between matched constituency-based and
  count-based non-adjacent dependencies, which Hunter does not require to be categorical. Neural
  evidence [Marr:I]; behavioural [Marr:C/A]; both bear on [Marr:C]
- The developmental double dissociation for a grammar module has not survived. The KE
  phenotype is broad, Williams-syndrome grammar is not intact, and recent selection on
  FOXP2 is unsupported (ancient selection remains open). What remains is
  structure-dependent knowledge in Williams syndrome and a contested G-SLI subgroup.
  [Marr:A], [Marr:I]
- The thesis that language is primarily an instrument of thought faces a dissociation
  between the language network and reasoning that is consistent in imaging that localises
  language regions in individual participants. In patients it rests on small case series: for logic, two men with severe aphasia who performed like
  controls on rule induction and above age norms on matrix reasoning but were given no
  purely deductive task, against a group in which aphasia went with relational-reasoning
  deficits. The strongest reply separates Merge from that network and so concedes that the
  generative capacity is not exclusively linguistic. [Marr:C]; dissociation [Marr:I]

## Open questions

- Does focal stimulation of, or a lesion in, BA44 impair building minimal phrases in
  comprehension tasks that do not reward anticipation?
- With working-memory load controlled, does a filler–gap dependency produce an intracranial
  signal that a matched paraphrase without displacement does not?
- For word sequences that admit two parses differing only in constituent boundaries,
  resolved by syntax in an incidental task, do phrase-rate responses follow the syntactic
  parse?
- Does the Broca's-area signature for possible versus impossible rules replicate with
  preregistered rule sets, more than 40 participants and localisers defined in each
  participant, in adults and in children? Is it confined to the language network?
- Do human learners of an artificial language show an asymmetry, in accuracy, response
  time or Broca's-area recruitment, between agreement markers at a constituency-defined
  offset and at a matched count-defined offset (the matched comparison Hunter's test
  specifies; he names no measure)? No such human study was located.
- Do deaf native signers show Pallier and colleagues' parametric effect of constituent size
  in BA44 and pSTS?
- Does recursive structure in bracket arithmetic or visuo-spatial hierarchies survive
  selective BA44 lesions?
- Do people with severe agrammatic aphasia, in more than the two cases tested so far, solve
  nonverbal, purely deductive problems (those two were given none), and does their matrix
  reasoning stay above norms where group studies find relational deficits?
- Given a child's input and a hierarchical but not language-specific bias, does a learner
  acquire auxiliary fronting, negative-polarity licensing and across-the-board constraints
  together?
- Trained only on a child's quantity of child-directed speech, do language models that
  acquire filler–gap dependencies and islands from adult text also acquire them, and
  parasitic gaps?
- Does the high-gamma signal of constituency survive when lexical probability is
  controlled in the same populations, in a peer-reviewed replication?
- Matched on verbal and nonverbal ability and tested on one battery, do children with G-SLI
  and individuals with Williams syndrome show a crossed pattern on structure dependence and
  c-command?

## Relation to the semantics and harness (non-evidential)

This section relates the evidence above to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006) and adds no empirical claim or citation key. CFS "does not
prove that any human, machine, institution or lineage belongs to the classes defined"
(Part 0, "What this document does not claim"): evidence can test or constrain uses of
CFS, not confirm or refute a definition. Marr tags describe the evidence, not the CFS
grain ℓ.

### Bearing on the Claude Fable Semantics

1. **Part III, "The respect is the query"; Part XVI, Derivation 2.** Draws on Sections
   6.7 and 7: model comparisons are at most integrated links [@embick2015towards;
   @nelson2017neurophysiological; @coopmans2025language] [Marr:A/I]. *Supplies a test
   case.* Of identification and production, "the first answer is not the second".
   Whether BA44 builds or only anticipates structure has the shape of a production
   question, which correlational evidence leaves open. Derivation 2's remedy for
   underdetermination is "a finer contract"; the focal-stimulation open problem proposes
   one, though Derivation 2 presupposes candidates satisfying (F1), (F2) and (A).
2. **Part XVI, Derivation 9.** Draws on Table 1 (weak versus strong generation) and
   Section 8: unreal rules learned to equal accuracy, answered more slowly, without the
   Broca's-area increase [@musso2003broca; @hunter2025kallini] [Marr:A/I]. *Analogy
   only.* With one input–output projection, "no function of the projection agrees with
   the claim on both"; Table 1 is the close counterpart. Musso fits less exactly: equal
   accuracy is a summary, and response time and recruitment, not an edit, told routes
   apart.
3. **Part X, "Construction".** Draws on Section 3: structure-dependent rules despite rare
   distinguishing input, the dispute concerning "the constraint's source, not its
   existence" [@legate2002empirical; @ambridge2008structure; @yang2017growth;
   @berwick2011poverty] [Marr:C/A]. *Shows an assumption is non-trivial.* Reconstruction
   responds to changes of the source's constraints as the source does, "including at
   changes the demonstration or message did not encode"; rare-input generalisation tests
   only the last part. Filling "a selected or induced format" with a value of its kind is
   "not by itself a nontrivial binding construction". Which applies turns on the
   disputed source.
4. **Part III, "Scope, and a question that can be wrong"; Part XII, "Grades".** Draws on
   Section 1: no agreed procedure classifies a failure as performance or competence
   independently of the theory tested [@chomsky1965aspects; @watumull2014recursion]
   [Marr:C]. *Analogy only*, loose by `semantics/audit/03_repo_crosswalk.md`. Normal
   conditions state a scope when "fixed before any failure"; *Aspects* fixed the
   distinction, not which failures fall under it, and CFS "supplies no rule that
   certifies" a restriction, so it shares the open problem.

### Bearing on the harness

5. **`TupleSort`, `FiniteSetSort` (`src/fable_harness/ir/sorts.py`, M1; spec 02 §2.1,
   candidate CFS-S11); `compute_ir_handle` (`ir/schema_adapters.py`; spec 02 §1.2,
   I-06).** Draws on Section 2: Merge yields unordered sets nested to unbounded depth
   [@everaert2015structures] [Marr:C]. *Test case; constrains scope.* Port values cannot
   nest (tuple fields are scalars; set universes hold at most 64), so a Merge-built
   object is spread over ports or encoded; Part II, "Organizations", admits "paths,
   functions, fields, proofs or histories", so the limit is the harness's. By analogy
   only, the `ExprDAG` node list adds an order: `compute_ir_handle` gives two orderings
   of one expression different handles (checked in code; no Audit 05 finding; registry
   pending, M5).
6. **Witness W4-01 (spec 03 §8.4; `tests/fable_harness/test_w4_kernel.py`, implemented).**
   Draws on Table 1. *Test case, by analogy.* It separates two wirings with one I/O table
   by an internal edit; Audit 05 L8-04 finds its same-I/O check never touches them.
7. **`ScopeAndNormalLedger.append`, `classify_ledger_transition`
   (`src/fable_harness/ir/primitives.py`, M1; spec 02 §2.7.2).** Draws on Section 5's
   reply that dissociation studies test performance, not competence
   [@watumull2024language] [Marr:C]. *Test case.* A performance exclusion added after an
   adverse result, pairs unchanged, is a post-failure scope exclusion; the guard compares
   only pairs and classes it CONSISTENT under the same `contract_id` (Audit 05 L5-03, a
   spec 02 gap per its verifier). The chapter does not call the reply post hoc, and
   *Aspects* long predates Section 5's studies.
8. **`infer_respect`, `derive_roles` (`src/fable_harness/kernel/roles.py`, M1; spec 02
   §2.5; candidate CFS-S04 for masking).** Draws on Sections 5 and 6.7: necessity needs
   focal interventions; stroke damage "does not respect functional boundaries"
   [@kean2026evidence] [Marr:I]. *Analogy; test case.* Respect is read from query and
   contract, as in item 1, but spec 02 §2.5 returns "production" whenever the
   contract holds a mechanism-replacing edit, even one that changes nothing (Audit 05
   L5-01), and interventional masking misses a real dependence when no edit sets the
   masking port (L4-03).

### Tensions and counter-evidence

- **The linking problem (strongest constraint on applying CFS).** CFS checks a transport
  "only by what changes when things are changed" (Part 0) and anchors active components
  in the target (Part IV, "Transports"). Section 7 finds neural evidence correlational,
  Merge atemporal, and linguistic primitives possibly without neural counterparts
  [@poeppel2005defining; @embick2015towards] [Marr:C/I]; lesions were large or cases few
  [@varley2005agrammatic; @kean2026evidence] [Marr:I]. No account anchoring Merge in
  neural components is yet assessable. This constrains applications, not definitions.
  Item 5 is the harness counterpart.
- **Language models (cuts against a tempting harness rationale).** Network failures
  [@mccoy2020syntax; @yedetore2023poor; @lan2024large] might motivate external
  structure checks, but the chapter also reports filler–gap and island learning
  [@wilcox2024using], a majority hierarchical preference at child scale
  [@mueller2023plant] and the "overturned" claim [@mahowald2024dissociating]
  [Marr:C/A]. None tests a driver; spec 02 §3.4 cites other sources, two overstated
  (Audit 05 L9-05).
- **Checked, not a tension: dissociation logic.** Subtraction and transparency
  assumptions, module-free double dissociations and violated Residual Normality
  [@shallice1988neuropsychology; @plaut1995double; @thomas2002developmental] [Marr:A]
  leave critical blocks (Part VI) intact: criticality is relative to a declared
  restriction, not modularity.
- **Checked, not a tension: External versus Internal Merge (Part XV, Attack C).** Only
  linguistic argument separates them (Section 2), but Attack C needs a distinction "that
  no admitted change distinguishes", and linguistic edits can be admitted formal changes
  (Part 0, grievance 7).

### Candidate follow-ups for the semantics area

- `semantics/audit/`: verdict invariance under `ExprDAG` reordering; canonical handles.
- `semantics/spec/`: post-failure scope exclusions as narrowing (L5-03); W4-01 repair
  (L8-04); L9-05's spec 02 §3.4 erratum.
- `semantics/research/`: which Part X clause governs acquisition from a selected
  hypothesis space; checking unbounded hierarchies under candidate CFS-S11.

## Review log

### Evidence and honesty review

- Spot-checked 21 landmark claims against abstracts or full text (OpenAlex, PubMed, publisher PDF); all quotations checked were verbatim.
- Section 3: Berwick et al.'s "language-specific constraint" now attaches to the step from constituency to structure-dependent rules, as their paper and the verification record say.
- Section 3: Yang et al.'s claim that children use Merge-built structures from the start is attributed to them, not stated as fact.
- Section 3 and Table 2: McCoy et al. tested nine sequential architectures plus tree-structured ones, not nine in all.
- Section 3: Yedetore et al.'s conclusion restored with its hedge ("suggest") and scope ("from text alone").
- Section 3: Lan et al.'s result stated as their argument; Wilcox et al.'s challenge restored at full strength (unboundedness, island constraints, evidence against the POS argument "for this particular structure"); no reply by Wilcox et al. found.
- Section 3: "shows that children's hypothesis space includes constituent structure" softened to evidence by elimination over the learners tested.
- Section 4: "genetic premise ... has collapsed" narrowed to the recent-selection premise.
- Section 6.2: the registered null result restated as its authors describe it (contradicting the hierarchical account, consistent with the lexical one); "the lexical challenge has been met" and "a purely lexical account is untenable" softened, as the null result remains unexplained.
- Section 7: Kazanina and Tavano's caveat on the limits of current models restored.
- Section 8: from the full text of Smith et al. (1993), added the authors' own caveats: the four controls were linguistics undergraduates, linguistically naive controls "might have had greater success", too few controls for statistics, and Christopher's later progress; Table 5 updated.
- Section 8: noted that no response from the Moro circle to the domain-general reading of Tettamanti et al. (2009) was found.
- Section 8: the op-ed's "equal facility" claim is described as "linked to" Mitchell and Bowers (2020), not as resting on it; Hunter (2025) "argued", not "showed", and his confound is stated exactly.
- Section 8: restored the partial subsymbolic success of Yang et al. (2025), whom note 10 records as partial support for Kallini et al.; the fair-test conditions are now cited to their separate sources (Hunter, Ziv et al., Bowers and Mitchell).
- Section 9: Krause et al.'s dating hedged ("suggests"); Perovic and Wexler's raising and pronoun results stated as the record gives them; Table 6 updated.
- Table 7: frequency tagging rated weak for constituency (strong only for multi-word units), to match Section 6.2; the possible/impossible neural correlate rated weak to moderate; the learner-premise row qualified by Wilcox et al.
- Summary: the learner-premise bullet names the contested filler–gap exception; the impossible-languages bullet notes the linguistically trained controls.
- Framing check (charter §4.1): no excluded framing found; associationist and usage-based models appear only as named targets of refutation.

### Argument, levels and coverage review

- Section 6.4 and Table 4: removed a level conflation. Grodzinsky and Santi's movement account now makes Broca's region a processor of the filler–gap dependencies that Internal Merge creates, not a locus of the atemporal operation itself, matching Section 7.
- Section 8 thesis: corrected "in one case they defeated a gifted language learner"; structure-independent rules defeated the savant and his controls alike.
- Section 9: the twin result is now presented consistently with the thesis. It separates two components, not grammar from cognition, and so limits rather than refutes the module reading.
- Section 9: the cross-modal priming result is retagged [Marr:A] (behavioural, not [Marr:I]); the ERP result is tagged [Marr:I]; the twin result is tagged [Marr:A/I].
- Section 9: the Williams-syndrome link from performance to grammar restates Musolino et al.'s attribution of the shortfall to processing resources. Performance indicates a grammar respecting c-command [Marr:C]; the shortfall reflects a resource limit [Marr:A].
- Sections 4 and 9: replaced pipeline commentary ("gap research", "notes") with the cited substance: Bolhuis et al. date the faculty from artefacts and deny that FOXP2 is "the" language gene. Added cross-references to Chapter 13, Sections 2.2, 3 and 4.
- Section 2: the usage-based challenge is tagged [Marr:A], with the linking argument stated: the replies move the dispute to the computational level. Removed a duplicate definition of Merge (Bolhuis et al.).
- Section 3: stated the link from the learners' hypothesis space [Marr:A] to structure dependence [Marr:C].
- Section 5: added Amalric and Dehaene (2016; verified) on mathematical reflection sparing the language areas. Sharpened the sign-language link: emerging sign languages have structure that co-speech gesture in the same modality lacks. Restored the hedge in Everaert et al.'s "seem impossible to find".
- Section 7: Nelson et al.'s, Giglio et al.'s and the other Section 6.3 model comparisons are now classed as integrated links, matching the section thesis ("a few studies are integrated"). The section's open problem, which duplicated Section 2's, is replaced by a test of implementational models against rivals that build the same structures.
- Section 8: tightened the machine-side set-up, which Chapter 10 Section 5 develops. Stated that the fair test is set at [Marr:C], as a claim about the class of attainable grammars; all honesty qualifications are kept.
- Definitions added on first use: c-command, N-bar, filler–gap dependency, island, parasitic gap, across-the-board extraction, labels, EPP, Transfer, No-Tampering Condition, top-down, bottom-up and left-corner parsing, MEG, ECoG, STS, BA44, UG and CATALISE.
- Section 6: compressed redundant restatements of the registered null result in 6.2 and of the parser result in 6.3. Fixed Table 3's citation labels ("2024a", "2017a, 2017b") and reworded the Skeide and Friederici caveat without pipeline language.
- Table 7: the modality-independence qualification now reads "region-level overlap and lateralisation; no constituent-size test in sign", replacing "mostly comprehension"; the evidence includes production and lesion data. Section 10 now refers to Chapter 00's definition, not the charter.
- Summary: added bullets on modality independence and on FLN/FLB and single-step emergence; the impossible-languages bullet now gives separate levels for neural and behavioural evidence.
- Open questions: added a human artificial-language test of the matched constituency-offset versus count-offset contrast, and tightened the wording of three items.
- Length: prose without tables, citations or this log is about 9,000 words. Trims (section map, duplicate sentences, the FOXP2 mouse aside) offset the additions.

### Honesty and verification pass (2026-12-07)

- R18, Section 6.2 and Table 3: added Martorell et al. (2026, preprint) as further evidence against a purely lexical account of frequency tagging, and Slaats and Hervais-Adelman (2026, preprint) as evidence that constituency and lexical probability are coded jointly in high gamma, with the responses (Nelson et al. 2017; Brennan et al. 2016; a level-separation point marked as this chapter's inference); both flagged as preprints read in abstract and not used as sole support. Section 6.3 points to the second.
- R19, Section 8: added Milway's (2024, LingBuzz, not peer reviewed) degree-versus-kind critique of Kallini et al. beside Hunter's, with the positions of Kallini and Potts and of Futrell and Mahowald; no reply naming Milway was found.
- R20, Section 2: the workspace formulation of Merge is now stated with checked wording and page references from Chomsky (2021) and, through van Gelderen's (2024) review, Chomsky et al. (2023); "not assessed here" removed; the reviewer's critiques and Chomsky's conjecture linking Minimal Yield to brain properties [Marr:C/I] added; the resource-limit question is restated as answered by the formulation, with its open problems.
- R21, Section 3, Tables 2 and 7, thesis and Summary: the "no learner tested" claim now names its exceptions. Wilcox et al. (2024) trained on adult-directed text, the smallest model on 90 million tokens, about an eight-year-old's input by the authors' estimate (checked against the authors' 2021 manuscript, not the journal version); Mueller and Linzen (2023) found a hierarchical bias from child-directed pretraining in deeper Transformers. Both added as Table 2 rows.
- R50, Section 3: restored Mahowald et al.'s claim that language models "have already overturned" impossibility claims about acquiring hierarchical structure (quotation confirmed in the PMC author manuscript), with the symbolic camp's reply (the argument concerns children's actual input; matched-data failures) and the limits of that reply.
- R30, Section 3 and Table 2: "yellow bottle" is now attributed as Lidz et al.'s own stimulus, with the sample (22 infants analysed) and corpus figures (95% uninformative, 0.2% informative); the parasitic-gap and across-the-board glosses are quoted from Lan, Chemla and Katzir.
- R31, Table 2: McCoy et al.'s status set to "single study", with "across architectures" moved into the Result column; the Yedetore et al. and Lan et al. statuses also set to protocol values.
- R29, Sections 4, 5, 8 and 9: canonical keys used: musso2003broca for musso2003brocas and berwick2016why for berwick2016only.
- R49, Sections 4 and 6.6, Table 7 and Summary: Why Only Us's proposed "rewiring" is stated with page references (completion of a dorsal–ventral tract "ring", incomplete in the macaque and, the book says, in chimpanzees; a dating window of some 5,000–6,000 generations). Becker et al. (2025) and Becker (2026) are added as a challenge to the chimpanzee clause and to saltatory emergence; no reply was found, and the nearest response (Berwick and Chomsky 2019) concerns the operation, not the anatomy.
- R23, Sections 5 and 6.6: Skeide and Friederici (2016) is restricted to its abstract, and the arcuate-fasciculus link to complex syntax is now cited to the primary study (Skeide, Brauer and Friederici 2016), so the earlier hedge is removed; Hauser and Watumull (2017) is kept to its title-level claim.
- R15, Section 6.5: Frankland and Greene (2015) is stated in the uniform wording (role-specific patterns for agent and patient, role-neutral noun decoding at chance; no test of whether one code generalises across roles reported), with the preprint reanalysis by Lalisse and Smolensky.
- R67, Section 8, Tables 5 and 7, thesis and Summary: Musso et al.'s unreal rules are listed as the paper gives them (three of six count-based); eight participants analysed per study; unreal rules learned to equally high accuracy but answered more slowly, so the contrast is neural, not one of learnability; Futrell and Mahowald's "similar rate" claim is checked against this.
- R22, Sections 8 and 9, Tables 5 and 6: the Smith et al. (1993) quotations are marked as checked against a non-publisher transcription without page numbers; added the structure-independent agreement rule that Christopher and one control learned, the authors' morphological explanation and their "partially confirmed" verdict; "structure-independent rules defeated all" narrowed to the word-counting rule.
- R32, Section 8 and Open questions: no matched-offset human study was located, and the open question says so; the nearest designs (Nowak and Baggio 2017; Srinivas et al. 2025, a proceedings paper) are reported, with Srinivas et al.'s above-chance learning of an unattested pattern as a challenge, the domain-general follow-up preprint, and the camp's reply (learning by other faculties; Hunter's concession).
- R17, Section 9, Table 6 and Summary: "the genetic premise then failed" is narrowed to the recent-sweep premise; Maricic et al.'s regulatory change is kept as a candidate for a later sweep; ancient selection is stated as neither established nor excluded.
- Open questions: added a child-scale test of filler–gap and parasitic-gap learning and a peer-reviewed test of joint coding in high gamma. Front matter sources now include notes 07, 08 and 20. The digest was updated to match.
- Length: prose without tables, citations or this log is now about 10,800 words, above the 9,000-word target; the additions are the challenges, replies and qualifications this pass requires, partly offset by compressing them.

### Adversarial check of the honesty and verification pass (2026-12-07)

- All fifteen items naming this chapter (R15, R17–R23, R29–R32, R49, R50, R67) were applied; every cited key is verified or corrected. Two chapter-only checks were re-done against the sources: the Mahowald et al. quotations (PMC author manuscript) and the Wilcox et al. input size (2021 manuscript).
- Fidelity corrections: Mahowald et al.'s "more realistic kinds and amounts of data" is a conditional, not a requirement, and now carries its citation; Wilcox et al.'s reported acquisition failures are noted (Section 3, Table 2); "with two inputs under Minimal Yield" replaced by n = 2 (p. 20), with Minimal Yield cited to p. 19; Lalisse and Smolensky's "equivocal" added, as their record requires; Becker's AF–MTG framing of the book's AF–STS gap, and the book's uncited chimpanzee clause, added from note 07; the "no half-Merge" citation separated from Martins and Boeckx; the Srinivas et al. design stated as between groups; Futrell and Mahowald identified as Kallini et al.'s co-authors, with the learning-rate claim marked unchecked.
- Strength corrections: Christopher and one of four controls got the agreement rule right, so it neither was "mastered" nor failed to defeat the other three controls (Section 8 thesis, Table 5, Summary); "learned more slowly" replaced by slower responses where only reaction times support it (Section 8, Summary); the Summary no longer states the workspace formulation, the chimpanzee tract or joint coding as settled, and "overturned" is quoted with its object.

### Honesty and verification pass, round 2 (2026-12-07)

- S09 (check, corrected), Section 5: "the language network was not engaged by logical reasoning, and severe aphasia left logic intact" replaced by the full-text result `kean2026evidence` (now `corrected`, fidelity partially): in 29 adults the language network did not respond to deductive or matrix difficulty and responded weakly to rule induction; two men with severe agrammatic aphasia performed like 40 age-matched controls on rule induction and above age norms on matrix reasoning, and no purely deductive task was given to them (the syllogism task was used only in fMRI).
- S09, Section 5: added the authors' two-participant caveat and their reply (profound aphasia is rare; dissociations outweigh associations because stroke damage "does not respect functional boundaries"), and the group counter-evidence that aphasia went with relational matrix deficits in 107 stroke patients `baldo2010relational`, so two selected cases and a group disagree on one task family; front-matter sources now include note 15, which holds the full-text check.
- S09, thesis, Table 7 and Summary: "a robust dissociation between the language network and reasoning" restated as consistent in imaging but resting in patients on small case series (for logic, two cases given no purely deductive task, against group counter-evidence); the Table 7 strength (contested) is unchanged.
- S09, Section 5 open problem and Open questions: added whether more than two people with severe agrammatic aphasia solve nonverbal, purely deductive problems and keep above-norm matrix reasoning where group studies find relational deficits.
- S14 (consistency), Section 3: "whether that amount is child-sized was not established" replaced by the resolved statement: 5 million words of CHILDES, "a developmentally plausible amount of data", below the 8.5 million words Yedetore et al. place "near the lower end" of a three-year-old's input; best (eight-layer) model 0.73 main-auxiliary accuracy against 0.49 with two layers, a majority, not consistent, preference; Simple Wikipedia and web text needed 100 million words, Wikipedia 1 billion, to reach "well over 50%"; passivisation near ceiling for every corpus; English, two tasks, T5 only; pretraining checkpoint chosen at best syntactic-task performance.
- S14, Section 3: the result is retagged [Marr:C], with the linking inference to the induced bias [Marr:A] stated (no representation examined); added the contrast with Crain and Nakayama's children, the task training children do not receive, the chapter's inference that a 0.73 majority falls short of their near-categorical profile and that the two child-scale studies point in opposite directions, and that no reply specific to the study was found.
- S14, Section 3 (reply to Mahowald et al.), thesis, Tables 2 and 7, Summary: "at child scale the results go the other way" narrowed to most results, with the two partial exceptions named; Table 2's Mueller and Linzen row gives the size, 0.73 majority and passivisation ceiling, Marr C (to A); Table 7's learner row reads "strong for most learners" and names the 0.73 majority.
- S19 (consistency), Section 8: "a categorical signature, not merely slower learning" was listed among cited conditions without a source; Hunter's test is now stated as an asymmetry between matched constituency-based and count-based non-adjacent dependencies, with confounds controlled and no categorical requirement or metric ("the critical issue is an asymmetry", p. 644), the categorical element placed in his faculty hypothesis (pp. 642, 644), cross-language measurement and complexity control attributed to Ziv et al. and Bowers and Mitchell, the human contrast located in neural recruitment and response time, and any categorical or beyond-learning-curve demand marked as this chapter's own inference; compatibility with Kallini and Potts's gradient notion noted.
- S19, Section 8: Hunter's concession is now quoted from the version of record ("given a simple enough artificial grammar-learning experiment, a human may show some success ... to the task", p. 644) instead of the preprint's "may well show".
- S19, Open questions and Summary: the human open question now asks for "an asymmetry, in accuracy, response time or Broca's-area recruitment", as Hunter's test specifies, not a categorical one; the Summary's impossible-languages bullet states the test.
- Digest: thesis, key claims 6 and 13, strongest evidence, challenges (Mahowald et al., child-directed pretraining, dissociation from reasoning), verdicts (systematic generalisation, truth-preserving inference) and open questions updated to match.
- Keys: `baldo2010relational` is new to the chapter; `crain1987structure`, `yedetore2023poor`, `kallini2026language`, `musso2003broca` and `tettamanti2002neural` are cited at new places; all are `verified` or `corrected` in references.bib. S15 names no passage in this chapter (Lakretz et al. are not cited here), so nothing was changed for it.


### Adversarial check of the round-2 pass (2026-12-07)

- S09: the open problem in Section 5 and the matching Open question (chapter and digest) presupposed that two people with severe aphasia had solved purely deductive problems; they now ask whether people with severe agrammatic aphasia, beyond the two cases tested, solve such problems, and say that those two were given none. The imaging sample is stated as 29 adults with 17 to 23 per task, and "did not respond" as "showed no reliable response" (ps > 0.1 in the `kean2026evidence` record).
- S09: "consistent in imaging" (thesis, Table 7, Summary, digest) is scoped to imaging that localises language regions in individual participants, the studies the chapter cites; note 15 records group-level deduction studies placing left inferior frontal cortex in the deductive network, which this chapter does not review. Table 7's group counter-evidence is named as concerning relational matrix items.
- S14: the Section 3 thesis now says the learner premise grew stronger for most learners tested at child scale, matching the reply to Mahowald et al., Table 7 and the Summary; the Yedetore et al. input estimate now carries its citation; "so depth mattered more than width" no longer presents the depth comparison alone as showing the width result; the digest no longer uses a citation as a grammatical subject.
- S19: the human Open question (chapter and digest) said the measures (accuracy, response time, Broca's-area recruitment) were what "Hunter's test specifies"; Hunter specifies the matched comparison and names no measure, as the `hunter2025kallini` record states, so the attribution is now limited to the comparison. In Section 8 the response-time and equal-accuracy contrast is attributed to Musso et al. only (the `tettamanti2002neural` record reports activation alone), with the tag changed from [Marr:I] to [Marr:A/I], since response time is processing evidence. The Summary bullet names non-adjacent dependencies.

### Honesty and verification pass, round 3 (2026-12-07)

- T07 (consistency), Section 3: Yedetore et al.'s behavioural result is retagged [Marr:C] (was untagged, and [Marr:A] in Table 2 and the reply to Mahowald et al.), matching the Mueller and Linzen result and note 20 D2; the authors' algorithmic conclusion (stronger biases needed) now carries the linking inference, stated once for the learner studies: the rule a learner adopts on ambiguous data reveals its inductive bias, so, by elimination over the architectures tested, general sequence-processing biases did not suffice [Marr:C/A]; no representation was examined.
- T07, Section 3: for the same reason McCoy et al.'s behavioural result is retagged [Marr:C] and Lan et al.'s [Marr:C/A] (was [Marr:A]); the reply to Mahowald et al. is retagged [Marr:C/A] with the linking inference; the Mueller and Linzen sentence now says "by the same linking inference".
- T07, Table 2: the McCoy et al., Yedetore et al., Wilcox et al. and Lan et al. rows move from A to C (to A), as the Mueller and Linzen row already reads; the Yedetore et al. row gives the training size (8.5 million words of CHILDES, checked in section 6.4 of the paper, now recorded in the yedetore2023poor records, note 20 pass p92).
- T07, Table 7 and Summary: the learner-premise row (level A, the claim's level) and the Summary bullet now say that the learner evidence is behavioural [Marr:C] and bears on the algorithmic claim through the stated linking inference.
- Digest updated to match (thesis, key claim 6, strongest evidence, the Mahowald et al. challenge, the hierarchical-recursion and systematic-generalisation verdicts).
- Cross-chapter: Chapter 09 and Chapter 00 already tag these learner results [Marr:C/A] with the same linking inference; Chapter 10 (table C1 and its digest) still tags them [Marr:A], and a matching retag was proposed for it.

### Adversarial check, round 3 (2026-12-07)

- T07, Section 3: the Mueller and Linzen inference sentence, which says "by the same linking inference", was still tagged [Marr:A]; retagged [Marr:C/A] to match the Yedetore et al. inference it refers to. Digest claim 6's matching parenthesis retagged the same way.
- T07, Section 3: the Lan et al. sentence read as if the authors themselves applied the review's linking inference; it now says that their conclusion about the learner rests on that inference.
- T07, Section 3: "did not suffice" now says for what ("to yield the hierarchical rule from this input"); the Section 3 paragraphs edited in this round were rewrapped.
- Checked without change: Table 2 (C (to A) rows; 8.5 million words of CHILDES, confirmed in Yedetore et al. sections 4.1 and 6.4), Table 7 and the Summary; Chapter 12 does not cite yedetore2023poor, and Chapter 09 already tags these results [Marr:C/A] with the linking inference; evidence-matrix sections E08.14 and E12.8 already read C/A with the inference stated.

### Editorial pass (2026-12-08)

- E11, Section 8: Musso et al.'s unreal rules are now listed by language, three each (Italian: negation after the third word, questions by reversing the word string, an indefinite article agreeing with the last noun; Japanese: negation after the third word, questions by reversing the word string, the past-tense suffix on the second word counting from the right), and the count is made checkable: three count word positions (the two negation rules and the Japanese past tense), two reverse the string, one is last-noun agreement (musso2003broca record, full text pp. 775–776; "article" corrected to "indefinite article").
- E11, Table 5: the Musso et al. row states three unreal rules per language and the three-two-one split.
- Digest: key claim 13 lists the split of the six unreal rules by language and rule type.
- Sync (after the adversarial check, its residual on the same claim): Digest, key claim 13: the accuracy-and-response-time sentence carried [Marr:I], while Section 8 (its closing paragraph on the human contrast) tags the same evidence [Marr:A/I]; it is now [Marr:A/I] with the link stated, and says the contrast is neural and in processing speed, as Section 8 does.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group C (item E11; LLM-assisted).

- Checked without change: the six unreal rules in Section 8, Table 5 and digest claim 13 match the musso2003broca record (full text pp. 775–776): Italian negation after the third word, question by reversing the word string and an indefinite article agreeing with the last noun of the phrase; Japanese negation after the third word, question by reversing the word order and past-tense -ta on the second word counting from the right; three count positions, two reverse the string, one is last-noun agreement.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" (ADR-0006), after Open questions; the evidential part is unchanged.

### Relation check

- 2026-12-08, item 1: "is a production question" softened to "has the shape of"; added that Derivation 2 presupposes candidates satisfying (F1), (F2) and (A).
- Item 2: relabelled "Analogy only"; Musso et al.'s design does not have Derivation 9's shape (equal accuracy is a summary, and response time and recruitment told the routes apart); Derivation 9 now quoted exactly.
- Item 3: "they meet the reconstruction test" (overclaim) replaced: rare-input generalisation tests only the last part of Part X's reconstruction clause.
- Item 4: added that *Aspects* fixed the distinction but not which failures fall under it; the Part XIII remark was cut for length.
- Item 5: port-sort locus corrected from spec 02 §1.2 (I-06) to §2.1 (candidate CFS-S11); "Constrains" restated as a test case that constrains scope, since the Part II baseline admits structured port values; the handle-order claim was re-run against `compute_ir_handle` and holds.
- Item 6: "Draws on item 2" replaced by Table 1; "Supports a repair" (not a listed bearing, and an overclaim) relabelled a test case by analogy; W4-01 marked implemented.
- Item 7: states that the guard compares only contract pairs; Audit 05 L5-03 kept.
- Item 8: "Supports, with caveats" relabelled "Analogy; test case"; notes that spec 02 §2.5 itself sets the production rule behind Audit 05 L5-01.
- Tensions: the correlational bullet became the linking problem of Section 7 (atemporal Merge; primitives possibly without neural counterparts), named as the strongest constraint, no longer called a genuine tension with CFS itself.
- Tensions, language models: McCoy et al. no longer called child scale; Lan et al. and Mueller and Linzen added; spec 02 §3.4's sources tied to Audit 05 L9-05.
- Tensions: added the checked candidate External versus Internal Merge against Part XV, Attack C.
- Follow-ups: added the L9-05 erratum. Checked without change: all keys are cited in the evidential part; the diff outside the section is only the Review log; one section, placed after Open questions.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `kalenkovich2022frequency`: lead 16, could not be confirmed: "no rebuttal of its design was found" rested on no recorded search; now states what was checked (notes; titles of the 26 citing works in OpenAlex, none a critique of the design).
