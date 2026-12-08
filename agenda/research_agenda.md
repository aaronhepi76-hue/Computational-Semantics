---
title: "Research agenda: open questions on symbolic cognition across minds and machines"
status: reviewed
date: 2026-12-08
sources: ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13"]
method: "LLM-assisted, see workflows/report.js"
---

# Research agenda: open questions on symbolic cognition across minds and machines

This agenda turns the open problems of the literature review into fifty questions that an
experiment, a proof or a formal analysis could settle. It draws on the "Summary" and "Open
questions" sections of Chapters 00 to 13 in `review/`, on Chapter 13 (internal debates) in
full, on the "Open questions" sections of the research notes in
`research_notes/Symbolic cognition across minds and machines/`, and on the evidence matrix
(`bibliography/evidence_matrix.md`). It adds no evidence of its own: every statement about
the current state of evidence repeats a chapter or a matrix row, and every citation is a
key in `bibliography/references.bib` with verification status `verified` or `corrected`.

## 1. How to use and extend the agenda

### 1.1 What each entry records

Each question is grouped under the research question of the charter (RQ1 to RQ6) whose
answer it would most directly change, and carries these fields:

- **Question.** One sentence, phrased so that a stated experiment, proof or formal
  analysis could settle it, and so that either outcome is informative. Where several
  narrower questions from the chapters test the same claim, they are merged and listed
  under **Also covers**.
- **Status.** One of the four statuses in Section 1.2.
- **Marr level.** The level the answer would bear on: `[Marr:C]` computational,
  `[Marr:A]` algorithmic or representational, `[Marr:I]` implementational. Where a design
  measures at one level to decide a claim at another, the linking inference is stated.
- **Why it matters.** The claim or debate the answer would decide, in the chapters' terms.
- **Paradigm or method.** The most promising design, taken from the chapters and notes.
- **Evidence now.** The current state of evidence, with evidence-matrix rows (for example
  E04-14) and their strength (A, B or C) and status as the matrix rates them, including
  failed replications and contested results.
- **Key citations** and **Chapters** (with sections where useful).

Section 4 maps every bullet of every chapter's "Open questions" section to the agenda
question that covers it.

### 1.2 Statuses

- **open**: no located study implements the decisive design, or the located studies leave
  the question, as posed, undecided.
- **in progress**: a registered study or registered report that implements the decisive
  design is known but not yet reported. The registration must be cited. No question has
  this status in this version, because the notes record no such registrations.
- **partly answered**: one arm or one version of the question has been settled by evidence
  already in the matrix (the entry says which, and in which direction), while the version
  that would decide the claim remains open.
- **answered**: the decisive design has been run and its result has passed through the
  pipeline (notes, verification, evidence matrix, chapter). The entry states the answer
  and its direction, including answers that go against a symbolic-camp claim. Answered
  questions are kept, not deleted.

In this version 44 questions are open and 6 are partly answered (Q-14, Q-20, Q-26, Q-27,
Q-42 and Q-46).

### 1.3 How to add or change a question

1. Check Section 4 and the existing entries first. If the new question would decide the
   same claim as an existing one, add it under that entry's **Also covers** instead of
   creating an id.
2. Otherwise give it the next free id (Q-51, Q-52, ...). Ids are never renumbered or
   reused; a retired question keeps its id, its last status and a pointer to the entry
   that replaced it.
3. Fill every field. The question is one sentence and names the design that would settle
   it; the Marr tag states the linking inference when levels are crossed.
4. Phrase the question so that the result could go against the symbolic camp's claim as
   readily as for it, and record in **Evidence now** the failed replications, contested
   results and replies that bear on it (charter §4.2). Associative or statistical models
   appear only as alternatives that the design must exclude (charter §4.1).
5. Cite only keys whose verification status is `verified` or `corrected`; new sources
   enter through `research_notes/` and the verifier first (`ADR-0002`).
6. Run `make validate` before committing.

### 1.4 Linking every question to evidence

Every entry names at least one chapter section and, where the matrix has one, at least
one evidence-matrix row. A status changes only when the evidence behind it changes, and
evidence changes upstream: a new result is recorded in a notes file, verified, rated in
the evidence matrix and absorbed into the chapter before the agenda entry is updated.
When that happens, update **Status** and **Evidence now**, and record the date and the
reason in the commit message.

## 2. Open questions by research question

### RQ1. Foundations: the properties of symbolic representation and their levels

#### Q-01. Do the language-of-thought properties cluster?

- **Question.** Coded on a fixed, preregistered set of independently identified paradigms
  (object files, event roles, disjunctive inference, implicit attitudes, geometric
  mental programs), do the six properties of Quilty-Dunn, Porot and Mandelbaum (discrete
  constituents, role–filler independence, predicate–argument structure, logical operators,
  inferential promiscuity, abstract content) co-occur more often than a null model of
  independence predicts?
- **Status.** open (no such analysis was located, search of 7 December 2026).
- **Marr level.** [Marr:A]. The properties are algorithmic-level properties of a format;
  they are coded from behavioural and neural signatures on the linking inference that each
  signature diagnoses its property.
- **Why it matters.** The language-of-thought revival "stands or falls" on whether its
  properties cluster across independently identified systems (Chapter 01). If they do not,
  symbolhood is a bundle of separable properties, as Chapter 00 already treats it, and
  claims about "a language of thought" must be restated property by property. Logical
  operators are the least secure property.
- **Paradigm or method.** Meta-analytic coding of paradigms on all six properties by
  independent coders, with a permutation test against independence.
- **Evidence now.** No row tests clustering. The matrix rates the criteria separately, and
  A-rated support is scattered across populations with gaps (for example role–filler
  independence has no A row in adults or infants in the matrix's criteria-coverage table,
  which files E06-21, an A row bearing on role–filler independence, under language-learning
  children although its participants include adult deaf signers); the format of object files
  is contested (E04-36, C).
- **Key citations.** [@quiltydunn2023best; @mandelbaum2022problems; @dehaene2022symbols]
- **Chapters.** 00 (§3), 01 (§9), 13 (§7).

#### Q-02. Is the grid code read module by module?

- **Question.** Does a module-specific optogenetic phase shift move decoded grid position,
  and homing error, by the amount that a module-by-module (residue-code) read-out predicts,
  rather than by the amount a single-magnitude read-out predicts?
- **Also covers.** Whether peer-reviewed work confirms planar grid periodicity in flying
  bats, and whether three-dimensional position is read from combined two-dimensional
  modules or from locally ordered fields; whether bat grid cells recorded in flight lock to
  the wing-beat cycle and whether any oscillatory input keeps the speed-proportional
  frequency difference that theta-independent interference models are argued to require;
  whether avian grid-like cells keep their phase relations in darkness and during passive
  transport.
- **Status.** open.
- **Marr level.** [Marr:A/I]. An implementational manipulation (the phase of one module)
  tests an algorithmic format claim (an analog-valued but digit-structured code), on the
  linking inference that downstream readers decode modules separately.
- **Why it matters.** On the untested assumption of module-wise read-out, the grid code
  shows variables that are discrete while their values are analog (an analog-valued but
  digit-structured code), with error correction for analog variables, so that robust
  storage is met without discrete values (an inference in the gap notes); without that
  read-out its modules are discreteness of the vehicle only, which settles nothing about
  format. The answer
  bears on the Gallistel–Carey format dispute (Chapter 13, §6).
- **Paradigm or method.** Module-specific optogenetic phase shifts with population
  decoding and path-integration behaviour; recordings in flight and in volumetric arenas.
- **Evidence now.** E01-30 and E07-24 (B, replicated with caveats; module-wise read-out
  not shown). Three-dimensional recordings find no global lattice in flying bats and
  irregular fields in rats in a cubic lattice, answered by a combinatorial-code model and
  by a preprint reporting planar periodicity, so the 3D question is contested. Bat
  recordings without continuous theta count against classical oscillatory-interference
  models; the modellers reply that revised models need no theta (contested).
- **Key citations.** [@stensola2012entorhinal; @fiete2008grid; @sreenivasan2011grid;
  @ginosar2021locally; @grieves2021irregular; @klukas2020efficient; @qi2026twodimensional]
  (the last a preprint); [@eliav2018nonoscillatory; @applegate2023entorhinallike]
- **Chapters.** 00 (§3), 03 (§4), 08 (§8.7), 13 (§6).

#### Q-03. Do infants and other species share one system of discrete object indexes?

- **Question.** Given one battery (surprise at an object's vanishing but not at its
  feature change, independent failure of features from different dimensions, a
  content-independent EEG load signal that saturates at the behavioural limit, banded
  guessing in continuous report, and identity kept across a change of kind), do infants and
  at least one non-human species (monkeys or crows) show all the signatures together?
- **Also covers.** A multi-laboratory replication of the 6-month vanishing-versus-shape
  result; an independent, preregistered replication of the semi-free-ranging rhesus
  set-size limit (success at 3 versus 4, failure at 4 versus 8) and singular–plural
  results; whether corvids or parrots track an object through invisible displacement under
  blinding and associative controls, or the capacity is confined to great apes.
- **Status.** open.
- **Marr level.** [Marr:A], with [Marr:A/I] for the load signal on the linking inference
  that its amplitude indexes the number of items stored.
- **Why it matters.** Object files are the clearest infant case of a variable with
  separately bound, possibly graded values: evidence that the index survives the loss of
  its features (discreteness of variables) comes from one research group, and the
  ratio-independent limit near three (discreteness of the set of indexes) is contested by
  continuous-resource accounts. Co-occurrence across species would show one index
  architecture rather than task-specific effects.
- **Paradigm or method.** Multi-laboratory violation-of-expectation replications;
  multivariate EEG load measures; continuous-report working-memory tasks in monkeys and
  crows; blinded invisible-displacement tasks.
- **Evidence now.** E04-02, E04-03 and E04-05 (B); E04-29 (C, the small-set signature in
  animals contested); E04-30, E07-25 and E07-26 (B); E04-32 (C, slots versus resources
  contested); E04-24 (B) and E04-25 (C): on blinded, associatively controlled evidence,
  invisible displacement is secure only in great apes, with newer parrot data offered as a
  reply.
- **Key citations.** [@kibbe2011infants; @kibbe2013object; @luria2011shape;
  @thyer2022storage; @zhang2008discrete; @bays2011storage; @buschman2011neural;
  @hauser2000spontaneous; @barner2008evidence; @zucca2007piagetian; @jaakkola2014animals;
  @pepperberg2015reply]
- **Chapters.** 00 (§3), 04 (§3), 05 (§3, §10), 08 (§8.8).

#### Q-04. Is role–filler independence causally present in neural codes?

- **Question.** Does a filler code trained in one thematic role decode the same filler in
  the other role, and does focal perturbation of a role code (the left mid-superior
  temporal agent subregion, or a rank-specific prefrontal subspace) change which filler
  takes which role, or disrupt recall of the item at that rank only, without degrading
  filler identity?
- **Also covers.** Whether separate content and context populations in the human medial
  temporal lobe show the variable–value independence that synchrony models predict and
  tensor products violate; whether any population codes a two-place relation such that
  swapping the arguments changes the role code while each filler's code is unchanged, or
  codes negation in a way that generalises across negated contents; whether monkey or crow
  neurons bind a numerosity to an arbitrary role and carry the binding into a new task;
  whether context-invariant concept cells are absent in non-human primates tested with
  comparable stimuli and tasks.
- **Status.** open (no cross-role or causal reassignment test has been reported).
- **Marr level.** [Marr:A/I]. Decoding and perturbation [Marr:I] test role–filler
  independence [Marr:A] on the linking inference that a code which generalises across roles
  and can be manipulated separately from its fillers implements the property.
