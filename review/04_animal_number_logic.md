---
title: "Number, relations and inference in non-human animals"
chapter: "04"
status: draft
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
nothing about format. The distinction is the gap note's analysis, built on Lewis's and
Goodman's accounts of analog and notational representation and on Maley's argument that
analog need not mean continuous [@lewis1971analog; @goodman1968languages;
@maley2011analog]. [Marr:A]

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

The argument has four steps. Number is an abstract variable that enters ordering and
arithmetic, but its dominant format has analog values; a small-set index system is
present in several species; exact labels appear only after training, and no animal
induces a successor function (sections 2 and 3). Neural codes for number and rules are
the strongest implementational evidence for variable-like states, but they leave storage
and role binding open (section 4). First-order relations and transitive inference are
widespread, transitive inference defeats its associative target, relations between
relations are limited, the disjunctive syllogism is contested and structured
counterfactual inference is undemonstrated (sections 5 to 7). Role–filler binding is
documented within the social domain but not reused across domains, so animal
symbol-like computation is general within a domain and restricted across domains, which
partly confirms and partly erodes the relational reinterpretation hypothesis (sections 8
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
amplifies rather than creates the shared system [@ferrigno2017universal]. Number
sensitivity reaches flies, whose ratio-dependent preference for larger sets is reduced by
silencing LC11 neurons [@bengochea2023numerical], and zebrafish, whose dorso-central
pallium responds to numerosity change [@messina2022neurons]. [Marr:A]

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
modality resists any single continuous cue (section 4); and Zanon and colleagues argue
that analyses using the low spatial frequencies bees actually see show numerosity
processing [@zanon2026stimuli]. The filter model shows sufficiency for one stimulus set,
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
criterion: analog magnitude states violate the Generality Constraint, do not recombine
systematically with other concepts, and so carry non-conceptual content
[@beck2012generality; @beck2015analogue]. [Marr:A]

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
monkeys and crows [@nieder2003coding; @ditz2015neurons], while monkeys' symbol addition suggests a
relative, shifting scale [@livingstone2014symbol]. [Marr:A] Compressed tuning does not
by itself fix the algorithmic scale; that linking inference would need a model of how
downstream operations read the population, which is not settled.

### 3.2 The object-tracking signature across species

Note 04 described animal number as analog throughout; the gap research on object files
qualifies this, and the chapter follows the qualification. A ratio-independent limit near
three or four appears when items are introduced singly and tracked as individuals. Over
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
[@agrillo2012evidence; @agrillo2018understanding]. Red-backed salamanders "go for more" live
prey [@uller2003salamanders]; a later summary reports success at 1 vs 2 and 2 vs 3 but
failure at 3 vs 4 and 4 vs 6, with prey movement uncontrolled, and in two other
plethodontid species large-set choice tracked prey movement, which the authors read as
consistent with analog magnitudes [@krusche2010quantity]. [Marr:A]

The format matters. An object file is a discrete index that points to an individual and
can survive feature change: rhesus monkeys assign identity by spatiotemporal continuity
over feature differences [@flombaum2004dynamic]. Two carrion crows on a
change-localisation task had a capacity of about four items with largely independent
hemifield capacities [@balakhonov2017crows], as monkeys do [@buschman2011neural], and
load effects in the crow nidopallium caudolaterale are "virtually identical" to those in
monkey prefrontal cortex [@hahn2021working]. [Marr:A/I] The linking inference is that a
capacity near four, matched by neural load effects, indicates a fixed set of discrete
storage positions rather than one shared quantity; the hemifield result is behavioural in
crows and neural in monkeys.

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
[Marr:A] A third distinction is unexplained. Under conditions designed not to elicit
magnitude or one-to-one comparison, rhesus monkeys chose 1 vs 2 and 1 vs 5 but not 2 vs 3,
2 vs 4 or 2 vs 5, which Barner and colleagues read as a non-linguistic singular–plural
distinction [@barner2008evidence], whereas infants fail 1 vs 4 [@feigenson2005limits] and toddlers succeed only at 22 to 24
months, when they produce plural nouns [@barner2007relation]. [Marr:A]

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
a symbol for the empty set that enters exact arithmetic. The bee result has no
independent replication [@maboudi2021nonnumerical; @zanon2026stimuli].

### 3.4 Labels, reversal and the successor question

Discrete values and bidirectional reference appear, if at all, after training with
arbitrary tokens. The chimpanzee Ai labelled set sizes with Arabic numerals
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
concerns two values in one subject. If the rhesus results hold, monkeys have parallel
individuation, a singular–plural distinction and magnitudes [@hauser2000spontaneous;
@barner2008evidence; @flombaum2005rhesus], so what they lack is the placeholder list and
its linguistic support, which is Carey's position (Chapter 07). [Marr:C/A]

### 3.5 Number and space

Three-day-old chicks familiarised with five elements associated two with the left and
eight with the right, but eight with the left after familiarisation with 20, suggesting a
relative number–space mapping before cultural experience [@rugani2015number]. Comments
argued that the analysis assumed unbiased chicks and that the design had loopholes
[@harshaw2015comment; @mangalam2015comment]; Núñez and Fias argue that the data show
neither numerosity-to-space mappings nor a number line and that lateralised processing in
the chick brain explains them [@nunez2017ancestral]. The authors replied
[@rugani2015response], and an experiment controlling each chick's lateral bias found
that numerical magnitude, not individual bias, explained left choices
[@rugani2020numerical]. Rhesus monkeys also map number onto space
[@drucker2014rhesus]. [Marr:A] The cross-domain mapping differs in humans: space
interferes with time judgments more than the reverse in humans, whereas monkeys show
symmetric interference [@merritt2010monkeys]. A magnitude–space association is shared; the
asymmetric, metaphor-like mapping is not. [Marr:A]

**Open problem.** Whether any animal represents exact successor relations beyond the
object-tracking range is untested except in single-subject parrot work.

## 4. Neural codes for number and for rules

**Thesis.** Number neurons that abstract over modality and format, present without
training and in independently evolved pallial structures, and rule neurons that hold the
active operation apart from its operands, are the strongest implementational evidence for
variable-like states in non-human brains. Their format is graded tuning, and they leave
storage and role binding open. [Marr:I]

**Number neurons.** In monkeys matching the number of items in successive displays, with
area, density and shape controlled, many lateral prefrontal neurons were tuned to a
preferred numerosity, and overlapping tuning curves account for the distance and size
effects [@nieder2002representation]; the tuning is compressed [@nieder2003coding].
Numerosity-selective neurons in the intraparietal sulcus complete a parieto-frontal
network and encode sequential and simultaneous numerosities [@nieder2004parietofrontal;
@nieder2006temporal; @nieder2009representation]. Monotonic "summation" coding in area
LIP [@roitman2007monotonic] coexists with tuned "labelled-line" neurons, and parietal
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
[@wagener2018neurons] and young chicks [@kobylkov2022number]. The crow nidopallium
caudolaterale, which evolved independently of neocortex, holds log-compressed number
neurons closely resembling primate ones [@ditz2015neurons], and crow sensorimotor neurons
turn a perceived number into a planned number of pecks [@kirschhock2022number]; Nieder
argues for convergent evolution [@nieder2021evolutionary]. [Marr:I] That one coding scheme
appears in a layered cortex and a nuclear pallium suggests that it is defined above its
tissue, the implementational face of substrate independence; the inference is from
convergence, not from a demonstrated common algorithm.

**Challenges and responses.** Units tuned to numerosity with Weber-law discrimination have
been reported in a deep network trained for object recognition [@nasr2019number] and in
untrained, randomly initialised networks [@kim2021visual], which challenges the inference
from tuning in naive animals to an innate code. Zhang and Wu reply that the test used to
find such units is invalid when the image sample is small relative to the number of
units, since it finds "number neurons" even in untrained networks, and they call their
own results on networks trained on numerosity mixed [@zhang2020numerosity]. No reply from
the symbolic camp itself was found. The gap research on object files flags this as weakening note 04's
inference from naive animals to an inborn code, and the chapter accepts the
qualification: tuning alone does not diagnose a
symbolic code, which fits this chapter's reading: tuning establishes abstraction and a
variable, not discrete values or role structure. [Marr:A/I] From inside the camp,
Gallistel objects that tuned firing-rate codes do not explain how a number is written to
memory and carried forward; he sketches a fixed-point code that he argues is easier to
implement in cell-intrinsic molecules than in synapses [@gallistel2018finding;
@gallistel2009memory] (Chapter 08). Labelled-line neurons describe a number held; an
addressable store describes a number preserved and retrieved. [Marr:I]

**Rule neurons.** Monkeys switched between "match" and "non-match" rules cued
independently of the pictures, generalised to new pictures, and the most common
prefrontal activity encoded the active rule [@wallis2001single]. Monkeys switching between
"greater than" and "less than" generalised to new set sizes, and the numerical rule was
the most prevalent selectivity in prefrontal cortex, 90 of 484 neurons (about 19%), with
purely sensory and memory activity almost absent [@bongard2010basic]. Crow nidopallium
neurons encode abstract rules while abstracting over sample images and the modality of
the rule cue [@veit2013abstract]. [Marr:A/I] The linking inference is that a state that
selects the operation and is invariant to the operands implements the separation of an
operation from its arguments, a minimal form of operations over variables. None of these
studies shows the rule reused outside its trained task family.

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
their analysis [@martinho2017response]. No independent replication exists. [Marr:A]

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
@smirnova2021crows]. These two-item results are the hardest data for a strong
discontinuity thesis. [Marr:A] In a spatial mapping task chimpanzees, bonobos and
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
was learned, not whether one was [@mondragon2009rats]. Endress, Nespor and Mehler hold that
repetitions and edges are handled by perceptual and memory primitives distinct from
algebraic rules [@endress2009perceptual], as ten Cate and Okanoya argue for animal
artificial-grammar results [@tencate2012revisiting]; both reject associative accounts and
disagree on whether animals have a general rule mechanism (Chapter 06). The tamarin
rule-learning study [@hauser2002rule] is retracted and cited only to flag this. [Marr:A]
In a natural domain, Clark's nutcrackers trained to search halfway between two landmarks
searched at the new halfway point when the separation changed [@kamil1997seedstoring;
@kamil2000geometric], and pigeons and jackdaws learned the task with "quantitative rather
than qualitative" differences [@jones2002comparative]. The rule is a function of a
variable applied to untrained values, but the literature does not settle whether test
distances fell outside the trained range (extrapolation) or only between trained values
(interpolation), and the competence belongs to a spatial calculator shared by caching and
non-caching birds, not to a domain-general one (Chapter 03). [Marr:C/A]

