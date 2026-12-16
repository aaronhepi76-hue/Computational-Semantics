---
title: "Constructor bridge 01: how to get from what the semantics states to a constructor of conjectures that can be built"
created: 2026-12-16
status: draft
method: "LLM-assisted. Written from the canonical text (cited by line, with the words relied on quoted beside each claim and checked with scripts/check_quotations.py), the audit of the construction side (its summary and 02_what_the_code_builds.md), the decisions ledger, specs 02 and 03, the manifest tests/fable_harness/normative_coverage.json, the checker's code, research note 33 and the record of the build sessions of 2026-12-16 (sixteen sessions and two audits, read in their workspace, which git does not track; what this file rests on is set out in 03_evidence_from_build_sessions.md). Revised after four rounds of audits: trial builds of two milestones in the second and fourth rounds, a re-run of the scratch construction with probes and runs that swap its parts in the third, and in each round a reader of the text and code; the revision notes are kept with the audits. Nothing here is approved, and the repository owner has not reviewed it."
sources:
  - semantics/claude_fable_semantics.md
  - semantics/audit/15_construction_side/00_summary.md
  - semantics/audit/15_construction_side/02_what_the_code_builds.md
  - semantics/spec/04_decision_brief.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - tests/fable_harness/normative_coverage.json
  - src/fable_harness/
  - "research_notes/Symbolic cognition across minds and machines/33_hard_to_vary_explanation_criteria.md"
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
layer: semantics (proposal for a constructor above the checker; see ADR-0005)
---

# Constructor bridge 01: the theory

"Draft line N" is line N of the canonical text, `semantics/claude_fable_semantics.md` (the repository's
convention since the text was placed); the words after it are quoted from that line. "Evidence file" is
`03_evidence_from_build_sessions.md` beside this one; an identifier such as X008 or C028 names an entry of the
build sessions' record. "The try" is the scratch construction of section 4.4. The tags `[Marr:C]`, `[Marr:A]`
and `[Marr:I]` mark claims about what is computed, by what procedure, and in what machinery; they are not the
text's grain index ℓ. Proposals that the text does not make are listed in section 6.

## 1. The short answer

The semantics is a theory of acceptance. It says when a candidate is an account
(Draft lines 330 to 362: "exactly when the following five conditions hold") and, in Part IV's provenance
clauses, what a history must show for a result to count as selected, constructed or induced; it states no
procedure for producing a candidate (audit 15, section 1). What a constructor can take from it is the test its
output must pass, the relation \(\operatorname{Pres}\) that a retention rule can read
(Draft line 437: "More reach constrains variation"), and the inputs a verdict takes as stated rather than
derived
(Draft line 51: "stated inputs that are neither primitives, indices nor derived, which the semantics records and does not supply").

The bridge proposed here has six parts: (1) a **statement language**, the owner's "symbolic dictionary"; (2) a
**parser**, the language model's job, which reads words into statements and keeps each reading as a rival; (3) a
**stated family of operators** that never read how a variant fares; (4) **retention** by two relations kept
apart: the text's \(\operatorname{Pres}\), which the present checker can compute for worlds that are parameter
edits of one target, and the constructor's runner relation for claims the checker cannot take; (5) an
**append-only record** with replay, the owner's "traversal space"; (6) a **person** who states the inputs
through which the build sessions showed the answer enters. Parts (5) and (6) are this proposal's design, not
consequences of the text. Nobody yet knows how to build a step that brings into the pool a part no source stated
(sections 5, 7). [Marr:C]

## 2. What the semantics gives a constructor

