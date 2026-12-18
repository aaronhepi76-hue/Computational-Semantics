---
title: "Animal symbolic calculators: navigation, timing and geometry"
chapter: "03"
status: reviewed
date: 2026-12-07
sources: ["03", "14", "17", "08"]
method: LLM-assisted synthesis, see workflows/chapters.js
---

# Animal symbolic calculators: navigation, timing and geometry

This chapter weighs the comparative case for C. R. Gallistel's thesis that animals compute with
symbols for vectors, angles, durations, rates and places, using mechanisms specialised for
particular problem domains and partly innately structured. It argues that insect path
integration is the clearest behavioural case of a stored quantity with appropriate operations,
and the insect central complex the clearest case of such a computation traced to an identified
algorithm and identified cells; that the vertebrate evidence repeats the computational
description with a different algorithm and, in birds, must be stated at its true strength; that
the anti-associationist argument from timing is quantitative and mostly holds, though its claim
that individual learning curves are steps is contested; and that these systems are "specialised
calculators" in a precise, domain-restricted sense. The read/write memory that the account
requires remains unlocated. The chapter draws on the first-round note on animal calculators
(note 03), the gap-research note on vertebrate and avian navigation (note 14), which qualifies
note 03 in places, the section of note 17 on geometric regularity and, for the Purkinje-cell
timing result, note 08; where note 14 corrects note 03, the chapter follows note 14 and says so.

## 1. The thesis and the tests it must pass

Gallistel holds that abstract representations supporting complex inference are widespread,
present "even in insects", that the symbol processing behind them "appears to be evolutionarily
ancient", and that what is uniquely human is the ability to translate these private
representations "into a communicable symbol system of comparable representational power"
[@gallistel2011prelinguistic; @gallistel1998symbolic] [Marr:C]. If so, symbolic computation is
not a late human addition to an associative substrate, and human singularity (Chapter 07)
becomes a question about what humans add to an ancient symbolic substrate.

The thesis rests on a structural definition. A representation is a *functioning homomorphism*:
symbols and operations formally parallel to processes in the represented domain, with the
parallelism exploited to guide behaviour [@gallistel2017learning]; the 1990 statement speaks of
a "functioning isomorphism" [@gallistel1990organization] [Marr:C]. A *symbol* is a physical
entity that carries information forward in time in a form that operations can read: signals
carry information across space, symbols across time [@gallistel2017learning;
@gallistel2009memory] [Marr:A/I]. The linking inference is that whatever plays this role
algorithmically must be realised by a physical state that persists and can be read, which is why
a read/write memory is the keystone of the account and why Gallistel argues that neuroscience
has not yet found it [@gallistel2009memory; @gallistel2021physical] [Marr:I]. He calls this "the
coding question": how distances, directions, durations and numbers are written into enduring
memory, given the specifications that behavioural work imposes on any such code
[@gallistel2017coding] [Marr:A/I]. An earlier review surveyed the behavioural evidence that animals
represent space, time and number [@gallistel1989animal].

The chapter operationalises the criterion as four tests; the fourth adds the charter's stronger
properties.

| Test | Requirement | Marr level |
|------|-------------|------------|
| T1 Persistence | A quantity is held without the stimulus that produced it | A (consequences at I) |
| T2 Appropriate operations | It enters operations suited to what it encodes: update, reset, recall, rotation, addition, comparison, ratio | A |
| T3 Indexed storage | Several quantities are stored and retrieved selectively by context or address | A/I |
| T4 Charter properties | Discreteness; operations over variables extending to unencountered values; role–filler independence; compositionality | C/A |

Most quantities here are magnitudes, and Gallistel's criterion does not require discrete
tokens. The chapter therefore separates three senses of "discrete", following note 14.
*Discreteness of variables* (D1) is a finite set of distinct registers,
each with its own role. *Discreteness of values* (D2) is each register taking one of finitely
many differentiated values, Goodman's finite differentiation for notational schemes as against
schemes dense throughout [@goodman1968languages]. *Discreteness of the vehicle* (D3) is a
physical carrier with countable parts: cells, columns, modules. D1 and D2 concern format
[Marr:A]; D3 concerns implementation [Marr:I] and by itself settles nothing about format. Lewis
draws the analog/digital line by whether a quantity is carried by a primitive magnitude or
decomposed into differentiated multi-digit magnitudes [@lewis1971analog], and Maley argues that
analog is not the same as continuous [@maley2011analog] [Marr:A]. Chapter 13 treats the general
dispute. Associative models appear below only as targets of refutation; where Gallistel and
colleagues pair representational claims with an inference framing the charter excludes, only
the representational and information-theoretic content is reported.

## 2. Path integration in insects: a stored vector and its operations

**Thesis.** Desert ants and honeybees integrate compass direction with a distance measure into a
*home vector* (the straight-line displacement from the nest), hold it in a geocentric frame,
and write, reset, read, suppress and store it alongside other vectors. This is *path
integration* or dead reckoning: computing position from a running sum of self-motion. The
computational description is vector integration; the algorithm is an approximation whose errors
identify it.

**The computation.** *Cataglyphis fortis* ants search along tortuous paths and return home in a
straight line. Manipulated outbound trajectories showed not true vector summation but "a
computationally simple approximation" whose systematic errors reveal how the home vector is
computed [@muller1988path] [Marr:C/A]; the levels are linked by the error signature, since the
goal fixes the computational description and the deviations from exact summation identify the
algorithm. A formal analysis found the geocentric Cartesian class of models the most robust, but
warned that deducing computational structure from behaviour alone "will be difficult or
impossible" without an analysis of random errors [@vickerstaff2010coordinate] [Marr:C/A]. On
Gallistel's gloss, position is the time integral of velocity, so a brain integrating velocity
stands in a functioning homomorphism to displacement, and a compass is needed because velocity
is meaningless without a stable geocentric frame [@gallistel2017learning;
@gallistel1990organization] [Marr:C]. Reviews converge: a celestial compass avoids the
accumulating heading error of self-motion-based (idiothetic) integration, distance comes from
steps or optic flow, and learned views take over near the goal because the integrator accumulates
error [@heinze2018principles; @wehner2003desert; @collett2013spatial;
@collett2025neuroethology; @wehner2020desert] [Marr:C/A].

**The odometer.** Ants whose legs were lengthened with pig-bristle "stilts" at the feeder
overshot the nest, and ants with legs shortened to "stumps" undershot it: the odometer is a
stride integrator that also accounts for stride length and speed [@wittlinger2006ant;
@wittlinger2007desert] [Marr:A]. Ants trained on slopes and tested on the flat indicated the
summed horizontal projections of the sloped segments, so the odometer computes a trigonometric
projection before integration [@wohlgemuth2001ant] [Marr:A]. Ants carried by nestmates measure
distance by optic flow, which "cannot be transferred to the stride integrator": two odometers
run independently and redundantly [@pfeffer2016optic; @ronacher1995desert] [Marr:A]. Bees that
flew through a short, narrow, patterned tunnel danced as if food were much farther away, so the
bee odometer gauges image motion, not energy spent [@srinivasan2000honeybee;
@srinivasan2014going] [Marr:A]. Recruits of such dancers searched at the exaggerated distance:
the dance transmits direction and experienced image motion, and error is avoided because dancers
and recruits fly the same routes [@esch2001honeybee] [Marr:C/A]. Radar-tracked recruits
translate the dance's coded direction and distance into flights to the indicated region, the
reading of the dance as a code displaced in space and time from the dancer's experience
[@riley2005flight; @vonfrisch1967dance] [Marr:C]. On this review's reading the dance does not
contradict Gallistel's view of human uniqueness, which concerns a communicable system "of
comparable representational power" [@gallistel2011prelinguistic]: the dance carries one content
type, a flight vector, through a fixed analog mapping and recombines nothing [Marr:C].

**Operations on the stored vector.** Only cues associated with the nest interior reset the
integrator: ants captured at a feeder and placed in the nest set off again toward the feeder,
reloading a stored food vector, whereas ants released at the entrance ran off their unexpended
home vector [@knaden2006ant] [Marr:A]. Captured ants kept home-vector direction with a decay
time constant of about 4.5 days and distance with one of about 2.5 days
[@ziegler1997timecourses] [Marr:A/I]; the persistence is behavioural but constrains the
implementation, since any store must hold the value for days without reinforcement. The authors
present this as a short time course by comparison with landmark memory, which was intact after
10 days and which they say lasts a forager's lifetime [@ziegler1997timecourses]. Ants store
*local vectors* tied to landmarks, recalled at many states of the global integrator, which is
suppressed while the local vector is in use [@collett1998local] [Marr:A]. Walking bumblebees
transfer path-integration vectors to long-term memory, store several in parallel and recall them
at a familiar location, the foundational elements of a "vector-based analog of a decentralized
cognitive map" [@patel2024parallel; @patel2022vector] [Marr:A]. Path integration is widespread:
*Drosophila* use it to search around food and re-zero it at the centre of a fictive food patch
[@kim2017idiothetic; @behbahani2021drosophila] [Marr:C].