**Open problem.** No study has recorded "same" and "different" in single neurons of birds
or insects, or tested for a relational code that abstracts over number, colour and shape at
once.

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
[Marr:I]

**Domain.** Highly social pinyon jays learned an arbitrary transitive series faster than
scrub-jays [@bond2003social]; gregarious ring-tailed lemurs beat mongoose lemurs with
randomly ordered premises, but after serial-order correction training both performed
equally, so MacLean and colleagues place the difference in a predisposition to order items
linearly, not in the ability to infer [@maclean2008social]. The wasp authors only
hypothesise a link to social hierarchy: no non-hierarchical species was tested and their
predicted species difference was not found [@tibbetts2019transitive]. [Marr:C] The data fit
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

Great apes of four species chose the baited cup when only the empty cup was shown or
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
non-deductive [@mody2016emergence]; explicit modal concepts emerge late in childhood
[@leahy2020acquisition]. [Marr:C/A] A Grey parrot, Griffin, passed three- and four-cup
tasks with an adjacency strategy excluded [@pepperberg2019logical]. Ferrigno and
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
mere "B is possible" representation predicts. Primates fail the converse; the parrot
exception is one individual. Both sides are representationalist: they dispute whether
connectives are core primitives, as infant work has suggested [@cesanaarlotti2018precursors]
(Chapter 05), or are built late, probably with language [@mody2016emergence;
@leahy2020acquisition]. Quilty-Dunn, Porot and Mandelbaum count logical operators among the
language-of-thought properties of complex animal reasoning [@quiltydunn2023best]; the
evidence supports that for exclusion, not yet for exclusive disjunction in primates.
[Marr:C/A]