- **The test.** Draft lines 330 to 362: "exactly when the following five conditions hold". Where an instance
  compiles, `check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py` line 6029) decides it, in one of three
  modes (`strict_baseline`, `strengthened_v1`, the default, and `strengthened_v2`, which decides Draft line 354
  with declared assignment and a stated judgment; the default is the owner's open decision, ledger, "Harness
  repairs, second wave"). [Marr:I]
- **Stated inputs.** Draft line 51: "which the semantics records and does not supply". Among them Draft line 712
  lists "the family of variations in an assessment of support or boundary (Part VI)" and Draft line 362 the
  restatement judgment: "The judgment is a declared input of an account claim". What the text forbids is
  narrower than earlier drafts of this file said: the semantics does not fill a missing input from the answer
  (Draft line 219: "no missing input is chosen from the desired answer";
  Draft line 714: "rather than choosing the input from the verdict wanted"). It does not say who states an
  input, nor, except for a scope, a selection population and a map class, when (section 6, S-5).
- **Retention.** Draft line 419: "For a declared family \(\mathcal V\) of organization edits";
  Draft line 437: "each job \(f\) a question \(p_f\)", with one \(t_\upsilon\) per variant in the definition of
  \(\operatorname{Pres}(F)\). It needs full verdicts only, one per (variant, job). Spec 03 §6.2 item 3 already
  specifies \(\operatorname{Pres}\) over verified verdicts, and spec 02's tool 9 (`check_support`) its
  interface; neither is built, and witness W4-04 is pending in the manifest. Section 4.4 says when the present
  checker can supply the verdicts. [Marr:A]
- **Supports and critical blocks** (Draft line 410: "\mathsf S_{E,p}"): subset verdicts, specified in spec 03
  §6.1 to §6.2 (W4-02, W4-03 pending). Not used by this plan.
- **What a record keeps.** The text asks this of a history, not of a tool's log
  (Draft line 276: "The history records which contributor supplied which carrier, binding, criticism, or evaluation");
  this proposal models its record on it. For choices it gives two rules this proposal applies by analogy:
  Draft line 209: "a participant who only chooses among contracts that others wrote gives the chosen contract no provenance of its own";
  Draft line 270: "A choice or retention of a transport by a participant or process that represents it, among candidates that the chooser did not prepare, prepares nothing".
  And for checkers, Draft line 280: "its own provenance and reference are recorded".
- **What a refusal shows.**
  Draft line 518: "A formally valid objection to an encoding may bear on the encoding rather than on the informal target".
  A refusal is recorded with what it turned on.
- **What a pass shows.** Draft line 542: "A receipt from tests covers the pairs tested";
  Draft line 540: "a record reconstructed from a claim, or a support generated from it, is not a receipt for it".
  A target written from a candidate's own update gives that candidate no receipt (section 4.6).
- **What text about a run cannot replace.** Draft line 831: "The same holds for attribution from emitted text";
  Draft line 311: "a later record derived from the carrier is not a second, independent witness to its history".
  A model's own account of what it did does not stand in for the record.
- **Where the constructor starts.**
  Draft line 35: "a question whose constraints are still open is not represented as a content". A problem is
  outside the text (S-2).

[Marr:C] for what the text states; what a constructor does with it is [Marr:A].

## 3. Two findings that shape the bridge

**On the case run so far, the checker adds nothing the runner does not already show.** Compiled as X008 compiled
them, each world its own target, the organism-level account O is refuted at the identity pair with a witness
frequency of 2, and seven of ten certificates compare a relation with itself (second round's build). Compiled as
one target (the try, section 4.4), O's verdicts depend on the worlds for one of eight variants of O, which
differ only in their anchor lists, and that variant was added after the first had shown nothing. Its verdicts
then turn on the passing share alone: O fails where the runner already fails it. Every refutation is at a state
no world has, under the reading of section 4.6, and every certificate is either the gene-level account G's on a
target written from G's own update, or O's where its relation after transport is the target's. [Marr:A]

**Where an input was left to the building side, the answer entered there.** In every session that built
something, the worlds, families, quantities, readings, bases, operators or translations were written by the
session, which already held the theory being tested (C002, C009, C013, C015, C017, C018, C021, C023, C024). The
one case on file where a keyless reader and the answer holder translated the same words: the holder dropped a
stated part and the reader kept it, and the gap moved by about 1200 (C028). [Marr:C]

## 4. The six parts

### 4.1 The statement language (the "symbolic dictionary")

The owner chose this reading of the dictionary: a representation language for conjectures that a proposer writes
in (ledger, end of section 8). The proposal starts from L1, the sixth session's language, and adds a line kind
only where a finding argues for it.

- **Three levels: problem, world, account** (A007). A problem is words, families of worlds and an open list of
  rivals; a world is a runnable mechanism; an account defines its quantities, states claims over a family, and
  lists what it leaves unchecked. No proposer has yet been asked for an account: X008 refused mechanism-only
  replies "by my parser's design, not a finding about proposers" (X008, result 5; Q006).
- **Accounts define their own quantities** (X008 part B). A menu of quantities writes the answer in.
- **An `update:` line**, new: the account's one-generation update as a relation over the world's named
  parameters, the only route to the checker. X008's compile turned a menu word into a relation (`lang1.py`,
  `reads_t = q == "copies"`); part B has no compile route. The try wrote G's and O's updates by hand this way.
- **A replicator line and a span line** (A008; X009, outside L1). A claim reading a gene's success off the run's
  own state never fails (0 of 600 checks); one that names its stretch can fail.
- **Readings of the problem's words, each its own statement** (A010). A reading changes what a clash detector
  reports (X011), which depends on the declared base (X013).
- **Named options inside one account** (A012), and **strict refusals that fill nothing** (A005, A007).

The checker's own input language, the typed IR, is the target of compiles, not this language: it is a language
for checking, with "no constructive operations" (audit 15, `02_what_the_code_builds.md`, section 5).

*Against it.* The primitives that carry the gene-level content (`share`, `count`, `pass`) were written by the
answer holder (C018). Refusals that name the language's lines steer a writer toward its form (C019). Whether
anyone else can write it without filling forms is untested (C006).

*What would show it wrong.* A rival that cannot be stated as claims over worlds (a kin-level or group-level
account that is not a choice of stretch is the nearest candidate; A008).

### 4.2 The model as semantic parser

The owner: "That requires human input. And exploration of multiple different semantic interpretations. This is
exactly the role I envisioned an LLM to have. A semantic parser." The model reads words into statements, quotes
the words each line comes from, writes each reading as a rival, and fills no gap. Asked to explain, it also
states parts for the pool. It is not asked to rank, list ten or fill a large form, which the owner reports as
triggers of divergence, confabulation or form filling. [Marr:A]

The parser must not hold the answer the run is about, on the strength of C028, which is one case; the keyless
readers on file were the same model as the session, "closer to one opinion than to two" (brief of the build
sessions).

*Against it.* A reader cost about 119,000 tokens, 66,000 before it read its sheet. No reading of a problem's
words has been written by a reader without the answer (C023).

*What would show it wrong.* Two keyless parsers of one text whose statements differ by more than the parser and
the answer holder differ.

### 4.3 Who does what, and why

| Who | Does |
|---|---|
| Machine | Runs worlds; checks claims cell by cell; compiles `update:` lines to the checker in a named mode; applies stated operators; computes the two relations of section 4.4; keeps the record; derives statuses from events |
| Model | Parses words into statements and readings; supplies parts; proposes, as candidates, a world, an operator, a reading or a grain |
| Person | States: the family of variants, each with its transport, and when it is fixed; the worlds and each job's scope; the family of operators; the base of a clash computation; the tolerance against observed targets (C010); the retention criterion; the boundary and setting; the restatement judgment where the mode needs one; where a world comes from |

Of these inputs the text constrains some: a scope must be stated
(Draft line 356: "excluded by a stated scope, not silently"), and a narrowing after a failure is a new claim
(Draft line 213: "a narrowing adopted after a failure is a new claim at a new index"); the restatement judgment
is a declared input (Draft line 362, above); the family of variations is one for support and boundary (Draft
line 712, above). Who states them, and when the family, worlds, operators, base, tolerance and criterion are
fixed, the text does not say: the Person row is this file's design rule (S-6), on the second finding of section
3. It touches two open questions: whether the restatement judgment must be stated by someone other than the
   claimant (ledger, second wave, decision 3), and the boundary and its default tag (audit 15, question 3).

A transport is part of a candidate, not an input to a compile: the anchor list is one of its coordinates
(Draft line 246: "\(\lambda\) assigns each active component \(k\) of \(E\) a nonempty anchor subnetwork"), so O
with the glossary transport and O with an anchor list are two variants, as the text treats a reassigned
component (Draft line 431: "belongs to a new candidate with its own assessment") and the label-swapped rival of
Derivation 10
(Draft line 845: "set \(t_1\) beside the rival that is \(S_1\) with its two things' labels exchanged"). Adding a
variant after a result is then the question S-5 asks. A rule found in the third round, "anchor each model
component to its counterpart plus the target components holding ports the counterpart reads and it lacks", gives
the try's transports for G and O; it is an operator that makes variants, tried on two (section 9, item 10).

Where a person accepts a model's proposal, the record keeps the model as writer and the acceptance as a separate
event (Draft lines 209 and 270, by analogy, above). Each event carries a writer and a boundary tag. The tool
schemas require the tag with no default (`ir/mcp_schemas.py` line 125, `ir/transport.py` line 129); the compact
loader defaults it to inside (`ir/formula_parser.py` line 2852), a contract's provenance to "declared" (line
2748), and, when asked to exclude other edits, writes for each a "pre-failure formal scope" rationale
(`ir/builders.py` lines 1149 to 1154). A compile states all three. [Marr:I]

