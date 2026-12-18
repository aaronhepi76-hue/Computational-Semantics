---
title: "Number, relations and inference in non-human animals"
chapter: "04"
status: reviewed
date: 2026-12-07
sources: ["04", "14", "16", "17", "19"]
method: LLM-assisted synthesis, see workflows/chapters.js.
---

# Number, relations and inference in non-human animals

## 1. The question, the criteria and the argument

Number, abstract relations and logical inference are the domains most often cited as
evidence that animals compute over symbol-like primitives, and the domains in which
Penn, Holyoak and Povinelli built their case for a human–animal discontinuity
[@penn2008darwinsa]. This chapter takes each claim at its own strength and asks two
questions of it: which property of symbols does the evidence establish, and does the
competence extend beyond the domain or task in which it was found? Navigation and timing
are treated in Chapter 03, infant number and object files in Chapter 05, sequence
learning and language-trained animals in Chapter 06, and the neural storage of variables
in Chapter 08.

"Symbolic" names several properties, which the literatures reviewed here test
separately (Table 1). One distinction, drawn in the gap research on magnitude codes,
does much of the work below: discreteness of *variables* (a finite set of registers with
distinct roles) differs from discreteness of *values* (each register takes one of
finitely many differentiated states), and both differ from discreteness of the physical
*vehicle* (countable cells or modules), which is an implementational fact that settles
nothing about format. The distinction builds on Lewis's and Goodman's accounts of analog
and notational representation and on Maley's argument that analog need not mean
continuous [@lewis1971analog; @goodman1968languages; @maley2011analog]. [Marr:A]

**Table 1.** Criteria for symbolhood used in this chapter.

| Criterion | Requirement | Typical diagnostic | Marr |
|-----------|-------------|--------------------|------|
| Abstraction | Tracks a property whatever its carrier (modality, format, low-level confound) | Cross-modal transfer; supramodal neurons | A, I |
| Discrete variables | Distinct registers with distinct roles | Number state separable from rule state | A |
| Discrete values | Finitely differentiated values | Ratio-independent exact discrimination | A |
| Operations over variables | Operation applies to untrained values | Ordering or arithmetic on novel values | A |
| Bidirectional reference | Sign-to-referent and referent-to-sign both available | Reversal test | A |
| Role–filler independence | Same filler in different roles, fixed by structure | Role-swap designs | A |
| Cross-domain recombination | Structure reused outside its domain of origin (Generality Constraint) | Within-subject transfer across domains | C/A |

The argument runs as follows. Number is an abstract variable with analog values;
small-set indexes exist in several species, exact labels need training, and no animal
induces a successor function, the rule that every number *n* has a next number *n*+1
(sections 2 and 3). Number and rule neurons are the strongest implementational evidence
for variable-like states but leave storage and role binding open (section 4). Transitive
inference defeats its associative target; relations between relations are limited, the
disjunctive syllogism is contested and structured counterfactual inference is
undemonstrated (sections 5 to 7). Role binding is documented within the social domain but
not shown across domains, which leaves the relational reinterpretation hypothesis
unrefuted on cross-domain reuse and eroded on relational representation (sections 8
to 10).

## 2. Number as an abstract, arithmetic variable

**Thesis.** Number controls animal behaviour across stimulus features, modalities and
formats, and supports ordering beyond the training range and approximate arithmetic on
untrained values. It meets the criteria of abstraction and of operations over a
variable. [Marr:A]

**Evidence.** Two rhesus macaques trained to order arrays of one to four items, with
size, shape and colour varied, spontaneously ordered unrewarded novel pairs from five to
nine [@brannon1998ordering]; the rule extended to 30, and in monkeys and humans accuracy
and latency were governed by the ratio of the values, which Cantlon and Brannon take as
a shared nonverbal system [@cantlon2006shared]. Monkeys chose the array approximating
the sum of two sequentially presented sets, with the same ratio-dependent errors as
college students tested nonverbally [@cantlon2007basic], and computed addition over large
sets as opposed to continuous extent [@flombaum2005rhesus]. Pigeons compared a constant
number with the number left after a subtraction [@brannon2001numerical]; chicks tracked
one-by-one transfers between screens and solved successive additions and subtractions
[@rugani2009arithmetic]. Monkeys taught that 26 arbitrary symbols stood for zero to 25
drops of juice combined symbol pairs and transferred to a new symbol set, using learned
tokens as operands [@livingstone2014symbol], and honeybees used blue as "add one" and
yellow as "subtract one" on novel problems [@howard2019numerical]. Generalisation to
untrained values is what an operation over a variable predicts and a stored list of
trained responses does not. [Marr:A]

Number is also abstract across modality and response. Rats discriminated the number of
auditory cycles and signal duration with equal ratio sensitivity, methamphetamine
shifted both functions leftward by about 10%, and Meck and Church proposed one
accumulator with "counting" and "timing" modes [@meck1983mode]; an earlier run-length
study did not establish that number rather than time controlled the runs
[@platt1971localization]. Crows produced one to four vocalisations to arbitrary number
cues, and the acoustics of the first call predicted the total, indicating a planned
numerical sequence [@liao2024crows]. Humans, monkeys and numerate and innumerate
Tsimane' adults spontaneously categorise sets by number rather than area, the bias
stronger in humans and growing with mathematical experience, so symbolic numeracy
amplifies rather than creates the shared system [@ferrigno2017universal]. [Marr:A] Number
sensitivity reaches flies, whose ratio-dependent preference for larger sets is reduced by
silencing LC11 neurons [@bengochea2023numerical], and zebrafish, whose dorso-central
pallium responds to numerosity change [@messina2022neurons]. [Marr:A/I] The silencing and
gene-expression results locate number sensitivity in identified circuits; they bear on
the algorithm only through the ratio-dependent behaviour they modulate.

**Challenges and responses.** Numerosity correlates with continuous magnitudes. Leibovich
and colleagues argue that this makes it nearly impossible to study numerosity in
isolation, that number results can be explained at least in part by continuous
magnitudes, and that the evidence no longer supports an innate number sense
[@leibovich2017sense]. Bees in a typical design learned continuous cues, and a network of
visual filters with a simple associative rule suffices for those stimuli
[@maboudi2021nonnumerical]; bumblebees inspect items one at a time
[@maboudi2020bumblebees; @skorupski2018counting]. Clarke and Beck rebut the congruency,
confound and imprecision arguments and defend the claim that the number sense represents
natural and rational numbers [@clarke2021number]; tuning invariant to area, density and
modality resists any single continuous cue (section 4); and Zanon and colleagues, a group
that includes the authors of the original bee studies, argue that analyses using the low
spatial frequencies bees actually see show numerosity processing [@zanon2026stimuli]. The
filter model shows sufficiency for one stimulus set,
not that bees ignore number when continuous cues are controlled, and sequential
inspection with memory for visited items is itself one-to-one tagging, which changes the
algorithm rather than removing number. A historical standard still applies: Davis and
Pérusse required transfer across situations before crediting counting and proposed
"protocounting" for intermediate cases [@davis1988numerical], a standard several insect
results meet only in part. [Marr:A]

**Open problem.** No independent laboratory has replicated the insect arithmetic and
zero results with continuous and spatial-frequency cues controlled.

## 3. The format of animal number: magnitudes, indexes and labels

**Thesis.** The dominant format is an analog magnitude whose discriminability falls with
the ratio of the values compared. It meets discreteness of variables and operations over
variables but fails discreteness of values. A small-set index system adds discrete
values in several species but is task-dependent. Exact labels need training, and no
animal induces a successor function. [Marr:A]

### 3.1 Magnitudes, and whether they are symbols

Gallistel and Gelman hold that nonverbal counting represents countable quantity by
real-valued magnitudes with scalar variability, apparently the same magnitudes that
represent duration; a discrete increment defines a "next" value for counts, continuous
accumulation a dense ordering, and the two are combined arithmetically, for example to
compute expected income from a foraging patch. Primitive arithmetic is over reals, and
integers are derived [@gallistel2000nonverbal]. [Marr:C/A] On this functional criterion
magnitudes are symbols, because they enter computations that respect the arithmetic of
what they represent [@gallistel2009memory]. Beck argues that they fail a structural
criterion, the Generality Constraint (a thinker who can think that *a* is *F* and that *b*
is *G* can also think that *a* is *G* and that *b* is *F*): analog magnitude states do not
recombine systematically with other concepts in this way, and so carry non-conceptual
content [@beck2012generality; @beck2015analogue]. [Marr:A]

Table 1 dissolves part of the dispute. Note 04 judged that number magnitudes fail the
discreteness criterion; the gap research on magnitude codes restricts that verdict to
values, and the chapter follows it. The magnitude's values form a dense ordered set
read by monotonic covariation, so it fails discreteness of values; numerosity is a
register with its own role and type-specific operations, so it meets discreteness of
variables. Gallistel does not hold that stored quantities are written in a dense format:
he calls rate codes "energetically inefficient and computationally awkward" and judges
"a combinatorial code is more plausible" [@gallistel2017coding]. Animal number is best
described as a discrete variable with analog values. [Marr:A] The scale of those values
remains disputed. Brannon and colleagues read pigeon subtraction as evidence for a
linear scale with scalar variability [@brannon2001numerical]; Dehaene disputed that the
data decide the question [@dehaene2001subtracting], and the authors replied
[@gallistel2001response]. Neural tuning is described as logarithmically compressed in
monkeys and crows [@nieder2003coding; @ditz2015neurons] [Marr:I], while monkeys' symbol
addition suggests a relative, shifting scale [@livingstone2014symbol] [Marr:A]. Compressed tuning does not
by itself fix the algorithmic scale; that linking inference would need a model of how
downstream operations read the population, which is not settled.

### 3.2 The object-tracking signature across species

Note 04 described animal number as analog throughout; the gap research on object files
qualifies this, and the chapter follows the qualification. An object file is a discrete
index that points to an individual and can survive feature change; a set of open files
represents a small cardinality exactly. A ratio-independent limit near three or four, the
signature of such indexes, appears when items are introduced singly and tracked as
individuals. Over
200 semi-free-ranging rhesus monkeys watching apple slices placed into two containers
chose the larger set for 1 vs 2, 2 vs 3, 3 vs 4 and 3 vs 5 but failed 4 vs 5, 4 vs 6,
4 vs 8 and 3 vs 8 [@hauser2000spontaneous]; failure at 4 vs 8, a 1:2 ratio, is the set-size signature,
not the ratio signature. In violation-of-expectation tests rhesus monkeys expected the
outcomes of 1+1 and 2+1 but failed 2+1+1 and 1+1+1, which the authors argue fits object
files better than continuous or magnitude representations [@hauser2003spontaneous];
tamarins likewise expect two objects after 1+1 [@uller2001spontaneous]. Chicks with
contour, area and spacing equated discriminated 1 vs 2 and 2 vs 3 but not 3 vs 4 or
4 vs 6 [@rugani2008discrimination], and guppies and undergraduates tested on the same
ratios were ratio-independent for one to four items and ratio-dependent above, which
Agrillo and colleagues take as two systems shared by humans and fish
[@agrillo2012evidence; @agrillo2018understanding]. Salamander evidence is weak: a set-size
limit for live prey [@uller2003salamanders] is reported only in a later summary, with prey
movement uncontrolled, and in two related species choice tracked prey movement, which the
authors read as consistent with analog magnitudes [@krusche2010quantity]. [Marr:A]

The format matters. Rhesus monkeys assign identity by spatiotemporal continuity over
feature differences [@flombaum2004dynamic], as an index does. Two carrion crows on a
change-localisation task had a capacity of about four items with largely independent
hemifield capacities [@balakhonov2017crows], as monkeys do [@buschman2011neural], and
load effects in the crow nidopallium caudolaterale are "virtually identical" to those in
monkey prefrontal cortex [@hahn2021working]. [Marr:A/I] The linking inference is that a
capacity near four with independent hemifield limits indicates discrete storage resources
rather than one shared quantity; the hemifield result is behavioural in crows and neural in
monkeys. It supports discrete indexes, and so exact small cardinalities, not discrete
featural content: within a hemifield the information held about each item falls as items
are added, which Buschman and colleagues describe as slot-like resources each containing
a limited pool [@buschman2011neural], and the computation crows and monkeys share is
divisive normalization, in which each item's signal is scaled down by the total load
[@hahn2021working].
Continuous-resource accounts contest even the item limit (Chapter 00).

