---
title: "Sequence, recursion and syntax across species"
chapter: "06"
status: draft
date: 2026-12-07
sources: ["07", "17"]
method: "LLM-assisted synthesis, see workflows/chapters.js"
---

# Sequence, recursion and syntax across species

This chapter asks what non-human animals can and cannot do with sequences, grammars and
combinations of meaningful signals, and what follows for the biolinguistic claim that
Merge, the recursive operation that builds hierarchical structure, is uniquely human
(Chapter 02). The argument has four steps. First, the comparative literature has
repeatedly mistaken a weaker structural property for a stronger one: counting for
hierarchy, nested outputs for a recursive procedure, ordered concatenation for syntax,
conjunction for composition. Second, against explicit diagnostics, several species can be
trained to produce or detect some supra-regular sequence patterns; humans differ in speed,
spontaneity, strategy and the compression of sequences and shapes into symbolic
descriptions. Third, animals combine meaningful signals and bind individuals to
relational roles, but only over flat structures of fixed arity: no result shows a
constituent that is itself an input to further combination. Fourth, the strong uniqueness
claim survives, partly because it is defined at a level that behavioural sequence tasks
cannot reach. The chapter draws on note 07 and on gap note 17, which adds direct tests of
reference and role structure and updates the geometric evidence. Where note 17 corrects
note 07, the chapter follows note 17 and says so.

## 1. A ladder of structural properties

**Thesis.** Claims of animal "syntax" can be judged only against a graded set of
structural properties, each with a diagnostic that weaker properties fail. Most disputes
in this literature are about which rung a result reaches. [Marr:C]

Formal language theory orders rule systems by generative power: finite-state (regular)
grammars; context-free grammars, recognisable by a finite-state machine with a stack (a
push-down automaton); and context-sensitive grammars. Artificial grammar learning (AGL)
exposes a learner to strings from a grammar and tests whether it discriminates or produces
new grammatical strings. Fitch and Friederici argue that AGL research has conflated
hierarchy, dependency, complexity and recursion [@fitch2012artificial] [Marr:C]. Below the
regular level lies a subregular hierarchy. Jäger and Rogers show that several classic AGL
patterns fall in its weak classes, and that A^n^B^n^ (n As then n Bs) can be recognised
with a single counter [@jager2012formal] [Marr:C]. Discriminating A^n^B^n^ from (AB)^n^
therefore needs no constituent structure. Evidence of centre-embedding requires showing
that each A is paired with its matching B from the outside in (A1 A2 B2 B1)
[@corballis2007recursion], and Ojima and Okanoya argue that even indexed A^n^B^n^ grammars
cannot test the learning of syntactic hierarchy [@ojima2014nonhierarchical] [Marr:C/A].

"Recursion" has several senses, some tied to different Marr levels: a property of the
grammar, real-time processing operations, and neural implementation. Lobina argues that
AGL tasks blur them and cannot inform the computational-level role of recursion
[@lobina2011recursion; @fitch2010three] [Marr:C/A/I]. Watumull, Hauser, Roberts and
Hornstein argue that the recursion hypothesis of Hauser, Chomsky and Fitch concerned a
recursive function, in the sense of Gödel and Turing, that generates syntactic objects.
Whether a function is recursive does not depend on whether its outputs show embedding, so
embedding is a sufficient but not a necessary diagnostic
[@watumull2014recursion; @hauser2002faculty] [Marr:C]. Merge is the operation
Merge(X, Y) = {X, Y}: it leaves X and Y unchanged and reapplies to its outputs, yielding
unbounded hierarchy, with linear order imposed only at externalisation
[@bolhuis2018meaningful; @everaert2015structures] [Marr:C]. An ordering rule over two
calls is thus neither necessary nor sufficient evidence of Merge.

On the meaning side, Berwick and colleagues separate "phonological syntax" (meaningless
units arranged by rule) from "lexical syntax" (meaning-bearing units combined into phrases
of arbitrary depth) [@berwick2011songs] [Marr:C]. In *trivial* compositionality the
meaning of a combination is the conjunction of its parts, or the parts are separate
utterances; in *non-trivial* compositionality one part modifies the other. Formal
semanticists test animal "syntax" against two deflationary hypotheses: one unanalysed
expression, or two separate utterances
[@schlenker2016formala; @schlenker2023abcd; @berthet2025extensive] [Marr:C]. Note 17 adds
role structure. Quilty-Dunn, Porot and Mandelbaum list role–filler independence and
predicate–argument structure among the core properties of a language of thought (LoT)
[@quiltydunn2023best], and Kako evaluated language-trained animals against discrete
combinatorics, category-based rules, argument structure and closed-class items
[@kako1999elements] [Marr:C]. Role–filler independence (the same filler in different
roles, with the role fixed by structure) can be met by a flat template mapping positions
to roles. It does not require hierarchical constituency.

**Table 1. Structural properties and their diagnostics.**

| Property | Diagnostic that weaker properties fail | Common false positive |
|----------|----------------------------------------|-----------------------|
| Ordered concatenation | Reversing order changes the response | Any order-sensitive response |
| Finite-state patterning | Generalisation to novel strings of the pattern | Acoustic similarity to exemplars |
| Algebraic identity relations (XYX vs XXY) | Transfer to novel element categories | Ordinal position of familiar elements |
| Supra-regular dependency | Correct A–B pairing, not matched counts | Counting |
| Recursive procedure | Generalisation to depths beyond training | Bounded sequence memory |
| Non-trivial compositionality | Whole differs from the conjunction of parts | Separate utterances; unanalysed unit |
| Role–filler independence | Same item as theme in one trial, goal in another | Object × action combinatorics |
| Hierarchical constituency | Embedded or coordinated phrase treated as one unit | Flat position-to-role template |
| Productivity | Combinatorial diversity matches a rule's prediction | Rote reproduction of modelled forms |

**Open problem.** There is no agreed operational definition of "core-Merge" in animals
(Section 7), and Watumull and colleagues' definition places recursion where behavioural
nesting tasks cannot reach it (Section 10).

## 2. Artificial grammar learning: from a finite-state ceiling to a programme of diagnostics

**Thesis.** Discrimination-based AGL has not shown supra-regular competence in any
non-human species, nor that its human baseline reflects hierarchy. What survives are
abstractions over variables at or below the regular level. [Marr:A]

