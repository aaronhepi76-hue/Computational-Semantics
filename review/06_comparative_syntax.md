---
title: "Sequence, recursion and syntax across species"
chapter: "06"
status: reviewed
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
relational roles, but only within structures of fixed arity (a fixed number of argument
slots) and fixed depth: no result shows a composed unit re-entering a further combination
of the same kind. Fourth, the strong uniqueness claim survives, partly because it is
defined at a level that behavioural sequence tasks cannot reach. The chapter draws on
note 07 and on gap note 17, which adds direct tests of reference and role structure and
updates the geometric evidence. Where note 17 corrects note 07, the chapter follows
note 17 and says so.

## 1. A ladder of structural properties

**Thesis.** Claims of animal "syntax" can be judged only against a graded set of
structural properties, each with a diagnostic that weaker properties fail. Most disputes
in this literature are about which rung a result reaches. [Marr:C]

Formal language theory orders rule systems by generative power: finite-state (regular)
grammars; context-free grammars, recognisable by a finite-state machine with a stack (a
push-down automaton); and context-sensitive grammars. A pattern is *supra-regular* if no
finite-state grammar generates it. Artificial grammar learning (AGL)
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
The pairing requirement is the link between levels: it turns a property of the grammar
(nested dependency) into a behavioural signature of the process that must track it.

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
to roles. It does not require hierarchical constituency (sub-units grouped as one unit,
such as a coordinated noun phrase) [Marr:C/A].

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
familiarisation strings explains it [@beckers2012birdsong]. A later audit of a sample of
animal AGL studies that used sounds as tokens and claimed or suggested rule learning found
that in every stimulus set, grammatical test strings resembled training strings more than
ungrammatical ones did: acoustic confounds are "a blind spot" of the field
[@beckers2017animals] [Marr:A]. In a visual task with
simultaneous presentation, kea and pigeons failed tests with strings that violated the
element-count rule, whereas humans passed [@stobbe2012visual] [Marr:A]. Ten Cate and
Okanoya concluded that natural animal vocal sequences are no more complex than
probabilistic finite-state grammars [Marr:C] and that AGL gives no strong evidence for
rules beyond finite-state [@tencate2012revisiting] [Marr:A].

Two positive results survive. Budgerigars categorised XYX and XXY strings of novel element
types by structure, whereas zebra finches used the positions of familiar elements
[@spierings2016budgerigars]. Marmosets, chimpanzees and humans all generalised grammars
with non-adjacent dependencies (one element predicting another across intervening
elements) and detected violations, which the authors read as an
ancestral capacity at least about 40 million years old [@watson2020nonadjacent] [Marr:A].
Rawski, Idsardi and Heinz replied that the results are also consistent with the
non-adjacent dependencies of phonology, a subset of those in syntax; Watson and colleagues
answered that their aim was the more basic capacity, and that the objection assumes that
language processing is necessarily hierarchical [@rawski2021comment; @watson2021reply]
[Marr:C/A]. Both results show abstraction over variables (Chapter 04), but neither reaches
the supra-regular rung of Table 1 [Marr:A].

In human imaging, violations of both a local-transition grammar and a hierarchical grammar
engaged the left frontal operculum, and only violations of the hierarchical grammar also
engaged Broca's area [@friederici2006brain]; a grammar that builds hierarchy from category
relations engages Brodmann area 44 and the posterior superior temporal gyrus more than
A^n^B^n^, which its authors call a "nested associating grammar" [@chen2021hierarchical]
[Marr:I]. The inference from such contrasts to an algorithmic distinction holds only if
the contrasting grammar requires hierarchical structure building, which is why the second
study replaced A^n^B^n^ (Chapter 02).

**Challenges and responses.** Perruchet and Rey called the Chomsky-hierarchy framework "a
conceptual dead end" for comparative work [@perruchet2005mastery]. The symbolic camp kept
the hypothesis and tightened the criteria: pairing rather than counts
[@corballis2007recursion; @ojima2014nonhierarchical], with the further point that AGL
cannot reach recursion at the computational level [@lobina2011recursion;
@watumull2014recursion]. The camp should also register ten Cate's warning that the
evidence is equally "insufficient to arrive at firm conclusions concerning the limitations
of animal grammatical abilities" [@tencate2017assessing] [Marr:A].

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
syntax" [@berwick2011songs; @berwick2012bird] [Marr:C]. Auditory-vocal learning is shared
with distantly related songbirds but not with apes, so birdsong mainly illuminates the
channel through which language is externalised [@berwick2012bird] [Marr:C/I]. The link
between levels is an argument from convergence: shared vocal-learning circuitry is
evidence about externalisation, not about the system that builds structure. Bolhuis and
colleagues accept "remarkable behavioral and neural parallels" between songbird and infant
vocal imitation while holding that there is "no convincing evidence of syntax-determined
meaning in nonhuman animals" [@bolhuis2018meaningful], and a recent avian review's terms
"sequential syntax" and "dialectical syntax" tacitly concede that song syntax is not
semantic [@wolverton2024syntax] [Marr:C].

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
the same ("repeat") or reverse ("mirror") order, two grammars the authors class as
supra-regular. Trained on repeat and mirror sequences of lengths 2 and 3 only, on a
subset of the sequence patterns, both monkeys produced mirror sequences above chance on
novel sequences, on untrained length-4 sequences and on new layouts. Length 5 was tested
in one monkey only, which transferred to it; the same monkey alone was trained on
sequences that combine two abstract rules ("next" and "mirror") and generalised them to
untrained shapes. The full six-item sequence was trained, not generalised. The transfer
tests have limits: every test trial was rewarded, which allowed improvement across blocks
during the tests, chance was set at 1/24 for length 4 (a baseline the authors call
conservative), and the main text gives no accuracy figure for the first day of length-4
transfer. Length 4 was trained only after all the transfer tests, about 10,000 trials per
monkey according to the Methods. Learning was slow: the monkeys "received thousands
(10,000 to 25,000) of training trials before their performance ranged around 60% correct
on length-4 sequences". The paper does not say which trials that range counts. The
roughly 60% level therefore describes performance after the later length-4 training, and
if the count is cumulative, only an unknown part of it preceded the transfer tests. Even
after that training the monkeys' accuracy declined linearly with ordinal position, with
primacy and recency effects, whereas most children aged 5–6 learned after five
demonstrations and chunked length-4 sequences into two groups of two. The authors
conclude that supra-regular grammars are "accessible to nonhuman primates through
extensive training" and that human uniqueness "may lie in the speed and learning
strategy" [@jiang2018production; @fitch2018biolinguistics] [Marr:A]. Fourteen Guinea
baboons slowed at violations of a context-free mirror grammar but not of a
context-sensitive repeat grammar; humans were sensitive to both [@malassis2020baboons]
[Marr:A].

The bracket paradigm tests transfer. Ferrigno and colleagues trained bracket-like pairs on
lists ambiguous between centre-embedded and other orders, then tested novel pairs. US
adults, Tsimane' adults without formal schooling in mathematics or reading, and US
children aged 3–5 induced centre-embedding spontaneously; three rhesus macaques did so only
after additional exposure, after which two produced significantly more centre-embedded
than crossed responses. The authors conclude that "the capacity itself is not unique to
humans" [@ferrigno2020recursive] [Marr:A]. Two carrion crows transferred centre-embedded
structure to never-seen pairings, "on par with" children aged 3–4 and better than macaques
on first exposure. The authors then raised the depth from two to three bracket pairs, but
trained the crows on three-pair lists before testing them on novel three-pair
combinations; centre-embedded sequences were then the most frequent classified response
(about 43% of completed sequences, far above a chance level under 1%, against about 1%
crossed and no tail-embedded ones). The authors say they "shied away" from testing deeper
nesting than trained, because even human children struggle to generalise spontaneously to
deeper centre-embedded structures, so transfer beyond the trained depth was not tested
[@liao2022recursive] [Marr:A]. A pooled
reanalysis, online in
October 2026, combined these data with new data across ages, populations and species. It
found evidence of hierarchical reasoning across ages and species, with much individual and
cross-population variation: most consistent in adults, graded in children and non-humans
according to task complexity and stimulus type. The authors describe it
as a flexible ability rather than "an all-or-none capability" [@dedhe2026flexibility]
[Marr:A].

**Associative accounts as targets.** Rey, Perruchet and Fagot proposed that
centre-embedded orders in baboons are a by-product of paired-associate learning and memory
limits [@rey2012centreembedded], and Rey and Fagot extended this to the crows
[@rey2023associative]; Poletiek, Fitz and Bocanegra likewise read the baboon pattern as a
trained association plus a recency bias, with unclear bearing on syntax
[@poletiek2016baboons]. Such accounts may fit the baboons' response order after pair
training, but the refutation, which targets the transfer results in macaques and crows,
is that "the transfer of the abstract center-embedded
structure without prior exposure to the stimuli used" is not explained by association
[@ferrigno2020recursive]. In human adults, relational information drives recursive
generation across novel depths, which associative chaining does not predict
[@dedhe2023cognitive] [Marr:A].

**Challenges and responses.** The symbolic camp's own objection targets the continuity
claim. Lakretz and Dehaene argue, in a preprint, that recurrent networks can pass the
bracket task with non-recursive mechanisms and then fail at deeper embedding than trained,
and that a sequence-memory model gives a second non-recursive account of the monkey data
[@lakretz2021recursive] [Marr:A]. The point is not that networks model cognition, but that
success within the trained depth does not diagnose recursion. The continuity side cites
the crows' centre-embedded responses to novel combinations at the raised depth of three
pairs, a depth on which they had been trained [@liao2022recursive], the pooled evidence
[@dedhe2026flexibility] and, most directly, the macaques' above-chance transfer from
trained lengths 2 and 3 to untrained length 4 in both monkeys and length 5 in the one
monkey tested, before any length-4 training [@jiang2018production] [Marr:A]. The crow study
did not test beyond the trained depth, the pooled reanalysis reports no test of
generalisation far beyond it (its abstract describes none, and the notes record that test
as not yet run) [corrected by verifier], and the macaques went one item
beyond it (two in one monkey); on this chapter's reading, that falls short of the depths
needed to separate a stack-like procedure from bounded sequence memory. Jiang and
colleagues add their own scope limit, on grammar class rather than depth: the two
grammars they tested "may be accommodated by a simple 'stack'", a memory that stores
items in sequential order and operates in two retrieval modes, and whether monkeys can
learn "more complex supra-regular grammars remains to be tested" [@jiang2018production]
[Marr:A].

