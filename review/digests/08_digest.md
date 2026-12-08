---
title: "Digest of Chapter 08"
status: reviewed
date: 2026-12-07
sources: ["08"]
method: LLM-assisted digest of a reviewed chapter, see workflows/chapters.js
---

# Digest of Chapter 08: Implementation: symbols, binding and memory in the brain

## Thesis

Implementational findings bear on symbolic theory only through linking hypotheses at matched
grain, and by Embick and Poeppel's taxonomy most of the evidence is correlational [Marr:C/A/I]. Gallistel's case for an addressable read/write
memory has three parts with declining support: learned quantities are stored as readable
symbols (well supported behaviourally) [Marr:C]; associative synaptic weights cannot be those
symbols (argument and dissociation, not proof) [Marr:I]; the symbols are intracellular
molecules (least supported) [Marr:I]. The best positive evidence, a cell-intrinsic interval in
cerebellar Purkinje cells, is replicated only within one network, independent laboratories
treat the contribution of granule-cell network timing as unresolved, and its storing state is
unidentified; the engram programme's pivotal experiment dissociates retrieval from synaptic
potentiation, a result the synaptic camp has engaged only in passing, but the programme has
mostly tested categorical content, so connectivity and molecular storage remain
undiscriminated [Marr:I]. The synaptic answer to protein turnover, PKMζ–KIBRA maintenance,
replies to a published knockout challenge through a compensation account [Marr:I]. Variable-like neural codes converge but are
correlational, and binding theories divide on role–filler independence with no family having a
specific neural signature [Marr:A/I]. The path integrator and content-independent indexes
(chickadee barcodes, object-file pointers) are the nearest neural registers and addresses, each
meeting only part of Gallistel's demand; the digit-structured reading of the grid code holds,
if at all, only for movement on open surfaces, its extension to 3D and the mechanism that
generates the code being contested [Marr:A/I]; no experiment yet joins read, write and rewrite of
quantitative or bound content to causal tests of independence and addressing [Marr:C/A/I].

## Key claims

1. A system computing with remembered quantities needs a write-once, read-many, addressable
   store, and the plastic synapse read as an associative bond is the wrong device
   [@gallistel2009memory] [Marr:C/I]; the final step is an engineering argument, not a
   deduction. *Contested* beyond its behavioural premises [@gallistel2014time] [Marr:C].
