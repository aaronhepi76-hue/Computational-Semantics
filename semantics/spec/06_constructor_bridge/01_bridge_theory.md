---
title: "Constructor bridge 01: how to get from what the semantics states to a constructor of conjectures that can be built"
created: 2026-12-16
status: draft
method: "LLM-assisted. Written from the canonical text (cited by line), the audit of the construction side, the decisions ledger, specs 02 and 03, the checker's code, research note 33 and the record of the build sessions of 2026-12-16 (sixteen sessions and two audits, read in their workspace, which git does not track; what this file rests on is set out in 03_evidence_from_build_sessions.md). Revised after a first round of two audits (one against the text, the ledger and the code; one against the build sessions' record); the revision note is kept with the audits. One figure was re-run for this file: the gene-level runs of the sixth build session reproduce on the present checker in its default mode. Nothing here is approved, and the repository owner has not reviewed it."
sources:
  - semantics/claude_fable_semantics.md
  - semantics/audit/15_construction_side/00_summary.md
  - semantics/spec/04_decision_brief.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - src/fable_harness/
  - "research_notes/Symbolic cognition across minds and machines/33_hard_to_vary_explanation_criteria.md"
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
layer: semantics (proposal for a constructor above the checker; see ADR-0005)
---

# Constructor bridge 01: the theory

Line numbers without a file are lines of the canonical text, `semantics/claude_fable_semantics.md`. "Evidence
file" is `03_evidence_from_build_sessions.md` beside this one; an identifier such as X008 or C028 names an
entry of the build sessions' record, and the evidence file says what it found. The tags `[Marr:C]`, `[Marr:A]`
and `[Marr:I]` mark claims about what is computed, by what procedure, and in what machinery; they are not the
text's grain index ℓ. Where this file proposes something the text does not say, it says so; those proposals
are listed in section 6.

## 1. The short answer

The semantics is a theory of acceptance. It says what a candidate must satisfy to be an account (lines 330 to
362), what a history must show for a result to count as selected, constructed or owned (lines 260 to 270, 553
to 580), and what a question is (lines 187 to 219). It states no procedure for producing a candidate (audit 15,
section 1). A constructor cannot be read off it. What can be read off it is what the constructor's output must
satisfy, which inputs a verdict takes as stated rather than derived (lines 51, 712), and what any retention
step the constructor performs counts as (line 270). [Marr:C]

The bridge proposed here has six parts: (1) a **statement language** above the checker, the owner's "symbolic
dictionary"; (2) a **parser**, the language model's job, which reads words into statements and keeps each
reading as a rival; (3) a **declared family of operators** that never read how a variant fares; (4)
**retention** by runs and, where an instance compiles, by the checker, with every cell marked by what checked
it; (5) an **append-only record** from which statuses are derived and past runs replayed, the owner's
"traversal space"; (6) a **person** who states the inputs that the build sessions showed the answer enters
through. Part (6) is this file's design rule, backed by a finding, not a consequence of the text (section
4.3). Nobody yet knows how to build a step that brings into the pool a part that no source stated (sections 5,
7).

## 2. What the semantics gives a constructor