Fitch and Hauser found that cotton-top tamarins learned (AB)^n^ but not A^n^B^n^ built from
the same syllables, whereas human adults learned both [@fitch2004computational] [Marr:A].
The tamarin result has not been independently replicated. A different tamarin
rule-learning paper from the same laboratory was retracted for data fabrication
[@hauser2002rule] (Chapter 04); the 2004 paper carries no retraction notice, and no source
clears or implicates its data. The human side proved weaker than assumed. The A syllables
were in a female voice and the B syllables in a male voice. Hochmann, Azadpour and Mehler
found that participants familiarised with A^n^B^n^ failed to reject A3B2 and A2B3 strings,
behaviour better explained by the voice categories than by the grammar
[@hochmann2008humans]. Perruchet and Rey found that humans succeeded without using the
centre-embedded structure and stopped succeeding when processing it was made mandatory
[@perruchet2005mastery]. De Vries and colleagues found reliance on counting and
repetition detection and concluded that learnability of hierarchical embeddings in AGL
"remains to be demonstrated" [@devries2008syntactic] [Marr:A]. The 2004 contrast is best
read as a difference in the surface cues each species uses.

Songbird claims of context-free learning followed. Nine of 11 European starlings learned
to classify A^n^B^n^ against (AB)^n^ motif sequences and generalised to new patterns, after
a mean of about 303 blocks of 100 trials [@gentner2006recursive] [Marr:A]. Counting
can explain the result: the protocol tested whether the numbers of As and Bs matched, not
whether they were paired [@corballis2007recursion; @berwick2011songs]. Seven of eight zebra
finches failed when test songs used elements from unfamiliar categories, and simpler rules
explained the eighth [@vanheijningen2009simple] [Marr:A]. Abe and Watanabe reported
spontaneous rule-based discrimination, including centre-embedding, in Bengalese finches,
abolished by a brain lesion and dependent on song exposure [@abe2011songbirds] [Marr:A/I].
The lesion bears on "hierarchical processing" only if the behaviour was grammatical in the
first place, and Beckers and colleagues argued that acoustic similarity between test and
familiarisation strings explains it [@beckers2012birdsong]. A later audit found that in
every stimulus set from animal AGL studies claiming rule learning, grammatical test
strings resembled training strings more than ungrammatical ones did: acoustic confounds
are "a blind spot" of the field [@beckers2017animals] [Marr:A]. In a visual task with
simultaneous presentation, kea and pigeons failed tests with strings that violated the
element-count rule, whereas humans passed [@stobbe2012visual] [Marr:A]. Ten Cate and
Okanoya concluded that natural animal vocal sequences are no more complex than
probabilistic finite-state grammars and that AGL gives no strong evidence for rules beyond
finite-state [@tencate2012revisiting] [Marr:A].

Two positive results survive. Budgerigars categorised XYX and XXY strings of novel element
types by structure, whereas zebra finches used the positions of familiar elements
[@spierings2016budgerigars]. Marmosets, chimpanzees and humans all generalised grammars
with non-adjacent dependencies and detected violations, which the authors read as an
ancestral capacity at least about 40 million years old [@watson2020nonadjacent] [Marr:A].
Rawski, Idsardi and Heinz replied that the results are also consistent with the
non-adjacent dependencies of phonology, a subset of those in syntax; Watson and colleagues
answered that their aim was the more basic capacity, and that the objection assumes that
language processing is necessarily hierarchical [@rawski2021comment; @watson2021reply]
[Marr:C/A]. Both results show abstraction over variables (Chapter 04), but neither reaches
the supra-regular rung of Table 1.

In human imaging, local-transition sequences engage the left frontal operculum and
hierarchical dependencies engage Broca's area [@friederici2006brain]; a grammar that builds
hierarchy from category relations engages Brodmann area 44 and the posterior superior temporal
gyrus more than A^n^B^n^, which its authors call a "nested associating grammar"
[@chen2021hierarchical] [Marr:I]. The inference from such contrasts to an algorithmic
distinction holds only if the contrasting grammar requires hierarchical structure
building, which is why the second study replaced A^n^B^n^ (Chapter 02).

**Challenges and responses.** Perruchet and Rey called the Chomsky-hierarchy framework "a
conceptual dead end" for comparative work [@perruchet2005mastery]. The symbolic camp kept
the hypothesis and tightened the criteria: pairing rather than counts
[@corballis2007recursion; @ojima2014nonhierarchical], with the further point that AGL cannot
reach recursion at the computational level [@lobina2011recursion; @watumull2014recursion].
It should also register ten Cate's warning that the evidence is equally "insufficient to
arrive at firm conclusions concerning the limitations of animal grammatical abilities"
[@tencate2017assessing] [Marr:A].

**Open problem.** No primate study has used paired A^n^B^n^ strings with acoustic controls.

## 3. Birdsong: a model of externalisation, not of Merge

**Thesis.** Birdsong is a strong model of vocal learning and of sequencing externalised
forms, and a poor model of Merge: its units carry no compositional meaning and its
complexity sits inside the regular languages. [Marr:C]

Berwick, Okanoya, Beckers and Bolhuis classify birdsong as phonological syntax: it lacks
words and semantics, and elements are not combined to yield new meanings. Bengalese finch
song can be described by a probabilistic finite-state diagram with loops that is
k-reversible, a regular class easy to learn from examples. Song syntax thus lies "well
beyond the power of bigram descriptions" but is "at most only as powerful as k-reversible
regular languages, lacking the nested dependencies that are characteristic of human
syntax" [@berwick2011songs; @berwick2012bird] [Marr:C]. Auditory-vocal learning is shared with distantly
related songbirds but not with apes, so birdsong mainly illuminates the channel through
which language is externalised [@berwick2012bird] [Marr:C/I]. The link between levels is
an argument from convergence: shared vocal-learning circuitry is evidence about
externalisation, not about the system that builds structure. Bolhuis and colleagues accept
"remarkable behavioral and neural parallels" between songbird and infant vocal imitation
while holding that there is "no convincing evidence of syntax-determined meaning in
nonhuman animals" [@bolhuis2018meaningful], and a recent avian review's terms "sequential
syntax" and "dialectical syntax" tacitly concede that song syntax is not semantic
[@wolverton2024syntax] [Marr:C].

Two proposals make birdsong one ingredient of human syntax. The integration hypothesis
fuses an expressive system, as in birdsong, with a lexical system of predicates and
arguments, suggestively present in primate call combinations [@miyagawa2013emergence]
[Marr:C]. Fitch's "dendrophilia" places the human difference in "a propensity by our
species to infer tree structures from sequential data". Computationally this requires
generative capacity above the finite-state level; implementationally it requires "some
neural equivalent of a push-down stack"
[@fitch2014computational] [Marr:C/A/I]. A review of primate frontal cortex proposes a
ventrodorsal gradient whose engagement scales with sequencing complexity across species
[@wilson2017conserved] [Marr:I]. Dendrophilia is the comparative camp's closest approach
to the symbolic position, but it treats the difference as one of degree and propensity
rather than the presence of an operation (Section 10).

