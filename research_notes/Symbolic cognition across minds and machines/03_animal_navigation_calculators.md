---
id: "03"
slug: animal_navigation_calculators
title: Specialised symbolic calculators in animal navigation, timing and spatial geometry
cluster: B
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, Crossref, OpenAlex]
queries:
  - "Crossref bibliographic: each seed landmark by first author, year and title (all seed works)"
  - "Crossref bibliographic: ant odometer stride integrator; ant odometry third dimension; optic flow odometry carried ants; local and global vectors desert ant; resetting the path integrator; time-courses of memory decay vector landmark"
  - "Crossref bibliographic: ring attractor Drosophila; angular integration Drosophila; angular velocity integration fly heading circuit; maplike representation celestial E-vector; connectome central complex; head direction circuit two insect species; projectome bumblebee central complex"
  - "Crossref bibliographic: converting allocentric goal egocentric steering; transforming head direction signal goal-oriented steering; maintaining internal representations continuous variables handful of neurons"
  - "Crossref bibliographic: ephemeris honeybees landscape; time-independent star compass Emlen funnel; Milky Way dung beetles; antennal circadian clocks monarch; sun azimuth compass homing pigeons"
  - "Crossref bibliographic: geometric module chicks fish bumblebees ants; growing in circles; innate geometric module; view-based panoramic images; potentiation overshadowing blocking shape of environment; failure of a landmark to restrict"
  - "Crossref bibliographic: scalar timing in memory; isolation of an internal clock; temporal generalization; mode control counting timing; scalar properties violations; time-and-place learning garden warblers"
  - "Crossref bibliographic: trial and intertrial durations autoshaping; CS informativeness associability; learning curve quantitative analysis; contingency contiguity information theory; assessment of the Rescorla-Wagner model; backward blocking"
  - "Consensus: neural storage of home vector path integration memory insect fan-shaped body"
  - "Consensus: honeybee cognitive map novel shortcut harmonic radar tracking (rate-limited, no result)"
  - "Web: Harris Gallistel Information certainty and learning eLife"
  - "Web: honeybee cognitive map debate 2023 2024 Menzel radar"
  - "Web: Ziegler Wehner 1997 time-courses of memory decay"
  - "Web: Collett Bisch Wehner 1998 local and global vectors"
  - "Web: Gallistel King functioning homomorphism symbols"
  - "OpenAlex/PubMed E-utilities: abstracts for most landmark and challenge DOIs"
  - "p91 (2026-12-07) Crossref/OpenAlex/PubMed/Europe PMC: ontogeny of foraging behaviour Cataglyphis; ontogeny of learning walks naive ants path integration; geomagnetic compass learning walks; early foraging life landmark learning Cataglyphis noda; ontogeny of orientation flight honeybee harmonic radar; bumblebee first learning flight path integration"
related_topics: ["01", "04", "05", "06", "07", "08", "12", "13"]
---

# Specialised symbolic calculators in animal navigation, timing and spatial geometry

## Scope

This note covers the comparative evidence that non-human animals compute with physically
realised variables that stand for vectors, angles, distances, times of day, durations,
rates and geometric relations, using mechanisms that are specialised for particular
problem domains and partly innately structured. It follows the order of the brief:
(1) path integration in ants and bees; (2) central-complex circuits in insects that
implement heading, vector arithmetic and goal steering; (3) the sun compass, the learned
solar ephemeris and celestial (star) compasses; (4) cognitive maps and novel shortcuts
in bees, with the dispute over them; (5) geometric reorientation across species, with
associative and view-matching accounts treated as targets of refutation; (6) interval
timing, time-place learning and episodic-like memory; (7) the informational
(anti-associationist) theory of conditioning due to Gallistel, Gibbon, Balsam and
colleagues; and (8) the sense in which these are "specialised calculators" rather than
a general-purpose reasoner. Behaviour comes first, circuit implementations second, and
each claim carries a Marr tag.

Left to other subtopics (cross-referenced by id): numerical competence and logical
inference in animals (04); infant core geometry and the role of language in combining
geometry with features in children (05, 06); comparative sequence and syntax (07); the
physical substrate of read/write memory, including molecular and intracellular memory
proposals (08); whether attractor dynamics in continuous hardware amount to a discrete
symbolic algorithm (12); and the analog-versus-discrete and modularity debates in their
general form (13).

Charter compliance. Associative models appear only as targets of refutation, in one or
two sentences each. Gallistel and colleagues sometimes pair their representational
claims with a probabilistic inference framing (for example Gallistel & Matzel 2013 review
"probabilistic inference" as a computational domain); per charter section 4.1 only the
representational and information-theoretic content is reported here, and the inference
framing is out of scope. Information theory used as a measure (informativeness, mutual
information between CS and US timing) is in scope.

## Key findings

Findings are grouped by the brief's key questions. Each group gives a takeaway, numbered
findings, inferences and gaps (the layout researcher.md asks for), inside this protocol
section.

### KQ0. What "symbol" means in Gallistel's sense (needed to answer KQ1 to KQ8)

Takeaway: Gallistel defines a representation as a functioning homomorphism and a symbol
as a physical entity that carries information forward in time in computationally
accessible form; dead reckoning and the solar ephemeris are his paradigm cases, and the
read/write memory that stores such symbols is the piece he says neuroscience lacks.

1. Gallistel defines representation as a functioning homomorphism: "Symbols and the
   processes that operate on them create functioning homomorphisms between the symbol
   system and the aspects of the world to which the symbols refer", where symbolic
   processes "are formally parallel with nonsymbolic processes" in the represented system
   and the parallelism is exploited to guide behaviour. The quoted "homomorphism"
   wording is the later one; the 1990 book states the same criterion as a "functioning
   isomorphism". [corrected by verifier] [Marr:C] [Evidence:theoretical]
   [@gallistel1990organization; @gallistel2017learning]
2. Signals carry information across space; symbols carry it across time. "The essential
   features of a physically realized symbol are that it encodes information about
   something else ... and it enters into symbol-processing operations appropriate to the
   information that it encodes." Gallistel takes base-pair sequences in DNA as a
   biological model of physically realised, addressable symbols. [Marr:A/I]
   [Evidence:theoretical] [@gallistel2017learning; @gallistel2009memory]
3. "The keystone in any symbolic computation is a symbolic read-write memory mechanism";
   the behavioural evidence from insect dead reckoning, the ephemeris, landmark
   snapshots and jay caching is said to imply such a mechanism even in small brains, whose
   neural realisation is unknown. [Marr:I] [Evidence:theoretical]
   [@gallistel2017learning; @gallistel2009memory; @gallistel2021physical]
4. Gallistel frames the agenda as "the coding question": neuroscience has not identified
   how the brain encodes simple quantities (distances, directions, durations, numbers) in
   enduring memory, and behavioural results on navigation and timing set the
   specifications any such code must meet. The "coding question" framing is from 2017;
   the 1989 review is cited for the earlier survey of behavioural evidence that animals
   represent space, time and number. [corrected by verifier] [Marr:A/I]
   [Evidence:theoretical] [@gallistel2017coding; @gallistel1989animal]
5. Gallistel argues that insect navigation is itself a case of symbolic processing in the
   brain (the title of his 1998 chapter), and that the capacity for abstract
   representations supporting complex inference is widespread in animals, "even in
   insects", so that what is unique to humans is translating these private
   representations into a communicable symbol system (cross-ref 06, 13).
   [Marr:C/A] [Evidence:theoretical] [@gallistel1998symbolic; @gallistel2011prelinguistic]

Inferences. Gallistel's criterion is functional and structural (homomorphism plus
operations plus enduring, accessible storage), not a requirement of discrete tokens. Most
of the variables in this note (angle, distance, duration, rate) are magnitudes; whether
magnitude symbols satisfy the charter's "discreteness" property is an open issue handed
to 13.

### KQ1. Path integration (dead reckoning): what is computed?

Takeaway: Ants and bees integrate a compass direction with a distance measure (stride
count in walking ants, optic flow in flying bees and carried ants) into a home vector
that is stored, reset only at the nest, held for days, and combined with separately
stored food-ward and landmark-cued vectors. The computational-level description is vector
integration in a geocentric frame; the algorithm is an approximation with systematic
errors.

6. Desert ants (*Cataglyphis fortis*) integrate tortuous outbound paths and return home in
   a straight line. Manipulating outbound trajectories showed that they do not perform
   "true vector summation (as a human navigator does)" but "a computationally simple
   approximation" whose small systematic errors reveal how the mean home vector is
   computed. [Marr:C/A] (levels linked: the computational goal is vector integration; the algorithm is an approximation identified from its error signature) [Evidence:behavioural]
   [@muller1988path]
7. The ant odometer is a stride integrator: ants whose legs were lengthened with
   pig-bristle "stilts" or shortened to "stumps" at the feeder overestimated or
   underestimated the homeward distance respectively. Follow-up work showed that the
   integrator accounts for both stride length and walking speed. [Marr:A]
   [Evidence:behavioural] [@wittlinger2006ant; @wittlinger2007desert]
8. Ants trained in uphill and downhill channels and tested on flat ground (or the reverse)
   indicated homing distances equal to the ground distance, that is, the sum of the
   horizontal projections of the sloped segments, not the distance walked. The odometer
   therefore computes a trigonometric projection before integration. [Marr:A]
   [Evidence:behavioural] [@wohlgemuth2001ant]
9. Ants carried by nestmates measure travel distance by optic flow alone, and that
   information "cannot be transferred to the stride integrator": two odometers operate
   "independently and in a redundant manner". [Marr:A] [Evidence:behavioural]
   [@pfeffer2016optic; @ronacher1995desert]
10. The honeybee odometer is visual: bees that flew through a short narrow tunnel danced
    as if the food were much farther away, showing that distance is gauged from the
    image motion experienced en route, not from energy expended. [Marr:A]
    [Evidence:behavioural] [@srinivasan2000honeybee; @srinivasan2014going]
11. Recruits of tunnel-trained dancers searched outdoors in the tunnel's direction at the
    exaggerated distance. The dance therefore communicates direction and the total
    amount of image motion, not absolute distance; dancers and recruits avoid error
    because they fly the same routes. [Marr:C/A] [Evidence:behavioural]
    [@esch2001honeybee]
12. Harmonic-radar tracks show that bees recruited by the waggle dance translate the
    dance's coded direction and distance into flights to the indicated region, confirming
    von Frisch's reading of the dance as a code that is displaced in space and time from
    the dancer's experience. [Marr:C] [Evidence:behavioural] [@riley2005flight;
    @vonfrisch1967dance]
13. The path integrator is reset to zero only by cues associated with being inside the
    nest: ants captured at a feeder and forced into the nest set off again in the feeder
    direction (reloading a stored food vector), whereas ants released at the entrance ran
    off their unexpended home vector. [Marr:A] [Evidence:behavioural]
    [@knaden2006ant]
14. Home-vector memory persists for days in ants held after capture: directional
    information decays with a time constant of about 4.5 days and distance with about
    2.5 days. [Marr:A/I] (levels linked: the persistence constrains the storage mechanism)
    [Evidence:behavioural] [@ziegler1997timecourses]
15. Ants store "local vectors" tied to landmarks and recall them at the right place; a
    local vector learnt at one value of the global (path-integration) vector can be
    recalled at many values, and the global vector is temporarily suppressed while a
    local vector is in use. Vector memories are thus stored, indexed by place and
    composed with the running integrator. [Marr:A] [Evidence:behavioural]
    [@collett1998local]
16. Path integration is phylogenetically widespread: gerbil mothers retrieving pups in
    darkness return on a straight path home; mammalian path integration has been
    reviewed in detail; hungry *Drosophila* use idiothetic path integration to search
    around a food drop and re-zero the integrator at the centre of a fictive food
    patch. [Marr:C] [Evidence:comparative] [@mittelstaedt1980homing;
    @etienne2004path; @kim2017idiothetic; @behbahani2021drosophila]
17. Formal analysis of path-integration models classifies them by the coordinate system
    in which the home vector is held and updated; the geocentric Cartesian class appears
    most robust for biological systems, and "deducing computational structure from
    behavioural data alone will be difficult or impossible" without analysis of random
    errors. [Marr:C/A] [Evidence:formal] [@vickerstaff2010coordinate;
    @gallistel1990organization]
18. Reviews converge on the structure: an allothetic (celestial) compass avoids the
    accumulating heading error of purely idiothetic integration; distance comes from
    steps or optic flow; the integrated home vector is held in memory; and because it
    accumulates error it is combined with learned views near the goal.
    [Marr:C/A] [Evidence:review] [@heinze2018principles; @wehner2003desert;
    @collett2013spatial; @collett2025neuroethology; @wehner2020desert]
19. Gallistel's computational-level gloss: position is the time integral of velocity;
    the brain parallels this physical integration by integrating velocity signals, so
    dead reckoning is "a simple example of representational learning" and a functioning
    homomorphism. The velocity vector is meaningless unless expressed in a stable
    geocentric frame, which is why a compass is required. [Marr:C]
    [Evidence:theoretical] [@gallistel2017learning; @gallistel1990organization]

Inferences. The behavioural signature of symbol use here is not discreteness but
(a) a stored quantity that persists without the stimulus, (b) operations on it
(update, reset, recall, suppression, projection) appropriate to what it encodes, and
(c) storage of several vectors indexed by context. The approximation in finding 6 is
not evidence against representation; it identifies the algorithm.

Gaps. Ziegler & Wehner's decay constants come from the abstract as retrieved through a
search engine; the full paper was not accessible. The landmark-memory time course in the
same paper could not be confirmed.
*Verifier, 2026-12-18:* since resolved. The abstract in the Zurich Open Repository (record
`03_animal_navigation_calculators_p7.json`) gives landmark memory intact after 10 days (64%
precise after 20 days) and said to last the forager's lifetime, against a "short
time-course" for vector memory [corrected by verifier].

### KQ2. Circuit implementations in the insect central complex

Takeaway: The insect central complex holds an angular heading variable as a bump of
activity in a ring attractor, rotates it by angular velocity, represents two-dimensional
vectors as sinusoidal activity profiles (phase = angle, amplitude = length), adds and
rotates them, stores goal angles, and compares heading with goal to produce steering.
These are explicit implementations of the operations Gallistel inferred from behaviour.
Whether they count as symbol manipulation in his sense is clear for the homomorphism and
operations criteria and unsettled for the read/write memory criterion.

20. In the locust brain, polarisation-sensitive neurons in the protocerebral bridge form
    a map-like, columnar representation of celestial E-vector orientation, the input of
    a sky compass. [Marr:I] [Evidence:neurophysiological] [@heinze2007maplike]
21. In walking *Drosophila* in virtual reality, a population of ellipsoid-body (E-PG)
    neurons encodes the fly's azimuth relative to its surroundings, tracking landmarks
    when visible and integrating self-motion in darkness; with neither cue the heading
    estimate is maintained by persistent activity. [Marr:A/I] [Evidence:neurophysiological]
    [@seelig2015neural]
22. The heading network is a ring attractor: an artificial bump written optogenetically
    is maintained "with naturalistic dynamics", and local excitation with global
    inhibition enforces a unique persistent heading representation. [Marr:I]
    [Evidence:neurophysiological] [@kim2017ring]
23. Clockwise- and anticlockwise-shifting neurons (P-EN) rotate the heading estimate in
    proportion to angular velocity; they are required for tracking heading in darkness,
    and stimulating them shifts the heading signal predictably. The circuit's central
    features are analogous to (resemble) those of models long proposed for rodent
    head-direction cells [corrected by verifier]. [Marr:A/I]
    [Evidence:neurophysiological] [@green2017neural; @turnerevans2017angular]
24. In flies the compass neurons are required for sun-based navigation (straight-course
    flight relative to a sun stimulus). [Marr:I] [Evidence:lesion]
    [@giraldo2018sun]
25. A bee model fully constrained by intracellular physiology and electron-microscopic
    anatomy proposes that compass neurons and optic-flow speed neurons converge in the
    central complex onto putative integrator cells (CPU4) that hold the home vector, and
    that steering is produced by comparing current and desired headings; the model
    handles holonomic motion (sideways drift) typical of flight. [Marr:A/I]
    [Evidence:computational] [@stone2017anatomically]
26. *Drosophila* fan-shaped-body neurons explicitly track the allocentric travelling
    direction. A circuit performs an egocentric-to-allocentric coordinate transformation
    and vector addition by "mapping two-dimensional vectors onto sinusoidal patterns of
    activity across distinct neuronal populations, with the amplitude of the sinusoid
    representing the length of the vector and its phase representing the angle".
    [Marr:A/I] [Evidence:neurophysiological] [@lyu2022building]
27. In a companion study published alongside (led by the Wilson lab, but with Lyu and
    Maimon among its ten authors, so not fully independent), PFNd and PFNv neurons multiply
    translational-velocity signals with heading signals; their convergence on hΔB neurons
    rotates body-centric velocity into world-centric coordinates; perturbing PFNd disrupts
    idiothetic path integration in walking flies. The authors note that integrating this
    signal "should" yield a working memory of the path, a step not yet shown.
    [corrected by verifier] [Marr:A/I] [Evidence:neurophysiological] [@lu2022transforming]