**Ontogeny: early use, untested innateness.** Individually followed *Cataglyphis bicolor* foragers
have short foraging lives (half-life 4.5 days), during which run length, success and direction
fidelity grow [@wehner2004ontogeny]; before foraging, *C. fortis* newcomers make three to seven
learning walks of widening radius around the nest [@fleischmann2016ontogeny] [Marr:A]. On the
earliest learning walks, *C. noda* novices pause to gaze at the nest entrance, which they cannot
see. Blocking celestial cues from the first day left the gaze accurate [@grob2017role]; removing
the horizontal component of the magnetic field abolished it, and rotating that component turned it
toward the fictive nest the rotated field implied [@fleischmann2018geomagnetic;
@grob2024importance] [Marr:A]. The authors, and a later review, infer that the gaze reads out a
path integrator referenced to a geomagnetic compass [@fleischmann2018geomagnetic;
@collett2023instinct]. The linking inference is theirs: the gaze is taken as a behavioural readout
of a stored, compass-referenced nest direction [Marr:A], and that this direction is computed by
integrating the walk is inferred from its dependence on the compass and the nest's invisibility,
not measured. Whether an analysed walk was an ant's first usually could not be decided, and *C.
fortis*, from featureless salt pans, makes no gaze-back stops in its learning walks
[@fleischmann2017species]. After their learning walks, *C. noda* novices captured at their first
feeder visit and released so that the home vector pointed away from the nest ran off medians of 3.8
to 4.6 m of a 5 m vector, more than after ten visits (significantly so in five of six comparisons),
when landmarks came into play; the authors conclude that foragers "rely on their path integrator
from their first feeder visit onward" [@fleischmann2018early] [Marr:A]. That test measures the
distance run off in a cue conflict, not the error of a homing run, direction accuracy was not
quantified, and the ants had made days of learning walks. Bumblebees (32 of 33) fixate the nest
within the first 5 cm of their first learning flight, which the authors argue, without testing it,
is likely achieved by path integration [@collett2023how]; honeybee first-flight studies displaced
the bees, which removes the vector [@capaldi1999role; @degen2016honeybees], and orientation flights
changed with the number of earlier flights rather than with age [@capaldi2000ontogeny] [Marr:A].
Structural change in the central complex and mushroom bodies after learning walks required UV
light with a naturally changing polarisation pattern [@grob2017role] [Marr:I], which the authors
read as initial calibration of the celestial compass, while the magnetic compass that guides the earliest gazes is
held to need none [@collett2023instinct]; the step from structural change to calibration is the
authors' inference, and the study does not show that the change is needed for accurate integration
[Marr:A/I]. In desert ants the integrator is therefore in use from the first excursions (for the
learning walks, through the authors' linking inference from the gaze), but every animal tested had
prior experience (walking inside the nest, learning walks or daylight), and no study was located
(search of 2026-12-07) that measures path-integration accuracy on a naive animal's first outbound
trip with that experience controlled. Early use is not innateness [Marr:C/A]. The nest-directed
stops reported in *Ocymyrmex* [@muller2010path] were made by experienced ants re-learning altered
surroundings [@fleischmann2017species] and do not bear on naive ants.

**Challenges and responses.** Inexact summation [@muller1988path] is no evidence against a stored
vector, since, as argued above, the error signature identifies the algorithm
[@vickerstaff2010coordinate] [Marr:C/A]. That the dance does not encode absolute distance
[@esch2001honeybee] is answered by noting that a code need only be homomorphic
to the quantity it is used to reproduce, and shared routes make it function
[@esch2001honeybee; @gallistel2017learning] [Marr:C].

**Assessment and open problem.** The integrator passes T1, T2 and T3 [Marr:A]. Its signature is
a stored quantity, operations suited to it and context-indexed storage, not discreteness of
values. It is in use from a desert ant's first excursions, but whether its architecture is innate
has not been tested with prior experience controlled [Marr:C/A]. Where
long-term vectors are stored, and whether in the format of the running integrator, is unknown.

## 3. The insect central complex: a vector calculator assessed level by level

**Thesis.** The insect central complex holds heading as a bump of activity on a ring attractor,
rotates it by angular velocity, represents two-dimensional vectors as sinusoidal activity
profiles, adds them, stores a goal angle and compares heading with goal to steer. It meets
Gallistel's homomorphism and operations criteria; whether it meets the read/write memory
criterion is unsettled; and it is a dedicated calculator.

**Heading.** In the locust, polarisation-sensitive neurons of the protocerebral bridge form a
columnar, map-like representation of celestial polarised-light (E-vector) orientation, the input
to a sky compass [@heinze2007maplike] [Marr:I]. In walking *Drosophila*, ellipsoid-body (E-PG)
neurons encode azimuth: they track landmarks when visible, integrate self-motion in darkness,
and with neither cue hold the estimate by persistent activity [@seelig2015neural] [Marr:A/I].
Covariation with heading under both inputs, plus persistence without either, is what links this
activity to a stored heading variable. The network is a *ring attractor*, a recurrent circuit
whose stable states form a ring: an optogenetically written bump is maintained "with naturalistic
dynamics", and local excitation with global inhibition enforces a single heading
[@kim2017ring] [Marr:A/I]; persistence of an artificially written bump and uniqueness of the bump
are the dynamical signatures that identify the attractor algorithm in these neurons. Shifting
neurons (P-EN) rotate the bump in proportion to angular velocity, are required for tracking heading in darkness, and resemble mechanisms long proposed
for rodent head-direction cells [@green2017neural; @turnerevans2017angular] [Marr:A/I]. Compass
neurons are required for straight flight relative to a sun stimulus [@giraldo2018sun] [Marr:I].

**Vector arithmetic and steering.** A *Drosophila* circuit computes allocentric (world-referenced)
travelling direction by "mapping two-dimensional vectors onto sinusoidal patterns of activity
across distinct neuronal populations, with the amplitude of the sinusoid representing the length
of the vector and its phase representing the angle" [@lyu2022building] [Marr:A/I]. Such a
sinusoid is a *phasor*; summing phasors adds the vectors they encode. In a companion study, PFNd
and PFNv neurons multiply translational velocity by heading, their convergence on hΔB neurons
rotates body-centred velocity into world coordinates, and perturbing PFNd disrupts path
integration [@lu2022transforming] [Marr:A/I]. The two papers share authors (Lyu and Maimon), so
they are not fully independent, and integration of this signal into a path memory is anticipated
("should" be possible), not shown. FC2 neurons carry an allocentric goal angle, and PFL3 neurons,
tuned to heading and goal, turn their comparison into an egocentric steering signal
[@mussellspires2024converting] [Marr:A/I]. An independent laboratory found that PFL3R, PFL3L and
PFL2 neurons receive heading copies whose reference frames are offset about 120 degrees from one
another, each compared with a common goal vector, jointly setting turning direction and steering
speed [@westeinde2024transforming] [Marr:A/I]. An anatomically constrained bee model places the
home vector, as ongoing activity, in putative integrator cells (CPU4), a hypothesis
[@stone2017anatomically] [Marr:A/I]. The fly connectome contains motifs suited to vector
computation, fly and locust head-direction circuits have been compared, and a bumblebee
projectome maps the homologous neuropils [@hulse2021connectome; @pisokas2020head;
@sayre2021projectome] [Marr:I]; theory shows that a handful of neurons can maintain accurate
continuous variables [@noorman2024maintaining] [Marr:A/I]. Models of vector recall and shortcuts
in this circuit remain hypotheses [@lemoel2019central; @goulard2023emergent;
@honkanen2019insect] [Marr:A/I].

| Marr level | What is established | Key sources | Status |
|------------|---------------------|-------------|--------|
| C | Home vector by integrating heading and speed; goal vectors; steering by heading–goal comparison | Section 2 | Replicated in ants, bees, flies |
| A | Heading as a ring-attractor bump; rotation via shifted copies; vectors as phasors added by summation; goal compared with offset heading copies | @seelig2015neural; @kim2017ring; @lyu2022building; @westeinde2024transforming | Heading replicated; addition in companion papers; steering in two laboratories |
| I | Identified columnar cell types (E-PG, P-EN, PFN, hΔB, FC2, PFL); connectome; homologues in locust and bee | @heinze2007maplike; @hulse2021connectome; @sayre2021projectome | Replicated |
| Gap | Long-term vector store; neural ephemeris | none | Unknown |

**Does this count as symbol manipulation?** On homomorphism and operations, yes: a heading
variable held without its stimulus and rotated by angular velocity, and vectors encoded by phase
and amplitude and combined by rotation and addition, form a structure-preserving map from the
geometry of motion into neural activity, with operations appropriate to what is encoded
[@lyu2022building; @gallistel2017learning] [Marr:C/A/I]. The link runs through the algorithm: the
behavioural description is matched to a physiologically identified operation, carried out by
identified cell types. On read/write memory the case is unsettled. In dung beetles (*Scarabaeus
galenus*), cold anaesthesia diminished both components of the home vector, distance before
direction, the first evidence that path-integration memory needs a cold-sensitive process,
consistent with ongoing activity [@yilmaz2022cold] [Marr:I]. But ant vectors persist for days
[@ziegler1997timecourses] and bumblebees recall several long-term vectors by place
[@patel2024parallel], which requires a store written, retained and addressed independently of
the running integrator [Marr:A/I]: a value retained for days alongside other selectively
retrieved values cannot be the instantaneous state of one attractor that the next run
overwrites. This inference is the review's; the ant study itself stresses how short-lived vector
memory is compared with landmark memory [@ziegler1997timecourses], so the bumblebee data carry most
of the weight. Gallistel's claim that such a store exists fits these data; its substrate is
unidentified [@gallistel2009memory; @gallistel2021physical] (Chapter 08). On generality, the
circuit applies a small, fixed repertoire of operations to a fixed set of variables, as the
adaptive-specialisation thesis predicts [@gallistel2000replacement] [Marr:A].

**Is the code discrete?** Note 03 classed the bump and phasor as analog magnitude codes failing
the charter's discreteness criterion; following note 14, that verdict holds for values, not
variables. The bump is laid over a fixed set of columns [@seelig2015neural;
@hulse2021connectome], but columns are D3 [Marr:I]. A continuous quantity can be carried by a
few channels, as a Fourier basis carries a continuous function, and the operations that read the
bump (phasor summation, comparison through offset copies) are sensitive to continuous phase
[@lyu2022building; @westeinde2024transforming]. The heading *value* is analog in format and fails
D2; the heading *variable* is a distinct register read by type-specific operations and meets D1
[Marr:A]. Nor does the analog running
integrator settle the format of the durable store: Gallistel argues that rate codes for
quantities are "energetically inefficient and computationally awkward" and that "a combinatorial
code is more plausible" [@gallistel2017coding] [Marr:A/I]. Whether attractor dynamics implement a
discrete symbolic algorithm is the subject of Chapter 12. **Open problem:** no study has recorded
a long-term food or home vector in an insect brain, whether in the central complex, the mushroom
bodies or elsewhere.

## 4. Vertebrate dead reckoning and the hippocampal-entorhinal implementation

**Thesis.** Mammals path integrate, and the hippocampal-entorhinal system holds a dedicated
population code for each variable of a vector-navigation calculator. Causal evidence linking grid
cells to path integration is convergent but not unanimous. The computational description matches
the insect one; the algorithm differs, because mammals integrate *position* in a multi-module
periodic code from which vectors must be computed.

**Behaviour.** Gerbil mothers retrieving pups in darkness return home in a straight line
[@mittelstaedt1980homing] [Marr:C]. They integrate vestibular rotation signals over a variable
proportional to progress along the path, compensating brisk passive rotations but not very slow,
sub-threshold ones, nor passive sideways shifts, so translation is measured relative to the
substrate rather than by linear accelerometers [@mittelstaedt1980homing] [Marr:A]. Reviews treat
mammalian path integration as firmly established and show that it interacts with landmarks
[@etienne2004path; @etienne1996path] [Marr:C/A]. Blindfolded sighted and blind adults responded
systematically to route manipulations when returning to an origin, though poorly, with error
patterns inconsistent with representing only the origin and little effect of visual experience
[@loomis1993nonvisual] [Marr:C/A]. A congenitally blind two-and-a-half-year-old took appropriate
new paths between objects, read as inference from the Euclidean properties of the layout (a
single-child case study) [@landau1981spatial] [Marr:C]. Wang and Spelke argue that human
navigation rests on egocentric updating, view-dependent place recognition and reorientation
rather than an enduring allocentric map [@wang2002human] [Marr:A] (Chapter 05).

**The codes.** Eight of 76 rat hippocampal units responded solely or maximally when the animal
was in a particular place facing a particular direction, the first place cells
[@okeefe1971hippocampus] [Marr:I], from which O'Keefe and Nadel proposed the hippocampus as an
allocentric metric cognitive map [@okeefe1978hippocampus] [Marr:C/I]. About 26% of postsubicular neurons are
head-direction cells, firing as a function of head azimuth regardless of location
[@taube1990head] [Marr:I]. Head-direction population activity lies on a one-dimensional ring
invariant across waking and REM sleep [@peyrache2015internally; @chaudhuri2019intrinsic]
[Marr:A/I]; an internally organised, invariant ring-shaped state space is the signature of a ring
attractor, the algorithmic class of the insect compass. Medial entorhinal *grid cells* fire at
the vertices of a triangular lattice; the map is anchored to landmarks but persists without them,
"suggesting that grid cells may be part of a generalized, path-integration-based map"
[@hafting2005microstructure] [Marr:I]. Path integration through a periodic synaptic matrix scaled
by a speed signal was proposed early [@mcnaughton2006path] [Marr:A/I], and continuous attractor
models driven only by velocity and heading integrate accurately over roughly 10 to 100 m and 1 to
10 minutes, so they need periodic resetting [@burak2009accurate] [Marr:A]. Each grid module's
activity lies on a torus, preserved across environments and from waking to sleep, as these models
predict [@yoon2013specific; @gardner2022toroidal] [Marr:A/I]. Grid cells in crawling bats were
recorded without continuous theta oscillations and with almost no theta modulation of spiking,
which the authors presented as strong evidence against oscillatory-interference models, in which
interference between somatic and dendritic theta-band oscillations in single neurons turns a
temporal oscillation into a spatially periodic grid; the rival class is network models based on
attractor dynamics [@yartsev2011grid] [Marr:A/I]. The conclusion is contested in print. Barry,
Bush, O'Keefe and Burgess argued that the bat data "may be consistent with these models, with the
apparent lack of theta rhythmicity reflecting slow movement speeds and low firing rates"
[@barry2012models]; Yartsev, Witter and Ulanovsky replied that the comment's rat comparison set
was biased (only 58% of its grid cells theta-modulated, analysed during near-immobility), that the
bat data "have adequate statistical power to detect theta rhythmicity—if it was present", and that
the comment ignored their disproof of "second generation" models, and upheld their interpretation
[@yartsev2012reply] [Marr:I]; both items are known here only from their abstracts, the full
texts being closed.

Later work tested both of the comment's explanations without settling the exchange. *Slow
movement.* In flight, which sped movement up almost two orders of magnitude relative to crawling
and raised firing rates, only 2 of 55 bat hippocampal place cells (3.6%) were theta-modulated, no
more than chance at the population level, which the authors judged "incongruent with
dual-oscillatory models" [@yartsev2013representation]; none of 125 medial entorhinal cells recorded
in flight, grid cells included, reached the threshold for theta modulation [@ginosar2021locally];
and only 9% of 2,472 flights showed detectable hippocampal field-potential theta, whose authors,
citing the comment for the possibility that theta appears in flight, conclude that "even during
flight, continuous theta oscillations are absent in the bat hippocampus" [@forli2025replay]
[Marr:I]. *Low firing rates and a slower rhythm.* A methods study showed that autocorrelogram
measures of rhythmicity are biased by firing rate and suggested that the bat recordings may have
lacked the data to test rhythmicity robustly, though its more sensitive method also detected none
in bat grid cells [@climer2015examination]. A further objection, that the bat rhythm may simply be
slower, draws on whole-cell recordings in which bat entorhinal neurons lacked theta-frequency
membrane resonance [@heys2013bat], described in a later study, together with a 2016 follow-up not
read here, as showing low-frequency resonance at 1.6 to 3.0 Hz [@eliav2018nonoscillatory]; the
recording authors read their result as either a different grid mechanism in bats or no theta
contribution to grid firing in either species [@heys2013bat] [Marr:I]. Eliav and colleagues
answered both objections: none of 166 bat cells, including 44 high-rate CA1 interneurons and 25
grid cells recorded while crawling, was significantly rhythmic anywhere from 1 to 20 Hz by both of
two methods, against 67% of rat medial entorhinal cells [@eliav2018nonoscillatory] [Marr:I]. The
high-rate test rests on hippocampal interneurons, not entorhinal cells. *Phase coding without
oscillation.* In the same 2018 study, bat spikes locked to non-rhythmic field-potential
fluctuations (44% of CA1 principal cells, 20% of medial entorhinal grid cells), and 23% of CA1
place cells showed phase precession; these fractions are lower than in rodent CA1, in entorhinal
cortex precession was shown only in examples, and all phase analyses used crawling data
[@eliav2018nonoscillatory] [Marr:I/A]. The authors read spike phase as a position code carried by a
non-rhythmic vehicle, and conclude that the absence of rhythmicity "strongly argues against
classical 'oscillatory interference models' of grid cells", granting that "some non-classical
versions of the model may be compatible" but require "non-trivial assumptions"
[@eliav2018nonoscillatory]. *The modellers' response.* Oscillatory-interference and related
modellers replied that their models need no theta: a hybrid interference-attractor model forms
grids with a 1.5 Hz baseline [@bush2014hybrid], a rebound-spiking model generates grid-like
patterns across a range of resonance frequencies, including the low ones found in bats
[@hasselmo2014grid], interference models "do not require theta oscillations"
[@orchard2015oscillatorinterference], a nonoscillatory model of 3D grid cells shares many of their
features [@horiuchi2015grid], phase coding may occur against a highly irregular baseline
[@bush2019neural], and in simulation grid-cell phase precession survives an arrhythmic baseline
[@bush2020advantages] [Marr:I/A]. In those simulations the grid pattern is imposed rather than
generated, and the paper describes the 2018 grid-cell phase code as coming from flying bats,
whereas those grid cells were recorded while crawling [@bush2020advantages;
@eliav2018nonoscillatory]. In flight, 37% of hippocampal place cells lock to the wing-beat cycle of
about 8 Hz, 45% of these with phase precession relative to it, and decoded position sweeps ahead of
the bat [@forli2025replay], which two of the comment's authors read as theta-like phase coding
resembling rodent data [@bush2025neural]; these are place cells, not grid cells, and the sources do
not explain why the 2013 and 2025 flight recordings differ [Marr:I]. In other non-rodents theta
comes in bouts rather than continuously. In head-fixed monkeys 13 of 23 entorhinal grid cells were
nevertheless theta-modulated and phase-locked to the intermittent theta, and the authors conclude
that oscillation-based models "will need to be adapted" to intermittent theta and saccadic
exploration [@killian2012map]; in freely moving marmosets hippocampal theta came in short bouts not
consistently coupled to place-cell activity, and no grid cells were recorded
[@courellis2019spatial] [Marr:I]. The later evidence therefore counts against classical,
theta-based interference models, but the revised, theta-independent class is not refuted, and no
source read decides which mechanism generates the grid; the exchange stays contested [Marr:I]. On
this review's reading, both model classes are implementational proposals for the same periodic
code, so the exchange bears on how the code is generated, not on its format or on the symbolic
reading of it [Marr:A/I].

Objects and goals are vectors: medial
entorhinal cells fire at a given distance and direction from objects, irrespective of the object's
identity or location [@hoydal2019objectvector];
bat CA1 cells encode goal direction, including occluded goals, and goal distance
[@sarel2017vectorial]; rat place fields are directionally polarised into vector fields whose
population-level field converges on the goal and shifts when the goal moves
[@ormond2022hippocampal] [Marr:A/I]. An algorithm for computing goal
vectors from grid codes exists [@bush2015using] [Marr:A], but no read-out during navigation has
been shown.

**Causal tests.** Removing NMDA receptors from the retrohippocampal region disrupted grid firing
and impaired path integration in mice while sparing other spatial cells [@gil2018impaired]
[Marr:I/C]; the double selectivity, one code removed and one computation impaired, licenses the
inference that the code carries a variable of that computation. Medial but not lateral
entorhinal lesions impaired rat path integration, and entorhinal or parietal lesions made homing
inaccurate [@vancauter2013distinct; @parron2004evidence] [Marr:I]. Anterior thalamic inactivation
disrupted both head-direction and grid signals [@winter2015disruption] [Marr:I], as models
require if heading feeds the position integrator.

**Challenges and responses.** In complete darkness mouse grid cells lose periodicity even with
head-direction signals largely intact [@chen2016absence], and grid scale changes with a familiar
environment's size and shape [@barry2007experiencedependent]. Attractor models expect integration
to need resetting [@burak2009accurate], and cell-pair and toroidal structure survive field
deformation and sleep [@yoon2013specific; @gardner2022toroidal], so integrator and calibration
are separable [Marr:A/I]; the mouse–rat–bat difference is unresolved. The hippocampus proper may
not be needed: hippocampectomised rats homed by path integration in one study
[@alyan1999hippocampectomized] and failed in another [@maaswinkel1999hippocampectomized];
patients with medial temporal lesions matched controls after blindfolded paths of up to 15 m
[@shrager2008neural], but in parallel human and rat studies patients succeeded only on direct
paths with the target reached within 20 seconds, which the authors attribute to working memory,
while hippocampal rats failed even on paths under 1 m [@kim2013contrasting] [Marr:I]. Medial
entorhinal involvement in rodents is well supported; the necessity of the hippocampus proper is
contested. The bat data, now including flight, count against classical, theta-based
oscillatory-interference models; whether they exclude the revised class, which needs no theta, is
contested, as set out above [@barry2012models; @yartsev2012reply; @eliav2018nonoscillatory;
@orchard2015oscillatorinterference; @bush2020advantages] [Marr:I]. A further challenge is a target
of refutation: networks trained on path integration developed grid-like units
[@banino2018vectorbased; @cueva2018emergence], read as showing that grids follow from the task;
sweeps show that such units depend on "particular, non-fundamental, and post-hoc implementation
choices" rather than the task [@schaeffer2022free] [Marr:A]. Sorscher and colleagues defend
their constraints as biologically plausible [@sorscher2023unified], but that paper is not a reply
(an earlier version was among the targets), and on either view grids need constraints beyond the
task.

**An analog-valued, digit-structured code.** The grid code is neither a simple analog magnitude
nor a digital numeral. It has a few anatomically overlapping modules, each with its own scale and
orientation, that can respond independently to environmental geometry, a "discrete topography"
unlike graded sensory maps [@stensola2012entorhinal] [Marr:I]. Coding economy predicts module
scales in a geometric progression with ratio √e for idealised neurons, or 1.4 to 1.7 for
realistic ones, as measured [@wei2015principle] [Marr:I/A]. The population is "fully
combinatorial in capacity", with excess capacity for error correction and arithmetic properties
that ease updating [@fiete2008grid], an "error-correcting code for analog variables"
[@sreenivasan2011grid] [Marr:A]. In Lewis's terms it is multi-digit [@lewis1971analog], the mark
of digital structure, yet each digit is a continuous phase on a torus [@gardner2022toroidal], so
it fails D2 within each component [Marr:A]. Two consequences are this review's inferences: the
usual functional rationale for discrete values, robust storage and copying, is met here without
D2, which weakens D2 as a necessary condition of symbolhood [Marr:C/A]; and with module as role
and phase as filler, the code composes a position from parts by a fixed rule, a restricted
role–filler structure [Marr:A]. Whether downstream readers decode module by module is not
settled (Chapters 08, 13).

**Challenge: periodicity away from surfaces.** These readings assume a globally periodic code, and
recordings in three dimensions challenge that assumption. In flying bats, 3D grid cells kept a
characteristic distance between neighbouring fields "but lacked any global lattice arrangement";
the authors "suggest that global spatial periodicity is not central to the function of grid
cells", find it "less plausible that 3D grid cells are involved in general-purpose geometric
computations", and say existing attractor models "would need to be substantially modified"
[@ginosar2021locally] [Marr:A/I]. In rats foraging in a cubic lattice, grid fields were sparser,
larger, more variably sized and irregularly arranged, and the authors conclude that "grids may not
need to be regular to support spatial computations" [@grieves2021irregular] [Marr:A/I]. Two
responses keep the combinatorial reading. A model published before these studies encodes
higher-dimensional variables by random projections onto ordinary two-dimensional grid modules and
states that such fields "can be generated by neurons that combine activity from multiple grid
modules", a qualitative match [@klukas2020efficient] [Marr:A]; and a 2026 preprint, not peer
reviewed, from one of the bat groups reports periodic firing along structured flight paths in 70%
of multi-field medial entorhinal units, toroidal ensemble topology stable across flight and rest,
and firing well described by a hexagonal lattice on the plane of the flight, arguing that the
earlier loss of periodicity "can be reconciled by considering the ethological geometry of
movement" [@qi2026twodimensional] [Marr:A/I]. The linking inference (I to A) is that the
arrangement of firing fields gives the format of the position code: a global lattice supports the
periodic, multi-digit reading above, and local order alone does not. Whether the grid code is
globally periodic away from two-dimensional surfaces is therefore contested; the multi-digit
reading above, and the D2 inference drawn from it, rest on the two-dimensional case [Marr:A].
**Open problem:** the read-out of vectors from the grid code, its format in three dimensions, and
the role of the hippocampus proper.

## 5. Celestial compasses and the learned ephemeris

**Thesis.** A sun compass requires a learned function from time of day to solar azimuth, the
*ephemeris*. On Gallistel's reading the bee case separates an innate function form,
experience-set parameters and a store integrating observations across hours; the innate form and
landscape-anchored storage are shown, while the parametric component awaits a direct test (see
the challenge below). The bird star compass solves the same problem with a time-independent
reference learned from celestial rotation.

**The ephemeris.** Honeybees reared to see the sun only in the late afternoon were tested on an
overcast morning. Their dances indicated a sun about 180 degrees from the average evening azimuth
all morning, switching to the evening azimuth around noon; the authors conclude that bees are
"innately informed of the general pattern of solar movement" and represent parts of its course
they have never seen [@dyer1994development; @dyer1996suncompass] [Marr:C/A]. On Gallistel's
account the ephemeris learner "has built into it" that the sun is in the east in the morning and
the west in the afternoon, with learning adjusting the parameters of this a priori function
[@gallistel2000replacement] [Marr:C]. The parameters are implicit in sightings of the sun against
the horizon at different times, so each must be carried forward in memory and combined with
later ones; the result feeds both dead reckoning and the dance [@gallistel2017learning;
@gallistel1990organization] [Marr:C/A]. Alternative models of the learning have been compared
[@dickinson1996insects] [Marr:A]. Bees moved into a differently oriented twin landscape danced as if the
sun's course were fixed to the natal panorama, so the ephemeris is stored relative to the
landscape [@towne2008connection] [Marr:A].

**Time compensation elsewhere.** Clock-shifted homing pigeons changed their bearings as the
shifted clock predicts, demonstrating a time-compensated sun compass in birds
[@schmidtkoenig1960sun] [Marr:A]. In monarch butterflies time compensation depends on circadian
clocks, the antennae are necessary, and antennal clocks likely supply the primary timing input
[@froy2003illuminating; @merlin2009antennal] [Marr:I]; flight-simulator studies characterise
monarch orientation as compass-based [@mouritsen2002virtual] [Marr:A]. The antennal finding
locates an input to the compensation without saying how it is computed.

**Star compasses.** Emlen's planetarium work concerns the star compass, not the sun compass.
Indigo buntings hand-raised without the
night sky could not select the migratory direction, and birds raised under a sky rotating about
a fictitious axis oriented relative to that axis: stellar cues are learned relative to the centre
of rotation, not given by an inherited star map [@emlen1970celestial; @emlen1967migratory]
[Marr:C/A]. Under a stationary planetarium sky, songbirds used a time-independent compass based
on learned star configurations that locate the rotational point [@mouritsen2001migrating]
[Marr:A]. Dung beetles orient by the Milky Way [@dacke2013dung] [Marr:C].

**Challenge and open problem.** The bee morning estimate is a step, a constant azimuth and then a
switch [@dyer1994development], not yet evidence that experience sets continuous parameters by
interpolation. A template plus landscape-anchored storage [@towne2008connection] already meets T1
and T2; the parametric claim awaits a test [Marr:A]. No neural store of the ephemeris has been found.

## 6. Birds at their true strength: dead reckoning, inherited vectors and learned maps

**Thesis.** The claim that path integration is shown "in insects and birds" must be qualified. In
birds it has been reported only at short range (walking geese, from one laboratory) and early in
development (young pigeons, from one laboratory's series, without established independent
replication). Long-distance homing in experienced birds relies on a map calculator reading
site-specific gradients, and first-time migrants typically run an inherited vector programme,
though juveniles of some species compensate for displacement. This section follows note 14,
which weighs the avian dead-reckoning evidence that note 03 did not.

**Avian dead reckoning.** Goslings and adult domestic geese walked straight home whatever the
shape of the outward route, with no difference between active and passive journeys; in two-leg
journeys the home direction was computed en route, but complete visual shielding during the
outward journey prevented homeward orientation, and the author concluded only that the results
"may be accounted for" by path integration [@vonsaintpaul1982geese] [Marr:C]. These data come from
one laboratory, in a book chapter, without modern replication; the same volume presented
cybernetic theory and evidence of path integration in a bird [@mittelstaedt1982homing]
[Marr:C/A]. Young pigeons transported in a distorted magnetic field or in darkness were
disoriented, an effect that shrank with age and was absent in experienced birds
[@wiltschko1978evidence; @wiltschko1982role; @wiltschko1985pigeon] [Marr:C/A]; the authors
conclude that compass-referenced path integration "is used only by very young, inexperienced
pigeons" [@wiltschko1999orientierungssystem; @wiltschko2017homing] [Marr:C]. Its independent
replication was not established.

**Against long-range dead reckoning.** Walcott and Schmidt-Koenig displaced pigeons under full
anaesthesia to test whether they gather navigational information en route; they note that
earlier anaesthesia experiments had given negative results (no sign that such information is
needed) and report that they independently obtained "essentially identical results"
[@walcott1973effect] [Marr:C]. Only this opening paragraph could be read: the anaesthesia
duration, the controls, the orientation and homing data and any caveat the authors drew remain
unconfirmed, so the study is cited for its stated outcome only, and the case below does not rest
on its details. Wallraff concludes that birds beyond familiar landmarks locate themselves
"neither by path integration nor by deducing it from location-specific solar, stellar, magnetic
or infrasonic signals", but need olfactory contact with local air, experience of home winds and
a compass [@wallraff2005beyond;
@wallraff2005avian] [Marr:C]. In 707 GPS-tracked foraging trips, Manx shearwaters oriented home
from hundreds of kilometres, timed departures to the distance home, and showed no loss of accuracy
with trip length, duration or tortuosity; the authors conclude that path integration cannot account
for this [@padget2019shearwaters] [Marr:C]. The birds' failure to encode intervening islands does
not separate path integration from a gradient map, since an insect home vector also ignores
obstacles; the absence of error accumulation does [Marr:C]. In familiar terrain pigeons follow
faithful routes robust to clock-shift, which fits landmark pilotage rather than dead reckoning
[@guilford2014route; @biro2004familiar] [Marr:A].

**Inherited vectors.** Starlings caught on migration in the Netherlands and released in
Switzerland diverged by age: adults corrected toward their wintering area, juveniles continued in
the direction, and possibly for the distance, expected from the capture site [@perdeck1958two]
[Marr:C]. A reassessment notes that juveniles may have learned the direction from flock-mates, so
"the jury is out" on innateness [@piersma2020rethinking]. Adult white-crowned sparrows displaced
3,700 km corrected rapidly; juveniles did not [@thorup2007evidence] [Marr:C]. Cleaner evidence
comes from hand-raised birds: blackcaps from either side of a migratory divide kept their
population directions, cross-bred offspring took intermediate directions
[@helbig1991inheritance], and a new genetically based direction spread within decades
[@berthold1992rapid] [Marr:C]. Hand-raised garden warblers change direction mid-season on an
endogenous schedule [@gwinner1978endogenously] [Marr:C/A]; whether distance is held as a time
programme is uncertain, and Gwinner cites evidence against the stronger version
[@gwinner1996circadian]. A clock-and-compass model reproduces juvenile ring-recovery spreads
without a map [@mouritsen1998modelling; @mouritsen2000mathematical] [Marr:C]. Two challenges move
the line between vector and map calculators without removing either: juvenile passerines
displaced to the Faroes compensated in some circumstances [@thorup2011juvenile], and juvenile
cuckoos responded like adults, suggesting an inherited map [@thorup2020flying]; conversely, some
experienced adults do not orient goal-ward after cross-continental displacement
[@kishkinev2016experienced] [Marr:C]. An inherited map would be a stronger nativist claim than an
inherited vector, specifying a function rather than a value.

**The map calculator.** Experienced reed warblers compensate for real and purely virtual magnetic
displacement [@chernetsov2008long; @kishkinev2015eurasian], and adults but not juveniles
reoriented when declination alone was changed [@chernetsov2017migratory] [Marr:C]. The
declination results conflict: robins and garden warblers did not respond
[@chernetsov2020evidence]; reed warblers given the full magnetic values of sites beyond their
range reoriented toward their corridor, but not to declination alone [@kishkinev2021navigation];
a later study found compensation when inclination and declination were changed together
[@packmor2024migratory] [Marr:C]. A multi-coordinate magnetic map in experienced migrants
survives; a declination solution to longitude is contested. Sea turtles have a partly geomagnetic
map, and turtles, salmon and some birds appear to imprint on the natal field
[@lohmann2004geomagnetic; @lohmann2022magnetic]; shearwaters' breeding recruitment tracks changes
in natal inclination [@wynn2020natal] [Marr:C/A]. Gulls displaced about 1,000 km west oriented
toward their migratory corridor unless the olfactory nerve was cut; after an eastward displacement
that turned out to lie within the corridor the groups did not differ. Samples were 3 to 8 birds
per group, and the authors conclude only that olfactory information "seems to be important ... in
some circumstances" [@wikelski2015true] [Marr:C]. Comparative reviews divide global navigation
into true navigation (map plus compass) and vector navigation (a compass course held for a distance or time), probably used at
different stages of a migration [@bingman2005mechanisms; @mouritsen2018long], and Holland calls
true navigation "a controversial field, with many conflicting and confusing results"
[@holland2014true] [Marr:C].

**Vector calculator versus map calculator.** The review draws the distinction as follows
[Marr:C/A]. A *vector calculator* stores a direction and a distance or duration and executes them
by compass and odometer or clock; it continues on course after passive displacement, and transport
conditions affect it. A *map calculator* computes position from at least two environmental
coordinates, compares them with stored goal values and derives a course; it compensates for
displacement to unfamiliar sites, ignores transport conditions and can extrapolate beyond
experienced values [@kishkinev2021navigation]. Extrapolation is the behavioural signature of an
operation over variables that applies to unencountered values, the charter's algebraic criterion
(T4) [Marr:C]. An inherited vector meets several of Gallistel's criteria: it is stored as heritable
variation [@helbig1991inheritance; @berthold1992rapid]; it is parametric, since hybrids are
intermediate, as a metric magnitude and not a categorical label predicts; it enters a compass
operation and is unpacked over time [@gwinner1978endogenously]. It does not enter subtraction
with a self-position estimate, so it is a read-only vector executed open loop, not a register in
a path integrator [Marr:A]. Since Gallistel takes DNA base-pair sequences as his model of
physically realised, addressable symbols [@gallistel2017learning; @gallistel2009memory], a
heritable vector fits his framework as a symbol written by evolution; its physical encoding is
unknown [Marr:I].

**Avian hippocampal codes.** Caching titmice show mammal-like place cells and ripples, non-caching
zebra finches weaker spatial firing [@payne2021neural]; about 12% of quail hippocampal-formation
neurons are head-direction cells [@benyishay2021directional]; flying barn owls show place and
flight-direction cells [@agarwal2023spatial; for background see @bentov2022spatial]; chickadees
have an entorhinal-like region with border and grid-like cells [@applegate2023entorhinallike]
[Marr:I]. In streaked-shearwater chicks, 22 of 95 medial-pallium cells were head-direction cells
whose population preferred north; the authors speculate about a magnetic compass for the first
migration, list alternatives, and do not address inheritance [@takahashi2022head] [Marr:A/I].
Hippocampal lesions in young pigeons before settling impaired later homeward orientation from
distant unfamiliar sites, though alternative interpretations are not excluded [@bingman1990avian];
the
hippocampal formation is needed for landmark-based pilotage but not for recalling a sun-compass
direction [@gagliardo1999homing] [Marr:I/C]. No avian recording during path integration, and no
causal test of avian grid-like cells, exists.

| Marr level | Insect central complex | Mammalian hippocampal-entorhinal system | Birds |
|------------|------------------------|------------------------------------------|-------|
| C | Home vector; goal vectors; heading–goal steering | Position by integrating self-motion; object and goal vectors; novel routes in bats | Inherited vector; learned gradient map; short-range path integration |
| A | Bump (phasor) over columns; phasor addition; offset heading copies [@lyu2022building] | Ring attractor [@chaudhuri2019intrinsic]; phase on each module's torus [@gardner2022toroidal]; vector-tuned cells [@sarel2017vectorial] | Heading and place codes (head-direction, place cells); grid-like cells in one species; path-integration algorithm unknown |
| I | Identified cell types; connectome [@hulse2021connectome] | Discrete modules [@stensola2012entorhinal]; causal disruption [@gil2018impaired] | No layered cortex; entorhinal-like region [@applegate2023entorhinallike]; no causal test |

Insects integrate the home vector and mammals integrate position [Marr:C/A]. Both hold heading
in a ring attractor, and mammals hold position in toroidal attractor states; the insect home
vector is held, on the leading model, as ongoing activity in putative integrator cells,
consistent with its cold sensitivity, but no recording has shown it [@stone2017anatomically;
@yilmaz2022cold] [Marr:A/I]. The avian column is thinnest at every
level. **Open problem:** no bird study manipulates the odometer and predicts a specific over- or
undershoot, as the stilts-and-stumps test does.

## 7. Cognitive maps and novel shortcuts: what the dispute is about

**Thesis.** The cognitive-map dispute is not between symbols and associations. Both camps posit
stored vectors, stored views and path integration; they divide over whether vectors and places
are integrated in one metric frame supporting arbitrary vector subtraction. Bumblebees show what
their authors call the foundational elements of a decentralised vector-based map, while a unified
metric map in bees remains contested; wild bats show map-like navigation; and laboratory rats do
not reliably meet the shortcut criterion.

**The criterion.** Tolman's "cognitive map", a "comprehensive" rather than "strip" map inferred
from rats choosing new paths toward a former food direction, was not described as metric or
allocentric [@tolman1948cognitive]; O'Keefe and Nadel specified it as an allocentric metric
representation [@okeefe1978hippocampus] [Marr:C]. Novel shortcuts became the test. The record
includes a failed replication: Gould reported landmark maps in bees [@gould1986locale], Dyer
found route-based memories instead [@dyer1991bees], and Wehner and Menzel reviewed the question
critically [@wehner1990insects]. Bennett argued that no animal had been conclusively shown to
have a cognitive map because simpler explanations of shortcutting were invariably possible
[@bennett1996animals] [Marr:C].

**Bees.** Radar-tracked displaced foragers flew straight to the hive, or to the feeder and then
home, from locations beyond the visual catchment of either goal, meeting two map criteria:
setting course from arbitrary places and choosing between goals [@menzel2005honey] [Marr:C/A].
Recruits took novel shortcuts in both directions between danced and learned sites with beacons
and panorama excluded, so both vectors share a frame; whether that frame is vector integration or
a geocentric map was left open [@menzel2011common] [Marr:A]. Bees whose sun compass was shifted
by anaesthesia homed with unchanged accuracy after discovering their error, which the authors say
excludes the hypothesis that all bees have in memory is snapshots, each paired with a
sun-referenced home vector [@cheeseman2014wayfinding] [corrected by verifier] [Marr:A].
Gallistel reads such shortcuts as productivity: machinery that computes one range and bearing
computes arbitrarily many [@gallistel2017learning] [Marr:C] (Chapter 01). Thirteen researchers
replied that the argument assumes terrain information sufficient to localise but not to guide
[@cheung2014still], and the authors held their interpretation [@cheeseman2014reply] [Marr:A]. A
decentralised model with several vector and landmark memories reproduces shortcut-like behaviour,
and desert ants use path integration and landmarks "in a strictly cue-dependent procedural way"
[@cruse2011need; @wehner2008desert; @knaden2006importance] [Marr:A]. Menzel defends a map of
picture memories bound into geographic nodes [@menzel2023navigation]; a historical analysis
traces the dispute to different epistemic aims [@dhein2023cognitive]; the toolkit camp replies
that it finds metric maps unnecessary, not cognition absent [@wehner2023cognitive] [Marr:C].
Parallel long-term vectors in bumblebees [@patel2024parallel] supply ingredients for vector
subtraction without settling whether a unified frame exists [@lemoel2019central] [Marr:A].

**Vertebrates.** Tolman's criterion states a test; laboratory rats do not reliably pass it
(note 14, correcting note 03). Rats given 110 training trials on a route did not take a novel shortcut
when that route was blocked, even after further training; naive rats did so only after
unrewarded pre-exposure to the shortcut, and the authors conclude that rats lack the capacity for
this novel spatial inference despite their dedicated codes for location and direction
[@grieves2013cognitive] [Marr:C]. The test was built to replicate, "on a conceptually analogous
task", a child study [@grieves2013cognitive]: Hazen, Lockman and Pick found that in 3- to
6-year-olds who had learned a route through a large-scale environment, knowledge of the reversed
route developed before knowledge of the reversed landmark sequence, "inference ability develops
last", and younger children's representations were "routelike and poorly integrated"
[@hazen1978development] [Marr:C/A]. The linking inference (C to A), drawn by Hazen and
colleagues, is that success on the inference test indexes how integrated the stored spatial
representation is. The
rat and child tasks are analogous by design, not matched in age or procedure, and the child
abstract does not give the ages at which children passed, so the comparison shows only that rats
failed a rat version of the child ability that developed last, not a matched contrast [Marr:C].
Other designs are positive: rats chose correct novel routes above chance on some tests
in an enclosed maze [@roberts2007rats], and hamsters that had explored a linking path preferred a
novel shortcut [@chapuis1987role] [Marr:C]. The clearest mammalian case is in the field: 172 wild
fruit bats flew straight, goal-directed routes with frequent shortcuts that non-map strategies
failed to explain, and displaced bats homed directly [@toledo2020cognitive;
@tsoar2011largescale]; vervet monkeys plan efficient multi-destination routes
[@cramer1997vervet; @gallistel1996computations] [Marr:C].

**A relational spatial rule.** Clark's nutcrackers trained to search halfway between two
landmarks of varying separation searched at the new halfway point for new separations, using
bearings to find the line and a separate computation of the place along it
[@kamil1997seedstoring] [Marr:C/A]. Half, quarter, constant-bearing and constant-distance groups
all transferred to new distances, the last least well, and followed small but not large array
rotations [@kamil2000geometric] [Marr:C/A]. Nutcrackers, pigeons and jackdaws all learned the
task, differing quantitatively in ways that track natural history; nutcrackers and pigeons
transferred well to novel inter-landmark distances, while the jackdaw transfer results were
inconclusive [@jones2002comparative] [Marr:C]. The rule is goal = L1 + *k*·*d*, with *d* the
inter-landmark vector and *k* fixed by training, so transfer to untrained *d* is the T4
signature. It falls short of a strict test, and the inference drew a published critique
[@biegler1999how]. As Kamil and Jones summarise it, Biegler, McGregor and Healy proposed that a
bird storing a vector for each training separation and averaging the vectors of the two nearest
at a novel separation would search at the halfway point without any general halfway rule
[@kamil1999how] [Marr:A]. In their reply Kamil and Jones state that the birds generalised
"to novel interlandmark distances within the range of distances used during training", accept
that the model agrees with their conclusion that the birds used the relation between the
landmarks, and state that "at least two features" of their data argue against it [@kamil1999how]
[Marr:C/A]. The critique's own text and the two features were not read, so the exchange is
reported through the reply. The 1997 transfer is therefore interpolation, which the averaging
model also produces; the later abstracts report transfer to new separations without saying
whether they lay outside the trained range [@kamil2000geometric; @jones2002comparative], so
extrapolation was not shown in the sources checked. The rule is also relational in distance but
anchored to an absolute frame in direction [@kamil2000geometric] [Marr:C/A]. Encoding bearings to
several landmarks [@kamil2001wayfinding; @gould2010scatterhoarding] could mimic halfway search;
that contrast is this review's inference, and bearings alone do not fix a point along the line, so
a distance-ratio computation is still needed [Marr:A]. On a touch screen pigeons kept distance and
direction to one landmark where humans searched in the middle [@spetch1996learning] [Marr:A].
**Open problem:** whether bees can subtract two vectors acquired in separate sessions, with views
controlled, would decide between a unified frame and a toolkit.

## 8. Geometric reorientation across species

**Thesis.** Disoriented animals of many species reorient by the shape of an enclosure. The
evidence supports a specialised, early-available computation over the distances and directions of
extended boundaries that sets heading, and refutes its strict encapsulation. In mammals, neural
evidence favours explicit boundary geometry over image matching; insects may differ.

**The finding.** Rats in a rectangular arena made *rotational errors*, choosing the geometrically
equivalent diagonal corner despite distinctive corner features; Cheng proposed "a purely geometric
module" encoding the metric shape of surrounding surfaces [@cheng1986purely;
@margules1988heading] [Marr:A]. Gallistel proposed that geometry fixes the principal axes of the
space, setting heading by congruence with a stored shape, possibly in an encapsulated module
[@gallistel1990organization; @gallistel1996computations] [Marr:C/A]. Chicks
[@vallortigara1990geometric], fish [@sovrano2002modularity], rhesus monkeys [@gouteux2001rhesus]
and toddlers [@hermer1994geometric] reorient by geometry; chicks, fish and monkeys also use
features, so the shared element is encoding geometry, not neglecting features [Marr:A] (children
and language: Chapters 05, 07). Chicks reared in circular cages used geometry as well as
rectangle-reared chicks [@chiandetti2008innate; @vallortigara2009doing] [Marr:C], and reoriented
by subtle three-dimensional relief rather than salient two-dimensional contours, against image
matching [@lee2012chicks] [Marr:A].