- **Why it matters.** Neural evidence for role–filler independence is correlational and
  mixed: the temporal-cortex role registers are role-specific, untested across roles and
  read as distributed by a preprint reanalysis. Binding theories divide on exactly this
  property (synchrony and indirection preserve it; tensor binding violates it on Martin and
  Doumas's argument). Role–filler independence has no A-rated support in adults or infants.
- **Paradigm or method.** Cross-role multivariate decoding; focal stimulation during
  comprehension of reversible sentences; subspace-targeted perturbation in monkeys;
  single-unit recordings in the medial temporal lobe.
- **Evidence now.** E07-11 (C, contested); E07-12 and E07-14 (B, single studies); E07-19
  (B); E07-29 (B, single study: variable–value independence in human judgements, against
  tensor binding); E04-33 (B).
- **Key citations.** [@frankland2015architecture; @lalisse2021distributed] (the second a
  preprint); [@xie2022geometry; @bausch2026distinct; @martin2020tensors;
  @hummel2011getting; @kazanina2023neural; @quianquiroga2026years]
- **Chapters.** 00 (§3), 01 (§3), 04 (§8), 08 (§8.5, §8.6), 13 (§11).

#### Q-05. Which neural signals index the building of constituent structure?

- **Question.** Does focal stimulation of, or a lesion in, BA 44 impair the building of
  minimal phrases in comprehension tasks that do not reward anticipation, and, for word
  sequences that admit two parses differing only in constituent boundaries and resolved by
  syntax in an incidental task, do phrase-rate responses follow the syntactic parse?
- **Also covers.** Whether, with working-memory load controlled, a filler–gap dependency
  produces an intracranial signal that a matched paraphrase without displacement does not;
  whether the high-gamma signal of constituency survives when lexical probability is
  controlled, in a peer-reviewed replication; whether deaf native signers show Pallier and
  colleagues' parametric effect of constituent size in BA 44 and posterior superior
  temporal sulcus.
- **Status.** open.
- **Marr level.** [Marr:I], bearing on [Marr:A] (the operations of the parser). Neural
  "merge" signatures index parser operations, not Merge itself, which is a
  computational-level operation [Marr:C].
- **Why it matters.** Structure building is implemented in a left fronto-temporal network,
  but whether BA 44 or posterior temporal cortex builds structure is unresolved, frequency
  tagging alone cannot separate constituency from rule-based chunking, and an intracranial
  preprint suggests that structure and lexical probability are coded jointly. Nearly all
  of this evidence is correlational in Embick and Poeppel's sense.
- **Paradigm or method.** Focal stimulation or lesion-symptom mapping with minimal-phrase
  tasks; frequency tagging with ambiguous bracketings; intracranial recordings with
  displacement contrasts; sign-language imaging with constituent-size manipulations.
- **Evidence now.** E05-09, E05-12, E05-15 and E05-17 (B); E05-10 (C, effect replicated,
  interpretation disputed); E05-11 (B, contested); E05-14 (C); E05-18 (B, single studies);
  E05-19 (A, modality independence).
- **Key citations.** [@pallier2011cortical; @ding2016cortical; @makuuchi2009segregating;
  @nelson2017neurophysiological; @murphy2022minimal; @slaats2026linguistic] (the last a
  preprint); [@embick2015towards; @matchin2022cortical]
- **Chapters.** 02 (§6, §7).

### RQ2. Symbols in non-human animals and pre-linguistic infants

#### Q-06. Do animals keep durable, addressable stores?

- **Question.** During recall of one of several stored vectors, do bumblebee
  central-complex or mushroom-body populations show a vector-specific pattern that persists
  for hours without ongoing activity and whose selective disruption abolishes recall of that
  vector only, and do chickadee cache barcodes persist across days and bias search towards
  their cache when reactivated?
- **Also covers.** Whether a long-term home or food vector survives the cold anaesthesia
  that impairs short-term home-vector memory, which would dissociate a durable store from
  the activity-based integrator.
- **Status.** open.
- **Marr level.** [Marr:A/I]. A persistent, selectively disruptable pattern [Marr:I] would
  realise a stored, addressable record [Marr:A], on the linking inference that selective
  loss of recall maps the record to its carrier.
- **Why it matters.** Insects store home and food vectors and recall them by place, but
  the store for long-term vectors is unidentified. Chickadee barcodes give each cache a
  content-independent identifier, which meets the first of Gallistel's demands for an
  addressable memory, but retrieval by address, indirection and persistence are untested.
- **Paradigm or method.** Calcium imaging during multi-vector recall; cold anaesthesia;
  chronic hippocampal recordings with optogenetic reactivation in caching birds.
- **Evidence now.** E01-03 (B, replicated with caveats; each operation shown in one study); E01-29 (B); E07-23 (B,
  single study).
- **Key citations.** [@patel2024parallel; @yilmaz2022cold; @stone2017anatomically;
  @chettih2024barcoding; @payne2025remote]
- **Chapters.** 03 (§2, §3, §9), 08 (§8.8), 13 (§9).

#### Q-07. Do animal calculators operate on values never experienced?

- **Question.** Do Clark's nutcrackers trained on the halfway rule over 40 to 80 cm search
  at the midpoint of 20 cm and 160 cm arrays, do bees take a correct novel shortcut between
  two vectors acquired in separate sessions with no shared landmarks visible and views
  controlled, and does manipulating a bird's odometer produce the over- or undershoot that
  path integration predicts?
- **Status.** open.
- **Marr level.** [Marr:C/A]. Transfer to untrained values [Marr:C] diagnoses an operation
  over a variable [Marr:A] only if the design excludes interpolation between stored
  values.
- **Why it matters.** Extrapolation is the strict algebraic criterion. Operations reach
  unencountered values in path integration and, in one species, in the avian map
  calculator, but the halfway-rule transfer is interpolation, which a published critique
  argued averaging stored vectors could produce (the authors replied that two features of
  their data argue against it). A bee shortcut between separately learned vectors would
  decide between a unified metric frame and a toolkit of vectors. Bird path integration is
  reported only at short range and early in development, each by a single laboratory.
- **Paradigm or method.** Extrapolation probes in both directions; separate-session vector
  training with views controlled; treadmill-coupled floors for walking geese or chicks, or
  altered optic flow in flight.
- **Evidence now.** E01-28 (B; one laboratory; interpolation only); E01-09 (C, contested);
  E01-10 (C, failed replication); E01-21 (C, contested); E01-34 (C, contested).
- **Key citations.** [@kamil1997seedstoring; @kamil1999how; @biegler1999how;
  @jones2002comparative; @cheung2014still; @menzel2011common]
- **Chapters.** 03 (§6, §7), 04 (open questions).

#### Q-08. Are the calculators' function forms innate, and their inherited parameters metric?

- **Question.** Is a naive desert ant's first homing run, taken before learning walks
  have widened and with its earlier experience of walking and of compass cues restricted,
  as accurate and as systematically patterned as an experienced forager's, and do bees
  given sun views at only two separated times dance interpolated angles at intermediate,
  unexperienced times?
- **Also covers.** Whether scalar variability is present at the earliest age at which
  interval timing can be trained; whether hybrid migratory directions map linearly from the
  parental directions across their full range, with additive variance; whether juvenile
  cuckoos compensate for a virtual magnetic displacement in orientation cages.
- **Status.** open.
- **Marr level.** [Marr:C/A]. The computation each calculator performs is fixed at
  [Marr:C]; whether its function form is innate is a claim about the algorithm [Marr:A],
  tested on the linking inference that accurate, systematically patterned performance
  without the relevant experience shows that the form was not learned (early use alone is
  not innateness).
- **Why it matters.** The specialised-calculator thesis holds that function forms are
  innate and values are set by experience. This is shown for some systems (a sun-compass
  ephemeris template, controlled-rearing evidence for geometry in chicks) but assumed, not
  tested, for the path integrators and the interval timer; ephemeris parameter fitting
  awaits a test. First-time migrants typically run an inherited, parametric vector, but
  whether it is a metric genetic parameter or a categorical switch is untested.
- **Paradigm or method.** Controlled-experience rearing; restricted sun-view rearing with
  interpolation probes; cross-breeding analyses; virtual magnetic displacement.
- **Evidence now.** E01-01 (A; the integrator is in use from the first excursions, but its
  innateness is untested with experience controlled); E01-08 (B); E01-23 (B); E01-24 (C,
  contested).
- **Key citations.** [@muller1988path; @grob2017role; @fleischmann2018early;
  @collett2023how; @dyer1994development; @towne2008connection; @helbig1991inheritance;
  @thorup2011juvenile]
- **Chapters.** 03 (§2, §5, §6, §11).

#### Q-09. Does acquisition track informativeness at every timescale?

- **Question.** When absolute durations vary over two orders of magnitude at a fixed ratio
  of cycle to trial duration, analysed curve by curve, is trials-to-acquisition invariant,
  and do decile, Weibull and change-point methods classify the same individual acquisition
  records, and records simulated from step and from threshold-plus-gradual generators,
  alike?
- **Status.** open.
- **Marr level.** [Marr:C/A]. That acquisition tracks stored intervals compared by ratio
  [Marr:C] implies learning over stored quantities [Marr:A], the core of the
  anti-associationist argument.
- **Why it matters.** Informativeness and timescale invariance are the quantitative core of
  Gallistel's argument against contiguity-driven strength; the step shape of whole
  individual curves is a separate, contested claim, and Gallistel has co-authored a partial
  revision that keeps a decision process for the onset only. The answer would separate the
  two and measure each method's bias towards steps or ramps.
- **Paradigm or method.** Rodent autoshaping across durations at fixed ratio; method
  comparison on shared datasets with simulated ground truth.
- **Evidence now.** E01-18 (B, replicated with caveats); E01-19 (C, timescale invariance
  contested); E01-20 (B; contingency and revaluation results stand, curve shape contested).
- **Key citations.** [@gallistel2000time; @ward2012conditioned; @lattal1999trial;
  @harris2011acquisition; @harris2022learning; @harris2026information;
  @papachristos2006autoshaped]
- **Chapters.** 03 (§10).

#### Q-10. What implements geometric reorientation, and in what format?

- **Question.** Do lesions of boundary-vector populations abolish geometric reorientation
  while sparing feature-based place recognition, and does children's reorientation by
  surface distance show the ratio signature that an analog code predicts?
- **Also covers.** Whether a task suitable for pre-walking infants shows selective use of
  distance and sense.
- **Status.** open.
- **Marr level.** [Marr:A/I]. A selective lesion effect [Marr:I] would tie the
  boundary-geometry computation [Marr:A] to its substrate.
- **Why it matters.** Reorientation is a widely shared, early-available computation over
  extended boundaries; its analog format is inferred rather than diagnosed, strict
  encapsulation is refuted, and in mice geometry-aligned hippocampal maps predict search in
  one study. No reorientation data for pre-walking infants were found.
- **Paradigm or method.** Targeted lesions or silencing in rodents; parametric
  surface-distance manipulations in children; looking-time or reaching tasks in infants.
- **Evidence now.** E01-12 (B); E01-13 (C, contested alternatives); E01-14 (B); E04-11 (C,
  contested); E04-12 (B).
- **Key citations.** [@hermer1994geometric; @lee2012navigation; @julian2015place;
  @keinath2017environmental; @lever2009boundary; @cheng2013years]
- **Chapters.** 03 (§8), 05 (§5).

#### Q-11. Is animal symbol-like computation restricted to its domain?

- **Question.** Do animals reuse a learned structured operation or role structure in a new
  domain without retraining: do pigeons trained on the open-field halfway rule learn to
  choose the midpoint of two trained durations faster than pigeons trained on a fixed
  landmark vector, do baboons learn an arbitrary two-level token ordering faster when it
  mirrors matrilineal rank, and do the same jays, lemurs or wasps transfer a transitive
  order between a social and an arbitrary-stimulus format?
- **Also covers.** Whether, within subjects, scores on relational matching, transitive
  inference and four-cup disjunction covary (one relational mechanism) or dissociate
  (domain-specific mechanisms); whether crow nidopallium or monkey prefrontal neurons signal
  same versus different in a code that abstracts over number, colour and shape; whether
  brief non-relational training of the Kroupin–Carey type produces spontaneous relational
  matching in monkeys that otherwise fail it; whether transitive transfer shows
  ternary-binding costs; whether any animal transfers a learned structured operation across
  core domains without retraining.
- **Status.** open.
- **Marr level.** [Marr:C/A]. Savings are measured in behaviour [Marr:C]; they bear on
  whether one operation over variables serves several domains [Marr:A] on the linking
  inference that faster learning without retraining reflects reuse of the same procedure
  rather than a newly learned one.
- **Why it matters.** On present, between-study evidence, animal symbol-like computation
  is general within a domain and restricted across domains, and the classical accounts
  converge on cross-domain combination as the human difference. Savings in a new domain
  would refute the domain-restriction claim; equal learning would support it. No study
  known to the review shows an animal applying a navigation calculator's operation to a
  variable from another domain; the nearest case, one accumulator for counting and timing,
  shares operation and format across both modes.
- **Paradigm or method.** Within-subject transfer designs with savings as the measure;
  matched social and arbitrary formats; recordings during relational tasks across
  dimensions.
- **Evidence now.** E02-23 (A, transitive inference against associative value); E02-24
  (B); E03-32 (A, role-swap playbacks); E02-15 (A, abstract-rule neurons); E02-18 and
  E02-19 (B); E02-34 (C, the relational reinterpretation hypothesis contested).
- **Key citations.** [@meck1983mode; @gallistel2011prelinguistic; @bergman2003hierarchical;
  @bond2003social; @maclean2008social; @tibbetts2019transitive; @kroupin2022find;
  @wallis2001single]
- **Chapters.** 03 (§11), 04 (§5, §10), 06 (§9), 07 (§9).

#### Q-12. Does any animal number code go beyond analog magnitudes, and is it inborn?

- **Question.** Taught count labels one to *n*, will a parrot or ape produce untrained
  labels *n*+1 and *n*+2 for sets controlled for area and density, with ratio-independent
  errors, and does silencing number-tuned neurons in numerically naive crows or chicks
  impair their numerosity judgments?
- **Also covers.** Whether animals that fail sign–numerosity reversal pass it after
  training on several sign systems; whether bees' numerical and zero judgments survive, in
  an independent laboratory, full control of continuous and spatial-frequency cues
  measured with bees' own visual filters; whether the newborn 3:1 number-matching effect is
  replicated by an independent laboratory with rate and total duration dissociated.
- **Status.** open.
- **Marr level.** [Marr:A] for the successor test; [Marr:A/I] for silencing, on the
  linking inference that a code whose silencing impairs judgment is used, not merely
  present.
- **Why it matters.** Number in animals is an abstract variable with analog values; no
  animal induces a successor function, and bidirectional reference fails in the one insect
  test. Number neurons are the strongest implementational evidence for invariant,
  variable-like states, but re-tests of number-tuned units in networks weaken, without
  removing, the challenge that untuned, untrained networks pose to an inborn code, and no
  reply from the number-neuron camp was found.
- **Paradigm or method.** Label training with untrained extension probes; chemogenetic or
  optogenetic silencing in naive birds; preregistered independent replication.
- **Evidence now.** E02-05 (B); E02-09 (C, contested); E02-12 (A); E02-13 (B); E02-14 (B,
  single study); E02-36 and E04-35 (C, contested); E04-08 (A, the analog format of infant
  number); E04-09 (B, replicated with caveats).
- **Key citations.** [@pepperberg2006grey; @howard2019symbolic; @maboudi2021nonnumerical;
  @zanon2026stimuli; @nieder2025numerosity; @kobylkov2022number; @izard2009newborn;
  @kim2021visual; @chapalain2025encoding]
- **Chapters.** 04 (§2, §3, §4), 05 (§4).

#### Q-13. Is there a discrete disjunctive syllogism without language?

- **Question.** In four-cup designs that include converse ("A, so not B") and reversed
  control trials and that measure confidence, do infants, monkeys, and corvids and parrots
  other than the Grey parrot Griffin show a discrete disjunctive syllogism rather than a
  "maybe A, maybe B" strategy over minimal representations of possibility?
- **Also covers.** Which outcome surprises 12-month-olds in scenes where a one-to-one
  mapping account and the disjunctive-syllogism account predict different looking; whether
  infants' first success with *different* coincides with exclusion by negation at 17 to 20
  months.
- **Status.** open.
- **Marr level.** [Marr:A].
- **Why it matters.** Logical operators are the least secure property of the language of
  thought. Carey finds no good evidence for non-linguistic reasoning with the disjunctive
  syllogism; if she is right, a strong form of the view that a language of thought precedes
  natural language fails for connectives. Exclusion is widespread, but exclusive
  disjunction is contested because primates largely fail the converse inference, and
  first-year looking and pupil data fit both logical operators and a one-model account.
- **Paradigm or method.** Four-cup tasks with converse and reversed controls; post-decision
  wagering; looking-time designs in which the accounts diverge.
- **Evidence now.** E02-26 (B); E02-27 (B, single study); E02-28 (C, contested); E04-18
  (C, contested); E04-19 (B; search tasks place exclusion at 17 to 20 months); E06-31 (C).
- **Key citations.** [@carey2023nonlinguistic; @cesanaarlotti2018precursors;
  @feiman2022development; @mody2016emergence; @gautam2021monkeys; @jones2025contrasting;
  @pepperberg2019logical]
- **Chapters.** 00 (§3), 04 (§6), 05 (§8), 13 (§8.4).

#### Q-14. Do infants learn rules over variables?

- **Question.** Does a preregistered multi-laboratory study find infants generalising
  abstract structure to new tokens, with neural measures (EEG mismatch to new-token ABA and
  ABB items) or with meaningful stimuli, and do infants learn a non-identity rule (AB then
  BA, with new tokens) that an identity detector cannot represent?
- **Also covers.** Whether an independent laboratory replicates any of the three remaining
  single studies (the bidirectional EEG label–structure mapping at 5 months, hierarchical
  repetition patterns at 7 months, a rule over *same* but not *different*), in designs that
  separate a rule over variables from identity-based perceptual primitives.
- **Status.** partly answered. The looking-time ABA/ABB effect failed a close four-lab
  replication with the original stimuli and a 30-lab registered-report conceptual
  replication (no effect in 30 of 31 samples), and a one-laboratory follow-up found no rule
  learning; the neural, meaningful-stimulus and non-identity versions remain open.
- **Marr level.** [Marr:A], with [Marr:A/I] for the EEG version, on the linking inference
  that a mismatch response to new-token items indexes a represented structure rather than
  an identity detector.
- **Why it matters.** This was the flagship infant test of operations over variables.
  Pre-linguistic infants now have no positive A-rated row for any criterion, and the
  remaining evidence rests on identity relations, so none of it separates a rule over
  variables from an identity detector. The architectural argument for operations over
  variables stands independently of this evidence. No reply by the original authors to
  either replication was located (search of 7 December 2026).
- **Paradigm or method.** Multi-laboratory EEG with new-token items; designs with
  non-identity relations; preregistered replications of the three single studies.
- **Evidence now.** E04-14 (C, failed replication), set against a meta-analysis of 63
  experiments that found a small positive effect (g = 0.25), most likely with meaningful
  stimuli; the replicating teams leave open that the task is not a sensitive assay or that an
  unidentified stimulus or design property impeded learning, concessions that do not restore
  the effect. E04-15 (B, replicated with caveats: the newborn results come from one group,
  and the EEG binding result is a single study whose canonical-order effect was replicated
  within the study); E04-16 (C, single study); E04-17 (B).
- **Key citations.** [@marcus1999rule; @rabagliati2019profile; @geambasu2023robustness;
  @visser2026manybabies; @wagner2026stability; @gervain2008neonate; @kabdebon2019symbolic;
  @kovacs2014hierarchical; @hochmann2018infants; @endress2009perceptual]
- **Chapters.** 00 (§3), 01 (§5), 05 (§7), 13 (§10).

#### Q-15. Are infant core representations conceptual, and are infant event roles abstract?

- **Question.** Can a core-system representation enter an inference outside its input
  domain while keeping its signature limit, as the conceptual reading of core knowledge
  allows and the perceptual reading forbids, and does the agent–patient structure reported
  at 7 months extend to non-social events in a paradigm other than launching reversal?
- **Also covers.** Whether goal encoding survives a multi-laboratory replication with path
  and goal manipulated orthogonally.
- **Status.** open.
- **Marr level.** [Marr:C/A]. Whether a core representation serves inference outside its
  input domain concerns its content and use [Marr:C]; the signature limit is the
  algorithmic marker [Marr:A], on the linking inference that a representation that keeps its
  limit in the new inference is the same core representation rather than a newly built
  one.
- **Why it matters.** Whether core knowledge is perceptual or conceptual is unresolved
  (Spelke places it between perception and explicit concepts, Carey now on the perceptual
  side). Goal encoding is contested, helper preference failed a 37-laboratory test,
  abstract agent and patient roles rest on one study of social events, and a launching
  role-reversal effect failed to replicate, which its replicators think more likely a fault
  of the paradigm than of infants' capacity.
- **Paradigm or method.** Cross-domain inference tasks that preserve set-size or ratio
  limits; multi-laboratory replications with orthogonal manipulations; non-social event
  stimuli.
- **Evidence now.** E04-20 (C, failed replication); E04-21 (B); E04-22 (B, single study).
- **Key citations.** [@spelke2024precis; @carey2024role; @papeo2024abstract;
  @woodward1998infants; @gergely1995taking; @lucca2025infants]
- **Chapters.** 05 (§2, §6).

#### Q-16. Does any animal compose meaningful units hierarchically?

- **Question.** Do Japanese tits respond to an ABC-D sequence followed by a third
  meaningful call as a hierarchical rather than a flat combination rule predicts, and can a
  dolphin, sea lion, bonobo or gifted dog interpret an instruction whose argument is an
  embedded relational phrase with novel fillers while succeeding on matched flat controls?
- **Also covers.** Whether tits' responses to ABC-D under conflicting context cues match
  Minimal Compositionality or Bird Implicatures; whether bonobo non-trivial
  compositionality survives a preregistered, dependence-respecting permutation analysis on
  new data and playback tests; whether a call's evoked referent can occupy different roles
  (target to approach versus danger to avoid) depending on the call it combines with;
  whether an associative account fitted to a language-trained sea lion's or dolphin's
  training history predicts its responses to novel reordered, deleted or added signs, and
  to non-adjacent units, as well as a two-rule grammar does.
- **Status.** open.
- **Marr level.** [Marr:A].
- **Why it matters.** Animals combine meaningful calls under ordering constraints, and
  trained and wild animals show role–filler independence over fixed-arity structures, but
  no combination is shown to be hierarchical, recursive or productive beyond two units,
  and no animal shows constituency that can be embedded in a further combination. The
  bonobo claim is contested by a re-analysis, and represented roles are contested for the
  sea lion.
- **Paradigm or method.** Playback experiments with embedded sequences; preregistered
  permutation analyses; embedded-argument instructions with flat controls; model
  comparison against fitted associative accounts.
- **Evidence now.** E03-20 and E03-21 (B); E03-22 and E03-23 (C, contested); E03-27 (C,
  single study); E03-28 (B); E03-32 (A, role structure in social knowledge).
- **Key citations.** [@suzuki2016experimental; @suzuki2018alarm; @schlenker2023abcd;
  @berthet2025extensive; @wartel2026structure; @herman1984comprehension;
  @schusterman2002cognitive; @truswell2017dendrophobia]
- **Chapters.** 04 (§8), 06 (§6, §7, §8).

### RQ3. Human singularity: bootstrapping, recursion and language

#### Q-17. Can bootstrapping increase expressive power?

- **Question.** Under a definition of expressive power that both Carey and Rey accept, can
  Quinian bootstrapping be specified as an algorithm whose output provably expresses
  distinctions that its inputs cannot, for the integers and for a non-numerical case such
  as density, or can it be proved that no such algorithm exists?
- **Status.** open.
- **Marr level.** [Marr:C] for expressive power, a property of what a system can
  represent; the bootstrapping procedure itself is [Marr:A].
- **Why it matters.** This decides concept nativism versus bootstrapping. The developmental
  facts are largely agreed, but their interpretation is not: Rey's and Rips's objections
  concern what a hypothesis space can contain, Carey's evidence concerns which
  representations children use and when, and an algorithm exists only for the analogical
  sub-step and the integer case. Outside number there is no axiomatisation against which a
  deviant interpretation could be tested.
- **Paradigm or method.** Formal analysis in the theory of definability; models of the
  integer case and of density under the agreed definition.
- **Evidence now.** E12-10, E12-11 and E12-12 (all C, contested).
- **Key citations.** [@fodor1975language; @carey2009origin; @rey2014innate;
  @rips2006giving; @rips2008numerical; @carey2015theories; @piantadosi2012bootstrapping;
  @rips2013statistical; @beck2017bootstrapping]
- **Chapters.** 01 (§7), 07 (§2, §3), 13 (§5).

#### Q-18. Which logical and numerical resources precede the count list?

- **Question.** Before they learn the count list, do children show, in tasks that do not
  require number words, exact representations of one to four, operations on sets and a
  successor-like operation, and can it be proved of the resources so identified that they
  do, or do not, suffice to express the natural numbers?
- **Status.** open.
- **Marr level.** [Marr:C/A]. The inventory of representations is algorithmic [Marr:A];
  whether it suffices is a question of expressive power [Marr:C].
- **Why it matters.** Carey concedes, conditionally, that if the initial state can already
  express arithmetic she would no longer claim that learning the integers increases
  expressive power, while noting that her critics give no evidence for it. A rival nativism
  posits ONE plus a successor-like operation, which Carey criticises for lacking
  ontogenetic evidence.
- **Paradigm or method.** Tests of set operations, exact-number reasoning and quantifier
  comprehension in children before the cardinal-principle transition; groups whose
  languages have few number words.
- **Evidence now.** E06-01 (A); E06-02 (B; the successor function is mastered years after
  the cardinal-principle transition); E06-03 (C, contested); E06-04 (B).
- **Key citations.** [@carey2015theories; @leslie2008generative; @carey2009number;
  @spelke2017core; @gordon2004numerical; @spaepen2011number]
- **Chapters.** 01 (§7), 07 (§2), 13 (§5).

#### Q-19. Do public notations construct new concepts?

- **Question.** Does training on an artificial count list with transparent recursive
  morphology accelerate successor-function knowledge relative to an opaque list of equal
  length, and does training that builds a placeholder notation for density or fractions
  yield larger, more transferable conceptual change than matched training on the same
  facts without the notation?
- **Also covers.** Whether children who fail picture–word reference also fail scale-model
  use (one symbolic-construal capacity); whether the 3- to 4-month words-versus-tones
  categorisation effect survives a preregistered multi-laboratory replication.
- **Status.** open.
- **Marr level.** [Marr:A].
- **Why it matters.** In the integer case the constructor is a public, ordered numeral
  notation, verbal or iconic and learnable in adulthood. Beyond the integers, conceptual
  change follows the placeholder pattern, but its mechanism is specified only
  computationally, its starting concepts are task-dependent and its endpoints coexist with
  earlier theories. A causal training study would test the constructor's role directly.
- **Paradigm or method.** Randomised training studies with matched controls; preregistered
  multi-laboratory replications of infant label effects; within-child batteries of
  pictorial and scale-model reference.
- **Evidence now.** E06-02 (B); E06-06 (C, contested); E06-08 (B); E06-09 (C, contested);
  E06-10 (B); E04-06 (B).
- **Key citations.** [@carey2009origin; @davidson2012learning; @cheung2017infinity;
  @flaherty2011numerosity; @smith1985differentiation; @smith2005never;
  @preissler2004pictures; @deloache2000dual; @ferry2010categorization]
- **Chapters.** 05 (§9), 07 (§2, §3).

#### Q-20. Is natural language needed to run thought, or only to build it?

- **Question.** Do adults who acquired a first language late, or never acquired a
  conventional one, solve bracketed arithmetic, algebra, non-verbal second-order false
  belief and non-verbal purely deductive tasks at the level of adults with severe aphasia,
  with schooling matched, and does verbal shadowing, in a preregistered multi-site study
  with load-matched spatial shadowing and several room sizes, selectively disrupt adults'
  conjunction of geometry and landmark?
- **Also covers.** Whether 12-month-olds compose kind and number in a purely visual task
  with no labels; whether Hai||om children, retested on Haun and colleagues' instructed
  frame-switching test rather than a preference task and with instructions that avoid
  left/right words, switch to an egocentric frame as Tseltal-speaking children did.
- **Status.** partly answered. The adult online version has failed so far: the verbal
  shadowing effect held with incidental but not explicit instructions, was matched by
  spatial shadowing and vanished in a larger room, and people with severe aphasia integrated
  the cues like controls in a small lesion series. The proponents have recast the claim as
  a developmental one; no direct reply to the room-size failures was located. The
  developmental and deprivation versions remain open.
- **Marr level.** [Marr:A].
- **Why it matters.** It separates the language of thought prior to natural language,
  natural language as the online medium of combination, and natural language as the
  builder of representations that later run without it. The evidence now favours the
  first for the adult vehicle and the third for particular concepts (false belief, with a
  sensitive period; exact number, built by any count list), but the deprivation samples are
  small and confounded with schooling, every infant demonstration of cross-domain
  composition used words as input, and the claim that a particular language causes a
  durable difference in spatial frames of reference is contested.
- **Paradigm or method.** One matched battery across late-first-language, homesigning and
  aphasic adults; a multi-site dual-task study; a label-free composition task in infants;
  instructed frame switching.
- **Evidence now.** E04-13 and E06-11 (C, failed replication); E06-12 (B); E06-21 (A,
  replicated with caveats); E06-04 (B); E06-17 (B, single studies); E06-38 (C, contested);
  E04-22 (B, single study).
- **Key citations.** [@hermervazquez1999sources; @ratliff2008language;
  @hupbach2007spatial; @bek2010language; @gagne2017visible; @pyers2009language;
  @spaepen2011number; @pomiechowska2024early; @spelke2022babies; @haun2011plasticity;
  @li2018competing; @kisa2026cognitive]
- **Chapters.** 05 (§5, §9), 07 (§4, §5, §10), 13 (§8.1, §8.4).

#### Q-21. Does the inferential core of deduction need the language network?

- **Question.** Do people with severe aphasia, in a series larger than two, perform at
  control level on a non-verbal, purely deductive task (for example a pictorial contrast of
  modus ponens and modus tollens), and does an independent stimulation study larger than 15
  adults, inhibiting language regions beyond BA 44, again spare deduction while impairing
  language tasks?
- **Also covers.** Whether severe aphasia impairs the generation of deductive conclusions
  while sparing their evaluation, a reconciliation that Monti and Osherson raise and argue
  against but that no aphasia study has tested; whether, with individual functional
  localisers, the left inferior frontal voxels active in syllogism and
  conclusion-generation tasks are language-selective or multiple-demand; whether
  structure-dependent calculation survives severe agrammatism in an independent series.
- **Status.** open.
- **Marr level.** [Marr:A/I]. Spared deduction with impaired or blocked language
  [Marr:I] bears on necessity [Marr:A]; impaired deduction with spared language bears only
  on whether language is sufficient.
- **Why it matters.** The claim that deduction does not require the language network rests
  on one stimulation study of 15 adults, which its authors call preliminary, and on two
  aphasic patients who were given rule induction and matrix reasoning but no purely
  deductive task; neither line has been independently replicated. The imaging is contested
  and bears on engagement, not necessity, and the prefrontal lesion study shows only that
  language is not sufficient for deduction. Network non-overlap licenses at most a
  necessity claim, never a claim about format.
- **Paradigm or method.** Aphasia series with non-verbal deductive tasks; inhibitory
  stimulation of several language regions; individual-localiser reanalysis of
  deduction paradigms.
- **Evidence now.** E09-05 (B, single study); E06-18 (A for non-engagement by arithmetic
  and mathematics; its deduction imaging is contested); E06-19 (C, contested); E09-07 (C,
  contested); E09-04 (B, single study, for calculation).
- **Key citations.** [@coetzee2022dissociating; @kean2026evidence; @monti2009boundaries;
  @monti2012logic; @prado2011brain; @reverberi2007neural; @reverberi2009cortical;
  @goel2000dissociation; @fedorenko2012language; @varley2005agrammatic]
- **Chapters.** 00 (§3), 01 (§11), 02 (§5), 07 (§5), 10 (§2), 13 (§8.2).

#### Q-22. Why do the aphasia studies disagree on relational reasoning?

- **Question.** Does the relational-reasoning deficit found in aphasic patients in a group
  of 107 left-hemisphere stroke patients, but not in two selected patients with severe
  aphasia who scored above age norms on matrix reasoning, survive non-verbal cueing of task
  goals, removal of verbal working-memory demands and matched items, and does it track
  multiple-demand rather than language-network damage when lesions are weighted by the two
  networks' maps?
- **Status.** open.
- **Marr level.** [Marr:A/I]. Lesion–deficit patterns [Marr:I] bear on whether relational
  reasoning draws on the language network's computations [Marr:A] only on the assumption
  that damage subtracts components without creating new processes, and only once task
  demands such as verbal working memory and goal maintenance are controlled.
- **Why it matters.** The necessity claim does not extend to reasoning in general:
  relational reasoning and card sorting are the counter-case. The verbal working-memory or
  inner-speech account of that counter-evidence is the authors' suggestion, untested, and
  the reply that fluid-intelligence loss tracks multiple-demand rather than language damage
  rests on a separate sample. The answer decides how far the language–thought dissociation
  extends.
- **Paradigm or method.** Re-testing of unselected aphasic groups with non-verbal cueing
  and matched items; lesion-network mapping.
- **Evidence now.** E06-20 (C, contested); E09-07 (C, contested); E09-01 (A).
- **Key citations.** [@baldo2010relational; @baldo2005problem; @baldo2015impaired;
  @kean2026evidence; @woolgar2018fluid]
- **Chapters.** 01 (§11), 07 (§5), 10 (§2), 13 (§8.1).

#### Q-23. Is the human advantage in recursion and compression categorical?

- **Question.** Can an animal trained on centre-embedded sequences of depth 2 produce
  correctly paired sequences of depth 4 or more with novel tokens, above what
  bounded-memory models fitted to its training data predict, and do baboons or macaques
  trained to criterion on sequence and shape tasks show performance graded by minimum
  description length?
- **Also covers.** Whether macaque prefrontal population codes during mirror sequences show
  last-in, first-out organisation or an item-by-position code that fails beyond trained
  lengths; whether macaques can apply a learned negation operator to an already composed
  expression ("not (red and square)"); whether crows show a geometric regularity effect with
  the full eleven-shape set and the 33% deviant, with variance explained by a symbolic model beyond a
  perceptual one; whether any non-human species shows the effect by touch; whether, under
  matched training, the human advantage in spontaneous transfer is categorical or one of
  acquisition rate; whether very long-range song structure (for example the canary's)
  requires a supra-regular grammar once bounded-memory regular grammars are fitted to the
  same data.
- **Status.** open.
- **Marr level.** [Marr:A].
- **Why it matters.** Trained macaques, baboons and crows produce mirror and
  centre-embedded sequences; macaques transferred one untrained length beyond training (one
  macaque two), while monkeys and crows on the bracket task were tested only at the trained
  depth (the crows' raised depth of three pairs was trained before testing), and humans
  differ in speed, spontaneity, chunking and compression; whether the animal successes are
  recursive is untested at depths well beyond training. The geometric
  regularity effect is a graded human advantage, not a categorical signature, and model fit
  alone cannot diagnose a symbolic code. The uniqueness of Merge over meaning-bearing units
  is unrefuted but partly protected by its definition.
- **Paradigm or method.** Depth generalisation with novel tokens against fitted
  bounded-memory baselines; prefrontal population recordings; training curves on tasks
  graded by description length; tactile shape tasks.
- **Evidence now.** E03-09 and E03-10 (B); E03-11 (C, contested, includes an associative
  account of crow responding); E03-12 (B); E06-13 and E06-14 (B); E01-36 and E01-37 (B);
  E01-38 (C); E03-16 (B); E03-17 (C); E03-24 (C, single studies); E03-08 (B, birdsong at
  most regular).
- **Key citations.** [@ferrigno2020recursive; @liao2022recursive; @rey2023associative;
  @jiang2018production; @dehaene2022symbols; @sablemeyer2021sensitivity;
  @sablemeyer2026comparing; @li2026continuity; @schmidbauer2025crows;
  @sablemeyer2025response] (the last a preprint); [@adriano2025sensitivity;
  @antoun2026processing; @berwick2011songs]
- **Chapters.** 01 (§8), 04 (§9), 06 (§2–§5, §10), 07 (§6).

#### Q-24. Is an attitude-embedding format uniquely human?

- **Question.** Does the depth of recursive mindreading correlate within individuals with
  recursion depth in centre-embedded spatial sequences, and do great apes show
  belief-based anticipation in a multi-site, preregistered design with the
  anticipatory-looking confounds removed?
- **Status.** open.
- **Marr level.** [Marr:A].
- **Why it matters.** The best candidate for a uniquely human operation in this domain is
  a format for embedding attitudes, not mentalising depth, and its uniqueness rests partly
  on the absence of animal tests. False belief appears to be built with the help of
  language, with a sensitive period, but not run in it; on the aphasia side this rests on
  three single cases, one of them for second-order belief.
- **Paradigm or method.** Individual-differences designs crossing social and non-social
  recursion; multi-site ape studies on the ManyBabies model.
- **Evidence now.** E06-21 (A); E06-22 (C, contested); E06-23 (B); E06-24 (C, contested);
  E06-25 (C, contested); E06-17 (B, single studies).
- **Key citations.** [@wilson2023recursive; @devilliers2007interface; @krupenye2016great;
  @kano2019great; @kulke2018implicit; @apperly2006intact; @schuwerk2025action] (the last a
  preprint)
- **Chapters.** 07 (§7).

#### Q-25. Is structured counterfactual inference uniquely human?

- **Question.** Can any animal compute the value of a never-experienced counterfactual
  action from a learned causal structure that changes between training and test, and does
  adults' counterfactual accuracy fall with the number of causal steps between antecedent
  and consequence when question order, which can make adults backtrack, is controlled?
- **Also covers.** When question order makes adults backtrack; whether rats' discounting
  of self-produced cues survives a design in
  which the intervention does not use a response that competes with food-well approach;
  whether monkey orbitofrontal or prefrontal neurons represent the outcome of a
  counterfactual intervention differently from a displayed foregone outcome.
- **Status.** open.
- **Marr level.** [Marr:C/A]. The value or accuracy of a counterfactual answer is measured
  in behaviour [Marr:C]; it diagnoses an operation over a structured causal model [Marr:A]
  only when the structure changes between training and test, so that the answer cannot have
  been stored from experience.
- **Why it matters.** Structured counterfactual inference is the strongest candidate for a
  uniquely human inferential operation, but animals show only its components and the
  operation itself has never been tested in them, so the candidacy rests on an untested
  gap, not on animal failures. Adults meet four of the five diagnostics, only across
  separate studies; multi-step propagation has not been shown in adults reasoning without
  an explicit procedure: no study reports accuracy by number of causal steps,
  diamond-structure answers are mixed (most fit reasoning along the untouched path, which
  the authors read as local rather than whole-model updating), and the only adult data on
  longer structures come from two causal-inference experts following reasoning guidelines.
- **Paradigm or method.** Two-step tasks whose causal structure changes between training
  and test; rat intervention designs without response competition; parametric multi-step
  causal chains in adults.
- **Evidence now.** E02-29 and E02-30 (C, contested); E06-30, E06-31 and E06-35 (C,
  contested); E06-32 (B); E06-33 (B, single study).
- **Key citations.** [@blaisdell2006causal; @dwyer2009causal; @byrne2005rational;
  @rafetseder2013counterfactual; @gerstenberg2013back; @rips2013inference;
  @redshaw2016children; @hayden2009fictive; @chen2025counterbench]
- **Chapters.** 04 (§7), 07 (§8).

### RQ4. The reasoning boundary

#### Q-26. Can a trained network be systematic by its architecture?

- **Question.** Can a trained network be shown, by proof, by ablations across arbitrary
  changes of its training distribution, or by a preregistered split whose test grammars
  differ from every meta-training grammar in a specified structural respect (with human
  controls on identical items), to generalise systematically at human accuracy?
- **Status.** partly answered, for one model only. A single peer-reviewed re-test found
  that the meta-learned model struggles with rules that are even slightly out of
  distribution and is unsystematic on many within-distribution problems, and a preprint
  position paper agrees; no reply by the model's authors was located, and the matrix rates
  the meta-learned-systematicity rows contested. The structural split with human controls
  has not been run.
- **Marr level.** [Marr:C/A]. Behavioural generalisation [Marr:C] is evidence about the
  architecture [Marr:A] only if it survives changes to the training distribution, which is
  the content of the nomological criterion.
- **Why it matters.** On Fodor and McLaughlin's criterion the systematicity challenge is
  unmet; meta-learned systematicity is its strongest challenge, but the training stream is
  sampled from explicit grammars, and whether the network represents the grammar's
  variables is untested. Aizawa argues that the argument sets a standard that classicism
  cannot meet either; Hadley replied that Aizawa's standard is one that many accepted
  scientific explanations could not meet.
- **Paradigm or method.** Preregistered structural splits with human controls; formal
  analysis; ablation over training distributions.
- **Evidence now.** E08-12 (C, contested); E12-17, E12-18 and E12-20 (C, contested); E08-13
  (B, single study, human few-shot instruction learning).
- **Key citations.** [@fodor1988connectionism; @fodor1990connectionism; @lake2023human;
  @goodale2026fodor; @woydt2025fodor] (the last a preprint); [@aizawa1997explaining;
  @hadley1994systematicity; @hadley1997explaining]
- **Chapters.** 00 (§3), 01 (§3), 09 (§4, §5), 13 (§11).

#### Q-27. Does any learner without built-in hierarchy acquire hierarchical syntax from a child's input?

- **Question.** Trained only on a child's quantity of child-directed speech (the 5 to 8.5
  million words used so far, up to 10⁸ words), does any network without an explicit
  hierarchical bias generalise question formation consistently hierarchically, without
  task-specific training children do not receive, and acquire filler–gap dependencies,
  islands, across-the-board extraction and parasitic-gap constraints?
- **Also covers.** Whether a learner with a hierarchical but not language-specific bias
  acquires auxiliary fronting, negative-polarity licensing and across-the-board constraints
  together; whether the language-modelling objective's advantage on synthetic data survives
  at child scale.
- **Status.** partly answered. Networks without built-in hierarchy trained on child-sized
  corpora failed on parasitic gaps and across-the-board extraction; yes/no question
  formation is contested, since in one study such networks chose a linear rule, while
  deeper encoder–decoder models pretrained on 5 million words of child-directed speech
  showed a majority (0.73), not a consistent, hierarchical preference; language models
  learned filler–gap dependencies and islands from adult text
  (the smallest at about an eight-year-old's input). The consistent-generalisation version
  is open.
- **Marr level.** [Marr:C], bearing on [Marr:A] through the linking inference that the
  rule a learner adopts on ambiguous data reveals its inductive bias.
- **Why it matters.** The strongest current form of the poverty-of-the-stimulus argument
  concerns the learner, and the claim that language models have "overturned" impossibility
  claims is answered only for the constructions tested at child scale.
- **Paradigm or method.** Controlled-input training at child scale across architectures
  and objectives, evaluated on question formation, islands, across-the-board extraction and
  parasitic gaps.
- **Evidence now.** E05-01 (B); E05-02 (C); E05-03 (B); E08-14 (C); E09-18 (B, single
  study); E09-19 and E09-20 (C, contested); E09-21 (B); E12-07 and E12-08 (C); E12-09 (B).
- **Key citations.** [@crain1987structure; @yedetore2023poor; @mueller2023plant;
  @mccoy2020syntax; @wilcox2024using; @lan2024large; @mahowald2024dissociating;
  @ahuja2025learning]
- **Chapters.** 02 (§3), 09 (§7), 10 (§6).

#### Q-28. Do learners show the matched constituency-versus-count asymmetry?

- **Question.** Do human and model learners show an asymmetry (in accuracy, learning speed,
  response time or Broca's-area recruitment) between agreement markers placed at a
  constituency-defined offset and at a matched count-defined offset, with complexity and
  information locality controlled and, for models, across at least eight typologically
  diverse languages?
- **Also covers.** Whether the Broca's-area signature for possible versus impossible rules
  replicates with preregistered rule sets, more than 40 participants and localisers defined
  in each participant, in adults and school-age children, and whether it is confined to the
  language network; whether a model's internal state predicts the language network's
  selective response to structure beyond sentence length, position and static embeddings;
  whether a model shows a distinct internal mechanism for the constituency-based rule (the
  review's further condition, not Hunter's).
- **Status.** open. "Equal facility" for possible and impossible languages is false as
  stated, but the matched contrast has not been tested in any model or human.
- **Marr level.** [Marr:A] for learnability and [Marr:I] for recruitment; both bear on
  [Marr:C] (the class of possible languages) through the linking inference that an
  asymmetry in learning reveals a constraint on what the learner can represent.
- **Why it matters.** This is the impossible-languages argument restated as a testable
  claim. In humans only a word-counting rule defeated every learner, other count-based
  rules were learned to high accuracy, and the clearest contrast is neural and in
  processing speed, from few, small, unreplicated studies. In models, graded differences do
  not isolate structure dependence, a nine-language extension found no systematic
  separation while a twelve-language study gives partial support with biases weaker than
  human learners', and in a preprint the reverse and hop gaps narrow with model size while
  the shuffle gap persists. Whether impossibility is a difference of kind or of
  degree is disputed; Hunter does not require a categorical gap.
- **Paradigm or method.** Matched artificial-language learning with fMRI and individual
  localisers; matched model training across languages; both preregistered.
- **Evidence now.** E05-06 (C, single study); E05-07 (B); E05-08 (B, single study); E09-08
  (C); E09-09 (B); E09-10 and E09-11 (B, single studies); E09-13 to E09-17 (C); E09-34 (C).
- **Key citations.** [@musso2003broca; @tettamanti2002neural; @smith1993learning;
  @chomsky2023noam] (the last non-peer-reviewed); [@kallini2024mission; @hunter2025kallini; @ziv2026biasless;
  @bowers2026studies; @yang2025anything; @kallini2026language; @futrell2026fight;
  @jia2026scaling] (the last a preprint); [@schrimpf2021neural]
- **Chapters.** 02 (§8), 10 (§4, §5).

#### Q-29. Do models separate grammatical competence from performance?

- **Question.** Given extra computation (more layers, recurrence or intermediate generated
  steps), do a model's errors on centre-embedded and nested-agreement sentences recover as
  human performance errors do, and do the reported yes-bias, instability and nested-
  dependency failures survive when humans and models receive identical read-outs,
  instructions and repetition protocols?
- **Also covers.** Whether, when content words are replaced by unseen strings, a model's
  interpretation of novel combinations (agent and patient, scope, binding) stays stable
  across repetitions and read-outs and matches children's interpretations of the same
  items.
- **Status.** open.
- **Marr level.** [Marr:C], bearing on [Marr:A] through the competence–performance
  distinction: recovery with added resources would show that a failure reflects a resource
  limit rather than the absent rule.
- **Why it matters.** A model of linguistic competence would need a competence–performance
  separation and grammaticality independent of likelihood. Symbolic-side tests report
  instability, a yes-bias and nested-dependency failures, but the results depend on the
  read-out and, in Transformers, on prompting: two-shot or eight-shot prompts let a larger
  model beat human error rates on the long-nested stimuli, where a reanalysis found humans
  not clearly above chance on the hardest structures on first encounter, and a preprint finds most of 12 models below chance at
  intermediate depths zero-shot, with the best two reaching parity with humans, not beyond,
  when prompted.
- **Paradigm or method.** Matched human–model protocols; resource manipulations.
- **Evidence now.** E09-24, E09-25 and E09-26 (C, contested); E09-27 and E09-28 (B, single
  studies); E09-30 and E11-08 (B).
- **Key citations.** [@dentella2023systematic; @dentella2025language; @lampinen2024can;
  @zhang2026humanlike] (the last a preprint); [@lakretz2021mechanisms; @hu2024language]
- **Chapters.** 10 (§7), 12 (§12.7).

#### Q-30. Do reported successes survive the invariance and coherence diagnostics?

- **Question.** Do the strongest reported successes of trained networks hold when every
  lexical item is replaced by an unseen character string (dynamic least-to-most prompting
  on COGS structural cases), when converse inference is tested for three-place relations
  with novel role assignments in a fully crossed design (reversal-curse mitigations), and
  when reasoning-trained models without an imposed procedure take the CounterBench and
  Corr2Cause renaming tests and models and adults receive premise-relevant theory-of-mind
  perturbations in identical formats?
- **Also covers.** Under which training distributions a model's move-prediction accuracy
  coincides with Myhill–Nerode coherence of its implicit world model, measured as a
  learnability curve over state-space coverage.
- **Status.** open.
- **Marr level.** [Marr:C/A]. Invariance of behaviour to a rule's variable values and to
  irrelevant change [Marr:C] is the symbolic criteria's test for a procedure over variables
  [Marr:A].
- **Why it matters.** SCAN, CFQ and COGS are largely solved, but every method near ceiling
  on the structural splits contains an explicit grammar, parser, decomposition or executor,
  lexical exposure inflates pretrained scores, and whether a network executing a prompted
  decomposition is itself systematic is unresolved. Theory-of-mind and causal successes on
  canonical items fail structure-sensitivity, renaming and coherence diagnostics, and
  imposed symbolic states or procedures restore much of the gap.
- **Paradigm or method.** Lexical-replacement protocols; fully crossed role–filler tests;
  identical-format human–model comparisons; systematic variation of state-space coverage.
- **Evidence now.** E08-08 (B, single study); E08-11 (C, contested); E08-19 and E08-21 (A,
  failure profiles); E08-20 (B); E08-22 (B, mitigations); E08-24 (B); E06-26 (C,
  contested); E06-27 and E06-29 (B); E08-28 (C, contested); E11-29 (B).
- **Key citations.** [@zhou2023least; @drozdov2023compositional; @berglund2024reversal;
  @kitouni2024factorization; @chen2025counterbench; @jin2024large; @vafa2024evaluating];
  [@kim2022uncontrolled; @ullman2023large] (both preprints)
- **Chapters.** 09 (§5, §6, §8, §11, §12).

#### Q-31. Are a reasoning model's intermediate tokens derivations?

- **Question.** With unlimited output tokens and a correct algorithm in the prompt, does a
  reasoning model's per-step error on Tower of Hanoi stay flat as instance size grows, and
  does training a frontier-scale model on olympiad proofs with corrupted intermediate steps
  leave its final-answer accuracy unchanged, as training on corrupted A* traces did?
- **Status.** open.
- **Marr level.** [Marr:C/A]. Flat per-step error would show a resource limit rather than
  an algorithmic one; insensitivity to corrupted traces would show that the trace is not a
  derivation on which the answer depends.
- **Why it matters.** The first test decides the dispute over reasoning models' accuracy
  collapse on puzzles of controllable complexity: its authors read it as a failure to use
  explicit algorithms, a non-peer-reviewed comment attributed part of the Tower of Hanoi
  failure to output-token limits, and a preprint replication found the failures "not
  purely" output constraints. The second decides whether intermediate tokens are
  derivations on which answers depend: they can in principle serve as working memory and add
  expressive power, but because answers survive corrupted traces they are not reliably
  derivations, and the reasoning models evaluated on planning still collapse with plan
  length.
- **Paradigm or method.** Per-step error analysis at controlled instance sizes;
  corrupted-trace training at scale.
- **Evidence now.** E08-17 (B); E08-27 (C, contested); E10-03 (B, single study); E10-06
  (B); E10-09 (B, single study); E10-10 (B); E10-11 (B, single study); E12-27 (B).
- **Key citations.** [@shojaee2025illusion; @valmeekam2025beyond; @kambhampati2025stopa;
  @lehnert2024beyond; @merrill2024expressive]; [@lawsen2025comment;
  @dellibardavarela2025rethinking] (both preprints, the first a non-peer-reviewed
  comment)
- **Chapters.** 09 (§8, §9), 11 (§4).

#### Q-32. Do verifier-trained models acquire new procedures and sound self-verification?

- **Question.** On a problem family defined by a formal grammar, does reinforcement
  learning with verifiable rewards yield a model that solves instances its base model never
  solves at any number of samples *k*, with causal analysis showing a new mechanism rather
  than reweighting of an existing one, and what fraction of natural-language olympiad proofs
  claimed at gold level pass the Lean kernel once formalised?
- **Status.** open.
- **Marr level.** [Marr:C/A]. Solving instances the base model never solves is a
  behavioural result [Marr:C]; that it reflects a new procedure rather than reweighting
  [Marr:A] needs causal analysis, on the linking inference that interventions on aligned
  components identify the procedure (Chapter 12); kernel checking of formalised proofs is a
  verdict on outputs [Marr:C].
- **Why it matters.** Verifier-trained reasoning models narrow the gap most, but where
  guarantees exist they come from symbolic checkers: reinforcement learning against a
  checker puts the checker into training and gives no guarantee at inference. The 2025
  natural-language olympiad proofs are the most direct challenge to the unreliability of
  learned self-verification, but are largely non-peer-reviewed and unguaranteed, and
  independent grading shows answers and valid proofs diverging. Whether such training adds
  procedures is disputed (the pass@*k* boundary dispute).
- **Paradigm or method.** Grammar-defined problem families with pass@*k* analysis and
  causal analysis of base and trained models; formalisation of published proofs.
- **Evidence now.** E08-34 (C, contested); E10-24 (C, contested); E10-25 (B); E10-26 (B,
  single study); E10-27 (C, contested); E10-18 (B, kernel-checked proof search).
- **Key citations.** [@guo2025deepseekr1; @yue2025does; @liu2025prorl; @dekoninck2025open;
  @balunovic2025matharena; @hubert2025olympiad]; [@luong2025advanced] (non-peer-reviewed);
  [@huang2025winning; @petrov2025proof] (both preprints)
- **Chapters.** 09 (§10), 11 (§10).

#### Q-33. Does success at planning track the domain model?

- **Question.** Given Mystery Blocksworld and its 20- to 40-step variants with the PDDL
  description, do human participants show the name-dependence of language models or does
  their success track the domain model, and on one shared instance set how do prompting
  methods, LLM-Modulo, a model trained on validator-filtered traces and a classical planner
  compare on longer plans and obfuscated names in procedurally generated domains?
- **Status.** open.
- **Marr level.** [Marr:C/A]. Invariance of success to structure-preserving renaming
  [Marr:C] is the diagnostic of a procedure over the domain model [Marr:A].
- **Why it matters.** Run autonomously with zero-shot natural-language prompts, GPT-4's
  Blocksworld success fell from 210 of 600 to 1 of 600 under renaming (PlanBench's one-shot
  runs give 206 against 26 of 600); a specialised prompting method reports more on standard
  Blocksworld but is untested on renamed or larger instances, and its comparisons are not
  shown to use the same instances. A human baseline is needed to show that the obfuscation
  test diagnoses symbolic planning in people as well as machines.
- **Paradigm or method.** Matched human study; one benchmark of procedurally generated
  domains with no published instances.
- **Evidence now.** E10-01 and E10-02 (B); E10-06 (B); E10-07 (C, single study); E10-08
  (C, single study); E10-09 (B, single study).
- **Key citations.** [@valmeekam2023planning; @valmeekam2023planbench; @sel2025llms;
  @stechly2024chain; @lehnert2024beyond]; [@valmeekam2024llms] (preprint)
- **Chapters.** 11 (§2, §4).

#### Q-34. Where do the guarantees of generate-and-test architectures break?

- **Question.** On a fixed domain, how fast does the probability that an LLM-Modulo
  generator proposes no valid plan within *k* rounds grow with plan length, how much of a
  verifier-loop gain survives when feedback is reduced to accept or reject across verifiers
  of graded soundness, and what fraction of errors in model-written PDDL domain models,
  goal translations, critics and first-order formalisations are semantic and undetectable
  by validators, as measured by equivalence checking against ground truth?
- **Status.** open.
- **Marr level.** [Marr:C/A]. Completeness curves and error rates are behavioural
  [Marr:C]; they locate where truth-preserving inference is performed [Marr:A] on the
  linking inference that a guarantee holds only for a component whose rules and inputs are
  formally specified.
- **Why it matters.** LLM-Modulo is sound relative to its critics' models and incomplete;
  verifier-loop gains come mostly from sound external tests; and guaranteed
  truth-preserving inference is performed by a discrete component relative to a formal
  statement whose translation from natural language is unverified (in the model-writer
  study every planner failure came from the goal translation). The answers would bound
  incompleteness and locate the residual unreliability.
- **Paradigm or method.** Completeness curves against a classical planner; graded-verifier
  ablations; equivalence checking of formalisations.
- **Evidence now.** E10-04 (B); E10-12 (B, single study); E10-13 (C, single study); E10-14
  and E10-16 (B); E10-20 (A, solver-backed logical reasoning); E10-29 (B, single study).
- **Key citations.** [@kambhampati2024position; @guan2023leveraging; @stechly2025self;
  @zuo2025planetarium; @pan2023logiclm; @olausson2023linc]
- **Chapters.** 11 (§3, §5, §6, §8).

#### Q-35. Can learned components absorb the symbolic one?

- **Question.** Does a network trained on a symbolic engine's input–output pairs
  generalise to held-out structural compositions defined by the engine's grammar, how many
  AlphaGeometry solutions survive, at matched compute on a fresh, independently translated
  problem set, when the learned constructor is replaced by Wu's method or Gröbner-basis
  methods, and does learning-guided program search beat both brute-force search over a
  domain-specific language and direct transduction on a few-shot benchmark that resists
  brute force?
- **Status.** open.
- **Marr level.** [Marr:A] for where the decisive step is performed; the scores themselves
  are [Marr:C].
- **Why it matters.** The review's verdict is that a symbolic component is needed for
  guarantees, which only formally specified components supplied, while for performance
  alone absorption cannot be excluded, because a score does not identify the component that
  produced it. On ARC, program search and transduction each scored about 40% alone in 2024
  and solve different problems, and much of ARC-AGI-1 yields to brute-force search.
- **Paradigm or method.** Training on engine outputs with held-out compositions; matched-
  compute ablations; benchmarks screened against brute-force search.
- **Evidence now.** E10-15 (B); E10-17 (B); E10-19 and E10-22 (B, single studies); E10-23
  (C, single study); E10-28 (C, contested); E08-30 (C, contested).
- **Key citations.** [@kautz2022third; @trinh2024solving; @li2025combining;
  @lample2020deep]; [@sinha2024wus; @davis2019use] (both preprints); [@chollet2024arc]
  (non-peer-reviewed)
- **Chapters.** 11 (§7, §8, §9, §10).

### RQ5. Mechanistic tests

#### Q-36. Do claimed emergent symbolic mechanisms generalise, replicate and exclude shortcuts?

- **Question.** For the indirect-object-identification circuit, binding IDs and
  symbol-abstraction heads, does a linearly aligned high-level model with high
  interchange-intervention accuracy on training fillers keep it on disjoint fillers, lengths
  and compositions, and do symbol-abstraction heads recur in models trained by other groups
  and for other rule types (AAB, ABC) under random-network controls, on-manifold checks
  against parasite pathways and tests against memorised-role and positional rivals specified
  in advance?
- **Also covers.** When training data hold token roles fixed, which conditions make models
  read roles from relations rather than memorise them, and whether an interventional test
  can separate the two without a behavioural out-of-distribution test; whether the
  variables that causal abstraction identifies predict which behavioural diagnostics a
  network passes.
- **Status.** open.
- **Marr level.** [Marr:A/I]. Interventions on activations [Marr:I] license tokened
  constituents [Marr:A] only as strongly as the alignment map is constrained and shown to
  generalise.
- **Why it matters.** Trained networks contain mechanisms with the functional signature of
  symbols, but these are approximate, mixed with other pathways and dependent on seed, model
  and data. The symbol-abstraction mechanism has not been replicated outside its laboratory
  (an earlier independent report rests on attention maps alone), fixed-role training lets a
  memorised-role solution pass standard intervention tests in a preprint, and no mechanism in
  a pretrained language model has been shown to meet all of the chapter's criteria.
- **Paradigm or method.** Preregistered generalisation tests of published alignments;
  independent replication with distributed alignment search and dormant-pathway controls.
- **Evidence now.** E11-17 (B); E11-19 and E11-20 (B); E11-23 (B, single study, one
  laboratory); E11-24 (C, single study); E11-25 (B, single study).
- **Key citations.** [@wang2023interpretability; @feng2024language; @yang2025emergent;
  @alsaeedi2025emergence; @zhang2026emergent] (the last a preprint);
  [@gurarieh2026mixing; @geiger2019posing]
- **Chapters.** 12 (§12.5, §12.6, §12.9), 13 (§11).

#### Q-37. Is there a principled bound that makes implementation claims non-trivial?

- **Question.** Is there a complexity bound on alignment maps, such as a description-length
  penalty, under which randomly initialised networks never reach high
  interchange-intervention accuracy but trained networks that solve the task do, and can the
  same criteria be applied to neural recordings from animals and to networks performing a
  matched abstract-rule task?
- **Also covers.** Which accuracy threshold makes "network N implements algorithm H"
  non-trivial, tested on compiled models with known ground truth; for path integration and
  aⁿbⁿ processing, which candidate substrates satisfy the formal-isomorphism conditions
  together with the constraints of stability, density and energetic cost.
- **Status.** open.
- **Marr level.** [Marr:A/I]. The bound fixes which algorithmic–implementational relations
  count as implementation.
- **Why it matters.** Causal abstraction formalises Marr's algorithmic–implementational
  relation as a family of relations indexed by the class of admissible maps. Unconstrained
  non-linear alignment can map any network that solves the task to any algorithm for it
  under five stated assumptions (an existence proof, with no guarantee that the map is
  learnable or generalises), and such maps aligned randomly initialised networks with
  algorithms for tasks they could not perform, although with held-out names an alignment
  was found for the trained network and not for a random one. The theory's authors answer that an implementation claim is explanatory only
  under further constraints on admissible maps, conceding that linearity, or any such
  constraint, is a substantive assumption. Interpretability illusions, parasite features and
  non-identifiability add further failure modes. Without a bound, mechanistic evidence cannot decide what a network
  implements, and without a shared standard neural and network evidence are not comparable.
- **Paradigm or method.** A theorem, or a systematic sweep over map classes on compiled and
  random networks; a paired study of animals and networks on one task.
- **Evidence now.** E11-01 (B); E11-09 (A, compiled programs); E11-13 (B, single study);
  E11-31 (C, contested); E11-32 and E11-33 (B, single studies); E11-34 (B); E07-33 and
  E07-34 (B, single studies); E02-15 (A).
- **Key citations.** [@geiger2021causal; @geiger2025causala; @geiger2025causalb;
  @sutter2025nonlinear; @makelov2024subspace; @meloux2025everything; @lindner2023tracr;
  @jonas2017could; @piantadosi2024formalising]; [@wu2024reply] (preprint)
- **Chapters.** 00 (§2), 08 (§8.1, §8.9), 12 (§12.2, §12.8, §12.10).

#### Q-38. Does any trained language model keep two nested dependencies apart?

- **Question.** Can causal intervention find, in any trained language model, a mechanism
  that keeps two nested long-range agreement dependencies separate, with both predicted
  above chance and with ablation of separate components (or recursive interchange on a
  reused one) breaking each selectively, and, where two-shot or eight-shot prompts bring
  models to human error rates or beyond, is the mechanism that does so recursive?
- **Also covers.** Whether causal abstraction can find a single number variable that
  mediates agreement across natural and unnatural structures, contrary to the overlap
  Mitchell and Bowers report.
- **Status.** open.
- **Marr level.** [Marr:A/I]. Interventions on located components [Marr:I] bear on whether
  the model's procedure keeps the two dependencies on separate variables [Marr:A], on the
  linking inference that selective breaking by ablation or recursive interchange shows
  separate causal roles.
- **Why it matters.** Language models use hierarchical information for agreement through
  sparse, gated, construction-specific mechanisms. The LSTM mechanism, identified by
  single-unit ablation, correctly predicted its own failure on nested agreement; only that
  failure has an identified mechanism behind it, and no recursive mechanism has been shown
  in any trained language model in the sources reviewed.
- **Paradigm or method.** Interchange interventions on nested-agreement stimuli with
  components located in advance; matched human–model comparisons.
- **Evidence now.** E09-12 (B); E09-30 (B); E09-32 (B); E11-08 (B).
- **Key citations.** [@lakretz2019emergence; @lakretz2021mechanisms;
  @lakretz2022transformers; @lampinen2024can; @zhang2026humanlike] (the last a preprint);
  [@mitchell2020priorless; @finlayson2021causal]
- **Chapters.** 10 (§8), 12 (§12.7).

#### Q-39. Are learned binding codes discrete variables or a graded format?

- **Question.** For binding IDs and abstract-variable subspaces, does moving the aligned
  representation along the subspace switch the retrieved filler categorically or produce
  confusions graded by distance, measured as the departure from an exact discrete
  abstraction?
- **Status.** open.
- **Marr level.** [Marr:A/I]. Format is an algorithmic-level property; it is tested by
  implementational interventions on the hidden state.
- **Why it matters.** Whether a continuous activation subspace implements a discrete
  variable or a graded algorithmic-level format is settled by the dependence of behaviour
  on value class versus graded distance, not by convention; the reported evidence on
  binding leans towards a graded format. The question is the artificial counterpart of the
  distinction between variable, value and vehicle discreteness in brains (Chapter 13, §6).
- **Paradigm or method.** Graded interventions along aligned subspaces with confusion
  analysis.
- **Evidence now.** E11-19 and E11-20 (B); E11-32 (B, single study).
- **Key citations.** [@feng2024language; @gurarieh2026mixing; @beckers2019approximate]
- **Chapters.** 12 (§12.6, §12.9), 13 (§11).

#### Q-40. Do trained networks implement logical operators and embedded beliefs?

- **Question.** Do interchange interventions on natural-logic tasks (negation,
  quantification) in modern pretrained models find aligned variables that generalise,
  operate on natural inputs and exclude shortcuts, and that serve inferences across
  unrelated tasks, and do interventions on a first-order belief identifier change second-
  and third-order belief answers as a recursive pointer model predicts?
- **Status.** open.
- **Marr level.** [Marr:A/I]. As in Q-36, interventions on activations [Marr:I] license an
  aligned logical operator or belief pointer [Marr:A] only as strongly as the alignment map
  is constrained and shown to generalise.
- **Why it matters.** Logical operators and inferential promiscuity are the
  language-of-thought properties for which mechanistic evidence is weakest; a lookback
  mechanism has been reported for first-order beliefs in a single study, and recursion
  through pointers is untested. The answer decides whether trained networks show any
  mechanistic evidence for these two properties.
- **Paradigm or method.** Interchange interventions on natural-logic and higher-order
  belief tasks, with cross-task transfer of the aligned operator.
- **Evidence now.** E11-02 (B, single study); E11-21 (B, single study); E06-28 (B, single
  study).
- **Key citations.** [@geiger2020neural; @geiger2021causal; @prakash2026language;
  @quiltydunn2023best]
- **Chapters.** 12 (§12.6), 07 (§7).

#### Q-41. Does ablating a role or filler subspace abolish systematic generalisation?

- **Question.** In networks that generalise systematically, does ablating a role or filler
  subspace, located with constrained alignment and role-swapping controls, selectively
  abolish generalisation to novel role–filler combinations while sparing trained
  combinations?
- **Status.** open.
- **Marr level.** [Marr:A/I]. A selective ablation effect [Marr:I] would show that
  constituents are tokened and causally used [Marr:A].
- **Why it matters.** By Fodor and McLaughlin's criterion, what would count is evidence
  that constituents are tokened and causally used. Since Fodor and Pylyshyn accepted
  implementations of a classical architecture, a positive result would vindicate the
  classical algorithm in a learned implementation; a negative one would show learned
  generalisation without tokened constituents. Tensor-product constituents are argued not to
  be tokened, and tensor binding to violate role–filler independence.
- **Paradigm or method.** Ablation of aligned subspaces in networks that pass systematicity
  splits, with role-swapping controls.
- **Evidence now.** E11-27 and E11-28 (B); E12-19 (C, contested).
- **Key citations.** [@fodor1990connectionism; @smolensky1990tensor;
  @mclaughlin2009systematicity; @mccoy2019rnns; @pavlick2023symbols]
- **Chapters.** 01 (§3), 12 (§12.10), 13 (§11).

### RQ6. Internal debates of the symbolic camp

#### Q-42. Do the parameters of central cognition stay in tractable ranges?

- **Question.** Is the number of incoherence constraints active in naturalistic belief
  revision small enough, in the inputs people actually meet, for the coherence problem
  (fixed-parameter tractable in that number) to be tractable, and is there a formal
  relevance relation under which relevance-sensitive belief revision is provably
  intractable, or fixed-parameter tractable in a cognitively plausible parameter?
- **Status.** partly answered. Unless P = NP, no architecture has a tractable exact
  algorithm for the general problems of abduction, coherence and belief revision; whether
  real revision stays within tractable parameter ranges, and how isotropy should be
  formalised, are open.
- **Marr level.** [Marr:C].
- **Why it matters.** Fodor's globality argument is now a family of conditional complexity
  theorems that bind every architecture (on the invariance thesis, widely accepted but a
  thesis rather than a theorem), probabilistic rivals included, and massive
  modularity only relocates intractability to the evolutionary level. Isotropy is not
  formalised: on Chapter 13's own assessment (not a claim of a cited source), relevance has
  no agreed formal definition, and no complexity result was found for a model of revision
  that builds in a relevance relation, so the half of Fodor's problem that concerns
  relevance is still open.
- **Paradigm or method.** Measurement of the constraints active in real revision episodes;
  parameterised complexity analysis of a defined relevance relation.
- **Evidence now.** E12-28 (C, contested); E12-29 to E12-31 (B, established); E12-32 (B);
  E12-33 and E12-34 (B, single studies).
- **Key citations.** [@fodor1983modularity; @fodor2000mind; @eiter1992complexity;
  @thagard1998coherence; @vanrooij2003tractable; @vanrooij2008tractable; @rich2020how;
  @samuels2010classical]
- **Chapters.** 01 (§10), 13 (§1).

#### Q-43. What would decide between a mixed architecture and specialised modules?

- **Question.** Does selective disruption of the multiple-demand network abolish
  cross-domain conjunction (geometry plus colour in reorientation) while sparing each
  single-domain inference, do multiple-demand regions carry cross-decodable agent and
  patient roles, and does a second patient with orbitofrontal or temporal-pole damage show
  R.M.'s selective social-contract deficit on a task other than the selection task?
- **Also covers.** Whether children with grammatical specific language impairment and
  individuals with Williams syndrome, matched on verbal and nonverbal ability and tested on
  one battery, show a crossed pattern on structure dependence and c-command.
- **Status.** open.
- **Marr level.** [Marr:A/I]. A lesion or stimulation effect [Marr:I] bears on separable
  computations [Marr:A] only on the assumption that damage subtracts components without
  creating new processes.
- **Why it matters.** The evidence supports a mixed architecture, with the origin of
  specialisation open. Barrett's pool, Sperber's competition and the workspace all posit a
  shared medium, and whether it has a domain-general syntax or is a bulletin board is
  untested. The social-contract content effect is replicated, but the module is contested and
  its neural support rests on one unreplicated patient and two imaging studies; the
  developmental double dissociation for a grammar module has not survived.
- **Paradigm or method.** Inhibitory stimulation or lesion studies of multiple-demand
  regions with single- and cross-domain tasks; cross-condition role decoding; case series;
  a shared developmental battery.
- **Evidence now.** E05-25 and E05-28 (C, contested); E05-29 (C, failed replication);
  E05-30 (B); E05-34 (C; effect replicated, module contested); E05-35 (B, single study);
  E09-01 (A).
- **Key citations.** [@woolgar2018fluid; @fedorenko2013broad; @dehaene1998neuronal;
  @stone2002selective; @cosmides1989logic; @sperber1995relevance; @vanderlely2005domain;
  @musolino2010uncovering; @thomas2001past]
- **Chapters.** 02 (§9), 13 (§2).

#### Q-44. What is uniquely human and linguistic in the generative component?

- **Question.** Is there a coherent operation weaker than binary set formation that
  generates nested but not crossing dependencies, does any species compute exactly that
  class, and can a human-specific, language-specific computation that is not recursive
  combination be shown, for example in morphophonology?
- **Also covers.** Whether independent field teams using scope diagnostics find embedded
  clauses in Pirahã; whether the weak but direct chimpanzee arcuate connection to the middle
  temporal gyrus completes the dorsal–ventral fibre ring that Berwick and Chomsky's proposed
  implementation requires.
- **Status.** open.
- **Marr level.** [Marr:C] for the operation and the class of dependencies; [Marr:I] for
  the tract question, which bears only on the proposed implementation.
- **Why it matters.** The faculty-of-language exchange is a dispute among nativists about
  how many generative components are uniquely human and linguistic; it is partly
  definitional, Pirahã is empirically unsettled and, on the capacity reading of recursion,
  not decisive. The evolution exchange sets computational atomicity against
  implementational history, and both sides can be right. No study reviewed tests crossing
  dependencies in any non-human species. The FOXP2 recent-selection premise is
  unsupported, so the genetic argument no longer discriminates.
- **Paradigm or method.** Formal language theory; comparative tests of crossing versus
  nested dependencies; field elicitation with scope diagnostics; comparative tractography.
- **Evidence now.** E12-04 (B); E12-05 and E12-06 (C, contested); E03-15 (B, single study,
  counter-evidence to the tract claim, with no reply found); E05-27 (C, failed replication
  of the recent-sweep premise).
- **Key citations.** [@hauser2002faculty; @pinker2005faculty; @fitch2005evolution;
  @martins2019language; @berwick2019all; @everett2005cultural; @nevins2009piraha;
  @futrell2016corpus; @berwick2016why; @becker2026arcuate]
- **Chapters.** 02 (§4), 06 (§10), 13 (§3, §4).

#### Q-45. Where do the borders between formats lie?

- **Question.** Does the approximate number system support exact substitution or division
  into ratios in tasks where approximate and exact answers diverge, and are object-file
  features lost independently at the stage of perception, at presentation durations and
  masks that exclude working-memory encoding, as they are in working memory?
- **Status.** open.
- **Marr level.** [Marr:A].
- **Why it matters.** Pluralism about formats is widely accepted inside the camp, and the
  remaining disputes are local. For the approximate number system, Gallistel and Gelman
  treat magnitudes as real-valued symbols, Carey and Beck as analog and nonconceptual, and
  Clarke and Beck as representing rational numbers. For object files, independent
  forgetting of features favours discursive slots, but Block holds that this concerns
  perceptual working memory, a "discursive envelope" around iconic perception.
- **Paradigm or method.** Arithmetic tasks in which approximate and exact answers diverge;
  feature-loss designs with masking at perceptual timescales.
- **Evidence now.** E04-08 (A, the analog format of infant number); E04-31 (C, failed
  replication of the strong form of integrated-object storage); E04-32 and E04-36 (C,
  contested); E02-01 (B, single study).
- **Key citations.** [@gallistel2000nonverbal; @carey2009origin; @beck2012generality;
  @clarke2021number; @block2023border; @quiltydunn2020perceptual; @green2021object;
  @fougnie2011object]
- **Chapters.** 05 (§10), 13 (§6).

#### Q-46. Does language share one structural code with other domains?

- **Question.** Does cross-domain structural priming (arithmetic to language and the
  reverse, music and action to language, and priming of embedding depth rather than
  attachment side) survive a high-powered, preregistered design with many items per
  condition and a processing measure, and does cross-decoding, or transfer of a recursive
  primitive from one domain to another (for example from geometry to tone sequences,
  measured in description length), reveal one structural code shared by language and
  another domain?
- **Also covers.** Whether any measure of shape-regularity coding shows geometric
  primitives combined by rule into larger expressions, as a language of thought requires,
  rather than discrete features alone.
- **Status.** partly answered. Arithmetic-to-language attachment priming failed a
  large-sample replication by an independent group and was null in a second laboratory's
  dissertation; the replicators argue that publication bias has probably inflated the
  published effects, which may be real but smaller; no reply by the original group was
  located. The reverse direction and the music and action primes have not been retested.
- **Marr level.** [Marr:A]. A shared code is an algorithmic claim; regional overlap
  [Marr:I] shows a shared locus, not a shared code.
- **Why it matters.** "Many languages of thought" is ambiguous between many vocabularies
  over one shared syntax and genuinely different syntaxes. No verified evidence currently
  establishes one syntax shared across domains. If such a code exists and is Merge, the
  view that the internal language is an instrument of thought and the view that a language
  of thought precedes natural language converge.
- **Paradigm or method.** Preregistered priming with depth manipulations; cross-domain
  decoding that includes a linguistic recursion task; transfer measured in description
  length.
- **Evidence now.** E06-13 (B); E06-15 (C, failed replication for arithmetic-to-language
  priming); E06-16 (B, single study); E09-03 (A, algebra and advanced mathematics outside
  the language network).
- **Key citations.** [@scheepers2011structural; @vandecavey2016domain; @tooley2026lack;
  @lau2023representation] (the last a doctoral dissertation); [@martins2015representing;
  @martins2017cognitive; @dehaene2022symbols; @sablemeyer2021sensitivity;
  @amalric2019distinct]
- **Chapters.** 01 (§8), 07 (§4, §6), 10 (§2), 13 (§7).

#### Q-47. Do lesions dissociate a hierarchical code that language uses but does not own?

- **Question.** Do patients with posterior temporal lesions fail on bracketed arithmetic,
  do agrammatic patients with spared posterior temporal cortex succeed on visual recursion,
  and does recursive structure in bracket arithmetic or visuo-spatial hierarchies survive
  selective BA 44 lesions?
- **Status.** open.
- **Marr level.** [Marr:A/I]. A lesion–behaviour pattern [Marr:I] supports a shared code
  [Marr:A] only if the same representations serve both domains, which a correlation in one
  lesion sample does not show.
- **Why it matters.** What remains bearing on a code shared with language is one
  exploratory lesion correlation (posterior temporal lesions slowed recursive-rule
  extraction in vision in a mildly impaired cohort) and the unretested primes of Q-46;
  structure-dependent calculation without grammar rests on one lesion study of three
  patients and one algebra case. If language-specific syntax is a separate specialisation,
  the language of thought precedes natural language; if a shared code is Merge, the two
  views converge.
- **Paradigm or method.** Lesion-symptom mapping across linguistic and non-linguistic
  recursion tasks in one sample.
- **Evidence now.** E09-04 (B, single study); E06-16 (B, single study); E05-18 (B, single
  studies); E05-14 (C, contested).
- **Key citations.** [@varley2005agrammatic; @klessinger2007algebra; @martins2019recursive;
  @amalric2019distinct; @makuuchi2009segregating]
- **Chapters.** 01 (§11), 02 (§6, §9), 07 (§6), 13 (§8.5).

#### Q-48. Is deduction carried by mental logic or by mental models?

- **Question.** Where the number of mental models a sentential problem requires and the
  number of schema applications its derivation requires diverge, which count predicts
  errors and latencies, in healthy adults and in people with severe aphasia?
- **Status.** open.
- **Marr level.** [Marr:A].
- **Why it matters.** Both are structured-representation accounts, so this is a format
  debate. A meta-analysis of twelve theories of the syllogism over six datasets found none
  adequate, and localisation cannot decide the question, because a format is individuated
  by the operations defined over it, not by where it is computed.
- **Paradigm or method.** Problem sets constructed so that the two counts diverge, with
  error and latency measures.
- **Evidence now.** No dedicated matrix row; the imaging that bears on it is contested
  (E06-19, C).
- **Key citations.** [@rips1994psychology; @braine1998mental; @johnsonlaird2010mental;
  @khemlani2018facts; @khemlani2012theories; @prado2011brain]
- **Chapters.** 13 (§8.3).

#### Q-49. Is a learned quantity written to and read from a cell-intrinsic store?

- **Question.** Does a laboratory outside the Lund network reproduce adaptively timed
  Purkinje-cell responses to temporally unpatterned input in awake animals, with
  granule-cell timing controlled, and does altering a specific intracellular state (the
  mGluR7-triggered cascade) shift the stored interval by a predictable amount,
  independently of synaptic connectivity, rather than abolish the response?
- **Also covers.** Whether two different downstream computations or behavioural read-outs
  read the same cell-intrinsic interval engram; whether an engram can be written with a
  specific interval by optogenetic or chemogenetic means, and whether connectivity or
  intracellular state carries the written value; whether RNA transfer of an associative
  memory with quantitative content succeeds in an independent laboratory under blind,
  preregistered conditions, with a test that separates transferred memory from nociceptive
  sensitization; whether independent laboratories confirm, without the inhibitor ZIP, that
  PKMζ maintains established memory in wild-type animals and that PKCι/λ takes over in
  knockouts.
- **Status.** open.
- **Marr level.** [Marr:I], tested against a [Marr:C] premise (stored quantities enter
  later computation) through an [Marr:A] requirement (an addressable store); each link is a
  separate inference.
- **Why it matters.** Gallistel's argument has three separable parts: that learned
  quantities are stored as readable symbols is well supported behaviourally; that synaptic
  weights cannot be those symbols rests on coding arguments, not proof; that the symbols
  are intracellular molecules is least supported. The Purkinje result is closest to his
  standard but replicated only within one research network, the contribution of
  granule-cell timing is unresolved, mGluR7's presence on Purkinje cells is disputed, and
  the engram programme has manipulated associative content without writing a quantity. The
  RNA-transfer and PKMζ disputes bear on the carrier, not on what must be stored.
- **Paradigm or method.** Independent replication in awake preparations; targeted
  manipulation of the intracellular cascade with interval read-out; engram writing with
  quantitative content.
- **Evidence now.** E07-01 (C, contested); E07-02 (B; within the Lund network only);
  E07-03 (B, single study); E07-05 (C, single study, with a published nociceptive reading);
  E07-07 and E07-08 (B); E07-09 and E07-10 (B, single studies; the synaptic camp's
  counter-evidence and its answer to the protein-turnover argument); E12-21 (C).
- **Key citations.** [@gallistel2009memory; @johansson2014memory; @gallistel2022quantitative;
  @medina2000timing; @raymond2018computational; @tenbrinke2015evolving; @boele2018impact;
  @mandwal2021biochemical; @gornov2026classical; @ryan2015engram; @queenan2017research;
  @bedecarrats2018rna; @walters2018nociceptive; @volk2013pkm; @tsokas2016compensation]
- **Chapters.** 01 (§6), 03 (§9), 08 (§8.2, §8.3, §8.4), 13 (§9).

#### Q-50. Does the regular–irregular dissociation survive matched items?

- **Question.** In a preregistered multi-site study of nonfluent aphasic patients selected
  without regard to their profile and tested on shared, phonologically matched items, does
  a regular-past deficit survive, in what proportion of patients, and does it extend to
  regular plural and third-person *-s*?
- **Status.** open.
- **Marr level.** [Marr:A/I]. A selective deficit [Marr:I] would support a rule over a
  variable separable from stored forms [Marr:A].
- **Why it matters.** The default rule over a variable is the core of the words-and-rules
  account and has outlasted its associative half and its procedural-memory mapping, both
  contested from inside the rule camp. Its neuropsychological evidence is contested on
  phonological grounds, with partial replies (a lesion study found the deficit in three of
  twelve patients with closely matched items). An affixation-specific deficit would support
  the rule; a form-specific phonological deficit would not.
- **Paradigm or method.** Multi-site aphasia study with shared item sets.
- **Evidence now.** E05-22 (C, contested); E05-23 (B, contested); E05-24 (B, single
  studies); E08-01 and E08-02 (C, contested).
- **Key citations.** [@pinker1999words; @ullman1997neural; @bird2003deficits;
  @ullman2005neural; @tyler2002phonology; @meteyard2013lesions; @albright2003rules;
  @marcus1995german]
- **Chapters.** 01 (§4), 13 (§10).

## 3. Priority list

A question is listed here if (a) its answer would decide a claim that the chapters treat as
load-bearing for one of RQ1 to RQ6, (b) the version that would decide it is untested, or
rests only on single studies, one research network or contested rows (as its **Evidence
now** field shows), and (c) its entry names a design that could be run now and whose
outcome would be informative either way. Each research question is represented at least
once. The ten are listed in the order of the research questions:

1. **Q-01 (clustering of language-of-thought properties).** Whether the properties
   co-occur decides whether "symbolic representation" names one kind of format or a bundle
   of separable properties, and so whether evidence for one property can be read as
   evidence for the others; no row tests it [Marr:A].
2. **Q-14 (infant rules over variables).** Pre-linguistic infants have no positive A-rated
   evidence for any criterion, and the flagship test failed multi-lab replication; a
   non-identity or neural result replicated across laboratories would restore the infant
   leg of the case for operations over variables, and a null would leave that leg without
   support, although the architectural argument for operations over variables does not rest
   on it [Marr:A].
3. **Q-11 (domain restriction in animals).** The classical accounts locate the human
   difference in cross-domain combination, and the domain restriction of animal computation
   rests on between-study evidence; savings when an animal's operation or role structure
   moves to a new domain would refute the restriction, and equal learning would support it
   [Marr:C/A].
4. **Q-17 (bootstrapping and expressive power).** A proof either way, under a definition
   both sides accept, would settle concept nativism versus bootstrapping (with Q-18 for the
   number case), which agreed developmental facts cannot settle on their own [Marr:C].
5. **Q-21 (deduction without the language network).** The claim that the inferential core
   of deduction is language-independent rests on one stimulation study of 15 adults and two
   patients given no purely deductive task, so an adequate aphasia series with such a task,
   and an independent stimulation study, would test directly the weakest link of the adult
   language–thought dissociation [Marr:A/I].
6. **Q-27 (child-scale acquisition of hierarchical syntax).** Consistent hierarchical
   generalisation from a child's input without built-in hierarchy would refute the learner
   premise of the poverty-of-the-stimulus argument for the constructions tested, and a
   failure with matched data would support it [Marr:C], bearing on [Marr:A] through the
   inductive-bias inference.
7. **Q-28 (matched constituency-versus-count asymmetry).** The restated impossible-languages
   argument has been tested in no learner, human or model; its outcome decides whether
   impossibility marks a constraint on human learners that trained models lack ([Marr:A]
   for learnability and [Marr:I] for recruitment, both bearing on [Marr:C]).
8. **Q-26 (systematicity by architecture).** A network that met Fodor and McLaughlin's
   nomological criterion would answer the systematicity challenge on its own terms; a proof
   that a class of trained networks cannot meet it would support the claim that
   systematicity needs symbolic structure somewhere in the system, which failures of
   particular models cannot establish [Marr:C/A].
9. **Q-37 (a bound on alignment maps).** Without a principled bound, causal-abstraction
   evidence cannot say whether trained networks implement symbolic algorithms, so the
   bound conditions every mechanistic claim, for or against the symbolic camp [Marr:A/I].
10. **Q-49 (a written and read quantity in a cell-intrinsic store).** An independent
    replication with a predictable shift of the stored interval would meet Gallistel's
    standard for a read/write memory at the implementational level for the first time, and
    a failure would remove the strongest cell-intrinsic candidate, leaving the carrier
    question to circuit-level accounts [Marr:I], with the links to [Marr:A] and [Marr:C]
    stated in the entry.

## 4. Coverage of the chapters' open questions

Each chapter's "## Open questions" section is listed by the position of its bullets, with
the agenda question that covers each bullet. Several bullets map to more than one question
where they combine separate tests.

| Chapter | Bullets | Agenda questions, by bullet |
|---|---|---|
| 00 | 9 | 1 Q-01; 2 Q-02; 3 Q-03; 4 Q-04; 5 Q-14; 6 Q-13; 7 Q-21; 8 Q-26; 9 Q-37 |
| 01 | 15 | 1 Q-26; 2 Q-41; 3 Q-04; 4 Q-50; 5 Q-14; 6 Q-49; 7 Q-49; 8 Q-01; 9 Q-23; 10 Q-42; 11 Q-17; 12 Q-18; 13 Q-46; 14 Q-22; 15 Q-21, Q-22 |
| 02 | 12 | 1 Q-05; 2 Q-05; 3 Q-05; 4 Q-28; 5 Q-28; 6 Q-05; 7 Q-47; 8 Q-21, Q-22; 9 Q-27; 10 Q-27; 11 Q-05; 12 Q-43 |
| 03 | 17 | 1 Q-06; 2 Q-06; 3 Q-07; 4 Q-08; 5 Q-07; 6 Q-08; 7 Q-08; 8 Q-07; 9 Q-02; 10 Q-10; 11 Q-06; 12 Q-09; 13 Q-09; 14 Q-49; 15 Q-08; 16 Q-02; 17 Q-11 |
| 04 | 17 | 1 Q-12; 2 Q-12; 3 Q-12; 4 Q-03; 5 Q-04; 6 Q-11; 7 Q-13; 8 Q-11; 9 Q-11; 10 Q-16; 11 Q-25; 12 Q-25; 13 Q-11; 14 Q-11; 15 Q-23; 16 Q-07; 17 Q-12 |
| 05 | 12 | 1 Q-03; 2 Q-03; 3 Q-03; 4 Q-15; 5 Q-03; 6 Q-12; 7 Q-10; 8 Q-15; 9 Q-14; 10 Q-13; 11 Q-20; 12 Q-19 |
| 06 | 12 | 1 Q-23; 2 Q-23; 3 Q-16; 4 Q-16; 5 Q-16; 6 Q-23; 7 Q-23; 8 Q-11; 9 Q-23; 10 Q-16; 11 Q-16; 12 Q-44 |
| 07 | 12 | 1 Q-20; 2 Q-19; 3 Q-18; 4 Q-19, Q-17; 5 Q-20; 6 Q-21; 7 Q-22; 8 Q-23; 9 Q-46; 10 Q-24; 11 Q-25; 12 Q-25, Q-11 |
| 08 | 18 | 1 Q-49; 2 Q-49; 3 Q-49; 4 Q-49; 5 Q-49; 6 Q-49; 7 Q-04; 8 Q-04; 9 Q-04; 10 Q-02; 11 Q-02; 12 Q-02; 13 Q-02; 14 Q-06; 15 Q-03; 16 Q-04; 17 Q-04; 18 Q-37 |
| 09 | 9 | 1 Q-26; 2 Q-30; 3 Q-31; 4 Q-30; 5 Q-27; 6 Q-30; 7 Q-30; 8 Q-32; 9 Q-32 |
| 10 | 12 | 1 Q-28; 2 Q-28; 3 Q-28; 4 Q-27; 5 Q-29; 6 Q-38; 7 Q-29; 8 Q-21; 9 Q-21, Q-22; 10 Q-46; 11 Q-28; 12 Q-29 |
| 11 | 12 | 1 Q-33; 2 Q-33; 3 Q-33; 4 Q-34; 5 Q-34; 6 Q-34; 7 Q-35; 8 Q-35; 9 Q-35; 10 Q-32; 11 Q-31; 12 Q-32 |
| 12 | 9 | 1 Q-36; 2 Q-37; 3 Q-36; 4 Q-36; 5 Q-38, Q-29; 6 Q-39; 7 Q-40; 8 Q-40; 9 Q-37 |
| 13 | 18 | 1 Q-42; 2 Q-43; 3 Q-43; 4 Q-44; 5 Q-44; 6 Q-17, Q-18; 7 Q-45; 8 Q-46; 9 Q-21; 10 Q-21, Q-20; 11 Q-22; 12 Q-20; 13 Q-48; 14 Q-47; 15 Q-49; 16 Q-50; 17 Q-14; 18 Q-41 |

The research notes' open questions are covered in the same way wherever a chapter takes
them up. Notes-only questions that no chapter lists (for example the replication of
relational imprinting in ducklings, frontier models on SLOG, and reasoning-model gains on
island and negative-polarity paradigms under Jabberwocky input) are candidates for new
entries under Section 1.3.

The independent check of this agenda found every bullet covered. It completed three
entries so that they cover their bullets in full, without new ids: Chapter 06 bullet 7
(the 33% deviant, in Q-23), Chapter 07 bullet 11 (when question order makes adults
backtrack, in Q-25) and Chapter 09 bullet 7 (reasoning-trained models without an imposed
procedure, in Q-30).

## Review note

LLM-assisted; independently checked on 2026-12-08 against the "Open questions" and
"Summary" sections of Chapters 00 to 13, Chapter 13 in full, the evidence matrix and
`bibliography/references.bib`. Checked without change: the mapping of all 184 chapter
bullets in Section 4; the strength and status of every matrix row cited, which all match
the matrix; the existence of every chapter section cited; framing (charter §4.1). Changes,
one per line:

- Front matter: status set to reviewed; Section 1.2 now says "this version", not "this draft".
- Q-01: the "no A row for role–filler independence in adults or infants" claim now names its source (the matrix's criteria-coverage table) and notes that E06-21, filed under children, includes adult deaf signers.
- Q-02: "the best biological case" replaced by Chapter 13's wording (the grid code shows the categories coming apart); the error-correction rationale marked as a gap-note inference.
- Q-08: linking inference added to the [Marr:C/A] tag (early use is not innateness).
- Q-11: linking inference added to the [Marr:C/A] tag (savings as reuse of one procedure).
- Q-12: added `kim2021visual` and `chapalain2025encoding`, which carry the network challenge the entry states.
- Q-14: [Marr:A/I] added for the EEG version, with its linking inference.
- Q-14: Evidence now gives the positive meta-analysis (g = 0.25) and the replicating teams' concessions, for balance (charter §4.2).
- Q-15: linking inference added to the [Marr:C/A] tag.
- Q-18: question rephrased from "which resources" to a decidable test plus a proof of sufficiency.
- Q-20: added the proponents' response (recast as a developmental claim; no direct reply to the room-size failures), per Chapter 13 §8.1.
- Q-22: question rephrased from "why" to a decidable test of the group deficit; linking inference added to the [Marr:A/I] tag.
- Q-23: Also covers adds Chapter 06's 33% deviant condition.
- Q-24: `schuwerk2025action` marked as a preprint.
- Q-25: Also covers adds Chapter 07's "when question order makes adults backtrack"; linking inference added to the [Marr:C/A] tag.
- Q-26: "partly answered" qualified (one model, one peer-reviewed re-test plus a preprint, rows rated contested).
- Q-26: Hadley's reply attributed accurately (Aizawa's standard is one that many accepted scientific explanations could not meet), with `hadley1997explaining` added.
- Q-28: "the gap shrinks with scale" corrected (reverse and hop gaps narrow; the shuffle gap persists); the twelve-language study's partial support added; `chomsky2023noam` marked non-peer-reviewed.
- Q-29: prompted superiority scoped to the long-nested stimuli, with the reanalysis of the human data.
- Q-30: question completed with Chapter 09's "without an imposed procedure"; `kim2022uncontrolled` and `ullman2023large` marked as preprints.
- Q-31: Why it matters now names the debate the first test decides (collapse as algorithmic failure versus output limits), with `dellibardavarela2025rethinking` added and `lawsen2025comment` marked non-peer-reviewed.
- Q-32: linking inference added to the [Marr:C/A] tag; `huang2025winning` and `petrov2025proof` marked as preprints.
- Q-33: `valmeekam2024llms` marked as a preprint.
- Q-34: linking inference added to the [Marr:C/A] tag.
- Q-35: `sinha2024wus` and `davis2019use` marked as preprints, `chollet2024arc` as non-peer-reviewed.
- Q-37: added the causal-abstraction authors' response to the triviality result, with `geiger2025causalb`; `wu2024reply` marked as a preprint.
- Q-38: linking inference added to the [Marr:A/I] tag.
- Q-40: linking inference added to the [Marr:A/I] tag; Why it matters now states the claim decided.
- Q-42: question rephrased so the measurement is decidable; the invariance thesis is now stated as a thesis, not a theorem.
- Section 3: selection criteria stated so the list follows from the entries.
- Section 3: items 2, 3, 6, 8 and 10 no longer claim that a null or a failure would "confirm" or "remove" a claim; item 7 carries Q-28's [Marr:I] tag; items 1, 4 and 5 restated to match their entries.
- Section 4: completion note added for three bullets.

Editorial sync (2026-12-08; LLM-assisted), after the bounded editorial pass of
`workflows/editorial_items_2026-12-08.json` and its adversarial checks, aligning the agenda
with the corrected chapters, matrix rows and records:

- Q-23: Why it matters no longer says that trained crows transferred one length beyond training; that figure is the macaques', and the monkeys and crows of the bracket task were tested only at the trained depth (the crows' three-pair depth was trained before testing; Chapter 06 §4, E13).
- Q-25: Why it matters no longer says adults "meet the diagnostics ... with multi-step propagation least tested"; adults meet four of the five, across separate studies, and multi-step propagation has not been shown without an explicit procedure (no study reports accuracy by number of steps; mixed diamond-structure evidence; only two trained experts on longer structures). `chen2025counterbench` added to Key citations (Chapter 07 §8.1 and §8.3, E07).
- Q-27: Status no longer says that "most networks" at child scale chose a linear rule for yes/no questions; the ATB and parasitic-gap failures are stated, and yes/no question formation is contested between one study's linear rule (`yedetore2023poor`) and a majority, not consistent, hierarchical preference (`mueller2023plant`) (Chapter 10, E14(a)).
- Q-33: the 210-to-1 drop is now said to come from zero-shot natural-language prompts, with PlanBench's one-shot counterpart (206 against 26 of 600); `valmeekam2023planning`, which reports the zero-shot drop, now comes first in Key citations (E02).
- Q-37: the non-linear alignment result now states its assumption (a network that solves the task), its existence-proof status and the alignment of randomly initialised networks, beside the held-out-names result (E01).
- Q-42: "relevance has no agreed formal definition" is now marked as Chapter 13's own assessment, not a claim of a cited source, and joined to the finding that no complexity result was found for a model of revision that builds in a relevance relation (E06).

Relation-section alignment (2026-12-08; LLM-assisted), after the sync above: the relation
section's statement of Q-37's non-linear alignment result (its assumption, existence-proof
status and the alignment of random networks) and its follow-up comparing a cited
Blocksworld figure with Q-33 (now against the zero-shot and one-shot counts) were aligned
with the corrected questions; nothing else in that section relied on changed text.

## Relation to the semantics and harness (non-evidential)

This section relates the questions above to the Claude Fable Semantics (CFS,
`semantics/claude_fable_semantics.md`) and the harness (`src/fable_harness/`). It is
non-evidential (ADR-0006): it adds no empirical claim and cites only keys cited above. CFS
"does not prove that any human, machine, institution or lineage belongs to the classes
defined" (Part 0, "What this document does not claim"), so no answer can prove or refute a
definition.
Marr tags describe the cited evidence; the grain index ℓ is part–whole, not a Marr level.
CFS-S01 to CFS-S12 (spec 01) are candidates awaiting author approval; harness items name
their milestone (M1 and M2 implemented, M3 to M5 pending).

### Bearing on the Claude Fable Semantics

1. **Part IV, "Transports" and "Representation is derived"; candidate CFS-S10.** Draws on
   Q-37 [@geiger2025causala; @geiger2025causalb; @sutter2025nonlinear] [Marr:A/I].
   *Shows an assumption is non-trivial.* A transport's translations are "assembled port by
   port", with no stated limit on the maps, and which organization an occurrence
   instantiates is "supplied by the physical module, not by the semantics". Q-37 reports
   that unconstrained non-linear alignment can map any network that solves a task to any
   algorithm for it under stated assumptions (an existence proof), that such maps aligned
   random networks, and that implementation claims explain only under further constraints
   on admissible maps. Whether power-set (F1) and anchoring supply one is unproved; CFS-S10
   separates (F1) from exact causal abstraction and does not discuss the non-linear result.
2. **Part V, "Fidelity at a standard"; Part VIII, "Approximate transport".** Draws on Q-39
   [@feng2024language; @gurarieh2026mixing; @beckers2019approximate] [Marr:A/I]. *Supplies
   a test case.* "Fidelity as defined is exact", and "a claim at a standard is a claim at a
   new index". A categorical switch would fit exact fidelity to a discrete variable;
   confusions graded by distance would not. CFS then offers per-class counting of failing
   pairs (FS) or "a value tolerance ... under a declared metric", which "bounds
   accumulated error only with a declared modulus". Only the second uses the distance Q-39
   measures.
3. **Part IV, "Provenance"; Derivation 3 and its corollary.** Draws on Q-07, Q-08 and Q-32
   [@kamil1997seedstoring; @biegler1999how; @dyer1994development; @yue2025does]
   [Marr:C/A]. *Supplies test cases (Q-07, Q-08); analogy (Q-32).* For populations that
   read aspects, "interpolation within what the history contained is fixed by it"; Q-07
   likewise holds that interpolation does not diagnose an operation over a variable. Q-08
   bears on whether a calculator's inherited part is a selected builder of an induced
   transport or the transport itself, kinds told apart "by their histories, not their
   outputs" (Part 0). Read as selection, Q-32 asks whether retention left the base
   population: "what H leaves open about t is what T leaves open".
4. **Part X, "Newness".** Draws on Q-17 and Q-19 [@fodor1975language; @carey2009origin;
   @rey2014innate; @davidson2012learning] [Marr:C/A]. *Constrains the reading of (G).*
   (New) asks only that no ≡_ℓ-equivalent content be in the earlier repertoire of
   deployable contents, not that expressive power increase, so no answer to Q-17 alone
   settles an Origin attribution. Q-19 supplies cases for the clause that "a notation that
   makes known contents tractable is not new content at that grain".
5. **Part XIII, "Recursive capacity".** Draws on Q-24 [@wilson2023recursive] [Marr:A] and
   Q-40 [@prakash2026language] [Marr:A/I]. *Analogy; supplies test cases.* A format "with
   places for an agent, an attitude and a content gives breadth", and depth "only if that
   place accepts the format's own outputs" or an external notation is written and read
   back. Q-24 names an attitude-embedding format as the best candidate for a uniquely human
   operation; Q-40 asks whether belief pointers recurse. (RC) also needs criticism and
   operative return.

### Bearing on the harness

6. **`check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py`, M2); "certified" (spec 02
   §3.3, Tool 8).** Draws on Q-34 [@kambhampati2024position] and Q-35 [Marr:C/A].
   *Motivates; constrains.* LLM-Modulo is "sound relative to its critics' models", and
   only formally specified components supplied guarantees (Q-35); the harness puts verdicts
   in a solver kernel, whose guarantee is the checker's: the default finite NC++ path
   certifies a joint "bell beside tide" account that Part V rejects (Audit 05, L7-01,
   critical), and `strict_baseline` certifies "p because p" (L4-01).
7. **Baseline echo (spec 02 §3.4, item 1; `validate_and_echo_organization` in
   `kernel/algebra_checks.py`, M1; the MCP tools, M4, pending).** Draws on Q-34
   [@guan2023leveraging; @zuo2025planetarium; @pan2023logiclm] [Marr:C/A]. *Cuts against a
   spec claim.* Q-34 calls the translation to a formal statement unverified (in the
   model-writer study every planner failure came from the goal translation) and asks what
   fraction of its errors validators miss; here the LLM writes it. Spec 02 says the echo
   "Closes" the Planetarium gap; up to five sampled Sol_D(1, b0) valuations expose the
   encoding but check it against no intended target (L9-05 flags the Planetarium
   overstatement in spec 00).
8. **Metamorphic relabelling gate (spec 02 §3.4, item 2; Tool 8, step 7;
   `mcp/metamorphic.py`, M4, pending).** Draws on Q-30 and Q-33 [@valmeekam2023planbench;
   @valmeekam2023planning] [Marr:C/A]. *Motivates; constrains.* The IR declares the trial
   count and `RelabellingInvarianceError`, but no harness code relabels yet: kernel
   `check_account` certifies without the gate Tool 8 requires. The agenda's diagnostic
   concerns the generator; the gate relabels a finished candidate, testing the kernel's
   equivariance (Derivation 8), not the LLM's.
9. **Typed first-error diagnostics (spec 02 §3.4, item 3; `F1Counterexample` in
   `ir/verdicts.py`, M1).** Draws on Q-34 [@stechly2025self] [Marr:C/A]. *Cuts against the
   stated rationale.* Spec 02 says the study "proved" first-error feedback beats binary
   feedback and makes typed payloads a MUST; Q-34 credits gains "mostly" to sound tests and
   leaves open how much survives accept/reject feedback. L9-05 confirms this and proposes
   diagnosability as the rationale.
10. **Timeout contract and caps (spec 03 §7; `KernelResourceCaps`, `verify_f1_portfolio`
    in `kernel/f1_portfolio.py`, M2).** Draws on Q-42 [@eiter1992complexity;
    @vanrooij2008tractable] [Marr:C]. *Motivates a design choice, by analogy.* Conditional
    intractability binds every architecture (on the invariance thesis), so exact checks
    need parameter bounds; spec 03 places deciding (F1) at Π₂ᴾ and never coerces a timeout
    into a verdict. But the finite (F1) fast path ignores its budget (L7-03), and the
    "exact FPT" bound is unproved and misattributed (L3-04).

### Tensions and counter-evidence

- **Cheap fidelity (genuine, open; the strongest).** Without a bound of the kind Q-37
  seeks, CFS accounts of a network's algorithm (Gap 4, deferred in spec 02 §1.1) risk the
  triviality Q-37 describes. A held-out-name test separating trained from random networks
  is the reported counterweight; nothing shows that (F1) escapes.
- **Graded codes (constrains).** If binding is graded (Q-39), exact fidelity to a
  discrete-variable algorithm fails; a standard is a new index, not a refutation.
- **Translation and soundness (cuts against harness claims).** The agenda locates
  guarantees relative to a formal statement whose translation is unverified; here the LLM
  writes it, the echo checks it against no target, and NC++ is not yet sound (L7-01,
  L7-02).
- **Performance without a checker (cuts against a performance rationale).** The 2025
  olympiad proofs [@luong2025advanced; @huang2025winning], largely non-peer-reviewed,
  challenge the unreliability of learned self-verification (Q-32), and for performance
  alone absorption "cannot be excluded" (Q-35); the harness's case rests on guarantees.
- **Relevance (constrains).** Q-42 leaves isotropy unformalised; CFS records a contract's
  restriction and "supplies no rule that certifies it" (Part III, "Scope, and a question
  that can be wrong"): its analogue of relevance is a declared input.
- **Checked, not found.** Contested object files (Q-03) and failed infant rule learning
  (Q-14) do not reach Part XV, Attack D: Part IV fixes "the form of this layer, not its
  inventory", and Derivation 10 is only "a relative-consistency witness".

### Candidate follow-ups for the semantics area

- `semantics/research/`: whether power-set (F1) and anchoring bar the non-linear triviality
  result (extending CFS-S10); (New) versus expressive power on the integer case (Q-17,
  Q-18).
- `semantics/spec/`: generator-side relabelling; an accept/reject-only arm in M4
  evaluation; a declared bound on π before Gap 4.
- `semantics/audit/`: an erratum to spec 02 §3.4, items 1 to 3, extending L9-05; check its
  "0.16% vs 34.6%" against Q-33's zero-shot and one-shot counts.

Proposals cite primary sources, not this section.

### Agenda questions that bear on the semantics and harness

- **Q-37** (Part IV, "Transports"; CFS-S10; Gap 4): a bound would fix which maps count.
- **Q-39** (Part V, "Fidelity at a standard"): which graded option fits binding.
- **Q-34** (`define_organization`, `check_account`): how far a verdict on an LLM-written
  organization reaches its target.
- **Q-33, Q-30** (metamorphic gate): whether generator-side relabelling is needed.
- **Q-32** (Derivation 3, by item 3's analogy): whether retention left the base
  population.
- **Q-17, Q-19; Q-24, Q-40** (Part X, "Newness"; Part XIII): whether (New) fits
  constructed notations; cases of depth.
- **SP-1 (raised by the semantics project).** Under a description-length bound on π, does
  (F1) to a fixed algorithm, on single-component interventions, hold for a trained network
  and fail for a randomly initialised one?
- **SP-2 (raised by the semantics project).** Does power-set (F1) reject any published
  alignment that whole-model interchange accuracy accepts (Q-36)?
- **SP-3 (raised by the semantics project).** On CFS-IR tasks, does accept/reject feedback
  with resampling match typed first-error feedback in accuracy?
- **SP-4 (raised by the semantics project).** What fraction of LLM-written organizations
  that pass the echo are equivalent to hand-formalised references?
- **SP-5 (raised by the semantics project).** Do an LLM's proposed accounts change under
  random relabelling of the target organization?