The human signature lies in strategy. In a common spatial-sequence task, only humans of
every age spontaneously extracted the spatial relations between consecutive items and
chunked sequences, and monkeys did not detect these relations even after extensive
training; a conjunctive item-by-position code fitted the monkeys [@zhang2022working]
[Marr:A]. Human memory for binary and spatial sequences tracks their minimal description
length (MDL, the length of the shortest generating program) in a proposed LoT with
primitives for repetition, alternation and nesting [@planton2021theory; @alroumi2021mental]
[Marr:A]. Dehaene and colleagues add that non-human primate data were captured by "simpler
nonsymbolic models" [@dehaene2022symbols] [Marr:A]; note 17 shows this is now too strong
for geometry (Section 5). In imaging of untrained macaques and humans, both species
represented the number of tones and their repetition pattern separately, but only humans
coded the two jointly, in inferior frontal and superior temporal regions that in the left
hemisphere coincided with language areas [@wang2015representation] [Marr:I]. The inference
from this to an algorithmic claim, a human circuit that codes linguistic and non-linguistic
sequences in one format, holds only if the joint coding can be shown to carry structure
rather than co-activation.

Natural vocal sequences have also been called recursive. Bornean orangutan long calls nest
isochronous sequences inside isochronous sequences, "in the absence of syntax, semantics,
phonology, or music" [@lameira2024recursive], with three nested levels proposed in
Sumatran alarm calls [@degregorio2025thirdorder] [Marr:A]. A 2026 preprint reports parts
of bonobo, olive colobus and marmoset call sequences "most likely generated by
supra-regular recursive grammars" [@nitschke2026supraregular] [Marr:C]. No published reply
to these claims was found [corrected by verifier]. By the criteria of Section 1, this chapter infers that nested
rhythm without composition of meaning is self-similar timing, not Merge, and that a model
comparison must exclude bounded-memory regular grammars before it bears on hierarchy
[Marr:C].

**Open problem.** No animal has been tested on embedding depths well beyond training, the
only behavioural test that separates a stack-like procedure from bounded memory, and no
neural recording of recursion-like sequence generation in an animal exists (Chapter 08).

## 5. Geometric regularity: from categorical signature to graded human advantage

**Thesis.** Humans in every population tested find intruders more easily among regular
shapes, which Dehaene's group takes as the mark of a discrete, compositional shape code.
The claim that the effect is absent in other animals, "a putative signature of human
singularity", must become a graded human advantage, and the model-comparison diagnostic
used to classify codes is under strain. [Marr:A]

Sablé-Meyer and colleagues asked participants to find the odd one among six
quadrilaterals. Although every intruder was made by the same vertex displacement,
detection was much easier with right angles, parallel sides or symmetry, in every human
group including Himba adults without formal education and French kindergartners. Baboons
showed no effect even after extensive training. Convolutional neural networks (CNNs),
used as perceptual models, captured the baboons but not the human effect, and a symbolic
model based on exact Euclidean properties "closely fitted human behavior"; the authors
offer the effect as "a putative signature of human singularity"
[@sablemeyer2021sensitivity] [Marr:A]. A follow-up specifies a
Logo-like geometric LoT that combines discrete numbers with continuous integration through
repetition, concatenation and embedding; encoding difficulty tracks MDL in it, with
additive complexity laws [@sablemeyer2022language] [Marr:C/A] (representational result
only). The levels are linked because a processing measure (difficulty) tracks a property
of the proposed code (description length). Congenitally blind adults show the effect by
touch, where the symbolic model outperformed a visual model [@adriano2025sensitivity]
[Marr:A]. The effect is one pillar of
the hypothesis of several internal languages of thought, which places them in cortical
circuits distinct from the classical language areas [@dehaene2022symbols] [Marr:C/A/I]
(Chapter 07); its implementational clause rests on MDL in the proposed languages also
predicting brain activity, not only behaviour.

**Challenges and responses.** Note 07 recorded the contrast as categorical; this chapter
follows note 17, which shows that it is not.

*Crows.* Schmidbauer, Hahn and Nieder trained two carrion crows on an intruder task with
arbitrary shapes, then tested five quadrilateral references. Both were above the 16.7%
chance level from the first trials (50% and 60% in the first 10), and detection increased
with regularity; the authors conclude that the effect was not learned and challenges "the
idea that intuitive shape geometry is uniquely human" [@schmidbauer2025crows] [Marr:A].
The full text adds qualifications (note 17): every correct response was rewarded,
so "spontaneity" means above-chance first probe trials and no learning across blocks;
deviants were displaced by 75% of mean vertex distance against 33% for baboons; and no
model was fitted. A re-analysis of the shared data by Sablé-Meyer and Dehaene, authors of
the original human–baboon contrast, posted as a preprint, found that the CNN perceptual
model was always a significant predictor and the symbolic model never was; with perceptual
variance removed, geometry explained almost nothing (r^2^ = .01 and .03). The crows
"mirror[ed] baboon data rather than human data" [@sablemeyer2025response] [Marr:A]. The
re-analysis is unrefereed and rests on 20 data points per bird, so the question is not
settled; but no reply has appeared, and the crow result does not yet establish symbolic
geometry in a bird.

*Primates.* Dehaene's group found "a small contribution of the LoT representations in
baboons, though weaker than in humans" on slow-paced match-to-sample trials; longer looking
increased the symbolic predictor's effect in both species; only humans used self-pacing
to look longer at complex shapes; and overall behaviour still differed strikingly between
the species [@sablemeyer2026comparing] [Marr:A]. Li, Cantlon,
Piantadosi and colleagues found that four rhesus macaques and four olive baboons carried
reliable weights on a Euclidean model, comparable to preschoolers in the intruder version.
Rotated shapes roughly tripled the monkeys' symbolic weights (preschoolers' weights also
rose with rotation), and symbolic weights correlated 0.71 with the weights of a
rotation-invariant model of high-level visual cortex; the authors conclude that "what
appears to be symbolic representation may largely emerge from rotation-invariant
encoding" [@li2026continuity] [Marr:A].

*The diagnostic.* Both the original contrast and the crow re-analysis treat a perceptual
model's fit as the mark of a non-symbolic code. Yet Dehaene's own group reports that vision
networks trained on very large image sets predict human performance better than the
symbolic model in two tasks probing quadrilateral and geometric shape perception, although
they fall short on geometric drawings [@pajot2026neural] [Marr:A]. Model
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
compositional code, whatever its carrier. The format claim survives on these
model-independent diagnostics, not on model fit, where large networks now outperform the
symbolic model on two human tasks; the uniqueness claim becomes a difference in degree,
spontaneity and use of time (Chapter 13).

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
ignored an acoustically different call by the same individual with a similar referent, but
not one with a different referent [@cheney1988assessment]; Diana monkeys transferred
habituation by referent rather than acoustics [@zuberbuhler1999conceptual] [Marr:A].
Chicken aerial and ground alarm calls elicit the matching, predator-appropriate behaviour
without a predator [@evans1993meaning], meeting Macedonia and Evans's criteria of
"functional reference": production specific to a class of events, and a
referent-appropriate response without contextual cues [@macedonia1993variation] [Marr:A].
Meerkat alarm calls differ with predator type and with urgency; urgency follows a general
acoustic rule, whereas "the referential information about each category of predator type
is not encoded in an obvious way" [@manser2001acoustic]. Japanese tits give a call only on
encountering a snake, and during its playback they approached a stick moved in a
snake-like way, but not otherwise: "a call-evoked visual search image" [@suzuki2018alarm],
also found in coal tits hearing the Japanese tit call [@suzuki2020other] [Marr:A].

**Challenges and responses.** Wheeler and Fischer argue that the word-like reading of
functional reference has largely been abandoned and that the concept "has outlived its
usefulness and become a red herring" [@wheeler2012functionally]; others defend a revised
framework, and Wheeler and Fischer answer that the revision blurs it
[@townsend2013functionally; @scarantino2015contextually; @wheeler2015blurred] [Marr:C]. A
re-analysis including Cheney and Seyfarth found that vervet alarm types are well
distinguished but that some overlap with calls given in aggressive contexts; the calls
"bear little resemblance to human words" [@price2015vervets] [Marr:A]. Fischer and Price
argue that primate calls are largely innate and tied to affective state, and that primates
neither express nor comprehend communicative intent [@fischer2017meaning]; Rendall, Owren
and Ryan call the import of linguistic "meaning" circular, and Seyfarth and colleagues
reply that information, as reduction of uncertainty in the recipient, is central
[@rendall2009animal; @seyfarth2010central] [Marr:C].

What survives locates the semantic level in listeners: habituation transfer and
search-image priming show representations of referents that are not response tendencies
[@cheney1988assessment; @zuberbuhler1999conceptual; @suzuki2018alarm], and Cheney and
Seyfarth place rich structure in listeners rather than signallers
[@cheney2005constraints]. Two consequences follow for Section 7. If single calls are
affective or indexical, a "non-trivial" combination modulates a state or pointer and shows
structured interpretation by the listener, not composed symbols in the signal. And
referential tests of this kind should be a precondition for compositionality claims;
Japanese tits, where the search-image test was done, are the best-grounded case [Marr:A].
Gallistel frames the asymmetry: abstract representations are widespread, and what is
unique to humans is translating them "into a communicable symbol system of comparable
representational power" [@gallistel2011prelinguistic] [Marr:C]. The honeybee dance makes a
navigational vector communicable [@riley2005flight], but through a closed, analog mapping
with one content type (Chapter 03) [Marr:A].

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
finite-state", with nearly all concatenation analysable as conjunction; the Campbell's
"-oo" suffix is the one root–suffix structure, "possibly with a compositional semantics",
and the authors call their claims "correspondingly modest"
[@schlenker2016formala; @schlenker2014monkey] [Marr:C], a result debated in open commentary
[@rizzi2016monkey; @schlenker2016formalb].