**Table 2.** Key inference paradigms.

| Paradigm | Species | Decisive manipulation | Result | Shows | Marr | Status |
|----------|---------|-----------------------|--------|-------|------|--------|
| List linking [@gazes2012cognitive] | Rhesus | One pair links two lists | 14-item order | Operation on ordered structure | A | Replicated in kind [@jensen2019reward] |
| Social transitive inference [@pazymino2004pinyon; @grosenick2007fish] | Jays; cichlids | Observation only | Rank inferred | Inference without reinforced premises | C/A | Single studies |
| Hippocampal lesion [@dusek1997hippocampus] | Rats | Lesion after premise training | Inference impaired | Relational memory substrate | I | Single study |
| Two-cup exclusion [@call2004inferences] | Great apes | Empty cup shown or shaken | Baited cup chosen | Exclusion with causal content | A | Replicated [@call2006inferences] |
| Four-cup converse [@gautam2021monkeys] | Baboons | "A, so not B" | Fails | Inclusive "or" | C/A | Contested [@ferrigno2021reasoning] |
| Reversed controls [@jones2025contrasting] | 24 apes | Correct choice reversed | Breakdown | Logic not flexible | A | Single study |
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
distinguished absent outcomes from lack of evidence [@waldmann2012rats]. A replication
found reciprocal lever pressing and food-well approach, and reduced approach after
lever-produced cues in the control conditions too, and attributed the effect to response
competition [@dwyer2009causal]. The original authors' inference model is out of this
review's scope; the representational claim stays contested until response competition is
designed out. [Marr:A]