2. Behaviour can fix the algebraic structure any implementing state space must have (natural
   numbers for an ant's distance, 2-D coordinates under addition for path integration)
   [@piantadosi2024formalising] [Marr:C/I]. *Established* as a formal result under stated
   conditions; it constrains the vehicle without identifying it.
3. Single Purkinje cells in decerebrate ferrets learn a pause timed to the CS–US interval with
   interneurons blocked and unpatterned input; the pause depends on mGluR7, and one cell can
   learn two intervals [@johansson2014memory; @johansson2015activation; @jirenhed2017learned]
   [Marr:I]. *Replicated within one research network*; no independent replication or dedicated
   critique located (2026-12-07); independent laboratories treat the granule-cell contribution
   as unresolved [@raymond2018computational; @tenbrinke2015evolving; @boele2018impact], and the
   presence of mGluR7 on Purkinje cells is disputed [@mandwal2021biochemical] [Marr:I].
4. Uncorrelated onset and offset latencies were read as "two stochastically independent
   readings of the engram" [@gallistel2022quantitative] [Marr:A/I]; independent noise would
   also produce this, so it is consistent with, not diagnostic of, read-on-demand. *Single
   study*.
5. In *Aplysia*, memory persisted after the grown synapses retracted [@chen2014reinstatement],
   and RNA transferred sensitization [@bedecarrats2018rna] [Marr:I]. *Single study* each; RNA
   transfer is unreplicated (125 citing works screened) and nonassociative, and *contested* in
   interpretation: a nociceptive-sensitization reading [@walters2018nociceptive] and a
   timing-of-extraction caveat [@ortegadesanluis2022understanding], against the authors' side
   [@abraham2019plasticity] [Marr:I].
6. Optogenetic reactivation of tagged engram cells elicits context-specific recall and can
   create false memories [@liu2012optogenetic; @ramirez2013creating] [Marr:I]. *Established*.
7. Under protein-synthesis-inhibitor amnesia, engram cells lacked potentiation yet optogenetic
   activation still retrieved the memory, correlating with retained connectivity
   [@ryan2015engram] [Marr:I]. *Single study*; its reading is *contested*: strength governs
   accessibility, not storage [@queenan2017research], versus, on the review's reading of the
   synaptic-plasticity sources, storage in synaptically modified assemblies
   [@langille2018synaptic; @titley2017neurocentric] [Marr:I]. No direct synaptic-camp reply was
   located; the one direct commentary offers a state-dependent retrieval account
   [@gisquetverrier2016commentary] [Marr:I].
8. PKMζ–KIBRA interaction maintains late LTP and month-old memory despite PKMζ turnover, with
   compensating kinases in knockouts [@tsokas2024kibra] [Marr:I]. *Single study*, and the PKMζ
   hypothesis it supports is *contested*: knockouts showed normal memory and, in one study,
   normal LTP [@volk2013pkm; @lee2013prkcz], and ZIP's specificity was challenged
   [@wuzhang2012cellular; @sadeh2015zeta; @leblancq2016zip]; the reply is compensation by
   PKCι/λ [@tsokas2016compensation; @sacktor2017genetics], and the 2024 study avoided ZIP
   [Marr:I]. It bears on the synaptic store, not on what kind of quantity must be stored
   [Marr:C/I]; synaptic volatility remains a challenge [@mongillo2017intrinsic] [Marr:I].
9. Human lmSTC carries role-specific patterns for agent and patient, generalising to a withheld
   verb; the paper reports no test of whether one code generalises across roles
   [@frankland2015architecture; @frankland2020two]; monkey prefrontal subspaces store location
   per ordinal rank, generalising to novel sequences [@xie2022geometry]; largely separate
   content and context MTL populations combine by co-firing [@bausch2026distinct] [Marr:A/I].
   *Single studies*; thematic roles have internal replication only (a supplementary experiment,
   weaker for the agent region) and are *contested*: a preprint reanalysis argues the bindings
   are distributed and non-orthogonal, calling role selectivity "equivocal"
   [@lalisse2021distributed] (preprint) [Marr:A/I].
10. Abstract same/different rules [@wallis2001single; @muhammad2006comparison] and
    notation-independent arithmetic rules [@kutter2022neuronal] have neural codes [Marr:A/I].
    *Replicated within one laboratory* (rules) and *single study* (arithmetic).
11. Synchrony and indirection preserve role–filler independence; tensor products violate it on
    Martin and Doumas's simulations and behavioural data [@martin2020tensors;
    @hummel2011getting] [Marr:A]. *Contested*; no family has a specific neural signature.
12. Head-direction rings and toroidal grid modules are registers for path integration
    [@chaudhuri2019intrinsic; @gardner2022toroidal] [Marr:A/I]; disrupting grids impaired path
    integration, sparing other spatial cells [@gil2018impaired] [Marr:I/C]. *Single study
    convergent with lesion data* [@vancauter2013distinct] [Marr:I]. Bat grid cells without
    theta were presented as evidence against oscillatory-interference models
    [@yartsev2011grid], *contested* in a published exchange known from abstracts only
    [@barry2012models; @yartsev2012reply]; later work finds no continuous theta in flight
    [@yartsev2013representation; @ginosar2021locally; @forli2025replay], none of 166 bat
    cells rhythmic at 1-20 Hz by both of two methods (grid cells recorded while crawling), and
    phase coding on a non-rhythmic field potential [@eliav2018nonoscillatory], which counts
    against classical, theta-based models; the modellers reply that revised models need no
    theta [@bush2014hybrid; @orchard2015oscillatorinterference; @bush2020advantages], the
    original authors' group grants such models "may be compatible" [@eliav2018nonoscillatory],
    and the mechanism stays *contested* [Marr:I].
13. The grid code is an analog-valued, digit-structured, error-correcting code
    [@stensola2012entorhinal; @fiete2008grid; @sreenivasan2011grid] [Marr:A], which weakens the
    case for making discrete values necessary for symbolhood [Marr:C/A]. *The review's
    synthesis*; module-wise read-out untested; it rests on movement on surfaces. In 3D,
    *contested*: grid fields without a global lattice in flying bats and climbing rats
    [@ginosar2021locally; @grieves2021irregular] [Marr:I], against an earlier combinatorial-code
    model with a qualitative match [@klukas2020efficient] [Marr:A] and a preprint, not peer
    reviewed, reporting planar periodicity in three flying bats [@qi2026twodimensional]
    [Marr:I].
