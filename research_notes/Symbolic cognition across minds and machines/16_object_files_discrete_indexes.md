---
id: "16"
slug: object_files_discrete_indexes
title: "Object files as discrete indexes across species: core object systems in animals, the index without its features in infants, slot-like capacity limits and relational complexity"
cluster: D
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, alphaXiv, Crossref, OpenAlex]
queries: ["object permanence orangutans chimpanzees children Call", "object permanence psittacine birds", "partly occluded objects young chicks", "intuitive physical reasoning occluded objects inexperienced chicks", "newborn chickens invariant object representations", "self-propelled causal agency newly hatched chicks", "core knowledge object number geometry comparative neural", "spontaneous number representation semi-free-ranging rhesus", "salamanders go for more", "two numerical systems humans guppies", "arithmetic in newborn chicks", "singular plural sets rhesus monkeys", "rhesus addition large numbers", "object individuation property kind rhesus", "kind representations absence of language rhesus", "ape metaphysics object individuation", "what do infants remember when they forget", "conceptually rich perceptually sparse infants", "manual search object individuation infancy", "dissociable neural mechanisms VSTM inferior IPS", "capacity limit VSTM posterior parietal", "gamma occluded objects infant brain", "capacity of visual working memory features conjunctions", "discrete fixed-resolution representations", "object features fail independently", "real-world objects not holistic visual working memory", "changing concepts of working memory", "relational complexity processing capacity", "how many variables can humans process", "number detectors deep network object recognition", "visual number sense untrained networks", "intuitive physics deep learning developmental psychology", "invisible displacement critical review", "Hauser Office of Research Integrity findings 2012", "content-independent pointer working memory", "item limits visual working memory guessing", "object individuation chicks property kind", "object permanence newborn chicks opposing evidence", "number-selective units critique sample size", "apes object indexing quantities", "baboons analog quantity", "recent object permanence animals violation of expectation"]
related_topics: ["04", "05", "06", "08", "13", "14", "15", "17", "18", "19", "20", "21"]
---

# Object files as discrete indexes across species

## Scope

This note fills a gap left by notes 04 and 05. It covers object permanence, object
individuation and the small-set object-tracking limit in non-human animals (primates,
birds, fish and amphibians), and then uses the object-file architecture as a test case for
discrete indexes plus binding. Three lines of evidence are treated:

1. the paradigm in which an index survives the loss of its features (infants and adults);
2. the implementational level of object indexing [Marr:I] (parietal cortex in humans,
   prefrontal and parietal cortex in monkeys, nidopallium in crows and chicks, infant
   EEG and fNIRS);
3. behavioural diagnostics of discreteness as such (fixed-capacity slots, all-or-none
   loss, independent loss of features, ratio-independent set-size limits), including the
   continuous-resource challenge and the slot camp's replies.

The capacity-limit analysis is then extended to role-filler binding through Halford's
relational-complexity theory. Machine counterparts appear only as targets (charter §4.1).

Left to other notes: the infant core-knowledge literature in general, including the
original Xu-Carey individuation studies and the two-system model (05); animal number,
relations and logic in general, including number-space mapping and the ANS (04);
bootstrapping and the role of language (06; 21); neural implementation of variables and
memory in general (08); the iconic-versus-discursive format debate in general (13);
direct tests of symbols and role structure in animals, including relational matching and
analogy (17); dissociation evidence for modularity (18); counter-evidence in general (20).

Framing note (charter §4.1). Several papers cited here pair a representational result with
a probabilistic or resource-allocation model (for example Fougnie & Alvarez 2011's
"probabilistic feature-store model"; the variable-precision and signal-detection models of
working memory). Only the representational and behavioural results are reported. The
continuous-resource view enters as a challenge to discreteness under the honesty clause
(charter §4.2), together with the slot camp's replies; it is not offered as an explanation.

Hauser-lab caution. Several primate studies cited here were co-authored by Marc Hauser. In
2012 the US Office of Research Integrity (ORI) found that Hauser engaged in research
misconduct. The notice names: the 2002 tamarin rule-learning paper in *Cognition*
(retracted 2010); a manuscript later published in *Cognition* in 2007 (problems corrected
before publication); a 2007 *Proceedings of the Royal Society B* paper (replicated 2011);
a 2007 *Science* paper (replicated 2011); and three unpublished experiments
[@ori2012findings]. **None of the Hauser co-authored papers cited in this note
(hauser2000spontaneous, hauser2003spontaneous, uller2001spontaneous, santos2002object,
flombaum2005rhesus, barner2008evidence, feigenson2002representations) is among the works
named in the ORI notice.** They are still flagged, because independent replications of
the semi-free-ranging rhesus paradigms are scarce (see Challenges 3).

## Key findings

### A. Object permanence and individuation in non-human animals (KQ1)

1. Juvenile and adult orangutans (n = 5), chimpanzees (n = 7) and 19- and 26-month-old
   children (n = 24) given visible and invisible displacements of a reward performed at
   comparable levels, solving every problem except invisible non-adjacent double
   displacements, which Call attributes to response bias and inhibition rather than to a
   representational limit. [Marr:C] [Evidence:comparative] [@call2001object]
2. In a six-task series (delayed response, inhibition test, A-not-B, rotations,
   transpositions, object permanence), 24 great apes of four species and 24 30-month-old children performed at
   comparable levels; apes beat children on transpositions, and non-adjacent trials and
   rotations were hard for all. [Marr:C] [Evidence:comparative] [@barth2006tracking]
3. Pepperberg and Funk tested an African grey parrot, an Illiger mini macaw, a budgerigar
   and a cockatiel on Piagetian object-permanence scales and reported Stage 6 (invisible
   displacement) competence in psittacines; Pepperberg later defended the grey parrot
   results against charges of cueing and associative solution. The per-species breakdown
   could not be confirmed from an abstract. [Marr:C] [Evidence:comparative]
   [@pepperberg1990object; @pepperberg2015reply]
4. Hand-raised corvids reach full Stage 6: all Eurasian jays tested (n = 9) with no A-not-B
   errors [@zucca2007piagetian]; young carrion crows (n = 6), longitudinally, with one task
   exception [@hoffmann2011ontogeny]; magpies reach Stages 4-5 before independence but
   Stage 6 evidence was ambiguous [@pollok2000development]; rooks show marked individual
   differences [@cornero2024object]. Half of six oriental pied hornbills reached Stage 6 and
   half Stage 5 [@yao2024oriental]. [Marr:C] [Evidence:comparative]
5. Jaakkola's critical review concluded that many invisible-displacement studies were not
   blinded, did not control for low-level associative strategies, or could be solved by a
   simple attentional mechanism, and that once these are controlled, evidence for
   understanding invisible displacement "remains only for great apes". [Marr:C]
   [Evidence:review] [@jaakkola2014animals]
6. Dogs pass invisible-displacement tasks only when the displacement device ends adjacent to
   the target box, which suggests a simple associative rule ("search near the device")
   rather than a representation of the object's trajectory; 18- and 24-month-old children
   show no adjacency effect. [Marr:A] [Evidence:comparative] [@collierbaker2004dogs] In
   eye-tracking violation-of-expectation (VOE) tests, dogs looked longer (and showed larger
   pupils) when an object failed to reappear from behind a screen that could not hide it,
   and violations increased exploration of the object. [Marr:C] [Evidence:comparative]
   [@volter2023dogs]
7. Chicks reared singly with a red cardboard triangle (their imprinting object) chose, on
   day 3, complete or partly occluded versions of it over its separated fragments, and
   chicks reared with a partly occluded triangle chose a complete triangle over a
   fragmented one: amodal completion without prior experience of occlusion or of the
   complete object.
   [Marr:A] [Evidence:comparative] [@regolin1995perception]
8. Chicks whose imprinting object disappeared behind one of two screens chose the screen
   whose slant, height or width was compatible with the object being hidden behind it, and
   preventing prior contact with the object did not change this.
   [Marr:C] [Evidence:comparative] [@chiandetti2011intuitive]
9. In automated controlled rearing, object permanence in newborn chicks developed within a
   few days even in worlds with no occlusion events, but failed to develop when objects
   moved on spatiotemporally discontinuous paths [@prasad2019using]. A later preprint from
   the same lab (with Spelke and Ullman) reports that chicks reared in a world where
   objects "teleported" while out of view (thousands of violations, no non-violations)
   still behaved as if object permanence held, and concludes that it develops prenatally
   and resists contrary evidence [@wood2024object] (preprint). [Marr:C]
   [Evidence:comparative]
10. Eight-day-old chicks responded differently to violations of an object's presence and of
    its absence, with a sex-dependent left-eye bias (an avian novelty signature) for
    violations of absence that controls attributed neither to perceptual mismatch nor to representing the
    object elsewhere. [Marr:A] [Evidence:comparative] [@szabo2022young]
11. Newborn chicks whose only visual object experience in the first week of life was one
    virtual object rotating through a 60° viewpoint range recognised it from novel
    viewpoints in the second week [@wood2013newborn] [corrected by verifier], and later
    from a single view (one-shot) [@wood2020oneshot]; chicks reared with one object whose two faces were
    a purple circle and a yellow triangle distinguished it from a purple triangle/yellow
    circle object, binding colour and shape at the onset of visual experience
    [@wood2014newly]. [Marr:A] [Evidence:comparative]
12. Visually naive chicks preferred to approach objects whose motion was self-produced over
    objects set in motion by contact, a predisposition for detecting animate agents
    [@mascalzoni2010innate]; Rosa-Salva and colleagues review this and related animacy
    predispositions as a developmental model of the social brain [@rosasalva2015roots].
    [Marr:C] [Evidence:comparative]
13. Vallortigara's review argues that core-knowledge systems for objects (including occluded
    objects and solidity), number and geometry are found in animals reared with no or very
    reduced experience, so that they can be studied comparatively and have a nativist
    foundation. [Marr:C] [Evidence:review] [@vallortigara2012core; @versace2018priors]
14. Three-day-old chicks individuate objects by colour, shape or size: they approached the
    location where two different objects had been hidden rather than the location where one
    object had been shown twice, with number of events per location equated and a
    preference for variety ruled out [@fontanari2011object]. Two-day-old chicks also
    individuate by kind (a food item vs a social attractor), although the authors note that
    property differences cannot be fully excluded [@fontanari2014use].
    [Marr:A] [Evidence:comparative]
15. In the "tunnel effect", rhesus monkeys that saw a lemon roll behind an occluder and a
    kiwi emerge on the same smooth trajectory searched only behind the second occluder (one
    object that changed), but searched behind both when a pause broke spatiotemporal
    continuity: spatiotemporal information overrides feature differences in assigning
    identity, as in adult object files. [Marr:A] [Evidence:comparative]
    [@flombaum2004dynamic] Free-ranging rhesus monkeys also spontaneously bind features to
    individuate objects across time and occlusion [@cheries2006units].
16. In two macaques trained only to fixate, a small subpopulation of inferior temporal
    neurons (64 cells, about 8% of those recorded) produced larger "surprise" responses
    when a different object emerged from an occluder than the one that went behind it, or
    larger "match" responses when the same object re-emerged, and match neurons reinstated
    object-selective delay activity just before the object emerged. Significant effects
    occurred in about 4% of neuron-object pairs, close to the 5% expected by chance,
    although their split into surprise and match effects departed from chance; the authors
    describe "potential signals" of object permanence. [Marr:I]
    [Evidence:neurophysiological] [@puneeth2016neural] [corrected by verifier]

### B. The small-set object-tracking signature across species (KQ2)

17. In over 200 semi-free-ranging rhesus monkeys watching apple slices placed one at a time into
    two opaque containers, subjects chose the larger set for 1 vs 2, 2 vs 3, 3 vs 4 and
    3 vs 5, but failed 4 vs 5, 4 vs 6, 4 vs 8 and 3 vs 8; controls ruled out placement time
    and volume. Failure at 4 vs 8, a 1:2 ratio, is the object-tracking (set-size) signature,
    not the ratio signature of approximate magnitudes. [Marr:A] [Evidence:comparative]
    [@hauser2000spontaneous] (Hauser-lab caution; not implicated)
18. In VOE tests with eggplants placed behind a screen, rhesus macaques looked longer at
    impossible outcomes for 1+1, 1 small + 1 small, 2+1 = 2 or 3 and 2+1 = 3 or 4, and failed
    with 2+1+1 and 1+1+1; the authors argue that object-file representations explain the
    pattern better than perceptual, continuous-extent or analog-magnitude representations.
    [Marr:A] [Evidence:comparative] [@hauser2003spontaneous] Cotton-top tamarins likewise
    expect exactly two objects after 1+1 [@uller2001spontaneous]. (Hauser-lab caution; not
    implicated)
19. Red-backed salamanders spontaneously "go for more" live prey in the forced-choice method
    used with infants and monkeys [@uller2003salamanders]; a later paper co-authored by
    Uller summarises the study as success with 1 vs 2 and 2 vs 3 live fruit flies but
    failure with 3 vs 4 and 4 vs 6 (the same ratio as 2 vs 3), and notes that fly movement
    and other variables that co-vary with number were not controlled
    [@krusche2010quantity] [corrected by verifier]. With larger sets, two other
    plethodontid species (*Plethodon shermani* and *P. metcalfi*) chose 8 vs 16 live
    crickets (or videos of them) but not 8 vs 12, and failed 8 vs 16 with computer-animated
    stimuli, implicating prey movement as the dominant cue; the authors read the results as
    consistent with analogue-magnitude representation [@krusche2010quantity] [corrected by verifier].
    [Marr:A] [Evidence:comparative]
20. Undergraduates and guppies tested on the same numerical ratios showed ratio-independent
    performance for numbers 1-4 and ratio-dependent performance for larger numbers, which
    the authors take as two distinct systems shared by humans and fish.
    [Marr:A] [Evidence:comparative] [@agrillo2012evidence; @agrillo2018understanding]
21. Trained chicks discriminated 1 vs 2 and 2 vs 3 with spatial distribution, contour length
    and surface area equated (including under partial occlusion), but not 3 vs 4, 4 vs 5 or
    4 vs 6 [@rugani2008discrimination]. Chicks reared with five objects spontaneously
    approached the screen hiding the larger of two sets (3 vs 2) and tracked one-by-one
    transfers between screens, solving successive additions and subtractions
    [@rugani2009arithmetic]. [Marr:A] [Evidence:comparative]
22. With a different procedure, chicks discriminated 2 vs 3, 2 vs 8, 6 vs 9, 8 vs 14, 4 vs 6
    and 4 vs 8, which the authors take to support a single analog system, with presentation
    mode (attention to the whole collection) selecting that system.
    [Marr:A] [Evidence:comparative] [@rugani2014small]
23. Under conditions designed not to elicit approximate-magnitude or one-to-one comparison,
    rhesus monkeys chose 1 vs 2 and 1 vs 5 but not 2 vs 3, 2 vs 4 or 2 vs 5, which Barner and
    colleagues interpret as a non-linguistic singular-plural set distinction.
    [Marr:A] [Evidence:comparative] [@barner2008evidence] (Hauser-lab caution; not
    implicated) Human infants, by contrast, fail 1 vs 4 in manual search [@feigenson2005limits],
    and toddlers still fail it at 18 and 20 months, succeeding at 22-24 months when
    they begin producing plural nouns [@barner2007relation]. [Marr:A] [Evidence:developmental]
24. Rhesus monkeys spontaneously compute addition over large numbers, as opposed to
    continuous extent, with performance limited by ratio rather than absolute difference.
    [Marr:A] [Evidence:comparative] [@flombaum2005rhesus] (Hauser-lab caution; not
    implicated)
25. In contrast to the set-size signature, rhesus monkeys trained on ordinal comparison
    extended a rule learned on 1-9 to 10-30 with ratio-controlled accuracy and latency
    throughout, with no small-number discontinuity [@cantlon2006shared]; great apes judging
    up to 10 items showed no breakdown at particular quantities, ratio being the best
    predictor [@hanus2007discrete]; experiment-naive olive baboons discriminated small,
    large and small-vs-large pairs above chance with ratio-dependent accuracy, even on first
    exposure [@barnard2013inherently]; and great apes in an infant-style design showed
    ratio-dependent performance and no object-file signature for either objects or
    non-cohesive substances [@cacchione2014phylogenetic].
    [Marr:A] [Evidence:comparative]
26. Number-selective neurons are present in the caudal nidopallium of young chicks and
    resemble those in adult birds and in primate prefrontal cortex.
    [Marr:I] [Evidence:neurophysiological] [@kobylkov2022number]

### C. Kind-based individuation without language (KQ3)

27. In a reaching paradigm adapted from infant studies, adult semi-free-ranging rhesus macaques
    used both spatiotemporal and property/kind information to individuate food objects, like
    12-month-olds; a fourth experiment showed they used colour but not shape.
    [Marr:A] [Evidence:comparative] [@santos2002object] (Hauser-lab caution; not
    implicated)
28. Rhesus monkeys individuated different kinds of objects even when perceptual properties
    were held constant, which the authors call the best evidence to date that language is
    not necessary to represent kinds, while discussing possible associative alternatives.
    [Marr:A] [Evidence:comparative] [@phillips2007evidence] Monkeys also expected a fruit
    disguised by a different fruit's exterior to have the inside of its original kind
    [@phillips2010essentialism].
29. In a refined manual-search design, three great-ape species reached again more often
    after seeing two objects placed but finding one (spatiotemporal individuation), and
    after finding an object of a different kind from the one placed (property/kind
    individuation). Mendes and colleagues conclude that property/kind individuation is
    neither uniquely human nor language-dependent, but leave open whether it requires
    sortals "as human linguistic thinkers use them". [Marr:A] [Evidence:comparative]
    [@mendes2008ape] Apes failed shape-based food individuation unless given prior
    experience with shape differences, which the authors read as a performance rather than
    a competence limit [@mendes2011primates].