| The text | Line | What it gives a constructor |
|---|---|---|
| A candidate is \((E,p,t,\Gamma)\) for one question; Account is five conditions, each on supplied relations except structural non-restatement | 330 to 362 | The retention test where an instance compiles: `check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py` line 6029). Its default mode still certifies known restated answers; `strengthened_v2` decides line 354 and needs a declared assigner and a stated restatement judgment; the default is the owner's open decision (ledger, "Harness repairs, second wave"). |
| Declared inputs are stated and recorded, not supplied; a verdict that turns on a missing one is reported unsettled | 51, 712 to 714 | The list of places where a constructor's run takes an input it may not derive. |
| Particular inputs may not be fixed after the result: a masking boundary, a narrowed scope, a map class, a selection population | 144, 213, 248, 262 | The text's own bans on choosing after seeing the answer. None names the family of variations (section 6, S-5). |
| \(\operatorname{Pres}(F)\): the variants of a declared family \(\mathcal V\) that are accounts for every job in \(F\), one transport per variant across jobs | 419, 437 | The hard-to-vary relation, for jobs that share a target. Specified (spec 03 §6.2 item 3, over edits of one account); not built (manifest W4-02 to W4-04 pending). |
| Selected: population, operator, history, and retention by something that represents neither candidates nor condition; a retention by a process that represents the candidates, among candidates it did not prepare, prepares nothing and is recorded as an evaluation | 260, 270 | What every retention step of this constructor is: an evaluation. Only the making of a variant can carry a provenance. |
| Work supplied from outside the boundary stays an outside contribution; a population restricted by a constructed design has a constructed restriction | 580, 262 | A family of operators stated by a person is an outside contribution (line 580); if it is read as the restriction of a population, line 262 says the same. |
| A checking failure is a criticism only when the method is faithful; the target and contract of the criticism say whether it bears on the encoding | 518 | A refusal is recorded with its cause and is not read as a verdict on the claim by default. |
| A receipt from tests covers the pairs tested; leaves from one generated specification share origin | 540, 542 | What the unchecked ledger holds, and why worlds and accounts written by one hand are not independent. |
| Recursion may run through a notation written out and read back; output descriptions do not determine accounts | 683, 831 | The record is that notation; the model's own text about what it did cannot stand in for it. |
| Questions whose terms are open are not represented; no notion of a problem | 35, 549 | The constructor's starting object is outside the text (S-2). |

[Marr:C] for the left two columns; the right column reads them for a procedure, [Marr:A].

## 3. Two findings that shape the bridge

**A theory is not a mechanism, and the checker checks mechanisms.** The gene-level theory is claims across many
worlds; a world is a mechanism. When the sixth session wrote that theory and an organism-level rival as claims
over eight worlds (X008), one-generation instances went down to the checker. Its content there is the rival's
refutations in the three drive worlds; its certificates of the gene-level update carry nothing, because the
target was written with the same copying relation (X008, result 2; C005). The eighth session found that a claim about a quantity at a grain coarser than the target's parts is
not something the checker as called settled: of 30 checks, none turned on whether the claim holds, and most
refusals came from points no world reaches (X010). [Marr:A]

**Where an input was left to the building side, the answer entered there.** In every session that built
something, the worlds, families, quantities, readings, bases, operators or translations were written by the
session, which already held the theory being tested (C002, C009, C013, C015, C017, C018, C021, C023, C024). The
clearest case: the answer holder's translation of a proposer's reply dropped a part the proposer had stated,
and a reader without the answer, translating the same words, kept it; the gap moved by about 1200 (C028). A
second case is of another kind: the holder ran one reply and not the other, and the one not run held the
nearest program (C030). Some of these places are declared inputs of the text (the family of variations, line
419; the map class, line 248; the scope, line 213; the restatement judgment, line 362); others, such as who
writes a world or who translates, are not named by the text at all. [Marr:C]

## 4. The six parts

### 4.1 The statement language (the "symbolic dictionary")

The owner chose this reading of the dictionary: a representation language for conjectures that a proposer
writes in (ledger, end of section 8). The proposal starts from the language the sixth session built, called L1
there, and adds a line kind only where a finding argues for it.

- **Three levels: problem, world, account** (A007). A *problem* is words, families of worlds and an open list
  of rivals; a *world* is a runnable mechanism; an *account* defines its quantities, states claims over a
  family, and lists what it leaves unchecked. *Lost without it:* every proposer reply on file was a mechanism,
  which says nothing about another world (X008, result 5).
- **Accounts define their own quantities from the world's primitives** (X008 part B). *Lost:* a menu of
  quantities supplied by the language writes the answer in.
- **A replicator line and a span line**, proposed from a plain-code result and never built in L1 (A008;
  X009, which ran outside L1). A claim reading a gene's success off the run's own state never fails (0 of
  600 checks); a claim that names its stretch fails where the stretch is broken or is not what selection sees.
  A rule tying stretch to recombination and span held in 28 cells that could fail (42 claims by X009's output,
  14 of them ties; its README says 39) and failed in 3 under epistasis; it ranks grains and predicts no value
  (C021).