28. Goal-directed steering: FC2 neurons carry the fly's allocentric goal angle (focal
    optogenetic activation makes flies walk along experimenter-defined directions), and
    PFL3 neurons show conjunctive tuning to heading and goal and convert the comparison
    into an egocentric steering signal. A second study shows that PFL3R, PFL3L and PFL2
    each receive a shifted copy of the heading vector, their three reference frames offset
    by about 120 degrees from one another; each compares its copy with a common goal vector
    by a nonlinear transformation, and together they drive turning direction (PFL3R, PFL3L)
    and steering speed (PFL2). [corrected by verifier] [Marr:A/I] [Evidence:neurophysiological]
    [@mussellspires2024converting; @westeinde2024transforming]
29. The *Drosophila* central-complex connectome contains network motifs suited to vector
    computations; comparative work contrasts the head-direction circuits of the fruit fly
    and the desert locust; a bumblebee projectome maps the same columnar neuropils in
    bees; and theory shows that accurate continuous variables can be maintained and
    updated with a handful of neurons.
    [Marr:I] [Evidence:neurophysiological] [Evidence:computational] [@hulse2021connectome;
    @pisokas2020head; @sayre2021projectome; @noorman2024maintaining]
30. Behavioural memory evidence from the same taxa: walking bumblebees transfer path-
    integration vectors to long-term memory, store several such vectors in parallel, and
    recall them at a familiar location for homing, which the authors call the
    foundational elements of a "vector-based analog of a decentralized cognitive map".
    [Marr:A] [Evidence:behavioural] [@patel2024parallel; @patel2022vector]
31. In dung beetles the directional component of the home vector persisted up to 1 h
    while the distance component decayed; cold-induced anaesthesia diminished both,
    distance first, the first evidence that a process disruptable by cold (consistent
    with ongoing neural activity) is needed for path-integration memory. [Marr:I]
    [Evidence:behavioural] [Evidence:lesion] [@yilmaz2022cold]
32. Modelling extensions of the central-complex circuit show how stored PI vectors could
    be recalled to follow food-ward paths, take shortcuts and recalibrate, and how path
    integration can anchor sensory goals in an allocentric frame. These are hypotheses,
    not demonstrations. [Marr:A/I] [Evidence:computational] [@lemoel2019central;
    @goulard2023emergent; @honkanen2019insect]

Does this count as symbol manipulation in Gallistel's sense?

33. Homomorphism and operations: yes. A heading variable whose value is held without the
    stimulus, rotated by angular velocity (finding 23), and vectors represented by
    phase and amplitude and combined by rotation and addition (26, 27) are a
    structure-preserving mapping from the geometry of motion into neural activity, with
    operations "appropriate to the information encoded" (finding 2). The circuit papers
    use the vocabulary of vector arithmetic themselves. [Marr:C/A/I] (levels linked: Gallistel's computational-level description is matched to identified algorithms and cells) [Evidence:theoretical]
    [@lyu2022building; @gallistel2017learning]
34. Read/write memory: unsettled. Short-term heading and path memories are held as
    persistent activity (21, 31), and the home-vector integrator in models is an activity
    accumulator (25). But ant home vectors persist for days (14) and bumblebees hold
    several long-term vectors and recall them by place (30), which requires a store that
    can be written, retained and addressed independently of ongoing activity. Gallistel's
    claim that such a store must exist is consistent with these data; its substrate is
    unidentified (cross-ref 08). [Marr:I] [Evidence:theoretical]
    [@gallistel2009memory; @gallistel2021physical; @patel2024parallel;
    @ziegler1997timecourses]
35. Generality: the circuit computes a fixed, small repertoire of operations on a fixed
    set of variables (heading, travel direction, goal). It is a dedicated calculator, not
    a general-purpose processor, which fits Gallistel's own "adaptive specialisation"
    thesis (KQ8). [Marr:A] [Evidence:theoretical] [@gallistel2000replacement]

Inferences. The fly and bee work is the strongest case anywhere in neuroscience of a
behaviourally inferred computational-level description (vector integration) being
matched by an identified algorithm (phasor addition, rotation by shifted copies) and
implementation (columnar cell types). The bump and the phasor are analog magnitude
codes; they meet Gallistel's homomorphism criterion but not the charter's discreteness
criterion, so the charter must decide whether magnitude symbols count (13).

Gaps. No study has yet recorded the long-term store of a learned food or home vector in
an insect brain. Whether the long-term vector memories of finding 30 are written into the
central complex, the mushroom bodies or elsewhere is unknown.

### KQ3. Sun compass, solar ephemeris and celestial compasses

Takeaway: Using the sun as a compass requires a learned function from time of day to
solar azimuth. Bees that saw the sun only in the late afternoon nevertheless behaved as
if they had an estimate of its position in the morning, generated from an innate
template, which Gallistel treats as a parameterised function whose parameters are
computed from scattered observations stored over a day. Bird star compasses are learned
from the centre of celestial rotation and are time-independent.

36. Honeybees reared so that they saw the sun only in the late afternoon were tested on an
    overcast day in the morning. Their dances indicated a sun position about 180 degrees
    from the average evening azimuth throughout the morning, switching to the evening
    azimuth from about local noon. The authors conclude that bees are "innately informed
    of the general pattern of solar movement" and generate an internal representation of
    parts of the sun's course they have never seen. [Marr:C/A] [Evidence:behavioural] [Evidence:developmental] [@dyer1994development]
37. The same authors present sun-compass learning as a case of "representation in a
    simple mind", and contrast modelling approaches to how the ephemeris is learned.
    [Marr:C/A] [Evidence:review] [@dyer1996suncompass; @dickinson1996insects]
38. Gallistel argues that the ephemeris parameters are only implicit in observations of
    the sun's position over the horizon profile at different times; the brain must
    extract the sun's position, carry it forward in a symbolic memory, and combine it
    with later observations to set the parameters, and the resulting function feeds both
    dead reckoning and the waggle dance. [Marr:C/A] [Evidence:theoretical]
    [@gallistel2017learning; @gallistel1990organization]
39. Bees moved with their hive from one landscape into a differently oriented twin
    landscape, and tested under overcast skies, danced as if the sun's course were fixed
    to the natal landscape panorama: the ephemeris is stored relative to the landscape,
    not only to trained routes. [Marr:A] [Evidence:behavioural] [@towne2008connection]
40. The time-compensated sun compass in birds was demonstrated by clock-shifting homing
    pigeons, whose homing bearings shifted as predicted by the phase-shifted clock.
    [Marr:A] [Evidence:behavioural] [@schmidtkoenig1960sun]
41. In migrating monarch butterflies the time compensation depends on circadian clocks,
    the antennae are necessary for proper time-compensated sun-compass orientation, and
    circadian clocks in the antennae likely provide its primary timing mechanism
    [corrected by verifier]; flight-simulator ("virtual migration") studies of tethered monarchs
    characterise their orientation mechanisms as compass-based. [Marr:I] [Evidence:lesion] [Evidence:behavioural]
    [@froy2003illuminating; @merlin2009antennal; @mouritsen2002virtual]
42. Correction to the brief: Emlen (1970) concerns the star compass, not the
    time-compensated sun compass. Indigo buntings hand-raised without sight of the night
    sky could not select the migratory direction; birds exposed to a planetarium sky
    rotating about a fictitious axis oriented relative to that new axis, so stellar cues
    are learned relative to the centre of celestial rotation rather than given by a
    "genetic star map". [Marr:C/A] [Evidence:developmental] [@emlen1970celestial;
    @emlen1967migratory]
43. Night-migrating songbirds tested under a stationary planetarium sky used a
    time-independent star compass based on learned geometric star configurations that
    locate the rotational point (north), not a time-compensated star compass and not
    stellar position fixing. [Marr:A] [Evidence:behavioural] [@mouritsen2001migrating]
44. Nocturnal dung beetles orient by the Milky Way, showing that celestial compass use
    extends to coarse extended celestial cues. [Marr:C] [Evidence:behavioural]
    [@dacke2013dung]

Inferences. The ephemeris case separates three things Gallistel needs: an innate
function form (finding 36), parameters set from experience (39), and a store that
integrates observations across hours (38). The star compass shows a different solution
to the same problem (a time-independent geometric reference learned from rotation).
Both are domain-specific learning mechanisms whose output is a variable consumed by
the path integrator and the dance.

Gaps. No neural implementation of the honeybee ephemeris (where the time-of-day to
azimuth function is stored) has been identified. The seed "Emlen 1970: time-compensated
sun compass and star compass in birds" conflates two literatures; corrected above.

### KQ4. Cognitive maps and novel shortcuts in bees: the dispute

Takeaway: Radar tracking shows that displaced bees can set a course home from arbitrary
places in familiar terrain, choose between goals, and take novel shortcuts between a
learned and a danced location. Menzel, Gallistel and colleagues read this as a metric
cognitive map; Wehner, Collett, Cheung and colleagues argue that combinations of path
integration, stored vectors and view memories suffice. Recent bumblebee work supports a
middle position, a decentralised vector-based map. Both sides are computational; the
dispute is over integration into a single metric frame, not over representation as such.

45. Tolman's "cognitive map" (a "comprehensive" rather than "strip" map, inferred from
    rats choosing new paths toward the former food direction in the sunburst maze) and
    O'Keefe & Nadel's hippocampal theory, which specified the map as an allocentric
    metric representation, set the criterion that later work tests: novel shortcuts and
    goal-directed travel from arbitrary locations imply such a map. Tolman himself did
    not describe the map as metric or allocentric [corrected by verifier]. [Marr:C]
    [Evidence:theoretical] [@tolman1948cognitive; @okeefe1978hippocampus]
46. Failed replication within the field: Gould (1986) reported that bees use "landmark
    maps"; Dyer (1991) found route-based memories but not cognitive maps in a familiar
    landscape, and Wehner & Menzel (1990) reviewed the question critically. Bennett (1996)
    argued that no animal had been conclusively shown to have a cognitive map in the
    Tolman / O'Keefe and Nadel sense, because simpler explanations of novel short-cutting
    (such as path integration or familiar landmarks) were invariably possible, and that the
    term should be avoided. [corrected by verifier] [Marr:C] [Evidence:behavioural] [Evidence:review]
    [@gould1986locale; @dyer1991bees; @wehner1990insects; @bennett1996animals]
47. Harmonic-radar tracks of displaced foragers and recruits show (i) a vector flight on
    the course held before capture or learnt from the dance, (ii) search flights, then
    (iii) straight flights to the hive or first to the feeder and then home, starting from
    locations all around the hive and beyond the visual catchment of either goal. The
    authors take this to meet two criteria of a map-like memory: setting course from
    arbitrary locations and choosing between two goals. [Marr:C/A]
    [Evidence:behavioural] [@menzel2005honey]
48. Recruits redirect outbound flights and perform novel shortcuts between a communicated
    (danced) and a personally learned location in both directions, with beacons and the
    horizon panorama excluded. Both vectors are held in a common frame of reference
    supporting "estimated distances and directions"; the authors leave open whether the
    frame is large-scale vector integration or a geocentric map. [Marr:A]
    [Evidence:behavioural] [@menzel2011common]
49. Bees whose sun compass was shifted by general anaesthesia (a clock shift) flew home
    after discovering their error with unchanged accuracy and speed, which the authors
    say rules out the hypothesis that bees store only snapshots each paired with a
    sun-referenced home vector, "further strengthening ... evidence for a metric cognitive
    map in bees". [Marr:A] [Evidence:behavioural] [@cheeseman2014wayfinding]
50. Thirteen navigation researchers replied that the claim "involves a curious assumption":
    terrain information sufficient for a bee to know where it is but insufficient to
    guide its path without a map. The original authors replied that the map remains the
    best interpretation. [Marr:A] [Evidence:theoretical] [@cheung2014still;
    @cheeseman2014reply]
51. A decentralised memory model (path integration plus multiple vector and landmark
    memories, no metric map) reproduces shortcut-like behaviour, and desert ants use path
    integration and landmark information "in a strictly cue-dependent procedural way
    rather than by acquiring and using a cartographical representation". [Marr:A]
    [Evidence:computational] [Evidence:review] [@cruse2011need; @wehner2008desert;
    @knaden2006importance]
52. The current state: Menzel (2023) maintains that bees' landscape memory, a network of
    picture memories bound into geographically defined nodes, is best called a cognitive
    map; a historical analysis argues the dispute persists because the camps hold
    different epistemic aims and practices; the toolkit camp replies that its members
    are not "anti-cognitive map researchers" but find metric maps unnecessary to explain
    the data.
    [Marr:C] [Evidence:review] [Evidence:theoretical] [@menzel2023navigation;
    @dhein2023cognitive; @wehner2023cognitive]
53. Gallistel (2017) cites the Menzel shortcut experiments as the productivity of the
    bee's map: the machinery that computes one range and bearing computes arbitrarily
    many, the property Fodor and Pylyshyn call productivity (cross-ref 01). The 1990 book
    predates those experiments; it is cited only for the earlier argument that animals,
    insects included, compute with metric cognitive maps. [corrected by verifier] [Marr:C]
    [Evidence:theoretical] [@gallistel2017learning; @gallistel1990organization]
54. Comparative anchors: wild Egyptian fruit bats tracked over four years flew long,
    straight, goal-directed flights with frequent shortcuts that non-map strategies failed
    to explain; displaced fruit bats navigated home from tens of kilometres; vervet
    monkeys plan multi-destination routes on metric maps. [Marr:C]
    [Evidence:behavioural] [@toledo2020cognitive; @tsoar2011largescale;
    @cramer1997vervet; @gallistel1996computations]

Inferences. "Map versus toolkit" is not "symbols versus associations". The toolkit
camp posits stored vectors, view memories and path integration, all of them stored
variables with operations. What divides the camps is whether vectors and places are
integrated into a single metric coordinate system that supports arbitrary vector
subtraction (Gallistel, Menzel) or remain separate, cue-indexed procedures (Wehner,
Collett). Patel et al. (2024) show the ingredients for vector subtraction among stored
vectors without settling whether a unified frame exists.

### KQ5. Geometric reorientation

Takeaway: Disoriented rats, chicks, fish, monkeys, children, bumblebees and ants
reorient by the shape of an enclosure, often ignoring informative features. Cheng (1986)
and Gallistel (1990) proposed an encapsulated geometric module computing the principal
axes of the space. Twenty-five years of work support a privileged, early-developing,
partly innate role for the 3D boundary layout, while refuting strict encapsulation. The
neural evidence (hippocampal maps aligned by geometry alone; boundary vector cells)
supports a specialised boundary-geometry system.

55. Rats searching for food in a rectangular arena made "rotational errors", choosing the
    geometrically equivalent diagonal corner, even when corner panels with distinct
    visual, tactile and olfactory features disambiguated the target. Cheng proposed "a
    purely geometric module" that encodes only the metric shape of the surrounding
    surfaces. [Marr:A] [Evidence:behavioural] [@cheng1986purely;
    @margules1988heading]
56. Gallistel (1990) proposed that geometry is used to compute the major or minor axes of
    space, establishing heading by congruence with a stored shape, and that this might
    form an encapsulated module. [Marr:C/A] [Evidence:theoretical]
    [@gallistel1990organization; @cheng2005geometric; @gallistel1996computations]
57. The finding generalises across vertebrates: chicks [@vallortigara1990geometric],
    fish [@sovrano2002modularity], rhesus monkeys [@gouteux2001rhesus] and
    toddlers [@hermer1994geometric] reorient by enclosure geometry; unlike rats in the
    original working-memory task, chicks, fish and monkeys also use features (large
    ones in monkeys), so the common element is the encoding of geometry, not neglect of
    features. Children's use of features and the role of language belong to 05 and 06.
    [Marr:A] [Evidence:comparative] [Evidence:developmental]
58. Innateness by controlled rearing: chicks reared in circular cages, with no experience
    of right angles or metrically distinct walls, learned and used geometry as well as
    rectangle-reared chicks. [Marr:C] [Evidence:developmental]
    [@chiandetti2008innate; @vallortigara2009doing]
59. Against image matching: chicks, like children, reoriented by subtle 3D terrain
    perturbations and not by salient 2D brightness contours or free-standing columns,
    which image-matching accounts predict should dominate. [Marr:A]
    [Evidence:behavioural] [@lee2012chicks]
60. Spelke and Lee propose two core geometric systems shared across animals: a
    navigation system that records distance and direction from extended surfaces, and a
    form system that detects the shape of small objects; children combine them through
    maps and language (cross-ref 05, 06) [@spelke2012core]. Lee and Spelke's earlier
    two-system account differs in its second system: reorientation uses the shape of the
    extended 3D surface layout to fix position and heading, while objects and surface
    markings serve as beacons to locate goals, not to reorient [@lee2010two;
    @lee2010modular]; Lee later synthesises this as a boundary-based view of spatial
    cognition [@lee2017boundary]. [corrected by verifier] [Marr:C/A] [Evidence:review]
61. In humans in virtual reality, location learning relative to landmarks shows
    overshadowing, blocking and learned irrelevance, whereas learning relative to
    boundaries shows none of these and is incidental, at similar rates; the authors
    conclude that the two use "fundamentally different learning rules" and support a
    "geometric module", "albeit for location rather than orientation". [Marr:A/I]
    [Evidence:behavioural] [@doeller2008distinct]
62. In a two-chamber task, mice used non-geometric features to recognise which chamber
    they were in but failed to use the same features to recover heading, relying only
    on geometry: place recognition and heading retrieval are dissociable systems.
    [Marr:A] [Evidence:behavioural] [@julian2015place]