30. Xu and Carey proposed that 10-month-olds use only spatiotemporal evidence to individuate
    and that kind-based individuation emerges near 12 months, possibly with the
    comprehension of kind labels (see 05) [@xu1996infants; @xu1999infants; @xu2007sortal].
    A manual-search study from the same group converged: given only property or kind
    information, 12-month-olds but not 10-month-olds searched for a second object, a pattern
    the authors read as a developmental change independent of executive function and
    possibly the emergence of kind representations. [Marr:A] [Evidence:developmental]
    [@vandewalle2000bases]
31. Twelve-month-olds' event-related potentials show that familiar non-verbal category
    knowledge suppresses detection of within-category changes to occluded objects, which
    the authors take to show that it is category knowledge, not language, that determines
    what is packed into object representations. [Marr:A/I] [Evidence:neurophysiological]
    [@pomiechowska2021nonverbal] Ten-month-olds infer two objects behind a screen when two
    different functions are communicatively demonstrated on objects emerging one at a time
    [@futo2010communicative]. [Marr:A] [Evidence:developmental]

### D. Object files as variables: the index without its features (KQ4)

32. Object files and FINSTs were introduced as discrete indexes that pick out and track
    individuals by spatiotemporal continuity, with features bound to and updated within
    each file [@kahneman1992reviewing; @pylyshyn1989role; @pylyshyn2001visual;
    @scholl2001objects]. Adults track about four to five targets among identical
    distractors [@pylyshyn1988tracking], including through occlusion
    [@scholl1999tracking]. Leslie and colleagues applied the index idea to infants,
    separating individuation (assigning an index) from identification (using bound
    features) [@leslie1998indexing]. [Marr:A] [Evidence:theoretical]
33. Six-month-olds who saw a disc and a triangle hidden one at a time behind separate screens
    did not notice when the first-hidden object changed shape, but were surprised when it
    vanished: they kept an object representation without its features. Kibbe and Leslie
    state that at six months infants can track up to three hidden objects but remember the
    featural identity of only one. [Marr:A] [Evidence:developmental] [@kibbe2011infants]
34. Káldy and Leslie found that 9-month-olds use shape (not colour) to identify two objects
    tracked behind separate screens while their locations switch [@kaldy2003identification],
    whereas 6.5-month-olds can store only one object with bound shape when another hiding
    intervenes ("a memory span of one") [@kaldy2005memory]. Four-month-olds keep either
    identity or location across a brief occlusion, but not the binding of the two
    [@mareschal2003what]. [Marr:A] [Evidence:developmental]
35. Nine-month-olds' memory for the shape of a probed object fails when it is one of three
    hidden objects but not one of two; 12-month-olds succeed. Kibbe and Leslie conclude that
    infant working memory "supports a small number of featureless object representations
    that index the current locations of objects", to which features can be bound only at
    substantial cost. [Marr:A] [Evidence:developmental] [@kibbe2013object]
36. When a humanlike doll and a ball were hidden, 6-month-olds remembered the categorical
    identity of the first-hidden object but not its perceptual identity: an index can carry
    conceptual content without perceptual features. [Marr:A] [Evidence:developmental]
    [@kibbe2019conceptually]
37. Over capacity, infants fail catastrophically: they discriminate 1 vs 2, 2 vs 3 and
    1 vs 3 hidden objects but not 1 vs 4, in two paradigms (manual search and cracker
    choice), and Feigenson and Carey conclude that infants failed to represent 4 as
    "exactly 4", "approximately 4", "3" or even "a plurality" [@feigenson2005limits;
    @feigenson2003tracking; @feigenson2002representations]. Thirteen-month-olds who see four
    *contrasting* objects hidden, by contrast, keep searching after retrieving two, but not
    after retrieving three, which Zosh and Feigenson read as heterogeneity preventing
    catastrophic forgetting (infants remember up to, not beyond, their capacity) rather than
    expanding capacity [@zosh2015array] [corrected by verifier]. [Marr:A]
    [Evidence:developmental]
38. Visual short-term memory capacity, measured by preference for changing over unchanging
    streams of coloured squares (4- to 13-month-olds), rises from one item in the youngest
    infants to up to four in older infants [@rosssheehy2003development]; colour-location binding appears between 6.5
    and 7.5 months [@oakes2006rapid]. [Marr:A] [Evidence:developmental]
39. Carey and Xu argue that the object-tracking system is one ingredient in the infant's
    object concept but that kind sortals go beyond it; Stavans and colleagues model
    individuation as the joint product of an object-file system and a physical-reasoning
    system; testing that two-system model, Lin and colleagues found that priming the
    object-file system (with object arrays or novel labels) let 7- to 13-month-olds detect
    core violations involving an as-yet-unidentified feature in containment, tube and support
    events earlier than they normally would [corrected by verifier]. [Marr:A]
    [Evidence:theoretical; developmental]
    [@carey2001infants; @stavans2019catastrophic; @lin2021objectfile]

### E. Implementation of object indexing (KQ4, [Marr:I])

40. fMRI: activity in inferior intraparietal sulcus (IPS) is fixed at about four objects at
    different locations regardless of object complexity, whereas superior IPS and lateral
    occipital complex track a variable number that falls as complexity rises, during both
    encoding and maintenance [@xu2006dissociable]. Xu and Chun's "neural object-file theory"
    assigns individuation (selecting about four objects by location) to inferior IPS and
    identification (encoding details) to superior IPS and higher visual areas
    [@xu2009selecting]. [Marr:I] [Evidence:neuroimaging]
41. Posterior parietal activity is tightly correlated with the limited amount of scene
    information stored in visual short-term memory [@todd2004capacity], and a lateralised
    event-related component, the contralateral delay activity (CDA), rises with the number
    of objects held and reaches an asymptote that predicts individual capacity
    [@vogel2004neural]. The same posterior parietal voxels reflect task-specific capacity
    limits in both working memory and enumeration [@knops2014shared], and subitizing range
    tracks the capacity for visuo-spatial object individuation [@piazza2011subitizing].
    [Marr:I] [Evidence:neuroimaging; neurophysiological]
42. Multivariate EEG signals track the number of individuated items stored and generalise
    across the type and number of features stored per item, which Thyer and colleagues take
    as a capacity-limited, content-independent pointer system [@thyer2022storage]. Splitting
    objects into independently moving parts invalidates the stored pointers even when the
    task-relevant feature is untouched [@balaban2019neural], and CDA indexes object storage
    as distinct from sustained spatial attention [@hakim2019dissecting].
    [Marr:A/I] [Evidence:neurophysiological] (Linking inference: an EEG load signal that is
    invariant to content but sensitive to the number of individuals is what a set of bare
    pointers predicts.)
43. In monkeys recorded in parietal and frontal cortex, the left and right visual hemifields
    have independent capacities (discrete resources), while within a hemifield information
    about each remembered object falls as objects are added (shared resource); the authors
    call this "discrete, slot-like resources, each containing limited pools of neural
    information" [@buschman2011neural]. Two carrion crows tested behaviourally on a
    change-localisation task modelled on the monkey study had a capacity of about four items,
    with largely independent hemifield capacities
    [@balakhonov2017crows] [corrected by verifier], and the crow nidopallium caudolaterale
    shows load effects "virtually identical" to monkey prefrontal cortex [@hahn2021working].
    [Marr:A/I] [Evidence:neurophysiological; comparative]
44. Six-month-olds show a burst of gamma-band EEG over temporal cortex during occlusion and
    when an object is expected to reappear [@kaufman2003representing]; right temporal
    oscillatory activity occurs only after a disappearance consistent with occlusion and
    continued existence [@kaufman2005oscillatory]. Gamma activity is greater when two rather
    than one object are held during occlusion (6-8 months) [@leung2016oscillatory]; binding
    related 40-Hz activity appears near 8 months [@csibra2000gamma].
    [Marr:I] [Evidence:neurophysiological]
45. fNIRS: in 6.5-month-olds, temporal cortex responds to featural-difference but not to
    spatiotemporal-discontinuity events, while visual cortex responds to both, which the
    authors read as early functional specialisation of temporal (ventral-stream) cortex;
    parietal cortex was not recorded [@wilcox2009hemodynamic]. Wilcox and Biondi's review
    adds that posterior parietal (dorsal) cortex is active during shape-difference events
    in infants aged 6 months and younger, which complicates a simple "where" versus
    "what" split [@wilcox2015object] [corrected by verifier].
    [Marr:I] [Evidence:neuroimaging]

### F. Diagnostics of discreteness in working memory (KQ5)

46. Change-detection capacity is about four colours or orientations; observers retained both
    colour and orientation of four objects, and four-feature conjunctions as well as
    single features, which Luck and Vogel took to show storage of integrated objects
    [@luck1997capacity]. The strong form (two colours per object at no cost) did not
    replicate: same-dimension features compete for capacity, whereas features from
    different dimensions can be stored in parallel [@wheeler2002binding; @olson2002visual;
    @xu2002limitations; @delvenne2004visual]. Olson and Jiang, however, found that although
    conjoining features from different dimensions helped, conjoined objects were still
    remembered worse than single-feature objects once feature heterogeneity was controlled,
    and proposed a "weak-object" hypothesis in which both the number of objects and their
    feature composition limit capacity [@olson2002visual] [corrected by verifier].
    [Marr:A] [Evidence:behavioural]
47. With independent measures of capacity and resolution, observers shown more than a few
    objects stored a high-resolution representation of a subset and "no information about
    the others", with resolution varying over a narrow range [@zhang2008discrete].
    Memories survive several seconds with little loss of precision but can "terminate
    suddenly and completely" [@zhang2009sudden]. Change-detection ROCs are straight lines of
    slope 1, the signature of all-or-none representations [@rouder2008assessment].
    [Marr:A] [Evidence:behavioural]
48. In whole report of six items, error distributions for about three were best fit by a
    parameter-free guessing model, and self-reported guesses tracked the estimated guess rate
    [@adam2017clear]. With a "clock-hand" stimulus for which guesses produce a banded
    pattern that low-precision memories cannot, guessing was confirmed and again matched
    self-reports [@ngiam2023distinguishing]. Once stimulus-specific precision (the oblique
    effect) is modelled, a discrete-capacity model fits better than a variable-precision
    model [@pratte2017accounting]. [Marr:A] [Evidence:behavioural]
49. Capacity estimates fall with object complexity, but the fall correlates r = .97 with
    sample-test similarity; with low similarity, the most complex objects give the same
    capacity as the simplest [@awh2007visual; cf. @alvarez2004capacity]. CDA amplitude tracks
    the number of objects regardless of their number of features, even for colour-colour
    conjunctions [@luria2011shape]; behaviourally, both feature load and object number
    constrain capacity [@hardman2015remembering]. [Marr:A/I] [Evidence:behavioural;
    neurophysiological]
50. Features of one object fail independently: when one feature of an object was entirely
    forgotten, the other was often reported, with less independence for jointly coded
    dimensions [@fougnie2011object]; colour and orientation errors are independent even for
    six-item arrays, with independent misbinding, which Bays and colleagues read as
    inconsistent with an upper limit on the number of objects held and as support for a
    shared-resource model [@bays2011storage] [corrected by verifier]; for real-world objects,
    state and exemplar information are recalled well alone but bound poorly, with swap
    errors [@markov2021realworld]; after longer delays state and exemplar are forgotten
    separately [@brady2013realworld], and they are stored independently in long-term
    memory [@utochkin2020independent]. Orientation and colour draw
    on independent resource pools [@shin2017visual]. [Marr:A] [Evidence:behavioural]
51. Cross-species change detection: pigeons have lower capacity and higher lapse rates than
    humans but conform to the same performance model [@gibson2011qualitative]; rhesus
    monkey data were fit by a one-item fixed-capacity model, although Elmore and colleagues
    argue for a continuous resource [@elmore2011visual]. [Marr:A] [Evidence:comparative]
52. Brady, Konkle and Alvarez argue that capacity cannot be stated as a count of items
    without specifying the structure of the stored representation (hierarchical, ensemble
    and feature-level information). [Marr:A] [Evidence:review] [@brady2011review]

### G. Capacity-limited binding beyond objects (KQ6)

53. Halford, Wilson and Phillips define processing capacity by relational complexity: the
    number of related dimensions (arguments) that must be processed in parallel. A unary
    relation has one argument, a binary relation two, and so on; adults have a soft limit
    of one quaternary relation, and more complex concepts are handled by segmentation or
    conceptual chunking at the cost of making some relational information inaccessible.
    The authors claim the metric distinguishes the capacities of "higher species" and
    rises with age. [Marr:C/A] [Evidence:theoretical] [@halford1998processing]
54. Asked to interpret graphed statistical interactions, adults' accuracy and speed fell
    from three-way to four-way interactions and were at chance for five-way, so a structure
    on four variables is at the limit of human processing capacity.
    [Marr:A] [Evidence:behavioural] [@halford2005variables]
55. In children aged 3-8, ternary items in six domains (transitivity, hierarchical
    classification, class inclusion, cardinality, relative clauses, hypothesis testing)
    were harder than matched binary items, formed a separate complexity class, loaded on a
    single factor, and were processed at a median age of five.
    [Marr:A] [Evidence:developmental] [@andrews2002cognitive]
56. Halford, Cowan and Andrews propose that working-memory item limits and reasoning
    complexity limits share a basis in the limited ability to form and preserve bindings
    between elements [@halford2007separating; @cowan2001magical]; Halford and colleagues
    later describe relational knowledge as the most recently evolved and slowest-developing
    cognitive process, important for symbolic processes [@halford2010relational].
    [Marr:C] [Evidence:review]
57. Prefrontal patients show a selective, catastrophic deficit in integrating relations in
    deductive and inductive tasks, with a double dissociation from anterior temporal
    patients [@waltz1999system]; parametric increases in relational complexity selectively
    recruit anterior left prefrontal cortex, distinct from general difficulty
    [@kroger2002recruitment]. [Marr:I] [Evidence:lesion; neuroimaging]
58. LISA implements role-filler binding by temporal synchrony in a symbolic-connectionist
    architecture [@hummel1997distributed; @hummel2003symbolic], and DORA extends it to the
    discovery of relational predicates [@doumas2008theory]; these are implementational
    theories of symbolic binding in the sense allowed by charter §4.1.
    [Marr:A/I] [Evidence:computational]

### H. Machine counterparts, as targets only (KQ7)

59. Target: units tuned to numerosity, with Weber-law discrimination, were reported to
    emerge in a deep network trained only for object recognition [@nasr2019number] and in
    randomly initialised, untrained networks [@kim2021visual]. Reply: Zhang and Wu argue
    that the statistical test used to identify number units is invalid because the image
    sample is tiny relative to the number of units, so that the same procedure would find
    "number neurons" in randomly initialised networks that are not trained at all; they
    describe their findings on networks trained explicitly on numerosity as mixed: such
    networks still had difficulty acquiring an abstract concept of number, but were more
    robust to distribution shift for small numbers than for large ones (NeurIPS 2020)
    [@zhang2020numerosity] [corrected by verifier].
    [Marr:A] [Evidence:computational]
60. Target: PLATO, a deep-learning model trained on video, showed VOE effects on probes of
    object persistence, solidity, continuity, unchangeableness and directional inertia, and
    the authors report that its learning "depends critically on object-level
    representations": object-agnostic "flat" baselines showed severely diminished or absent
    effects. PLATO did not learn to segment or track objects: ground-truth segmentation
    masks supplied both the objects and their correspondence across frames
    [@piloto2022intuitive] [corrected by verifier].
    [Marr:A] [Evidence:computational]