**Implementation.** Mice used features to recognise which chamber they were in but geometry alone
to recover heading, so place recognition and heading retrieval dissociate [@julian2015place]
[Marr:A]. In disoriented mice, CA1 map alignment was set by geometry, not by disambiguating
features, and predicted search trial by trial [@keinath2017environmental] [Marr:I]; subicular
boundary vector cells fire at given distances and directions from boundaries
[@lever2009boundary] [Marr:I]. A population tuned to boundary distance and direction supplies the
input a boundary-geometry heading computation needs, and the trial-by-trial match ties it to
behaviour [Marr:A/I]. In human virtual reality, landmark-relative learning shows overshadowing,
blocking and learned irrelevance, whereas boundary-relative learning is incidental and shows none,
"fundamentally different learning rules" supporting a geometric module "albeit for location
rather than orientation" [@doeller2008distinct] [Marr:A]. That paper is behavioural only; the
neural result is in a companion fMRI study, in which 16 men learned object locations tied either
to a circular boundary or to a single landmark, moved relative to each other between blocks:
learning of boundary-related locations corresponded to activation of the right posterior
hippocampus and learning of landmark-related locations to the right dorsal striatum, with higher
activation going with greater improvement on the next trial with the same object
[@doeller2008parallel] [Marr:I]. The linking inference (A to I) is that trial-by-trial covariation
of learning with regional activity assigns the two learning rules to distinct substrates; it
supports, but does not by itself show, that each region implements its rule. The hypothesised
regions were thresholded at P = 0.001 uncorrected on a priori grounds, hippocampal activity in
one phase did not simply track the boundary's influence, and the evidence is correlational, from
one small all-male sample [@doeller2008parallel] [Marr:A/I].

