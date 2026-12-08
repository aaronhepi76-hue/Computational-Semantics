---
title: "Core knowledge in pre-linguistic infants"
chapter: "05"
status: reviewed
date: 2026-12-07
sources: ["05", "16", "14", "15", "21"]
method: LLM-assisted synthesis, see workflows/chapters.js.
---

# Core knowledge in pre-linguistic infants

## 1. The question, the criteria and the argument

Human infants are the decisive test case for the claim that a mind can compute over
symbol-like primitives before it has a natural language. If discrete indexes, operations
over variables, role-bound event structure or logical operators are present in the first
year, they cannot have been built by language; if they are absent, language or some other
later-developing resource must build them. This chapter asks three questions of each
candidate system in infancy: what is its *format* (discrete or analog), what are its
*signature limits*, and how well does the evidence *replicate*. Animal cognition is
treated in Chapters 03 and 04, bootstrapping in Chapter 07, neural implementation in
Chapter 08, and the camp's format and nativism debates in Chapter 13.

**Format.** Following Chapter 00, three kinds of discreteness are kept apart: discreteness
of *variables* (D1: distinct registers, each with its own role), of *values* (D2: finitely
many differentiated values per register) and of the physical *vehicle* (D3: countable
cells or modules). The analog/digital line is drawn by how a magnitude is decomposed
rather than by continuity [@lewis1971analog; @maley2011analog], and schemes dense
throughout are non-notational [@goodman1968languages]. A code can therefore be a discrete
register (D1) holding an analog value (not D2): the claim that "the approximate number
system is analog" concerns D2, not D1. [Marr:A]

**Method.** Most evidence below comes from the violation-of-expectation (VOE) paradigm, in
which longer looking at an impossible than at a possible outcome is taken to show that the
outcome violated a represented expectation. A recent overview reviews the pupil, gaze,
event-related potential (ERP) and exploration measures added to looking time and the
controls needed before results can be read as evidence about expectations
[@margoni2024violation]. [Marr:C] Two general challenges hang over the method. Haith
argued that "rich interpretation" of looking time is too costly [@haith1998put]; Blumberg
and Adolph argue that because cortical control of eye, head and limb movement emerges
slowly, the looking and reaching used to infer infant cognition may be subcortically
driven [@blumberg2023protracted]. Replies hold that the neural data give no support for a
categorical shift, proposing (beyond existing data, the authors say) that cortical
influence on gaze strengthens gradually [@liu2023evidence], and that multiple pathways
support continuity [@aslin2023multiple]; Blumberg and Adolph answer that neither reply
rebuts the protracted development of cortical motor outflow [@blumberg2023infant]. The
challenge targets an [Marr:I] premise, that looking and reaching are cortically
controlled, on which inferences to the [Marr:C] content attributed to infants rest; it
does not show the content absent, but until answered it raises the bar for content claims
about young infants.

**Framing.** Several infant results below have also been modelled in inference frameworks
that charter section 4.1 excludes; only their representational and behavioural results are
reported, and transitional-probability learning appears only as the target of the
algebraic-rule design (section 7).

**The argument.** Where a domain-specific system (sections 3 to 6) has a diagnosed limit,
the limit marks its format. Discreteness in both senses is clearest in the object-index
system: its pointers are distinct registers that persist when their features are lost
(D1), and, by the linking inference stated in section 3.2, the set of pointers takes one
of a few states and fails catastrophically above them (D2), a reading that
continuous-resource accounts contest. Number and geometry are D1 registers with analog
values. The domain-general claims (sections 7 and 8) are contested, rule learning
empirically and pre-verbal logic representationally. Section 9 treats composition and
external symbols; section 10 weighs the replication record.

**Table 1.** Signatures that diagnose format in the infant literature, each with the foil
it excludes.

| Signature [Marr:A] | What it indicates | Foil it excludes | Infant evidence (section) |
|---|---|---|---|
| Set-size limit independent of ratio | Discrete pointers, fixed number of slots | Ratio-dependent analog decline | Fail 1 vs 4 and 3 vs 6 (3, 4) |
| Ratio limit independent of set size | Analog value in a dedicated register | Exact discrete count | 8 vs 16 but not 8 vs 12 at 6 months (4) |
| Index survives loss of its features | A variable that persists while its values are lost | Holistic storage | Shape change ignored, vanishing noticed (3) |
| Category kept without perceptual identity | Conceptual content bound to an index | Perceptual similarity store | Doll versus ball at 6 months (3) |
| Selective metric sensitivity | A specialised register for some geometric properties | A general-purpose Euclidean representation | Distance and sense, not length or angle (5) |
| *Same* without *different* | A primitive identity detector | General relational algebra | Same learned, different not (7) |

## 2. The architecture of core knowledge

**Thesis.** Human cognition starts from a small number of domain-specific core systems,
each defined by what it represents and by characteristic limits, that persist into
adulthood; the camp disagrees on whether they are perceptual or conceptual and on whether
later flexibility comes mainly from combining them (Spelke) or from building new primitives
out of them (Carey). [Marr:C]

Spelke and Kinzler propose four core systems, for objects, actions (agents), number and
space, and possibly a fifth for social partners; each is domain-specific, task-specific,
shared with other animals, present in infancy, persisting into adulthood and marked by
characteristic limits [@spelke2007core; @kinzler2007core; @spelke2000core]. Spelke's
monograph reorganises the inventory into six domains (objects, places, number, forms,
agents and social beings) and argues that uniquely human knowledge arises by composing the
outputs of separate systems [@spelke2022babies]; her précis places the systems between
perception and explicit concepts [@spelke2024precis]. Core systems are elaborated but not
revised: they persist even when learned theories such as classical and quantum mechanics
contradict them [@carey1996science]. [Marr:C]

Carey distinguishes "core cognition", the output of innate, domain-specific input
analysers with rich conceptual content, from explicit, language-dependent concepts, and
holds that new primitives such as the integer concept are built from core cognition by
Quinian bootstrapping (Chapter 07) [@carey2009origin; @carey2011precis]. She conjectures
that core cognition is iconic in format, calling this "just that, a guess", and treats
logical capacities as independent of core knowledge [@carey2011precis]; she later places
Spelke's core systems on the perceptual side of the perception–cognition divide
[@carey2024role]. [Marr:A] The disagreement matters: if core knowledge is perceptual, the
symbolic structure found in infancy belongs to perceptual working memory; if conceptual,
the infant already has a fragment of a language of thought.

**Comparative anchor.** Sharing with other animals is best tested where experience can be
controlled. Chicks complete partly occluded objects on day 3 without prior experience of
occlusion [@regolin1995perception], choose the screen that could hide an imprinting object
[@chiandetti2011intuitive], and bind colour and shape at the onset of visual experience
[@wood2014newly]; Vallortigara argues that core systems for objects, number and geometry
are found in animals reared with no or very reduced experience [@vallortigara2012core;
@versace2018priors]. [Marr:C] Even there the developmental question is open: chick object
permanence developed without occlusion events but failed with temporally non-smooth
objects, which Prasad and colleagues read as confirming a prediction of temporal learning
models [@prasad2019using], whereas a later preprint from the same laboratory reports
permanence surviving thousands of contrary "teleporting" events [@wood2024object].

*Invisible displacement across species.* Great apes and 19- to 30-month-old children solve
visible and invisible displacement problems at comparable levels [@call2001object;
@barth2006tracking]. Hand-raised corvids reach Piaget's Stage 6 (search after invisible
displacement): all nine Eurasian jays tested [@zucca2007piagetian] and six carrion crows,
with one task exception [@hoffmann2011ontogeny]; magpies [@pollok2000development] and
rooks [@cornero2024object] less clearly (ambiguous Stage 6 evidence in magpies, marked
individual differences in rooks). Stage 6 was also reported in four psittacine species
[@pepperberg1990object]. Dogs pass only when the displacement device ends next to the
target box, suggesting an associative rule ("search near the device"), whereas 18- and
24-month-old children show no such adjacency effect [@collierbaker2004dogs]. [Marr:C/A]
**Challenge.** A critical review finds many such studies unblinded or without associative
controls and concludes that, once these are applied, evidence for understanding invisible
displacement "remains only for great apes" [@jaakkola2014animals]. **Response.**
Pepperberg replies that newer grey-parrot data answer the cueing charge and that the line
between associative and inferential mechanisms is hard to draw [@pepperberg2015reply];
eye-tracking tests in dogs, which avoid the search confound, show that dogs expect an
occluded object to persist, though they do not test an invisible displacement
[@volter2023dogs]. [Marr:C] On the controlled evidence, persistence is shared across
clades, but tracking an object through an invisible displacement is secure only in great
apes. Chapter 04 treats the cross-species object-tracking signature.

**Challenge and response.** Developmental-systems theorists argue that the
nativist–empiricist debate distracts from developmental process, citing spatial
reorientation among their examples [@spencer2009short]. The core-knowledge reply is that
core systems are the start state of learning, not its end [@spelke2007core;
@carey2009origin]; the substantive disputes are addressed system by system below.

*Open problem.* The behavioural record alone does not settle whether core knowledge is
perceptual or conceptual; the test is whether a core representation keeps its signature
limit when it enters an inference outside its input domain.

## 3. Objects: principles, discrete indexes and kinds

### 3.1 Object principles and persistence

**Thesis.** From the first months, infants represent objects as cohesive bodies that
persist when hidden and move on continuous paths, and their earliest physical expectations
are selective. [Marr:C]

Spelke proposed that infants perceive objects as cohesive, bounded bodies that move
rigidly and interact only on contact, rather than by Gestalt similarity; the core object
principles are cohesion, continuity and contact [@spelke1990principles; @spelke2007core].
In the "drawbridge" study, 5-month-olds looked longer when a screen rotated through the
space occupied by a hidden box than when it stopped against it, the first VOE evidence
that infants represent hidden objects as persisting [@baillargeon1985object]. Infants'
early physical reasoning accorded with continuity and solidity but not with gravity and
inertia, which Spelke and colleagues read as growth by enrichment around an unchanging
core [@spelke1992origins]. [Marr:C]

**Challenges.** The event set by event set design was introduced to reinterpret VOE
looking as novelty, familiarity and perceptual processing [@bogartz1997interpreting];
infants looked longer at 180-degree drawbridge rotations even when no box was present,
which Rivera and colleagues attributed to a preference for more motion
[@rivera1999drawbridge]; a perceptual account derives early object persistence from cue
combination [@bremner2015perception]. **Responses.** Baillargeon replied to three such
challenges [@baillargeon1999young]; the VOE overview argues that non-conceptual
interpretations do not adequately explain the findings they target
[@margoni2024violation]; and infants who see a violation selectively explore and test the
violating object, which is hard to reduce to familiarity [@stahl2015observing]. [Marr:C] A
machine target bears on the same question: a video-trained deep-learning model showed
violation-of-expectation effects for object persistence and related probes, but its own
ablations showed that learning depended on object-level representations (object-agnostic
baselines showed severely diminished or absent effects), and ground-truth segmentation
masks supplied the objects and their correspondence across frames [@piloto2022intuitive].
The model therefore presupposes an individuation format rather than learning one; no reply
from core-knowledge theorists was found. [Marr:A] No multi-laboratory replication of the
drawbridge paradigm was found. The status is *contested*: object expectations are well
supported across paradigms, while particular looking-time demonstrations remain open to
perceptual reinterpretation.

### 3.2 Object files as discrete indexes

**Thesis.** The infant object system is built on a small set of discrete indexes, bare
pointers that individuate and track objects, to which features are bound afterwards and at
a cost. This is the clearest case of discrete symbolic structure in infancy: a variable
(the index) persists while its values (features) are bound, changed or lost. [Marr:A]

*The theory.* Object files and Pylyshyn's FINSTs ("fingers of instantiation") were
introduced as discrete indexes that pick out and track individuals by spatiotemporal
continuity, with features bound to each file [@kahneman1992reviewing; @pylyshyn1989role;
@pylyshyn2001visual; @scholl2001objects]; adults track about four to five targets among
identical distractors [@pylyshyn1988tracking]. Leslie and colleagues applied the idea to
infants: an index points to an object without representing its properties, so
*individuation* (assigning an index) is separate from *identification* (using bound
features) [@leslie1998indexing]. [Marr:A]

*The set-size limit.* In manual search, 12- to 14-month-olds represented exactly one, two
and three hidden objects but failed with four, even against two, and their expectations
followed the number of individuals, not total volume [@feigenson2003tracking]. With 1
versus 4, infants failed in both manual search and cracker choice, so they represented
four neither as "exactly 4", "approximately 4", "3" nor even as "a plurality"
[@feigenson2005limits]. In the cracker-choice task, 10- and 12-month-olds crawled to the
larger hidden quantity for 1 versus 2 and 2 versus 3 but failed 3 versus 4, 2 versus 4 and
3 versus 6; when crackers differed in size, total amount rather than number decided the
choice [@feigenson2002representations]. [Marr:A] The failure at 3 versus 6, a 1:2 ratio
that the analog system discriminates at 6 months (section 4), is what makes the limit a
set-size limit rather than a ratio limit. (The cracker study's co-author Marc Hauser was
found in 2012 to have committed research misconduct; this study is not among the works
named [@ori2012findings].)