**Challenges and responses.** Trained rhesus monkeys show ratio-dependence with no
small-number discontinuity [@cantlon2006shared], as do great apes judging up to ten items
[@hanus2007discrete], naive olive baboons on first exposure [@barnard2013inherently] and
apes in an infant-style design [@cacchione2014phylogenetic]; chicks in another procedure
discriminated 4 vs 6 and 4 vs 8, which the authors attribute to one analog system
[@rugani2014small]. Several of the rhesus and tamarin studies cited in this chapter
[@hauser2000spontaneous; @hauser2003spontaneous; @uller2001spontaneous;
@flombaum2005rhesus; @barner2008evidence] were co-authored by Marc Hauser, whom the US
Office of Research Integrity found in 2012 to have committed research misconduct; none of
them is among the works named in that notice [@ori2012findings], but no independent
replication of the semi-free-ranging paradigms was found. The two-system response is that
tasks select systems: indexes when items are tracked singly, magnitudes when attention
goes to the collection [@feigenson2004core; @rugani2014small], and guppies show both
signatures in one design [@agrillo2012evidence]. The object-tracking system is supported
in birds and fish; its primate support is narrower than its citation rate suggests.
[Marr:A] A third finding needs explaining. Under conditions designed not to elicit
magnitude or one-to-one comparison, rhesus monkeys chose 1 vs 2 and 1 vs 5 but not 2 vs 3,
2 vs 4 or 2 vs 5, which Barner and colleagues read as a non-linguistic singular–plural
distinction [@barner2008evidence]; infants fail 1 vs 4 [@feigenson2005limits] and toddlers
succeed only at 22 to 24 months, when they produce plural nouns [@barner2007relation], so
monkeys appear to do what younger humans cannot. [Marr:A]

### 3.3 Zero

Rhesus monkeys spontaneously ordered empty sets below one with distance effects
[@merritt2009empty]; the chimpanzee Ai was trained on a zero symbol [@biro2001use]; the
parrot Alex used "none" for an absent quantity [@pepperberg2005number]; bees placed the
empty set below one [@howard2018numerical]. Monkey ventral intraparietal neurons treat
the empty set as a category apart from countable numerosities, prefrontal neurons place
it next to one [@ramirezcardenas2016neuronal], and crow neurons tuned to zero show
distance effects [@kirschhock2021behavioral]; Nieder frames this as a precursor of the
zero concept [@nieder2016representing]. [Marr:A/I] The linking inference is that the
parietal-to-prefrontal transformation implements treating absence as the minimum of an
ordered variable. That is a property of the magnitude format: a limiting magnitude, not
a symbol for the empty set that enters exact arithmetic. The trained labels show that an
arbitrary sign can be attached to the empty set, but Ai's zero transferred incompletely
across tasks [@biro2001use], and none of the studies reviewed here shows an animal using
zero as an operand in exact arithmetic [corrected by verifier].
[Marr:A] The bee result is unreplicated (section 2).

### 3.4 Labels, reversal and the successor question

Discrete labels for values beyond the object-tracking range, and bidirectional reference,
appear, if at all, after training with arbitrary tokens. The chimpanzee Ai labelled set sizes with Arabic numerals
[@matsuzawa1985use]; the chimpanzee Sheba, without training on combination, summed
numerals placed at locations [@boysen1989numerical]. Alex comprehended English number
labels for subsets of heterogeneous arrays at over 80% accuracy [@pepperberg2005number;
@pepperberg2006grey; @pepperberg2012further] and, taught only the labels for numerals
seven and eight and their order relative to six, inferred the labels for sets of seven
and eight, which Pepperberg and Carey read as constructing cardinal meaning from ordinal
position on a count list [@pepperberg2012grey]. [Marr:A] Honeybees mark the other end.
They learned to match signs to two and three and transferred to new elements, but bees
trained sign-to-number could not perform number-to-sign; the authors conclude that the
association was task-specific but that an insect brain can meet the basic requirement for
numerical symbolic representation [@howard2019symbolic]. Shaki and Fischer argue that
numerical ordering was never tested and the evidence is inconclusive
[@shaki2020nothing]; the authors replied [@howard2020reply]. On Table 1 the failed
reversal marks a label without bidirectional reference. [Marr:A] In between, after long
training to associate shapes with numerosities, many monkey prefrontal neurons (few
parietal ones) responded to the shapes according to their numerical value
[@diester2007semantic], the best single-cell evidence for how an arbitrary sign acquires
numerical content. [Marr:A/I] The linking inference is that matched tuning to a shape and
its numerosity implements a sign-to-number mapping; the reverse mapping was not tested.

**Challenge from development.** In Carey's account, children learn the count list as a
placeholder, its first meanings come from parallel individuation enriched by
natural-language quantifiers, and analog magnitudes are mapped onto numerals only later
[@carey2009origin; @feigenson2004core]; Gallistel and Gelman derive integers from
magnitudes instead [@gallistel2000nonverbal]. The animal data cannot decide between them,
because no animal has been shown to induce the successor principle and Alex's inference
concerns two values in one subject. The rhesus studies cited here for parallel individuation
and a singular–plural distinction [@hauser2000spontaneous; @barner2008evidence] were
co-authored by Marc Hauser, as was the large-number addition study
[@flombaum2005rhesus]. As section 3.2 reports, none of these papers is among the works
named in the 2012 research-misconduct findings against him [@ori2012findings], but no
independent replication of the semi-free-ranging paradigms was found. Rhesus magnitudes
are also shown by trained monkeys in studies Hauser did not co-author
[@brannon1998ordering; @cantlon2006shared] (section 2); the index-like evidence in monkeys
from other laboratories, identity tracking by spatiotemporal continuity and a
working-memory capacity near four [@flombaum2004dynamic; @buschman2011neural] (section
3.2), does not test numerical choice. If the Hauser co-authored rhesus
results hold, monkeys have parallel individuation (the index system of section 3.2) and a
singular–plural distinction besides magnitudes [@hauser2000spontaneous;
@barner2008evidence; @flombaum2005rhesus], so what they lack is the placeholder list and
its linguistic support, which is Carey's position (Chapter 07). [Marr:C/A]

### 3.5 Number and space

Three-day-old chicks familiarised with five elements associated two with the left and
eight with the right, but eight with the left after familiarisation with 20, suggesting a
relative number–space mapping before cultural experience [@rugani2015number]. Comments
argued that the analysis assumed unbiased chicks and that the design had loopholes
[@harshaw2015comment; @mangalam2015comment]; Núñez and Fias argue that the data show
neither numerosity-to-space mappings nor a number line, lateralised processing in the
chick brain explaining them [@nunez2017ancestral]. The authors replied
[@rugani2015response], and the same group later found, controlling each chick's lateral
bias, that numerical magnitude explained left choices [@rugani2020numerical]. Rhesus
monkeys also map number onto space [@drucker2014rhesus]. [Marr:A] In a nonverbal task,
space interfered with time judgments more than the reverse in 16 humans, whereas two
rhesus monkeys showed symmetric interference [@merritt2010monkeys]: a magnitude–space
association is shared, the asymmetric, metaphor-like mapping is not. [Marr:A]

**Open problem.** Whether any animal represents exact successor relations beyond the
object-tracking range is untested except in single-subject parrot work.

## 4. Neural codes for number and for rules

**Thesis.** Number neurons that abstract over modality and format, present without
training and in independently evolved pallial structures, and rule neurons that hold the
active operation apart from its operands, are the strongest implementational evidence for
variable-like states in non-human brains. Their format is graded tuning, and they leave
storage and role binding open. [Marr:A/I] The evidence is implementational; each step to
the algorithmic level is a linking inference, stated below.

**Number neurons.** In monkeys matching the number of items in successive displays, with
area, density and shape controlled, many lateral prefrontal neurons were tuned to a
preferred numerosity, and overlapping tuning curves account for the distance and size
effects [@nieder2002representation]; the tuning is compressed [@nieder2003coding].
Numerosity-selective neurons in the intraparietal sulcus complete a parieto-frontal
network and encode sequential and simultaneous numerosities [@nieder2004parietofrontal;
@nieder2006temporal; @nieder2009representation]. Monotonic "summation" coding in the
lateral intraparietal area (LIP) [@roitman2007monotonic] coexists with tuned "labelled-line" neurons, and parietal
neurons encode the number of self-generated actions [@sawamura2002numerical;
@nieder2016neuronal]. [Marr:I] Some prefrontal and parietal neurons respond alike to the
number of auditory pulses and visual items [@nieder2012supramodal], and in crows a
format-specific code during encoding gives way to a format-independent code during memory
[@ditz2020formatdependent]. [Marr:A/I] The linking inference is that a population of
invariant labelled lines implements a category variable ("three") with analog precision,
the neural counterpart of abstraction: one neuronal category for three tones and three
dots.

**Spontaneity and convergence.** Number neurons occur in monkeys performing an unrelated
colour-matching task [@viswanathan2013neuronal], numerically naive crows
[@wagener2018neurons] and young chicks [@kobylkov2022number]. Spontaneous tuning is also
modifiable: Nieder's 2025 commentary treats the numerosity-selective neurons found in the
monkey ventral intraparietal area before any numerosity training as "initial evidence
that learning is not required" for them, and reports that discrimination training then
increased the number of prefrontal numerosity-selective neurons and sharpened their
tuning, while tuning in the ventral intraparietal area did not sharpen
[@nieder2025neuronal]. [Marr:I] The
crow nidopallium caudolaterale, which evolved independently of neocortex, holds
log-compressed number neurons closely resembling primate ones [@ditz2015neurons], and
crow sensorimotor neurons turn a perceived number into a planned number of pecks
[@kirschhock2022number]; Nieder argues for convergent evolution
[@nieder2021evolutionary]. [Marr:I] That one coding scheme appears in a layered cortex
and a nuclear pallium suggests that it is defined above its tissue, the implementational
face of substrate independence; the inference is from convergence, not from a
demonstrated common algorithm. [Marr:A/I]

**Challenges and responses.** Units tuned to numerosity with ratio-dependent (Weber-law)
discrimination have been reported in a deep network trained for object recognition
[@nasr2019number] and in untrained, randomly initialised networks [@kim2021visual], which
challenges the inference from tuning in naive animals to an innate code. Zhang and Wu
reply that the test used to find such units is invalid when the image sample is small
relative to the number of units: in Nasr and colleagues' network the selective fraction
fell from 9.6% with 7 images per condition to about 2% with 20 and to zero with 80. They
call their own results on numerosity-trained networks mixed [@zhang2020numerosity].
[Marr:A] Re-tests from 2023 to 2026 used different networks and stimuli, so none
replicates Zhang and Wu directly. With larger samples, units passing the selection test
persist, at low rates rather than at zero: 1.70% of a late layer in an object-trained
network and 0.54% in an untrained one with 900 images per condition
[@chapalain2025encoding], 0 to 0.39% in trained and untrained networks of another
architecture [@truong2026reassessing] (preprint), and 0.05 to 0.39% in networks tested on
everyday objects [@brandes2025cnns]. In trained networks the units are not needed for
numerosity readout. Cutting the output connections of those that stayed number-selective
through numerosity training left accuracy at 99.7%, and keeping only them dropped it to
25% [@mistry2023learning]. Decoders restricted to them failed to generalise numerosity
across object and scene changes, while the rest of a trained network's population
succeeded [@chapalain2025encoding]. Units selected for fit to a numerical-distance model
overlapped little with them [@truong2026reassessing]. On photorealistic images, decoding
in untrained networks tracked low-level image statistics, not numerosity abstracted from
other visual properties [@chapalain2025encoding], and unit selection in untrained
networks was unstable across random initialisations [@cai2026perceptual] (preprint).
[Marr:A] A group that includes a co-author of the untrained-network result, applying the
original uncorrected criterion, again found such units in 7.7% of an untrained network's
last convolutional layer and 5.7% of a trained one's. It replies that unit-level
selectivity in untrained networks is real, while reporting that it does not separate
trained from untrained networks, and argues that learning from natural images refines it
into robust population-level representations [@cho2026learning] (preprint). [Marr:A] No
reply from the number-neuron camp, whose recordings the network challenge targets, was
found in the sources read. Nieder, whose laboratory recorded many of the neurons above
and who is the senior author of the trained-network result, has two reviews that cite the
untrained-network reassessment [@chapalain2025encoding], and these are where such a reply
would be expected; his 2025 commentary cited above cites no network work
[@nieder2025neuronal]. The 2025 review cites the reassessment's preprint once, in passing
and in agreement: "untrained neural networks ... indeed respond to such simple image
statistics". It then places abstract, location-independent numerosity tuning later in the
visual hierarchy, in intraparietal and prefrontal cortex, and criticises current network
models of numerosity, the trained-network result among them, for failing to capture the
spatiotopic organisation and receptive-field independence of that tuning: their layers
"have spatial access to the entire stimulus layout", which overlooks the hierarchical
structure of the visual system. It does not discuss number-tuned units in untrained
networks or the unit-selection test, and does not defend network number units
[@nieder2025numerosity]; it appeared before the published version of the reassessment,
Truong and colleagues' re-test and the reply [@truong2026reassessing; @cho2026learning].
[Marr:A/I] The 2026 review cites the untrained-network result and the reassessment, but
was read here only as abstract and reference list, so whether it replies is not
established [@nieder2026making]. Its abstract separates numerical content, to which
humans and many animals show an innate sensitivity, from the format that represents it,
an innate nonsymbolic estimation system or culturally developed symbolic formats such as
numerals and number words [@nieder2026making]; this separates what is computed from how
it is represented. [Marr:C/A] The review whose text was read therefore agrees with the
reassessment's untrained-network result rather than answering it, treating
untrained-network responses as low-level image statistics [@nieder2025numerosity], and
the case for an innate number sense in the 2025 commentary rests on recordings from
numerically naive animals, not on networks [@nieder2025neuronal]. [Marr:A/I] The
re-tests cut both ways. They weaken, without removing, the network challenge to an inborn code. The
linking inference from network units to animal neurons needs the units to share the
properties on which the animal inference rests, and in the larger-sample re-tests
untrained networks' units are rare and lack abstraction from other visual properties.
They strengthen the chapter's conclusion, which follows the gap research on object files,
that tuning alone does not diagnose a symbolic code: in trained networks numerosity is
read from a population from which the tuned units can be removed, and tuning establishes
abstraction and a variable, not discrete values or role structure. [Marr:A/I]