**Open problem.** No formal analysis shows that any natural birdsong requires a
supra-regular grammar; very long-range structure in songs such as the canary's has not been
analysed with the diagnostics of Table 1.

## 4. Producing supra-regular and centre-embedded sequences

**Thesis.** With training, macaques, baboons and crows produce or anticipate sequences
that conform to supra-regular or centre-embedded patterns over visual and spatial tokens.
The remaining human difference is in speed, spontaneity, strategy and compression. Whether
the animal successes reflect a recursive procedure or bounded sequence memory is
unresolved, because the decisive test has not been run. [Marr:A]

Dehaene and colleagues distinguish five mechanisms of sequence coding (transitions and
timing, chunking, ordinal knowledge, algebraic patterns, nested trees) and hold that trees
"require a specific recursive neural code, as yet unidentified by electrophysiology,
possibly unique to humans" [@dehaene2015neural] [Marr:A/I]. The implementational clause is
a conjecture derived from the algorithmic one.

Jiang and colleagues trained two macaques to reproduce spatial sequences on a hexagon in
the same ("repeat") or reverse ("mirror") order; mirror sequences need a supra-regular
grammar. The monkeys generalised to novel sequences, to length 4 (length 5 in the one
monkey tested) and to new layouts, and one monkey learned and generalised sequences that
combine two abstract rules. They needed 10,000 to 25,000 trials to reach about 60% correct
on length 4, whereas most children aged 5–6 learned after five demonstrations by chunking.
The authors conclude that supra-regular grammars are "accessible to nonhuman primates
through extensive training" and that human uniqueness "may lie in the speed and learning
strategy" [@jiang2018production; @fitch2018biolinguistics] [Marr:A]. Fourteen Guinea
baboons slowed at violations of a context-free mirror grammar but not of a
context-sensitive repeat grammar; humans were sensitive to both
[@malassis2020baboons] [Marr:A].

The bracket paradigm tests transfer. Ferrigno and colleagues trained bracket-like pairs on
lists ambiguous between centre-embedded and other orders, then tested novel pairs. US
adults, Tsimane' adults without formal schooling in mathematics or reading, and US
children aged 3–5 induced centre-embedding spontaneously; three rhesus macaques did so only
after additional exposure, after which two produced significantly more centre-embedded
than crossed responses. The authors conclude that "the capacity itself is not unique to
humans" [@ferrigno2020recursive] [Marr:A]. Two carrion crows transferred centre-embedded
structure to never-seen pairings, "on par with" children aged 3–4 and better than macaques
on first exposure; after training on three-pair lists they mostly produced
centre-embedded sequences on novel three-pair combinations, but transfer beyond the
trained depth was not tested [@liao2022recursive] [Marr:A]. A pooled reanalysis, online in
October 2026, combined these data with new data across ages, populations and species. It
found evidence of hierarchical reasoning across ages and species, with much individual and
cross-population variation: most consistent in adults, graded in children and non-humans
according to task complexity and stimulus type. The authors describe it
as a flexible ability rather than "an all-or-none capability" [@dedhe2026flexibility]
[Marr:A].

**Associative accounts as targets.** Rey, Perruchet and Fagot proposed that
centre-embedded orders in baboons are a by-product of paired-associate learning and memory
limits [@rey2012centreembedded], and Rey and Fagot extended this to the crows
[@rey2023associative]. The refutation is that "the transfer of the abstract center-embedded
structure without prior exposure to the stimuli used" is not explained by association
[@ferrigno2020recursive]. Poletiek, Fitz and Bocanegra add that the baboon pattern reflects
a trained association plus a recency bias, with unclear bearing on syntax
[@poletiek2016baboons]. In human adults, relational information drives recursive
generation across novel depths, which associative chaining does not predict
[@dedhe2023cognitive] [Marr:A].

**Challenges and responses.** The symbolic camp's own objection targets the continuity
claim. Lakretz and Dehaene argue, in a preprint, that recurrent networks can pass the
bracket task with non-recursive mechanisms and then fail at deeper embedding than trained,
and that a sequence-memory model gives a second non-recursive account of the monkey data
[@lakretz2021recursive] [Marr:A]. The point is not that networks model cognition, but that
success within the trained depth does not diagnose recursion. The continuity side cites
the crows' performance at a raised depth [@liao2022recursive] and the pooled evidence
[@dedhe2026flexibility]; neither tested transfer beyond the trained depth.

The human signature lies in strategy. In a common spatial-sequence task, only humans of
every age spontaneously extracted geometric relations between items and chunked
sequences; a conjunctive item-by-position code fitted the monkeys [@zhang2022working]
[Marr:A]. Human memory for binary and spatial sequences tracks their minimal description
length (MDL, the length of the shortest generating program) in a proposed LoT with
primitives for repetition, alternation and nesting [@planton2021theory; @alroumi2021mental]
[Marr:A]. Dehaene and colleagues add that non-human primate data were captured by "simpler
nonsymbolic models" [@dehaene2022symbols]; note 17 shows this is now too strong for geometry
(Section 5). In imaging, only humans coded the number and repetition pattern of tone
sequences jointly, in inferior frontal and superior temporal regions overlapping language
areas [@wang2015representation] [Marr:I]. That supports a shared human sequence code only
if the joint coding can be shown to carry structure rather than co-activation.

Natural vocal sequences have also been called recursive. Bornean orangutan long calls nest
isochronous sequences inside isochronous sequences, "in the absence of syntax, semantics,
phonology, or music" [@lameira2024recursive], with three nested levels proposed in
Sumatran alarm calls [@degregorio2025thirdorder] [Marr:A]. A 2026 preprint reports parts
of bonobo, olive colobus and marmoset call sequences "most likely generated by
supra-regular recursive grammars" [@nitschke2026supraregular] [Marr:C]. By Section 1,
nested rhythm without composition of meaning is self-similar timing, not Merge, and a model
comparison must exclude bounded-memory regular grammars before it bears on hierarchy.

**Open problem.** No animal has been tested on embedding depths well beyond training, the
only behavioural test that separates a stack-like procedure from bounded memory, and no
neural recording of recursion-like sequence generation in an animal exists (Chapter 08).

## 5. Geometric regularity: from categorical signature to graded human advantage

**Thesis.** Humans in every population tested find intruders more easily among regular
shapes, which indicates a discrete, compositional shape code. The claim that the effect is
absent in other animals, a "signature of human singularity", must become a graded human
advantage, and the model-comparison diagnostic used to classify codes is under strain.
[Marr:A]

