---
title: "Implementation: symbols, binding and memory in the brain"
chapter: "08"
status: reviewed
date: 2026-12-07
sources: ["08", "14", "16"]
method: LLM-assisted synthesis, see workflows/chapters.js
---

# Implementation: symbols, binding and memory in the brain

This chapter asks what physical facts would show that brains store and manipulate symbols, and
what the evidence now shows. It works at Marr's implementational level and at its junction with
the algorithmic level. The classical theory of mind (Chapter 01) makes two demands on any
implementation: symbols must be carried forward in time in a memory from which later
computations can read them, and symbols must be bound to roles or variables so that the same
filler can occupy different roles and the same role different fillers (role–filler
independence). A third demand lies between them: if memory is read by computations not
anticipated when it was written, records must be findable by something other than their
content, that is, by an address.

The chapter argues that C. R. Gallistel's case for an addressable read/write memory has three
parts with declining support; that the best evidence for its positive part is an interval
stored inside cerebellar Purkinje cells, whose storing state is unidentified and for which
independent laboratories treat the contribution of granule-cell network timing as unresolved;
that the pivotal causal experiment of the engram programme, which tags and manipulates the cells active during
learning, dissociates memory retrieval from synaptic potentiation, but the programme has tested
mostly categorical content; that variable-like neural codes are converging but correlational; that implementational
binding theories divide on role–filler independence and none has a specific neural signature;
that the hippocampal-entorhinal path integrator and content-independent indexes (chickadee
barcodes, object-file pointers) are the nearest neural approximations to registers and
addresses, each meeting only part of Gallistel's demand; and that decisive evidence would join
read, write and rewrite of quantitative or bound content to causal tests of independence.

## 8.1 What implementational evidence can show

**Thesis.** Implementational findings bear on the symbolic theory only through stated linking
hypotheses. The theory's commitments are algorithmic (discrete, form-sensitive types; operations
over variables; role–filler binding), and none of them entails a particular physical vehicle.
[Marr:A/I]

Marr's distinction between levels [@marr1982vision] implies that one algorithm can be realised
in many media, and Fodor and Pylyshyn accepted neural networks as possible implementations of a
classical architecture, not as replacements for it [@fodor1988connectionism] [Marr:A/I]. The
symbolic tradition is committed to *some* physical realisation of discrete symbols, variables and
binding, not to digital hardware. This matters for the most general challenge in the area. Piccinini
and Bahar argue on empirical grounds that neural computation is *sui generis*: spike trains are
graded like continuous signals but made of discrete functional elements, so they are neither
continuous signals nor strings of digits, and computational theories of cognition that rely on
non-neural notions of computation ought to be replaced or reinterpreted in terms of neural
computation [@piccinini2013neural] [Marr:I]. The symbolic reply is that discrete types are
required at the algorithmic level, where a representation's causal role depends on its form,
not in the hardware [@fodor1988connectionism; @marr1982vision] [Marr:A]. Gallistel's further
claim that the *memory medium* is digital and molecular [@gallistel2018finding] is a stronger,
separate hypothesis [Marr:I].

| Question | Algorithmic commitment | Signature sought | Linking hypothesis | Sections |
|---|---|---|---|---|
| Storage | Values written once, read many times | A physical state encoding a learned quantity, read on demand | Physical constraints (stability, density, cost, readability) select the medium | 8.2–8.4; registers for current values, 8.7 |
| Binding | Role–filler independence | Separable role and filler codes that recombine without loss of identity | A code is a variable if it generalises across fillers and downstream computation reads it | 8.5–8.6 |
| Addressing | Retrieval by address, with indirection | Tokens that individuate records independently of content | Content-independent indexes are addresses if retrieval can be keyed by them | 8.8 |

*Open problem.* None of these links has yet been secured by an intervention that changes stored
or bound content in a predicted way (section 8.10).

## 8.2 Gallistel's argument for an addressable read/write memory

**Thesis.** Gallistel's case is first a computational and engineering argument: a system that
computes with remembered quantities needs a write-once, read-many, addressable store of symbols,
and the plastic synapse, read as an associative bond, is the wrong device for it. Its three parts
must be judged separately, because the evidence for them differs sharply. [Marr:C/I]

**The architecture.** Gallistel and King argue that the computational theory of mind requires
symbols that carry information forward in time and an addressable read/write memory that stores
them indefinitely and makes them available to later computation; they contrast finite-state
architectures, which carry information forward only in which state they are in, with
register-memory architectures, which write values to locations from which later operations read
them, and argue that neuroscience has largely ignored
the mechanism the latter require [@gallistel2009memory] [Marr:C/I]. The linking inference runs
from a computational requirement (remembered quantities enter computations not fixed when they
were learned), through an algorithmic architecture (values written and later read), to an
implementational necessity (a medium that supports writing and reading). The last step is an
engineering argument about which devices make the architecture cheap and robust, not a
deduction about which are possible.

**The premises.** The behavioural premises come from the animal-calculator literature
(Chapter 03). Gallistel and Balsam argue that much learning is rapid and independent of temporal
contiguity: temporal relations are learned over long delays, and the speed with which
anticipatory responses emerge depends on the information cues carry about reward timing. They
ask for memory mechanisms "that can encode quantities such as time" from even a single
experience [@gallistel2014time] [Marr:C]. Information here is a measure, not a framing of
cognition (charter §4.1). Comparing the behavioural properties of associative learning with the
physiological properties of long-term potentiation (LTP), the activity-dependent strengthening
of synaptic transmission, Gallistel and Matzel conclude that the latter do not explain the former, which they attribute to computations by domain-specific
mechanisms [@gallistel2013neuroscience] [Marr:C/I].

**The coding question.** On Gallistel's reading of Shannon, one cannot ask how neural tissue
processes numbers without first asking how it encodes them [@gallistel2019understanding]
[Marr:A]. He argues that rate codes are "energetically inefficient and computationally awkward",
that "a combinatorial code is more plausible", and that a coding hypothesis is much easier to
formulate if the engram, the physical trace that stores a memory, is a cell-intrinsic molecular mechanism than if it is a set of altered
synaptic conductances [@gallistel2017coding] [Marr:A/I]. Using two's-complement fixed-point
representation as a worked example, he concludes that implementation is easier to imagine at the
cell-intrinsic molecular level, "with thermodynamically stable, volumetrically minimal
polynucleotides encoding the remembered numbers", than in plastic synapses
[@gallistel2018finding] [Marr:A/I]. Defining the engram as the medium that carries information
from past experience to the computations that inform future behaviour, he infers from the fact
that symbols are "rapidly generated in the course of computations" that they are molecules
[@gallistel2021physical] [Marr:C/I]. Trettenbrein summarises the objection that synapses are
"practically unfit to implement symbols" [@trettenbrein2016demise] [Marr:I].

**A formal strengthening.** Piantadosi and Gallistel show how to prove that certain neural
representations must exist given behaviour: under stated conditions an ant's knowledge of its
distance from the nest implies neural structures isomorphic to the natural numbers, path
integration implies structures isomorphic to two-dimensional coordinates under addition, and the
analysis extends to processing strings of the form aⁿbⁿ [@piantadosi2024formalising] [Marr:C/I]. Behaviour
fixes an algebraic structure that any implementing state space must have, and physical
constraints then narrow the candidates. This constrains the vehicle's structure without
identifying the vehicle.

**The targets.** Two associationist models are the argument's targets (charter §4.1). Hebbian
associative strength is a scalar bond strengthened by co-activation; Gallistel and colleagues
argue that it is refuted by evidence that learned quantities (intervals, rates, informativeness)
govern acquisition: behaviour fixes which quantities must be represented, and a single scalar
strength does not represent them [@gallistel2014time; @gallistel2013neuroscience] [Marr:C/A].
The attractor network, a recurrent network that settles into one of its stored activity
patterns, retrieves a stored pattern from a partial cue [@hopfield1982neural]; Gallistel
argues that retrieval by similarity supplies neither arbitrary addresses nor readable values
[@gallistel2009memory] [Marr:A].

**Table 8.1.** The three parts of Gallistel's argument.

| Part | Claim | Marr | Main support | Status |
|---|---|---|---|---|
| (a) | Learned quantities are stored as symbols that later computations read | C | Timing, navigation and conditioning behaviour [@gallistel2014time] (Chapter 03); formal isomorphism [@piantadosi2024formalising] | Well supported behaviourally |
| (b) | Associative synaptic weights cannot be those symbols | I, from C and A premises | Coding arguments [@gallistel2017coding]; dissociations of memory from synaptic change (8.3, 8.4) | Argument and dissociation, not proof |
| (c) | The symbols are intracellular molecules | I | Cell-intrinsic interval memory; proofs of possibility (8.3) | Least supported; no molecular code identified |

**Challenges and responses.** Dayan's review says the book "coyly forswears a solution of its
own, bar the Conradian possibility that something close to the molecular heart of neurons might
be involved" [@dayan2009neurocomputational] [Marr:I]. The response is that Gallistel offers
molecular storage as the most plausible place to look, given coding constraints, not as a
finding [@gallistel2017coding; @gallistel2018finding] [Marr:I]. A philosophical encyclopedia
reports a second objection from the same review: Dayan doubts "that brains display clean
Turing-style separation between central processor and read/write memory", and with others
argues that biologically plausible network models can accommodate at least some of Gallistel's
case studies [@rescorla2015computational] [Marr:A/I]. Only the review's opening paragraph could be
read, so this objection is cited as the encyclopedia characterises it, and the review's further
objections could not be checked. The response, drawn from Gallistel's writings rather than
from a reply addressed to this review, applies to this challenge and to the related one that
synapses demonstrably control memory: it distinguishes *what* is stored (a readable quantity) from
*whether* synapses or distributed networks are needed to express it, granting in a joint
review that synaptic strength may govern accessibility [@queenan2017research] (section 8.4),
and arguing that no one has proposed how a number is written into synaptic conductances
[@gallistel2017coding] [Marr:C/I].

*Open problem.* Part (b) would become a result if a learned quantity were written into and read
from a non-synaptic medium, or if a synaptic or connectivity code for a quantity were exhibited
with operations that write and read it.

## 8.3 Molecular and intracellular evidence

**Thesis.** The strongest support for Gallistel's positive claim is one well-characterised case,
an interval stored inside cerebellar Purkinje cells and read on demand. The storing state is
unidentified, independent laboratories treat the contribution of granule-cell network timing
as unresolved, and the RNA and single-cell evidence is suggestive, small-scale, largely
confined to single laboratories and open to alternative readings. [Marr:I]

**The Purkinje interval engram.** In eyeblink conditioning a conditioned stimulus (CS) comes to
elicit a blink timed to an unconditioned stimulus (US). Johansson and colleagues trained single
Purkinje cells in decerebrate ferrets, stimulating parallel fibres as the CS and climbing fibres
as the US, with GABAergic interneurons blocked. The cells learned a pause in firing timed to the
CS–US interval, over hundreds of milliseconds, although the CS input was not temporally
patterned; the timing mechanism is "intrinsic to the cell itself" [@johansson2014memory]
[Marr:I]. The inference is by elimination: with inhibitory interneurons blocked and the input
unpatterned, neither network delay lines nor patterned afferents can supply the interval. The
pause is abolished by antagonists of the metabotropic glutamate receptor mGluR7 but not by other
glutamate antagonists, which the group reads as "a distinct learning mechanism, different from
changes in synaptic strength" [@johansson2015activation], and one cell can learn two differently
timed pauses, one per interstimulus interval [@jirenhed2017learned] [Marr:I].

A reanalysis co-authored by Gallistel and the Lund group finds that the pause is one unusually
long interspike interval; that its onset and offset latencies scale with the CS–US interval;
that they are uncorrelated from trial to trial, interpreted as "two stochastically independent
readings of the engram"; and that one presynaptic volley triggers a reading
[@gallistel2022quantitative] [Marr:A/I]. This is the most direct attempt to treat an engram as a
value read on demand. Reading uncorrelated latencies as two accesses to one stored value is an
algorithmic interpretation of implementational data; two independent noise sources acting on
onset and offset would also produce it, so the result is consistent with read-on-demand rather
than diagnostic of it. A cell-internal "passage-of-time" model reproduces the response's
invariance to probe structure, which network-timing models do not [@ricci2023computational]
[Marr:A/I]; it comes from the same network and is not an independent test.

**Memory without the synapses that grew.** In *Aplysia*, after serotonin-induced long-term
facilitation, reconsolidation blockade or protein kinase M inhibition returned the number of
presynaptic varicosities to baseline by an "apparently arbitrary" retraction of new and original
synapses, while memory persisted covertly; the authors conclude that the results "challenge the
idea that stable synapses store long-term memories" [@chen2014reinstatement] [Marr:I]. RNA from
the nervous system of sensitization-trained *Aplysia* induced sensitization when injected into
untrained animals; the effect required DNA methylation, and the RNA raised the excitability of
sensory but not motor neurons in culture [@bedecarrats2018rna] [Marr:I]. Glanzman's group
proposes that memories held temporarily in synaptic plasticity undergo "nuclear encoding" if
important [@gold2021central], and a review finds the field "still without conclusive proof that
memories reside at synapses" [@abraham2019plasticity] [Marr:I]. Outside neurons, non-neural human cell lines show a
massed-spaced effect in CREB-driven reporter expression, so canonical features of memory can be
"embedded in the dynamics of signaling cascades" [@kukushkin2024massedspaced]; Gershman,
Balbi, Gallistel and Gunawardena argue that the criticisms of Gelber's contested reports of
conditioning in *Paramecium* can be reinterpreted [@gershman2021reconsidering]; and planarian
familiarization memory survives decapitation and head regeneration [@shomrat2013automated]
[Marr:I]. These suggest that cells can carry learned information without circuits (the
*Paramecium* case remains disputed), not that neurons store quantities that way.

**Proofs of possibility.** A small set of RNA editing rules, implementable by cleavage and
ligation at fixed positions relative to motifs, can compute any computable function with the
algorithmic complexity of a Turing machine, whereas generic finite-dimensional dynamical systems,
a class covering most neural-network models, "fall short of universal computation"
[@akhlaghpour2022rnabased] [Marr:A/I]. Engineered cells can write discrete barcode "symbols" in
sequence into a genomic recording unit [@chen2024symbolic] [Marr:I]. Neither has been shown to
operate in neurons.