Japanese tits combine "ABC" notes (scan for danger) and "D" notes (approach the caller);
receivers both scan and approach to ABC-D but rarely respond so to D-ABC
[@suzuki2016experimental], and they apply the same order to novel hybrids with another
species' recruitment call [@suzuki2017wild] [Marr:A]. In the strongest design, tits mobbed
when an alert–recruitment sequence came from one loudspeaker but not from two with the
same timing, which Suzuki and Matsumoto read as treating the sequence as one unit,
"core-Merge" [@suzuki2022experimental] [Marr:A]. Fujita introduced the term for Merge in
its simplest form, set formation without labelling [@fujita2009prospect] [Marr:C]. Pied
babblers respond most strongly to combined alert–recruitment "mobbing sequences"
[@engesser2016meaningful]. Wild chimpanzees combine "alarm-huus" and "waa-barks" to snakes
and look longer at artificial combinations than at either call [@leroux2023call]; a study
of 16 two-call combinations in 4,323 utterances from 53 wild chimpanzees reports four
mechanisms, compositional and non-compositional [@girardbuttoz2025versatile]; and Berthet,
Surbeck and Townsend report three non-trivially compositional bonobo combinations
[@berthet2025extensive] [Marr:A]. A preprint adapting the tit design to six captive
chimpanzees found faster responses to single-source sequences, which its authors read as
non-trivial compositionality [@lefur2026nontrivial]. Outside vocal signals, rhesus
macaques combined a learned negation symbol with novel images ("not a dog"), which the
authors say "may demonstrate" compositional processing [@antoun2026processing], whereas
baboons failed to generalise cue-plus-sample matching rules beyond memorised combinations
[@reboul2025testing] [Marr:A].

**Table 2. Call-combination cases against Table 1.**

| Case | Processed as a unit | Non-trivial meaning | Re-enters a larger combination | Status |
|------|---------------------|---------------------|--------------------------------|--------|
| Campbell's monkey "-oo" | Not tested | Possibly | No | Mostly conjunctive [@schlenker2016formala] |
| Japanese tit ABC-D | Yes (one vs two speakers) | Disputed | No | "Important exception" [@schlenker2023abcd]; core-Merge contested [@beckers2024evidence] |
| Pied babbler mobbing sequence | Not tested | Not shown | No | Separate-utterance reading open [@schlenker2023abcd] |
| Chimpanzee alarm + recruitment calls (alarm-huu + waa-bark in the wild) | Preprint, n = 6 [@lefur2026nontrivial] | Claimed in that preprint | No | Contested [@schlenker2024minimal] |
| Bonobo combinations | Not tested | Claimed for three | No | Not significant on re-analysis [@wartel2026structure] |
| Macaque visual negation | Not tested (operator applied trial by trial) | Operator + argument, as the authors read it | Not tested | Single study [@antoun2026processing] |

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
first posted as a preprint [@suzuki2024evidence], and Huybregts and colleagues called the
notion "incoherent" and "arbitrary and stipulatory" [@huybregts2024response] [Marr:C]. No
published reply by Suzuki and Matsumoto to Huybregts and colleagues was found, so the
last word in print is Huybregts and colleagues' [corrected by verifier].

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
meaning-bearing units [@engesser2019combinatoriality; @suzuki2019animal;
@suzuki2020syntax], and Zuberbühler, a leading field researcher, summarises "sometimes
compositional features, but no evidence for generativity or hierarchical structure"
[@zuberbuhler2020syntax] [Marr:C/A]. *Honesty note.* The one-versus-two-speaker experiment
is well designed, and a sceptical semanticist treats it as the exception
[@schlenker2023abcd]. The defensible symbolic position is therefore the thesis of this
section, not that no animal combines meanings; even established non-trivial modification
would be one application of a combining operation, not recursive Merge [Marr:C].

**Open problem.** No study has tested whether a call combination embedded in a larger
combination changes meaning as a hierarchical rule predicts.

## 8. Language-trained animals: reference and fixed-arity role structure without embeddable constituency

**Thesis.** Ape production failed as evidence of sentence construction. Comprehension in
a bonobo, two dolphins, a sea lion and possibly one dog shows arbitrary reference and
role–filler independence over templates of fixed arity, though for the sea lion only as
order-dependent behaviour whose representational reading is contested. No
language-trained animal has shown constituency that can be embedded as an argument of a
further combination, or productive combination; the nearest case is a sea lion's
hierarchical relations among subsets of signs within fixed-length instructions, which her
investigators later suggested complex associative learning could explain, although they
still called her position-based sign classes evidence of syntactic comprehension. Before
the 1992 result was published, Herman, defending a representational reading of the
dolphin work, had already granted that the representational evidence for the sea lion
was "lacking or weak". [Marr:A]

Note 07 can be read as saying that role–filler independence is untested in animals. Note
17 corrects that reading, and this chapter follows it: reversible relational instructions
have tested it since 1984, and animals pass at the level of a fixed-arity template; what
is untested is role–filler independence within embeddable structure.

**Apes.** Washoe was taught signs of American Sign Language and used them in combination
[@gardner1969teaching]; Sarah was trained on plastic tokens for objects, actions and
relations [@premack1971language]. Terrace and colleagues analysed more than 19,000
multisign utterances of the chimpanzee Nim; positional regularities suggested structure,
but videotape analysis showed that most utterances were prompted by the teacher's
preceding utterance [@terrace1979ape; @seidenberg1979signing] [Marr:A]. Yang's
productivity test compares the proportion of words combining with more than one partner
with what an independent combination rule predicts. Children's early determiner–noun
combinations matched the rule (concordance 0.977); Nim's fell "considerably below the
expected diversity of a rule-based system" (p < 0.004) [@yang2013ontogeny] [Marr:C/A]. The
method links levels explicitly: a computational hypothesis yields a quantitative
prediction about produced forms.

Seidenberg and Petitto argued that bonobo lexigram use was instrumental requesting
("manding"); Savage-Rumbaugh replied that the bonobos understood spoken words, used
lexigrams for absent referents and learned by observation [@seidenberg1987communication;
@savagerumbaugh1987communication]. An instrumental account predicts no transfer to
untrained combinations, and the comprehension data refute it. Given the same 660 novel
spoken requests, the 8-year-old bonobo Kanzi and the 2-year-old child Alia both understood
novel requests and did as well on requests that reversed word order as on others; Kanzi
was more accurate on what the authors call "word recursion", the child on "the
conjunctive" [@savagerumbaugh1993language] [Marr:A]. In production, Kanzi followed learned
and invented ordering rules in lexigram-plus-gesture combinations
[@greenfield1990grammatical]. Truswell's re-analysis targets coordinated noun phrases
("the X and the Y"), whose conjuncts must form one constituent. Kanzi was correct on 4 of
18 (22.2%, against 71.5% overall; p = 1.1 × 10^-5^), ignoring one conjunct on the rest;
Alia was correct on 13 of 19 (68.4%), a significant difference (p = 0.008). Truswell
excluded 8 of 26 trials, mostly scored correct by the original authors, on whose figures
(7 of 21 against 12 of 21) the difference is not significant [@truswell2017dendrophobia]
[Marr:A]. Truswell calls Kanzi "dendrophobic" and modifies dendrophilia: infants show no
initial preference for the hierarchy but acquire it when the evidence requires, whereas
Kanzi had not by age 8. He concludes that species differences "appear to be a matter of
degree" [@truswell2017dendrophobia; @fitch2014computational] [Marr:A]. Note 17 infers that
the ape's limit concerns what can be *acquired*, not only learning speed; one bonobo
cannot show whether that limit is categorical.

**Marine mammals.** Herman and colleagues trained two bottlenose dolphins on artificial
languages: Akeakamai a gestural language with an inverse grammar, Phoenix an acoustic one
read left to right. The dolphins distinguished "take the ball to the hoop" from "take the
hoop to the ball" and responded correctly to novel sentences [@herman1984comprehension];
Herman's later review reports that "Sentences as long as five words, and requiring
word-order processing, were understood within each language" [@herman2010laboratory]
[Marr:A]. Because the same object names served as transported object and destination with
the role fixed by order, this tests role–filler independence directly. Akeakamai rarely
rejected anomalous strings containing a grammatical subset, even of non-adjacent gestures:
PERSON BALL HOOP FETCH has no parse but contains grammatical three-item subsequences
[@herman1993responses] [Marr:A]. A
memorised list of strings cannot extract non-adjacent units, so this is the strongest
evidence that a trained animal parses its input rather than retrieving whole stored
strings; it comes from one dolphin. She also reported whether a
named object was present, and interpreted untrained sequences of human points by her
language's inverse rule [@herman2010laboratory]. Schusterman and Gisiner argued that
dolphins and sea lions rely on two phrase-structure rules and three learned skills,
including conditional sequential discrimination [@schusterman1988artificial]; Herman
replied in defence of the syntactic reading [@herman1988language], and the exchange
continued in 1989 [@schusterman1989please; @herman1989procrustean]. The sea lion Rocky
(named in Herman's 1989 reply and in two chapters in edited volumes, whose peer review is
not established: a 2002 chapter by Schusterman and colleagues and a 2021 review chapter by
researchers Schusterman mentored [@herman1989procrustean; @schusterman2002cognitive;
@cook2021mind]) responded to reordered, deleted or added signs
in ways that showed sequential conditional relations between sign classes and
*hierarchical* conditional relations between subsets of signs within a combination
[@gisiner1992sequence] [Marr:A]. That is hierarchical grouping inside a fixed-length
instruction; whether such a group can itself be embedded was not tested.

*The researchers' own deflationary reading.* Schusterman and Gisiner returned to the
question in a 1997 book chapter [@schusterman1997pinnipeds]. Its text could not be read
for this review, so what it argues is known only from secondary reports, both of them
chapters in edited volumes. The 2021 review chapter reports that they "argued that these
impressive capabilities could potentially be explained not via specific language- or
meaning-related adaptations, but through complex associative learning", and it
summarises "a general consensus" that non-human animals "have not demonstrated an ability
to use grammar or syntax in a systematic way", although some respond to the order of
symbols [@cook2021mind] [Marr:A]. The 2002 chapter, which
cites the 1997 chapter among the team's language papers, states the position directly.
Positive results "with animals that were smaller brained, shorter lived, and less social
than apes and dolphins" led the team "to speculate that we were dealing with general
learning processes rather than specialized cognitive abilities such as language", and the
team came to believe that the sea lions' performance depended on "conditional
discriminations or *if ... then* rules, rather than on linguistic processes". It cites
the 1997 chapter for one such mechanism, learning by exclusion: given a novel sign, the
sea lion went at once to the only novel object [@schusterman2002cognitive;
@schusterman1997pinnipeds] [Marr:A]. The argument continues the 1988–1989 exchange, in
which their "most parsimonious explanation" required that the animals connect signs with
referents, place signs into classes and make conditional discriminations about
sequentially presented signs [@schusterman1989please; @schusterman1988artificial]
[Marr:A]. Its target is the mechanism (learned conditional rules rather than linguistic
processes), not whether the signs were organised into classes, which that account itself
grants. The same 2002 chapter attributes "part of the performance" to "relatively simple
forms of learning", such as specific *if ... then* rules and a more general exclusion
rule. It still calls Rocky's organisation of signs into classes by type, which is tied to
their position in the sequence, "evidence of syntactic comprehension" (citing Gisiner and
Schusterman [@gisiner1992sequence]), and it reads her search behaviour as suggesting that
she was "translating the gestural cue into a representation, or search image, of the
target object". On four- to five-sign relational instructions her accuracy was above
chance but below 50 per cent (35 trials, read from a figure) [@schusterman2002cognitive]
[Marr:A]. A 2020 review instead cites the 1997 chapter as reviewing the sea lions'
correct responses to novel gesture combinations, and reads them as "something akin to
receptive syntax" [@bauer2020relevance] [Marr:A].