Sablé-Meyer and colleagues asked participants to find the odd one among six
quadrilaterals. Although every intruder was made by the same vertex displacement,
detection was much easier with right angles, parallel sides or symmetry, in every human
group including Himba adults without formal education and French kindergartners. Baboons
showed no effect even after extensive training. A perceptual model of the visual system
captured the baboons, and a symbolic model based on exact Euclidean properties "closely
fitted human behavior" [@sablemeyer2021sensitivity] [Marr:A]. A follow-up specifies a
Logo-like geometric LoT that combines discrete numbers with continuous integration through
repetition, concatenation and embedding; encoding difficulty tracks MDL in it, with
additive complexity laws [@sablemeyer2022language] [Marr:C/A] (representational result
only). Congenitally blind adults show the effect by touch, where the symbolic model
outperformed a visual model [@adriano2025sensitivity] [Marr:A]. The effect is one pillar of
the hypothesis of several internal languages of thought, which places them in cortical
circuits distinct from the classical language areas [@dehaene2022symbols] [Marr:C/A/I]
(Chapter 07).

**Challenges and responses.** Note 07 recorded the human–baboon contrast as categorical;
note 17 shows that it is not, and this chapter follows note 17.

*Crows.* Schmidbauer, Hahn and Nieder trained two carrion crows on an intruder task with
arbitrary shapes, then tested five quadrilateral references. Both were above the 16.7%
chance level from the first trials (50% and 60% in the first 10), and detection increased
with regularity; the authors conclude that the effect was not learned and challenges "the
idea that intuitive shape geometry is uniquely human" [@schmidbauer2025crows] [Marr:A].
Note 17 records qualifications from the full text: every correct response was rewarded,
so "spontaneity" means above-chance first probe trials and no learning across blocks;
deviants were displaced by 75% of mean vertex distance against 33% for baboons; and no
model was fitted. A preprint re-analysis of the shared data found that the perceptual model
was always a significant predictor and the symbolic model never was; with perceptual
variance removed, geometry explained almost nothing (r^2^ = .01 and .03). The crows "mirror[ed]
baboon data rather than human data" [@sablemeyer2025response] [Marr:A]. No reply has
appeared, so the crow result does not yet establish symbolic geometry in a bird.

*Primates.* Dehaene's group found "a small contribution of the LoT representations in
baboons, though weaker than in humans" on slow-paced match-to-sample trials; longer looking
increased the symbolic predictor's effect in both species, and only humans used
self-pacing to look longer at complex shapes [@sablemeyer2026comparing] [Marr:A]. Li,
Cantlon, Piantadosi and colleagues found that four macaques and four baboons carried
reliable weights on a Euclidean model, comparable to preschoolers in the intruder version.
Rotated shapes roughly tripled those weights, which correlated 0.71 with a
rotation-invariant model of high-level visual cortex; the authors conclude that "what
appears to be symbolic representation may largely emerge from rotation-invariant
encoding" [@li2026continuity] [Marr:A].

*The diagnostic.* Both the original contrast and the crow re-analysis treat a perceptual
model's fit as the mark of a non-symbolic code. Yet vision networks trained on very large
image sets predict human performance on two quadrilateral tasks better than the symbolic
model, although they fall short on geometric drawings [@pajot2026neural] [Marr:A]. Model
comparison alone cannot separate symbolic from perceptual codes. The camp's best response
is diagnostics that do not reduce to model fit: the tactile effect in the blind
[@adriano2025sensitivity], additive MDL laws [@sablemeyer2022language], and a training
result. Baboons that learned to categorise perpendicularity and parallelism with novel
exemplars still showed no regularity effect, which suggests that recognising individual
properties is insufficient for compositional shape perception
[@dighierobrecht2026testing] [Marr:A]. That study is a single preprint.

The geometry evidence moves the contrast from syntax to a general disposition for
discrete, compositional encoding visible in elementary perception [Marr:C/A]. The linking
argument is that additive description-length laws and amodal transfer are properties of a
compositional code, whatever its carrier. The format claim survives; the uniqueness claim
becomes a difference in degree, spontaneity and use of time (Chapter 13).

**Open problem.** No crow study has used the full eleven-shape set with the 33% deviant,
and no non-human species has been tested by touch.

## 6. Reference in single calls: the presupposition of compositionality

**Thesis.** Listeners in several species represent what alarm calls are about at a level
above acoustics, but production is constrained and partly affective. Referential content
resides in listeners' representations, not in signallers' intentions, and this limits
what claims of compositional combination can show. [Marr:A]

Vervet monkeys give distinct alarm calls to leopards, eagles and pythons, and playbacks
without predators send them into trees, looking up or looking down respectively
[@seyfarth1980monkey]. Vervets that learned to ignore one unreliable signaller's call also
ignored an acoustically different call by the same individual with a similar referent,
but not one with a different referent [@cheney1988assessment]; Diana monkeys transferred
habituation by referent rather than acoustics [@zuberbuhler1999conceptual] [Marr:A].
Chicken aerial and ground alarm calls elicit the matching, predator-appropriate
behaviour without a predator [@evans1993meaning], meeting Macedonia and Evans's criteria of "functional
reference": production specific to a class of events, and a referent-appropriate response
without contextual cues [@macedonia1993variation] [Marr:A]. Meerkat calls encode urgency
by a general acoustic rule, but predator category "is not encoded in an obvious way"
[@manser2001acoustic]. Japanese tits give a call only on encountering a snake, and during
its playback they approached a stick moved in a snake-like way, but not otherwise: "a
call-evoked visual search image" [@suzuki2018alarm], also found in coal tits hearing the
Japanese tit call [@suzuki2020other] [Marr:A].

**Challenges and responses.** Wheeler and Fischer argue that the word-like reading of
functional reference has largely been abandoned and that the concept "has outlived its
usefulness and become a red herring" [@wheeler2012functionally]; others defend a revised
framework, and Wheeler and Fischer answer that the revision blurs it
[@townsend2013functionally; @scarantino2015contextually; @wheeler2015blurred] [Marr:C]. A
re-analysis including Cheney and Seyfarth found that vervet alarm types are well distinguished but
that some overlap with calls given in aggressive contexts; the calls "bear little
resemblance to human words" [@price2015vervets]
[Marr:A]. Fischer and Price argue that primate calls are largely innate and tied to
affective state, and that primates neither express nor comprehend communicative intent
[@fischer2017meaning]; Rendall, Owren and Ryan call the import of linguistic "meaning"
circular, and Seyfarth and colleagues reply that information, as reduction of uncertainty
in the recipient, is central [@rendall2009animal; @seyfarth2010central] [Marr:C].