From inside the camp, Gallistel objects that tuned firing-rate codes do not explain how a
number is written to memory and carried forward; he sketches a fixed-point code whose
implementation he finds easier to imagine at the cell-intrinsic molecular level than at
the circuit level [@gallistel2018finding; @gallistel2009memory] (Chapter 08).
Labelled-line neurons describe a number held; an addressable store describes a number
preserved and retrieved. [Marr:I]

**Rule neurons.** Monkeys switched between "match" and "non-match" rules cued
independently of the pictures, generalised to new pictures, and the most common
prefrontal activity encoded the active rule [@wallis2001single]. Monkeys switching between
"greater than" and "less than" generalised to new set sizes, and the numerical rule was
the most prevalent selectivity in prefrontal cortex, 90 of 484 neurons (about 19%), with
purely sensory and memory activity almost absent [@bongard2010basic]. Two carrion crows
switched between a "match" rule (peck the test picture identical to the sample) and a
"nonmatch" rule (peck the one that differs), each cued by a visual or an auditory signal,
and transferred to trial-unique pictures; 68 of 336 nidopallium caudolaterale neurons
(20%) encoded the active rule in the delay before the choice, abstracting over the sample
picture and the modality of the rule cue [@veit2013abstract]. [Marr:A/I] The linking
inference is that a state that selects the operation and is invariant to the operands
implements the separation of an operation from its arguments, a minimal form of
operations over variables. The crow rule state codes which relation the bird is to act
on, not whether two stimuli stand in it: the authors note that it must be combined with
working memory for the sample to solve the task, and they report no neuron signalling
whether a test picture matched [@veit2013abstract]. None of these studies shows the rule
reused outside its trained task family.

**Open problem.** No recording shows a population that binds a numerosity to an arbitrary
role ("the number of items in category Y") and carries the binding into a new task, the
role–filler test that would connect the neural evidence to Table 1.

## 5. Abstract relations and rules

**Thesis.** First-order relations (same and different within a display) are learned, and
sometimes acquired spontaneously, from bees to apes. Relations between relations are
robust only in apes, corvids, parrots and trained baboons. Non-relational alternatives
remain live for first-order tasks, and the strongest evidence against a categorical
discontinuity is spontaneous two-item relational matching in birds. [Marr:A]

### 5.1 First-order relations

Honeybees learned delayed matching- and non-matching-to-sample and transferred the rule to
novel stimuli and from odour to colour [@giurfa2001concepts], and learned a spatial and a
"difference" relation at once, transferring to the best conjunctive match
[@avarguesweber2012simultaneous; @avarguesweber2013conceptual; @giurfa2021learning].
Newly hatched ducklings briefly exposed to a same or different pair later followed novel
pairs instantiating the imprinted relation without reinforcement
[@martinho2016ducklings]; chicks generalise abstract patterns to new elements
[@versace2017spontaneous]; a Grey parrot learned labels for "same" and "different"
[@pepperberg1987acquisition]. [Marr:A]

**Challenges and responses.** Bees can turn an above/below task into a simple
discrimination by scanning only the bottom of the pattern, and many failed it
[@guiraud2018highspeed]; a mushroom-body model learns sameness and difference without
top-down control [@cope2018abstract]. Giurfa holds that such strategies cannot explain
the same/different results [@giurfa2021learning]. Model sufficiency is not evidence of
use, and the model locates a dedicated comparison mechanism in identified circuitry,
compatible with a relational primitive in a small brain [Marr:I]; whether it supports
cross-modal transfer is unshown. Hupé argues that a more robust analysis undermines the
duckling result [@hupe2017comment], Langbein and Puppe that it holds only for some stimulus
sets, those most relevant to survival [@langbein2017comment]; Martinho and Kacelnik defend
their analysis [@martinho2017response]. No independent replication was found. [Marr:A]

The most general alternative is perceptual variability. Pigeon and baboon responding to
multi-icon arrays tracks display entropy [@young1997entropy; @fagot2001discriminating],
and Wasserman and Young conclude that same/different discrimination rests on the
variability of the collection and does not require language [@wasserman2010same].
Transfer also depends on exemplar number: from chance after eight training items to full
transfer after 128 in rhesus monkeys, and from 51% to 85% as pigeons' set grew from eight
to 1,024, which Katz and Wright read as quantitative species differences
[@katz2002mechanisms; @katz2006same]. The routes can be separated: children solve
two-item matching later than array matching and justify it with "same" and "different"
[@hochmann2017children]. Where entropy is least informative, in two-item displays, the
decisive evidence comes from birds. [Marr:A]

### 5.2 Relations between relations

In relational matching-to-sample (choose BB for AA, EF for CD) the animal judges a relation
between relations. The language-trained chimpanzee Sarah solved analogies
[@gillan1981reasoning]; Premack concluded that language training enhanced abstract
judgments but not spatial inference and could not instil an abstract code
[@premack1983codes].
Chimpanzees with token training but no language matched relations between relations
without differential reinforcement [@thompson1997languagenaive]. Thompson and Oden called
monkeys "paleological" and held that apes make analogical knowledge explicit only after
receiving a symbol system [@thompson2000categorical]. But 6 of 29 symbol-naive baboons
learned two-item relational matching and 5 transferred it [@fagot2011generalized]; hooded
crows trained only on identity matching spontaneously performed relational matching
[@smirnova2015crows], as did two orange-winged amazons [@obozova2015analogical;
@smirnova2021crows]. [Marr:A] In a spatial mapping task chimpanzees, bonobos and
three-year-olds all used relational similarity, children more so, and only children were
drawn to competing object matches, so the human–ape gap is not explained by apes'
attention to objects [@christie2016sensitivity]. [Marr:A] Kroupin and Carey reversed
four-year-olds' relational-matching failure with eight trials of non-relational training
that changed inductive biases [@kroupin2022find], so some animal failures may reflect
inductive bias rather than incapacity, a possibility untested in animals. [Marr:A]

### 5.3 Rules over sequences and space

Rats discriminated XYX from XXY and YXX sequences and transferred to novel stimuli
[@murphy2008rule]. Corballis argued that they may have attended only to the first and last
items [@corballis2009rats]; Mondragón and colleagues replied that this concerns which rule
was learned, not whether one was [@mondragon2009rats]. Endress, Nespor and Mehler, and ten
Cate and Okanoya for animal artificial grammars, assign repetitions and edges to
perceptual and memory primitives distinct from algebraic rules [@endress2009perceptual;
@tencate2012revisiting], a dispute inside the camp (Chapter 06). The tamarin
rule-learning study [@hauser2002rule] is retracted and cited only to flag this. [Marr:A]

In a natural domain, Clark's nutcrackers trained to search halfway between two landmarks
searched at the new halfway point when the separation changed [@kamil1997seedstoring;
@kamil2000geometric], which suggests a function of a variable applied to untrained
values. Biegler, McGregor and Healy criticised the inference [@biegler1999how]. As Kamil
and Jones summarise the critique, a bird that stored a vector for each training
separation and averaged the vectors of the two nearest at a novel one would search at the
halfway point without any general halfway rule. In their reply Kamil and Jones state that
the novel separations lay "within the range of distances used during training", and that
at least two features of their data argue against the averaging model [@kamil1999how].
The critique's own text and the two features were not read, so the exchange is reported
through the reply. The 1997 transfer is therefore interpolation, which the averaging
model also produces. The later abstracts report transfer to new separations without
saying whether they lay outside the trained range [@kamil2000geometric;
@jones2002comparative], so extrapolation was not shown in the sources checked. [Marr:A]
Pigeons and jackdaws learned the task with "quantitative rather than qualitative"
differences [@jones2002comparative], so whatever computation supports it belongs to a
spatial calculator shared by caching and non-caching birds, not to a domain-general one
(Chapter 03). [Marr:C/A]

**Open problem.** The rule neurons of section 4 encode which rule is in force. A search of
PubMed, Consensus and the web (December 2026) located no recording, in birds or insects,
of single neurons signalling whether two stimuli are the same or different, and none
testing a relational code that abstracts over number, colour and shape at once. The
nearest results do not fill the gap: crow nidopallium neurons in a change-localisation
task carried load-dependent colour information, with no change signal at test reported
[@hahn2021working]; zebra finch auditory forebrain units responded differently to ABAB
and AABB syllable sequences, which the authors attribute to local differences through
stimulus-specific adaptation rather than to the global structure [@cazala2019neuronal];
and the insect mushroom-body account of sameness learning remains a model
[@cope2018abstract]. [Marr:I] Not locating such a recording is a fact about the
literature, not evidence that birds or insects lack a neural sameness code.

## 6. Logical inference: transitivity, exclusion and the disjunctive syllogism

**Thesis.** Transitive inference is widespread and, in monkeys, rests on implied list order
rather than associative value, the clearest defeat of a specified associative target.
Exclusion is widespread too. The disjunctive syllogism, which needs two exclusive
possibilities and the elimination of one, is contested, because primates largely fail the
converse inference. [Marr:A]

### 6.1 Transitive inference

After training on adjacent pairs (A>B, B>C, C>D, D>E), squirrel monkeys and pigeons chose B
over D on the novel test [@mcgonigle1977monkeys; @vonfersen1991transitive], a result since
reported in many vertebrates [@vasconcelos2008transitive] and in *Polistes* wasps
[@tibbetts2019transitive]. Pinyon jays inferred their own dominance relative to a stranger
they had watched with known birds, the first controlled demonstration of social transitive
inference [@pazymino2004pinyon], and cichlid fish that only watched rivals' fights inferred
the implied hierarchy; because the fish seemed to use spatial and featural
representations, Grosenick and colleagues conclude that animals probably use "multiple
domain-specific representations" [@grosenick2007fish]. [Marr:C/A]

**Target and refutation.** Value-transfer accounts hold that end-anchored training gives
B more reinforcement value than D, so choice falls out of item values; von Fersen and
colleagues proposed this for their own pigeons, and Vasconcelos's review judges
reinforcement models better placed [@vonfersen1991transitive; @wynne1995reinforcement;
@vasconcelos2008transitive]. In rhesus monkeys, however, measured item values did not
predict choices, and monkeys linked two separately learned seven-item lists into one
fourteen-item list after a single linking pair, which no item value can produce
[@gazes2012cognitive]. With reward set against list order, monkeys still learned
order-based choices [@jensen2019reward], and a list-position model passes critical pairs
that reward-prediction-error learners fail, as monkeys do [@jensen2015implicit]. Birds and
fish infer rank with no reinforced premises [@pazymino2004pinyon; @grosenick2007fish].
Gazes and colleagues concede that very large value manipulations control some pairings
[@gazes2012cognitive]. [Marr:A] Hippocampal-system lesions in rats spared premise learning
but impaired the B-versus-D judgment, implicating relational memory [@dusek1997hippocampus].
[Marr:A/I] The linking inference is that a structure needed for the novel comparison but
not for the premises holds the relations between premises; the lesion locates that step
without identifying its format.

**Domain.** Highly social pinyon jays learned an arbitrary transitive series faster than
scrub-jays [@bond2003social]; gregarious ring-tailed lemurs beat mongoose lemurs with
randomly ordered premises, but after serial-order correction training both performed
equally, so MacLean and colleagues place the difference in a predisposition to order items
linearly, not in the ability to infer [@maclean2008social]. The wasp authors only
hypothesise a link to social hierarchy: no non-hierarchical species was tested and their
predicted species difference was not found [@tibbetts2019transitive]. [Marr:C/A] The data fit
a specialisation tied to a domain of origin, but the lemur result shows that it concerns
how readily items are ordered, not whether an ordered representation is available.
Relational-complexity theory sharpens the question. It measures capacity by the number of
arguments bound in parallel, with a soft adult limit of one quaternary relation
[@halford1998processing; @halford2005variables], and in children transitivity items formed
a ternary complexity class processed at a median age of five [@andrews2002cognitive].
[Marr:C/A] If animals integrate premises into a three-term relation they should show
ternary-binding costs; if they assign list positions, inference reduces to a binary
comparison. The theory's authors assert that the metric separates "higher species"
[@halford1998processing], but no animal study applying it with its controls was found.