**Challenges and responses.** The honesty clause (charter §4.2) requires qualifications on three fronts.

*The Purkinje result.* It is replicated within the Lund network
[@johansson2015activation; @jirenhed2017learned], but no independent replication, failed
replication or paper dedicated to criticising it was located (search of 2026-12-07). Its
target is the network-timing account of eyeblink conditioning, in which different sets of
granule cells are active at different times during the CS and responding is suppressed at
unreinforced times; a lesion prediction of that simulation was confirmed in rabbits
[@medina2000timing] [Marr:A/I]. Later readings, most from independent laboratories, qualify the
result rather than reject it. A joint review by two Lund authors and a network-timing author
answers the worry that direct parallel-fibre stimulation drives granule cells antidromically,
but concludes that whether time-varying granule-cell input also contributes "remains an open question"
[@johansson2016mechanisms]; another review calls the granule layer's contribution to learned
timing "unresolved" [@raymond2018computational] [Marr:A/I]. In awake mice an independent
laboratory, noting the field's reliance on decerebrate preparations, found molecular-layer
interneuron activity correlated with conditioned responses, findings it calls "not mutually
exclusive" with the intrinsic result [@tenbrinke2015evolving]; removing both parallel-fibre
long-term depression and interneuron inhibition severely impaired but did not abolish
conditioning, and the authors allow that an intrinsic mechanism "may still depend on optimized
synaptic inputs" [@boele2018impact] [Marr:I]. An independent model places the interval memory
in individual parallel-fibre synapses, reading the Lund data as a novel form of synaptic
plasticity, and reports that the presence of mGluR7 on Purkinje cells is "highly
controversial" because a later study with specific immunostaining found none on their spines or
cell bodies [@mandwal2021biochemical] [Marr:A/I]. An in vitro mouse-slice study from the same research
line reproduced suppression of simple spikes during the CS but did not observe adaptive timing,
which its authors suggest may reflect recording duration [@gornov2026classical] [Marr:I]. The
Lund group's case against network timing rests on its earlier finding, in decerebrate ferrets,
that one or two mossy-fibre impulses can suffice to elicit a conditioned Purkinje-cell response
with a normal time course, which "poses a serious challenge to the standard view of the role of
parallel fiber impulses in response timing" [@jirenhed2011time], and on the passage-of-time
model [@ricci2023computational] and the single-trial analysis [@gallistel2022quantitative]
[Marr:I]. The result is therefore replicated within one network and qualified, not refuted,
outside it.

*The Aplysia RNA transfer.* No independent replication was found among the 125 citing works
screened on 2026-12-07, and the memory transferred is a nonassociative sensitization, not a
quantity. Peer-reviewed comments offer other readings. An independent *Aplysia* nociception
researcher questions whether the transferred RNA belongs to the engram at all: it "might be
produced within any neurons (or other cell types) strongly activated (directly or indirectly)
by the noxious shock", the hyperexcitability of dissociated nociceptors is unlikely to explain
enhanced responses to weak tactile stimuli, and the test reveals an "allodynia-like effect"; he
proposes a test stimulus that activates the nociceptors as a further check
[@walters2018nociceptive] [Marr:I]. A review from the engram-connectivity camp notes that the
RNA was taken from animals immediately after recall, not in a steady state
[@ortegadesanluis2022understanding], and Langille and Brown read the result as consistent with
the synaptic theory, the altered gene expression likely serving to change synaptic weights, with
the excitability increase as support [@langille2018synaptic] [Marr:I]. On the authors' side, a
review co-authored by Glanzman, which weighs synaptic and non-synaptic accounts, calls the
result "[t]he strongest challenge to date to the synaptic plasticity hypothesis of memory
storage" and suggests nuclease-resistant circular RNAs as an
answer to how donor RNA escapes degradation [@abraham2019plasticity] [Marr:I]; no reply to the
nociceptive reading was located. A further commentary could not be read and is not
characterised here [@mattei2018memory].

*Earlier transfer claims and the storing state.* The memory-transfer claims of the 1960s failed
replication across laboratories [@byrne1966memory]. And because the learned pause is activated
through mGluR7 [@johansson2015activation], whose location on Purkinje cells is itself disputed
[@mandwal2021biochemical], the stored value could sit downstream of that receptor, in
ion-channel or receptor states rather than nucleic acids, or in synapses: "cell-intrinsic" is not
"polynucleotide", so the Purkinje result supports part (c) of Table 8.1 only in its weaker form
[Marr:I]. The molecular side replies that these are reasons to look inside the cell, guided by
coding constraints [@gallistel2017coding; @gallistel2021physical], and that cells demonstrably
compute and record [@akhlaghpour2022rnabased; @chen2024symbolic] [Marr:I]. These are proofs of
possibility, not of actuality; the molecular hypothesis is unconfirmed but not refuted
(Chapter 13).

*Open problem.* Does manipulating the mGluR7-triggered cascade in a trained Purkinje cell
*shift* the stored interval predictably, rather than abolish the pause?

## 8.4 The engram-circuit response and the synaptic answer to turnover

**Thesis.** The engram programme has the strongest causal evidence in the area, and its own
pivotal experiment dissociates optogenetic memory retrieval from increased synaptic *strength*.
Ryan and Gallistel jointly read this as showing that strength does not store the information;
on the review's reading of the synaptic-plasticity sources (Table 8.2), these theorists do not
share that reading, though no direct published reply from them was located. The synaptic
camp's answer to the turnover argument, PKMζ maintenance, faces a published knockout challenge,
which its proponents answer with a compensation account. The programme has not shown how a
quantity is written into or read from an ensemble. [Marr:I]

**Capturing engrams.** Optogenetic reactivation of dentate gyrus cells tagged during fear
conditioning elicited context-specific freezing, establishing the "capture" method
[@liu2012optogenetic], and reactivating a tagged engram during conditioning in another context
created a false memory [@ramirez2013creating] [Marr:I]. Josselyn, Köhler and Frankland set out
four defining criteria for an engram and argue that capture studies allow engrams to be observed,
erased and expressed [@josselyn2015finding]; a later review concludes that the findings "are
beginning to define an engram as the basic unit of memory" [@josselyn2020memory; see also
@tonegawa2015memory; @poo2016memory] [Marr:I].

**The pivotal experiment.** After contextual fear conditioning in mice, engram cells showed
increased synaptic strength and spine density. Under retrograde amnesia induced by a
protein-synthesis inhibitor these increases were absent, yet optogenetic activation of the same
cells still produced retrieval, which correlated with retained "engram cell-specific
connectivity". The authors propose that connectivity "may be crucial for memory information
storage" and that strengthened synapses "critically contribute to the memory retrieval process"
[@ryan2015engram] [Marr:I]. In mouse models of early Alzheimer's disease, engram activation
retrieves memories that natural cues cannot, pointing to a retrieval deficit [@roy2016memory]
[Marr:I].

**How the camps read it.** Queenan, Ryan, Gazzaniga and Gallistel jointly state that
"permanently enhanced synaptic transmission does not and cannot store the memory information
itself", treat synaptic strength as a determinant of "memory accessibility or retrievability",
argue that protein turnover counts against storage in synaptic weights, and present connectivity
and intracellular proposals as possibly complementary [@queenan2017research] [Marr:I]. Ryan's
group then showed at a ventral CA1 to amygdala connection that learning alters connectivity among
engram cells, that manipulating its presynaptic and postsynaptic components alters memory, and
that PSD-95 shapes connectivity and contributes to stability [@ortegadesanluis2023engram]; its
programmatic statement holds that memories may be "isomorphic topological structures within the
brain's microanatomical circuitry" [@ryan2021engram] [Marr:I].

No direct reply to the 2015 result from the synaptic camp was located (search of 2026-12-07);
its sources engage it only in passing. Lisman's reviews cite it with "but see"
[@lisman2017criteria; @lisman2018memory], and Langille and Brown's survey of opposition to the
synaptic theory does not cite it [@langille2018synaptic]. Titley, Brunel and Hansel give the
synaptic-learning interpretation that photostimulation "simply bypasses the need for
sufficiently strong synaptic drive", before arguing that intrinsic excitability may suffice
[@titley2017neurocentric]; Abraham, Jones and Glanzman note
that whether other synapses in the circuit escaped the protein-synthesis inhibitor "is not yet
known", and that believers in the synaptic hypothesis could read the connectivity model as
keeping synapses somewhere in the circuit as the critical units of storage
[@abraham2019plasticity]; and Pignatelli, Ryan and Tonegawa themselves, in a 2016 forum, call the idea that
synapses active at encoding dictate engram-cell connectivity "compatible with the broad view
that synapses are the basic units of information storage" [@poo2016memory] [Marr:I]. A
synaptic-side interpretation not framed as a reply comes from amygdala engrams: after complete
retrograde amnesia, optogenetic stimulation of auditory inputs to the lateral amygdala "failed to
induce memory recall", and the authors conclude that "synapse-specific plasticity guarantees the
identity and storage of individual memories" [@abdou2018synapsespecific] [Marr:I]; it stimulated
input terminals, not tagged engram cell bodies as in the 2015 study, so it does not contradict
that result directly. The one direct commentary located comes from the retrieval-failure
tradition: it agrees that the amnesia is a retrieval deficit and offers a state-dependency
account [@gisquetverrier2016commentary] [Marr:I]. The synaptic row of Table 8.2 is therefore
this review's reading of those sources, not a reply its authors published.

**Table 8.2.** Readings of the engram-under-amnesia result.