What survives locates the semantic level in listeners: habituation transfer and
search-image priming show representations of referents that are not response tendencies
[@cheney1988assessment; @zuberbuhler1999conceptual; @suzuki2018alarm], and Cheney and
Seyfarth place rich structure in listeners rather than signallers
[@cheney2005constraints]. Two consequences follow for Section 7. If single calls are
affective or indexical, a "non-trivial" combination modulates a state or pointer and shows
structured interpretation by the listener, not composed symbols in the signal. And
referential tests of this kind should be a precondition for compositionality claims;
Japanese tits, where the search-image test was done, are the best-grounded case. Gallistel
frames the asymmetry: abstract representations are widespread, and what is unique to
humans is translating them "into a communicable symbol system of comparable
representational power" [@gallistel2011prelinguistic] [Marr:C]. The honeybee dance makes a
navigational vector communicable [@riley2005flight], but through a closed, analog mapping
with one content type (Chapter 03).

**Open problem.** No paradigm has tested whether a call's evoked referent can occupy
different roles (target to approach versus danger to avoid) depending on the combination.

## 7. Call combinations: combinatorial meaning without hierarchy

**Thesis.** Several bird and primate species combine meaningful calls under ordering
constraints and process some combinations as units. Nearly all cases fit trivial
compositionality; the best case, the Japanese tit ABC-D sequence, is a single binary
combination; and no case shows a combination that re-enters a larger one, meaning fixed by
hierarchy rather than order, or productivity beyond two units. [Marr:A]

Putty-nosed monkeys combine "pyow" and "hack" calls into sequences linked to predators and
group travel [@arnold2006semantic; @arnold2008meaningful]. Campbell's monkeys concatenate
six call types into context-specific sequences, add calls and recombine sequences
[@ouattara2009campbellsa], and an invariant suffix "-oo" broadens alarm meanings, which the
authors liken to suffixation [@ouattara2009campbellsb] [Marr:A]. A formal semantic analysis
of five monkey case studies found that "the syntax is in all clear cases simple and
finite-state", with nearly all concatenation analysable as conjunction; only the "-oo"
case may be compositional [@schlenker2016formala; @schlenker2014monkey] [Marr:C], a result
debated in open commentary [@rizzi2016monkey; @schlenker2016formalb].

Japanese tits combine "ABC" notes (scan for danger) and "D" notes (approach the caller);
receivers both scan and approach to ABC-D but rarely respond so to D-ABC
[@suzuki2016experimental], and they apply the same order to novel hybrids with another
species' recruitment call [@suzuki2017wild] [Marr:A]. In the strongest design, tits mobbed
when an alert–recruitment sequence came from one loudspeaker but not from two with the same
timing, which Suzuki and Matsumoto read as treating the sequence as one unit,
"core-Merge" [@suzuki2022experimental] [Marr:A]. Fujita introduced the term for Merge in its
simplest form, set formation without labelling [@fujita2009prospect] [Marr:C]. Pied
babblers respond most strongly to combined alert–recruitment "mobbing sequences"
[@engesser2016meaningful]. Wild chimpanzees combine "alarm-huus" and "waa-barks" to snakes
and look longer at artificial combinations than at either call [@leroux2023call]; a study
of 16 two-call combinations in 4,323 utterances from 53 wild chimpanzees reports four
mechanisms, compositional and non-compositional [@girardbuttoz2025versatile]; and Berthet, Surbeck and Townsend
report three non-trivially compositional bonobo combinations [@berthet2025extensive]
[Marr:A]. A preprint adapting the tit design to six captive chimpanzees found faster
responses to single-source sequences [@lefur2026nontrivial]. Outside vocal signals,
rhesus macaques combined a learned negation symbol with novel images ("not a dog")
[@antoun2026processing], whereas baboons failed to generalise cue-plus-sample matching
rules beyond memorised combinations [@reboul2025testing] [Marr:A].

**Table 2. Call-combination cases against Table 1.**

| Case | Processed as a unit | Non-trivial meaning | Re-enters a larger combination | Status |
|------|---------------------|---------------------|--------------------------------|--------|
| Campbell's monkey "-oo" | Not tested | Possibly | No | Mostly conjunctive [@schlenker2016formala] |
| Japanese tit ABC-D | Yes (one vs two speakers) | Disputed | No | "Important exception" [@schlenker2023abcd]; core-Merge contested [@beckers2024evidence] |
| Pied babbler mobbing sequence | Not tested | Not shown | No | Separate-utterance reading open [@schlenker2023abcd] |
| Chimpanzee alarm-huu + waa-bark | Preprint, n = 6 | Not shown | No | Contested [@schlenker2024minimal] |
| Bonobo combinations | Not tested | Claimed for three | No | Not significant on re-analysis [@wartel2026structure] |
| Macaque visual negation | Yes | Operator + argument | Not tested | Single study [@antoun2026processing] |

**Challenges and responses.** *Biolinguists* argue that meaning in language depends on
hierarchical structure, with order ancillary, so the tit findings are "quite unlike what
we find in human language" [@bolhuis2018meaningful] [Marr:C]. Suzuki, Wheatcroft and
Griesser replied that this demands more than the standard definition of compositionality,
and Townsend and colleagues argued that beneath human syntax lies "an extensive layer of
nonproductive, nonhierarchical syntax" comparable with animal combinations; Bolhuis and
colleagues answered both [@suzuki2018call; @townsend2018compositionality;
@bolhuis2018slings]. Beckers and colleagues argue that concatenated distinctive
vocalisations explain the core-Merge result and that Merge generates unbounded hierarchy
rather than combining two calls [@beckers2024evidence]. Suzuki and Matsumoto replied that
core-Merge means combining two words into a single unit [@suzuki2024commentary], a reply
first posted as a preprint [@suzuki2024evidence], and Huybregts and colleagues called the notion
"incoherent" and "arbitrary and stipulatory" [@huybregts2024response] [Marr:C].

*Formal semanticists* find that, with "one important exception (Japanese tit ABC-D
sequences)", arguments for animal syntax "remain ambiguous", since each call can be read as
a separate utterance [@schlenker2023abcd]. For ABC-D itself, "Minimal Compositionality"
(something licenses both alert and recruitment, bound across the parts) competes with
"Bird Implicatures" (ABC-D need only be more informative than ABC or D), and no explicit
rule deriving ABC-D's meaning had been proposed [@schlenker2024minimal] [Marr:C]. Klinedinst
adds that human compositionality is shown by systematic form–meaning correspondence and
understanding of novel expressions; animal combinations may be stored whole or be two
utterances, no general rule maps parts to wholes, and too few are known to argue from
systematicity [@klinedinst2025compositionality] [Marr:C].

*Statistical re-analysis* challenges the bonobo result. Berthet and colleagues' pipeline
found "significant" relationships in 34.5–84.3% of simulations on randomised data, and a
permutation test respecting the repeated-measures structure gave a non-significant result
on the original data (p = 0.26) [@wartel2026structure] [Marr:A]. No reply has appeared.