The limit is not a ceiling on structure. When four objects were spatiotemporally grouped
into two sets of two, infants of about 14 months tracked each set and the number of
individuals in it, a hierarchical set-of-individuals structure over object files
[@feigenson2004infants]. Thirteen-month-olds who saw four *contrasting* objects hidden
kept searching after retrieving two but not three, which Zosh and Feigenson read as
heterogeneity preventing catastrophic forgetting rather than expanding capacity
[@zosh2015array]. Toddlers still fail 1 versus 4 at 18 and 20 months and succeed at 22 to
24 months, when they begin producing plural nouns [@barner2007relation]; for the rhesus
contrast [@barner2008evidence], see Chapter 04. [Marr:A]

*The index without its features.* Gap note 16 supplies the most direct test of the
variable reading. Six-month-olds who saw a disc and a triangle hidden one at a time behind
separate screens did not notice when the first-hidden object changed shape but were
surprised when it vanished: they kept an object representation without its features, and
Kibbe and Leslie state that at this age infants can track up to three hidden objects but
remember the featural identity of only one [@kibbe2011infants]. Nine-month-olds use shape
(not colour) to identify two objects whose locations switch [@kaldy2003identification],
6.5-month-olds store only one object with bound shape when another hiding intervenes
[@kaldy2005memory], and 4-month-olds keep identity or location across occlusion, but not
their binding [@mareschal2003what]. Nine-month-olds' memory for the shape of a probed
object fails when it is one of three hidden objects but not one of two, and 12-month-olds
succeed; Kibbe and Leslie conclude that infant working memory "supports a small number of
featureless object representations that index the current locations of objects", to which
features can be bound only at substantial cost [@kibbe2013object]. When a humanlike doll
and a ball were hidden, 6-month-olds remembered the categorical identity of the
first-hidden object but not its perceptual identity, so an index may carry conceptual
content without perceptual features [@kibbe2019conceptually]. Visual short-term memory
capacity rises from one item in the youngest infants to up to four by 13 months
[@rosssheehy2003development]. [Marr:A]

The index-plus-binding architecture is variable–value binding of the kind role–filler
independence requires: the same index keeps its identity while its bound features change.
The converse half, one feature value bound to different indexes without loss of either,
has not been tested separately in infants. [Marr:A]

*Implementation and the adult bridge.* In adults, inferior intraparietal activity is fixed
at about four objects whatever their complexity, while superior intraparietal and lateral
occipital activity falls as complexity rises [@xu2006dissociable; @xu2009selecting], and
multivariate EEG tracks the number of individuated items whatever the type and number of
their features [@thyer2022storage]. [Marr:A/I] The linking inference is that a load signal
invariant to content but sensitive to the number of individuals is what a set of bare
pointers predicts. In infants, 6-month-olds show a burst of gamma-band EEG over temporal
cortex during occlusion [@kaufman2003representing], right temporal oscillations follow
only a disappearance consistent with continued existence [@kaufman2005oscillatory], and
gamma activity is greater for two occluded objects than for one at 6 to 8 months
[@leung2016oscillatory]. [Marr:I] If this signal indexes maintenance, its rise from one
object to two is the load signature of Table 2, not yet shown to be content-independent.
[Marr:A/I] Two cautions apply: in adults the transient induced gamma response tracks
miniature saccades [@yuvalgreenberg2008transient], and the infant gamma results come from
one group. Chapter 08 develops the implementation.

*Discreteness tested directly* (Table 2). In adults, continuous-resource models challenge
discrete storage [@bays2008dynamic; @vandenberg2012variability;
@schurgin2020psychophysical], and the slot camp replies with guess distributions that
low-precision memories cannot produce [@ngiam2023distinguishing; @adam2017clear] (Chapters
00 and 13). The debate divides *discrete index* from *discrete content*: discrete pointers
could index items whose features are stored with graded precision [@buschman2011neural].
[Marr:A] Only the first three diagnostics have been applied fully to infants.

*Linking inference.* The format reading of this section has two steps. Persistence of an
index after its features are lost is evidence for a discrete variable rather than a stored
percept (D1), so far from one research group. A ratio-independent limit of about three
items with catastrophic failure above it is evidence that the set of indexes takes one of
a few discrete states (D2); in infants this second step rests on the limit alone, because
all-or-none loss has been tested only in adults, where continuous-resource accounts
contest it and the slot reply defends it. The features bound to an index may be graded,
and no claim is made about a discrete physical vehicle (D3). [Marr:A]

**Table 2.** Discreteness diagnostics applied to the infant object system (after gap note
16).

| Diagnostic | Infants | Adults | Status |
|---|---|---|---|
| Ratio-independent catastrophic failure above the limit | Yes: 1 vs 4 [@feigenson2005limits] | Discrete item limit favoured [@luck2013visual] | Replicated across tasks |
| Index survives feature loss | Yes, at 6 months [@kibbe2011infants] | Features fail independently [@fougnie2011object] | One research group in infants |
| Categorical content without percept | Yes, at 6 months [@kibbe2019conceptually] | Not tested in this form | Single study |
| Content-independent load signal | Partial: gamma greater for two objects than one [@leung2016oscillatory] | Yes [@thyer2022storage; @xu2006dissociable] | Infant data from one group |
| All-or-none loss (banded guessing) | Not tested | Yes [@ngiam2023distinguishing; @adam2017clear] | Contested by resource models |

*Format.* Carey's iconic conjecture [@carey2009origin] and Block's view that "object file"
names both iconic perceptual and conceptual working-memory representations
[@block2023border] contrast with Green and Quilty-Dunn's view that object files store
separate features in separate discrete slots with predicate–argument structure
[@green2021object; @quiltydunn2023best]. [Marr:A] Independent failure of features in
adults [@fougnie2011object] and dimension-specific feature stores [@wheeler2002binding]
favour the multiple-slots view; the infant data fit it, but whether features from
different dimensions fail independently in infants is untested (Chapter 13).

*Open problem.* The "index without features" signature has been shown only by one research
group (Leslie, Kibbe and colleagues); a preregistered multi-laboratory replication would
settle whether the infant index is a bare variable with separately stored values.

### 3.3 Kind-based individuation

**Thesis (as amended by the gap research).** Infants first individuate by spatiotemporal
evidence and only later recruit property and kind information, but the later step is
better described as a change in which information infants recruit than as the arrival of a
new representational type, and language is one route to it rather than a precondition.
[Marr:A]

Xu and Carey found that 10-month-olds used spatiotemporal information but not property or
kind contrasts (a duck and a truck emerging alternately from one screen) to establish two
numerically distinct objects, whereas 12-month-olds succeeded with kind contrasts; they
proposed that the earliest sortal (a concept that supplies criteria for individuating and
re-identifying things of a kind) is the general one, *physical object* [@xu1996infants;
@xu1999infants]. Manual search converged: given only property or kind information,
12-month-olds but not 10-month-olds searched for a second object [@vandewalle2000bases].
Twelve-month-olds individuated by cross-kind shape differences but not by colour, size,
pattern or within-kind shape differences, so kind-based individuation is only beginning at
the end of the first year [@xu2004emergence]. Two distinct labels, but not one label, two
tones, two sounds or two emotional expressions, enabled 9-month-olds to individuate two
objects, and Xu proposed that words act as "essence placeholders" for kind concepts
[@xu2002role; @xu2007sortal]. [Marr:A]

**Challenges.** Kind-based individuation is not uniformly late. Ten-month-olds individuate
a human-like from a non-human-like object but not two human-like objects
[@bonatti2002human]; younger infants use featural information in simpler event-monitoring
tasks [@wilcox1998object]; 10-month-olds succeed in a simplified manual search
[@xu2005object] and when two different functions are communicatively demonstrated on
objects emerging one at a time [@futo2010communicative]; Krøjgaard reviews the disputes
[@krojgaard2004review]. In 12-month-olds, an event-related change-detection response was
absent for within-category changes to occluded objects of familiar categories, which the
authors take to show that non-verbal category knowledge, not language, determines what is
packed into object representations [@pomiechowska2021nonverbal]. [Marr:A/I] (Linking
inference: the absent response indexes what the maintained representation encodes.)

**Responses.** Xu and Baker attribute 10-month failures to strong spatiotemporal evidence
overriding property evidence [@xu2005object]. Stavans and colleagues propose that an
object-file system and a physical-reasoning system both bear on individuation, and that
when they disagree infants suffer "catastrophic individuation failures", holding no
expectation about how many objects are present [@stavans2019catastrophic]; priming the
object-file system with object arrays or novel labels let 7- to 13-month-olds detect
violations involving an as-yet-unidentified feature earlier than usual
[@lin2021objectfile]. [Marr:A]

**Comparative evidence and the amended verdict.** In the "tunnel effect", rhesus monkeys
treated a lemon and a kiwi on one smooth trajectory as one object, but as two when a pause
broke spatiotemporal continuity: spatiotemporal information overrides features, as in
adult object files [@flombaum2004dynamic]. Rhesus monkeys individuated objects of
different kinds with perceptual properties held constant, although the authors discuss
possible associative alternatives [@phillips2007evidence], great apes individuated by
property and kind [@mendes2008ape], and young chicks individuated by colour, shape or size
and, with the caveat that property differences cannot be fully excluded, by kind
[@fontanari2011object; @fontanari2014use]. [Marr:A] Following gap note 16, the strong
claim that kind sortals depend on language is not supported, while the weaker claim, that
labels help human infants recruit kind information, survives. The thesis follows from task
dependence: if property and kind contrasts are used at 9 to 10 months in simpler tasks,
after function demonstrations or with labels, 12-month success in the Xu–Carey task cannot
mark the representation's first appearance. [Marr:A] The phenomenon is robust across
laboratories, tasks and species, but its onset is task-dependent and no multi-laboratory
replication of the Xu–Carey paradigm was found. The animal results establish individuation
without language but not sortals with identity conditions, as Mendes and colleagues note
[@mendes2008ape].

*Open problem.* No study tests whether infants or monkeys keep an individual's identity
across a change of kind, the test that would separate sortals from property clusters.

## 4. Number: two core systems, neither with exact symbols above three

**Thesis.** Infants have two number-relevant core systems with opposite signatures
[@feigenson2004core]: an approximate number system (ANS) whose discrimination depends on
ratio, and the object tracking system (OTS) of section 3, whose limit depends on set size.
The ANS is a D1 register with analog values; the OTS is a set of discrete pointers without
a symbol for cardinality. Neither contains discrete symbols for exact numbers above three.
[Marr:A]

*The ANS signature.* With continuous variables controlled, 6-month-olds discriminated 8
from 16 dots but not 8 from 12 [@xu2000large], and 16 from 32 but not 16 from 24
[@xu2005number]; the same 2:1 limit holds at 6 months for sequences of sounds, with acuity
improving later in the first year [@lipton2003origins], and for ratios between quantities
[@mccrink2007ratio]. Newborns, at a mean age of 49 hours, matched auditory sequences to
visual arrays by number at 3:1 (4 vs 12 and 6 vs 18; 15 of 16 infants in each experiment)
but not reliably at 2:1 (p = .071) [@izard2009newborn]. In the same paradigm newborns
succeeded at 3 versus 9 but failed with pairs including 2 (2 vs 6) at the same ratio, a
small–large dissociation already at birth, though with the boundary between 2 and 3; the
authors leave open whether newborns have a separate small-set system limited to two items
or a single system that is non-functional or very imprecise for small numbers
[@coubart2014dissociation]. Nine-month-olds expect 5 + 5 to yield about 10 and 10 − 5 to
yield about 5, approximate arithmetic over ANS magnitudes [@mccrink2004large]. [Marr:A]
The cross-modal match at birth is the strongest evidence that the register is abstract.

*The OTS signature.* The set-size data are those of section 3.2. For small sets, several
habituation studies found that infants tracked continuous extent (contour length, area)
rather than number when the two were dissociated [@clearfield1999number;
@feigenson2002infants], while large-number discrimination survives these controls
[@xu2005number]. Since manual search follows the number of individuals and cracker choice
follows total extent (section 3.2), which quantity the OTS delivers depends on the task.
[Marr:A]

*Neural dissociations.* In 3-month-olds, changes in number engage a right
parietal–prefrontal network distinct from the ventral pathway for object identity
[@izard2008distinct]. In 6- to 7.5-month-olds, a parietal P500 scales with ratio for large
numbers (8 to 32) but not small ones, while an occipito-temporal P400 tracks the cardinal
value of small numbers (1 to 3) but not large ones [@hyde2011neural]. [Marr:I] Linking
inference: two neural signatures whose response profiles reproduce the two behavioural
signatures support two representational formats [Marr:A], provided the components index
the representations rather than attention to small versus large displays; because these
are passive responses, the motor-development challenge of section 1 does not touch them.

*Infant arithmetic.* Five-month-olds looked longer at "1 + 1 = 1" and "2 − 1 = 2" than at
correct outcomes [@wynn1992addition]; replications held when object identity changed
[@simon1995infants] and when objects moved on a rotating tray [@koechlin1997numerical],
but a three-experiment replication found no systematic evidence [@wakeley2000young; reply
in @wynn2000findings], and familiarity-plus-quantity preferences can produce the pattern
[@cohen2002infants]. A meta-analysis of 12 studies (26 samples, 550 infants) found a
summary effect of d = +0.34, probably inflated by moderate publication bias but positive
after correction [@christodoulou2017babies]. [Marr:C] Inside the camp, object-file models
of the scene rather than numerical symbols are held to explain it
[@uller1999representations; @feigenson2004core]: the effect is reliable but small, and on
the camp's own reading its best explanation is the OTS, not number concepts. [Marr:A]

