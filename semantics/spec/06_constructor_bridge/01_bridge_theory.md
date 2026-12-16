---
title: "Constructor bridge 01: how to get from what the semantics states to a constructor of conjectures that can be built"
created: 2026-12-16
status: draft
method: "LLM-assisted. Written from the canonical text (cited by line), the audit of the construction side, the decisions ledger, specs 02 and 03, the checker's code, research note 33 and the record of the build sessions of 2026-12-16 (sixteen sessions and two audits, read in their workspace, which git does not track; what this file rests on is set out in 03_evidence_from_build_sessions.md). Revised after two rounds of audits, one round including a trial build of two milestones; the revision notes are kept with the audits. In the second revision every line of the text and of the code cited here was opened again, and the construction of section 4.4 was tried on the present checker (scripts and outputs kept with the second round's audits, folder try/). Nothing here is approved, and the repository owner has not reviewed it."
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
entry of the build sessions' record. "The try" is the scratch construction of section 4.4, run for this
revision. The tags `[Marr:C]`, `[Marr:A]` and `[Marr:I]` mark claims about what is computed, by what procedure,
and in what machinery; they are not the text's grain index ℓ. Proposals of this file that the text does not
make are listed in section 6.

## 1. The short answer

The semantics is a theory of acceptance. It says what a candidate must satisfy to be an account (lines 330 to
362) and what a history must show for a result to count as selected, constructed or owned (lines 260 to 280);
it states no procedure for producing a candidate (audit 15, section 1). What a constructor can take from it is
the test its output must pass, the relation by which variants are retained (line 437), the inputs a verdict
takes as stated rather than derived (lines 51, 712), and what its record must hold (line 276).

The bridge proposed here has six parts: (1) a **statement language**, the owner's "symbolic dictionary"; (2) a
**parser**, the language model's job, which reads words into statements and keeps each reading as a rival; (3)
a **stated family of operators** that never read how a variant fares; (4) **retention** by two relations kept
apart: the text's own \(\operatorname{Pres}\), computed with the present checker for worlds that are parameter
edits of one target, and the constructor's runner relation for claims the checker cannot take; (5) an
**append-only record** with replay, the owner's "traversal space"; (6) a **person** who states the inputs
through which the build sessions showed the answer enters. Part (6) is a design rule backed by a finding, not a
consequence of the text. Nobody yet knows how to build a step that brings into the pool a part no source
stated (sections 5, 7). [Marr:C]

## 2. What the semantics gives a constructor

| The text | Line | What it gives a constructor |
|---|---|---|
| Account \((E,p,t,\Gamma)\) for one question: five conditions, each on supplied relations except structural non-restatement | 330 to 362 | The test where an instance compiles: `check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py` line 6029). Default mode `strengthened_v1`; `strengthened_v2` decides line 354 with declared assignment and a stated restatement judgment; the default is the owner's open decision (ledger, "Harness repairs, second wave"). |
| Inputs the semantics records and does not supply; none is chosen from the verdict wanted | 51, 219, 712 to 714 | Where a run takes a stated input. The text forbids choosing it from the answer; it does not say who states it. |
| \(\operatorname{Pres}(F)\): variants of a declared family that are accounts for every job \(f\in F\), each job a question, one transport per variant | 419, 437 | The retention relation. It needs full verdicts only, one per (variant, job); jobs that share a target can be computed with `check_account` today (section 4.4). |
| Supports and critical blocks: accounts on subsets \(W\) of \(\Gamma\) | 410, 416 | Need subset verdicts; specified as kernel work (spec 03 §6.2; manifest W4-02, W4-03 pending). Not used by this plan. |
| The history records which contributor supplied what, under what boundary; one who only chooses among contracts others wrote gives them no provenance of its own | 276, 209 | The record tags who *wrote* each input, and records a person's acceptance separately. |
| An evaluator's or checker's own provenance is recorded | 280 | Every check event names the checker, its version and mode. |
| A checking failure is a criticism only when the method is faithful; the target and contract of the criticism say whether it bears on the encoding | 518 | A refusal is recorded with what it turned on, not read as a verdict on the claim by default. |
| A receipt from tests covers the pairs tested; leaves from one generated specification share origin | 540, 542 | The unchecked ledger; worlds and accounts written by one hand are not independent. |
| A target can be written into an external notation and read back; output descriptions do not determine accounts | 683, 831 | The record is that notation; the model's own text about what it did cannot stand in for it. |
| Questions whose constraints are still open are not represented | 35 | The constructor's starting object, a problem, is outside the text (S-2). |