### 6.2 Exclusion

Inference by exclusion selects an option because its alternative has been ruled out. Great
apes of four species chose the baited cup when only the empty cup was shown or
silently shaken, with noise attraction and cue learning ruled out [@call2004inferences]. In
the Premack procedure only one of four chimpanzees chose the container still holding food
[@premack1994levels]; in Call's version apes inferred which food remained, but not when an
arbitrary chip stood for the removed item [@call2006inferences]; three-cup tasks argue
against an "avoid the empty cup" rule [@call2022avoid]. Ravens (more than keas) and Grey
parrots choose by exclusion [@schloegl2009see; @pepperberg2013reasoning]. Dogs did so only
when social and movement cues were absent [@erdohegyi2007doglogic], and in a computerised
test half of the dogs and almost all humans, but no pigeons, inferred class membership by
excluding a known negative [@aust2008inferential]. [Marr:A]

### 6.3 The disjunctive syllogism

The two-cup task can be solved by avoiding the empty cup without the syllogism (A or B;
not A; therefore B). Mody and Carey's four-cup task separates them: three- to
five-year-olds passed and 2.5-year-olds did not, so animals' two-cup successes may be
non-deductive [@mody2016emergence]. Leahy and Carey reconcile infants' success with
possibilities and preschoolers' difficulty by separating modal representations, which mark
possibility symbolically, from minimal representations that encode no modal status and
need not have logical structure [@leahy2020acquisition]. [Marr:C/A] A Grey parrot,
Griffin, passed three- and four-cup tasks with an adjacency strategy excluded
[@pepperberg2019logical]. Ferrigno and
colleagues read olive baboons' choices as the full syllogism without language
[@ferrigno2021reasoning], but the baboons made "not A, so B" and not the converse "A, so
not B", the pattern of 2.5- to 4-year-olds and of an inclusive "or"
[@gautam2021monkeys; @gautam2021young]. In a registered report 16 chimpanzees were above
chance with two cups but not three, and chose correctly more in four-cup test than control
trials, results
the authors judge "most consistent with non-deductive accounts"
[@engelmann2023chimpanzees]. Twenty-four apes of four species adjusted their four-cup
choices adaptively as a group but did better on "not A, so B" than on "A, so not B"; in a
second experiment standard performance broke down once reversed control trials were
added, so any logic was not applied flexibly [@jones2025contrasting]. [Marr:A] Against
this, chimpanzees given a post-decision wager accepted a smaller certain reward more often
after occluded than visible baiting [@jones2024chimpanzees] and prepared for two
alternative possibilities [@engelmann2021chimpanzees]. [Marr:A]

**Assessment.** Success on "not A, so B" without the converse is what an inclusive-or or a
mere "B is possible" representation predicts. Primates largely fail the converse; the
parrot exception is one individual. Both sides are representationalist: they dispute whether
connectives are core primitives, as infant work has suggested [@cesanaarlotti2018precursors]
(Chapter 05), or are built late, perhaps with the help of language [@mody2016emergence;
@leahy2020acquisition]. Quilty-Dunn, Porot and Mandelbaum count logical operators among the
language-of-thought properties of complex animal reasoning [@quiltydunn2023best]; exclusion
is consistent with that claim but, as the two-cup analysis shows, need not involve
disjunction, and the evidence does not yet support exclusive disjunction in primates.
[Marr:C/A]

**Table 2.** Key inference paradigms.

| Paradigm | Species | Decisive manipulation | Result | Shows | Marr | Status |
|----------|---------|-----------------------|--------|-------|------|--------|
| List linking [@gazes2012cognitive] | Rhesus | One pair links two lists | 14-item order | Operation on ordered structure | A | Replicated in kind [@jensen2019reward] |
| Social transitive inference [@pazymino2004pinyon; @grosenick2007fish] | Jays; cichlids | Observation only | Rank inferred | Inference without reinforced premises | C/A | Single studies |
| Hippocampal disconnection [@dusek1997hippocampus] | Rats | Disconnection, then premise training | Premises learned; inference absent | Relational memory substrate | I | Single study |
| Two-cup exclusion [@call2004inferences] | Great apes | Empty cup shown or shaken | Baited cup chosen | Exclusion with causal content | A | Replicated [@call2006inferences] |
| Four-cup converse [@gautam2021monkeys] | Baboons | "A, so not B" | Fails | Inclusive "or" | C/A | Contested [@ferrigno2021reasoning] |
| Reversed controls [@jones2025contrasting] | Apes (Exp. 2: 9 who passed Exp. 1, 9 naive chimpanzees) | Correct choice reversed | Breakdown | Logic not flexible | A | Single study |
| Three- and four-cup [@pepperberg2019logical] | Grey parrot (n = 1) | Adjacency controlled | Passes | Syllogism-consistent choices | C/A | Single subject |

**Open problem.** Corvids, other parrots and monkeys have not been tested on four-cup tasks
with converse and reversed control trials, and no neural recordings of exclusion exist.

## 7. Causal and counterfactual inference

**Thesis.** Animal causal competence is general within a trained or ecological domain and
restricted across task formats; the strongest surviving claim is within-domain sub-goal
structure in New Caledonian crows. Animals represent foregone outcomes, but none has been
shown to perform counterfactual inference over a structured model. [Marr:A]

**Seeing and doing.** Rats that learned a light as common cause of a tone and food
nose-poked much less during a tone produced by their own lever press than during an
observed tone, with no such difference for a direct-cause cue, as if the intervention cut
the tone from its cause [@blaisdell2006causal]; the discounting was specific to the rat's
own actions and appeared on the first test trial [@leising2008special], and rats
distinguished absent outcomes from lack of evidence, though a renewal explanation is
discussed [@waldmann2012rats]. A replication found reciprocal lever pressing and food-well
approach, and reduced approach after lever-produced cues in the control conditions too,
where the causal account predicts none, and attributed the effect to response competition
[@dwyer2009causal]; the negative relation between pressing and approach held across
conditions, not within them, so the competition account is not itself decisive. The original authors' inference model is out of this
review's scope; the representational claim stays contested until response competition is
designed out. [Marr:A]

**Trap problems and tools.** On a trap tube one of four capuchins succeeded, by a distance
rule [@visalberghi1994lack], and two of five chimpanzees with that rule excluded
[@limongelli1995comprehension]. All eight chimpanzees solved a tool-free trap problem but
only one transferred [@seed2009chimpanzees]; apes did not transfer between trap-tube and
trap-platform tasks [@martinordas2008tubes]; six of the seven rooks that solved a two-trap
tube failed two further transfers [@seed2006investigating], non-tool-using rooks passed
none [@tebbich2007nontoolusing], and New Caledonian crows solved some trap variants but
not others [@taylor2009new]. [Marr:A] Within the tool domain crows do
more. Six of seven first tried to extract a long tool with a short one, four obtaining
meat on the first trial [@taylor2007spontaneous]; crows with experience of each stage
linked them into a novel three-stage sequence on the first trial, which the authors read
as transfer of an abstract causal rule [@taylor2010complex]; and crows solved out-of-sight
metatool problems while avoiding non-functional tools [@gruber2019new]. Sequential tool use
can rest on several mechanisms [@wimpenny2009cognitive], and hook bending, once taken as
innovation [@weir2002shaping], is in the species' repertoire, though its challengers do
not rule out causal understanding [@rutz2016tool]. [Marr:A] On the representational
reading a tool is a variable that can take another tool as target, a hierarchy of means
and ends; what fails is transfer to perceptually different but structurally equivalent
apparatus.

**Weakened claims.** Rooks and crows raised water levels with stones, with some
discriminations learned [@bird2009rooks; @jelbert2014using], but a modified study found no
inference about hidden mechanisms [@logan2014modifications], re-analysis attributes the
results to object preferences plus trial and error [@ghirlanda2017aesops], and a
meta-analysis found no transfer [@hennefield2018metaanalytic]. Crows' caution after a
stick moved with no human seen at the hide [@taylor2012new] was not reproduced by a small,
low-powered replication [@oneill2021new]. Povinelli concluded that chimpanzees reason about
observable tool features, not unobservable causes [@povinelli2000folk]; behaviour analysts
contested this [@machado2003you]; and Povinelli and Henley hold that first-order perceptual
relations suffice for chimpanzee successes [@povinelli2020more]. Penn and Povinelli found
that the evidence fits neither the associationist nor the inferential account
[@penn2007causal]. [Marr:A]

**Counterfactual outcomes.** A foregone-outcome representation encodes the value of an
unchosen option as one more outcome variable; counterfactual inference supposes a
contrary antecedent, holds a structured model fixed, propagates the change and keeps the
factual world represented. Monkeys' choices tracked fictive outcomes, and half of 68
dorsal anterior cingulate neurons reflected fictive reward size [@hayden2009fictive];
prefrontal and orbitofrontal neurons encoded actual and hypothetical outcomes
[@abe2011distributed]. Rats distinguished regret over their own missed choice from
disappointment, looking back to the lost option while orbitofrontal cortex and ventral
striatum represented it [@steiner2014behavioral; @steiner2012road]; mice showed
regret-like responses [@sweis2018mice]; and rats' choices are controlled by learned
mappings to the absence of specific outcomes [@laurent2015factual;
@laurent2016extinction]. [Marr:A/I] The linking inference is that neurons covarying with
a displayed but unobtained reward implement an outcome variable for the unchosen action.
None of this requires a supposed world. Alternative-possibility studies are contested: no
ape covered both exits of an inverted-Y tube on the first trial whereas most four-year-olds
did [@redshaw2016children; @suddendorf2017preparatory], a preregistered study found
chimpanzees protecting both food pieces more when a competitor could target either
[@engelmann2023chimpanzeesa], and leaner
explanations have been argued [@redshaw2024can]. Hoerl and McCormack hold that animals
lack a system representing events as located in time [@hoerl2019thinking]. [Marr:A]

**Open problem.** No animal study requires a counterfactual value to be computed from a
learned causal structure rather than displayed.

## 8. Role-structured social knowledge: binding within a domain

**Thesis.** Baboons, chimpanzees and ravens bind known individuals to relational roles and
detect violations that depend on which filler occupies which role: role–filler
independence in an untrained domain. Note 04's statement that cross-domain role binding is
missing is true but invites the false reading that animal role binding is absent; following
the gap research on animal symbol tests, this chapter separates within-domain binding,
which is documented, from cross-domain reuse, which is not. [Marr:A]

**Evidence.** Baboons responded more strongly to causally inconsistent call sequences, in
which a lower-ranking female apparently grunted and a higher-ranking one answered with
fear barks, than to controls made consistent by adding a third, dominant female's grunts
[@cheney1995responses]. They responded more to simulated rank reversals between than
within families, classifying others by rank and kinship at once [@bergman2003hierarchical].
Male baboons ranking above two contestants responded more to contests between disparately
than adjacently ranked rivals, while lower-ranking males did not discriminate
[@kitchen2005male]. Chimpanzees looked longer at scream sequences violating dominance
relations although these were acoustically less salient [@slocombe2010chimpanzees], and
ravens responded differently to rank-violating playbacks in their own and a neighbouring
group [@massen2014ravens]. [Marr:A] In these designs the same individuals' calls are heard
with roles swapped, and the response depends on the filler–role binding relative to a
stored order, or on the fillers' structural positions, not on acoustics: role-swap tests
of the kind Table 1 requires.

Seyfarth, Cheney and colleagues describe this knowledge as built from discrete-valued
traits combined into a representation that is "hierarchically structured, open-ended,
rule-governed, and independent of sensory modality", and propose it as a precursor of
language [@seyfarth2005primate; @cheney2007baboon; @seyfarth2014evolution;
@seyfarth2017precursors]; vocal production is constrained, while listeners extract
information that is "referential, discretely coded, hierarchically structured,
rule-governed, and propositional" [@cheney2005constraints]. Humans and great apes, but
not six-month-olds, track agent–patient relations with similar gaze, and apes, children
and adults all prefer animate agents [@wilson2022evolutionary; @wilson2024humans;
@brocard2024universal], and Gallistel argues
that vertebrate action representation has predicate–argument form
[@gallistel2011prelinguistic]. [Marr:C/A]

