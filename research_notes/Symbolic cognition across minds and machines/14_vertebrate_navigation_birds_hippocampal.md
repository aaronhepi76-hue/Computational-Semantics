---
id: "14"
slug: vertebrate_navigation_birds_hippocampal
title: "Vertebrate navigation calculators: dead reckoning and inherited vectors in birds, and the hippocampal-entorhinal implementation of path integration"
cluster: D
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, Crossref, OpenAlex, arXiv API, WebFetch]
queries:
  - "Crossref bibliographic: every seed landmark by first author, year and title (44 seed items)"
  - "Crossref bibliographic: juvenile songbirds displacement oceanic islands; cuckoos displacement young adult; experienced songbirds no goal-ward orientation cross-continental; long-distance migrant compensates longitudinal displacement; navigation by extrapolation geomagnetic cues; magnetic inclination declination positional information"
  - "Crossref bibliographic: rethinking classic starling displacement experiments; endogenously controlled changes migratory direction garden warbler; clock-and-compass ringing recoveries; mathematical expectation model clock-and-compass"
  - "Crossref bibliographic: geometric rule learning nutcrackers pigeons jackdaws; landmark array touch-screen pigeons humans; multiple-bearings hypothesis; scatter-hoarding small-scale navigation"
  - "Crossref bibliographic: hippocampectomized rats homing path integration (both 1999 papers); path integration does not require hippocampus or entorhinal cortex; contrasting effects path integration humans rats; entorhinal parietal path integration rat; medial lateral entorhinal spatial cognition"
  - "Crossref bibliographic: absence of visual input grid cell firing mouse; head direction network grid cell signal; intrinsic attractor manifold head direction; low-dimensional continuous attractor grid cells; principle of economy grid cells; experience-dependent rescaling grids"
  - "Crossref bibliographic: entorhinal-like region food-caching birds; place cells goal-oriented vector fields; novel routes shortcuts enclosed maze; shortcut task golden hamsters; large-scale navigational map mammal; cognitive map wild bats"
  - "Crossref bibliographic: unified theory computational mechanistic origins grid cells; analog and analog; analog and digital representation"
  - "OpenAlex and PubMed E-utilities: abstracts for most landmark and challenge DOIs"
  - "PubMed: hippocampus birds place cells head direction owls chickadee pigeon (2022-2026)"
  - "Consensus: homing pigeons outward journey magnetic information route-based navigation young pigeons"
  - "Web: von Saint Paul 1982 geese path integration; Walcott Schmidt-Koenig 1973 Auk anesthesia; Mittelstaedt 1982 homing by path integration; Kamil Jones 1997 halfway landmarks; Grieves Dudchenko 2013 abstract; Wiltschko 1985 ontogeny; Balda Kamil 1992 retention"
  - "arXiv API: 1803.07770"
  - "Verifier pass p90 (2026-12-07): Crossref, OpenAlex and PubMed E-utilities for DOIs 10.1038/nature11276, 10.1038/nature11277, 10.1006/anbe.1998.1003, 10.1006/anbe.1998.1004, 10.2307/1128229; Nature article pages; UNL DigitalCommons and CORE records; Internet Archive (The Auk vol. 90 index); web search for Biegler et al. 1999, Hazen et al. 1978 and Walcott and Schmidt-Koenig 1973"
  - "Verifier pass p91 (2026-12-07), item S02: Crossref, OpenAlex and PubMed E-utilities (bat AND grid cell AND theta OR oscillat*; bats OR Rousettus AND entorhinal; oscillatory interference AND grid; 2012-2026); Europe PMC and PMC full texts; bioRxiv API; author-hosted PDFs (Ulanovsky lab, Bush lab); nature.com and NTNU/NVA for the 2012 comment and reply"
related_topics: ["03", "04", "05", "06", "08", "13", "16", "17", "18", "20"]
---

# Vertebrate navigation calculators: dead reckoning and inherited vectors in birds, and the hippocampal-entorhinal implementation of path integration

## Scope

This note fills two gaps left by note 03. Note 03 covered path integration in insects,
compasses in birds and the insect central complex as the implementation of a vector
calculator. It did not weigh the behavioural evidence that birds dead-reckon. It gave no
vertebrate implementation. The note follows the brief in seven parts:

1. Direct behavioural evidence for path integration (dead reckoning) in birds, weighed
   against the evidence that birds home without it. Comparison with non-visual path
   integration in humans.
2. Inherited clock-and-compass migratory vectors versus learned navigational maps:
   displacement experiments, heritability of migratory direction, true navigation and its
   magnetic cues, sea-turtle and seabird comparisons. What separates a vector calculator
   from a map calculator, and whether an inherited vector is a symbol in Gallistel's sense.
3. Spatial rule learning in food-caching corvids: the "halfway" rule and long-term cache
   memory, assessed against the charter's algebraic-rule criterion.
4. The mammalian hippocampal-entorhinal implementation [Marr:I]: place, head-direction,
   grid, object-vector and goal-vector cells; the path-integration reading of these codes;
   causal tests; and the rat shortcut evidence that qualifies note 03 finding 45.
5. Avian hippocampal codes, including episodic "barcodes" in a food-caching bird, and their
   bearing on Gallistel's addressable memory.
6. A re-argument of whether magnitude and grid codes meet the charter's discreteness
   criterion, keeping format [Marr:A] apart from vehicle [Marr:I]. This answers note 03's
   self-reported conceptual question.
7. Network-emergent grid codes, as targets of refutation only.

Cross-references: insect path integration and the central complex (03); number and analog
magnitudes (04); infant and child spatial cognition (05); addressable memory and its neural
substrate (08); the analog-versus-discrete dispute inside the symbolic camp (13); discrete
indexes and object files (16); symbols and role structure in animals (17); modularity (18);
counter-evidence (20). Bird compasses (sun, star, magnetic) are in 03 and are not repeated.
Associative and statistical models appear only as targets of refutation (charter §4.1).

## Key findings

### KQ1. Path integration in birds and other vertebrates: how strong is the evidence?

**Takeaway.** Direct evidence that birds dead-reckon is thin. It comes from (i) walking
goslings and geese tested by one laboratory and reported in book chapters, and (ii) young,
inexperienced homing pigeons that appear to reverse a magnetically measured outward
route. Experienced homing pigeons, shearwaters and long-distance migrants home in ways
that path integration cannot explain: by a map of positional cues read at the release
site. The brief's phrase "path integration in insects and birds" should be qualified:
path integration is shown in birds only at short range and early in development, and
there is no evidence that it supports long-distance homing in experienced birds. Humans,
including a congenitally blind child, integrate paths without vision, but with large
errors.

1. Goslings of several species and adult domestic geese, carried or led to a release
   point with full view, walked straight home whatever the shape of the outward route.
   Orientation did not differ between active and passive outward journeys. In two-leg
   outward journeys the home direction was computed during the outward trip, and the
   results also suggested a distance estimate. Complete visual shielding during the
   outward journey prevented homeward orientation, so the integration depended on visual
   input gathered en route [corrected by verifier]. The author concluded that all results
   "may be accounted for" by path integration. [Marr:C] [Evidence:behavioural]
   [@vonsaintpaul1982geese]
2. In the same volume, Mittelstaedt and Mittelstaedt presented experimental evidence for
   homing by path integration in a bird and, from a mammalian model case, developed a
   cybernetic theory of this kind of navigation. Their earlier gerbil experiments showed
   homing by integrating azimuth information from rotatory accelerometers (the vestibular
   system) over a variable proportional to progress along the path. In the 1980 report,
   gerbils compensated for brisk passive rotations but not for very slow (sub-threshold)
   ones, and not for passive sideways shifts; the authors conclude that translation is
   measured idiothetically relative to the substrate, not by linear accelerometers such
   as the otoliths [corrected by verifier]. [Marr:C/A]
   [Evidence:behavioural] [@mittelstaedt1982homing; @mittelstaedt1980homing]
3. Young pigeons carried to the release site in a distorted magnetic field, or in total
   darkness, were disoriented on release. The effect shrank with age, and experienced,
   trained pigeons were unaffected. The Wiltschkos infer a developmental switch: young
   birds compute the home direction from route information gathered on the outward
   journey (compass-referenced path integration followed by route reversal); older birds
   use "map" information read at the release site. [Marr:C/A]
   [Evidence:behavioural; Evidence:developmental]
   [@wiltschko1978evidence; @wiltschko1982role; @wiltschko1985pigeon]
4. Their review states that compass-referenced path integration "is used only by very
   young, inexperienced pigeons during an early phase in the development of the
   navigational system". Site-specific information is preferred because it lets the bird
   re-determine its course repeatedly and correct errors. [Marr:C] [Evidence:review]
   [@wiltschko1999orientierungssystem; @wiltschko2017homing]
5. Walcott and Schmidt-Koenig displaced pigeons while fully anaesthetised, to test
   whether pigeons gather navigational information en route. Their opening paragraph
   notes that earlier anaesthesia experiments had given negative results and that the
   two authors, working independently, obtained "essentially identical results". The
   researcher's further summary (about two hours of anaesthesia; orientation and homing
   as good as controls; the authors' caveat that this does not settle when navigational
   information is acquired) could not be checked against the full text [corrected by
   verifier]. If it holds, pigeons do not need information gathered while being
   transported, at least as adults. [Marr:C]
   [Evidence:behavioural] [@walcott1973effect]
6. Wallraff's synthesis of pigeon homing concludes that birds displaced far beyond
   familiar landmarks determine their position relative to home "neither by path
   integration nor by deducing it from location-specific solar, stellar, magnetic or
   infrasonic signals". They need olfactory contact with the local atmosphere and
   experience of winds at home, plus a sun or magnetic compass. [Marr:C]
   [Evidence:review] [@wallraff2005beyond; @wallraff2005avian]
7. GPS tracks of 707 natural foraging trips by Manx shearwaters show that birds starting
   for home, sometimes hundreds of kilometres out, are oriented homeward and time their
   departure to the distance home. Orientation accuracy does not decrease with trip
   length, duration or tortuosity. The authors conclude that path integration cannot
   account for these results and propose a map-like mechanism based on large-scale
   gradients. The birds also fail to encode intervening islands or peninsulas.
   [Marr:C] [Evidence:behavioural] [@padget2019shearwaters]
8. In the familiar area, GPS-tracked pigeons develop idiosyncratic routes and stay
   faithful to them. Route following is robust to clock-shift and fits pilotage by
   memorised landmarks; it is not dead reckoning. [Marr:A] [Evidence:review;
   Evidence:behavioural] [@guilford2014route; @biro2004familiar]
9. Comparative reviews divide global navigation into true navigation (map plus compass)
   and vector navigation (a compass course held for a distance or a time). Different
   mechanisms, with different scales of accuracy, are probably used at different stages
   of a migration. Superficially similar migrations in different taxa may rest on
   different representational mechanisms. [Marr:C] [Evidence:review]
   [@bingman2005mechanisms; @mouritsen2018long; @holland2014true]
10. In mammals, path integration is firmly established, notably in gerbils and hamsters.
    Errors and conflicts with landmarks show that it interacts with location-based cues.
    The reviews treat it as a vector computation held in an internal representation of
    space. [Marr:C/A] [Evidence:review] [@etienne2004path; @etienne1996path]
11. Humans: blindfolded sighted, adventitiously blind and congenitally blind adults
    responded systematically to route manipulations when returning to an origin or
    retracing a route, but performance was poor. Error and latency patterns did not
    support the hypothesis that only the origin is represented. Visual experience made
    little difference. [Marr:C/A] [Evidence:behavioural] [@loomis1993nonvisual]
12. A congenitally blind 2.5-year-old, like blindfolded sighted children and adults,
    travelled from a third object to each of two objects and could then take the
    appropriate new path between the two. The authors read this as inference from the
    Euclidean properties of the layout, distances and angles. This was a single-child
    case study. [Marr:C] [Evidence:developmental] [@landau1981spatial]
13. Wang and Spelke argue that human navigation, like that of insects and rodents, rests
    on egocentric updating (path integration), view-dependent place recognition and
    geometric reorientation, not on an enduring allocentric map. Cross-reference 05 and
    06 for the core-knowledge reading. [Marr:A] [Evidence:review] [@wang2002human]

**Inferences.**
- Shearwater homing shows that the obstacle result alone does not separate path
  integration from a gradient map. An insect home vector also ignores obstacles and points
  straight home. What separates them is error accumulation: a path integrator's error
  grows with path length and tortuosity, and the shearwaters' did not. [Marr:C]