**Trap problems and tools.** Three of four capuchins stayed at chance on a trap tube and one
succeeded by a distance rule [@visalberghi1994lack]; two of five chimpanzees succeeded with
that rule excluded [@limongelli1995comprehension]. Without tools all eight chimpanzees
solved a trap problem but only one transferred [@seed2009chimpanzees], and apes showed no
transfer between trap-tube and trap-platform tasks [@martinordas2008tubes]. Seven of eight
rooks solved a two-trap tube but six of seven failed two further transfer tasks
[@seed2006investigating], none of the three non-tool-using rooks that solved a version
passed transfers [@tebbich2007nontoolusing], and New Caledonian crows solved some
trap variants but not others [@taylor2009new]. [Marr:A] Within the tool domain crows do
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
chimpanzees protecting both food pieces [@engelmann2023chimpanzeesa], and leaner
explanations have been argued [@redshaw2024can]. Hoerl and McCormack hold that animals
lack a system representing events as located in time [@hoerl2019thinking]. [Marr:A]

**Open problem.** No animal study requires a counterfactual value to be computed from a
learned causal structure rather than displayed.

## 8. Role-structured social knowledge: binding within a domain

**Thesis.** Baboons, chimpanzees and ravens bind known individuals to relational roles and
detect violations that depend on which filler occupies which role: role–filler
independence in an untrained domain. Note 04 stated that evidence of role binding in a
structure reused across domains is missing; the gap research on animal symbol tests
finds that statement true but open to the false reading that animal role binding is
absent altogether. Following the gap research, this chapter separates within-domain role
binding, which is documented, from cross-domain reuse, which is not. [Marr:A]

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

**Challenges and responses.** The associative target is the equivalence class
[@schusterman1998functional]. The two-level baboon result needs an ordering among classes
and among individuals across classes, which unordered substitutability classes cannot
encode; this is the gap note's inference, as no published exchange was found. [Marr:A]
The serious challenge is internal: Camp questions whether the properties ascribed to
baboon thought establish a language-like medium and argues that formats neither imagistic
nor linguistic have been neglected [@camp2009language; @camp2007thinking]. The data establish
role-sensitive hierarchical structure, not a sentence-like format rather than a tree or
fixed-arity table (Chapter 13). [Marr:A]

**Bearing on domain restriction.** The richest animal role structure lies in its domain of
origin, and no study shows baboons applying the rank-and-kin schema to non-social stimuli.
But in trained animals role binding operates over arbitrary symbols: dolphins
distinguished "take the ball to the hoop" from "take the hoop to the ball" by word order
and understood novel sentences [@herman1984comprehension; @herman1993responses], and a sea
lion learned role-sensitive sign combinations [@gisiner1992sequence] (Chapter 06). The
capacity for role binding is not confined to social content across species, even though
no individual is shown to carry a schema across domains. Domain restriction survives as a
claim about individual organisation and spontaneous use, not about the availability of
role binding. [Marr:A]

**Open problem.** Can baboons or ravens learn an arbitrary two-level ordering faster when
it mirrors their rank-and-kin schema?

## 9. Geometric regularity: from a categorical marker to a graded difference

**Thesis.** The geometric regularity effect was offered as a signature of human
singularity. Note 04 reported the effect as absent in baboons; the gap research on animal
symbol tests revises this, and the chapter follows the revision. The categorical claim no
longer holds: a robust human effect and a graded human advantage remain, but the
non-human evidence is mixed and the diagnostic used to classify it is strained. [Marr:A]