**Challenges and responses.** The associative target is the equivalence class, a symmetric,
unordered set of stimuli treated as mutually substitutable [@schusterman1998functional].
The two-level baboon result needs an ordering among classes
and among individuals across classes, which such classes cannot encode; this is the gap
note's inference, as no published exchange was found. [Marr:A]
The serious challenge is internal: Camp questions whether the properties ascribed to
baboon thought establish a language-like medium and argues that formats neither imagistic
nor linguistic have been neglected [@camp2009language; @camp2007thinking]. The data establish
role-sensitive hierarchical structure, not a sentence-like format rather than a tree or
fixed-arity table (Chapter 13). [Marr:A]

**Bearing on domain restriction.** The richest animal role structure lies in its domain
of origin, and no study shows baboons applying the rank-and-kin schema to non-social
stimuli. But in trained animals role binding operates over arbitrary symbols: dolphins
distinguished "take the ball to the hoop" from "take the hoop to the ball" by word order
and understood novel sentences [@herman1984comprehension], some as long as five words
[@herman2010laboratory]. In the sea lions' language the order of two object signs
assigned the transported object and the goal, and reversals of the two on successive
trials were run, though no accuracy for them is reported in the sources read
[@schusterman1988artificial]; a sea lion, Rocky (named in Herman's 1989 reply and the 2002
chapter below, not in the 1992 abstract [@herman1989procrustean;
@schusterman2002cognitive]), learned sequential and hierarchical conditional relations
among signs [@gisiner1992sequence] (Chapter 06). [Marr:C]
Schusterman and Gisiner, who ran the sea-lion work, argued in 1988 and 1989 that the
dolphins' and sea lions' comprehension is most parsimoniously explained by connections
between signs and referents, classes of signs and conditional discriminations about the
relations between sequentially presented signs, and that analyses based on demonstrated
cognitive skills are preferable to language metaphors [@schusterman1988artificial;
@schusterman1989please]. In 1997, from a "bottom-up
perspective", they argued that complex associative learning, not language- or
meaning-related adaptations, could explain the sea lions' performance
[@schusterman1997pinnipeds]. The 1997 chapter is verified as a work, but its text was not
read here; its content is known from a 2021 chapter in an edited volume by three
researchers Schusterman mentored, one of them at Long Marine Laboratory, UC Santa Cruz
[@cook2021mind], and from Schusterman's 2002 chapter, also in an edited volume
[@schusterman2002cognitive]; the peer review of neither volume is established. The
2002 chapter credits "part of the performance" to learned *if ... then* rules and a more
general exclusion rule (given a novel sign, the sea lion went at once to the only novel
object), yet still calls the sea lion's grouping of signs into classes by their position
in the sequence evidence of syntactic comprehension, citing the 1992 study
[@gisiner1992sequence]; on four- to five-sign relational instructions (35 trials) her
accuracy was above chance but, read from the figure, below 50 per cent
[@schusterman2002cognitive]. [Marr:A] Herman replied to the 1988 and 1989 versions of the
argument [@herman1988language; @herman1989procrustean]. In 1989 he argued that
associative chains are limited in handling serial order with remote associations among
links, as among the words of a sentence; that sequential conditional associations may not
let an animal exceed the sequences explicitly taught; that the dolphin's results suggest
mental representations of "words" and word sequences; and that symmetry, which
Schusterman and Gisiner proposed as the major test of reference, is "an inadequate if not
an inappropriate test of reference" [@herman1989procrustean]. The same reply, read here
from its abstract only (the full text is closed), concedes that evidence for this level of
representation is "lacking or weak" for the sea lion, and that for the dolphin but
apparently not the sea lion signs were attached to concepts rather than entities
[@herman1989procrustean]. So the symbolic camp's defence covers the dolphin, not the sea
lion. No reply by Herman to the 1997 chapter was found; his 1999 paper answers a
different critic [@herman1999dolphin]. [Marr:A] Against the deflationary reading, a
dolphin extracted non-adjacent grammatical units from anomalous strings [@herman1993responses],
which bears on the remote-association point (a link drawn in the gap research, not in
Herman's 1989 abstract), and the sea lion showed hierarchical conditional relations
between subsets of signs [@gisiner1992sequence]. The 2021 chapter leaves the associative
question open: it summarises a general consensus that non-human animals have not shown
systematic use of grammar or syntax, although some respond to symbol order, and concludes
that the sea lions' appropriate responses to meaning carried by novel combinations of
sign order suggest that syntax-relevant abilities are widespread [@cook2021mind]. A 2020
review sharing an author with the 2021 chapter cites the 1997 chapter for the sea lions'
appropriate responses to novel gesture combinations and reads them as "something akin to
receptive syntax" [@bauer2020relevance]. No source read here tests an associative account against
the sea lion's responses to novel combinations. The binding is to a fixed-arity template,
no embedding was tested, and the dolphin paradigm, whose subjects have died, has no
post-2010 replication [@herman2010laboratory]. [Marr:A] So role binding is not confined
to social content across species, though the trained-animal case rests mainly on the
dolphins, and no individual is shown to carry a schema across domains: domain restriction
survives as a claim about individual organisation and spontaneous use, not about the
availability of role binding. [Marr:A]

**Open problem.** Can baboons or ravens learn an arbitrary two-level ordering faster when
it mirrors their rank-and-kin schema?

## 9. Geometric regularity: from a categorical marker to a graded difference

**Thesis.** The geometric regularity effect was offered as a signature of human
singularity. Following the gap research on animal symbol tests, which revises note 04's
report of absence in baboons, the categorical claim no longer holds: a robust human effect and a graded human advantage remain, but the
non-human evidence is mixed and the diagnostic used to classify it is strained. [Marr:A]

**The original contrast.** Humans of every population tested, including unschooled Himba
adults and kindergartners, detect intruders far more easily among regular quadrilaterals;
baboons showed no such effect after extensive training. A deep visual network captured
the baboon data and a symbolic model of Euclidean properties the human data
[@sablemeyer2021sensitivity]. Dehaene and colleagues build on it the hypothesis that
humans, unlike other primates, have multiple discrete, recursively compositional languages
of thought (LoTs) in mathematics, music and shape [@dehaene2022symbols]; their Logo-like
geometric language predicts shape difficulty from minimum description length (the length
of the shortest program in the language that draws the shape), with additive costs for
composed shapes
[@sablemeyer2022language] (representational result only). Congenitally blind adults show
the effect in touch, and the symbolic model predicts their performance better than a
visual network [@adriano2025sensitivity]. [Marr:A]

**Crows.** Two carrion crows were above chance on their first quadrilateral trials, with
detection rising with regularity; rewards followed every correct response and the authors
fitted no model. They conclude that the result challenges "the idea that intuitive shape
geometry is uniquely human", noting that a larger deviant (75% of vertex distance against
33% for baboons) complicates comparison [@schmidbauer2025crows], and link it to crows'
rudimentary grasp of nested structures [@liao2022recursive], which Rey and Fagot argue
associative learning can explain [@rey2023associative] (Chapter 06). A re-analysis of the
shared data by Sablé-Meyer and Dehaene, authors of the baboon study (preprint, not
peer-reviewed), found the network always a significant predictor and the geometric model
never, geometry explaining almost nothing beyond the network and neither crow correlating
with human behaviour [@sablemeyer2025response]; no reply by the crow authors was found. On
two birds, easier stimuli and the only model fit, symbolic geometry in crows is not
established. [Marr:A]

**Primates.** Baboons in a delayed match-to-sample task showed "a small contribution of
the LoT representations", weaker than in humans, on slow trials, and only humans used
self-pacing to look longer at complex shapes [@sablemeyer2026comparing]. In a
match-to-sample task, rhesus macaques and olive baboons showed reliable symbolic feature
weights, comparable to preschoolers in the intruder version;
rotated choices roughly tripled monkeys' weights, which correlated with a
rotation-invariant model of high-level visual cortex, and the authors conclude that "what
appears to be symbolic representation may largely emerge from rotation-invariant
encoding" [@li2026continuity]. Baboons trained to categorise perpendicularity and
parallelism did not acquire the regularity effect (preprint, not peer-reviewed)
[@dighierobrecht2026testing]: they learned the features but did not compose them, the most
direct, if single, evidence that the human effect is structural rather than featural. Networks trained on very large image sets now predict human
quadrilateral performance better than the symbolic model on two tasks, though not on
geometric drawings [@pajot2026neural]. [Marr:A]

**Assessment.** If networks can fit human data better than the symbolic model and
"symbolic" weights track rotation invariance, model comparison cannot separate symbolic
from perceptual codes in any species. Diagnostics that do not reduce to model comparison
remain: amodal expression (the tactile result), additive description-length costs for
composition, and transfer of structural primitives across modalities. The
many-languages-of-thought claim about the *format* of human representation survives on
these; its *uniqueness* component should be restated as a difference in degree,
spontaneity and use of time (Chapters 07 and 13). [Marr:A]

**Open problem.** With the full eleven-shape set and 33% deviant, does a symbolic model
explain crow or monkey performance beyond a rotation-invariant visual model?

## 10. Domain restriction versus cross-domain integration

**Thesis.** Animal symbol-like computation is general within a core domain and restricted
across domains, tasks and formats. Penn, Holyoak and Povinelli's hypothesis is unrefuted
where it predicts an absence (cross-domain reuse of role-governed structure has not been
shown, though the restriction is inferred across studies, not measured within subjects)
and eroded where it denies animals relational representation (first-order and some
higher-order relations, and within-domain role binding, are not uniquely human).
[Marr:C/A]

**The hypothesis.** Penn and colleagues argue that animals approximate only the lower rungs
of a physical symbol system: they represent perceptually grounded first-order relations
but not higher-order, role-governed relations systematically recombinable across domains,
a gap that pervades relational, causal, social, spatial and numerical cognition and is
deeper than language explains [@penn2008darwinsa]. [Marr:A] As mechanism they point to
symbolic-connectionist models of the LISA/DORA family, which implement role–filler binding
by temporal synchrony and discover relational predicates [@hummel1997distributed;
@hummel2003symbolic; @doumas2008theory] (Chapter 08). [Marr:A/I] Premack's survey of
teaching, memory, causal reasoning, planning, deception, transitive inference, theory of
mind and language finds small similarities and large dissimilarities [@premack2007human].
[Marr:C] Commentators objected that the hypothesis redescribes the
gap [@bermudez2008reinterpretation], that relational language makes the human capacity
operational [@gentner2008relational; see also @gentner2010bootstrapping], that it neglects parrot
data [@pepperberg2008difficulties], and that infants share many cited limits
[@hallinan2008ontogeny]; the authors replied that it is a representational-level
specification [@penn2008darwinsb]. [Marr:C]

**What the evidence shows.** Relational matching in baboons, crows and parrots
[@fagot2011generalized; @smirnova2015crows; @obozova2015analogical], relational similarity
in chimpanzees and bonobos [@christie2016sensitivity] and social role binding (section 8)
erode the claim that higher-order relational structure is absent; graded geometric
sensitivity in monkeys (section 9) weakly erodes a separate categorical claim about
geometric languages of thought, since rotation invariance may explain it. No study shows
fillers bound to roles in a structure reused across domains by the same route, and the
predisposition to order items for transitive inference tracks social ecology
[@bond2003social; @maclean2008social]. Any discontinuity therefore lies in cross-domain
reuse and spontaneous deployment, not in relational representation. Table 3 sorts the
evidence by the sense of restriction. [Marr:A]

**Table 3.** Evidence for and against domain restriction.

| Line | Sense | Evidence | Strength |
|------|-------|----------|----------|
| Task-bound signs | Task | No sign reversal in bees [@howard2019symbolic]; ape relational matching after token training [@thompson1997languagenaive; @thompson2000categorical] | Moderate (one bee study, contested; symbol-naive baboons and crows match relations [@fagot2011generalized; @smirnova2015crows]) |
| Restricted causal transfer | Task | Trap solutions do not transfer [@seed2006investigating; @seed2009chimpanzees; @martinordas2008tubes] | Strong |
| Social specialisation of inference | Domain | Social species better at transitive inference [@bond2003social; @maclean2008social] | Moderate |
| Inference overridden by biases | Task, domain | Dogs' exclusion masked by social cues [@erdohegyi2007doglogic]; no inference from arbitrary markers [@call2006inferences]; inflexible ape logic [@jones2025contrasting] | Moderate |
| Format restriction | Format | Magnitudes violate the Generality Constraint [@beck2012generality]; numeracy amplifies number bias [@ferrigno2017universal] | Moderate |
| No cross-domain compression | Format, domain | Symmetric space–time interference in two monkeys [@merritt2010monkeys]; weak baboon geometry [@sablemeyer2026comparing] | Moderate |
| Stimulus-category restriction | Domain | Duckling relations only for some stimuli [@langbein2017comment] | Weak |
| Counter: within-domain generality | — | Supramodal number and rule neurons [@nieder2012supramodal; @ditz2020formatdependent; @veit2013abstract]; cross-modal rule transfer in bees [@giurfa2001concepts] | Strong |
| Counter: role binding over arbitrary content | — | Dolphins and a sea lion [@herman1984comprehension; @gisiner1992sequence]; associative reading by the sea-lion researchers [@schusterman1988artificial; @schusterman1989please; @schusterman1997pinnipeds] (1997 text not read); Herman's reply (abstract read) defends the dolphin and grants the sea-lion evidence is "lacking or weak" [@herman1989procrustean] | Moderate (mainly the dolphins; no post-2010 replication) |
| Counter: quantitative differences | — | Exemplar-dependent transfer [@katz2002mechanisms; @katz2006same]; graded geometry [@li2026continuity] | Moderate |