14. Chickadee cache barcodes [@chettih2024barcoding] and object-file pointers
    [@thyer2022storage; @kibbe2013object] supply, on the review's analysis, unique
    content-independent identifiers [Marr:A/I]. *Single study* (barcodes); *replicated*
    adult pointer signals, infant paradigm from one group. Object files are D1 evidence (the
    index persists when features are lost) and, on the review's linking inference, D2 evidence
    for the set of indexes (a small ratio-independent limit with all-or-none loss), the latter *contested* by
    continuous-resource accounts [@bays2008dynamic; @vandenberg2012variability;
    @schurgin2020psychophysical] with the slot reply [@adam2017clear;
    @ngiam2023distinguishing]; bound features may be graded; no D3 claim [Marr:A].

## Strongest evidence

- **Purkinje interval engram** (decerebrate ferrets, single cells): parallel-fibre CS,
  climbing-fibre US, GABAergic interneurons blocked; a pause timed to the interval, intrinsic to
  the cell, mGluR7-dependent [@johansson2014memory; @johansson2015activation] [Marr:I].
- **Engram under amnesia** (mice, contextual fear): protein-synthesis inhibitor removes
  potentiation; optogenetic activation still retrieves [@ryan2015engram] [Marr:I].
- **Optogenetic LTD/LTP** (rats): LTD of auditory inputs to the amygdala inactivated a fear
  memory; LTP reactivated it [@nabavi2014engineering] [Marr:I].
- **Grid NMDA knockout** (mice): retrohippocampal NMDA receptors removed; grid firing disrupted
  and path integration impaired, other spatial cells spared [@gil2018impaired] [Marr:I/C].
- **Content–context populations** (3,109 MTL neurons, 16 patients): comparison task; separate
  populations, each generalising across the other's dimension, only 50 conjunctive
  [@bausch2026distinct] [Marr:A/I].
- **Cache barcodes** (black-capped chickadees): unique sparse patterns per caching event,
  reactivated at retrieval, uncorrelated for nearby caches [@chettih2024barcoding] [Marr:A/I].

## Challenges and responses

- **Neural computation is *sui generis*** [@piccinini2013neural] [Marr:I]. Response: discrete
  types are required at the algorithmic level, not in hardware [@fodor1988connectionism;
  @marr1982vision] [Marr:A]. A digital molecular medium [@gallistel2018finding] is a separate,
  stronger hypothesis [Marr:I].
- **No solution of its own** [@dayan2009neurocomputational] [Marr:I]. Response: molecules are
  offered as the place to look, not a finding [@gallistel2017coding] [Marr:I]. **No clean
  processor–memory separation in brains**, Dayan's doubt as an encyclopedia reports it
  [@rescorla2015computational] [Marr:A/I]; the review's further objections could not be
  checked. Response, from Gallistel's writings rather than a reply to Dayan: the argument
  concerns what is stored, a readable quantity, not whether synapses or networks express it
  [@queenan2017research; @gallistel2017coding] [Marr:C/I].
- **Molecular evidence weak**: no independent Purkinje replication or dedicated critique;
  network timing is the target [@medina2000timing] [Marr:A/I], and later readings, most from
  independent groups, call the granule-cell contribution unresolved or "not mutually exclusive" with the intrinsic result
  [@johansson2016mechanisms; @raymond2018computational; @tenbrinke2015evolving; @boele2018impact];
  mGluR7 on Purkinje cells is "highly controversial" and a model reads the data as synaptic
  plasticity [@mandwal2021biochemical]; an in vitro study saw no adaptive timing
  [@gornov2026classical] [Marr:I]. Lund response: one or two mossy-fibre impulses can elicit a
  normally timed conditioned Purkinje-cell response [@jirenhed2011time]; the passage-of-time
  model [@ricci2023computational] [Marr:I]. RNA transfer: nociceptive-sensitization reading
  [@walters2018nociceptive] and an extraction-timing caveat [@ortegadesanluis2022understanding];
  the authors' side calls it the strongest challenge to the synaptic hypothesis and offers
  circular RNA as an answer to degradation [@abraham2019plasticity]; no reply to the nociceptive
  reading was located [Marr:I]. The storing state may be
  receptor, channel or synaptic state, not nucleic acid; 1960s transfer claims failed
  [@byrne1966memory]. Response: cells compute and record [@akhlaghpour2022rnabased;
  @chen2024symbolic] [Marr:I]. Status: proofs of possibility; unconfirmed, not refuted.