- **Readings of the problem's words, each kept as its own statement** (A010). A reading changes what a clash
  detector reports (X011), which clash splits depends on the declared base (X013), and against a rival list
  already holding the carriers-once reading the step found nothing ("noise", X011 result 3). Kept as rivals so
  the choice is recorded, not silent; no discovery is claimed for it.
- **Named options inside one account** (A012). A keyless translator writing named options, asked for "the
  combinations", produced the nearest join on file (16.0) from a proposer whose own best was 1870.9 behind
  (X020).
- **Strict refusals that name the missing or unknown line and fill nothing** (A005, A007). *Lost:* a gap
  filled by the parser is the answer holder's choice again.

The language is not mathematics in the sense of the text's organizations; it compiles to them at bounded
worlds where it can (section 4.6), the sessions' working assumption (D002, item 4). [Marr:A]

*Against it.* The primitives that carry the gene-level content (`share`, `count`, `pass`) were written by the
answer holder (C018); a world language without `pass` was named from the sixth session on and not built.
Refusals that name the language's lines steer a writer toward its form (C019). Whether anyone else can write it
without filling forms is untested (C006); given large nested forms, models invented content or declared the
form broken (audit 15, section 3).

*What would show it wrong.* A rival that cannot be stated as claims over worlds (a kin-level or group-level
account that is not a choice of stretch is the nearest candidate; A008); or a world language without `pass` on
which the gene-level claim's content disappears.

### 4.2 The model as semantic parser

The owner: "That requires human input. And exploration of multiple different semantic interpretations. This
is exactly the role I envisioned an LLM to have. A semantic parser." The model reads words into statements
(problems into readings, a reply into an account with named options, a passage into a world), quotes the words
each line comes from, keeps hedges, writes each reading as a rival, and fills no gap. [Marr:A]

The reason the parser must not hold the answer the run is about is C028: the one case on file where a keyless
reader and the holder translated the same words, the holder dropped a stated part and the reader kept it. The two
keyless readers differed from each other by tens (X018) and from the holder by about 1200. That is one case,
and the readers were the same model as the session, "closer to one opinion than to two" (brief of the build
sessions), so their small spread is weak evidence.

Asked to explain, the model also states parts for the pool. It is not asked to rank, list ten, generalise or
fill a large form, which the owner reports as triggers of divergence, confabulation or form filling.

*Against it.* A reader as served cost about 119,000 tokens on average, 66,000 of them before it read its sheet.
Two readers wrote 68 and 47 programs from one reply, which the session and one auditor call the owner's
"filling correctly" at full size. No reading of a problem's words has been written by a reader without the
answer; both readings in X011 were the holder's (C023); and on the gene-level problem every available reader
holds the answer.

*What would show it wrong.* Two keyless parsers of one text whose statements differ by more than the parser
and the answer holder differ; or a parser that, given a problem in words, cannot write a reading without being
handed the line kinds that carry the answer.

### 4.3 Who does what, and why

| Who | Does | Reason |
|---|---|---|
| Machine | Runs worlds; checks claims cell by cell; compiles instances to the checker in a named mode; applies declared operators; computes the retention relation of section 4.4; keeps the record; derives statuses from events | Once its inputs are fixed, none of these needs a judgment. |
| Model | Parses words into statements and readings; supplies parts when asked to explain; proposes, as candidates only, a change to an input (a world, an operator, a reading, a grain) | The owner's assignment; C028. A proposal becomes an input only when stated by the next row. |
| Person | States: the family of worlds and its scope; the family of operators; the base of a clash computation; the tolerance against observed targets (C010); the fit and threshold, if any, by which "near" is retained; the boundary and setting; the restatement judgment where the checker needs one; where a world comes from | This file's design rule. The text records these inputs and does not say who states them (lines 51, 712). The rule rests on the second finding of section 3. |