Shettleworth's mosaic of modular and domain-general processes attempts a reconciliation
[@shettleworth2012modularity], and Rozin's earlier proposal that intelligence evolves by
making dedicated competences accessible to other systems [@rozin1976evolution] states the
idea as an evolutionary hypothesis. [Marr:C] The strongest restriction is the
task-boundness of causal knowledge, replicated across primates and corvids; task-bound
signs rest on one contested insect study and on a token-training effect that symbol-naive
baboons and crows partly undercut; the weakest is by stimulus category. [Marr:C/A]
Magnitude systems do interact: number and duration may share an accumulator
[@meck1983mode] and are combined arithmetically, for example in a foraging patch's expected
income [@gallistel2000nonverbal], and number maps
onto space (section 3.5). These are arithmetic combinations and mappings of magnitudes.
No line shows an individual composing the outputs of different core systems into one
structured representation in which they fill distinct roles, the pattern Chapter 07
attributes to a combinatorial medium that non-humans lack. [Marr:A]

**Table 4.** Claim-by-claim assessment.

| Claim | Shows | Does not show | Marr |
|-------|-------|---------------|------|
| Number is abstract and arithmetic | A discrete variable; operations on untrained values | Discrete values; a successor function | A |
| Object-tracking limits | Discrete indexes near three or four in birds and fish | A primate signature independent of one laboratory | A |
| Trained numerals | Tokens as operands; one parrot's ordinal-to-cardinal inference | Bidirectional reference in insects; induction of integers | A |
| Number neurons | Abstraction over modality and format; spontaneity (present before numerosity training, sharpened by it in prefrontal cortex); convergence | Role binding; storage; discrete values; a symbolic code from tuning alone (tuned units are dispensable for readout in trained networks) | I (A by linking inference) |
| Rule neurons | Operation held apart from operands | Reuse outside the trained task family | A/I |
| Same/different | Relational concepts with transfer | Immunity to perceptual-variability strategies; a neural sameness code in birds or insects (none located) | A |
| Relational matching | Relations between relations in apes, corvids, parrots, trained baboons | Spontaneous use in monkeys; cross-domain reuse | A |
| Transitive inference | Ordered-list representation defeating value transfer in monkeys; rank inference from observation in birds and fish | Within-individual cross-format transfer; immunity to very large value manipulations | A |
| Exclusion and disjunction | Exclusion with causal content | Exclusive "or" with its converse in primates | C/A |
| Causal and counterfactual | Crow sub-goal structure; foregone-outcome coding | Cross-apparatus transfer; structured counterfactuals | A |
| Social role structure | Role–filler independence in a natural domain | Sentence-like format; cross-domain reuse | A |
| Geometric regularity | Graded, time-dependent contribution in monkeys | A categorical human marker; crow geometry | A |

**Open problem.** No study tests the same individuals on relational matching, transitive
inference and the disjunctive syllogism, or on a social and a formally identical
arbitrary-stimulus version of one inference; domain restriction is inferred across
studies, not measured within subjects.

## Summary

- Number is an abstract variable that generalises across modality, format and low-level
  features and enters ordering and approximate arithmetic on untrained values; in the
  dominant magnitude system it is discrete in its variables, not its values. [Marr:A]
- A small-set index system with a ratio-independent limit near three or four is supported
  in birds and fish but is task-dependent, and in primates rests mainly on one laboratory;
  no animal induces a successor function, and bidirectional reference fails in the one
  insect test. [Marr:A]
- Number and rule neurons in primate cortex and in convergently evolved bird pallium are
  the strongest implementational evidence for invariant, variable-like states; by linking
  inference they implement a category variable with analog precision and an operation
  held apart from its operands, leaving storage and role binding unexplained. Re-tests of
  number-tuned units in networks, some of them preprints, find them rare in larger image
  samples, dispensable for numerosity readout in trained networks and, in untrained
  networks, tied to low-level image statistics, while a reply holds that untrained-network
  selectivity is real. No reply from the number-neuron camp was found: Nieder's 2025
  review cites the untrained-network reassessment in passing and in agreement without
  replying, and his 2026 review was read only as abstract and reference list. The
  re-tests weaken, without removing, the untrained-network challenge to an inborn code
  and support the conclusion that tuning alone does not diagnose a symbolic code.
  [Marr:A/I]
- Transitive inference in monkeys rests on an ordered-list representation that defeats
  value transfer as a general account, though very large value manipulations control some
  pairings; exclusion is widespread, but exclusive disjunction is contested because
  primates largely fail the converse inference. [Marr:A]
- First-order same/different is widespread but often tracks display variability;
  relations between relations in apes, corvids, parrots and trained baboons, and
  role–filler binding in primate and raven social cognition, erode a categorical version
  of the relational reinterpretation hypothesis. [Marr:A]
- New Caledonian crows represent sub-goal structure within the tool domain, but
  cross-domain reuse of role-governed structure, cross-apparatus transfer of causal
  knowledge and structured counterfactual inference are undemonstrated. On present,
  between-study evidence, animal symbol-like computation is general within a domain and
  restricted across domains. [Marr:C/A]
- The geometric regularity effect survives as a robust, amodal human effect and a graded
  human advantage, not a categorical marker; the crow claim fails the only model fit.
  [Marr:A]

## Open questions

- Taught count labels one to *n*, will a parrot or ape produce untrained labels *n*+1 and
  *n*+2 for sets controlled for area and density, with ratio-independent errors?
- Will animals that fail sign–numerosity reversal pass it after training on several sign
  systems, showing that bidirectional reference can be acquired?
- Do bees' numerical and zero judgments survive, in an independent laboratory, full control
  of continuous and spatial-frequency cues measured with bees' own visual filters?
- Does a pre-registered, independent replication of the semi-free-ranging rhesus
  paradigms reproduce failure at 4 vs 8 in the set-size test, and success at 1 vs 5 with
  failure at 2 vs 5 in the singular–plural test?
- Does any population of monkey or crow neurons bind a numerosity to an arbitrary role and
  carry the binding into a new task?
- Do the same jays, lemurs or wasps transfer a transitive order between a social and an
  arbitrary-stimulus format, and does performance show ternary-binding costs?
- Do corvids and parrots other than Griffin pass four-cup tasks with converse inferences
  and reversed control trials?
- Does brief non-relational training of the Kroupin–Carey type produce spontaneous
  relational matching in monkeys that otherwise fail it?
- Can baboons learn an arbitrary two-level token ordering faster when it mirrors
  matrilineal rank?
- Does a language-trained sea lion or dolphin respond correctly to novel instructions in
  which a sign's role depends on a non-adjacent sign, the remote-association case that
  Herman held associative chains are limited in handling and that the sea-lion researchers'
  conditional-discrimination account must meet?
- Can any animal compute the value of a never-experienced action from a learned causal
  structure that changes between training and test?
- Does rats' discounting of self-produced cues survive a design in which the intervention
  does not use a response that competes with food-well approach?
- Tested within subjects, do individuals' scores on relational matching, transitive
  inference and four-cup disjunction covary, as one relational mechanism predicts, or
  dissociate, as domain-specific mechanisms predict?
- Do crow nidopallium or monkey prefrontal neurons signal same versus different between
  stimuli in a code that abstracts over number, colour and shape?
- With the full shape set, does a symbolic geometric model explain crow or monkey
  performance beyond a rotation-invariant visual model, and does any non-human species
  show the effect in a non-visual modality?
- Do Clark's nutcrackers apply the halfway rule to landmark separations outside the range
  used in training, in both directions, the test that separates a halfway rule from
  averaging stored training vectors?
- Does silencing number-tuned neurons in numerically naive crows or chicks impair their
  numerosity judgments, the causal test that network ablations apply to tuned units?

## Relation to the semantics and harness (non-evidential)

This non-evidential section (ADR-0006) relates the chapter's evidence to the Claude Fable
Semantics (CFS, `semantics/claude_fable_semantics.md`) and the harness
(`src/fable_harness/`); it adds no empirical claim and cites only keys used above. CFS
"does not prove that any human, machine, institution or lineage belongs to the classes
defined" (Part 0, "What this document does not claim"), so nothing here confirms or
refutes its definitions. Marr tags describe the cited evidence; the grain index ℓ is not
a Marr level.

### Bearing on the Claude Fable Semantics

1. **Part IV, "Representation is derived".** Draws on Section 4's tuned units in
   untrained networks [@kim2021visual; @chapalain2025encoding] and naive animals
   [@viswanathan2013neuronal; @wagener2018neurons] [Marr:A/I]. *Analogy only;
   constrains.* For CFS, representation is "a classification by history, not a causal
   power"; the chapter's verdict that tuning alone does not diagnose a symbolic code
   rests instead on readout and image statistics. Recordings supply no history; without
   one, "whether o represents is unknown".
2. **Part V, "Fidelity at a standard".** Draws on Section 2's confound debate
   [@leibovich2017sense; @clarke2021number; @maboudi2021nonnumerical] [Marr:A].
   *Supplies a test case.* "Scoring each contrast class separately is what stops a rare
   contrast from being bought with a common one": number claims would be scored on pairs
   where number and continuous magnitudes dissociate.
3. **Part II, "Kinds are edit-signatures"; Part VII, "Constitutive rules".** Draws on
   Section 4's rule neurons [@wallis2001single; @bongard2010basic; @veit2013abstract]
   [Marr:A/I]. *Supplies a test case; constrains.* An operand-invariant rule state
   resembles a rule application, "invariant under interventions on the world and variable
   under edits to the rule", but in crows codes which rule, not whether stimuli match.
   Recordings give covariation, not relations under replacement: a partial,
   contract-bound signature.
4. **Part XVI, Derivation 2, "Indistinguishable on the contract"; Derivation 9, "Output
   descriptions do not determine accounts".** Draws on list linking (Section 6.1)
   [@gazes2012cognitive], the four-cup converse (6.3) [@gautam2021monkeys;
   @jones2025contrasting], response competition (7) [@dwyer2009causal] and model
   comparison (9) [@li2026continuity] [Marr:A]. *Supplies test cases.* Rival routes
   agreeing on standard tasks are where "the contract does not contain the
   distinction"; decisive manipulations supply "a finer contract". Derivation 9 needs a
   shared input–output projection; Section 9's fits differ, so it is an analogue only.
   The proofs gain no support.
5. **Part XIII, "Barriers"; Part X, "Construction".** Draws on Section 10's verdict
   [@penn2008darwinsa] and Section 8's social role binding [@cheney1995responses;
   @bergman2003hierarchical] [Marr:A]. *Analogy only.* That verdict (unrefuted
   on reuse, eroded on relational representation) fits "A finite list of failures is not
   a barrier proof; a bypass refutes a proposed barrier." Social role binding resembles
   filling "a selected or induced format with a value of the kind it was built to take",
   "not by itself a nontrivial binding construction"; no study above tests for
   construction's represented target.

### Bearing on the harness

6. **`derive_roles` (`src/fable_harness/kernel/roles.py`, M1; interventional masking
   from candidate CFS-S04, spec 01 §3).** Draws on Section 7's seeing versus doing
   [@blaisdell2006causal; @leising2008special; @dwyer2009causal] [Marr:A]. *Supplies a
   candidate witness.* A lever press setting the tone "replaces the component assigning
   that port" (Part II, "Organizations"); with a response-competition rival it could join
   Suite W4 (spec 03 §8.4). But W4-01 cannot detect differing I/O tables (Audit 05,
   L8-04), and interventional masking misses a real dependence on its own Collider Trap
   (L4-03).