*Response, and its limit.* No reply by Herman to the 1997 chapter has been found; his
replies answer the 1988 and 1989 versions of the argument [@herman1988language;
@herman1989procrustean], and his 1999 paper answers a different critic, Kako (below)
[@herman1999dolphin]. In 1989 he argued that associative chains are limited in handling
serial order that involves "remote associations among links in the chain, as in the words
of a sentence", that sequential conditional associations may not let an animal "exceed the
boundaries of the sequences explicitly taught", that results with Akeakamai suggest
"mental representations of 'words' and sequences of words", and that symmetry, which
Schusterman and Gisiner proposed as the major test of reference, is "an inadequate if not
an inappropriate test of reference" [@herman1989procrustean] [Marr:A]. Akeakamai's
extraction of non-adjacent units from anomalous strings bears on the remote-association
point [@herman1993responses]; that link is drawn by note 17 and this chapter, not in the
abstract of Herman's 1989 reply, the only part of it read here. The reply defends the
dolphin, not the sea lion: evidence for this level of representation "is lacking or weak
for the sea lion Rocky", and "for the dolphin, but apparently not the sea lion, gestural
signs were attached to concepts rather than to entities" [@herman1989procrustean]
[Marr:A]. That judgement predates the 1992 report of Rocky's responses to reordered,
deleted and added signs. The 2021 review chapter nonetheless concludes that sea lions'
appropriate responses to "novel combinations of 'word' order" suggest "that
syntax-relevant abilities are spread very widely in the animal kingdom" [@cook2021mind]
[Marr:A]. No source read here tests an associative account against Rocky's responses to
novel combinations; Schusterman's group turned instead to stimulus equivalence as its
test of symbolic meaning (below) [@schusterman2002cognitive]. This section's claims for
the sea lion therefore stand as reported behaviour whose syntactic interpretation is
contested: its own investigators later questioned the mechanism while still calling her
position-based sign classes evidence of syntactic comprehension, and Herman, defending
the dolphin, had in 1989 called the representational evidence for her "lacking or weak".

*Equivalence classes as target.* Another sea lion, Rio, formed stimulus equivalence
classes and transferred functions among members in 28 of 30 tests, and Schusterman and
Kastak relate such substitutability to referential communication
[@schusterman1993california; @schusterman1998functional]. Equivalence classes are symmetric
and unordered and cannot encode which member is theme and which goal; that is this
review's inference, from note 17, and no published exchange on it was found [Marr:C]. The
dolphins assigned the two roles by word order with the same object names in both
[@herman1984comprehension] [Marr:A]. For the sea lions the evidence is thinner. Schusterman
and Gisiner's 1988 abstract states that the order of the two object signs assigned the
transported object and the goal, so that reversing it reversed the meaning, and lists
reversal of the goal and transported items on successive trials among the variables that
affected memory for the goal; it gives no accuracy for those trials
[@schusterman1988artificial]. Rocky was above chance but below 50 per cent correct on
four- to five-sign relational instructions [@schusterman2002cognitive]. [Marr:C] So
the sea lion's assignment of transported object and goal by sign order is shown as
behaviour, at modest accuracy and with no figure for reversed pairs. Both parties to the
1988–1989 exchange doubt, for different reasons, that it rests on represented roles.
Herman's 1989 abstract finds the representational evidence for Rocky "lacking or weak",
with her signs attached to entities rather than concepts [@herman1989procrustean]. The
sea-lion researchers credit "a conditional sequential discrimination" and other learned
skills [@schusterman1988artificial; @schusterman1989please], although their 2002 chapter
still calls her position-based sign classes syntactic comprehension
[@schusterman2002cognitive], and the 2020 review and the 2021 review chapter read the
sea lions' responses as akin to receptive syntax or syntax-relevant (above)
[@bauer2020relevance; @cook2021mind]. Linking inference: an ordered
conditional rule over sign positions is not a symmetric class, so however it is
explained the behaviour exceeds what equivalence classes encode [Marr:C]. That it is
computed over represented roles is Herman's reading for the dolphin, which Schusterman
and Gisiner dispute for both species; for the sea lion it is contested and not
established [Marr:A].

**Dogs and a parrot.** The border collie Rico knew over 200 labels and selected novel
items by exclusion [@kaminski2004word]; critics asked whether these were words rather than
sound–action associations and raised novelty preference, and the authors replied
[@bloom2004dog; @markman2004word; @fischer2004pluralistic]. A Yorkshire terrier passed
exclusion tests but failed a true mapping test [@griebel2012vocabulary] [Marr:A]. Chaser
learned 1,022 names, with names and commands shown to carry separate meanings
[@pilley2011border; @ramos2012twoitem], and a later study's abstract reports reversal
tests such as "to ball take Frisbee" versus "to Frisbee take ball" [@pilley2013border]
[Marr:A]; it is the only dog design requiring role assignment and rests on one dog.
Another dog, Sofia, trained on two-item action–object requests, handled reversed term
order but was correct on only 3 of 10 requests for each of two untrained combinations
[@ramos2012twoitem]. One border collie extended names by size and texture, not shape
[@vanderzee2012word]; two "gifted" dogs learned names socially but not by exclusion,
whereas 20 typical family dogs showed no learning, and gifted dogs learned by overhearing
and extended labels by function [@fugazza2021rapid; @dror2026dogs; @fugazza2025dogs]
[Marr:A]. Dogs show an N400-like brain response to mismatching object words
[@boros2024neural] [Marr:I/A]; the inference to an activated representation of the
referent rests on the analogy with human N400 work. Dog word learning supports reference,
not syntax. Pepperberg's Grey parrot Alex named the dimension on which objects were the
same or different, and answered conjunctive questions ("What colour is the [object of this
shape and material]?") on 76.5% of trials [@pepperberg1987acquisition;
@pepperberg1992proficient; @pepperberg1999alex] [Marr:A]: binding of values to dimensions,
a distinct form of role structure. Kako's evaluation of Alex, the dolphins and Kanzi drew
replies from all three groups [@pepperberg1999rethinking; @herman1999dolphin;
@shanker1999kanzi; @kako1999response].

**Table 3. Language-trained animals against Table 1.**