**Challenge: number or continuous magnitude?** A target article argues that the "number
sense" is a sense of magnitude and that infant, adult and animal results can be explained
at least in part by continuous magnitudes [@leibovich2017sense]. **Responses.**
Large-number discrimination survives continuous controls and shows ratio signatures
[@xu2000large; @xu2005number]; newborn cross-modal matching cannot rest on a single visual
magnitude [@izard2009newborn]; and Clarke and Beck argue that the ANS represents numbers,
indeed rationals, not confounded magnitudes [@clarke2021number]. For small sets the
challenge is partly conceded by the camp itself: the OTS is held not to represent number
as such [@feigenson2002infants; @feigenson2002representations]. [Marr:A]

**Comparative note.** The set-size signature appears in chicks and semi-free-ranging
rhesus monkeys, but apes and trained rhesus show only ratio dependence; the rhesus
set-size evidence rests largely on one laboratory's paradigm [@hauser2000spontaneous], and
chicks under another procedure discriminated pairs straddling the small–large boundary (4
vs 6, 4 vs 8), which the authors attribute to a single analog system [@rugani2014small].
The two-system reply is that tasks select systems, the OTS when items are tracked one at a
time, the ANS when attention goes to the collection [@feigenson2004core; @rugani2014small]
(Chapter 04). [Marr:A]

**Format verdict.** The ANS is an analog magnitude code, ratio-limited, imprecise and
cross-modal: it meets D1 (a distinct register with type-specific operations of comparison
and approximate addition and subtraction) but not D2. The OTS is discrete in D2 (one, two
or three pointers) but carries no symbol for cardinality, which is implicit in how many
pointers are active. [Marr:A] On Carey's account the first numeral meanings are built from
enriched parallel individuation together with natural-language set quantification, with
analog magnitudes integrated later [@carey2009origin]; Chapter 07 evaluates the account.

*Open problem.* The newborn number-matching result lacks an independent replication; one
with rate and total duration dissociated would settle whether an abstract numerical
register is present at birth.

## 5. Geometry: places, forms and the reorientation debate

**Thesis.** Young children reorient by a code for the distance and direction of extended
surfaces, analog by inference rather than by a tested signature, and a second system
analyses the shape of forms; both are selective in the metric properties they encode. The
geometric case supports specialised computation over metric primitives more securely than
it supports strict encapsulation, and the claim that language combines geometric and
landmark information online in adults has not generalised beyond its original conditions.
[Marr:A]

*Places.* Disoriented 18- to 24-month-olds in a rectangular room searched the correct
corner and its geometric equivalent equally often, ignoring a distinctive coloured wall
that adults used; Hermer and Spelke concluded that the young child's reorientation system,
like the rat's, is impervious to non-geometric information [@hermer1994geometric;
@hermer1996modularity; @cheng1986purely]. Children reorient by the three-dimensional
layout of extended surfaces, not by two-dimensional floor patterns, and use arrays of
discrete objects as beacons rather than as a geometric frame [@lee2006reorientation;
@lee2011young]. Two-year-olds in fragmented rhombic and rectangular arenas reorient by
surface distances and directions (sense) but not by surface lengths or corner angles: the
navigation system encodes some, not all, Euclidean properties [@lee2012navigation].
[Marr:A]

*Forms.* A second core geometric system analyses visual forms by size-invariant shape
(length ratios and angles) but is insensitive to sense (mirror images); preschoolers
recruit either the layout system (distance) or the form system (angle) to read the same
abstract map but show no integration of the two [@spelke2010beyond; @dillon2013core;
@izard2022visual]. [Marr:A] Unschooled Mundurukú children and adults used points, lines,
parallelism and right angles to pick out deviant figures and used maps to locate hidden
objects [@dehaene2006core], and estimated planar triangle angles summing to about 180
degrees [@izard2011flexible]; both are single-group demonstrations. [Marr:C]

**Challenges to encapsulation.** Toddlers use metric geometry to reorient, but not through
a module impenetrable to landmark information [@learmonth2001toddlers]; children use a
landmark in a large space but not a small one [@learmonth2002children]; and Newcombe and
colleagues doubt a geometric module [@newcombe2010young; @twyman2010five]. Cross-species
reviews propose a modified concept of modularity [@cheng2005geometric] and conclude that
no current theory accounts for all reorientation findings [@cheng2013years]. [Marr:A]
**Response.** Spelke and colleagues reframe the claim as two systems, layout geometry for
reorientation and beacons for landmark search, with selective use of distance and sense
[@lee2006reorientation; @lee2012navigation; @spelke2010beyond]. Chapter 03 treats the
animal evidence.

**Language as the combiner.** Adults engaged in verbal but not rhythm shadowing reoriented
like children and rats, remembering geometric and landmark information but failing to
conjoin them [@hermervazquez1999sources]. The result has not generalised: it appeared only
under incidental learning, a spatial secondary task impeded feature use at least as much,
and there was no impairment in a larger room [@ratliff2008language; @hupbach2007spatial].
Gap note 15 adds two results against the adult claim: in a small lesion series, people
with severe agrammatic or global aphasia integrated landmark and geometry like controls,
even under a concurrent verbal task [@bek2010language], and in healthy adults shadowing
disrupted reorientation only when instructions were unclear and extraneous visual
information was present, with prose and non-word syllables having similar effects
[@bek2013dual]. [Marr:A] The strong claim, language as the online combiner in adults, is
therefore not supported, and the original result is *contested*. For reasoning, the
evidence that capacities survive aphasia is thinner and does not extend to reasoning in
general. Two men with severe agrammatic aphasia performed like 40 age-matched controls on
rule induction and above age norms on matrix reasoning, but no purely deductive task was
given to them, and the authors note that their aphasia component has only two participants
[@kean2026evidence]. Among 107 left-hemisphere stroke patients, by contrast, those with
aphasia were disproportionately impaired on the relational items of Raven's matrices, with
left temporal and inferior parietal lesions [@baldo2010relational], so the two results
disagree about one task family in different samples, two selected cases against a group;
Kean and colleagues reply that dissociations weigh more than associations, because stroke
damage does not respect functional boundaries between neighbouring language and cognitive
areas [@kean2026evidence]. Stroke patients' card-sorting scores track their language
comprehension and naming, with those whose language deficits are most profound especially
impaired [@baldo2005problem; @baldo2015impaired]. That these deficits reflect verbal
working memory or inner speech is the authors' suggestion [@baldo2015impaired], not a
tested account, and the reply from accounts that put a language of thought first is that,
in 80 patients, loss of fluid intelligence tracked damage to the domain-general
multiple-demand network rather than to language regions [@woolgar2018fluid] (Chapter 07,
section 5). [Marr:A/I]

A developmental version survives in weakened form. Four-year-olds who heard an expression
making the red wall task-relevant ("The red wall can help you get the sticker"), with no
"left" or "right", switched from failure to success, whereas "Look at the pretty red wall"
did not help [@shusterman2011cognitive]. Because a non-spatial expression worked, the
result is better read as language signalling relevance than as language supplying a
combinatorial format. Nicaraguan signers with richer spatial language search better
[@pyers2010evidence], which bears on language building spatial representations over
development rather than running them online. [Marr:A] Chapter 07 weighs the
language–thought relation.

**Format.** The place system represents metric distance and direction of surfaces,
continuous quantities in an analog code, and is limited in what it combines with; the form
system codes shape relations [@spelke2010beyond; @spelke2022babies]. The analog reading
rests on what is encoded and on the parallel with animal reorientation (Chapter 03); no
format diagnostic such as a ratio signature has been applied to the child place system in
the work reviewed here, and neither system shows D2 discreteness. The symbolic claim in
this domain is about distinct registers with specialised operations (D1) and about their
encapsulation and later combination, not about a discrete geometric vocabulary. [Marr:A]

*Open problem.* No reorientation data for pre-walking infants were found; would a
looking-time or anticipatory-gaze task under 12 months show the same selectivity for
distance and sense?

## 6. Agents, event roles and social partners

**Thesis.** Infants represent the goal of an agent's action and expect agents to act
efficiently, and one study finds abstract agent and patient roles in social events at 7
months, while a role-reversal effect for non-social launching events has failed to
replicate, a failure its replicators attribute mainly to the paradigm; the replication
record supports caution about the goal-encoding demonstrations, and multi-laboratory tests
have failed to support some higher-level social claims. [Marr:C/A]

*Goals and efficiency.* Six- and 9-month-olds habituated to a hand reaching for one of two
toys looked longer, after the toys swapped places, when the hand grasped the new toy than
when it took a new path to the old toy, but not for an inanimate rod or claw
[@woodward1998infants]. Twelve-month-olds habituated to a disc that jumped a barrier
expected, once the barrier was removed, the straight-line approach [@gergely1995taking],
and goal attribution extends to featureless agents [@csibra1999goal] and biomechanically
impossible actions [@southgate2008infants]. Gergely and Csibra propose a non-mentalistic
"teleological stance" relating action, goal and situational constraints through a
principle of efficient action [@gergely2003teleological]. Five-month-olds attribute goals
to a self-propelled box [@luo2005selfpropelled]; 6-month-olds expect agents to minimise
action cost [@liu2017six]; and 10-month-olds infer that an agent values more the goal it
pays more to reach, generalising cost across height, width and incline, which the authors
take to implicate an abstract variable such as force, work or effort [@liu2017ten].
[Marr:A]

*Event roles.* Seven-month-olds (N = 143) shown different interactions in which A acted on
B showed surprise in habituation and pupillometry when the roles reversed. The authors
infer an abstract agent/patient structure that generalises across event types, the kind of
thematic-role structure they say a propositional language of thought implies, and a
combinatorial capacity [@papeo2024abstract]. A commissioned dispatch (not peer reviewed)
reports that the effects disappeared when the two individuals stood back to back without
interacting and calls the findings "decisive evidence that acquiring a natural language is
not necessary for developing abstract and structured thoughts about the world"; its full
text raises no methodological caveat and does not mention replication, the single-study
status or non-social events; its open questions (roles in non-human primates, adult-like
properties of the infant language of thought, a perceptual origin for role extraction) are
framed as questions for further work, not as challenges [@hafri2024cognitive]. As
commissioned commentary it is an endorsement, not independent evidence. A cross-population
review finds strong support for abstract Agent and Patient categories; clear evidence that
Goal and Recipient are abstract, but mixed evidence on whether they form one category or
two; and no clear evidence of abstraction for Instrument [@rissman2019thematic]. [Marr:A]
The 7-month result is a single study and was shown only for social interactions. For
non-social causal events the evidence is inconsistent. In the secondary accounts available
(the 1987 paper itself was not read), Leslie and Keeble habituated 6-month-olds to a
launching event (one object setting another in motion) or to the same event with a
temporal gap at contact, and found more dishabituation to the reversed launch than to the
reversed gap event, which they read as a reversal of agent and patient roles, a reading
Meewis and colleagues say was developed to explain the results rather than directly
validated [@leslie1987infants; @meewis2024search]. Meewis and colleagues could not
replicate it [@meewis2026evidence]. In the submitted version of their study (the published
text was not available to this review, and its figures may differ), 53 of 68
six-month-olds tested were analysed; there was no event-by-test interaction (χ² = 2.08, p
= .149), and infants dishabituated to all four test events. In 39 adults and 11 Guinea
baboons trained to classify the events, the authors report no deficit specific to the
reversed launch, the effect the role-reversal reading predicts. Adults classified mirrored
events better than reversed ones overall (91.0% versus 73.9%), with no event-by-test
interaction (χ² = 2.12, p = .145). The baboons did show an event-by-test interaction (χ² =
9.72, p = .002). On reversed events their accuracy on the launch was lower than on the gap
event by a borderline margin (60.7% versus 66.4%, z = −1.96, p = .050), which the authors
report as equal performance; on mirrored events the launch was classified better than the
gap event (60.1% versus 52.8%, z = 2.45, p = .014), so the mirrored gap event, not the
reversed launch, was classified least accurately [@meewis2024search]. [Marr:C] They
count two earlier non-replications. Bélanger and Desrochers' abstract reports that 6-month-olds recognise
causality in a direct launching event [@belanger2001infants], and Meewis and colleagues
report that the study did not reproduce the launch-versus-gap reversal difference
[@meewis2024search]; Kominsky and Carey found 7- to 8-month-olds insensitive to an
agent–patient reversal in triggering events and read this, from the core-knowledge side,
as infants not construing triggering events as causal (they argue that infants likely
represent several independent causal event schemas), not as a failure with launching
events [@kominsky2024infants]. [Marr:A] Meewis and colleagues read their null mainly
against the paradigm rather than the capacity: citing their adult null and Papeo et al.'s
positive result from another paradigm, they conclude that "it seems more likely that there
is an issue with the role reversal method itself" and that their study alone cannot decide
whether agent and patient are represented without language [@meewis2024search]. [Marr:A]
The null does not test Papeo et al.'s posture and position cues, so, on the replicators'
own account, the two results do not conflict. On their reading, which rests on the adult
null, it tells against the launching paradigm rather than showing that infants lack role
representations for launching events; on any reading it removes the launching evidence and
leaves the extension of abstract roles to non-social events without consistent support.