*Against it.* The owner said "much of the creativity has to be left to the machine". The text permits a machine
to fix an input that it computes without reading a verdict; the rule above withholds that until a run shows it
harmless.

*What would show it wrong.* A run in which a machine-fixed input gives the same verdicts as a person-stated one,
on a case where the person does not hold the answer.

### 4.4 Variation and retention

The owner: "We already know there are mechanical constraints that apply to any variation given the hard to vary
property. Blind just means random variation." and "But we have no way of implementing it mechanically."

**The text's relation can be computed now for parameter-varied worlds; on the one case run, it shows what the
runner shows.** \(\operatorname{Pres}(F)\) takes one transport per variant across the jobs of \(F\)
(Draft line 437: "\(\operatorname{Account}(E_\upsilon,p_f,t_\upsilon,\Gamma_\upsilon)\)"), so the jobs must
share a target. For worlds that differ only in parameters this holds: one target holds every parameter as a
component at the base world's value; each world is one joint edit; each job is a question with contract
{identity, that world's edit}. The try built this for X008's two-allele copying worlds W1 to W5 and ran it with
`load_compact_spec` and `check_account`, unchanged, in both modes (in `strengthened_v2` with declared assignment
and a judgment stated by the script). The fourth round's build reproduced, from the milestones' text, the
verdicts of the eight variants and of two probe worlds, in 432 checker calls with no timeout. The family is
\(\mathcal V=\{G\}\) and eight variants of O that differ only in O's anchor list (milestones, M1). What the runs
on file show, and no more:

- O under the glossary transport is refuted in every world at the identity pair: with \(\mathcal
  V=\{G,O_{\text{gloss}}\}\), \(\operatorname{Pres}(F)=\{G\}\) for every \(F\).
- \(O_{\text{anch}}\), anchored to the target's update together with the passing-share component, is certified
  in W1 and W5 and refuted in W2, W3 and W4 at each world's own edit: \(\operatorname{Pres}(\{W1,W5\})\)
  contains it. O written as X008 wrote it gives the same verdicts under this anchor list: the transport makes
  the difference, not the passing-share port. \(O_{\text{anch}}\) was added after \(O_{\text{gloss}}\) had shown
  nothing, with no expectation filed beyond the question in the script's header.
- The other six variants, one of them stated before its run by the fourth round's builder, are refuted in every
  world at the identity pair.
- \(O_{\text{anch}}\)'s verdict turns on the passing share alone: probe worlds varying cost, or the
  heterozygote's survival, certify it; one with share 51/100 refutes it. Every refutation of it has one witness
  (frequency 3/4, homozygote survivals 0, heterozygote 1/2). It fails in W2 to W4, where X008's runner fails it.
- Under the reading of section 4.6, no refutation is at a world's state, so each refutes the encoding as stated
  and \(\operatorname{Pres}\) on these worlds rests on them. Under the other reading the fourth round's builder
  tried first, one refutation (the variant anchored to the update, the start and the three survivals, in W2) is
  at W2's state.
- A positivity bound (mean survival above zero) changes no verdict. In W2, \(O_{\text{anch}}\) also fails the
  non-vacuity and non-circularity conditions.
- G's certificates are on a target written from G's update (the try's `org("", True)`, as X008's `lang1.py` line
  434), so they are no receipt for G (Draft line 540, above). \(O_{\text{anch}}\)'s certificates in W1 and W5
  are where its relation after transport is the target's, which the target's writer arranged.
- Port sorts give one-port lower bounds (`nonneg_real`, `pos_real`, `ir/formula_parser.py` lines 216 to 221);
  the try declared every port `real`. Upper bounds and conditions over several ports are relations. Bounds put
  only in the model's background made G fail too; a probable cause, not confirmed: the kernel has no target-side
  background (Draft line 332: "together with the target's subnetwork background").

S-1 is needed for worlds that differ in components. [Marr:I] for what the checker did; [Marr:C] for the
relation.

**The runner relation** covers what the checker cannot take: claims over many generations, and worlds outside
one target. A variant survives a stated set of worlds when every claim it makes holds by the runner in each. It
is the constructor's own relation, reported beside \(\operatorname{Pres}\), never merged with it.

**Variation.** The operators never read a verdict, so variation is blind to how a variant fares. Done so far:
crossing a translator's options found no near program it had not written (X020); a mirror over lines the session
had chosen reached the best fit on file, which a later test puts out (X021, C032). The one enumerator the
harness specifies, W6-AttA's twelve small candidates, is pending in the manifest.

**How much of hard to vary is mechanical.** Given a fixed family of operators and a fixed set of jobs, note 33's
mechanical conditions are computable from the two tables: no idle part (a variant that drops the part survives
the same jobs); no prediction-preserving variant (no other variant survives them); resistance to accommodation,
read as item 4 of the note's "Considerations for a mechanical procedure" reads it, at the family's level (for a
contrary world, no variant reachable by the family's stated small edits survives it and the rest). Not
mechanical: the family itself, which every formal reconstruction must fix and the criterion does not supply
(note 33, KQ2 takeaway); the level at which a part is idle rather than robustly irrelevant (item 41 of the
note's main list); any part not in the pool. [Marr:A]

*Against it.* On the gene-level case neither G's survival nor O's says anything until a target, the variants and
the worlds are written by someone who does not hold the theory. On the bench, "near" was set mostly by one term
of the fit (about 99% of every total), and the test that replaced the first redraw criterion was devised after
the results it sorts (C032). Crossing multiplies programs, and no rule bounds it (A012).

*What would show it wrong.* A target written by someone who does not hold the theory, compiled as in the try, on
which \(\operatorname{Pres}\) and a person's judgment of which variants still account for the worlds disagree.

### 4.5 The record and the traversal space

The owner asked for "a traversal space" over past problem spaces. The record is an append-only log of events
(statements with their words, readings, inputs with writer and acceptor, operators, compiled specs, checks with
checker, version and mode, refusals with what they turned on), from which statuses are derived. Traversal is
replay: re-run a recorded problem space from its recorded inputs, or with one input changed, and report which
cells changed. Event identity is a digest over the constructor's own events, not the kernel's handles, which
changed with the second harness wave without any verdict changing (ledger, second wave, item 6). [Marr:A]

What exists: spec 02 §3.2 specifies a handle registry and a replay log and requires replay to reproduce
"identical `VerdictEnvelope` results (`100%` deterministic)"; the handle function (`compute_ir_handle`,
`ir/schema_adapters.py` lines 49 to 53) and the `ReplayLogEntry` schema (`ir/mcp_schemas.py` lines 38 to 58,
with the mode and no writer or boundary field) are built, the registry and replay are not. The IR also has
`HistoryRecord` (`ir/primitives.py` lines 84 to 110: events with an acyclic precedence) and the scope ledger
(`ScopeLedgerEntry`, `classify_ledger_transition`, lines 354 to 396), which keys on one contract's pairs and so
sees nothing when a job is dropped from a set of jobs. The record of M2 decides which of these it extends.
Timeouts are not deterministic (one re-run differed from its filed run), so replay compares a timed-out cell by
its status class only.

*For it.* The sessions' log carried sixteen sessions. *Against it.* Auditors re-ran programs, not a replay; the
log had no writer or boundary tags, was edited in place twice, and hand-written statuses went stale (C026,
D012).

*What would show it wrong.* A replay that cannot say which verdicts a change touched, or cannot reproduce a
verdict from the same inputs.

### 4.6 What each cell is marked with

A cell is one claim of one variant in one world (runner) or one variant on one job (checker). Each carries: who
checked it, with the checker's commit and mode, and the judgment it ran under where one was needed; *unchecked*
for what lies beyond the family and the span (Draft line 542, above); *not applicable* where the claim does not
apply; and *unsettled* or *timeout* as the checker returned it, never turned into a verdict. Three marks are
computed:

- *Origin*: who wrote the target, and from what. A checker cell whose target was written from the candidate's
  own update, or a runner claim whose quantity is read off how the runner computes the world (X008 result 2;
  X009's Gm), is no receipt for that candidate (Draft line 540, above). The mark subtracts nothing from the
  verdict.
- *Same relation*, a diagnostic: the candidate's update and the target side of its anchors, each component at
  the pair's edit, at every pair of the contract, with target ports the candidate lacks projected out, are one
  relation (decided by the solver; the fourth round's builder's reading). It does not bear on Account: in
  Derivation 10 the text builds an account on a transport that is faithful because
  (Draft line 843: "at every pair the two sides of (F1) and of (F2) are counterpart relations").
- *Where it was decided*: at the identity pair (by the form of the relations) or at the world's own edit (by the
  world), and whether the witness is a world's state: the parameters of the pair's own world (the base world at
  the identity pair), a frequency strictly between 0 and 1, a surviving population; a parameter the candidate
  has no port for takes the value the target's update needs at that witness (the fourth round's builder's
  reading). The checker returns no target-side witness, so the test rebuilds one. A witness that is no world's
  state makes the cell a refutation of the encoding as stated (Draft line 518, above).

*What would show it wrong.* A refutation at a world's own edit, from a target written by someone else, that a
person who does not hold the theory judges to be no criticism of the claim.

## 5. Why recombination does not make a part

Across sessions 11 to 15 no source stated a part absent from everything it had been shown; every new item was a
join, a selection by a fit, or a mirror (both audits). The mirror's relation in X021 (the mother's kind) and
drive in mothers only, first picked out by a fit, mark the edge of that claim. The reach of variation is the
closure of the pool under the stated operators (A012). The text makes the same point in its own terms
(Draft line 841: "A population whose variation could add a component carrying a thing through occlusion could be repaired by selection").
The mark the text gives construction is elsewhere, a represented target available to a critic
(Draft line 264: "in particular to a critic"), not a new part. [Marr:C]

## 6. What the semantics does not state, and a constructor needs

These are candidates for the owner. None edits the text.

- **S-1. Worlds that differ in components.** Parameter-varied worlds are jobs of one \(\operatorname{Pres}\) as
  the text stands (section 4.4). Worlds with other components are not: amend Draft line 437 to let a job carry
  its own target with a transport per (variant, job), or keep the runner relation for them.
- **S-2. A starting object.** A problem, or a question whose constraints are open, is not represented (Draft
  line 35, above). Keep problems in the constructor's language (the sessions' assumption, D002 item 3), or
  amend. This is audit 15's question 5 (ledger line 1808).