| Animal | Shown | Not shown |
|--------|-------|-----------|
| Nim (chimpanzee) | Positional regularities | Productivity; non-imitative production |
| Kanzi (bonobo) | Reference; role assignment by word order | Coordinated-phrase constituency |
| Akeakamai, Phoenix (dolphins) | Role–filler independence; non-adjacent units in anomalies (Akeakamai only) | Embedding of a relational phrase |
| Rocky (sea lion) | Sequential and hierarchical conditional relations within fixed-length combinations; transported object and goal assigned by sign order, above chance but below 50% correct on four- to five-sign relational instructions, no accuracy reported for reversed pairs (an associative reading of the mechanism was later offered by the researchers themselves, who still called her position-based sign classes syntactic comprehension; Herman's 1989 reply defends the dolphin and calls the representational evidence for the sea lion "lacking or weak") | Embedding of a relational phrase |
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
[@slocombe2010chimpanzees], and ravens discriminated rank-violating interactions in their
own and a neighbouring group [@massen2014ravens] [Marr:A]. In the role-swap designs the
response depends on which filler is bound to which role relative to a stored order; in the
two-level design it depends on the fillers' structural position, not the acoustics.

Seyfarth, Cheney and Bergman describe this knowledge as "hierarchically structured,
open-ended, rule-governed, and independent of sensory modality" and propose that language
mechanisms evolved from it [@seyfarth2005primate] [Marr:C/A], an inference from the
playback behaviour to properties of the underlying representation. Cheney and Seyfarth
contrast constrained production with listeners' representations that are "referential,
discretely coded, hierarchically structured, rule-governed, and propositional"
[@cheney2005constraints; @cheney2007baboon; @seyfarth2014evolution;
@seyfarth2017precursors] [Marr:C]. Humans and great apes follow agent–patient relations in
videos with similar gaze, unlike 6-month-old infants, and prefer animate agents
[@wilson2022evolutionary; @wilson2024humans; @brocard2024universal] [Marr:A]; Gallistel
holds that vertebrate action representations take predicate–argument form
[@gallistel2011prelinguistic] [Marr:C].

**Challenges and responses.** *Equivalence classes as target.* Substitutable classes
[@schusterman1998functional] cannot produce the two-level asymmetry, because within- and
between-family reversals involve members of the same classes and differ only in ordered
position [@bergman2003hierarchical]; this is note 17's inference, not a published
exchange. *Domain restriction.* Penn, Holyoak and Povinelli hold that animals lack
role-governed relational structure recombined across domains [@penn2008darwinsa] [Marr:C]
(Chapter 04). No study shows a baboon applying its rank-and-kin schema to non-social
stimuli, so the thesis survives as a claim about spontaneous use, not about the
availability of role binding: trained dolphins bind arbitrary symbols for arbitrary
objects to roles. *Format.* Camp groups Cheney and Seyfarth's properties into three
clusters, questions whether they establish a language of baboon thought, and argues that
formats neither imagistic nor linguistic have been neglected [@camp2009language;
@camp2007thinking] [Marr:A]. The data establish role-sensitive, hierarchical structure,
not that it is sentence-like rather than a tree or table of fixed arity (Chapter 13).
Across Sections 8 and 9, role–filler independence over fixed-arity structures is shared;
recursively re-enterable constituency is not demonstrated in any animal [Marr:A].

**Open problem.** No study tests whether baboons learn an arbitrary non-social two-level
ordering faster when it mirrors their rank-and-kin schema.

## 10. Is Merge uniquely human?

**Thesis.** No study refutes the claim that only humans generate unbounded hierarchical
structure over meaning-bearing units by recursive Merge. Three auxiliary claims have
weakened: a sharp regular/supra-regular boundary, a uniquely human tract (including the
chimpanzee clause of Berwick and Chomsky's proposed implementation), and a categorical
geometric signature. The core claim survives partly because it is defined where sequence
data cannot reach. [Marr:C]

Hauser, Chomsky and Fitch proposed that the narrow faculty of language may consist only of
recursion and the interface mappings, and that comparative data should test which
components are shared [@hauser2002faculty; @fitch2005evolution]; Pinker and Jackendoff
argued that much more of language is special to humans [@pinker2005faculty] [Marr:C].
Berwick and Chomsky reduce the core of language to Merge plus interface mappings, treat
language as primarily an instrument of thought, suggest that unbounded Merge "may have
arisen from something as straightforward as a slight rewiring of the brain" (p. 79), and
treat birdsong as relevant only to externalisation [@berwick2016why;
@studdertkennedy2017beginning] [Marr:C/I]. They date the change to a window between about
200,000 and 60,000 years ago, "likely before 80,000 years ago", some 5,000–6,000
generations rather than "overnight in one generation" (pp. 156–157) [@berwick2016why].
Turning to how the change was implemented, a question they call "necessarily speculative"
(p. 157), they tentatively link the rewiring, the proposed implementation of Merge, to the
completion of a fibre-tract "ring". Word-like elements are posited to be stored in middle
temporal cortex as a "lexicon", and dorsal and ventral tracts "together form a complete 'ring' that moves
information from the lexicon to the areas on the dorsal side where it is used by Merge"
(pp. 159–161, figures 4.4–4.6). The ring's dorsal limb, from posterior temporal cortex to
BA 44 through the arcuate and superior longitudinal fasciculi, is "not yet myelinated" at
birth (p. 161); the book draws here on Perani and colleagues, whose newborn data show
immature connectivity within each hemisphere [@perani2011neural] (Chapter 02,
Section 6.6). In the macaque the ring is incomplete, with the gap drawn between the arcuate
fasciculus and a superior temporal sulcus fibre, and "The same holds for chimpanzees"
(pp. 163–164) [@berwick2016why] [Marr:C/I]. The link between levels is the authors'
speculative mapping of Merge's components (the operation, word-like elements and a
workspace) onto regions and tracts. Bolhuis and colleagues argue that the faculty "is
likely to have emerged quite recently", some 70,000–100,000 years ago, and "does not seem
to have undergone modification since", which they take to be consistent with the Strong
Minimalist Thesis, on which a single repeatable set-forming operation is the core of
language [@bolhuis2014language] [Marr:C].

The neural pillar has softened. The human arcuate fasciculus has a temporal-lobe
projection "much smaller or absent" in chimpanzees and macaques [@rilling2008evolution],
but post-mortem imaging shows a direct, weaker chimpanzee arcuate connection into the
middle temporal gyrus, suggesting gradual strengthening [@becker2025long] [Marr:I]. This
bears directly on the book's chimpanzee clause, which comes with no data or citation of its
own. In a 2026 opinion article, Becker, the study's first author, names Berwick and
Chomsky (2016) among authors who cited absent arcuate–middle-temporal connectivity in
non-human primates as evidence that the connection is linked to the human-specific core
language faculty. He argues that the finding casts "into doubt the idea of a saltatory,
human-specific emergence" and "may also suggest a more continuous evolution of MERGE"
[@becker2026arcuate] [Marr:C/I]. The article reports no new data, and it states the
book's claim in arcuate–middle-temporal terms where the book's own figure draws an
arcuate–superior-temporal-sulcus gap. No reply by Berwick or Chomsky to either paper has
been found. Two points bear on the challenge. First, the book's own mechanism is
quantitative, "a small genomic change in a growth factor for one of the fibers" (p. 164)
[@berwick2016why]; strengthening a pre-existing weak fibre fits that mechanism, though not
the book's statement that the ring is incomplete in chimpanzees. This is the chapter's
inference, not the authors' reply. Second, Berwick and Chomsky reject the decomposition of
Merge into steps proposed by Martins and Boeckx, who argued that Merge's atomicity in the
computational description does not carry over to its implementation [@berwick2019all;
@martins2019language] [Marr:C/I]. That exchange addresses the inference from a graded
substrate to a graded operation, not the anatomical finding. The finding
therefore weakens an argument for saltational origin and challenges one clause of the
book's implementation proposal, that the ring is incomplete in chimpanzees, although
whether a weak connection completes the ring as the book defines it is open; if the
innovation is computational, a quantitative tract difference remains consistent with it.

The evidence supports four graded conclusions:

1. For an operation that composes meaningful units into recursively reusable hierarchical
   objects, there is no positive evidence in any non-human species: call combinations are
   single binary combinations, hierarchy-like sequences carry no composed meaning, and the
   sign groupings of trained marine mammals stay inside fixed-length instructions
   (Section 8). [Marr:C]
2. For nested sequences over non-meaningful tokens, the claim that only humans can produce
   them fails for trained animals, but a human advantage survives in spontaneous
   disposition, learning efficiency and compression
   [@fitch2014computational; @jiang2018production; @zhang2022working]; whether the trained
   successes are recursive is unresolved. [Marr:A]
3. Role–filler independence over fixed-arity templates is shared; re-enterable
   hierarchical constituency is not shown in any animal
   [@truswell2017dendrophobia; @herman1984comprehension; @bergman2003hierarchical]. [Marr:A]
4. Because recursion in Watumull and colleagues' sense is a property of the generative
   function, conclusion 2 does not bear directly on a claim about the generative procedure
   of the language faculty [@watumull2014recursion]. [Marr:C]

**Table 4. Positions on the human–animal difference.**

| Position | Locus of the difference | Grain | Sources |
|----------|-------------------------|-------|---------|
| Single operation | Merge plus interfaces; recent innovation | Categorical | [@berwick2016why; @bolhuis2018meaningful] |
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
Merge [@dehaene2022symbols; @berwick2016why] (Chapter 07; Chapter 13). Palazzolo argues
that both the "unbounded hierarchy" and "compositional semantics" frameworks face problems
[@palazzolo2025bounded] [Marr:C]. The deepest difficulty is evidential: if recursion is a
property of the generative function, behavioural sequence tasks can neither refute nor
confirm uniqueness. Dehaene and colleagues answer that recursion can be operationalised
as generalisation of self-embedding beyond the trained depth
[@dehaene2015neural; @lakretz2021recursive] [Marr:C/A]. That operationalisation is the
bridge from the computational claim to comparative data. Its decisive form, depths well
beyond training, has not been run in any animal; the macaques' transfer one length
beyond training (two in one monkey) is the closest approach (Section 4).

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
- Birdsong is a model of externalisation, not of Merge: its units carry no compositional
  meaning, and its syntax is at most k-reversible regular. [Marr:C]
- Trained macaques, baboons and crows produce or anticipate mirror and centre-embedded
  sequences, both macaques transferring to one untrained length beyond those trained and
  one macaque to two; humans differ in speed, spontaneity, chunking and compression;
  whether the animal successes are recursive is untested at depths well beyond training.
  [Marr:A]
- The geometric regularity effect is a graded human advantage, not a categorical
  signature: robust in humans across cultures, ages and modalities, absent in baboons in
  the intruder task but weakly present at slow presentation, graded in monkeys and partly
  explained by rotation invariance, and contested in two crows. Model fit alone cannot
  diagnose a symbolic code; the compositional-format claim rests on model-independent
  diagnostics in humans. [Marr:A]
- Listeners in several species represent the referents of single alarm calls above the
  level of acoustics, but production is constrained and partly affective; referential
  tests should precede claims of compositional combination. [Marr:A]
- Animals combine meaningful calls under ordering constraints, and Japanese tits process
  one sequence as a unit, but no combination is shown to be hierarchical, recursive or
  productive beyond two units. [Marr:A]
- Trained dolphins, a sea lion and a bonobo, and wild baboons, chimpanzees and ravens, show
  role–filler independence over fixed-arity structures; no animal shows constituency
  that can be embedded in a further combination (a sea lion's hierarchical grouping of signs
  stays within fixed-length instructions, and her assignment of transported object and
  goal by sign order is shown as behaviour, above chance but below 50% correct on four- to
  five-sign relational instructions; her investigators later offered an associative
  reading of the mechanism while still calling her position-based sign classes evidence of
  syntactic comprehension, and Herman's 1989 reply, which defends the dolphin, called the
  sea lion's representational evidence "lacking or weak", so represented roles are
  contested for her), and ape production is not productive. [Marr:A]
- The uniqueness of Merge over meaning-bearing units is unrefuted, but its auxiliary claims
  have weakened and the core claim is partly protected by its definition [Marr:C].
  Berwick and Chomsky's proposed implementation, completion of a dorsal–ventral
  fibre-tract ring that they say is incomplete in chimpanzees, is directly challenged by a
  weaker but direct chimpanzee arcuate connection to the middle temporal gyrus, with no
  reply found, although whether that connection completes the ring is open [Marr:I];
  because the tract is offered only as the implementation, the computational claim is
  untouched by it. [Marr:C/I]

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
- Does a formal grammar-class analysis of very long-range song structure (for example the
  canary's) require a supra-regular grammar once bounded-memory regular grammars are
  fitted to the same data?
- Can a call's evoked referent occupy different roles (target to approach versus danger to
  avoid) depending on the call it is combined with?
- Does an associative-learning account fitted to a language-trained sea lion's or
  dolphin's training history predict its responses to novel reordered, deleted or added
  signs, and to non-adjacent grammatical units in anomalous strings (the remote
  associations that, Herman argued, limit associative chains), as well as a two-rule
  grammar does?
- Does the weak chimpanzee arcuate connection to the middle temporal gyrus complete the
  dorsal–ventral ring that Berwick and Chomsky's proposed implementation requires, or
  leave the arcuate–superior-temporal-sulcus gap the book draws for the macaque?
  (Chapter 02)

## Relation to the semantics and harness (non-evidential)

This section relates the evidence above to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006): it adds no empirical claim or citation key. CFS defines classes
and "does not prove that any human, machine, institution or lineage belongs to" them
(Part 0, "What this document does not claim"); it is not a theory of animal cognition.
Evidence can constrain its uses or supply test cases, not confirm or refute definitions.
Marr tags describe the evidence, not the CFS grain ℓ.

