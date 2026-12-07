---
id: "08"
slug: neural_implementation_memory
title: Physical implementation of symbols, variable binding, and addressable read/write memory
cluster: B
status: verified
created: 2026-12-05
method: LLM-assisted literature search; see workflows/
tools: [web search, Consensus, PubMed, Crossref, OpenAlex, WebFetch]
queries:
  - "Gallistel read/write memory synaptic plasticity numbers"
  - "Gallistel coding question Purkinje interval engram"
  - "Langille Gallistel locating the engram molecules"
  - "engram cells retain memory under retrograde amnesia interpretation"
  - "Queenan Ryan Gazzaniga Gallistel hunt for the substrate of memory"
  - "Aplysia RNA memory transfer replication criticism"
  - "Purkinje cell intrinsic timing critique Hesslow"
  - "synaptic volatility memory stability"
  - "PKMzeta KIBRA memory persistence molecular turnover"
  - "neural representation of thematic roles agent patient fMRI decoding"
  - "single neurons human hippocampus abstract relations concept neurons"
  - "human MTL number neurons symbolic nonsymbolic"
  - "sequence working memory rank subspaces macaque prefrontal"
  - "indirection pointer prefrontal basal ganglia variable binding"
  - "tensor product binding role-filler independence critique"
  - "LISA DORA temporal synchrony binding"
  - "assembly calculus biologically plausible parser"
  - "vector symbolic architectures Jackendoff challenges"
  - "neural ingredients language of thought Kazanina Poeppel"
  - "granularity mismatch Poeppel Embick linking hypotheses"
  - "key-value memory brain"
  - "Pass p90 (2026-12-07): Crossref and PubMed records for the PKMzeta-knockout papers, the compensation reply and ZIP-specificity critiques; PMC full text of Frankland & Greene 2015 and arXiv full text of Lalisse & Smolensky; OpenAlex citing works of ryan2015engram, johansson2014memory and bedecarrats2018rna, with PMC full text of the located comments"
related_topics: ["01", "02", "03", "04", "06", "07", "12", "13"]
---

# Physical implementation of symbols, variable binding, and addressable read/write memory

## Scope

This note covers the **implementational level** [Marr:I] of the symbolic theory of mind, and how it
links to the algorithmic level [Marr:A]. It covers six topics:

1. C. R. Gallistel's argument that computation requires an addressable read/write memory, and
   that associative synaptic plasticity cannot store numbers (durations, distances, rates) in a
   form that computation can read. It also covers the molecular and intracellular candidates
   proposed instead: cell-intrinsic Purkinje interval memory, RNA and epigenetic engrams in
   *Aplysia*, and RNA-based universal computation.
2. The synaptic and engram-circuit response from the Tonegawa, Ryan, Josselyn and Frankland
   programmes and others, mapped as a debate with the strongest evidence on each side.
3. Neural evidence for role-filler binding, abstract variables, rule and number codes, and
   concept cells.
4. Neural architectures for variable binding and indirection: tensor products, holographic and
   vector-symbolic binding, LISA and DORA temporal-synchrony binding, prefrontal and basal-ganglia
   indirection, the assembly calculus, and neural blackboards.
5. Linking hypotheses and the granularity mismatch between symbolic theory and neurobiology.
6. What would count as decisive implementational evidence.

Left to other subtopics, and cross-referenced only:

- The Language of Thought (LoT) and Marr's levels themselves: 01.
- The neurobiology of Merge and hierarchical syntax: 02.
- The behavioural evidence for path integration, timing and geometry, which supplies Gallistel's
  computational-level premises: 03.
- Number and logic in animals: 04.
- Sequence and recursion comparisons across species: 07.
- Causal abstraction and mechanistic interpretability in artificial networks: 12.
- The general taxonomy of internal debates (molecular memory vs circuit abstraction is one of
  them): 13.

Statistical and associationist learning models appear only where a symbolic-camp argument targets
them (charter §4.1).

## Key findings

### KQ1. Gallistel's argument and the molecular-memory evidence

**Takeaway.** Gallistel's argument is above all a computational-level and engineering argument
[Marr:C→I]. A system that computes with remembered quantities needs a write-once, read-many,
addressable store of symbols. On this view the plastic synapse, read as an associative bond, is
the wrong kind of device. The strongest empirical support is the Lund group's demonstration that a
learned interval is stored inside cerebellar Purkinje cells; it is replicated only within the Lund
network, and independent groups treat the granule-cell contribution as unresolved (Addendum, R47)
[corrected by verifier]. The molecular code itself has not
been found, and the RNA-transfer and single-cell evidence is suggestive but small-scale and largely
confined to single laboratories.

1. Gallistel and King's monograph argues that the computational theory of mind requires symbols
   that carry information forward in time. It also requires an addressable read/write memory that
   can store those symbols indefinitely and make them available to later computation. The authors
   say neuroscience has largely ignored this mechanism, and they develop the contrast between
   finite-state and register-memory architectures. [Marr:C/I: from computational requirements to
   implementational necessity] [Evidence:theoretical] [@gallistel2009memory]
2. Gallistel and Matzel compare the properties of associative learning with those of long-term
   potentiation (LTP) and conclude that the latter do not explain the former. They argue that
   learning is mediated by computations carried out by domain-specific mechanisms, review evidence
   for such computations in three domains (probabilistic inference, the representation of
   uncertainty and the representation of space), and call for a change in the conceptual framework
   within which neuroscientists study learning mechanisms. [corrected by verifier] [Marr:C/I]
   [Evidence:review] [@gallistel2013neuroscience]
3. Gallistel and Balsam argue that much learning is rapid and does not depend on temporal
   contiguity. They note that temporal relations between events are learned even over long delays,
   and that how fast anticipatory responses emerge depends on the information cues provide about
   reward timing. The challenge they set is to find memory mechanisms "that can encode quantities
   such as time" from even a single experience. [Marr:C] [Evidence:review] [@gallistel2014time]
   Information is used here as a measure, which is in scope under charter §4.1.
4. In "The coding question", Gallistel takes the Purkinje-cell result (finding 9) as the occasion
   to ask how quantitative information is carried by spike trains and written into engrams. He
   argues that rate codes are "energetically inefficient and computationally awkward", that a
   combinatorial code is more plausible, and that a coding hypothesis is far easier to formulate
   if the engram is a cell-intrinsic molecular mechanism than if it is a set of altered synaptic
   conductances. [Marr:A/I: algorithmic coding demands constrain the physical medium]
   [Evidence:theoretical] [@gallistel2017coding]
5. "Finding numbers in the brain" lists functional constraints on a number code and uses two's
   complement fixed-point representation as a worked example of an effective scheme. It concludes
   that implementation is easier to imagine at the cell-intrinsic molecular level, "with
   thermodynamically stable, volumetrically minimal polynucleotides encoding the remembered
   numbers", than in plastic synapses. [Marr:A/I] [Evidence:theoretical] [@gallistel2018finding]
6. In "The physical basis of memory", Gallistel argues that the search for the engram has been
   framed by Locke's associative theory of mind, which predates information theory, computing
   machines and molecular genetics. He defines the engram as the medium that carries information
   from past experience to the computations that inform future behaviour. Because the symbols in
   it are "rapidly generated in the course of computations", he infers that they are molecules.
   [Marr:C/I] [Evidence:theoretical] [@gallistel2021physical]
7. Gallistel ties neural coding to Shannon's framework: there must be a set of possible messages,
   and many messages convey quantitative facts. On this view one cannot ask how neural tissue
   processes numbers without first asking how it encodes them. [Marr:A] [Evidence:theoretical]
   [@gallistel2019understanding]
8. Langille and Gallistel's review sets out two contending conceptions. One is the
   associative/connectionist conception, in the version the paper advocates: synaptic change is
   "not symbolic" but provides "a blueprint for reinstating symbolic patterns of neural activity".
   The other is the computational/representational conception: memory resides in intracellular
   molecular structures that convey information and fit the view that brain computation uses a
   read/write memory "functionally similar to that in a computer". The abstract says new research
   "has energized both sides". It does not say which author holds which view; reading the first as
   Langille's position and the second as Gallistel's rests on their other publications.
   [corrected by verifier] [Marr:I] [Evidence:review] [@langille2020locating]
9. **Landmark.** In decerebrate ferrets, Purkinje cells were trained with direct stimulation of
   parallel fibres as the conditioned stimulus (CS) and of climbing fibres as the unconditioned
   stimulus (US), with GABAergic interneurons blocked pharmacologically. The cells learned a pause
   in firing timed to the CS-US interval, over hundreds of milliseconds, without any temporally
   patterned input. The timing mechanism is therefore "intrinsic to the cell itself".
   [Marr:I] [Evidence:neurophysiological] [@johansson2014memory]
10. The same group showed that the learned pause is abolished by antagonists of the metabotropic
    glutamate receptor mGluR7 but not by other glutamate antagonists. They read this as "a distinct
    learning mechanism, different from changes in synaptic strength". [Marr:I]
    [Evidence:neurophysiological] [@johansson2015activation] Single Purkinje cells can also learn
    two differently timed pauses within one response, one per interstimulus interval.
    [Marr:I] [Evidence:neurophysiological] [@jirenhed2017learned]
11. A quantitative reanalysis co-authored by Gallistel and the Lund group finds four things. The
    learned pause is a single unusually long interspike interval. Its onset and offset latencies
    scale with the CS-US interval. Onset and offset latencies are uncorrelated from trial to trial,
    which the authors interpret as "two stochastically independent readings of the engram". A
    single presynaptic volley is enough to trigger a reading. This is the most direct published
    attempt to treat a neural engram as a stored number that is read on demand. [Marr:A/I]
    [Evidence:neurophysiological] [@gallistel2022quantitative] A cell-internal "passage-of-time"
    model reproduces the response's invariance to probe structure, which network-timing models do
    not. It is a proof of principle from the same research network, not an independent test.
    [Marr:A/I] [Evidence:computational] [@ricci2023computational]
12. In *Aplysia*, spaced serotonin induces long-term facilitation and growth of new presynaptic
    varicosities. Reconsolidation blockade or protein kinase M (PKM) inhibition then returns the
    number of varicosities to baseline, but by an "apparently arbitrary" retraction of both new and
    original synapses. Long-term memory for sensitization nonetheless persists covertly. The
    authors conclude the results "challenge the idea that stable synapses store long-term
    memories". [Marr:I] [Evidence:neurophysiological] [@chen2014reinstatement]
13. **Landmark.** RNA extracted from the central nervous system of *Aplysia* given long-term
    sensitization training induced sensitization when injected into untrained animals. The effect
    required DNA methylation, and the RNA increased the excitability of sensory but not motor
    neurons in culture. The authors propose that RNA-induced epigenetic changes underlie memory
    storage in *Aplysia*. [Marr:I] [Evidence:neurophysiological] [@bedecarrats2018rna]
14. Glanzman's group extends this to a two-stage model: memories are held temporarily in synaptic
    plasticity, and those judged important then undergo "nuclear encoding", for example by DNA
    methylation or retrotransposition. [Marr:I] [Evidence:review] [@gold2021central]
15. Abraham, Jones and Glanzman's review accepts that most studies support a role for synapses,
    but says there is still "no conclusive proof that memories reside at synapses". They list
    non-synaptic mechanisms that could serve as memory substrates. [Marr:I] [Evidence:review]
    [@abraham2019plasticity]
16. Akhlaghpour gives a constructive proof of possibility. A small set of RNA editing rules,
    implementable with cleavage and ligation at fixed positions relative to motifs, can compute any
    computable function, with the same algorithmic complexity as Turing machines; RNA secondary
    structure handles parenthesis matching. Akhlaghpour argues that generic finite-dimensional
    dynamical systems, a class that covers most neural-network models, "fall short of universal
    computation". [Marr:A/I] [Evidence:formal] [@akhlaghpour2022rnabased] The model has no
    experimental confirmation.
17. Trettenbrein summarises, from the standpoint of classical cognitive science, the objection that
    synapses are "practically unfit to implement symbols". He reads recent neuroscience as tentative
    evidence against the synapse as the sole locus of memory. [Marr:I] [Evidence:review]
    [@trettenbrein2016demise]
18. Single-cell and non-neural memory. Gershman, Balbi, Gallistel and Gunawardena revisit Beatrice
    Gelber's reports of Pavlovian conditioning in *Paramecium* and argue that the criticisms of them
    can be reinterpreted. [Marr:I] [Evidence:review] [@gershman2021reconsidering] Non-neural human
    cell lines show a massed-spaced effect in the expression of a reporter driven by the
    transcription factor CREB, which depends on the ERK and CREB signalling cascade. Canonical
    features of memory can thus be "embedded in the dynamics of signaling cascades" without
    circuitry. [Marr:I] [Evidence:neurophysiological] [@kukushkin2024massedspaced] Planarian
    familiarization memory survives decapitation and head regeneration, as measured by savings.
    [Marr:I] [Evidence:behavioural] [@shomrat2013automated]
19. Engineered cells can record biological signals as discrete barcode "symbols" written into a
    genomic recording unit, in sequence and over time (ENGRAM coupled to DNA Typewriter). This is an
    existence proof that cellular machinery can serve as an ordered write-medium for discrete
    symbols, not evidence that neurons do this. [Marr:I] [Evidence:computational]
    [@chen2024symbolic]

**Inferences.**

- Gallistel's case has three separable parts.
  - (a) A computational-level claim: learned quantities must be stored as readable symbols. It is
    well supported by behaviour; see 03 and [@gallistel2014time].
  - (b) A negative implementational claim: associative synaptic weights cannot be those symbols.
    It is supported by argument and by dissociations (findings 9-13, 26) but not by a proof.
  - (c) A positive claim: the symbols are molecules, possibly polynucleotides. It is the least
    supported; no molecular number code has been identified.
- The Purkinje result is the one case in which a specific learned quantity (an interval) has been
  localised to a single cell and shown to be "read" by an input volley. It is still unknown which
  molecular state stores the value.

**Gaps.** I did not consult the full text of Gallistel & King (2009) or Langille & Gallistel (2020)
during this search. Their claims are reported from abstracts, publisher descriptions and secondary
summaries, and should be checked against the books and articles before a chapter quotes them.

### KQ2. The synaptic and engram-circuit response

**Takeaway.** The engram programme has strong causal evidence for three claims.
- Specific, sparse cell ensembles are necessary and sufficient for the expression of specific
  memories.
- Synapse-specific potentiation and depression can switch memories off and on.
- Sustained molecular maintenance at synapses can outlast protein turnover.

It has not shown how a quantity such as an interval or a distance is written into, or read from,
these structures. Its main rejoinder to Gallistel moves the proposed storage medium from synaptic
*strength* to synaptic *connectivity* among engram cells.

20. Optogenetic reactivation of dentate gyrus cells tagged during fear conditioning was sufficient
    to elicit context-specific freezing. This established the "capture" method of labelling and
    manipulating engram cells. [Marr:I] [Evidence:neurophysiological] [@liu2012optogenetic]
    Reactivating a tagged engram during fear conditioning in another context created a false fear
    memory for the tagged context. [Marr:I] [Evidence:neurophysiological]
    [@ramirez2013creating]
21. **Landmark.** After contextual fear conditioning, engram cells showed increased synaptic
    strength and dendritic spine density. Under protein-synthesis-inhibitor-induced retrograde
    amnesia these increases were absent, yet direct optogenetic activation of the same cells still
    produced memory retrieval. Retrieval correlated with retained "engram cell-specific
    connectivity". The authors propose that a specific pattern of engram-cell connectivity "may be
    crucial for memory information storage" and that strengthened synapses "critically contribute
    to the memory retrieval process" [corrected by verifier]. [Marr:I] [Evidence:neurophysiological]
    [@ryan2015engram]
22. In mouse models of early Alzheimer's disease, optogenetic activation of hippocampal engram cells
    retrieves memories that natural cues cannot. This points to a retrieval rather than a storage
    deficit. Optogenetically induced LTP restored spine density and natural recall. [Marr:I]
    [Evidence:neurophysiological] [@roy2016memory]
23. How the two camps read finding 21: Queenan, Ryan, Gazzaniga and Gallistel jointly wrote that
    "permanently enhanced synaptic transmission does not and cannot store the memory information
    itself". They treat synaptic strength as a determinant of "memory accessibility or
    retrievability", and offer engram connectivity as a candidate substrate. They also argue that
    protein turnover counts against long-term storage in synaptic weights. They present the
    connectivity and intracellular-molecular proposals as possibly complementary, not exclusive.
    [Marr:I] [Evidence:review] [@queenan2017research]
24. Ryan's group tested connectivity directly at a monosynaptic ventral CA1 to amygdala connection.
    Learning altered the connectivity pattern among engram cells; artificially activating the
    presynaptic component and inhibiting the postsynaptic one manipulated memory function; and the
    postsynaptic density protein PSD-95 mediated a plasticity mechanism that shaped connectivity and
    contributed to long-term stability. [Marr:I] [Evidence:neurophysiological]
    [@ortegadesanluis2023engram] The group's programmatic statement holds that memory (and
    instinct) may be "isomorphic topological structures within the brain's microanatomical
    circuitry". [Marr:I] [Evidence:review] [@ryan2021engram]