**The original contrast.** Humans of every population tested, including unschooled Himba
adults and kindergartners, detect intruders far more easily among regular quadrilaterals;
baboons showed no such effect after extensive training. A deep visual network captured
the baboon data and a symbolic model of Euclidean properties the human data
[@sablemeyer2021sensitivity]. Dehaene and colleagues generalise this to multiple discrete,
recursively compositional human languages of thought (LoTs) in mathematics, music and
shape [@dehaene2022symbols]; their Logo-like geometric language predicts shape difficulty from
minimum description length, with additive costs for composed shapes
[@sablemeyer2022language] (representational result only). Congenitally blind adults show
the effect in touch, and the symbolic model predicts their performance better than a
visual network [@adriano2025sensitivity]. [Marr:A]

**Crows.** Two carrion crows were above chance on their first quadrilateral trials, with
detection rising with regularity; rewards followed every correct response, the authors
fitted no model, and they conclude that the result challenges "the idea that intuitive
shape geometry is uniquely human", while noting that a larger deviant (75% of vertex distance against 33% for baboons) complicates
comparison [@schmidbauer2025crows]. A re-analysis of the shared data (preprint, not
peer-reviewed) found the network always a significant predictor and the geometric model
never, with geometry explaining almost nothing beyond the network, and no correlation of
either crow with human behaviour [@sablemeyer2025response]. The crow authors link the
result to crows' rudimentary understanding of nested structures [@liao2022recursive], whose associative
reading is disputed [@rey2023associative]. On two birds, easier stimuli and the only model
fit, symbolic geometry in crows is not established. [Marr:A]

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
[@dighierobrecht2026testing]. Networks trained on very large image sets now predict human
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
across domains, tasks and formats. Penn, Holyoak and Povinelli's hypothesis is confirmed
in that cross-domain reuse of role-governed structure has not been shown, and eroded in
that first-order and some higher-order relational capacities, and within-domain role
binding, are not uniquely human. [Marr:C/A]

**The hypothesis.** Penn and colleagues argue that animals approximate only the lower rungs
of a physical symbol system: they represent perceptually grounded first-order relations
but not higher-order, role-governed relations systematically recombinable across domains,
a gap that pervades relational, causal, social, spatial and numerical cognition and is
deeper than language explains. They point to symbolic-connectionist models of the
LISA/DORA family as mechanism [@penn2008darwinsa; @penn2007causal], which implement
role–filler binding by temporal synchrony and discover relational predicates
[@hummel1997distributed; @hummel2003symbolic; @doumas2008theory] (Chapter 08). Premack's
survey of teaching, memory, causal reasoning, planning, deception, transitive inference,
theory of mind and language finds small similarities and large dissimilarities
[@premack2007human]. [Marr:A] Commentators objected that the hypothesis redescribes the
gap [@bermudez2008reinterpretation], that relational language makes the human capacity
operational [@gentner2008relational; @gentner2010bootstrapping], that it neglects parrot
data [@pepperberg2008difficulties], and that infants share many cited limits
[@hallinan2008ontogeny]; the authors replied that it is a representational-level
specification [@penn2008darwinsb]. [Marr:C]

**What the evidence shows.** Relational matching in baboons, crows and parrots
[@fagot2011generalized; @smirnova2015crows; @obozova2015analogical], relational similarity
in chimpanzees and bonobos [@christie2016sensitivity], social role binding (section 8) and
graded geometry in monkeys (section 9) erode the claim that higher-order relational
structure is absent. But no study shows animals binding fillers to roles in a structure
then reused across domains by the same route, and the predisposition to order items for
transitive inference tracks social ecology [@bond2003social; @maclean2008social]. The discontinuity lies in cross-domain reuse
and spontaneous deployment, not in the presence of relational representation. Table 3
sorts the evidence by the sense of restriction. [Marr:A]

**Table 3.** Evidence for and against domain restriction.