*Social partners.* Young infants prefer to look at native-language speakers, older infants
accept toys from them and preschoolers choose them as friends, with accent sufficing
[@kinzler2007native]. [Marr:C] Visually naive chicks prefer self-propelled over
contact-launched objects [@mascalzoni2010innate; @rosasalva2015roots], a comparative
anchor for an agent system.

**The replication record.** In a dataset of 30 nine-month-olds tested after Woodward
(1998), looking times and gaze reflected mainly the familiar path of the hand regardless
of the target toy, while seven teams' analyses of the same infants' pupil dilation
diverged, two finding no significant effects [@sirois2023pupil]. A two-laboratory
replication of goal-based anticipation (after Cannon and Woodward, 2012) found that
infants anticipate paths, not goals [@ganglmayer2019infants]. ManyBabies 4 (37
laboratories, 567 included infants aged 5.5 to 10.5 months) found no preference for
helpers over hinderers, 49.34 percent choosing the helper [@lucca2025infants], contrary to
the original report [@hamlin2007social]; the ManyBabies 4 report's later correction notice
concerns only an exploratory analysis and alters no conclusion [@lucca2025infants]. For
implicit false belief, a preregistered adult replication of four anticipatory-looking
tasks reliably replicated only one, which failed once confounds were removed
[@kulke2018implicit]; a two-laboratory direct replication with 160 two-year-olds found no
action anticipation even when belief was irrelevant, so the paradigm cannot assess false
belief at that age, and the authors draw no conclusion about its presence or absence
[@kampis2021twolab]; and ManyBabies 2 found knowledge-based anticipation in adults but not
as predicted in toddlers [@schuwerk2025action] (preprint). [Marr:C] **Response.**
Baillargeon, Buttelmann and Southgate give methodological and theoretical reasons why
failed replications of early false-belief findings may not undercut the original claims
[@baillargeon2018interpreting]; violation-of-expectation false-belief findings
[@onishi2005infants] use a different measure, so the anticipatory-looking failures bear on
them only indirectly. No multi-laboratory replication of the rational-action paradigm
[@gergely1995taking] was found.

**Format.** No Table 1 diagnostic has been applied to the agent system. The generalised
cost variable is a candidate D1 register with a magnitude value, though one variable has
not been distinguished from three learned similarities; agent and patient, if the 7-month
result holds, are distinct role registers whose fillers change across events. [Marr:A]

*Open problem.* Does the 7-month agent/patient structure extend to non-social causal
events in a paradigm other than launching reversal, whose effect has not replicated, and
does goal encoding survive a multi-laboratory replication with path and goal manipulated
orthogonally?

## 7. Algebraic rule learning: design, meta-analytic profile and replication failure

**Thesis.** The 1999 rule-learning design was the strongest behavioural argument that
pre-verbal infants compute operations over variables. Its logic stands and the published
literature is positive, but the effect failed a close four-lab replication, a
30-laboratory registered replication and a one-laboratory follow-up to 18 months, and no
reply by the original authors has been located. What survives is neural evidence of
identity detection from birth and three single studies, each awaiting independent
replication: one EEG study of label–structure binding, whose canonical-order effect its
authors replicated within the study, and two behavioural studies, of a hierarchical
repetition pattern and of a rule over *same* but not *different*. All rest
on identity relations, and none decides between a variable-based rule and an identity
detector. [Marr:A]

*The design and its target.* Marcus and colleagues familiarised 7-month-olds for about two
minutes with ABA or ABB syllable strings (*ga ti ga* versus *ga ti ti*); at test, infants
attended longer to strings of entirely new syllables with the unfamiliar structure
[@marcus1999rule]. [Marr:A] The target was the transitional-probability account of infant
segmentation [@saffran1996statistical]: new test syllables carry no learned transition
statistics, so generalisation requires a rule stated over variables. Replies that simple
recurrent or auto-associative networks could fit the data [@seidenberg1999infants;
@altmann1999rule] were answered by Marcus: the successful models built in an identity or
variable-like representation, or relied on pre-training, and so smuggled in the operation
at issue [@marcus1999reply; @marcus2001algebraic]. [Marr:A]

*Extensions.* Infants learn repetition rules from speech more readily than from tones or
animal sounds, and from non-speech more readily after hearing the rule in speech
[@marcus2007infant]; they learned rules over pictures of dog breeds [@saffran2007dog].
Visual rule learning was fragile: 8-month-olds habituated to ABB distinguished it from ABA
but not from AAB, and ABA was not learned at 8 or 11 months [@johnson2009abstract];
5-month-olds learned from multimodal but not unimodal input [@frank2009information].
Twelve-month-old bilinguals learned two structures, each predicting a different screen
location, whereas monolinguals learned one [@kovacs2009flexible]. Seven-month-olds (14
analysed per experiment) learned a "repetition pattern of repetition patterns", but only
when the word structure had adjacent repetitions (p = .044; 12 of 14 infants looked longer
at inconsistent items; no discrimination with non-adjacent ones; joint analysis marginal,
p = .0502); the authors describe "hierarchical, embedded patterns based on identity
relations" and leave open which sentence-level pattern infants learned
[@kovacs2014hierarchical]. [Marr:A]

*Neural evidence.* Newborns studied with near-infrared spectroscopy respond more to
adjacent-repetition (ABB) syllable sequences than to random ABC sequences, with responses
growing over exposure, but do not discriminate non-adjacent ABA from ABC
[@gervain2008neonate]; they encode both the identity and the sequential position of the
repetition [@gervain2012binding], and they discriminate AAB from ABC tone sequences with a
decreasing rather than increasing response [@nallet2023neonate]. [Marr:I] Linking
inference: because the sequences use many different syllables, a response separating ABB
from ABC tracks the repetition relation, not particular tokens; that licenses an identity
detector [Marr:A], not a rule over variables. High-density EEG with 5-month-olds (150
tested across three experiments, 32 to 34 analysed in each) showed that after brief
pairing of ABA or AAB structures with arbitrary pictures (a fish, a lion), infants
expected the structure-appropriate picture for new words and, in one experiment of 34
infants, generalised to the reversed order, picture before structure, which the authors
read as a bidirectional symbol–referent mapping over abstract variables, "beyond
conditioned associations" [@kabdebon2019symbolic]. [Marr:A/I] The authors concede that
earlier discrimination results could be passed by "a mere detector of immediate
repetition" and aim to show that the detected structure is recoded into "a unitary mental
variable" that can be labelled; their structure categories are defined by the position of
a repetition [@kabdebon2019symbolic]. Linking inference: an expectation that generalises
to new tokens and to the reversed direction is what a bidirectional mapping between a
label and a structure predicts and a unidirectional association does not [Marr:A]; it
does not show how the structure itself is computed. Within the study, experiment 2 (34
infants analysed for the visual label) replicated experiment 1's congruency effect on the
same spatiotemporal cluster (t(33) = 2.06, one-tailed P = .024; no condition × experiment
interaction), but the reversed-order result was tested in experiment 3 alone
[@kabdebon2019symbolic]. The study has not been independently replicated and is one of
three single studies weighed at the end of this section.

*Meta-analytic profile.* A meta-analysis of 20 reports (63 experiments, 1,318 infants)
reported an overall effect of g = 0.25 (p = .002), with learning most likely from
meaningful, communicative or familiar signals [@rabagliati2019profile;
@ferguson2016communicative]. [Marr:C]

*Replication failure.* A close, preregistered four-lab replication with 96
seven-month-olds, the original stimuli and the head-turn preference procedure found no
difference in looking to consistent and inconsistent test items [@geambasu2023robustness].
ManyBabies 3, a registered-report conceptual replication in 30 laboratories (31 samples;
839 infants tested, 650 analysed; 5 to 12 months), found no rule-learning effect (p =
.738), with Bayes factors favouring the null for the rule-learning term (BF01 = 29.72) and
for its moderation by age, multilingualism and procedure (BF01 from 9.1 to 30.41); the
effect did not differ from zero in 30 of 31 samples, and the 19 infants whose age,
language and procedure matched the original design showed no rule learning (p = .51)
[@visser2026manybabies]. A preregistered follow-up retested one ManyBabies 3 laboratory's
infants about six months later with the same eye-tracking task: with 74 infants at each
occasion (5 to 12, then 11 to 18 months), its estimation analyses (posterior medians with
89% credible intervals rather than Bayes factors, a departure from its preregistered
frequentist models) gave no evidence of rule learning at either occasion and no clear
stability of individual scores; only the second occasion is new data, extending the null
to 18 months [@wagner2026stability]. A different 2009 Kovács–Mehler paper, on bilingual
cognitive gains, also failed a close multi-centre replication [@spit2023robustness].
[Marr:C]

The ManyBabies 3 authors answer stimulus-based defences: their syllables differed from the
originals in five ways (natural rather than synthesised speech and acoustic controls among
them), but a symbolic rule should generalise over any discriminable tokens, the four-lab
replication failed with the original stimuli, and one participating laboratory found no
effect even with four minutes of familiarisation. They concede that "some unidentified
property of our stimuli or design" cannot be ruled out, and state that the null challenges
the claim that infants learn abstract rules but does not resolve whether rule learning can
be explained by network models without symbolic representations [@visser2026manybabies].
[Marr:A] No published reply by Marcus or his co-authors to either replication was located
in a search on 7 December 2026; S. P. Johnson, Marcus's co-author on later rule-learning
studies [@marcus2007infant; @johnson2009abstract], is among the ManyBabies 3 authors; that
is co-authorship of the consortium report, not a separate statement of position.

**Responses available to the camp.** Neural sensitivity to repetition structure
[@gervain2008neonate; @kabdebon2019symbolic] and dependence on communicative framing
[@rabagliati2019profile] do not restore the behavioural effect: the meta-analysis pooled
the literature the registered replications tested, and ManyBabies 3 found no moderation by
procedure. The replicating authors leave two positions open, that infants can make the
abstraction but this task is not a sensitive or reliable assay of it [@wagner2026stability]
and that an unidentified stimulus or design property impeded infants' rule learning
[@visser2026manybabies]; these are concessions by the replicating teams, not replies by
the camp, and neither restores the effect.

**Internal debate: variables or perceptual primitives?** Marcus holds that infant rule
learning implements operations over variables [@marcus1999rule; @marcus2001algebraic].
Endress and colleagues argue that much of it reflects perceptual primitives, an identity
detector and edge-based positional codes, which explains why ABB is easier than ABA
[@endress2009perceptual; @pena2002signal]; their tone-grammar evidence comes from adults
[@endress2007perceptual]. Seven- and 12-month-olds learned a rule predicated on *same* but
not one predicated on *different*, and 14-month-olds' match- and non-match-to-sample
performance suggested reliance on *same* only [@hochmann2018infants;
@hochmann2016infants]. Ferry, Hespos and Gentner failed to replicate single-exemplar
same/different generalisation at 7 and 9 months but found it with four exemplars, with
signatures of analogical comparison [@ferry2015prelinguistic]. [Marr:A] *Same* without
*different*, the adjacent-over-non-adjacent asymmetry from birth and the speech advantage
fit an identity primitive better than a general algebra.

*What remains.* With the behavioural effect not replicating, the strongest remaining
infant evidence for operations over variables is three single studies, with no independent
replication of any located among their citing works (checked by title on 7 December 2026):
the 5-month label–structure mapping in EEG, which on its authors' reading goes beyond a
conditioned association, whose canonical-order effect was replicated within the study
(experiment 2) and whose reversed-order result rests on one experiment of 34 infants
[@kabdebon2019symbolic] [Marr:A/I]; the 7-month repetition pattern of repetition
patterns, with 14 infants per experiment and adjacent repetitions only
[@kovacs2014hierarchical] [Marr:A]; and the rule over *same* but not *different* at 7 and
12 months [@hochmann2018infants] [Marr:A]. Two of the three are behavioural (looking time
and anticipatory looking), so the remaining evidence is not only neural. All three rest on
identity relations, so none settles whether a rule over variables or identity-based
perceptual primitives is at work [@endress2009perceptual]. [Marr:A]

*Open problem.* Would neural measures in a preregistered multi-laboratory study show
generalisation where looking times failed, would the three remaining single studies (the
5-month label–structure mapping, the 7-month hierarchical repetition pattern and the
*same*-only rule) replicate independently, and would a non-identity rule (AB-then-BA with
new tokens) dissociate an identity detector from a variable-based rule?

## 8. Pre-verbal logic: disjunctive inference or minimal models?

**Thesis.** Whether pre-verbal infants reason by the disjunctive syllogism (A or B; not A;
therefore B) is a live debate inside the symbolic camp. Both sides accept that infants
update discrete object models; they disagree on whether the update uses explicit negation
and disjunction operators or a single model that is revised. The dispute is at the
algorithmic level. [Marr:A]