61. Target: deep networks given the same impoverished "visual diet" as controlled-reared
    chicks develop comparable view-invariant recognition [@pandey2024parallel].
    [Marr:A] [Evidence:computational]

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|---|---|---|---|---|---|---|---|
| call2001object | Visible/invisible displacement, 3 containers | Orangutans, chimpanzees, children 19-26 mo | Single, double adjacent, double non-adjacent displacements | All species comparable; fail only invisible non-adjacent | Tracking a hidden object's location through a container (index updated by inference) | C | replicated (barth2006tracking) |
| pepperberg1990object | Piagetian scale | 4 psittacine species | Uzgiris-Hunt tasks | Stage 6 reported in parrots | Object permanence not limited to mammals | C | contested (jaakkola2014animals; reply pepperberg2015reply) |
| jaakkola2014animals | Critical review | Many species | Blinding, associative controls | Robust invisible displacement only in great apes | Most animal Stage 6 claims under-controlled | C | review |
| collierbaker2004dogs | Invisible displacement with controls | Dogs; children 18-24 mo | Device adjacent vs non-adjacent to target | Dogs succeed only when adjacent | Associative rule, not trajectory representation, in dogs | A | single study |
| regolin1995perception | Imprinting choice | Chicks, day 3 | Occluded vs fragmented triangle | Prefer occluded/complete | Amodal completion without experience | A | replicated (Vallortigara lab) |
| chiandetti2011intuitive | Imprinting search | Chicks reared with an imprinting object; no prior experience of the test screens [corrected by verifier] | Screen slant/height/width compatible with hidden object | Choose compatible screen | Hidden object represented with size and solidity | C | single study |
| prasad2019using / wood2024object | Automated controlled rearing | Newborn chicks | No occlusion; discontinuous paths; teleporting objects | Permanence despite no occlusion; failed with non-smooth objects (2019); robust to teleporting (2024 preprint) | Whether object persistence is learned or prior | C | contested (within-lab tension) |
| wood2014newly | Controlled rearing | Newborn chicks | One object with colour-shape conjunctions | Distinguish conjunction-swapped object | Feature binding at onset of vision | A | single study |
| fontanari2011object | Approach larger set after hidden events | Chicks, day 3 | Two different objects vs one object shown twice | Approach two different objects | Property-based individuation without language | A | replicated (fontanari2014use, kind) |
| flombaum2004dynamic | Tunnel effect, manual search | Rhesus | Smooth vs interrupted trajectory with kind change | Spatiotemporal continuity overrides kind | Spatiotemporal priority of index | A | single study |
| puneeth2016neural | Single-unit, occlusion | Rhesus (untrained) | Same vs different object emerges | IT surprise and match signals | Neural trace of occluded identity | I | single study |
| hauser2000spontaneous | Sequential placement, spontaneous choice | Rhesus, >200 semi-free-ranging | 1v2 ... 4v8 | Success to 3v4, 3v5; fail 4v5, 4v6, 4v8 | Set-size (OTS) limit, not ratio | A | contested (Hauser lab; independent primate data ratio-dependent) |
| hauser2003spontaneous | VOE addition | Rhesus | 1+1, 2+1, 2+1+1, 1+1+1 | Success with 1+1 and 2+1; fail with 2+1+1 and with 1+1+1 (a three-object outcome) [corrected by verifier] | Object files over continuous or analog formats | A | single study (Hauser lab) |
| agrillo2012evidence | Same ratios in two species | Guppies; undergraduates | Small (1-4) vs large numbers | Ratio-independent 1-4; ratio-dependent beyond | Two systems shared by fish and humans | A | contested (single-system data in other fish/chick tasks) |
| rugani2008discrimination | Trained discrimination | Chicks | 1v2, 2v3, 3v4, 4v5, 4v6; continuous variables equated | Succeed to 2v3 only | Small-number limit of 3 | A | contested (rugani2014small) |
| rugani2009arithmetic | Spontaneous approach after occlusion | Chicks, day 3-4 | Sets of 3 vs 2; one-by-one transfers | Approach larger final set | Arithmetic over tracked individuals | A | replicated (Rugani lab) |
| barner2008evidence | Sequential placement choice | Rhesus | 1v2, 1v5, 2v3, 2v4, 2v5 | Singular vs plural only | Non-linguistic singular/plural sets | A | single study (Hauser lab) |
| cacchione2014phylogenetic | Infant-style entity-first design | Great apes | Objects vs substances | Ratio-dependent; no OFS signature | Apes may lack OTS signature | A | single study |
| santos2002object | Manual search individuation | Rhesus, semi-free-ranging | Property/kind contrast | Individuate by colour, not shape | Kind/property individuation without language | A | contested (mendes2011primates) |
| phillips2007evidence | Manual search | Rhesus | Kind contrast with properties equated | Individuate by kind | Kinds without language | A | single study |
| mendes2008ape | Manual search, refined | Chimpanzees, bonobos, gorillas | Spatiotemporal vs property/kind | Both succeed | Kind individuation not language-dependent | A | replicated (mendes2011primates, with caveat) |
| vandewalle2000bases | Manual search | Infants 10, 12 mo | Spatiotemporal vs property/kind | 12 mo only for kind | Converges with Xu & Carey VOE | A | contested (xu2005object; wilcox1998object) |
| kibbe2011infants | VOE, two screens | Infants 6 mo | Shape change vs vanishing | Surprise at vanishing only | Index survives feature loss | A | replicated (kibbe2013object; kibbe2019conceptually; same lab) |
| kibbe2019conceptually | VOE, two screens | Infants 6 mo | Doll vs ball; perceptual vs category change | Category kept, percept lost | Index carries conceptual content | A | single study |
| feigenson2005limits | Manual search, cracker choice | Infants | 1 vs 4 | Fail 1 vs 4 | Catastrophic over-capacity failure | A | replicated (barner2007relation) |
| xu2006dissociable | fMRI | Adults | Set size x object complexity | Inferior IPS fixed ~4; superior IPS/LOC variable | Neural index separated from feature store | I | replicated (convergent: todd2004capacity; knops2014shared) |
| thyer2022storage | Multivariate EEG | Adults | Number vs content of stored items | Load signal content-independent | Pointer system | A/I | single study (convergent balaban2019neural) |
| buschman2011neural | Single units, LIP/PFC | Rhesus | Items per hemifield | Independent hemifield capacities; shared within | Discrete slots containing divisible resources | I | hemifield independence replicated behaviourally in two crows (balakhonov2017crows) [corrected by verifier] |
| kaufman2003representing | EEG gamma | Infants 6 mo | Occlusion vs disappearance | Temporal gamma burst during occlusion | Neural trace of maintained object | I | replicated (kaufman2005oscillatory; leung2016oscillatory; same group) |
| luck1997capacity | Change detection | Adults | Features vs conjunctions | ~4 objects regardless of features | Object-based storage | A | partly failed replication (two-colour claim) |
| zhang2008discrete | Continuous report, mixture analysis | Adults | Set size | Fixed resolution; guesses beyond ~3 | Discrete fixed-resolution slots | A | contested (vandenberg2012variability; schurgin2020psychophysical); supported (adam2017clear; ngiam2023distinguishing) |
| fougnie2011object | Dual-feature report | Adults | Colour and orientation of one object | Errors largely independent | Separate feature slots per object | A | replicated (bays2011storage; markov2021realworld) |
| halford1998processing | Theory, BBS | Humans, animals | Relational arity | Limit of one quaternary relation | Graded measure of binding capacity | C/A | contested (BBS commentaries) |
| halford2005variables | Interaction interpretation | Adults | 3-, 4-, 5-way interactions | Drop at 4, chance at 5 | Binding limit near four variables | A | single study |
| piloto2022intuitive | VOE probes for a model | Deep-learning system | With vs without object-centric representations | Object-level representations critical | Target: object slots needed even in a learner | A | single study |

## Challenges and responses

1. **Animal object permanence may be associative.** Jaakkola argues that, once blinding and
   low-level associative strategies are controlled, robust invisible-displacement evidence
   remains only for great apes [@jaakkola2014animals]; dogs' success depends on the device
   ending next to the target [@collierbaker2004dogs]. *Response:* Pepperberg replies that
   newer grey parrot data counter the cueing charge and that the line between associative
   and inferential mechanisms is hard to draw [@pepperberg2015reply]; VOE looking and pupil
   measures in dogs avoid the search confound [@volter2023dogs]; and controlled-rearing
   chick studies limit the experience that could explain success [@chiandetti2011intuitive;
   @prasad2019using]: Chiandetti and Vallortigara's chicks were familiarised with the object
   disappearing behind two identical screens before being tested with screens differing in
   slant, height or width, and preventing contact with the object did not change their
   choices [corrected by verifier]. Prasad and colleagues' chicks, however, developed
   permanence without seeing occlusion events but not when reared with temporally
   non-smooth objects, which the authors read as support for temporal learning models
   (see 2) [corrected by verifier].
   *Assessment:* Stage 6 claims outside apes, corvids and parrots remain
   weak.

2. **Is chick object permanence learned from temporally smooth experience?** Prasad and
   colleagues found that permanence failed to develop in chicks reared with objects moving
   on discontinuous paths, confirming "a key prediction of temporal learning models"
   [@prasad2019using]. *Response:* a later preprint from the same lab reports that
   permanence survives thousands of contrary (teleporting) events and concludes that it is
   prenatal and robust [@wood2024object] (preprint, not peer-reviewed at the time of
   writing). The two results are in tension and the later one is unreviewed. Wood's other
   controlled-rearing work, read as showing inherent invariant-recognition machinery
   [@wood2013newborn], is challenged by networks that reach chick-like recognition from the
   same visual input [@pandey2024parallel] (see 5 below).

3. **The set-size (OTS) signature in animals is task-dependent and partly Hauser-lab
   dependent.** The ratio-independent limit near 3-4 appears in semi-free-ranging rhesus
   [@hauser2000spontaneous; @hauser2003spontaneous], chicks [@rugani2008discrimination],
   guppies [@agrillo2012evidence] and possibly salamanders [@uller2003salamanders]. But
   trained rhesus [@cantlon2006shared], great apes [@hanus2007discrete;
   @cacchione2014phylogenetic] and naive baboons [@barnard2013inherently] show
   ratio-dependence through the small range; chicks under another procedure discriminated
   pairs that straddle the small-large boundary (4 vs 6, 4 vs 8), which the authors
   attribute to a single analog system [@rugani2014small] [corrected by verifier]; and
   salamander large-quantity choice tracks prey movement [@krusche2010quantity]. No
   independent-lab replication of the semi-free-ranging rhesus set-size result with the same
   paradigm was found. *Response:* the two-system view predicts that tasks select systems:
   the OTS limit should appear when items are introduced one at a time and tracked as
   individuals, and the ANS when attention goes to the collection
   [@feigenson2004core; @rugani2014small]; Agrillo and colleagues found both signatures in
   one species under matched ratios [@agrillo2012evidence]; Cacchione and colleagues
   suggest that adult apes may differ developmentally from infants
   [@cacchione2014phylogenetic]. *Assessment:* a cross-species OTS is supported in birds and
   fish but its primate evidence rests largely on one lab's paradigm.

4. **Kind-based individuation in animals may be feature tracking.** Monkeys used colour but
   not shape [@santos2002object]; apes needed prior shape experience
   [@mendes2011primates]; Phillips and Santos themselves consider associative accounts
   [@phillips2007evidence]; chick "kind" contrasts (food vs social) also differ in
   properties [@fontanari2014use]. *Response:* the property-constant kind contrast
   [@phillips2007evidence], essentialist expectations under transformation
   [@phillips2010essentialism] and the priming of apes' shape use [@mendes2011primates]
   point to a performance rather than a competence limit.

5. **Machine targets.** (a) Number-selective units in trained and untrained networks
   [@nasr2019number; @kim2021visual] challenge note 04's inference from spontaneous number
   tuning in numerically naive animals [@kobylkov2022number] to an innate symbolic code.
   *Reply:* Zhang and Wu's methodological critique [@zhang2020numerosity]. No reply from the
   symbolic camp itself was found. (b) PLATO [@piloto2022intuitive] learns VOE-tested
   intuitive physics from video, given ground-truth segmentation masks that supply objects
   and their correspondence across frames [corrected by verifier]. *Reply:* the model's own
   ablations show that object-level
   representations are critical, so the result supports, rather than replaces, a built-in
   individuation format; no published reply from core-knowledge theorists was found.
   (c) Chick-matched networks [@pandey2024parallel]. *Reply:* none found; the chick evidence
   that resists this reading is one-shot learning [@wood2020oneshot] and the teleporting
   preprint [@wood2024object].

6. **The Xu-Carey age effect is task-dependent.** Infants individuate by features at 7.5
   months in event-monitoring tasks [@wilcox1998object], at 10 months in a simplified
   manual search [@xu2005object] and after communicative function demonstrations
   [@futo2010communicative]; Krøjgaard's review sets out the disputes
   [@krojgaard2004review]. *Response:* Xu and Baker attribute 10-month failures to strong
   spatiotemporal evidence overriding property evidence [@xu2005object]; Stavans and
   colleagues explain apparent failures as conflicts between the object-file and
   physical-reasoning systems [@stavans2019catastrophic; @lin2021objectfile].

7. **Infant gamma-band EEG.** In adults, the transient induced gamma response in scalp EEG
   was shown to track miniature saccades [@yuvalgreenberg2008transient]. This does not
   directly refute the infant occlusion results, which concern sustained activity over
   occlusion periods, but it counsels caution about eye-movement confounds. *Response:*
   the effect is specific to occlusion-consistent disappearance [@kaufman2005oscillatory]
   and is greater for two occluded objects than for one [@leung2016oscillatory]
   [corrected by verifier]. No independent
   (non-Kaufman/Csibra) replication was found.

8. **Object-based storage failed in its strong form.** The two-colours-per-object result
   [@luck1997capacity] did not replicate [@wheeler2002binding; @olson2002visual;
   @xu2002limitations; @delvenne2004visual]. *Response:* the slot camp now separates the
   number of objects (indexed) from the features stored per object: CDA tracks the number
   of objects regardless of features [@luria2011shape], capacity is constant across
   complexity when comparison errors are controlled [@awh2007visual], and Luck and Vogel's
   later review, while granting that complex objects are remembered less accurately than
   simple ones, argues from simple-feature data that the evidence favours a discrete item
   limit [@luck2013visual] [corrected by verifier].

9. **Continuous resource against slots.** Target: working memory as a continuous resource
   shared among all items, with precision falling as load rises [@bays2008dynamic;
   @ma2014changing], variable across items and trials so that apparent guesses are
   very-low-precision memories [@vandenberg2012variability], or a unitary continuous
   memory-strength signal once psychophysical similarity is scaled
   [@schurgin2020psychophysical]; K estimates confound response criterion with memory
   [@williams2022count]; monkey data led Elmore and colleagues to the same view
   [@elmore2011visual]; multiple-object tracking capacity varies with speed from one to
   eight [@alvarez2007objects]. *Slot reply:* whole-report guessing with self-report
   agreement [@adam2017clear], banded guessing that low precision cannot mimic
   [@ngiam2023distinguishing], ROC slopes of 1 [@rouder2008assessment], sudden death of
   memories [@zhang2009sudden], a discrete limit once stimulus-specific precision is
   modelled [@pratte2017accounting], and reviews of neural and behavioural data favouring
   an item limit [@luck2013visual]. Neural data support a hybrid: discrete hemifield slots
   containing divisible resources [@buschman2011neural], with hemifield independence also
   found behaviourally in two crows [@balakhonov2017crows] [corrected by verifier], and a
   content-independent pointer count [@thyer2022storage].

10. **Relational complexity as a metric.** BBS commentators asked whether apparent capacity
    effects reflect knowledge change rather than capacity [@gentner1998deep], whether the
    metric explains development at all [@goswami1998relational], whether working memory
    can be measured free of long-term knowledge [@sweller1998measure], and offered
    alternative binding implementations [@plate1998chunks] (commentaries checked at title
    level only). *Response:* Halford and colleagues reply that complexity must be assessed
    from the cognitive processes actually used at each step [@halford1998relational], and
    later propose procedures to control recoding and chunking [@halford2007separating].

## Internal debates

1. **Object files: iconic, discursive or mixed?** Green and Quilty-Dunn's multiple-slots view
   holds that object files are non-iconic and propositional, with discrete symbols for
   separate features stored in separate slots [@green2021object]; Quilty-Dunn, Porot and
   Mandelbaum use object files among their evidence for LoT properties (discrete
   constituents, role-filler independence, predicate-argument structure)
   [@quiltydunn2023best]; Block replies that the LoT-like evidence concerns perceptual
   working memory, not perception (see 13) [@block2023border]. Independent feature failure
   [@fougnie2011object; @markov2021realworld] and content-independent pointers
   [@thyer2022storage] favour the multiple-slots view. Wheeler and Treisman's result that
   same-dimension features compete while different dimensions are stored in parallel,
   with attention needed to bind them [@wheeler2002binding], points to dimension-specific
   feature stores rather than whole-object storage [corrected by verifier]; object-level
   CDA [@luria2011shape] shows that the index organises storage.

2. **Is the object index the source of small exact number?** Carey's bootstrapping account
   takes parallel individuation (object files) plus natural-language set quantifiers as
   the source of the meanings of "one" to "three" [@carey2009origin; see 06; 21]; the
   ratio-only data in apes and baboons [@hanus2007discrete; @barnard2013inherently]
   instead suggest to some that a single analog system underlies primate quantification.
   Monkeys' singular-plural distinction [@barner2008evidence] places set-based
   quantification before language, which weakens the claim that it comes from language but
   leaves untouched the claim that the count list is the missing ingredient.

3. **Kind sortals and language.** Xu's hypothesis that kind labels help infants establish
   kind sortals [@xu2007sortal; see 05] faces monkey, ape and chick kind individuation
   [@phillips2007evidence; @mendes2008ape; @fontanari2014use] and infants' non-verbal
   category effects [@pomiechowska2021nonverbal]. What remains in dispute is whether these
   are sortals (principles of identity and individuation) or property clusters
   [@mendes2008ape].

4. **Capacity: one binding limit or several?** Halford, Cowan and Andrews suggest a common
   binding limit for items and relations [@halford2007separating]; Xu and Chun separate a
   fixed index limit (about four) from a variable feature store [@xu2006dissociable;
   @xu2009selecting]; multiple-object tracking may be resource-limited
   [@alvarez2007objects]. Whether object indexes (about four), relational arguments (about
   four) and subitizing (three to four) share one mechanism is open.

5. **Slots versus resources inside the symbolic camp.** The discreteness of symbols does
   not require that working-memory storage be slot-based: discrete pointers could index
   items whose feature content is stored with graded precision. Buschman and colleagues'
   hybrid [@buschman2011neural] and the pointer evidence [@thyer2022storage] fit this
   reading. The debate thus divides "discrete index" from "discrete content".

## Answers to the brief's key questions

### KQ1. Object permanence and individuation in non-human animals; a comparative core object system?

**Takeaway.** A comparative counterpart to Spelke's core object and agent systems is well
supported in birds and primates: visually naive chicks complete occluded objects, reason
about hidden objects' size, bind colour and shape at first sight, individuate objects by
property and kind, and prefer self-propelled agents; apes and some corvids and parrots
solve invisible displacements; a small subpopulation of monkey IT neurons carries surprise
and match signals across occlusion [corrected by verifier]. The format
that best fits is an index with bound features and spatiotemporal priority.