The rule touches two questions the ledger keeps open: whether the restatement judgment must be stated by
someone other than the claimant (ledger, "Harness repairs, second wave", decision 3), and the boundary and its
default tag (audit 15, question 3). [Marr:C]

Two consequences follow from the text. Every retention the machine performs is an evaluation and prepares
nothing (line 270). And a family of operators stated by a person is work supplied from outside the system's
boundary (line 580), so the family-level step cannot be credited to the machine; it bears on decision 1.

A "person" may be a session that has not seen the answer, if the owner allows it. Each event carries its
author and boundary tag with no default (the checker's loader defaults to inside, `formula_parser.py` line
2852); the build sessions assumed such tags (D002, item 2) and never recorded them.

*Against it.* The owner said "much of the creativity has to be left to the machine". This table leaves the
machine no creative step beyond variation within a stated family: a finding about what is known how to build,
not about what is possible (section 7).

*What would show it wrong.* An input that a machine fixes without the answer entering there: a run in which a
reader without the answer, using the machine-fixed input, reaches the same verdicts as with a person-stated one.

### 4.4 Variation, retention, and how much of hard to vary is mechanical

The owner: "We already know there are mechanical constraints that apply to any variation given the hard to
vary property. Blind just means random variation." and "But we have no way of implementing it mechanically."

The text's constraint is \(\operatorname{Pres}(F)\) (line 437). It does not reach a theory over worlds as the
text stands: one transport per variant serves every job, and a transport runs from one question's target, so
the jobs must share a target. Worlds with different components are not jobs of one \(\operatorname{Pres}\).
S-1 sets out the routes. Until one is taken, the constructor's retention is **its own relation**, named as
not the text's: a variant survives a set of worlds when, in each,
its claims hold by the runner or its instance is certified by the checker, each cell marked which. [Marr:C]

Relative to a fixed family of operators, the conditions note 33 lists as mechanical are computable over that
relation (note 33, "Considerations for a mechanical procedure", items 1 to 4 and 8): which parts are idle,
whether any other variant survives the same worlds, and whether adding a contrary world leaves the account
standing. [Marr:A] The variation can be blind to how a variant fares, because the operators never read a
verdict. What has been done is narrower than that: blind crossing with retention by a declared fit. Crossing
a translator's options reproduced the translator's own join and found no near program it had not written
(X020); a mirror applied as a rule over the parts the session had flagged as reading a role reached the best
fit on file, 9.7, which the own-fit test then puts out as a rival (X021, C032). Retention by Account or by
\(\operatorname{Pres}\) has not been done.

The owner's second sentence holds at one place: the family itself. Note 33 finds that every formal
reconstruction of hard to vary must fix a variant space and that the criterion supplies none (note 33, KQ2
takeaway; "What the literature says cannot be captured mechanically"); the text makes the family a declared
input (lines 419, 712). Not mechanical, then: the family; the level of description at which a part is idle
rather than robustly irrelevant (note 33, item 41); any independent support of a part, which needs a world
outside the run; and any part not in the pool.