25. Causal synaptic manipulations.
    - Optogenetic LTD delivered to auditory inputs to the amygdala inactivated a conditioned fear
      memory, and subsequent optogenetic LTP reactivated it. [Marr:I]
      [Evidence:neurophysiological] [@nabavi2014engineering]
    - Selectively shrinking recently potentiated spines with a synaptic optoprobe (AS-PaRac1)
      disrupted a newly acquired motor skill but not a different task learned in the same cortical
      region. [Marr:I] [Evidence:neurophysiological] [@hayashitakagi2015labelling]
26. The molecular-turnover problem and its synaptic answer. Crick (1984) posed the problem of how
    memories outlast the molecules that make them, and himself suggested that continual
    interaction among synaptic proteins could preserve a modified state as individual molecules
    are replaced [corrected by verifier]. [Marr:I] [Evidence:theoretical]
    [@crick1984memory] Lisman formalised an answer with a bistable autophosphorylating kinase switch.
    [Marr:I] [Evidence:formal] [@lisman1985mechanism] Recent work shows that the continual
    interaction between the protein kinase PKMζ and its postsynaptic anchor KIBRA maintains
    late-phase LTP and spatial memory, including one-month-old memory "despite PKMζ turnover".
    [Marr:I] [Evidence:neurophysiological] [@tsokas2024kibra] This is the synaptic camp's
    strongest answer to the turnover argument used in [@queenan2017research]. It answers a
    published challenge: PKMζ-null mice showed normal LTP and memory, and ZIP acted without PKMζ
    [@volk2013pkm; @lee2013prkcz]; the PKMζ camp replies that the related isoform PKCι/λ
    compensates in the knockouts [@tsokas2016compensation; @sacktor2017genetics] (Addendum, R02)
    [corrected by verifier].
27. Synaptic volatility. Synaptic connections are "highly volatile" even without learning, which
    "poses a fundamental challenge to the synaptic trace theory". [Marr:I] [Evidence:review]
    [@mongillo2017intrinsic] A network-level response stores memories in a global component of
    connectivity while individual synapses fluctuate. Time-varying attractors prove more robust to
    erosion than fixed points. [Marr:A/I] [Evidence:computational] [@susman2019stable]
28. Non-synaptic but neuronal mechanisms. Titley, Brunel and Hansel argue for a "neurocentric"
    rather than exclusively "synaptocentric" view: intrinsic excitability helps decide which cells
    join an engram. [Marr:I] [Evidence:review] [@titley2017neurocentric] Lisman, Cooper, Sehgal
    and Silva argue that CREB-dependent excitability, whose information capacity is modest, works
    with synapse-specific plasticity in memory allocation and assembly formation. [Marr:I]
    [Evidence:review] [@lisman2018memory]
29. Engram criteria. Josselyn, Köhler and Frankland set out four defining criteria for an engram and
    argue that "capture" studies have made it possible to observe, erase and express engrams.
    [Marr:I] [Evidence:review] [@josselyn2015finding] Josselyn and Tonegawa review the evidence for
    engrams, including the roles of intrinsic excitability and synaptic plasticity, and conclude that
    these findings "are beginning to define an engram as the basic unit of memory" [corrected by
    verifier]. [Marr:I] [Evidence:review] [@josselyn2020memory]
    See also [@tonegawa2015memory; @poo2016memory].
30. Direct rebuttal of Trettenbrein. Langille and Brown answer his six critiques by arguing that
    synaptic activation starts a chain of cellular and biochemical events, and that memories form
    in synaptically modified cell assemblies. They conclude that the synaptic theory "has not met
    its demise" and that memory has two components, synaptic and intrinsic plasticity. [Marr:I]
    [Evidence:review] [@langille2018synaptic] The classical case is evaluated in
    [@martin2000synaptic].
31. Philosophers of science argue that whether the molecular and synaptic models are rivals depends
    on first fixing what each is meant to explain. They conclude that there is "a real sense" in
    which the two are rivals and "equally a real sense" in which they can integrate, and that
    pursuing integration carries epistemic costs, such as new explananda [corrected by verifier].
    [Marr:I] [Evidence:theoretical] [@colaco2023memory] Gershman proposes a division of labour in
    which synapses and intracellular molecules store different kinds of learned parameters. His
    model is framed as probabilistic inference; that framing is out of scope (charter §4.1), and
    only the structural proposal of two complementary storage media is reported here. [Marr:A/I]
    [Evidence:theoretical] [@gershman2023molecular]

**Inferences.**

- Finding 21 is pivotal and is read differently by each side.
  - Both agree it decouples memory from synaptic *strength*: see the joint statement in
    [@queenan2017research].
  - Ryan locates the information in *connectivity* (findings 23-24).
  - Gallistel locates it inside cells (findings 6 and 8).
- None of the engram findings shows a physical variable whose value encodes a learned magnitude
  that downstream computation reads. The engram literature mostly tests binary or categorical
  content (fear versus no fear, this context versus that one). It therefore does not yet meet
  Gallistel's challenge, and his position does not yet meet the engram programme's standard of
  causal manipulation of a specific molecular code.

**Gaps.**
- No independent-laboratory replication of the *Aplysia* RNA-transfer result
  [@bedecarrats2018rna] was found (OpenAlex citing works screened 2026-12-07). Peer-reviewed
  comments do exist: an alternative, nociceptive-sensitization reading [@walters2018nociceptive]
  and a methodological caveat [@ortegadesanluis2022understanding] (Addendum, R48) [corrected by
  verifier].
- No failed replication of, or paper dedicated to criticising, the Purkinje intrinsic-timing
  result [@johansson2014memory] was found. Independent reviews and studies treat the relative
  contribution of cell-intrinsic and granule-cell network timing as unresolved
  [@raymond2018computational; @tenbrinke2015evolving; @boele2018impact] (Addendum, R47)
  [corrected by verifier].

### KQ3. Neural evidence for role-filler binding, abstract variables and concept cells

**Takeaway.** There is now converging evidence, from human functional MRI, human single neurons,
monkey prefrontal single units and population imaging, and human magnetoencephalography (MEG),
for variable-like codes in the brain. These are representations of roles, ranks, rules,
abstract task variables and concepts that generalise across fillers, formats or contexts. In
several cases roles and fillers are carried by separable populations or subspaces. The evidence is
largely correlational (decoding and representational geometry). Causal tests of role-filler
independence are lacking. Conjunctive codes, which tie a filler to its role, are also common, and
whether they coexist with or contradict independent codes is unresolved.

32. **Landmark.** In two fMRI experiments using multivoxel pattern analysis, left mid-superior
    temporal cortex (lmSTC) encoded "who did what to whom" in visually presented sentences.
    Neighbouring subregions carried the identity of the current agent (upper bank of the superior
    temporal sulcus) and the current patient (lateral bank of the superior temporal gyrus). The
    authors suggest these regions "may function like topographically defined data registers,
    encoding the fluctuating values of abstract semantic variables", an architecture that "in key
    respects resembles that of a classical computer". [Marr:A/I] [Evidence:neuroimaging]
    [@frankland2015architecture]
33. With encoding models, Frankland and Greene later separated three regions.
    - lmSTC represents broad roles shared across verbs (woman-as-agent).
    - Anterior-medial prefrontal cortex represents narrow noun-verb conjunctions (woman-as-chaser).
    - A hippocampal subregion represents events that share narrow conjunctions as dissimilar,
      consistent with pattern separation.
    [Marr:A/I] [Evidence:neuroimaging] [@frankland2020two] Their review frames this as a search for
    "the brain's language of thought". [Marr:A] [Evidence:review] [@frankland2020concepts]
34. A reanalysis of the 2015 data with structure-sensitive additive superposition models concluded
    that neural encodings of role bindings are "non-orthogonal, and therefore spatially
    overlapping". This favours a distributed, tensor-like encoding over cleanly separated
    registers. (Preprint.) [Marr:A/I] [Evidence:computational] [@lalisse2021distributed]
35. **Landmark.** Some human medial temporal lobe (MTL) neurons respond selectively to strikingly
    different pictures of the same person, landmark or object, and "in some cases even … letter
    strings with their names". The authors read this as an invariant, sparse and explicit code.
    [Marr:A/I] [Evidence:neurophysiological] [@quiroga2005invariant] The invariance extends across
    modalities, to written and spoken names. [Marr:A/I] [Evidence:neurophysiological]
    [@quianquiroga2009explicit] Quian Quiroga calls these concept cells, the "building blocks"
    of declarative memory. [Marr:A] [Evidence:review] [@quianquiroga2012concept]
36. Concept cells and binding.
    - Within a few trials, MTL neurons expand their selectivity to encode a newly learned
      person-place association. [Marr:I] [Evidence:neurophysiological] [@ison2015rapid]
    - In a comparison task, 33 of 61 recorded concept neurons fire to non-preferred stimuli
      whenever a comparison with their preferred concept is required, and pairs show
      order-dependent asymmetric cross-correlations. The authors interpret this as flexible coding
      of relations between concepts. [Marr:A/I] [Evidence:neurophysiological] [@bausch2021concept]
      [corrected by verifier]
    - In 3,109 neurons from 16 patients, largely separate populations of stimulus (content) neurons
      and context (comparison question) neurons combined through co-firing, each generalising
      across the other's dimension. Only 50 neurons were conjunctive. This is the closest
      single-neuron analogue yet of role-filler independence, with dynamic binding of independent
      codes. [Marr:A/I] [Evidence:neurophysiological] [@bausch2026distinct]
37. Against invariance: in 30 participants, "episode-specific" hippocampal neurons coded the
    conjunction of an episode's elements, not any single element. [Marr:A/I]
    [Evidence:neurophysiological] [@kolibius2023hippocampal] Quian Quiroga argues that
    context-invariant concept cells are uniquely human and could underpin human abstraction.
    That is a hypothesis, not an established comparative finding. [Marr:A]
    [Evidence:review] [@quianquiroga2026years]
38. **Number.**
    - In human MTL, "distinct groups of neurons represented either nonsymbolic or symbolic number,
      but not both number formats simultaneously". Number was decodable from both populations, less
      accurately for symbols. [Marr:A/I] [Evidence:neurophysiological] [@kutter2018single]
    - During addition and subtraction, MTL populations carried "abstract and notation-independent
      codes" for the arithmetic rules: a static, persistent code in hippocampus and a dynamic code
      in parahippocampal cortex. [Marr:A/I] [Evidence:neurophysiological] [@kutter2022neuronal]
    - In monkeys trained to associate shapes with numerosities, many prefrontal neurons, but few
      parietal neurons, responded after training to the shapes according to their associated
      numerical value. This is a single-cell trace of sign-to-magnitude mapping. [Marr:A/I]
      [Evidence:neurophysiological] [@diester2007semantic] [corrected by verifier]
39. **Abstract rules.** In monkeys switching between "same" and "different" rules with novel
    pictures, the most prevalent prefrontal activity encoded the abstract rule. [Marr:A/I]
    [Evidence:neurophysiological] [@wallis2001single] A comparison across areas found the rules
    reflected most strongly, and on average earliest, in premotor cortex, then prefrontal cortex,
    then dorsal striatum. Few inferotemporal neurons reflected the rules, though inferotemporal
    cortex encoded picture identity strongly. [Marr:A/I] [Evidence:neurophysiological]
    [@muhammad2006comparison]
40. **Item × order.** In lateral prefrontal cortex of monkeys remembering three-object sequences,
    cells coded object identity (23%), rank order (44%), or both (30%); the identity and rank cells
    were segregated ventrally and dorsally. This is a filler code, a role code and a conjunctive
    code side by side. [Marr:A/I] [Evidence:neurophysiological] [@ninokura2004integration]
41. **Landmark.** Two-photon imaging of thousands of macaque prefrontal neurons during sequence
    working memory showed that the delay-period state decomposes into a sum of low-dimensional
    subspaces, "each storing the spatial location at a given ordinal rank". The decomposition
    generalised to novel sequences and explained behaviour. Rank-location integration occurred "at
    the collective level rather than within single neurons". This is a population-level
    implementation of rank (role) × location (filler) binding. [Marr:A/I]
    [Evidence:neurophysiological] [@xie2022geometry]
42. **Factorized structural codes in humans.** During rest after learning, human MEG replay events
    followed a sequence implied by an abstract rule, not by experienced order. A code factorized
    into sequence position and sequence identity preceded the sensory object code by about 50 ms.
    [Marr:A/I] [Evidence:neuroimaging] [@liu2019human] Kurth-Nelson and colleagues hypothesise that
    replay strings role-bound objects into compound relational structures. [Marr:A]
    [Evidence:theoretical] [@kurthnelson2023replay]
43. **Abstraction geometry.** Prefrontal and hippocampal ensembles in monkeys represented several
    task variables in a geometry that lets decoders generalise across conditions not used in
    training, while preserving high "shattering dimensionality". [Marr:A/I]
    [Evidence:neurophysiological] [@bernardi2020geometry] In neurosurgical patients, of the four
    regions recorded (hippocampus, amygdala, medial frontal cortex and ventral temporal cortex),
    only hippocampal populations encoded several task variables, observed and latent, in an
    abstract or "disentangled" format. This geometry appeared only after patients learned to
    perform inference, whether by trial and error or by verbal instruction. [Marr:A/I]
    [Evidence:neurophysiological] [@courellis2024abstract] [corrected by verifier]
44. Kazanina and Poeppel argue that "critical computational ingredients needed for a neural
    implementation" of a predicate-calculus-style LoT "have in fact been demonstrated", in
    particular in the hippocampal spatial navigation system of rodents. [corrected by verifier]
    - Border, object and boundary-vector cells implement abstract one-place spatial predicates such
      as BOUNDARY(X) and SMALL-OBJECT(X), with "role-filler independence".
    - Theta-modulated place-by-direction cells show dynamic, not hard-wired, conjunction.
    - Place-cell remapping allows a limited set of cells to be reused across contexts.
    - Their outstanding questions include how variables, quantifiers, multiplace predicates and the
      type/token distinction are implemented.
    [Marr:A/I] [Evidence:review] [@kazanina2023neural] A published commentary disputes that
    spatial cells are the right kind of LoT ingredient [@vanbree2024neural].

**Inferences.**

- The best-supported neural analogues of symbolic roles are population subspaces or
  regionally separated codes: ordinal rank [@xie2022geometry], thematic role
  [@frankland2015architecture; @frankland2020two], and comparison context [@bausch2026distinct].
  Each generalises across the fillers it is combined with.
- Single-neuron "symbol-like" invariance [@quiroga2005invariant] shows abstract, format-free
  tokens of individual concepts. By itself it does not show binding.
- The number data are mixed for the hypothesis of one amodal symbol. Symbolic and nonsymbolic
  number are carried by distinct MTL neurons [@kutter2018single], but arithmetic *rules* are coded
  notation-independently [@kutter2022neuronal].

**Gaps.**
- No independent replication of the lmSTC agent and patient topography by another laboratory was
  found. The internal replication is the paper's own Experiment 3 (Supporting Information; 41
  participants), with weaker evidence for agent-region selectivity (Addendum, R15) [corrected by
  verifier].
- No causal (stimulation or lesion) test of role-register function was found.

### KQ4. Neural architectures for variable binding and indirection

**Takeaway.** There are at least six families of implementational theories of binding.
Each meets some but not all of the symbolic criteria in the charter (§2). The live disputes are
about role-filler independence, capacity, and which, if any, family has a direct neural
signature.

45. **Tensor-product representations (TPR).** Roles and fillers are vectors, and a binding is
    their tensor (outer) product. Structures are superpositions of bindings, and exact unbinding is
    possible when role vectors are linearly independent. The cost is that dimensionality grows
    multiplicatively with the binding. [Marr:A] [Evidence:formal] [@smolensky1990tensor] Smolensky
    and colleagues develop this into "neurocompositional computing" as a resolution of a central
    paradox: cognition is compositional, yet it runs on neural networks. [Marr:A]
    [Evidence:theoretical] [@smolensky2022neurocompositional]
46. **Holographic and vector-symbolic architectures (HRR, VSA).**
    - Holographic reduced representations compress bindings by circular convolution into vectors
      of fixed width. Decoding is approximate and needs a clean-up memory. [Marr:A]
      [Evidence:formal] [@plate1995holographic]
    - Hyperdimensional computing generalises this to algebras of binding, bundling and
      permutation over high-dimensional random vectors. [Marr:A] [Evidence:formal]
      [@kanerva2009hyperdimensional]
    - VSAs are proposed as computing frameworks for emerging hardware. [Marr:A/I]
      [Evidence:review] [@kleyko2022vector]
    - Gayler argued that VSAs answer Jackendoff's challenges to cognitive neuroscience
      [@gayler2006vector; @jackendoff2002foundations; @jackendoff2003precis].