**Cited findings.** Findings 1-16; [@call2001object; @pepperberg1990object;
@regolin1995perception; @chiandetti2011intuitive; @wood2013newborn; @wood2014newly;
@mascalzoni2010innate; @vallortigara2012core; @fontanari2011object; @flombaum2004dynamic;
@puneeth2016neural; @jaakkola2014animals].

**Inferences.** (i) Three signatures of the human object-file system appear in animals:
spatiotemporal priority over features (monkey tunnel effect), feature binding at onset
(chicks), and individuation by property without language (chicks, monkeys, apes). This
supports an index-plus-binding format [Marr:A] for a shared core object system. (ii)
Invisible displacement is a different and stronger test, because it requires updating an
index's location by inference from a container's path; after associative controls it is
secure in great apes and, more debatably, in corvids and parrots. (iii) Rearing studies
fix the developmental question better than infant studies can (Vallortigara's argument),
but the chick object-permanence results from one lab are internally in tension
(Challenges 2).

**Gaps.** The per-species results of Pepperberg and Funk (1990) were not checked against
the full text. No study was found that tests animals for the "index without features"
signature (keeping an object while losing its identity), which would be the most direct
comparative test.

### KQ2. The small-set object-tracking signature across species; both core number systems in animals?

**Takeaway.** A ratio-independent limit near three (four in rhesus) appears in rhesus
monkeys, chicks, guppies and (by secondary report) salamanders, and the same species
(rhesus, chicks, guppies) also show ratio-limited large-number discrimination, so several
species appear to have both systems. But apes, baboons and trained rhesus show only
ratio-dependence, and the primate OTS signature rests mainly on Hauser-lab paradigms.

**Cited findings.** Findings 17-26; [@hauser2000spontaneous; @hauser2003spontaneous;
@uller2003salamanders; @agrillo2012evidence; @rugani2008discrimination;
@rugani2009arithmetic; @rugani2014small; @barner2008evidence; @flombaum2005rhesus;
@cantlon2006shared; @hanus2007discrete; @barnard2013inherently;
@cacchione2014phylogenetic].

**Inferences.** Carey's bootstrapping account needs parallel individuation (OTS), set-based
quantification (singular/plural) and, later, the ANS [@carey2009origin; see 04 KQ3 and
06 KQ1]. Rhesus monkeys appear to have all three [@hauser2000spontaneous;
@barner2008evidence; @flombaum2005rhesus] but no animal has been shown to construct a
count list. If these results hold, the missing ingredient is not a core system but the
placeholder structure and its linguistic support, which is Carey's position. The rhesus
singular-plural result [@barner2008evidence] contrasts with human toddlers' failure at
1 vs 4 until they produce plurals [@barner2007relation]: monkeys do something toddlers
cannot, and this needs explaining.

**Gaps.** The salamander set-size limits are reported only in secondary sources (full text
not checked). No independent replication of the semi-free-ranging rhesus set-size paradigm was
found. No species has been tested for the infant 1 vs 4 catastrophic failure except
rhesus (who succeed at 1 vs 5 under singular-plural conditions).

### KQ3. Kind-based individuation without language

**Takeaway.** Monkeys, apes and chicks individuate objects by property and, with
qualifications, by kind, without language. The strong claim that kind sortals depend on
language is not supported in its strong form; a weaker claim, that kind labels help human
infants recruit kind information, survives.

**Cited findings.** Findings 14, 27-31; [@santos2002object; @phillips2007evidence;
@phillips2010essentialism; @mendes2008ape; @mendes2011primates; @fontanari2011object;
@fontanari2014use; @pomiechowska2021nonverbal; @futo2010communicative; @xu2007sortal].

**Inferences.** The animal results establish competence without language but do not show
that the representations are sortals with identity conditions; Mendes and colleagues and
Phillips and Santos say so themselves. The infant results (non-verbal category effects at
12 months; function demonstrations at 10 months) and the animal results converge on the
same conclusion: language is one route to kind-based individuation, not a precondition.
This bears on notes 05 and 06: the 12-month shift in the Xu-Carey paradigm is better
treated as a change in which information infants recruit than as the arrival of a new
representational type.

**Gaps.** No animal study tests sortal identity conditions (for example, whether a monkey
treats a transformed object as the same individual across kind change) with the controls
used in infant work. The Hauser-lab rhesus study [@santos2002object] has no independent
replication with the same paradigm.

### KQ4. Object files as variables; implementation; does this answer the Xu-Carey replication gap?

**Takeaway.** The bare-pointer signature is well documented in infants from one lab: at six
months an object can be represented as present while its shape is forgotten, and its
category can be kept while its perceptual identity is lost. Adults show a matching
content-independent pointer signal in EEG. The implementational evidence (inferior IPS
fixed at about four; CDA asymptote; monkey and crow hemifield-independent capacities;
infant temporal gamma during occlusion) supports a capacity-limited index system distinct
from feature storage.

**Cited findings.** Findings 32-45; [@kibbe2011infants; @kibbe2013object;
@kibbe2019conceptually; @kaldy2005memory; @vandewalle2000bases; @xu2006dissociable;
@todd2004capacity; @vogel2004neural; @thyer2022storage; @buschman2011neural;
@kaufman2003representing; @kaufman2005oscillatory; @leung2016oscillatory].

**Inferences.** (i) In LoT terms an object file is a variable: the index is a token that
persists while its values (features) are bound, changed or lost, and the binding is
costly while indexing is cheap [@kibbe2013object]. (ii) The infant and adult data agree:
the index count (about three in infants, about four in adults) is invariant to content
[@thyer2022storage; @xu2006dissociable]. (iii) On the Xu-Carey replication gap (note 05):
the manual-search study [@vandewalle2000bases] and Xu, Carey and Welch [@xu1999infants]
are conceptual replications within the same group, and the monkey and ape manual-search
studies replicate the paradigm across species. The Kibbe-Leslie results concern
identification rather than kind-based individuation, and the neural results concern
object maintenance, so they do not address the gap directly. Independent labs found
earlier success with other tasks [@wilcox1998object; @futo2010communicative], so the gap
is only partly answered: the phenomenon (spatiotemporal priority, later kind use) is
robust, but its age of onset is task-dependent, and no multi-lab direct replication exists.

**Gaps.** The "index without features" paradigm has not been replicated outside the Leslie
and Kibbe labs. Infant gamma results come from one group. No study was found that records
from single neurons for an "index" signal that persists across feature change in animals.

### KQ5. Diagnostics of discreteness in working memory; a cross-domain test for chapter 00

**Takeaway.** Several behavioural signatures distinguish a discrete index system from a
continuous resource, but only some cannot be mimicked by continuous models. The strongest
are: guesses whose distribution has a form that low-precision memories cannot produce
[@ngiam2023distinguishing]; self-reported guesses that match estimated guess rates
[@adam2017clear]; ratio-independent catastrophic failure above the limit (infant 1 vs 4;
rhesus 4 vs 8) [@feigenson2005limits; @hauser2000spontaneous]; content-independent
neural load signals [@thyer2022storage]; and independent loss of features within an
object while the object is retained [@fougnie2011object; @kibbe2011infants].

**Cited findings.** Findings 46-52 and 33-37; [@luck1997capacity; @zhang2008discrete;
@zhang2009sudden; @rouder2008assessment; @fougnie2011object; @markov2021realworld;
@brady2011review; @ma2014changing; @bays2008dynamic; @vandenberg2012variability;
@schurgin2020psychophysical; @williams2022count].

**Inferences.** A cross-domain test of discreteness for chapter 00 could combine five
signatures, each with a continuous-model foil: (1) a step-like capacity limit that does not
depend on ratio (foil: ratio-dependent decline); (2) all-or-none loss of an item, shown by
qualitatively distinct guess patterns (foil: graded precision); (3) survival of the index
when its features are lost, and independent loss of features in different dimensions (foil:
holistic, iconic storage); (4) categorical content retained without perceptual content
(foil: similarity-based storage); (5) a load signal that counts individuals regardless of
content (foil: load scaling with total information). On this standard, the object-file
system passes (1), (3), (4) and (5) in infants and adults, and (2) in adults, with the
continuous-resource challenge contesting (2) and capacity counts based on K. Note 13's open
question (are object-file features forgotten independently?) has a positive answer for
features from different dimensions in adults; same-dimension features compete
[@wheeler2002binding].

**Gaps.** No study was found that applies the full set of discreteness diagnostics within
one non-human species. The "banded guessing" test [@ngiam2023distinguishing] has not been
used with infants or animals.

### KQ6. Capacity-limited binding beyond objects: relational complexity

**Takeaway.** Relational complexity is a graded, ordinal and testable measure of how many
role-filler bindings can be processed in parallel (unary to quaternary), with converging
behavioural (four-way interactions at the limit, five-way at chance), developmental
(ternary at a median age of five), lesion and imaging evidence. Its comparative
application is asserted but not well tested.

**Cited findings.** Findings 53-58; [@halford1998processing; @halford2005variables;
@andrews2002cognitive; @halford2007separating; @halford2010relational; @waltz1999system;
@kroger2002recruitment; @hummel2003symbolic].

**Inferences.** Relational complexity adds what the presence or absence of variables
cannot: a measure of how many arguments can be bound at once, comparable across
populations by matched binary and ternary items with segmentation and chunking blocked. It
would place the object-file limit (about three to four bare indexes) and the
relational-argument limit (about four) on one scale [@halford2007separating]. The
comparative data that would make this work are scattered: relations between relations in
language- or token-trained chimpanzees [@gillan1981reasoning;
@thompson1997languagenaive] and the debate over relational reinterpretation
[@penn2008darwinsa] belong to note 17. No animal study manipulating relational complexity
with Halford's controls was found.

**Gaps.** The species assignments in Halford, Wilson and Phillips (1998), section on
phylogeny, could not be checked against full text; only the abstract claim that the
metric "can distinguish between the capacities of higher species" is verified. BBS
commentaries were checked at title level only.

### KQ7. Machine counterparts, as targets

**Takeaway.** Number-tuned units in trained and untrained networks [@nasr2019number;
@kim2021visual] weaken one inference in note 04 (tuning in naive animals implies an innate
symbolic code) but face a methodological critique [@zhang2020numerosity]; PLATO
[@piloto2022intuitive] showed robust VOE effects only with object-level representations
(object-agnostic baselines' effects were severely diminished or absent), and its objects
were supplied by ground-truth segmentation masks [corrected by verifier]. No reply from the
symbolic camp itself was found for either.

**Cited findings.** Findings 59-61; Challenges 5.

**Inferences.** (i) The number units are analog magnitude detectors with Weber-law
behaviour. They bear on the ANS (note 04), not on the object-file system, whose signature
is ratio-independence. (ii) Number tuning in a randomly initialised network is a property
of the untrained architecture, so it does not show that number is learned; it shows that
tuning alone does not diagnose a symbolic code. (iii) PLATO's dependence on
object-centric slots is consistent with the view that discrete individuation is a
precondition of learning intuitive physics, which is the core-knowledge claim.

**Gaps.** The 2024-2026 literature reassessing number units (one conference abstract and
one preprint had been seen) is now verified and reported in the Addendum (item R12): number
units survive larger image samples at low rates, but are not needed for population-level
readout, and in untrained networks they carry low-level rather than abstract numerosity
[@chapalain2025encoding; @truong2026reassessing; @mistry2023learning] [Marr:A].

## Seed verification log

All seed items were found. Corrections and clarifications:
- Pepperberg & Funk 1990: venue confirmed as *Animal Learning & Behavior* 18(1):97-108.
- Hauser, Carey & Hauser 2000: *Proceedings of the Royal Society of London B* 267(1445):829-833;
  title "Spontaneous number representation in semi-free-ranging rhesus monkeys".
- Kaufman, Csibra & Johnson 2003: *Proc. R. Soc. Lond. B* 270 (Suppl. 2):S140-S143,
  published in the Biology Letters supplement (DOI 10.1098/rsbl.2003.0067).
- Xu & Chun 2006: *Nature* 440(7080):91-95 (online 28 December 2005).
- Phillips & Santos 2007: *Cognition* 102(3):455-463 (online 2006). Mendes et al. 2008:
  *Cognition* 106(2):730-749 (online 2007).
- Halford, Wilson & Phillips 1998: target article *BBS* 21(6):803-831; commentaries 831-848;
  authors' response 848-860.
- Markov, Utochkin & Brady 2021: preprint 2019 (PsyArXiv).
- Piloto et al. 2022: *Nature Human Behaviour* 6(9):1257-1267; publisher correction 6:1181.
- Uller et al. 2003: the abstract reports only that salamanders "go for more"; specific
  set-size limits are from secondary sources and were not checked.
- Brief's description of Piloto et al.: the paper says learning "depends critically on
  object-level representations"; "necessary" overstates slightly.
- Hauser-lab caution: checked against the Federal Register notice (77 FR 54917-54919). None of
  the seed Hauser papers is named.

## Open questions

- Do non-human animals show the bare-pointer signature (surprise at an object's vanishing but
  not at its feature change) in a Kibbe-Leslie two-screen VOE design?
- Does the semi-free-ranging rhesus set-size limit (success 3 vs 4, failure 4 vs 8) replicate in an
  independent lab, with preregistration?
- Do great apes show the OTS signature in a one-by-one placement design matched to the rhesus
  and infant studies, or is ratio-dependence universal in apes?
- Does a teleporting-object rearing environment abolish chick object permanence when tested
  with the measures of Prasad et al. (2019), resolving the tension with Wood et al. (2024)?
- Do content-independent pointer signals (multivariate EEG load) appear in infants and in
  monkeys or crows, and do they saturate at the behavioural capacity limit?
- Does the "banded guessing" signature appear in monkeys' or crows' continuous-report
  working memory?
- Do features from different dimensions fail independently in infants' object files?
- Is there a common capacity across object indexes, subitizing range and relational
  arguments, as shown by shared individual differences and shared interference?
- Can relational complexity be manipulated in animals with Halford's controls (matched binary
  vs ternary items, segmentation blocked), and where does each species' limit fall?
- Do number-selective units in untrained networks survive corrected statistical tests and
  large stimulus sets, and do such networks show a ratio-independent small-number regime?
  (Partly answered in the Addendum, item R12: they survive larger samples at low rates; no
  re-test of a ratio-independent small-number regime was found.)

## Addendum: honesty and verification pass (2026-12-07)

Item R12 of `workflows/residuals_triage_2026-12-07.json`. New works are recorded in
`bibliography/verification/16_object_files_discrete_indexes_p90.json`. The record for
zhang2020numerosity in `16_object_files_discrete_indexes_p7.json` gained a note on the
sample-size figures cited below (status and fidelity unchanged). The KQ7 gaps paragraph
and the last open question were updated in place to point here. As in section H, the
networks are reported only as targets (charter §4.1). What matters here is what the
re-tests show about the inference from number tuning.

- **R12 (source): re-tests of number-selective units in trained and untrained networks,
  2023-2026.** Outcome: seven works verified (two journal articles, two refereed
  conference papers, three preprints). The "one conference abstract and one preprint"
  mentioned in the KQ7 gaps are Karami, Truong and Piazza (2025) and Truong, Noei and
  Karami (2026). Direction of the results: with larger image samples, units that pass
  the Nasr-Kim selection test are still found in trained and in untrained networks, but
  at low rates. They are not needed for population-level numerosity readout, and in
  untrained networks they do not carry numerosity abstracted from other visual
  properties.
  - *Larger image samples.* Zhang and Wu reported that the selective fraction in Nasr et
    al.'s network fell from 9.6% with 7 images per numerosity-by-set combination to about
    2% with 20 images and to zero with 80 [@zhang2020numerosity]. Later re-tests with
    larger samples find small fractions that are not zero. With 900 dot images per
    combination (43,200 images), the same two-way ANOVA criterion labelled 735 conv5
    units of ImageNet-trained AlexNet (1.70%) and 233 units of a randomly initialised
    AlexNet (0.54%) as number-selective [@chapalain2025encoding]. With 100 images per
    condition, number detectors made up 0 to 0.39% of a layer's units in untrained,
    ImageNet-trained and numerosity-trained CORnet-Z and CORnet-S
    [@truong2026reassessing] (preprint). With 16,000 test images of everyday objects,
    selective units made up 0.39% of final-layer units in a network trained to recognise
    those objects, 0.19% in a multitask network and 0.05% in a network trained on
    numerosity; in the first two, most were tuned to 1 [@brandes2025cnns]. A group that
    includes a co-author of Kim et al. used the original uncorrected criterion (p < 0.01)
    and again found number units in untrained and in ImageNet-trained AlexNet (7.7% and
    5.7% of conv5 units) [@cho2026learning] (preprint). The networks, stimuli and
    training sets differ across these studies, so none of them directly replicates Zhang
    and Wu. [Marr:A] [Evidence:computational]
  - *Ablation and exclusion.* One network, based on CORnet-S, was pretrained on objects
    and then trained to classify displays of 1-9 dots. Cutting the output connections of
    the units that were number-selective before numerosity training, and stayed so, left
    accuracy at 99.7%. Keeping only those units dropped it to 25% [@mistry2023learning].
    This study is from 2023, before the search window, but it is the one direct ablation
    found. Decoders trained on dot-selected number units failed to generalise numerosity
    across object and scene changes in photorealistic images: they performed at chance or
    worse. The rest of the trained network's population, with the number units excluded,
    succeeded [@chapalain2025encoding]. In a third study, CORnet layers were pruned to
    the units that best fit a log-numerical-distance dissimilarity model. The retained
    units overlapped little with the ANOVA-selected detectors (overlap below 0.05 in most
    cases). The detectors fit the model worse than the retained units in most layers,
    and worse than the whole layer in 8 of 22 cases [@truong2026reassessing] (preprint).
    Pruning selects units for representational fit; it is not an ablation of behaviour.
    Networks trained on numerosity classified numerosity with very few selective units
    and, by the authors' account, generalised to unseen objects [@brandes2025cnns].
    [Marr:A] [Evidence:computational]
  - *What untrained networks carry.* On photorealistic stimuli, untrained networks
    "failed to represent numerosity with abstractness to other visual properties", and
    their decoding tracked low-level image statistics. The authors conclude that the
    capacity of untrained networks to account for early-life numerical abilities "should
    be reassessed" [@chapalain2025encoding]. In another study, untrained and trained
    AlexNet compared numerosity about equally well (84.5% and 85.4%). But when white-dot
    count and proportion conflicted, untrained AlexNet judged proportion near chance
    (49.9%), against 60.6% after ImageNet training [@cho2026learning] (preprint). For
    connected-dot displays, human numerosity-tuned populations shifted their preferred
    numerosity in fMRI. Units of ImageNet-trained VGG19 and VGG16 shifted in the same way;
    units of untrained VGG19 did not. Unit selection in untrained networks was unstable
    across random initialisations, and AlexNet showed no clear shift
    [@cai2026perceptual] (preprint). At the population level, a numerosity signal
    appeared in the IT layer of untrained CORnet-Z, and in V4 and IT after training. But
    no layer showed the curved representational geometry of human intraparietal
    responses [@karami2025investigation]. [Marr:A] [Evidence:computational]
  - *Reply.* A group that includes a co-author of the untrained-network result
    [@kim2021visual] replies that unit-level selectivity in untrained networks is real,
    while reporting that it does not separate trained from untrained networks. They
    argue that natural-image learning "can refine spontaneously emerging number sense
    into robust and functionally independent quantity representations" at the
    population level [@cho2026learning] (preprint). Two reviews of numerosity coding
    by Nieder (*Cerebral Cortex* 2025; *Trends in Cognitive Sciences* 2026) cite
    Chapalain et al. (OpenAlex reference lists). Their full texts could not be opened
    here, so whether they reply was not checked (Round 2, item S04, below reports what
    was found and identifies the two reviews). No other reply by the original authors,
    and no symbolic-camp reply to these works, was found.
    [Marr:A] [Evidence:computational]
  - *Bearing on this note.* Challenges 5(a) used number units in untrained networks
    against the inference from number tuning in numerically naive animals
    [@kobylkov2022number] to an innate numerical code. Linking inference (network
    representation [Marr:A] to the animal's computational capacity [Marr:C]): that use
    requires the network units to share the relevant properties of the animal neurons.
    The re-tests show that, in untrained networks, such units are rare, can be unstable
    across initialisations, and carry low-level rather than abstract numerosity. So the
    analogy is weaker than finding 59 suggested. Nor do the re-tests make number tuning
    a diagnostic of a symbolic code. In trained networks, numerosity is read out from
    distributed populations from which the tuned units can be removed. Where tuned units
    are found, they are analog magnitude detectors (KQ7 inference (i)) that bear on the
    ANS (note 04), not on the ratio-independent object-file system. KQ7 inference (ii)
    stands: tuning alone does not diagnose a symbolic code. [Marr:A/C]
    [Evidence:theoretical]

### Round 2

Item S04 of `workflows/residuals2_triage_2026-12-07.json` (round 2 of the honesty and
verification pass, 7 December 2026). New works are recorded in
`bibliography/verification/16_object_files_discrete_indexes_p91.json`. The R12 reply
entry above now points here; three Sources entries were added. As in section H and R12,
the networks are reported only as targets (charter §4.1).

- **S04 (source): do Nieder's 2025-2026 reviews reply to the reassessments of
  number-tuned network units?** Outcome: three works verified, and the triage's
  identification of the Cerebral Cortex review corrected. Neither of the two works whose
  text was read replies to the reassessments. One cites Chapalain et al. in passing and in
  agreement; the other does not cite them. The third, the Trends in Cognitive Sciences
  review, cites Chapalain et al. and Kim et al., but its full text could not be opened,
  so whether it replies is not established.
  - *Which papers.* The Cerebral Cortex 2025 paper named in the triage
    (doi:10.1093/cercor/bhaf019) is Nieder's commentary on a feature article by Lorenzi
    et al. [@nieder2025neuronal]. It does not cite Chapalain et al. or any network study.
    Its 20 references (Crossref and OpenAlex agree) are single-neuron, perceptual-learning
    and categorisation studies, and its text, read on the publisher page, does not mention
    networks. The Cerebral Cortex 2025 review by Nieder that does cite Chapalain et al.,
    and that OpenAlex lists among the works citing [@chapalain2025encoding], is a
    different paper (doi:10.1093/cercor/bhaf180) [@nieder2025numerosity]. The "Cerebral
    Cortex 2025" in the R12 reply entry is this one. Nieder is the senior author of the
    trained-network result [@nasr2019number], so these reviews are where a reply from
    the number-neuron camp would be expected.
  - *The 2025 commentary* [@nieder2025neuronal]. It argues that the number sense is
    innate and sharpened by learning, using single-neuron recordings in monkeys. Before
    any numerosity training, numerosity-selective neurons were found in the ventral
    intraparietal area (VIP), which Nieder calls "initial evidence that learning is not
    required for numerosity-selective neurons to exist in the brain". After
    discrimination training, prefrontal cortex (PFC) had more numerosity-selective
    neurons with sharper tuning, while VIP neurons did not sharpen. [Marr:I]
    [Evidence:review] The commentary bears on note 04's inference from tuning in naive
    animals to an innate number sense. It says nothing about networks.
  - *The 2025 review* [@nieder2025numerosity]. It cites the 2024 preprint of
    [@chapalain2025encoding] once, as support. After an fMRI result that aggregate
    spatial frequency predicts early visual (V1) responses to numerosity, it says: "In
    line with this observation, untrained neural networks (networks not trained for
    object discrimination) indeed respond to such simple image statistics". It then
    argues that "numerosity-tuned responses appear to emerge only later in the visual
    processing hierarchy, beyond the lateral occipital cortex, where they are no longer
    tied to retinotopic location"; its abstract places the abstract, location-independent
    representations in the intraparietal sulcus (IPS) and PFC. It also criticises the
    network models, including [@nasr2019number]: "current computational models of
    numerosity estimation fail to capture" spatiotopic organisation and independence
    from receptive fields, because their layers "have spatial access to the entire
    stimulus layout". It does not cite
    [@kim2021visual], [@zhang2020numerosity], [@mistry2023learning] or
    [@brandes2025cnns], and does not discuss number-tuned units in untrained networks or
    the unit-selection test. [Marr:A/I] [Evidence:review] So it accepts the reassessment's
    untrained-network result, which fits the review's own account that abstract tuning
    arises late in the cortical hierarchy, and does not defend network number units
    against it. It appeared online in July 2025, before the published version of
    [@chapalain2025encoding] and before [@truong2026reassessing] and [@cho2026learning].
  - *The 2026 review* [@nieder2026making]. Its abstract separates numerical content,
    to which "both humans and many animals show an innate sensitivity", from
    representational format: number may be "encoded nonsymbolically by an innate
    estimation system or symbolically through culturally developed formats, such as
    numeral notations and number words", and is "dynamically coconstructed by
    biological predispositions and cultural practices". [Marr:C] [Evidence:review] Its
    reference list (127 references, Crossref) cites [@kim2021visual] and
    [@chapalain2025encoding] one after the other. In citation order they follow studies
    of numerically naive crows, young chicks [@kobylkov2022number] and zebrafish, and a
    review of convolutional networks as models of the visual system. It also
    cites [@mistry2023learning] and [@nasr2019number]. It does not cite
    [@zhang2020numerosity], [@brandes2025cnns] or [@karami2025investigation];
    [@truong2026reassessing] and [@cho2026learning] appeared after its online
    publication in February 2026. The full text (open access, CC BY) could not be opened
    here. The publisher pages refused automated access and the publisher's text-mining
    link was rate-limited. So what it says about these works was not checked. A lead
    for a later pass, recorded in the verification record, is not verified and is not to
    be cited: web-search summaries of the publisher page say the review calls it
    "debated" whether untrained networks' numerosity representations are abstract or
    reflect correlated visual statistics.
  - *Bearing on this note.* The statement that no reply from the number-neuron camp
    was found stands, with a narrower scope: of the two Nieder reviews that cite
    Chapalain et al., the 2025 one does not reply, and the 2026 one has been read only as
    abstract and reference list. The one reply found remains the preprint by a group that includes a co-author
    of [@kim2021visual] [@cho2026learning]. Nor does the 2025 review defend the network
    analogy: its author treats untrained-network responses as low-level image statistics
    and places abstract numerosity tuning late in the cortical hierarchy.
    Linking inference (network representation [Marr:A] to neural implementation
    [Marr:I]): this agrees with the R12 reading that, in untrained networks, number
    units do not carry numerosity abstracted from other visual properties. The case for
    an innate number sense in the commentary [@nieder2025neuronal] rests on recordings
    from naive animals, not on networks. So the weaker network challenge leaves that
    inference where note 04 put it. KQ7 inference (ii) is unchanged: tuning alone does
    not diagnose a symbolic code. [Marr:A/C] [Evidence:theoretical]

## Sources

- [@adam2017clear] Adam, K. C. S., Vogel, E. K., & Awh, E. (2017). Clear evidence for item limits in visual working memory. *Cognitive Psychology*, 97, 79-97. https://doi.org/10.1016/j.cogpsych.2017.07.001 — verified (Crossref, PubMed 28734172; abstract checked; corrigendum 107:67, 2018)
- [@agrillo2012evidence] Agrillo, C., Piffer, L., Bisazza, A., & Butterworth, B. (2012). Evidence for two numerical systems that are similar in humans and guppies. *PLoS ONE*, 7(2), e31923. https://doi.org/10.1371/journal.pone.0031923 — verified (Crossref; OpenAlex abstract checked)
- [@agrillo2018understanding] Agrillo, C., & Bisazza, A. (2018). Understanding the origin of number sense: A review of fish studies. *Philosophical Transactions of the Royal Society B*, 373(1740), 20160511. https://doi.org/10.1098/rstb.2016.0511 — verified (Crossref; abstract checked; online January 2018)
- [@alvarez2004capacity] Alvarez, G. A., & Cavanagh, P. (2004). The capacity of visual short-term memory is set both by visual information load and by number of objects. *Psychological Science*, 15(2), 106-111. https://doi.org/10.1111/j.0963-7214.2004.01502006.x — verified (Crossref; abstract checked)
- [@alvarez2007objects] Alvarez, G. A., & Franconeri, S. L. (2007). How many objects can you track? Evidence for a resource-limited attentive tracking mechanism. *Journal of Vision*, 7(13), 14. https://doi.org/10.1167/7.13.14 — verified (Crossref; abstract checked)
- [@andrews2002cognitive] Andrews, G., & Halford, G. S. (2002). A cognitive complexity metric applied to cognitive development. *Cognitive Psychology*, 45(2), 153-219. https://doi.org/10.1016/S0010-0285(02)00002-6 — verified (Crossref; PubMed 12528901 abstract checked)
- [@awh2007visual] Awh, E., Barton, B., & Vogel, E. K. (2007). Visual working memory represents a fixed number of items regardless of complexity. *Psychological Science*, 18(7), 622-628. https://doi.org/10.1111/j.1467-9280.2007.01949.x — verified (Crossref; PubMed 17614871; abstract checked)
- [@balaban2019neural] Balaban, H., Drew, T., & Luria, R. (2019). Neural evidence for an object-based pointer system underlying working memory. *Cortex*, 119, 362-372. https://doi.org/10.1016/j.cortex.2019.05.008 — verified (Crossref; PubMed 31195317 abstract checked)
- [@balakhonov2017crows] Balakhonov, D., & Rose, J. (2017). Crows rival monkeys in cognitive capacity. *Scientific Reports*, 7, 8809. https://doi.org/10.1038/s41598-017-09400-0 — verified (Crossref; PMC5562807 full text checked; two crows, behavioural only; claim narrowed)
- [@barnard2013inherently] Barnard, A. M., Hughes, K. D., Gerhardt, R. R., DiVincenti, L., Bovee, J. M., & Cantlon, J. F. (2013). Inherently analog quantity representations in olive baboons (*Papio anubis*). *Frontiers in Psychology*, 4, 253. https://doi.org/10.3389/fpsyg.2013.00253 — verified (Crossref; abstract checked; eight baboons)
- [@barner2007relation] Barner, D., Thalwitz, D., Wood, J., Yang, S.-J., & Carey, S. (2007). On the relation between the acquisition of singular-plural morpho-syntax and the conceptual distinction between one and more than one. *Developmental Science*, 10(3), 365-373. https://doi.org/10.1111/j.1467-7687.2007.00591.x — verified (Crossref; abstract checked; online April 2007)
- [@barner2008evidence] Barner, D., Wood, J., Hauser, M., & Carey, S. (2008). Evidence for a non-linguistic distinction between singular and plural sets in rhesus monkeys. *Cognition*, 107(2), 603-622. https://doi.org/10.1016/j.cognition.2007.11.010 — verified (Crossref; PubMed 18164282 abstract checked; Hauser co-author, not named in ORI notice, checked against govinfo text of 77 FR 54917)
- [@barth2006tracking] Barth, J., & Call, J. (2006). Tracking the displacement of objects: A series of tasks with great apes (*Pan troglodytes*, *Pan paniscus*, *Gorilla gorilla*, and *Pongo pygmaeus*) and young children (*Homo sapiens*). *Journal of Experimental Psychology: Animal Behavior Processes*, 32(3), 239-252. https://doi.org/10.1037/0097-7403.32.3.239 — verified (Crossref; abstract checked)
- [@bays2008dynamic] Bays, P. M., & Husain, M. (2008). Dynamic shifts of limited working memory resources in human vision. *Science*, 321(5890), 851-854. https://doi.org/10.1126/science.1158023 — verified (Crossref; abstract checked)
- [@bays2011storage] Bays, P. M., Wu, E. Y., & Husain, M. (2011). Storage and binding of object features in visual working memory. *Neuropsychologia*, 49(6), 1622-1631. https://doi.org/10.1016/j.neuropsychologia.2010.12.023 — verified (Crossref; PubMed 21172364 abstract checked; online 2010; authors' shared-resource reading added)
- [@block2023border] Block, N. (2023). *The Border Between Seeing and Thinking*. Oxford University Press. https://doi.org/10.1093/oso/9780197622223.001.0001 — verified (Crossref book record; chapter 5 abstract checked)
- [@brady2011review] Brady, T. F., Konkle, T., & Alvarez, G. A. (2011). A review of visual memory capacity: Beyond individual items and toward structured representations. *Journal of Vision*, 11(5), 4. https://doi.org/10.1167/11.5.4 — verified (Crossref; abstract checked)
- [@brady2013realworld] Brady, T. F., Konkle, T., Alvarez, G. A., & Oliva, A. (2013). Real-world objects are not represented as bound units: Independent forgetting of different object details from visual memory. *Journal of Experimental Psychology: General*, 142(3), 791-808. https://doi.org/10.1037/a0029649 — verified (Crossref; abstract checked)
- [@brandes2025cnns] Brandes, T. N. H. R., Groot, J. J., & Alhama, R. G. (2025). CNNs generalize numerosity across naturalistic stimuli without single-unit selectivity. In D. Barner, N. R. Bramley, A. Ruggeri, & C. M. Walker (Eds.), *Proceedings of the 47th Annual Conference of the Cognitive Science Society* (pp. 4934–4940). Cognitive Science Society. https://escholarship.org/uc/item/8791m5qc — verified (UvA-DARE and eScholarship records; full text read; added in pass p90, R12)
- [@buschman2011neural] Buschman, T. J., Siegel, M., Roy, J. E., & Miller, E. K. (2011). Neural substrates of cognitive capacity limitations. *PNAS*, 108(27), 11252-11255. https://doi.org/10.1073/pnas.1104666108 — verified (Crossref; abstract checked)
- [@cacchione2014phylogenetic] Cacchione, T., Hrubesch, C., & Call, J. (2014). Phylogenetic roots of quantity processing: Apes do not rely on object indexing to process quantities. *Cognitive Development*, 31, 79-95. https://doi.org/10.1016/j.cogdev.2014.04.002 — verified (Crossref; St Andrews research-portal abstract checked)
- [@cai2026perceptual] Cai, Y., Yu, S., Su, G., Harvey, B. M., Dumoulin, S. O., Liu, M., & Zhang, D. (2026). Perceptual rather than physical numerosity is encoded in human and learned neural networks. *Research Square* (preprint, not peer reviewed). https://doi.org/10.21203/rs.3.rs-9629021/v1 — verified (Crossref posted-content record; full text read; the manuscript's title page lists Yu first and Cai last; added in pass p90, R12)
- [@call2001object] Call, J. (2001). Object permanence in orangutans (*Pongo pygmaeus*), chimpanzees (*Pan troglodytes*), and children (*Homo sapiens*). *Journal of Comparative Psychology*, 115(2), 159-171. https://doi.org/10.1037/0735-7036.115.2.159 — verified (Crossref; abstract checked)
- [@cantlon2006shared] Cantlon, J. F., & Brannon, E. M. (2006). Shared system for ordering small and large numbers in monkeys and humans. *Psychological Science*, 17(5), 401-406. https://doi.org/10.1111/j.1467-9280.2006.01719.x — verified (Crossref; abstract checked)
- [@carey2001infants] Carey, S., & Xu, F. (2001). Infants' knowledge of objects: Beyond object files and object tracking. *Cognition*, 80(1-2), 179-213. https://doi.org/10.1016/S0010-0277(00)00154-2 — verified (Crossref; PubMed 11245844; full text checked)
- [@carey2009origin] Carey, S. (2009). *The Origin of Concepts*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780195367638.001.0001 — verified (Crossref monograph record)
- [@chapalain2025encoding] Chapalain, T., Thirion, B., & Eger, E. (2025). Encoding of numerosity with robustness to object and scene identity in biologically inspired object recognition networks. *Neural Computation*, 37(11), 1975–2010. https://doi.org/10.1162/neco.a.30 — verified (Crossref, PubMed 40811795; full text read in bioRxiv v2, 10.1101/2024.09.05.611433; added in pass p90, R12)
- [@cheries2006units] Cheries, E. W., Newman, G. E., Santos, L. R., & Scholl, B. J. (2006). Units of visual individuation in rhesus macaques: Objects or unbound features? *Perception*, 35(8), 1057-1071. https://doi.org/10.1068/p5551 — verified (Crossref; abstract checked)
- [@chiandetti2011intuitive] Chiandetti, C., & Vallortigara, G. (2011). Intuitive physical reasoning about occluded objects by inexperienced chicks. *Proceedings of the Royal Society B*, 278(1718), 2621-2627. https://doi.org/10.1098/rspb.2010.2381 — verified (Crossref, PubMed 21270036; abstract and methods checked; online January 2011; chicks were familiarised with the object disappearing behind identical screens, so learning-history wording narrowed)
- [@cho2026learning] Cho, Y., Lee, H., Deneuville, E., & Jang, J. (2026). Learning from natural images untangles number sense. arXiv:2611.33615 (preprint, not peer reviewed). https://arxiv.org/abs/2611.33615 — verified (arXiv API; full text read; added in pass p90, R12)
- [@collierbaker2004dogs] Collier-Baker, E., Davis, J. M., & Suddendorf, T. (2004). Do dogs (*Canis familiaris*) understand invisible displacement? *Journal of Comparative Psychology*, 118(4), 421-433. https://doi.org/10.1037/0735-7036.118.4.421 — verified (Crossref, PubMed 15584779; abstract checked)
- [@cornero2024object] Cornero, F. M., & Clayton, N. S. (2024). Object permanence in rooks (*Corvus frugilegus*): Individual differences and behavioral considerations. *Learning & Behavior*, 53(1), 93-113 (online 2024). https://doi.org/10.3758/s13420-024-00637-0 — verified (Crossref; abstract checked: one rook reached Stage 6b, the others Stages 5a-6a)
- [@cowan2001magical] Cowan, N. (2001). The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences*, 24(1), 87-114. https://doi.org/10.1017/S0140525X01003922 — verified (Crossref; abstract checked)
- [@csibra2000gamma] Csibra, G., Davis, G., Spratling, M. W., & Johnson, M. H. (2000). Gamma oscillations and object processing in the infant brain. *Science*, 290(5496), 1582-1585. https://doi.org/10.1126/science.290.5496.1582 — verified (Crossref; abstract checked)
- [@delvenne2004visual] Delvenne, J.-F., & Bruyer, R. (2004). Does visual short-term memory store bound features? *Visual Cognition*, 11(1), 1-27. https://doi.org/10.1080/13506280344000167 — verified (Crossref; OpenAlex abstract checked; online 2003)
- [@doumas2008theory] Doumas, L. A. A., Hummel, J. E., & Sandhofer, C. M. (2008). A theory of the discovery and predication of relational concepts. *Psychological Review*, 115(1), 1-43. https://doi.org/10.1037/0033-295X.115.1.1 — verified (Crossref; OpenAlex abstract checked; correction 120(3):543, 2013, https://doi.org/10.1037/a0032966)
- [@elmore2011visual] Elmore, L. C., Ma, W. J., Magnotti, J. F., Leising, K. J., Passaro, A. D., Katz, J. S., & Wright, A. A. (2011). Visual short-term memory compared in rhesus monkeys and humans. *Current Biology*, 21(11), 975-979. https://doi.org/10.1016/j.cub.2011.04.031 — verified (Crossref, PubMed 21596568; abstract checked)
- [@feigenson2002representations] Feigenson, L., Carey, S., & Hauser, M. (2002). The representations underlying infants' choice of more: Object files versus analog magnitudes. *Psychological Science*, 13(2), 150-156. https://doi.org/10.1111/1467-9280.00427 — verified (Crossref; abstract checked; Hauser co-author, not named in ORI notice, checked against Federal Register 2012-21992)
- [@feigenson2003tracking] Feigenson, L., & Carey, S. (2003). Tracking individuals via object-files: Evidence from infants' manual search. *Developmental Science*, 6(5), 568-584. https://doi.org/10.1111/1467-7687.00313 — verified (Crossref; abstract checked)
- [@feigenson2004core] Feigenson, L., Dehaene, S., & Spelke, E. (2004). Core systems of number. *Trends in Cognitive Sciences*, 8(7), 307-314. https://doi.org/10.1016/j.tics.2004.05.002 — verified (Crossref, PubMed 15242690; abstract checked)
- [@feigenson2005limits] Feigenson, L., & Carey, S. (2005). On the limits of infants' quantification of small object arrays. *Cognition*, 97(3), 295-313. https://doi.org/10.1016/j.cognition.2004.09.010 — verified (Crossref, PubMed 16260263; abstract checked; online December 2004)
- [@flombaum2004dynamic] Flombaum, J. I., Kundey, S. M., Santos, L. R., & Scholl, B. J. (2004). Dynamic object individuation in rhesus macaques: A study of the tunnel effect. *Psychological Science*, 15(12), 795-800. https://doi.org/10.1111/j.0956-7976.2004.00758.x — verified (Crossref; abstract checked)
- [@flombaum2005rhesus] Flombaum, J. I., Junge, J. A., & Hauser, M. D. (2005). Rhesus monkeys (*Macaca mulatta*) spontaneously compute addition operations over large numbers. *Cognition*, 97(3), 315-325. https://doi.org/10.1016/j.cognition.2004.09.004 — verified (Crossref, PubMed 16260264; abstract checked; Hauser co-author, not named in ORI notice, checked against Federal Register 2012-21992)
- [@fontanari2011object] Fontanari, L., Rugani, R., Regolin, L., & Vallortigara, G. (2011). Object individuation in 3-day-old chicks: Use of property and spatiotemporal information. *Developmental Science*, 14(5), 1235-1244. https://doi.org/10.1111/j.1467-7687.2011.01074.x — verified (Crossref; OpenAlex abstract checked)
- [@fontanari2014use] Fontanari, L., Rugani, R., Regolin, L., & Vallortigara, G. (2014). Use of kind information for object individuation in young domestic chicks. *Animal Cognition*, 17(4), 925-935 (online 2013). https://doi.org/10.1007/s10071-013-0725-9 — verified (Crossref, PubMed 24368707; abstract checked; online December 2013)
- [@fougnie2011object] Fougnie, D., & Alvarez, G. A. (2011). Object features fail independently in visual working memory: Evidence for a probabilistic feature-store model. *Journal of Vision*, 11(12), 3. https://doi.org/10.1167/11.12.3 — verified (Crossref, PubMed 21980189; abstract checked)
- [@futo2010communicative] Futó, J., Téglás, E., Csibra, G., & Gergely, G. (2010). Communicative function demonstration induces kind-based artifact representation in preverbal infants. *Cognition*, 117(1), 1-8. https://doi.org/10.1016/j.cognition.2010.06.003 — verified (Crossref, PubMed 20605019; abstract checked)
- [@gentner1998deep] Gentner, D., & Rattermann, M. J. (1998). Deep thinking in children: The case for knowledge change in analogical development. *Behavioral and Brain Sciences*, 21(6), 837-838. https://doi.org/10.1017/S0140525X9829176X — verified (Crossref; abstract checked; BBS commentary on Halford, Wilson & Phillips 1998)
- [@gibson2011qualitative] Gibson, B., Wasserman, E., & Luck, S. J. (2011). Qualitative similarities in the visual short-term memory of pigeons and people. *Psychonomic Bulletin & Review*, 18(5), 979-984. https://doi.org/10.3758/s13423-011-0132-7 — verified (Crossref, PubMed 21748417; abstract checked)
- [@gillan1981reasoning] Gillan, D. J., Premack, D., & Woodruff, G. (1981). Reasoning in the chimpanzee: I. Analogical reasoning. *Journal of Experimental Psychology: Animal Behavior Processes*, 7(1), 1-17. https://doi.org/10.1037/0097-7403.7.1.1 — verified (Crossref; OpenAlex abstract checked; one language-trained chimpanzee, Sarah)
- [@goswami1998relational] Goswami, U. (1998). Is relational complexity a useful metric for cognitive development? *Behavioral and Brain Sciences*, 21(6), 838-839. https://doi.org/10.1017/S0140525X98301764 — verified (Crossref; abstract checked; BBS commentary on Halford, Wilson & Phillips 1998)
- [@green2021object] Green, E. J., & Quilty-Dunn, J. (2021). What is an object file? *British Journal for the Philosophy of Science*, 72(3), 665-699. https://doi.org/10.1093/bjps/axx055 — verified (Crossref; OpenAlex abstract checked; advance access 2017)
- [@hahn2021working] Hahn, L. A., Balakhonov, D., Fongaro, E., Nieder, A., & Rose, J. (2021). Working memory capacity of crows and monkeys arises from similar neuronal computations. *eLife*, 10, e72783. https://doi.org/10.7554/eLife.72783 — verified (Crossref, PubMed 34859781; abstract checked; bioRxiv preprint superseded)
- [@hakim2019dissecting] Hakim, N., Adam, K. C. S., Gunseli, E., Awh, E., & Vogel, E. K. (2019). Dissecting the neural focus of attention reveals distinct processes for spatial attention and object-based storage in visual working memory. *Psychological Science*, 30(4), 526-540. https://doi.org/10.1177/0956797619830384 — verified (Crossref, PubMed 30817220; abstract checked)
- [@halford1998processing] Halford, G. S., Wilson, W. H., & Phillips, S. (1998). Processing capacity defined by relational complexity: Implications for comparative, developmental, and cognitive psychology. *Behavioral and Brain Sciences*, 21(6), 803-831. https://doi.org/10.1017/S0140525X98001769 — verified (Crossref, OpenAlex; abstract checked)
- [@halford1998relational] Halford, G. S., Wilson, W. H., & Phillips, S. (1998). Relational complexity metric is effective when assessments are based on actual cognitive processes. *Behavioral and Brain Sciences*, 21(6), 848-860. https://doi.org/10.1017/S0140525X98401766 — verified (Crossref; abstract checked; authors' response to BBS commentaries)
- [@halford2005variables] Halford, G. S., Baker, R., McCredden, J. E., & Bain, J. D. (2005). How many variables can humans process? *Psychological Science*, 16(1), 70-76. https://doi.org/10.1111/j.0956-7976.2005.00782.x — verified (Crossref; abstract checked)
- [@halford2007separating] Halford, G. S., Cowan, N., & Andrews, G. (2007). Separating cognitive capacity from knowledge: A new hypothesis. *Trends in Cognitive Sciences*, 11(6), 236-242. https://doi.org/10.1016/j.tics.2007.04.001 — verified (Crossref; PubMed 17475538 abstract checked)
- [@halford2010relational] Halford, G. S., Wilson, W. H., & Phillips, S. (2010). Relational knowledge: The foundation of higher cognition. *Trends in Cognitive Sciences*, 14(11), 497-505. https://doi.org/10.1016/j.tics.2010.08.005 — verified (Crossref; PubMed 20884275 abstract checked)
- [@hanus2007discrete] Hanus, D., & Call, J. (2007). Discrete quantity judgments in the great apes (*Pan paniscus*, *Pan troglodytes*, *Gorilla gorilla*, *Pongo pygmaeus*): The effect of presenting whole sets versus item-by-item. *Journal of Comparative Psychology*, 121(3), 241-249. https://doi.org/10.1037/0735-7036.121.3.241 — verified (Crossref; OpenAlex abstract checked)
- [@hardman2015remembering] Hardman, K. O., & Cowan, N. (2015). Remembering complex objects in visual working memory: Do capacity limits restrict objects or features? *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 41(2), 325-347. https://doi.org/10.1037/xlm0000031 — verified (Crossref; PubMed 25089739 abstract checked; erratum 41(3):930-931, https://doi.org/10.1037/xlm0000134)
- [@hauser2000spontaneous] Hauser, M. D., Carey, S., & Hauser, L. B. (2000). Spontaneous number representation in semi-free-ranging rhesus monkeys. *Proceedings of the Royal Society of London B*, 267(1445), 829-833. https://doi.org/10.1098/rspb.2000.1078 — verified (Crossref; OpenAlex abstract checked; not named in ORI notice)
- [@hauser2003spontaneous] Hauser, M. D., & Carey, S. (2003). Spontaneous representations of small numbers of objects by rhesus macaques: Examinations of content and format. *Cognitive Psychology*, 47(4), 367-401. https://doi.org/10.1016/S0010-0285(03)00050-1 — verified (Crossref; PubMed 14642289 abstract checked; not named in ORI notice; evidence-table result cell corrected)
- [@hoffmann2011ontogeny] Hoffmann, A., Rüttler, V., & Nieder, A. (2011). Ontogeny of object permanence and object tracking in the carrion crow, *Corvus corone*. *Animal Behaviour*, 82(2), 359-367. https://doi.org/10.1016/j.anbehav.2011.05.012 — verified (Crossref; abstract via search summaries of the publisher record: six hand-raised crows, Stage 6 except task 15)
- [@hummel1997distributed] Hummel, J. E., & Holyoak, K. J. (1997). Distributed representations of structure: A theory of analogical access and mapping. *Psychological Review*, 104(3), 427-466. https://doi.org/10.1037/0033-295X.104.3.427 — verified (Crossref; OpenAlex abstract checked)
- [@hummel2003symbolic] Hummel, J. E., & Holyoak, K. J. (2003). A symbolic-connectionist theory of relational inference and generalization. *Psychological Review*, 110(2), 220-264. https://doi.org/10.1037/0033-295X.110.2.220 — verified (Crossref; OpenAlex abstract checked)
- [@jaakkola2014animals] Jaakkola, K. (2014). Do animals understand invisible displacement? A critical review. *Journal of Comparative Psychology*, 128(3), 225-239. https://doi.org/10.1037/a0035675 — verified (Crossref; OpenAlex abstract checked)
- [@kahneman1992reviewing] Kahneman, D., Treisman, A., & Gibbs, B. J. (1992). The reviewing of object files: Object-specific integration of information. *Cognitive Psychology*, 24(2), 175-219. https://doi.org/10.1016/0010-0285(92)90007-O — verified (Crossref; PubMed 1582172 abstract checked)
- [@kaldy2003identification] Káldy, Z., & Leslie, A. M. (2003). Identification of objects in 9-month-old infants: Integrating 'what' and 'where' information. *Developmental Science*, 6(3), 360-373. https://doi.org/10.1111/1467-7687.00290 — verified (Crossref; abstract checked; online May 2003)
- [@kaldy2005memory] Káldy, Z., & Leslie, A. M. (2005). A memory span of one? Object identification in 6.5-month-old infants. *Cognition*, 97(2), 153-177. https://doi.org/10.1016/j.cognition.2004.09.009 — verified (Crossref; PubMed 16226561 abstract checked)
- [@karami2025investigation] Karami, A., Truong, N., & Piazza, M. (2025). Investigation of numerosity representation in convolution neural networks. In *Proceedings of Cognitive Computational Neuroscience 2025* (CCN 2025, Amsterdam). https://doi.org/10.32470/4j01408 — verified (Crossref; University of Trento IRIS record and open-access PDF; full text read; added in pass p90, R12)
- [@kaufman2003representing] Kaufman, J., Csibra, G., & Johnson, M. H. (2003). Representing occluded objects in the human infant brain. *Proceedings of the Royal Society of London B*, 270(Suppl. 2), S140-S143. https://doi.org/10.1098/rsbl.2003.0067 — verified (Crossref; PubMed 14667363 abstract checked; Biology Letters supplement)
- [@kaufman2005oscillatory] Kaufman, J., Csibra, G., & Johnson, M. H. (2005). Oscillatory activity in the infant brain reflects object maintenance. *PNAS*, 102(42), 15271-15274. https://doi.org/10.1073/pnas.0507626102 — verified (Crossref; abstract checked)
- [@kibbe2011infants] Kibbe, M. M., & Leslie, A. M. (2011). What do infants remember when they forget? Location and identity in 6-month-olds' memory for objects. *Psychological Science*, 22(12), 1500-1505. https://doi.org/10.1177/0956797611420165 — verified (Crossref; abstract checked)
- [@kibbe2013object] Kibbe, M. M., & Leslie, A. M. (2013). What's the object of object working memory in infancy? Unraveling 'what' and 'how many'. *Cognitive Psychology*, 66(4), 380-404. https://doi.org/10.1016/j.cogpsych.2013.05.001 — verified (Crossref; PubMed 23770623 abstract checked)
- [@kibbe2019conceptually] Kibbe, M. M., & Leslie, A. M. (2019). Conceptually rich, perceptually sparse: Object representations in 6-month-old infants' working memory. *Psychological Science*, 30(3), 362-375. https://doi.org/10.1177/0956797618817754 — verified (Crossref; abstract checked)
- [@kim2021visual] Kim, G., Jang, J., Baek, S., Song, M., & Paik, S.-B. (2021). Visual number sense in untrained deep neural networks. *Science Advances*, 7(1), eabd6127. https://doi.org/10.1126/sciadv.abd6127 — verified (Crossref; PubMed 33523851; PMC7775775 full text checked for Weber-Fechner tuning)
- [@knops2014shared] Knops, A., Piazza, M., Sengupta, R., Eger, E., & Melcher, D. (2014). A shared, flexible neural map architecture reflects capacity limits in both visual short-term memory and enumeration. *Journal of Neuroscience*, 34(30), 9857-9866. https://doi.org/10.1523/JNEUROSCI.2758-13.2014 — verified (Crossref; OpenAlex abstract checked)
- [@kobylkov2022number] Kobylkov, D., Mayer, U., Zanon, M., & Vallortigara, G. (2022). Number neurons in the nidopallium of young domestic chicks. *PNAS*, 119(32), e2201039119. https://doi.org/10.1073/pnas.2201039119 — verified (Crossref; PubMed 35917348; PMC9371667 checked: chicks numerically naive)
- [@krojgaard2004review] Krøjgaard, P. (2004). A review of object individuation in infancy. *British Journal of Developmental Psychology*, 22(2), 159-183. https://doi.org/10.1348/026151004323044555 — verified (Crossref; abstract checked; online 2010 backfile)
- [@kroger2002recruitment] Kroger, J. K., Sabb, F. W., Fales, C. L., Bookheimer, S. Y., Cohen, M. S., & Holyoak, K. J. (2002). Recruitment of anterior dorsolateral prefrontal cortex in human reasoning: A parametric study of relational complexity. *Cerebral Cortex*, 12(5), 477-485. https://doi.org/10.1093/cercor/12.5.477 — verified (Crossref; PubMed 11950765 confirms all six authors; abstract checked)
- [@krusche2010quantity] Krusche, P., Uller, C., & Dicke, U. (2010). Quantity discrimination in salamanders. *Journal of Experimental Biology*, 213(11), 1822-1828. https://doi.org/10.1242/jeb.039297 — verified (Crossref, PubMed 20472768; abstract and methods checked: species were *Plethodon shermani* and *P. metcalfi*, not red-backed salamanders; finding 19 wording corrected)
- [@leslie1998indexing] Leslie, A. M., Xu, F., Tremoulet, P. D., & Scholl, B. J. (1998). Indexing and the object concept: Developing 'what' and 'where' systems. *Trends in Cognitive Sciences*, 2(1), 10-18. https://doi.org/10.1016/S1364-6613(97)01113-3 — verified (Crossref, PubMed 21244957; abstract checked)
- [@leung2016oscillatory] Leung, S., Mareschal, D., Rowsell, R., Simpson, D., Iaria, L., Grbic, A., & Kaufman, J. (2016). Oscillatory activity in the infant brain and the representation of small numbers. *Frontiers in Systems Neuroscience*, 10, 4. https://doi.org/10.3389/fnsys.2016.00004 — verified (Crossref, PubMed 26903821; abstract checked: two vs one object only, right occipital; "scales" wording in Challenges 7 narrowed)
- [@lin2021objectfile] Lin, Y., Li, J., Gertner, Y., Ng, W., Fisher, C. L., & Baillargeon, R. (2021). How do the object-file and physical-reasoning systems interact? Evidence from priming effects with object arrays or novel labels. *Cognitive Psychology*, 125, 101368. https://doi.org/10.1016/j.cogpsych.2020.101368 — verified (Crossref, PubMed 33421683; abstract checked; priming result attributed to Lin and colleagues, event context added)
- [@luck1997capacity] Luck, S. J., & Vogel, E. K. (1997). The capacity of visual working memory for features and conjunctions. *Nature*, 390(6657), 279-281. https://doi.org/10.1038/36846 — verified (Crossref, PubMed 9384378; abstract checked)
- [@luck2013visual] Luck, S. J., & Vogel, E. K. (2013). Visual working memory capacity: From psychophysics and neurobiology to individual differences. *Trends in Cognitive Sciences*, 17(8), 391-400. https://doi.org/10.1016/j.tics.2013.06.006 — verified (Crossref, PubMed 23850263; PMC3729738 full text checked; Challenges 8 wording narrowed)
- [@luria2011shape] Luria, R., & Vogel, E. K. (2011). Shape and color conjunction stimuli are represented as bound objects in visual working memory. *Neuropsychologia*, 49(6), 1632-1639. https://doi.org/10.1016/j.neuropsychologia.2010.11.031 — verified (Crossref, PubMed 21145333; abstract checked)
- [@ma2014changing] Ma, W. J., Husain, M., & Bays, P. M. (2014). Changing concepts of working memory. *Nature Neuroscience*, 17(3), 347-356. https://doi.org/10.1038/nn.3655 — verified (Crossref, PubMed 24569831; abstract checked)
- [@mareschal2003what] Mareschal, D., & Johnson, M. H. (2003). The "what" and "where" of object representations in infancy. *Cognition*, 88(3), 259-276. https://doi.org/10.1016/S0010-0277(03)00039-8 — verified (Crossref, PubMed 12804813; abstract checked: which of identity or location is kept depends on object type)
- [@markov2021realworld] Markov, Y. A., Utochkin, I. S., & Brady, T. F. (2021). Real-world objects are not stored in holistic representations in visual working memory. *Journal of Vision*, 21(3), 18. https://doi.org/10.1167/jov.21.3.18 — verified (Crossref, PubMed 33729452; abstract checked; PsyArXiv preprint 2019)
- [@mascalzoni2010innate] Mascalzoni, E., Regolin, L., & Vallortigara, G. (2010). Innate sensitivity for self-propelled causal agency in newly hatched chicks. *PNAS*, 107(9), 4483-4485. https://doi.org/10.1073/pnas.0908792107 — verified (Crossref, PubMed 20160095; abstract checked)
- [@mendes2008ape] Mendes, N., Rakoczy, H., & Call, J. (2008). Ape metaphysics: Object individuation without language. *Cognition*, 106(2), 730-749. https://doi.org/10.1016/j.cognition.2007.04.007 — verified (Crossref, PubMed 17537418; abstract checked; MeSH lists chimpanzees, bonobos and gorillas)
- [@mendes2011primates] Mendes, N., Rakoczy, H., & Call, J. (2011). Primates do not spontaneously use shape properties for object individuation: A competence or a performance problem? *Animal Cognition*, 14(3), 407-414. https://doi.org/10.1007/s10071-010-0375-0 — verified (Crossref, PubMed 21221692; abstract checked; 25 great apes; online January 2011)
- [@mistry2023learning] Mistry, P. K., Strock, A., Liu, R., Young, G., & Menon, V. (2023). Learning-induced reorganization of number neurons and emergence of numerical representations in a biologically inspired neural network. *Nature Communications*, 14, 3843. https://doi.org/10.1038/s41467-023-39548-5 — verified (Crossref, PubMed 37386013; full text PMC10310708 read; added in pass p90, R12)
- [@nasr2019number] Nasr, K., Viswanathan, P., & Nieder, A. (2019). Number detectors spontaneously emerge in a deep neural network designed for visual object recognition. *Science Advances*, 5(5), eaav7903. https://doi.org/10.1126/sciadv.aav7903 — verified (Crossref, PubMed 31086820; abstract checked)
- [@ngiam2023distinguishing] Ngiam, W. X. Q., Foster, J. J., Adam, K. C. S., & Awh, E. (2023). Distinguishing guesses from fuzzy memories: Further evidence for item limits in visual working memory. *Attention, Perception, & Psychophysics*, 85(5), 1695-1709 (online 2022). https://doi.org/10.3758/s13414-022-02631-y — verified (Crossref, PubMed 36539572; abstract checked)
- [@nieder2025neuronal] Nieder, A. (2025). Neuronal mechanisms enhancing selectivity of the innate number sense via learning. *Cerebral Cortex*, 35(2), bhaf019. https://doi.org/10.1093/cercor/bhaf019 — verified (Crossref, PubMed 39932131, OpenAlex; commentary on Lorenzi et al. 2025; text read on the publisher page; does not cite network studies; added in pass p91, S04)
- [@nieder2025numerosity] Nieder, A. (2025). Numerosity coding in the brain: From early visual processing to abstract representations. *Cerebral Cortex*, 35(7), bhaf180. https://doi.org/10.1093/cercor/bhaf180 — verified (Crossref, PubMed 40635267, OpenAlex; text read on the publisher page; added in pass p91, S04)
- [@nieder2026making] Nieder, A. (2026). The making of number: From content to representation. *Trends in Cognitive Sciences*, 30(10), 933-945. https://doi.org/10.1016/j.tics.2025.12.011 — verified (Crossref, PubMed 41688296, OpenAlex; abstract and Crossref reference list read; full text not opened; added in pass p91, S04)
- [@oakes2006rapid] Oakes, L. M., Ross-Sheehy, S., & Luck, S. J. (2006). Rapid development of feature binding in visual short-term memory. *Psychological Science*, 17(9), 781-787. https://doi.org/10.1111/j.1467-9280.2006.01782.x — verified (Crossref, PubMed 16984295; abstract checked; N = 144)
- [@olson2002visual] Olson, I. R., & Jiang, Y. (2002). Is visual short-term memory object based? Rejection of the "strong-object" hypothesis. *Perception & Psychophysics*, 64(7), 1055-1067. https://doi.org/10.3758/BF03194756 — verified (Crossref, PubMed 12489661; abstract checked; weak-object qualification added to finding 46)
- [@ori2012findings] Office of Research Integrity, US Department of Health and Human Services. (2012). Findings of research misconduct [Marc Hauser]. *Federal Register*, 77(173), 54917-54919 (6 September 2012; document 2012-21992). https://www.federalregister.gov/documents/2012/09/06/2012-21992/findings-of-research-misconduct — verified (non-peer-reviewed government record; federalregister.gov API metadata and full text checked; govinfo confirms volume 77, issue 173)
- [@pandey2024parallel] Pandey, L., Lee, D., Wood, S. M. W., & Wood, J. N. (2024). Parallel development of object recognition in newborn chicks and deep neural networks. *PLOS Computational Biology*, 20(12), e1012600. https://doi.org/10.1371/journal.pcbi.1012600 — verified (Crossref, PubMed 39621774; abstract checked; from the Wood lab)
- [@penn2008darwinsa] Penn, D. C., Holyoak, K. J., & Povinelli, D. J. (2008). Darwin's mistake: Explaining the discontinuity between human and nonhuman minds. *Behavioral and Brain Sciences*, 31(2), 109-130. https://doi.org/10.1017/S0140525X08003543 — verified (Crossref, PubMed 18479531; abstract checked; target article 109-130, commentaries and response 130-178)
- [@pepperberg1990object] Pepperberg, I. M., & Funk, M. S. (1990). Object permanence in four species of psittacine birds: An African Grey parrot (*Psittacus erithacus*), an Illiger mini macaw (*Ara maracana*), a parakeet (*Melopsittacus undulatus*), and a cockatiel (*Nymphicus hollandicus*). *Animal Learning & Behavior*, 18(1), 97-108. https://doi.org/10.3758/BF03205244 — verified (Crossref, OpenAlex; abstract from the Semantic Scholar record via Consensus: all four birds "showed Stage 6 competence"; per-task results not checked)
- [@pepperberg2015reply] Pepperberg, I. M. (2015). Reply to Jaakkola (2014): "Do animals understand invisible displacement? A critical review". *Journal of Comparative Psychology*, 129(2), 198-201. https://doi.org/10.1037/a0038319 — verified (Crossref, PubMed 25984939; abstract checked; a rejoinder by Jaakkola, J. Comp. Psychol. 2015, exists and is not cited here)
- [@phillips2007evidence] Phillips, W., & Santos, L. R. (2007). Evidence for kind representations in the absence of language: Experiments with rhesus monkeys (*Macaca mulatta*). *Cognition*, 102(3), 455-463. https://doi.org/10.1016/j.cognition.2006.01.009 — verified (Crossref, PubMed 16516187; abstract checked)
- [@phillips2010essentialism] Phillips, W., Shankar, M., & Santos, L. R. (2010). Essentialism in the absence of language? Evidence from rhesus monkeys (*Macaca mulatta*). *Developmental Science*, 13(4), F1-F7. https://doi.org/10.1111/j.1467-7687.2010.00982.x — verified (Crossref; PubMed 20590717 confirms pages F1-F7; abstract checked)
- [@piazza2011subitizing] Piazza, M., Fumarola, A., Chinello, A., & Melcher, D. (2011). Subitizing reflects visuo-spatial object individuation capacity. *Cognition*, 121(1), 147-153. https://doi.org/10.1016/j.cognition.2011.05.007 — verified (Crossref, PubMed 21679934; abstract checked)
- [@piloto2022intuitive] Piloto, L. S., Weinstein, A., Battaglia, P., & Botvinick, M. (2022). Intuitive physics learning in a deep-learning model inspired by developmental psychology. *Nature Human Behaviour*, 6(9), 1257-1267. https://doi.org/10.1038/s41562-022-01394-8 — verified (Crossref, PubMed 35817932; PMC9489531 full text checked: ground-truth segmentation masks supply objects and cross-frame correspondence, flat baselines severely diminished or absent; claims qualified; publisher correction 6(8):1181)
- [@plate1998chunks] Plate, T. A. (1998). Chunks, bindings, STAR, and Holographic Reduced Representations. *Behavioral and Brain Sciences*, 21(6), 844-845. https://doi.org/10.1017/S0140525X98361762 — verified (Crossref; abstract checked: argues vector-based relational schemes are not as clearly in STAR's favour as Halford et al. portray)
- [@pollok2000development] Pollok, B., Prior, H., & Güntürkün, O. (2000). Development of object permanence in food-storing magpies (*Pica pica*). *Journal of Comparative Psychology*, 114(2), 148-157. https://doi.org/10.1037/0735-7036.114.2.148 — verified (Crossref, PubMed 10890586; abstract checked)
- [@pomiechowska2021nonverbal] Pomiechowska, B., & Gliga, T. (2021). Nonverbal category knowledge limits the amount of information encoded in object representations: EEG evidence from 12-month-old infants. *Royal Society Open Science*, 8(3), 200782. https://doi.org/10.1098/rsos.200782 — verified (Crossref; abstract checked; N = 48 12-month-olds)
- [@prasad2019using] Prasad, A., Wood, S. M. W., & Wood, J. N. (2019). Using automated controlled rearing to explore the origins of object permanence. *Developmental Science*, 22(3), e12796. https://doi.org/10.1111/desc.12796 — verified (Crossref; abstract checked; use in Challenge 1 qualified)
- [@pratte2017accounting] Pratte, M. S., Park, Y. E., Rademaker, R. L., & Tong, F. (2017). Accounting for stimulus-specific variation in precision reveals a discrete capacity limit in visual working memory. *Journal of Experimental Psychology: Human Perception and Performance*, 43(1), 6-17. https://doi.org/10.1037/xhp0000302 — verified (Crossref; abstract checked)
- [@puneeth2016neural] Puneeth, N. C., & Arun, S. P. (2016). A neural substrate for object permanence in monkey inferotemporal cortex. *Scientific Reports*, 6, 30808. https://doi.org/10.1038/srep30808 — verified (Crossref, PubMed 27484111; PMC4971456 full text checked: two monkeys, small subpopulation of neurons; claim qualified)
- [@pylyshyn1988tracking] Pylyshyn, Z. W., & Storm, R. W. (1988). Tracking multiple independent targets: Evidence for a parallel tracking mechanism. *Spatial Vision*, 3(3), 179-197. https://doi.org/10.1163/156856888X00122 — verified (Crossref; OpenAlex abstract checked: up to 5 targets among 10 identical moving objects)
- [@pylyshyn1989role] Pylyshyn, Z. (1989). The role of location indexes in spatial perception: A sketch of the FINST spatial-index model. *Cognition*, 32(1), 65-97. https://doi.org/10.1016/0010-0277(89)90014-0 — verified (Crossref, PubMed 2752706; abstract checked)
- [@pylyshyn2001visual] Pylyshyn, Z. W. (2001). Visual indexes, preconceptual objects, and situated vision. *Cognition*, 80(1-2), 127-158. https://doi.org/10.1016/S0010-0277(00)00156-6 — verified (Crossref, PubMed 11245842; abstract checked)
- [@quiltydunn2023best] Quilty-Dunn, J., Porot, N., & Mandelbaum, E. (2023). The best game in town: The reemergence of the language-of-thought hypothesis across the cognitive sciences. *Behavioral and Brain Sciences*, 46, e261 (online 2022). https://doi.org/10.1017/S0140525X22002849 — verified (Crossref; abstract and preprint section 4.1 checked: object files said to have discrete constituents, role-filler independence, predicate-argument structure and abstract content)
- [@regolin1995perception] Regolin, L., & Vallortigara, G. (1995). Perception of partly occluded objects by young chicks. *Perception & Psychophysics*, 57(7), 971-976. https://doi.org/10.3758/BF03205456 — verified (Crossref, PubMed 8532500; abstract checked)
- [@rosasalva2015roots] Rosa-Salva, O., Mayer, U., & Vallortigara, G. (2015). Roots of a social brain: Developmental models of emerging animacy-detection mechanisms. *Neuroscience & Biobehavioral Reviews*, 50, 150-168. https://doi.org/10.1016/j.neubiorev.2014.12.015 — verified (Crossref, PubMed 25544151; abstract checked; Crossref and PubMed give the surname as "Rosa Salva")
- [@rosssheehy2003development] Ross-Sheehy, S., Oakes, L. M., & Luck, S. J. (2003). The development of visual short-term memory capacity in infants. *Child Development*, 74(6), 1807-1822. https://doi.org/10.1046/j.1467-8624.2003.00639.x — verified (Crossref; abstract checked)
- [@rouder2008assessment] Rouder, J. N., Morey, R. D., Cowan, N., Zwilling, C. E., Morey, C. C., & Pratte, M. S. (2008). An assessment of fixed-capacity models of visual working memory. *PNAS*, 105(16), 5975-5979. https://doi.org/10.1073/pnas.0711295105 — verified (Crossref; abstract checked)
- [@rugani2008discrimination] Rugani, R., Regolin, L., & Vallortigara, G. (2008). Discrimination of small numerosities in young chicks. *Journal of Experimental Psychology: Animal Behavior Processes*, 34(3), 388-399. https://doi.org/10.1037/0097-7403.34.3.388 — verified (Crossref, PubMed 18665721; abstract checked)
- [@rugani2009arithmetic] Rugani, R., Fontanari, L., Simoni, E., Regolin, L., & Vallortigara, G. (2009). Arithmetic in newborn chicks. *Proceedings of the Royal Society B*, 276(1666), 2451-2460. https://doi.org/10.1098/rspb.2009.0044 — verified (Crossref; abstract checked)
- [@rugani2014small] Rugani, R., Vallortigara, G., & Regolin, L. (2014). From small to large: Numerical discrimination by young domestic chicks (*Gallus gallus*). *Journal of Comparative Psychology*, 128(2), 163-171. https://doi.org/10.1037/a0034513 — verified (Crossref; abstract checked; online 2013; correction 128(3):250; use in Challenge 3 corrected, full text not checked)
- [@santos2002object] Santos, L. R., Sulkowski, G. M., Spaepen, G. M., & Hauser, M. D. (2002). Object individuation using property/kind information in rhesus macaques (*Macaca mulatta*). *Cognition*, 83(3), 241-264. https://doi.org/10.1016/S0010-0277(02)00006-9 — verified (Crossref, PubMed 11934403; abstract checked; Hauser co-author, not named in ORI notice)
- [@scholl1999tracking] Scholl, B. J., & Pylyshyn, Z. W. (1999). Tracking multiple items through occlusion: Clues to visual objecthood. *Cognitive Psychology*, 38(2), 259-290. https://doi.org/10.1006/cogp.1998.0698 — verified (Crossref, PubMed 10090804; abstract checked)
- [@scholl2001objects] Scholl, B. J. (2001). Objects and attention: The state of the art. *Cognition*, 80(1-2), 1-46. https://doi.org/10.1016/S0010-0277(00)00152-9 — verified (Crossref, PubMed 11245838; abstract checked)
- [@schurgin2020psychophysical] Schurgin, M. W., Wixted, J. T., & Brady, T. F. (2020). Psychophysical scaling reveals a unified theory of visual memory strength. *Nature Human Behaviour*, 4(11), 1156-1172. https://doi.org/10.1038/s41562-020-00938-0 — verified (Crossref, PubMed 32895546; abstract checked; publisher correction 5(6):804, online October 2020)
- [@shin2017visual] Shin, H., & Ma, W. J. (2017). Visual short-term memory for oriented, colored objects. *Journal of Vision*, 17(9), 12. https://doi.org/10.1167/17.9.12 — verified (Crossref; OpenAlex abstract checked)
- [@stavans2019catastrophic] Stavans, M., Lin, Y., Wu, D., & Baillargeon, R. (2019). Catastrophic individuation failures in infancy: A new model and predictions. *Psychological Review*, 126(2), 196-225. https://doi.org/10.1037/rev0000136 — verified (Crossref; abstract checked)
- [@sweller1998measure] Sweller, J. (1998). Can we measure working memory without contamination from knowledge held in long-term memory? *Behavioral and Brain Sciences*, 21(6), 845-846. https://doi.org/10.1017/S0140525X98371769 — verified (Crossref; abstract checked: the commentary holds that telling relational-complexity effects from differences in expertise held in long-term memory is currently problematic)
- [@szabo2022young] Szabó, E., Chiandetti, C., Téglás, E., Versace, E., Csibra, G., Kovács, Á. M., & Vallortigara, G. (2022). Young domestic chicks spontaneously represent the absence of objects. *eLife*, 11, e67208. https://doi.org/10.7554/eLife.67208 — verified (Crossref; eLife abstract checked)
- [@thompson1997languagenaive] Thompson, R. K. R., Oden, D. L., & Boysen, S. T. (1997). Language-naive chimpanzees (*Pan troglodytes*) judge relations between relations in a conceptual matching-to-sample task. *Journal of Experimental Psychology: Animal Behavior Processes*, 23(1), 31-43. https://doi.org/10.1037/0097-7403.23.1.31 — verified (Crossref, PubMed 9008861; abstract checked: the chimpanzees had conditional and numeric token training)
- [@thyer2022storage] Thyer, W., Adam, K. C. S., Diaz, G. K., Velázquez Sánchez, I. N., Vogel, E. K., & Awh, E. (2022). Storage in visual working memory recruits a content-independent pointer system. *Psychological Science*, 33(10), 1680-1694. https://doi.org/10.1177/09567976221090923 — verified (Crossref, PubMed 36006809; abstract checked; online August 2022)
- [@todd2004capacity] Todd, J. J., & Marois, R. (2004). Capacity limit of visual short-term memory in human posterior parietal cortex. *Nature*, 428(6984), 751-754. https://doi.org/10.1038/nature02466 — verified (Crossref, PubMed 15085133; abstract checked)
- [@truong2026reassessing] Truong, N., Noei, S., & Karami, A. (2026). Reassessing number-detector units in convolutional neural networks. *bioRxiv* (preprint, not peer reviewed; presented at the NeurIPS 2024 Workshop on Behavioral Machine Learning). https://doi.org/10.64898/2026.03.07.710304 — verified (Crossref posted-content record, bioRxiv API; full text read; added in pass p90, R12)
- [@uller2001spontaneous] Uller, C., Hauser, M., & Carey, S. (2001). Spontaneous representation of number in cotton-top tamarins (*Saguinus oedipus*). *Journal of Comparative Psychology*, 115(3), 248-257. https://doi.org/10.1037/0735-7036.115.3.248 — verified (Crossref, PubMed 11594494; abstract checked: inconsistent outcomes were 1, 3, or one object of double mass; Hauser co-author, not named in ORI notice)
- [@uller2003salamanders] Uller, C., Jaeger, R., Guidry, G., & Martin, C. (2003). Salamanders (*Plethodon cinereus*) go for more: Rudiments of number in an amphibian. *Animal Cognition*, 6(2), 105-112. https://doi.org/10.1007/s10071-003-0167-x — verified (Crossref, PubMed 12709845; abstract checked; set sizes taken from Krusche, Uller & Dicke 2010; finding 19 corrected)
- [@utochkin2020independent] Utochkin, I. S., & Brady, T. F. (2020). Independent storage of different features of real-world objects in long-term memory. *Journal of Experimental Psychology: General*, 149(3), 530-549. https://doi.org/10.1037/xge0000664 — verified (Crossref, PubMed 31414858; abstract checked; online August 2019)
- [@vallortigara2012core] Vallortigara, G. (2012). Core knowledge of object, number, and geometry: A comparative and neural approach. *Cognitive Neuropsychology*, 29(1-2), 213-236. https://doi.org/10.1080/02643294.2012.654772 — verified (Crossref, PubMed 22292801; abstract checked)
- [@vandenberg2012variability] van den Berg, R., Shin, H., Chou, W.-C., George, R., & Ma, W. J. (2012). Variability in encoding precision accounts for visual short-term memory limitations. *PNAS*, 109(22), 8780-8785. https://doi.org/10.1073/pnas.1117465109 — verified (Crossref, PubMed 22582168; abstract checked)
- [@vandewalle2000bases] Van de Walle, G. A., Carey, S., & Prevor, M. (2000). Bases for object individuation in infancy: Evidence from manual search. *Journal of Cognition and Development*, 1(3), 249-280. https://doi.org/10.1207/S15327647JCD0103_1 — verified (Crossref; OpenAlex abstract checked)
- [@versace2018priors] Versace, E., Martinho-Truswell, A., Kacelnik, A., & Vallortigara, G. (2018). Priors in animal and artificial intelligence: Where does learning begin? *Trends in Cognitive Sciences*, 22(11), 963-965. https://doi.org/10.1016/j.tics.2018.07.005 — verified (Crossref, PubMed 30097305; abstract checked; short Forum article)
- [@vogel2004neural] Vogel, E. K., & Machizawa, M. G. (2004). Neural activity predicts individual differences in visual working memory capacity. *Nature*, 428(6984), 748-751. https://doi.org/10.1038/nature02447 — verified (Crossref, PubMed 15085132; abstract checked)
- [@volter2023dogs] Völter, C. J., Tomašić, A., Nipperdey, L., & Huber, L. (2023). Dogs' expectations about occlusion events: From expectancy violation to exploration. *Proceedings of the Royal Society B*, 290(2003), 20230696. https://doi.org/10.1098/rspb.2023.0696 — verified (Crossref, PubMed 37464755; abstract and methods checked, PMC10354481)
- [@waltz1999system] Waltz, J. A., Knowlton, B. J., Holyoak, K. J., Boone, K. B., Mishkin, F. S., de Menezes Santos, M., Thomas, C. R., & Miller, B. L. (1999). A system for relational reasoning in human prefrontal cortex. *Psychological Science*, 10(2), 119-125. https://doi.org/10.1111/1467-9280.00118 — verified (Crossref; abstract checked; eight-author list confirmed)
- [@wheeler2002binding] Wheeler, M. E., & Treisman, A. M. (2002). Binding in short-term visual memory. *Journal of Experimental Psychology: General*, 131(1), 48-64. https://doi.org/10.1037/0096-3445.131.1.48 — verified (Crossref, PubMed 11900102; abstract checked; internal debate 1 wording corrected)
- [@wilcox1998object] Wilcox, T., & Baillargeon, R. (1998). Object individuation in infancy: The use of featural information in reasoning about occlusion events. *Cognitive Psychology*, 37(2), 97-155. https://doi.org/10.1006/cogp.1998.0690 — verified (Crossref, PubMed 9878104; abstract checked)
- [@wilcox2009hemodynamic] Wilcox, T., Bortfeld, H., Woods, R., Wruck, E., Armstrong, J., & Boas, D. (2009). Hemodynamic changes in the infant cortex during the processing of featural and spatiotemporal information. *Neuropsychologia*, 47(3), 657-662. https://doi.org/10.1016/j.neuropsychologia.2008.11.014 — verified (Crossref, PubMed 19071143; full text checked, PMC2705971: probes over occipital and temporal cortex only; finding 45 corrected)
- [@wilcox2015object] Wilcox, T., & Biondi, M. (2015). Object processing in the infant: Lessons from neuroscience. *Trends in Cognitive Sciences*, 19(7), 406-413. https://doi.org/10.1016/j.tics.2015.04.009 — verified (Crossref, PubMed 26008625; full text checked, PMC4968402; finding 45 corrected)
- [@williams2022count] Williams, J. R., Robinson, M. M., Schurgin, M. W., Wixted, J. T., & Brady, T. F. (2022). You cannot "count" how many items people remember in visual working memory: The importance of signal detection-based measures for understanding change detection performance. *Journal of Experimental Psychology: Human Perception and Performance*, 48(12), 1390-1409. https://doi.org/10.1037/xhp0001055 — verified (Crossref, PubMed 36222675; abstract checked)
- [@wood2013newborn] Wood, J. N. (2013). Newborn chickens generate invariant object representations at the onset of visual object experience. *PNAS*, 110(34), 14000-14005. https://doi.org/10.1073/pnas.1308246110 — verified (Crossref, PubMed 23918372; abstract checked; finding 11 wording corrected)
- [@wood2014newly] Wood, J. N. (2014). Newly hatched chicks solve the visual binding problem. *Psychological Science*, 25(7), 1475-1481. https://doi.org/10.1177/0956797614528955 — verified (Crossref, PubMed 24840718; abstract checked)
- [@wood2020oneshot] Wood, J. N., & Wood, S. M. W. (2020). One-shot learning of view-invariant object representations in newborn chicks. *Cognition*, 199, 104192. https://doi.org/10.1016/j.cognition.2020.104192 — verified (Crossref, PubMed 32199170; abstract checked)
- [@wood2024object] Wood, J. N., Ullman, T. D., Wood, B. W., Spelke, E. S., & Wood, S. M. W. (2024). Object permanence in newborn chicks is robust against opposing evidence. arXiv:2402.14641. https://doi.org/10.48550/arXiv.2402.14641 — verified (preprint, not peer-reviewed; arXiv and DataCite metadata and abstract checked; no journal version found in Crossref or OpenAlex, December 2026)
- [@xu1996infants] Xu, F., & Carey, S. (1996). Infants' metaphysics: The case of numerical identity. *Cognitive Psychology*, 30(2), 111-153. https://doi.org/10.1006/cogp.1996.0005 — verified (Crossref, PubMed 8635312; abstract checked)
- [@xu1999infants] Xu, F., Carey, S., & Welch, J. (1999). Infants' ability to use object kind information for object individuation. *Cognition*, 70(2), 137-166. https://doi.org/10.1016/S0010-0277(99)00007-4 — verified (Crossref, PubMed 10349761; abstract checked)
- [@xu2002limitations] Xu, Y. (2002). Limitations of object-based feature encoding in visual short-term memory. *Journal of Experimental Psychology: Human Perception and Performance*, 28(2), 458-468. https://doi.org/10.1037/0096-1523.28.2.458 — verified (Crossref; OpenAlex abstract checked)
- [@xu2005object] Xu, F., & Baker, A. (2005). Object individuation in 10-month-old infants using a simplified manual search method. *Journal of Cognition and Development*, 6(3), 307-323. https://doi.org/10.1207/s15327647jcd0603_1 — verified (Crossref; OpenAlex abstract checked)
- [@xu2006dissociable] Xu, Y., & Chun, M. M. (2006). Dissociable neural mechanisms supporting visual short-term memory for objects. *Nature*, 440(7080), 91-95. https://doi.org/10.1038/nature04262 — verified (Crossref, PubMed 16382240; abstract checked; online 28 December 2005)
- [@xu2007sortal] Xu, F. (2007). Sortal concepts, object individuation, and language. *Trends in Cognitive Sciences*, 11(9), 400-406. https://doi.org/10.1016/j.tics.2007.08.002 — verified (Crossref, PubMed 17698404; abstract checked; also verified in note 05)
- [@xu2009selecting] Xu, Y., & Chun, M. M. (2009). Selecting and perceiving multiple visual objects. *Trends in Cognitive Sciences*, 13(4), 167-174. https://doi.org/10.1016/j.tics.2009.01.008 — verified (Crossref, PubMed 19269882; abstract checked)
- [@yao2024oriental] Yao, R., & Garcia-Pelegrin, E. (2024). Oriental pied hornbills (*Anthracoceros albirostris*) solve invisible displacement tasks in a test of Piagetian object permanence. *Biology Letters*, 20(1), 20230547. https://doi.org/10.1098/rsbl.2023.0547 — verified (Crossref, PubMed 38290552; abstract checked; second author Elias Garcia-Pelegrin confirmed)
- [@yuvalgreenberg2008transient] Yuval-Greenberg, S., Tomer, O., Keren, A. S., Nelken, I., & Deouell, L. Y. (2008). Transient induced gamma-band response in EEG as a manifestation of miniature saccades. *Neuron*, 58(3), 429-441. https://doi.org/10.1016/j.neuron.2008.03.027 — verified (Crossref, PubMed 18466752; abstract checked)
- [@zhang2008discrete] Zhang, W., & Luck, S. J. (2008). Discrete fixed-resolution representations in visual working memory. *Nature*, 453(7192), 233-235. https://doi.org/10.1038/nature06860 — verified (Crossref, PubMed 18385672; abstract checked)
- [@zhang2009sudden] Zhang, W., & Luck, S. J. (2009). Sudden death and gradual decay in visual working memory. *Psychological Science*, 20(4), 423-428. https://doi.org/10.1111/j.1467-9280.2009.02322.x — verified (Crossref, PubMed 19320861; abstract checked)
- [@zhang2020numerosity] Zhang, X., & Wu, X. (2020). On numerosity of deep neural networks. In *Advances in Neural Information Processing Systems 33* (NeurIPS 2020). arXiv:2011.08674. https://proceedings.neurips.cc/paper/2020/hash/13e36f06c66134ad65f532e90d898545-Abstract.html — verified (NeurIPS proceedings page and BibTeX: vol. 33, pp. 1820-1829; arXiv metadata and abstract checked; finding 59 qualified)
- [@zosh2015array] Zosh, J. M., & Feigenson, L. (2015). Array heterogeneity prevents catastrophic forgetting in infants. *Cognition*, 136, 365-380. https://doi.org/10.1016/j.cognition.2014.11.042 — verified (Crossref, PubMed 25543889; abstract checked; finding 37 qualified)
- [@zucca2007piagetian] Zucca, P., Milos, N., & Vallortigara, G. (2007). Piagetian object permanence and its development in Eurasian jays (*Garrulus glandarius*). *Animal Cognition*, 10(2), 243-258. https://doi.org/10.1007/s10071-006-0063-2 — verified (Crossref, PubMed 17242935; abstract checked)