**Challenges and responses.** The first challenge is associative and stated only as a target:
Miller and Shettleworth let features and geometry compete for associative strength under a
Rescorla-Wagner-style rule, reproducing potentiation, blocking or independence
[@miller2007learning; @miller2008associative]; Pearce and colleagues showed that wall colour can
overshadow and block shape learning, and that transfer between a rectangle and a kite suggests
local rather than global shape [@pearce2004transfer; @pearce2006potentiation]. The responses: the
same laboratory found a landmark that did not overshadow or block shape learning even when not
less salient [@hayward2004failure], and a beacon that overshadowed shape learning in only one of
five experiments, otherwise leaving it intact or facilitating it [@pearce2001influence]; human
boundary learning resists cue competition [@doeller2008distinct]; the module was revised to
separate the three-dimensional layout of extended surfaces from surface features, which serve as
beacons [@lee2010modular; @lee2010two; @lee2017boundary]; and hippocampal maps align to geometry
[@keinath2017environmental] [Marr:A]. The second challenge is view matching: panoramic
image-difference functions reproduce rotational errors [@sturzl2008information], a view-based
model mimics many aspects of rats' search in non-rectangular pools [@cheung2008information], and
ants' rotational errors
are "parsimoniously explained" by view matching [@wystrach2009ants; @wystrach2011geometry]
[Marr:A]. The chick-relief and mouse-alignment results answer it for vertebrates, and Cheng and
colleagues note possible cross-species differences, so view matching may suit insects but not
vertebrates [@cheng2013years]; bumblebees confuse
equivalent corners but combine geometry with colour [@sovrano2012spatial]. The third challenge is
experience: fish reared in circular tanks weighted geometry less against features
[@brown2007growing], and experience effects are among five reasons to doubt the module
[@twyman2010five]. The reply is that rearing alters weighting, not capacity, and chicks show no
rearing effect [@chiandetti2008innate; @vallortigara2009doing] [Marr:C/A]; innateness is contested
across species rather than refuted. Cheng and Newcombe proposed a "modified concept of
modularity" because the data could not discriminate among three processing models
[@cheng2005geometric]; a later review weighed five families of theory [@cheng2013years]; and
Cheng voiced his own doubts [@cheng2008whither] [Marr:C/A].