Pro-continuity reviews redefine syntax functionally, as principles for combining
meaning-bearing units [@engesser2019combinatoriality; @suzuki2019animal; @suzuki2020syntax],
and Zuberbühler, a leading field researcher, summarises "sometimes compositional features, but no evidence for generativity
or hierarchical structure" [@zuberbuhler2020syntax] [Marr:C/A]. *Honesty note.* The
one-versus-two-speaker experiment is well designed, and a sceptical semanticist treats it
as the exception [@schlenker2023abcd]. The defensible symbolic position is not that no
animal combines meanings but that no animal combination has been shown to be hierarchical,
recursive or productive beyond two units [Marr:C]. Even established non-trivial
modification would be one application of a combining operation, not recursive Merge.

**Open problem.** No study has tested whether a call combination embedded in a larger
combination changes meaning as a hierarchical rule predicts.

## 8. Language-trained animals: reference and flat role structure without constituency

**Thesis.** Ape production failed as evidence of sentence construction. Comprehension in
a bonobo, two dolphins, a sea lion and possibly one dog shows arbitrary reference and
role–filler independence over flat templates of fixed arity. No language-trained animal
has shown hierarchical constituency or productive combination. [Marr:A]

This corrects note 07, which said that no comparative paradigm "yet tests" role–filler
independence. Note 17 shows that reversible relational instructions have tested it since
1984 and that animals pass at the level of a flat template; what is untested is role–filler
independence within embeddable structure. The chapter follows note 17.

**Apes.** Washoe was taught signs of American Sign Language and used them in combination
[@gardner1969teaching]; Sarah was trained on plastic tokens for objects, actions and
relations [@premack1971language]. Terrace and colleagues analysed more than 19,000 multisign
utterances of the chimpanzee Nim; positional regularities suggested structure, but
videotape analysis showed that most utterances were prompted by the teacher's preceding
utterance [@terrace1979ape; @seidenberg1979signing] [Marr:A]. Yang's productivity test compares the
proportion of words combining with more than one partner with what an independent
combination rule predicts. Children's early determiner–noun combinations matched the rule
(concordance 0.977); Nim's fell "considerably below the expected diversity of a rule-based
system" (p < 0.004) [@yang2013ontogeny] [Marr:C/A]. The method links levels explicitly: a
computational hypothesis yields a quantitative prediction about produced forms.

Seidenberg and Petitto argued that bonobo lexigram use was instrumental requesting
("manding"); Savage-Rumbaugh replied that the bonobos understood spoken words, used
lexigrams for absent referents and learned by observation
[@seidenberg1987communication; @savagerumbaugh1987communication]. An instrumental account
predicts no transfer to untrained combinations, and the comprehension data refute it.
Given the same 660 novel spoken requests, the 8-year-old bonobo Kanzi and the 2-year-old
child Alia both understood novel requests and did as well on requests that reversed word
order as on others; Kanzi was more accurate on what the authors call "word recursion", the
child on "the conjunctive" [@savagerumbaugh1993language] [Marr:A]. In production, Kanzi
followed learned and invented ordering rules in lexigram-plus-gesture combinations
[@greenfield1990grammatical]. Truswell's re-analysis targets coordinated noun phrases ("the X and the Y"),
whose conjuncts must form one constituent. Kanzi was correct on 4 of 18 (22.2%, against
71.5% overall; p = 1.1 × 10^-5^), ignoring one conjunct on the rest; Alia was correct on 13
of 19 (68.4%), a significant difference (p = 0.008). Truswell excluded 8 of 26 trials,
mostly scored correct by the original authors, on whose figures (7 of 21 against 12 of 21)
the difference is not significant [@truswell2017dendrophobia] [Marr:A]. Truswell calls
Kanzi "dendrophobic" and modifies dendrophilia: infants show no initial preference for the
hierarchy but acquire it when the evidence requires, whereas Kanzi had not by age 8. He
concludes that species differences "appear to be a matter of degree"
[@truswell2017dendrophobia; @fitch2014computational] [Marr:A]. Note 17 infers that the
ape's limit concerns what can be *acquired*, not only learning speed; one bonobo cannot
show whether that limit is categorical.

**Marine mammals.** Herman and colleagues trained two bottlenose dolphins on artificial
languages: Akeakamai a gestural language with an inverse grammar, Phoenix an acoustic one
read left to right. The dolphins distinguished "take the ball to the hoop" from "take the
hoop to the ball" and understood novel sentences of up to five words
[@herman1984comprehension; @herman2010laboratory] [Marr:A]. Because the same object names
served as transported object and destination with the role fixed by order, this tests
role–filler independence directly. Akeakamai rarely rejected anomalous strings containing
a grammatical subset, even of non-adjacent gestures: PERSON BALL HOOP FETCH has no parse
but contains grammatical three-item subsequences [@herman1993responses] [Marr:A]. A
memorised list of strings cannot extract non-adjacent units, so this is the strongest
evidence that a trained animal parses rather than matches. She also reported whether a
named object was present, and interpreted untrained sequences of human points by her
language's inverse rule [@herman2010laboratory]. Schusterman and Gisiner argued that
dolphins and sea lions rely on two phrase-structure rules and three learned skills,
including conditional sequential discrimination [@schusterman1988artificial]; Herman
defended the syntactic reading [@herman1988language; @herman1999dolphin]. The sea lion
Rocky's own responses to reordered, deleted or added signs showed sequential conditional
relations between sign classes and *hierarchical* conditional relations between subsets of
signs [@gisiner1992sequence] [Marr:A].

*Equivalence classes as target.* Another sea lion, Rio, formed stimulus equivalence
classes and transferred functions among members in 28 of 30 tests, and Schusterman and
Kastak relate such substitutability to referential communication
[@schusterman1993california; @schusterman1998functional]. Equivalence classes are symmetric
and unordered and cannot encode which member is theme and which goal; the dolphins and
Rocky discriminated exactly that [Marr:A].