- **S-3. The provenance of what the constructor makes and keeps.** A variant made by a stated operator:
  prepared, and by whom (Draft line 264, above)? A variant retained by the machine: an evaluation, if the
  machine represents the candidates and did not prepare them (Draft line 270, above, with
  Draft line 297: "An occurrence \(o\) **represents** content \(c\)"), selected if it represents neither
  (Draft line 266: "A learner that retains among candidate transports by a condition, representing neither the candidates nor the condition, is a selection process"),
  or open. The IR already has a record for a selection episode (`SelectionThetaRecord`, with the variation
  operator, the retention condition and whether the history represents them). Audit 15, question 4; Q008.
- **S-4. Bookkeeping as restatement: withdrawn.** Earlier drafts proposed the *same relation* mark as a
  sufficient condition at Draft line 354. The text's own Derivation 10 account would carry the mark (Draft line
  843, above), and what makes G's certificates say nothing is origin, which Draft line 540 already covers. No
  amendment is proposed; the constructor records origin (section 4.6).
- **S-5. When the family of variations is fixed.** Draft lines 219 and 714 govern how a missing input is
  treated, not when a claimant may state one. The text fixes timing for a scope (Draft line 213, above) and a
  selection population
  (Draft line 262: "A population stated, enlarged or restricted after the unseen result makes a new claim at a new index").
  S-5 asks the same of Draft line 419's family: fixed before the assessment, and a variant added after a result
  (as \(O_{\text{anch}}\) was) a new claim at a new index.