- In birds, the clean dissociation is developmental. Route-based integration appears in
  young pigeons and is replaced by a site-based map in experienced ones. This matches the
  mammalian pattern in which path integration is a scaffold for building maps
  (Gallistel's thesis; 03), but the avian evidence for the scaffold is weaker and older
  than the insect evidence.
- Recommended wording for the brief: "path integration has been shown in some birds at
  short range (walking geese) and in early ontogeny (young pigeons). Long-distance homing
  in experienced birds relies on a map of site-specific cues, not on dead reckoning."

**Gaps.**
- I could not obtain the full texts of von Saint Paul (1982), Mittelstaedt and
  Mittelstaedt (1982), Wiltschko and Wiltschko (1978) or Walcott and Schmidt-Koenig
  (1973). The claims above rest on abstracts, publisher summaries and later reviews.
- I found no modern replication of the goose experiments with GPS or motion tracking. I
  also found no avian manipulation as decisive as the ant stilts-and-stumps test (03): no
  bird study manipulates the odometer and predicts over- or undershoot.
- The independent replication record of the young-pigeon magnetic-transport effect was
  not established in this search. Later work from other laboratories (detour transport of
  young pigeons) is consistent with it, but I did not read it in full.

### KQ2. Inherited vector programmes versus learned maps

**Takeaway.** Displacement experiments separate a vector calculator from a map
calculator. Juveniles on first migration typically keep flying the inherited compass
direction after displacement, while experienced adults correct toward their goal. Both
the direction and the amount of migratory activity are heritable. Adults' map step uses
geomagnetic and other gradient cues and can extrapolate beyond experience. There are
three honest qualifications. Perdeck's classic result does not show that the juvenile
direction is innate in the strict sense. Some juveniles (cuckoos, some passerines) do
compensate. Some experienced adults (white-throated sparrows) do not. An inherited
direction-plus-distance programme meets Gallistel's criteria for a vector symbol only in
part: it is a stored, parametric value that enters a compass operation, but juveniles do
not combine it with an estimate of their own position.

14. After displacement of starlings caught on autumn migration in the Netherlands and
    released in Switzerland, adults changed course toward their usual wintering area.
    Juveniles carried on in the direction, and possibly for the distance, expected from
    the Dutch capture site, and so arrived in new wintering areas. [Marr:C]
    [Evidence:behavioural] [@perdeck1958two; @piersma2020rethinking]
15. Adult, but not juvenile, white-crowned sparrows displaced 3,700 km from the west to
    the east coast of North America, into areas they had never visited, rapidly
    corrected toward their wintering grounds. Juveniles kept to the innate direction
    without correcting. [Marr:C] [Evidence:behavioural] [@thorup2007evidence]
16. Migratory direction is heritable. Hand-raised blackcaps from either side of the
    central European migratory divide (south-west versus south-east) kept their population
    directions in orientation cages, and cross-bred offspring took intermediate
    directions. A new, genetically based west-north-west direction, taking blackcaps to
    winter in Britain, spread within a few decades. [Marr:C] [Evidence:behavioural]
    [@helbig1991inheritance; @berthold1992rapid]
17. The distance component has been proposed to be held as a time programme.
    Circannual rhythms time migration and produce programmes for its temporal and
    spatial course, and in first-year *Sylvia* warblers the autumn time programme has
    been proposed to set migratory distance, the vector component of vector navigation.
    Gwinner notes that it is not yet clear whether the programme determines distance or
    only provides the temporal frame within which other factors set how far a bird
    flies, and cites evidence against the first option: changes in migratory activity
    induced by specific factors are not compensated later [corrected by verifier].
    Hand-raised garden warblers change their caged migratory direction partway through
    the season on an endogenous schedule, a programmed sequence of vectors. [Marr:C/A]
    [Evidence:behavioural; Evidence:review] [@gwinner1996circadian;
    @gwinner1978endogenously]
18. A clock-and-compass model (a fixed inherited direction flown for an inherited time,
    with random error per step) reproduces the spread of juvenile ring recoveries without
    any map. [Marr:C] [Evidence:computational] [@mouritsen1998modelling;
    @mouritsen2000mathematical]
19. In Manx shearwaters, small changes in magnetic inclination between fledging and
    return predict shifts in where birds recruit to breed. This fits imprinting on the
    natal inclination value as a learned goal coordinate, layered on an inherited vector
    for the first migration. [Marr:C/A] [Evidence:behavioural] [@wynn2020natal]
20. Experienced Eurasian reed warblers compensate for a real east-west displacement and
    for a purely virtual magnetic displacement. Changing magnetic declination alone, to
    the value of a site in Scotland, produced compensatory reorientation in adults but
    not juveniles. The authors propose declination as a longitude cue. [Marr:C]
    [Evidence:behavioural] [@chernetsov2008long; @kishkinev2015eurasian;
    @chernetsov2017migratory]
21. Under the same conditions, adult and juvenile European robins and adult garden
    warblers did not respond to the virtual declination displacement. The authors infer
    "significant variation in how navigational maps are organised in different songbird
    migrants". [Marr:C] [Evidence:behavioural] [@chernetsov2020evidence]
22. Reed warblers given the full set of magnetic values (inclination, declination,
    intensity) of sites beyond their natural range reoriented toward their corridor. They
    did not when declination alone was changed. The authors take this as direct evidence
    that birds extrapolate geomagnetic gradients beyond their experience. A later study
    found compensation when only inclination and declination were altered and intensity
    was left unchanged. [Marr:C] [Evidence:behavioural]
    [@kishkinev2021navigation; @packmor2024migratory]
23. Green sea turtles have a map based at least partly on geomagnetic cues.
    Sea turtles, salmon and at least some birds appear to imprint on the magnetic field of
    their natal area. [Marr:C] [Evidence:behavioural; Evidence:review]
    [@lohmann2004geomagnetic; @lohmann2022magnetic]
24. Adult lesser black-backed gulls translocated about 1,000 km west, outside their
    migratory corridor, oriented toward their population-specific corridor if intact or
    if the ophthalmic branch of the trigeminal nerve was cut. Gulls with the olfactory
    nerve cut kept a southerly heading but did not compensate. After an eastward
    displacement that turned out to lie within the corridor, the groups did not differ.
    Samples were small (3 to 8 tracked birds per group), and the authors conclude only
    that airborne olfactory information "seems to be important ... in some
    circumstances". This supports an olfactory map component in at least some species
    [corrected by verifier]. [Marr:C] [Evidence:behavioural]
    [@wikelski2015true; @wallraff2005beyond]
25. Head-direction cells recorded in the medial pallium (hippocampal formation) of
    streaked-shearwater chicks just before their first migration preferred north. The
    preference stayed stable across locations and environmental cues. The authors
    speculate that these cells may be part of a magnetic compass guiding the juveniles'
    first migration, list alternatives (a magnetic map, or spontaneous north-south body
    alignment) and call for magnetic-field manipulations to test this; the study does not
    address whether the compass is inherited [corrected by verifier]. [Marr:A/I]
    [Evidence:neurophysiological] [@takahashi2022head]
26. Reviews summarise that true navigation in birds usually requires migratory
    experience, the field is "a controversial field, with many conflicting and confusing
    results", and long-distance navigation combines several cues in three phases.
    [Marr:C] [Evidence:review] [@holland2014true; @mouritsen2018long]

**Inferences: vector calculator versus map calculator.** [Marr:C/A]
- A *vector calculator* stores a direction and a distance (or duration) and executes them
  by a compass and an odometer or clock. Its only "position" variable is the vector still
  to be run (or, in a path integrator, the vector already run). It has no representation
  of where the animal is relative to the goal except what it integrates itself. The
  diagnostic: after passive displacement it continues on its original course (juveniles in
  findings 14 and 15), and manipulating information during transport affects it (finding
  3).
- A *map calculator* computes position from local values of at least two environmental
  coordinates, compares them with stored goal values and derives a course: a function
  from (local coordinates, goal coordinates) to a vector. The diagnostics: it compensates
  for displacement to unfamiliar sites (adults in findings 14, 15 and 20); it is
  indifferent to transport conditions (findings 5 and 6); and it can extrapolate beyond
  the range of values experienced (finding 22). Extrapolation is the behavioural
  signature of an operation over variables that applies to values never encountered, the
  charter's algebraic criterion.
- Gallistel's criteria for a symbol are physical realisation, a functioning homomorphism
  with the represented domain, entry into operations, and retrievable storage (03,
  findings 1–3) [@gallistel1990organization; @gallistel2009memory]. The inherited vector
  meets several of them. Its value is stored, as heritable genetic variation
  [@helbig1991inheritance; @berthold1992rapid]. Its value is parametric: cross-bred
  offspring take intermediate directions, which is what a metric magnitude would predict
  and a categorical label would not. It enters a compass operation, it is unpacked over
  time [@gwinner1978endogenously], and it is executed with distance-dependent scatter
  [@mouritsen1998modelling]. It does *not* enter vector subtraction with a
  self-position estimate, because juveniles do not correct for displacement. It is
  therefore a read-only stored vector executed open loop, not a register in a path
  integrator. Gallistel's own model of genetically stored information is the DNA code
  (03, finding 2), so a heritable vector parameter fits his framework as a symbol whose
  write operation is evolutionary. The physical encoding is unknown [Marr:I].

**Gaps.**
- Perdeck's juvenile result does not establish innateness in the strict sense: young
  starlings may have learned a direction before capture, for example from experienced
  flock-mates [@piersma2020rethinking]. The heritability evidence in finding 16 comes from
  hand-raised birds and is cleaner.
- Which genes or circuits encode the direction value, and whether the value is held as an
  angle relative to a magnetic or celestial reference, is unknown.
- The declination results conflict (findings 20–22). Whether this reflects species
  differences, the size of the virtual displacement, or method is unresolved.

### KQ3. Spatial rule learning in food-caching corvids

**Takeaway.** Clark's nutcrackers learn to search at a point defined by the geometry of
a landmark array, halfway between two landmarks or at other fractions, and transfer to
inter-landmark distances they were not trained on. Pigeons do the same in the open field,
though they did not in touch-screen tasks. Cache memories last up to 285 days. This
partly meets the charter's algebraic-rule criterion. The birds apply a relational
operation (a fraction of the inter-landmark distance, plus a bearing) to new values of a
variable. In their 1999 reply to Biegler and colleagues, the authors place the 1997 test
distances within the range used in training, so the 1997 transfer is interpolation, not
extrapolation [@kamil1999how]. A vector-averaging model proposed in the critique could
produce such interpolated search without a general halfway rule; the authors reply that
features of their data argue against it [@biegler1999how; @kamil1999how]. Whether
nutcrackers extrapolate the halfway rule beyond the trained distances was not shown in
the sources checked: the 2000 and 2002 abstracts report transfer to new inter-landmark
distances without saying whether these lay outside the trained range
[@kamil2000geometric; @jones2002comparative] [corrected by verifier]. The
multiple-bearings account offers a less rule-like alternative for some
variants.

27. Nutcrackers learned to find a goal halfway between two landmarks whose separation
    varied across training. When tested with new separations, they searched at the new
    halfway point, so the search location was defined by a relation among landmarks, not
    by a fixed goal-to-landmark vector. Further tests indicated two processes: bearings
    to find the line joining the landmarks, and a separate computation of the place along
    that line. Biegler and colleagues published a critique [@biegler1999how]. In their
    1999 reply, Kamil and Jones state that the birds "generalized to novel interlandmark
    distances within the range of distances used during training", so this test shows
    interpolation, not extrapolation; the reply summarises the critique as a model in
    which the birds stored a vector for each training distance and averaged the vectors
    of the two closest training distances, which would give halfway search without a
    general halfway principle, and says that at least two features of the original data
    argue against that model (the two features were not read) [@kamil1999how]
    [corrected by verifier]. [Marr:C/A] [Evidence:behavioural]
    [@kamil1997seedstoring; @kamil1999how]
28. Groups trained to search at the half or quarter point along the line, or at the third
    vertex of a triangle defined by a constant bearing or a constant distance, all
    learned and transferred to new inter-landmark distances. The constant-distance group
    was slower, less accurate and transferred less. With a single landmark, half,
    quarter and constant-bearing birds searched in the right direction; distance birds
    did not. The authors conclude that directional information is weighted more heavily
    than distance, and that the birds use both absolute and relative spatial information.
    [Marr:C/A] [Evidence:behavioural] [@kamil2000geometric]
29. With the same halfway task, nutcrackers, non-caching pigeons and non-caching jackdaws
    all learned. Jackdaws were slowest; nutcrackers were most accurate. Nutcrackers and
    pigeons transferred well to novel inter-landmark distances. The species differences
    were "quantitative rather than qualitative" and tracked natural history, not
    phylogeny. [Marr:C] [Evidence:comparative] [@jones2002comparative]
30. In touch-screen tasks, humans transferred to novel and expanded landmark arrays by
    searching in the middle. Pigeons instead preserved distance and direction to a single
    landmark and did not adjust their search vertically when a two-landmark array was
    expanded. [Marr:A] [Evidence:comparative] [@spetch1996learning]
31. The multiple-bearings hypothesis proposes that nutcrackers encode a goal by a set
    of bearings, each the direction from the goal to a different landmark. It starts
    from the finding that nutcrackers judge the direction to a distant landmark more
    accurately than its distance, and a simulation shows that using more landmarks makes
    search increasingly precise. Neither the paper's abstract nor the review presents it
    as an alternative to a single global rule such as the halfway rule; that contrast
    (C8) is this note's inference [corrected by verifier]. [Marr:A] [Evidence:review]
    [@kamil2001wayfinding; @gould2010scatterhoarding]
32. Nutcrackers recovered their caches above chance after retention intervals from 11
    to 285 days [@balda1992longterm]. [corrected by verifier] A review of
    scatter-hoarders states more generally that cache sites must be remembered "for
    days, weeks and even months at a time"; it does not report the 11–285-day figures
    [@gould2010scatterhoarding] [corrected by verifier].
    [Marr:C] [Evidence:behavioural; Evidence:review]
33. In black-capped chickadees, hippocampal lesions impair cache recovery. Food-storing
    birds have a relatively larger hippocampus than non-storers. [Marr:I]
    [Evidence:lesion; Evidence:comparative] [@sherry1989hippocampus;
    @krebs1989hippocampal]

**Inferences against the algebraic-rule criterion.** [Marr:C/A]
- The halfway and quarter rules are functions of a variable, the inter-landmark vector
  *d*: goal = L1 + k·*d*, with *k* fixed by training. Transfer to untrained values of *d*
  is the signature the charter asks for. What is missing for a strict test is a value of
  *d* outside the trained range in both directions, plus new orientations. The birds
  followed small array rotations but not large ones [@kamil2000geometric], so the rule is
  bounded by an absolute (compass) frame. It is relational in distance and partly
  absolute in direction.
- The species comparison (finding 29) and the format contrast with touch-screen pigeons
  (finding 30) suggest that the open-field rule is a property of a spatial calculator
  shared at least by caching corvids and pigeons, not a domain-general algebraic
  competence. Cross-reference 17 (direct tests of symbols in animals) and 18
  (modularity).
- Long-term cache memory (finding 32) implies thousands of discrete, durable place
  records that can be retrieved selectively and marked as emptied. That is the kind of
  store Gallistel argues needs addressable read/write memory (08). KQ5 gives the first
  physiological evidence on how such records are indexed.

**Gaps.**
- I did not access the full texts of Kamil and Jones (1997, 2000) or Balda and Kamil
  (1992). For the 1997 study the authors' reply places the novel test distances within
  the trained range [@kamil1999how] [corrected by verifier]; whether any later test used
  distances outside it, and whether the halfway rule survives novel landmark identities,
  could not be confirmed.
- Whether the bird also marks recovered caches, and how, is not covered here.

### KQ4. The mammalian hippocampal-entorhinal implementation

**Takeaway.** Mammals have a dedicated population code for each variable of a
vector-navigation calculator: heading (head-direction cells, a ring attractor), position
(grid cells on a torus, place cells), self-motion (speed and conjunctive inputs), objects
and boundaries as vectors (object-vector cells), and goals as vectors (goal-direction and
goal-distance cells). The causal evidence that grid cells serve path integration is
convergent but not unanimous. Selective disruption of grid firing impairs path
integration in mice. Medial entorhinal lesions impair it in rats. Grid periodicity in
mice depends on vision. Humans with hippocampal and entorhinal lesions integrate short
paths normally. On shortcuts, the rodent record is mixed. Note 03's finding 45 should
not be read as settling Tolman's shortcut criterion for rats.

34. Eight of 76 hippocampal units in freely moving rats responded solely or maximally
    when the animal was in a particular part of the test platform facing in a particular
    direction; some also needed arousal or a specific sensory stimulus. These were the
    first place cells [corrected by verifier]. O'Keefe and Nadel then
    proposed the hippocampus as an allocentric cognitive map (03). [Marr:I]
    [Evidence:neurophysiological] [@okeefe1971hippocampus; @okeefe1978hippocampus]
35. About 26% of postsubicular neurons were head-direction cells, firing as a function of
    head azimuth independently of location and behaviour. Each had a single preferred
    direction with roughly triangular tuning, and preferred directions were spread around
    the circle. [Marr:I] [Evidence:neurophysiological] [@taube1990head]
36. Head-direction ensembles keep their correlation structure, a roughly 60° activity
    packet, during sleep, with drift during REM sleep similar to waking. Population
    activity lies on a one-dimensional ring manifold that is invariant across waking and
    REM sleep [corrected by verifier]. Both
    findings point to an internally organised ring attractor that peripheral inputs drive.
    This is the same algorithmic class as the insect compass ring (03). [Marr:A/I]
    [Evidence:neurophysiological] [@peyrache2015internally; @chaudhuri2019intrinsic;
    @seelig2015neural]
37. Grid cells in dorsocaudal medial entorhinal cortex fire at the vertices of a
    triangular lattice tiling the environment. Neighbours share spacing and orientation
    but differ in phase, and spacing increases dorsoventrally. The map is anchored to
    landmarks but persists in their absence, "suggesting that grid cells may be part of a
    generalized, path-integration-based map". [Marr:I] [Evidence:neurophysiological]
    [@hafting2005microstructure]
38. McNaughton and colleagues proposed that medial entorhinal cortex performs path
    integration through a periodic synaptic matrix, with spatial scale set by the gain of
    a speed signal, and that place fields arise by convergence of multi-scale grid
    inputs. [Marr:A/I] [Evidence:review; Evidence:theoretical] [@mcnaughton2006path]
39. Continuous attractor models of grid cells, driven only by velocity and heading, can
    integrate accurately over roughly 10–100 m and 1–10 min given plausible network sizes
    and noise. Path integration is therefore feasible but needs periodic resetting by
    external cues. [Marr:A] [Evidence:computational] [@burak2009accurate]
40. Grid-cell populations in a module lie close to a two-dimensional manifold, with
    cell-pair relations conserved across environments. Topological analysis of hundreds
    of simultaneously recorded grid cells shows that each module's activity lies on a
    torus. Positions on the torus map to positions in the environment and are preserved
    between environments and from waking to sleep, as continuous attractor models predict
    and feedforward models do not. [Marr:A/I] [Evidence:neurophysiological]
    [@yoon2013specific; @gardner2022toroidal]
41. Selectively removing NMDA receptors from the retrohippocampal region disrupted grid
    firing in mice and impaired path integration. Other spatially selective cells in
    medial entorhinal cortex and hippocampus were spared. This is the most direct causal
    link between grid cells and path integration so far. [Marr:I/C]
    [Evidence:lesion; Evidence:behavioural] [@gil2018impaired]
42. Medial entorhinal lesions in rats produced a path-integration deficit with only mild
    effects on water-maze place navigation. Lateral entorhinal lesions did not.
    Entorhinal or parietal lesions made homing on a circular platform inaccurate.
    [Marr:I] [Evidence:lesion] [@vancauter2013distinct; @parron2004evidence]
43. Inactivating or lesioning the anterior thalamic nuclei disrupted both head-direction
    and grid signals in entorhinal cortex and parasubiculum while sparing theta. The
    heading input is necessary for the grid code, as path-integration models require.
    [Marr:I] [Evidence:lesion; Evidence:neurophysiological] [@winter2015disruption]
44. Objects and goals are coded as vectors. A large fraction of medial entorhinal neurons
    in mice fire at particular distances and directions from discrete objects, whatever
    the object's identity or location ("object-vector cells"). In bats flying to a goal,
    CA1 neurons are tuned to goal direction (including occluded goals) and goal distance,
    a vectorial goal representation. In rats on a honeycomb maze, CA1 place fields were
    directionally polarised into vector fields converging on sinks spread through the
    environment; the sinks clustered near the goal, the population vector field
    converged on the goal, and both shifted when the goal was moved [corrected by
    verifier]. [Marr:A/I] [Evidence:neurophysiological]
    [@hoydal2019objectvector; @sarel2017vectorial; @ormond2022hippocampal]
45. Bush and colleagues give an algorithm for computing the vector between two locations
    encoded by grid cells when the vector exceeds the largest grid scale. It is inspired
    by the Fourier shift theorem and has several candidate network implementations.
    Their argument: the multi-scale grid code makes "vector navigation" to goals across
    unvisited terrain computable. [Marr:A] [Evidence:computational; Evidence:theoretical]
    [@bush2015using]
46. Grid cells exist in Egyptian fruit bats without continuous theta oscillations, which
    the authors argue counts strongly against oscillatory-interference models and which
    generalises the grid code beyond rodents. [Marr:I] [Evidence:neurophysiological;
    Evidence:comparative] [@yartsev2011grid] The conclusion against the models is
    contested: a published comment argued that the bat data may be consistent with them,
    and the authors replied (C10) [@barry2012models; @yartsev2012reply] [corrected by
    verifier].
47. Rats given 110 training trials on a fixed route did not choose a novel direct
    shortcut when the route was blocked, even after extra training on platforms visible
    from one another. Naive rats took the shortcut only after unrewarded pre-exposure to
    it. The study was designed as a rat analogue of a children's spatial-inference task
    that the abstract attributes to Hazen, Lockman and Pick (1978)
    [@hazen1978development], not of the blind-child study of finding 12 [corrected by
    verifier]. The authors conclude that
    rats, despite their dedicated neural representations of location and direction,
    lack the capacity for this novel spatial inference. [Marr:C] [Evidence:behavioural] [@grieves2013cognitive]
48. Against this: rats in an enclosed cross-maze, with intrinsic and extrinsic cues
    controlled, chose correct novel routes and shortcuts above chance on some tests.
    Golden hamsters that, after exploring two separate areas, also explored a path
    linking them significantly preferred a novel shortcut (one not using that path) over
    the longer familiar route, compared with controls without that extra exploration
    [corrected by verifier]. Wild Egyptian fruit bats fly
    goal-directed, straight routes with frequent shortcuts that non-map strategies do not
    explain, and bats displaced 44 km homed directly in a way that rules out
    route-following and path integration. [Marr:C] [Evidence:behavioural]
    [@roberts2007rats; @chapuis1987role; @toledo2020cognitive; @tsoar2011largescale]

**Inferences: level-by-level comparison with the insect central complex (03).**

| Marr level | Insect central complex (03) | Mammalian hippocampal-entorhinal system (this note) | Birds (this note, KQ5) |
|---|---|---|---|
| C: what is computed | Home vector by integrating heading and distance; goal vectors; steering by comparing heading with goal | Position estimate by integrating self-motion; vectors to goals and objects; novel routes in some species (bats) | Inherited migratory vector; learned gradient map; short-range path integration (geese, young pigeons) |
| A: representation | Heading as a sinusoidal bump (phasor) across fixed columns; vector addition by phasor summation; goal compared with heading by shifted copies [@seelig2015neural; @lyu2022building; @westeinde2024transforming] | Heading as a ring attractor [@chaudhuri2019intrinsic]; position as a phase on each module's torus, combined across modules [@gardner2022toroidal; @fiete2008grid]; goals and objects as vector-tuned cells [@sarel2017vectorial; @hoydal2019objectvector] | Head-direction ring-like tuning [@benyishay2021directional]; place cells [@payne2021neural]; grid-like cells in one species [@applegate2023entorhinallike]; algorithm for path integration unknown |
| I: physical realisation | Identified cell types, small numbers, anatomical columns and a connectome [@hulse2021connectome] | Large populations; grid phases intermingled anatomically [@hafting2005microstructure]; discrete modules [@stensola2012entorhinal]; causal disruption impairs path integration [@gil2018impaired] | Hippocampal formation without layered cortex; entorhinal-like region [@applegate2023entorhinallike]; no causal test of path integration |

- The computational description matches across insects and mammals. The algorithms differ
  in one structural respect. Insects hold the *home vector* itself as the integrated
  variable. Mammals integrate *position* in a multi-module periodic code, from which
  vectors must be computed [@bush2015using] or are separately represented
  [@sarel2017vectorial]. Both store the integrated quantity in a continuous attractor
  state at the implementation level. [Marr:C/A/I]
- Note 03's finding 45 presents Tolman's shortcut criterion as the standard later work
  tests. The rodent evidence (findings 47 and 48) shows the criterion is not met
  reliably in laboratory rats without prior exposure. Reviews remain sceptical that
  novel shortcuts have been conclusively shown (Bennett, in 03) [@bennett1996animals].
  The clearest positive mammalian case is wild bats, in the field. [Marr:C]

**Gaps.**
- Whether the hippocampus proper is necessary for path integration in rats is disputed
  (Challenges, C5).
- No study has shown that the grid code's multi-module position is *read out* as a vector
  during navigation. Goal-vector computation from grid codes remains a model
  [@bush2015using].

### KQ5. Avian hippocampal codes and episodic barcodes

**Takeaway.** The avian hippocampal formation contains place cells (strongly in
food-caching titmice and chickadees, direction-dependent in flying owls, weakly in
non-caching zebra finches), head-direction cells (quails, shearwater chicks), and an
entorhinal-like region with border and multi-field grid-like cells (chickadees). During
caching, chickadee hippocampal neurons fire in sparse "barcode" patterns unique to each
cache event. Each barcode reactivates when that cache is retrieved, and barcodes are
uncorrelated even for neighbouring caches with similar place codes. Barcodes are the best
current physiological candidate for an index that separates one stored episode from
another. They are reactivated by content (the place) rather than looked up by address, so
they meet only part of Gallistel's demand for addressable memory.

49. Tufted titmice, a food-caching species, showed mammal-like hippocampal activity:
    sharp-wave ripples and anatomically organised place cells. In non-caching zebra
    finches, spatial firing was less informative and fewer neurons showed it. [Marr:I]
    [Evidence:neurophysiological; Evidence:comparative] [@payne2021neural]
50. In Japanese quails roaming an open field, about 12% of hippocampal-formation neurons
    were head-direction cells. Preferred directions spanned 360°, were independent of
    position and speed, and rotated with a salient visual cue. Tuning was broader than in
    rodents, and place, grid and border cells were generally not found. [Marr:I]
    [Evidence:neurophysiological] [@benyishay2021directional]
51. In freely flying barn owls, place cells (often direction-dependent), flight-direction
    cells and perching-position cells were recorded in anterior hippocampus and posterior
    hyperpallium apicale. The codes were stable and invariant to lighting. A 2022 primer
    reviews avian spatial cognition as background; it predates the owl study and does not
    report it [corrected by verifier]. [Marr:I]
    [Evidence:neurophysiological] [@agarwal2023spatial; @bentov2022spatial]
52. Connectivity mapping in chickadees found a structure topologically similar to
    entorhinal cortex, linking the hippocampus with other pallial regions. It contains
    border cells and multi-field grid-like cells, localised to the subregion matching
    dorsomedial entorhinal cortex. [Marr:I] [Evidence:neurophysiological]
    [@applegate2023entorhinallike]
53. During caching, chickadee hippocampal neurons fired in very sparse, transient,
    barcode-like population patterns. Each barcode uniquely represented one caching
    event and was transiently reactivated when that cache was retrieved. Barcodes
    co-occurred with ordinary place-cell activity but were uncorrelated even for nearby
    caches with similar place codes. The authors compare them to hash codes that assign
    unique identifiers to events. [Marr:A/I] [Evidence:neurophysiological]
    [@chettih2024barcoding]
54. Chickadee place cells fired not only when the bird was at a location but also when
    it gazed at that location from a distance, timed to head saccades. The hippocampus
    can thus activate a location's code while the bird is somewhere else. [Marr:A/I]
    [Evidence:neurophysiological] [@payne2025remote]
55. Hippocampal lesions made in young pigeons before they settled in their permanent loft
    impaired later homeward orientation from distant unfamiliar sites. The authors read
    this as a deficit in acquiring the navigational map but note that alternative
    interpretations cannot be excluded [corrected by verifier]. In familiar terrain the
    hippocampal formation is needed to learn a landmark representation that guides homing directly (pilotage). Lesioned birds still
    learn to recall a sun-compass direction at a familiar site. [Marr:I/C]
    [Evidence:lesion] [@bingman1990avian; @gagliardo1999homing]

**Inferences: barcodes and Gallistel's addressable memory (cross-reference 08, 16).**
[Marr:A/I]
- Gallistel's demand has three parts: unique addresses for stored records, retrieval of
  a record's content given its address, and read/write operations, including indirection
  (an address stored as content) [@gallistel2009memory]. Barcodes supply the first: each
  episode gets a unique, non-overlapping identifier created at write time, independent of
  how similar the contents are. The second is only partly met. What is shown is
  reactivation of the barcode during retrieval at the cache site, so retrieval appears to
  be cued by place, that is by content, not by an address used as a key. The third is
  untested: there is no evidence that a barcode can be stored as the content of another
  record.
- Barcodes are closer to an *index* in the object-file sense (16): an arbitrary,
  content-independent token that keeps two records apart. Uncorrelated codes for nearby,
  similar caches are exactly the feature a similarity-based (associative) storage scheme
  lacks, and they answer the interference problem Gallistel raises against associative
  memory. The implementational substrate (sparse population activity, presumably held in
  synaptic weights) is not what Gallistel predicts (intracellular, molecular storage; 08),
  so the finding supports the *algorithmic* demand and leaves the implementational
  dispute open.
- Remote gaze activation (finding 54) shows hippocampal location codes standing for
  places other than the bird's current one: a representation decoupled from current
  input, which a symbol requires.

**Gaps.**
- No avian study has recorded hippocampal or entorhinal activity during a
  path-integration task. Whether avian grid-like cells integrate self-motion is
  unknown.
- Whether barcodes persist over the days to months over which caches are remembered
  (finding 32) is untested.

### KQ6. Discreteness of magnitude and position codes: format versus vehicle

**Takeaway.** Notes 03 and 04 judged the central-complex bump, phasor codes and analog
number magnitudes to be "analog magnitude codes" that fail the charter's discreteness
criterion. Re-argued with Lewis, Goodman and Maley, that verdict holds for the *values*
these codes carry. It does not hold for the *variables* (registers) that carry them, and
it does not fit the grid code. The grid code is a combinatorial code with a small,
discrete number of components (modules), each carrying a continuous phase. It is
analog-valued but digit-structured, and it provides error correction, the property for
which digital codes are usually preferred. Columns and cell types are discreteness of the
*vehicle* [Marr:I]. Modules are discrete in the vehicle too, and they count as discrete
components of the *format* only if downstream operations treat them separately, as the
residue-code analyses assume. Format [Marr:A] depends on which state differences the
downstream operations are sensitive to. The answer to note 03's question is that the
central complex's columnar layout does not make its heading code discrete in format,
because downstream steering reads it as a continuous phasor. Whether that matters for the
charter depends on separating two kinds of discreteness, which the charter does not do.

56. Lewis characterises analog representation of numbers as representation by physical
    magnitudes that are primitive or almost primitive. Digital representation is by
    differentiated multi-digit magnitudes. On his account the analog/digital line is
    drawn by how the magnitude is decomposed, not by continuity. [Marr:A]
    [Evidence:theoretical] [@lewis1971analog]
57. Goodman's notational schemes require syntactic disjointness and finite
    differentiation of characters; he likens their working to digital instruments of
    measurement but does not equate notational with digital. Schemes that are dense
    throughout, in which between any two characters there is a third, are
    non-notational, as in analog measurement [corrected by verifier]. [Marr:A]
    [Evidence:theoretical]
    [@goodman1968languages]
58. Maley argues that the analog/digital distinction is not the continuous/discrete
    distinction, so analog representation need not be continuous (13). [Marr:A]
    [Evidence:theoretical] [@maley2011analog]
59. Grid cells form a few anatomically overlapping modules, each with its own scale,
    orientation, asymmetry and theta modulation. The modules can respond independently to
    changes in environmental geometry. The authors contrast the "discrete topography of
    the grid-map" with the graded topography of maps of continuous variables in sensory
    systems. [Marr:I] [Evidence:neurophysiological] [@stensola2012entorhinal]
60. Grid scales, which have fixed relative sizes within each animal, vary parametrically
    with changes to a familiar environment's size and shape, so scale reflects both
    intrinsic path-integrative computation and learned environmental associations
    [corrected by verifier]. A theory of coding economy predicts that module
    scales should form a geometric progression with a ratio of √e for idealised neurons,
    or between 1.4 and 1.7 for realistic ones, matching the measured structure.
    [Marr:I/A] [Evidence:neurophysiological; Evidence:formal]
    [@barry2007experiencedependent; @wei2015principle]
61. Treated as a code, the multi-module grid population is "fully combinatorial in
    capacity". Its unambiguous range far exceeds any single period, with excess capacity
    usable for error correction, and its arithmetic properties ease position updating
    (08). [Marr:A] [Evidence:formal] [@fiete2008grid]
62. The grid code is a new type of population code with unprecedented robustness to
    noise. A simple network can correct it, so it is an "error-correcting code for analog
    variables". [Marr:A] [Evidence:formal; Evidence:computational]
    [@sreenivasan2011grid]
63. Each module's population state lies on a two-dimensional torus. Its state space is
    continuous at the implementation level, and its topology matches the periodic
    variable (phase) it represents. Head-direction state space is likewise a ring.
    [Marr:I] [Evidence:neurophysiological] [@gardner2022toroidal;
    @chaudhuri2019intrinsic]
64. The insect heading bump is laid out over a fixed set of columns
    [@seelig2015neural; @hulse2021connectome]. It is read and transformed as a sinusoidal
    phasor: vector addition by summing phasors [@lyu2022building], and goal comparison
    by three shifted copies of the heading vector and a congruence nonlinearity
    [@westeinde2024transforming]. [Marr:A/I] [Evidence:neurophysiological]

**Re-argument.** [Marr:A, with I-level premises stated]

(a) *Three things that can be discrete.* The charter requires that "mental representations
are tokens of discrete types whose causal role in computation depends on their form". A
code can be discrete in at least three ways:
- **D1, discreteness of variables:** a finite set of distinct registers, each with its own
  role. In these codes: heading, home vector, position module *k*, goal vector, cache
  episode *i*.
- **D2, discreteness of values:** each register takes one of finitely many
  differentiated values (Goodman's finite differentiation).
- **D3, discreteness of the vehicle:** cells, columns and modules are countable physical
  parts.

D3 is an implementational fact and settles nothing about format. A continuous quantity
can be carried by eight columns, as a Fourier basis carries a continuous function, and
the insect phasor readout does exactly this (finding 64). This answers note 03's question:
the columnar layout is D3, and the downstream operations (phasor summation, shifted-copy
comparison) are sensitive to continuous phase, so the heading *value* is analog in
format.

(b) *Magnitude codes.* The ring bump, the phasor and the approximate number magnitude (04)
fail D2: their values form a dense, ordered set read by monotonic covariation, which
makes them analog in Lewis's and Goodman's sense (findings 56–57). They meet D1
unambiguously. Heading, home vector and numerosity are distinct registers with distinct
roles, and the operations that read them (addition, comparison, rotation) are
type-specific. In Gallistel's usage a magnitude symbol is a D1-discrete token that stands
for a continuous quantity [@gallistel2009memory]. He does not hold that the stored value
is written in a dense, analog format: he argues that rate codes for quantities are
"energetically inefficient and computationally awkward" and that "a combinatorial code is
more plausible" [@gallistel2017coding] [corrected by verifier]. A real-valued variable in
a program is similar: a discrete symbol whose represented value is continuous, written in
a finite digital code.

(c) *The grid code is neither a simple analog magnitude nor a digital numeral.* Position
is represented by a small, fixed set of components (modules, finding 59), each with a
distinct scale in a near-geometric progression (finding 60), combined by a fixed rule
like a residue number system (finding 61). In Lewis's terms this is *multi-digit*: a
position is not carried by one primitive magnitude but decomposed across differentiated
components, which is the structural mark of digital representation. Each "digit",
though, is a continuous phase on a torus (finding 63), so the code fails D2 within a
component. It is best described as an analog-valued, digit-structured code. The verdicts
in 03 and 04 ("analog magnitude") are correct for the bump and for number magnitudes but
do not fit the grid code.

(d) *Error correction without discrete values.* The usual reason for wanting digital
values is that noise can be removed by restoring each value to the nearest legal state.
The grid code achieves error correction for an analog variable through redundancy across
modules (finding 62). So the *functional* rationale for discreteness, robust storage and
copying, is met without D2. That weakens the case for treating D2 as a necessary
condition of symbolhood. [Marr:C/A]

(e) *Compositional structure.* With module identity as a role and phase as a filler, the
grid code builds a complex representation (a position over a large range) from parts by
a fixed mode of combination. That is a restricted form of the charter's
role–filler independence and compositionality, restricted because the combination rule
is fixed and the code is specialised to one domain. This is an inference by the note's
author, not a claim made in the grid-cell literature. [Marr:A] [Evidence:theoretical]

(f) *Recommendation to 13.* State the discreteness criterion as D1 (required) and D2
(optional, a mark of discursive or notational formats). On that reading, the insect and
mammalian navigation codes are symbolic in the sense of the charter's variables and
operations. Their values are analog. The grid code is the closest a known neural magnitude
code comes to digital structure.

**Gaps.**
- I did not access Lewis (1971) or Goodman (1968) in full. Findings 56–57 report their
  standard definitions as given in the secondary literature and in 13.
- Whether downstream readers of the grid code are sensitive to module-wise phase (as a
  residue code requires) or only to a place-cell recombination is not settled
  experimentally.

### KQ7. Network-emergent grid codes, as targets only

**Takeaway.** The claim that grid codes "emerge" from training generic recurrent
networks on path integration depends on particular implementation choices. It does not
show that grid structure follows from the task alone.

65. *Target.* Deep networks trained on path integration in simulated environments
    developed grid-like units and used them for vector-based navigation to goals.
    Recurrent networks trained to localise from velocity inputs also developed grid-like
    responses. [Marr:A] [Evidence:computational] [@banino2018vectorbased;
    @cueva2018emergence]
66. *Refutation.* Large architectural and hyperparameter sweeps show that grid-like units
    in such models are driven by "particular, non-fundamental, and post-hoc
    implementation choices" rather than by the task or the loss function. The authors
    argue that such models need substantial built-in inductive bias, an informal "no free
    lunch" result for neuroscience. [Marr:A] [Evidence:computational]
    [@schaeffer2022free]
67. *Counter-position, for honesty.* Sorscher and colleagues maintain that hexagonal
    grids arise in networks trained to path integrate under simple, biologically
    plausible constraints, and give a theory of why. Their paper is not a reply: its 2020
    preprint and the authors' 2019 NeurIPS model are among the models Schaeffer and
    colleagues re-examine, and the published version does not cite Schaeffer and
    colleagues [corrected by verifier]. The dispute is over whether those constraints are
    "fundamental". On either view grid structure needs constraints beyond the task, which
    is the point the refutation makes. [Marr:A] [Evidence:computational;
    Evidence:theoretical] [@sorscher2023unified]

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| vonsaintpaul1982geese | Walking homing after outward journeys | Goslings of several species; adult domestic geese | Active vs passive outward routes; two-leg routes | Straight homing regardless of route; home direction (and possibly distance) computed en route; no homeward orientation after complete visual shielding en route [corrected by verifier] | Short-range, vision-dependent path-integrated home vector in a bird | C | single study (one laboratory; book chapter) |
| wiltschko1985pigeon | Transport-manipulation displacement | Homing pigeons of different ages | Transport in distorted magnetic field or darkness | Young birds disoriented; experienced birds unaffected | Route-based compass integration early in development, replaced by a site-based map | C/A | contested (consistent same-lab series; independent record unclear) |
| walcott1973effect | Anaesthesia during displacement | Homing pigeons | Full anaesthesia during transport | Negative result, as in earlier anaesthesia experiments; orientation and homing details not checked by verifier [corrected by verifier] | Experienced birds do not need outward-journey information | C | replicated (agrees with earlier negative results) |
| padget2019shearwaters | Natural-experiment GPS tracking | Manx shearwater (707 trips) | Trips with or without intervening land; trip length and tortuosity | Oriented home from hundreds of km; accuracy independent of trip length and tortuosity; obstacles not encoded | Homing is map-like, not path-integrated | C | single study |
| perdeck1958two | Mass displacement with ring recoveries | Starlings (juveniles vs adults) | Netherlands to Switzerland | Adults corrected; juveniles kept the original direction | Juvenile vector programme vs adult map | C | contested (interpretation as "innate": piersma2020rethinking) |
| thorup2007evidence | Continental displacement, radio tracking | White-crowned sparrow | 3,700 km west to east | Adults corrected rapidly; juveniles did not | Learned continent-scale map in adults; vector in juveniles | C | contested (juvenile compensation in thorup2011juvenile, thorup2020flying) |
| helbig1991inheritance | Cross-breeding, orientation cages | Blackcap (SW × SE populations) | Hybridisation | Hybrids intermediate in direction | Heritable, parametric direction value | C | replicated (berthold1992rapid; Helbig's later work) |
| chernetsov2017migratory | Virtual magnetic displacement | Eurasian reed warbler | Declination changed alone | Adults reoriented; juveniles did not | Declination as a map coordinate | C | contested (chernetsov2020evidence; kishkinev2021navigation) |
| kishkinev2021navigation | Virtual magnetic displacement beyond range | Eurasian reed warbler | Full set of extra-range magnetic values | Reoriented toward corridor; not with declination alone | Map calculator extrapolates gradients to unexperienced values | C | single study (related: packmor2024migratory) |
| lohmann2004geomagnetic | Magnetic-field displacement in arena | Green sea turtle | Fields of sites north or south of capture site | Compensatory orientation | Geomagnetic map in a non-avian vertebrate | C | replicated (Lohmann laboratory series; lohmann2022magnetic) |
| kamil1997seedstoring | Two-landmark search | Clark's nutcracker | Inter-landmark distance varied; novel distances, within the trained range (kamil1999how), in tests [corrected by verifier] | Searched at new halfway point | Relational rule over a distance variable | C/A | replicated (kamil2000geometric; jones2002comparative) |
| balda1992longterm | Cache recovery after long intervals | Clark's nutcracker | Retention 11–285 days | Above-chance recovery at all intervals | Durable store of many place records | C | single study (consistent with field data) |
| okeefe1971hippocampus | Single-unit recording | Rat | Free movement on platform | Location-specific hippocampal firing | Neural code for position | I | replicated |
| taube1990head | Single-unit recording | Rat (postsubiculum) | Free movement in a cylinder with one cue card (cue-card rotation is in the companion paper II) [corrected by verifier] | Head-direction cells | Neural register for heading | I | replicated |
| hafting2005microstructure | Single-unit recording | Rat (dMEC) | Open field; landmark removal | Grid cells; persist without landmarks | Periodic metric code for position | I | replicated (yartsev2011grid in bats) |
| stensola2012entorhinal | Large-sample grid recordings | Rat | Up to 186 cells per animal; geometry changes | Discrete modules with independent responses | Discrete components of a position code (vehicle and syntax) | I/A | replicated (gardner2022toroidal uses modules) |
| gardner2022toroidal | Topological analysis of population activity | Rat | Hundreds of grid cells; environments; sleep | Toroidal manifold preserved across states | Continuous attractor vehicle for a phase variable | A/I | single study (consistent with yoon2013specific) |
| gil2018impaired | Genetic disruption plus behaviour | Mouse | NMDA receptor deletion in retrohippocampal region | Grid firing disrupted; path integration impaired; other cells spared | Grid code causally needed for path integration | I/C | single study (convergent lesion data) |
| sarel2017vectorial | Single-unit recording in flight | Egyptian fruit bat (CA1) | Flights to visible or occluded goal | Goal-direction and goal-distance cells | Goal stored as a vector | A/I | single study (related: ormond2022hippocampal) |
| hoydal2019objectvector | Single-unit recording | Mouse (MEC) | Objects moved and changed | Cells fire at a fixed vector from any object | Vector coding with object as a variable filler | A/I | single study |
| grieves2013cognitive | Novel-shortcut test | Rat | Route blocked; novel direct path offered | No novel shortcut without pre-exposure | Rats fail Tolman's criterion in this design | C | contested (roberts2007rats positive) |
| toledo2020cognitive | High-throughput field tracking | Wild Egyptian fruit bats (172) | Natural foraging; translocation | Straight goal-directed flights with frequent shortcuts | Field evidence for map-like navigation | C | single study (with tsoar2011largescale) |
| payne2021neural | Hippocampal recording | Tufted titmouse vs zebra finch | Open-field foraging | Place cells and ripples in titmice; weaker in finches | Mammal-like position code in a bird | I | replicated in other birds (agarwal2023spatial) |
| benyishay2021directional | Hippocampal recording | Japanese quail | Open field; cue rotation | Head-direction cells | Avian heading register | I | replicated (takahashi2022head) |
| chettih2024barcoding | Hippocampal recording during caching | Black-capped chickadee | Caching and retrieval | Unique sparse barcodes per cache, reactivated at retrieval | Content-independent indexes for episodes | A/I | single study |
| sreenivasan2011grid | Formal and coding analysis | Model of rat grid code | Noise; ideal observer | Exponential robustness; error-correctable | Analog-valued but structured code with error correction | A | formal result |
| schaeffer2022free | Architecture and hyperparameter sweeps | Trained networks (targets) | Vary implementation choices | Grid emergence depends on non-fundamental choices | Refutes "grids follow from the task" | A | contested (sorscher2023unified) |

## Challenges and responses

C1. **Do birds dead-reckon at all over ecologically relevant ranges?**
*Challenge:* anaesthesia during displacement, here and in earlier experiments, gave
negative results [@walcott1973effect] [corrected by verifier]. Distant homing does
not use path integration [@wallraff2005beyond]. Shearwater accuracy does not degrade with
path length [@padget2019shearwaters]. *Response:* the symbolic camp's claim need not be
that birds use path integration for long-distance homing. Path integration is shown at
short range [@vonsaintpaul1982geese] and as a developmental bootstrap
[@wiltschko1985pigeon; @wiltschko1999orientierungssystem]. The long-distance mechanism is a
different calculator (a gradient map) that is just as computational. The challenge
qualifies the scope of avian dead reckoning. It does not count against symbolic
navigation.

C2. **Is the juvenile vector innate?** *Challenge:* Perdeck's displacement data do not
rule out learning before capture, for instance from flock-mates
[@piersma2020rethinking]. *Response:* the heritability evidence comes from hand-raised
birds tested without experience of migration [@helbig1991inheritance;
@berthold1992rapid; @gwinner1978endogenously]. An inherited vector is supported for
blackcaps and garden warblers, if not for starlings.

C3. **Do juveniles really lack a map?** *Challenge:* juvenile passerines displaced to the
Faroes [@thorup2011juvenile] and juvenile cuckoos displaced 1,800 km east
[@thorup2020flying] compensated. The cuckoo authors infer an *inherited map*. Some
experienced adults do not compensate [@kishkinev2016experienced]. *Response:* none from
the symbolic camp as such. These results move the line between vector and map
calculators but keep both. An inherited map would be a stronger nativist claim than an
inherited vector: an innately specified function from environmental coordinates to
courses.

C4. **The declination findings conflict.** Reed warblers responded to declination alone
[@chernetsov2017migratory]. Robins and garden warblers did not [@chernetsov2020evidence].
Reed warblers given extra-range values did not respond to declination alone
[@kishkinev2021navigation], but responded when inclination and declination were changed
together [@packmor2024migratory]. *Response:* the authors attribute the differences to how
maps are organised in different species. The general claim, a multi-coordinate magnetic
map in experienced migrants, survives. The specific claim of a declination-based
longitude solution should be marked contested.

C5. **Is the hippocampus needed for path integration?** *Challenge:* hippocampectomised
rats homed by path integration in darkness [@alyan1999hippocampectomized]. Patients with
hippocampal or larger entorhinal lesions pointed to and judged distance to a start point
after blindfolded paths of up to 15 m as accurately as controls
[@shrager2008neural]. *Counter-evidence:* other hippocampectomised rats were impaired
[@maaswinkel1999hippocampectomized]. In parallel studies, patients with medial temporal lobe
lesions returned to the start as accurately as controls so long as the outward path was
relatively direct and the target was found within 20 s, whereas rats with hippocampal
lesions were impaired even when the outward path was shorter than 1 m with no turns; the
authors attribute the patients' success to working memory [@kim2013contrasting]
[corrected by verifier]. Entorhinal lesions (selective to the medial subdivision
in at least one study) and grid disruption impair rodent path integration
[@vancauter2013distinct; @parron2004evidence; @gil2018impaired] [corrected by verifier]. *Status:* medial entorhinal (grid) involvement in
rodents is well supported. The necessity of the hippocampus proper is contested. In
humans, short-range path integration can survive medial temporal damage.

C6. **Are grid cells path integrators or sensory-anchored maps?** *Challenge:* in
complete darkness, mouse grid cells lose their periodicity even when head-direction
signals are largely intact, so grid cells in mice may not path integrate accurately
without vision [@chen2016absence]. Grid scale rescales with the environment
[@barry2007experiencedependent]. *Response:* the continuous-attractor view expects
integration to need periodic resetting [@burak2009accurate]. Cell-pair relations and
toroidal structure are preserved when single-cell fields are deformed or in sleep
[@yoon2013specific; @gardner2022toroidal]. The integrator (network state) and its
calibration (sensory anchoring) are separable components. Species differences (rats and
bats versus mice) are unresolved.

C7. **Rats and novel shortcuts.** *Challenge:* rats fail a novel-shortcut test modelled
on a children's spatial-inference task [@grieves2013cognitive], while a congenitally
blind child takes novel paths between objects [@landau1981spatial] [corrected by
verifier]. *Response:* positive
results exist in other designs [@roberts2007rats], in hamsters after exploration of a
path linking two areas [@chapuis1987role] [corrected by verifier], and, most clearly, in
wild bats [@toledo2020cognitive; @tsoar2011largescale]. Note 03's finding 45 should be
read as stating a criterion, not as reporting that rats meet it (cross-reference 20).

C8. **Is the halfway rule a rule?** *Challenge (this note's inference from the
multiple-bearings hypothesis; the paper's abstract does not make this argument):* encoding
bearings from several landmarks could produce halfway-like search without a global
relational rule [@kamil2001wayfinding] [corrected by verifier]. Pigeons fail comparable
touch-screen tests [@spetch1996learning]. *Response:* Kamil and Jones found a separate process placing the goal along the line in
nutcrackers [@kamil1997seedstoring], and transfer to novel distances in nutcrackers
[@kamil1997seedstoring; @kamil2000geometric] and in pigeons tested in the open field
[@jones2002comparative] [corrected by verifier]. Bearings alone do
not fix a point on the line joining two landmarks, so a distance-ratio computation is
needed.
*Published challenge (added by verifier):* Biegler and colleagues argued that the 1997
transfer does not show a general halfway rule [@biegler1999how]. As Kamil and Jones
summarise it, their model has the birds store a specific vector for each training
inter-landmark distance and, at a novel distance, average the vectors of the two closest
training distances; this uses inter-landmark distance but produces halfway search
without any general principle of halfway. The model fits because the novel test
distances lay within the trained range [@kamil1999how]. *Response:* Kamil and Jones
accept that the model agrees with their first conclusion (the birds used the relation
between the landmarks) and state that "at least two features of our original data ...
argue against this model" [@kamil1999how]; those features were not read. A test at
inter-landmark distances outside the trained range would separate the two accounts
(Open questions). [Marr:A]

C9. **Network emergence as an alternative to built-in structure.** Addressed in KQ7.
Grid emergence in trained networks depends on implementation choices
[@schaeffer2022free]; the published version of one of the targeted models defends the
constraints as biologically plausible [@sorscher2023unified] [corrected by verifier].

C10. **Do bat grid cells without theta refute oscillatory-interference models?** (added
by verifier) Oscillatory-interference models propose that "interference between somatic
and dendritic theta-band oscillations (4-10 Hz) in single neurons transforms a temporal
oscillation into a spatially periodic grid"; network models instead rest on attractor
dynamics [@yartsev2011grid]. Yartsev and colleagues found bat grid cells without
continuous theta and with almost no theta modulation, and concluded that this strongly
argues against the oscillatory class (finding 46) [@yartsev2011grid]. *Challenge:* in a
published comment, Barry, Bush, O'Keefe and Burgess argued that the bat data "may be
consistent with these models, with the apparent lack of theta rhythmicity reflecting
slow movement speeds and low firing rates", so that the conclusion "is not supported by
their data" [@barry2012models]. *Reply:* Yartsev and colleagues answered that the rat
data set used for the comparison had only 58% theta-modulated cells and was restricted
to near-immobility, when theta is absent; that even so the down-sampled rat cells were
substantially more theta-modulated than bat grid cells; that the bat data had adequate
statistical power to detect theta rhythmicity had it been present; and that the comment
addressed only "first generation" oscillatory-interference models, not the "second
generation" models they also argued against. They upheld their interpretation
[@yartsev2012reply]. *Status:* contested in print. Later evidence (2013-2026), recorded
in the addendum (Round 2, S02), finds no continuous theta in bats in flight as well as
while crawling, and oscillatory-interference modellers answered that their models do not
require theta; no source read settles which mechanism generates the grid code, so the
status stays contested (added by verifier, Round 2). The dispute is about which
implementation produces the grid code [Marr:I]. This note's inference, not a claim of
either side: because both model classes are proposed mechanisms for the same spatially
periodic firing, the dispute does not by itself bear on the algorithmic reading of the
grid code as a periodic position variable [Marr:A]. Three-dimensional recordings in flying
bats and in rats in a cubic lattice bear on that algorithmic reading separately and are
recorded in Round 2 of the addendum (added by verifier, Round 2).

## Internal debates

1. **Map calculator versus vector toolkit in vertebrates.** The pigeon "map" is a
   directionally oriented representation of gradients that extrapolates and allows free
   movement between goals [@wiltschko1999orientierungssystem]. Gallistel likewise treats
   the cognitive map as built on dead reckoning [@gallistel1990organization]. Wallraff
   accepts site-based navigation but discusses whether "map" is an adequate term for
   either the olfactory or the visual mechanism [@wallraff2005beyond] [corrected by
   verifier]. Wehner argues for explaining
   navigation by identified basic mechanisms rather than grand theories
   [@wehner1998navigation]. Guilford and Biro read familiar-area homing as landmark
   pilotage along learned routes [@guilford2014route]. This mirrors the insect
   map-versus-toolkit debate (03).
2. **Inherited vector versus inherited map versus learned map.** The clock-and-compass
   view [@mouritsen1998modelling; @wynn2020natal; @wiltschko2017homing] faces juvenile
   compensation [@thorup2011juvenile; @thorup2020flying] and doubts that Perdeck's
   results show innateness [@piersma2020rethinking]. At stake for nativism (13): an
   inherited vector specifies one value; an inherited map would specify a function.
3. **What the hippocampus computes.** On one view the hippocampal-entorhinal system is the
   path integrator and its output is a metric map [@mcnaughton2006path;
   @okeefe1978hippocampus]. On another, path integration can run outside the hippocampus,
   which serves memory for spatial layouts [@shrager2008neural; @kim2013contrasting;
   @alyan1999hippocampectomized]. Kim and colleagues support this only for humans on
   short, direct paths within working-memory span; their hippocampal rats were impaired
   [corrected by verifier]. The vector-coding view treats object-, boundary- and
   goal-vectors as the dominant format [@hoydal2019objectvector; @sarel2017vectorial;
   @ormond2022hippocampal].
4. **Magnitude symbols and discreteness.** Gallistel counts magnitudes as symbols when
   they enter operations [@gallistel2009memory], and argues that quantities written to
   memory are more plausibly carried by a combinatorial code than by a rate code
   [@gallistel2017coding] [corrected by verifier]. Others reserve "symbol" for discursive,
   digital formats (13). KQ6 proposes the D1/D2 split and places the grid code between
   the two.
5. **Addressable memory: algorithm versus substrate.** Barcodes support content-independent
   indexing at the algorithmic level [@chettih2024barcoding]. Gallistel argues the
   substrate must be intracellular [@gallistel2009memory]. Barcodes are population
   activity patterns and say nothing directly about where the record is stored (08).

## Open questions

- Can a bird's odometer be manipulated so that a path-integration account predicts a
  specific over- or undershoot? For example, walking geese or chicks on treadmill-coupled
  floors, or flying birds in manipulated optic flow, tested for the predicted homing error.
- Does a heritable migratory direction behave as a magnitude in hybrids across the full
  range of parental differences? A linear (intermediate) mapping from parental angles to
  hybrid angles, with variance consistent with additive inheritance, would support a
  metric genetic parameter over a categorical switch.
- Do juveniles of species reported to compensate (cuckoos) compensate after a virtual
  magnetic displacement in orientation cages? Compensation would show an inherited map
  function, not merely use of social or landscape cues.
- In nutcrackers trained on the halfway rule over a bounded range of inter-landmark
  distances (for example 40 to 80 cm), is search placed at the midpoint for arrays well
  outside that range (for example 20 cm and 160 cm)? Accurate
  extrapolation in both directions would meet the algebraic criterion strictly.
- Do chickadee cache barcodes persist across days, and does reactivating a barcode
  optogenetically or by stimulation bias the bird toward the matching cache site?
  Persistence plus sufficiency would make barcodes a functional address.
- Do avian grid-like cells in the entorhinal-like region keep their phase relations in
  darkness and during passive transport? This tests whether they integrate self-motion.
- Is grid-code position read out module by module? Perturbing a single module's phase,
  for example by module-specific optogenetic shifts, should shift decoded position by an
  amount predicted by the residue structure if downstream readers decode it as a residue
  code.
- In mice, does restoring a minimal visual anchor restore grid periodicity and path
  integration together? Co-recovery would support the reading of grid cells as a
  calibrated integrator.

## Addendum: honesty and verification pass (2026-12-07)

Items R03, R04, R05, R33 and R35 of `workflows/residuals_triage_2026-12-07.json`. New
works are recorded in
`bibliography/verification/14_vertebrate_navigation_birds_hippocampal_p90.json`
(barry2012models, yartsev2012reply, biegler1999how, kamil1999how, hazen1978development).
Changed records are edited in place: walcott1973effect in
`14_vertebrate_navigation_birds_hippocampal_p4.json`, yartsev2011grid in `..._p5.json`,
kamil1997seedstoring and grieves2013cognitive in `..._p2.json`. Searches used Crossref,
OpenAlex, PubMed E-utilities, the Nature article pages, the UNL DigitalCommons and CORE
records, the Internet Archive and web search, all on 2026-12-07. Findings 27, 46 and 47,
the KQ3 takeaway and gaps, challenge C8, one landmark-table row and the Sources list were
corrected in place, and challenge C10 was added, to match this addendum.

- **R03 (source): the published exchange on bat grid cells and theta.** Yartsev and
  colleagues presented grid cells in crawling Egyptian fruit bats, without continuous
  theta oscillations and with almost no theta modulation of spiking, as strong evidence
  against oscillatory-interference models of grid cells [@yartsev2011grid]. Those models
  propose that interference between somatic and dendritic theta-band oscillations
  (4-10 Hz) in single neurons transforms a temporal oscillation into a spatially periodic
  grid; the rival class is network models based on attractor dynamics [@yartsev2011grid]
  (this abstract, not the comment, is the verified source for a gloss of the mechanism).
  [Marr:I] [Evidence:neurophysiological; Evidence:comparative]
  - *Challenge.* Barry, Bush, O'Keefe and Burgess argued in a Brief Communications Arising
    that the bat data "may be consistent with these models, with the apparent lack of
    theta rhythmicity reflecting slow movement speeds and low firing rates", so that the
    conclusion "is not supported by their data" [@barry2012models]. Only the comment's
    abstract was read; it does not mention low-frequency theta-band rhythmicity, so that
    paraphrase is not used. [Marr:I] [Evidence:computational; Evidence:neurophysiological]
  - *Reply.* Yartsev, Witter and Ulanovsky replied that the comment's rat comparison set
    had only 58% theta-modulated grid cells and was restricted to near-immobility, when
    theta is absent; that even so, down-sampled rat cells were "substantially more
    theta-modulated than real grid cells from bats"; that the bat data "have adequate
    statistical power to detect theta rhythmicity—if it was present"; and that the comment
    addressed only "first generation" models and ignored their disproof of "second
    generation" ones. They "uphold our original results and interpretation"
    [@yartsev2012reply]. [Marr:I] [Evidence:neurophysiological]
  - *Outcome.* The bat result is contested in print, not settled. Finding 46 and C10 now
    say so. The symbolic camp has no stake of its own here: both model classes are
    implementational proposals for the same periodic code (C10). Cross-reference note 08
    (implementation of combinatorial grid codes), whose addendum points here. Later
    rodent and bat evidence on theta and grid firing was not searched in this pass.

- **R04 (source): the critique of the halfway-rule transfer and the authors' reply.** The
  1997 halfway-rule transfer [@kamil1997seedstoring] drew a published critique
  [@biegler1999how]. As Kamil and Jones summarise it, Biegler and colleagues proposed that
  the nutcrackers stored a specific vector for each training inter-landmark distance and,
  at a novel distance, averaged the vectors of the two closest training distances, which
  "would produce search at the halfway point" and "account for the data we reported
  without appeal to any general principle of halfway" [@kamil1999how]. Biegler and
  colleagues' own text could not be read (no abstract; full text not accessible), so
  their argument is reported only through this summary. [Marr:A] [Evidence:theoretical]
  - *Response.* In their reply, Kamil and Jones state that the birds "generalized to novel
    interlandmark distances within the range of distances used during training", with
    digging concentrated within ±1-2 cm of the central location for both training and
    test distances; they accept the model's agreement with their first conclusion (the
    birds used the relation between the landmarks) and state that "at least two features
    of our original data ... argue against this model" [@kamil1999how]. The two features
    were not read (the PDF returned HTTP 403). [Marr:C/A] [Evidence:behavioural]
  - *Consequence.* The 1997 transfer is interpolation within the trained range, which a
    vector-averaging model can also produce; it is not evidence of extrapolation. Finding
    27 and C8 now cite the critique and the reply. Cross-reference note 04 (relations and
    rules in animals), whose addendum points here.

- **R05 (notes fix): KQ3 takeaway.** The takeaway said that the literature does not settle
  whether the test distances fell outside the trained range. It now says that the
  authors' 1999 reply places the 1997 test distances within the trained range, so the
  1997 transfer is interpolation [@kamil1999how], and that whether nutcrackers extrapolate
  the halfway rule beyond the trained distances was not shown in the sources checked (the
  abstracts of [@kamil2000geometric] and [@jones2002comparative] report transfer to new
  distances without saying whether they lay outside the trained range). The KQ3 gaps
  paragraph was aligned. [Marr:C/A]

- **R33 (source): the child study behind the rat shortcut test.** Grieves and Dudchenko
  built their rat test to replicate, "on a conceptually analogous task", the finding that
  "children are able to make a spatial inference about adjacent locations that have only
  been experienced indirectly" [@grieves2013cognitive; @hazen1978development]. In that
  study, 3- to 6-year-olds learned a route through a large-scale environment and were
  tested on route reversal, landmark-sequence reversal, inference about parts of the
  environment not directly travelled between, and model construction; route-reversal
  knowledge developed before landmark-reversal knowledge and "inference ability develops
  last", and younger children's representations were "routelike and poorly integrated"
  compared with older children's [@hazen1978development]. [Marr:C/A] [Evidence:developmental]
  The linking inference (C to A) is the authors': performance on the inference test is
  read as evidence of how integrated the stored spatial representation is. The rat and
  child tasks are analogous by design, not identical, and the child abstract does not
  give the ages at which children passed the inference test. The comparison therefore
  supports only "rats failed a rat version of a child task whose inference component
  was the last of the tested abilities to develop between 3 and 6 years", not a
  matched-age or matched-procedure contrast. Finding 47 now cites the child study.

- **R35 (check): Walcott and Schmidt-Koenig (1973).** Outcome: partly confirmed; the
  substantive details remain unconfirmed. The full text could not be read: the USF
  Digital Commons PDF returned HTTP 403 to two different fetch methods, the old SORA
  address redirects to that archive, there is no Crossref or JSTOR record, and the
  Internet Archive holds only the volume index. Confirmed: pages 281-286 in *The Auk*
  90(2), from the printed volume 90 index [@walcott1973effect]. Still unconfirmed: the
  anaesthesia duration, the control groups, the orientation and homing results and the
  authors' caveat. Finding 5, C1 and the landmark-table row therefore stay limited to the
  opening paragraph: the authors displaced pigeons under full anaesthesia to test whether
  they gather navigational information en route, note that earlier anaesthesia
  experiments gave negative results, and report that they independently obtained
  "essentially identical results" [@walcott1973effect]. [Marr:C] [Evidence:behavioural]
  Claim fidelity stays partially.

### Round 2

Item S02 of `workflows/residuals2_triage_2026-12-07.json`. New works are recorded in
`bibliography/verification/14_vertebrate_navigation_birds_hippocampal_p91.json`
(eliav2018nonoscillatory, bush2019neural, bush2020advantages, bush2014hybrid,
orchard2015oscillatorinterference, heys2013bat, climer2015examination,
yartsev2013representation, ginosar2021locally, forli2025replay, bush2025neural,
killian2012map, courellis2019spatial, klukas2020efficient, grieves2021irregular,
qi2026twodimensional, hasselmo2014grid, horiuchi2015grid). The p90 records of
barry2012models and yartsev2012reply gained a note on this round; their fields and fidelity
are unchanged. Searches on 2026-12-07 used Crossref (DOI and bibliographic queries),
OpenAlex, PubMed E-utilities (bat, grid cell and theta or oscillation; bats or *Rousettus*
and entorhinal; oscillatory interference and grid; all limited to 2012-2026), Europe PMC
and PMC full texts, the bioRxiv API, and PDFs hosted by the authors' laboratories (the
Ulanovsky lab for the 2013 flight study, the 2018 phase-coding study and the 2021 3D grid
study; the Bush lab for the 2025 Dispatch). Challenge C10 and the Sources list were updated
in place to match this entry.

- **S02 (source): later evidence on theta and grid firing in bats and other non-rodents,
  and the response of the oscillatory-interference modellers.**
  - *The 2012 comment and reply, again.* Neither full text is open: the nature.com PDF
    address returns the abstract page, OpenAlex lists both as closed, and the NTNU
    repository record of the reply has no file. The exchange is still known only from its
    two abstracts [@barry2012models; @yartsev2012reply].
  - *Cellular properties (2013).* Whole-cell recordings found no theta-frequency membrane
    resonance in bat entorhinal neurons, which the authors read as "suggesting grid-cell
    coding via different mechanisms in bats and rats or lack of theta rhythmic
    contributions to grid-cell firing in either species" [@heys2013bat]. Eliav and
    colleagues describe this study and a 2016 follow-up (not read here) as finding
    low-frequency resonance (1.6-3.0 Hz), and treat it, with the 2012 comment, as one of two
    arguments against the reported absence of theta: the bat rhythm might simply be slower
    [@eliav2018nonoscillatory]. [Marr:I] [Evidence:neurophysiological; Evidence:comparative]
  - *The slow-movement objection, tested in flight.* The comment attributed the missing
    rhythmicity to slow movement and low firing rates [@barry2012models]. In flying bats,
    only 2 of 55 hippocampal 3D place cells (3.6%) were significantly theta-modulated, no
    more than chance at the population level, although flight sped movement up almost two
    orders of magnitude and raised firing rates; the authors judged the near absence of
    theta modulation "incongruent with dual-oscillatory models of spatial coding"
    [@yartsev2013representation]. In the medial entorhinal cortex of flying bats, all 125
    recorded cells, all grid cells included, had a theta index below the threshold for
    theta modulation [@ginosar2021locally]. In hippocampal field potentials recorded in
    flight, only 228 of 2,472 flights (9%) showed detectable theta, and theta bouts occurred
    mainly at rest; the authors, who cite the comment for the possibility that theta
    appears in flight, conclude that "even during flight, continuous theta oscillations are
    absent in the bat hippocampus" [@forli2025replay]. [Marr:I]
    [Evidence:neurophysiological; Evidence:comparative]
  - *A wing-beat rhythm in flight (2025).* In the same flight recordings, 326 of 875
    hippocampal place cells (37%) were phase-locked to the wing-beat cycle (about 8 Hz),
    147 of these (45%) showed phase precession relative to it, and decoded position swept
    ahead of the bat in each cycle; the sweeps "occurred in the absence of theta
    oscillations, and were instead phase locked to ... the bat's wing-beat cycle"
    [@forli2025replay]. Bush and Burgess, two of the comment's authors, read these results
    as "theta sweeps and phase coding that closely resemble rodent data during their most
    natural form of movement — free flying", and call the absence of field-potential theta
    in flight "puzzling ... given the relatively high proportion of cells with theta
    modulated firing rates" [@bush2025neural]. They also note the contrast with the earlier
    flight recordings, which found almost no spike-train theta rhythmicity (the Dispatch
    says "<3%"; the primary source gives 3.6%, 2 of 55) [@bush2025neural;
    @yartsev2013representation]. These are hippocampal place cells, not grid cells; neither
    source discusses oscillatory-interference models of grid cells; and the sources read do
    not explain why the 2013 and 2025 flight recordings differ. [Marr:I]
    [Evidence:neurophysiological]
  - *The low-firing-rate objection (2015, 2018).* Climer and colleagues showed that
    autocorrelogram measures of rhythmicity are "substantially biased" by peak firing rate
    and time spent in the firing field, and suggested that the bat grid-cell recordings
    "may have lacked enough data to examine theta rhythmicity robustly"; their more
    sensitive maximum-likelihood method "was also unable to detect rhythmicity in bat grid
    cells" [@climer2015examination]. Eliav and colleagues answered with high-firing-rate
    CA1 interneurons (44 cells, recorded in flight and crawling) as well as place cells and
    25 medial entorhinal grid cells recorded while crawling: none of 166 bat cells was
    significantly rhythmic in the 1-20 Hz range by both of two methods, against 273 of 409
    rat medial entorhinal cells (67%) [@eliav2018nonoscillatory]. The high-rate test comes
    from CA1 interneurons, not entorhinal cells, and the grid-cell sample is crawling data.
    [Marr:I] [Evidence:neurophysiological; Evidence:comparative]
  - *Phase coding without oscillation (2018).* Bat neurons locked to non-rhythmic
    field-potential fluctuations: 44% of CA1 principal cells (19 of 43), 20% of medial
    entorhinal grid cells (5 of 25) and 29% of medial entorhinal non-spatial principal
    cells (13 of 45). In CA1, 23% of place cells (7 of 30) showed phase precession and 38%
    (16 of 42) phase coding of position; in medial entorhinal cortex phase precession was
    shown only in examples, because the low field-potential amplitude "precluded systematic
    analysis". The phase analyses used crawling data, because the field potential in flight
    was contaminated by wing-beat artefacts, and the fractions are lower than in rodent CA1
    [@eliav2018nonoscillatory]. The authors conclude that the absence of rhythmicity
    "strongly argues against classical 'oscillatory interference models' of grid cells ...,
    although some non-classical versions of the model may be compatible with our results";
    they favour an asymmetric-depolarization account of phase precession, because a
    non-rhythmic interference model "requires some non-trivial assumptions—such as a
    mechanism to maintain two highly variable signals at a frequency difference precisely
    proportional to the movement speed" [@eliav2018nonoscillatory]. [Marr:I/A]
    [Evidence:neurophysiological] Linking inference (the authors'): spike phase relative to
    the field potential carries position, so it is read as a code for position (A) carried
    by a non-rhythmic vehicle (I).
  - *Response of the oscillatory-interference modellers.* (i) In a hybrid
    oscillatory-interference and continuous-attractor model, grid patterns of the same scale
    arise with a 1.5 Hz baseline frequency, a value "that might occur in the hippocampal
    formation of bats, where theta appears to be absent" [@bush2014hybrid]. This paper, not
    [@bush2015using] (a model of vector navigation, finding 45), is the hybrid model the
    triage item had in mind. (ii) A rebound-spiking model generates grid-like patterns "with
    a range of different resonance frequencies, indicating how grid cells could be
    generated with low frequencies present in bats" [@hasselmo2014grid]. (iii) "OI models
    do not require theta oscillations": Orchard explains why the absence of theta "does not
    contradict OI models" and how the two model families could be distinguished
    experimentally [@orchard2015oscillatorinterference]; a nonoscillatory model of 3D grid
    cells "shares many of the features of existing oscillatory-interference models"
    [@horiuchi2015grid]. (iv) Commenting on the 2018 bat result, Bush and Burgess wrote that
    phase coding "may occur even when the baseline frequency is highly irregular, as seen in
    bats and humans" (abstract read) [@bush2019neural]. Their 2020 simulations show that
    phase precession of grid cells, and its computational advantages, survive against a
    human hippocampal field potential without regular rhythmicity; they propose that "the
    most parsimonious explanation" for the required frequency difference is that the
    baseline "reflects the average frequency of velocity controlled oscillatory inputs"
    [@bush2020advantages]. Two limits: the 2020 grid pattern is imposed phenomenologically,
    so the simulations show phase coding, not generation of the grid, without rhythmicity;
    and the paper describes the 2018 data as a phase code in grid cells of "the flying bat",
    whereas those grid cells were recorded while crawling and their phase precession was
    shown only in examples [@bush2020advantages; @eliav2018nonoscillatory]. *Position of the
    2011 authors' group:* the 2018 paper accepts that a non-classical, non-rhythmic
    interference model "may be compatible" with the data but judges its assumptions
    non-trivial (above) [@eliav2018nonoscillatory]. [Marr:I/A]
    [Evidence:computational; Evidence:theoretical]
  - *Other non-rodents.* In head-fixed monkeys exploring images, 13 of 23 entorhinal grid
    cells (57%) were theta-modulated and phase-locked to the trough of field-potential
    theta, which came in intermittent bouts; the authors report grid cells "in the absence
    of continuous theta-band oscillations in the LFP" and conclude that oscillation-based
    models "will need to be adapted to account for both intermittent theta and exploration
    through saccadic movements", an optimal model probably including both interference and
    attractor elements [@killian2012map]. In freely moving marmosets, hippocampal theta
    "occurred in short bouts (approximately .4 s)—rather than continuously—and was neither
    significantly modulated by locomotion nor consistently coupled to place-cell activity"
    (place cells; no grid cells were recorded) [@courellis2019spatial]. [Marr:I]
    [Evidence:neurophysiological; Evidence:comparative]
  - *Three-dimensional grid coding (bears on the algorithmic reading, not on theta).* In
    flying bats, 3D grid cells had a characteristic distance between neighbouring fields
    (local order) "but lacked any global lattice arrangement"; the authors "suggest that
    global spatial periodicity is not central to the function of grid cells", find it "less
    plausible that 3D grid cells are involved in general-purpose geometric computations",
    and say that existing attractor models "would need to be substantially modified"
    [@ginosar2021locally]. In rats foraging in a cubic lattice, grid fields were "sparser,
    larger, more variably sized and irregularly arranged", and the authors conclude that
    "grids may not need to be regular to support spatial computations"
    [@grieves2021irregular]. *Response from the combinatorial-code side:* a model published
    before these studies encodes higher-dimensional variables by random projections onto
    classical two-dimensional grid modules, without three-dimensional lattices, and states
    that the fields of flying bats or climbing rats "can be generated by neurons that
    combine activity from multiple grid modules"; its match to the bat data is qualitative
    [@klukas2020efficient]. A 2026 preprint (not peer reviewed) from one of the bat groups
    reports that 687 of 979 multi-field medial entorhinal units (70.2%) in flying bats fired
    periodically along structured flight paths, that co-modular ensembles had
    two-dimensional toroidal topology stable across flight and rest, and that firing was
    well described by a hexagonal lattice on the flight's plane of motion; the authors argue
    that the earlier loss of periodicity "can be reconciled by considering the ethological
    geometry of movement" [@qi2026twodimensional]. [Marr:A/I]
    [Evidence:neurophysiological; Evidence:comparative; Evidence:computational] Linking
    inference: the arrangement of firing fields (I) is read as the format of the position
    code (A); a global lattice supports the periodic, combinatorial reading of KQ6, and local
    order alone does not.
  - *Outcome.* The exchange stays contested. (a) Continuous theta is absent from the bat
    hippocampal formation in crawling and in flight, in entorhinal and hippocampal spike
    trains and in hippocampal field potentials, so the flight data do not support the
    slow-movement explanation [@yartsev2013representation; @ginosar2021locally;
    @forli2025replay]; the low-firing-rate concern was sharpened [@climer2015examination] and
    answered with high-rate CA1 interneurons [@eliav2018nonoscillatory]. (b) A wing-beat
    locked modulation of hippocampal place-cell spiking at about 8 Hz appears in flight
    [@forli2025replay], which the oscillatory-interference modellers read as theta-like
    [@bush2025neural]; in the sources read it has not been reported for grid cells.
    (c) Oscillatory-interference and related modellers answered that their models need not
    use theta: lower baselines [@bush2014hybrid; @hasselmo2014grid], non-rhythmic oscillators
    [@orchard2015oscillatorinterference; @horiuchi2015grid] and phase coding against
    arrhythmic baselines [@bush2019neural; @bush2020advantages]; the original authors' group
    grants that such non-classical models "may be compatible" with the data
    [@eliav2018nonoscillatory]. The later evidence therefore counts against classical,
    theta-based interference models but does not refute the revised class, and no source
    read decides which mechanism generates the grid code. [Marr:I] (d) Separately,
    three-dimensional recordings challenge the reading of the grid code as a globally
    periodic position variable away from two-dimensional surfaces [@ginosar2021locally;
    @grieves2021irregular], with a modelling response [@klukas2020efficient] and a report,
    not yet peer reviewed, of planar periodicity in flight [@qi2026twodimensional]; that
    question is also contested. [Marr:A] Not covered: rodent evidence on the mechanism
    (septal inactivation, intracellular recordings in head-fixed mice), the 2016 bat
    resonance study, the 2013 *Science* Perspective by Barry and Doeller on the bat papers
    (HTTP 403), and the 2021 News and Views on the 3D studies. Cross-reference note 08,
    whose R03 cross-reference points to this addendum.

## Sources

Verification status is `unverified` for every entry until the verifier runs. The
researcher's own checks (Crossref, OpenAlex, PubMed, publisher page) are noted in
parentheses.

- [@agarwal2023spatial] Agarwal, A., Sarel, A., Derdikman, D., Ulanovsky, N., & Gutfreund, Y. (2023). Spatial coding in the hippocampus and hyperpallium of flying owls. *Proceedings of the National Academy of Sciences*, 120(5), e2212418120. https://doi.org/10.1073/pnas.2212418120 — verified (Crossref; PubMed abstract checked)
- [@alyan1999hippocampectomized] Alyan, S., & McNaughton, B. L. (1999). Hippocampectomized rats are capable of homing by path integration. *Behavioral Neuroscience*, 113(1), 19–31. https://doi.org/10.1037/0735-7044.113.1.19 — verified (Crossref; OpenAlex abstract checked)
- [@applegate2023entorhinallike] Applegate, M. C., Gutnichenko, K. S., Mackevicius, E. L., & Aronov, D. (2023). An entorhinal-like region in food-caching birds. *Current Biology*, 33(12), 2465–2477.e7. https://doi.org/10.1016/j.cub.2023.05.031 — verified (Crossref; PubMed abstract checked)
- [@balda1992longterm] Balda, R. P., & Kamil, A. C. (1992). Long-term spatial memory in Clark's nutcracker, *Nucifraga columbiana*. *Animal Behaviour*, 44(4), 761–769. https://doi.org/10.1016/S0003-3472(05)80302-1 — verified (Crossref; verifier: 285-day retention confirmed in the authors' later summary; gould2010scatterhoarding does not cite this paper; claim narrowed)
- [@banino2018vectorbased] Banino, A., Barry, C., Uria, B., Blundell, C., Lillicrap, T., Mirowski, P., et al. (2018). Vector-based navigation using grid-like representations in artificial agents. *Nature*, 557(7705), 429–433. https://doi.org/10.1038/s41586-018-0102-6 — verified (Crossref; PubMed abstract checked)
- [@barry2007experiencedependent] Barry, C., Hayman, R., Burgess, N., & Jeffery, K. J. (2007). Experience-dependent rescaling of entorhinal grids. *Nature Neuroscience*, 10(6), 682–684. https://doi.org/10.1038/nn1905 — verified (Crossref; PubMed abstract checked)
- [@barry2012models] Barry, C., Bush, D., O'Keefe, J., & Burgess, N. (2012). Models of grid cells and theta oscillations. *Nature*, 488(7409), E1. https://doi.org/10.1038/nature11276 — verified (pass p90, 2026-12-07; record in 14_vertebrate_navigation_birds_hippocampal_p90.json; Crossref, OpenAlex, PubMed 22859210; abstract checked on the Nature page, full text not read)
- [@bennett1996animals] Bennett, A. T. D. (1996). Do animals have cognitive maps? *Journal of Experimental Biology*, 199(1), 219–224. https://doi.org/10.1242/jeb.199.1.219 — verified (Crossref; abstract checked by verifier; also verified in note 03)
- [@bentov2022spatial] Ben-Tov, M., & Gutfreund, Y. (2022). Spatial cognition in birds. *Current Biology*, 32(20), R1085–R1089. https://doi.org/10.1016/j.cub.2022.06.080 — verified (Crossref; PubMed record; verifier: primer predates and does not cite the owl study)
- [@benyishay2021directional] Ben-Yishay, E., Krivoruchko, K., Ron, S., Ulanovsky, N., Derdikman, D., & Gutfreund, Y. (2021). Directional tuning in the hippocampal formation of birds. *Current Biology*, 31(12), 2592–2602.e4. https://doi.org/10.1016/j.cub.2021.04.029 — verified (Crossref; PubMed abstract checked)
- [@berthold1992rapid] Berthold, P., Helbig, A. J., Mohr, G., & Querner, U. (1992). Rapid microevolution of migratory behaviour in a wild bird species. *Nature*, 360(6405), 668–670. https://doi.org/10.1038/360668a0 — verified (Crossref; content via Helbig 1994 *Ostrich* summary)
- [@biegler1999how] Biegler, R., McGregor, A., & Healy, S. D. (1999). How do animals 'do' geometry? *Animal Behaviour*, 57(3), F4–F8. https://doi.org/10.1006/anbe.1998.1003 — verified (pass p90, 2026-12-07; record in 14_vertebrate_navigation_birds_hippocampal_p90.json; Crossref, OpenAlex, PubMed 10196068; no abstract and full text not accessible: content reported only through kamil1999how; claim fidelity not checked)
- [@bingman1990avian] Bingman, V. P., Ioalè, P., Casini, G., & Bagnoli, P. (1990). The avian hippocampus: Evidence for a role in the development of the homing pigeon navigational map. *Behavioral Neuroscience*, 104(6), 906–911. https://doi.org/10.1037/0735-7044.104.6.906 — verified (Crossref; OpenAlex abstract checked)
- [@bingman2005mechanisms] Bingman, V. P., & Cheng, K. (2005). Mechanisms of animal global navigation: Comparative perspectives and enduring challenges. *Ethology Ecology & Evolution*, 17(4), 295–318. https://doi.org/10.1080/08927014.2005.9522584 — verified (Crossref; OpenAlex abstract checked)
- [@biro2004familiar] Biro, D., Meade, J., & Guilford, T. (2004). Familiar route loyalty implies visual pilotage in the homing pigeon. *Proceedings of the National Academy of Sciences*, 101(50), 17440–17443. https://doi.org/10.1073/pnas.0406984101 — verified (Crossref)
- [@burak2009accurate] Burak, Y., & Fiete, I. R. (2009). Accurate path integration in continuous attractor network models of grid cells. *PLoS Computational Biology*, 5(2), e1000291. https://doi.org/10.1371/journal.pcbi.1000291 — verified (Crossref; PubMed abstract checked)
- [@bush2014hybrid] Bush, D., & Burgess, N. (2014). A hybrid oscillatory interference/continuous attractor network model of grid cell firing. *Journal of Neuroscience*, 34(14), 5065–5079. https://doi.org/10.1523/JNEUROSCI.4017-13.2014 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 24695724; abstract and the Results passage on low baseline frequencies read on PMC)
- [@bush2015using] Bush, D., Barry, C., Manson, D., & Burgess, N. (2015). Using grid cells for navigation. *Neuron*, 87(3), 507–520. https://doi.org/10.1016/j.neuron.2015.07.006 — verified (Crossref; PubMed abstract checked)
- [@bush2019neural] Bush, D., & Burgess, N. (2019). Neural oscillations: Phase coding in the absence of rhythmicity. *Current Biology*, 29(2), R55–R57. https://doi.org/10.1016/j.cub.2018.11.056 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 30668948; abstract only)
- [@bush2020advantages] Bush, D., & Burgess, N. (2020). Advantages and detection of phase coding in the absence of rhythmicity. *Hippocampus*, 30(7), 745–762. https://doi.org/10.1002/hipo.23199 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 32065488; full text read, PMC7383596)
- [@bush2025neural] Bush, D., & Burgess, N. (2025). Neural sequences: Hippocampal representation of spatial trajectories in flying bats. *Current Biology*, 35(18), R888–R890. https://doi.org/10.1016/j.cub.2025.07.079 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 40987269; full text read)
- [@chapuis1987role] Chapuis, N., Durup, M., & Thinus-Blanc, C. (1987). The role of exploratory experience in a shortcut task by golden hamsters (*Mesocricetus auratus*). *Animal Learning & Behavior*, 15(2), 174–178. https://doi.org/10.3758/BF03204960 — verified (Crossref; publisher abstract checked by verifier)
- [@chaudhuri2019intrinsic] Chaudhuri, R., Gerçek, B., Pandey, B., Peyrache, A., & Fiete, I. (2019). The intrinsic attractor manifold and population dynamics of a canonical cognitive circuit across waking and sleep. *Nature Neuroscience*, 22(9), 1512–1520. https://doi.org/10.1038/s41593-019-0460-x — verified (Crossref; PubMed abstract checked)
- [@chen2016absence] Chen, G., Manson, D., Cacucci, F., & Wills, T. J. (2016). Absence of visual input results in the disruption of grid cell firing in the mouse. *Current Biology*, 26(17), 2335–2342. https://doi.org/10.1016/j.cub.2016.06.043 — verified (Crossref; PubMed abstract checked)
- [@chernetsov2008long] Chernetsov, N., Kishkinev, D., & Mouritsen, H. (2008). A long-distance avian migrant compensates for longitudinal displacement during spring migration. *Current Biology*, 18(3), 188–190. https://doi.org/10.1016/j.cub.2008.01.018 — verified (Crossref)
- [@chernetsov2017migratory] Chernetsov, N., Pakhomov, A., Kobylkov, D., Kishkinev, D., Holland, R. A., & Mouritsen, H. (2017). Migratory Eurasian reed warblers can use magnetic declination to solve the longitude problem. *Current Biology*, 27(17), 2647–2651.e2. https://doi.org/10.1016/j.cub.2017.07.024 — verified (Crossref; PubMed abstract; result restated in chernetsov2020evidence)
- [@chernetsov2020evidence] Chernetsov, N., Pakhomov, A., Davydov, A., Cellarius, F., & Mouritsen, H. (2020). No evidence for the use of magnetic declination for migratory navigation in two songbird species. *PLoS ONE*, 15(4), e0232136. https://doi.org/10.1371/journal.pone.0232136 — verified (Crossref; OpenAlex abstract checked; seed's "verify authors" resolved)
- [@chettih2024barcoding] Chettih, S. N., Mackevicius, E. L., Hale, S., & Aronov, D. (2024). Barcoding of episodic memories in the hippocampus of a food-caching bird. *Cell*, 187(8), 1922–1935.e20. https://doi.org/10.1016/j.cell.2024.02.032 — verified (Crossref; PubMed abstract checked)
- [@climer2015examination] Climer, J. R., DiTullio, R., Newman, E. L., Hasselmo, M. E., & Eden, U. T. (2015). Examination of rhythmicity of extracellularly recorded neurons in the entorhinal cortex. *Hippocampus*, 25(4), 460–473. https://doi.org/10.1002/hipo.22383 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 25331248; abstract read)
- [@courellis2019spatial] Courellis, H. S., Nummela, S. U., Metke, M., Diehl, G. W., Bussell, R., Cauwenberghs, G., & Miller, C. T. (2019). Spatial encoding in primate hippocampus during free navigation. *PLOS Biology*, 17(12), e3000546. https://doi.org/10.1371/journal.pbio.3000546 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 31815940; abstract read)
- [@cueva2018emergence] Cueva, C. J., & Wei, X.-X. (2018). Emergence of grid-like representations by training recurrent neural networks to perform spatial localization. *International Conference on Learning Representations (ICLR 2018)*. arXiv:1803.07770. https://arxiv.org/abs/1803.07770 — verified (arXiv record with journal_ref ICLR 2018; OpenAlex lists ICLR location)
- [@eliav2018nonoscillatory] Eliav, T., Geva-Sagiv, M., Yartsev, M. M., Finkelstein, A., Rubin, A., Las, L., & Ulanovsky, N. (2018). Nonoscillatory phase coding and synchronization in the bat hippocampal formation. *Cell*, 175(4), 1119–1130.e15. https://doi.org/10.1016/j.cell.2018.09.017 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, OpenAlex, PubMed 30318145; full text read)
- [@etienne1996path] Etienne, A. S., Maurer, R., & Séguinot, V. (1996). Path integration in mammals and its interaction with visual landmarks. *Journal of Experimental Biology*, 199(1), 201–209. https://doi.org/10.1242/jeb.199.1.201 — verified (Crossref)
- [@etienne2004path] Etienne, A. S., & Jeffery, K. J. (2004). Path integration in mammals. *Hippocampus*, 14(2), 180–192. https://doi.org/10.1002/hipo.10173 — verified (Crossref; PubMed abstract checked; also verified in note 03)
- [@fiete2008grid] Fiete, I. R., Burak, Y., & Brookings, T. (2008). What grid cells convey about rat location. *Journal of Neuroscience*, 28(27), 6858–6871. https://doi.org/10.1523/JNEUROSCI.5684-07.2008 — verified (Crossref; verifier: OpenAlex abstract matches 'fully combinatorial in capacity', excess capacity for error correction, arithmetic properties for updating; also verified in note 08)
- [@forli2025replay] Forli, A., Fan, W., Qi, K. K., & Yartsev, M. M. (2025). Replay and representation dynamics in the hippocampus of freely flying bats. *Nature*, 645(8082), 974–980. https://doi.org/10.1038/s41586-025-09341-z — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 40633570; full text read, PMC12460160)
- [@gagliardo1999homing] Gagliardo, A., Ioalè, P., & Bingman, V. P. (1999). Homing in pigeons: The role of the hippocampal formation in the representation of landmarks used for navigation. *Journal of Neuroscience*, 19(1), 311–315. https://doi.org/10.1523/JNEUROSCI.19-01-00311.1999 — verified (Crossref; verifier: OpenAlex abstract confirms pilotage in controls and only site-specific sun-compass orientation in hippocampal-lesioned birds)
- [@gallistel1990organization] Gallistel, C. R. (1990). *The Organization of Learning*. MIT Press. — verified (Open Library record: MIT Press, Cambridge, MA, 1990, ISBN 0262071134; book text not read by verifier; also verified in notes 01 and 03)
- [@gallistel2009memory] Gallistel, C. R., & King, A. P. (2009). *Memory and the Computational Brain: Why Cognitive Science Will Transform Neuroscience*. Wiley-Blackwell. — verified (Crossref monograph record 10.1002/9781444310498; Open Library; also verified in notes 01, 03, 04, 08, 13)
- [@gallistel2017coding] Gallistel, C. R. (2017). The coding question. *Trends in Cognitive Sciences*, 21(7), 498–508. https://doi.org/10.1016/j.tics.2017.04.012 — verified (Crossref; PubMed 28522379; verifier: abstract argues a combinatorial code for quantities is more plausible than a rate code, so KQ6 (b) and internal debate 4 were narrowed)
- [@gardner2022toroidal] Gardner, R. J., Hermansen, E., Pachitariu, M., Burak, Y., Baas, N. A., Dunn, B. A., Moser, M.-B., & Moser, E. I. (2022). Toroidal topology of population activity in grid cells. *Nature*, 602(7895), 123–128. https://doi.org/10.1038/s41586-021-04268-7 — verified (Crossref; verifier: OpenAlex abstract checked; online 12 January 2022, issue 3 February 2022)
- [@gil2018impaired] Gil, M., Ancau, M., Schlesiger, M. I., Neitz, A., Allen, K., De Marco, R. J., & Monyer, H. (2018). Impaired path integration in mice with disrupted grid cell firing. *Nature Neuroscience*, 21(1), 81–91. https://doi.org/10.1038/s41593-017-0039-3 — verified (Crossref; verifier: OpenAlex abstract checked; online 11 December 2017, issue January 2018)
- [@ginosar2021locally] Ginosar, G., Aljadeff, J., Burak, Y., Sompolinsky, H., Las, L., & Ulanovsky, N. (2021). Locally ordered representation of 3D space in the entorhinal cortex. *Nature*, 596(7872), 404–409. https://doi.org/10.1038/s41586-021-03783-x — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 34381211; full text read)
- [@goodman1968languages] Goodman, N. (1968). *Languages of Art: An Approach to a Theory of Symbols*. Bobbs-Merrill (2nd ed. Hackett, 1976). — verified (Open Library: Bobbs-Merrill, Indianapolis, 1968, LCCN 68031825; 2nd ed. Hackett 1976; verifier: finding 57 reworded after the Stanford Encyclopedia of Philosophy summary, since Goodman does not equate notational with digital)
- [@gould2010scatterhoarding] Gould, K. L., Kelly, D. M., & Kamil, A. C. (2010). What scatter-hoarding animals have taught us about small-scale navigation. *Philosophical Transactions of the Royal Society B*, 365(1542), 901–914. https://doi.org/10.1098/rstb.2009.0214 — verified (Crossref; PubMed 20156815; verifier: PMC2830246 full text has no 11–285-day figures and does not present multiple bearings as an alternative to a geometric rule; findings 31 and 32 narrowed)
- [@grieves2013cognitive] Grieves, R. M., & Dudchenko, P. A. (2013). Cognitive maps and spatial inference in animals: Rats fail to take a novel shortcut, but can take a previously experienced one. *Learning and Motivation*, 44(2), 81–92. https://doi.org/10.1016/j.lmot.2012.08.001 — verified (Crossref and OpenAlex give Grieves first; the Stirling repository lists Dudchenko first; verifier: abstract says the task replicates Hazen, Lockman and Pick (1978), not finding 12; finding 47 and C7 corrected)
- [@grieves2021irregular] Grieves, R. M., Jedidi-Ayoub, S., Mishchanchuk, K., Liu, A., Renaudineau, S., Duvelle, É., & Jeffery, K. J. (2021). Irregular distribution of grid cell firing fields in rats exploring a 3D volumetric space. *Nature Neuroscience*, 24(11), 1567–1573. https://doi.org/10.1038/s41593-021-00907-4 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 34381241; abstract read)
- [@guilford2014route] Guilford, T., & Biro, D. (2014). Route following and the pigeon's familiar area map. *Journal of Experimental Biology*, 217(2), 169–179. https://doi.org/10.1242/jeb.092908 — verified (Crossref; verifier: OpenAlex abstract checked)
- [@gwinner1978endogenously] Gwinner, E., & Wiltschko, W. (1978). Endogenously controlled changes in migratory direction of the garden warbler, *Sylvia borin*. *Journal of Comparative Physiology A*, 125(3), 267–273. https://doi.org/10.1007/BF00656605 — verified (Crossref; no abstract indexed; content via later reviews describing hand-raised birds tested in orientation cages)
- [@gwinner1996circadian] Gwinner, E. (1996). Circadian and circannual programmes in avian migration. *Journal of Experimental Biology*, 199(1), 39–48. https://doi.org/10.1242/jeb.199.1.39 — verified (Crossref; verifier: OpenAlex abstract says it is unclear whether the time programme sets distance, with evidence against; finding 17 narrowed)
- [@hafting2005microstructure] Hafting, T., Fyhn, M., Molden, S., Moser, M.-B., & Moser, E. I. (2005). Microstructure of a spatial map in the entorhinal cortex. *Nature*, 436(7052), 801–806. https://doi.org/10.1038/nature03721 — verified (Crossref; verifier: PubMed 15965463 abstract checked)
- [@hasselmo2014grid] Hasselmo, M. E., & Shay, C. F. (2014). Grid cell firing patterns may arise from feedback interaction between intrinsic rebound spiking and transverse traveling waves with multiple heading angles. *Frontiers in Systems Neuroscience*, 8, 201. https://doi.org/10.3389/fnsys.2014.00201 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 25400555; abstract read)
- [@hazen1978development] Hazen, N. L., Lockman, J. J., & Pick, H. L. (1978). The development of children's representations of large-scale environments. *Child Development*, 49(3), 623–636. https://doi.org/10.2307/1128229 — verified (pass p90, 2026-12-07; record in 14_vertebrate_navigation_birds_hippocampal_p90.json; Crossref and OpenAlex, abstract checked; last page from citing reference lists)
- [@helbig1991inheritance] Helbig, A. J. (1991). Inheritance of migratory direction in a bird species: A cross-breeding experiment with SE- and SW-migrating blackcaps (*Sylvia atricapilla*). *Behavioral Ecology and Sociobiology*, 28(1), 9–12. https://doi.org/10.1007/BF00172133 — verified (Crossref; pages 9–12 from the Springer record; abstract via search: genetic basis and intermediate inheritance of direction)
- [@heys2013bat] Heys, J. G., MacLeod, K. M., Moss, C. F., & Hasselmo, M. E. (2013). Bat and rat neurons differ in theta-frequency resonance despite similar coding of space. *Science*, 340(6130), 363–367. https://doi.org/10.1126/science.1233831 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 23599495; abstract read)
- [@holland2014true] Holland, R. A. (2014). True navigation in birds: From quantum physics to global migration. *Journal of Zoology*, 293(1), 1–15. https://doi.org/10.1111/jzo.12107 — verified (Crossref; verifier: OpenAlex abstract checked; quotation in finding 26 corrected to the exact wording)
- [@horiuchi2015grid] Horiuchi, T. K., & Moss, C. F. (2015). Grid cells in 3-D: Reconciling data and models. *Hippocampus*, 25(12), 1489–1500. https://doi.org/10.1002/hipo.22469 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 25913890; abstract read)
- [@hoydal2019objectvector] Høydal, Ø. A., Skytøen, E. R., Andersson, S. O., Moser, M.-B., & Moser, E. I. (2019). Object-vector coding in the medial entorhinal cortex. *Nature*, 568(7752), 400–404. https://doi.org/10.1038/s41586-019-1077-7 — verified (Crossref; verifier: PubMed 30944479 abstract checked)
- [@jones2002comparative] Jones, J. E., Antoniadis, E., Shettleworth, S. J., & Kamil, A. C. (2002). A comparative study of geometric rule learning by nutcrackers (*Nucifraga columbiana*), pigeons (*Columba livia*), and jackdaws (*Corvus monedula*). *Journal of Comparative Psychology*, 116(4), 350–356. https://doi.org/10.1037/0735-7036.116.4.350 — verified (Crossref; verifier: OpenAlex abstract checked)
- [@kamil1997seedstoring] Kamil, A. C., & Jones, J. E. (1997). The seed-storing corvid Clark's nutcracker learns geometric relationships among landmarks. *Nature*, 390(6657), 276–279. https://doi.org/10.1038/36840 — verified (Crossref; verifier: Nature abstract confirms transfer to new distances and two distinct processes; the authors' 1999 reply says novel distances lay within the trained range)
- [@kamil1999how] Kamil, A. C., & Jones, J. E. (1999). How do they, indeed? A reply to Biegler et al. *Animal Behaviour*, 57(3), F9–F10. https://doi.org/10.1006/anbe.1998.1004 — verified (pass p90, 2026-12-07; record in 14_vertebrate_navigation_birds_hippocampal_p90.json; Crossref, OpenAlex, PubMed 10196069; opening two paragraphs read in the UNL DigitalCommons record; rest not read)
- [@kamil2000geometric] Kamil, A. C., & Jones, J. E. (2000). Geometric rule learning by Clark's nutcrackers (*Nucifraga columbiana*). *Journal of Experimental Psychology: Animal Behavior Processes*, 26(4), 439–453. https://doi.org/10.1037/0097-7403.26.4.439 — verified (Crossref; verifier: OpenAlex abstract checked)
- [@kamil2001wayfinding] Kamil, A. C., & Cheng, K. (2001). Way-finding and landmarks: The multiple-bearings hypothesis. *Journal of Experimental Biology*, 204(1), 103–113. https://doi.org/10.1242/jeb.204.1.103 — verified (Crossref; verifier: abstract checked; it does not set the hypothesis against a global rule, so finding 31 and C8 were reworded)
- [@killian2012map] Killian, N. J., Jutras, M. J., & Buffalo, E. A. (2012). A map of visual space in the primate entorhinal cortex. *Nature*, 491(7426), 761–764. https://doi.org/10.1038/nature11587 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 23103863; full text read, PMC3565234)
- [@kim2013contrasting] Kim, S., Sapiurka, M., Clark, R. E., & Squire, L. R. (2013). Contrasting effects on path integration after hippocampal damage in humans and rats. *Proceedings of the National Academy of Sciences*, 110(12), 4732–4737. https://doi.org/10.1073/pnas.1300869110 — verified (Crossref; PubMed; verifier: patients' success limited to direct paths with the target found within 20 s; C5 and internal debate 3 qualified)
- [@kishkinev2015eurasian] Kishkinev, D., Chernetsov, N., Pakhomov, A., Heyers, D., & Mouritsen, H. (2015). Eurasian reed warblers compensate for virtual magnetic displacement. *Current Biology*, 25(19), R822–R824. https://doi.org/10.1016/j.cub.2015.08.012 — verified (Crossref; PubMed 26439333, no abstract; content via the Bangor and Keele records and press summaries: virtual displacement to Zvenigorod)
- [@kishkinev2016experienced] Kishkinev, D., Heyers, D., Woodworth, B. K., Mitchell, G. W., Hobson, K. A., & Norris, D. R. (2016). Experienced migratory songbirds do not display goal-ward orientation after release following a cross-continental displacement: An automated telemetry study. *Scientific Reports*, 6, 37326. https://doi.org/10.1038/srep37326 — verified (Crossref; verifier: OpenAlex abstract checked)
- [@kishkinev2021navigation] Kishkinev, D., Packmor, F., Zechmeister, T., Winkler, H. C., Chernetsov, N., Mouritsen, H., & Holland, R. A. (2021). Navigation by extrapolation of geomagnetic cues in a migratory songbird. *Current Biology*, 31(7), 1563–1569.e4. https://doi.org/10.1016/j.cub.2021.01.051 — verified (Crossref; verifier: PubMed 33581072 abstract checked)
- [@klukas2020efficient] Klukas, M., Lewis, M., & Fiete, I. (2020). Efficient and flexible representation of higher-dimensional cognitive variables with grid cells. *PLOS Computational Biology*, 16(4), e1007796. https://doi.org/10.1371/journal.pcbi.1007796 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 32343687; abstract and 3D passages read, PMC7209352)
- [@krebs1989hippocampal] Krebs, J. R., Sherry, D. F., Healy, S. D., Perry, V. H., & Vaccarino, A. L. (1989). Hippocampal specialization of food-storing birds. *Proceedings of the National Academy of Sciences*, 86(4), 1388–1392. https://doi.org/10.1073/pnas.86.4.1388 — verified (Crossref; verifier: OpenAlex abstract checked, 52 individuals of 35 passerine species or subspecies)
- [@landau1981spatial] Landau, B., Gleitman, H., & Spelke, E. (1981). Spatial knowledge and geometric representation in a child blind from birth. *Science*, 213(4513), 1275–1278. https://doi.org/10.1126/science.7268438 — verified (Crossref; PubMed abstract checked; verifier: OpenAlex abstract confirms)
- [@lewis1971analog] Lewis, D. (1971). Analog and digital. *Noûs*, 5(3), 321–327. https://doi.org/10.2307/2214671 — verified (Crossref, first page only; verifier: JSTOR scan confirms 5(3), 321–327 and the two definitions)
- [@lohmann2004geomagnetic] Lohmann, K. J., Lohmann, C. M. F., Ehrhart, L. M., Bagley, D. A., & Swing, T. (2004). Geomagnetic map used in sea-turtle navigation. *Nature*, 428(6986), 909–910. https://doi.org/10.1038/428909a — verified (Crossref; PubMed abstract checked)
- [@lohmann2022magnetic] Lohmann, K. J., Goforth, K. M., Mackiewicz, A. G., Lim, D. S., & Lohmann, C. M. F. (2022). Magnetic maps in animal navigation. *Journal of Comparative Physiology A*, 208(1), 41–67. https://doi.org/10.1007/s00359-021-01529-8 — verified (Crossref; verifier: OpenAlex abstract checked)
- [@loomis1993nonvisual] Loomis, J. M., Klatzky, R. L., Golledge, R. G., Cicinelli, J. G., Pellegrino, J. W., & Fry, P. A. (1993). Nonvisual navigation by blind and sighted: Assessment of path integration ability. *Journal of Experimental Psychology: General*, 122(1), 73–91. https://doi.org/10.1037/0096-3445.122.1.73 — verified (Crossref; OpenAlex abstract checked)
- [@lyu2022building] Lyu, C., Abbott, L. F., & Maimon, G. (2022). Building an allocentric travelling direction signal via vector computation. *Nature*, 601(7891), 92–97. https://doi.org/10.1038/s41586-021-04067-0 — verified (Crossref, online 2021, issue January 2022; PubMed abstract checked; also verified in note 03)
- [@maaswinkel1999hippocampectomized] Maaswinkel, H., Jarrard, L. E., & Whishaw, I. Q. (1999). Hippocampectomized rats are impaired in homing by path integration. *Hippocampus*, 9(5), 553–561. https://doi.org/10.1002/(SICI)1098-1063(1999)9:5<553::AID-HIPO9>3.0.CO;2-G — verified (Crossref; verifier: OpenAlex abstract checked, selective ibotenic-acid hippocampal lesions impaired homing on self-movement cues alone)
- [@maley2011analog] Maley, C. J. (2011). Analog and digital, continuous and discrete. *Philosophical Studies*, 155(1), 117–131. https://doi.org/10.1007/s11098-010-9562-8 — verified (Crossref, online 2010, issue 2011; abstract checked; also verified in note 13)
- [@mcnaughton2006path] McNaughton, B. L., Battaglia, F. P., Jensen, O., Moser, E. I., & Moser, M.-B. (2006). Path integration and the neural basis of the "cognitive map". *Nature Reviews Neuroscience*, 7(8), 663–678. https://doi.org/10.1038/nrn1932 — verified (Crossref; PubMed abstract checked)
- [@mittelstaedt1980homing] Mittelstaedt, M.-L., & Mittelstaedt, H. (1980). Homing by path integration in a mammal. *Naturwissenschaften*, 67(11), 566–567. https://doi.org/10.1007/BF00450672 — verified (Crossref; verifier: full text checked; also verified in note 03)
- [@mittelstaedt1982homing] Mittelstaedt, H., & Mittelstaedt, M.-L. (1982). Homing by path integration. In F. Papi & H. G. Wallraff (Eds.), *Avian Navigation* (Proceedings in Life Sciences, pp. 290–297). Springer. https://doi.org/10.1007/978-3-642-68616-0_29 — verified (Crossref; verifier: Springer chapter page confirms editors, pages and abstract)
- [@mouritsen1998modelling] Mouritsen, H. (1998). Modelling migration: The clock-and-compass model can explain the distribution of ringing recoveries. *Animal Behaviour*, 56(4), 899–907. https://doi.org/10.1006/anbe.1998.0826 — verified (Crossref; verifier: PubMed abstract checked)
- [@mouritsen2000mathematical] Mouritsen, H., & Mouritsen, O. (2000). A mathematical expectation model for bird navigation based on the clock-and-compass strategy. *Journal of Theoretical Biology*, 207(2), 283–291. https://doi.org/10.1006/jtbi.2000.2171 — verified (Crossref; verifier: PubMed abstract checked)
- [@mouritsen2018long] Mouritsen, H. (2018). Long-distance navigation and magnetoreception in migratory animals. *Nature*, 558(7708), 50–59. https://doi.org/10.1038/s41586-018-0176-1 — verified (Crossref; PubMed abstract checked)
- [@okeefe1971hippocampus] O'Keefe, J., & Dostrovsky, J. (1971). The hippocampus as a spatial map: Preliminary evidence from unit activity in the freely-moving rat. *Brain Research*, 34(1), 171–175. https://doi.org/10.1016/0006-8993(71)90358-1 — verified (Crossref; PubMed record; verifier: full text checked)
- [@okeefe1978hippocampus] O'Keefe, J., & Nadel, L. (1978). *The Hippocampus as a Cognitive Map*. Clarendon Press. — verified (Open Library catalogue: Oxford, Clarendon Press, 1978, ISBN 0198572069; also verified in note 03)
- [@orchard2015oscillatorinterference] Orchard, J. (2015). Oscillator-interference models of path integration do not require theta oscillations. *Neural Computation*, 27(3), 548–560. https://doi.org/10.1162/NECO_a_00701 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 25602772; abstract read)
- [@ormond2022hippocampal] Ormond, J., & O'Keefe, J. (2022). Hippocampal place cells have goal-oriented vector fields during navigation. *Nature*, 607(7920), 741–746. https://doi.org/10.1038/s41586-022-04913-9 — verified (Crossref; OpenAlex abstract checked)
- [@packmor2024migratory] Packmor, F., Kishkinev, D., Zechmeister, T. C., Mouritsen, H., & Holland, R. A. (2024). Migratory birds can extract positional information from magnetic inclination and magnetic declination alone. *Proceedings of the Royal Society B*, 291(2034), 20241363. https://doi.org/10.1098/rspb.2024.1363 — verified (Crossref; PubMed and PMC full text checked; the byline prints Thomas Zechmeister without the middle initial)
- [@padget2019shearwaters] Padget, O., Stanley, G., Willis, J. K., Fayet, A. L., Bond, S., Maurice, L., Shoji, A., Dean, B., Kirk, H., Juarez-Martinez, I., Freeman, R., Bolton, M., & Guilford, T. (2019). Shearwaters know the direction and distance home but fail to encode intervening obstacles after free-ranging foraging trips. *Proceedings of the National Academy of Sciences*, 116(43), 21629–21633. https://doi.org/10.1073/pnas.1903829116 — verified (Crossref; OpenAlex abstract checked; full author list confirmed via Crossref)
- [@parron2004evidence] Parron, C., & Save, E. (2004). Evidence for entorhinal and parietal cortices involvement in path integration in the rat. *Experimental Brain Research*, 159(3), 349–359. https://doi.org/10.1007/s00221-004-1960-8 — verified (Crossref; PubMed abstract checked)
- [@payne2021neural] Payne, H. L., Lynch, G. F., & Aronov, D. (2021). Neural representations of space in the hippocampus of a food-caching bird. *Science*, 373(6552), 343–348. https://doi.org/10.1126/science.abg2009 — verified (Crossref; OpenAlex abstract checked)
- [@payne2025remote] Payne, H. L., & Aronov, D. (2025). Remote activation of place codes by gaze in a highly visual animal. *Nature*, 643(8073), 1037–1043. https://doi.org/10.1038/s41586-025-09101-z — verified (Crossref; PubMed abstract checked)
- [@perdeck1958two] Perdeck, A. C. (1958). Two types of orientation in migrating starlings, *Sturnus vulgaris* L., and chaffinches, *Fringilla coelebs* L., as revealed by displacement experiments. *Ardea*, 46, 1–37. https://doi.org/10.5253/arde.v1i2.p1 — verified (the Crossref record from the Netherlands Ornithologists' Union matches author, title and journal but carries garbled 2002, volume '38-90' metadata; verifier: the Crossref-deposited reference list of piersma2020rethinking gives Ardea 46, first page 1, 1958)
- [@peyrache2015internally] Peyrache, A., Lacroix, M. M., Petersen, P. C., & Buzsáki, G. (2015). Internally organized mechanisms of the head direction sense. *Nature Neuroscience*, 18(4), 569–575. https://doi.org/10.1038/nn.3968 — verified (Crossref; PubMed abstract checked)
- [@piersma2020rethinking] Piersma, T., Loonstra, A. H. J., Verhoeven, M. A., & Oudman, T. (2020). Rethinking classic starling displacement experiments: Evidence for innate or for learned migratory directions? *Journal of Avian Biology*, 51(5), e02337. https://doi.org/10.1111/jav.02337 — verified (Crossref; OpenAlex abstract checked; verifier: Crossref abstract confirms juveniles kept the Dutch-site direction and the 'jury is out' conclusion; findings 14, C2 supported)
- [@qi2026twodimensional] Qi, K. K., & Yartsev, M. M. (2026). A two-dimensional grid-cell code for three-dimensional navigation in freely flying bats. *bioRxiv* (preprint, not peer reviewed). https://doi.org/10.64898/2026.06.10.728358 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref posted content, bioRxiv API versions 1-3, PubMed 42327151; version 1 full text and version 3 abstract read)
- [@roberts2007rats] Roberts, W. A., Cruz, C., & Tremblay, J. (2007). Rats take correct novel routes and shortcuts in an enclosed maze. *Journal of Experimental Psychology: Animal Behavior Processes*, 33(2), 79–91. https://doi.org/10.1037/0097-7403.33.2.79 — verified (Crossref; OpenAlex abstract checked; verifier: above chance on some tests in Experiments 1 and 2, better than controls in Experiment 3)
- [@sarel2017vectorial] Sarel, A., Finkelstein, A., Las, L., & Ulanovsky, N. (2017). Vectorial representation of spatial goals in the hippocampus of bats. *Science*, 355(6321), 176–180. https://doi.org/10.1126/science.aak9589 — verified (Crossref; OpenAlex abstract checked; verifier: PubMed 28082589; goal-direction cells, many tuned to an occluded goal, and goal-distance cells in CA1)
- [@schaeffer2022free] Schaeffer, R., Khona, M., & Fiete, I. (2022). No free lunch from deep learning in neuroscience: A case study through models of the entorhinal-hippocampal circuit. *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*, 16052–16067. https://doi.org/10.52202/068431-1168 (preprint: https://doi.org/10.1101/2022.08.07.503109) — verified (Crossref; abstract checked; verifier: NeurIPS proceedings PDF says grid emergence 'depends wholly' on structural and readout choices 'rather than on the path integration task')
- [@seelig2015neural] Seelig, J. D., & Jayaraman, V. (2015). Neural dynamics for landmark orientation and angular path integration. *Nature*, 521(7551), 186–191. https://doi.org/10.1038/nature14446 — verified (Crossref; verifier: PubMed 25971509 abstract checked; also verified in note 03)
- [@hulse2021connectome] Hulse, B. K., Haberkern, H., Franconville, R., Turner-Evans, D. B., Takemura, S., Wolff, T., et al. (2021). A connectome of the *Drosophila* central complex reveals network motifs suitable for flexible navigation and context-dependent action selection. *eLife*, 10, e66039. https://doi.org/10.7554/eLife.66039 — verified (Crossref, 13 authors; verifier: abstract checked; also verified in note 03)
- [@sherry1989hippocampus] Sherry, D. F., & Vaccarino, A. L. (1989). Hippocampus and memory for food caches in black-capped chickadees. *Behavioral Neuroscience*, 103(2), 308–318. https://doi.org/10.1037/0735-7044.103.2.308 — verified (Crossref; verifier: OpenAlex abstract checked, hippocampal aspiration reduced cache-recovery accuracy to chance without reducing caching)
- [@shrager2008neural] Shrager, Y., Kirwan, C. B., & Squire, L. R. (2008). Neural basis of the cognitive map: Path integration does not require hippocampus or entorhinal cortex. *Proceedings of the National Academy of Sciences*, 105(33), 12034–12038. https://doi.org/10.1073/pnas.0805414105 — verified (Crossref; OpenAlex abstract checked; verifier: patients impaired only when long-term memory demands were increased)
- [@sorscher2023unified] Sorscher, B., Mel, G. C., Ocko, S. A., Giocomo, L. M., & Ganguli, S. (2023). A unified theory for the computational and mechanistic origins of grid cells. *Neuron*, 111(1), 121–137.e13. https://doi.org/10.1016/j.neuron.2022.10.003 — verified (Crossref; PubMed abstract checked; verifier: bioRxiv preprint December 2020, cited as a target by schaeffer2022free; the Neuron reference list does not cite Schaeffer, so finding 67 and C9 no longer call it a reply)
- [@spetch1996learning] Spetch, M. L., Cheng, K., & MacDonald, S. E. (1996). Learning the configuration of a landmark array: I. Touch-screen studies with pigeons and humans. *Journal of Comparative Psychology*, 110(1), 55–68. https://doi.org/10.1037/0735-7036.110.1.55 — verified (Crossref; OpenAlex abstract checked)
- [@sreenivasan2011grid] Sreenivasan, S., & Fiete, I. (2011). Grid cells generate an analog error-correcting code for singularly precise neural computation. *Nature Neuroscience*, 14(10), 1330–1337. https://doi.org/10.1038/nn.2901 — verified (Crossref; verifier: PubMed 21909090 abstract checked; ideal-observer analysis)
- [@stensola2012entorhinal] Stensola, H., Stensola, T., Solstad, T., Frøland, K., Moser, M.-B., & Moser, E. I. (2012). The entorhinal grid map is discretized. *Nature*, 492(7427), 72–78. https://doi.org/10.1038/nature11649 — verified (Crossref; verifier: PubMed 23222610 abstract checked)
- [@takahashi2022head] Takahashi, S., Hombe, T., Matsumoto, S., Ide, K., & Yoda, K. (2022). Head direction cells in a migratory bird prefer north. *Science Advances*, 8(5), eabl6848. https://doi.org/10.1126/sciadv.abl6848 — verified (Crossref; OpenAlex abstract checked; verifier: PMC8816328 full text; 22 of 95 cells were HD cells in nine chicks; the compass link is the authors' speculation with listed alternatives and nothing on inheritance, so finding 25 was narrowed)
- [@taube1990head] Taube, J. S., Muller, R. U., & Ranck, J. B., Jr. (1990). Head-direction cells recorded from the postsubiculum in freely moving rats. I. Description and quantitative analysis. *Journal of Neuroscience*, 10(2), 420–435. https://doi.org/10.1523/JNEUROSCI.10-02-00420.1990 — verified (Crossref; PubMed abstract checked; verifier: cue-card rotation is reported in paper II, 10.1523/JNEUROSCI.10-02-00436.1990, so the table row was corrected)
- [@thorup2007evidence] Thorup, K., Bisson, I.-A., Bowlin, M. S., Holland, R. A., Wingfield, J. C., Ramenofsky, M., & Wikelski, M. (2007). Evidence for a navigational map stretching across the continental U.S. in a migratory songbird. *Proceedings of the National Academy of Sciences*, 104(46), 18115–18119. https://doi.org/10.1073/pnas.0704734104 — verified (Crossref; OpenAlex abstract checked)
- [@thorup2011juvenile] Thorup, K., Ortvad, T. E., Rabøl, J., Holland, R. A., Tøttrup, A. P., & Wikelski, M. (2011). Juvenile songbirds compensate for displacement to oceanic islands during autumn migration. *PLoS ONE*, 6(3), e17903. https://doi.org/10.1371/journal.pone.0017903 — verified (Crossref; PubMed abstract checked; verifier: OpenAlex abstract says first-year birds can compensate 'in some circumstances', with species differences)
- [@thorup2020flying] Thorup, K., Vega, M. L., Snell, K. R. S., Lubkovskaia, R., Willemoes, M., Sjöberg, S., Sokolov, L. V., & Bulyuk, V. (2020). Flying on their own wings: Young and adult cuckoos respond similarly to long-distance displacement during migration. *Scientific Reports*, 10, 7698. https://doi.org/10.1038/s41598-020-64230-x — verified (Crossref; OpenAlex abstract checked; full author list confirmed via Crossref)
- [@toledo2020cognitive] Toledo, S., Shohami, D., Schiffner, I., Lourie, E., Orchan, Y., Bartan, Y., & Nathan, R. (2020). Cognitive map-based navigation in wild bats revealed by a new high-throughput tracking system. *Science*, 369(6500), 188–193. https://doi.org/10.1126/science.aax6904 — verified (Crossref; PubMed record and abstract checked)
- [@tsoar2011largescale] Tsoar, A., Nathan, R., Bartan, Y., Vyssotski, A., Dell'Omo, G., & Ulanovsky, N. (2011). Large-scale navigational map in a mammal. *Proceedings of the National Academy of Sciences*, 108(37), E718–E724. https://doi.org/10.1073/pnas.1107365108 — verified (Crossref; PubMed abstract checked; verifier: PubMed 21844350 confirms pages E718–E724)
- [@vancauter2013distinct] Van Cauter, T., Camon, J., Alvernhe, A., Elduayen, C., Sargolini, F., & Save, E. (2013). Distinct roles of medial and lateral entorhinal cortex in spatial cognition. *Cerebral Cortex*, 23(2), 451–459. https://doi.org/10.1093/cercor/bhs033 — verified (Crossref, online 2012, issue February 2013; PubMed abstract checked)
- [@vonsaintpaul1982geese] von Saint Paul, U. (1982). Do geese use path integration for walking home? In F. Papi & H. G. Wallraff (Eds.), *Avian Navigation* (Proceedings in Life Sciences, pp. 298–307). Springer. https://doi.org/10.1007/978-3-642-68616-0_30 — verified (Crossref; verifier: Springer chapter page confirms editors, pages and abstract; the abstract also reports that complete visual shielding en route prevented homeward orientation, so finding 1 and the table row were qualified)
- [@walcott1973effect] Walcott, C., & Schmidt-Koenig, K. (1973). The effect on pigeon homing of anesthesia during displacement. *The Auk*, 90(2), 281–286. https://digitalcommons.usf.edu/auk/vol90/iss2/4 — verified (no DOI or Crossref record; verifier: USF Digital Commons SORA record confirms authors, title, The Auk 90(2), 1973; only the opening paragraph was readable, so finding 5, C1 and the table row were narrowed; pass p90, 2026-12-07: pages 281–286 confirmed from the printed volume 90 index; the full text was still inaccessible, so the other details remain unconfirmed)
- [@wallraff2005avian] Wallraff, H. G. (2005). *Avian Navigation: Pigeon Homing as a Paradigm*. Springer. https://doi.org/10.1007/b137573 — verified (Crossref book record; verifier: Springer book page confirms Hans G. Wallraff, Springer 2005, XII + 229 pp., ISBN 978-3-540-22385-6; description: pigeons use an olfactory map in distant unfamiliar areas)
- [@wallraff2005beyond] Wallraff, H. G. (2005). Beyond familiar landmarks and integrated routes: Goal-oriented navigation by birds. *Connection Science*, 17(1–2), 91–106. https://doi.org/10.1080/09540090500138218 — verified (Crossref; OpenAlex abstract checked; verifier: the abstract says the adequacy of the term 'map' is discussed for both mechanisms, so internal debate 1 was narrowed)
- [@wang2002human] Wang, R. F., & Spelke, E. S. (2002). Human spatial representation: Insights from animals. *Trends in Cognitive Sciences*, 6(9), 376–382. https://doi.org/10.1016/S1364-6613(02)01961-7 — verified (Crossref; verifier: PubMed 12200179 abstract checked; the three systems, path integration, view-dependent place recognition and reorientation, confirmed via a 2025 review, PMC12116597)
- [@wehner1998navigation] Wehner, R. (1998). Navigation in context: Grand theories and basic mechanisms. *Journal of Avian Biology*, 29(4), 370–386. https://doi.org/10.2307/3677156 — verified (Crossref; pages 370–386 confirmed in Semantic Scholar; verifier read OpenAlex abstract)
- [@wei2015principle] Wei, X.-X., Prentice, J., & Balasubramanian, V. (2015). A principle of economy predicts the functional architecture of grid cells. *eLife*, 4, e08362. https://doi.org/10.7554/eLife.08362 — verified (Crossref; verifier read OpenAlex abstract)
- [@westeinde2024transforming] Westeinde, E. A., Kellogg, E., Dawson, P. M., Lu, J., Hamburg, L., Midler, B., Druckmann, S., & Wilson, R. I. (2024). Transforming a head direction signal into a goal-oriented steering command. *Nature*, 626(8000), 819–826. https://doi.org/10.1038/s41586-024-07039-2 — verified (Crossref, 8 authors; verifier read OpenAlex abstract)
- [@wikelski2015true] Wikelski, M., Arriero, E., Gagliardo, A., Holland, R. A., Huttunen, M. J., Juvaste, R., et al. (2015). True navigation in migrating gulls requires intact olfactory nerves. *Scientific Reports*, 5, 17061. https://doi.org/10.1038/srep17061 — verified (Crossref, 24 authors; verifier read the Europe PMC full text, PMC4657012; claim narrowed)
- [@wiltschko1978evidence] Wiltschko, R., & Wiltschko, W. (1978). Evidence for the use of magnetic outward-journey information in homing pigeons. *Naturwissenschaften*, 65(2), 112–113. https://doi.org/10.1007/BF00440557 — verified (Crossref; Springer page; full text paywalled, content via the 1982 and 1985 abstracts)
- [@wiltschko1982role] Wiltschko, W., & Wiltschko, R. (1982). The role of outward journey information in the orientation of homing pigeons. In F. Papi & H. G. Wallraff (Eds.), *Avian Navigation* (pp. 239–252). Springer. https://doi.org/10.1007/978-3-642-68616-0_24 — verified (Crossref, editors confirmed on the book record; Springer chapter abstract checked)
- [@wiltschko1985pigeon] Wiltschko, R., & Wiltschko, W. (1985). Pigeon homing: Change in navigational strategy during ontogeny. *Animal Behaviour*, 33(2), 583–590. https://doi.org/10.1016/S0003-3472(85)80082-8 — verified (Crossref; abstract checked via Consensus)
- [@wiltschko1999orientierungssystem] Wiltschko, R., & Wiltschko, W. (1999). Das Orientierungssystem der Vögel II. Heimfinden und Navigation. *Journal für Ornithologie*, 140(2), 129–164. https://doi.org/10.1007/BF01653595 — verified (Crossref; quoted phrases checked against the English summary on the Springer page)
- [@wiltschko2017homing] Wiltschko, W., & Wiltschko, R. (2017). Homing pigeons as a model for avian navigation? *Journal of Avian Biology*, 48(1), 66–74. https://doi.org/10.1111/jav.01270 — verified (Crossref; OpenAlex abstract checked)
- [@winter2015disruption] Winter, S. S., Clark, B. J., & Taube, J. S. (2015). Disruption of the head direction cell network impairs the parahippocampal grid cell signal. *Science*, 347(6224), 870–874. https://doi.org/10.1126/science.1259591 — verified (Crossref; verifier read OpenAlex abstract)
- [@wynn2020natal] Wynn, J., Padget, O., Mouritsen, H., Perrins, C., & Guilford, T. (2020). Natal imprinting to the Earth's magnetic field in a pelagic seabird. *Current Biology*, 30(14), 2869–2873.e2. https://doi.org/10.1016/j.cub.2020.05.039 — verified (Crossref; PubMed abstract checked, PMID 32559442)
- [@yartsev2011grid] Yartsev, M. M., Witter, M. P., & Ulanovsky, N. (2011). Grid cells without theta oscillations in the entorhinal cortex of bats. *Nature*, 479(7371), 103–107. https://doi.org/10.1038/nature10583 — verified (Crossref; PubMed abstract checked, PMID 22051680)
- [@yartsev2012reply] Yartsev, M. M., Witter, M. P., & Ulanovsky, N. (2012). Yartsev et al. reply. *Nature*, 488(7409), E2. https://doi.org/10.1038/nature11277 — verified (pass p90, 2026-12-07; record in 14_vertebrate_navigation_birds_hippocampal_p90.json; Crossref and OpenAlex; abstract checked on the Nature page, full text not read)
- [@yartsev2013representation] Yartsev, M. M., & Ulanovsky, N. (2013). Representation of three-dimensional space in the hippocampus of flying bats. *Science*, 340(6130), 367–372. https://doi.org/10.1126/science.1235338 — verified (pass p91, 2026-12-07, Round 2 item S02; record in 14_vertebrate_navigation_birds_hippocampal_p91.json; Crossref, PubMed 23599496; full text read)
- [@yoon2013specific] Yoon, K., Buice, M. A., Barry, C., Hayman, R., Burgess, N., & Fiete, I. R. (2013). Specific evidence of low-dimensional continuous attractor dynamics in grid cells. *Nature Neuroscience*, 16(8), 1077–1084. https://doi.org/10.1038/nn.3450 — verified (Crossref; PubMed abstract checked, PMID 23852111)