7. **`PortSort` (`src/fable_harness/ir/sorts.py`); `GradedStandardFS`
   (`src/fable_harness/ir/verdicts.py`), M1.** Draws on Table 1 (Section 1) and Section
   3.1 [@maley2011analog; @beck2015analogue] [Marr:A]. *Motivates a design choice; shows
   a gap.* Per-port sorts separate a register from its values' discreteness, as Table 1
   does. But the standard carries only (w, K, ε): neither spec 02 §2.7.5 nor the code
   offers a value tolerance "under a declared metric on port values" (Part V, "Fidelity at
   a standard").
8. **`evaluate_provenance`, `SelectionThetaRecord` (`src/fable_harness/ir/primitives.py`,
   implemented; spec 02 §2.7.3).** Draws on Section 4's spontaneity and training effects
   [@nieder2025neuronal] [Marr:I]. *Constrains.* Directedness is a boolean
   (`retention_depended_on_tracking`) this evidence does not fix; Selected records are
   reported `"theta_given"`, never stipulated; Induced records are always undirected,
   though Part IV, "Targets and directed provenance", allows directed selected-induced
   provenance.

### Tensions and counter-evidence

- **Graded discrimination against exact, set-valued fidelity (genuine tension;
  strongest constraint).** The chapter's format diagnostic is ratio-dependent against
  ratio-independent discrimination (3.1–3.2) [@cantlon2006shared;
  @agrillo2012evidence]. In CFS fidelity "is exact unless a standard is declared", and
  "two states are one value when no admitted response ... tells them apart under its
  normal conditions" (Part IV, "Representation is derived"). Component relations are sets
  (Part II, "Organizations"); on this section's reading they record which responses occur,
  not how often, so error rates need a measure, "a declared input" (Part VII,
  "Identification", "Information").
- **Non-surgical interventions (constrains).** An input needs an edit that "sets v alone"
  (Part II, "Roles are derived"), which `derive_roles` takes as declared, unchecked
  (spec 03 §2.3); the lever press may also compete with food-well approach, leaving the
  causal reading contested (Section 7) [@dwyer2009causal].
- **No named slot for the magnitude system (constrains).** The primitive layer "may also
  carry ... small numerosities" and its ports are "persistent things" (Part IV, "The
  primitive layer and the simulation layer"); the chapter's number also covers auditory
  pulses and actions (Section 4) [@nieder2012supramodal; @sawamura2002numerical]. CFS
  posits "at least two organizations": a modelling gap, not a counterexample.
- **Different axes (limits bearing).** CFS's load-bearing claims (Part XV) are not about
  symbolic versus associative formats. A builder that "returns a transport" from "the
  carrier's own history" may be selected (Part IV, "Provenance"), so defeating value
  transfer (6.1) [@gazes2012cognitive] does not show construction. Derivation 10 claims
  no animal "has been shown to instantiate it"; the primate evidence it resembles
  [@flombaum2004dynamic; @hauser2003spontaneous] is narrow, and Section 3.2 found no
  independent replication of the semi-free-ranging rhesus paradigms.

### Candidate follow-ups for the semantics area

- `semantics/research/`: encode items 4 and 6 as paired W4 organizations once L8-04 and
  L4-03 are fixed; make the tracking template of `03_witnesses_and_part_xv_workbench.md`
  §2.5 task-dependent (Section 3.2).
- `semantics/audit/`: can (FS) or a ratio-metric value tolerance express ratio-dependent
  discrimination? Audit the provenance defaults of item 8.
- `semantics/spec/`: once `find_kind_correspondence` (spec 03 §5.2, M3, pending) exists,
  test a social rank schema against a formally identical arbitrary ordering (Section 10).

## Review log

### Evidence and honesty review

- Section 2: said that Zanon and colleagues' re-analysis comes from a group including the original bee authors.
- Section 3.2: qualified the hemifield linking inference: discrete indexes with graded per-item content (Buschman's hybrid; shared divisive normalization in crows and monkeys, checked against the Hahn et al. abstract); pointed to the continuous-resource challenge.
- Section 3.3: replaced citing two re-analyses for "no independent replication" with a statement that the bee-zero debate proceeds through re-analyses.
- Section 3.5: said the chick lateral-bias control study is by the original group; added sample sizes (16 humans, two monkeys) to the space–time result, checked against PubMed.
- Section 4: Gallistel's molecular code restated as the verification record has it ("easier to imagine" at the cell-intrinsic level than at the circuit level, not "than in synapses"); untangled the run-on sentence on network number units.
- Section 5.3: removed "the literature does not settle" interpolation versus extrapolation, which the kamil1997seedstoring verification record contradicts; now states that note 14 records the authors' later statement that the 1997 test separations lay within the trained range (the reply has no bibliography key, so it is not cited); added an open question.
- Section 6.3: Leahy and Carey restated from the abstract (modal versus minimal representations of possibility), not "modal concepts emerge late in childhood"; "probably with language" softened to "perhaps", matching the abstract.
- Table 2: hippocampal row corrected (disconnection preceded premise training, per the Dusek and Eichenbaum abstract); reversed-controls row corrected to Experiment 2's sample (9 passers plus 9 naive chimpanzees), not 24 apes, per the jones2025contrasting verification record.
- Section 7: restored the renewal alternative for Waldmann et al. and the across- versus within-condition limit of Dwyer et al.'s response-competition evidence (verification record).
- Section 8: restored Schusterman and Gisiner's conditional-discrimination challenge to the dolphin and sea-lion role-binding evidence, Herman's anomalous-string and Gisiner's hierarchical-relation responses, the fixed-arity limit and the absence of post-2010 replication (note 17).
- Section 9: Dehaene et al.'s many-LoTs claim stated as a hypothesis (verification record); identified the crow re-analysis authors as the baboon study's authors; corrected the garbled Rey and Fagot sentence; noted that no crow-author reply was found.
- Section 10: removed penn2007causal as support for the LISA/DORA mechanism (its record does not support it); marked gentner2010bootstrapping as a separate paper, not a commentary.
- Table 3 and following text: task-bound signs downgraded from Strong to Moderate (one contested bee study; symbol-naive baboons and crows undercut the token-training line); space–time line marked as two monkeys.
- Table 4 and Summary: transitive-inference claim limited to monkeys, with Gazes et al.'s concession on large value manipulations; added the untrained-network caveat to the number-neuron summary point.
- Spot-checked against abstracts (OpenAlex, Crossref, PubMed): brannon1998ordering, cantlon2006shared, hauser2000spontaneous, gazes2012cognitive, jensen2019reward, agrillo2012evidence, meck1983mode, engelmann2023chimpanzees, fagot2011generalized, katz2002mechanisms, katz2006same, sablemeyer2026comparing, bengochea2023numerical, hahn2021working, dusek1997hippocampus, ferrigno2017universal, livingstone2014symbol, leahy2020acquisition, ferrigno2021reasoning, gautam2021monkeys, jones2024chimpanzees, pepperberg2019logical, liao2024crows, howard2019numerical, schmidbauer2025crows, adriano2025sensitivity, pajot2026neural, cheney1995responses, bergman2003hierarchical, gillan1981reasoning, thompson1997languagenaive, ditz2020formatdependent, nieder2012supramodal, hanus2007discrete, merritt2010monkeys, barner2008evidence, rugani2015number. No framing violations found; network and associative models appear only as targets followed by responses.

### Argument, levels and coverage review

- Front matter: status set to reviewed.
- Section 1: defined the successor function at first use; trimmed the provenance aside and the roadmap; the roadmap now says the relational reinterpretation hypothesis is unrefuted on cross-domain reuse, not partly "confirmed".
- Section 2: retagged the fly LC11-silencing and zebrafish pallium results [Marr:A/I] (they were [Marr:A]) and stated the linking inference.
- Section 3.1: defined the Generality Constraint; tagged compressed neural tuning [Marr:I] within the algorithmic scale dispute.
- Section 3.2: moved the object-file definition to first use; defined divisive normalization; said the index result supports exact small cardinalities but not discrete featural content (removes a clash with the section 3 thesis); compressed the salamander evidence and marked it weak; rewrote the unclear "third distinction" sentence to state the monkey–toddler contrast that needs explaining.
- Section 3.3: the "limiting magnitude" verdict was extended to all zero evidence; now limited to the neural data, with Ai's incomplete transfer of zero (biro2001use record) and no animal shown to use zero as an exact operand; removed a replication remark that repeated section 2.
- Section 3.4: "discrete values ... appear only after training" contradicted section 3.2; now "discrete labels for values beyond the object-tracking range"; glossed parallel individuation.
- Section 4: thesis retagged [Marr:A/I] with a statement that each step to the algorithmic level is a linking inference; expanded LIP; tagged the convergence inference [Marr:A/I]; tightened the network-units paragraph; glossed Weber-law discrimination.
- Section 5: the open problem said no "same"/"different" single-neuron recordings exist in birds, contradicting section 4's crow rule neurons (veit2013abstract; PubMed abstract checked); it now separates rule-state coding from coding of the stimulus relation. Removed a third restatement of the two-item relational-matching point; "no independent replication exists" hedged to "was found".
- Section 5.3: compressed the rat-rule dispute and the nutcracker paragraph, keeping the interpolation point and all citations.
- Section 6.1: hippocampal lesion result retagged [Marr:A/I] with its linking inference; social-ecology "Domain" claim retagged [Marr:C/A].
- Section 6.2: defined inference by exclusion.
- Section 6.3: "Primates fail the converse" changed to "largely fail" (matches the Summary and jones2025contrasting); the claim that the evidence "supports" logical operators for exclusion contradicted the section's own two-cup analysis, so it now says that exclusion is consistent with the claim but need not involve disjunction.
- Section 7: Engelmann et al. 2023 stated as in note 19 (protected both pieces more when a competitor could target either); compressed the trap-tube paragraph.
- Section 8: glossed the equivalence-class target (symmetric, unordered substitutability); shortened the provenance statement; compressed the dolphin and sea-lion exchange, keeping challenge and responses.
- Section 9: glossed minimum description length; stated why the baboon geometry-training preprint matters (features learned but not composed: structural, not featural, account; note 17 inference); compressed the crow paragraph.
- Section 10: "confirmed" by an absence changed to "unrefuted", noting that the restriction is inferred between studies, not measured within subjects; separated the Marr tags for Penn et al. [A], LISA/DORA [A/I] and Premack [C]; graded geometry no longer counted as higher-order relational structure but as weak erosion of a separate geometric-LoT claim; "the discontinuity lies in" hedged; added that magnitude systems do interact (shared number–time accumulator, arithmetic combination, number–space mapping), so the no-composition conclusion is restricted to structured representations whose roles are filled by different systems' outputs.
- Summary: number-neuron bullet retagged [Marr:A/I]; added first-order same/different and crow sub-goal structure; domain-restriction bullet qualified as between-study evidence.
- Open questions: added the rat response-competition test, the within-subject battery (relational matching, transitive inference, four-cup disjunction) and a same/different neural-code test, each settleable by experiment.
- Coverage checked clause by clause against the brief (number format, ordinality, arithmetic, zero, number–space; neural number codes in monkeys, crows and other species; same/different, relational matching, rule neurons; transitive inference, exclusion, disjunctive syllogism with associative targets; Penn, Holyoak and Povinelli; claim-by-claim table; domain restriction; gap-note material on set-size limits, primate social knowledge, crow geometry, causal-counterfactual inference): all present. Cross-references to Chapters 00, 03, 05, 06, 07, 08 and 13 checked against docs/03_search_plan.md and the target chapters.

### Honesty and verification pass (2026-12-07)

- Section 4, challenges (R12, source added): reported the 2023-2026 re-tests of number-tuned network units by direction: they persist at low rates with larger image samples (chapalain2025encoding; truong2026reassessing; brandes2025cnns), are not needed for numerosity readout (ablation and exclusion: mistry2023learning; chapalain2025encoding; truong2026reassessing), and in untrained networks track low-level image statistics and are unstable across initialisations (chapalain2025encoding; cai2026perceptual); added the reply from a group including a Kim et al. co-author (cho2026learning) and that no symbolic-camp reply was found; added Zhang and Wu's sample-size figures; stated that the re-tests weaken the untrained-network challenge and support the conclusion that tuning alone does not diagnose a symbolic code; preprints marked.
- Section 4, rule neurons (R39, check corrected): named the crow rules from the full text ("match" and "nonmatch", visual or auditory cues, transfer to trial-unique pictures, 68 of 336 NCL neurons) and added that the rule state codes which relation to act on and that no neuron signalling whether a test picture matched is reported.
- Section 5.3, open problem (R39): worded as a search result ("located no recording", with search scope), added the nearest non-filling results (hahn2021working; cazala2019neuronal; cope2018abstract) and the scope caveat that not locating a recording is not evidence of absence.
- Section 5.3, nutcracker halfway rule (R04, source added): replaced the indirect report via note 14 with the published exchange: Biegler et al.'s vector-averaging critique (biegler1999how) as summarised in the reply, and Kamil and Jones's reply that test separations lay within the trained range and that two data features argue against the model (kamil1999how); stated that the 1997 transfer is interpolation and that extrapolation was not shown in the sources checked.
- Section 8 (R46, check corrected): the role-reversal and novel-sentence claim now cites herman1984comprehension alone (herman1993responses kept for anomalous strings); added the five-word figure cited to herman2010laboratory; added the sea-lion researchers' 1997 associative-learning reading as reported by Cook et al. (cook2021mind) and Herman's replies (herman1988language; herman1999dolphin). The sea lion is not named in this chapter, so no name change was needed.
- Section 10 (R34, notes fix): rozin1976evolution records aligned (verified, content not checked); the citation stays title-level background and the text is unchanged.
- Table 3: role-binding counter-line now lists the associative reading (schusterman1988artificial; cook2021mind); strength stays Moderate.
- Table 4: number-neuron row adds "a symbolic code from tuning alone" to what is not shown; same/different row adds that no neural sameness code was located in birds or insects.
- Summary: number-neuron bullet rewritten to state the direction of the network re-tests.
- Digest: thesis, key claims 7 and 8, the network-units challenge, a new nutcracker challenge, the operations-over-variables and role-binding verdicts and two open questions updated to match.
- Open questions: the nutcracker question now names the test that separates a halfway rule from vector averaging; added a neuron-silencing test in naive crows or chicks.
- Adversarial check of this pass: section 4 no longer calls the re-tests' direction "consistent" with Zhang and Wu (they find low, non-zero rates where Zhang and Wu found zero at 80 images); readout dispensability is limited to trained networks, as in the chapalain2025encoding and mistry2023learning records; added the reply group's own counts with the original criterion (7.7% untrained, 5.7% trained; cho2026learning, preprint) and limited "rare" to the larger-sample re-tests. Summary bullet and Table 4 row aligned.
- Adversarial check, section 8: added the 2021 review's summary of a consensus against systematic grammar or syntax use in non-humans and its own conclusion that responses to novel sign orders suggest widespread syntax-relevant abilities (cook2021mind, as recorded in note 17's addendum), so the associative challenge and the reply are both stated.
- Adversarial check, digest: the nutcracker critique is attributed through the reply's summary (biegler1999how cited for the critique's existence only, per its record); the role-binding verdict no longer presents Herman's 1988 reply as answering the 1997 associative reading; the thesis states that the network re-tests cut both ways.