[Marr:C] for the left two columns; the right column reads them for a procedure, [Marr:A].

## 3. Two findings that shape the bridge

**The checker compares mechanisms, and how a theory is compiled decides what it says.** When the sixth session
compiled the gene-level account G and the organism-level account O over its worlds (X008), each world became
its own target with single-parameter edits, so W3's joint state of drive and cost never reached the checker.
The target's update was written with G's own relation, and, where passing is not varied, with O's as well:
seven of the ten verdicts are a relation compared with itself (round 2's trial build of M1). O's three
refutations are real, since O omits the passing share the target reads, but they were witnessed at a frequency
of 2. The try of section 4.4 compiled the same worlds differently and the checker then said something about the
worlds (O certified where passing is fair, refuted at each driven world's own edit), with the anchor map
deciding the verdict. [Marr:A]

**Where an input was left to the building side, the answer entered there.** In every session that built
something, the worlds, families, quantities, readings, bases, operators or translations were written by the
session, which already held the theory being tested (C002, C009, C013, C015, C017, C018, C021, C023, C024). The
one case on file where a keyless reader and the answer holder translated the same words: the holder dropped a
stated part and the reader kept it, and the gap moved by about 1200 (C028). [Marr:C]

## 4. The six parts

### 4.1 The statement language (the "symbolic dictionary")

The owner chose this reading of the dictionary: a representation language for conjectures that a proposer
writes in (ledger, end of section 8). The proposal starts from L1, the sixth session's language, and adds a
line kind only where a finding argues for it.

- **Three levels: problem, world, account** (A007). A problem is words, families of worlds and an open list of
  rivals; a world is a runnable mechanism; an account defines its quantities, states claims over a family, and
  lists what it leaves unchecked. *Lost without it:* every proposer reply on file was a mechanism, which says
  nothing about another world (X008, result 5).
- **Accounts define their own quantities** (X008 part B). *Lost:* a menu of quantities writes the answer in.
- **An `update:` line**, new: the account's one-generation update written as a relation over the world's named
  parameters. It is the only route to the checker. X008's compile route turned a menu word into a relation
  (`lang1.py`, `reads_t = q == "copies"`), which this language refuses; part B has no compile route
  (`lang1b.py`). The try wrote G's and O's updates by hand in exactly this form.
- **A replicator line and a span line**, proposed from a plain-code result (A008; X009, which ran outside L1).
  A claim reading a gene's success off the run's own state never fails (0 of 600 checks); a claim that names its
  stretch fails where the stretch is broken or is not what selection sees.
- **Readings of the problem's words, each its own statement** (A010). A reading changes what a clash detector
  reports (X011); which clash splits depends on the declared base (X013); against a rival list already holding
  the carriers-once reading the step found nothing (X011, result 3). Kept so the choice is recorded.
- **Named options inside one account** (A012), and **strict refusals that fill nothing** (A005, A007).

*Against it.* The primitives that carry the gene-level content (`share`, `count`, `pass`) were written by the
answer holder (C018). Refusals that name the language's lines steer a writer toward its form (C019). Whether
anyone else can write it without filling forms is untested (C006).

*What would show it wrong.* A rival that cannot be stated as claims over worlds (a kin-level or group-level
account that is not a choice of stretch is the nearest candidate; A008).

### 4.2 The model as semantic parser

The owner: "That requires human input. And exploration of multiple different semantic interpretations. This
is exactly the role I envisioned an LLM to have. A semantic parser." The model reads words into statements,
quotes the words each line comes from, writes each reading as a rival, and fills no gap. Asked to explain, it
also states parts for the pool. It is not asked to rank, list ten or fill a large form, which the owner reports
as triggers of divergence, confabulation or form filling. [Marr:A]

The parser must not hold the answer the run is about, on the strength of C028. That is one case, and the two
keyless readers of X018, who differed from each other by tens, were the same model as the session, "closer to
one opinion than to two" (brief of the build sessions).

*Against it.* A reader cost about 119,000 tokens, 66,000 before it read its sheet. No reading of a problem's
words has been written by a reader without the answer (C023); on the gene-level problem every available reader
holds it.

*What would show it wrong.* Two keyless parsers of one text whose statements differ by more than the parser and
the answer holder differ.

### 4.3 Who does what, and why

| Who | Does |
|---|---|
| Machine | Runs worlds; checks claims cell by cell; compiles `update:` lines to the checker in a named mode; applies stated operators; computes the two relations of section 4.4; keeps the record; derives statuses from events |
| Model | Parses words into statements and readings; supplies parts; proposes, as candidates, a world, an operator, a reading or a grain |
| Person | States: the family of worlds and its scope; the family of operators; the anchor map of each compile; the base of a clash computation; the tolerance against observed targets (C010); the retention criterion; the boundary and setting; the restatement judgment where the mode needs one; where a world comes from |

The text forbids choosing these inputs from the verdict wanted (lines 219, 714) and does not say who states
them, so the Person row is this file's design rule (S-6), resting on the second finding of section 3. It touches
two open questions: whether the restatement judgment must be stated by someone other than the claimant (ledger,
second wave, decision 3), and the boundary and its default tag (audit 15, question 3). Where a person accepts a
model's proposal, the record keeps the model as writer and the acceptance as a separate event (lines 209, 276):
acceptance does not close the route by which the answer enters. Each event carries a writer and a boundary tag
with no default; the checker's loader defaults the tag to inside (`formula_parser.py` line 2852). [Marr:C]

*Against it.* The owner said "much of the creativity has to be left to the machine". The text permits a machine
to fix an input that it computes without reading a verdict; the rule above withholds that until a run shows it
harmless.

*What would show it wrong.* A run in which a machine-fixed input gives the same verdicts as a person-stated one,
on a case where the person does not hold the answer.

### 4.4 Variation and retention

The owner: "We already know there are mechanical constraints that apply to any variation given the hard to
vary property. Blind just means random variation." and "But we have no way of implementing it mechanically."

**The text's relation can be computed now.** \(\operatorname{Pres}(F)\) (line 437) needs one full verdict per
(variant, job), with one transport per variant across jobs, so the jobs must share a target. For worlds that
differ only in parameters this holds as the text stands: one target holds every parameter as a component at the
base world's value; each world is one joint edit; each job is a question with contract {identity, that world's
edit}. The try built this for X008's five two-allele copying worlds W1 to W5 and ran it with
`load_compact_spec` and `check_account`, unchanged, ten checks in about 3 seconds, in both modes (in
`strengthened_v2` with declared assignment and a judgment stated by the script, so its certificates rest on
that statement). What it showed:

- Written as X008 wrote O (the passing-share port present, O's update reading 1/2 instead), every job gives the
  same verdict, decided at the identity pair by the relations' form: \(\operatorname{Pres}(F)=\{G\}\) for every
  \(F\). The worlds do no work.
- With O written without that port and its update anchored to the target's update together with the
  passing-share component (an anchor list, line 246), the worlds do the work: O is certified in W1 and W5 and
  refuted in W2, W3 and W4 at each world's own edit, W3's joint edit included.
  \(\operatorname{Pres}(\{W1,W5\})=\{G,O\}\); \(\operatorname{Pres}(F)=\{G\}\) once a driven world is in \(F\).
- Anchoring O's update to every parameter component instead refutes O in every world at the identity pair. The
  anchor map decides the verdict, so it is an input stated before the check, as line 248 requires of a map
  class.
- Writing bounds (frequencies and parameters in [0, 1]) into each update relation on both sides moves every
  witness into range; bounds put only in the model's subnetwork background made G fail as well, for a reason
  the try did not find.
- G's certificates remain a relation compared with itself: the target was written from G's update.

So retention over parameter-varied worlds uses the text's own relation, and S-1 is needed only for worlds that
differ in components (three alleles, blending, one locus against two). [Marr:I] for what the checker did;
[Marr:C] for the relation.

**The runner relation** covers what the checker cannot take: claims over many generations, and worlds outside
one target. A variant survives a stated set of worlds when every claim it makes holds by the runner in each.
It is the constructor's own relation, reported beside \(\operatorname{Pres}\), never merged with it.

**Variation.** The operators never read a verdict, so variation is blind to how a variant fares. What has been
done is blind crossing with retention by a declared fit: crossing a translator's options reproduced the
translator's own join and found no near program it had not written (X020); a mirror over lines the session had
chosen reached the best fit on file, which a later test puts out as a rival (X021, C032).

**How much of hard to vary is mechanical.** Given a fixed family of operators and a fixed set of jobs, note 33's
mechanical conditions are computable from the two tables: no idle part (a variant that drops the part survives
the same jobs); no prediction-preserving variant (no other variant survives them); resistance to accommodation,
read as note 33's item 4 reads it, at the family's level (for a contrary world, no variant reachable by the
family's stated small edits survives it and the rest) (note 33, "Considerations for a mechanical procedure").
Not mechanical: the family itself, which every formal reconstruction must fix and the criterion does not supply
(note 33, KQ2 takeaway); the level at which a part is idle rather than robustly irrelevant (item 41); any part
not in the pool. [Marr:A]

*Against it.* On the gene-level case G passes as a relation compared with itself, so its survival carries no
content until a target is written by someone else. On the bench, "near" was set mostly by one term of the fit
(about 99% of every total), and the test that replaced the first redraw criterion was devised after the results
it sorts (C032). Crossing multiplies programs, and no rule bounds it (A012).

*What would show it wrong.* A target written by someone who does not hold the theory, compiled as in the try,
on which \(\operatorname{Pres}\) and a person's judgment of which variants still account for the worlds
disagree.

### 4.5 The record and the traversal space

The owner: "the record shouldn't just be destroyed after one use of the tool. There needs to be a traversal
space for when a verdict fails to implement, or when a user may want to go over a past problem space to
refine it based on new data." The record is an append-only log of events (statements with their words,
readings, inputs with writer and acceptor, operators, compiled specs, checks with checker, version and mode,
refusals with what they turned on), from which statuses are derived. Traversal is replay: re-run a recorded
problem space from its recorded inputs, or with one input changed, and report which cells changed. Event
identity is a digest over the constructor's own events, not the kernel's handles, which changed with the
second harness wave without any verdict changing (ledger, second wave, item 6). [Marr:A]

The repository has pieces: the handle function (`compute_ir_handle`, `ir/schema_adapters.py` lines 49 to 53)
and the `ReplayLogEntry` schema (`ir/mcp_schemas.py` lines 38 to 58, with the mode and no writer or boundary
field) are built; spec 02 §3.2's registry and replay are not.

*For it.* The sessions' log carried sixteen sessions; auditors re-ran figures from the folders it points to.
*Against it.* That was re-running programs, not replay; the log had no writer or boundary tags; it was edited in
place twice; statuses written by hand went stale (C026, D012).

*What would show it wrong.* A replay that cannot say which verdicts a change touched, or cannot reproduce a
verdict from the same inputs.

### 4.6 What each cell is marked with

A cell is one claim of one variant in one world (runner) or one variant on one job (checker). Each carries:
who checked it, with the checker's mode; *unchecked* for what lies beyond the family and the span, which a
receipt from tests never covers (line 542); *not applicable* where the claim does not apply. Two marks are
computed:

- *Same relation*: a checker cell whose target update and candidate update are one relation under renaming,
  and a runner claim that reads its quantity off the run's own state or whose grain is the unit the runner
  transmits in that world (the haplotype at zero recombination; X009). Such a pass is kept and reported apart:
  it is a verdict, not content.
- *Where it was decided*: a refutation decided at the identity pair (by the form of the relations) or at the
  world's own edit (by the world). Compiles bound every port in their relations, so witnesses lie in range; a
  witness in range that is not a world's own state stays a refutation of the encoding as stated, which line 518
  leaves to its target and contract to place.

*What would show it wrong.* A refutation at a world's own edit, from a target written by someone else, that a
person who does not hold the theory judges to be no criticism of the claim.

## 5. Why recombination does not make a part

Across sessions 11 to 15 no source stated a part absent from everything it had been shown; every new item was a
join, a selection by a fit, or a mirror (both audits). The mirror's relation in X021 (the mother's kind) and
drive in mothers only, first picked out by a fit, mark the edge of that claim. The reach of variation is the
closure of the pool under the stated operators (A012). The text puts the same point in its own terms: a
population whose members compute by one fixed function admits no survivor at a new change, and "a population
whose variation could add a component carrying a thing through occlusion could be repaired by selection"
(line 841). The mark the text gives construction is elsewhere: a represented target available to a critic
(line 264), not a new part. [Marr:C]

## 6. What the semantics does not state, and a constructor needs

These are candidates for the owner. None edits the text.

- **S-1. Worlds that differ in components.** Parameter-varied worlds are jobs of one \(\operatorname{Pres}\) as
  the text stands (section 4.4). Worlds with other components are not: amend line 437 to let a job carry its own
  target with a transport per (variant, job), or keep the runner relation for them.
- **S-2. A starting object.** A problem, or a question whose constraints are open, is not represented (line 35).
  Keep problems in the constructor's language (the sessions' assumption, D002 item 3), or amend.