**Dogs and a parrot.** The border collie Rico knew over 200 labels and selected novel items
by exclusion [@kaminski2004word]; critics asked whether these were words rather than
sound–action associations and raised novelty preference, and the authors replied
[@bloom2004dog; @markman2004word; @fischer2004pluralistic]. A Yorkshire terrier passed
exclusion tests but failed a true mapping test [@griebel2012vocabulary] [Marr:A]. Chaser
learned 1,022 names, with names and commands shown to carry separate meanings
[@pilley2011border; @ramos2012twoitem], and a later study's abstract reports reversal tests
such as "to ball take Frisbee" versus "to Frisbee take ball" [@pilley2013border] [Marr:A];
it is the only dog design requiring role assignment and rests on one dog. Sofia handled
reversed term order but was correct on only 3 of 10 requests for each of two untrained
combinations [@ramos2012twoitem]. One border collie extended names by size and texture, not
shape [@vanderzee2012word]; "gifted" dogs learned names socially but not by exclusion,
learned by overhearing and extended labels by function
[@fugazza2021rapid; @dror2026dogs; @fugazza2025dogs] [Marr:A]. Dogs show an N400-like brain
response to mismatching object words [@boros2024neural] [Marr:I/A]; the inference to an
activated representation of the referent rests on the analogy with human N400 work. Dog
word learning supports reference, not syntax. Pepperberg's Grey parrot Alex named the
dimension on which objects were the same or different, and answered conjunctive questions
("What colour is the [object of this shape and material]?") on 76.5% of trials
[@pepperberg1987acquisition; @pepperberg1992proficient; @pepperberg1999alex] [Marr:A]: binding
of values to dimensions, a distinct form of role structure. Kako's evaluation of Alex, the
dolphins and Kanzi drew replies from all three groups
[@pepperberg1999rethinking; @herman1999dolphin; @shanker1999kanzi; @kako1999response].

**Table 3. Language-trained animals against Table 1.**

| Animal | Shown | Not shown |
|--------|-------|-----------|
| Nim (chimpanzee) | Positional regularities | Productivity; non-imitative production |
| Kanzi (bonobo) | Reference; role assignment by word order | Coordinated-phrase constituency |
| Akeakamai, Phoenix (dolphins) | Role–filler independence; non-adjacent units in anomalies | Embedding of a relational phrase |
| Rocky (sea lion) | Sequential and hierarchical conditional relations | Embedding of a relational phrase |
| Chaser (dog) | Reference; separate names and commands; possibly roles | Independent replication of role reversals |
| Alex (parrot) | Dimension–value binding | Role reversal; embedding |

**Open problem.** No trained animal has been tested on an instruction whose argument is a
relational phrase ("take [the ball that is at the hoop] to the surfboard"), and the dolphin
paradigm has no modern replication; its subjects are dead [@herman2010laboratory].

## 9. Role structure in the wild: primate and corvid social knowledge

**Thesis.** Untrained playback experiments show that baboons, chimpanzees and ravens bind
known individuals to relational roles, and that baboons classify others on two levels at
once. Reuse of the structure outside the social domain is undocumented, and its format is
unsettled. [Marr:A]

Female baboons responded more strongly to sequences in which a lower-ranking female
apparently grunted and a higher-ranking female answered with fear barks than to a control
made causally consistent by adding grunts from a third, dominant female (note 17 corrects
the usual description of this control) [@cheney1995responses] [Marr:A]. Baboons responded
more strongly to simulated rank reversals between families than within them, classifying
others by rank and kinship at once [@bergman2003hierarchical]. Males ranked above two
rivals discriminated loud-call contests by the rivals' rank distance; lower-ranked males
did not [@kitchen2005male]. Chimpanzees looked longer at scream sequences that violated
dominance relations, although these were acoustically less salient
[@slocombe2010chimpanzees], and ravens discriminated rank-violating interactions in their own
and a neighbouring group [@massen2014ravens] [Marr:A]. In the role-swap designs the response
depends on which filler is bound to which role relative to a stored order; in the
two-level design it depends on the fillers' structural position, not the acoustics.

Seyfarth, Cheney and Bergman describe this knowledge as "hierarchically structured,
open-ended, rule-governed, and independent of sensory modality" and propose that language
mechanisms evolved from it [@seyfarth2005primate] [Marr:C/A]. Cheney and Seyfarth contrast
constrained production with listeners' representations that are "referential, discretely
coded, hierarchically structured, rule-governed, and propositional"
[@cheney2005constraints; @cheney2007baboon; @seyfarth2014evolution; @seyfarth2017precursors]
[Marr:C]. Humans and great apes follow agent–patient relations in videos with similar
gaze, unlike 6-month-old infants, and prefer animate agents
[@wilson2022evolutionary; @wilson2024humans; @brocard2024universal] [Marr:A]; Gallistel holds
that vertebrate action representations take predicate–argument form
[@gallistel2011prelinguistic] [Marr:C].

**Challenges and responses.** *Equivalence classes as target.* Substitutable classes
[@schusterman1998functional] cannot produce the two-level asymmetry, because within- and
between-family reversals involve members of the same classes and differ only in ordered
position [@bergman2003hierarchical]; this is note 17's inference, not a published exchange.
*Domain restriction.* Penn, Holyoak and Povinelli hold that animals lack role-governed
relational structure recombined across domains [@penn2008darwinsa] [Marr:C] (Chapter 04).
Note 17 qualifies earlier notes: within-domain role binding is documented in three wild
species and in trained marine mammals and a bonobo, but no study shows a baboon applying
its rank-and-kin schema to non-social stimuli. The thesis survives as a claim about
spontaneous use, not about the availability of role binding, since trained dolphins bind
arbitrary symbols for arbitrary objects to roles. *Format.* Camp groups Cheney and
Seyfarth's properties into three clusters, questions whether they establish a language of
baboon thought, and argues that formats neither imagistic nor linguistic have been
neglected [@camp2009language; @camp2007thinking] [Marr:A]. The data establish
role-sensitive, hierarchical structure, not that it is sentence-like rather than a tree or
table of fixed arity (Chapter 13). Across Sections 8 and 9, role–filler independence over
flat structures is shared; recursively re-enterable constituency is not demonstrated in
any animal [Marr:A].

**Open problem.** No study tests whether baboons learn an arbitrary non-social two-level
ordering faster when it mirrors their rank-and-kin schema.

## 10. Is Merge uniquely human?

**Thesis.** No study refutes the claim that only humans generate unbounded hierarchical
structure over meaning-bearing units by recursive Merge. Three auxiliary claims have
weakened: a sharp regular/supra-regular boundary, a uniquely human tract, and a
categorical geometric signature. The core claim survives partly because it is defined
where sequence data cannot reach. [Marr:C]

Hauser, Chomsky and Fitch proposed that the narrow faculty of language may consist only of
recursion and the interface mappings, and that comparative data should test which
components are shared [@hauser2002faculty; @fitch2005evolution]; Pinker and Jackendoff
argued that much more of language is special to humans [@pinker2005faculty] [Marr:C].
Berwick and Chomsky reduce the core of language to Merge plus interface mappings, treat
language as primarily an instrument of thought, ascribe its computational system to a
recent, slight rewiring of the brain, and treat birdsong as relevant only to
externalisation [@berwick2016only; @studdertkennedy2017beginning]; Bolhuis and
colleagues argue that the faculty probably emerged some 70,000–100,000 years ago and has
not changed since [@bolhuis2014language]
[Marr:C]. The neural pillar has softened. The human arcuate fasciculus has a temporal-lobe
projection "much smaller or absent" in chimpanzees and macaques [@rilling2008evolution],
but post-mortem imaging shows a direct, weaker chimpanzee connection to the middle temporal
gyrus, suggesting gradual strengthening [@becker2025long] [Marr:I]. If the innovation is
computational, a quantitative tract difference is consistent with it; but the finding
removes an argument for saltational origin, and no symbolic-camp reply has appeared.