**The case for early logic.** Twelve- and 19-month-olds shown scenes in which an object's
identity was ambiguous between two (a snake or a ball scooped into a cup) and then
resolved by elimination looked longer at outcomes inconsistent with the disjunctive
syllogism, and at the moment of potential deduction their pupils dilated and their gaze
moved to the ambiguous object, with oculomotor markers resembling adults'
[@cesanaarlotti2018precursors]. Fourteen-month-olds used a disjunctive inference about a
hidden object's identity to evaluate an agent's reaching [@cesanaarlotti2020infants], and
10-month-olds inferred by elimination which of two faces matched a voice, with a pupillary
response at the inference point [@ekramnia2021disjunctive]. Seventeen-month-olds, but not
16- or 14-month-olds, map a novel word to a novel rather than a familiar object
[@halberda2003development], and in children and adults the familiar object is inspected
and rejected before the novel one is selected, the gaze profile of a disjunctive syllogism
[@halberda2006dax]. Quilty-Dunn, Porot and Mandelbaum list logical operators among the
language-of-thought properties supported by infant and animal reasoning
[@quiltydunn2023best]. [Marr:A]

**The case against.** In a two-cup search task 23-month-olds approached the non-empty
location, but in a four-cup version that separates the disjunctive syllogism from "avoid
the empty cup" strategies, 3- to 5-year-olds succeeded and 2.5-year-olds did not
[@mody2016emergence]. In two exclusion paradigms, a two-cup task adapted from comparative
work (Chapter 04) and a blicket-detector task (a box that activates only for some
objects), infants failed at 15 months, succeeded fragilely at 17 months and robustly by
about 20 months; Feiman, Mody and Carey propose a leaner "1-to-1 mapping" account, a
mapping between working-memory object models and the visible objects without negation or
disjunction, which their data favour for the 12-month-old results, while treating the
masking of earlier competence by task demands as an open alternative
[@feiman2022development]. A follow-up to Mody and Carey replicated the original condition
but, in a new condition that defeats simpler strategies, found success only at 5 years,
with younger children behaving as if "or" were inclusive [@gautam2021young]. Leahy and
Carey distinguish *modal* representations, which mark a possibility symbolically, from
*minimal* representations, which encode no modal status, and argue that infant successes
can be minimal [@leahy2020acquisition]; 3-year-olds choosing between a singleton and a
pair behave as if they build one overly specific model [@leahy2022minimal]. Carey
concludes that there is no good evidence for non-linguistic deductive reasoning with the
disjunctive syllogism and that animals and pre-linguistic children "probably do not make
logical inferences", while granting that some non-linguistic systems show several
language-of-thought features [@carey2023nonlinguistic]; a preprint comment offers an
object-tracking account of the 2018 gaze data [@jasbi2019comment]. Most 4-year-olds, but
no 2-year-olds or great apes, prepared for two mutually exclusive outcomes on the first
trial by covering both exits of an inverted-Y tube; some apes and 2-year-olds later passed
by trial and error [@redshaw2016children]. [Marr:A]

**The methodological middle.** Five ancillary demands, among them action planning and
working memory, can mask possibility reasoning in common tasks [@turankucuk2026ancillary];
3-year-olds pass some modal tasks when they control the outcome
[@baumann2026understanding] and a new disjunctive-syllogism task [@alderete2025three]
(preprint). These narrow the gap from above but not to the first year. [Marr:C]

**Table 3.** What the two accounts predict.

| Observation | Logical operators (disjunction, negation) | Minimal model / 1-to-1 mapping |
|---|---|---|
| Looking at illogical outcome, 12 to 19 months | Predicted | Predicted (model mismatch) |
| Pupil dilation and gaze shift at the deduction point | Predicted | Predicted if model updating is effortful |
| Failure of exclusion in search at 15 months, success at 20 | Requires a performance account | Predicted (search needs more than one model) |
| Four-cup success only from 3 years; exclusive "or" at 5 | Requires a performance account | Predicted |
| Covering both exits only from 4 years | Requires a performance account | Predicted (needs modal marking) |
| Success in scenes where the two accounts make different looking predictions | Predicted | Not predicted |

The debate is live because the first-year looking and pupil observations are predicted by
both accounts; Feiman and colleagues make this argument for the 12-month-old results of
Cesana-Arlotti et al. [@feiman2022development], and no analysis was found of the 10-month
voice–face result under the minimal account, although its authors ran three control
experiments for alternative explanations [@ekramnia2021disjunctive]. The search data are
predicted by the minimal account without further assumptions, while the logical account
needs a theory of masked competence. The decisive test, the last row, has not been run:
Feiman and colleagues propose a scene in which the two accounts predict different looking
outcomes [@feiman2022development]. No independent replication of Cesana-Arlotti et al.
(2018) was found.

*Open problem.* Do 12-month-olds pass Cesana-Arlotti scenes in which the two accounts
predict different looking outcomes, and does first success with *different* (the negation
of *same*, section 7) coincide with exclusion by negation at 17 to 20 months?

## 9. Composition and external symbols before language production

### 9.1 Composition

**Thesis.** Infants can compose representations from two core systems before they produce
language, but every demonstration so far uses words as input, so what has been shown is
composition triggered by language comprehension, not composition without language.
[Marr:A]

Twelve-month-olds taught two novel quantity words (*mize* for one, *padu* for two) looked
to the named set on hearing a novel combination such as "padu duck": they composed kind
and quantity concepts online [@pomiechowska2024early]. With abstract event roles
[@papeo2024abstract], hierarchical repetition patterns [@kovacs2014hierarchical], abstract
*same* [@hochmann2018infants] and object files as pointers with bound features
[@green2021object], this is the strongest current case that infant representations have
language-of-thought structure [@quiltydunn2023best; @quiltydunn2020perceptual], although
the kind-by-quantity, event-role, hierarchical-repetition and *same* results are each
single studies, the last two resting on identity relations (section 7), and the
index-without-features result comes from one research group (section 10). [Marr:A] Against
it stands Spelke's view that core systems are encapsulated and combined by language as a
domain-general combinatorial medium [@spelke2003makes; @spelke2022babies]. The online
version of that view fails for adult reorientation (section 5); the developmental version
is untouched by the kind-by-quantity result, because its input was verbal (Chapter 07).

### 9.2 Words, pictures and scale models as symbols

**Thesis.** Infants treat external tokens as symbols in steps: words act on categories
from 3 to 4 months, word–picture–object mappings are referential by 15 to 24 months,
language updates representations of absent objects at about 22 months, and scale models
are used as symbols at about 3 years. [Marr:A] Gap note 21 supplies three criteria that
separate symbolic from associative construal: extension of a token to a kind, reference to
the depicted object rather than the token, and dual representation of a token as both
object and sign. Chapter 07 treats these findings as the precondition for bootstrapping.

*Words as invitations to categories.* In 12- to 13-month-olds, novel nouns and adjectives
focused attention on object categories [@waxman1995words]. At 6 and 12 months a novel
word, but not a tone sequence, supported object categorisation [@fulkerson2007words], and
of forty-six 3- to 4-month-olds, those who heard a labelling phrase categorised and those
who heard tones did not [@ferry2010categorization]. Lemur vocalisations also supported
categorisation at 3 to 4 months but backward speech did not, and by 6 months only human
vocalisations did [@ferry2013nonhuman; @perszyk2016listening]; hearing 4-month-olds
categorised when a woman signed, but not when she only pointed and gazed
[@novack2021sign]. Waxman and colleagues argue that early word learning entails reference,
not mere association [@waxman2009early; @perszyk2018linking]; label effects on
individuation (section 3.3) and label–structure binding (section 7) fit that view.
[Marr:A] **Challenge.** Sloutsky and Robinson argue that some early label effects may stem
from familiarity with speech and from auditory input affecting visual attention
[@sloutsky2008role]. **Response.** The controls above (tones at the ages tested, unfamiliar
lemur calls, backward speech, silent sign against pointing and gaze alone) tell against
that account [@ferry2010categorization;
@fulkerson2007words; @ferry2013nonhuman; @novack2021sign], and Ferguson and Waxman review
the attentional alternatives [@ferguson2017linking]. The positive findings come mainly
from one research group, however, and lack a multi-laboratory replication. Relational
labels did not help 12-month-olds abstract *same* and *different* [@anderson2022evidence],
and most 2- and 3-year-olds who produce "same" and "different" do not comprehend them
until about 4 [@hochmann2026hard] (preprint). These results fit Carey's claim that early
words act as placeholders whose meanings are filled later, and they limit claims that
early labels construct relational concepts.

*Early comprehension.* With untrained words, 6- to 9-month-olds looked at named pictures
above chance [@bergelson2012months], a result the authors replicated and extended
[@bergelson2015early; @bergelson2017nature; see also @tincoff1999beginnings]; a Norwegian
replication found no comprehension at 6 to 9 months in planned analyses
[@kartushina2019word], so cross-linguistic onset is open. Five-month-olds in an
English-speaking environment detected the tight-fit versus loose-fit distinction that
Korean marks and English does not [@hespos2004conceptual]: the conceptual base precedes
the words that later select from it. [Marr:A]

*Pictures and models.* Nine-month-olds manually explore depicted objects, although they
discriminate objects from pictures, and by 19 months pointing replaces grasping
[@deloache1998grasping]. Eighteen- and 24-month-olds who learned a word from a picture
took it to refer to the real object [@preissler2004pictures], and many 15- to
24-month-olds extended a word learned from a picture book to the real object; when the
object's colour differed from the picture's, however, no age group made a consistent
referential choice and only 24-month-olds extended the word reliably [@ganea2009toddlers].
Two-year-olds construe pictures both as representations and as objects
[@preissler2007twoyearolds]; low-functioning children with autism, unlike controls matched
on receptive language, mapped the word onto the picture, which Preissler reads as
association without symbolic construal [@preissler2008associative]. The contrast shows
that the reference criterion discriminates. Three-year-olds, but not 2.5-year-olds, used a
scale model to find a toy in a room [@deloache1987rapid]; 2.5-year-olds succeeded when
told a "shrinking machine" had turned the room into the model, removing the need for dual
representation, and when the model's salience as an object was reduced
[@deloache1997credible; @deloache2000dual; @deloache2004becoming]. **Challenge.**
Twenty-four-month-olds searching from a photo or video were at chance across the usual
four trials but above chance on the first trial in three of four conditions, and above
chance when given one trial in each of four rooms, suggesting that perseveration masks
earlier understanding [@suddendorf2003early]. **Response.** Dual representation predicts
easier success with photos than with models, and the shrinking-room and window
manipulations isolate it from other demands [@deloache1997credible; @deloache2000dual].
[Marr:A] The order of the steps fits the same account, on gap note 21's inference: words,
which are not salient as objects, act earliest, while pictures and models, which are, act
later. [Marr:A]

*Language as an update channel.* Twenty-two-month-olds, but not 19-month-olds, identified
a toy solely by a property they had been told it acquired out of view
[@ganea2007thinking]: here an external symbol writes to an object representation (a single
study, not yet replicated). [Marr:A] Some chimpanzees use scale models
[@kuhlmeier1999scale; @kuhlmeier2002chimpanzees] and two of three lexigram-trained
chimpanzees sorted new lexigrams by category from the names alone
[@savagerumbaugh1980reference], so the criteria are not uniquely human (Chapters 06 and
07); whether any animal can update an absent object's representation from a symbol alone
has not, in the sources reviewed, been tested.

*Open problem.* Do children who fail picture–word reference also fail scale-model and
placeholder-based learning, as a single symbolic-construal capacity predicts, and does the
3- to 4-month words-versus-tones effect survive a multi-laboratory replication?

## 10. The replication record and the format comparison

**Thesis.** Effects that replicate across paradigms, and for the ANS and reorientation
across laboratories (the ANS ratio signature, the OTS set-size limit, the small-room
geometric reorientation pattern), are the best foundation for symbolic claims about
infants; several higher-level claims have failed multi-laboratory tests, and the claims
that bear most directly on symbols (the index without its features, event roles,
kind-by-quantity composition, the remaining evidence for operations over variables,
disjunctive inference) are mostly single-laboratory.
[Marr:C]

ManyBabies 1 (67 laboratories) found a reliable but smaller infant-directed-speech
preference (d = 0.35) than the prior meta-analytic mean (0.67); for this one phenomenon
the gap is consistent with, but does not by itself establish, inflation of published
infant effects [@frank2020quantifying]. ManyBabies 3 found no rule learning
[@visser2026manybabies], ManyBabies 4 no helper preference [@lucca2025infants], and
anticipatory-looking false-belief effects and the launching role-reversal effect did not
replicate (sections 6 and 7). [Marr:C] No multi-laboratory study has yet tested the core
systems' signature limits; their support comes from convergence across designs and
species. The failures cluster in paradigms that infer abstract or social content from
small looking-time differences, where the rich-interpretation challenge of section 1 also
bites.

**Table 4.** Format, signature limits and replication status by system.

