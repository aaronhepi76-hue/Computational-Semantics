---
title: "Digest of Chapter 03"
status: reviewed
date: 2026-12-07
sources: ["03"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 03: Animal symbolic calculators: navigation, timing and geometry

## Thesis

Insect path integration is the clearest behavioural case of a stored quantity with
appropriate operations, and the insect central complex the clearest case of such a
computation traced through an identified algorithm to identified cells [Marr:C/A/I]. The
vertebrate evidence repeats the computational description with a different algorithm, since
mammals integrate position in a multi-module grid code that is analog-valued but
digit-structured [Marr:A/I]; in birds, path integration is reported only at short range and
early in development, each by one laboratory, while experienced birds home by a map
calculator and first-time migrants typically run an inherited, open-loop vector [Marr:C]. The
anti-associationist argument from timing is quantitative and mostly holds: acquisition tracks
the informativeness of the CS about US timing, with unresolved exceptions [Marr:C/A]; the claim
that individual learning curves are steps is contested and partly revised by Gallistel, but, on
the chapter's reading, the informativeness argument does not depend on curve shape [Marr:A]. These systems are
"specialised calculators": distinct variables (D1) holding analog values (not D2), innate
function forms (shown for some; assumed, not tested, for the path integrators and the interval
timer, though the insect integrator is in use from a desert ant's first excursions), partial
insulation, operations reaching unencountered values only in restricted cases,
and no known cross-domain or recursive composition [Marr:C/A]. The
read/write memory the account requires remains unlocated [Marr:I].

## Key claims

1. Desert ants integrate compass direction and distance into a geocentric home vector by an
   approximation whose systematic errors identify the algorithm [@muller1988path;
   @vickerstaff2010coordinate] [Marr:C/A]. *Established* (ants, bees, flies). Naive desert ants
   use it from their first excursions, on the authors' reading of nest-directed gazes on the
   earliest learning walks, which persist without celestial cues [@grob2017role], fail without
   the horizontal magnetic field [@grob2024importance] and follow a rotated field to a fictive
   nest [@fleischmann2018geomagnetic]; after learning walks, novices run off 3.8 to 4.6 m of a
   5 m vector on their first feeder visit [@fleischmann2018early] [Marr:A]; bumblebee
   first-flight nest fixation is only argued to use it [@collett2023how]. *Early use shown in
   desert ants; innateness not tested*: every animal had prior experience, and no study
   located (search of 2026-12-07) measures first-trip accuracy with experience controlled; the
   *Ocymyrmex* study [@muller2010path] concerns experienced ants [@fleischmann2017species].
2. The ant odometer is a stride integrator that projects sloped segments onto the
   horizontal; a separate optic-flow odometer does not share information with it; the bee
   odometer gauges image motion [@wittlinger2006ant; @wohlgemuth2001ant; @pfeffer2016optic;
   @srinivasan2000honeybee] [Marr:A]. *Established.*
3. Only nest-interior cues reset the integrator; captured ants reload a stored food vector;
   ants store landmark-indexed local vectors, and bumblebees store several long-term vectors
   and recall them by place [@knaden2006ant; @collett1998local; @patel2024parallel]
   [Marr:A]. *Replicated with caveats*: ant vector memory decays over days
   [@ziegler1997timecourses] [Marr:A/I], so the bumblebee data carry most weight for a
   durable store.
4. In *Drosophila*, heading is a ring-attractor bump rotated by angular velocity
   [@seelig2015neural; @kim2017ring; @green2017neural; @turnerevans2017angular] [Marr:A/I];
   vectors are phasors added by summation and rotated into world coordinates
   [@lyu2022building; @lu2022transforming] [Marr:A/I]; a goal angle is compared with offset
   heading copies to steer [@mussellspires2024converting; @westeinde2024transforming]
   [Marr:A/I]. *Heading established; addition in companion papers sharing authors; steering
   in two laboratories.*
5. Mammals path integrate with a dedicated code per variable: head-direction rings, toroidal
   grid modules, object- and goal-vector cells [@chaudhuri2019intrinsic; @gardner2022toroidal;
   @hoydal2019objectvector; @sarel2017vectorial] [Marr:A/I]. Causal links of grid cells to
   path integration are *convergent but not unanimous* [@gil2018impaired] [Marr:I/C];
   necessity of the hippocampus proper is *contested*. Grid cells in bats were recorded
   without continuous theta [@yartsev2011grid] [Marr:A/I]; later work finds no continuous
   theta in flight either [@yartsev2013representation; @ginosar2021locally; @forli2025replay]
   and no 1 to 20 Hz rhythmicity even in high-rate hippocampal interneurons, with spikes locked
   to a non-rhythmic field potential [@eliav2018nonoscillatory] [Marr:I]. This counts against
   classical, theta-based oscillatory-interference models; the modellers reply that their models
   need no theta [@bush2014hybrid; @orchard2015oscillatorinterference; @bush2020advantages], and
   read the wing-beat-locked phase coding of 37% of flight place cells [@forli2025replay] as
   theta-like [@bush2025neural]; whether the data exclude the revised class is *contested*
   [@barry2012models; @yartsev2012reply] [Marr:I].
6. The grid code has discrete modules [@stensola2012entorhinal] [Marr:I] in a geometric
   scale progression [@wei2015principle] [Marr:I/A] and is an "error-correcting code for
   analog variables" [@sreenivasan2011grid] [Marr:A]: multi-digit, but each digit a continuous phase, so it fails
   D2 [Marr:A]. *Established structure in two dimensions; the consequences for D2 are the
   review's inference.* Whether the code stays globally periodic in three dimensions is
   *contested* [@ginosar2021locally; @grieves2021irregular; @klukas2020efficient;
   @qi2026twodimensional] [Marr:A/I] (the last a preprint, not peer reviewed).
7. Bees reared seeing only the afternoon sun dance a morning azimuth they never saw, from an
   innate ephemeris template [@dyer1994development] [Marr:C/A], stored relative to the
   landscape [@towne2008connection] [Marr:A]. *Single studies*; parametric fitting untested.
8. Bird star compasses are learned from celestial rotation [@emlen1970celestial]
   [Marr:C/A]; a second species uses learned star configurations [@mouritsen2001migrating]
   [Marr:A]. *Single study, consistent second species.*
9. Avian path integration is reported only in walking geese [@vonsaintpaul1982geese]
   [Marr:C] and young pigeons [@wiltschko1985pigeon] [Marr:C/A]. *Single laboratory each*.
   Shearwaters home from hundreds of kilometres without error accumulation, which path
   integration cannot explain [@padget2019shearwaters] [Marr:C]. Anaesthetised displacement
   of pigeons is cited only for its stated outcome; its details are unconfirmed
   [@walcott1973effect] [Marr:C].
10. Migratory direction is heritable and parametric (hybrids intermediate)
    [@helbig1991inheritance; @berthold1992rapid] [Marr:C]; the inherited vector is read-only
    and executed open loop [Marr:A]. *Established core; scope contested.*
11. Experienced reed warblers compensate for real and virtual magnetic displacement and
    extrapolate beyond experienced values [@kishkinev2015eurasian; @kishkinev2021navigation]
    [Marr:C]. *Replicated with caveats*: a multi-coordinate magnetic map survives,
    extrapolation is shown in one species, a declination solution is contested.
12. The cognitive-map dispute is over integration of stored vectors into one metric frame,
    not symbols versus associations; bees take novel shortcuts [@menzel2005honey] [Marr:C/A]
    [@menzel2011common] [Marr:A], wild bats show map-like navigation
    [@toledo2020cognitive] [Marr:C], laboratory rats do not reliably pass the shortcut test,
    a rat version of a child inference task [@grieves2013cognitive; @hazen1978development]
    [Marr:C]. *Contested*; the rat-child comparison is analogous by design, not matched.
13. Nutcrackers apply a halfway rule (goal = L1 + *k*·*d*) to new landmark separations
    [@kamil1997seedstoring; @kamil2000geometric] [Marr:C/A]. *Replicated with caveats*:
    interpolation within the trained range, by the authors' own reply [@kamil1999how], which a
    vector-averaging model proposed in a critique [@biegler1999how] also produces, as the reply
    summarises it [@kamil1999how]; the authors cite two data features against that model;
    extrapolation not shown in the sources checked.
14. Geometric reorientation is widely shared and early available [@cheng1986purely;
    @hermer1994geometric] [Marr:A]; *core replicated, strict encapsulation refuted, innateness
    contested across species*. In humans, boundary and landmark learning follow distinct rules
    [@doeller2008distinct] [Marr:A] with right posterior hippocampal and right dorsal striatal
    correlates [@doeller2008parallel] [Marr:I] (*single fMRI study*, 16 men, uncorrected a
    priori threshold).
15. Scalar timing: variability grows with the interval and decisions use ratios
    [@gibbon1977scalar; @church1982temporal] [Marr:C/A]. *Replicated with violations*
    [@lejeune2006scalar] [Marr:A]. A cell-intrinsic Purkinje interval memory
    [@johansson2014memory] [Marr:I] is *replicated within the Lund network only*; no
    independent replication or dedicated critique was located, and its contribution relative
    to network timing is unresolved [@raymond2018computational; @tenbrinke2015evolving].
16. Scrub jays [@clayton1998episodic] [Marr:C/A] and rats [@crystal2021evaluating] [Marr:A]
    keep bound what-where-when records (*replicated*); chickadee cache barcodes give
    content-independent identifiers [@chettih2024barcoding] [Marr:A/I] (*single study*).
17. Conditioning acquisition tracks the informativeness of the CS about US timing
    [@balsam2009temporal; @ward2012conditioned] [Marr:C] [@harris2026information]
    [Marr:C/A]. *Replicated with caveats.* An abrupt onset of individual responding is
    corroborated [@morris2006effect; @papachristos2006autoshaped] [Marr:A]; the claim that the
    whole individual curve is a step [@gallistel2004learning] [Marr:A] is *contested*. The
    inference that a connection strength cannot store such quantities
    [@gallistel2013neuroscience] [Marr:I] is *contested* (Chapter 08).

## Strongest evidence

- **Stilts and stumps** (*Cataglyphis*): legs lengthened or shortened at the feeder produce
  overshoot or undershoot of the nest, identifying a stride integrator [@wittlinger2006ant;
  @wittlinger2007desert] [Marr:A].
- **Central-complex vector arithmetic** (*Drosophila*): persistence of an optogenetically
  written bump, rotation by P-EN neurons, phasor addition and goal comparison through offset
  heading copies, behaviour traced to identified cell types [@kim2017ring; @lyu2022building;
  @westeinde2024transforming] [Marr:A/I].
- **Grid-cell knockout** (mice): removing retrohippocampal NMDA receptors disrupted grid firing
  and impaired path integration while sparing other spatial cells [@gil2018impaired]
  [Marr:I/C]; module tori persist across environments and sleep [@gardner2022toroidal]
  [Marr:A/I].
- **Blackcap cross-breeding** (hand-raised birds): offspring of parents from either side of a
  migratory divide take intermediate directions [@helbig1991inheritance] [Marr:C].
- **C/T law** (pigeons, rats): in 14 rat groups spanning C/T 1.5 to 300, trials to
  acquisition followed C/T [@harris2026information] [Marr:C/A], as in pigeon autoshaping
  [@gibbon1977trial] [Marr:C].
- **Geometric reorientation** (rats, chicks, mice): rotational errors despite features
  [@cheng1986purely] [Marr:A]; circular-reared chicks use geometry [@chiandetti2008innate]
  [Marr:C]; CA1 alignment by geometry predicts search trial by trial
  [@keinath2017environmental] [Marr:I].

## Challenges and responses

- **Inexact vector summation** [@muller1988path]: the error signature identifies the
  algorithm [@vickerstaff2010coordinate] [Marr:C/A]. Resolved.
- **Dance lacks absolute distance** [@esch2001honeybee]: a code need only be homomorphic to
  what it reproduces; shared routes make it work [Marr:C]. Resolved on the chapter's reading.
- **Grid periodicity lost in darkness; rescaling** [@chen2016absence;
  @barry2007experiencedependent]: attractor models expect resetting, and toroidal structure
  survives [@burak2009accurate; @yoon2013specific] [Marr:A/I]. Mouse–rat–bat difference
  unresolved.
- **Hippocampal necessity**: conflicting rat and human lesion results
  [@alyan1999hippocampectomized; @maaswinkel1999hippocampectomized; @kim2013contrasting]
  [Marr:I]. Contested.
- **Bat grid cells without theta** [@yartsev2011grid]: a published comment argues the bat data
  may be consistent with oscillatory-interference models, the missing theta reflecting slow
  movement and low firing rates [@barry2012models]; the authors reply that the comparison set
  was biased and their data had power to detect theta, and uphold their interpretation
  [@yartsev2012reply] [Marr:I] (both known from abstracts only). Later evidence: no continuous
  theta in flight [@yartsev2013representation; @ginosar2021locally; @forli2025replay]; the
  firing-rate and slower-rhythm objections [@climer2015examination; @heys2013bat] answered with
  no 1 to 20 Hz rhythmicity in 166 bat cells, including high-rate CA1 interneurons, and phase
  coding against a non-rhythmic field potential (crawling data; entorhinal precession shown only
  in examples) [@eliav2018nonoscillatory] [Marr:I]. Response: interference and related models
  need no theta [@bush2014hybrid; @hasselmo2014grid; @orchard2015oscillatorinterference;
  @horiuchi2015grid], and phase coding may occur against an irregular baseline
  [@bush2019neural], surviving it in simulation with the grid imposed [@bush2020advantages]
  [Marr:I/A]; the original group grants that non-classical versions "may be compatible"
  [@eliav2018nonoscillatory]. In flight 37% of place cells lock to an 8 Hz wing-beat
  [@forli2025replay], read by Bush and Burgess as theta-like [@bush2025neural] (place cells,
  not grid cells). Monkey and marmoset theta is intermittent,
  though most monkey grid cells were theta-modulated [@killian2012map; @courellis2019spatial]
  [Marr:I]. Against classical theta-based models; revised class contested; bears on how the
  code is generated, not its format.
- **Grid periodicity in three dimensions**: flying-bat and climbing-rat grid fields lack a
  global lattice [@ginosar2021locally; @grieves2021irregular] [Marr:A/I]; responses: 2D modules
  combined by random projection yield such fields (qualitative match) [@klukas2020efficient]
  [Marr:A], and a preprint, not peer reviewed, reports planar hexagonal periodicity and toroidal
  topology in flight [@qi2026twodimensional] [Marr:A/I]. Contested; the multi-digit reading and
  its D2 inference rest on the two-dimensional case.
- **Grids from task-trained networks** (target of refutation) [@banino2018vectorbased]: such
  units depend on post-hoc implementation choices [@schaeffer2022free] [Marr:A]; on either
  view grids need constraints beyond the task.
- **Ephemeris as a step, not interpolation** [@dyer1994development]: template plus
  landscape storage meets T1 and T2; parametric claim awaits a test [Marr:A].
- **Inherited vectors**: flock learning [@piersma2020rethinking]; juvenile compensation and an
  inherited map in cuckoos [@thorup2011juvenile; @thorup2020flying]; adult failures
  [@kishkinev2016experienced] [Marr:C]. These move the vector/map line without removing
  either.
- **Declination**: non-responses [@chernetsov2020evidence] versus compensation with
  inclination [@packmor2024migratory] [Marr:C]. Contested.
- **Bee maps**: failed replication of landmark maps [@gould1986locale; @dyer1991bees]
  [Marr:C]; terrain objection [@cheung2014still] answered by the authors [@cheeseman2014reply]; toolkit
  models reproduce shortcuts [@cruse2011need] [Marr:A]. Unresolved.
- **Halfway rule**: Biegler et al.'s critique [@biegler1999how], as summarised in the reply
  [@kamil1999how]: averaging stored vectors for the two nearest training separations yields halfway search
  without a general rule [Marr:A]. Kamil and Jones reply that the novel distances lay within the
  trained range and that two data features argue against the model [@kamil1999how] [Marr:C/A]
  (the critique's text and the two features were not read); multi-landmark bearings could
  partly mimic the rule, though a distance-ratio computation is still needed
  [@kamil2001wayfinding] [Marr:A]. Interpolation only; extrapolation not shown.
- **Geometric module**: associative cue competition (target) [@miller2007learning;
  @pearce2004transfer] answered by failures to block [@hayward2004failure;
  @pearce2001influence] and incidental boundary learning [@doeller2008distinct] [Marr:A]; view
  matching [@sturzl2008information; @wystrach2009ants] answered for vertebrates by chick relief
  and mouse alignment [@lee2012chicks; @keinath2017environmental], perhaps not for insects;
  rearing effects [@brown2007growing; @twyman2010five] read as weighting, not capacity
  [Marr:C/A]. Encapsulation refuted; innateness contested.
- **Geometric regularity**: crows [@schmidbauer2025crows] versus re-analysis (preprint)
  [@sablemeyer2025response]; networks now out-predict the symbolic model on two tasks
  [@pajot2026neural]; blind tactile data favour it [@adriano2025sensitivity] [Marr:A]. A
  graded human advantage.
- **Mental time travel** [@suddendorf2007evolution]: defended [@clayton2008response]; only
  bound records are claimed [Marr:A].
- **C/T in rats** [@lattal1999trial]: answered by the 14-group study [@harris2026information]
  [Marr:C]. Unresolved.
- **Step-like individual curves** [@gallistel2004learning]: delayed onset followed by a
  relatively gradual, decelerating rise [@harris2011acquisition; @harris2022learning]; two of
  three Weibull parameters read in error-correction terms [@nihei2026interpretation] [Marr:A];
  an associative accommodation of individual curves concedes the Rescorla-Wagner model's
  failure on them and is not a challenge [@glautier2013revisiting] [Marr:A]. Response, a
  partial revision co-authored by Gallistel: decile fits favour a steady rise over both a step
  and an error-correction curve (the authors caution that this is not a steady rise in each
  subject), change-point parsing finds a large first step, results depend on the method, and a
  decision process is kept for the onset only [@harris2026information] [Marr:A]. Abrupt onset
  supported (by criterion and change-point methods); whole-curve step contested.
- **Purkinje intrinsic timing** [@johansson2014memory]: network-timing target
  [@medina2000timing]; independent readings leave the granule-layer contribution unresolved
  [@raymond2018computational; @tenbrinke2015evolving]; an in vitro study from the same line
  reproduced the suppression but not its adaptive timing [@gornov2026classical]; Lund response
  [@jirenhed2011time; @ricci2023computational] [Marr:I]. Unresolved; replicated within the Lund
  network only.

## Debates touched

- **Discreteness and analog/digital** (Chapter 13): separating D1, D2 and D3
  [@goodman1968languages; @lewis1971analog] [Marr:A]; the grid code meets the rationale for
  discrete values without D2, so D1 should be required and D2 optional [Marr:C/A].
- **Read/write memory versus synaptic plasticity** (Chapter 08): Gallistel's unlocated store
  [@gallistel2009memory; @gallistel2021physical] [Marr:I]; barcodes support the algorithmic
  demand and leave the implementation open [Marr:A]; rate versus combinatorial codes
  [@gallistel2017coding] [Marr:A/I]; the Purkinje interval memory he cites is unreplicated
  outside one network [@johansson2014memory] [Marr:I].
- **Modularity and nativism**: adaptive specialisation with innate function forms
  [@gallistel2000replacement] [Marr:C], shown for the ephemeris template, chick geometry and
  heritable migratory direction but assumed, not tested, for the path integrators and the
  interval timer (the insect integrator is in use from a desert ant's first excursions
  [@grob2017role; @fleischmann2018early], which is not innateness) [Marr:C/A]; strict encapsulation fails under weighted cue
  integration [@wehner2016steering; @legge2014combining] [Marr:A]; an inherited map would specify a
  function rather than a value [Marr:C].
- **Human singularity** (Chapter 07): Gallistel locates it in a communicable system of
  comparable power [@gallistel2011prelinguistic] [Marr:C]; Shettleworth sees a mosaic, Spelke
  and Lee combination of core systems [@shettleworth2012modularity; @spelke2012core] [Marr:C].
- **Attractors and symbols** (Chapter 12): whether attractor dynamics implement a discrete
  algorithm.

## Verdicts on the criteria

Tests: T1 persistence, T2 appropriate operations, T3 indexed storage, T4 charter properties.
Each calculator meets T1 and T2; T3 most clearly in insect vector memory, time-place learning
and cache memory; T4 only in restricted form [Marr:A].

- **Discreteness**: all magnitude codes meet D1 and fail D2 (insect bump and phasor, timing,
  vectors); the mammalian grid code is multi-digit in two dimensions (global periodicity in 3D
  contested) but fails D2 per digit; columns and modules are D3 and settle nothing about format
  [Marr:A].
- **Operations over variables**: met for path integration (each outbound path new) in insects
  and mammals [Marr:A]; avian map calculator extrapolates in one species [Marr:C]; halfway
  rule interpolates only [Marr:C/A]; inherited vector is read-only, entering no subtraction
  [Marr:A]; the central complex has a small, fixed repertoire [Marr:A].
- **Role–filler binding**: fixed forms only: module and phase in the grid code; one vector
  code for any anchoring object [@hoydal2019objectvector]; bound what-where-when records
  [Marr:A].
- **Hierarchical recursion**: no system shown composing its variables recursively or across
  domains [Marr:C/A].
- **Systematic OOD generalisation**: innate ephemeris yields unseen azimuths (bees)
  [Marr:C/A]; magnetic extrapolation (reed warblers) [Marr:C]; no cross-domain transfer; one
  accumulator for counting and timing in rats [@meck1983mode] qualifies rather than refutes
  domain restriction [Marr:A].
- **Truth-preserving inference**: not assessed as such; laboratory rats fail a novel spatial
  inference test adapted from a child paradigm [@grieves2013cognitive; @hazen1978development]
  [Marr:C]; a blind child's novel paths were read as
  inference from Euclidean layout (single case) [@landau1981spatial] [Marr:C].
- **Addressable memory**: insect long-term vectors require a store distinct from the
  integrator (review's inference), substrate unknown [Marr:A/I]; chickadee barcodes give unique
  addresses, retrieval by address only partly shown, indirection untested [Marr:A]; a heritable
  vector fits Gallistel's DNA model, encoding unknown [Marr:I]; no grid read-out shown
  [Marr:A].

## Open questions

- Do bumblebee central-complex or mushroom-body populations hold a vector-specific,
  activity-independent trace whose disruption abolishes recall of that vector only?
- Does a long-term vector survive cold anaesthesia?
- Can bees shortcut between vectors acquired in separate sessions, views controlled?
- Do bees dance interpolated azimuths at unexperienced times?
- Does manipulating a bird's odometer produce predicted over- or undershoot?
- Do hybrid migratory directions map linearly from parental ones?
- Do juvenile cuckoos compensate for virtual magnetic displacement?
- Do nutcrackers extrapolate the halfway rule to 20 cm and 160 cm arrays, separating it from
  vector averaging?
- Does a module-specific grid phase shift move decoded position as module-wise read-out
  predicts?
- Do bat grid cells in flight lock to the wing-beat rhythm, and do their inputs show a
  speed-proportional frequency difference, as theta-independent interference models are argued
  to require?
- Do boundary-vector lesions abolish geometric reorientation but spare place recognition?
- Do cache barcodes persist across days and bias search when reactivated?
- Does the C/T law hold across two orders of magnitude of absolute duration, curve by curve?
- Do decile fits, Weibull fits and change-point parsing classify the same individual curves
  differently?
- Does an independent laboratory reproduce adaptively timed Purkinje pauses in awake animals?
- Is a naive ant's first homing run, with prior experience of walking and compass cues
  controlled, as accurate as an experienced forager's (early use is shown; no controlled test
  was located, search of 2026-12-07), and is scalar timing present at the earliest trainable
  age?
- Does any animal apply a navigation operation to a non-spatial magnitude?