The evidence supports four graded conclusions:

1. For an operation that composes meaningful units into recursively reusable hierarchical
   objects, there is no positive evidence in any non-human species: call combinations are
   single binary combinations, and hierarchy-like sequences carry no composed meaning.
   [Marr:C]
2. For recursion over non-meaningful tokens, human exclusivity is in trouble at the level
   of trained capacity but survives as spontaneous disposition, learning efficiency and
   compression [@fitch2014computational; @jiang2018production; @zhang2022working], and
   whether the trained successes are recursive is unresolved. [Marr:A]
3. Role–filler independence over flat templates is shared; re-enterable hierarchical
   constituency is not shown in any animal
   [@truswell2017dendrophobia; @herman1984comprehension; @bergman2003hierarchical]. [Marr:A]
4. Because recursion in Watumull and colleagues' sense is a property of the generative
   function, conclusion 2 does not bear directly on a claim about the generative procedure
   of the language faculty [@watumull2014recursion]. [Marr:C]

**Table 4. Positions on the human–animal difference.**

| Position | Locus of the difference | Grain | Sources |
|----------|-------------------------|-------|---------|
| Single operation | Merge plus interfaces; recent innovation | Categorical | [@berwick2016only; @bolhuis2018meaningful] |
| Dendrophilia | Propensity to infer trees; neural stack | Graded | [@fitch2014computational] |
| Modified dendrophilia | Acquiring hierarchy when evidence requires | Degree, with an acquisition limit in apes | [@truswell2017dendrophobia] |
| Several languages of thought | Recursive symbolic codes for geometry, number, sequences | Proposed as categorical; graded on recent data | [@dehaene2022symbols; @sablemeyer2026comparing] |
| Social precursors | Shared social knowledge; difference in production and mentalising | Graded | [@seyfarth2005primate; @cheney2005constraints] |
| Communicable power | Externalising private symbols with comparable power | Categorical, in externalisation | [@gallistel2011prelinguistic] |
| Compositional continuity | Shared non-hierarchical layer of syntax | Graded | [@townsend2018compositionality; @suzuki2018call] |
| Bounded hierarchy | Bounded hierarchy as precursor | Graded | [@palazzolo2025bounded] |

**Challenges and responses.** The training results favour Fitch's graded framing for
sequence processing [@jiang2018production; @ferrigno2020recursive], while Truswell's
re-analysis places the bonobo's limit in what is acquired [@truswell2017dendrophobia].
Dehaene and colleagues and Berwick and Chomsky both predict non-human failure at
spontaneous symbolic compression but differ on whether geometry needs language-specific
Merge [@dehaene2022symbols; @berwick2016only] (Chapter 07; Chapter 13). Palazzolo argues
that both the "unbounded hierarchy" and "compositional semantics" frameworks face problems
[@palazzolo2025bounded] [Marr:C]. The deepest difficulty is evidential: if recursion is a
property of the generative function, behavioural sequence tasks can neither refute nor
confirm uniqueness. Fitch, Dehaene and colleagues answer that recursion can be
operationalised as generalisation of self-embedding beyond trained depth
[@fitch2010three; @dehaene2015neural; @lakretz2021recursive] [Marr:C/A]. That
operationalisation is the bridge from the computational claim to comparative data, and its
test has not been run in any animal.

**Open problem.** No paradigm yet combines structure-dependent composition of
meaning-bearing units, generalisation to unseen depths and role–filler independence within
embedded constituents. The nearest candidates, macaque negation [@antoun2026processing] and
marine-mammal relational instructions [@herman1984comprehension], have not been extended to
embedding.

## Summary

- Discriminating A^n^B^n^ from (AB)^n^, producing nested outputs, ordering two calls and
  conjoining their meanings are weaker than hierarchy, recursion, syntax and non-trivial
  composition respectively; most disputed claims of animal syntax rest on this
  conflation. [Marr:C]
- Discrimination-based AGL has shown no supra-regular competence in any non-human species,
  and its human baseline was often met by counting or distributional cues; surviving animal
  abilities lie at or below the regular level. [Marr:A]
- Trained macaques, baboons and crows produce or anticipate mirror and centre-embedded
  sequences within the trained depth; humans differ in speed, spontaneity, chunking and
  compression; whether the animal successes are recursive is untested beyond trained
  depth. [Marr:A]
- The human geometric regularity effect is robust across cultures, ages and modalities.
  In baboons it is absent in the intruder task but weakly present at slow presentation,
  in monkeys it is graded and partly explained by rotation invariance, and in two crows it
  is contested. [Marr:A]
- Animals combine meaningful calls under ordering constraints, and Japanese tits process
  one sequence as a unit, but no combination is shown to be hierarchical, recursive or
  productive beyond two units. [Marr:A]
- Trained dolphins, a sea lion and a bonobo, and wild baboons, chimpanzees and ravens, show
  role–filler independence over flat structures; no animal shows hierarchical
  constituency, and ape production is not productive. [Marr:A]
- The uniqueness of Merge over meaning-bearing units is unrefuted, but its auxiliary claims
  have weakened and the core claim is partly protected by its definition. [Marr:C]

## Open questions

- Can an animal trained on centre-embedded sequences of depth 2 produce correctly paired
  sequences of depth 4 or more with novel tokens, above what bounded-memory models fitted to
  its training data predict?
- In macaques that produce mirror sequences, do prefrontal population codes show
  last-in, first-out organisation, or an item-by-position code that fails beyond trained
  lengths? (Chapter 08)
- When ABC-D is followed by a third meaningful call, do Japanese tits respond as a
  hierarchical or a flat combination rule predicts, and do their responses to ABC-D under
  conflicting context cues match Minimal Compositionality or Bird Implicatures?
- Does bonobo non-trivial compositionality survive a pre-registered, dependence-respecting
  permutation analysis on new data and playback tests of the candidate combinations?
- Can a dolphin, sea lion, bonobo or gifted dog interpret an instruction whose argument is an
  embedded relational phrase with novel fillers, while succeeding on matched flat controls?
- Can macaques apply a learned negation operator to an already composed expression ("not
  (red and square)")?
- Do crows show a geometric regularity effect with the full eleven-shape set and the 33%
  deviant, with variance explained by a symbolic model beyond a perceptual one, and does any
  non-human species show the effect by touch?
- Do baboons learn an arbitrary non-social two-level ordering faster when it mirrors their
  rank-and-kin structure?