- **S-3. The provenance of what the constructor makes and keeps.** A variant made by a stated operator: prepared,
  and by whom (line 264)? A variant retained by the machine: an evaluation (line 270, if the machine represents
  the candidates in the sense of line 297 and did not prepare them), selected (line 266, if it represents
  neither candidates nor condition), or open until the first question is answered. Audit 15, question 4; Q008.
- **S-4. Bookkeeping as restatement.** A claim that holds by how the run is computed looks like the restatement
  the text leaves to a stated judgment (line 362) (X008 result 2; A008; X009's Gm). The *same relation* mark
  could be offered as a checkable sufficient condition at line 354, as Decision 5 was for an answer that moves
  only when overwritten.
- **S-5. When the family of variations is fixed.** Lines 219 and 714 govern how a missing input is treated, not
  when a claimant may state one. Ledger item B8 asked this of the population, and line 262 now answers it; S-5 is
  the same question for line 419's family: fixed before the assessment, a family stated or enlarged after it a
  new claim at a new index.
- **S-6. Who states the inputs.** Section 4.3's rule.

For the checker, not the text: a domain of reachable states, so that bounds need not be written into every
relation; a query kind for claims (A009).

## 7. What is not known

- **How a part nobody stated comes to be stated.** In the text's terms this is the reach of variation (line 841);
  nothing on file does it.
- **Whether a reading of a problem's words can be written without the answer** (C023).
- **What a world is where the targets are observed.** From literature nothing can be redrawn (A011, C032), and
  exact fit fails on observed targets without a stated tolerance (C010).
- **Whether credit as construction is available** to anything this constructor makes. It turns on line 264's
  critic and on S-3, and needs the Part X evaluators, which this plan does not build (audit 15, question 7).

A testing rule the owner accepts: evidence that something *produces* conjectures cannot come from a problem
whose answer the proposing model already holds (brief of the build sessions). The gene-level theory is such a
problem. [Marr:C]

## 8. What cuts against this theory as a whole

- Its rule that a person states the inputs was in every session played by the session holding the answer. A
  rule never kept in practice has not been tested.
- The only case on which the checker's verdicts have been made to depend on the worlds is the try, whose target,
  anchor map and worlds were all written by the writer of this file, who holds the gene-level theory.
- Sixteen sessions produced no part outside what its source was shown. Section 5 describes this; it does not
  remedy it.

## 9. Decisions that are the owner's

1. **What the constructor is for** (audit 15, question 1). As planned it is a source of candidates; credited
   construction needs the Part X evaluators first (question 7) and an answer to S-3.
2. **Who states inputs, and the boundary** (S-6; audit 15, question 3).
3. **The first case** (`02_milestones.md`). The owner has not chosen one.
4. **S-1 to S-5:** amend, keep above the text, or neither.
5. **The checker:** which mode the constructor's checker cells use (second wave, decision 1); a state domain; a
   query kind for claims (A009).
6. **Q008** (does a join made by the layer count as produced?) and **Q003** (may the layer propose a grain?),
   which bears on an operator that changes a stretch or span.
7. **What a world is where targets are observed**, and the tolerance (C010).
8. **What "blind" means** (audit 15, question 2). This plan reads the owner's "blind just means random
   variation" as "operators that read no verdict", which is narrower than random; the owner should say whether
   that answers question 2.
9. **Questions this plan answers by default, for the owner to confirm or overrule:** a small loop on the L1
   language rather than the twelve-tool protocol (audit 15, question 6), and the specification before proposer
   experiments (question 9).