### Honesty and verification pass, round 2 (2026-12-07)

- Section 4, challenges (S04, source added): "No reply from the symbolic camp was found" now reads as a search result about the number-neuron camp with its scope stated: of Nieder's two reviews that cite the untrained-network reassessment, the 2025 Cerebral Cortex review (nieder2025numerosity, bhaf180, not the triage's bhaf019) cites its preprint once, in passing and in agreement that untrained networks respond to simple image statistics, places abstract numerosity tuning in intraparietal and prefrontal cortex and criticises network models including nasr2019number, without replying; the 2026 review (nieder2026making) cites kim2021visual and chapalain2025encoding but was read only as abstract and reference list, so whether it replies is not established; its abstract's content/format distinction added [Marr:C].
- Section 4, challenges (S04): added that the one review read in full agrees with the reassessment rather than answering it, and that the commentary's case for an innate number sense rests on recordings from untrained animals, not networks; the conclusion that tuning alone does not diagnose a symbolic code is unchanged.
- Section 4, spontaneity (S04): added Nieder's 2025 commentary (nieder2025neuronal, bhaf019; cites no network work): intraparietal numerosity-selective neurons before numerosity training as "initial evidence that learning is not required", and prefrontal neurons increased in number and sharpened in tuning by discrimination training, intraparietal tuning not sharpened.
- Section 8 (S07, source added): the 1997 associative-learning reading now cites schusterman1997pinnipeds directly, flagged as verified as a work with its text not read and its content reported by cook2021mind and schusterman2002cognitive; replaced "(the 1997 chapter was not checked)".
- Section 8 (S07): added the 1989 parsimony argument (sign–referent connections, sign classes, conditional sequential discriminations; schusterman1989please) and the 2002 chapter's position that if-then and exclusion rules explain part of the performance while position-based sign classes are still called syntactic comprehension, with the four- to five-sign accuracy (35 trials, below 50 per cent read from the figure).
- Section 8 (S07): Herman's response now cites herman1989procrustean (associative chains and remote serial order; symmetry not a test of reference) and states its concession that the sea-lion evidence is "lacking or weak", so the symbolic camp's defence covers the dolphin, not the sea lion; herman1999dolphin is now identified as answering a different critic, not Schusterman and Gisiner; no Herman reply to the 1997 chapter was found.
- Section 8 (S07): added bauer2020relevance's reading of the sea lions' novel-combination responses as "something akin to receptive syntax"; the anomalous-string result is linked to the remote-association point as the gap research's inference; the conclusion now says the trained-animal case for role binding over arbitrary content rests mainly on the dolphins.
- Table 3 (S07): role-binding counter-line adds schusterman1989please, schusterman1997pinnipeds (text not read) and herman1989procrustean with its concession; strength stays Moderate, qualified "mainly the dolphins; no post-2010 replication".
- Table 4 (S04): number-neuron row qualifies spontaneity (present before training, sharpened by it in prefrontal cortex).
- Summary (S04): number-neuron bullet states that no number-neuron-camp reply was found, with the scope of the two Nieder reviews.
- Open questions (S07): added a remote-serial-order test for language-trained marine mammals that separates Herman's account from the conditional-discrimination account.
- Digest: thesis, key claim 7, the network-units challenge, a new sea-lion associative-learning challenge, the role-binding verdict and one open question updated to match.
- Adversarial check of round 2, section 4 (S04): the non-sharpening is limited to the ventral intraparietal area, as in the nieder2025neuronal record (not intraparietal cortex in general); the 2025 review is said to agree with the reassessment's untrained-network result, not with the reassessment as a whole; the commentary's evidence is from numerically naive animals (monkeys trained on other tasks), not "untrained animals"; the content/format sentence of nieder2026making is retagged [Marr:C/A] with its link (what is computed versus how it is represented); the Summary bullet's "This weakens" now names the re-tests, not the absence of a reply; Table 4 says "before numerosity training".
- Adversarial check of round 2, section 8 (S07, S26): applied the S26 bibliography-rebuild outcome, which the patch had not: cook2021mind is no longer "a 2021 review from the laboratory where the sea-lion work was done" (its record does not support that) but a 2021 chapter in an edited volume by three researchers Schusterman mentored, one of them at Long Marine Laboratory, UC Santa Cruz, and is marked as a book chapter; later mentions say "the 2021 chapter". gisiner1992sequence now attaches only to the 2002 chapter's syntactic-comprehension claim, not to the four- to five-sign accuracy read from the 2002 figure. Removed "both camps rank the sea-lion case below the dolphin case": no record shows the sea-lion researchers ranking it lower (their 1988-1989 account covers both species, and the 2002 chapter still calls the sea lion's sign classes syntactic comprehension).
- Adversarial check of round 2, digest: thesis scope "in the sources read"; key claim 7 limits non-sharpening to ventral intraparietal tuning and marks the source as a commentary; the sea-lion challenge marks both reporting sources as book chapters, quotes symmetry as an inadequate (not a non-) test of reference, and states the exchange as open for both species (defence covers the dolphin only; no test of the associative account on the sea lion's data; no post-2010 replication).

### Honesty and verification pass, round 3 (2026-12-07)

- Section 8 (T12, check qualified): the sea lion's role-sensitive combinations are now stated from the records: in the sea lions' language the order of two object signs assigned the transported object and the goal, and role reversals on successive trials were run but no accuracy for them is reported (schusterman1988artificial, Springer abstract re-read); Rocky learned sequential and hierarchical conditional relations among signs (gisiner1992sequence); tagged [Marr:C] as behaviour, with both readings of its mechanism (Herman's "lacking or weak"; conditional discriminations) kept in the text that follows.
- Section 8 (T12, edited-volume chapters): Schusterman's 2002 chapter is now identified, like the 2021 chapter, as a chapter in an edited volume, and the text says that the peer review of neither volume is established (both records have peer_reviewed false).
- Section 8 (T09, check): the sentence ranking the sea-lion case below the dolphin case for both camps had already been removed in round 2; no record supports it for the sea-lion researchers. The concession that the sea-lion evidence is "lacking or weak" is now marked as read from the abstract of Herman's 1989 reply only (its full text is closed).
- Table 3: the role-binding counter-line quotes Herman's "lacking or weak" (was "weak") and marks the reply as read from its abstract; Strength stays Moderate.
- Digest: the sea-lion associative-learning challenge marks both reporting sources as chapters in edited volumes and the concession as read from the abstract; the role-binding verdict adds the sea lions' order-based assignment of transported object and goal, with no accuracy reported for reversed pairs [Marr:C].

#### Adversarial check, round 3

- Section 8: the patch named the sea lion "Rocky" with gisiner1992sequence as the only citation, but the 1992 abstract does not name her (gisiner1992sequence record); the name is now cited to Herman's 1989 reply and the 2002 chapter (herman1989procrustean; schusterman2002cognitive), which the records show naming her.
- Checked, no change: the T12 wording in section 8 (sign order assigned transported object and goal; reversals on successive trials run, no accuracy reported) matches the schusterman1988artificial record; the edited-volume and abstract-only qualifications match the cook2021mind, schusterman2002cognitive and herman1989procrustean records; no sentence in the chapter or digest says that both camps rank the sea lion below the dolphin.

### Editorial pass (2026-12-08)

- E12, Section 3.4: the "If the rhesus results hold" sentence now points back to section 3.2: the parallel-individuation and singular–plural studies (hauser2000spontaneous, barner2008evidence) and the large-number addition study (flombaum2005rhesus) were co-authored by Marc Hauser; none is named in the 2012 misconduct notice (ori2012findings), but no independent replication of the semi-free-ranging paradigms was found; rhesus magnitudes are also shown in studies Hauser did not co-author (brannon1998ordering, cantlon2006shared; section 2). The hedge now reads "If the Hauser co-authored rhesus results hold".
- Digest: the Origin-of-integers debate adds that the rhesus parallel-individuation and singular–plural evidence rests on Hauser co-authored studies, none named in the notice and none of whose semi-free-ranging paradigms was found independently replicated.

### Adversarial check, editorial pass (2026-12-08)

Independent check of the editorial fix to group C (item E12; LLM-assisted).

- E12, Section 3.4: the new sentence contrasted Hauser co-authored index evidence only with rhesus magnitudes from other laboratories, which understated section 3.2's index-like evidence in monkeys from other laboratories; it now adds identity tracking by spatiotemporal continuity and a working-memory capacity near four [@flombaum2004dynamic; @buschman2011neural] (section 3.2; Flombaum, Kundey, Santos and Scholl, and Buschman et al., per their records), noting that neither tests numerical choice.
- E12, digest (Origin of integers): "rests on rhesus studies co-authored by Hauser" now "rests mainly on", matching key claim 4 ("primate support rests mainly on one laboratory") and the section 3.2 evidence from other laboratories.
- Checked without change: none of hauser2000spontaneous, barner2008evidence and flombaum2005rhesus is named in the ORI notice (ori2012findings record lists the named works); brannon1998ordering and cantlon2006shared have no Hauser co-authorship and are cited in section 2; all keys verified in references.bib.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

- Item 1: "Supports" relabelled "Analogy only; constrains": the chapter's tuning verdict rests on readout and image statistics, not history; retagged [Marr:A/I].
- Item 3: the rule state "resembles" (was "realizes") a CFS rule application; added the chapter's caveat that the crow rule state codes which rule, not whether stimuli match.
- Item 4: section numbers added; Derivation 9 limited to rivals sharing an input–output projection, so Section 9's model comparison is an analogue, not an instance.
- Item 5: the missing-test claim limited to the studies the chapter reports.
- Item 6: the response-competition rival is no longer called "of equal outputs" (Dwyer et al.'s control conditions part the accounts); derive_roles marked M1; role–filler aside cut for length.
- Item 7: Table 1 located in Section 1.
- Item 8: marked implemented; added that evaluate_provenance returns every Induced record undirected, although CFS Part IV allows directed selected-induced provenance (no Audit 05 finding covers this).
- Tensions: "CFS fidelity is exact" corrected to "exact unless a standard is declared" (Part IV); added the set-valued-relations reading and named this the strongest constraint.
- Tensions: added non-surgical interventions (Part II "sets v alone"; derive_roles takes declared edits unchecked; Section 7 response competition).
- Tensions: the Derivation 10 point now cites Section 3.2's finding of no independent replication of the semi-free-ranging rhesus paradigms; the magnitude-slot item trimmed.
- Follow-ups: the value-tolerance item no longer implies spec 02 §2.7.5 offers one; the research 03 §2.5 item merged into the research follow-up; section kept at 1,000 words.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `biro2001use`: lead 27, could not be confirmed: the universal 'no animal has been shown to use zero as an exact operand' had no source behind it; narrowed to the studies the chapter reviews.
- 2026-12-18, `biro2001use`: follow-on, digest 04 item 5 and the operations verdict narrowed as in lead 27 (no animal shown using zero as an exact operand in the studies reviewed).