- **Synaptic theory** [@langille2018synaptic; @nabavi2014engineering; @tsokas2024kibra]
  [Marr:I]. Its engagement with the engram-under-amnesia result is passing, not a direct reply
  [@lisman2017criteria; @titley2017neurocentric; @abraham2019plasticity], and engram
  authors call their connectivity idea compatible with synaptic storage [@poo2016memory]; a
  synapse-specific amygdala result is not framed as a reply [@abdou2018synapsespecific] [Marr:I].
  **PKMζ knockouts** showed normal memory [@volk2013pkm; @lee2013prkcz], and ZIP's
  specificity was challenged [@wuzhang2012cellular; @sadeh2015zeta; @leblancq2016zip] [Marr:I].
  Response: PKCι/λ compensates in knockouts [@tsokas2016compensation; @sacktor2017genetics];
  the KIBRA study used dimerization antagonists, not ZIP [@tsokas2024kibra] [Marr:I].
  Volatility [@mongillo2017intrinsic] is answered by global connectivity
  [@susman2019stable] [Marr:A/I], which stores attractor patterns, not addressable values.
  Status: research "has energized both sides" [@langille2020locating] [Marr:I]; engram studies
  show no quantitative code, and Gallistel's position lacks causal manipulation of a specific
  code [Marr:I].
- **Conjunctive, not compositional, codes** [@kolibius2023hippocampal; @lalisse2021distributed]
  [Marr:A/I]. Response: different functions [@frankland2020two]; co-firing independent
  populations [@bausch2026distinct]. **Population geometry as abstraction without symbols**
  [@bernardi2020geometry; @courellis2024abstract]: factorized subspaces implementing variables
  is permitted, not compelled [Marr:A/I]. Decoding does not show use (the chapter's
  inference) [Marr:A/I]; in a microprocessor whose algorithm is known, five transistors
  strongly tuned to displayed luminance were not directly related to the luminance to be
  written, and standard analyses did not recover the algorithm [@jonas2017could] [Marr:A/I].
- **Against synchrony** [@shadlen1999synchrony] [Marr:I]. Response: oscillatory signatures
  [@martin2017mechanism; @lisman2013theta]; no direct test of phase-coded binding. Open.
- **Grid instability** in darkness and rescaling [@chen2016absence;
  @barry2007experiencedependent] [Marr:I]. Response: integrators need resetting
  [@burak2009accurate]; tori survive [@yoon2013specific] [Marr:A/I]. Hippocampal necessity
  contested [@alyan1999hippocampectomized; @maaswinkel1999hippocampectomized; @kim2013contrasting]
  [Marr:I].
- **Bat grid cells without theta against oscillatory interference** [@yartsev2011grid]
  [Marr:I]. Challenge: the data "may be consistent" with those models, the apparent lack of
  theta reflecting slow movement and low firing rates [@barry2012models]. Reply: the comparison set was biased
  and the bat data had power to detect theta [@yartsev2012reply] [Marr:I] (both known from
  abstracts only). Later evidence: no continuous theta in flight, in place cells, entorhinal
  grid cells or field potentials [@yartsev2013representation; @ginosar2021locally;
  @forli2025replay]; rhythmicity measures are biased by firing rate
  [@climer2015examination], and bat neurons lack theta resonance [@heys2013bat], but none of
  166 bat cells, high-rate CA1 interneurons included, was rhythmic at 1-20 Hz by both of two
  methods, and spikes phase-locked to a non-rhythmic field potential (crawling data; fractions
  lower than in rodent CA1; entorhinal precession in examples only) [@eliav2018nonoscillatory]
  [Marr:I]. Response: interference models need no theta [@bush2014hybrid; @hasselmo2014grid;
  @orchard2015oscillatorinterference], a nonoscillatory model shares their features
  [@horiuchi2015grid], phase coding may occur against an irregular baseline [@bush2019neural],
  and it survives an arrhythmic baseline in simulations with an imposed grid
  [@bush2020advantages] [Marr:I/A]; the original authors' group
  grants non-classical versions "may be compatible" [@eliav2018nonoscillatory]. Flight place
  cells lock to the ~8 Hz wing-beat [@forli2025replay], read by the modellers as theta-like
  [@bush2025neural]; not shown for grid cells. Monkey and marmoset theta is intermittent
  [@killian2012map; @courellis2019spatial] [Marr:I]. Status: counts against classical,
  theta-based models; the revised class is not refuted; contested. On the review's inference
  it concerns how the code is generated, not its format [Marr:A/I].