63. Implementation: in disoriented mice the recovered alignment of CA1 place-cell maps
    was set by chamber geometry and not by non-geometric cues, even where those cues
    could disambiguate; map alignment predicted search location trial by trial.
    Subicular boundary vector cells fire at specific distances and directions from
    boundaries. [Marr:I] [Evidence:neurophysiological] [@keinath2017environmental;
    @lever2009boundary]
64. Insects: ants make rotational errors in rectangular arenas, explained by the authors
    as view-based matching [@wystrach2009ants; @wystrach2011geometry];
    bumblebees confuse geometrically equivalent corners after passive disorientation but
    combine geometry with colour features near or far from the goal
    [@sovrano2012spatial]. [Marr:A] [Evidence:comparative]
65. Twenty-five-year reviews assess five families of theory (revised modularity,
    view matching, an associative model, adaptive combination, neural models). Cheng and
    Newcombe proposed a "modified concept of modularity" because extant data could not
    discriminate among three processing models. [Marr:C/A] [Evidence:review]
    [@cheng2005geometric; @cheng2013years; @cheng2008whither]

Inferences. The robust core is a specialised, early-available computation over the
distances and directions of extended boundaries that sets heading. What fails is the
strong claim that it is blind to everything else. The neural results (63) favour
explicit boundary geometry in the hippocampal formation over egocentric image matching
in mammals; insects may differ (64), as Cheng et al. (2013) note.

### KQ6. Interval timing, time-place learning and episodic-like memory

Takeaway: Animals store durations, rates and times of day as quantities with scalar
(Weber-law) variability, compare them by ratio, use them to set when to respond, and
bind what, where and when for individual episodes. These are the temporal variables
that the informational theory of conditioning (KQ7) puts at the centre of learning.

66. Scalar expectancy theory: timed behaviour in animals has scalar variability (the
    standard deviation of timed responses grows in proportion to the timed interval), so
    response distributions for different intervals superpose when rescaled, and decisions
    use ratios of remembered to elapsed time. [Marr:C/A] [Evidence:theoretical] [Evidence:behavioural] [@gibbon1977scalar; @church1982temporal]
67. The peak procedure isolated properties of an internal clock in rats: timing stops
    during a gap in the signal and resumes afterwards, and peak time (timing) is largely
    separable from peak rate (motivational effects such as prefeeding or reinforcement
    probability) [corrected by verifier]; an information-processing model separates
    clock, memory and comparator stages.
    [Marr:A] [Evidence:behavioural] [@roberts1981isolation; @gibbon1984scalar]
68. Rats appear to count and time with a common accumulator mechanism switched between
    modes (cross-ref 04). [Marr:A] [Evidence:behavioural] [@meck1983mode]
69. Honesty: scalar properties have systematic violations in temporal differentiation
    schedules, very short (<100 ms) and very long (>100 s) durations, task difficulty and
    some circadian interactions; some can be reconciled with scalar timing and some
    remain unexplained. [Marr:A] [Evidence:review] [@lejeune2006scalar]
70. Neural mechanisms of interval timing implicate cortico-striatal circuits and
    dopaminergic modulation; at the cellular level, conditioned Purkinje-cell pause
    responses carry their own timing memory, a result Gallistel later cites for a
    cell-intrinsic store of a learned interval [@gallistel2017coding]. Earlier, Gallistel
    and Balsam argued that the mechanisms encoding quantities such as durations are
    unknown and named time-dependent changes in intracellular signalling pathways as
    plausible candidates (cross-ref 08). [corrected by verifier] [Marr:I]
    [Evidence:review] [Evidence:neurophysiological] [@buhusi2005makes; @johansson2014memory;
    @gallistel2014time]
71. Time-place learning: garden warblers learned which of several rooms provided food at
    each time of day, and on test days with food available in all rooms at all times they
    kept the daily spatial and temporal pattern of visits, implicating an internal timing
    mechanism that binds place to time of day. [corrected by verifier] [Marr:A] [Evidence:behavioural]
    [@biebach1989timeandplace]
72. Episodic-like memory: scrub jays that cached perishable wax worms and non-perishable
    peanuts searched for worms after short delays but avoided them after long delays,
    showing memory of what was cached where and when. [Marr:C/A]
    [Evidence:behavioural] [@clayton1998episodic; @clayton2003animals]
73. Rats show what-where-when memory and remember when (time of day) events occurred;
    a review of animal models concludes that converging lines of evidence (what-where-
    when, source memory, binding, replay, answering an unexpected question) make rats a
    good model of episodic memory. [Marr:A] [Evidence:behavioural] [Evidence:review]
    [@babb2006episodic; @zhou2009evidence; @crystal2021evaluating]
74. Future planning: scrub jays cached preferentially in a place where they had learned
    they would be hungry the next morning, and stored a food type in a place where it
    would be unavailable, apparently independently of current motivation. [Marr:C]
    [Evidence:behavioural] [@raby2007planning; @correia2007western]
75. Gallistel cites jay caching as demanding a computational architecture that performs
    the same operation (vector subtraction) on "many
    different symbol combinations ... without having a different neural circuit for each
    possible symbol combination". [Marr:A] [Evidence:theoretical]
    [@gallistel2017learning]

Inferences. Timing supplies the variables (intervals, rates, phases) that make the
anti-associationist argument quantitative: if durations and rates are stored as
magnitudes with Weber-law noise, learning can be stated as computations on them.

### KQ7. The anti-associationist argument: informativeness, timescale invariance and retrospective revaluation

Takeaway: Target in one sentence: contiguity-based associative models (exemplified by
the Rescorla-Wagner rule) treat learning as the trial-by-trial growth of a connection
strength driven by CS-US pairing. Gallistel and colleagues argue, with quantitative
data, that acquisition is governed by the information the CS carries about US timing,
which is timescale invariant, that learning curves are step-like rather than gradual,
and that the relevant memories are of intervals and rates, which a connection strength
cannot encode.

76. Conditioning "depends on the learning of the temporal intervals between events and
    the reciprocals of these intervals, the rates of event occurrence"; remembered
    intervals and rates drive behaviour through decision processes; and the models are
    timescale invariant, in contrast with the associative framework. [Marr:C/A]
    [Evidence:theoretical] [Evidence:review] [@gallistel2000time]
77. Acquisition depends on the ratio of trial and intertrial durations (pigeon
    autoshaping), not on their absolute values. [Marr:C] [Evidence:behavioural]
    [@gibbon1977trial]
78. "Temporal contiguity ... has never been specified"; temporal relations are encoded
    "even from single experiences"; the speed with which anticipatory responding emerges
    is proportional to the informativeness of the encoded relation; and the same
    principle explains cue-competition results that motivated the Rescorla-Wagner model.
    [Marr:C] [Evidence:review] [@balsam2009temporal]
79. A CS supports conditioned responding "if, and only if, it reduces uncertainty about
    the timing of the next US"; trial-based associative models that posit contiguity as
    the primary principle "are flawed". [Marr:C] [Evidence:review]
    [@ward2013information]
80. In mice, associability (the inverse of trials to acquisition) increased in proportion
    to informativeness (the C/T ratio); fixing the CS-US or US-US interval, which adds
    temporal information, had no effect on associability. [Marr:C]
    [Evidence:behavioural] [@ward2012conditioned]
81. In 14 groups of rats trained with C/T ratios from 1.5 to 300, the number of trials to
    acquisition was determined by C/T with a scalar relation close to that found earlier
    in pigeons; terminal response rates were scalar functions of the reinforcement rate
    (1/T), and responding between trials was proportional to the contextual rate (1/C).
    The authors conclude "that animals encode rates of reinforcement". [Marr:C/A]
    [Evidence:behavioural] [@harris2026information]
82. Individual learning curves in pigeon autoshaping, rabbit and rat eyeblink
    conditioning, rat hopper entry, plus maze and mouse water maze are abrupt, often
    step-like; the gradual group curve is an averaging artefact. If responding reflected
    growing associative strength, "a negligible portion" of the strength function would
    be behaviourally visible. [Marr:A] [Evidence:behavioural]
    [@gallistel2004learning]
83. Contingency defined as normalised mutual information is timescale invariant; there
    is no measurable prospective contingency between a peck and reinforcement on a
    variable-interval schedule but a perfect retrospective one, and degrading it below a
    critical value (.25) degrades performance, with no critical interval in the
    retrospective effect of reinforcement. [Marr:C] [Evidence:behavioural] [Evidence:formal]
    [@gallistel2019contingency]
84. Contingency, not pairing: equal numbers of CS-shock pairings produce no fear
    conditioning when shock is equally likely without the CS, and Rescorla argued that
    Pavlovian conditioning is the learning of relations among events, not a reflex
    transfer by contiguity. [Marr:C] [Evidence:behavioural] [Evidence:theoretical]
    [@rescorla1968probability; @rescorla1988pavlovian]
85. Retrospective revaluation: responding to a cue changes after training on a different
    cue in its absence (backward blocking in humans), a phenomenon the original
    Rescorla-Wagner rule cannot produce because absent cues do not change strength; a
    systematic assessment of the model catalogues this among its failures. [Marr:A]
    [Evidence:behavioural] [Evidence:review] [@shanks1985forward; @miller1995assessment]
86. Neurobiological consequence: the properties of long-term potentiation "do not explain
    the fundamental properties" of associative learning and memory; learning is mediated
    by computations committed to the structure of the domains in which specialised
    mechanisms operate, requiring a memory that stores quantitative information (cross-ref
    08). [Marr:I] [Evidence:review] [@gallistel2013neuroscience;
    @gallistel2014time; @balsam2009temporal]
87. The same argument applies to spatial learning: boundary-based location learning is
    incidental and immune to blocking and overshadowing, while landmark learning is not
    (finding 61); a landmark failed to overshadow or block learning of pool shape in rats
    even when it was not less salient. [Marr:A] [Evidence:behavioural]
    [@doeller2008distinct; @hayward2004failure]

### KQ8. Domain specificity: specialised calculators or a general-purpose reasoner?

Takeaway: Gallistel's thesis is that learning is accomplished by many adaptively
specialised modules, each computing a specific function over specific variables
(path integrator, ephemeris learner, interval timer, geometric reorienter), rather than
by one general-purpose associative process. The evidence supports specialisation and
partial encapsulation, with documented cross-module combination by weighted summation
and, in humans, by language-mediated combination (06).

88. Gallistel argues for "the replacement of general-purpose learning models with
    adaptively specialized learning modules", each embodying implicit knowledge of the
    structure of its problem domain (for example, that position is the time integral of
    velocity, or that the sun is somewhere in the east in the morning and somewhere in
    the west in the afternoon, with learning adjusting the parameters of this a priori
    function). [corrected by verifier] [Marr:C]
    [Evidence:theoretical] [@gallistel2000replacement; @gallistel1990organization]
89. Allied positions: "learning by instinct" (species-specific predispositions shape
    what is learned and when) [@gould1987learning]; multiple memory systems evolved
    because of functional incompatibility between the problems they solve
    [@sherry1987evolution]; specialised adaptations become generally accessible only
    later in evolution [@rozin1976evolution]. [Marr:C] [Evidence:theoretical]
90. Encapsulation evidence: two ant odometers do not share information (finding 9);
    mouse heading retrieval ignores features that place recognition uses (62); boundary
    and landmark learning follow different rules (61). [Marr:A]
    [Evidence:behavioural] [@pfeffer2016optic; @julian2015place;
    @doeller2008distinct]
91. Interaction evidence: desert ants steer intermediate courses when path integration
    and view-based routines conflict; all systems seem to run in parallel as a
    "heterarchical network" whose outputs are combined by weighted summation, with "no
    central executive processor" needed; celestial and terrestrial cues are integrated
    with weights. [Marr:A] [Evidence:behavioural] [Evidence:computational]
    [@wehner2016steering; @legge2014combining]
92. Comparative cognition reviews accept modularity in the sense of dedicated
    mechanisms (content-specific processing rules) while questioning sharp module
    boundaries. On human uniqueness they differ: Shettleworth describes a mosaic of
    uniquely human and shared, modular and domain-general processes, together with
    uniquely human developmental mechanisms, whereas Spelke and Lee locate it in
    combining core systems through symbol systems such as maps and language
    [corrected by verifier]. [Marr:C] [Evidence:review]
    [@shettleworth2012modularity; @shettleworth2010cognition; @spelke2012core]
93. Gallistel's own corollary: the symbol-processing capacity underlying the thoughts
    expressed in human language "appears to be evolutionarily ancient" and widespread,
    and what is unique to humans is translating these private representations into a
    communicable symbol system. Read with his specialisation thesis (88), this suggests
    that specialisation lies in which functions are computed, not in whether computation
    is symbolic; that inference is this note's, not the paper's (cross-ref 06, 13).
    [corrected by verifier] [Marr:C] [Evidence:theoretical] [@gallistel2011prelinguistic]

Inferences. "Specialised calculator" has three separable components: (i) domain-specific
inputs and variables; (ii) innately specified function forms with free parameters set by
experience (ephemeris, star compass, path integration); (iii) limited access by other
systems. Component (i) and (ii) are well supported; (iii) holds only partially, because
outputs are combined by weighted summation at a common steering stage (91). None of the
animal systems shows the cross-domain, recursive combination of variables that topics 02
and 06 attribute to humans.

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| muller1988path | Homing after manipulated outbound paths | Desert ant *Cataglyphis fortis* | Angular outbound trajectories | Straight home runs with small systematic errors; approximation, not exact vector sum | Stored home vector; algorithm identifiable from error signature | C/A | replicated |
| wittlinger2006ant | Stilts and stumps | *C. fortis* | Leg length changed at feeder | Overshoot on stilts, undershoot on stumps | Distance is an integrated stride count, a stored magnitude | A | replicated (same lab; wittlinger2007desert) |
| wohlgemuth2001ant | Hilly channels vs flat test | *Cataglyphis* | Train on slopes, test flat (and reverse) | Homing distance equals summed horizontal projections | Odometer computes a trigonometric projection before integration | A | replicated (same lab) |
| pfeffer2016optic | Carried ants | *C. fortis* | Ants transported by nestmates | Optic-flow distance measured; not transferred to stride integrator | Separate, encapsulated odometers feeding one integrator | A | single study |
| srinivasan2000honeybee; esch2001honeybee | Tunnel and dance | Honeybee *Apis mellifera* | Narrow patterned tunnel | Dances and recruits' searches reflect optic-flow distance | Dance is a code for the odometer reading, transmitted between individuals | A | replicated |
| collett1998local | Local and global vectors | Desert ants | Landmark-triggered route segments | Local vectors recalled at many global-vector states; global vector suppressed while in use | Multiple stored vectors indexed by place, composed with integrator | A | replicated (same group) |
| knaden2006ant | Reset of path integrator | *C. fortis* | Capture at feeder, forced into nest vs released at entrance | Only nest-interior cues reset to zero; food vector reloaded | Write, reset and recall operations on a stored variable | A | single study |
| ziegler1997timecourses | Memory decay | *C. fortis* | Hold ants for days after capture | Direction tau about 4.5 d, distance about 2.5 d | Long-lived stored vector constrains memory substrate | A/I | single study |
| seelig2015neural; kim2017ring | Two-photon imaging, optogenetic bump writing | *Drosophila* | Landmarks vs darkness; artificial bump | Heading bump tracks landmarks, integrates self-motion, persists; written bump maintained | Heading variable held in a ring attractor | A/I | replicated |
| green2017neural; turnerevans2017angular | Shifting neurons | *Drosophila* | Imaging, silencing, stimulation of P-EN | Angular velocity rotates heading bump | Update operation implemented by identified cells | A/I | replicated |
| stone2017anatomically | Physiology plus EM plus model | Bees | Recordings of compass and speed neurons; connectomics | Complete path-integration and steering circuit proposed | Integrator cells as home-vector store (hypothesis) | A/I | single study (model) |
| lyu2022building; lu2022transforming | Imaging, physiology, connectomics | *Drosophila* | Walking and sideways travel; PFN perturbation | Vectors as sinusoids; rotation and addition give allocentric travel direction | Explicit vector arithmetic in neurons | A/I | replicated (two labs in companion papers; Lyu and Maimon co-author both, so not fully independent) [corrected by verifier] |
| mussellspires2024converting; westeinde2024transforming | Goal and steering circuits | *Drosophila* | FC2 activation; PFL imaging and stimulation | Allocentric goal stored and compared with heading to steer | Stored goal variable and comparison operation | A/I | replicated (two independent labs) |
| patel2024parallel | Walking-bee PI assay | Bumblebee *Bombus terrestris* | Multiple training vectors; recall at familiar site | Vectors stored long-term, in parallel, recalled by place | Addressable long-term vector memory | A | single study |
| yilmaz2022cold | Cold anaesthesia | Dung beetle *Scarabaeus galenus* | Cooling after vector acquisition | Both components diminished; distance memory lost before direction | Short-term PI memory needs a cold-sensitive process, consistent with ongoing activity [corrected by verifier] | I | single study |
| dyer1994development | Restricted sun experience | Honeybee | Sun seen only late afternoon; tested overcast mornings | Morning dances assume sun about 180 deg from evening azimuth, switch near noon | Innate ephemeris template generates values never experienced | C/A | single study |
| emlen1970celestial | Planetarium rearing | Indigo bunting | Normal, no sky, or false rotation axis | Direction learned relative to the experienced rotation axis | Star compass learned from celestial rotation | C/A | single study |
| menzel2005honey; menzel2011common | Harmonic radar displacement | Honeybee | Capture and release at unexpected sites; dance-recruited bees | Homing from arbitrary sites; shortcuts between danced and learned sites | Common metric frame for vectors (contested) | A | contested |
| cheeseman2014wayfinding | Anaesthesia clock-shift plus radar | Honeybee | Shift sun compass by anaesthesia | Post-error homing unaffected | Claimed proof of metric map | A | contested |
| gould1986locale | Displacement with landmarks | Honeybee | Release at novel site | Claimed landmark map | Claimed map | C | failed replication (dyer1991bees) |
| cheng1986purely | Rotational errors | Rat | Rectangular arena with distinct corner features | Diagonal errors despite features | Geometry encoded and used to set heading | A | contested (interpretation) |
| vallortigara1990geometric; sovrano2002modularity; gouteux2001rhesus | Rectangular-enclosure reorientation | Chick, fish, rhesus monkey | Geometry with and without features | Geometry encoded in all; features also used | Cross-species geometric encoding | A | replicated |
| chiandetti2008innate | Controlled rearing | Domestic chick | Circular vs rectangular rearing | No rearing effect on geometry use | Innate predisposition for geometry | C | contested (brown2007growing in fish) |
| lee2012chicks | 3D terrain vs 2D contours | Domestic chick | Subtle relief vs brightness patterns | Reorient by 3D relief only | Against image matching | A | single study |
| pearce2006potentiation; hayward2004failure | Cue competition in water maze | Rat | Wall colour or landmark with pool shape | Colour can overshadow and block shape; a landmark does not | Encapsulation partial and cue-dependent | A | contested |
| doeller2008distinct | VR cue competition | Human adults | Landmarks vs boundaries | Boundaries learned incidentally; landmarks show blocking | Distinct learning rules for geometry | A/I | single study |
| keinath2017environmental | CA1 recording during reorientation | Mouse | Chamber shapes, features | Map alignment set by geometry, predicts behaviour | Neural implementation of geometric heading recovery | I | single study |
| gibbon1977scalar | Scalar timing | Rats, pigeons (reviewed) | Interval procedures | Weber-law variability, superposition | Durations stored as magnitudes and compared by ratio | C/A | replicated (with violations: lejeune2006scalar) |
| roberts1981isolation | Peak procedure | Rat | Gaps in the signal; prefeeding; reinforcement probability | Timing stops during gaps; motivational changes mainly alter peak rate, not peak time | Clock, memory and comparator components | A | replicated [corrected by verifier] |
| gibbon1977trial; harris2026information | Trial/intertrial ratio | Pigeon; rat | C/T from 1.5 to 300 | Trials to acquisition inversely related to C/T | Acquisition set by informativeness; rates encoded | C | replicated (contested in detail: lattal1999trial) |
| ward2012conditioned | Informativeness vs fixed intervals | Mouse | Vary C/T; fix CS-US or US-US durations | Associability proportional to informativeness | Learning governed by information about US timing | C | single study |
| gallistel2004learning | Individual learning curves | Pigeon, rabbit, rat, mouse | Re-analysis of multiple paradigms | Abrupt, step-like individual curves | Decision on stored evidence, not gradual strength | A | single study (multi-dataset) |
| clayton1998episodic | Cache recovery | Western scrub-jay | Perishable vs non-perishable food, delays | Recovery depends on what, where, when | Bound episode records | C/A | replicated |
| raby2007planning | Breakfast planning | Western scrub-jay | Cache opportunity before predictable hunger | Caching for tomorrow's need | Future-directed use of stored representations | C | contested |