47. **Semantic pointers and the Neural Engineering Framework (NEF).** Circular-convolution binding
    can be implemented in spiking neurons. [Marr:A/I] [Evidence:computational]
    [@stewart2011neural] Spaun, a 2.5-million-neuron model, performs eight diverse tasks from visual
    input to arm output. [Marr:A/I] [Evidence:computational] [@eliasmith2012large] The
    architecture and its theory are set out in [@eliasmith2013build]. Crawford, Gingerich and
    Eliasmith answer the objection that synchrony, "mesh" (blackboard) and conjunctive binding do
    not scale to an adult lexicon without implausible resources. Their spiking network of about
    2.5 million neurons uses semantic pointers to encode and decode the main lexical relations in
    WordNet (over 100,000 terms), and builds recursively structured sentences.
    [Marr:A/I] [Evidence:computational] [@crawford2016biologically]
48. **Temporal-synchrony binding (LISA, DORA).**
    - LISA binds roles and fillers by synchrony of firing. Distributed semantic units represent
      meaning and localist units represent structure, and the model performs analogical access,
      mapping, inference and schema induction. LISA has inherent capacity limits, which the
      authors argue also arise in human reasoning. [Marr:A/I] [Evidence:computational]
      [@hummel1997distributed; @hummel2003symbolic]
    - DORA learns explicit predicates from unstructured examples, using time to keep roles and
      fillers independent. [Marr:A] [Evidence:computational] [@doumas2008theory]
    - Its extension learns relational representations from simple visual input and generalises
      zero-shot between domains, for example between the video games Breakout and Pong.
      [Marr:A] [Evidence:computational] [@doumas2022theory]
    - Run on sentences, the same mechanism produces oscillatory activation resembling cortical
      responses to the same stimuli. The authors offer this as a linking hypothesis between
      structure-building and cortical rhythms. [Marr:A/I] [Evidence:computational]
      [@martin2017mechanism; @martin2020compositional]
    - The neural mapping proposed for LISA is gamma and theta coherence between prefrontal and
      posterior regions, rapid learning of abstract concepts by prefrontal neurons, a
      rostral-caudal abstraction gradient, and inhibitory control by inferior frontal gyrus.
      [Marr:I] [Evidence:review] [@knowlton2012neurocomputational]
    - Hummel reviews four responses to the inability of traditional connectionist networks to
      represent manipulable relations. Of the binding approaches, he argues that dynamic
      role-filler binding, not conjunctive coding, "is necessary to get symbolic processing out of
      a neural computing architecture". [Marr:A] [Evidence:theoretical] [@hummel2011getting]
49. **Synchrony and phase codes more generally.**
    - Shastri and Ajjanagadde's SHRUTI model represents rules, variables and dynamic bindings
      through temporal synchrony. [Marr:A/I] [Evidence:computational] [@shastri1993simple]
    - Von der Malsburg set out the modeller's rationale for binding by correlation. [Marr:A]
      [Evidence:theoretical] [@vondermalsburg1999binding]
    - Lisman and Jensen review evidence for the hypothesis that theta and gamma oscillations
      together form a code for multiple items in order, each item in a successive gamma subcycle
      of a theta cycle. The code has been most clearly demonstrated for spatial information in the
      hippocampus. The gamma subcycles are a candidate set of positional "slots".
      [corrected by verifier] [Marr:I] [Evidence:review] [@lisman2013theta]
50. **Indirection and gating.**
    - In a model of the prefrontal cortex and basal ganglia, one prefrontal stripe holds a
      "pointer" that gates the contents of another, approximating variable binding. This lets the
      system generalise "substantially beyond its direct experience", with "some of the
      limitations" seen in humans. [Marr:A/I] [Evidence:computational] [@kriete2013indirection]
    - It builds on gated working-memory models (PBWM) [@oreilly2006making] and on earlier work
      showing abstract rule-like prefrontal representations emerging with training, titled "rules
      without symbols" [@rougier2005prefrontal].
    - A recurrent network with an external key-value memory (the ESBN) separates entity
      embeddings from control representations. It shows "nearly perfect generalization of learned
      rules to novel entities" from few examples. [Marr:A] [Evidence:computational]
      [@webb2021emergent] Its authors generalise the principle as a "relational bottleneck".
      [Marr:A] [Evidence:review] [@webb2024relational]
    - A neural network with dynamic external addressable memory (the differentiable neural
      computer) solves graph and algorithmic tasks. This is an engineering analogue of
      Gallistel's architectural point. [Marr:A] [Evidence:computational] [@graves2016hybrid]
51. **Addressable memory from the neural side.**
    - Hippocampal indexing theory treats the hippocampus as storing an index to the neocortical
      patterns of an episode, an architecture of address and content. [Marr:A/I]
      [Evidence:theoretical] [@teyler1986hippocampal; @teyler2007hippocampal]
    - Gershman, Fiete and Irie review key-value memory. In it, separate representations for
      storage (values) and retrieval (keys) are optimised for storage fidelity and retrieval
      discriminability. They propose possible biological implementations. [Marr:A/I]
      [Evidence:review] [@gershman2025keyvalue]
    - The classical neural content-addressable memory, the attractor network, retrieves a whole
      pattern from a partial cue [@hopfield1982neural]. It is the paradigm target of Gallistel's
      objection, because content-addressing by similarity does not supply arbitrary addresses for
      variable values.
    - Chaudhuri and Fiete survey the requirements a memory system must satisfy and evaluate
      candidate biological substrates against them. [Marr:A/I] [Evidence:review]
      [@chaudhuri2016computational]
52. **Combinatorial neural number codes.** Grid-cell population activity is "fully combinatorial
    in capacity". It specifies position uniquely over ranges far greater than single grid periods,
    and has arithmetic properties that ease position updating. [Marr:A/I] [Evidence:formal]
    [@fiete2008grid] This is the kind of combinatorial code Gallistel says a rate code cannot be
    [@gallistel2017coding]. It is a code for current state, not a long-term store.
53. **Assembly calculus.** Assemblies of neurons support operations such as project, associate and
    merge. These operations are realisable with random connectivity, Hebbian plasticity and
    inhibition, and the system is "in principle, capable of carrying out arbitrary computations"
    under its assumptions. [Marr:A/I] [Evidence:formal] [@papadimitriou2020brain] A parser for
    English (and a simple Russian version) has been built in this calculus. [Marr:A/I]
    [Evidence:computational] [@mitropolsky2021biologically]
54. **Neural blackboards.** Binding is achieved by temporarily linking word and structure
    assemblies through gating circuits. The proposal answers Jackendoff's "massiveness of binding",
    "problem of 2", variables and long-term binding challenges, and was debated in open peer
    commentary [@vandervelde2006neural]. A related proposal revives anatomical binding by
    representing a symbol "as a piece of a global stable attractor state" in a dynamically
    partitionable autoassociative network [@hayworth2012dynamically]. [Marr:A/I]
    [Evidence:computational]
55. **Heterogeneity.** Marcus, Marblestone and Dean argue against a single canonical cortical
    computation and for a catalogue of elementary computations. Their companion FAQ proposes that
    prefrontal cortex may contain circuits for variable binding, through mechanisms such as
    indirection or holographic reduced representations. [Marr:A/I] [Evidence:theoretical]
    [@marcus2014atoms] Marcus's earlier proposal is the classic algorithmic statement of the
    requirement: bindings between variables and their instances are stored in registers, devices
    with stable but rapidly updatable states that could be implemented within or between cells,
    and a stock of basic operations ("instructions") is defined over all possible register values.
    [corrected by verifier] [Marr:A] [Evidence:theoretical] [@marcus2001algebraic]

**Inferences.**

- The families differ on exactly the property the charter treats as definitional, role-filler
  independence.
  - Synchrony and asynchrony models keep role and filler representations unchanged when they are
    bound.
  - Multiplicative binding (TPR, HRR) creates a new vector whose similarity structure is inherited
    from the filler. Martin and Doumas argue this is the wrong signature (see Challenges).
  - Indirection and key-value schemes keep fillers in a separate store and bind them by address.
    This is closest to Gallistel's read/write architecture, and to the separate-population result
    of [@bausch2026distinct].
- No family has been confirmed by a signature specific to it in neural data. Oscillatory
  correlates [@martin2017mechanism] and rank subspaces [@xie2022geometry] are compatible with more
  than one family.

### KQ5. Linking hypotheses and granularity mismatch

**Takeaway.** Programmatic papers by Poeppel, Embick and Krakauer argue for three points.
- Symbolic theory and neurobiology currently describe the brain with incommensurable units.
- Linking requires computational-level primitives that can be decomposed into neurally
  implementable operations.
- Behavioural decomposition should, in most cases, come first. [corrected by verifier]
These points support the symbolic camp's claim that behavioural and formal analysis legitimately
constrains the search for implementation, rather than the reverse.

56. Poeppel and Embick name two obstacles to linking linguistics and neuroscience. The *granularity
    mismatch problem*: the two disciplines work with objects of different grain. The *ontological
    incommensurability problem*: linguistic primitives do not reduce to the units neuroscience has
    identified. [Marr:A/I] [Evidence:theoretical] [@poeppel2005defining] The verifier checked
    these definitions against the authors' manuscript of the chapter; see Sources.
57. Embick and Poeppel's programme holds that computational/representational (CR) theories of
    language must be used to investigate its neurobiological (NB) foundations. They distinguish
    three ways of connecting the two: *correlational* (NB computation is correlated with a CR
    theory), *integrated* (NB data provide crucial evidence for choosing among CR theories) and
    *explanatory* (properties of NB explain why a CR theory is the way it is). They then examine
    the prospects for explanatory connections in particular. [corrected by verifier] [Marr:C/A/I]
    [Evidence:theoretical] [@embick2015computationalist]
58. Poeppel separates the "maps problem", where things happen, from the "mapping problem", how the
    primitives of cognition align with those of neurobiology. [Marr:A/I] [Evidence:theoretical]
    [@poeppel2012maps]
59. Krakauer and colleagues argue that "detailed analysis of tasks and of the behavior they elicit
    is best suited for discovering component processes and their underlying algorithms", and that
    "in most cases" the neural implementation of behaviour "is best investigated after such
    behavioral work". Behaviour provides understanding; neural interventions test causality.
    [corrected by verifier] [Marr:C/A/I] [Evidence:theoretical] [@krakauer2017neuroscience]
60. Applying standard neuroscience analyses (lesions, tuning curves, correlations, dimensionality
    reduction) to a microprocessor whose algorithm is fully known did not recover that algorithm.
    This cautions against reading algorithms off neural data. [Marr:A/I]
    [Evidence:computational] [@jonas2017neuroscientist]
61. Piantadosi and Gallistel develop a formal method for proving that certain neural representations
    must exist given behaviour. Under stated conditions, an ant's ability to know its distance from
    the nest implies neural structures isomorphic to the natural numbers. Path integration implies
    structures isomorphic to two-dimensional coordinates under addition. They extend the analysis
    to a^n b^n string processing. [Marr:C→I] [Evidence:formal] [@piantadosi2024formalising]
62. A challenge from the philosophy of neural computation: Piccinini and Bahar argue, on empirical
    grounds, that neural computation is *sui generis*, neither digital nor analog. Typical neural
    signals such as spike trains are graded like continuous signals but are made of discrete
    functional elements (spikes), so they are neither continuous signals nor strings of digits.
    They conclude that computational theories of cognition that rely on non-neural notions of
    computation ought to be replaced or reinterpreted in terms of neural computation.
    [corrected by verifier] [Marr:I] [Evidence:theoretical] [@piccinini2013neural]

### KQ6. What would count as decisive implementational evidence?

**Takeaway.** No single experiment has yet met the bar. Synthesising across the sources, decisive
evidence would need all three of the following.
- (i) A physical variable whose state encodes a learned magnitude or a bound filler, readable by
  more than one downstream computation.
- (ii) Causal "write" and "rewrite" tests that change the content that is expressed, not merely
  whether a memory is expressed.
- (iii) For binding, codes for roles and fillers that are shown, causally, to be independent and
  recombinable.

63. **The read/write test.** Gallistel's standard: find how a number is written into an engram and
    how it is read [@gallistel2017coding; @gallistel2018finding].
    - The Purkinje-cell work comes closest. The stored interval is cell-intrinsic
      [@johansson2014memory], is triggered by a single volley, and is read twice independently on
      each trial [@gallistel2022quantitative].
    - The remaining step is to identify the storing state and show that altering it shifts the
      expressed interval predictably.
    [Marr:I] [Evidence:theoretical]
64. **The content-specific mimicry test.** Josselyn and colleagues argue that "capture"
    studies now allow specific engrams to be erased and artificially expressed, not only observed
    [@josselyn2015finding] [corrected by verifier]. Optogenetic false memories
    [@ramirez2013creating] and LTD/LTP switching [@nabavi2014engineering] meet this for associative
    content. Neither writes a quantitative value, which is what would discriminate between the
    connectivity and molecular hypotheses [@queenan2017research; @langille2020locating].
    [Marr:I] [Evidence:theoretical]
65. **The independence test for binding.**
    - Correlational evidence now shows role codes generalising over fillers and filler codes
      generalising over roles [@frankland2020two; @bausch2026distinct; @xie2022geometry].
    - Decisive evidence would add interventions: perturbing a role code (for example the lmSTC
      agent subregion or a rank subspace) should change which filler is assigned to which role,
      without degrading the filler representation.
    - It would also add the behavioural signature of variable-value independence that TPR binding
      violates [@martin2020tensors].
    [Marr:A/I] [Evidence:theoretical]
66. **The formal-isomorphism test.** First derive from behaviour the algebraic structure a
    representation must have [@piantadosi2024formalising]. Then look for a physical substrate with
    that structure that is also stable, dense and cheap enough, the physical constraints Piantadosi
    and Gallistel list. Combinatorial grid codes [@fiete2008grid] and polynucleotide codes
    [@gallistel2018finding] are candidates of the required type. [Marr:C→I] [Evidence:formal]
67. **Behaviour-first and mechanism-level caution.** Decisive evidence must be anchored in a
    behavioural decomposition [@krakauer2017neuroscience] and in primitives at matched granularity
    [@poeppel2012maps; @embick2015computationalist]. It should resist the failure mode shown by the
    microprocessor study [@jonas2017neuroscientist]. Interventional methods that test whether a
    hypothesised high-level variable mediates behaviour are the bridge to 12 (causal abstraction).
    [Marr:A/I] [Evidence:theoretical]

## Landmark papers and paradigms