| Position | Where the information is | Role of synaptic strength | Sources |
|---|---|---|---|
| Engram connectivity | Pattern of connections among engram cells | Retrieval | [@ryan2015engram; @ortegadesanluis2023engram] |
| Intracellular molecular | Inside cells | Accessibility, in the joint review | [@gallistel2021physical; @queenan2017research] |
| Complementary | Both | Accessibility | [@queenan2017research] |
| Synaptic plus intrinsic (the review's reading; passing engagements only) | Synaptically modified assemblies with intrinsic plasticity | Storage and expression | [@langille2018synaptic; @lisman2018memory; @titley2017neurocentric; @abraham2019plasticity] |
| Retrieval failure | Not addressed; amnesia read as a state-dependent retrieval deficit | Not addressed | [@gisquetverrier2016commentary] |

**The synaptic case.** Optogenetic long-term depression (LTD) of auditory inputs to the amygdala
inactivated a conditioned fear memory in rats, and optogenetic LTP reactivated it
[@nabavi2014engineering]; shrinking recently potentiated spines disrupted a new motor skill in
mice but not another task learned in the same region [@hayashitakagi2015labelling] [Marr:I].
Langille and Brown answer Trettenbrein's critiques: memories form in synaptically modified cell
assemblies, the synaptic theory "has not met its demise", and memory has synaptic and intrinsic
components [@langille2018synaptic; cf. @martin2000synaptic] [Marr:I]; others argue that intrinsic
excitability helps decide which cells join an engram [@titley2017neurocentric;
@lisman2018memory]. On turnover, Crick posed the problem of how memories outlast their molecules
and himself suggested that continual interaction among synaptic proteins could preserve a
modified state [@crick1984memory]; Lisman formalised a bistable kinase switch
[@lisman1985mechanism]; and the protein kinase PKMζ has been proposed as the molecule that keeps
potentiation going [@sacktor2017genetics]. That proposal met a published challenge. Two 2013 studies found normal
learning and memory in mice lacking PKMζ, and one also found normal hippocampal LTP; in it, ZIP,
the inhibitory peptide used in the earlier PKMζ erasure experiments, "still reverses LTP" in the
knockouts, "indicating that the effects of ZIP are independent of PKM-ζ" [@volk2013pkm], and in
the other, ZIP and a scrambled control inhibited PKMζ and two related isoforms with similar
constants in vitro [@lee2013prkcz] [Marr:I]. Other laboratories questioned ZIP's specificity: it
did not inhibit PKMζ in cultured cells or brain slices [@wuzhang2012cellular], it was
excitotoxic to cultured hippocampal neurons [@sadeh2015zeta], and infused into the hippocampus of
anaesthetised rats it reduced local field potentials about as much as lidocaine, "a serious confound in interpreting the
behavioral effects of ZIP" [@leblancq2016zip] [Marr:I]. The PKMζ camp's response is
compensation. In PKMζ-null mice the related atypical isoform PKCι/λ is persistently activated
during LTP maintenance; PKMζ antisense blocks late LTP and spatial long-term memory in
wild-type but not null mice, and a PKCι/λ antagonist does the reverse, so "persistent PKCι/λ activation
compensates for PKMζ loss in PKMζ-null mice" [@tsokas2016compensation]; on this account PKMζ is
"the principal PKC isoform that maintains LTP and long-term memory" under physiological
conditions, with compensating kinases behind it [@sacktor2017genetics] [Marr:I]. The 2024 study
belongs to this reply. It disrupted maintenance with two dimerization antagonists rather than
ZIP, showed that the continual interaction of PKMζ with its postsynaptic anchor KIBRA maintains
late-phase LTP and spatial memory, including one-month-old memory, "despite PKMζ turnover", and
reports that in knockouts compensating protein kinase C isoforms, which the antagonists do not
affect, maintain LTP and memory [@tsokas2024kibra] [Marr:I]. This review did not search for replies
by the knockout authors to the compensation account. The linking inference matters here: these are
implementational results about how synaptic potentiation is maintained, so they bear on the
associative view's synaptic store, not on Gallistel's computational claim about what kind of
quantity must be stored [Marr:C/I]. PKMζ–KIBRA maintenance is the synaptic camp's strongest answer to the turnover
argument, but it is the answer to a published challenge, not an uncontested result. The
synaptic side's own further difficulty is volatility: synaptic connections are "highly volatile" even
without learning, which "poses a fundamental challenge to the synaptic trace theory"
[@mongillo2017intrinsic] [Marr:I]. A network reply stores memories in a global component of
connectivity while synapses fluctuate [@susman2019stable] [Marr:A/I], but it stores attractor
patterns, not addressable values, so it answers volatility without answering Gallistel.

**Where the debate stands.** Langille and Gallistel set out the two conceptions: on the
associative view, synaptic change is "not symbolic" but provides "a blueprint for reinstating
symbolic patterns of neural activity"; on the computational view, memory resides in
intracellular molecular structures consistent with a read/write memory "functionally similar to
that in a computer". New research "has energized both sides" [@langille2020locating] [Marr:I].
Philosophers of science find "a real sense" in which the two models are rivals and "equally a
real sense" in which they can integrate, at epistemic cost [@colaco2023memory]. Gershman
proposes that synapses and intracellular molecules store different kinds of learned parameters
[@gershman2023molecular] [Marr:A/I]; his model is framed as probabilistic inference, a framing
outside this review's scope, and only the structural proposal is reported. The assessment is
symmetric. Engram studies have mostly tested binary or categorical content (fear or no fear, this context or
that), so none shows a physical variable whose value encodes a learned magnitude read by
downstream computation; Gallistel's position, for its part, has not met the engram programme's
standard of causal manipulation of a specific code [Marr:I].

*Open problem.* Can an engram be written with a *graded quantitative* content, such as a specific
CS–US interval, and is the written value carried by connectivity or by intracellular state?

## 8.5 Neural codes for roles, variables and concept tokens

**Thesis.** Human fMRI, human single neurons, monkey prefrontal recordings and human
magnetoencephalography (MEG) converge on variable-like codes that generalise across fillers,
formats or contexts, in several cases carried by separable populations or subspaces. The evidence
is correlational, conjunctive codes coexist with it, and causal tests of role–filler
independence are lacking. [Marr:A/I]

A neural code implements a variable if its role code generalises across fillers, its filler code
generalises across roles, and downstream computation reads it. Decoding studies establish the
first and sometimes the second, not the third: that an experimenter's classifier recovers a
variable does not show that the brain uses it, an inference from the correlational character
of decoding [Marr:A/I]. A device whose workings are known shows the analogous gap for tuning
curves: in a simulated microprocessor, five transistors strongly tuned to the luminance of
the most recently displayed pixel were known not to be directly related to the luminance of
the pixel to be written, so that their tuning was "not really insightful about their role",
and standard neuroscience analyses did not recover the known algorithm [@jonas2017could]
[Marr:A/I].

**Thematic roles.** In fMRI experiments using multivoxel pattern analysis, left mid-superior
temporal cortex (lmSTC) encoded "who did what to whom" in sentences, and role-specific patterns
were reported for agent and patient in neighbouring subregions: classifiers for the identity of
the agent and of the patient, trained on sentences with four verbs, generalised to sentences
with a withheld verb; in a post hoc analysis, role-neutral classifiers for noun identity were at
chance in those subregions, though only the patient subregion identified its role filler
significantly better than nouns role-neutrally, the agent subregions trending that way; and
surface subject and object were not encoded. The authors suggest these subregions
"may function like topographically defined data registers, encoding the fluctuating values of
abstract semantic variables" [@frankland2015architecture] [Marr:A/I]. The paper did not report a
test of whether one code generalises across roles (training on agents and testing on patients,
or the reverse), so it shows role-specific codes, not one filler code reused in different roles;
reading the patterns as registers is the authors' algorithmic interpretation of voxel data. A
third experiment in the supplementary material (41 participants) replicated the result within
the laboratory, with a selective patient subregion but weaker evidence for selectivity in the
agent subregion [@frankland2015architecture]; no replication by another laboratory was found
[Marr:A/I]. Encoding models later separated broad roles
shared across verbs in lmSTC, narrow noun–verb conjunctions in anterior-medial prefrontal cortex,
and pattern-separated events in a hippocampal subregion [@frankland2020two] [Marr:A/I]; the
authors frame the programme as a search for the brain's language of thought
[@frankland2020concepts]. A preprint reanalysis of the second experiment's data with
superposition models derived from tensor-product representations argues that the bindings are
distributed and non-orthogonal ("non-orthogonal, and therefore spatially overlapping"), unlike
the data registers of a computer, though the authors call the evidence on role selectivity
"equivocal" [@lalisse2021distributed] (preprint) [Marr:A/I]. It is exploratory and uncorrected,
with effects of about 1–2%; in its own role-swap cross-decoding, patients decoded with agent
patterns were not significant in any region, while agents decoded with patient patterns trended
in the patient region and were significant over all voxels [@lalisse2021distributed]
[Marr:A/I].

**Ranks and structural position.** In monkey lateral prefrontal cortex, cells coded object
identity (23%), rank order (44%) or both (30%), with identity and rank cells segregated ventrally
and dorsally [@ninokura2004integration]. Two-photon imaging showed that the prefrontal delay
state during sequence memory decomposes into subspaces "each storing the spatial location at a
given ordinal rank", generalising to novel sequences, with integration "at the collective level
rather than within single neurons" [@xie2022geometry] [Marr:A/I]: rank (role) bound to location
(filler) in population geometry. Human MEG replay after learning followed an abstract rule rather
than experienced order, and a code factorized into position and sequence identity preceded the
object code by about 50 ms [@liu2019human; cf. @kurthnelson2023replay] [Marr:A/I].

**Concept tokens and dynamic binding.** Some human medial temporal lobe (MTL) neurons respond to
strikingly different pictures of the same person or landmark, and sometimes to their written
names [@quiroga2005invariant], with invariance across modalities [@quianquiroga2009explicit]:
"concept cells" [@quianquiroga2012concept] [Marr:A/I]. They bind: MTL neurons expand their
selectivity to encode a newly learned person–place association within a few trials
[@ison2015rapid], and in a comparison task 33 of 61 concept neurons responded to non-preferred
stimuli whenever comparison with their preferred concept was required [@bausch2021concept]
[Marr:A/I]. The closest single-neuron analogue of role–filler independence comes from 3,109
neurons in 16 patients: largely separate stimulus (content) and context (comparison-question)
populations combined through co-firing, each generalising across the other's dimension, with
only 50 conjunctive neurons [@bausch2026distinct] [Marr:A/I]; reading this as role–filler
independence is this review's interpretation. Against invariance, "episode-specific" hippocampal neurons
in 30 participants coded the conjunction of an episode's elements rather than any one element
[@kolibius2023hippocampal]. The proposal that context-invariant concept cells are uniquely human
[@quianquiroga2026years] is a hypothesis, not a comparative finding [Marr:A]; Chapter 07
assesses other claims of human uniqueness.

**Number, rules and abstraction.** Distinct MTL neurons represented nonsymbolic or symbolic
number, not both [@kutter2018single], but arithmetic *rules* were coded notation-independently
[@kutter2022neuronal] [Marr:A/I]. In monkeys trained to associate shapes with numerosities, many
prefrontal but few parietal neurons responded after training to the shapes according to their
associated numerical value [@diester2007semantic] [Marr:A/I] (Chapter 04). Prefrontal activity in monkeys most often encoded an abstract
same/different rule applied to novel pictures [@wallis2001single], earliest and most strongly in
premotor cortex, then prefrontal cortex and striatum, rarely in inferotemporal cortex
[@muhammad2006comparison] [Marr:A/I]. Monkey prefrontal and hippocampal ensembles represent task
variables in a geometry that supports generalisation to untrained conditions
[@bernardi2020geometry], and of four human regions recorded only the hippocampus encoded several
task variables in a "disentangled" format, and only after inference was learned
[@courellis2024abstract] [Marr:A/I].

**Table 8.3.** Neural evidence for variable-like codes.

| Code | Population | Role | Filler | Separable? | Status |
|---|---|---|---|---|---|
| Thematic role [@frankland2015architecture; @frankland2020two] | Adults, fMRI | Agent, patient | Noun | Role-specific regional codes, with conjunctions; no cross-role test reported; overlap on preprint reanalysis | Internal replication (supplementary experiment) only; contested |
| Ordinal rank [@ninokura2004integration; @xie2022geometry] | Macaques | Rank | Object or location | Subspaces; conjunctive cells too | Single studies |
| Comparison context [@bausch2026distinct] | 16 patients | Question | Picture | Largely separate populations | Single study |
| Episode [@kolibius2023hippocampal] | 30 patients | None | Whole episode | No (conjunctive) | Single study |
| Arithmetic rule [@kutter2022neuronal] | Patients | Operation | Operands | Notation-independent | Single study |
| Abstract rule [@wallis2001single; @muhammad2006comparison] | Macaques | Same or different | Novel pictures | Rule independent of stimuli | Replicated within one laboratory |

**Challenges and responses.** First, the codes may be conjunctive rather than compositional
[@kolibius2023hippocampal; @frankland2020two; @lalisse2021distributed; @kutter2018single]. The
response is that conjunctive and independent codes may serve different functions (episodic
pattern separation as against generalisable roles) [@frankland2020two], that independent
populations binding by co-firing are documented [@bausch2026distinct], and that voxel overlap
does not rule out functional independence among populations [Marr:A/I]. Second, the
best-supported codes are geometric properties of populations [@bernardi2020geometry;
@courellis2024abstract; @xie2022geometry], which could be read as abstraction without symbols [Marr:A/I].
The symbolic response, that factorized subspaces *implement* variables, is permitted by the
evidence but not compelled by it. Kazanina and Poeppel's own proposal rests on single cell types
and remapping, not population geometry [@kazanina2023neural], and Frankland and Greene treat
map-like and sentence-like representations as distinct but complementary
[@frankland2020concepts]. Whether such codes are discrete is unsettled: rank subspaces index
discrete positions and disentangled variables range over discrete task states, but the vehicle is
continuous population activity (section 8.7). The symbolic theory is neutral between localist
tokens, such as sparse concept cells and Bowers's grandmother-like codes [@bowers2009biological],
and distributed ones [Marr:A/I].

*Open problem.* Does focal perturbation of the lmSTC agent subregion, or of a rank-specific
prefrontal subspace, change which filler is assigned to which role while leaving the filler
representation intact?

## 8.6 Implementational theories of binding and indirection

**Thesis.** At least six families of theory show how neural hardware could bind variables to
values. They divide on role–filler independence, the property the charter treats as
definitional, and none has been confirmed by a neural signature specific to it. Within the
charter's scope these are implementational theories of symbols, not alternatives to them
(charter §4.1). [Marr:A/I]

**Multiplicative binding.** In tensor-product representations (TPR), a binding is the outer
product of role and filler vectors, structures are sums of bindings, and exact unbinding is
possible when role vectors are linearly independent, at the cost of multiplicative growth in
dimension [@smolensky1990tensor] [Marr:A]; Smolensky and colleagues develop this into
"neurocompositional computing" [@smolensky2022neurocompositional]. Holographic reduced
representations (HRR) compress bindings by circular convolution into fixed-width vectors decoded
approximately with a clean-up memory [@plate1995holographic], and vector-symbolic architectures
(VSA) generalise this to algebras of binding, bundling and permutation [@kanerva2009hyperdimensional;
@kleyko2022vector], which Gayler argued answer Jackendoff's challenges to cognitive neuroscience
[@gayler2006vector; @jackendoff2002foundations] [Marr:A]. The Neural Engineering Framework
implements convolution binding in spiking neurons [@stewart2011neural; @eliasmith2013build]: Spaun,
a 2.5-million-neuron model, performs eight tasks from visual input to arm output
[@eliasmith2012large], and a network of similar size encodes the main lexical relations of WordNet
(over 100,000 terms) and builds recursively structured sentences, which its authors offer as an
answer to the objection that synchrony, "mesh" and conjunctive binding cannot scale to an adult
lexicon [@crawford2016biologically] [Marr:A/I].

**Binding in time.** LISA binds roles to fillers by synchrony of firing, with distributed units
for meaning and localist units for structure, and performs analogical access, mapping, inference
and schema induction; its capacity limits, the authors argue, also arise in human reasoning
[@hummel1997distributed; @hummel2003symbolic] [Marr:A/I]. DORA learns explicit predicates from
unstructured examples, using time to keep roles and fillers independent [@doumas2008theory], and
its extension generalises relational representations zero-shot between the video games Breakout
and Pong [@doumas2022theory] [Marr:A]. Run on sentences, the mechanism produces oscillatory
activation resembling cortical responses, offered as a link between structure-building and
cortical rhythms [@martin2017mechanism; @martin2020compositional] [Marr:A/I] (Chapter 02). The
proposed neural mapping for LISA involves prefrontal–posterior gamma and theta coherence and
inferior frontal inhibitory control [@knowlton2012neurocomputational] [Marr:I]. SHRUTI also binds
by synchrony [@shastri1993simple; cf. @vondermalsburg1999binding], and theta–gamma coupling is
hypothesised to code several items in order, one per gamma subcycle, most clearly for spatial
information in the hippocampus [@lisman2013theta] [Marr:I].

**Indirection, assemblies and blackboards.** In a prefrontal–basal ganglia model, one prefrontal
"stripe" holds a pointer that gates the contents of another, approximating variable binding and
generalising "substantially beyond its direct experience" [@kriete2013indirection; building on
@oreilly2006making; @rougier2005prefrontal] [Marr:A/I]. A recurrent network with an external
key–value memory, the emergent symbols binding network (ESBN), shows "nearly perfect
generalization of learned rules to novel entities" [@webb2021emergent], a principle its authors
call a "relational bottleneck" [@webb2024relational]; the differentiable neural computer, with
external addressable memory, solves graph and algorithmic tasks [@graves2016hybrid] [Marr:A].
In the assembly calculus, neural assemblies support project, associate and merge operations
realisable with random connectivity, Hebbian plasticity and inhibition, and are "in principle,
capable of carrying out arbitrary computations" [@papadimitriou2020brain]; a parser for English
has been built in it [@mitropolsky2021biologically] [Marr:A/I]. Neural blackboards bind by
temporarily linking word and structure assemblies through gating circuits, proposed as answers
to Jackendoff's "problem of 2" and related challenges and debated in open peer commentary
[@vandervelde2006neural; cf.
@hayworth2012dynamically] [Marr:A/I]. Marcus's algorithmic statement of the requirement is a set
of registers storing variable–instance bindings, implementable within or between cells, with
"instructions" defined over all register values [@marcus2001algebraic] [Marr:A].

**Table 8.4.** Families of implementational binding theory.

| Family | Binding operation | Role–filler independence | Demonstrated in models | Key sources |
|---|---|---|---|---|
| Tensor products | Outer product, superposed | Violated, on Martin and Doumas's argument | Exact unbinding with independent role vectors; dimension grows multiplicatively | [@smolensky1990tensor; @martin2020tensors] |
| HRR, VSA, semantic pointers | Circular convolution, fixed width | Multiplicative, so open to the same objection | Spiking implementation; WordNet-scale lexicon; Spaun | [@plate1995holographic; @crawford2016biologically; @eliasmith2012large] |
| Synchrony (LISA, DORA, SHRUTI) | Co-firing in time | Preserved: role and filler units unchanged | Analogy, schema induction, predicate learning; inherent capacity limits | [@hummel1997distributed; @doumas2008theory; @shastri1993simple] |
| Indirection and gating | Pointer gates a separate store | Preserved: fillers held separately, bound by address | Generalisation to novel entities | [@kriete2013indirection; @webb2021emergent] |
| Assembly calculus | Project, associate, merge | Not addressed in the sources | Universal computation in principle; English parser | [@papadimitriou2020brain; @mitropolsky2021biologically] |
| Neural blackboards | Gated links between word and structure assemblies | Not addressed in the sources | Argued answers to Jackendoff's binding challenges | [@vandervelde2006neural] |

**The independence dispute.** Synchrony and indirection keep role and filler representations
unchanged when bound; multiplicative binding creates a vector whose similarity is inherited from
the filler. Martin and Doumas show by simulation and two behavioural experiments that tensor
products violate variable-value independence while human judgments of pairs sharing a predicate
(*fuzzy cactus*, *fuzzy penguin*) do not [@martin2020tensors] [Marr:A], and Hummel argues that
dynamic role–filler binding, not conjunctive coding, "is necessary to get symbolic processing out
of a neural computing architecture" [@hummel2011getting] [Marr:A]. On the other side, the preprint tensor
reanalysis of section 8.5, which does not engage Martin and Doumas, decodes the fMRI role data
better than a localist model, in exploratory, uncorrected tests whose authors call the
role-selectivity evidence "equivocal" [@lalisse2021distributed]. Indirection and key–value schemes are
closest to Gallistel's architecture and to the separate-population result of
[@bausch2026distinct] [Marr:A/I]. Against synchrony, Shadlen and Movshon argued that the evidence
for binding by synchrony is weak and the hypothesis faces computational problems
[@shadlen1999synchrony] [Marr:I]; proponents point to oscillatory signatures and theta–gamma
coupling [@martin2017mechanism; @lisman2013theta], but no direct test of phase-coded role–filler
binding in neurons has been reported.

**A capacity signature.** Halford, Wilson and Phillips define processing capacity by relational
complexity, the number of arguments processed in parallel, with a soft adult limit of one
quaternary relation [@halford1998processing] [Marr:C/A]; adults' interpretation of statistical
interactions declined from three-way to four-way and was at chance for five-way
[@halford2005variables] [Marr:A]; item limits and relational limits may share a basis in the
limited ability to form bindings [@halford2007separating] [Marr:A]; and prefrontal patients show a
selective deficit in integrating relations [@waltz1999system], whose complexity parametrically
recruits anterior left prefrontal cortex [@kroger2002recruitment] [Marr:I]. A small limit on
parallel bindings is what phase-slot binding predicts, but it is equally consistent with
indirection through a few pointer stores; the link is this review's inference, not a
demonstrated mechanism [Marr:A/I].

*Open problem.* Do separate content and context populations in human MTL show, at the neural
level, the variable-value independence that synchrony predicts and tensor products violate?

## 8.7 The hippocampal-entorhinal path integrator as an implemented calculator

**Thesis.** The mammalian hippocampal-entorhinal system is the clearest case in which neural
populations coding the variables of a known computation have been identified. The position
code has been causally tested against path-integration behaviour, and the heading code as a
necessary input to the position code. It is a register-like *state* code updated online, not the
long-term addressable store Gallistel requires, and its grid component, for movement on open
surfaces, is the closest known neural magnitude code to digit structure; how the grid code is
generated, and whether it stays periodic in three dimensions, are contested. [Marr:A/I]

**Registers.** Path integration maintains a position estimate by integrating heading and
distance (Chapter 03) [Marr:C]. Calling a neural population a *register* for one of these
variables is an algorithmic reading of implementational data. It is licensed if the population's
state tracks that variable independently of the others, is updated as the computation requires, and its
disruption impairs the computation [Marr:A/I]. Some hippocampal units in freely moving rats fired
solely or maximally when the animal was in one part of a platform facing one direction, the first place
cells [@okeefe1971hippocampus] [Marr:I]; on this basis O'Keefe and Nadel proposed the
hippocampus as an allocentric cognitive map [@okeefe1978hippocampus] [Marr:A/I]. About 26% of rat
postsubicular neurons are head-direction cells,
firing by head azimuth independently of location [@taube1990head] [Marr:I], and head-direction
population activity lies on a one-dimensional ring invariant across waking and REM sleep, the
signature of an internally organised ring attractor [@peyrache2015internally;
@chaudhuri2019intrinsic] [Marr:A/I]. Medial entorhinal grid cells fire at the vertices of a
triangular lattice, persisting when landmarks are removed, "suggesting that grid cells may be
part of a generalized, path-integration-based map" [@hafting2005microstructure] [Marr:I];
continuous attractor models driven by velocity and heading integrate accurately over roughly
10 to 100 m and so need periodic resetting [@mcnaughton2006path; @burak2009accurate] [Marr:A];
and each module's population activity lies on a torus preserved across environments and sleep
[@yoon2013specific; @gardner2022toroidal] [Marr:A/I]. Objects and goals are vectors: mouse medial
entorhinal cells fire at a fixed distance and direction from any object, whatever its identity
[@hoydal2019objectvector], an object-vector cell being a relation with the object as a variable
filler; bat CA1 cells encode goal direction and distance [@sarel2017vectorial]; and in rats the
population vector field of directionally polarised CA1 place fields converged on the goal
[@ormond2022hippocampal] [Marr:A/I]. An algorithm
for computing goal vectors from grid codes exists [@bush2015using] [Marr:A], but no such read-out
during navigation has been shown.

**Causal tests.** Removing NMDA receptors from the retrohippocampal region disrupted grid firing
and impaired path integration in mice while sparing other spatial cells [@gil2018impaired]
[Marr:I/C], a single study convergent with lesion data. The step from this implementational manipulation to a computational conclusion rests
on double selectivity: one code removed, one computation impaired, other codes intact, which
licenses the inference that the grid code carries a variable of path integration. Medial but not
lateral entorhinal lesions impaired rat path integration [@vancauter2013distinct], and entorhinal
or parietal lesions made homing on a circular platform inaccurate [@parron2004evidence] [Marr:I].
Anterior thalamic inactivation disrupted both head-direction and grid signals
[@winter2015disruption] [Marr:I]: the heading input is necessary for the grid code, as
path-integration models require, but this is a test at the neural level, not of homing
behaviour.

**How the grid is generated: the bat theta exchange.** Grid cells in crawling bats were recorded
without continuous theta oscillations and with almost no theta modulation of spiking; the authors
presented this as strong evidence against oscillatory-interference models, which propose that
interference between somatic and dendritic theta-band oscillations in single neurons turns a
temporal oscillation into a spatially periodic grid, the rival class being network models based
on attractor dynamics [@yartsev2011grid] [Marr:I]. The conclusion was contested in print. Barry,
Bush, O'Keefe and Burgess argued that the bat data "may be consistent with these models, with the
apparent lack of theta rhythmicity reflecting slow movement speeds and low firing rates"
[@barry2012models]; Yartsev, Witter and Ulanovsky replied that the comment's rat comparison set
was biased (only 58% of its grid cells theta-modulated, analysed during near-immobility), that
the bat data "have adequate statistical power to detect theta rhythmicity—if it was present", and
that the comment ignored their disproof of "second generation" models, and upheld their
interpretation [@yartsev2012reply] [Marr:I]. Both items are known here only from their abstracts,
the full texts being closed. Later work tested the comment's explanations without settling the
exchange. *Slow movement.* In flight, which sped movement up almost two orders of magnitude
relative to crawling and raised firing rates, only 2 of 55 bat hippocampal place cells (3.6%) were
theta-modulated, no more than chance at the population level, which the authors judged
"incongruent with dual-oscillatory models" [@yartsev2013representation]; none
of 125 medial entorhinal cells recorded in flight, grid cells included, reached the threshold for
theta modulation [@ginosar2021locally]; and only 9% of 2,472 flights showed detectable
hippocampal field-potential theta, whose authors conclude that "even during flight, continuous
theta oscillations are absent in the bat hippocampus" [@forli2025replay] [Marr:I]. *Low firing
rates and a slower rhythm.* A methods study showed that autocorrelogram measures of rhythmicity
are biased by firing rate and suggested that the bat recordings may have lacked the data to test
rhythmicity robustly, although its more sensitive method also found none in bat grid cells
[@climer2015examination]. Whole-cell recordings found no theta-frequency membrane resonance in
bat entorhinal neurons, which their authors read as a different grid mechanism in bats or no
theta contribution to grid firing in either species [@heys2013bat]; a later study describes this
work and a follow-up as showing resonance at a lower 1.6 to 3.0 Hz, the basis of the objection
that the bat rhythm may simply be slower [@eliav2018nonoscillatory] [Marr:I]. That study answered
both objections: none of 166 bat cells, including 44 high-rate CA1 interneurons and 25 grid cells
recorded while crawling, was significantly rhythmic anywhere from 1 to 20 Hz by both of two
methods, against 67% of rat medial entorhinal cells; the high-rate test rests on hippocampal
interneurons, not entorhinal cells [@eliav2018nonoscillatory] [Marr:I]. *Phase coding without
oscillation.* In the same study bat spikes locked to non-rhythmic field-potential fluctuations
(44% of CA1 principal cells, 20% of grid cells), with phase precession in 23% of CA1 place cells
and, in entorhinal cortex, only in examples; these fractions are lower than in rodent CA1, and all
phase analyses used crawling data. The authors read spike phase as a position code carried by a
non-rhythmic vehicle and conclude that the absence of rhythmicity "strongly argues against
classical 'oscillatory interference models' of grid cells", granting that "some non-classical
versions of the model may be compatible" but at the price of "non-trivial assumptions"
[@eliav2018nonoscillatory] [Marr:I/A]. *The modellers' response.* Oscillatory-interference and
related modellers replied that their models do not need theta: grids of the same scale form with a
1.5 Hz baseline in a hybrid interference–attractor model [@bush2014hybrid]; a rebound-spiking model
generates grid-like patterns across a range of resonance frequencies, including the low ones found
in bats [@hasselmo2014grid]; interference models "do not require theta oscillations"
[@orchard2015oscillatorinterference]; a nonoscillatory model of 3D grid cells shares many of their
features [@horiuchi2015grid]; phase coding may occur against a highly irregular baseline (an
abstract-level claim) [@bush2019neural]; and in simulation grid-cell phase precession survives an
arrhythmic baseline [@bush2020advantages] [Marr:I/A]. In those simulations the grid pattern is
imposed, not generated, and the paper describes the 2018 grid-cell phase code as coming from
flying bats, whereas those cells were recorded while crawling [@bush2020advantages;
@eliav2018nonoscillatory]. In flight, 37% of hippocampal place cells lock to the wing-beat cycle of
about 8 Hz, 45% of these with phase precession relative to it, and decoded position sweeps ahead
of the bat [@forli2025replay], which Bush and Burgess, two of the comment's authors, read as
theta-like phase coding resembling rodent data [@bush2025neural]; these are place cells, not grid
cells, and the sources do not explain why the 2013 and 2025 flight recordings differ [Marr:I]. In
head-fixed monkeys exploring images, 13 of 23 entorhinal grid cells (fields in visual space) were
theta-modulated, locked to theta that came in intermittent bouts, and the authors conclude that
oscillation-based models "will need to be adapted" [@killian2012map]; marmoset hippocampal theta
also came in short bouts, not consistently coupled to place-cell activity, and no grid cells were
recorded [@courellis2019spatial] [Marr:I]. The later evidence therefore counts against classical,
theta-based interference models; the revised, theta-independent class is not refuted, the
original authors' group grants that it "may be compatible", and no source read decides which
mechanism generates the grid code, so the exchange stays contested [Marr:I]. On this review's
inference, not a claim of either side, both model classes are implementational proposals for the
same periodic code, so the dispute bears on the mechanism that generates the code, not on its
format [Marr:A/I].

**Challenges and responses.** In complete darkness, mouse grid cells lose periodicity even with
head-direction signals largely preserved [@chen2016absence], and grid scale rescales with the
environment [@barry2007experiencedependent] [Marr:I]. The response is that the integrator is
expected to need resetting [@burak2009accurate] and that cell-pair relations and toroidal
structure survive field deformation and sleep [@yoon2013specific; @gardner2022toroidal], so
integrator and calibration are separable; species differences remain unresolved [Marr:A/I]. The
necessity of the hippocampus proper is contested: hippocampectomised rats homed by path
integration in one study [@alyan1999hippocampectomized] and were impaired in another
[@maaswinkel1999hippocampectomized]; patients with hippocampal or entorhinal lesions integrated
blindfolded paths of up to 15 m normally [@shrager2008neural], although in parallel studies
patients matched controls only on direct paths completed within 20 s, which the authors
attribute to working memory, while hippocampal rats were impaired even on paths shorter than
1 m [@kim2013contrasting] [Marr:I]. Birds have hippocampal place cells, strongly in food-caching
species [@payne2021neural], head-direction cells [@benyishay2021directional], and an
entorhinal-like region with grid-like cells in chickadees [@applegate2023entorhinallike], but no
avian recording or causal test during path integration exists [Marr:I]. Finally, Kazanina and
Poeppel argue that critical ingredients for a predicate-calculus-style language of thought are
demonstrated in the rodent navigation system: border, object and boundary-vector cells implement
one-place predicates such as BOUNDARY(X) with role–filler independence, place-by-direction cells
show dynamic conjunction, and remapping reuses cells across contexts, leaving variables,
quantifiers, multiplace predicates and the type–token distinction outstanding
[@kazanina2023neural] [Marr:A/I]. A commentary gives four arguments that spatial cells are the
wrong kind of ingredient [@vanbree2024neural]; the dispute concerns the link from tuned cells to
predicates, and is open [Marr:A/I].

**An associationist target.** Networks trained on simulated path integration developed grid-like
units [@banino2018vectorbased; @cueva2018emergence], read as showing that grids follow from the
task. Large architectural and hyperparameter sweeps challenge this reading: the results "may be
more strongly driven by particular, non-fundamental, and post-hoc implementation choices" than by
properties of the circuit or the loss function, so such models need substantial added inductive
bias [@schaeffer2022free]
[Marr:A]. Sorscher and colleagues maintain that grids arise under simple, biologically plausible
constraints [@sorscher2023unified]; it is not a reply (their earlier model is among those
re-examined), and on either view grids need constraints beyond the task [Marr:A].

**Format, value and vehicle.** Claims about format are algorithmic and claims about cells and
modules implementational; what links them is which state differences downstream operations are
sensitive to [Marr:A/I]. Three things can be discrete, labelled as in Chapters 00, 03 and 05:
*variables* (D1: a finite set of registers with distinct roles), *values* (D2: each register
takes one of finitely many differentiated values, Goodman's syntactic disjointness and finite
differentiation for notational schemes [@goodman1968languages]) and *vehicles* (D3: countable
cells, columns, modules). D1 and D2 concern format [Marr:A]; D3 concerns implementation [Marr:I]
and by itself settles nothing about format. Lewis distinguishes analog representation by primitive magnitudes from digital
representation by differentiated multi-digit magnitudes [@lewis1971analog], and Maley argues that
analog/digital is not continuous/discrete [@maley2011analog] [Marr:A]. The head-direction ring is
a discrete variable with an analog value (D1 without D2). Grid cells, by contrast, form a few modules with
distinct scales that can respond independently to environmental change, a "discrete topography"
unlike graded sensory maps [@stensola2012entorhinal] [Marr:I]; coding economy predicts module
scale ratios of 1.4 to 1.7 for realistic neurons, matching measurement [@wei2015principle]
[Marr:I/A]; and the multi-module population is "fully combinatorial in capacity"
[@fiete2008grid] and an "error-correcting code for analog variables" [@sreenivasan2011grid]
[Marr:A]. Provided that downstream operations read the modules separately, as the residue-code
analyses assume, it is multi-digit in Lewis's terms, each digit a continuous phase: an
analog-valued, digit-structured code, of the combinatorial kind Gallistel prefers to a rate code
[@gallistel2017coding]. Because it achieves error correction, the usual reason for wanting
discrete values, without discrete values, it weakens the case for making discrete values (D2)
necessary for symbolhood (Chapter 13) [Marr:C/A]. This format analysis is this review's synthesis
from the cited sources, and whether downstream readers decode the grid code module by module is
untested. It also rests on recordings from animals moving on surfaces. In flying bats, 3D grid
cells had a characteristic distance between neighbouring fields "but lacked any global lattice
arrangement", and the authors "suggest that global spatial periodicity is not central to the
function of grid cells" [@ginosar2021locally]; in rats foraging in a cubic lattice, grid fields
were irregularly arranged, even when only fields on the lattice's floor were considered, and the
authors conclude that "grids may not need to be regular to support spatial computations"
[@grieves2021irregular] [Marr:I]. A combinatorial-code model published before these studies
proposes that the fields of flying bats and climbing rats can be generated by combining classical
two-dimensional modules through random projections, a qualitative match to some reported
properties, not a reply [@klukas2020efficient] [Marr:A], and a preprint, not peer reviewed,
reports periodic firing and toroidal ensemble structure in three flying bats when firing is
analysed on the flight's plane of motion [@qi2026twodimensional] [Marr:I]. The linking inference
is that the arrangement of firing fields (I) shows the format of the position code (A): a global
lattice supports the periodic, digit-structured reading, and local order alone does not. The
digit-structured reading therefore holds, if at all, for movement on open surfaces; whether it
extends to three dimensions is contested [Marr:A/I]. Two limits matter for
Gallistel's argument: the grid code holds the animal's *current* state, updated online, not
records written once and read much later, and its vehicle is continuous attractor activity, not
the medium he predicts for long-term storage.

**Table 8.5.** Variables of vector navigation and their candidate registers.

| Variable [Marr:C] | Register [Marr:I] | Format [Marr:A] | Causal evidence |
|---|---|---|---|
| Heading | Head-direction cells [@taube1990head] | Ring attractor [@chaudhuri2019intrinsic] | Anterior thalamic inactivation disrupts the grid code, a neural-level test [@winter2015disruption] |
| Position | Grid modules [@stensola2012entorhinal] | Phase on a torus per module [@gardner2022toroidal], on surfaces; global periodicity in 3D contested [@ginosar2021locally; @grieves2021irregular; preprint: @qi2026twodimensional] | Grid disruption [@gil2018impaired]; entorhinal lesions [@vancauter2013distinct] |
| Object relation | Object-vector cells [@hoydal2019objectvector] | Distance and direction from any object | None |
| Goal | Goal-vector cells [@sarel2017vectorial] | Vector to goal | None |

*Open problem.* Does a module-specific optogenetic phase shift move decoded position, and homing
error, by the amount a module-by-module read-out predicts? And do bat grid cells, recorded in
flight, lock to the wing-beat cycle and show the speed-proportional frequency difference that
theta-independent interference models are argued to require [@eliav2018nonoscillatory]?

## 8.8 Content-independent indexes: barcodes and object files as candidate addresses

**Thesis.** An address is a token that identifies a stored record independently of its content.
The two best neural candidates, chickadee cache barcodes and object-file pointers, meet the first
of Gallistel's three demands, unique content-independent identifiers; neither has been shown to
support retrieval keyed by the identifier, or indirection. [Marr:A/I]

**Three demands.** Gallistel's addressable memory requires unique addresses, retrieval of content
given an address, and read/write operations including indirection, storing an address as the
content of another record [@gallistel2009memory] [Marr:A]. The neural tradition has architectures
of the same shape. Hippocampal indexing theory treats the hippocampus as storing an index to the
neocortical patterns of an episode [@teyler1986hippocampal; @teyler2007hippocampal] [Marr:A/I].
Key–value memory separates retrieval keys from stored values, optimised respectively for
discriminability and fidelity, and has candidate biological implementations
[@gershman2025keyvalue] [Marr:A/I]; this is related to Gallistel's move, though not presented as a
response to him. Chaudhuri and Fiete evaluate candidate biological substrates against the
requirements a memory system must satisfy [@chaudhuri2016computational] [Marr:A/I].

**Chickadee barcodes.** During caching, black-capped chickadee hippocampal neurons fired in very
sparse, transient, barcode-like population patterns, each uniquely representing one caching
event and reactivated when that cache was retrieved; barcodes co-occurred with place-cell
activity but were uncorrelated even for nearby caches with similar place codes, and the authors
compare them to hash codes [@chettih2024barcoding] [Marr:A/I]. Chickadee place cells also fire
when the bird gazes at a distant location [@payne2025remote], so a location's code can be
active while the bird is elsewhere [Marr:A/I]. Clark's nutcrackers recover caches above chance after intervals of 11 to 285 days
[@balda1992longterm] [Marr:C] (Chapter 03), the timescale an index for caches would have to
survive.
Against the three demands, barcodes supply the first: a unique identifier created at write time,
independent of content similarity, which is what a similarity-based associative store lacks and
which answers the interference problem Gallistel raises [Marr:A]. The second is only partly met,
because reactivation at the cache site appears cued by place, that is by content, not by the
barcode used as a key. The third, indirection, is untested, as is persistence over the timescale
of cache memory. The substrate, sparse population activity, says nothing directly about where the
record is stored, so barcodes support the algorithmic demand and leave the implementational
dispute of sections 8.2 to 8.4 open [Marr:A/I]. This assessment is this review's inference. The
authors propose that recall reactivates barcodes and liken them to hash codes that assign unique
identifiers to events, but they do not test retrieval keyed by a barcode.

**Object files as variables.** Object files and FINSTs ("fingers of instantiation") are discrete
indexes that track individuals by spatiotemporal continuity, with features bound to each file
[@kahneman1992reviewing; @pylyshyn1989role; @pylyshyn2001visual; @scholl2001objects] [Marr:A]
(Chapter 05). In infants, in studies from one research group, the index survives the loss of its features. Six-month-olds who saw a
disc and a triangle hidden behind separate screens did not notice when the first-hidden object
changed shape but were surprised when it vanished; at this age infants track up to three hidden
objects but remember the features of one [@kibbe2011infants; cf. @kaldy2005memory] [Marr:A].
Nine-month-olds' shape memory fails for one of three hidden objects but not one of two, and Kibbe
and Leslie conclude that infant working memory "supports a small number of featureless object
representations that index the current locations of objects" [@kibbe2013object]; six-month-olds
can keep an object's categorical identity while losing its perceptual identity
[@kibbe2019conceptually] [Marr:A]. On this evidence an object file is a variable: a token that
persists while its values are bound, changed or lost, with indexing cheap and binding costly
[Marr:A]. In the terms of section 8.7, persistence of an index after its features are lost is
D1 evidence, a discrete variable [Marr:A].

**Load signals.** In adults, inferior intraparietal sulcus (IPS) activity is fixed at about four
objects regardless of complexity, while superior IPS and lateral occipital complex track a number
that falls with complexity [@xu2006dissociable], the basis of a "neural object-file theory"
[@xu2009selecting] [Marr:I]. The contralateral delay activity (CDA), a lateralised event-related
potential, rises with the number of objects held to an asymptote that predicts individual
capacity [@vogel2004neural; cf. @todd2004capacity] [Marr:I]. Multivariate EEG tracks the number
of individuated items, predicts capacity, and generalises across the type and number of features
per item, which Thyer and colleagues take as a capacity-limited, content-independent pointer
system [@thyer2022storage] [Marr:A/I]. The linking inference is that a load signal invariant to
content but sensitive to the number of individuals is what bare pointers predict. Splitting
objects into independently moving parts invalidates stored pointers even when the relevant
feature is untouched [@balaban2019neural], and CDA indexes storage distinct from spatial
attention [@hakim2019dissecting] [Marr:A/I]. Comparatively, monkey prefrontal and parietal recordings show
independent hemifield capacities with shared resources within a hemifield, "discrete, slot-like
resources, each containing limited pools of neural information" [@buschman2011neural]; two crows
tested behaviourally had a capacity of about four with largely independent hemifields
[@balakhonov2017crows], and crow nidopallium caudolaterale shows load effects "virtually identical" to monkey prefrontal
cortex [@hahn2021working] [Marr:A/I]. Infant temporal gamma-band EEG rises during occlusion
[@kaufman2003representing], only for disappearances consistent with continued existence
[@kaufman2005oscillatory], and more for two objects than one [@leung2016oscillatory] [Marr:I].

**Is the index discrete?** Observers shown more than a few objects stored a subset at high
resolution and "no information about the others" [@zhang2008discrete]; memories "terminate
suddenly and completely" [@zhang2009sudden]; change-detection receiver-operating characteristics
have slope 1, the mark of all-or-none representation [@rouder2008assessment]; whole-report errors
for about three of six items fit a guessing model and match self-reported guesses
[@adam2017clear]; a stimulus for which guesses form a banded pattern that low-precision memories
cannot produce confirmed guessing [@ngiam2023distinguishing]; capacity is constant across
object complexity once sample–test similarity is controlled [@awh2007visual]; a discrete-capacity
model fits better than a variable-precision model once stimulus-specific precision is modelled
[@pratte2017accounting]; and CDA tracks object number regardless of feature number
[@luria2011shape], although behaviourally both feature load and object number constrain capacity
[@hardman2015remembering] [Marr:A/I]. The honesty clause requires the challenge. Continuous-resource theorists hold that
precision falls with load across all items [@bays2008dynamic; @ma2014changing], that apparent
guesses are very-low-precision memories [@vandenberg2012variability], or that memory strength is
unitary once similarity is scaled [@schurgin2020psychophysical]; capacity estimates confound
criterion with memory [@williams2022count]; monkey change-detection data led Elmore and
colleagues to a continuous-resource view [@elmore2011visual]; multiple-object tracking capacity
varies with speed from one to eight targets [@alvarez2007objects]; and independent colour and orientation errors in
six-item arrays are, for Bays and colleagues, inconsistent with an object limit
[@bays2011storage] [Marr:A]. The slot reply rests on guessing signatures low precision cannot
mimic [@adam2017clear; @ngiam2023distinguishing] and on neural data supporting a hybrid of
discrete slots with divisible resources [@buschman2011neural] and a content-independent pointer
count [@thyer2022storage] [Marr:A/I]. The strong slot claim that an object's features are stored at no
extra cost [@luck1997capacity] did not replicate for features from the same dimension
[@wheeler2002binding; @olson2002visual], and the slot camp now separates the number of objects
indexed from the features stored per object [@luria2011shape; @awh2007visual]. For this chapter
the hybrid is the important reading: symbols require
discrete *indexes*, not slot-based storage of *content*, and the evidence favours the former more
strongly [Marr:A]. Stated with the labels of section 8.7: persistence of an index after its
features are lost is D1 evidence (a discrete variable); a ratio-independent limit of about
three items in infants (Chapter 05), and a limit of about four in adults, with all-or-none loss
above it, is D2
evidence for the *set* of indexes, which takes one of a few states, and it is this D2 reading
that the continuous-resource accounts contest [@bays2008dynamic; @vandenberg2012variability;
@schurgin2020psychophysical] and the slot reply defends [@adam2017clear;
@ngiam2023distinguishing]; the features bound to an index may be graded; and no D3 (vehicle)
claim is made, since the load signals do not identify countable physical carriers for the
indexes. Reading the limit as D2 for the set of indexes is this review's linking inference
[Marr:A]. Two cautions remain: the infant index-without-features paradigm has not been
replicated outside the Leslie and Kibbe laboratories, and transient induced gamma in adult scalp
EEG tracks miniature saccades [@yuvalgreenberg2008transient], which counsels caution about the
one-group infant gamma results though it does not refute their occlusion-specific pattern
[Marr:I].

**Table 8.6.** Candidate addressable-memory mechanisms against Gallistel's demands.

| Candidate | Unique content-independent identifier | Retrieval keyed by identifier | Indirection | Durable | Status |
|---|---|---|---|---|---|
| Cache barcodes [@chettih2024barcoding] | Yes | Partial: reactivated at retrieval, apparently place-cued | Untested | Untested | Single study |
| Object-file pointers [@thyer2022storage; @kibbe2013object] | Yes | Proposed: features bound to and updated within the file [@kahneman1992reviewing] | Untested | No (working memory) | Replicated signals; infant paradigm from one research group |
| Hippocampal index [@teyler2007hippocampal] | Proposed | Proposed | Not proposed | Proposed (episodic memory) | Theory |
| Key–value memory [@gershman2025keyvalue] | Keys distinct from values | By key | Not addressed | Not addressed | Review and models |
| Purkinje engram [@gallistel2022quantitative] | Not applicable | Read by input volley | No | Not reported | Replicated within one research network; granule-cell contribution unresolved [@raymond2018computational] |

*Open problem.* Do cache barcodes persist across days, and does reactivating one bias search to
its cache? Do content-independent pointer signals appear in infants, monkeys and crows and
saturate at their behavioural capacity limits?

## 8.9 Linking hypotheses and the granularity mismatch

**Thesis.** The units of symbolic theory and of neurobiology do not yet align. The symbolic
camp's behaviour-first stance is defensible and cuts both ways: it licenses computational demands
such as readable stored quantities, but implementational findings cannot confirm algorithmic
claims without a linking hypothesis at matched grain. [Marr:C/A/I]

Poeppel and Embick name the *granularity mismatch problem*, that linguistics and neuroscience
work with objects of different grain, and the *ontological incommensurability problem*, that
linguistic primitives do not reduce to neuroscience's units [@poeppel2005defining] [Marr:A/I].
Embick and Poeppel distinguish *correlational* connections (neural computation correlated with a
computational/representational theory), *integrated* ones (neural data decide between such
theories) and *explanatory* ones (neural properties explain why the theory is as it is)
[@embick2015towards]; Poeppel separates the "maps problem" of where things happen from
the "mapping problem" of aligning primitives [@poeppel2012maps] [Marr:A/I]. Krakauer and
colleagues argue that behavioural analysis "is best suited for discovering component processes
and their underlying algorithms" and that "in most cases" implementation "is best investigated
after such behavioral work" [@krakauer2017neuroscience] [Marr:C/A/I]. Standard analyses applied to
a microprocessor whose algorithm is known did not recover the algorithm
[@jonas2017could] [Marr:A/I].

By these standards most evidence in this chapter is correlational. The role, rank and concept
codes of section 8.5 correlate neural states with algorithmic variables; the engram experiments
are causal but at the grain of whole memories; the Purkinje engram is causal at the grain of a
single value, but its storing state is unknown. The binding dispute of section 8.6 is where neural
data could become *integrated*, choosing between synchrony, multiplicative and indirection
binding. The grid code offers the tightest link of any case here, since coding theory explains its module ratios,
capacity and error correction [@wei2015principle; @fiete2008grid; @sreenivasan2011grid]; but the
explanation runs from computation to mechanism, the reverse of Embick and Poeppel's *explanatory*
direction, in which neural properties explain why a computational theory is as it is
[Marr:A/I]. The formal-isomorphism method [@piantadosi2024formalising] is the strongest bridge
from the computational level, because it derives the structure a vehicle must have from behaviour
alone. Marcus, Marblestone and Dean argue against one canonical cortical computation and for
heterogeneous elementary computations, with variable binding in particular circuits
[@marcus2014atoms]; large unified models instead seek one architecture for many tasks
[@eliasmith2012large] [Marr:A/I]. The camp is also divided on how far neural data can constrain
symbolic theory: behaviour-first and formal-isomorphism positions give behaviour priority
[@krakauer2017neuroscience; @piantadosi2024formalising], whereas Kazanina and Poeppel hold that
the neural ingredients of a language of thought are already available [@kazanina2023neural], a
claim disputed in commentary [@vanbree2024neural] (section 8.7) [Marr:A/I].

*Open problem.* For path integration and aⁿbⁿ processing, which candidate substrates satisfy
the formal-isomorphism conditions together with the constraints of stability, density and
energetic cost?

## 8.10 What decisive implementational evidence would look like

**Thesis.** No experiment has yet met the bar. Decisive evidence would need a physical variable
whose state encodes a learned magnitude or bound filler and is read by more than one downstream
computation; causal write and rewrite tests that change the content expressed, not merely whether
a memory is expressed; and, for binding, causal evidence that role and filler codes are
independent and recombinable, all anchored in a behavioural decomposition at matched grain.
[Marr:A/I]

**Table 8.7.** Tests for decisive implementational evidence.

| Test | Requirement | Closest evidence | Missing | Marr |
|---|---|---|---|---|
| Read/write | Show how a number is written into and read from an engram [@gallistel2017coding] | Cell-intrinsic interval triggered by one volley and, on the authors' interpretation, read twice per trial [@johansson2014memory; @gallistel2022quantitative] | Identify the storing state; alter it to shift the interval | I |
| Content-specific write | Write a graded quantity artificially and recover it in behaviour | False memories and LTD/LTP switching for associative content [@ramirez2013creating; @nabavi2014engineering] | A quantitative value, to discriminate connectivity from intracellular storage [@queenan2017research] | I |
| Role–filler independence | Perturbing a role code reassigns fillers without degrading them | Codes generalising across fillers and roles [@frankland2020two; @bausch2026distinct; @xie2022geometry] | Any intervention; the variable-value signature tensor binding violates [@martin2020tensors] | A/I |
| Addressing | Retrieval keyed by a content-independent token; tokens stored as content | Barcodes and pointers [@chettih2024barcoding; @thyer2022storage] | Key-driven retrieval, persistence, indirection | A/I |
| Formal isomorphism | Derive the vehicle's algebraic structure from behaviour; find a stable, dense, cheap substrate [@piantadosi2024formalising] | Combinatorial grid codes for 2D position [@fiete2008grid]; polynucleotide proposals [@gallistel2018finding] | A long-term store with that structure | C/I |
| Matched grain | Behavioural decomposition and matched primitives [@krakauer2017neuroscience; @embick2015towards] | Path integration with grid disruption [@gil2018impaired] | Equivalent decompositions for binding and storage | C/A/I |

Every test must resist the failure mode shown by the microprocessor study
[@jonas2017could]. Interventions that test whether a hypothesised high-level variable
mediates behaviour are the methodological bridge to causal abstraction, which applies the same
logic to artificial networks (Chapter 12) [Marr:A/I]. The Purkinje cell (storage), the rodent grid
system (registers) and the chickadee hippocampus (indexes) each offer one test; no preparation yet
offers a stored quantity, a bound role and an address together.

## Summary

- Implementational findings bear on symbolic theory only through linking hypotheses at matched
  grain; by Embick and Poeppel's taxonomy most evidence reviewed here is correlational, and the
  formal-isomorphism method is the strongest bridge from behaviour to the structure a vehicle
  must have [Marr:C/A/I].
- Gallistel's argument has three separable parts: that learned quantities are stored as readable
  symbols is well supported behaviourally [Marr:C]; that associative synaptic weights cannot be those symbols
  rests on coding arguments and dissociations, not proof [Marr:I]; that the symbols are
  intracellular molecules is the least supported [Marr:I]. Of Dayan's critical review only the
  opening paragraph could be checked; its separation objection is known through an encyclopedia's
  report, and the response from Gallistel's writings is that the argument concerns what is
  stored, not whether synapses or networks express it [Marr:A/I].
- The best evidence for a stored, readable quantity is the cell-intrinsic Purkinje interval
  engram; it is replicated only within one network, no independent replication or dedicated
  critique was located, independent laboratories treat the contribution of granule-cell network
  timing as unresolved, the location of mGluR7 on Purkinje cells is disputed, and its storing
  state, possibly receptor, channel or synaptic state rather than nucleic acid, is unidentified;
  the Lund group's case against network timing rests on its own mossy-fibre and model results
  [Marr:I]. The *Aplysia* RNA transfer is unreplicated, and peer-reviewed comments read it as
  nociceptive sensitization or question when the RNA was taken; the authors' side offers
  circular RNA as an answer to degradation, and no reply to the nociceptive reading was located
  [Marr:I].
- Engram studies causally establish that tagged ensembles suffice to express specific memories,
  and that synaptic potentiation and depression can switch such
  memories off and on; one pivotal experiment dissociates retrieval from synaptic potentiation,
  a result the synaptic camp has engaged only in passing, but the programme has mostly tested
  categorical content, so connectivity and molecular storage remain undiscriminated [Marr:I].
- The synaptic answer to protein turnover, PKMζ–KIBRA maintenance, replies to a published
  challenge: PKMζ knockouts showed normal memory and the specificity of the inhibitor ZIP was
  challenged, and the PKMζ camp answers that other atypical kinases compensate in the knockouts
  [Marr:I]. The dispute bears on the synaptic store, not on what kind of quantity must be stored
  [Marr:C/I].
- Neural codes for roles, ranks, contexts, rules and invariant concepts generalise across fillers,
  sometimes in separable populations or subspaces; conjunctive codes coexist, and the evidence is
  correlational. The thematic-role codes are role-specific, with no reported test of one filler
  code across roles, and a preprint reanalysis reads them as distributed [Marr:A/I].
- Binding theories divide on role–filler independence: synchrony and indirection preserve it, tensor binding violates it on Martin and Doumas's argument, and no family has a
  specific neural signature [Marr:A/I].
- The hippocampal-entorhinal system holds registers for path integration, with position causally
  tested against behaviour and heading as a necessary input to the position code; on the
  untested assumption of module-by-module read-out, its grid code is, for movement on open surfaces,
  an analog-valued, digit-structured, error-correcting code for current state, not a long-term
  addressable store [Marr:A/I]. Later bat recordings, in flight as well as crawling, find no
  continuous theta and count against classical, theta-based oscillatory-interference models of
  how the code is generated; in flight, place cells (not grid cells) lock to an 8 Hz wing-beat
  rhythm that two of the modellers read as theta-like; the modellers reply that revised models
  need no theta, the original authors' group grants that such models may be compatible with the
  data, and the exchange stays contested [Marr:I]. Three-dimensional recordings without a global lattice challenge the
  periodic reading away from surfaces, with a modelling response and a not yet peer-reviewed
  report of planar periodicity in flight; that question is also contested [Marr:A/I].
- Chickadee barcodes and object-file pointers are candidate content-independent indexes that, on
  this review's analysis, meet the first of Gallistel's demands; keyed retrieval, indirection and (for barcodes) persistence are untested
  [Marr:A/I]. Object files are D1 evidence (an index persists when its features are lost) and,
  contested by continuous-resource accounts, D2 evidence for the set of indexes, on this review's
  linking inference; their features may be graded, and no D3 claim is made [Marr:A].
- Decisive evidence would join read, write and rewrite of quantitative or bound content to causal
  tests of independence and addressing, at matched grain; no experiment has met that standard
  [Marr:C/A/I].

## Open questions

- Does manipulating the mGluR7-triggered cascade in a trained Purkinje cell shift the stored
  interval by a predictable amount, rather than abolish the pause?
- Can two different downstream computations or behavioural readouts be shown to read the same
  cell-intrinsic interval engram, confirming read-many access?
- Does a laboratory outside the Lund network reproduce the cell-intrinsic interval, including in
  awake animals with interneurons intact, where granule-cell timing could also contribute?
- Can an engram be written with a specific CS–US interval by optogenetic or chemogenetic means,
  and does disrupting engram connectivity or intracellular state alter the written value?
- Does RNA transfer of an associative memory with quantitative content succeed in an independent
  laboratory under blind, preregistered conditions, and does a test stimulus that activates
  nociceptors separate transferred memory from nociceptive sensitization?
- Do independent laboratories confirm, without ZIP, that PKMζ maintains established memory in
  wild-type animals and that PKCι/λ takes over maintenance in knockouts?
- Does focal perturbation of the lmSTC agent subregion selectively swap or degrade agent
  assignment in reversible sentences while leaving lexical identity intact?
- Does perturbing a rank-specific prefrontal subspace disrupt recall of the item at that rank only?
- Do separate content and context populations in human MTL show, at the neural level, the
  variable-value independence that synchrony models predict and tensor products violate?
- Does a module-specific optogenetic phase shift move decoded grid position, and homing error, as a
  module-by-module read-out predicts?
- Do bat grid cells recorded in flight lock to the wing-beat cycle, and does any oscillatory input
  keep the speed-proportional frequency difference that theta-independent interference models
  are argued to require?
- Does peer-reviewed work confirm planar grid periodicity in flying bats, and is 3D position read
  from combined two-dimensional modules, as a combinatorial-code model proposes, or from locally
  ordered fields without a global lattice?
- Do avian grid-like cells keep their phase relations in darkness and during passive transport?
- Do chickadee cache barcodes persist across days, and does reactivating one bias search toward its
  cache?
- Do content-independent pointer signals appear in infants, monkeys and crows, and saturate at each
  population's behavioural capacity limit?
- Are context-invariant concept cells absent in non-human primates tested with comparable stimuli
  and tasks?
- Does any recorded population code a two-place relation (for example, X left of Y) such that
  swapping the arguments changes the role code while each filler's code is unchanged, and does any
  population code negation in a way that generalises across negated contents?
- For path integration and aⁿbⁿ processing, which candidate substrates satisfy the
  formal-isomorphism conditions together with the constraints of stability, density and
  energetic cost?

## Relation to the semantics and harness (non-evidential)

This section relates the chapter's evidence to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006): no new empirical claims or keys. CFS "does not prove that any
human, machine, institution or lineage belongs to the classes defined" (Part 0, "What
this document does not claim"), so nothing here confirms or refutes a definition. Marr
tags describe the evidence; the grain index ℓ is part–whole, not a Marr level.

### Bearing on the Claude Fable Semantics

1. **Part III, "The respect is the query"; Part IV, "Representation is derived".** Draws
   on sections 8.5 and 8.9: decoding [@frankland2015architecture] does not show use (8.5's
   inference; a known microprocessor shows the analogous gap for tuning [@jonas2017could]);
   most links are correlational [@embick2015towards] [Marr:A/I]. *Supplies a test case.*
   Of identification and production, "the first answer is not the second". Two states are one value "when no admitted response of the
   containing organization tells them apart"; the declared boundary fixes which responses
   count, so an experimenter's decoder counts only if declared inside it. Untested
   module-by-module grid read-out [@fiete2008grid; @sreenivasan2011grid] is the missing
   datum.
2. **Part II, "Roles are derived".** Draws on section 8.8: barcodes are unique and
   reactivated at retrieval, apparently by place; keyed retrieval is untested
   [@chettih2024barcoding] [Marr:A/I]. *Supplies a test case.* Direction "is read from
   what moves under intervention": w is downstream of u when setting u changes w and
   setting w leaves u unchanged. Reactivating one barcode to see whether search moves to
   its cache (an open problem) is the first comparison only.
3. **Part XIII, "Recursion and universality", (RC).** Draws on section 8.8's demands
   [@gallistel2009memory] and Table 8.6: no candidate has shown indirection
   [@chettih2024barcoding; @thyer2022storage] [Marr:A/I]. *Analogy; a test case for depth
   only.* A format "gives depth only if that place accepts the format's own outputs" or
   uses an external notation; an address stored in another record would be such a case
   (this section's reading). (RC) also needs criticism and operative return: a self-rewriting processor
   supplies "the depth, given memory, and nothing about criticism". No witness is offered;
   CFS claims none.
4. **Part IV, "The primitive layer and the simulation layer".** Draws on section 8.8: an
   index survives loss of its features [@kibbe2011infants; @kibbe2013object] [Marr:A].
   *Analogy only.* CFS allows "persistence and re-identification" to be "carried by
   separate components that fail separately" (lost shape memory as failed
   re-identification is this section's reading), fixes "the form of this layer, not its
   inventory", and presupposes it in no "particular physical system". The paradigm is one
   group's.
5. **Part IV, "Representation is derived"; Part XII, "System boundary and continuity".**
   Draws on section 8.4: retrieval without potentiation [@ryan2015engram], the joint
   accessibility reading [@queenan2017research], turnover and volatility
   [@mongillo2017intrinsic; @tsokas2024kibra] [Marr:I]. *Analogy; shows an assumption is
   non-trivial.* "Content is fixed by production", and a carrier "keeps its provenance
   when present access to it is lost", as on the accessibility reading. A part replaced
   under the declared continuity "leaves the same system"; CFS takes continuity as
   declared, and what maintains memory through turnover is contested.

### Bearing on the harness

6. **Spec 02 §3.2 handles; `compute_ir_handle` (`src/fable_harness/ir/schema_adapters.py`,
   M1); `OccurrenceThetaRecord.occ_id` (`src/fable_harness/ir/primitives.py`).** Draws on
   section 8.8 [@gallistel2009memory; @chettih2024barcoding]. *Analogy only.* As
   specified, artifacts are indexed by digest and passed as handles; the registry
   (`mcp/handles.py`) is pending (M4, spec 00 §4.2). Content hashes individuate contents,
   not write events as barcodes do; an in-place edit changes a model's handle (Audit 05,
   L5-13). `occ_id`s, assigned like barcodes, are not checked for uniqueness (L5-02).
7. **`derive_roles` (`src/fable_harness/kernel/roles.py`, M1), interventional masking
   under candidate CFS-S04 (spec 01 §3; default in `strengthened_v1`).** Draws on
   sections 8.9 and 8.10: correlational links [@embick2015towards] and a known algorithm
   that standard analyses missed [@jonas2017could]. *Motivates a design choice;
   constrains.* Interventions, not conditioning, answer this, but when no contract edit
   sets the masking port a real dependence is omitted from `DerivedRolesResult.downstream`
   (Audit 05, L4-03), treating untested as null.

### Tensions and counter-evidence

- **No content-changing intervention (constrains; the strongest).** No link has yet been
  secured by an intervention that changes stored or bound content in a predicted way;
  most evidence is correlational (sections 8.1, 8.9, 8.10) [@embick2015towards]
  [Marr:A/I]. CFS checks transports "only by what changes when things are changed" (Part
  0, "What this document claims"), so contracts with content-changing edits cannot yet be
  checked here; items 1, 2 and 5 stay untested. This limits application, not
  definitions.
- **Distributional discriminations (constrains).** Disputes in sections 8.3 and 8.8 turn
  on correlations, ROC slopes and error distributions [@gallistel2022quantitative;
  @rouder2008assessment; @adam2017clear; @bays2008dynamic; @vandenberg2012variability]
  [Marr:A/I]. CFS relations are sets of valuations (Part II, "Organizations"); graded
  information needs "a measure over the admitted states, which the semantics takes as a
  declared input" (Part VII, "Identification"). Without one, candidates differing only in
  frequencies stay unseparated; the IR has no such field (`PairWeight` in `verdicts.py`
  weights contract pairs, not states).
- **Information is not representation (framework difference).** Gallistel's engram carries
  information to later computation [@gallistel2021physical]; for CFS "carrying
  information and fidelity come apart in both directions" (Part VII, "Identification"),
  and (R) needs directed provenance. Whether a cell-learned interval
  [@johansson2014memory] is selected or induced turns on an unknown mechanism (this
  section's reading); `evaluate_provenance` (`primitives.py`) marks every induced
  transport `"directed": False`, though Part IV, "Targets and directed provenance", lets
  either kind be directed. Spec 02 §2.7.3 is silent; no Audit 05 finding covers this.
- **Checked, not found.** CFS's derived roles (Part II) are not thematic roles and CFS
  defines no role–filler independence, so the binding dispute [@martin2020tensors] bears
  on neither. Port values may be "paths, functions, fields" (Part II), so neural
  computation *sui generis* [@piccinini2013neural] leaves "Substrate independence with
  physical obligations" (Part I) standing. Item 5's reading is contested [@abdou2018synapsespecific]; CFS needs
  neither side.

### Candidate follow-ups for the semantics area

- `semantics/audit/`: induced-transport directedness in `evaluate_provenance`; what
  `derive_roles` reports when no edit sets a masking port.
- `semantics/spec/`: an addressable-store witness with keyed retrieval and indirection as
  admitted edits.
- `semantics/research/`: a declared measure over admitted states for distributional
  claims, beside (FS).

Proposals cite primary sources, not this section.

## Review log

### Evidence and honesty review

Adversarial review for citation fidelity, honesty (charter §4.2) and framing (charter §4.1), LLM-assisted. Every key resolves to a `verified` or `corrected` entry. Twenty-six landmark claims were spot-checked against abstracts from OpenAlex and PubMed. Changes:

- Introduction, 8.4 thesis and Summary: "the engram programme's causal evidence decouples memory from synaptic strength, which both camps accept" narrowed. One pivotal experiment [@ryan2015engram] dissociates retrieval from synaptic potentiation. That reading is Ryan and Gallistel's joint one [@queenan2017research], and synaptic-plasticity theorists do not share it. "Tests only categorical content" changed to "mostly", as in note 08.
- 8.4: added from the source abstract that, in PKMζ-knockout mice, compensating kinases maintain LTP and memory [@tsokas2024kibra]. Marked the KIBRA result as one study building on a longer literature.
- 8.3: the *Paramecium* reassessment is now attributed to its authors, Gallistel among them, as an argument that criticisms "can be reinterpreted" [@gershman2021reconsidering]. "These show" changed to "These suggest", with the case marked as disputed.
- 8.2: the refutation of Hebbian associative strength is now attributed to Gallistel and colleagues, not stated in the review's own voice. Table 8.1 part (a) status changed to "Well supported behaviourally".
- 8.5: added the Lalisse–Smolensky preprint's own description of the role-selectivity evidence as "equivocal" (verification record 08_p3). Table 8.3 abstract-rule status changed from "Replicated" to "Replicated within one laboratory": both studies come from the Miller laboratory.
- 8.6: Crawford et al. and the neural-blackboard proposal are now presented as the authors' offered answers, not settled answers. The objection is restated as the abstract gives it (synchrony, mesh and conjunctive binding). The tensor reanalysis is marked as a preprint where it is set against Martin and Doumas.
- 8.7 thesis: "each variable ... causally tested" narrowed to heading and position. Table 8.5 lists no causal evidence for the object and goal variables.
- 8.7: object-vector cells now say "mouse". The Ormond et al. claim was rewritten at population level, as the verifier corrected it (the population vector field converged on the goal; individual fields converged on sinks spread through the environment). Gil et al. is marked as a single study that agrees with lesion data. "Modules respond independently" changed to "can respond", as in the source.
- 8.7 associationist target: "Large sweeps refute this ... units depend on" rewritten to Schaeffer et al.'s hedged abstract wording ("may be more strongly driven by").
- 8.8: nutcracker recovery narrowed from "accurately after ... up to 285 days" to "above chance after 11 to 285 days" (verifier record 14_p1). The remote-gaze place code is restated as "active while the bird is elsewhere"; the code is not decoupled from current input. "The authors make no addressability claim" replaced by what Chettih et al. do say: recall reactivates barcodes, which they liken to hash codes that assign unique identifiers. They do not test keyed retrieval.
- 8.8: added the honesty material that note 16 reports. The infant index-without-features evidence comes from one research group (stated in the text, and in Table 8.6, which had said "two labs"). Behavioural capacity depends on feature load as well as object number [@hardman2015remembering]. Elmore et al.'s continuous-resource reading of monkey data [@elmore2011visual] and the speed-dependence of tracking capacity [@alvarez2007objects] are added to the challenges. The strong object-based storage claim [@luck1997capacity] failed to replicate [@wheeler2002binding; @olson2002visual], with the slot camp's response.
- Table 8.7: "read twice per trial" is now marked as the authors' interpretation, matching the caveat in 8.3.
- Framing check (charter §4.1): no sentence uses an excluded explanatory framing. Gershman's inference framing was already excluded. The writer's two dropped findings (Dayan's colocation point; the press criticism of RNA transfer) stay dropped, because neither has a checked source.

### Argument, levels and coverage review

Adversarial review for Marr discipline, coverage of the brief in `workflows/chapters.json`, argument and style, LLM-assisted. All ten brief clauses are covered (sections 8.2–8.10). Changes:

- Front matter: status set to `reviewed`.
- Introduction and 8.2: defined the engram programme, the engram, finite-state and register-memory architectures, and the attractor network at first use; PKMζ identified as a protein kinase (8.4).
- 8.1 table: section pointers corrected (registers are in 8.7; addressing is 8.8 only).
- 8.2: Gallistel and Matzel's LTP argument now states its linking inference (matching behavioural and physiological properties). Hebbian target retagged [Marr:C] to [Marr:C/A], with the link from behaviour to representation stated. The reply to the synaptic-control challenge is attributed to Gallistel and cited [@queenan2017research], not stated in the review's voice.
- 8.4 thesis: separated the empirical dissociation (optogenetic retrieval without potentiation) from the contested reading of it.
- 8.5: tagged Diester and Nieder [Marr:A/I]. Replaced "(Chapter 07)" after the concept-cell uniqueness claim, since Chapter 07 does not discuss concept cells, with a pointer to its treatment of other uniqueness claims.
- 8.6: tagged Halford et al. (2007) [Marr:A] and the capacity-to-mechanism inference [Marr:A/I].
- 8.7: thesis narrowed. Position is causally tested against behaviour, but heading only as a necessary input to the grid code [@winter2015disruption], a neural-level test; Table 8.5 now says so. Stated the linking hypothesis for calling a population a register. Added the landmark place-cell finding [@okeefe1971hippocampus; @okeefe1978hippocampus] from note 14. Yartsev et al. moved from [Marr:I] to [Marr:A/I], with the reason it counts against oscillatory-interference algorithms. "Multi-digit" is now conditional on module-by-module read-out, consistent with the paragraph's own statement that read-out is untested. "Current state, not remembered quantities" reworded to "not records written once and read much later".
- 8.8: tagged Chaudhuri and Fiete, Payne et al. (2025), Balda and Kamil [Marr:C], Balaban et al. and Hakim et al., and the object-file-as-variable inference.
- 8.9: removed "two-way" from the grid-code link, which contradicted the next clause (the explanation runs one way). Replaced the claim that Chapter 13 takes up how far neural data constrain symbolic theory (it does not) with note 08's internal debate D4 [@krakauer2017neuroscience; @piantadosi2024formalising; @kazanina2023neural; @vanbree2024neural].
- Tagged seven further citation-bearing claims that lacked a Marr tag (8.2 twice, 8.3, 8.5, 8.7 twice, 8.8).
- Summary: added a bullet for sections 8.1 and 8.9 (linking hypotheses). "Necessary and sufficient" narrowed to "suffice", the only claim the body supports. Gallistel part (a) now "well supported behaviourally", as in Table 8.1. The grid bullet now states the read-out assumption and the neural-level status of the heading test.
- Open questions: replaced "What neural mechanism implements negation, quantification and multiplace predicates?", which no single experiment could settle, with a recording test for two-place relations and negation. Added the formal-isomorphism question from 8.9, settleable by formal analysis.

### Honesty and verification pass (2026-12-07)

Applied the outcomes of `workflows/residuals_verify_outcomes_2026-12-07.json` for triage items R02, R03, R09, R15, R27, R42, R47 and R48 (note 08 addendum; note 14 addendum, R03; records in `bibliography/verification/*_p90.json`), LLM-assisted. Changes:

- Introduction and 8.3 thesis (R47): the Purkinje result is now described as one for which independent laboratories treat the contribution of granule-cell network timing as unresolved; the RNA and single-cell evidence is "open to alternative readings".
- 8.2 challenges (R09, unverifiable): kept Dayan's verified opening-paragraph quotation; added his separation doubt only as the encyclopedia reports it [@rescorla2015computational]; stated that the review's further objections could not be checked; extended Gallistel's response (what is stored, not whether synapses or networks express it; no proposal for writing a number into conductances [@gallistel2017coding]). This restores, in a permitted form, the separation point the earlier evidence review had dropped.
- 8.3 challenges (R47): "No replication ... outside the Lund network" replaced by the search outcome (replicated within the network; no independent replication or dedicated critique located), the network-timing target [@medina2000timing], the qualified independent readings [@johansson2016mechanisms; @raymond2018computational; @tenbrinke2015evolving; @boele2018impact], the mGluR7-location dispute and synaptic model [@mandwal2021biochemical], the in vitro study without adaptive timing [@gornov2026classical], and the Lund response [@jirenhed2011time; @ricci2023computational; @gallistel2022quantitative]. The storing-state caveat now includes synaptic state.
- 8.3 challenges (R48): the RNA-transfer qualification now reports the citing-works screen (125 works, 2026-12-07), the peer-reviewed nociceptive-sensitization reading [@walters2018nociceptive], the timing-of-extraction caveat [@ortegadesanluis2022understanding], Langille and Brown's synaptic reading, and the authors' side [@abraham2019plasticity]; an unread commentary is named but not characterised [@mattei2018memory]. This replaces the earlier dropped press criticism with peer-reviewed sources.
- 8.4 thesis (R27, checked and corrected): "a reading that synaptic-plasticity theorists do not share" now reads "on the review's reading of the synaptic-plasticity sources (Table 8.2) ... though no direct published reply ... was located".
- 8.4 (R27): new paragraph on how synaptic-side sources engage Ryan et al. (2015) only in passing [@lisman2017criteria; @lisman2018memory; @titley2017neurocentric; @abraham2019plasticity; @poo2016memory], a synapse-specific interpretation not framed as a reply [@abdou2018synapsespecific], and the one direct commentary, from the retrieval-failure tradition [@gisquetverrier2016commentary]. Table 8.2: synaptic row labelled as the review's reading, with Abraham et al. added; new retrieval-failure row.
- 8.4 (R02): the KIBRA–PKMζ result is now presented as the answer to a published challenge: the 2013 knockout studies [@volk2013pkm; @lee2013prkcz], the ZIP-specificity critiques [@wuzhang2012cellular; @sadeh2015zeta; @leblancq2016zip], the compensation reply [@tsokas2016compensation; @sacktor2017genetics], and the 2024 study's use of dimerization antagonists rather than ZIP. Added the linking inference (bears on the synaptic store, not on what kind of quantity must be stored); "strongest answer" now qualified as "not an uncontested result". 8.4 thesis notes the challenge.
- 8.5 (R15, checked and confirmed): Frankland and Greene now use the common wording (role-specific patterns for agent and patient; no reported test of one code across roles; preprint reanalysis argues for distributed, non-orthogonal bindings), with the held-out-verb test, chance-level role-neutral decoding, absent surface subject and object coding, and the supplementary internal replication (41 participants; weaker agent-region selectivity). The reanalysis is marked exploratory and uncorrected, with its own mixed role-swap cross-decoding. Table 8.3 thematic-role row updated; 8.6 mention of the reanalysis qualified.
- 8.7 (R03): the bat theta result is now reported with the published exchange [@barry2012models; @yartsev2012reply] as contested, not settled; the mechanism gloss rests on the abstract of Yartsev et al. (2011) [@yartsev2011grid]; added that both model classes concern how the code is generated, not its format.
- 8.7 and 8.8 (R42, consistency): introduced the D1/D2/D3 labels used in Chapters 00, 03 and 05, and stated the common reading: index persistence after feature loss is D1 evidence; a ratio-independent limit with all-or-none loss is D2 evidence for the set of indexes, contested by continuous-resource accounts with the slot reply; bound features may be graded; no D3 claim. Marked as the review's linking inference.
- Table 8.6: Purkinje status now "Replicated within one research network; granule-cell contribution unresolved".
- Summary: Gallistel bullet notes the Dayan limitation; Purkinje bullet updated (R47) and RNA-transfer comments added (R48); engram bullet notes passing engagement only (R27); new PKMζ bullet (R02); codes bullet states the role-specific wording (R15); grid bullet notes the contested theta exchange (R03); index bullet gives the D-labels (R42).
- Open questions: added an independent and awake-preparation test of the Purkinje interval (R47), a nociceptor-activating test for RNA transfer (R48) and an independent, ZIP-free test of PKMζ maintenance and compensation (R02).

### Adversarial check of the honesty and verification pass (2026-12-07)

Independent check of the pass above against the note 08 and note 14 addenda, the `_p90`
verification records and the triage items listing Chapter 08, LLM-assisted. All eight items
(R02, R03, R09, R15, R27, R42, R47, R48) were found applied. Corrections:

- 8.2 (R09): Gallistel's response is now described as drawn from his writings, not as a reply
  addressed to Dayan's review; Summary bullet gives the response with the challenge.
- 8.3 (R47): "Independent readings" relabelled "later readings, most from independent
  laboratories", since one is a joint review with Lund authors; the Lund mossy-fibre result is
  stated as in the source (a conditioned Purkinje-cell response with a normal time course, in
  decerebrate ferrets), not as a normally timed conditioned response; Summary bullet gives the
  Lund group's case.
- 8.3 (R48): Langille and Brown's reading restated as in the addendum (gene products likely
  change synaptic weights, the excitability increase cited as support); Abraham, Jones and
  Glanzman described as a review weighing synaptic and non-synaptic accounts, matching its
  synaptic-row placement in Table 8.2; Summary bullet gives the authors' circular-RNA answer and
  the absence of a reply to the nociceptive reading.
- 8.4 (R02, R27): thesis no longer says PKMζ maintenance "is itself the reply" to the knockout
  challenge (the proposal preceded it; the compensation account is the reply); the PKMζ
  proposal now cites the PKMζ camp's review [@sacktor2017genetics]; LeBlancq et al.'s species
  and preparation added; the linking inference retagged [Marr:C/I]; Titley et al.'s turn to
  intrinsic excitability restored; Summary bullet gives the linking inference.
- 8.5 (R15): added that only the patient subregion beat role-neutral decoding significantly,
  the agent subregions trending, as the verification record reports.
- 8.7 (R03): the yartsev2011grid sentence retagged [Marr:I], matching note 14; the closing
  format point marked as this review's inference, as note 14 marks it.
- 8.8 (R42): the adult limit is no longer called ratio-independent; the Summary index bullet
  marks the D2 reading as the review's linking inference.
- Digest: matching changes to key claims 8 and 14 and to the Dayan, molecular-evidence,
  synaptic-theory and bat-theta challenges.

### Honesty and verification pass, round 2 (2026-12-07)

Applied the outcome of `workflows/residuals2_verify_outcomes_2026-12-07.json` for triage item S02 (note 14 addendum, Round 2; records in `bibliography/verification/14_vertebrate_navigation_birds_hippocampal_p91.json`), LLM-assisted. Items S01, S06 and S08 also list Chapter 08 but were not verified in round 2 (verifier stopped), so no change was made for them.

- 8.7 (S02, source added): the bat theta exchange moved from the causal-tests paragraph into its own paragraph, "How the grid is generated: the bat theta exchange".
- 8.7 (S02): stated that barry2012models and yartsev2012reply are known only from their abstracts, the full texts being closed.
- 8.7 (S02): "later evidence on theta and grid firing is not reviewed here" replaced by the verified later evidence: no continuous theta in flight, in place cells, entorhinal grid cells and field potentials (yartsev2013representation; ginosar2021locally; forli2025replay).
- 8.7 (S02): added the low-firing-rate and slower-rhythm objections (climer2015examination; heys2013bat, with the 1.6 to 3.0 Hz figure attributed to eliav2018nonoscillatory) and the 2018 answer with its limits (interneurons, not entorhinal cells; grid cells recorded while crawling).
- 8.7 (S02): added non-rhythmic phase coding and the authors' conclusion against classical interference models, with their concession that non-classical versions "may be compatible" (eliav2018nonoscillatory).
- 8.7 (S02): added the oscillatory-interference modellers' reply that theta is not required (bush2014hybrid, the hybrid model, not bush2015using; hasselmo2014grid; orchard2015oscillatorinterference; horiuchi2015grid; bush2019neural; bush2020advantages), with its limits (imposed grid pattern; the 2018 grid cells were crawling, not flying).
- 8.7 (S02): added the wing-beat-locked place-cell rhythm in flight and Bush and Burgess's theta-like reading (forli2025replay; bush2025neural), limited to place cells, with the unexplained difference from the 2013 flight data.
- 8.7 (S02): added intermittent theta in monkey entorhinal grid cells and marmoset hippocampus (killian2012map; courellis2019spatial).
- 8.7 (S02): status sentence now says the later evidence counts against classical, theta-based models, the revised class is not refuted, and the exchange stays contested.
- 8.7 format paragraph (S02, source added): new challenge from 3D recordings without a global lattice (ginosar2021locally; grieves2021irregular), the combinatorial-code response (klukas2020efficient) and a not-peer-reviewed preprint reporting planar periodicity in flight (qi2026twodimensional), with the I-to-A linking inference; the digit-structured reading is limited to movement on surfaces.
- 8.7 thesis (S02): the digit-structure claim is limited to movement on surfaces; the generating mechanism and 3D periodicity are marked contested.
- Table 8.5 (S02): Position format cell adds "on surfaces; global periodicity in 3D contested".
- 8.7 open problem (S02): added the wing-beat locking of bat grid cells in flight and the speed-proportional frequency difference.
- Table 8.7 (S02): formal-isomorphism evidence narrowed to "combinatorial grid codes for 2D position".
- Summary (S02): grid bullet limits the digit-structured reading to surfaces, replaces "contested in print" with the later evidence, the modellers' reply and the contested status, and adds the contested 3D periodicity.
- Open questions (S02): added questions on wing-beat locking and the speed-proportional frequency difference in flying bats, and on planar periodicity and the read-out of 3D position.
- Digest: matching changes to the thesis, key claims 12 and 13, the bat-theta challenge, a new 3D-periodicity challenge, the discreteness verdict and the open questions.
- Checker corrections (round 2, LLM-assisted), aligned with the Chapter 03 checker: yartsev2013representation's 3.6% noted as no more than chance, with the speed-up stated relative to crawling; Eliav et al.'s null rhythmicity result stated as "by both of two methods", with phase-locking fractions noted as lower than in rodent CA1; the modellers' response separated by source (orchard2015oscillatorinterference quoted; horiuchi2015grid as a nonoscillatory model sharing their features, not an interference modeller's reply; bush2019neural as an abstract-level claim, not a simulation; bush2020advantages as the simulation; hasselmo2014grid as a range of resonance frequencies including bats' low ones); the wing-beat result given as 45% of locked cells with precession; killian2012map limited to head-fixed monkeys exploring images (fields in visual space) and courellis2019spatial noted as recording no grid cells; grieves2021irregular's irregularity stated to hold even for floor fields, so the digit-structured reading is limited to open surfaces; klukas2020efficient stated as a proposal with a qualitative match, not a reply; qi2026twodimensional's sample (three bats) given; Table 8.5 cites grieves2021irregular and labels the preprint in the citation; the Summary grid bullet adds the wing-beat rhythm and the modellers' theta-like reading. Outside S02, from the rebuild outcome of S23: §8.3 quotation of abraham2019plasticity corrected to the verbatim "still without conclusive proof that memories reside at synapses".

### Editorial pass (2026-12-08)

Group B of `workflows/editorial_items_2026-12-08.json`, item E08 (LLM-assisted; the `jonas2017could` record and the paper's open-access full text read).

- E08, §8.5: `jonas2017could` no longer carries the claim that a classifier's recovery of a variable does not show use; that claim is marked as the chapter's inference from the correlational character of decoding, and the citation now supports what the paper shows: transistors strongly tuned to the luminance of the most recently displayed pixel were known not to be directly related to the luminance of the pixel being written, and standard neuroscience analyses did not recover the known algorithm.
- E08, §8.9 and §8.10: checked against the record; the statements (the analyses did not recover the algorithm; the failure mode every test must resist) match it, so no change.
- Digest: the population-geometry entry under challenges aligned (inference and finding separated).

### Adversarial check, editorial pass (2026-12-08)

Independent check of the group B fix to item E08 (LLM-assisted; `jonas2017could` record and the Europe PMC full text of PMC5230747 re-read).

- E08, §8.5: the paper reports the strong tuning for "a small number of transistors" and knows "for each of the five displayed transistors" that they are not directly related to the luminance of the pixel to be written; "transistors strongly tuned" became "five transistors strongly tuned", the authors' conclusion that the tuning "is not really insightful about their role" is quoted, and the example is labelled as the analogous gap for tuning curves (the paper applies tuning, lesion, correlation, Granger-causality and dimensionality-reduction analyses, not a decoder).
- Digest: the population-geometry entry says "five transistors" and "the luminance to be written".
- Checked without change: the chapter's inference (decoding does not show use) is marked as the chapter's and tagged [Marr:A/I]; §8.9 and §8.10 match the record; no line in the relation section or the relation sub-sections of this log changed.

### Relation stage

- 2026-12-08: added the section "Relation to the semantics and harness (non-evidential)" between Open questions and this log (ADR-0006; LLM-assisted); the evidential part is unchanged.

### Relation check

Adversarial check of the relation section (2026-12-08; LLM-assisted). Changes:

- Opening: Part 0 quotation restored to the baseline's full sentence ("belongs to the classes defined").
- Item 1: "Consistent" removed; the decoder point now follows Part IV (the declared boundary fixes which responses count) instead of asserting that a decoder never counts; the jonas2017could point is attributed to section 8.5's reading.
- Item 2: the barcode-reactivation test is now "the first comparison only" of Part II's two-clause downstream test, not "that edit".
- Item 3: Part XIII's "only if" restored (the writer had turned a necessary condition into a sufficient one); "constrains both ways" replaced by "analogy; a test case for depth only"; (RC)'s criticism and operative return stated.
- Item 4: relabelled "analogy only"; the mapping to re-identification marked as this section's reading; Part IV's "any particular physical system" added.
- Item 5: the turnover clause now says CFS takes continuity as declared and what maintains memory through turnover is contested.
- Item 6 (Part XVI, Derivation 2) deleted for length after the additions below; it was an analogy only.
- Harness item on handles: locus narrowed to `OccurrenceThetaRecord.occ_id`; registry milestone corrected to M4 (spec 00 §4.2); Audit 05 L5-13 (in-place edits change handles) cited.
- Harness item on `derive_roles`: draws on sections 8.9 and 8.10 instead of "item 1"; states that the missed dependence is omitted from `DerivedRolesResult.downstream`, treating untested as null.
- Tensions: added the strongest constraint (no content-changing intervention yet, sections 8.1, 8.9, 8.10, against CFS's edit-response checks).
- Tensions: `evaluate_provenance` now contrasted with Part IV, "Targets and directed provenance", for induced transports of either kind; spec 02 §2.7.3 noted as silent.
- Tensions: the formal-isomorphism "checked, not found" sentence removed for length.
- Editorial alignment (2026-12-08): the editorial pass (item E08) marked "decoding does not show use" in section 8.5 as the chapter's inference and limited `jonas2017could` to the microprocessor's tuning curves and unrecovered algorithm; relation item 1 now gives that inference as section 8.5's and the microprocessor as the analogous gap, and item 7 states what sections 8.9 and 8.10 cite (correlational links; a known algorithm that standard analyses missed) instead of "correlation does not settle use"; severity labels on L5-13, L5-02 and L4-03 dropped for length (LLM-assisted).
