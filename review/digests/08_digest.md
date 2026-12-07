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
cerebellar Purkinje cells, is unreplicated outside one network and its storing state is
unidentified; the engram programme's pivotal experiment dissociates retrieval from synaptic
potentiation, but the programme has mostly tested categorical content, so connectivity and
molecular storage remain undiscriminated [Marr:I]. Variable-like neural codes converge but are
correlational, and binding theories divide on role–filler independence with no family having a
specific neural signature [Marr:A/I]. The path integrator and content-independent indexes
(chickadee barcodes, object-file pointers) are the nearest neural registers and addresses, each
meeting only part of Gallistel's demand; no experiment yet joins read, write and rewrite of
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
   [Marr:I]. *Replicated with caveats*: one research network only.
4. Uncorrelated onset and offset latencies were read as "two stochastically independent
   readings of the engram" [@gallistel2022quantitative] [Marr:A/I]; independent noise would
   also produce this, so it is consistent with, not diagnostic of, read-on-demand. *Single
   study*.
5. In *Aplysia*, memory persisted after the grown synapses retracted [@chen2014reinstatement],
   and RNA transferred sensitization [@bedecarrats2018rna] [Marr:I]. *Single study* each; RNA
   transfer is unreplicated and nonassociative.
6. Optogenetic reactivation of tagged engram cells elicits context-specific recall and can
   create false memories [@liu2012optogenetic; @ramirez2013creating] [Marr:I]. *Established*.
7. Under protein-synthesis-inhibitor amnesia, engram cells lacked potentiation yet optogenetic
   activation still retrieved the memory, correlating with retained connectivity
   [@ryan2015engram] [Marr:I]. *Single study*; its reading is *contested*: strength governs
   accessibility, not storage [@queenan2017research], versus storage in synaptically modified
   assemblies [@langille2018synaptic] [Marr:I].
8. PKMζ–KIBRA interaction maintains late LTP and month-old memory despite PKMζ turnover, with
   compensating kinases in knockouts [@tsokas2024kibra] [Marr:I]. *Single study* building on a
   long PKMζ literature; synaptic volatility remains a challenge [@mongillo2017intrinsic]
   [Marr:I].
9. Human lmSTC codes agent and patient [@frankland2015architecture; @frankland2020two];
   monkey prefrontal subspaces store location per ordinal rank, generalising to novel sequences
   [@xie2022geometry]; largely separate content and context MTL populations combine by
   co-firing [@bausch2026distinct] [Marr:A/I]. *Single studies*; thematic roles have internal
   replication only and are *contested* [@lalisse2021distributed] [Marr:A/I].
10. Abstract same/different rules [@wallis2001single; @muhammad2006comparison] and
    notation-independent arithmetic rules [@kutter2022neuronal] have neural codes [Marr:A/I].
    *Replicated within one laboratory* (rules) and *single study* (arithmetic).
11. Synchrony and indirection preserve role–filler independence; tensor products violate it on
    Martin and Doumas's simulations and behavioural data [@martin2020tensors;
    @hummel2011getting] [Marr:A]. *Contested*; no family has a specific neural signature.
12. Head-direction rings and toroidal grid modules are registers for path integration
    [@chaudhuri2019intrinsic; @gardner2022toroidal] [Marr:A/I]; disrupting grids impaired path
    integration, sparing other spatial cells [@gil2018impaired] [Marr:I/C]. *Single study
    convergent with lesion data* [@vancauter2013distinct] [Marr:I].
13. The grid code is an analog-valued, digit-structured, error-correcting code
    [@stensola2012entorhinal; @fiete2008grid; @sreenivasan2011grid] [Marr:A], which weakens the
    case for making discrete values necessary for symbolhood [Marr:C/A]. *The review's
    synthesis*; module-wise read-out untested.
14. Chickadee cache barcodes [@chettih2024barcoding] and object-file pointers
    [@thyer2022storage; @kibbe2013object] supply, on the review's analysis, unique
    content-independent identifiers [Marr:A/I]. *Single study* (barcodes); *replicated*
    adult pointer signals, infant paradigm from one group.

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
  offered as the place to look, not a finding [@gallistel2017coding] [Marr:I].
- **Molecular evidence weak**: no outside Purkinje replication; the storing state may be
  receptor or channel state, not nucleic acid; 1960s transfer claims failed [@byrne1966memory].
  Response: cells compute and record [@akhlaghpour2022rnabased; @chen2024symbolic] [Marr:I].
  Status: proofs of possibility; unconfirmed, not refuted.