| Key | Paradigm | Population / species | Manipulation | Result | What it shows about symbols | Marr | Status |
|-----|----------|----------------------|--------------|--------|-----------------------------|------|--------|
| johansson2014memory | Eyeblink-conditioning analogue with direct afferent stimulation; single Purkinje cell recording | Decerebrate ferrets | Parallel-fibre CS, climbing-fibre US, GABAergic interneurons blocked; CS input not temporally patterned | Cell learns a pause timed to the CS-US interval | A learned quantity (an interval) is stored in a cell-intrinsic mechanism, not in patterned input or network delay lines | I | replicated (within the Lund group: johansson2015activation, jirenhed2017learned, gallistel2022quantitative); no independent replication or dedicated critique found; independent groups treat the granule-cell contribution as unresolved (Addendum, R47) |
| gallistel2022quantitative | Reanalysis of single-trial Purkinje pauses | Decerebrate ferrets | Statistical detection of pause onset and offset per trial | Pause is one long interspike interval; latencies scale with interval; onset and offset independent; one volley triggers readout | Engram behaves like a stored value read on demand, twice per trial | A/I | single study |
| ryan2015engram | Engram-cell tagging plus optogenetics under retrograde amnesia | Mice | Protein synthesis inhibitor after fear conditioning; optogenetic activation of tagged cells | No increase in synaptic strength or spine density in amnesic engram cells, yet light-induced retrieval succeeds | Information survives loss of synaptic potentiation; contested whether it lives in connectivity or inside cells | I | replicated (core engram-reactivation effect; e.g. roy2016memory); interpretation contested |
| liu2012optogenetic | Activity-dependent ChR2 tagging of dentate gyrus cells | Mice | Light reactivation of fear-tagged cells in a neutral context | Freezing only on light; context-specific | A sparse ensemble is sufficient to express a specific memory | I | replicated |
| nabavi2014engineering | Optogenetic conditioning of auditory inputs to the amygdala | Rats | Optical LTD, then optical LTP | Memory inactivated by LTD and reactivated by LTP | Synaptic strength gates expression of an associative memory | I | single study |
| hayashitakagi2015labelling | Synaptic optoprobe AS-PaRac1 | Mice | Optical shrinkage of recently potentiated spines | Motor skill lost; a different skill in the same region spared | Task-specific dense synaptic ensembles are necessary for a skill | I | single study |
| ortegadesanluis2023engram | Engram-to-engram connectivity mapping | Mice | Activation and inhibition of pre- and postsynaptic engram components; PSD-95 manipulation | Learning alters engram connectivity; PSD-95 shapes it and memory stability | Connectivity as a candidate information store | I | single study |
| chen2014reinstatement | Sensory-motor co-culture plus behaviour | *Aplysia* | Reconsolidation blockade; PKM inhibition after 5-HT training | Varicosities revert by arbitrary retraction; memory persists covertly | Memory dissociable from the specific synapses that grew | I | single study |
| bedecarrats2018rna | RNA injection | *Aplysia* | RNA from sensitization-trained donors injected into naive animals; DNA methylation blocked | Sensitization transferred; required DNA methylation; sensory-neuron excitability rose | Candidate nuclear or epigenetic carrier of a (nonassociative) memory | I | single study; no independent replication found (2026-12-07); alternative nociceptive-sensitization reading (walters2018nociceptive); historical memory-transfer claims failed replication (byrne1966memory) |
| tsokas2024kibra | Disruption of KIBRA-PKMζ dimerization | Mice | Two structurally distinct antagonists | Established late-LTP and spatial memory (including one-month-old memory) disrupted; KIBRA-PKMζ complexes maintain memory despite PKMζ turnover [corrected by verifier] | Synapse-specific maintenance can outlast molecular turnover | I | single study; the PKMζ maintenance hypothesis was challenged by knockouts (volk2013pkm, lee2013prkcz) and defended by compensation (tsokas2016compensation) (Addendum, R02) |
| frankland2015architecture | fMRI multivoxel pattern analysis of reversible sentences | Adult humans | Same words, swapped agent and patient | lmSTC decodes who did what to whom; neighbouring subregions code agent and patient | Variable-like role registers in cortex | A/I | contested (internal replication only, Experiment 3 in the Supporting Information; no cross-role test reported; preprint reanalysis finds distributed, overlapping codes: lalisse2021distributed) |
| frankland2020two | fMRI encoding models | Adult humans | Noun-verb combinations across sentences | lmSTC broad roles; amPFC narrow conjunctions; hippocampal pattern separation | Coexisting independent and conjunctive codes | A/I | single study |
| quiroga2005invariant | Single-unit recording in medial temporal lobe | Neurosurgical patients | Varied images and name strings of the same individual or landmark | Invariant, sparse responses, sometimes to written names | Abstract, format-independent tokens of concepts | A/I | replicated (quianquiroga2009explicit and others) |
| bausch2026distinct | Single-unit recording in a context-dependent comparison task | 16 neurosurgical patients, 3,109 neurons | Comparison question (context) followed by two pictures | Largely separate content and context populations; co-firing binds them; few conjunctive cells | Independent role-like and filler-like codes bound dynamically | A/I | single study |
| kolibius2023hippocampal | Single-unit recording in episodic memory | 30 patients | Multi-element episodes | Episode-specific conjunctive neurons in hippocampus | Conjunctive coding of bound episodes | A/I | single study; in tension with concept-cell invariance |
| kutter2018single | Single-unit recording in a calculation task | Neurosurgical patients | Nonsymbolic (dot) and symbolic (numeral) numbers | Number-tuned neurons, but separate populations per format | Number is represented by neurons, but not by one amodal symbol at the single-cell level | A/I | single study |
| kutter2022neuronal | Single-unit recording during arithmetic | Neurosurgical patients | Addition and subtraction cued by different notations | Notation-independent rule codes; static in hippocampus, dynamic in parahippocampal cortex | Abstract operation codes | A/I | single study |
| wallis2001single | Single-unit recording in prefrontal cortex | Macaques | Same/different rule switching with novel pictures | Most prevalent activity encodes the abstract rule | Rule representations independent of stimuli | A/I | replicated (muhammad2006comparison) |
| ninokura2004integration | Single-unit recording in lateral prefrontal cortex | Macaques | Three-object sequences | Object cells, rank cells and object × rank cells, segregated ventrally and dorsally | Filler, role and conjunctive codes coexist | A/I | single study |
| xie2022geometry | Two-photon calcium imaging in prefrontal cortex | Macaques | Spatial sequence working memory | Delay state is a sum of rank-specific location subspaces; generalises to novel sequences | Population-level role (rank) × filler binding | A/I | single study (extended by the same group) |
| liu2019human | MEG decoding of replay | Adult humans | Abstract ordering rule applied to new objects | Replay follows the rule-implied order; a factorized position code precedes the sensory code | Structural roles factorized from content | A/I | single study |
| courellis2024abstract | Single-unit population geometry | Neurosurgical patients | Learning an inferential task by trial and error or instruction | Disentangled, abstract variables in hippocampus only after inference is learned | Abstract variables emerge with inferential competence | A/I | single study |
| martin2020tensors | Simulation plus two behavioural experiments | Adults | Similarity of shared-predicate pairs (e.g. fuzzy cactus vs fuzzy penguin) | Humans judge shared-role arguments similar; TPR similarity tracks the arguments | Multiplicative binding violates variable-value independence | A | single study |
| kriete2013indirection | Computational model of prefrontal cortex and basal ganglia | Model | Pointer stripes gating content stripes | Systematic generalisation beyond training | Biologically plausible indirection approximates variable binding | A/I | single study (model) |

## Challenges and responses

**C1. Is Gallistel's negative argument sound? (synaptic-side challenge)**

- Challenge. Synapse-specific LTP and LTD causally switch memories off and on
  [@nabavi2014engineering]. Spine ensembles are necessary for specific skills
  [@hayashitakagi2015labelling]. Molecular complexes keep synapse-specific potentiation going
  despite turnover [@tsokas2024kibra] (but see the knockout challenge, Addendum R02), which
  answers Crick's turnover problem [@crick1984memory; @lisman1985mechanism]. Hebbian cell-assembly
  theory, together with intrinsic plasticity, can account for learning and memory
  [@langille2018synaptic; @lisman2018memory]. Reviewing Gallistel and King, Dayan doubts, as a
  philosophical encyclopedia reports him, that brains display a clean separation between central
  processor and read/write memory [@dayan2009neurocomputational; @rescorla2015computational]. Only
  the review's opening paragraph could be read, so its further objections are unchecked (Addendum,
  R09) [corrected by verifier].
- Response. Gallistel's argument concerns *what* is stored, a readable quantity, not *whether*
  synapses are necessary for expression. In a jointly written review he grants that synaptic
  strength may govern memory "accessibility or retrievability" [@queenan2017research]. His review
  with Langille presents synaptic change, on the associative view, as a "blueprint" for reinstating
  activity patterns rather than a store of symbols [@langille2020locating] [corrected by verifier].
  He argues that no one has proposed how a number is written into synaptic conductances
  [@gallistel2017coding]. The engram experiments manipulate binary associative content and so do not meet this demand (KQ2 inferences).
  Synaptic volatility [@mongillo2017intrinsic] is a further difficulty for the synaptic side.
  Network-level answers exist [@susman2019stable], but they too store attractor patterns, not
  addressable numbers.

**C2. The molecular hypothesis lacks a code (challenge to Gallistel and Glanzman)**

- Challenge. No intracellular molecule has been shown to encode a learned value.
  - The *Aplysia* RNA transfer is a nonassociative sensitization, a single-laboratory result
    [@bedecarrats2018rna].
  - Earlier memory-transfer claims of the 1960s failed replication across laboratories
    [@byrne1966memory].
  - The learned Purkinje pause is activated through the mGluR7 receptor: mGluR7 antagonists
    abolish its expression [@johansson2015activation] [corrected by verifier]. The stored value
    could therefore sit downstream of that receptor, for example in ion-channel or receptor states,
    rather than in nucleic acids.
  - Dayan's review says the book "coyly forswears a solution of its own, bar the Conradian
    possibility that something close to the molecular heart of neurons might be involved"; that is,
    the book offers a possibility rather than a proposed mechanism [@dayan2009neurocomputational]
    [corrected by verifier].
- Response. Gallistel frames the molecular proposal as the most plausible *place to look*, given
  coding constraints [@gallistel2017coding; @gallistel2018finding; @gallistel2021physical].
  Akhlaghpour shows that RNA editing would suffice for universal computation
  [@akhlaghpour2022rnabased]. Engineered cells already record symbol sequences in DNA
  [@chen2024symbolic]. Signalling cascades in non-neural cells show memory-like properties
  [@kukushkin2024massedspaced; @gershman2021reconsidering]. These are proofs of possibility, not
  of actuality. The honest status of the molecular hypothesis is *unconfirmed but not refuted*.

**C3. The engram-connectivity reading of Ryan et al. (2015)**

- Challenge. The same experiment is read as showing that information is in engram-cell
  *connectivity*. That is a circuit-level store, and it would vindicate a non-molecular
  implementation [@ryan2015engram; @ryan2021engram; @ortegadesanluis2023engram].
- Response. The jointly authored review treats connectivity and intracellular mechanisms as
  possibly complementary [@queenan2017research]. Gallistel's further claim is that connectivity
  patterns are poorly suited to symbols that are "rapidly generated in the course of computations"
  [@gallistel2021physical]. Resolving this needs a test with quantitative content (KQ6, finding
  64).

**C4. Concept cells and role registers may be conjunctive, not compositional**

- Challenge.
  - Hippocampal episode-specific neurons code conjunctions, not elements
    [@kolibius2023hippocampal].
  - Narrow noun-verb conjunctions and hippocampal pattern separation coexist with broad role codes
    [@frankland2020two].
  - The lmSTC agent and patient codes may overlap spatially rather than form separate registers
    [@lalisse2021distributed].
  - Symbolic and nonsymbolic number are carried by different neurons [@kutter2018single].
- Response. Conjunctive and independent codes may serve different functions: pattern-separated
  episodic indexing versus generalisable roles [@frankland2020two]. Independent populations that
  bind by co-firing are documented [@bausch2026distinct]. Notation-independent operation codes
  exist [@kutter2022neuronal]. Overlap in voxel space does not by itself rule out functional
  independence at the level of neural populations. This remains open.

**C5. Population geometry instead of symbols**

- Challenge. The best-supported abstract codes are geometric properties of populations: linear
  generalisation and disentangling [@bernardi2020geometry; @courellis2024abstract;
  @xie2022geometry]. One could read this as abstraction without discrete symbols.
- Response. The symbolic camp can count factorized, cross-generalising subspaces as
  *implementations* of variables: subspaces as registers, ranks as roles. On this view geometry
  would be the neural realisation of the algebraic structure. Kazanina and Poeppel endorse
  separating structure from objects as the basis for role-filler independence, but their own
  proposal rests on single cell types and remapping, not on population geometry
  [@kazanina2023neural] [corrected by verifier]. Frankland and Greene's review
  instead treats map-like and sentence-like representations as distinct but complementary
  contributions [@frankland2020concepts] [corrected by verifier]. Whether
  such codes are discrete, as the charter's "discrete symbol" assumption requires, is not settled.
  Rank subspaces index discrete positions [@xie2022geometry]. Disentangled task variables are
  defined over discrete task states [@courellis2024abstract].

**C6. Binding by synchrony**

- Challenge. Shadlen and Movshon argued that the evidence for synchrony as the binding mechanism
  is weak and that the hypothesis faces computational problems [@shadlen1999synchrony]. This bears
  on LISA, DORA and SHRUTI.
- Response. Proponents point to oscillatory signatures of structure-building
  [@martin2017mechanism; @martin2020compositional] and to gamma and theta coupling between
  prefrontal and posterior regions [@knowlton2012neurocomputational; @lisman2013theta]. A direct
  test of phase-coded role-filler binding in neurons has not been reported.

**C7. Is "neural computation" digital at all?**

- Challenge. Piccinini and Bahar argue that neural computation is *sui generis*, neither digital
  nor analog, and that computational theories of cognition that rely on non-neural notions of
  computation ought to be replaced or reinterpreted in terms of neural computation
  [@piccinini2013neural] [corrected by verifier].
- Response. The symbolic claim needs discrete, form-sensitive *types* at the algorithmic level,
  not digital hardware [@fodor1988connectionism; @marr1982vision]. Gallistel's specific claim that
  the memory medium is digital (molecular) is a stronger, separate hypothesis
  [@gallistel2018finding].

**Associationist targets (charter §4.1).**

- Target: Hebbian associative strength, as the classical associationist model of memory. The
  refutation is the behavioural evidence that learned *quantities* (intervals, rates,
  informativeness) govern acquisition, which associative strength does not represent
  [@gallistel2014time; @gallistel2013neuroscience].
- Target: content-addressable attractor memories [@hopfield1982neural]. They retrieve by
  similarity, and Gallistel argues they cannot supply arbitrary addresses and readable values
  [@gallistel2009memory]. Key-value proposals from the neural-modelling side make a related move,
  separating keys (addresses) from values, though they do not present this as a response to
  Gallistel [@gershman2025keyvalue] [corrected by verifier].

## Internal debates

**D1. Molecular addressable memory versus neural-circuit abstraction** (RQ6; see 13).

- Gallistel and Glanzman: the symbol store is intracellular and molecular
  [@gallistel2021physical; @gallistel2018finding; @gold2021central; @akhlaghpour2022rnabased;
  @trettenbrein2016demise].
- Circuit or assembly theorists *within* the symbolic tradition: symbols are realised by
  assemblies or population codes and the operations on them. Positions include the assembly
  calculus [@papadimitriou2020brain; @mitropolsky2021biologically], semantic pointers
  [@eliasmith2013build], neural blackboards [@vandervelde2006neural], and the view that the LoT's
  ingredients are found in cell types and remapping [@kazanina2023neural].
- Middle positions: Langille and Gallistel stage the disagreement itself
  [@langille2020locating]; Queenan et al. treat the two as complementary
  [@queenan2017research]; Colaço and Najenson say rivalry depends on the explanandum
  [@colaco2023memory].

**D2. Which binding operator?**

- Synchrony or asynchrony with preserved role-filler independence
  [@hummel1997distributed; @doumas2008theory; @martin2020tensors].
- Multiplicative tensor or VSA binding [@smolensky1990tensor; @plate1995holographic;
  @smolensky2022neurocompositional; @gayler2006vector].
- Pointer or indirection binding [@kriete2013indirection; @webb2021emergent; @marcus2001algebraic].
- Gating through neural blackboards [@vandervelde2006neural].

Martin and Doumas's argument against tensor products turns on the charter's role-filler
independence criterion [@martin2020tensors]. From the Smolensky side, a reanalysis that does not
engage Martin and Doumas directly finds that a structure-sensitive superposition model, derived from
tensor product representations, decodes the fMRI role data better than a localist model
[@lalisse2021distributed] [corrected by verifier].

**D3. Localist versus distributed symbol tokens.**

- Sparse, invariant concept cells as explicit tokens [@quianquiroga2012concept;
  @quianquiroga2026years], and Bowers's case for grandmother-like localist codes
  [@bowers2009biological].
- Distributed population codes [@xie2022geometry; @bernardi2020geometry].
- Conjunctive episode codes [@kolibius2023hippocampal].

**D4. How much can neural data constrain symbolic theory?**

- Behaviour-first and formal-isomorphism positions [@krakauer2017neuroscience;
  @piantadosi2024formalising].
- Explanatory neurolinguistics, which asks for matched primitives [@embick2015computationalist;
  @poeppel2012maps].
- The "ingredients are available" optimism [@kazanina2023neural], against commentary that disputes
  the mapping [@vanbree2024neural].

**D5. Canonical versus heterogeneous cortical computation.** Marcus, Marblestone and Dean argue for
heterogeneous elementary computations, with variable binding localised to particular circuits
[@marcus2014atoms]. Large unified models try to show one architecture covering many tasks
[@eliasmith2012large].

## Open questions

- Interval value: does pharmacological or genetic manipulation of the mGluR7-triggered
  intracellular cascade in a trained Purkinje cell *shift* the stored interval, rather than
  abolish the pause? A shift would show that a molecular state encodes the value
  [@johansson2015activation; @gallistel2022quantitative].
- Two readings: can two different downstream computations be shown to read the same
  cell-intrinsic interval engram, for example one triggering onset and one offset, or two
  behavioural readouts? This would confirm "read-many" access.
- Engram writing: can an engram be written with a *graded quantitative* content by optogenetic or
  chemogenetic means, and is the written value carried by connectivity or by intracellular state?
  This would decide between [@ortegadesanluis2023engram] and [@gallistel2021physical].
- RNA transfer: does RNA transfer of an *associative* memory with quantitative content (a specific
  CS-US interval) succeed in an independent laboratory, under blind and pre-registered conditions
  [@bedecarrats2018rna; @byrne1966memory]?
- Role registers, causal test: does focal stimulation or transcranial perturbation of the lmSTC
  agent subregion selectively swap or degrade agent assignment in comprehension of reversible
  sentences, leaving lexical identity intact [@frankland2015architecture]?
- Role registers, rank subspaces: does perturbing a rank-specific subspace in prefrontal cortex
  disrupt recall of the item at that rank without disrupting the item at other ranks
  [@xie2022geometry]?
- Separate populations: in human MTL, do the separate content and context populations show the
  variable-value independence signature predicted by synchrony models and violated by tensor
  products, measured at the neural level [@bausch2026distinct; @martin2020tensors]?