## Challenges and responses

1. **Path integration is approximate, not true vector summation.** Müller & Wehner (1988)
   showed systematic errors consistent with a simple approximation
   [@muller1988path]. Response: the computational-level description (vector integration
   in a geocentric frame) is unchanged; the error signature identifies the algorithm, and
   the formal analysis concludes that deducing the computational structure (coordinate
   system) from behavioural data alone will be difficult or impossible, at least without
   an analysis of random errors [corrected by verifier]
   [@vickerstaff2010coordinate; @gallistel1990organization].
2. **The bee map claims rest on assumptions about available views.** Cheung and twelve
   co-authors argue that Cheeseman et al. assume bees can recognise where they are from
   the terrain but cannot use the same terrain to guide the path [@cheung2014still];
   decentralised models reproduce shortcutting [@cruse2011need]; earlier map claims
   failed to replicate [@gould1986locale; @dyer1991bees]. Response: the map camp
   replies that the map is the best interpretation [@cheeseman2014reply] and that
   shortcuts between danced and learned sites exclude beacons and panorama matching
   [@menzel2011common; @menzel2023navigation]. Neither side denies stored vectors;
   the toolkit camp's alternatives are themselves stored-variable computations
   [@wehner2023cognitive].
3. **Geometric module challenged by cue competition.** Target in two sentences: Miller &
   Shettleworth's operant model lets features and geometry compete for associative
   strength as in the Rescorla-Wagner rule, reproducing potentiation, blocking or
   independence depending on arena and features [@miller2007learning;
   @miller2008associative]; Pearce's experiments show wall colour can overshadow and block
   shape learning, and transfer between rectangle and kite suggests local rather than
   global shape [@pearce2004transfer; @pearce2006potentiation].
   Responses: (a) the same laboratory found a landmark that did not overshadow or block
   shape learning even when not less salient, "consistent with ... a dedicated module"
   [@hayward2004failure], and earlier found that a beacon attached to the platform
   overshadowed shape learning in only one of five experiments and otherwise left it
   intact or facilitated it, suggesting that learning based on shape differs from learning
   based on discrete landmarks [@pearce2001influence] [corrected by verifier]; (b) human
   boundary learning is incidental and immune to overshadowing, blocking and learned irrelevance, while landmark learning is not,
   showing two rule systems rather than one competitive pool [@doeller2008distinct];
   (c) modularity was revised to distinguish 3D boundary layout from surface features,
   so that wall colour is not "geometry" [@lee2010modular; @lee2010two;
   @spelke2012core]; (d) hippocampal maps align to geometry and not to features that
   could disambiguate [@keinath2017environmental].
4. **View matching instead of geometry.** Panoramic image-difference functions reproduce
   rotational errors in rectangular arenas [@sturzl2008information], and a view-based
   model mimics many aspects of rats' search in the non-rectangular swimming-pool arenas
   used to challenge purely geometric accounts [@cheung2008information]
   [corrected by verifier]; ants' rotational errors are
   "parsimoniously explained by a view-based matching strategy" [@wystrach2009ants].
   Responses: chicks and children reorient by subtle 3D relief and ignore salient 2D
   contours that image matching weights heavily [@lee2012chicks]; mouse reorientation is
   carried by hippocampal map alignment to geometry [@keinath2017environmental]. Cheng
   et al. note possible cross-species differences, so view matching may be right for
   insects and wrong for vertebrates [@cheng2013years].
5. **Experience shapes geometry use.** Fish reared in circular tanks used geometry when no
   features were present but weighted it less against features in conflict tests
   [@brown2007growing]; Twyman & Newcombe list experience effects among five reasons to
   doubt the module [@twyman2010five]. Response: rearing affects the weighting of
   geometry against features, not the capacity to use geometry, and chicks show no
   rearing effect [@chiandetti2008innate; @vallortigara2009doing].
6. **Timescale invariance is not exact.** Groups with identical I:T ratios but different
   absolute durations differed in acquisition rate and terminal responding in rats
   [@lattal1999trial]; Harris & Gallistel acknowledge that the evidence outside pigeons
   "has been equivocal". Response: in 14 groups of rats across a 200-fold range of C/T,
   acquisition followed C/T with a scalar relation matching pigeons
   [@harris2026information]; fixing interval durations did not alter associability in
   mice [@ward2012conditioned].
7. **Scalar timing has violations.** Systematic departures at very short and very long
   durations and in some schedules [@lejeune2006scalar]. Response: some are reconcilable
   with an underlying scalar process; others remain open, and the informational argument
   needs only that durations are stored as magnitudes with ratio comparison.
8. **Animal foresight and episodic memory.** Suddendorf & Corballis argue mental time
   travel is uniquely human and that the jay planning studies leave alternatives open
   [@suddendorf2007evolution; @suddendorf2008new]. Response: Clayton and colleagues
   defend the interpretation, citing independence from current motivation
   [@clayton2008response; @correia2007western]; rodent work adds converging criteria for
   episodic-like memory [@crystal2021evaluating]. The behavioural criteria are about
   bound what-where-when records; whether they involve conscious recollection is out of
   scope (charter 4.3).
9. **Dance distance is not absolute distance.** Recruits read the dance as optic-flow
   distance [@esch2001honeybee]. Response: a code need only be homomorphic to the
   quantity it is used to reproduce; dancers and recruits share routes, so the code
   functions [@esch2001honeybee; @gallistel2017learning].
10. **Short-term navigation memory appears activity-based.** Cold anaesthesia diminishes
    both components of the beetle home-vector memory, distance before direction
    [@yilmaz2022cold] [corrected by verifier]; models store the vector as accumulated
    activity [@stone2017anatomically]. Response: these concern the running integrator;
    multi-day and multiple long-term vectors [@ziegler1997timecourses;
    @patel2024parallel] still require a durable, addressable store, which is
    Gallistel's claim [@gallistel2009memory; @gallistel2021physical].

## Internal debates

1. **Integrated metric map vs navigational toolkit.** Map: Gallistel, Menzel, Cheeseman
   [@gallistel1990organization; @menzel2005honey; @menzel2011common;
   @cheeseman2014wayfinding; @menzel2023navigation]. Toolkit (procedural, cue-dependent,
   decentralised): Wehner, Collett, Cruse, Cheung [@wehner2003desert;
   @wehner2008desert; @cruse2011need; @cheung2014still; @wehner2016steering;
   @wehner2023cognitive]. Middle: vector-based decentralised map
   [@patel2024parallel; @lemoel2019central]. History and stakes
   [@dhein2023cognitive].
2. **Encapsulated geometric module vs modified modularity vs adaptive combination.**
   Strong module [@cheng1986purely; @gallistel1990organization]; revised boundary-based
   modularity and two core systems [@lee2010modular; @lee2010two; @spelke2012core;
   @lee2017boundary]; "modified concept of modularity" [@cheng2005geometric];
   doubts and adaptive combination [@twyman2010five; @cheng2013years]; Cheng's own
   later scepticism [@cheng2008whither].
3. **Substrate of the stored vector and interval.** Persistent activity in recurrent
   circuits [@seelig2015neural; @kim2017ring; @stone2017anatomically;
   @yilmaz2022cold] vs a durable, possibly intracellular read/write store
   [@gallistel2009memory; @gallistel2014time; @gallistel2021physical;
   @johansson2014memory]. Full treatment in 08.
4. **Magnitude symbols and discreteness.** Gallistel treats real-valued magnitudes
   (distance, duration, rate) as symbols when they enter appropriate operations
   [@gallistel2017learning; @gallistel2017coding]; the central-complex phasor code is an
   analog code [@lyu2022building]. Whether these meet the charter's "discrete symbol"
   criterion is a definitional dispute inside the symbolic camp (13).
5. **Specialised modules vs widespread general symbol processing.** Gallistel holds both
   that learning mechanisms are specialised [@gallistel2000replacement] and that symbol
   processing supporting propositional structure is ancient and widespread
   [@gallistel2011prelinguistic]; Spelke's core-knowledge view holds that only humans
   combine core systems productively, via symbol systems such as maps and language
   [corrected by verifier] [@spelke2012core] (cross-ref 06);
   Shettleworth treats modularity as graded [@shettleworth2012modularity].
6. **Episodic-like memory: representational format.** What-where-when binding is
   accepted; whether it is episodic (mental time travel) or semantic knowledge of elapsed
   time is disputed [@clayton1998episodic; @suddendorf2007evolution;
   @crystal2021evaluating].

## Open questions

- Where is a learned food vector or a learned ephemeris stored in an insect brain? A
  test: image candidate central-complex and mushroom-body populations in bumblebees
  during recall of one of several stored vectors [@patel2024parallel]; a store should
  show a vector-specific pattern that persists across hours without activity and can be
  selectively disrupted.
- Does a long-term home or food vector survive cold anaesthesia, which impairs the
  short-term home-vector memory (distance before direction) [@yilmaz2022cold]
  [corrected by verifier]? Survival would dissociate a durable store from the activity
  integrator.
- Can bees compute the vector difference between two stored vectors (a true novel
  shortcut) when both vectors were acquired in separate sessions and no shared
  landmarks are visible, with views controlled as Cheung et al. demand
  [@cheung2014still; @menzel2011common]?
- Does the honeybee ephemeris function have a fixed parametric form (as the step
  function in dyer1994development suggests) that is refined with experience? Test by
  giving restricted bees sun views at two separated times and measuring interpolated
  dance angles at intermediate, unexperienced times.
- Does any animal generalise a learned operation to a new variable (for example, use
  the path integrator's addition on a non-spatial magnitude)? A positive result would
  challenge the specialised-calculator thesis; none is known.
- Does the C/T law of acquisition hold in rats and mice when absolute durations are varied
  over two orders of magnitude at fixed ratio, with individual-curve analysis, resolving
  the conflict between lattal1999trial and harris2026information?
- In vertebrates, is reorientation by geometry implemented by boundary-vector inputs
  aligning the hippocampal map, as keinath2017environmental suggests, and do lesions of
  boundary-vector populations abolish geometric reorientation while sparing feature-based
  place recognition [@julian2015place]?
- Is the central-complex vector code read by downstream circuits as an analog quantity
  or through a discretised (columnar) code, and does that matter for the discreteness
  criterion (13)?

## Addendum: honesty and verification pass (2026-12-07)

Pass p90 (LLM-assisted), covering residual items R36, R37 and R38 of
`workflows/residuals_triage_2026-12-07.json`. New works are recorded in
`bibliography/verification/03_animal_navigation_calculators_p90.json`. Checks of existing
works are appended to their records in `_p2` (Gallistel, Fairhurst & Balsam 2004; Doeller &
Burgess 2008) and `_p3` (Harris & Gallistel 2026). Where these entries qualify finding 82,
the KQ7 takeaway, finding 61 and the landmark-table rows for gallistel2004learning and
doeller2008distinct, the addendum governs.

**R36 (source). The step-like reading of individual learning curves is contested.**
Finding 82, the KQ7 takeaway ("learning curves are step-like rather than gradual") and the
landmark table (status "single study (multi-dataset)") present the claim of Gallistel,
Fairhurst & Balsam (2004) without challenge. Their abstract says that individual curves
"show an abrupt, often step-like increase" and that the gradual group curve is "an artifact
of group averaging" [@gallistel2004learning]. The later record is mixed, and Gallistel has
himself revised the claim. The table status should read `contested`.

- A1. *Corroboration.* In four rat experiments from a laboratory independent of Gallistel's
  (two appetitive, two with footshock), all "identified a trial at which responding
  increased abruptly in individual subjects", and that trial came earlier with a larger US
  [@morris2006effect]. In Gallistel's laboratory, an algorithm that finds changes in the
  slope of a cumulative record showed that in most mice upward changes in anticipatory head
  poking "were abrupt, and tended to occur at session boundaries"; "asymptotic" performance
  was unstable, with large bidirectional changes [@papachristos2006autoshaped]. Abstracts
  only. [Marr:A] [Evidence:behavioural]
- A2. *Challenge: a delayed onset followed by a gradual rise.* Harris fitted Weibull
  functions to individual rats' trial-by-trial magazine-approach rates, as Gallistel et al.
  had proposed. "The emergence of responding was often delayed, after which the response
  rate would increase relatively gradually across trials", and a cumulative exponential with
  a response threshold fitted each rat as well as the Weibull did. He concludes that the
  data are consistent with associative strength incremented on each trial by error
  correction [@harris2011acquisition]. A later analysis of the rate of change in individual
  rats, from a large sample, "confirms that responses are acquired and extinguish gradually"
  along a decelerating curve. Responding grew with the log of the number of trials, not with
  the exact shape an error-correction rule predicts [@harris2022learning]. Abstracts only.
  On this note's reading, a threshold on a gradually growing quantity leaves the post-onset
  rise behaviourally visible, which bears directly on finding 82's claim that only "a
  negligible portion" of a strength function would be visible. [Marr:A]
  [Evidence:behavioural]
- A3. *Challenge to the inference from model fits.* Two of the three parameters of the
  Weibull model "can be interpreted in the same manner as those in the error-correction
  model"; the third had no settled interpretation in four fear-conditioning datasets from
  humans and animals [@nihei2026interpretation]. Abstract only. That a good Weibull fit
  therefore does not by itself favour a decision threshold over error correction is this
  note's inference, not the paper's stated conclusion. [Marr:A] [Evidence:theoretical]
  [Evidence:behavioural]
- A4. *The triage candidate, read in full: not a challenge of the kind supposed.* Glautier
  (2013) does not reanalyse Gallistel et al.'s data, does not argue that abrupt individual
  curves arise from gradual processes, and does not discuss change-point methods. In two
  human predictive-learning experiments (N = 61 and N = 144) he reports individual curves
  with "the same features described by Gallistel et al. (2004)": some participants appear
  to hit on the solution at once, others learn slowly, and responding is unstable. The
  Rescorla-Wagner model fitted the fast learners worst. An extension with memory buffers
  for the previous trial's cues (the MECA model) lowered the root-mean-square error by about
  6% (2.82 to 2.65 and 2.60 to 2.43 units on an 11-point scale; both p < .001), with nine
  free parameters against seven. The author concedes that "the gains are small" and that
  models such as the Rescorla-Wagner model "are unable to provide accurate quantitative
  approximations to the observed learning curves" [@glautier2013revisiting]. The paper is an
  associative attempt to accommodate individual variability that concedes the failure
  Gallistel et al. report. It should not be cited as evidence against step-like curves.
  [Marr:A] [Evidence:behavioural] [Evidence:computational]
- A5. *The camp's response: a partial revision co-authored by Gallistel.* In the 14-group
  rat study of finding 81, trials to each decile of the peak response rate were fitted for
  each rat with four functions. A straight line, a steady rise to the peak, had the most
  support (summed BIC 9588, against 9974 for an exponential). A stepwise function, "as would
  be observed if responding were governed by a decision process when evidence for the CS-US
  relationship exceeded some threshold (Gallistel et al., 2004)", and a log function
  derived from an error-correction rule had less support still; strong evidence (Bayes
  factor of at least 10) favoured the line over the stepwise function in 69% of rats and the
  reverse in none. The authors caution that the linear trend "should not be taken to
  indicate that a steady increase is routinely seen in the individual subjects". A
  change-point parsing of the same records (a Kullback-Leibler divergence criterion of six
  nats) gave a different picture: a large first step, often after the first trial when the
  CS was highly informative, then smaller steps up and down, many of them when it was not.
  The authors write: "One of us has previously argued that responding appears abruptly ...
  (Gallistel et al., 2004). The new, more extensive data require a more nuanced view", and
  the evidence "is to some extent dependent on the analytic method used". Their reply keeps
  a decision process for the onset only: "the initial large increment reflects an
  underlying decision process whose latency is controlled by diminishing uncertainty about
  the two reinforcement rates", with later increments, "stepwise or gradual", left open
  [@harris2026information]. Full text read. [Marr:A] [Evidence:behavioural]
- Assessment. A distinct, often abrupt onset of responding in individual animals is
  reported by several laboratories, and its timing tracks informativeness (finding 81) and
  US magnitude [@morris2006effect; @papachristos2006autoshaped; @harris2026information].
  The stronger claim of finding 82, that the whole individual curve is a step so that the
  gradual group curve is only an averaging artefact, is contested. Harris's analyses find
  a delayed onset followed by a relatively gradual rise [@harris2011acquisition] and, in a
  larger sample, a gradual, decelerating curve [@harris2022learning]. The
  joint Harris and Gallistel study finds that the description depends on the method:
  decile fits favour a steady rise, while change-point parsing finds steps
  [@harris2026information]. On this note's reading, the argument from curve shape is
  weaker than finding 82 states. The argument from informativeness and timescale invariance
  (findings 77-81, with challenge 6) does not depend on curve shape. [Marr:A]
- Open question. Do decile fits, Weibull fits and change-point parsing classify the same
  individual records differently? A test: apply all three to one dataset, and to records
  simulated from a step generator (a decision threshold) and from a threshold followed by
  gradual growth, to measure each method's bias towards steps or ramps.

**R37 (check). Innate components of the insect path integrator and the interval timer.**
Chapter 03's section 11 table lists "Integration architecture" for the insect path
integrator and "Clock architecture" for the interval timer as innate components.
Outcome: notes 03 and 14 contain no controlled-rearing or developmental evidence for
either, so both should be marked, as the vertebrate row is, "assumed; not tested in studies
reviewed". [Marr:C/A] (the innateness claim concerns the function form, C, as realised in
an integration or clock architecture, A)