- **Periodicity away from surfaces** [@ginosar2021locally; @grieves2021irregular] [Marr:I]:
  3D grid fields with local order but no global lattice; global periodicity "not central to
  the function of grid cells"; in rats, irregular even for floor fields. Response: an earlier
  model proposes that classical 2D modules combined by random projections can generate such
  fields, a qualitative match [@klukas2020efficient] [Marr:A]; a preprint, not peer reviewed,
  reports planar periodicity and toroidal ensembles in three flying bats
  [@qi2026twodimensional] [Marr:I]. Status: contested; the digit-structured reading holds, if
  at all, for movement on open surfaces [Marr:A/I].
- **Grids from trained networks** (target) [@banino2018vectorbased]: driven by post-hoc
  implementation choices [@schaeffer2022free] [Marr:A]; contrary view [@sorscher2023unified];
  either way grids need constraints beyond the task [Marr:A].
- **Spatial cells as predicates** [@kazanina2023neural] versus four counter-arguments
  [@vanbree2024neural] [Marr:A/I]. Open.
- **Continuous resources versus slots** [@bays2008dynamic; @vandenberg2012variability;
  @schurgin2020psychophysical; @bays2011storage] [Marr:A]. Response: guessing signatures low
  precision cannot mimic [@adam2017clear; @ngiam2023distinguishing]; hybrid slots
  [@buschman2011neural] [Marr:A/I]. The strong slot claim [@luck1997capacity] failed to
  replicate [@wheeler2002binding]. Status: discrete indexes (D1) better supported than slot
  storage of content; the D2 reading of the set of indexes is the contested one [Marr:A];
  infant gamma results warrant caution [@yuvalgreenberg2008transient] [Marr:I].

## Debates touched

- **Molecular addressable memory versus circuit abstraction**: five readings of the
  engram-under-amnesia result, the synaptic one being the review's reading of passing
  engagements and one a retrieval-failure commentary [@gisquetverrier2016commentary]; possible
  complementarity [@queenan2017research]; Gershman's
  division of parameters [@gershman2023molecular] [Marr:A/I].
- **Analog versus discrete**: variables (D1), values (D2) and vehicles (D3) separated [@goodman1968languages;
  @lewis1971analog; @maley2011analog] [Marr:A]; the grid code's error correction without
  discrete values weakens discrete values as a requirement [Marr:C/A]; object files favour
  discrete indexes over discrete content.
- **Association within symbolic architectures**: Hebbian strength [@gallistel2014time]
  [Marr:C/A] and attractor retrieval [@hopfield1982neural; @gallistel2009memory] [Marr:A] are
  targets; the associative view treats synaptic change as a blueprint for reinstating symbolic
  activity [@langille2020locating] [Marr:I].
- **Binding format**: synchrony and indirection versus tensor products [@martin2020tensors;
  @smolensky1990tensor] [Marr:A]; theory neutral between localist and distributed tokens
  [@bowers2009biological] [Marr:A/I].
- **How far neural data constrain theory**: behaviour-first [@krakauer2017neuroscience]
  [Marr:C/A/I] versus available neural ingredients [@kazanina2023neural]; one canonical
  computation versus heterogeneous circuits [@marcus2014atoms] [Marr:A/I].
- **Human singularity** (Chapter 07): uniquely human concept cells are a hypothesis
  [@quianquiroga2026years] [Marr:A].

## Verdicts on the criteria