### Bearing on the Claude Fable Semantics

1. **Part XVI, Derivations 9 and 3.** Draws on Sections 4 and 10: success within
   trained depths does not diagnose recursion, and the decisive test, depth well beyond
   training, has not been run [@lakretz2021recursive; @dehaene2015neural] [Marr:C/A].
   *Supplies a test case, by analogy.* Restricted to trained depths, a recursive
   procedure and bounded sequence memory share a projection, so "no function of the
   projection agrees with the claim on both" (Derivation 9). With training as the
   history, Derivation 3 leaves deeper values "underdetermined" unless every candidate's
   value at a composite is "fixed by its values at the factors", the generalisation at
   issue.
2. **Part XVI, Derivation 2, "Consequence".** Draws on Table 1 and Section 2:
   discriminating A^n^B^n^ from (AB)^n^ does not separate counting from pairing
   [@jager2012formal; @corballis2007recursion] [Marr:C/A]. *Supplies a test case, by
   analogy.* CFS reads such underdetermination as "the contract does not contain the
   distinction", remedied by "a finer contract, which is a new question"; Table 1's false
   positives give "the same answers, by different parts" on a coarser test.
3. **Part XIII, the (RC) paragraph and "Barriers".** Draws on Sections 8 to 10: no
   composed unit re-enters a further combination [@herman1984comprehension;
   @truswell2017dendrophobia], trained animals produce nested sequences, and ten Cate
   warns against inferring limits [@jiang2018production; @tencate2017assessing]
   [Marr:A]. *Analogy only.* A format "gives depth only if that place accepts the format's
   own outputs"; fixed-arity templates give breadth without depth. "A finite list of
   failures is not a barrier proof; a bypass refutes a proposed barrier." (RC) concerns
   scrutiny chains, not syntax.
4. **Part IV, "Representation is derived".** Draws on Section 6: listeners'
   representation of referents is inferred from behavioural tests, and whether primate
   calls are largely innate and affective is disputed [@cheney1988assessment;
   @fischer2017meaning] [Marr:A]. *Constrains uses of CFS.* (R) needs a faithful transport
   with directed provenance, "a classification by history, not a causal power"; where
   history "cannot be recovered" CFS "supplies no default". These tests do not settle (R).

### Bearing on the harness

5. **`ExprDAG`, `ExprFiniteForAll` (`src/fable_harness/ir/expr_dag.py`) and
   `EditCompositeTag` (`ir/organization.py`); M1; spec 02 §1.2 (I-06), §2.2.** Draws on
   Sections 1 and 10: Merge reapplies to its outputs [@everaert2015structures], and
   recursion is not fixed by embedding in outputs [@watumull2014recursion] [Marr:C].
   *Analogy; clarifies a design choice.* Nodes have fixed arity, but
   `_acyclic_topological` lets a later node take any earlier node's value, so composed
   units re-enter further combinations, the rung the chapter finds in no animal.
   Quantifier bodies admit no nested quantifier, and `EditCompositeTag.sub_tags` only
   atomic tags. This answers provider schema limits (I-06), not this literature; Audit 05,
   lane L5, found the validators exact.
6. **Suites W3 and W4 (spec 03 §8.3–8.4; `tests/fable_harness/`; implemented rows,
   M1–M2).** Draws on Table 1 and Section 2: a diagnostic must be failed by weaker
   properties, and acoustic confounds affected every stimulus set in one audited sample
   [@beckers2017animals] [Marr:A]. *Supports a design choice; by analogy, a warning.*
   W3's non-accounts and W4-06's XOR and collider traps play the role of Table 1's false
   positives. Audit 05 finds faulty controls: W4-01's same-I/O check never touches the two
   organizations (L8-04); the default finite path certifies bell-beside-tide, which
   W3-03b misses (L7-01, critical); strict_baseline certifies W3-03a and W3-03b, which CFS
   Part V rejects (L4-01); and W4-06 expects interventional masking to drop a genuine
   dependence (L4-03).

### Tensions and counter-evidence

- **Recursion defined beyond behaviour (potential tension, open).** The core Merge claim
  survives "partly because it is defined where sequence data cannot reach" (Section 10)
  [@watumull2014recursion] [Marr:C]. CFS agrees that outputs do not settle internal
  routes (Derivation 9), but a claim that candidates "really" differ "must supply" a
  separating admitted change (Derivation 2), and has "content exactly when the contract
  contains" one (Derivation 10). A recursion claim that no behavioural or neural change
  could reach would lack content in CFS; if explanatory all the same, it would approach
  Part XV, Attack C. Not met: the chapter names untested separators (depth beyond
  training [@dehaene2015neural]; last-in, first-out codes, Open questions).
- **Strongest constraint on the harness (constrains).** Networks can pass the bracket
  task non-recursively and fail beyond the trained depth (Section 4)
  [@lakretz2021recursive] [Marr:A]; Table 1 puts transfer to novel element categories a
  rung below generalisation to unseen depths. The metamorphic relabelling gate (spec 02
  §3.4; pending, M5) checks that `check_account` verdicts survive relabelling, the lower
  rung; no spec tests a driver writing CFS-IR deeper than its examples.
- **Tightened criteria (constrains).** After counting could explain animal AGL successes,
  the camp "kept the hypothesis and tightened the criteria" [@ojima2014nonhierarchical]
  [Marr:C/A]. A post-failure narrowing is "a new claim at a new index", and CFS "supplies
  no rule that certifies" it (Part III, "Scope, and a question that can be wrong"); it
  can demand the record (Derivation 7), not judge the tightening.