- Note 03's developmental and controlled-rearing evidence covers only the solar ephemeris
  (finding 36) [@dyer1994development], the star compass [@emlen1970celestial] and
  geometric reorientation (finding 58) [@chiandetti2008innate; @vallortigara2009doing].
  None of the path-integration or central-complex findings (6-35) tests animals reared
  without the relevant experience or asks when the integrator becomes functional. The
  interval-timing findings (66-71) come from trained adult animals.
- Note 14's developmental evidence on path integration concerns birds, not insects:
  goslings walked straight home after displacement [@vonsaintpaul1982geese], and young
  pigeons rely on route-based, compass-referenced integration before a site-based map
  [@wiltschko1985pigeon; @wiltschko1999orientierungssystem]. These show early use in
  ontogeny, not independence from experience. Note 14's hand-raising evidence for an
  endogenous timekeeper concerns the circannual migration programme
  [@gwinner1978endogenously; @gwinner1996circadian], which belongs to the inherited
  migratory vector, not to the interval timer's timing of durations and rates.

**R38 (check). Doeller & Burgess (2008): the fMRI evidence is in a companion paper.**
Full text read. doeller2008distinct is behavioural only: 132 male participants in
virtual-reality overshadowing, blocking and learned-irrelevance experiments. It has no fMRI
component of its own and cites the neural dissociation to a companion paper in the same
issue. Its record in `_p2` keeps status and fidelity, with this scope noted. The companion
paper is verified in `_p90`, and Chapter 03 should cite it, not doeller2008distinct, for
the neural result.

- In a virtual arena with a circular boundary, one landmark and distant orientation cues,
  16 men learned object locations, two objects tied to the boundary and two to the
  landmark, while landmark and boundary were moved relative to each other between blocks.
  Learning rates did not differ between the two kinds of object. During feedback, learning
  of boundary-related locations corresponded to activation of the right posterior
  hippocampus and learning of landmark-related locations to the right dorsal striatum (peak
  in the caudate head). Higher activation went with greater improvement on the next trial
  with the same object. The two systems appeared to combine "bottom-up", without direct
  interaction, with ventromedial prefrontal involvement when both were similarly active
  [@doeller2008parallel]. [Marr:I] [Evidence:neuroimaging]
- Linking inference. The behavioural dissociation of learning rules, incidental and
  competition-immune for boundaries and error-correcting for landmarks (finding 61)
  [@doeller2008distinct], is an algorithm-level claim. The fMRI result assigns the two
  rules to distinct substrates through the covariation of trial-by-trial learning with
  regional activity. It supports, but does not by itself show, that each region implements
  its rule. [Marr:A/I]
- Qualifications. The hypothesised regions were thresholded at P = 0.001 uncorrected, on a
  priori grounds. In the replace phase, hippocampal activity did not simply track the
  boundary's influence; it reflected that influence jointly with a trial-within-block
  effect, whereas striatal activity tracked the landmark's influence. The evidence is
  correlational, from a single study of 16 men. Finding 61's [Marr:A/I] tag should be read
  as [Marr:A] for doeller2008distinct's own evidence, with the implementational part carried
  by doeller2008parallel.

### Round 2

Pass p91 (LLM-assisted), round 2 of the honesty and verification pass (2026-12-07),
covering item S03 of `workflows/residuals2_triage_2026-12-07.json`. New works are recorded
in `bibliography/verification/03_animal_navigation_calculators_p91.json`. Search of
2026-12-07: Crossref, OpenAlex, PubMed and Europe PMC for the ontogeny of foraging,
learning walks and orientation or learning flights in desert ants, honeybees and
bumblebees, with forward searches from Wehner, Meier & Zollikofer (2004) and Müller &
Wehner (2010). Full texts were read where open (noted per item); two journal full texts
were read in the reprints and chapter versions of the first author's doctoral thesis
(University of Würzburg).

**S03 (source). Path integration in naive insects: in use from the first excursions,
measured on the first foraging trip only after learning walks, innateness not tested.**
Chapter 03's open question asks whether naive ants or bees path integrate accurately on
their first outbound trip, and its section 11 table marks the insect integration
architecture "assumed; not tested". Outcome: studies of nest-directed behaviour on the
earliest excursions and of home-vector use on the first foraging trip exist, so the open
question should cite them. None measures path-integration accuracy on a naive animal's first
outbound trip with its prior experience controlled, so the table row keeps "innateness not
tested". This also qualifies R37 above: studies outside this note do ask when the integrator
is first used, but none tests innateness, so R37's outcome stands.

- S1. *Ontogeny of excursions in desert ants.* Individually followed *Cataglyphis bicolor*
  foragers have short foraging lives (half-life 4.5 days, 3.7 ± 1.9 runs per day), during
  which run duration, maximum distance (up to 28.2 ± 4.1 m), success and, above all,
  direction fidelity increase [@wehner2004ontogeny]. Abstract only; the abstract reports no
  measure of path integration. A later review, drawing on a sketch based on that paper, says
  the ant's first excursion covers only a few centimetres and that its direct return
  "indicates that the homeward leg of the path is guided by path integration"
  [@collett2023instinct]. That is the review's inference from a path drawing, not a
  measurement of accuracy. In *C. fortis*, newcomers made at least three and up to seven
  learning walks, starting within 0.3 m of the nest and widening, before foraging; ants that
  found food during a learning walk returned to the nest in a straight line. Its displacement
  tests used zero-vector ants, so they measured landmark learning (which improved gradually
  with the number of learning walks), not path integration [@fleischmann2016ontogeny].
  [Marr:A] [Evidence:behavioural] [Evidence:developmental]
- S2. *Nest-directed gazes on the earliest learning walks follow a compass-referenced vector.*
  In *C. noda* novices, the longest stopping phase of each pirouette pointed at the nest
  entrance (mean 177.0°, nest at 180°, 95% CI 167.9°–186.0°, n = 15). Blocking the
  polarization pattern, UV light and the sun's position from the first day of learning walks
  left this accuracy unchanged (mean 183.2°, CI 166.4°–200.0°, n = 15) [@grob2017role].
  Removing the horizontal component of the magnetic field during a learning walk abolished
  the nest-directed gaze. Rotating it by +90°, 180° or −90° turned the gaze onto the fictive
  nest that the rotated field implies (means 166.8°, 173.8° and 167.3° relative to the
  fictive nest, n = 15 each) [@fleischmann2018geomagnetic]. With the horizontal component
  removed for three days, gazes were random; with the whole field removed they stayed
  nest-directed (mean 189.1°, n = 15), which the authors read as a switch to a backup
  compass [@grob2024importance]. Because the nest entrance is not visible to the ant and the
  gaze follows the manipulated field rather than the real nest, the authors infer that the
  gaze reads out a path integrator with a geomagnetic compass [@fleischmann2018geomagnetic;
  @collett2023instinct]. Qualifications: *C. fortis*, from featureless salt pans, makes no
  gaze-back stops during its learning-walk turns; the analysed walks were early ones, but
  whether a walk was an ant's first "usually could not" be decided
  [@fleischmann2017species]; and the distances are centimetres to about a metre. The
  nest-directed stops reported in *Ocymyrmex* [@muller2010path] were made by experienced
  ants performing "re-learning walks" after the landmarks around the nest were changed
  [@fleischmann2017species], not by naive ants. [Marr:A] [Evidence:behavioural] Linking
  inference: the gaze is a behavioural readout of a stored, compass-referenced nest direction
  [Marr:A]. That this direction is computed by integrating the walk is inferred from its
  dependence on the compass and the nest's invisibility; it is not measured.
- S3. *Home-vector use on the first foraging trip.* *C. noda* novices completed their
  learning walks and were then trained to a feeder 5 m from the nest. Captured on their
  first feeder visit and released 5 m from the nest on the opposite side, so that the home
  vector pointed away from the nest, they "followed their home vectors almost completely".
  Median ± IQR distances to the turning point were 4.4 ± 2.0 m (n = 33), 4.6 ± 1.7 m
  (n = 32) and 3.8 ± 1.7 m (n = 32) in three setups, and 4.2 ± 2.4 m (n = 10) for ants
  trained in a glass channel. After ten visits the run-off was shorter (3.3 ± 1.2, 3.2 ± 1.1
  and 2.9 ± 1.8 m; significant in five of six comparisons) as landmark guidance came into
  play. The authors conclude that "foragers rely on their path integrator from their first
  feeder visit onward" [@fleischmann2018early]. Full text read. This is the closest
  measurement located of path integration on a first foraging trip. It measures the distance
  run off in a cue-conflict test, not the error of a homing run, and direction accuracy was
  not quantified in the text. The ants had already made days of learning walks. [Marr:A]
  [Evidence:behavioural]
- S4. *Bees.* Bumblebees (*Bombus terrestris*, commercially reared, n = 33) were filmed on the
  first occasion they left the nest. Within the first 5 cm of their first learning flight,
  32 of them fixated the nest (body axis within ±10° of it). The authors argue that path
  integration is "a likely answer" to how a bee unacquainted with its surroundings knows
  when it faces the nest; they did not test it. The bees had seen daylight through
  transparent exit tubes for a few days before release [@collett2023how]. In honeybees,
  harmonic-radar tracks showed that later orientation flights were faster and covered more
  area than earlier ones, each confined to a narrow sector, with the changes tied to the
  number of previous flights rather than to age [@capaldi2000ontogeny]. Homing after a
  single orientation flight has been tested only with displaced bees, which removes the
  path-integration vector. First-flight bees homed quickly from sites in view of the
  landmarks near the hive but were confused out of their sight [@capaldi1999role]. Bees
  returned faster and straighter from areas explored on their first flight, with path
  integration excluded as the explanation [@degen2016honeybees]. Abstracts only for the
  three honeybee studies. No honeybee study located measures path-integration accuracy on a
  first flight. [Marr:A] [Evidence:behavioural]
- S5. *Experience-dependent calibration of the compass inputs.* Structural plasticity in the
  central complex and mushroom bodies of *C. noda* after learning walks required UV light
  with a naturally changing polarization pattern, which the authors take as initial
  calibration of the celestial compass [@grob2017role]. Manipulating the magnetic field
  also altered this plasticity [@grob2024importance]. [Marr:I] [Evidence:neurophysiological]
  Linking inference: structural change in compass and memory centres coinciding with
  learning walks is read as calibration of the compass input [Marr:A/I]; neither study shows that the
  change is needed for accurate integration. On this note's reading, the celestial compass
  input to the integrator is calibrated by experience during learning walks. The magnetic
  compass that guides the earliest gazes is held to need no calibration
  [@collett2023instinct], so a fixed component and a calibrated one coexist. Whether the
  integration operation itself is independent of experience, no study located tests.
  [Marr:A]
- Assessment. Path integration is used from the first excursions of naive desert ants:
  nest-directed gazes on the earliest learning walks depend on a compass and follow a
  rotated field to a fictive nest [@grob2017role; @fleischmann2018geomagnetic;
  @grob2024importance]. After learning walks, ants run off almost the whole home vector on
  their first foraging trip [@fleischmann2018early]. Bumblebees fixate the nest on their
  first learning flight, by a mechanism argued, not shown, to be path integration
  [@collett2023how]. Early use is not innateness. Every animal tested had prior experience
  (walking inside the nest, learning walks or daylight exposure), no study restricted that
  experience before a first homing run, and none measured the error of such a run. No study
  was located (search of 2026-12-07) that measures path-integration accuracy on a naive
  animal's first outbound trip with its prior experience controlled. Chapter 03's open
  question should cite S1 to S4 and be narrowed to that controlled test. The section 11
  table row should keep "innateness not tested" and may add that the integrator is in use
  from the first excursions. [Marr:C/A] (the innateness claim concerns the function form, C,
  as realised in an integration architecture, A)
- Open question (reworded for Chapter 03). Is the error of a naive ant's first homing run,
  taken from its first outward excursion before any learning walk has widened, as small as
  an experienced forager's and of the same systematic pattern [@muller1988path]? Is it
  unchanged in ants whose experience of walking and of compass cues before that run has
  been restricted?

## Sources

Each entry ends with the verifier's status (`verified`, `corrected` or `unverifiable`). The researcher located a matching
Crossref, OpenAlex or PubMed record for every entry with a DOI below and checked
abstracts where available; books and chapters without DOIs were located in OpenAlex or
through published reviews.