**Navigation geometry and form geometry.** Spelke and Lee distinguish a navigation system
recording distance and direction from extended surfaces and a form system detecting the shape of
small objects, combined by children as they master maps and language [@spelke2012core] [Marr:C/A].
Reorientation concerns the first. The comparative evidence on the second is the *geometric
regularity effect*: humans in all groups tested detect intruders far more easily among regular
quadrilaterals, whereas baboons did not, and a symbolic model of exact Euclidean properties fitted
humans while a convolutional model of vision fitted baboons [@sablemeyer2021sensitivity]
[Marr:A]. The effect was reported in two crows, with larger deviants than in the baboon study and
no model fitted [@schmidbauer2025crows], but a re-analysis (preprint, not peer reviewed) found
only the perceptual model to be a significant predictor [@sablemeyer2025response]; baboons show
a small symbolic contribution at slow presentation [@sablemeyer2026comparing], and
monkeys show graded "symbolic" weights that may largely reflect rotation-invariant encoding
[@li2026continuity] [Marr:A]. The model-comparison diagnostic itself is under strain: neural
networks trained on very large image sets now predict human performance on two shape tasks better
than the symbolic model, though they still fall short on geometric drawings [@pajot2026neural],
so "fitted by a network" no longer marks a non-symbolic code on its own. The response from the
symbolic side rests on evidence that does not depend on that comparison: congenitally blind adults
show the regularity effect in a tactile task, where the symbolic model predicts their performance
better than a visual network [@adriano2025sensitivity] [Marr:A]. The human difference in form
geometry is, on current evidence, a graded advantage rather than a categorical marker (Chapter
07). By contrast, reorientation
geometry is shared widely and early. **Open problem:** whether lesions of boundary-vector
populations abolish geometric reorientation while sparing feature-based place recognition.

## 9. Interval timing, time-place learning and what-where-when memory

**Thesis.** Animals store durations, rates and times of day as magnitudes with scalar variability,
compare them by ratio, bind them to places and contents, and retrieve the bound records
selectively. These are the variables on which the argument of Section 10 rests.