*Against it.* On the gene-level case the bookkeeping form of the claim never fails, so crossing gene-level
options may tie everywhere (S15's move 2, not tried). On the bench, "near" was set mostly by one term of the
fit (about 99% of every total); the first redraw criterion put out the hidden mechanism with the rival (C029);
the own-fit test that replaced it was devised after the results it sorts (C032), and it needs worlds one can
draw from, which the literature is not. Crossing multiplies programs, and no rule bounds it (A012).

*What would show it wrong.* A stated family over which the computed relation disagrees with a person's
judgment of which variants still account for the worlds, on a case where the person does not hold the answer.

### 4.5 The record and the traversal space

The owner: "the record shouldn't just be destroyed after one use of the tool. There needs to be a traversal
space for when a verdict fails to implement, or when a user may want to go over a past problem space to
refine it based on new data." The record is an append-only log of events (statements with their words, readings,
inputs with who stated them, operators, runs, checks with checker and mode, refusals with causes), from which
statuses are derived. Traversal is replay: re-run a past problem
space with one input changed (a new world, a new record, a new reading) and report which cells changed.
Repository parts exist for it: spec 02 §3.2 specifies content-addressed handles and a replay log that must
reproduce byte-identical digests (not built), and the post-failure narrowing guard is built
(`ScopeLedgerEntry`, `evaluate_append`, `src/fable_harness/ir/primitives.py` lines 354 to 396; its details are
the owner's open item A13). [Marr:A]

A store of results would not do: provenance and shared-origin verdicts read histories (lines 258 to 282,
540), and the model's report of what it did cannot stand in for one (line 831).

*For it.* The sessions' event log with its files carried sixteen sessions, and two auditors re-ran figures
from the experiment folders it points to (seven and three), all as filed. *Against it.* That was re-running
programs, not replay from the log; the log never carried author or boundary tags; it was edited in place twice
(X010, X011); and statuses written by hand went stale (C026, D012). Replay, tags and append-only enforcement are
new work.

*What would show it wrong.* A replay after a change that cannot say which earlier verdicts the change touched,
or a verdict that a replay cannot reproduce on the same inputs.

### 4.6 What goes down to the checker, and what is marked

Each cell (account, claim, world, span) gets one mark: *checked by the checker*, with its mode, for instances
compiled as mechanisms (X008); *checked by the runner only*, a stand-in the record names (A009, point 3);
*unchecked*, for the universal beyond the family and the span, which a receipt from tests never covers (line
542); *not applicable*, where the claim does not apply to the world. Claims that hold by how the run is
computed (the quantity read off the run's own state, or a relation that is an identity in the world, as the
haplotype grain at zero recombination; X009) are flagged and never counted as content, and so is a checker
certificate whose target was written from the candidate's own relation (X008). A refusal whose witness is a
state the encoding admits and no world reaches is recorded as such, pending a leaf that shows the state
unreachable or a declared scope that excludes it (lines 213, 518); it is not read as a criticism of the claim,
nor by default as a fault of the encoding. [Marr:A]

On X010: the one-to-one map it met is in the glossary builder (`src/fable_harness/ir/builders.py` lines 2285
to 2307); given `lam`, the compact loader builds anchor lists (`formula_parser.py` lines 2824 to 2831; line
246), and a spec with one coarse component anchored to two was certified (audit of round 1). X010 chose the
glossary form. Its other causes remain: ports are unbounded reals, so witnesses fall at negative or
empty frequencies, and holding them in range with components inside the present format was not tried; and a
certificate or refusal can turn on the edit or the contract rather than on the claim (Gm refused under
non-circular dependence in six worlds, certified as an identity in four). [Marr:I]

*What would show it wrong.* Grain claims written with anchor lists and with components that hold the ports to
reachable values, still unsettled for the claim's own reason; then claims need their own query kind (A009),
which is a change to the checker for the owner.

## 5. Why recombination does not make a part

Across five sessions no source stated a part absent from everything it had been shown; every new item was a
join, a selection by a fit, or a mirror (both audits). Two items mark the edge of that claim: the mirror gave a
relation no source stated in that form (the mother's kind, X021), and drive in mothers only was first stated
by a fit's selection among options a reader had listed (audit B). Both are images of stated parts under an
operator. The claim is that the reach of variation is the closure of the pool under the declared operators
(A012): an operator family that only crosses, drops and mirrors cannot reach a part outside that closure. The
text has a result of the same shape for selection among transports (line 787); it is about transports, not
the parts of theories, so it is an analogy here, not a consequence. [Marr:C]

Bringing in a new part, or a new operator, is in this proposal an event with its author, made before the runs
it enters (S-5). What produces a good such event is not known.

## 6. What the semantics does not state, and a constructor needs

These are candidates for the owner. None edits the text; each names the line it would touch.

- **S-1. A theory as claims over a family of worlds.** Needed, not optional: line 437 takes one transport per
  variant across jobs, so jobs must share a target. Options: worlds as admitted edits of one base target, so
  the theory is one account at a contract admitting them (no amendment, where worlds share components; X008
  already writes each world as edits of a base W0, one per world); jobs with their own targets and a transport
  per (variant, job) (an amendment to line 437); or a relation the constructor defines and marks as not the
  text's (section 4.4, the present proposal).
- **S-2. A starting object.** A constructor starts from a problem, or from a question whose terms are open;
  the text represents neither (lines 35, 549). Keep problems in the constructor's language, outside the text
  (the sessions' assumption, D002 item 3), or amend lines 35 and 549.
- **S-3. "Prepare", narrowed.** Retention by the checker or by section 4.4's relation is settled by line 270:
  it prepares nothing. What is open is whether applying a stated operator to stated parts prepares the result,
  and by whom (line 264; audit 15, question 4; Q008 for joins).
- **S-4. Bookkeeping as restatement.** A claim whose quantity is the run's own count looks like the
  restatement the text leaves to a stated judgment (line 362); the checker refused one in six worlds and
  certified it in four (X010). A mechanical sufficient condition could be a checkable rule at line 354, as
  Decision 5 was for an answer that moves only when overwritten.
- **S-5. When the family of variations is fixed.** The text bans fixing a population after the result (line
  262) and does not say when the family of line 419 is fixed. Proposal: it is fixed before the assessment, and
  a family stated or enlarged after it is a new claim at a new index.
- **S-6. Who states the inputs.** Section 4.3's rule, offered with ledger "Harness repairs, second wave"
  decision 3 and audit 15 question 3.

For the checker, not the text: a domain of reachable states; a query kind for claims (A009); the checker's own
provenance in every refusal (line 280); every refuted conjunct, not only the first (audit 15, section 3).

## 7. What is not known

- **How a part nobody stated comes to be stated.** Section 5 says where it sits; nothing on file does it.
- **Whether a reading of a problem's words can be written without the answer.** Every reading on file was the
  answer holder's (C023), and on the gene-level problem every available reader holds it.
- **What a world is where the targets are observed.** On the bench a generator answered requests; from
  literature nothing can be redrawn (A011, C032), and exact fit fails on observed targets without a declared
  tolerance (C010).
- **Whether credit as construction is available** to anything this constructor makes (S-3, section 4.3), and
  whether the owner wants it (audit 15, question 1).

A testing rule the owner accepts: evidence that something *produces* conjectures cannot come from a problem
whose answer the proposing model already holds (brief of the build sessions). The gene-level theory is such a
problem. [Marr:C]

## 8. What cuts against this theory as a whole

- Its rule that a person states the inputs was in every session played by the session holding the answer
  (section 3). A rule never kept in practice has not been tested.
- The record's comparisons on the gene-level case date from sessions six to eight, by the answer holder; since
  the eleventh, all were on the test bench (S16's map of the record).
- Sixteen sessions produced no part outside what its source was shown. Section 5 describes this; it does not
  remedy it.
- In the checker's default mode a restated answer can be certified; under the mode that decides line 354,
  X008's compile-down as filed is refuted in all ten cells for want of a declared assigner (audit of round 1).

## 9. Decisions that are the owner's

1. **What the constructor is for:** credited construction, a source of candidates, or both (audit 15,
   question 1); a person-stated family is an outside contribution (section 4.3).
2. **Who states inputs, and the boundary** (S-6; audit 15, question 3).
3. **The first case** (`02_milestones.md`, "The first case"). The owner has not chosen one.
4. **S-1 to S-5:** amend, keep above the text, or neither.
5. **Changes to the checker:** a state domain, a query kind for claims (A009); and which mode the constructor's
   checker cells use (ledger, second wave, decision 1).
6. **Q008:** does a join made by the layer count as produced? **Q003:** may the layer propose a grain, which
   the text treats as a declared index? It bears on the operator that changes a stretch or span.
7. **What a world is where targets are observed:** literature, an experiment, or a generator written by someone
   who then does not propose or judge; and the tolerance (C010).
8. **"Prepare"** (S-3; audit 15, question 4).