- **S-6. Who states the inputs.** Section 4.3's rule.

For the checker, not the text: a declared target-side background (a gap against Draft line 332, above); domains
beyond one-port sorts (upper bounds, conditions over several ports); a target-side witness in a refutation; a
query kind for claims (A009).

## 7. What is not known

- **How a part nobody stated comes to be stated** (section 5).
- **Whether the checker's relation says more than the runner's** on any case (section 4.4).
- **Whether a reading of a problem's words can be written without the answer** (C023).
- **What a world is where the targets are observed.** From literature nothing can be redrawn (A011, C032), and
  exact fit fails on observed targets without a stated tolerance (C010).
- **Whether credit as construction is available** to anything this constructor makes. It turns on Draft line
  264's critic and on S-3, and needs the Part X evaluators, which this plan does not build (audit 15, question
  7).

A testing rule the owner accepts: evidence that something *produces* conjectures cannot come from a problem
whose answer the proposing model already holds (brief of the build sessions). The gene-level theory is such a
problem. [Marr:C]

## 8. What cuts against this theory as a whole

- Its rule that a person states the inputs was in every session played by the session holding the answer. A rule
  never kept in practice has not been tested.
- The checker's verdicts have depended on the worlds only in the try, whose target, worlds and late variant were
  written by this file's writer, who holds the gene-level theory; there they match the runner's.