| System | Format (D1 / D2) | Signature limits | Replication status | Key sources |
|---|---|---|---|---|
| Object indexes | Discrete pointers (D1; D2 by inference, contested); features bound at cost, possibly graded; no D3 claim | About 3; catastrophic failure above; chunking; index survives feature loss | Limit replicated across tasks; across species in birds and fish, task-dependent in primates; feature-loss signature one research group | [@feigenson2005limits; @kibbe2011infants] |
| Kind individuation | Sortal or property cluster (contested) | Spatiotemporal priority; kinds near 12 months, earlier in some tasks | Robust phenomenon; onset task-dependent | [@xu1996infants; @stavans2019catastrophic] |
| Number: OTS | Discrete pointers, no cardinal symbol | Limit 3; fails 1 vs 4 and 3 vs 6 | Replicated | [@feigenson2002representations; @feigenson2003tracking] |
| Number: ANS | D1 register, analog value | Ratio (3:1 at birth, 2:1 at 6 months); cross-modal | Replicated; newborn result one group, whose small–large split at birth admits a single-system reading | [@izard2009newborn; @xu2000large; @coubart2014dissociation] |
| Places | D1 register, analog metric value (inferred, not diagnosed) | Distance and sense, not length or angle | Pattern replicated; encapsulation contested | [@hermer1994geometric; @lee2012navigation] |
| Forms | Analog shape code | Blind to sense; not integrated with layout | Few studies | [@dillon2013core] |
| Repetition rules | Variable or identity detector (contested) | Adjacent over non-adjacent; no *different* | Behavioural effect failed close and multi-lab replications and a one-laboratory follow-up to 18 months; label binding, hierarchical repetition and *same*-only rule each a single study, not independently replicated (label binding replicated within its study), resting on identity relations | [@gervain2008neonate; @visser2026manybabies; @wagner2026stability; @kabdebon2019symbolic; @kovacs2014hierarchical; @hochmann2018infants] |
| Logic | Logical symbols or minimal models (contested) | Exclusion at 17 to 20 months; exclusive "or" about 5 years | Infant looking single-group; search replicated | [@cesanaarlotti2018precursors; @feiman2022development] |
| Agents and roles | Teleological structure; agent/patient roles (no format diagnostic applied) | Non-mentalistic in first year; roles shown for social events only | Goal encoding contested; helper preference failed; social roles single study; launching role reversal failed to replicate, which its replicators attribute mainly to the paradigm | [@gergely2003teleological; @papeo2024abstract; @lucca2025infants; @meewis2026evidence] |
| External symbols | Referential construal | Words 3 to 4 months; pictures 15 to 24 months; models about 3 years | Words-versus-tones one group; verbal update single study; others replicated within groups | [@ferry2010categorization; @deloache1987rapid; @ganea2007thinking] |

**The format comparison.** Read through the D1/D2 distinction, the table resolves the
apparent conflict between calling core systems analog and calling them symbolic. The
object-index system is discrete in both senses: its pointers are distinct registers that
survive the loss of their features (D1, shown so far by one research group), and, by the
linking inference of section 3.2, the set of pointers takes one of a few states and fails
catastrophically above them (D2), a reading contested by continuous-resource accounts and
not yet tested for all-or-none loss in infants; the bound features may be graded, and no
claim about a discrete vehicle (D3) is made. [Marr:A] Number and geometry are D1-discrete
registers with type-specific operations but analog values (for geometry, by inference),
symbolic in the sense of variables and operations, not of a discrete vocabulary. [Marr:A]
The domain-general claims, operations over variables and logical operators, are where the
evidence is weakest: the behavioural rule-learning effect does not replicate, the
remaining single studies rest on identity relations, and a minimal model is argued to
predict the first-year logic observations. [Marr:A] That
pattern fits equally Carey's position that discrete, domain-general symbols are built
later and the position that they are present but masked by task demands; the infant data
alone do not decide (Chapter 13).

## Summary

- Core knowledge comprises domain-specific systems for objects, places, number, forms,
  agents and social partners; their limits mark format where diagnostics have been
  applied (objects, number), and whether they are perceptual or conceptual is unresolved.
  [Marr:C]
- Across species, hand-raised Eurasian jays and carrion crows reach Stage 6 (magpies and
  rooks less clearly), four parrot species are reported to, and dogs appear to pass by an
  associative rule; on blinded, associatively controlled evidence, invisible displacement
  is secure only in great apes, with Pepperberg's newer parrot data offered as a reply.
  [Marr:C/A]
- Object files are discrete in both senses, about three pointers that fail
  catastrophically and ratio-independently above that limit (D2, by this chapter's linking
  inference, contested by continuous-resource accounts) and persist when their features
  are lost (D1, shown by one research group): the clearest infant case of a variable with
  separately bound, possibly graded values. [Marr:A]
- The 12-month shift to kind-based individuation changes which information infants
  recruit, not their representational type; language is one route to kinds, not a
  precondition, and whether infant kinds are sortals is open. [Marr:A]