- **Checked, no bearing.** Human speed and compression [@sablemeyer2022language]
  [Marr:A] do not map onto selected versus constructed provenance (Part IV,
  "Provenance"); the chapter's thematic roles are not CFS's derived roles (Part II).
  Model fit failing to separate codes [@pajot2026neural] fits Part 0 ("It does not say
  prediction is explanation") but tests no definition.

### Candidate follow-ups for the semantics area

- `semantics/spec/03` §8.4: a witness whose organizations agree at shallow depths and part
  at deeper ones, scored by per-depth contrast classes (Part V, (FS)); repair W4-01
  (L8-04) and W4-06 (L4-03).
- `semantics/research/`: a driver evaluation beyond the depth of its examples, apart from
  relabelling transfer (cf. [@spierings2016budgerigars]).
- `semantics/audit/`: whether the one-level limits on `ExprFiniteForAll` and
  `EditCompositeTag` lose any CFS edit or query.

## Review log

### Evidence and honesty review

- Section 2: Friederici et al. (2006) restated as the note-02 verifier corrected it: the frontal operculum responded to violations of both grammars, and only hierarchical violations also engaged Broca's area (no clean double dissociation).
- Section 2: Beckers et al. (2017) narrowed from "every stimulus set from animal AGL studies" to every set in their sample of sound-token studies claiming or suggesting rule learning (abstract checked).
- Section 4: Jiang et al. (2018) checked against the full text: macaques trained on mirror lengths 2 and 3 transferred above chance to untrained length 4 (length 5 in one monkey); the 10,000–25,000 trials are recast as slow learning; this pro-continuity evidence was added to the challenges, with the inference that one or two items beyond training is not the decisive depth test.
- Section 4: Zhang et al. (2022) wording aligned with the abstract ("spatial relations between consecutive items"; no detection after extensive training).
- Section 4: Wang et al. (2015) now states that both species coded number and repetition pattern separately and only humans coded them jointly, in untrained macaques (abstract checked).
- Section 4: the reading of orangutan and primate call-sequence recursion claims flagged as this chapter's inference, with no published reply.
- Section 5: thesis no longer states that the regularity effect "indicates" a compositional code; it is attributed to Dehaene's group, and the quoted "signature" restored to "a putative signature of human singularity" (abstract checked).
- Section 5: the crow re-analysis attributed to Sablé-Meyer and Dehaene, authors of the original contrast, and its limits stated (unrefereed preprint, 20 data points per bird; question not settled).
- Section 5: Sablé-Meyer et al. (2026) now notes that overall behaviour still differed strikingly; Li et al. (2026) now notes olive baboons, that preschoolers' symbolic weights also rose with rotation, and what the 0.71 correlation relates (verifier correction).
- Section 5: Pajot et al. (2026) restated as the abstract has it (two tasks probing quadrilateral and geometric shape perception; from Dehaene's own group); the "format claim survives" sentence restricted to model-independent diagnostics.
- Section 6: Manser (2001) corrected: meerkat calls do vary with predator type; what is "not encoded in an obvious way" is the referential information per predator category (abstract checked).
- Section 7: Schlenker et al. (2016) restated with the abstract's hedges ("-oo" "possibly with a compositional semantics"; claims "correspondingly modest").
- Section 7 and Table 2: Antoun et al. (2026) hedged to the title's "may demonstrate"; the unsupported "processed as a unit: Yes" cell replaced; the chimpanzee row now records the Le Fur et al. preprint's claim of non-trivial compositionality instead of "Not shown" (bioRxiv abstract checked).
- Section 8: the claim that no trained animal shows hierarchical constituency qualified: Gisiner and Schusterman (1992) report hierarchical conditional relations among subsets of signs within a combination; the chapter now says no animal shows embeddable constituency, and "flat" templates became "fixed-arity" templates here, in Section 9, the opening, Section 10 and the summary.
- Section 8: the correction of note 07 restated as a correction of one reading of its conjunctive statement, as note 17 frames it.
- Section 8 and Table 3: the non-adjacent anomaly evidence restricted to one dolphin (Akeakamai), as the verifier corrected; "parses rather than matches" clarified as retrieving whole stored strings.
- Section 8: Fugazza et al. (2021) now reports that 20 typical family dogs showed no learning (abstract checked), so dog word learning is shown to be rare.
- Section 10: Bolhuis et al. (2014) hedges restored ("is likely to have emerged", "does not seem to have undergone modification"), as the verifier corrected.
- Section 10: the operationalisation of recursion as generalisation beyond trained depth no longer attributed to Fitch (2010), whose closed text the verifier could not check; it rests on Dehaene et al. (2015) and Lakretz and Dehaene (2021), and the macaque transfer is noted as the closest approach to the test.
- Summary: the bullet on trained sequence production no longer says "within the trained depth", and the role-structure bullet now matches the Section 8 qualification.
- Spot-checked against abstracts or full text (OpenAlex, PubMed, bioRxiv, PMC): Friederici 2006, Beckers 2017, Manser 2001, Schlenker 2016, Pajot 2026, Antoun 2026, Zhang 2022, Sablé-Meyer 2021, Stobbe 2012, Wang 2015, Becker 2025, Watson 2020, Malassis 2020, Ferrigno 2020, Liao 2022, Schmidbauer 2025, Hochmann 2008, Suzuki and Matsumoto 2022, Girard-Buttoz 2025, Herman 1993, Jiang 2018, Le Fur 2026, Gisiner 1992, Fitch 2010, Watumull 2014, Lameira 2024, Price 2015, Sablé-Meyer 2026, Wartel 2026, Berthet 2025, Leroux 2023, Terrace 1979, Schlenker 2023, Fugazza 2021, Truswell 2017. All 180 cited keys are in the bibliography as verified or corrected; framing scan found statistical and associative models only as targets.

### Argument, levels and coverage review

- Front matter: status set to reviewed.
- Opening: "fixed arity" defined, and the claim that no result shows "a constituent that is itself an input to further combination" corrected to no composed unit re-entering a further combination of the same kind. The old wording contradicted Section 8, where the sea lion's sign groupings feed a fixed-length instruction.
- Section 1: "supra-regular" and "hierarchical constituency" defined on first use; the linking inference for the pairing diagnostic [Marr:C/A] stated; the flat-template claim tagged [Marr:C/A].
- Section 2: non-adjacent dependency defined; the closing claim about abstraction over variables tagged [Marr:A]; the ten Cate and Okanoya claim split into a grammar-class part [Marr:C] and a learning part [Marr:A]; "It should also register" made explicit.
- Section 4: the associative-accounts paragraph reordered so that Poletiek et al. are presented with the other target accounts, not as part of the refutation; the refutation now says it targets the macaque and crow transfer results, not the baboons' pair-training data.
- Section 4: Dehaene et al. (2022) tagged [Marr:A]. The Wang et al. (2015) linking sentence now states the inference from imaging [Marr:I] to an algorithmic claim (one code for linguistic and non-linguistic sequences). The chapter's inference on natural call sequences tagged [Marr:C]. The open problem's repeated macaque parenthesis removed, and the challenges paragraph tightened.
- Section 5: linking inferences added for Sablé-Meyer et al. (2022) [Marr:C/A] (processing difficulty tracks description length) and Dehaene et al. (2022) [Marr:C/A/I] (MDL predicts brain activity as well as behaviour, per the verified abstract); a run-on sentence on Sablé-Meyer et al. (2026) split.
- Section 6: the honeybee claim and the consequences-for-Section-7 inference tagged [Marr:A].
- Section 8: the dolphin sentences now state that they combined object, modifier and action terms (note 17, finding 14); Sofia introduced as a dog trained on two-item requests; the correction of note 07 compressed.
- Section 9: linking inference for Seyfarth et al. (2005) [Marr:C/A] stated (from playback behaviour to properties of the representation); the domain-restriction passage compressed to remove repetition of the thesis.
- Section 10: Berwick and Chomsky's "rewiring" clause tagged [Marr:C/I] as the proposed implementation of Merge; the Strong Minimalist Thesis glossed from note 07, finding 81. Conclusion 1 now also covers the trained marine mammals' sign groupings, which had been omitted and so contradicted Section 8. Conclusion 2 rephrased precisely (nested-sequence production is not uniquely human under training; a human advantage survives). The macaque pointer shortened and cross-referenced to Section 4.
- Section 7: the honesty note compressed to point to the section thesis rather than restate it.
- Summary: added a birdsong bullet [Marr:C] and a single-call reference bullet [Marr:A], which together cover Sections 3 and 6. The geometry bullet now states its conclusion: a graded human advantage, and model fit alone does not diagnose a symbolic code.
- Open questions: added a formal grammar-class analysis of long-range birdsong and a test of whether a call's evoked referent changes role in combination, both from the section open problems.
- Coverage checked clause by clause against the brief and against the landmark tables of notes 07 and 17. Every landmark paradigm is present, and no keys were added. Chapter cross-references (02, 03, 04, 07, 08, 13) match docs/03_search_plan.md. Paragraphs containing overlong lines were rewrapped. Prose is about 8,000 words, excluding citations and tables.

### Honesty and verification pass (2026-12-07)

- R44 (consistency), Section 4: Jiang et al. (2018) restated to the common statement: both macaques transferred to untrained length 4; length 5 was tested, and the two-rule ("next" and "mirror") embedding trained and tested, in one monkey only; the full six-item sequence was trained, not generalised.
- R44 (consistency), Section 4 challenges: "untrained lengths 4 and 5" corrected to length 4 in both monkeys and length 5 in the one monkey tested; "one or two items beyond" corrected to one item (two in one monkey).
- R44 (consistency), Section 10 and Summary: the macaques' transfer beyond training restated as one length in both monkeys and two in one.
- R46a (check corrected), Section 8: the five-word sentence figure now cited to Herman (2010) alone, quoting its wording; Herman et al. (1984) kept for the two languages, the reversible relational sentences and the novel sentences; the unread detail that the sentences combined object, modifier and action terms removed.
- R46b (check confirmed), Section 8: the sea lion's name, Rocky, now cited to Cook, Reichmuth and Hanke (2021), used only for the name.
- R46b (honesty clause), Section 8: added the sea-lion researchers' own later (1997) associative-learning reading and the reported consensus that no animal uses grammar systematically, as reported by Cook et al. (2021), with Herman's replies and Cook et al.'s own conclusion as the response; the section thesis, Table 3 (Rocky row) and the role-structure Summary bullet now record the associative reading.
- R49 (check confirmed), Section 10: the link between Berwick and Chomsky's "rewiring" and the dorsal pathway is now stated with page references (pp. 79, 156–164, figures 4.4–4.6): the proposed rewiring completes a dorsal–ventral fibre-tract "ring" from a middle-temporal lexicon to BA 44, whose dorsal limb is unmyelinated at birth (Perani et al. 2011; Chapter 02, Section 6.6), and which the book says is incomplete in macaques and chimpanzees; the book's speculative status and its own dating window (about 200,000 to 60,000 years ago, likely before 80,000) added.
- R49 (source added), Section 10: Becker (2026) added as a challenge naming the book and arguing against saltatory emergence and for a more continuous Merge, with its limits (no new data; arcuate–middle-temporal framing against the book's arcuate–superior-temporal-sulcus gap); no Berwick or Chomsky reply found; the "no half-Merge" exchange (Berwick and Chomsky 2019; Martins and Boeckx 2019) reported as addressing the substrate-to-operation inference, not the anatomy; the fit of a strengthened fibre with the book's own small-change mechanism labelled as the chapter's inference.
- R49, Section 10 thesis, closing sentence and Summary: the tract finding is now said to challenge the chimpanzee clause of the book's implementation proposal while leaving the computational claim untouched; whether the weak connection completes the ring is stated as open.
- R29 (consistency): the duplicate key berwick2016only replaced by the canonical berwick2016why in Section 10 (text, Table 4, challenges) and in the digest.
- Open questions: added a test of an associative account against trained marine mammals' responses to novel sign combinations, and whether the chimpanzee arcuate connection completes the ring Berwick and Chomsky's proposal requires.
- Digest: thesis, claims 7, 14 and 16, the mirror-sequence and reversible-instruction evidence, the marine-mammal and arcuate challenges, the debates, the out-of-distribution verdict and the open questions updated to match.
- Adversarial check of this pass: the Jiang et al. (2018) trained lengths (2 and 3), the length-4 test in both monkeys, the length-5 test in monkey G alone and the two-rule training of that monkey alone were re-checked against the PMC full text (PMC6606444), and Section 4 now says the two-rule sequences were trained, not only tested, in one monkey. Section 10 now quotes the book's hedge on the rewiring ("may have arisen from"), says the authors "tentatively link" it to the ring and that their level mapping is speculative, and cites Perani et al. (2011) only for what its verified abstract supports (immature intrahemispheric connectivity in newborns). Because whether the chimpanzee connection completes the ring is open, "removes an argument for saltational origin" became "weakens", here and in digest claim 16. The Summary bullet on the tract now records that no reply was found and that ring completion is open; Section 8's closing sentence says the investigators "questioned" the syntactic interpretation rather than "disputed" the mechanism.

### Honesty and verification pass, round 2 (2026-12-07)

- S13 (consistency), Section 4: Jiang et al. (2018) now states the verifier's resolution: both macaques were trained on repeat and mirror sequences (not mirror only) of lengths 2 and 3 only, transferred to untrained length 4 before any length-4 training, and were trained on length 4 (about 10,000 trials each, per the Methods) only after all transfer tests; the about-60% length-4 accuracy is post-training performance, and the paper does not say which trials its 10,000–25,000 range counts.
- S13 (consistency), Section 4: the test conditions the verifier recorded (every test trial rewarded, chance set at 1/24 for length 4, no first-day accuracy in the main text) and the trained monkeys' ordinal-position pattern, against the children's chunking, added.
- S13 (consistency), Section 4 challenges: "trained mirror lengths 2 and 3" corrected to trained lengths 2 and 3, the transfer placed before length-4 training, and the authors' own scope limit added (both grammars "may be accommodated by a simple 'stack'"; more complex supra-regular grammars untested).
- S07 (source added), Section 8: Schusterman and Gisiner (1997) now cited directly as a verified work whose text was not read; its content is attributed to Cook et al. (2021) and to Schusterman, Reichmuth Kastak and Kastak (2002), which states the associative position (general learning processes, *if ... then* rules, learning by exclusion); the 1989 parsimony argument (Schusterman and Gisiner 1989) added as the argument it continues.
- S07 (source added), Section 8: the scope of the challenge stated: it targets mechanism, not sign classes; the 2002 chapter credits rules with only "part of the performance", still calls Rocky's position-based sign classes "evidence of syntactic comprehension" and puts her relational-instruction accuracy above chance but below 50%; Bauer et al. (2020) added as a review that reads the results as "something akin to receptive syntax".
- S07 (source added), Section 8: the response corrected: Herman (1999) answers Kako, not Schusterman and Gisiner, and is now cited only for that; the response rests on Herman (1988) and Herman (1989), whose arguments (remote associations, exceeding taught sequences, symmetry as a test of reference) are given with its concession that representational evidence is "lacking or weak for the sea lion Rocky", dated before the 1992 study; no Herman reply to the 1997 chapter was found.
- S07, Section 8: Rocky's name now cited to Herman (1989), Schusterman et al. (2002) and Cook et al. (2021), and Cook et al. described as a review by researchers Schusterman mentored instead of "a later review from her laboratory", which the cook2021mind record does not support (bibliography rebuild, S26).
- S07, Section 8 thesis, Table 3 (Rocky row) and the Summary's role-structure bullet: Herman's 1989 concession for the sea lion added beside the investigators' associative reading.
- S07, Open questions: the associative-account question extended to non-adjacent units in anomalous strings, the remote associations Herman argued limit associative chains.
- Digest: claims 7 and 14, the mirror-sequence evidence (the wrong ordering "after 10,000 to 25,000 trials" removed), the within-depth and marine-mammal challenges and the sea-lion open question updated to match.
- Adversarial check of this pass: the Section 4 Jiang et al. (2018) text and the Section 8 sea-lion text were re-checked against the note 07 and note 17 round-2 addenda and the jiang2018production and p91 records. The stack caveat is now introduced as a limit on grammar class, not depth ("in a similar way" overstated the parallel). Section 8 now quotes the 2002 chapter's "part of the performance" with its "relatively simple forms of learning" (dropping "only", which set it against the same chapter's *if ... then* statement), gives "evidence of syntactic comprehension" as the 2002 chapter citing Gisiner and Schusterman (1992), and says the remote-association link is not in the abstract of Herman's 1989 reply, the only part read (its full text is closed). For balance, the Section 8 thesis and closing sentence, Table 3's Rocky row, the Summary bullet and digest claim 14 now add that the investigators still called Rocky's position-based sign classes syntactic comprehension, and quote Herman's "lacking or weak" rather than "weak"; "the main defender" became "Herman", and "the dolphins" became "the dolphin" where the 1989 reply (about Akeakamai) is meant. Digest: "a simple stack fits" became "may accommodate", following the source.

### Honesty and verification pass, round 3 (2026-12-07)

- T12 (check qualified), Section 8, equivalence classes as target: "the dolphins and Rocky discriminated exactly that [Marr:A]" replaced. That symmetric classes cannot encode theme versus goal is now marked as the review's inference from note 17, with no published exchange [Marr:C]; the dolphins' role assignment by word order keeps [Marr:A] [@herman1984comprehension]; for the sea lions, the 1988 abstract (re-read) states that sign order assigned the transported object and the goal and lists role reversals on successive trials among the variables affecting memory for the goal, with no accuracy reported [@schusterman1988artificial], and Rocky was above chance but below 50% on four- to five-sign relational instructions [@schusterman2002cognitive] [Marr:C]; the two readings in the records are given, both doubting represented roles for the sea lion for different reasons (Herman's "lacking or weak", signs attached to entities rather than concepts; the sea-lion researchers' conditional sequential discrimination, though their 2002 chapter still calls her position-based sign classes syntactic comprehension), with the linking inference that an ordered conditional rule, however explained, already exceeds a symmetric class, and represented roles marked [Marr:A, contested].
- T12, Section 8 thesis, Table 3 (Rocky row) and the Summary's role-structure bullet: the sea lion's role–filler independence is now stated as order-dependent behaviour (above chance, below 50% on longer relational instructions, no accuracy reported for reversed pairs) whose representational reading is contested.
- T12 (edited-volume chapters), Section 8: where Rocky's name and the associative reading rest on Schusterman, Reichmuth Kastak and Kastak (2002) and Cook, Reichmuth and Hanke (2021), both are now identified as chapters in edited volumes whose peer review is not established (their records have peer_reviewed false); "the 2021 review" became "the 2021 review chapter".
- T09 (check), Section 8, Table 3, Summary and digest: checked for the claim that both camps rank the sea-lion case below the dolphin case; none was found. The ranking is attributed to Herman's 1989 reply alone, and the text already says that only its abstract was read. No change.
- Digest: claim 14 and the marine-mammal challenge updated to match.

#### Adversarial check, round 3

- Section 8, equivalence classes as target: "Both readings in the records doubt" narrowed to "Both parties to the 1988–1989 exchange doubt", and the sentence now adds that the 2020 review and the 2021 review chapter read the sea lions' responses as syntax-relevant (bauer2020relevance; cook2021mind, reported earlier in the section), so the records' positive readings are not dropped; the over-long line was reflowed.
- Section 8: the non-standard tag "[Marr:A, contested]" (not a protocol tag, and not counted by the validator) replaced by "contested and not established [Marr:A]".
- Digest: the role–filler binding verdict listed Rocky without qualification beside the dolphins and Kanzi; it now states the sea lion's case as order-dependent behaviour whose representational reading is contested, as section 8, Table 3 and the Summary do. The marine-mammal challenge's "[Marr:A, contested]" tag was replaced in the same way.
- Checked, no change: the 1988 abstract wording (sign order assigned transported object and goal; reversing the order reversed the meaning; reversals on successive trials listed among variables influencing memory for the goal; no accuracy given), the 35-trial relational figure (above chance, below 50 per cent, read from a figure) and the edited-volume status of cook2021mind and schusterman2002cognitive match their records; no sentence says that both camps rank the sea lion below the dolphin.

### Editorial pass (2026-12-08)

- E13, Section 4 (bracket paradigm): the crows' raised depth is now stated from the PMC full text of liao2022recursive: the authors raised the depth from two to three bracket pairs but trained the crows on three-pair lists before testing novel three-pair combinations, and say they "shied away" from testing deeper nesting than trained.
- E13, same passage (error found while checking): "mostly produced centre-embedded sequences" overstated the three-pair result; centre-embedded sequences were the most frequent classified response, about 43% of completed sequences (579 of 1343), against about 1% crossed and no tail-embedded responses.
- E13, Challenges and responses: "the crows' performance at a raised depth" now reads "the crows' centre-embedded responses to novel combinations at the raised depth of three pairs, a depth on which they had been trained", so it cannot be read as transfer beyond training.
- Digest: the bracket-transfer item adds the three-pair test after three-pair training; the within-depth challenge says the continuity side cites crows at a raised but trained depth, pooled data and the macaques' transfer one length beyond training (two in one monkey).

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group C (item E13; LLM-assisted).

- E13, Section 4 (bracket paradigm): the three-pair proportion (about 43% of completed sequences) was given without the chance level, which could deflate the result; checked against the PMC9629703 full text (6 centre-embedded orders of 720, chance under 1%; 579 of 1343 completed six-item sequences, "far more often than expected by chance"), the sentence now says far above a chance level under 1%.
- E13, same passage: the authors' reason for not testing deeper nesting ("even human children struggle with spontaneously generalizing to deeper center-embedded structures") added beside "shied away", so the scope limit is reported with the authors' own justification.
- Checked without change: three-pair training before testing (two three-pair training lists, criterion 60% over 2 days, then 10% transfer trials), about 1% crossed (1.3% and 0.8%) and no tail-embedded responses, the Challenges sentence and both digest entries.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" (ADR-0006), after Open questions; the evidential part is unchanged.

### Relation check

- Item 1: Derivation 9 now applied only to the projection restricted to trained depths (the two hypotheses do not share the full projection), and the Derivation 3 corollary stated as the exception it is (every candidate's value at a composite fixed by its factors), which presupposes the generalisation at issue; bearing marked as by analogy; watumull2014recursion dropped from this item.
- Item 2: marked as by analogy, because the chapter does not model counting and pairing as CFS candidates; ojima2014nonhierarchical kept only under Tensions.
- Item 4: the chapter's "represent" (listeners' representation inferred from behavioural tests) is now kept apart from CFS's (R); macedonia1993variation dropped.
- Item 5: the one-level limits stated as the code has them (`ExprFiniteForAll` bodies admit no nested quantifier; `EditCompositeTag.sub_tags` admits only atomic tags); Audit 05 lane L5 cited for the validators' exactness.
- Item 6: W1-03a (L8-05) removed from an item about W3 and W4; W4-06 restated as L4-03 has it (it expects interventional masking to drop the genuine dependence), not as filing that dependence as a false positive; "counts against present tests" replaced by an analogy, since the defects are Audit 05 findings, not evidence in this chapter; scope limited to implemented rows (W4-02 to W4-05 are pending, M3).
- Tensions, first item: relabelled a potential tension; Derivation 9 added (CFS agrees that outputs do not settle internal routes); the "content" clause now cited to Derivation 10, which states it, rather than Derivation 2; "at any grain" replaced by behavioural or neural change; Part XV, Attack C stated as approached, since it also requires shared anchors.
- Tensions: added the strongest constraint on the harness (Section 4, lakretz2021recursive): the pending metamorphic relabelling gate (spec 02 §3.4, M5) tests the lower rung of Table 1, and no spec tests a driver beyond the depth of its examples.
- Tensions, tightened criteria: "after AGL failures" corrected to after counting could explain animal AGL successes (Section 2); corballis2007recursion moved to item 2.
- Checked, no bearing, and follow-ups: compressed; the second follow-up now separates a driver depth evaluation from the relabelling gate, which checks verdict invariance, not a driver.
- Checked, no change: every CFS quotation (Part 0; Part III, "Scope, and a question that can be wrong"; Part IV, "Representation is derived"; Part XIII; Derivations 2, 3, 7, 9 and 10), spec 02 I-06 and §2.2, `_acyclic_topological`, and Audit 05 L4-01, L4-03, L7-01 and L8-04; every key is cited in the evidential part; git diff shows no change outside the section and the Review log; length 998 words.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `huybregts2024response`: lead 36, corrected: the chapter ended the core-Merge exchange on Huybregts and colleagues' charge without note 07's record that no reply by Suzuki and Matsumoto was found; that record added.
- 2026-12-18, `dedhe2026flexibility`: lead 37, could not be confirmed: "the pooled studies did not test beyond the trained depth" goes beyond the abstract (full text closed); narrowed to no reported test of generalisation far beyond it, as the notes record.
- 2026-12-18, `nitschke2026supraregular`: lead 38, corrected: "No published reply ... exists" now "was found", the search outcome the notes record.
- 2026-12-18, `huybregts2024response`: follow-on, digest 06's core-Merge challenge now records that no reply to the rejection was found, as in lead 36.