- **Synaptic theory** [@langille2018synaptic; @nabavi2014engineering; @tsokas2024kibra]
  [Marr:I]. Volatility [@mongillo2017intrinsic] is answered by global connectivity
  [@susman2019stable] [Marr:A/I], which stores attractor patterns, not addressable values.
  Status: research "has energized both sides" [@langille2020locating] [Marr:I]; engram studies
  show no quantitative code, and Gallistel's position lacks causal manipulation of a specific
  code [Marr:I].
- **Conjunctive, not compositional, codes** [@kolibius2023hippocampal; @lalisse2021distributed]
  [Marr:A/I]. Response: different functions [@frankland2020two]; co-firing independent
  populations [@bausch2026distinct]. **Population geometry as abstraction without symbols**
  [@bernardi2020geometry; @courellis2024abstract]: factorized subspaces implementing variables
  is permitted, not compelled [Marr:A/I]. Decoding does not show use
  [@jonas2017neuroscientist] [Marr:A/I].
- **Against synchrony** [@shadlen1999synchrony] [Marr:I]. Response: oscillatory signatures
  [@martin2017mechanism; @lisman2013theta]; no direct test of phase-coded binding. Open.
- **Grid instability** in darkness and rescaling [@chen2016absence;
  @barry2007experiencedependent] [Marr:I]. Response: integrators need resetting
  [@burak2009accurate]; tori survive [@yoon2013specific] [Marr:A/I]. Hippocampal necessity
  contested [@alyan1999hippocampectomized; @maaswinkel1999hippocampectomized; @kim2013contrasting]
  [Marr:I].
- **Grids from trained networks** (target) [@banino2018vectorbased]: driven by post-hoc
  implementation choices [@schaeffer2022free] [Marr:A]; contrary view [@sorscher2023unified];
  either way grids need constraints beyond the task [Marr:A].
- **Spatial cells as predicates** [@kazanina2023neural] versus four counter-arguments
  [@vanbree2024neural] [Marr:A/I]. Open.
- **Continuous resources versus slots** [@bays2008dynamic; @vandenberg2012variability;
  @schurgin2020psychophysical; @bays2011storage] [Marr:A]. Response: guessing signatures low
  precision cannot mimic [@adam2017clear; @ngiam2023distinguishing]; hybrid slots
  [@buschman2011neural] [Marr:A/I]. The strong slot claim [@luck1997capacity] failed to
  replicate [@wheeler2002binding]. Status: discrete indexes better supported than slot storage
  of content [Marr:A]; infant gamma results warrant caution [@yuvalgreenberg2008transient]
  [Marr:I].

## Debates touched

- **Molecular addressable memory versus circuit abstraction**: four readings of the
  engram-under-amnesia result; possible complementarity [@queenan2017research]; Gershman's
  division of parameters [@gershman2023molecular] [Marr:A/I].
- **Analog versus discrete**: variables, values and vehicles separated [@goodman1968languages;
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
  rodent grid modules discrete as vehicles [Marr:I], each digit a continuous phase [Marr:A];
  primate rank and task variables index discrete states on continuous population vehicles,
  unsettled [Marr:A/I]; object-file indexes (humans, monkeys, crows) favour discrete indexes,
  not discrete content [Marr:A]; molecular digital medium unconfirmed [Marr:I].
- **Operations over variables**: rodent path-integration registers, causally tested
  [Marr:I/C]; monkey abstract rules and human notation-independent arithmetic rules
  [Marr:A/I]; no goal-vector read-out shown [Marr:A]; indirection and key–value models
  generalise rules to novel entities [@kriete2013indirection] [Marr:A/I]; [@webb2021emergent]
  [Marr:A].
- **Role–filler binding**: human lmSTC roles (contested) and content–context separation (review's
  interpretation) [Marr:A/I]; monkey rank bound to location in population geometry [Marr:A/I];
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
- Can an engram be written with a specific CS–US interval, and is the value altered by
  disrupting connectivity or intracellular state?
- Does quantitative RNA memory transfer succeed in an independent, blind, preregistered lab?
- Does perturbing the lmSTC agent subregion swap agent assignment, sparing lexical identity?
- Does perturbing a rank subspace disrupt only that rank's item?
- Do MTL content and context populations show synchrony-style variable-value independence?
- Does a module-specific grid phase shift move decoded position and homing error as
  predicted?
- Do avian grid-like cells keep phase relations in darkness and passive transport?
- Do cache barcodes persist across days and bias search when reactivated?
- Do pointer signals in infants, monkeys and crows saturate at behavioural capacity?
- Are context-invariant concept cells absent in comparably tested non-human primates?
- Does any population code a two-place relation with argument swap changing only the role
  code, or code negation across contents?
- Which substrates satisfy formal-isomorphism conditions for path integration and aⁿbⁿ with
  stability, density and energy constraints?