- The ANS is a cross-modal D1 register with analog, ratio-limited values (3:1 at birth in
  one group's data); the OTS is discrete without a cardinal symbol. Infant ERP
  dissociations match the two signatures, if the components index the representations.
  [Marr:A/I]
- Reorientation uses a specialised code for surface distance and sense, analog by
  inference rather than diagnosis; strict encapsulation is contested, and language as
  online combiner fails in a small series of adults with severe aphasia and under matched
  secondary tasks. Two aphasic patients passed rule induction and matrix reasoning with no
  deductive task given, while a group study finds relational-reasoning deficits in aphasia
  (Chapter 07). [Marr:A]
- Infants encode goals and expect efficient action, but goal encoding is contested,
  helper preference failed a 37-laboratory test, abstract agent and patient roles rest on
  one study of social events, and a launching role-reversal effect failed to replicate,
  which its replicators think more likely a fault of the paradigm than of infants'
  capacity. [Marr:C/A]
- Algebraic rule learning failed close and 30-laboratory replications (Bayes factors
  favouring the null in ManyBabies 3) and a one-laboratory follow-up to 18 months, and no
  reply by the original authors was located (search of 7 December 2026); what remains is
  identity detection from birth and three single studies not independently replicated
  (label–structure binding in EEG at 5 months, whose canonical-order effect was replicated
  within the study; a hierarchical repetition pattern at 7 months; a rule over *same* but
  not *different*), all resting on identity relations and none deciding between
  a variable-based rule and an identity primitive. [Marr:A]
- Pre-verbal disjunctive inference is a live debate: first-year looking and pupil data are
  argued to fit both logical operators and a minimal one-model account, while search tasks
  place exclusion at 17 to 20 months. [Marr:A]
- Composition across core systems has been shown only with words as input. [Marr:A]
- Words act on categories from 3 to 4 months, pictures are referential by 15 to 24 months
  and scale models are symbols at about 3 years, an order that fits dual representation.
  [Marr:A]
- The signature limits of core systems are the best-replicated infant effects; several
  social and rule-learning claims failed multi-laboratory tests, and most symbol-relevant
  claims are single-laboratory. [Marr:C]

## Open questions

- Does a multi-laboratory replication show 6-month-olds surprised at an object's vanishing
  but not its change of shape, and do features of different dimensions fail independently?
- Does a content-independent EEG load signal appear in infants and saturate at three?
- Do infants or monkeys keep an individual's identity across a change of kind, under the
  controls used in infant individuation work?
- Can a core representation enter an inference outside its input domain while keeping its
  signature limit, as the conceptual reading allows and the perceptual reading forbids?
- Under blinding and associative controls, do corvids or parrots track an object through
  an invisible displacement, or is the capacity confined to great apes?
- Is the newborn 3:1 number-matching effect replicated by an independent laboratory with
  rate and total duration dissociated?
- Does children's reorientation by surface distance show a ratio signature, as an analog
  code predicts, and does a task for pre-walking infants show selective use of distance
  and sense?
- Does goal encoding survive a multi-laboratory replication with path and goal
  manipulated orthogonally, and does the 7-month agent/patient structure extend to
  non-social events in a paradigm other than launching reversal?
- Does a multi-laboratory EEG study of new-token ABA/ABB items find generalisation where
  ManyBabies 3's looking times and the follow-up's eye-tracking did not, do the 5-month
  label–structure mapping, the 7-month hierarchical repetition pattern and the *same*-only
  rule replicate independently, and do infants learn a non-identity rule (AB then BA, new
  tokens) that an identity detector cannot represent?
- In scenes where the 1-to-1 mapping and disjunctive-syllogism accounts predict different
  looking outcomes, which outcome surprises 12-month-olds, and does first success with
  *different* coincide with exclusion by negation at 17 to 20 months?
- Can 12-month-olds compose kind and number in a purely visual task with no labels?
- Do children who fail picture–word reference also fail scale-model use, and does the
  3- to 4-month words-versus-tones effect survive a preregistered multi-laboratory
  replication?

## Relation to the semantics and harness (non-evidential)

This section relates the evidence above to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness. It is non-evidential (ADR-0006)
and cites only keys cited above. CFS "does not prove that any human, machine, institution
or lineage belongs to the classes defined" (Part 0, "What this document does not claim"),
so it is not read as a theory of infant cognition. D1 to D3 and Marr tags
describe evidence, not the grain index ℓ.

### Bearing on the Claude Fable Semantics

- **Part IV, "The primitive layer and the simulation layer".** Section 3.2: indexes
  individuate without identifying [@leslie1998indexing]; infants keep an object without its
  features, and identity or location without their binding [@kibbe2011infants;
  @mareschal2003what]. *Supplies a test case.* Part IV allows that "persistence and
  re-identification may be carried by separate components that fail separately". The
  index data (one research group) are a candidate instance.
- **Part IV, "Expectation, surprise, violation"; Part XVI, Derivation 4.** Section 1:
  inferring violated expectation from looking rests on a premise the motor-development
  challenge targets [@margoni2024violation; @blumberg2023protracted]. *Analogy only.* CFS
  surprise is a violation outside the history H of a transport selected directly or by
  induction. Reading it off looking needs that premise and an infant provenance claim.
- **Part IV, "Provenance"; Part XVI, Derivation 3.** Section 2: chick permanence developed
  without occlusion events but failed with temporally non-smooth objects
  [@prasad2019using], and in a preprint survived thousands of contrary events
  [@wood2024object]. *Supplies a test case.* Permanence without occlusion in the chick's
  own history fits Derivation 3's caveat that "a population restriction ... may already fix
  a value that the history never tested". The reports differ on whether that history
  shapes it; where history is unrecoverable CFS "supplies no default" ("Representation is
  derived").
- **Part XVI, Derivation 10, "A two-layer episode, in exact form"; Part II, "Kinds are
  edit-signatures".** Section 3.3: 10-month-olds individuate by spatiotemporal but not kind
  contrasts, and in rhesus monkeys continuity overrides features [@xu1996infants;
  @flombaum2004dynamic]. *Analogy only.* "Identity, at that grain, is exhausted by
  trajectory" concerns what sensory changes separate between models, not what perceivers
  recruit. A CFS kind is "an equivalence class of components", not a sortal.
- **Part IX, "What a test refutes" (K3); Part III, "Scope, and a question that can be
  wrong".** Section 7: rule learning failed close, multi-laboratory and follow-up tests
  [@geambasu2023robustness; @visser2026manybabies; @wagner2026stability], whose authors
  leave open an "unidentified property of our stimuli or design" or an unreliable assay.
  *Supplies a test case.* (K3) refutes theory, background and set-up jointly "and nothing
  narrower", and the replicators leave open which failed. A later restriction would be "a
  new claim at a new index".
- **Part XVI, Derivations 2 ("Indistinguishable on the contract") and 9 ("Output
  descriptions do not determine accounts").** Sections 7 and 8: logical operators and a
  minimal model are argued to predict the same 12-month looking [@feiman2022development],
  and repetition results do not separate an identity detector from a variable rule
  [@endress2009perceptual]. *Supplies test cases* for rival models. Derivation 2's remedy
  is "a finer contract", as in Table 3's last row.

### Bearing on the harness

- **spec 03 §8.1, W1-03b and W1-04a/b (implemented, M2).** Section 3.1: a video model's
  expectations depended on object-level representations supplied by segmentation masks
  [@piloto2022intuitive]. *Analogy* motivating occupancy-only prediction (W1-03b) versus
  persistence components (W1-04a/b), not support: the masks are nearer
  Part IV's Declared ("entered into a model by its author") than Induced, and W1-04's
  components are author-written too, so W1 checks a supplied object format, not its
  acquisition. W1-04b's test skips its BitVec `unsat` check (Audit 05, L8-06).
- **spec 03 §8.1, W1-08 (pending, M3;
  `semantics/research/03_witnesses_and_part_xv_workbench.md` §2.5).** Section 3.2.
  *Constrains* §2.5's claim to mirror the infant limit [@feigenson2005limits] (Tensions).
  Its tunnel sketch puts feature binding at a second grain ℓ_1, whereas section 3.2 binds
  features to one index, read here as refinement at one level; "Refining a model at a level
  and changing level are two operations" (Part XIV, "Indices, not primitives").
- **`tests/fable_harness/test_w1_deriv10.py::test_w1_03a_b_s0_faithfulness_surprise_and_t_occ_unsat`
  and `tests/fable_harness/test_w4_kernel.py::test_w4_01_derivation9_parallel_vs_priority_or_wiring`
  (M2).** *Supply test cases.* The W1-03a surprise is asserted, not derived (Audit 05,
  L8-05), and W4-01 never checks that the wirings' outputs agree (L8-04). Infant occlusion
  (section 3.1) and Table 3's shared predictions (section 8) supply a case for each fix.
- **`src/fable_harness/ir/primitives.py`, `classify_ledger_transition`.** Section 7.
  *Supplies a test case.* A hypothetical restatement of the rule claim with a post-failure
  scope exclusion under the same `contract_id` is case (ii) of Audit 05, L5-03, classified
  `CONSISTENT`. The verifier places the gap in spec 02 §2.7.2 too.
- **spec 02 §2.7.5 (candidates CFS-S08, CFS-S09); `src/fable_harness/ir/verdicts.py`.**
  Section 4: the ANS holds analog, ratio-limited values [@xu2000large]. *Supplies a test
  case.* Part V, "Fidelity at a standard", calls a value tolerance, "closeness under a
  declared metric on port values", "a further option". Neither `GradedStandardFS` nor
  `TrajectoryBoundT2` types it.

### Tensions and counter-evidence

- Strongest: W1-08's 3-slot tracker builds in the slot reading of D2, which in infants
  rests on the limit alone and in adults is contested by resource accounts
  [@bays2008dynamic; @schurgin2020psychophysical]; with four contrasting objects,
  13-month-olds kept searching after retrieving two but not three [@zosh2015array], so
  failure is not always catastrophic; and the tunnel sketch cites a one-group signature
  [@kibbe2011infants]. *Constrains.*
- Derivation 10's persistence components carry "position and velocity through occlusion",
  an inertial assumption, whereas early physical reasoning accorded with continuity and
  solidity but not inertia [@spelke1992origins]. This *cuts against* extending Suite W1 as
  an infant model; the derivation disclaims one.
- Small numerosities, which a primitive layer "may also carry" (Part IV, "The primitive
  layer and the simulation layer"), would in infants lack a cardinal symbol and be
  task-dependent (sections 3.2 and 4) [@feigenson2002representations]. *Constrains.*

### Candidate follow-ups for the semantics area

- `semantics/spec/03` §8.1, W1-08: a resource-model rival, a heterogeneous array, the
  tunnel sketch at one grain.
- `semantics/spec/02` §2.7.5: a value-tolerance standard.
- `semantics/audit/`: `evaluate_provenance` (`src/fable_harness/ir/primitives.py`) marks
  every induced transport `directed: False`, though Part IV, "Targets and directed
  provenance", allows directed induced ones; not in Audit 05.
- `semantics/spec/02` §2.7.2: an L5-03 regression case from section 7.

## Review log

### Evidence and honesty review

- Spot-checked 23 landmark claims against Crossref, OpenAlex or PubMed abstracts (among them Feigenson and Carey 2003, Kibbe and Leslie 2011, Izard et al. 2009, Coubart et al. 2014, Geambaşu et al. 2023, Cesana-Arlotti et al. 2018, Ekramnia et al. 2021, Bek et al. 2010 and 2013, Christodoulou et al. 2017, Kampis et al. 2021, Papeo et al. 2024, Wood et al. 2024 and Rugani et al. 2014); all 240 keys are `verified` or `corrected`.
- Section 1: recast the motor-cortex challenge as targeting the [Marr:I] premise on which content inferences rest, instead of saying it leaves content untouched.
- Section 3.1: added the video-trained deep-learning target (PLATO) with the reply from its own ablations and segmentation masks (charter 4.1 target, 4.2 honesty); "exists" changed to "was found" for the absent drawbridge replication.
- Section 3.2: the index-as-variable inference now notes that the feature-loss evidence comes from one laboratory.
- Section 3.3: added that Phillips and Santos discuss associative alternatives to monkey kind individuation; absence claim for a Xu–Carey multi-laboratory replication reworded as "was found".
- Section 4: added Coubart et al.'s own single-system alternative to the newborn small–large dissociation; "real but small" changed to "reliable but small" on the camp's reading; comparative note now flags that the rhesus set-size evidence rests on one laboratory's paradigm and that chicks under another procedure show a single analog system, with the two-system reply.
- Section 5: "settle the adult case" weakened to "tell against the adult claim"; absence claim for pre-walking reorientation data reworded.
- Section 6: Papeo et al. restated as the authors' inference to a combinatorial capacity and the role structure a propositional language of thought implies; Rissman and Majid restated per the verifier (Goal and Recipient abstract, category count mixed); Ganglmayer et al. specified as two-laboratory; Kampis et al. corrected from "no belief-based anticipation" to no action anticipation at all, so the paradigm cannot assess false belief; absence claim for a rational-action replication reworded.
- Section 8: Redshaw and Suddendorf qualified to first-trial performance with later trial-and-error passes; the claim that the minimal account predicts every first-year observation narrowed to the 12-month results Feiman et al. analyse, noting no minimal-account analysis of Ekramnia et al.'s controlled 10-month result was found.
- Section 9: single-study and one-laboratory caveats added to the composition case; "never" claims about tones and backward speech restricted to the ages tested; DeLoache et al. 1998 now says infants discriminate pictures from objects; Ganea et al. 2009 restated per the verifier's correction (no consistent referential choice with a colour mismatch; only 24-month-olds extended reliably); Suddendorf 2003 restated with chance across four trials and first-trial success in three of four conditions; Ganea et al. 2007 flagged as a single study; Savage-Rumbaugh et al. restated as two of three chimpanzees; the unsupported claim that no animal updates an absent object from a symbol recast as untested; the placeholder reading of Hochmann et al. attributed to Carey's account.
- Section 10, Table 4 and Summary: ManyBabies 1 inference limited to the one phenomenon; Table 4 rows for object indexes, ANS and external symbols carry the cross-species, single-system and single-study qualifications; format comparison and summary bullets carry the one-laboratory, one-group and "argued to predict" qualifications.
- Framing (charter 4.1): checked every section; no sentence uses an excluded explanatory framing, and transitional-probability, network and temporal-learning accounts appear only as targets with replies. No change needed.

### Argument, levels and coverage review

- Sections 1 and 10: object-index discreteness restated in Chapter 00's terms; persistence of a pointer after feature loss is D1 evidence, and a few all-or-none pointer states with catastrophic failure are D2 evidence. "The argument" now ties format to diagnosed limits only, in sections 3 to 6.
- Table 1: the geometry row no longer says selective metric sensitivity diagnoses an analog code. It diagnoses a specialised register, and the foil is now a general-purpose Euclidean representation.
- Section 2: the thesis now states the architecture and the Spelke–Carey disagreements that the section argues. Added great-ape invisible-displacement results and Jaakkola's associative-controls challenge (verified keys, gap note 16). Reordered so that "Even there" refers to chicks, and added a missing [Marr:C] tag. Cross-reference corrected: Chapter 04 treats the cross-species object-tracking signature, not the comparative object system.
- Section 3.2: "role–filler independence" narrowed to variable–value binding, and the untested converse half is now stated. Added the linking inference from infant gamma [Marr:I] to a load signal [Marr:A/I]. "One laboratory" and "Leslie and Kibbe laboratories" are now consistently "one research group". FINST defined.
- Section 3.3: sortal defined; the inference from task dependence to the thesis is now stated explicitly.
- Section 4: removed sentences that repeated section 3.2 and the thesis.
- Section 5: the thesis now speaks of language combining geometric and landmark information, not "the two systems" (place and form), and of a result that "has not generalised" rather than one that "has not survived replication". The place system's analog format is marked as inferred, not diagnosed by a ratio signature, here and in Table 4, the Summary and a new open question.
- Section 6: the thesis now presents the 7-month roles as one study, and "rejects" became "failed to support in multi-laboratory tests". Added a Format paragraph, which the brief requires for each system; it absorbs the earlier cost-variable sentence. Table 4 notes that no format diagnostic has been applied.
- Section 7: stated the linking inference from newborn fNIRS [Marr:I] to an identity detector [Marr:A]; compressed "Responses available".
- Section 8: blicket detector defined; the Table 3 commentary tightened.
- Section 9.2: ape-symbol cross-reference corrected to Chapters 06 and 07. The repeated list of label controls compressed, and "answer" softened to "tell against". Added gap note 21's dual-representation reading of the order of the steps.
- Section 10: cross-laboratory replication is now claimed only for the ANS and reorientation. Each multi-laboratory failure is named. The format comparison now states the conflict it resolves.
- Summary: rewritten to cover every section, adding bullets for agents, composition and replication, with D1/D2 and inferred-format qualifications. Removed the overclaim that every core system has a format-diagnosing limit.
- Open questions: merged duplicates. Added the sortal test, the perceptual-versus-conceptual test, a ratio-signature test of the child place system and a single-capacity test of symbolic construal. Shortened the in-section open problems that repeated them.
- Style and length: ERP defined at first use; repetition trimmed so that prose (excluding tables, headings, citations and tags) is about 8,900 words; paragraphs reflowed.

### Honesty and verification pass (2026-12-07)

- R13 (source; no reply located), section 7: the absence of a reply by Marcus or his co-authors to either replication is now dated (search of 7 December 2026) and covers both geambasu2023robustness and visser2026manybabies; S. P. Johnson's co-authorship of the ManyBabies 3 report is stated as co-authorship, not a position.
- R13 (source; ManyBabies 3 Discussion), section 7: added the ManyBabies 3 authors' answer to stimulus-based defences (five stimulus differences answered; a symbolic rule should generalise over discriminable tokens; original stimuli also failed; no effect with four-minute familiarisation in one laboratory), their concession that an unidentified stimulus or design property cannot be ruled out, and their statement that the null does not settle the network-versus-symbol question.
- R13a (source added), section 7, thesis, Table 4, Summary, Open questions: added wagner2026stability, a preregistered six-month follow-up of one ManyBabies 3 laboratory (74 infants per occasion) with no rule learning at 5 to 12 or 11 to 18 months; "Responses available to the camp" now names the two positions the replicating authors leave open (insensitive assay; unidentified stimulus property), neither tested.
- R40 (check confirmed), section 6: no figure changed (1,018 tested, 567 included, 49.34% and 55.85% stand); added that the lucca2025infants correction notice concerns only an exploratory analysis and alters no conclusion.
- R40a (source added), section 6: the Current Biology dispatch on Papeo et al. (hafri2024cognitive) reported as commissioned, not peer reviewed, endorsing the authors' reading in its summary without raising a challenge there.
- R40b (source added), section 6 thesis, event roles, Open problem, section 10, Table 4, Summary, Open questions: added meewis2026evidence, a failed replication of Leslie and Keeble's launching role-reversal effect at 6 months (leslie1987infants as its target) with no reversal-specific effect in adults or baboons; stated that it does not test Papeo et al.'s paradigm, that only its abstract was checked, and that role extension to non-social events is therefore without consistent support.
- R41 (consistency), section 5 and Summary: bek2010language now marked as a small lesion series; added one passage with the lesion counter-evidence (baldo2010relational, baldo2005problem, baldo2015impaired), kean2026evidence on intact formal logic, the authors' untested inner-speech suggestion and the multiple-demand reply (woolgar2018fluid), with a cross-reference to Chapter 07, section 5.
- R42 (consistency), sections 1, 3.2 and 10, Table 4, Summary: added an explicit linking inference in section 3.2 (index persistence after feature loss is D1 evidence; the ratio-independent limit is D2 evidence for the set of indexes, resting on the limit alone in infants and contested by continuous-resource accounts with the slot reply; bound features may be graded; no D3 claim); sections 1 and 10, Table 4 and the Summary now mark the D2 reading as this inference.
- R43 (restore), section 2, Summary, Open questions: added a comparative paragraph on invisible displacement from gap note 16 (Eurasian jays and carrion crows at Stage 6; magpies and rooks less clearly; psittacines reported at Stage 6; dogs by an adjacency rule), with Jaakkola's challenge and Pepperberg's reply plus the dog eye-tracking evidence on persistence; summary bullet and open question added.
- R61 (consistency), section 7, thesis, Table 4, Summary, Open questions: kabdebon2019symbolic now reported as the authors' bidirectional mapping over abstract variables "beyond conditioned associations" (quotation checked against the abstract), the strongest remaining infant evidence for abstract variables from a single study awaiting replication, and not settling rule versus identity detector; the earlier sentence that label binding makes the identity primitive "more than a perceptual detector" was replaced by this statement.
- Evidence matrix: checked E04-14, E04-15, E04-22 and E04-24; no Strength or Status cell changes as a result of these items (rule learning already C, failed replication; neural measures B; composition B, single study, social roles only; invisible displacement B, secure only in great apes), so the matrix was not edited.
- Length: prose grew by about 1,000 words to about 9,900 (excluding tables, citation keys and Marr tags), above the 6,000 to 9,000 target, because this pass adds challenges, failed replications and replies; a redundant sentence in section 3.2 and a duplicated preprint flag in section 2 were removed, and no evidential content was cut to compensate.
- All new keys (wagner2026stability, hafri2024cognitive, meewis2026evidence, leslie1987infants, zucca2007piagetian, hoffmann2011ontogeny, pollok2000development, cornero2024object, pepperberg1990object, pepperberg2015reply, collierbaker2004dogs, volter2023dogs, kean2026evidence, baldo2005problem, baldo2010relational, baldo2015impaired, woolgar2018fluid) are `verified` or `corrected` in references.bib.
- Adversarial check (2026-12-07): corrected wording that went beyond the notes and records. Wagner et al.'s follow-up is now called one-laboratory in the section 7 thesis, Table 4 and the Summary, and "Bayes-factor analyses" is now "its analyses" (the record does not say the analyses used Bayes factors); the claim that the replicating authors' two open positions "have not been tested" (not in note 05) is replaced by the note's statement that they are concessions, not replies, and do not restore the effect; the Meewis et al. result is attributed so that the agent/patient reading of Leslie and Keeble is given as Meewis et al.'s description (leslie1987infants is not_checked for fidelity), and "unsupported" is softened to "without consistent support" to match "inconsistent" in the note; the dog eye-tracking study is said not to test an invisible displacement rather than to show no inference from one; the ambiguous "its later correction notice" now names the ManyBabies 4 report and cites lucca2025infants; the dispatch sentence states that its full text was not checked; marcus2007infant added beside johnson2009abstract for Johnson's co-authorship; woolgar2018fluid given as one study of 80 patients in the past tense; the comparative Summary bullet names the species and says dogs appear to use an associative rule; "aphasia does impair relational reasoning" softened to "aphasic patients show relational-reasoning deficits"; Marr tags on the dog adjacency sentence and the comparative Summary bullet changed to [Marr:C/A].

### Honesty and verification pass, round 2 (2026-12-07)

- S09 (check corrected), section 5: "people with severe aphasia also perform formal logic tasks normally" replaced by the checked statement: two men with severe agrammatic aphasia performed like 40 age-matched controls on rule induction and above age norms on matrix reasoning, with no purely deductive task given and the authors' own two-participant caveat (kean2026evidence, now `corrected`, fidelity partially).
- S09, section 5: added that this two-case result and the group result of baldo2010relational disagree about one task family in different samples (two selected cases against a group), not about formal logic against matrix reasoning, with Kean et al.'s reply that dissociations outweigh associations because stroke damage does not respect functional boundaries; the opening sentence now says the reasoning evidence is thinner.
- S09, Summary: the reorientation bullet now says two aphasic patients passed rule induction and matrix reasoning with no deductive task given, beside the group relational deficits.
- S10 (check confirmed), section 7: "strong statistical evidence for the null" made precise for ManyBabies 3 (rule-learning term p = .738, Bayes factors favouring the null, BF01 = 29.72; moderators BF01 9.1 to 30.41; no effect in the 19 infants matching the original design, p = .51); Summary bullet notes the Bayes factors.
- S10, section 7: the hedge "its analyses" for Wagner et al. replaced by the checked method (estimation with posterior medians and 89% credible intervals, not Bayes factors, a departure from the preregistered frequentist models).
- S11 (check corrected), section 6: the Leslie and Keeble sentence now states the comparison (more dishabituation to the reversed launch than to the reversed temporal-gap event), attributed to the secondary accounts because the 1987 paper was not read (leslie1987infants stays not_checked; sample size unchecked and not stated).
- S11, section 6: "Only that study's abstract was checked" removed; added Meewis et al.'s figures from the submitted thesis version (meewis2024search; 53 of 68 infants analysed, χ² = 2.08, p = .149, dishabituation to all four test events; 39 adults and 11 baboons without a reversal-specific deficit), flagged as possibly differing from the published text.
- S11, section 6: added the two earlier nulls Meewis et al. count (belanger2001infants, kominsky2024infants), with Kominsky and Carey's own reading (triggering events not construed as causal, not a launching failure) and the Bélanger and Desrochers abstract's positive launching result.
- S11, section 6, thesis, Table 4 and Summary: added that Meewis et al. attribute their null mainly to the role-reversal paradigm and cite Papeo et al. as positive evidence from another paradigm; the null is now stated as evidence against the launching paradigm, not as evidence that infants lack role representations for launching events.
- S11, section 6: "its full text was not checked" removed for hafri2024cognitive; the dispatch body is now reported ("decisive evidence" quotation; no methodological caveat, replication or non-social events mentioned; the back-to-back control; its open questions), as commissioned endorsement, not independent evidence.
- S18 (consistency resolved), section 7: "the strongest remaining infant evidence for abstract variables" no longer singles out kabdebon2019symbolic; a new "What remains" paragraph gives the verifier's common statement (three single studies, no independent replication located among citing works: kabdebon2019symbolic, kovacs2014hierarchical, hochmann2018infants; two behavioural; all rest on identity relations, so none settles rule versus identity-based primitives, citing endress2009perceptual).
- S18, section 7: "150 five-month-olds" corrected to 150 tested across three experiments with 32 to 34 analysed in each and the reversed-order result from one experiment of 34 infants; added the authors' concession that earlier results could be passed by "a mere detector of immediate repetition" and that their structure categories are defined by repetition position.
- S18, section 7: Kovács and Endress now given with 14 infants per experiment, p = .044 for adjacent repetitions only, a marginal joint analysis (p = .0502) and the authors' open question about which pattern was learned.
- S18, section 7 thesis and Open problem, section 9.1, section 10 thesis and format comparison, Table 4 (repetition rules row), Summary and Open questions: rewritten to the three-study statement; the hierarchical-repetition result is now listed among single studies in section 9.1.
- Evidence matrix: not edited by this task; the E04-15 row and its R61 log entry still single out kabdebon2019symbolic and give 150 as if analysed (S18), for the matrix stage to align with this chapter.
- New keys cited (meewis2024search, belanger2001infants, kominsky2024infants) are `verified` in references.bib; kean2026evidence is `corrected`.
- Length: prose grew by about 800 words to about 10,800 (excluding tables, headings, citation keys and Marr tags; the same count gives about 10,000 before this pass), above the 6,000 to 9,000 target, because this pass adds sample sizes, the replicators' paradigm reading, two earlier nulls and the three-study statement; a sentence in section 7's internal debate that repeated the label-mapping point and part of the dispatch description were compressed, and no evidential content was cut.
- Digest 05: thesis, key claims 11 to 14, the registered rule-learning entry under strongest evidence, the lesion and non-social-roles challenges (the latter now with the replicators' paradigm reply), the rules-versus-primitives and language–thought debates, the operations-over-variables, role–filler and hierarchical-recursion verdicts and one open question updated to match the chapter.
- Adversarial check of round 2 (2026-12-07): every new figure was checked against note 05's Round 2 section, note 15's S09 entry and the records (kean2026evidence, visser2026manybabies, wagner2026stability, meewis2024search, meewis2026evidence, leslie1987infants, belanger2001infants, kominsky2024infants, hafri2024cognitive, kabdebon2019symbolic, kovacs2014hierarchical, hochmann2018infants) and matches them. Corrected where the wording went beyond the sources: "attribute to the paradigm" (section 6 thesis, Table 4, digest verdict) is now "attribute mainly to the paradigm", and the Summary bullet and digest claim 12 now say the replicators think the paradigm "more likely" at fault, matching their "it seems more likely" and their statement that the study alone cannot decide; the section 6 verdict "It is evidence against the launching paradigm, not evidence that infants lack role representations" is now attributed to the replicators' reading (resting on their adult null), with the added point that on any reading the null removes the launching evidence, and the digest's matching line is likewise attributed. Added, from the meewis2024search record, Meewis et al.'s critique that Leslie and Keeble's role-reversal reading was developed to explain the results rather than directly validated, and a missing citation (meewis2024search) for their report on Bélanger and Desrochers. The section 10 thesis now lists "the remaining evidence for operations over variables" rather than "operations over variables" among mostly single-laboratory claims, because the behavioural effect itself was tested in many laboratories. A broken line in the Kovács and Endress sentence and two digest lines were reflowed. No new keys; length change negligible (about 40 words).

### Honesty and verification pass, round 3 (2026-12-07)

- T11 (consistency), Section 7 thesis, the Kabdebon and Dehaene-Lambertz passage and "What remains": the EEG label–structure study is now said to be not independently replicated, with its within-study replication noted: experiment 2 (34 infants analysed for the visual label) replicated experiment 1's congruency effect on the same electrode cluster (t(33) = 2.06, one-tailed P = .024; no condition × experiment interaction), while the reversed-order result rests on experiment 3 alone (PMC full text re-read; the kabdebon2019symbolic record extended in place).
- T11 (consistency), Table 4 (repetition-rules row) and Summary: "single unreplicated study" and "three unreplicated single studies" replaced by "not independently replicated", with the label-binding study's within-study replication noted; the shorthand meant only that no independent replication was located among citing works checked by title on 7 December 2026.
- T11 (check completed), Section 6, event roles: beside the replicators' conclusion of no reversal-specific deficit, the submitted version's figures are now given: adults classified mirrored events better than reversed ones overall (91.0% versus 73.9%) with no event-by-test interaction (χ² = 2.12, p = .145); the baboons showed an event-by-test interaction (χ² = 9.72, p = .002), with the reversed launch below the reversed gap event only at the conventional threshold (60.7% versus 66.4%, z = −1.96, p = .050) and the mirrored gap event lowest (52.8%). The interaction, z and accuracies other than 52.8% are in the meewis2024search record; the 52.8% figure is from note 05's round-2 reading of the same thesis text, which could not be re-opened in round 3 (HAL returned a bot-protection page and theses.fr reset the connection). The paragraph was reflowed.
- Digest: the thesis, claim 14, the non-social-roles challenge and the operations-over-variables verdict updated to match.

#### Adversarial check, round 3

- Section 6, event roles: the Meewis thesis was re-opened (HAL PDF, tel-04917151, 140 pages; Chapter 3, printed pp. 70-71), so the 52.8% figure no longer rests only on note 05's round-2 reading. The same post-hoc comparisons show that the baboons' event-by-test interaction is a crossover: on reversed events the launch was lower than the gap event by a borderline margin (60.7% versus 66.4%, z = −1.96, p = .050), which the authors report as "equally good", while on mirrored events the launch was classified better than the gap event (60.1% versus 52.8%, z = 2.45, p = .014). The patch's "fell below ... only at the conventional threshold" and "which the authors do not count as a deficit" are replaced by "lower ... by a borderline margin" and "which the authors report as equal performance", and the mirrored comparison is added, so the interaction is not read as support for the role-reversal prediction it does not fit (the reversed launch was not the worst-classified event).
- Section 7, Kabdebon and Dehaene-Lambertz: "the same electrode cluster" corrected to "the same spatiotemporal cluster", the authors' term in the kabdebon2019symbolic record.
- Digest: the operations-over-variables verdict said label–structure binding was "replicated within the study" without saying that only its canonical-order effect was; it now says so. The non-social-roles challenge carries the crossover in the same terms as section 6.
- Checked, no change: "not independently replicated" with the within-study replication now stands in the section 7 thesis, the Kabdebon passage, "What remains", Table 4 and the Summary; the adult figures (91.0% versus 73.9%; χ² = 2.12, p = .145) and the infant figures match the meewis2024search record and the thesis text.

### Editorial pass (2026-12-08)

Sync after the bounded editorial pass (item E05, which concerned the report's reading of
matrix row E04-08; LLM-assisted). The chapter text was not changed.

- Digest: key claim 7 said "*Replicated*" for the approximate number system as a whole,
  including the 9-month arithmetic result; it now limits "replicated" to the ratio
  signature and says the arithmetic result is a single study, as matrix row E04-08 and the
  report now do.

### Relation stage

- 2026-12-08: Added the section "Relation to the semantics and harness (non-evidential)" after Open questions (ADR-0006); the evidential part was not changed.

### Relation check

- 2026-12-08: Part IV surprise item relabelled from "constrains" to "analogy only"; CFS surprise now paraphrased as a violation outside H of a transport selected directly or by induction.
- 2026-12-08: Provenance item now links chick permanence without occlusion to Derivation 3's caveat that a population restriction may fix an untested value; the unclear "bears on the clause" removed.
- 2026-12-08: Derivation 10 item now names its heading and states the analogy (what sensory changes separate between models, not what perceivers recruit).
- 2026-12-08: (K3) item: the role-reversal clause dropped for length; the failed-conjunct sentence clarified.
- 2026-12-08: Derivations 2 and 9 item limited to rival models.
- 2026-12-08: W1-03b/W1-04 item relabelled from "supports" to "analogy"; added that W1-04's persistence components are author-written, so W1 checks a supplied object format, and that W1-04b's test skips its BitVec check (Audit 05, L8-06).
- 2026-12-08: W1-08 item relabelled from "cuts against" to "constrains"; the slot-reading argument moved to Tensions.
- 2026-12-08: Tests item now says what each infant case would test (L8-05, L8-04).
- 2026-12-08: classify_ledger_transition item marked hypothetical (no reply by the original authors located) and notes the verifier places the L5-03 gap in spec 02 §2.7.2 too.
- 2026-12-08: ANS item relabelled from "constrains" to "supplies a test case".
- 2026-12-08: Tensions: the strongest constraint now named (W1-08's slot reading of D2, contested; heterogeneous arrays avoid catastrophic failure [zosh2015array]; one-group index signature); the generic single-laboratory bullet and the "checked, no tension" bullet removed; the small-numerosities item moved here.
- 2026-12-08: Follow-ups: W1-08 adds a heterogeneous-array case; the evaluate_provenance note now covers constructed-induced transports.
- 2026-12-08: Section trimmed to under 1,000 words; nothing outside the section and the Review log was changed.