**Scalar timing.** The standard deviation of timed responses grows in proportion to the timed
interval (*scalar variability*, a form of Weber's law), so response distributions superpose when
rescaled, and decisions use ratios of remembered to elapsed time [@gibbon1977scalar;
@church1982temporal] [Marr:C/A]. In the *peak procedure*, where occasional unrewarded trials
reveal the time course of responding, rats stop timing during a gap in the signal and resume
afterwards, and peak time is largely separable from peak rate, which motivational changes mainly
affect [@roberts1981isolation] [Marr:A]; an information-processing model separates clock, memory
and comparator [@gibbon1984scalar], and rats appear to count and time with one accumulator
switched between modes [@meck1983mode] [Marr:A] (Chapter 04). Scalar properties show systematic
violations at very short and very long durations and in some schedules, some reconcilable and
some unexplained [@lejeune2006scalar] [Marr:A]. Timing implicates cortico-striatal circuits and
dopamine [@buhusi2005makes]. The Lund group reports that cerebellar Purkinje cells carry their
own learned timing memory [@johansson2014memory], which Gallistel cites for a cell-intrinsic
interval store [@gallistel2017coding], having earlier named intracellular signalling changes as
candidate duration codes [@gallistel2014time] [Marr:I] (Chapter 08). The result is replicated
within the Lund network [@johansson2015activation; @jirenhed2017learned;
@gallistel2022quantitative]; no independent replication or dedicated critique was located
(searched 2026-12-07). The account it challenges is network timing, in which different sets of
granule cells are active at different times during the conditioned stimulus [@medina2000timing],
and the Lund group had argued that one or two mossy-fibre impulses suffice to elicit a
conditioned Purkinje-cell response with a normal time course [@jirenhed2011time] [Marr:A/I].
Independent laboratories nonetheless treat the relative contribution of cell-intrinsic and
granule-cell network timing as unresolved [@raymond2018computational; @tenbrinke2015evolving]
and note the reliance on decerebrate preparations [@tenbrinke2015evolving]; an in vitro study
from the same research line reproduced the suppression of Purkinje-cell firing during the
conditioned stimulus but did not observe its adaptive timing, which the authors suggest
recording duration may explain [@gornov2026classical]; and the Lund group's response is a
passage-of-time model, a proof of principle from the same network, that reproduces the learned
response's invariance to the structure of the probe stimulus, which network-timing models do not
[@ricci2023computational] [Marr:I].

**Time, place and content.** Garden warblers learned which room provided food at each time of day
and kept that pattern when food was everywhere, implicating a timing mechanism that binds place to
time [@biebach1989timeandplace] [Marr:A]. Scrub jays searched for cached perishable worms after
short delays and avoided them after long ones, remembering what, where and when
[@clayton1998episodic; @clayton2003animals] [Marr:C/A]; rats show what-where-when memory and time
of day, and converging criteria make them a model of episodic memory [@babb2006episodic;
@zhou2009evidence; @crystal2021evaluating] [Marr:A]. Jays cached where they had learned they would
be hungry next morning, apparently independently of current motivation [@raby2007planning;
@correia2007western] [Marr:C]; Gallistel cites caching as requiring one operation over many
symbol combinations without a circuit for each [@gallistel2017learning] [Marr:A]. Suddendorf and
Corballis argue that mental time travel is uniquely human and that the planning studies leave
alternatives open [@suddendorf2007evolution; @suddendorf2008new]; Clayton and colleagues defend
the interpretation [@clayton2008response], and rodent work adds converging criteria
[@crystal2021evaluating]. The claim at stake here is bound what-where-when records [Marr:A];
conscious recollection is outside this review's scope.

**Durable, indexed records.** Nutcrackers recover caches above chance after 11 to 285 days
[@balda1992longterm] [Marr:C]; hippocampal lesions impair cache recovery in chickadees, and
food-storers have larger hippocampi [@sherry1989hippocampus; @krebs1989hippocampal] [Marr:I]. Such
memory implies many place records retrieved selectively, the store for which Gallistel argues
that addressable read/write memory is needed [@gallistel2009memory] [Marr:A/I]. During caching,
chickadee hippocampal neurons fire in sparse, barcode-like patterns unique to each cache and
reactivated at its retrieval, uncorrelated even for nearby caches with similar place codes, which
the authors liken to hash codes [@chettih2024barcoding] [Marr:A/I]; place cells also fire when
the bird gazes at a distant location [@payne2025remote] [Marr:A/I]. Against Gallistel's
three-part demand (unique addresses, retrieval by address, read/write with indirection), the
barcodes supply unique identifiers independent of content similarity; retrieval by address is
only partly shown, since reactivation occurs at the cache site and so appears cued by place, that
is, by content; indirection is untested [Marr:A]. This assessment is the review's. The substrate,
population activity, is not the intracellular store Gallistel predicts, so the finding supports
the algorithmic demand and leaves the implementational dispute open. **Open problem:** whether
barcodes persist across days and whether reactivating one biases search toward its cache.

## 10. The anti-associationist argument: informativeness, timescale invariance and the form of learning

**Thesis.** Gallistel and colleagues argue quantitatively that conditioning is the learning of
intervals and rates; that acquisition is governed by the information a conditioned stimulus (CS)
carries about the timing of the unconditioned stimulus (US), a timescale-invariant quantity; that
individual learning is abrupt, a claim now contested and partly revised by Gallistel himself
(below); and that such quantities cannot be encoded as a connection strength. The target, in one
sentence: contiguity-based associative models, exemplified by the Rescorla-Wagner rule, treat
learning as the trial-by-trial growth of a connection strength driven
by CS-US pairing.

**The claim and the evidence.** Conditioning "depends on the learning of the temporal intervals
between events and the reciprocals of these intervals, the rates of event occurrence", which
drive behaviour through decision processes in timescale-invariant models [@gallistel2000time]
[Marr:C/A]. In pigeon autoshaping, where pecking develops at a key whose illumination precedes
food, acquisition depends on the ratio of intertrial interval to trial duration (C/T), not their
absolute values [@gibbon1977trial] [Marr:C]. Balsam and Gallistel argue that temporal contiguity
has never been specified, that temporal relations are encoded from single experiences, and that
the speed of acquisition is proportional to the informativeness of the encoded relation, which
also explains the cue-competition results that motivated the Rescorla-Wagner model
[@balsam2009temporal]; a CS supports responding "if, and only if, it reduces uncertainty about the
timing of the next US" [@ward2013information] [Marr:C]. *Informativeness* is an
information-theoretic measure. In mice, associability rose in proportion to informativeness, and
fixing CS-US or US-US intervals had no effect [@ward2012conditioned] [Marr:C]. In 14 groups of rats
with C/T from 1.5 to 300, trials to acquisition followed C/T with a scalar relation close to that
in pigeons, terminal and intertrial responding tracked the corresponding rates, and the authors
conclude "that animals encode rates of reinforcement" [@harris2026information] [Marr:C/A].
Gallistel, Fairhurst and Balsam reported that individual learning curves across pigeon
autoshaping, rabbit and rat eyeblink, rat hopper entry, plus maze and mouse water maze show "an
abrupt, often step-like increase", and that the gradual group curve is an averaging artefact
[@gallistel2004learning] [Marr:A]; that claim is contested (see the challenges below).
Contingency defined as normalised mutual information is timescale invariant, and degrading it
below a critical value (0.25) degrades
performance [@gallistel2019contingency] [Marr:C]. Results from inside associative learning
converge: equal CS-shock pairings produce no fear conditioning when shock is equally likely
without the CS, and Rescorla argued that conditioning is learning relations among events
[@rescorla1968probability; @rescorla1988pavlovian] [Marr:C]; backward blocking, a change in
responding to a cue after training on another in its absence, shown in human contingency
judgement, cannot be produced by the original Rescorla-Wagner rule [@shanks1985forward;
@miller1995assessment] [Marr:A]; and boundary learning
resists blocking and overshadowing [@doeller2008distinct; @hayward2004failure] [Marr:A].

**The implementational consequence.** Gallistel and colleagues conclude that the properties of
long-term potentiation "do not explain the fundamental properties" of associative learning, which
is mediated by computations committed to the structure of specialised domains
[@gallistel2013neuroscience; @gallistel2014time] [Marr:I]. The linking inference is Gallistel's:
if what is learned is a quantity that must later be read back and entered into a ratio or
comparison, the store must encode a number in readable form, and a pairing-altered connection
strength does not [Marr:C/A/I]. The premise about synapses is disputed (Chapter 08); the
behavioural premises are those defended here.

**Challenges and responses.** Rats with identical intertrial-to-trial ratios but different
absolute durations differed in acquisition and terminal responding [@lattal1999trial], and Harris
and Gallistel concede that evidence outside pigeons "has been equivocal"
[@harris2026information]. The response is the
14-group rat study, in which acquisition followed C/T across a 200-fold range
[@harris2026information], and the mouse result [@ward2012conditioned] [Marr:C]. The scalar
violations [@lejeune2006scalar] matter less than they seem, because the argument needs only that
durations are stored as magnitudes compared by ratio [Marr:A]. The conflict between the rat
datasets is unresolved.

The step-like reading of individual curves [@gallistel2004learning] is the most contested
behavioural premise. Abrupt onsets are corroborated: in four rat experiments from a laboratory
independent of Gallistel's, all identified a trial at which responding rose abruptly in
individual subjects, earlier with a larger US [@morris2006effect], and in Gallistel's laboratory
most mice showed abrupt upward changes in head poking, often at session boundaries, with unstable
"asymptotic" performance [@papachristos2006autoshaped] [Marr:A]. Both studies located onsets with
a criterion or a change-point algorithm, the kind of analysis whose verdict the camp's later study
found to depend on method (below). The challenge concerns what
follows onset. Fitting Weibull functions to individual rats, as Gallistel and colleagues had
proposed, Harris found that "the emergence of responding was often delayed, after which the
response rate would increase relatively gradually across trials", fitted equally well by a
cumulative exponential with a response threshold, and read the data as consistent with an
associative strength incremented by error correction [@harris2011acquisition]; a later analysis
of a large sample of rats "confirms that responses are acquired and extinguish gradually", on a
decelerating curve proportional to the log of the number of trials rather than the exact shape an
error-correction rule predicts [@harris2022learning] [Marr:A]. Two of the Weibull model's three
parameters can be interpreted in the same way as those of the error-correction model
[@nihei2026interpretation], so, on this review's reading, a good Weibull fit does not by itself
favour a decision threshold [Marr:A]. Glautier's associative study of individual curves is not a
challenge of this kind: he reports individual human curves with "the same features
described by Gallistel et al. (2004)", and an associative model extended with memory buffers
reduced error by only about 6%, the author conceding that models such as the Rescorla-Wagner
model "are unable to provide accurate quantitative approximations to the observed learning
curves" [@glautier2013revisiting] [Marr:A]. The camp's response is a partial revision co-authored
by Gallistel. In the 14-group rat study, decile-by-decile fits for each rat favoured a steady
linear rise over a stepwise function (strongly in 69% of rats, the reverse in none) and over a
log function derived from an error-correction rule, though the authors caution that the linear
trend "should not be taken to indicate that a steady increase is routinely seen in the individual
subjects"; change-point parsing of the same records found a large first step followed by smaller
steps up and down. The authors write that "the new, more extensive data require a more nuanced
view", that the evidence "is to some extent dependent on the analytic method used", and that "the initial
large increment reflects an underlying decision process" whose latency falls as uncertainty about
the reinforcement rates diminishes, leaving later increments open [@harris2026information]
[Marr:A]. An abrupt onset of individual responding is therefore reported by several
laboratories, its timing tracking US magnitude and informativeness; the stronger claim that the
whole individual curve is a step, so that the gradual group curve is
only an averaging artefact, is contested. On this review's reading, the argument from
informativeness and timescale invariance does not depend on curve shape [Marr:C/A]. **Open
problems:** whether the C/T law holds
when absolute durations vary over two orders of magnitude at a fixed ratio, analysed curve by
curve; and whether decile fits, Weibull fits and change-point parsing classify the same
individual records differently.

## 11. What "specialised calculator" means, and why these systems are domain-restricted

**Thesis.** "Specialised calculator" has three components: (i) domain-specific inputs and
variables; (ii) innately specified function forms whose free parameters experience sets; (iii)
limited access by other systems. The first is well supported; the second is shown for some
innate forms (the ephemeris template, geometry use in chicks reared in circular cages, heritable
migratory direction) and, in the star compass, for experience-set values, but parameter fitting
in Gallistel's paradigm case, the ephemeris, is untested (Section 5), and for the insect path
integrator, the vertebrate path integrator and the interval timer an innate architecture is
assumed, not tested in the studies reviewed (the insect integrator is in use from a desert ant's
first excursions, but no study controls prior experience; Section 2); the third holds only
partially. No study known to
this review shows any of these systems composing its variables across domains or recursively.

**The position.** Gallistel argues for "the replacement of general-purpose learning models with
adaptively specialized learning modules", each embodying the structure of its domain, such as
position as the integral of velocity or the sun's daily course, with learning adjusting
parameters [@gallistel2000replacement; @gallistel1990organization] [Marr:C]. Allied positions hold
that memory systems multiplied because their problems are functionally incompatible
[@sherry1987evolution], that the evolution of intelligence consists in making originally
dedicated adaptations more widely accessible (Rozin's chapter, cited as background from its
bibliographic record; its text was not checked) [@rozin1976evolution], and, in a non-peer-reviewed
statement, that species-specific
predispositions shape what is learned [@gould1987learning] [Marr:C].

**Encapsulation and interaction.** Limited access is shown by the two ant odometers that do not
share information [@pfeffer2016optic], by heading retrieval that ignores features used for place
recognition [@julian2015place], and by distinct rules for boundary and landmark learning
[@doeller2008distinct] [Marr:A], which in one fMRI study had distinct hippocampal and striatal
correlates [@doeller2008parallel] [Marr:I]. Strict encapsulation fails: desert ants steer intermediate
courses when path integration and views conflict, all systems running in parallel in a
"heterarchical network" combined by weighted summation with no central executive
[@wehner2016steering], and celestial and terrestrial cues are integrated with weights
[@legge2014combining] [Marr:A]. Comparative reviews accept content-specific processing but question
sharp boundaries, and differ on human uniqueness: Shettleworth describes a mosaic of shared and
unique, modular and domain-general processes with uniquely human developmental mechanisms
[@shettleworth2012modularity; @shettleworth2010cognition], whereas Spelke and Lee locate it in
combining core systems through maps and language [@spelke2012core] [Marr:C].

**Why domain-restricted.** First, the innate function forms encode domain structure, so their
operations have nothing to apply to elsewhere [@gallistel2000replacement] [Marr:C]. Second, inputs
are fixed by dedicated sensors and pathways: polarised skylight, optic flow, stride, vestibular
rotation, boundary distance [@heinze2007maplike; @pfeffer2016optic; @mittelstaedt1980homing;
@lever2009boundary] [Marr:A/I]. Third, relational rules behave as properties of a navigation
calculator rather than of spatial relations in general: pigeons transfer the halfway rule in
open-field search [@jones2002comparative] but keep distance and direction to a single landmark on
a touch screen [@spetch1996learning], though the procedures differ [Marr:A]. Fourth, no study
known to this review shows an animal applying a navigation calculator's operation to a variable
from another domain. The nearest case is the evidence that
rats count and time with one accumulator switched between modes [@meck1983mode]: one mechanism
serving two magnitude domains. On this review's reading it qualifies rather than refutes the
claim, because the operation (accumulation) and the format (magnitude) are the same in both
modes, but it shows that the boundaries of a "domain" are themselves an empirical question
[Marr:A]. Gallistel's two theses, specialised learning and ancient,
widespread symbol processing [@gallistel2011prelinguistic], are reconciled if specialisation lies
in which functions are computed rather than whether computation is symbolic, an inference of this
review, not of the source [Marr:C].

**Against the four tests.** Taken together, and on this review's tally [Marr:A], each calculator
in the table below meets T1 and T2; T3 is met most clearly by insect vector memory, time-place
learning and cache memory; T4 only in restricted form. The magnitude codes have distinct
registers (D1) and none has differentiated values (D2), the grid code coming closest to digital
structure in two dimensions (Section 4). Operations extend to unencountered values in path
integration, where each outbound path is new, in the avian map calculator (extrapolation in one species) and in the
halfway rule (interpolation only). Role–filler structure appears only in fixed forms: module and
phase in the grid code, and one vector code applied whatever object anchors it in object-vector
cells [@hoydal2019objectvector]. The recommendation for Chapter 13 is therefore to treat D1 as
required and D2 as optional, a mark of notational formats.

| Calculator | Variables | Innate component / set by experience | Strongest evidence | Status |
|------------|-----------|--------------------------------------|--------------------|--------|
| Insect path integrator | Heading, distance, home, food and local vectors | Integration architecture (in use from desert ants' first excursions; innateness not tested) / vector values, landmark-indexed recall | @wittlinger2006ant; @knaden2006ant; @lyu2022building; @fleischmann2018early | Replicated; long-term store unknown; innateness not tested |
| Solar ephemeris | Time of day, solar azimuth | Pattern of solar movement / landscape-referenced course (parametric fitting untested) | @dyer1994development; @towne2008connection | Single studies |
| Star compass | Celestial rotation centre | Learning from rotation / star configuration | @emlen1970celestial; @mouritsen2001migrating | Rotation learning a single study; consistent second species |
| Vertebrate path integrator | Heading, grid position, object and goal vectors | Innateness not tested in studies reviewed / landmark calibration, grid rescaling | @gil2018impaired; @gardner2022toroidal | Convergent, not unanimous |
| Inherited migratory vector | Direction; duration or distance | Heritable direction / none (open loop) | @helbig1991inheritance; @thorup2007evidence | Scope contested |
| Avian map calculator | Gradient coordinates, goal values | Unknown / gradient values, natal imprinting | @kishkinev2021navigation; @wynn2020natal | Contested in detail |
| Geometric reorientation | Boundary distances and directions | Use of geometry / weighting against features | @cheng1986purely; @chiandetti2008innate; @keinath2017environmental | Core replicated; strict encapsulation refuted |
| Interval timer | Durations, rates, times of day | Clock architecture (assumed; not tested in studies reviewed) / interval and rate values | @gibbon1977scalar; @harris2026information | Replicated, with violations |
| Episodic cache memory | What, where, when; episode index | Unknown / each episode | @clayton1998episodic; @chettih2024barcoding | Behaviour replicated; barcodes single study |

## Summary

- Insect path integration stores a home vector in a geocentric frame and applies update,
  projection, reset, reload and suppression to it, with several vectors stored and recalled by
  place; stored quantity and operations are established [Marr:C/A]. The integrator is in use from
  a desert ant's first excursions, but whether its architecture is innate has not been tested
  with prior experience controlled [Marr:C/A].
- The insect central complex implements heading as a ring-attractor bump and vectors as phasors
  that are rotated, added and compared with a goal, the strongest case of a behavioural
  description traced through an identified algorithm to identified cells [Marr:C/A/I]; the store
  for long-term vectors is unidentified [Marr:I].
- Mammals path integrate with a dedicated code for each variable; grid cells are causally
  implicated, not unanimously, and the hippocampus proper is not clearly necessary; position,
  not the home vector, is integrated, in a multi-module code that is analog-valued but
  digit-structured [Marr:A/I]. Bats lack continuous theta in flight as well as crawling, and
  some of their grid cells phase-lock to a non-rhythmic field potential while crawling, which
  counts against classical, theta-based oscillatory-interference models of how the code is
  generated; the modellers reply that their models need no theta, and read the wing-beat-locked
  phase coding of flight place cells as theta-like; whether the data exclude the revised class is
  contested [Marr:I]. Three-dimensional recordings contest whether the code
  stays globally periodic away from surfaces [Marr:A].
- A sun compass rests on an innate ephemeris template that generates solar azimuths never seen
  and is stored relative to the landscape; parameter fitting from experience awaits a test, and
  bird star compasses are learned from celestial rotation [Marr:C/A].
- In birds, path integration has been reported only at short range and early in development,
  each by a single laboratory; experienced birds home by a map calculator, shown in one species to
  extrapolate beyond experienced magnetic values, and first-time migrants typically run an
  inherited, parametric, open-loop vector, though juveniles of some species compensate [Marr:C].
- The cognitive-map dispute concerns integration of stored vectors into one metric frame, not
  whether animals store representations; laboratory rats fail the novel-shortcut criterion in
  some designs, including a rat version of a child inference task, while wild bats show map-like
  navigation [Marr:C/A]. The nutcracker halfway rule transfers by interpolation within the
  trained range, which, a published critique argued, averaging stored vectors could also
  produce; the authors replied that two features of their data argue against that model, and
  extrapolation was not shown in the sources checked [Marr:C/A].
- Geometric reorientation is a widely shared, early-available computation over extended
  boundaries; controlled rearing supports innateness in chicks, but it is contested across
  species; in mice, geometry-aligned hippocampal maps predict search (one study); in humans,
  boundary and landmark learning follow distinct rules with hippocampal and dorsal striatal
  correlates (one fMRI study); strict encapsulation is refuted [Marr:A/I].
- Durations are stored as magnitudes with scalar variability and bound with place and content
  into durable records; chickadee barcodes give each cache a content-independent identifier, but
  retrieval by address and indirection are not shown [Marr:A/I]. A cell-intrinsic interval memory
  in Purkinje cells is reported within one network of laboratories, without independent
  replication, and its contribution relative to granule-cell network timing is unresolved
  [Marr:I].
- Acquisition in conditioning tracks the informativeness of the CS about US timing across a wide
  range of ratios, with unresolved exceptions; stored intervals and rates compared by ratio are
  the quantitative core of the anti-associationist argument [Marr:C/A]. An abrupt onset of
  individual responding, timed by US magnitude and informativeness, is reported by several
  laboratories using criterion or change-point methods, but the claim that whole individual
  curves are steps is contested, and Gallistel has co-authored a partial revision; on this
  review's reading, the argument from informativeness does not depend on curve shape [Marr:A].
- These systems are specialised calculators: discrete variables (D1) holding analog values (not
  D2), innate function forms (shown for some, assumed but not tested for the path integrators and
  the interval timer; experience-set values shown in the star compass but untested in the
  ephemeris), partial insulation, operations reaching unencountered values only in restricted
  cases, and no known cross-domain composition [Marr:C/A].

## Open questions

- Does imaging of candidate central-complex and mushroom-body populations in bumblebees, during
  recall of one of several stored vectors, reveal a vector-specific pattern that persists for
  hours without ongoing activity and whose selective disruption abolishes recall of that vector
  only?
- Does a long-term home or food vector survive the cold anaesthesia that impairs short-term
  home-vector memory? Survival would dissociate a durable store from the activity-based
  integrator.
- Can bees take a correct novel shortcut between two vectors acquired in separate sessions, with
  no shared landmarks visible and views controlled? Success would show vector subtraction in a
  common frame.
- Do bees given sun views at two separated times dance interpolated angles at intermediate,
  unexperienced times, as a parametric ephemeris predicts?
- Does manipulating a bird's odometer (treadmill-coupled floors for walking geese or chicks, or
  altered optic flow in flight) produce the over- or undershoot that path integration predicts?
- Do hybrid migratory directions map linearly from parental directions across their full range,
  with additive variance, as a metric genetic parameter predicts?
- Do juvenile cuckoos compensate for a virtual magnetic displacement in orientation cages, as an
  inherited map predicts?
- Do nutcrackers trained on the halfway rule over 40 to 80 cm search at the midpoint of 20 cm and
  160 cm arrays? Accurate extrapolation would meet the algebraic criterion strictly, and would
  also separate a halfway rule from averaging the vectors of the nearest trained separations,
  which predicts search displaced toward distances typical of training.
- Does a module-specific optogenetic phase shift move decoded grid position by the amount a
  module-by-module read-out predicts?
- Do lesions of boundary-vector populations abolish geometric reorientation while sparing
  feature-based place recognition?
- Do chickadee cache barcodes persist across days, and does reactivating one bias search toward
  its cache?
- Does the C/T law of acquisition hold when absolute durations vary over two orders of magnitude
  at a fixed ratio, analysed curve by curve?
- Do decile fits, Weibull fits and change-point parsing classify the same individual acquisition
  records differently? Applying all three to one dataset, and to records simulated from a step
  generator and from a threshold followed by gradual growth, would measure each method's bias
  towards steps or ramps.
- Does an independent laboratory, in awake animals, reproduce adaptively timed Purkinje-cell
  pauses to temporally unpatterned input, and does silencing granule-cell timing spare them?
- Desert ants use path integration from their first excursions, on the authors' reading of
  their nest-directed gazes [@grob2017role; @fleischmann2018geomagnetic], and run off most of a
  5 m home vector (medians 3.8 to 4.6 m) on their first foraging trip, after days of learning
  walks [@fleischmann2018early]; bumblebees fixate the nest on their
  first learning flight by a mechanism argued, not shown, to be path integration
  [@collett2023how]. No study was located (search of 2026-12-07) that measures path-integration
  accuracy on a naive animal's first outbound trip with its prior experience controlled. Is the
  error of a naive ant's first homing run, taken before learning walks have widened, as small as
  an experienced forager's and of the same systematic pattern [@muller1988path], and is it
  unchanged when the ant's earlier experience of walking and of compass cues is restricted? Is
  scalar variability present at the earliest age at which interval timing can be trained? Each
  would test whether the integration and clock architectures are innate rather than assumed.
- Do bat medial entorhinal grid cells recorded in flight lock to the wing-beat rhythm, as
  hippocampal place cells do, and do their inputs show a frequency difference proportional to
  flight speed, as interference models without theta are argued to require
  [@eliav2018nonoscillatory]? The first would extend the
  theta-like phase code to grid cells; the second would test the revised interference class
  directly.
- Does any animal apply a navigation calculator's operation to a non-spatial magnitude? For
  example, do pigeons trained on the open-field halfway rule learn to choose the midpoint of two
  trained durations faster than pigeons trained on a fixed landmark vector? Savings would refute
  the domain-restriction claim; equal learning would support it.

## Relation to the semantics and harness (non-evidential)

This section relates the chapter's evidence to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006): it adds no empirical claim and cites only keys used above. CFS
"does not prove that any human, machine, institution or lineage belongs to the classes
defined" (Part 0, "What this document does not claim"); it is no theory of animal
cognition, and nothing here confirms or refutes a CFS definition. Marr tags describe the
evidence; the part–whole grain index ℓ is not a Marr level.

### Bearing on the Claude Fable Semantics

1. **Part IV, "Provenance", Induced clause.** Draws on Section 5's star compass
   [@emlen1970celestial; @emlen1967migratory; @mouritsen2001migrating] [Marr:C/A].
   *Supplies a test case.* CFS's example of a builder computing "without retaining among
   candidates" is "a rule ... that takes for its reference point whatever point the night
   sky is seen to turn around". Buntings orienting to a fictitious rotation axis fit it
   (one study; a second species consistent); a learner retaining among candidates
   (selection) is not excluded.
2. **Part IV, "Representation is derived"; Part X, "Construction".** Draws on Section 1's
   functioning homomorphism [@gallistel2017learning; @gallistel1990organization] and
   Section 11's innate forms with experience-set parameters [@gallistel2000replacement]
   [Marr:C]. *Constrains.* With fidelity and a directed selection history the calculators
   would represent "in this minimal sense", like a retained regulator; but filling a
   selected or induced format with a value "is not by itself a nontrivial binding
   construction": experience-set parameters are not construction.
3. **Part XVI, Derivation 3, consequence and corollary.** Draws on bees dancing unseen
   azimuths [@dyer1994development], nutcracker transfer that vector averaging also yields
   [@kamil1999how] and one species' magnetic extrapolation [@kishkinev2021navigation]
   (Sections 5–7) [Marr:C/A]. *Supplies test cases.* "A population restriction ... may
   already fix a value that the history never tested" fits the ephemeris template; for
   populations that read aspects, what a history leaves open "lies at new kinds of
   change", which the chapter's 20 and 160 cm test would probe. Their provenance is open.
4. **Part 0, "What this document does not claim"; Derivation 9.** Draws on Section 2's
   error signature [@muller1988path; @vickerstaff2010coordinate] and Section 10's
   method-dependent curve classification [@harris2026information;
   @nihei2026interpretation] [Marr:A]. *Analogy; supplies test cases.* "Two systems with
   identical outputs and different internal routes are different organizations here."
   Stilts, slopes and clock shifts act as separating edits; curves fixing no mechanism
   illustrate, not support, the derivation.
5. **Part II, "Organizations"; Part IV, "Representation is derived".** Draws on Section
   4's analog-valued, digit-structured grid code [@fiete2008grid; @sreenivasan2011grid;
   @gardner2022toroidal] and Section 11's advice to require D1 but not D2 [Marr:A].
   *Supplies a test case.* Ports may take "paths, functions, fields", and states are one
   value when "no admitted response of the containing organization tells them apart", so
   CFS asks for no D2 (the review's inference; 2D only).

### Bearing on the harness

All are M1 code committed without recorded spec sign-off (Audit 05, L1-01, L4-02).

6. **`PortSort`, `ExprDAG` (`src/fable_harness/ir/sorts.py`, `expr_dag.py`); candidate
   CFS-S11 (spec 02 §2.3).** Draws on Section 3's phasors and ring attractor
   [@lyu2022building; @kim2017ring] [Marr:A/I]. *Supplies a test case; constrains.*
   Cartesian phasor addition is linear, but `ExprDAG` has no sine or cosine and `mod`
   takes only integers with a constant divisor (`kernel/z3_compiler.py`), so an angle can
   be neither wrapped onto the ring nor turned into a summable vector; an integer ring
   would discretize a value the chapter reads as analog. A unit-vector heading rotates
   polynomially, but CFS-S11 names only "order-isomorphic" reparameterization (or graded
   or external routes), which a circle admits only with a cut that rotation crosses.
7. **`evaluate_provenance` (`src/fable_harness/ir/primitives.py`; spec 02 §2.7.3).**
   Draws on Section 5's star compass (item 1). *Supports; constrains.* Implemented ahead
   of its M3 slot (spec 00 §4.2), it returns "unsettled" without a `ThetaInterface`, as
   Part IV requires. But it sets `"directed": False` for every induced transport, and
   `InductionThetaRecord` cannot record whether retention depended on tracking, which
   Part IV, "Targets and directed provenance", makes decisive for selected-induced
   transports. No Audit 05 finding covers this.
8. **`GradedStandardFS`, `evaluate_fs_standard`, `TrajectoryBoundT2`
   (`src/fable_harness/ir/verdicts.py`).** Draws on approximate summation
   [@muller1988path], scalar variability [@gibbon1977scalar] and attractor models needing
   resets [@burak2009accurate] [Marr:A]. *Constrains.* Under Part IV, error that o as
   produced would show is "designed error" inside normal conditions, not lost content.
   (FS) (Part V) counts only exact pairs; closeness needs Part V's value tolerance or
   (T2) (Part VIII). The IR lacks a value tolerance; evaluators run only in tests (kernel
   integration: M3, pending); `compute_bound` overflows on long trajectories (Audit 05,
   L5-06).

### Tensions and counter-evidence

- **Two criteria of representation (genuine tension between frameworks).** Gallistel's
  criterion (Section 1) names no history; (R) requires one: "two carriers with the same
  organization and different histories ... differ in what they represent" (Part IV). The
  chapter recovers no directed history for the path integrators or the central complex
  (innateness untested, Section 11), so (R) leaves "unknown" what Gallistel's criterion
  counts as representing. Neither verdict refutes the other.
- **Harness gaps (constrain).** Items 6–8, sharpest item 7: CFS's own induction example
  could never be directed.
- **Informativeness is an input (constrains).** The anti-associationist argument rests on
  informativeness [@balsam2009temporal; @gallistel2019contingency] [Marr:C]; graded
  information needs "a measure over the admitted states, which the semantics takes as a
  declared input" (Part VII, "Identification"), and `PairWeight` weights contract pairs,
  not states.
- **Checked, not found.** Attack D (Part XV) needs representation "that no directed
  history underwrites"; the chapter leaves histories unknown, not absent. Weighted
  combination [@wehner2016steering; @legge2014combining] [Marr:A] passes outputs, not a
  transport or its target, "as input to some process ... other than the one that exploits
  it" (Part IV, Constructed clause). Nor does the chapter show that the primitive layer
  "is not what explanation operates on" (Part IV: "Neither layer is presupposed").

### Candidate follow-ups for the semantics area

- `semantics/audit/`: induced-transport directedness in `evaluate_provenance` (item 7).
- `semantics/spec/`: a ring heading-integrator witness; CFS-S11 wording admitting
  polynomial, non-order-isomorphic encodings (item 6); a value tolerance (item 8).
- `semantics/research/`: the functioning homomorphism versus (F1)–(F2); what Θ must
  supply for (R) on a selected-induced regulator; a declared measure for graded
  information.

Proposals cite primary sources, not this section.

## Review log

### Evidence and honesty review

- §1: restored Gallistel's own hedge that symbol processing "appears to be evolutionarily ancient" (gallistel2011prelinguistic).
- §1: detached gallistel1989animal from the 2017 "coding question" framing, as its verification record requires; it is now cited only for the earlier survey.
- §2: added Ziegler and Wehner's own framing of vector memory as short-lived compared with landmark memory, from the verification record.
- §3: marked the durable-store inference as the review's; the ant source stresses short vector memory, so the bumblebee data carry most of the weight.
- §4: added Kim et al.'s attribution of the patients' success to working memory; narrowed "any object" to the object-vector abstract's wording.
- §5: recast the thesis so the parametric ephemeris is Gallistel's reading awaiting a test, consistent with the section's own challenge.
- §6 and Summary: avian path integration is now "reported" by single laboratories without established independent replication; some juveniles compensate.
- §6: clarified Walcott and Schmidt-Koenig's "negative results" and stated that only the opening paragraph could be checked (verification record).
- §6: Wikelski gulls now "oriented toward the corridor", with the null eastward displacement restored; Bingman narrowed from "homing" to "homeward orientation".
- §7: the thesis no longer says bees "show a decentralised vector-based map"; "foundational elements" attributed to the authors; a unified bee map marked contested.
- §7: Grieves and Dudchenko: fixed the ambiguous "when it was blocked"; added the failure after further training and the authors' conclusion.
- §7 and §11: jones2002comparative: jackdaw transfer was inconclusive, so halfway-rule transfer is attributed to nutcrackers and pigeons, not "corvids".
- §8: Cheung 2008 model "mimics many aspects" of rat search; Cheng 2013 notes possible cross-species differences rather than "insects only".
- §8: restored note 17's subsymbolic success (pajot2026neural) that strains the network-versus-symbolic diagnostic, with the symbolic-side response (adriano2025sensitivity).
- §8: added that the crow study used larger deviants and fitted no model (schmidbauer2025crows).
- §11 and Summary: domain restriction stated as "no known" cross-domain composition; added the counting-and-timing accumulator (meck1983mode) as a qualifying case.
- Summary: geometric-reorientation innateness marked supported in chicks and contested across species; hippocampal alignment marked single study; avian extrapolation marked one species.
- §11 table: star compass status changed from "Replicated" to a single rotation-learning study plus a consistent second species, following note 03.
- Spot-checked against OpenAlex or PubMed abstracts, all supported: padget2019shearwaters, toledo2020cognitive, harris2026information, gallistel2004learning, burak2009accurate, wei2015principle, chen2016absence, gil2018impaired, lattal1999trial, ward2012conditioned, gallistel2019contingency, wohlgemuth2001ant, benyishay2021directional, hayward2004failure, julian2015place, sarel2017vectorial, schaeffer2022free, yartsev2011grid, hoydal2019objectvector, stensola2012entorhinal, cheeseman2014wayfinding.
- Framing (charter §4.1): associative, view-matching and trained-network models appear only as targets with their refutations; no exclusion-framing or scaling language found.

### Argument, levels and coverage review

- §1: restored Gallistel's qualifier "of comparable representational power" (gallistel2011prelinguistic, per its verification records and note 17), and recast the human-singularity sentence to match it.
- §2: added the review's reconciliation of the waggle dance, a communicable code, with Gallistel's uniqueness claim; without the restored qualifier the chapter contradicted itself.
- §2: removed the challenge paragraph's restatement of the error-signature argument; tagged the assessment [Marr:A].
- §3: kim2017ring retagged [Marr:I] to [Marr:A/I] with its linking argument (persistence and uniqueness of the bump identify the attractor), matching the chapter's own table and §4.
- §3: split a lumped [Marr:I] tag: stone2017anatomically is a model hypothesis [Marr:A/I], holding the home vector as ongoing activity; noorman2024maintaining is theory [Marr:A/I]; connectome and projectome stay [Marr:I].
- §6: corrected "both hold the integrated quantity in continuous attractor states"; the insect home-vector store is a model hypothesis, which §3 already says, so only heading (both taxa) and mammalian position are attractor states.
- §8: doeller2008distinct retagged [Marr:A/I] to [Marr:A]; the verified content and the chapter's description are behavioural only.
- §10: backward blocking marked as shown in human contingency judgement (shanks1985forward), since this is an animal chapter.
- §11: thesis no longer calls innate forms with experience-set parameters "well supported" when §5 says ephemeris parameter fitting is untested; Summary and table aligned.
- §11: added "Against the four tests", tallying T1–T4 across sections (previously never aggregated), including object-vector cells as a fixed role–filler case; it replaces the bare D1/D2 sentence.
- §11: the touch-screen contrast now says the halfway rule tracks a navigation calculator, not spatial relations in general, with the procedural difference noted.
- §11 table: "encapsulation refuted" made "strict encapsulation refuted"; vertebrate innate component marked untested rather than asserted.
- Added Marr tags where missing: gallistel2017coding, okeefe1978hippocampus (with its place-cell link), dickinson1996insects, the §5 challenge, the §7 bearings inference.
- §4: defined theta as oscillations; replaced repo-process wording ("first-round", "gap-research round") in §1, §3, §4, §6 and §7 with note numbers or plain statements.
- Summary: added bullets for §5 (ephemeris and star compass) and §9 (timing, bound records, barcodes), previously missing; added the grid code's digit structure and the restricted T4 result.
- Open questions: the domain-restriction question now gives a transfer design in which both outcomes are informative.
- Coverage checked clause by clause against the brief and notes 03, 14 and 17 (KQ5): all brief items present; no landmark paradigm missing. Prose length 9,700 words, plus about 580 in tables.

### Honesty and verification pass (2026-12-07)

Applied the outcomes of `workflows/residuals_verify_outcomes_2026-12-07.json` for triage items R03, R04, R33, R34, R35, R36, R37, R38 and R47 (addenda of notes 03, 04, 08 and 14; records in `bibliography/verification/*_p90.json`), LLM-assisted. Changes:

- §4 codes (R03, source added): the bat theta result is no longer stated as counting against oscillatory-interference models; it is reported as the authors' claim (yartsev2011grid, which also carries the mechanism gloss), with Barry et al.'s published comment (barry2012models) and Yartsev et al.'s reply (yartsev2012reply), as contested, not settled; added that both model classes concern how the code is generated, not its format.
- §4 challenges (R03): added the bat theta exchange as a contested point; "A third challenge" renumbered as "A further challenge".
- §6 (R35, unverifiable): Walcott and Schmidt-Koenig limited to the opening paragraph (design, earlier negative results, "essentially identical results"); stated that duration, controls, data and caveat are unconfirmed and that the case against long-range dead reckoning does not rest on them.
- §7 vertebrates (R33, source added): added that Grieves and Dudchenko's rat test adapted Hazen, Lockman and Pick's child paradigm (hazen1978development), with the child findings, the C-to-A linking inference and the limit that the tasks are analogous by design, not matched in age or procedure.
- §7 halfway rule (R04, source added): "novel distances lay within the trained range" now cited to the authors' 1999 reply (kamil1999how) rather than kamil1997seedstoring; added Biegler et al.'s vector-averaging critique (biegler1999how), reported through the reply, and the reply's response; stated that the 1997 transfer is interpolation, which averaging also produces, and that extrapolation was not shown in the sources checked.
- §8 implementation (R38, check corrected): added the companion fMRI study (doeller2008parallel), boundary learning with right posterior hippocampus and landmark learning with right dorsal striatum [Marr:I], with the A-to-I linking inference and its qualifications (16 men, uncorrected a priori threshold, replace-phase result, correlational); doeller2008distinct stays behavioural [Marr:A].
- §9 scalar timing (R47, source added): the Purkinje result is attributed to the Lund group and qualified: replicated within the Lund network, no independent replication or dedicated critique located (searched 2026-12-07); network-timing target (medina2000timing); independent readings treating the contribution as unresolved (raymond2018computational; tenbrinke2015evolving); in vitro study without adaptive timing (gornov2026classical); Lund response (jirenhed2011time; ricci2023computational).
- §10 thesis and evidence (R36, source added): the step-like claim (gallistel2004learning) is now attributed to its authors and marked contested.
- §10 challenges (R36): new paragraph reporting corroborated abrupt onsets (morris2006effect; papachristos2006autoshaped), Harris's delayed-onset-then-gradual findings (harris2011acquisition; harris2022learning), the Weibull-parameter reinterpretation with the review's inference marked (nihei2026interpretation), Glautier (glautier2013revisiting) reported accurately as an associative accommodation that concedes the Rescorla-Wagner model's failure on individual curves, not as a challenge, and the camp's partial revision (harris2026information); assessment: abrupt onset supported, whole-curve step contested, informativeness argument independent of curve shape; added a method-comparison open problem.
- §11 thesis (R37, check confirmed): innate function forms are now stated as shown for some systems and assumed, not tested, for the insect and vertebrate path integrators and the interval timer.
- §11 table (R37): insect path integrator and interval timer rows now read "(assumed; not tested in studies reviewed)" for their innate components.
- §11 position (R34, notes fix): rozin1976evolution records are aligned (verified, content not checked); the citation is kept as title-level background and now says its text was not checked.
- §11 encapsulation (R38): distinct boundary and landmark learning rules now noted to have distinct hippocampal and striatal correlates in one fMRI study.
- Introduction: the timing argument now notes that the learning-curve claim is contested; note 08 named as the source of the Purkinje material, and added to the front-matter sources.
- Summary: mammal bullet adds the contested bat theta exchange; cognitive-map bullet adds the child paradigm and the halfway-rule critique; geometry bullet adds the fMRI result; timing bullet adds the Purkinje qualification; acquisition bullet adds the contested curve shape and Gallistel's revision; final bullet qualifies innate forms.
- Open questions: nutcracker question now names the averaging model it would separate; added questions on curve-classification methods, independent Purkinje replication with granule-cell timing silenced, and innateness tests for the integration and clock architectures.

### Adversarial check of the honesty and verification pass (2026-12-07)

LLM-assisted; checked against the addenda of notes 03, 08 and 14 and the `_p90` records.

- §4 (R03): the claim that both grid-cell model classes concern how the code is generated, not its format, is now marked as this review's reading (note 14, C10).
- §7 (R33): the C-to-A linking inference is attributed to Hazen and colleagues, whose abstract draws it, rather than to unspecified "authors".
- §9 (R47): "replicated within the Lund network" now cites the Lund studies listed in note 08 (johansson2015activation, jirenhed2017learned, gallistel2022quantitative); the in vitro study is reported as reproducing the CS-period suppression but not its adaptive timing, with the authors' recording-duration explanation; the Lund response is described as note 08 records it (a same-network proof of principle reproducing invariance to probe structure).
- §10 (R36): the corroborating onset studies are noted to use criterion or change-point methods, which the 2026 study found method-dependent; the decile fits are reported as also disfavouring the error-correction log curve, with the authors' caution that the linear trend is not a steady rise in each subject (note 03, A5); the independence of the informativeness argument from curve shape is marked as this review's reading.
- Summary: the halfway-rule bullet says the critique "argued" (not "shows") that averaging could produce the result and gives the authors' reply; the acquisition bullet names the onset methods and marks the curve-shape independence as this review's reading.
- Digest: claim 13 and the halfway-rule challenge cite biegler1999how for the critique's existence only, its content through kamil1999how, per its record, and give the reply; the thesis marks the curve-shape independence as the chapter's reading; the step-like-curves and Purkinje challenges carry the same qualifications as the chapter.

### Honesty and verification pass, round 2 (2026-12-07)

Applied the outcomes of `workflows/residuals2_verify_outcomes_2026-12-07.json` for triage items S02 and S03 (Round 2 addenda of notes 14 and 03; records in `bibliography/verification/14_vertebrate_navigation_birds_hippocampal_p91.json` and `03_animal_navigation_calculators_p91.json`), LLM-assisted. Item S08 was not verified in round 2, so no change was made for it. Changes:

- §2 (S03, source added): new paragraph "Ontogeny: early use, untested innateness" reporting foraging ontogeny (wehner2004ontogeny), learning walks (fleischmann2016ontogeny), compass-dependent nest-directed gazes on the earliest walks with the authors' linking inference marked as theirs and its limits (grob2017role; fleischmann2018geomagnetic; grob2024importance; collett2023instinct; fleischmann2017species), home-vector run-off on the first feeder visit as a cue-conflict distance after days of learning walks (fleischmann2018early), bumblebee first-flight nest fixation argued, not shown, to use path integration (collett2023how), honeybee first-flight studies that remove the vector (capaldi1999role; capaldi2000ontogeny; degen2016honeybees), and learning-walk plasticity read by its authors as compass calibration (grob2017role); conclusion: early use shown, innateness untested, no controlled first-trip accuracy study located (search of 2026-12-07).
- §2 (S03): muller2010path is cited only to say that its nest-directed stops come from experienced ants and do not bear on naive ants (fleischmann2017species), as the verifier required.
- §2 assessment (S03): adds that the integrator is in use from the first excursions while its innateness is untested.
- §4 codes (S02, source added): "Later evidence on theta and grid firing is not reviewed here" replaced by the verified later evidence: no continuous theta in flight (yartsev2013representation; ginosar2021locally; forli2025replay); the low-firing-rate and slower-rhythm objections (climer2015examination; heys2013bat) and their answer (eliav2018nonoscillatory), with its limits (interneurons, crawling data); non-rhythmic phase coding and the authors' conclusion against classical interference models (eliav2018nonoscillatory); the interference modellers' reply that theta is not required (bush2014hybrid; hasselmo2014grid; orchard2015oscillatorinterference; horiuchi2015grid; bush2019neural; bush2020advantages), with its limits; the flight wing-beat rhythm in place cells and Bush and Burgess's reading (forli2025replay; bush2025neural); intermittent theta in monkeys and marmosets (killian2012map; courellis2019spatial); status kept contested: classical theta-based models count against, the revised class not refuted.
- §4 codes (S02): stated that barry2012models and yartsev2012reply are known only from their abstracts.
- §4 challenges (S02): the contested point now reads that bat data, including flight, count against classical theta-based models and that exclusion of the revised class is contested.
- §4 grid format (S02, source added): new paragraph "Challenge: periodicity away from surfaces" reporting 3D grid fields without global periodicity in bats and rats (ginosar2021locally; grieves2021irregular), the combinatorial-code response (klukas2020efficient) and a not-peer-reviewed preprint reporting planar periodicity in flight (qi2026twodimensional), with the I-to-A linking inference; the multi-digit reading and its D2 inference are limited to the two-dimensional case; the open problem adds the 3D format.
- §11 thesis and table (S03): the insect integrator is "in use from desert ants' first excursions; innateness not tested"; fleischmann2018early added to the evidence column; the Status cell adds "innateness not tested"; the T1–T4 tally places the grid code's digital structure in two dimensions (S02).
- Summary (S02, S03): first bullet adds early use without tested innateness; mammal bullet replaces "contested in print" with the later evidence, the modellers' reply and the contested status, and adds the contested 3D periodicity.
- Open questions (S03, S02): the naive-insect question now cites the early-use studies, states that no controlled first-trip accuracy study was located (search of 2026-12-07) and is narrowed to a test with prior experience controlled; added a question on wing-beat locking of bat grid cells in flight and the speed-proportional frequency difference that theta-independent interference models are argued to require.
- Digest (S02, S03): thesis notes early use of the insect integrator; claim 1 adds early use in desert ants with innateness untested and muller2010path limited to experienced ants; claim 5 adds the later bat evidence, the modellers' reply and the wing-beat reading, keeping the revised class contested; claim 6 limits the established structure to two dimensions with 3D periodicity contested (preprint flagged); the bat-theta challenge is expanded and a 3D-periodicity challenge added; the Modularity and nativism debate, the Discreteness verdict and the open questions are aligned.
- Checker corrections (round 2, LLM-assisted): learning walks attributed to *C. fortis* (three to seven), not the genus; the gaze inference attributed to the authors and a later review; the first-feeder-visit difference qualified (five of six comparisons; direction not quantified); bumblebee count (32 of 33) and the UV requirement for plasticity added; the early-use conclusion limited to desert ants, with the learning-walk evidence marked as resting on the authors' linking inference; the 1.6 to 3.0 Hz resonance attributed to Eliav et al.'s description of heys2013bat and a 2016 follow-up not read; Eliav et al.'s null rhythmicity result stated as 'by both of two methods', with phase-locking fractions noted as lower than in rodent CA1; yartsev2013representation's 3.6% noted as no more than chance; the modellers' response separated by source (orchard2015oscillatorinterference quoted, horiuchi2015grid as a nonoscillatory model sharing their features, bush2019neural as an abstract-level claim, bush2020advantages as the simulation); the wing-beat result given as 45% of locked cells with precession; Summary mammal bullet and digest claim 5 add the modellers' theta-like reading of wing-beat locking; the open question gives the first-trip run-off as medians of 3.8 to 4.6 m of 5 m, not 'almost the whole' vector; digest claim 1 cites grob2024importance for loss of the gaze without the horizontal field and fleischmann2018geomagnetic for the rotation; the digest's Modularity and nativism item cites grob2017role, not only fleischmann2018early, for use from the first excursions.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

- 2026-12-08 (adversarial relation check, LLM-assisted): CFS quotations in items 1–5 and the tensions checked against Parts 0, II, IV, V, VII, X, XV and XVI; all keys confirmed as cited in the evidential part; nothing outside the section and this log changed.
- Item 1: noted that the star-compass learner is not shown to compute without retaining among candidates (selection not excluded).
- Item 2: removed the duplicated "unknown" quotation (kept in Tensions) and stated the Part X consequence: experience-set parameters are not construction.
- Item 5: bearing relabelled from "Consistent" (not an admitted kind) to "Supplies a test case".
- Harness: added that M1 code was committed without recorded spec sign-off (Audit 05, L1-01, L4-02).
- Item 6: replaced "ring heading needs trigonometry" with the checked facts (no sine or cosine in `ExprDAG`; `mod` only on integers with a constant divisor); unwrapped angles add exactly, so the gap is wrapping and vector conversion; replaced "a circle has no order isomorphism" with the cut that an order-isomorphic route needs, and noted that a unit-vector encoding is polynomial but outside CFS-S11's wording; dropped the W-suite sentence.
- Item 7: draws-on now names Section 5; "no Audit 05 finding" retained after checking (L5-15 concerns only extra parameters).
- Item 8: corrected the conflation of target error with fidelity failure: under Part IV systematic error within normal conditions is designed error, not lost content; (FS) counts exact pairs, so closeness needs Part V's value tolerance or (T2), which the IR lacks; bearing changed to "Constrains".
- Tensions: first bullet now says "no directed history" (the chapter reports early use and learning walks, not retention by tracking); added a harness-gaps bullet naming item 7 as the sharpest harness tension; the access bullet moved under "Checked, not found" (outputs passed between calculators are not a represented target).
- Follow-ups: added CFS-S11 wording for non-order-isomorphic polynomial encodings and a value-tolerance standard; merged the research items. Section length 999 words.

### Claim check against notes and sources (2026-12-18)

Check of leads from a bulk reading pass against the notes, the verification records and, where needed, the sources (LLM-assisted; records in `bibliography/verification/review_claim_check_p1.json`).

- 2026-12-18, `cheeseman2014wayfinding`: lead 24, corrected: the excluded hypothesis restored to the abstract's form ('all the bees have in memory' is snapshots with sun-referenced home vectors); the chapter had dropped the 'only', which overstated what is ruled out (PubMed 24889633).