- [@babb2006episodic] Babb, S. J., & Crystal, J. D. (2006). Episodic-like memory in the rat. *Current Biology*, 16(13), 1317-1321. doi:10.1016/j.cub.2006.05.025. verified
- [@balsam2009temporal] Balsam, P. D., & Gallistel, C. R. (2009). Temporal maps and informativeness in associative learning. *Trends in Neurosciences*, 32(2), 73-78. doi:10.1016/j.tins.2008.10.004. verified
- [@behbahani2021drosophila] Behbahani, A. H., Palmer, E. H., Corfas, R. A., & Dickinson, M. H. (2021). Drosophila re-zero their path integrator at the center of a fictive food patch. *Current Biology*, 31(20), 4534-4546.e5. doi:10.1016/j.cub.2021.08.006. verified
- [@bennett1996animals] Bennett, A. T. D. (1996). Do animals have cognitive maps? *Journal of Experimental Biology*, 199(1), 219-224. doi:10.1242/jeb.199.1.219. verified
- [@biebach1989timeandplace] Biebach, H., Gordijn, M., & Krebs, J. R. (1989). Time-and-place learning by garden warblers, *Sylvia borin*. *Animal Behaviour*, 37, 353-360. doi:10.1016/0003-3472(89)90083-3. verified
- [@brown2007growing] Brown, A. A., Spetch, M. L., & Hurd, P. L. (2007). Growing in circles: Rearing environment alters spatial navigation in fish. *Psychological Science*, 18(7), 569-573. doi:10.1111/j.1467-9280.2007.01941.x. verified
- [@buhusi2005makes] Buhusi, C. V., & Meck, W. H. (2005). What makes us tick? Functional and neural mechanisms of interval timing. *Nature Reviews Neuroscience*, 6(10), 755-765. doi:10.1038/nrn1764. verified
- [@capaldi1999role] Capaldi, E. A., & Dyer, F. C. (1999). The role of orientation flights on homing performance in honeybees. *Journal of Experimental Biology*, 202(12), 1655-1666. doi:10.1242/jeb.202.12.1655. verified (p91; PubMed 10333511; abstract only)
- [@capaldi2000ontogeny] Capaldi, E. A., Smith, A. D., Osborne, J. L., Fahrbach, S. E., Farris, S. M., Reynolds, D. R., Edwards, A. S., Martin, A., Robinson, G. E., Poppy, G. M., & Riley, J. R. (2000). Ontogeny of orientation flight in the honeybee revealed by harmonic radar. *Nature*, 403(6769), 537-540. doi:10.1038/35000564. verified (p91; PubMed 10676960; abstract only)
- [@cheeseman2014reply] Cheeseman, J. F., Millar, C. D., Greggers, U., Lehmann, K., Pawley, M. D. M., Gallistel, C. R., Warman, G. R., & Menzel, R. (2014). Reply to Cheung et al.: The cognitive map hypothesis remains the best interpretation of the data in honeybee navigation. *PNAS*, 111(42), E4398. doi:10.1073/pnas.1415738111. verified (page E4398 confirmed in PubMed 25277971)
- [@cheeseman2014wayfinding] Cheeseman, J. F., Millar, C. D., Greggers, U., Lehmann, K., Pawley, M. D. M., Gallistel, C. R., Warman, G. R., & Menzel, R. (2014). Way-finding in displaced clock-shifted bees proves bees use a cognitive map. *PNAS*, 111(24), 8949-8954. doi:10.1073/pnas.1408039111. verified
- [@cheng1986purely] Cheng, K. (1986). A purely geometric module in the rat's spatial representation. *Cognition*, 23(2), 149-178. doi:10.1016/0010-0277(86)90041-7. verified
- [@cheng2005geometric] Cheng, K., & Newcombe, N. S. (2005). Is there a geometric module for spatial orientation? Squaring theory and evidence. *Psychonomic Bulletin & Review*, 12(1), 1-23. doi:10.3758/BF03196346. verified
- [@cheng2008whither] Cheng, K. (2008). Whither geometry? Troubles of the geometric module. *Trends in Cognitive Sciences*, 12(9), 355-361. doi:10.1016/j.tics.2008.06.004. verified
- [@cheng2013years] Cheng, K., Huttenlocher, J., & Newcombe, N. S. (2013). 25 years of research on the use of geometry in spatial reorientation: A current theoretical perspective. *Psychonomic Bulletin & Review*, 20(6), 1033-1054. doi:10.3758/s13423-013-0416-1. verified
- [@cheung2008information] Cheung, A., Stürzl, W., Zeil, J., & Cheng, K. (2008). The information content of panoramic images II: View-based navigation in nonrectangular experimental arenas. *Journal of Experimental Psychology: Animal Behavior Processes*, 34(1), 15-30. doi:10.1037/0097-7403.34.1.15. verified
- [@cheung2014still] Cheung, A., Collett, M., Collett, T. S., Dewar, A., Dyer, F., Graham, P., Mangan, M., Narendra, A., Philippides, A., Stürzl, W., Webb, B., Wystrach, A., & Zeil, J. (2014). Still no convincing evidence for cognitive map use by honeybees. *PNAS*, 111(42), E4396-E4397. doi:10.1073/pnas.1413581111. verified
- [@chiandetti2008innate] Chiandetti, C., & Vallortigara, G. (2008). Is there an innate geometric module? Effects of experience with angular geometric cues on spatial re-orientation based on the shape of the environment. *Animal Cognition*, 11(1), 139-146. doi:10.1007/s10071-007-0099-y (online 2007). verified
- [@church1982temporal] Church, R. M., & Gibbon, J. (1982). Temporal generalization. *Journal of Experimental Psychology: Animal Behavior Processes*, 8(2), 165-186. doi:10.1037/0097-7403.8.2.165. verified
- [@clayton1998episodic] Clayton, N. S., & Dickinson, A. (1998). Episodic-like memory during cache recovery by scrub jays. *Nature*, 395(6699), 272-274. doi:10.1038/26216. verified
- [@clayton2003animals] Clayton, N. S., Bussey, T. J., & Dickinson, A. (2003). Can animals recall the past and plan for the future? *Nature Reviews Neuroscience*, 4(8), 685-691. doi:10.1038/nrn1180. verified
- [@clayton2008response] Clayton, N. S., Correia, S. P. C., Raby, C. R., Alexis, D. M., Emery, N. J., & Dickinson, A. (2008). Response to Suddendorf & Corballis (2008): In defence of animal foresight. *Animal Behaviour*, 76(4), e9-e11. doi:10.1016/j.anbehav.2008.06.020. verified
- [@collett1998local] Collett, M., Collett, T. S., Bisch, S., & Wehner, R. (1998). Local and global vectors in desert ant navigation. *Nature*, 394(6690), 269-272. doi:10.1038/28378. verified
- [@collett2013spatial] Collett, M., Chittka, L., & Collett, T. S. (2013). Spatial memory in insect navigation. *Current Biology*, 23(17), R789-R800. doi:10.1016/j.cub.2013.07.020. verified
- [@collett2023how] Collett, T. S., Robert, T., Frasnelli, E., Philippides, A., & Hempel de Ibarra, N. (2023). How bumblebees coordinate path integration and body orientation at the start of their first learning flight. *Journal of Experimental Biology*, 226(8), jeb245271. doi:10.1242/jeb.245271. verified (p91; PubMed 36995307; full text read, PMC10263152)
- [@collett2023instinct] Collett, T. S., & Hempel de Ibarra, N. (2023). An 'instinct for learning': The learning flights and walks of bees, wasps and ants from the 1850s to now. *Journal of Experimental Biology*, 226(6), jeb245278. doi:10.1242/jeb.245278. verified (p91; PubMed 37015045; review; full text read, PMC10112973)
- [@collett2025neuroethology] Collett, T. S., Graham, P., & Heinze, S. (2025). The neuroethology of ant navigation. *Current Biology*, 35(3), R110-R124. doi:10.1016/j.cub.2024.12.034. verified
- [@correia2007western] Correia, S. P. C., Dickinson, A., & Clayton, N. S. (2007). Western scrub-jays anticipate future needs independently of their current motivational state. *Current Biology*, 17(10), 856-861. doi:10.1016/j.cub.2007.03.063. verified
- [@cramer1997vervet] Cramer, A. E., & Gallistel, C. R. (1997). Vervet monkeys as travelling salesmen. *Nature*, 387(6632), 464. doi:10.1038/387464a0. verified
- [@cruse2011need] Cruse, H., & Wehner, R. (2011). No need for a cognitive map: Decentralized memory for insect navigation. *PLoS Computational Biology*, 7(3), e1002009. doi:10.1371/journal.pcbi.1002009. verified
- [@crystal2021evaluating] Crystal, J. D. (2021). Evaluating evidence from animal models of episodic memory. *Journal of Experimental Psychology: Animal Learning and Cognition*, 47(3), 337-356. doi:10.1037/xan0000294. verified
- [@dacke2013dung] Dacke, M., Baird, E., Byrne, M., Scholtz, C. H., & Warrant, E. J. (2013). Dung beetles use the Milky Way for orientation. *Current Biology*, 23(4), 298-300. doi:10.1016/j.cub.2012.12.034. verified
- [@degen2016honeybees] Degen, J., Kirbach, A., Reiter, L., Lehmann, K., Norton, P., Storms, M., Koblofsky, M., Winter, S., Georgieva, P. B., Nguyen, H., Chamkhi, H., Meyer, H., Singh, P. K., Manz, G., Greggers, U., & Menzel, R. (2016). Honeybees learn landscape features during exploratory orientation flights. *Current Biology*, 26(20), 2800-2804. doi:10.1016/j.cub.2016.08.013. verified (p91; PubMed 27693138; abstract only)
- [@dhein2023cognitive] Dhein, K. (2023). The cognitive map debate in insects: A historical perspective on what is at stake. *Studies in History and Philosophy of Science*, 98, 62-79. doi:10.1016/j.shpsa.2022.12.008. verified
- [@dickinson1996insects] Dickinson, J. A., & Dyer, F. C. (1996). How insects learn about the sun's course: Alternative modeling approaches. In P. Maes et al. (Eds.), *From Animals to Animats 4* (pp. 193-203). MIT Press. doi:10.7551/mitpress/3118.003.0025. verified (conference proceedings; pages 193-203 confirmed in Crossref)
- [@doeller2008distinct] Doeller, C. F., & Burgess, N. (2008). Distinct error-correcting and incidental learning of location relative to landmarks and boundaries. *PNAS*, 105(15), 5909-5914. doi:10.1073/pnas.0711433105. verified
- [@doeller2008parallel] Doeller, C. F., King, J. A., & Burgess, N. (2008). Parallel striatal and hippocampal systems for landmarks and boundaries in spatial memory. *PNAS*, 105(15), 5915-5920. doi:10.1073/pnas.0801489105. verified (p90; PubMed 18408152; full text read, PMC2311337; companion fMRI paper to doeller2008distinct)
- [@dyer1991bees] Dyer, F. C. (1991). Bees acquire route-based memories but not cognitive maps in a familiar landscape. *Animal Behaviour*, 41(2), 239-246. doi:10.1016/S0003-3472(05)80475-0. verified
- [@dyer1994development] Dyer, F. C., & Dickinson, J. A. (1994). Development of sun compensation by honeybees: How partially experienced bees estimate the sun's course. *PNAS*, 91(10), 4471-4474. doi:10.1073/pnas.91.10.4471. verified
- [@dyer1996suncompass] Dyer, F. C., & Dickinson, J. A. (1996). Sun-compass learning in insects: Representation in a simple mind. *Current Directions in Psychological Science*, 5(3), 67-72. doi:10.1111/1467-8721.ep10772759. verified
- [@emlen1967migratory] Emlen, S. T. (1967). Migratory orientation in the indigo bunting, *Passerina cyanea*. Part II: Mechanism of celestial orientation. *The Auk*, 84(4), 463-489. doi:10.2307/4083330. verified
- [@emlen1970celestial] Emlen, S. T. (1970). Celestial rotation: Its importance in the development of migratory orientation. *Science*, 170(3963), 1198-1201. doi:10.1126/science.170.3963.1198. verified
- [@esch2001honeybee] Esch, H. E., Zhang, S., Srinivasan, M. V., & Tautz, J. (2001). Honeybee dances communicate distances measured by optic flow. *Nature*, 411(6837), 581-583. doi:10.1038/35079072. verified
- [@etienne2004path] Etienne, A. S., & Jeffery, K. J. (2004). Path integration in mammals. *Hippocampus*, 14(2), 180-192. doi:10.1002/hipo.10173. verified
- [@fleischmann2016ontogeny] Fleischmann, P. N., Christian, M., Müller, V. L., Rössler, W., & Wehner, R. (2016). Ontogeny of learning walks and the acquisition of landmark information in desert ants, *Cataglyphis fortis*. *Journal of Experimental Biology*, 219(19), 3137-3145. doi:10.1242/jeb.140459. verified (p91; PubMed 27481270; full text read in the reprint in the first author's Würzburg doctoral thesis)
- [@fleischmann2017species] Fleischmann, P. N., Grob, R., Wehner, R., & Rössler, W. (2017). Species-specific differences in the fine structure of learning walk elements in *Cataglyphis* ants. *Journal of Experimental Biology*, 220(13), 2426-2435. doi:10.1242/jeb.158147. verified (p91; PubMed 28679795; full text read in the reprint in the first author's Würzburg doctoral thesis)
- [@fleischmann2018early] Fleischmann, P. N., Rössler, W., & Wehner, R. (2018). Early foraging life: Spatial and temporal aspects of landmark learning in the ant *Cataglyphis noda*. *Journal of Comparative Physiology A*, 204(6), 579-592. doi:10.1007/s00359-018-1260-6. verified (p91; PubMed 29679143; full text read, PMC5966506)
- [@fleischmann2018geomagnetic] Fleischmann, P. N., Grob, R., Müller, V. L., Wehner, R., & Rössler, W. (2018). The geomagnetic field is a compass cue in *Cataglyphis* ant navigation. *Current Biology*, 28(9), 1440-1444.e2. doi:10.1016/j.cub.2018.03.043. verified (p91; PubMed 29706513; abstract read; numbers from the chapter version in the first author's Würzburg doctoral thesis)
- [@froy2003illuminating] Froy, O., Gotter, A. L., Casselman, A. L., & Reppert, S. M. (2003). Illuminating the circadian clock in monarch butterfly migration. *Science*, 300(5623), 1303-1305. doi:10.1126/science.1084874. verified
- [@gallistel1989animal] Gallistel, C. R. (1989). Animal cognition: The representation of space, time and number. *Annual Review of Psychology*, 40, 155-189. doi:10.1146/annurev.ps.40.020189.001103. verified
- [@gallistel1990organization] Gallistel, C. R. (1990). *The Organization of Learning*. MIT Press (Bradford Books). No DOI; existence confirmed by contemporaneous reviews (e.g., Science 252:1015, doi:10.1126/science.252.5008.1015). verified (648 pp; Open Library and author's publication list)
- [@gallistel1996computations] Gallistel, C. R., & Cramer, A. E. (1996). Computations on metric maps in mammals: Getting oriented and choosing a multi-destination route. *Journal of Experimental Biology*, 199(1), 211-217. doi:10.1242/jeb.199.1.211. verified
- [@gallistel1998symbolic] Gallistel, C. R. (1998). Symbolic processes in the brain: The case of insect navigation. In D. Scarborough & S. Sternberg (Eds.), *An Invitation to Cognitive Science, Vol. 4: Methods, Models, and Conceptual Issues* (pp. 1-51). MIT Press. doi:10.7551/mitpress/3967.003.0004. verified (pages 1-51 and subtitle confirmed in the author's publication list; Crossref gives the main title only)
- [@gallistel2000replacement] Gallistel, C. R. (2000). The replacement of general-purpose learning models with adaptively specialized learning modules. In M. S. Gazzaniga (Ed.), *The New Cognitive Neurosciences* (2nd ed., pp. 1179-1191). MIT Press. No DOI (OpenAlex record). verified (pages 1179-1191 confirmed in the author's preprint and publication list)
- [@gallistel2000time] Gallistel, C. R., & Gibbon, J. (2000). Time, rate, and conditioning. *Psychological Review*, 107(2), 289-344. doi:10.1037/0033-295X.107.2.289. verified
- [@gallistel2004learning] Gallistel, C. R., Fairhurst, S., & Balsam, P. (2004). The learning curve: Implications of a quantitative analysis. *PNAS*, 101(36), 13124-13131. doi:10.1073/pnas.0404965101. verified
- [@gallistel2009memory] Gallistel, C. R., & King, A. P. (2009). *Memory and the Computational Brain: Why Cognitive Science Will Transform Neuroscience*. Wiley-Blackwell. doi:10.1002/9781444310498. verified
- [@gallistel2011prelinguistic] Gallistel, C. R. (2011). Prelinguistic thought. *Language Learning and Development*, 7(4), 253-262. doi:10.1080/15475441.2011.578548. verified
- [@gallistel2013neuroscience] Gallistel, C. R., & Matzel, L. D. (2013). The neuroscience of learning: Beyond the Hebbian synapse. *Annual Review of Psychology*, 64, 169-200. doi:10.1146/annurev-psych-113011-143807. verified
- [@gallistel2014time] Gallistel, C. R., & Balsam, P. D. (2014). Time to rethink the neural mechanisms of learning and memory. *Neurobiology of Learning and Memory*, 108, 136-144. doi:10.1016/j.nlm.2013.11.019. verified
- [@gallistel2017coding] Gallistel, C. R. (2017). The coding question. *Trends in Cognitive Sciences*, 21(7), 498-508. doi:10.1016/j.tics.2017.04.012. verified
- [@gallistel2017learning] Gallistel, C. R. (2017). Learning and representation. In J. H. Byrne (Ed.), *Learning and Memory: A Comprehensive Reference* (2nd ed., Vol. 1, pp. 141-154). Academic Press/Elsevier. doi:10.1016/B978-0-12-809324-5.21009-2. verified (Crossref chapter record, pp. 141-154; Vol. 1, Learning Theory and Behavior, vol. ed. R. Menzel, placement confirmed by the volume's consecutive Crossref pagination; abstract in the Rutgers repository confirms content; verbatim quotations not re-checked by the verifier, full text paywalled)
- [@gallistel2019contingency] Gallistel, C. R., Craig, A. R., & Shahan, T. A. (2019). Contingency, contiguity, and causality in conditioning: Applying information theory and Weber's law to the assignment of credit problem. *Psychological Review*, 126(5), 761-773. doi:10.1037/rev0000163. verified
- [@gallistel2021physical] Gallistel, C. R. (2021). The physical basis of memory. *Cognition*, 213, 104533. doi:10.1016/j.cognition.2020.104533. verified
- [@gibbon1977scalar] Gibbon, J. (1977). Scalar expectancy theory and Weber's law in animal timing. *Psychological Review*, 84(3), 279-325. doi:10.1037/0033-295X.84.3.279. verified
- [@gibbon1977trial] Gibbon, J., Baldock, M. D., Locurto, C., Gold, L., & Terrace, H. S. (1977). Trial and intertrial durations in autoshaping. *Journal of Experimental Psychology: Animal Behavior Processes*, 3(3), 264-284. doi:10.1037/0097-7403.3.3.264. verified
- [@gibbon1984scalar] Gibbon, J., Church, R. M., & Meck, W. H. (1984). Scalar timing in memory. *Annals of the New York Academy of Sciences*, 423, 52-77. doi:10.1111/j.1749-6632.1984.tb23417.x. verified
- [@giraldo2018sun] Giraldo, Y. M., Leitch, K. J., Ros, I. G., Warren, T. L., Weir, P. T., & Dickinson, M. H. (2018). Sun navigation requires compass neurons in Drosophila. *Current Biology*, 28(17), 2845-2852.e4. doi:10.1016/j.cub.2018.07.002. verified
- [@glautier2013revisiting] Glautier, S. (2013). Revisiting the learning curve (once again). *Frontiers in Psychology*, 4, 982. doi:10.3389/fpsyg.2013.00982. verified (p90; PubMed 24421774; full text read, PMC3872722)
- [@goulard2023emergent] Goulard, R., Heinze, S., & Webb, B. (2023). Emergent spatial goals in an integrative model of the insect central complex. *PLOS Computational Biology*, 19(12), e1011480. doi:10.1371/journal.pcbi.1011480. verified
- [@gould1986locale] Gould, J. L. (1986). The locale map of honey bees: Do insects have cognitive maps? *Science*, 232(4752), 861-863. doi:10.1126/science.232.4752.861. verified
- [@gould1987learning] Gould, J. L., & Marler, P. (1987). Learning by instinct. *Scientific American*, 256(1), 74-85. doi:10.1038/scientificamerican0187-74. verified; non-peer-reviewed (popular science magazine), used only for the position, not for empirical claims
- [@gouteux2001rhesus] Gouteux, S., Thinus-Blanc, C., & Vauclair, J. (2001). Rhesus monkeys use geometric and nongeometric information during a reorientation task. *Journal of Experimental Psychology: General*, 130(3), 505-519. doi:10.1037/0096-3445.130.3.505. verified
- [@green2017neural] Green, J., Adachi, A., Shah, K. K., Hirokawa, J. D., Magani, P. S., & Maimon, G. (2017). A neural circuit architecture for angular integration in Drosophila. *Nature*, 546(7656), 101-106. doi:10.1038/nature22343. verified
- [@grob2017role] Grob, R., Fleischmann, P. N., Grübel, K., Wehner, R., & Rössler, W. (2017). The role of celestial compass information in *Cataglyphis* ants during learning walks and for neuroplasticity in the central complex and mushroom bodies. *Frontiers in Behavioral Neuroscience*, 11, 226. doi:10.3389/fnbeh.2017.00226. verified (p91; PubMed 29184487; full text read, PMC5694495)
- [@grob2024importance] Grob, R., Müller, V. L., Grübel, K., Rössler, W., & Fleischmann, P. N. (2024). Importance of magnetic information for neuronal plasticity in desert ants. *PNAS*, 121(8), e2320764121. doi:10.1073/pnas.2320764121. verified (p91; PubMed 38346192; full text read, PMC10895258)
- [@harris2011acquisition] Harris, J. A. (2011). The acquisition of conditioned responding. *Journal of Experimental Psychology: Animal Behavior Processes*, 37(2), 151-164. doi:10.1037/a0021883. verified (p90; PubMed 21381859; abstract only)
- [@harris2022learning] Harris, J. A. (2022). The learning curve, revisited. *Journal of Experimental Psychology: Animal Learning and Cognition*, 48(4), 265-280. doi:10.1037/xan0000331. verified (p90; PubMed 35771547; abstract only)
- [@harris2026information] Harris, J. A., & Gallistel, C. R. (2026). Information, certainty, and learning. *eLife*, 13, RP102155. doi:10.7554/eLife.102155. Version of record 2 Feb 2026; first posted as an eLife reviewed preprint in 2024 (bioRxiv doi:10.1101/2024.07.31.606111). verified
- [@hayward2004failure] Hayward, A. J., Good, M. A., & Pearce, J. M. (2004). Failure of a landmark to restrict spatial learning based on the shape of the environment. *Quarterly Journal of Experimental Psychology Section B*, 57(4b), 289-314. doi:10.1080/02724990344000150. verified
- [@heinze2007maplike] Heinze, S., & Homberg, U. (2007). Maplike representation of celestial E-vector orientations in the brain of an insect. *Science*, 315(5814), 995-997. doi:10.1126/science.1135531. verified
- [@heinze2018principles] Heinze, S., Narendra, A., & Cheung, A. (2018). Principles of insect path integration. *Current Biology*, 28(17), R1043-R1058. doi:10.1016/j.cub.2018.04.058. verified
- [@hermer1994geometric] Hermer, L., & Spelke, E. S. (1994). A geometric process for spatial reorientation in young children. *Nature*, 370(6484), 57-59. doi:10.1038/370057a0. verified
- [@honkanen2019insect] Honkanen, A., Adden, A., da Silva Freitas, J., & Heinze, S. (2019). The insect central complex and the neural basis of navigational strategies. *Journal of Experimental Biology*, 222(Suppl. 1), jeb188854. doi:10.1242/jeb.188854. verified
- [@hulse2021connectome] Hulse, B. K., Haberkern, H., Franconville, R., Turner-Evans, D. B., Takemura, S., Wolff, T., Noorman, M., Dreher, M., et al. (2021). A connectome of the Drosophila central complex reveals network motifs suitable for flexible navigation and context-dependent action selection. *eLife*, 10, e66039. doi:10.7554/eLife.66039. verified
- [@johansson2014memory] Johansson, F., Jirenhed, D.-A., Rasmussen, A., Zucca, R., & Hesslow, G. (2014). Memory trace and timing mechanism localized to cerebellar Purkinje cells. *PNAS*, 111(41), 14930-14934. doi:10.1073/pnas.1415371111. verified
- [@julian2015place] Julian, J. B., Keinath, A. T., Muzzio, I. A., & Epstein, R. A. (2015). Place recognition and heading retrieval are mediated by dissociable cognitive systems in mice. *PNAS*, 112(20), 6503-6508. doi:10.1073/pnas.1424194112. verified (title word "retrieval" confirmed in Crossref and PubMed 25941390)
- [@keinath2017environmental] Keinath, A. T., Julian, J. B., Epstein, R. A., & Muzzio, I. A. (2017). Environmental geometry aligns the hippocampal map during spatial reorientation. *Current Biology*, 27(3), 309-317. doi:10.1016/j.cub.2016.11.046. verified
- [@kim2017idiothetic] Kim, I. S., & Dickinson, M. H. (2017). Idiothetic path integration in the fruit fly Drosophila melanogaster. *Current Biology*, 27(15), 2227-2238.e3. doi:10.1016/j.cub.2017.06.026. verified
- [@kim2017ring] Kim, S. S., Rouault, H., Druckmann, S., & Jayaraman, V. (2017). Ring attractor dynamics in the Drosophila central brain. *Science*, 356(6340), 849-853. doi:10.1126/science.aal4835. verified
- [@knaden2006ant] Knaden, M., & Wehner, R. (2006). Ant navigation: Resetting the path integrator. *Journal of Experimental Biology*, 209(1), 26-31. doi:10.1242/jeb.01976. verified
- [@knaden2006importance] Knaden, M., Lange, C., & Wehner, R. (2006). The importance of procedural knowledge in desert-ant navigation. *Current Biology*, 16(21), R916-R917. doi:10.1016/j.cub.2006.09.059. verified
- [@lattal1999trial] Lattal, K. M. (1999). Trial and intertrial durations in Pavlovian conditioning: Issues of learning and performance. *Journal of Experimental Psychology: Animal Behavior Processes*, 25(4), 433-450. doi:10.1037/0097-7403.25.4.433. verified
- [@lee2010modular] Lee, S. A., & Spelke, E. S. (2010). A modular geometric mechanism for reorientation in children. *Cognitive Psychology*, 61(2), 152-176. doi:10.1016/j.cogpsych.2010.04.002. verified
- [@lee2010two] Lee, S. A., & Spelke, E. S. (2010). Two systems of spatial representation underlying navigation. *Experimental Brain Research*, 206(2), 179-188. doi:10.1007/s00221-010-2349-5. verified
- [@lee2012chicks] Lee, S. A., Spelke, E. S., & Vallortigara, G. (2012). Chicks, like children, spontaneously reorient by three-dimensional environmental geometry, not by image matching. *Biology Letters*, 8(4), 492-494. doi:10.1098/rsbl.2012.0067. verified
- [@lee2017boundary] Lee, S. A. (2017). The boundary-based view of spatial cognition: A synthesis. *Current Opinion in Behavioral Sciences*, 16, 58-65. doi:10.1016/j.cobeha.2017.03.006. verified
- [@legge2014combining] Legge, E. L. G., Wystrach, A., Spetch, M. L., & Cheng, K. (2014). Combining sky and earth: Desert ants (*Melophorus bagoti*) show weighted integration of celestial and terrestrial cues. *Journal of Experimental Biology*, 217(23), 4159-4166. doi:10.1242/jeb.107862. verified (volume, issue and pages from PubMed 25324340; not in Crossref record)
- [@lejeune2006scalar] Lejeune, H., & Wearden, J. H. (2006). Scalar properties in animal timing: Conformity and violations. *Quarterly Journal of Experimental Psychology*, 59(11), 1875-1908. doi:10.1080/17470210600784649. verified
- [@lemoel2019central] Le Moël, F., Stone, T., Lihoreau, M., Wystrach, A., & Webb, B. (2019). The central complex as a potential substrate for vector based navigation. *Frontiers in Psychology*, 10, 690. doi:10.3389/fpsyg.2019.00690. verified
- [@lever2009boundary] Lever, C., Burton, S., Jeewajee, A., O'Keefe, J., & Burgess, N. (2009). Boundary vector cells in the subiculum of the hippocampal formation. *Journal of Neuroscience*, 29(31), 9771-9777. doi:10.1523/JNEUROSCI.1319-09.2009. verified
- [@lu2022transforming] Lu, J., Behbahani, A. H., Hamburg, L., Westeinde, E. A., Dawson, P. M., Lyu, C., Maimon, G., Dickinson, M. H., Druckmann, S., & Wilson, R. I. (2022). Transforming representations of movement from body- to world-centric space. *Nature*, 601(7891), 98-104. doi:10.1038/s41586-021-04191-x (online Dec 2021). verified (brief's author order "Lu, Westeinde, Hamburg" is that of the bioRxiv preprint; the Nature version lists Behbahani second)
- [@lyu2022building] Lyu, C., Abbott, L. F., & Maimon, G. (2022). Building an allocentric travelling direction signal via vector computation. *Nature*, 601(7891), 92-97. doi:10.1038/s41586-021-04067-0 (online Dec 2021). verified
- [@margules1988heading] Margules, J., & Gallistel, C. R. (1988). Heading in the rat: Determination by environmental shape. *Animal Learning & Behavior*, 16(4), 404-410. doi:10.3758/BF03209379. verified
- [@meck1983mode] Meck, W. H., & Church, R. M. (1983). A mode control model of counting and timing processes. *Journal of Experimental Psychology: Animal Behavior Processes*, 9(3), 320-334. doi:10.1037/0097-7403.9.3.320. verified
- [@menzel2005honey] Menzel, R., Greggers, U., Smith, A., Berger, S., Brandt, R., Brunke, S., Bundrock, G., Hülse, S., et al. (2005). Honey bees navigate according to a map-like spatial memory. *PNAS*, 102(8), 3040-3045. doi:10.1073/pnas.0408550102. verified (15 authors per Crossref)
- [@menzel2011common] Menzel, R., Kirbach, A., Haass, W.-D., Fischer, B., Fuchs, J., Koblofsky, M., Lehmann, K., Reiter, L., Meyer, H., Nguyen, H., Jones, S., Norton, P., & Greggers, U. (2011). A common frame of reference for learned and communicated vectors in honeybee navigation. *Current Biology*, 21(8), 645-650. doi:10.1016/j.cub.2011.02.039. verified
- [@menzel2023navigation] Menzel, R. (2023). Navigation and dance communication in honeybees: A cognitive perspective. *Journal of Comparative Physiology A*, 209(4), 515-527. doi:10.1007/s00359-023-01619-9. verified
- [@merlin2009antennal] Merlin, C., Gegear, R. J., & Reppert, S. M. (2009). Antennal circadian clocks coordinate sun compass orientation in migratory monarch butterflies. *Science*, 325(5948), 1700-1704. doi:10.1126/science.1176221. verified
- [@miller1995assessment] Miller, R. R., Barnet, R. C., & Grahame, N. J. (1995). Assessment of the Rescorla-Wagner model. *Psychological Bulletin*, 117(3), 363-386. doi:10.1037/0033-2909.117.3.363. verified
- [@miller2007learning] Miller, N. Y., & Shettleworth, S. J. (2007). Learning about environmental geometry: An associative model. *Journal of Experimental Psychology: Animal Behavior Processes*, 33(3), 191-212. doi:10.1037/0097-7403.33.3.191. verified
- [@miller2008associative] Miller, N. Y., & Shettleworth, S. J. (2008). An associative model of geometry learning: A modified choice rule. *Journal of Experimental Psychology: Animal Behavior Processes*, 34(3), 419-422. doi:10.1037/0097-7403.34.3.419. verified
- [@mittelstaedt1980homing] Mittelstaedt, M.-L., & Mittelstaedt, H. (1980). Homing by path integration in a mammal. *Naturwissenschaften*, 67(11), 566-567. doi:10.1007/BF00450672. verified
- [@morris2006effect] Morris, R. W., & Bouton, M. E. (2006). Effect of unconditioned stimulus magnitude on the emergence of conditioned responding. *Journal of Experimental Psychology: Animal Behavior Processes*, 32(4), 371-385. doi:10.1037/0097-7403.32.4.371. verified (p90; PubMed 17044740; abstract only)
- [@mouritsen2001migrating] Mouritsen, H., & Larsen, O. N. (2001). Migrating songbirds tested in computer-controlled Emlen funnels use stellar cues for a time-independent compass. *Journal of Experimental Biology*, 204(22), 3855-3865. doi:10.1242/jeb.204.22.3855. verified
- [@mouritsen2002virtual] Mouritsen, H., & Frost, B. J. (2002). Virtual migration in tethered flying monarch butterflies reveals their orientation mechanisms. *PNAS*, 99(15), 10162-10166. doi:10.1073/pnas.152137299. verified
- [@muller1988path] Müller, M., & Wehner, R. (1988). Path integration in desert ants, *Cataglyphis fortis*. *PNAS*, 85(14), 5287-5290. doi:10.1073/pnas.85.14.5287. verified
- [@muller2010path] Müller, M., & Wehner, R. (2010). Path integration provides a scaffold for landmark learning in desert ants. *Current Biology*, 20(15), 1368-1371. doi:10.1016/j.cub.2010.06.035. verified (p91; PubMed 20619653; abstract only; *Ocymyrmex*, experienced ants re-learning a changed landmark array)
- [@mussellspires2024converting] Mussells Pires, P., Zhang, L., Parache, V., Abbott, L. F., & Maimon, G. (2024). Converting an allocentric goal into an egocentric steering signal. *Nature*, 626(8000), 808-818. doi:10.1038/s41586-023-07006-3. verified
- [@nihei2026interpretation] Nihei, M., Matsumoto, N., Hojo, D., & Sawa, K. (2026). Interpretation of Weibull model for individual learning curves in Pavlovian conditioning. *Learning & Behavior*. doi:10.3758/s13420-026-00721-7 (online 20 Jul 2026, ahead of print). verified (p90; PubMed 42477274; abstract only)
- [@noorman2024maintaining] Noorman, M., Hulse, B. K., Jayaraman, V., Romani, S., & Hermundstad, A. M. (2024). Maintaining and updating accurate internal representations of continuous variables with a handful of neurons. *Nature Neuroscience*, 27(11), 2207-2217. doi:10.1038/s41593-024-01766-5. verified (pages 2207-2217 from PubMed PMID 39363052; not in the Crossref record)
- [@okeefe1978hippocampus] O'Keefe, J., & Nadel, L. (1978). *The Hippocampus as a Cognitive Map*. Clarendon Press/Oxford University Press. No DOI (OpenAlex record; BBS précis doi:10.1017/S0140525X00063949). verified (Open Library catalogue: John O'Keefe and Lynn Nadel, Oxford: Clarendon Press, 1978, 570 pp.)
- [@papachristos2006autoshaped] Papachristos, E. B., & Gallistel, C. R. (2006). Autoshaped head poking in the mouse: A quantitative analysis of the learning curve. *Journal of the Experimental Analysis of Behavior*, 85(3), 293-308. doi:10.1901/jeab.2006.71-05. verified (p90; PubMed 16776053; abstract only)
- [@patel2022vector] Patel, R. N., Kempenaers, J., & Heinze, S. (2022). Vector navigation in walking bumblebees. *Current Biology*, 32(13), 2871-2883.e4. doi:10.1016/j.cub.2022.05.010. verified
- [@patel2024parallel] Patel, R. N., Roberts, N. S., Kempenaers, J., Zadel, A., & Heinze, S. (2024). Parallel vector memories in the brain of a bee as foundation for flexible navigation. *PNAS*, 121(30), e2402509121. doi:10.1073/pnas.2402509121. verified
- [@pearce2001influence] Pearce, J. M., Ward-Robinson, J., Good, M., Fussell, C., & Aydin, A. (2001). Influence of a beacon on spatial learning based on the shape of the test environment. *Journal of Experimental Psychology: Animal Behavior Processes*, 27(4), 329-344. doi:10.1037/0097-7403.27.4.329. verified
- [@pearce2004transfer] Pearce, J. M., Good, M. A., Jones, P. M., & McGregor, A. (2004). Transfer of spatial behavior between different environments: Implications for theories of spatial learning and for the role of the hippocampus in spatial learning. *Journal of Experimental Psychology: Animal Behavior Processes*, 30(2), 135-147. doi:10.1037/0097-7403.30.2.135. verified
- [@pearce2006potentiation] Pearce, J. M., Graham, M., Good, M. A., Jones, P. M., & McGregor, A. (2006). Potentiation, overshadowing, and blocking of spatial learning based on the shape of the environment. *Journal of Experimental Psychology: Animal Behavior Processes*, 32(3), 201-214. doi:10.1037/0097-7403.32.3.201. verified
- [@pfeffer2016optic] Pfeffer, S. E., & Wittlinger, M. (2016). Optic flow odometry operates independently of stride integration in carried ants. *Science*, 353(6304), 1155-1157. doi:10.1126/science.aaf9754. verified
- [@pisokas2020head] Pisokas, I., Heinze, S., & Webb, B. (2020). The head direction circuit of two insect species. *eLife*, 9, e53985. doi:10.7554/eLife.53985. verified
- [@raby2007planning] Raby, C. R., Alexis, D. M., Dickinson, A., & Clayton, N. S. (2007). Planning for the future by western scrub-jays. *Nature*, 445(7130), 919-921. doi:10.1038/nature05575. verified
- [@rescorla1968probability] Rescorla, R. A. (1968). Probability of shock in the presence and absence of CS in fear conditioning. *Journal of Comparative and Physiological Psychology*, 66(1), 1-5. doi:10.1037/h0025984. verified
- [@rescorla1988pavlovian] Rescorla, R. A. (1988). Pavlovian conditioning: It's not what you think it is. *American Psychologist*, 43(3), 151-160. doi:10.1037/0003-066X.43.3.151. verified
- [@riley2005flight] Riley, J. R., Greggers, U., Smith, A. D., Reynolds, D. R., & Menzel, R. (2005). The flight paths of honeybees recruited by the waggle dance. *Nature*, 435(7039), 205-207. doi:10.1038/nature03526. verified
- [@roberts1981isolation] Roberts, S. (1981). Isolation of an internal clock. *Journal of Experimental Psychology: Animal Behavior Processes*, 7(3), 242-268. doi:10.1037/0097-7403.7.3.242. verified
- [@ronacher1995desert] Ronacher, B., & Wehner, R. (1995). Desert ants *Cataglyphis fortis* use self-induced optic flow to measure distances travelled. *Journal of Comparative Physiology A*, 177(1), 21-27. doi:10.1007/BF00243395. verified (pages 21-27 from publisher-deposited citing references in Crossref; not in the Crossref record itself)
- [@rozin1976evolution] Rozin, P. (1976). The evolution of intelligence and access to the cognitive unconscious. In J. M. Sprague & A. N. Epstein (Eds.), *Progress in Psychobiology and Physiological Psychology* (Vol. 6, pp. 245-280). Academic Press. No DOI (OpenAlex record W3110194620, without venue). verified (series volume 6, Academic Press, 1976, confirmed in the Open Library catalogue; volume, editors and pages 245-280 confirmed by citing references deposited in Crossref)
- [@sayre2021projectome] Sayre, M. E., Templin, R., Chavez, J., Kempenaers, J., & Heinze, S. (2021). A projectome of the bumblebee central complex. *eLife*, 10, e68911. doi:10.7554/eLife.68911. verified
- [@schmidtkoenig1960sun] Schmidt-Koenig, K. (1960). The sun azimuth compass: One factor in the orientation of homing pigeons. *Science*, 131(3403), 826-828. doi:10.1126/science.131.3403.826. verified
- [@seelig2015neural] Seelig, J. D., & Jayaraman, V. (2015). Neural dynamics for landmark orientation and angular path integration. *Nature*, 521(7551), 186-191. doi:10.1038/nature14446. verified
- [@shanks1985forward] Shanks, D. R. (1985). Forward and backward blocking in human contingency judgement. *Quarterly Journal of Experimental Psychology Section B*, 37(1b), 1-21. doi:10.1080/14640748508402082. verified
- [@sherry1987evolution] Sherry, D. F., & Schacter, D. L. (1987). The evolution of multiple memory systems. *Psychological Review*, 94(4), 439-454. doi:10.1037/0033-295X.94.4.439. verified
- [@shettleworth2010cognition] Shettleworth, S. J. (2010). *Cognition, Evolution, and Behavior* (2nd ed.). Oxford University Press. doi:10.1093/oso/9780195319842.001.0001. verified (Crossref gives print issue date 30 December 2009; Open Library catalogue gives 2010, Oxford University Press, New York, 700 pp.)
- [@shettleworth2012modularity] Shettleworth, S. J. (2012). Modularity, comparative cognition and human uniqueness. *Philosophical Transactions of the Royal Society B*, 367(1603), 2794-2802. doi:10.1098/rstb.2012.0211. verified
- [@sovrano2002modularity] Sovrano, V. A., Bisazza, A., & Vallortigara, G. (2002). Modularity and spatial reorientation in a simple mind: Encoding of geometric and nongeometric properties of a spatial environment by fish. *Cognition*, 85(2), B51-B59. doi:10.1016/S0010-0277(02)00110-5. verified
- [@sovrano2012spatial] Sovrano, V. A., Rigosi, E., & Vallortigara, G. (2012). Spatial reorientation by geometry in bumblebees. *PLoS ONE*, 7(5), e37449. doi:10.1371/journal.pone.0037449. verified
- [@spelke2012core] Spelke, E. S., & Lee, S. A. (2012). Core systems of geometry in animal minds. *Philosophical Transactions of the Royal Society B*, 367(1603), 2784-2793. doi:10.1098/rstb.2012.0210. verified
- [@srinivasan2000honeybee] Srinivasan, M. V., Zhang, S., Altwein, M., & Tautz, J. (2000). Honeybee navigation: Nature and calibration of the "odometer". *Science*, 287(5454), 851-853. doi:10.1126/science.287.5454.851. verified
- [@srinivasan2014going] Srinivasan, M. V. (2014). Going with the flow: A brief history of the study of the honeybee's navigational "odometer". *Journal of Comparative Physiology A*, 200(6), 563-573. doi:10.1007/s00359-014-0902-6. verified
- [@stone2017anatomically] Stone, T., Webb, B., Adden, A., Weddig, N. B., Honkanen, A., Templin, R., Wcislo, W., Scimeca, L., Warrant, E., & Heinze, S. (2017). An anatomically constrained model for path integration in the bee brain. *Current Biology*, 27(20), 3069-3085.e11. doi:10.1016/j.cub.2017.08.052. verified
- [@sturzl2008information] Stürzl, W., Cheung, A., Cheng, K., & Zeil, J. (2008). The information content of panoramic images I: The rotational errors and the similarity of views in rectangular experimental arenas. *Journal of Experimental Psychology: Animal Behavior Processes*, 34(1), 1-14. doi:10.1037/0097-7403.34.1.1. verified
- [@suddendorf2007evolution] Suddendorf, T., & Corballis, M. C. (2007). The evolution of foresight: What is mental time travel, and is it unique to humans? *Behavioral and Brain Sciences*, 30(3), 299-313. doi:10.1017/S0140525X07001975. verified
- [@suddendorf2008new] Suddendorf, T., & Corballis, M. C. (2008). New evidence for animal foresight? *Animal Behaviour*, 75(5), e1-e3. doi:10.1016/j.anbehav.2008.01.006. verified
- [@tolman1948cognitive] Tolman, E. C. (1948). Cognitive maps in rats and men. *Psychological Review*, 55(4), 189-208. doi:10.1037/h0061626. verified
- [@toledo2020cognitive] Toledo, S., Shohami, D., Schiffner, I., Lourie, E., Orchan, Y., Bartan, Y., & Nathan, R. (2020). Cognitive map-based navigation in wild bats revealed by a new high-throughput tracking system. *Science*, 369(6500), 188-193. doi:10.1126/science.aax6904. verified
- [@towne2008connection] Towne, W. F., & Moscrip, H. (2008). The connection between landscapes and the solar ephemeris in honeybees. *Journal of Experimental Biology*, 211(23), 3729-3736. doi:10.1242/jeb.022970. verified
- [@tsoar2011largescale] Tsoar, A., Nathan, R., Bartan, Y., Vyssotski, A., Dell'Omo, G., & Ulanovsky, N. (2011). Large-scale navigational map in a mammal. *PNAS*, 108(37), E718-E724. doi:10.1073/pnas.1107365108. verified (pages E718-E724 from PubMed 21844350; the Crossref record lacks them)
- [@turnerevans2017angular] Turner-Evans, D., Wegener, S., Rouault, H., Franconville, R., Wolff, T., Seelig, J. D., Druckmann, S., & Jayaraman, V. (2017). Angular velocity integration in a fly heading circuit. *eLife*, 6, e23496. doi:10.7554/eLife.23496. verified
- [@twyman2010five] Twyman, A. D., & Newcombe, N. S. (2010). Five reasons to doubt the existence of a geometric module. *Cognitive Science*, 34(7), 1315-1356. doi:10.1111/j.1551-6709.2009.01081.x. verified
- [@vallortigara1990geometric] Vallortigara, G., Zanforlin, M., & Pasti, G. (1990). Geometric modules in animals' spatial representations: A test with chicks (*Gallus gallus domesticus*). *Journal of Comparative Psychology*, 104(3), 248-254. doi:10.1037/0735-7036.104.3.248. verified
- [@vallortigara2009doing] Vallortigara, G., Sovrano, V. A., & Chiandetti, C. (2009). Doing Socrates experiment right: Controlled rearing studies of geometrical knowledge in animals. *Current Opinion in Neurobiology*, 19(1), 20-26. doi:10.1016/j.conb.2009.02.002. verified
- [@vickerstaff2010coordinate] Vickerstaff, R. J., & Cheung, A. (2010). Which coordinate system for modelling path integration? *Journal of Theoretical Biology*, 263(2), 242-261. doi:10.1016/j.jtbi.2009.11.021. verified (online December 2009, issue March 2010)
- [@vonfrisch1967dance] von Frisch, K. (1967). *The Dance Language and Orientation of Bees*. Belknap Press of Harvard University Press. doi:10.4159/harvard.9780674418776 (1993 e-book record). verified (Open Library catalogue: Cambridge, Mass., Belknap Press of Harvard University Press, 1967, 566 pp., translated by Leigh E. Chadwick)
- [@ward2012conditioned] Ward, R. D., Gallistel, C. R., Jensen, G., Richards, V. L., Fairhurst, S., & Balsam, P. D. (2012). Conditioned stimulus informativeness governs conditioned stimulus-unconditioned stimulus associability. *Journal of Experimental Psychology: Animal Behavior Processes*, 38(3), 217-232. doi:10.1037/a0027621. verified
- [@ward2013information] Ward, R. D., Gallistel, C. R., & Balsam, P. D. (2013). It's the information! *Behavioural Processes*, 95, 3-7. doi:10.1016/j.beproc.2013.01.005. verified
- [@wehner1990insects] Wehner, R., & Menzel, R. (1990). Do insects have cognitive maps? *Annual Review of Neuroscience*, 13, 403-414. doi:10.1146/annurev.ne.13.030190.002155. verified
- [@wehner2003desert] Wehner, R. (2003). Desert ant navigation: How miniature brains solve complex tasks. *Journal of Comparative Physiology A*, 189(8), 579-588. doi:10.1007/s00359-003-0431-1. verified
- [@wehner2004ontogeny] Wehner, R., Meier, C., & Zollikofer, C. (2004). The ontogeny of foraging behaviour in desert ants, *Cataglyphis bicolor*. *Ecological Entomology*, 29(2), 240-250. doi:10.1111/j.0307-6946.2004.00591.x. verified (p91; abstract only; the Crossref title string is corrupted)
- [@wehner2008desert] Wehner, R. (2008). The desert ant's navigational toolkit: Procedural rather than positional knowledge. *Navigation: Journal of the Institute of Navigation*, 55(2), 101-114. doi:10.1002/j.2161-4296.2008.tb00421.x. verified
- [@wehner2016steering] Wehner, R., Hoinville, T., Cruse, H., & Cheng, K. (2016). Steering intermediate courses: Desert ants combine information from various navigational routines. *Journal of Comparative Physiology A*, 202(7), 459-472. doi:10.1007/s00359-016-1094-z. verified
- [@wehner2020desert] Wehner, R. (2020). *Desert Navigator: The Journey of an Ant*. Belknap Press of Harvard University Press. doi:10.4159/9780674247918. verified (Open Library: Harvard University Press, hardcover ISBN 9780674045880 with LC call number QL568.F7 W427 2020, e-book ISBN 9780674247918, 2020; Crossref's De Gruyter deposit gives the subtitle as "The Journey of the Ant"; Belknap imprint not separately shown in the records reached)
- [@wehner2023cognitive] Wehner, R., Hoinville, T., & Cruse, H. (2023). On the "cognitive map debate" in insect navigation. *Studies in History and Philosophy of Science*, 102, 87-89. doi:10.1016/j.shpsa.2023.08.004. verified (Crossref; December 2023 issue; PubMed 37875384)
- [@westeinde2024transforming] Westeinde, E. A., Kellogg, E., Dawson, P. M., Lu, J., Hamburg, L., Midler, B., Druckmann, S., & Wilson, R. I. (2024). Transforming a head direction signal into a goal-oriented steering command. *Nature*, 626(8000), 819-826. doi:10.1038/s41586-024-07039-2. verified (online 7 Feb 2024; an author correction appeared in Nature 639(8056):E21, 2025, doi:10.1038/s41586-024-08245-8, confirmed in Crossref)
- [@wittlinger2006ant] Wittlinger, M., Wehner, R., & Wolf, H. (2006). The ant odometer: Stepping on stilts and stumps. *Science*, 312(5782), 1965-1967. doi:10.1126/science.1126912. verified
- [@wittlinger2007desert] Wittlinger, M., Wehner, R., & Wolf, H. (2007). The desert ant odometer: A stride integrator that accounts for stride length and walking speed. *Journal of Experimental Biology*, 210(2), 198-207. doi:10.1242/jeb.02657. verified
- [@wohlgemuth2001ant] Wohlgemuth, S., Ronacher, B., & Wehner, R. (2001). Ant odometry in the third dimension. *Nature*, 411(6839), 795-798. doi:10.1038/35081069. verified
- [@wystrach2009ants] Wystrach, A., & Beugnon, G. (2009). Ants learn geometry and features. *Current Biology*, 19(1), 61-66. doi:10.1016/j.cub.2008.11.054. verified
- [@wystrach2011geometry] Wystrach, A., Cheng, K., Sosa, S., & Beugnon, G. (2011). Geometry, features, and panoramic views: Ants in rectangular arenas. *Journal of Experimental Psychology: Animal Behavior Processes*, 37(4), 420-435. doi:10.1037/a0023886. verified
- [@yilmaz2022cold] Yilmaz, A., Gagnon, Y., Byrne, M., Baird, E., & Dacke, M. (2022). Cold-induced anesthesia impairs path integration memory in dung beetles. *Current Biology*, 32(2), 438-444.e3. doi:10.1016/j.cub.2021.10.067 (online Nov 2021). verified
- [@zhou2009evidence] Zhou, W., & Crystal, J. D. (2009). Evidence for remembering when events occurred in a rodent model of episodic memory. *PNAS*, 106(23), 9525-9529. doi:10.1073/pnas.0904360106. verified
- [@ziegler1997timecourses] Ziegler, P. E., & Wehner, R. (1997). Time-courses of memory decay in vector-based and landmark-based systems of navigation in desert ants, *Cataglyphis fortis*. *Journal of Comparative Physiology A*, 181(1), 13-20. doi:10.1007/s003590050088. verified (decay constants, tau = 4.5 days for direction and 2.5 days for distance, confirmed in the abstract of the Zurich Open Repository record, handle 20.500.14742/30823; full text not read)

### Seed corrections (for the verifier)

- Lyu, Abbott & Maimon and Lu et al.: online December 2021, print January 2022 (Nature 601). The Nature version of Lu et al. lists Behbahani as second author; "Lu, Westeinde, Hamburg" is the bioRxiv author order.
- Emlen 1970 concerns the development of the star compass from celestial rotation, not the time-compensated sun compass; the bird sun-compass evidence is Schmidt-Koenig (1960) and successors.
- Cheeseman et al. 2014 is co-authored by Gallistel (eight authors); the reply by Cheung et al. has thirteen authors per Crossref.
- Ward, Gallistel & Balsam 2013, *Behavioural Processes* 95:3-7, confirmed.
- Chiandetti & Vallortigara: online 2007, print *Animal Cognition* 11(1) 2008.
- Julian et al. 2015 title word is "retrieval", not "retention" (relevant if cited elsewhere).
- Seeds not found or dropped: none; all 19 seed entries were located.