- Concept cells: are context-invariant concept cells absent in non-human primates recorded with
  comparable stimuli and tasks, as the uniqueness hypothesis predicts [@quianquiroga2026years]?
- Logical operators: what neural mechanism implements negation, disjunction, quantification and
  multiplace predicates [@kazanina2023neural]?
- Formal isomorphism: for the a^n b^n and path-integration cases, which candidate substrates satisfy
  the formal-isomorphism conditions together with the stated physical constraints (stability,
  density, energetic cost) [@piantadosi2024formalising]?

## Addendum: honesty and verification pass (2026-12-07)

Items R02, R09, R15, R27, R47 and R48 of `workflows/residuals_triage_2026-12-07.json`. New works are
recorded in `bibliography/verification/08_neural_implementation_memory_p90.json`. Checks of works
already cited are recorded in place: `dayan2009neurocomputational` in
`08_neural_implementation_memory_p2.json` and `01_lot_ctm_foundations_p3.json`;
`frankland2015architecture` and `lalisse2021distributed` in
`08_neural_implementation_memory_p3.json`. Searches used Crossref, OpenAlex (citing works), PubMed,
PMC full text and web search, all on 2026-12-07. Finding 26, the KQ1 takeaway, the KQ2 and KQ3 gaps,
challenge C1 and four rows of the landmark table were corrected in place to match this addendum;
note 01 finding 43 is flagged [unchecked] (R09).

- **R02 (source): the PKMζ-knockout challenge and the compensation reply.** Finding 26 presented the
  KIBRA-PKMζ result as the synaptic camp's answer to the turnover problem without the published
  challenge to PKMζ itself. Two 2013 studies found normal learning and memory in mice lacking PKMζ,
  and one of them also found normal hippocampal LTP. In that one, both conventional and conditional
  PKC-ζ/PKM-ζ knockouts showed normal Schaffer collateral-CA1 transmission and LTP and no deficits
  in several hippocampus-dependent tasks, and ZIP, the peptide used in the erasure experiments,
  "still reverses LTP" in the knockouts, "indicating that the effects of ZIP are independent of
  PKM-ζ" [@volk2013pkm]. In the other, null mice lacking both PKC-ζ and PKM-ζ showed no deficits in
  cued fear conditioning, object recognition, object location, cocaine place preference or motor
  learning; ZIP in the nucleus accumbens still reduced cocaine place preference; and in vitro, ZIP
  and scrambled ZIP inhibited PKM-ζ, PKC-ι and PKC-ζ with similar inhibition constants
  [@lee2013prkcz]. [Marr:I] [Evidence:neurophysiological] Specificity critiques of ZIP came from
  other laboratories too: ZIP and chelerythrine did not inhibit PKMζ in cultured cells or brain
  slices, and the authors judged PKMζ "unlikely to be the mediator of synaptic plasticity or memory"
  [@wuzhang2012cellular]; ZIP and scrambled ZIP raised spontaneous activity and intracellular
  calcium, and ZIP at 5-10 μM was excitotoxic to cultured hippocampal neurons [@sadeh2015zeta];
  intrahippocampal ZIP reduced local field potentials about as much as lidocaine, "a serious
  confound in interpreting the behavioral effects of ZIP" [@leblancq2016zip]. [Marr:I]
  [Evidence:neurophysiological] The PKMζ camp's response is compensation. In PKMζ-null mice the
  closely related atypical isoform PKCι/λ persistently increases during LTP maintenance; PKMζ
  antisense blocks late-LTP and spatial long-term memory in wild-type but not null mice, and a
  PKCι/λ antagonist does the reverse; "whereas PKMζ is essential for wild-type LTP and long-term
  memory, persistent PKCι/λ activation compensates for PKMζ loss in PKMζ-null mice"
  [@tsokas2016compensation]. [Marr:I] [Evidence:neurophysiological] A review from the same camp
  argues that four isoform-specific genetic approaches reconcile the conflict, that "under
  physiological conditions, PKMζ is the principal PKC isoform that maintains LTP and long-term
  memory", and that a hierarchy of compensating kinases may exist [@sacktor2017genetics]. [Marr:I]
  [Evidence:review] The 2024 KIBRA-PKMζ study disrupted maintenance with two dimerization
  antagonists rather than ZIP [@tsokas2024kibra]. This pass did not search for replies by the 2013
  knockout authors to the compensation account. Linking inference: these are implementation-level
  results about how synaptic potentiation is maintained; they bear on the synaptic store of the
  associative view, not on Gallistel's claim about what kind of quantity must be stored (C1). For
  Chapter 08 §8.4: state the knockout challenge [@volk2013pkm; @lee2013prkcz] and the
  ZIP-specificity critiques, then the compensation response [@tsokas2016compensation;
  @sacktor2017genetics], so that the KIBRA-PKMζ result [@tsokas2024kibra] reads as an answer to a
  published challenge, not as uncontested.

- **R09 (check): Dayan (2009).** Outcome: unverifiable against the primary text. The review is still
  paywalled; the publisher page shows only its opening paragraph, and no open copy was located. The
  verified point remains the opening-paragraph quotation already used in C2 (the book "coyly
  forswears a solution of its own, bar the Conradian possibility that something close to the
  molecular heart of neurons might be involved") [@dayan2009neurocomputational]. The separation
  objection is known only at second hand: the Stanford Encyclopedia of Philosophy says "Others doubt
  that brains display clean Turing-style separation between central processor and read/write memory
  (Dayan 2009)", and that Dayan, Donahoe and Mole "argue that biologically plausible neural network
  models can accommodate at least some of the case studies", Dayan and Donahoe arguing that such
  models "can dispense with anything resembling read/write memory" [@rescorla2015computational].
  [Marr:A/I] [Evidence:review] The functionalist concession, the cortical-uniformity argument and
  the finite-state versus Turing-machine contrast attributed to the review in note 01 finding 43
  could not be checked, and that finding is now flagged [unchecked]. Gallistel's response (C1)
  stands: his argument concerns what is stored, a readable quantity, not whether synapses or
  distributed networks are necessary for expression, and no one has proposed how a number is written
  into synaptic conductances [@queenan2017research; @gallistel2017coding]. [Marr:C/I] For Chapters
  00, 01 and 08: keep the opening-paragraph quotation; the separation doubt may be cited only as the
  encyclopedia's characterisation; say that the review's further objections could not be checked.

- **R15 (check): Frankland and Greene (2015) and the reanalysis.** Outcome: confirmed; full text of
  the PNAS paper and supplement read. In Experiment 2 (25 participants), classifiers for the
  identity of the agent and of the patient were trained on sentences with four of five verbs and
  tested on the withheld verb. In a post hoc analysis in the Supporting Information, "role-neutral"
  classifiers for noun identity were at chance in the anterior agent, posterior agent and patient
  subregions; the patient subregion identified the patient significantly better than it identified
  nouns role-neutrally, while the two agent subregions only trended that way (P = 0.097 and 0.09).
  The authors conclude that these subregions "are encoding role-specific information, rather than
  role-neutral semantic information". Patient identity was at chance in the agent subregions, and
  "[n]o regions of lmSTC carried information about the surface subject and surface object of the
  sentence". No classifier was trained on agent identity and tested on patient identity, or the
  reverse, so the paper reports no test of whether one filler code generalises across roles (the
  independence test of finding 65). Experiment 3, reported in the Supporting Information (41
  participants; animal nouns; active and passive sentences), is an internal replication: "These
  results thus replicate those of experiment 2", with a selective patient subregion, while "the
  evidence for selectivity in the agent region is suggestive but somewhat weaker". [Marr:A/I]
  [Evidence:neuroimaging] [@frankland2015architecture] Linking inference: decodable role-specific
  voxel patterns (implementation) are read as variable-like registers for agent and patient
  (algorithm); without a cross-role test they do not show one filler code reused across roles. The
  reanalysis quotation is confirmed: "The evidence as to the role-selectivity of these estimated
  patterns is equivocal; however, to the extent that they are role-selective, this role-selectivity
  is not manifested in a localist representation of these patterns, but rather as a set of
  distributed filler-role bindings quite unlike the data registers of a computer." It is an
  exploratory, uncorrected reanalysis of the Experiment 2 data, with effects of about 1-2%; in its
  own role-swap cross-decoding, patients decoded with agent patterns were not significant in any
  region, while agents decoded with patient patterns trended in the patient region and were
  significant over all voxels. (Preprint.) [Marr:A/I] [Evidence:computational]
  [@lalisse2021distributed] Recommended wording for every chapter citing
  [@frankland2015architecture]: role-specific patterns were reported for agent and patient in left
  mid-superior temporal cortex; the paper did not report a test of whether one code generalises
  across roles; and a preprint reanalysis argues that the bindings are distributed and
  non-orthogonal [@lalisse2021distributed] (preprint). The KQ3 gap on the "dissertation-era internal
  replication" is corrected: the replication is the paper's own supplementary Experiment 3. No
  replication by another laboratory was found.

- **R27 (check): a published reply to Ryan et al. (2015) from the synaptic camp.** Outcome: no
  direct reply located. Synaptic-camp reviews cite the result only in passing: Lisman's review of
  engram storage molecules, which concludes that "the engram is stored by an LTP process in which
  CaMKII is a critical memory storage molecule", cites it as "(but see [7])" [@lisman2017criteria],
  and Lisman and colleagues cite it as "(but see refs. 62,63)" [@lisman2018memory]. Langille and
  Brown's survey of opposition to the synaptic theory does not cite it [@langille2018synaptic].
  [Marr:I] [Evidence:review] The nearest engagements are these. Abraham, Jones and Glanzman note
  that "[w]hether changes at other synapses in the memory circuit remained impervious to the protein
  synthesis inhibitor is not yet known", and that the connectivity model "could still be viewed by
  believers of the synaptic plasticity and memory hypothesis as being in keeping with the notion
  that synapses at some point in the circuit are the critical units of memory storage"
  [@abraham2019plasticity]. Titley, Brunel and Hansel give the synaptic-learning interpretation,
  that photostimulation "simply bypasses the need for sufficiently strong synaptic drive", before
  arguing that intrinsic excitability may suffice [@titley2017neurocentric]. In the 2016 forum,
  Pignatelli, Ryan and Tonegawa themselves call the idea that synapses active at encoding dictate
  engram-cell connectivity "compatible with the broad view that synapses are the basic units of
  information storage" [@poo2016memory]. [Marr:I] [Evidence:review] A synaptic-side interpretation
  that differs from the connectivity reading, though it is not framed as a reply and does not
  directly contradict the 2015 result: after complete retrograde amnesia, optogenetic stimulation of
  auditory inputs to the lateral amygdala "failed to induce memory recall, implying that the memory
  engram no longer existed in that circuit", and "synapse-specific plasticity guarantees the
  identity and storage of individual memories" (abstract only; the stimulation targeted input
  terminals, not tagged engram cell bodies as in the 2015 study) [@abdou2018synapsespecific].
  [Marr:I] [Evidence:neurophysiological] A direct commentary came from the retrieval-failure
  tradition instead: it agrees that the amnesia is a retrieval deficit, argues that "retrieval can
  be achieved even when the morphological changes due to conditioning were prevented by PSI", and
  offers a state-dependency account [@gisquetverrier2016commentary]. [Marr:I] [Evidence:theoretical]
  For Chapter 08: "on the review's reading of the synaptic-plasticity sources (Table 8.2), these
  theorists do not share that reading". For Chapter 01: label the two-sided reading of the result as
  the chapter's own inference; no Gallistel response to it was located either.

- **R47 (source): critiques of the Purkinje intrinsic-timing result.** Outcome: no failed
  replication and no paper dedicated to criticising [@johansson2014memory] was located; independent
  groups give qualified readings. The target is the network-timing account, in which "different sets
  of granule cells are active at different times during the conditioned stimulus" and responding is
  suppressed at unreinforced times; a lesion prediction of that simulation was confirmed in rabbits
  [@medina2000timing]. [Marr:A/I] [Evidence:computational] The Lund group had already argued that
  one or two mossy-fibre impulses suffice to elicit a conditioned Purkinje response with a normal
  time course, which "poses a serious challenge to the standard view of the role of parallel fiber
  impulses in response timing" [@jirenhed2011time]. [Marr:I] [Evidence:neurophysiological]
  Independent readings:
  - A joint review by two Lund authors and a network-timing author answers the objection that direct
    parallel-fibre stimulation might drive granule cells antidromically (such patterns are "likely
    to be overridden") but concludes that whether time-varying granule-cell input also contributes
    "remains an open question" [@johansson2016mechanisms]. [Marr:I] [Evidence:review]
  - "[T]he extent to which the dynamics of the granule cell layer contribute to the cerebellum's
    ability to support precise learned timing remains unresolved" [@raymond2018computational].
    [Marr:A/I] [Evidence:review]
  - In awake mice, an independent laboratory noted the field's reliance on the decerebrate
    preparation and found molecular-layer interneuron activity correlated with conditioned
    responses: "Our MLI data may seem at odds with the Johansson et al. (2014) study ... However,
    these findings are not mutually exclusive" [@tenbrinke2015evolving]. Removing both
    parallel-fibre LTD and interneuron inhibition severely impaired but did not abolish
    conditioning, and the authors allow that an intrinsic mechanism "may still depend on optimized
    synaptic inputs" [@boele2018impact]. [Marr:I] [Evidence:neurophysiological]
  - An independent model places the interval memory within individual parallel-fibre synapses
    through mGluR7 translocation, reading the Lund data as "a novel form of synaptic plasticity". It
    also states that "the presence of mGluR 7 receptors on Purkinje cells is highly controversial":
    early studies reported mGluR7 in Purkinje cells, but a later study with specific immunostaining
    found none on their spines or cell bodies, so immunohistochemical confirmation "is still
    necessary" [@mandwal2021biochemical]. [Marr:A/I] [Evidence:computational]
  - From the same research line, an in vitro mouse-slice study reproduced simple-spike suppression
    during the CS, blocked by a Kir3 antagonist, but reports: "In this data set we did not observe
    such adaptive timing"; the authors suggest that recording duration may explain this
    [@gornov2026classical]. [Marr:I] [Evidence:neurophysiological]
  The Lund group's response remains the passage-of-time model, which reproduces the response's
  invariance to probe structure where network-timing models do not [@ricci2023computational], and
  the quantitative single-trial analysis [@gallistel2022quantitative]. Recommended wording for
  chapters citing [@johansson2014memory]: replicated within the Lund network; no independent
  replication or dedicated critique was located (searched 2026-12-07); independent laboratories
  treat the relative contribution of cell-intrinsic and granule-cell network timing as unresolved
  [@raymond2018computational; @tenbrinke2015evolving].

- **R48 (source): comments on the *Aplysia* RNA-transfer result.** Outcome: no independent
  replication located (OpenAlex lists 125 citing works, screened 2026-12-07). Peer-reviewed comments
  do exist, so the KQ2 gap is corrected:
  - An independent *Aplysia* nociception researcher calls the study "surprising" and questions the
    authors' assumption that the transferred RNA is part of the engram of sensitization: the RNA
    "might be produced within any neurons (or other cell types) strongly activated (directly or
    indirectly) by the noxious shock"; the RNA-induced hyperexcitability of dissociated nociceptors
    "is unlikely to explain the observed enhancement of defensive siphon withdrawal because the
    siphon responses were elicited by weak tactile stimuli"; and the test reveals an "allodynia-like
    effect". On this reading extracellular RNAs "might be yet another of the myriad extracellular
    signals that produce nociceptive sensitization". He proposes a test stimulus that activates the
    nociceptors as a further check [@walters2018nociceptive]. This is an alternative reading of the
    mechanism, not a failed replication. [Marr:I] [Evidence:review]
  - A review from the engram-connectivity camp says the effect "has been provocatively attributed to
    the transfer of noncoding molecules of RNA" and notes that "this study did not investigate the
    transfer of steady-state RNA of trained animals, but RNA was taken from animals immediately
    after they recalled the experience" [@ortegadesanluis2022understanding]. [Marr:I]
    [Evidence:review]
  - Langille and Brown read the result as consistent with the synaptic theory: "the modified
    expression of these gene products likely serves to change synaptic weights, an idea supported by
    Bèdècarrats et al.'s (2018) demonstration of an increase in sensory neuron excitability", while
    granting that such "minority opinions ... cannot be ruled out" [@langille2018synaptic]. [Marr:I]
    [Evidence:review]
  - A commentary titled as "a sober assessment" of the experiment [@mattei2018memory] could not be
    read (no abstract, paywalled); its content is not characterised here.
  The authors' side: in a review co-authored by Glanzman, "[t]he strongest challenge to date to the
  synaptic plasticity hypothesis of memory storage comes from" this study; the review acknowledges
  the 1960s transfer failures and asks how donor RNA "escaped rapid degradation by RNases",
  suggesting nuclease-resistant circular RNAs as "[a] potential answer" [@abraham2019plasticity].
  [Marr:I] [Evidence:review] No reply by Glanzman's group to the nociceptive-sensitization reading
  was located.