| Line | Sense | Evidence | Strength |
|------|-------|----------|----------|
| Task-bound signs | Task | No sign reversal in bees [@howard2019symbolic]; ape relational matching after token training [@thompson1997languagenaive; @thompson2000categorical] | Strong |
| Restricted causal transfer | Task | Trap solutions do not transfer [@seed2006investigating; @seed2009chimpanzees; @martinordas2008tubes] | Strong |
| Social specialisation of inference | Domain | Social species better at transitive inference [@bond2003social; @maclean2008social] | Moderate |
| Inference overridden by biases | Task, domain | Dogs' exclusion masked by social cues [@erdohegyi2007doglogic]; no inference from arbitrary markers [@call2006inferences]; inflexible ape logic [@jones2025contrasting] | Moderate |
| Format restriction | Format | Magnitudes violate the Generality Constraint [@beck2012generality]; numeracy amplifies number bias [@ferrigno2017universal] | Moderate |
| No cross-domain compression | Format, domain | Symmetric space–time interference [@merritt2010monkeys]; weak baboon geometry [@sablemeyer2026comparing] | Moderate |
| Stimulus-category restriction | Domain | Duckling relations only for some stimuli [@langbein2017comment] | Weak |
| Counter: within-domain generality | — | Supramodal number and rule neurons [@nieder2012supramodal; @ditz2020formatdependent; @veit2013abstract]; cross-modal rule transfer in bees [@giurfa2001concepts] | Strong |
| Counter: role binding over arbitrary content | — | Dolphins and a sea lion [@herman1984comprehension; @gisiner1992sequence] | Moderate |
| Counter: quantitative differences | — | Exemplar-dependent transfer [@katz2002mechanisms; @katz2006same]; graded geometry [@li2026continuity] | Moderate |

Shettleworth's mosaic of modular and domain-general processes attempts a reconciliation
[@shettleworth2012modularity], and Rozin's earlier proposal that intelligence evolves by
making dedicated competences accessible to other systems [@rozin1976evolution] states the
idea as an evolutionary hypothesis. [Marr:C] The strongest restriction is the
task-boundness of signs and causal knowledge; the weakest is by stimulus category. No line
shows an individual composing the outputs of different core systems into one structured
representation, the pattern Chapter 07 attributes to a combinatorial medium that
non-humans lack.

**Table 4.** Claim-by-claim assessment.

| Claim | Shows | Does not show | Marr |
|-------|-------|---------------|------|
| Number is abstract and arithmetic | A discrete variable; operations on untrained values | Discrete values; a successor function | A |
| Object-tracking limits | Discrete indexes near three or four in birds and fish | A primate signature independent of one laboratory | A |
| Trained numerals | Tokens as operands; one parrot's ordinal-to-cardinal inference | Bidirectional reference in insects; induction of integers | A |
| Number neurons | Abstraction over modality and format; spontaneity; convergence | Role binding; storage; discrete values | I (A by linking inference) |
| Rule neurons | Operation held apart from operands | Reuse outside the trained task family | A/I |
| Same/different | Relational concepts with transfer | Immunity to perceptual-variability strategies | A |
| Relational matching | Relations between relations in apes, corvids, parrots, trained baboons | Spontaneous use in monkeys; cross-domain reuse | A |
| Transitive inference | Ordered-list representation defeating value transfer | Within-individual cross-format transfer | A |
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
  dominant magnitude system it meets discreteness of variables, not of values. [Marr:A]
- A small-set index system with a ratio-independent limit near three or four is well
  supported in birds and fish but task-dependent and narrowly supported in primates; no
  animal induces a successor function, and bidirectional reference fails in the one
  insect test. [Marr:A]
- Number and rule neurons in primate cortex and in the convergently evolved corvid and
  chick pallium are the strongest implementational evidence for invariant, variable-like
  states; by linking inference they implement a category variable with analog precision
  and an operation separate from its operands, leaving storage and role binding
  unexplained. [Marr:I]
- Transitive inference in monkeys rests on an ordered-list representation and refutes
  associative value transfer; exclusion is widespread, but exclusive disjunction is
  contested because primates largely fail the converse inference. [Marr:A]
- Relations between relations in apes, corvids, parrots and trained baboons, and
  role–filler binding in primate and raven social cognition, erode a categorical version
  of the relational reinterpretation hypothesis. [Marr:A]
- Cross-domain reuse of role-governed structure, cross-apparatus transfer of causal
  knowledge and structured counterfactual inference are undemonstrated in animals, whose
  symbol-like computation is general within a domain and restricted across domains.
  [Marr:C/A]
- The geometric regularity effect survives as a robust, amodal human effect and a graded
  human advantage, not a categorical marker; the crow claim is unsupported by the only
  model fit. [Marr:A]

## Open questions

- Taught count labels one to n, will a parrot or ape produce untrained labels n+1 and n+2
  for sets controlled for area and density, with ratio-independent errors?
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
- Can any animal compute the value of a never-experienced action from a learned causal
  structure that changes between training and test?
- Does a symbolic geometric model explain crow or monkey performance beyond a
  rotation-invariant visual model with the full shape set, and does any non-human species
  show the effect in a non-visual modality?