- No source has stated a part outside what it had been shown (section 5), and nothing here remedies that.

## 9. Decisions that are the owner's

1. **What the constructor is for** (audit 15, question 1). As planned it is a source of candidates; credited
   construction needs the Part X evaluators first (question 7) and an answer to S-3.
2. **Who states inputs, and the boundary** (S-6; audit 15, question 3). The sessions worked under the assumption
   that model-written targets are never read as evidence for a theory (Q001), which bounds what F1 can show.
3. **The first case** (`02_milestones.md`). The owner has not chosen one.
4. **S-1, S-2, S-3, S-5:** amend, keep above the text, or neither; and whether problems are represented (audit
   15, question 5).
5. **The checker:** which mode the constructor's checker cells use (second wave, decision 1); the requests at
   the end of section 6; whether \(\operatorname{Pres}\) is built as the kernel's pending item (spec 03 §6.2,
   W4-04) or on the constructor's side (milestones, M5).
6. **Q008** (does a join made by the layer count as produced?) and **Q003** (may the layer propose a grain?),
   which bears on an operator that changes a stretch or span.
7. **What a world is where targets are observed**, and the tolerance (C010).
8. **What "blind" means** (audit 15, question 2). This plan reads the owner's "blind just means random
   variation" as "operators that read no verdict", which is narrower than random. The sessions' assumption
   (Q004, A004b) was that the model may propose and operators check, with the record saying who proposed.
9. **Questions this plan answers by default, for the owner to confirm or overrule:** a small loop on the L1
   language rather than the twelve-tool protocol (audit 15, question 6); the specification before proposer
   experiments (question 9); refusals that say more (question 8), which bears on M2's refusals.
10. **The footprint rule** (section 4.3): whether a machine may add variants by it, and whether variants it adds
    after a result are a new claim (S-5).
11. **A runner claim that does not apply** (milestones, M5): whether a world where one of a variant's claims
    does not apply is not comparable for that variant, or the claim drops out of the conjunction when another
    claim applies. On F1 the first keeps G nowhere and the second keeps it in all eight worlds.