- **Cross-reference (residual R03, recorded in note 14): grid cells and theta.** The bat result
  that grid cells exist without continuous theta oscillations was presented as strong evidence
  against oscillatory-interference models of grid cells, in which interference between somatic and
  dendritic theta-band oscillations in single neurons turns a temporal oscillation into a
  spatially periodic grid [@yartsev2011grid]. A published comment argued that the bat data may be
  consistent with those models, the apparent lack of theta rhythmicity reflecting slow movement
  speeds and low firing rates [@barry2012models]; the authors replied and upheld their
  interpretation [@yartsev2012reply]. The question is contested, not settled. Details, the
  verification records and challenge C10 are in note 14's addendum (R03). [Marr:I]
  [Evidence:neurophysiological]

## Sources

All entries are `unverified` until the verifier runs. Where Crossref, OpenAlex or PubMed already
matched the record during research, this is noted for the verifier's convenience; it is not a
verification status.

- [@gallistel2009memory] Gallistel, C. R., & King, A. P. (2009). *Memory and the computational brain: Why cognitive science will transform neuroscience*. Wiley-Blackwell. https://doi.org/10.1002/9781444310498 (verified)
- [@gallistel2013neuroscience] Gallistel, C. R., & Matzel, L. D. (2013). The neuroscience of learning: Beyond the Hebbian synapse. *Annual Review of Psychology*, 64, 169–200. https://doi.org/10.1146/annurev-psych-113011-143807 (verified)
- [@gallistel2014time] Gallistel, C. R., & Balsam, P. D. (2014). Time to rethink the neural mechanisms of learning and memory. *Neurobiology of Learning and Memory*, 108, 136–144. https://doi.org/10.1016/j.nlm.2013.11.019 (verified)
- [@gallistel2017coding] Gallistel, C. R. (2017). The coding question. *Trends in Cognitive Sciences*, 21(7), 498–508. https://doi.org/10.1016/j.tics.2017.04.012 (verified)
- [@gallistel2018finding] Gallistel, C. R. (2018). Finding numbers in the brain. *Philosophical Transactions of the Royal Society B*, 373(1740), 20170119. https://doi.org/10.1098/rstb.2017.0119 (verified; Crossref gives online publication January 2018 and the issue date 19 February 2018; PubMed's date field reads 2017)
- [@gallistel2019understanding] Gallistel, C. R. (2019). Our understanding of neural codes rests on Shannon's foundations [Commentary]. *Behavioral and Brain Sciences*, 42, e226. https://doi.org/10.1017/S0140525X19001249 (verified)
- [@gallistel2021physical] Gallistel, C. R. (2021). The physical basis of memory. *Cognition*, 213, 104533. https://doi.org/10.1016/j.cognition.2020.104533 (verified)
- [@gallistel2022quantitative] Gallistel, C. R., Johansson, F., Jirenhed, D.-A., Rasmussen, A., Ricci, M., & Hesslow, G. (2022). Quantitative properties of the creation and activation of a cell-intrinsic duration-encoding engram. *Frontiers in Computational Neuroscience*, 16, 1019812. https://doi.org/10.3389/fncom.2022.1019812 (corrected: fifth author is Ricci, M. (Matthew Ricci), not Ricci, M. R.)
- [@langille2020locating] Langille, J. J., & Gallistel, C. R. (2020). Locating the engram: Should we look for plastic synapses or information-storing molecules? *Neurobiology of Learning and Memory*, 169, 107164. https://doi.org/10.1016/j.nlm.2020.107164 (verified)
- [@piantadosi2024formalising] Piantadosi, S. T., & Gallistel, C. R. (2024). Formalising the role of behaviour in neuroscience. *European Journal of Neuroscience*, 60(5), 4756–4770. https://doi.org/10.1111/ejn.16372 (verified)
- [@queenan2017research] Queenan, B. N., Ryan, T. J., Gazzaniga, M. S., & Gallistel, C. R. (2017). On the research of time past: The hunt for the substrate of memory. *Annals of the New York Academy of Sciences*, 1396(1), 108–125. https://doi.org/10.1111/nyas.13348 (verified)
- [@johansson2014memory] Johansson, F., Jirenhed, D.-A., Rasmussen, A., Zucca, R., & Hesslow, G. (2014). Memory trace and timing mechanism localized to cerebellar Purkinje cells. *PNAS*, 111(41), 14930–14934. https://doi.org/10.1073/pnas.1415371111 (verified)
- [@johansson2015activation] Johansson, F., Carlsson, H. A. E., Rasmussen, A., Yeo, C. H., & Hesslow, G. (2015). Activation of a temporal memory in Purkinje cells by the mGluR7 receptor. *Cell Reports*, 13(9), 1741–1746. https://doi.org/10.1016/j.celrep.2015.10.047 (verified)
- [@jirenhed2017learned] Jirenhed, D.-A., Rasmussen, A., Johansson, F., & Hesslow, G. (2017). Learned response sequences in cerebellar Purkinje cells. *PNAS*, 114(23), 6127–6132. https://doi.org/10.1073/pnas.1621132114 (verified)
- [@ricci2023computational] Ricci, M., Kim, J., & Johansson, F. (2023). A computational passage-of-time model of the cerebellar Purkinje cell in eyeblink conditioning. *Frontiers in Computational Neuroscience*, 17, 1108346. https://doi.org/10.3389/fncom.2023.1108346 (corrected: first author is Ricci, M. (Matthew Ricci), not Ricci, M. R.)
- [@chen2014reinstatement] Chen, S., Cai, D., Pearce, K., Sun, P. Y.-W., Roberts, A. C., & Glanzman, D. L. (2014). Reinstatement of long-term memory following erasure of its behavioral and synaptic expression in *Aplysia*. *eLife*, 3, e03896. https://doi.org/10.7554/eLife.03896 (verified)
- [@bedecarrats2018rna] Bédécarrats, A., Chen, S., Pearce, K., Cai, D., & Glanzman, D. L. (2018). RNA from trained *Aplysia* can induce an epigenetic engram for long-term sensitization in untrained *Aplysia*. *eNeuro*, 5(3), ENEURO.0038-18.2018. https://doi.org/10.1523/ENEURO.0038-18.2018 (verified)
- [@gold2021central] Gold, A. R., & Glanzman, D. L. (2021). The central importance of nuclear mechanisms in the storage of memory. *Biochemical and Biophysical Research Communications*, 564, 103–113. https://doi.org/10.1016/j.bbrc.2021.04.125 (verified)
- [@abraham2019plasticity] Abraham, W. C., Jones, O. D., & Glanzman, D. L. (2019). Is plasticity of synapses the mechanism of long-term memory storage? *npj Science of Learning*, 4, 9. https://doi.org/10.1038/s41539-019-0048-y (verified)
- [@akhlaghpour2022rnabased] Akhlaghpour, H. (2022). An RNA-based theory of natural universal computation. *Journal of Theoretical Biology*, 537, 110984. https://doi.org/10.1016/j.jtbi.2021.110984 (verified; an erratum appeared in vol. 566, 111481, 2023)
- [@trettenbrein2016demise] Trettenbrein, P. C. (2016). The demise of the synapse as the locus of memory: A looming paradigm shift? *Frontiers in Systems Neuroscience*, 10, 88. https://doi.org/10.3389/fnsys.2016.00088 (verified)
- [@gershman2021reconsidering] Gershman, S. J., Balbi, P. E. M., Gallistel, C. R., & Gunawardena, J. (2021). Reconsidering the evidence for learning in single cells. *eLife*, 10, e61907. https://doi.org/10.7554/eLife.61907 (verified)
- [@gershman2023molecular] Gershman, S. J. (2023). The molecular memory code and synaptic plasticity: A synthesis. *BioSystems*, 224, 104825. https://doi.org/10.1016/j.biosystems.2022.104825 (verified; mixed source: inference framing excluded per charter §4.1)
- [@kukushkin2024massedspaced] Kukushkin, N. V., Carney, R. E., Tabassum, T., & Carew, T. J. (2024). The massed-spaced learning effect in non-neural human cells. *Nature Communications*, 15, 9635. https://doi.org/10.1038/s41467-024-53922-x (verified)
- [@shomrat2013automated] Shomrat, T., & Levin, M. (2013). An automated training paradigm reveals long-term memory in planarians and its persistence through head regeneration. *Journal of Experimental Biology*, 216(20), 3799–3810. https://doi.org/10.1242/jeb.087809 (verified; Crossref's record has the title variant "in planaria", PubMed and the journal "in planarians")
- [@byrne1966memory] Byrne, W. L., Samuel, D., Bennett, E. L., Rosenzweig, M. R., Wasserman, E., Wagner, A. R., et al. (1966). Memory transfer [Letter]. *Science*, 153(3736), 658–659. https://doi.org/10.1126/science.153.3736.658 (verified; Crossref and OpenAlex list 23 co-signatories; PubMed truncates to five)
- [@chen2024symbolic] Chen, W., Choi, J., Li, X., Nathans, J. F., Martin, B., Yang, W., et al., & Shendure, J. (2024). Symbolic recording of signalling and cis-regulatory element activity to DNA. *Nature*, 632(8027), 1073–1081. https://doi.org/10.1038/s41586-024-07706-4 (verified; 16 authors)
- [@crick1984memory] Crick, F. (1984). Memory and molecular turnover. *Nature*, 312(5990), 101. https://doi.org/10.1038/312101a0 (verified)
- [@lisman1985mechanism] Lisman, J. E. (1985). A mechanism for memory storage insensitive to molecular turnover: A bistable autophosphorylating kinase. *PNAS*, 82(9), 3055–3057. https://doi.org/10.1073/pnas.82.9.3055 (verified)
- [@tsokas2024kibra] Tsokas, P., Hsieh, C., Flores-Obando, R. E., Bernabo, M., Tcherepanov, A., Hernández, A. I., et al., & Sacktor, T. C. (2024). KIBRA anchoring the action of PKMζ maintains the persistence of memory. *Science Advances*, 10(26), eadl0030. https://doi.org/10.1126/sciadv.adl0030 (verified; 14 authors)
- [@dayan2009neurocomputational] Dayan, P. (2009). A neurocomputational jeremiad [Book review of Gallistel & King, *Memory and the computational brain*]. *Nature Neuroscience*, 12(10), 1207. https://doi.org/10.1038/nn1009-1207 (verified; book review; only the opening paragraph was read on the publisher page, the rest is paywalled; the colocation passage is known from search-engine excerpts of the publisher PDF)
- [@colaco2023memory] Colaço, D., & Najenson, J. (2023). Where memory resides: Is there a rivalry between molecular and synaptic models of memory? *Philosophy of Science*, 91(5), 1382–1392 (issue dated 2024). https://doi.org/10.1017/psa.2023.126 (verified; published online 2023)
- [@josselyn2020memory] Josselyn, S. A., & Tonegawa, S. (2020). Memory engrams: Recalling the past and imagining the future. *Science*, 367(6473), eaaw4325. https://doi.org/10.1126/science.aaw4325 (verified)
- [@josselyn2015finding] Josselyn, S. A., Köhler, S., & Frankland, P. W. (2015). Finding the engram. *Nature Reviews Neuroscience*, 16(9), 521–534. https://doi.org/10.1038/nrn4000 (verified)
- [@tonegawa2015memory] Tonegawa, S., Liu, X., Ramirez, S., & Redondo, R. (2015). Memory engram cells have come of age. *Neuron*, 87(5), 918–931. https://doi.org/10.1016/j.neuron.2015.08.002 (verified)
- [@poo2016memory] Poo, M.-M., Pignatelli, M., Ryan, T. J., Tonegawa, S., Bonhoeffer, T., Martin, K. C., et al. (2016). What is memory? The present state of the engram. *BMC Biology*, 14, 40. https://doi.org/10.1186/s12915-016-0261-6 (verified; 19 authors)
- [@ryan2015engram] Ryan, T. J., Roy, D. S., Pignatelli, M., Arons, A., & Tonegawa, S. (2015). Engram cells retain memory under retrograde amnesia. *Science*, 348(6238), 1007–1013. https://doi.org/10.1126/science.aaa5542 (verified)
- [@ryan2021engram] Ryan, T. J., Ortega-de San Luis, C., Pezzoli, M., & Sen, S. (2021). Engram cell connectivity: An evolving substrate for information storage. *Current Opinion in Neurobiology*, 67, 215–225. https://doi.org/10.1016/j.conb.2021.01.006 (verified)
- [@ortegadesanluis2023engram] Ortega-de San Luis, C., Pezzoli, M., Urrieta, E., & Ryan, T. J. (2023). Engram cell connectivity as a mechanism for information encoding and memory function. *Current Biology*, 33(24), 5368–5380.e5. https://doi.org/10.1016/j.cub.2023.10.074 (verified)
- [@liu2012optogenetic] Liu, X., Ramirez, S., Pang, P. T., Puryear, C. B., Govindarajan, A., Deisseroth, K., & Tonegawa, S. (2012). Optogenetic stimulation of a hippocampal engram activates fear memory recall. *Nature*, 484(7394), 381–385. https://doi.org/10.1038/nature11028 (verified)
- [@ramirez2013creating] Ramirez, S., Liu, X., Lin, P.-A., Suh, J., Pignatelli, M., Redondo, R. L., Ryan, T. J., & Tonegawa, S. (2013). Creating a false memory in the hippocampus. *Science*, 341(6144), 387–391. https://doi.org/10.1126/science.1239073 (verified)
- [@roy2016memory] Roy, D. S., Arons, A., Mitchell, T. I., Pignatelli, M., Ryan, T. J., & Tonegawa, S. (2016). Memory retrieval by activating engram cells in mouse models of early Alzheimer's disease. *Nature*, 531(7595), 508–512. https://doi.org/10.1038/nature17172 (verified)
- [@nabavi2014engineering] Nabavi, S., Fox, R., Proulx, C. D., Lin, J. Y., Tsien, R. Y., & Malinow, R. (2014). Engineering a memory with LTD and LTP. *Nature*, 511(7509), 348–352. https://doi.org/10.1038/nature13294 (verified)
- [@hayashitakagi2015labelling] Hayashi-Takagi, A., Yagishita, S., Nakamura, M., Shirai, F., Wu, Y. I., Loshbaugh, A. L., Kuhlman, B., Hahn, K. M., & Kasai, H. (2015). Labelling and optical erasure of synaptic memory traces in the motor cortex. *Nature*, 525(7569), 333–338. https://doi.org/10.1038/nature15257 (verified)
- [@titley2017neurocentric] Titley, H. K., Brunel, N., & Hansel, C. (2017). Toward a neurocentric view of learning. *Neuron*, 95(1), 19–32. https://doi.org/10.1016/j.neuron.2017.05.021 (verified)
- [@lisman2018memory] Lisman, J., Cooper, K., Sehgal, M., & Silva, A. J. (2018). Memory formation depends on both synapse-specific modifications of synaptic strength and cell-specific increases in excitability. *Nature Neuroscience*, 21(3), 309–314. https://doi.org/10.1038/s41593-018-0076-6 (verified)
- [@mongillo2017intrinsic] Mongillo, G., Rumpel, S., & Loewenstein, Y. (2017). Intrinsic volatility of synaptic connections — a challenge to the synaptic trace theory of memory. *Current Opinion in Neurobiology*, 46, 7–13. https://doi.org/10.1016/j.conb.2017.06.006 (verified)
- [@susman2019stable] Susman, L., Brenner, N., & Barak, O. (2019). Stable memory with unstable synapses. *Nature Communications*, 10, 4441. https://doi.org/10.1038/s41467-019-12306-2 (verified)
- [@martin2000synaptic] Martin, S. J., Grimwood, P. D., & Morris, R. G. M. (2000). Synaptic plasticity and memory: An evaluation of the hypothesis. *Annual Review of Neuroscience*, 23, 649–711. https://doi.org/10.1146/annurev.neuro.23.1.649 (verified)
- [@langille2018synaptic] Langille, J. J., & Brown, R. E. (2018). The synaptic theory of memory: A historical survey and reconciliation of recent opposition. *Frontiers in Systems Neuroscience*, 12, 52. https://doi.org/10.3389/fnsys.2018.00052 (verified)
- [@teyler1986hippocampal] Teyler, T. J., & DiScenna, P. (1986). The hippocampal memory indexing theory. *Behavioral Neuroscience*, 100(2), 147–154. https://doi.org/10.1037/0735-7044.100.2.147 (verified)
- [@teyler2007hippocampal] Teyler, T. J., & Rudy, J. W. (2007). The hippocampal indexing theory and episodic memory: Updating the index. *Hippocampus*, 17(12), 1158–1169. https://doi.org/10.1002/hipo.20350 (verified)
- [@gershman2025keyvalue] Gershman, S. J., Fiete, I., & Irie, K. (2025). Key-value memory in the brain. *Neuron*, 113(11), 1694–1707. https://doi.org/10.1016/j.neuron.2025.02.029 (verified; published online 26 March 2025; preprint arXiv:2501.02950)
- [@hopfield1982neural] Hopfield, J. J. (1982). Neural networks and physical systems with emergent collective computational abilities. *PNAS*, 79(8), 2554–2558. https://doi.org/10.1073/pnas.79.8.2554 (verified)
- [@chaudhuri2016computational] Chaudhuri, R., & Fiete, I. (2016). Computational principles of memory. *Nature Neuroscience*, 19(3), 394–403. https://doi.org/10.1038/nn.4237 (verified)
- [@fiete2008grid] Fiete, I. R., Burak, Y., & Brookings, T. (2008). What grid cells convey about rat location. *Journal of Neuroscience*, 28(27), 6858–6871. https://doi.org/10.1523/JNEUROSCI.5684-07.2008 (verified)
- [@frankland2015architecture] Frankland, S. M., & Greene, J. D. (2015). An architecture for encoding sentence meaning in left mid-superior temporal cortex. *PNAS*, 112(37), 11732–11737. https://doi.org/10.1073/pnas.1421236112 (verified)
- [@frankland2020concepts] Frankland, S. M., & Greene, J. D. (2020). Concepts and compositionality: In search of the brain's language of thought. *Annual Review of Psychology*, 71, 273–303. https://doi.org/10.1146/annurev-psych-122216-011829 (verified)
- [@frankland2020two] Frankland, S. M., & Greene, J. D. (2020). Two ways to build a thought: Distinct forms of compositional semantic representation across brain regions. *Cerebral Cortex*, 30(6), 3838–3855. https://doi.org/10.1093/cercor/bhaa001 (verified)
- [@lalisse2021distributed] Lalisse, M., & Smolensky, P. (2021). Distributed neural encoding of binding to thematic roles. arXiv:2110.12342. https://doi.org/10.48550/arXiv.2110.12342 (verified; preprint, not peer reviewed; arXiv notes it was first presented as a MACSIM 8 poster, 2019)
- [@quiroga2005invariant] Quian Quiroga, R., Reddy, L., Kreiman, G., Koch, C., & Fried, I. (2005). Invariant visual representation by single neurons in the human brain. *Nature*, 435(7045), 1102–1107. https://doi.org/10.1038/nature03687 (verified; Crossref and PubMed index the first author as "Quiroga, R. Q.")
- [@quianquiroga2009explicit] Quian Quiroga, R., Kraskov, A., Koch, C., & Fried, I. (2009). Explicit encoding of multimodal percepts by single neurons in the human brain. *Current Biology*, 19(15), 1308–1313. https://doi.org/10.1016/j.cub.2009.06.060 (verified)
- [@quianquiroga2012concept] Quian Quiroga, R. (2012). Concept cells: The building blocks of declarative memory functions. *Nature Reviews Neuroscience*, 13(8), 587–597. https://doi.org/10.1038/nrn3251 (verified)
- [@quianquiroga2026years] Quian Quiroga, R. (2026). 20 years of concept cells: From invariant responses to a unique coding of human memory. *Neuron*, 114(10), 1716–1735. https://doi.org/10.1016/j.neuron.2026.01.026 (verified; PMID 41812660; published online 10 March 2026; issue number and DOI added by verifier)
- [@ison2015rapid] Ison, M. J., Quian Quiroga, R., & Fried, I. (2015). Rapid encoding of new memories by individual neurons in the human brain. *Neuron*, 87(1), 220–230. https://doi.org/10.1016/j.neuron.2015.06.016 (verified)
- [@bausch2021concept] Bausch, M., Niediek, J., Reber, T. P., Mackay, S., Boström, J., Elger, C. E., & Mormann, F. (2021). Concept neurons in the human medial temporal lobe flexibly represent abstract relations between concepts. *Nature Communications*, 12, 6164. https://doi.org/10.1038/s41467-021-26327-3 (verified)
- [@bausch2026distinct] Bausch, M., Niediek, J., Reber, T. P., Mackay, S., Boström, J., Elger, C. E., & Mormann, F. (2026). Distinct neuronal populations in the human brain combine content and context. *Nature*, 650(8102), 690–700. https://doi.org/10.1038/s41586-025-09910-2 (verified; published online 7 January 2026)
- [@kolibius2023hippocampal] Kolibius, L. D., Roux, F., Parish, G., Ter Wal, M., Van Der Plas, M., Chelvarajah, R., et al., & Hanslmayr, S. (2023). Hippocampal neurons code individual episodic memories in humans. *Nature Human Behaviour*, 7(11), 1968–1979. https://doi.org/10.1038/s41562-023-01706-6 (verified; 18 authors; PMID 37798368; issue number added by verifier)
- [@kutter2018single] Kutter, E. F., Bostroem, J., Elger, C. E., Mormann, F., & Nieder, A. (2018). Single neurons in the human brain encode numbers. *Neuron*, 100(3), 753–761. https://doi.org/10.1016/j.neuron.2018.08.036 (verified)
- [@kutter2022neuronal] Kutter, E. F., Boström, J., Elger, C. E., Nieder, A., & Mormann, F. (2022). Neuronal codes for arithmetic rule processing in the human brain. *Current Biology*, 32(6), 1275–1284. https://doi.org/10.1016/j.cub.2022.01.054 (verified)
- [@diester2007semantic] Diester, I., & Nieder, A. (2007). Semantic associations between signs and numerical categories in the prefrontal cortex. *PLoS Biology*, 5(11), e294. https://doi.org/10.1371/journal.pbio.0050294 (verified)
- [@wallis2001single] Wallis, J. D., Anderson, K. C., & Miller, E. K. (2001). Single neurons in prefrontal cortex encode abstract rules. *Nature*, 411(6840), 953–956. https://doi.org/10.1038/35082081 (verified)
- [@muhammad2006comparison] Muhammad, R., Wallis, J. D., & Miller, E. K. (2006). A comparison of abstract rules in the prefrontal cortex, premotor cortex, inferior temporal cortex, and striatum. *Journal of Cognitive Neuroscience*, 18(6), 974–989. https://doi.org/10.1162/jocn.2006.18.6.974 (verified; claim checked against abstract)
- [@ninokura2004integration] Ninokura, Y., Mushiake, H., & Tanji, J. (2004). Integration of temporal order and object information in the monkey lateral prefrontal cortex. *Journal of Neurophysiology*, 91(1), 555–560. https://doi.org/10.1152/jn.00694.2003 (verified; published online 10 September 2003)
- [@xie2022geometry] Xie, Y., Hu, P., Li, J., Chen, J., Song, W., Wang, X.-J., Yang, T., Dehaene, S., Tang, S., Min, B., & Wang, L. (2022). Geometry of sequence working memory in macaque prefrontal cortex. *Science*, 375(6581), 632–639. https://doi.org/10.1126/science.abm0204 (verified; 11 authors, matching Crossref and PubMed; the seed's author list "Xie, Hu, Liu, Wang & Wang" was wrong and was corrected from PubMed during research)
- [@bernardi2020geometry] Bernardi, S., Benna, M. K., Rigotti, M., Munuera, J., Fusi, S., & Salzman, C. D. (2020). The geometry of abstraction in the hippocampus and prefrontal cortex. *Cell*, 183(4), 954–967. https://doi.org/10.1016/j.cell.2020.09.031 (verified; PMID 33058757; published online 14 October 2020; claim checked against abstract)
- [@courellis2024abstract] Courellis, H. S., Minxha, J., Cardenas, A. R., Kimmel, D. L., Reed, C. M., Valiante, T. A., Salzman, C. D., Mamelak, A. N., Fusi, S., & Rutishauser, U. (2024). Abstract representations emerge in human hippocampal neurons during inference. *Nature*, 632(8026), 841–849. https://doi.org/10.1038/s41586-024-07799-x (verified; PMID 39143207; published online 14 August 2024; issue number added by verifier; claim checked against abstract, which names the four recorded regions)
- [@liu2019human] Liu, Y., Dolan, R. J., Kurth-Nelson, Z., & Behrens, T. E. J. (2019). Human replay spontaneously reorganizes experience. *Cell*, 178(3), 640–652. https://doi.org/10.1016/j.cell.2019.06.012 (verified; PMID 31280961; published online 4 July 2019; claim checked against abstract)
- [@kurthnelson2023replay] Kurth-Nelson, Z., Behrens, T., Wayne, G., Miller, K., Luettgau, L., Dolan, R., Liu, Y., & Schwartenbeck, P. (2023). Replay and compositional computation. *Neuron*, 111(4), 454–469. https://doi.org/10.1016/j.neuron.2022.12.028 (verified; PMID 36640765; published online 13 January 2023; claim checked against abstract)
- [@kazanina2023neural] Kazanina, N., & Poeppel, D. (2023). The neural ingredients for a language of thought are available. *Trends in Cognitive Sciences*, 27(11), 996–1007. https://doi.org/10.1016/j.tics.2023.07.012 (verified; PMID 37625973; published online 23 August 2023; claims checked against the published abstract and the PsyArXiv preprint, https://doi.org/10.31234/osf.io/7rqkb)
- [@vanbree2024neural] van Bree, S. (2024). Why the neural ingredients for a language of thought are not like spatial cells (commentary on Kazanina & Poeppel, 2023). *European Journal of Neuroscience*, 59(10), 2552–2555. https://doi.org/10.1111/ejn.16329 (verified; PMID 38556788; published online 31 March 2024; full text read via OpenAlex: four arguments against spatial cells as LoT ingredients)
- [@bowers2009biological] Bowers, J. S. (2009). On the biological plausibility of grandmother cells: Implications for neural network theories in psychology and neuroscience. *Psychological Review*, 116(1), 220–251. https://doi.org/10.1037/a0014462 (verified; PMID 19159155; claim checked against abstract)
- [@kriete2013indirection] Kriete, T., Noelle, D. C., Cohen, J. D., & O'Reilly, R. C. (2013). Indirection and symbol-like processing in the prefrontal cortex and basal ganglia. *PNAS*, 110(41), 16390–16395. https://doi.org/10.1073/pnas.1303547110 (verified; PMID 24062434; claim checked against abstract)
- [@rougier2005prefrontal] Rougier, N. P., Noelle, D. C., Braver, T. S., Cohen, J. D., & O'Reilly, R. C. (2005). Prefrontal cortex and flexible cognitive control: Rules without symbols. *PNAS*, 102(20), 7338–7343. https://doi.org/10.1073/pnas.0502455102 (verified; PMID 15883365; claim checked against abstract)
- [@oreilly2006making] O'Reilly, R. C., & Frank, M. J. (2006). Making working memory work: A computational model of learning in the prefrontal cortex and basal ganglia. *Neural Computation*, 18(2), 283–328. https://doi.org/10.1162/089976606775093909 (verified; PMID 16378516)
- [@webb2021emergent] Webb, T. W., Sinha, I., & Cohen, J. D. (2021). Emergent symbols through binding in external memory. *International Conference on Learning Representations (ICLR 2021)*. arXiv:2012.14601. https://doi.org/10.48550/arXiv.2012.14601 (verified; arXiv record via DataCite; OpenAlex lists the ICLR 2021 OpenReview forum LSFCEb3GYU7; claim checked against abstract)
- [@webb2024relational] Webb, T. W., Frankland, S. M., Altabaa, A., Segert, S., Krishnamurthy, K., Campbell, D., et al., & Cohen, J. D. (2024). The relational bottleneck as an inductive bias for efficient abstraction. *Trends in Cognitive Sciences*, 28(9), 829–843. https://doi.org/10.1016/j.tics.2024.04.001 (verified; 11 authors; PMID 38729852; published online 9 May 2024)
- [@graves2016hybrid] Graves, A., Wayne, G., Reynolds, M., Harley, T., Danihelka, I., Grabska-Barwińska, A., et al., & Hassabis, D. (2016). Hybrid computing using a neural network with dynamic external memory. *Nature*, 538(7626), 471–476. https://doi.org/10.1038/nature20101 (verified; 20 authors; PMID 27732574; published online 12 October 2016)
- [@hummel1997distributed] Hummel, J. E., & Holyoak, K. J. (1997). Distributed representations of structure: A theory of analogical access and mapping. *Psychological Review*, 104(3), 427–466. https://doi.org/10.1037/0033-295X.104.3.427 (verified; claim checked against abstract)
- [@hummel2003symbolic] Hummel, J. E., & Holyoak, K. J. (2003). A symbolic-connectionist theory of relational inference and generalization. *Psychological Review*, 110(2), 220–264. https://doi.org/10.1037/0033-295X.110.2.220 (verified; PMID 12747523; claim checked against abstract)
- [@doumas2008theory] Doumas, L. A. A., Hummel, J. E., & Sandhofer, C. M. (2008). A theory of the discovery and predication of relational concepts. *Psychological Review*, 115(1), 1–43. https://doi.org/10.1037/0033-295X.115.1.1 (verified; PMID 18211183; correction published in *Psychological Review*, 120(3), 543, 2013, https://doi.org/10.1037/a0032966)
- [@doumas2022theory] Doumas, L. A. A., Puebla, G., Martin, A. E., & Hummel, J. E. (2022). A theory of relation learning and cross-domain generalization. *Psychological Review*, 129(5), 999–1041. https://doi.org/10.1037/rev0000346 (verified; PMID 35113620; published online 3 February 2022; claim checked against abstract)
- [@martin2017mechanism] Martin, A. E., & Doumas, L. A. A. (2017). A mechanism for the cortical computation of hierarchical linguistic structure. *PLoS Biology*, 15(3), e2000663. https://doi.org/10.1371/journal.pbio.2000663 (verified; PMID 28253256; claim checked against abstract)
- [@martin2020tensors] Martin, A. E., & Doumas, L. A. A. (2020). Tensors and compositionality in neural systems. *Philosophical Transactions of the Royal Society B*, 375(1791), 20190306. https://doi.org/10.1098/rstb.2019.0306 (verified; PMID 31840579; published online 16 December 2019; claim checked against abstract)
- [@martin2020compositional] Martin, A. E. (2020). A compositional neural architecture for language. *Journal of Cognitive Neuroscience*, 32(8), 1407–1427. https://doi.org/10.1162/jocn_a_01552 (verified; PMID 32108553; published online 28 February 2020)
- [@knowlton2012neurocomputational] Knowlton, B. J., Morrison, R. G., Hummel, J. E., & Holyoak, K. J. (2012). A neurocomputational system for relational reasoning. *Trends in Cognitive Sciences*, 16(7), 373–381. https://doi.org/10.1016/j.tics.2012.06.002 (verified; PMID 22717468; claim checked against abstract)
- [@hummel2011getting] Hummel, J. E. (2011). Getting symbols out of a neural architecture. *Connection Science*, 23(2), 109–118. https://doi.org/10.1080/09540091.2011.569880 (verified; claim checked against abstract)
- [@shastri1993simple] Shastri, L., & Ajjanagadde, V. (1993). From simple associations to systematic reasoning: A connectionist representation of rules, variables and dynamic bindings using temporal synchrony. *Behavioral and Brain Sciences*, 16(3), 417–451. https://doi.org/10.1017/S0140525X00030910 (verified; claim checked against abstract)
- [@vondermalsburg1999binding] von der Malsburg, C. (1999). The what and why of binding: The modeler's perspective. *Neuron*, 24(1), 95–104. https://doi.org/10.1016/S0896-6273(00)80825-9 (verified; PMID 10677030; Crossref omits the subtitle, which PubMed and the article PDF give; claim checked against the article text)
- [@shadlen1999synchrony] Shadlen, M. N., & Movshon, J. A. (1999). Synchrony unbound: A critical evaluation of the temporal binding hypothesis. *Neuron*, 24(1), 67–77. https://doi.org/10.1016/S0896-6273(00)80822-3 (verified; PMID 10677027; Crossref omits the subtitle, which PubMed and the article PDF give; claim checked against the article's introduction and conclusion)
- [@lisman2013theta] Lisman, J. E., & Jensen, O. (2013). The theta-gamma neural code. *Neuron*, 77(6), 1002–1016. https://doi.org/10.1016/j.neuron.2013.03.007 (verified; PMID 23522038; claim checked against abstract and full text)
- [@smolensky1990tensor] Smolensky, P. (1990). Tensor product variable binding and the representation of symbolic structures in connectionist systems. *Artificial Intelligence*, 46(1–2), 159–216. https://doi.org/10.1016/0004-3702(90)90007-M (verified)
- [@smolensky2022neurocompositional] Smolensky, P., McCoy, R. T., Fernandez, R., Goldrick, M., & Gao, J. (2022). Neurocompositional computing: From the Central Paradox of Cognition to a new generation of AI systems. *AI Magazine*, 43(3), 308–322. https://doi.org/10.1002/aaai.12065 (verified; published online 7 September 2022; claim checked against abstract)
- [@plate1995holographic] Plate, T. A. (1995). Holographic reduced representations. *IEEE Transactions on Neural Networks*, 6(3), 623–641. https://doi.org/10.1109/72.377968 (verified; claim checked against abstract)
- [@kanerva2009hyperdimensional] Kanerva, P. (2009). Hyperdimensional computing: An introduction to computing in distributed representation with high-dimensional random vectors. *Cognitive Computation*, 1(2), 139–159. https://doi.org/10.1007/s12559-009-9009-8 (verified; published online 28 January 2009)
- [@gayler2006vector] Gayler, R. W. (2006). Vector symbolic architectures are a viable alternative for Jackendoff's challenges [Commentary]. *Behavioral and Brain Sciences*, 29(1), 78–79. https://doi.org/10.1017/S0140525X06309028 (verified; commentary on van der Velde & de Kamps, 2006; claim checked against abstract)
- [@kleyko2022vector] Kleyko, D., Davies, M., Frady, E. P., Kanerva, P., Kent, S. J., Olshausen, B. A., et al. (2022). Vector symbolic architectures as a computing framework for emerging hardware. *Proceedings of the IEEE*, 110(10), 1538–1571. https://doi.org/10.1109/JPROC.2022.3209104 (verified; 11 authors; claim checked against abstract)
- [@stewart2011neural] Stewart, T. C., Bekolay, T., & Eliasmith, C. (2011). Neural representations of compositional structures: Representing and manipulating vector spaces with spiking neurons. *Connection Science*, 23(2), 145–153. https://doi.org/10.1080/09540091.2011.571761 (verified; claim checked against the article text)
- [@eliasmith2012large] Eliasmith, C., Stewart, T. C., Choo, X., Bekolay, T., DeWolf, T., Tang, Y., & Rasmussen, D. (2012). A large-scale model of the functioning brain. *Science*, 338(6111), 1202–1205. https://doi.org/10.1126/science.1225266 (verified; PMID 23197532; claim checked against abstract)
- [@eliasmith2013build] Eliasmith, C. (2013). *How to build a brain: A neural architecture for biological cognition*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199794546.001.0001 (verified; Crossref monograph record; LCCN 2012046211)
- [@crawford2016biologically] Crawford, E., Gingerich, M., & Eliasmith, C. (2016). Biologically plausible, human-scale knowledge representation. *Cognitive Science*, 40(4), 782–821. https://doi.org/10.1111/cogs.12261 (verified; PMID 26173464; published online 14 July 2015; claim checked against abstract)
- [@papadimitriou2020brain] Papadimitriou, C. H., Vempala, S. S., Mitropolsky, D., Collins, M., & Maass, W. (2020). Brain computation by assemblies of neurons. *PNAS*, 117(25), 14464–14472. https://doi.org/10.1073/pnas.2001893117 (verified; PMID 32518114; published online 9 June 2020; claim checked against abstract)
- [@mitropolsky2021biologically] Mitropolsky, D., Collins, M. J., & Papadimitriou, C. H. (2021). A biologically plausible parser. *Transactions of the Association for Computational Linguistics*, 9, 1374–1388. https://aclanthology.org/2021.tacl-1.81/ (corrected; all fields match the ACL Anthology record, but the DOI it lists, 10.1162/tacl_a_00432, is not registered and does not resolve, so the link now points to the Anthology record; claim checked against abstract)
- [@vandervelde2006neural] van der Velde, F., & de Kamps, M. (2006). Neural blackboard architectures of combinatorial structures in cognition. *Behavioral and Brain Sciences*, 29(1), 37–70. https://doi.org/10.1017/S0140525X06009022 (verified; claim checked against abstract)
- [@hayworth2012dynamically] Hayworth, K. J. (2012). Dynamically partitionable autoassociative networks as a solution to the neural binding problem. *Frontiers in Computational Neuroscience*, 6, 73. https://doi.org/10.3389/fncom.2012.00073 (verified; PMID 23060784; claim checked against abstract)
- [@jackendoff2002foundations] Jackendoff, R. (2002). *Foundations of language: Brain, meaning, grammar, evolution*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780198270126.001.0001 (verified; LCCN 2001052066; the DOI is the Oxford Scholarship Online edition)
- [@jackendoff2003precis] Jackendoff, R. (2003). Précis of *Foundations of language: Brain, meaning, grammar, evolution*. *Behavioral and Brain Sciences*, 26(6), 651–665. https://doi.org/10.1017/S0140525X03000153 (verified)
- [@marcus2014atoms] Marcus, G., Marblestone, A., & Dean, T. (2014). The atoms of neural computation. *Science*, 346(6209), 551–552. https://doi.org/10.1126/science.1261661 (verified; PMID 25359953; companion FAQ: bioRxiv https://doi.org/10.1101/010983 and arXiv:1410.8826, non-peer-reviewed; FAQ claims checked against its text)
- [@marcus2001algebraic] Marcus, G. F. (2001). *The algebraic mind: Integrating connectionism and cognitive science*. MIT Press. https://doi.org/10.7551/mitpress/1187.001.0001 (verified; claim checked against chapter 3, "Relations between Variables")
- [@fodor1988connectionism] Fodor, J. A., & Pylyshyn, Z. W. (1988). Connectionism and cognitive architecture: A critical analysis. *Cognition*, 28(1–2), 3–71. https://doi.org/10.1016/0010-0277(88)90031-5 (verified; PMID 2450716)
- [@marr1982vision] Marr, D. (1982). *Vision: A computational investigation into the human representation and processing of visual information*. W. H. Freeman (reissued MIT Press, 2010, https://doi.org/10.7551/mitpress/9780262514620.001.0001). (verified; Library of Congress record: San Francisco, W. H. Freeman, 1982, LCCN 81015076)
- [@poeppel2005defining] Poeppel, D., & Embick, D. (2005). Defining the relation between linguistics and neuroscience. In A. Cutler (Ed.), *Twenty-first century psycholinguistics: Four cornerstones* (pp. 103–118). Lawrence Erlbaum. (verified; volume: Mahwah, NJ, Lawrence Erlbaum Associates, 2005, Library of Congress LCCN 2005040007; chapter confirmed by the editors' introduction to the volume and by the authors' lab publication list and manuscript; first page 103 corroborated by Crossref-deposited references, end page 118 not independently confirmed; claim checked against the chapter text)
- [@embick2015computationalist] Embick, D., & Poeppel, D. (2015). Towards a computational(ist) neurobiology of language: Correlational, integrated and explanatory neurolinguistics. *Language, Cognition and Neuroscience*, 30(4), 357–366. https://doi.org/10.1080/23273798.2014.980750 (verified; published online 20 November 2014; claim checked against abstract)
- [@poeppel2012maps] Poeppel, D. (2012). The maps problem and the mapping problem: Two challenges for a cognitive neuroscience of speech and language. *Cognitive Neuropsychology*, 29(1–2), 34–55. https://doi.org/10.1080/02643294.2012.710600 (verified; PMID 23017085; claim checked against abstract)
- [@krakauer2017neuroscience] Krakauer, J. W., Ghazanfar, A. A., Gomez-Marin, A., MacIver, M. A., & Poeppel, D. (2017). Neuroscience needs behavior: Correcting a reductionist bias. *Neuron*, 93(3), 480–490. https://doi.org/10.1016/j.neuron.2016.12.041 (verified; PMID 28182904; claim checked against abstract)
- [@jonas2017neuroscientist] Jonas, E., & Kording, K. P. (2017). Could a neuroscientist understand a microprocessor? *PLoS Computational Biology*, 13(1), e1005268. https://doi.org/10.1371/journal.pcbi.1005268 (verified; PMID 28081141; claim checked against abstract)
- [@piccinini2013neural] Piccinini, G., & Bahar, S. (2013). Neural computation and the computational theory of cognition. *Cognitive Science*, 37(3), 453–488. https://doi.org/10.1111/cogs.12012 (verified; PMID 23126542; issue dated April 2013, published online 5 November 2012; claim checked against abstract)
- [@volk2013pkm] Volk, L. J., Bachman, J. L., Johnson, R., Yu, Y., & Huganir, R. L. (2013). PKM-ζ is not required for hippocampal synaptic plasticity, learning and memory. *Nature*, 493(7432), 420–423. https://doi.org/10.1038/nature11802 (verified; pass p90, R02; PMID 23283174; claim checked against abstract)
- [@lee2013prkcz] Lee, A. M., Kanter, B. R., Wang, D., Lim, J. P., Zou, M. E., Qiu, C., McMahon, T., Dadgar, J., Fischbach-Weiss, S. C., & Messing, R. O. (2013). Prkcz null mice show normal learning and memory. *Nature*, 493(7432), 416–419. https://doi.org/10.1038/nature11803 (verified; pass p90, R02; PMID 23283171; claim checked against PMC text)
- [@tsokas2016compensation] Tsokas, P., Hsieh, C., Yao, Y., Lesburguères, E., Wallace, E. J. C., Tcherepanov, A., et al., & Sacktor, T. C. (2016). Compensation for PKMζ in long-term potentiation and spatial long-term memory in mutant mice. *eLife*, 5, e14846. https://doi.org/10.7554/eLife.14846 (verified; pass p90, R02; 18 authors; PMID 27187150)
- [@wuzhang2012cellular] Wu-Zhang, A. X., Schramm, C. L., Nabavi, S., Malinow, R., & Newton, A. C. (2012). Cellular pharmacology of protein kinase Mζ (PKMζ) contrasts with its in vitro profile: Implications for PKMζ as a mediator of memory. *Journal of Biological Chemistry*, 287(16), 12879–12885. https://doi.org/10.1074/jbc.M112.357244 (verified; pass p90, R02; PMID 22378786; the Crossref deposit omits the subtitle)
- [@sadeh2015zeta] Sadeh, N., Verbitsky, S., Dudai, Y., & Segal, M. (2015). Zeta inhibitory peptide, a candidate inhibitor of protein kinase Mζ, is excitotoxic to cultured hippocampal neurons. *Journal of Neuroscience*, 35(36), 12404–12411. https://doi.org/10.1523/JNEUROSCI.0976-15.2015 (verified; pass p90, R02; PMID 26354909)
- [@leblancq2016zip] LeBlancq, M. J., McKinney, T. L., & Dickson, C. T. (2016). ZIP it: Neural silencing is an additional effect of the PKM-zeta inhibitor zeta-inhibitory peptide. *Journal of Neuroscience*, 36(23), 6193–6198. https://doi.org/10.1523/JNEUROSCI.4563-14.2016 (verified; pass p90, R02; PMID 27277798)
- [@sacktor2017genetics] Sacktor, T. C., & Hell, J. W. (2017). The genetics of PKMζ and memory maintenance. *Science Signaling*, 10(505), eaao2327. https://doi.org/10.1126/scisignal.aao2327 (verified; pass p90, R02; review; PMID 29138296)
- [@abdou2018synapsespecific] Abdou, K., Shehata, M., Choko, K., Nishizono, H., Matsuo, M., Muramatsu, S., & Inokuchi, K. (2018). Synapse-specific representation of the identity of overlapping memory engrams. *Science*, 360(6394), 1227–1231. https://doi.org/10.1126/science.aat3810 (verified; pass p90, R27; PMID 29903972; claim checked against abstract only)
- [@gisquetverrier2016commentary] Gisquet-Verrier, P., & Riccio, D. C. (2016). Commentary: Rehebbilitating memory. *Frontiers in Behavioral Neuroscience*, 10, 78. https://doi.org/10.3389/fnbeh.2016.00078 (verified; pass p90, R27; PMC4840259; full text read)
- [@lisman2017criteria] Lisman, J. (2017). Criteria for identifying the molecular basis of the engram (CaMKII, PKMzeta). *Molecular Brain*, 10(1), 55. https://doi.org/10.1186/s13041-017-0337-4 (verified; pass p90, R27; PMC5707903; full text read)
- [@johansson2016mechanisms] Johansson, F., Hesslow, G., & Medina, J. F. (2016). Mechanisms for motor timing in the cerebellar cortex. *Current Opinion in Behavioral Sciences*, 8, 53–59. https://doi.org/10.1016/j.cobeha.2016.01.013 (verified; pass p90, R47; PMC4774525; full text read)
- [@raymond2018computational] Raymond, J. L., & Medina, J. F. (2018). Computational principles of supervised learning in the cerebellum. *Annual Review of Neuroscience*, 41, 233–253. https://doi.org/10.1146/annurev-neuro-080317-061948 (verified; pass p90, R47; PMC6056176; full text read)
- [@tenbrinke2015evolving] ten Brinke, M. M., Boele, H.-J., Spanke, J. K., Potters, J.-W., Kornysheva, K., Wulff, P., IJpelaar, A. C. H. G., Koekkoek, S. K. E., & De Zeeuw, C. I. (2015). Evolving models of Pavlovian conditioning: Cerebellar cortical dynamics in awake behaving mice. *Cell Reports*, 13(9), 1977–1988. https://doi.org/10.1016/j.celrep.2015.10.057 (verified; pass p90, R47; PMC4674627; full text read)
- [@boele2018impact] Boele, H.-J., Peter, S., ten Brinke, M. M., Verdonschot, L., IJpelaar, A. C. H., Rizopoulos, D., Gao, Z., Koekkoek, S. K. E., & De Zeeuw, C. I. (2018). Impact of parallel fiber to Purkinje cell long-term depression is unmasked in absence of inhibitory input. *Science Advances*, 4(10), eaas9426. https://doi.org/10.1126/sciadv.aas9426 (verified; pass p90, R47; PMC6170036; full text read)
- [@mandwal2021biochemical] Mandwal, A., Orlandi, J. G., Simon, C., & Davidsen, J. (2021). A biochemical mechanism for time-encoding memory formation within individual synapses of Purkinje cells. *PLOS ONE*, 16(5), e0251172. https://doi.org/10.1371/journal.pone.0251172 (verified; pass p90, R47; PMC8104431; full text read)
- [@gornov2026classical] Gornov, A., Moulin, T. C., & Johansson, F. (2026). Classical conditioning of Purkinje cell responses in vitro produces in vivo-like simple spike suppressions during the conditional stimulus. *Biochemistry and Biophysics Reports*, 45, 102493. https://doi.org/10.1016/j.bbrep.2026.102493 (verified; pass p90, R47; PMC12906062; full text read)
- [@medina2000timing] Medina, J. F., Garcia, K. S., Nores, W. L., Taylor, N. M., & Mauk, M. D. (2000). Timing mechanisms in the cerebellum: Testing predictions of a large-scale computer simulation. *Journal of Neuroscience*, 20(14), 5516–5525. https://doi.org/10.1523/JNEUROSCI.20-14-05516.2000 (verified; pass p90, R47; PMID 10884335; claim checked against abstract)
- [@jirenhed2011time] Jirenhed, D.-A., & Hesslow, G. (2011). Time course of classically conditioned Purkinje cell response is determined by initial part of conditioned stimulus. *Journal of Neuroscience*, 31(25), 9070–9074. https://doi.org/10.1523/JNEUROSCI.1653-11.2011 (verified; pass p90, R47; PMID 21697357; claim checked against abstract)
- [@walters2018nociceptive] Walters, E. T. (2018). Nociceptive biology of molluscs and arthropods: Evolutionary clues about functions and mechanisms potentially related to pain. *Frontiers in Physiology*, 9, 1049. https://doi.org/10.3389/fphys.2018.01049 (verified; pass p90, R48; PMC6085516; full text read)
- [@ortegadesanluis2022understanding] Ortega-de San Luis, C., & Ryan, T. J. (2022). Understanding the physical basis of memory: Molecular mechanisms of the engram. *Journal of Biological Chemistry*, 298(5), 101866. https://doi.org/10.1016/j.jbc.2022.101866 (verified; pass p90, R48; PMC9065729; full text read)
- [@mattei2018memory] Mattei, T. A. (2018). Memory transplantation and learning by proxy? A sober assessment of the popularly acclaimed "snails experiment". *World Neurosurgery*, 116, 387–389. https://doi.org/10.1016/j.wneu.2018.06.129 (verified; pass p90, R48; PMID 29936210; commentary; text not read, cited by title only)
- [@rescorla2015computational] Rescorla, M. (2015). The computational theory of mind. In E. N. Zalta & U. Nodelman (Eds.), *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/computational-mind/ (verified; added to this note in pass p90, R09, for its characterisation of Dayan 2009)
- [@yartsev2011grid] Yartsev, M. M., Witter, M. P., & Ulanovsky, N. (2011). Grid cells without theta oscillations in the entorhinal cortex of bats. *Nature*, 479(7371), 103–107. https://doi.org/10.1038/nature10583 (verified in note 14; cited here only in the addendum cross-reference, residual R03)
- [@barry2012models] Barry, C., Bush, D., O'Keefe, J., & Burgess, N. (2012). Models of grid cells and theta oscillations. *Nature*, 488(7409), E1. https://doi.org/10.1038/nature11276 (verified in note 14, pass p90, residual R03; abstract checked)
- [@yartsev2012reply] Yartsev, M. M., Witter, M. P., & Ulanovsky, N. (2012). Yartsev et al. reply. *Nature*, 488(7409), E2. https://doi.org/10.1038/nature11277 (verified in note 14, pass p90, residual R03; abstract checked)