- **Discreteness**: head-direction ring, a discrete variable with an analog value [Marr:A];
  rodent grid modules discrete as vehicles [Marr:I], each digit a continuous phase on surfaces,
  global periodicity in 3D contested [Marr:A];
  primate rank and task variables index discrete states on continuous population vehicles,
  unsettled [Marr:A/I]; object-file indexes (humans, monkeys, crows) are D1 evidence and,
  contested, D2 evidence for the set of indexes, not for discrete content, with no D3 claim
  [Marr:A]; molecular digital medium unconfirmed [Marr:I].
- **Operations over variables**: rodent path-integration registers, causally tested
  [Marr:I/C]; monkey abstract rules and human notation-independent arithmetic rules
  [Marr:A/I]; no goal-vector read-out shown [Marr:A]; indirection and key–value models
  generalise rules to novel entities [@kriete2013indirection] [Marr:A/I]; [@webb2021emergent]
  [Marr:A].
- **Role–filler binding**: human lmSTC role-specific codes with no cross-role test reported
  (contested) and content–context separation (review's interpretation) [Marr:A/I]; monkey rank bound to location in population geometry [Marr:A/I];
  human episode neurons conjunctive [Marr:A/I]; rodent object-vector cells take any object as
  filler [@hoydal2019objectvector] [Marr:A/I]; no causal test anywhere; models divide [Marr:A].
- **Hierarchical recursion**: no neural evidence; models only, a spiking network building
  recursive sentences [@crawford2016biologically] and an assembly-calculus parser
  [@mitropolsky2021biologically] [Marr:A/I]; aⁿbⁿ in formal-isomorphism analysis
  [@piantadosi2024formalising] [Marr:C/I].
- **Systematic OOD generalisation**: monkey rank subspaces to novel sequences, rules to novel
  pictures, geometry to untrained conditions; human hippocampal disentangled variables after
  inference was learned [Marr:A/I]; DORA zero-shot between games [@doumas2022theory] [Marr:A].
- **Truth-preserving inference**: not assessed directly; LISA performs analogical inference
  [@hummel1997distributed] [Marr:A/I]; adult relational-complexity limits
  [@halford1998processing] [Marr:C/A] and prefrontal deficits in integrating relations
  [@waltz1999system] [Marr:I].
- **Addressable memory**: Purkinje engram read by an input volley, no identifier, state
  unknown [Marr:A/I]; engrams have no quantitative read/write [Marr:I]; grid code holds current
  state, not long-term records [Marr:A/I]; chickadee barcodes give identifiers, retrieval
  partly place-cued, indirection and persistence untested [Marr:A/I]; object-file pointers are
  identifiers but not durable [Marr:A/I]; hippocampal index and key–value memory are theory
  and models [@teyler2007hippocampal; @gershman2025keyvalue] [Marr:A/I].

## Open questions

- Does manipulating the mGluR7 cascade shift the stored Purkinje interval, not abolish it?
- Do two downstream readouts read the same interval engram?
- Does a laboratory outside the Lund network reproduce the intrinsic interval, including in
  awake animals with interneurons intact?
- Can an engram be written with a specific CS–US interval, and is the value altered by
  disrupting connectivity or intracellular state?
- Does quantitative RNA memory transfer succeed in an independent, blind, preregistered lab,
  and does a nociceptor-activating test separate it from nociceptive sensitization?
- Do independent labs confirm, without ZIP, PKMζ maintenance in wild-type animals and PKCι/λ
  compensation in knockouts?
- Does perturbing the lmSTC agent subregion swap agent assignment, sparing lexical identity?
- Does perturbing a rank subspace disrupt only that rank's item?
- Do MTL content and context populations show synchrony-style variable-value independence?
- Does a module-specific grid phase shift move decoded position and homing error as
  predicted?
- Do bat grid cells in flight lock to the wing-beat, with the speed-proportional frequency
  difference theta-independent interference models are argued to require?
- Does peer-reviewed work confirm planar grid periodicity in flight, and is 3D position read
  from combined 2D modules or from locally ordered fields?
- Do avian grid-like cells keep phase relations in darkness and passive transport?
- Do cache barcodes persist across days and bias search when reactivated?
- Do pointer signals in infants, monkeys and crows saturate at behavioural capacity?
- Are context-invariant concept cells absent in comparably tested non-human primates?
- Does any population code a two-place relation with argument swap changing only the role
  code, or code negation across contents?
- Which substrates satisfy formal-isomorphism conditions for path integration and aⁿbⁿ with
  stability, density and energy constraints?
