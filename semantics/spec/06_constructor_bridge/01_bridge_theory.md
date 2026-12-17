---
title: "Constructor bridge 01: how to get from what the semantics states to a constructor of conjectures that can be built"
created: 2026-12-16
status: draft
method: "LLM-assisted. Written from the canonical text (cited by line, with the words relied on quoted beside each claim and checked with scripts/check_quotations.py), the audit of the construction side (its summary and 02_what_the_code_builds.md), the decisions ledger, specs 02 and 03, the manifest tests/fable_harness/normative_coverage.json, the checker's code, research note 33 and the record of the build sessions of 2026-12-16 (sixteen sessions and two audits, read in their workspace, which git does not track; what this file rests on is set out in 03_evidence_from_build_sessions.md). Revised after six rounds of audits, with trial builds of two milestones in the second and fourth rounds and a re-run of the fourth round's build in the fifth; the sixth revision made corrections only, and the seventh, after a seventh round read the passages the sixth changed, made corrections only; the eighth, after the owner's answers of 2026-12-17, records two answers and works in the two changes the owner asked for; the ninth made corrections after a reading of the eighth; the tenth works in the owner's answers on what background means in a tie and on variation of accounts; the eleventh made corrections after a reading of the tenth; the fifth revision consolidated the file, moving runs, cells and procedures to the evidence file and the milestones. The revision notes are kept with the audits. Nothing here is approved beyond the owner's answers it quotes; the owner answered from a report on the proposal."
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

"Draft line N" is line N of the canonical text, `semantics/claude_fable_semantics.md`; the words after it are
quoted from that line. "Evidence file" is `03_evidence_from_build_sessions.md` beside this one, which holds
every run, cell and count this file draws on; an identifier such as X008 or C028 names an entry of the build
sessions' record. The tags `[Marr:C]`, `[Marr:A]` and `[Marr:I]` mark claims about what is computed, by what
procedure, and in what machinery; they are not the text's grain index ℓ.

## 1. The short answer

The semantics is a theory of acceptance. It says when a candidate is an account
(Draft line 330: "exactly when the following five conditions hold") and, in Part IV's provenance clauses, what a
history must show for a result to count as selected, constructed or induced; it states no procedure for
producing a candidate (audit 15, section 1). A constructor can take from it the test its output must pass, the
relation \(\operatorname{Pres}\) of Part VI over a declared family of variants, and the inputs a verdict takes
as stated rather than derived
(Draft line 51: "stated inputs that are neither primitives, indices nor derived, which the semantics records and does not supply").

The bridge proposed here has six parts: (1) a **statement language**, the owner's "symbolic dictionary"; (2) a
**parser**, the language model's job, which reads words into statements and keeps each reading as a rival; (3) a
**stated family of operators** of two recorded kinds, blind and directed, the second not built (section 4.4),
beside a **search** over worlds (section 4.4a); (4) **retention** by two relations kept apart: the text's
\(\operatorname{Pres}\), which the present checker can compute for worlds that are parameter edits of one
target, and the constructor's runner relation for claims the checker cannot take; (5) an **append-only record**
with replay, the owner's "traversal space"; (6) a **rule on inputs**: anyone may propose one, the record names
its writer, it is fixed before the run that reads it, and a person or an observation on file admits a world as
evidence. Parts (5) and (6) are this proposal's design, not consequences of the text. [Marr:C]

## 2. What the semantics gives a constructor

- **The test.** Where an instance compiles, `check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py` line 6029)
  decides it in one of three modes (`strict_baseline`, `strengthened_v1`, the default, and `strengthened_v2`).
  [Marr:I]
- **Stated inputs, and when they are fixed.** Among the stated inputs the text lists
  (Draft line 712: "the family of variations in an assessment of support or boundary (Part VI)") and the
  restatement judgment (Draft line 362: "The judgment is a declared input of an account claim"). It forbids
  filling a missing one from the answer (Draft line 219: "no missing input is chosen from the desired answer").
  It fixes the time of many: background (Draft line 127: "fixed before assessment"); a scope, after a failure
  (Draft line 213: "a narrowing adopted after a failure is a new claim at a new index"); normal conditions
  (Draft line 215: "when the normal conditions are fixed before any failure"); a map class
  (Draft line 248: "the restriction is declared before fidelity is assessed"); a selection population
  (Draft line 262: "A population stated, enlarged or restricted after the unseen result makes a new claim at a new index");
  a restriction of a mechanistic map class
  (Draft line 638: "Any such restriction is declared before the verdict"); a system boundary and continuity
  (Draft line 650: "Both are declared before the attribution, not chosen after it"); a candidate population
  (Draft line 668: "fixed before the underdetermination claim"). It does not fix the time of Part VI's family of
  variations (S-5). For three kinds of input it says how they are made
  (Draft line 712: "specified independently of the candidate"); it says nothing of who states the others (S-6).
- **Retention.** Draft line 419: "For a declared family \(\mathcal V\) of organization edits";
  Draft line 437: "each job \(f\) a question \(p_f\)", with
  Draft line 437: "\(\operatorname{Account}(E_\upsilon,p_f,t_\upsilon,\Gamma_\upsilon)\)", one transport per
  variant across the jobs. Where (E) depends on a missing input, (S), (B) and (D) are found jointly
  (Draft line 413: "one way for all the candidates at once"). Spec 03 §6.2 item 3 specifies
  \(\operatorname{Pres}\) in Clingo over verified verdicts, and spec 02's tool 9 its interface, built as a
  schema (`CheckSupportInput`); the evaluation is not built (W4-04 pending). [Marr:A]
- **What a record keeps.** The text asks it of a history
  (Draft line 276: "The history records which contributor supplied which carrier, binding, criticism, or evaluation");
  this proposal models its record on that. Two rules on choosing, which this proposal applies to its record by
  analogy:
  Draft line 209: "a participant who only chooses among contracts that others wrote gives the chosen contract no provenance of its own";
  Draft line 270: "A choice or retention of a transport by a participant or process that represents it, among candidates that the chooser did not prepare, prepares nothing".
  Of a checker: Draft line 280: "its own provenance and reference are recorded".
- **What a refusal, a pass and a later account show.**
  Draft line 518: "A formally valid objection to an encoding may bear on the encoding rather than on the informal target";
  Draft line 542: "A receipt from tests covers the pairs tested";
  Draft line 540: "a record reconstructed from a claim, or a support generated from it, is not a receipt for it";
  Draft line 311: "a later record derived from the carrier is not a second, independent witness to its history".
  A model's account of what it did does not stand in for the record.
- **Where the constructor starts.**
  Draft line 35: "a question whose constraints are still open is not represented as a content". A problem is
  outside the text (S-2).

[Marr:C] for what the text states; what a constructor does with it is [Marr:A].

## 3. Two findings that shape the bridge

**The checker can compute the text's relation on worlds that are parameter edits of one target; what it adds to
the runner is settled on one case only.** On X008's worlds, compiled as one target with one question per world,
the present checker ran unchanged and \(\operatorname{Pres}\) was computed (evidence file, sections 6 to 6c).
What its verdicts add to the runner's turns on readings the text does not fix: which variants are in the family,
and whether a refutation is at a state a world has. Asked at each world's own state, the checker gave every
variant of O the runner's one-generation verdict on W0 to W5, whatever its transport (section 6d; the probe
worlds have no runner verdict); off world states the question is open. M1 and M5 report the cells under each
reading. [Marr:I]

**Who writes an input matters.** In every session that built something, the worlds, families, quantities,
readings, bases, operators or translations were written by the session holding the answer (C002, C009, C013,
C015, C017, C018, C021, C023, C024), and such inputs decide verdicts (X003's family of states, X013's base, the
try's anchor list). In the one case measured, the holder's translation and a keyless reader's of the same words
differed: the holder dropped a stated part, and the gap moved by about 1200 (C028). Whether the holder's
knowledge steered the other inputs is not shown. [Marr:C]

## 4. The six parts

### 4.1 The statement language (the "symbolic dictionary")

The owner chose this reading of the dictionary: a representation language for conjectures that a proposer writes
in (ledger, end of section 8). The proposal starts from L1, the sixth session's language, and adds a line kind
only where a finding argues for it.

- **Three levels: problem, world, account** (A007). A problem is words, families of worlds and an open list of
  rivals; a world is a runnable mechanism; an account defines its quantities, states claims over a family, and
  lists what it leaves unchecked.
- **Accounts define their own quantities** (X008 part B). A menu of quantities writes the answer in.
- **An `update:` line and a `transport:` line**, new: the account's one-generation update as a relation over the
  world's named parameters, and the transport it is checked under (an anchor list or the glossary), together the
  only route to the checker. X008's compile turned a menu word into a relation and supplied the glossary itself.
- **A replicator line and a span line** (A008; X009). A claim reading a gene's success off the run's own state
  never fails (0 of 600 checks); one that names its stretch can fail.
- **Readings of the problem's words, each its own statement** (A010), since a reading changes what a clash
  detector reports (X011, X013).
- **Named options inside one account** (A012), and **strict refusals that fill nothing** (A005, A007).

The checker's own input, the typed IR, is the target of compiles: a language for checking, with "no constructive
operations" (audit 15, `02_what_the_code_builds.md`, section 5).

*Against it.* The primitives that carry the gene-level content were written by the answer holder (C018).
Refusals that name the language's lines steer a writer toward its form (C019). Whether anyone else can write it
without filling forms is untested (C006).

*What would show it wrong.* A rival that cannot be stated as claims over worlds (a kin-level or group-level
account that is not a choice of stretch is the nearest candidate; A008).

### 4.2 The model as semantic parser

The owner: "That requires human input. And exploration of multiple different semantic interpretations. This is
exactly the role I envisioned an LLM to have. A semantic parser." The model reads words into statements, quotes
the words each line comes from, writes each reading as a rival, and fills no gap. Asked to explain, it also
states parts for the pool. It is not asked to rank, list ten or fill a large form, which the owner reports as
triggers of divergence, confabulation or form filling. [Marr:A]

The parser should not hold the answer the run is about, on the strength of C028, which is one case; the keyless
readers on file were the same model as the session, and the brief of the build sessions says two readers of one
sheet are "closer to one opinion than to two".

*Against it.* A reader cost about 119,000 tokens. No reading of a problem's words has been written by a reader
without the answer (C023).

*What would show it wrong.* Two keyless parsers of one text whose statements differ by more than the parser and
the answer holder differ.

### 4.3 Who does what, and why

| Who | Does |
|---|---|
| Machine | Runs worlds; checks claims cell by cell; compiles `update:` and `transport:` lines to the checker in a named mode; applies stated operators; computes the two relations of section 4.4; searches for separating worlds (section 4.4a); keeps the record; derives statuses from events; may propose any input |
| Model | Writes accounts and readings freely; parses words into statements; supplies parts; may propose any input |
| Person | Proposes or accepts any input; admits a proposed world as evidence, where no observation on file does |

Inputs define a test: worlds and scopes; the rivals compared (the family of variants); what counts as passing
(retention criterion; tolerance on observed targets, C010); what is held fixed (background, boundary and
setting, a clash computation's base, the family of operators, the restatement judgment). Accounts and readings
are not inputs; a grain or span an account names (A008) is part of it.

*Why.* The owner asked what "inputs" covers ("The evidence and test cases? Or something else?") and, offered
this rule, said "Work those two changes into the proposal now" (2026-12-17). A recorded writer for every input
extends the text's record of "which contributor supplied which carrier" (Draft line 276, above) to inputs. A
world is admitted as evidence by a person or by an observation on file, never by the machine; which person, and
what observation suffices, is open (section 9, item 2).

Where one party accepts another's proposal, the record keeps the proposer as writer and the acceptance as a
separate event (Draft lines 209 and 270, by analogy, above). Each event carries a writer and a boundary tag. The
tool schemas require the tag (`ir/mcp_schemas.py` line 125, `ir/transport.py` line 129); the compact loader
defaults it to inside (`ir/formula_parser.py` line 2852), a contract's provenance to "declared" (line 2748), and
an automatic exclusion's rationale to "pre-failure formal scope" (`ir/builders.py` line 1070), and it ignores a
stated automatic rationale (`ir/formula_parser.py` lines 1701, 2735 to 2748). A compile states the first two and
gives its exclusions explicitly. [Marr:I]

*Against it.* A recorded writer labels an input from the holder of the answer and does not prevent one; every
input on file was so written (section 3). Admission is one more way a person's knowledge enters.

*What would show it wrong.* A verdict whose record, read alone, cannot say which inputs it read, who wrote each,
when each was fixed, or whether its worlds were admitted.

### 4.4 Variation and retention

The owner: "We already know there are mechanical constraints that apply to any variation given the hard to vary
property. Blind just means random variation." and "But we have no way of implementing it mechanically."

**The text's relation.** \(\operatorname{Pres}(F)\) takes one transport per variant across the jobs of \(F\)
(section 2), so the jobs share a target. For worlds that differ only in parameters this holds: one target holds
every parameter as a component at the base world's value; each world is one joint edit; each job is a question
with contract {identity, that world's edit}. This was built for X008's worlds and run on the present checker in
both modes (evidence file, sections 6 to 6c). Worlds that differ in components are not jobs of one target (S-1).
Two points where the proposal and the text or a specification part are listed for the owner, with both sides
(section 9, items 5 and 6): whether a member of \(\mathcal V\) may differ from another in its transport alone,
and how a variant with an undecided cell enters \(\operatorname{Pres}\). [Marr:C]

**The runner relation** covers what the checker cannot take: claims over many generations, and worlds outside
one target. A variant survives a stated set of worlds when its claims hold by the runner in each. It is the
constructor's own relation, reported beside \(\operatorname{Pres}\), never merged with it; how a claim that does
not apply enters is the owner's (section 9, item 11). [Marr:A]

**Variation.** Asked whether varying meant worlds, accounts or both, the owner said: "Both. But only if the
verifiers output can be used as evidence or refuting competing explanations." The condition stands over both;
which of two things it asks the proposal does not know, and both readings are its own. (A) A verdict may steer
variation only where it can stand as evidence: world admitted, origin neither the candidate's own update nor a
runner read-off (section 4.6; Draft line 540, above), a refutation at a world's state and not through the
encoding (Draft line 518, above), only for the pairs tested (Draft line 542, above). (B) Only verdicts that tell
rivals apart, and so could refute one, may steer it. The search of section 4.4a reads only whether two rivals'
verdicts differ, on unadmitted worlds, and returns worlds proposed for admission: it fits (B), and under (A)
reads nothing that is evidence yet. Operators on accounts are recorded as *blind* (reading no verdict) or
*directed*, and none directed is built until a reading is fixed.

**How much of hard to vary is mechanical.** Given a fixed family of operators and a fixed set of jobs, three of
note 33's conditions are computable from the two relations: no idle part (a variant that drops the part survives
the same jobs); no prediction-preserving variant (no other variant survives them); resistance to accommodation,
read as item 4 of the note's "Considerations for a mechanical procedure" reads it, at the family's level (for a
contrary world, no variant reachable by the family's stated small edits survives it and the rest). Not
mechanical: the family itself, which every formal reconstruction must fix and the criterion does not supply
(note 33, KQ2 takeaway); the level at which a part is idle rather than robustly irrelevant (item 41 of the
note's main list); any part not in the pool. The note's other conditions, such as independent support of parts,
are not computed here. [Marr:A]

*Against it.* On the gene-level case the target, the variants and the worlds were written by the answer holder,
and one variant was added after the first had shown nothing. On the bench, "near" was set mostly by one term of
the fit (about 99% of every total), and the test that replaced the first redraw criterion was devised after the
results it sorts (C032). Crossing multiplies programs, and no rule bounds it (A012).

*What would show it wrong.* A target written by someone who does not hold the theory, on which
\(\operatorname{Pres}\) and a person's judgment of which variants still account for the worlds disagree.

### 4.4a A search for a world that separates two accounts

The owner: "If the bottom half gives the same verdict on both versions of the theory, shouldn't the constructor
be tasked with searching for more distinctive variations until the bottom half can give a different verdict?"
The owner later said both, under a condition (section 4.4); this section is the search over worlds. The bottom
half is the checker (the runner is the constructor's, section 4.4): it takes a compiled instance and returns a
cell (sections 4.1, 4.6). Where two named accounts tie on every stated world, the constructor searches the
worlds its language states for one that separates them. [Marr:A]

The search reads, per world, only whether the two verdicts are the same, and aims at disagreement, as a crucial
experiment is designed. The text forbids choosing a missing input from the desired answer (Draft line 219,
above); a found world is a new job, chosen without reading which account holds (M6b says where that cannot be
told apart). It records the search, the two accounts, the set searched and its admission. That adding it makes a
new claim at a new index is this proposal's rule, by analogy with the text's for a scope and a population (Draft
lines 213 and 262, above).

A separating world is cheap where accounts differ in content (X001's grid); what matters is admission. The owner
meant "the background stated for the target", granted "You've already stated the language can distinguish", and
asked which a tie is: "either the contents that are missing, or the search that wasn't exhaustive enough"; an
inexpressible distinction makes the language "flawed". This proposal keeps the owner's three reasons and one of
its own apart: (1) the search was not exhaustive; (2) contents are missing: separating needs a line of a kind
the language has that the background stated for the target lacks (Draft line 127, above), for a runner world its
lines, for a checker target its declared components; (3) the language cannot express the distinction; (4), the
proposal's, they are one account. A tie is reported with the readings, base, transport and background it holds
under. A swept finite set settles (1) for that set, and a separating world that adds such a line shows (2); none
found shows nothing beyond the set, and (3) and (4) look alike even over all the language states; as the text
says of kinds (Draft line 59: "At a finer level with more admitted changes they may separate."): a richer
language that separates them shows (3), and nothing finite shows (4).

On the first case the record shows (2) on the runner and no more. Of X011's 285 worlds Ob fails in 130, "none
with fair passing, every failure resting on `pass`", and Gb in none; in 14 they disagree where the problem's
words find no clash (miss 1). The line kind (X001's `t`, L1's `pass`) was written each time by a session holding
the gene-level theory (C002; X011: "the world language has `pass` because I wrote it"); the constructor produces
no such kind, and the search only sets values of kinds the language has. On the checker the target already holds
the passing share as a component (evidence file, section 6b), so a tie there is (1), not (2).

*Against it.* On the first case the separating parameter, the passing share, is a world line the answer holder
wrote (C018; C024 point 3).

*What would show it wrong.* An admitted found world on which the two accounts' verdicts differ only through the
encoding (Draft line 518, above): the search would separate encodings, not accounts.

### 4.5 The record and the traversal space

The owner asked for "a traversal space" over past problem spaces. The record is an append-only log of events
(statements with their words, readings, inputs with writer and acceptor and, for a world, its admission,
operators, compiled specs, checks with checker, version and mode, refusals with what they turned on), from which
statuses are derived. Traversal is replay: re-run a recorded problem space from its recorded inputs, or with one
input changed, and report which cells changed. Event identity is a digest over the constructor's own events, not
the kernel's handles, which changed with the second harness wave without any verdict changing (ledger, second
wave, item 6). [Marr:A]

The harness has pieces: spec 02 §3.2 specifies a handle registry and a replay log and requires replay to be
"`100%` deterministic"; `compute_ir_handle` and the `ReplayLogEntry` schema (with mode, runtime versions and
seed, and no writer or boundary field) are built, the registry and replay are not. `HistoryRecord` holds events
with an acyclic precedence; `ScopeAndNormalLedger` is append-only and refuses an entry that narrows a contract's
pairs under the same contract id, whether or not a failure preceded (`ir/primitives.py` lines 380 to 396, 399 to
462). Timed-out cells are not deterministic, so replay cannot meet spec 02's requirement for them. M2 decides
what the record extends.

*For it.* The sessions' log carried sixteen sessions. *Against it.* Auditors re-ran programs, not a replay; the
log had no writer or boundary tags, was edited in place twice, and hand-written statuses went stale (C026,
D012).

*What would show it wrong.* A replay that cannot say which verdicts a change touched, or cannot reproduce a
verdict from the same inputs.

### 4.6 What each cell carries

A cell is one claim of one variant in one world (runner) or one variant on one job (checker). Each carries: who
checked it, with the checker's commit, mode, and solver and runtime versions, and the judgment it ran under
where one was needed; *unchecked* for what lies beyond the family and the span (Draft line 542, above); *not
applicable* where the claim does not apply; *unsettled* or *timeout* as the checker returned it, never turned
into a verdict; and its *origin*: who wrote the target, and from which candidate's update or which part of the
runner. A cell whose target was written from the candidate's own update, or a runner claim read off how the
runner computes the world (X008 result 2; X009's Gm), is no receipt for that candidate (Draft line 540, above).

For a refutation the cell keeps the pair it was decided at and the checker's witness: both sides
(`F1Counterexample.y_witness` and `z_witness`) for a forward failure, otherwise the model side alone. Whether a
refutation bears on the claim or on the encoding (Draft line 518, above) turns in part on whether it can be
witnessed at a state some world has; the readings of that question differ, and M1 reports each. [Marr:A]

*What would show it wrong.* A refutation at a world's own state, from a target written by someone else, that a
person who does not hold the theory judges to be no criticism of the claim.

## 5. Why recombination does not make a part

Across sessions 11 to 15 no source stated a part absent from everything it had been shown; every new item was a
join, a selection by a fit, or a mirror (both audits). The mirror's relation in X021 (the mother's kind) and
drive in mothers only, first picked out by a fit, mark the edge of that claim. The reach of variation is the
closure of the pool under the stated operators (A012). The text makes the point in its own terms
(Draft line 841: "A population whose variation could add a component carrying a thing through occlusion could be repaired by selection").
It gives a new part two marks: a represented target available to a critic
(Draft line 264: "in particular to a critic"), and newness against the reasoner's own repertoire up to recoding,
(New) at Draft lines 559 to 561
(Draft line 559: "Write \(c'\equiv_\ell c\) when some structure-preserving recoding at grain \(\ell\) carries one content onto the other").
The owner's Decision 6 reads newness as "relative to what the LLM already knows" (ledger, end of section 8).
Nothing a constructor records about what its sources were shown can establish (New): a part the proposer already
knew, or a relabelling of a part it was shown, passes a check against what it was shown and fails (New). Spec 03
§5.3 specifies \(\equiv_\ell\) and the repertoire; neither is built. [Marr:C]

## 6. What the semantics does not state, and a constructor needs

These are candidates for the owner. None edits the text.

- **S-1. Worlds that differ in components.** They are not jobs of one \(\operatorname{Pres}\) as the text stands
  (section 4.4): amend Draft line 437 to let a job carry its own target with a transport per (variant, job), or
  keep the runner relation for them.
- **S-2. A starting object.** A problem, or a question whose constraints are open, is not represented (Draft
  line 35, above). Keep problems in the constructor's language (the sessions' assumption, D002 item 3), or
  amend. This is audit 15's question 5 (ledger line 1808).
- **S-3. The provenance of what the constructor makes and keeps.** A variant made by a stated operator:
  prepared, and by whom (Draft line 264, above)? A variant retained by the machine: an evaluation, if the
  machine represents the candidates and did not prepare them (Draft line 270, above, with
  Draft line 297: "An occurrence \(o\) **represents** content \(c\)"), selected if it represents neither
  (Draft line 266: "A learner that retains among candidate transports by a condition, representing neither the candidates nor the condition, is a selection process"),
  or open. Spec 02 §2.7.3 and the built `evaluate_provenance` (`ir/primitives.py` line 466) already answer part
  of this for the first text: a generate-and-filter loop whose history does not represent \(t\), \(H\), \(\rho\)
  is `Selected`; for one whose history does, the classification passes on to the later classes (Constructed,
  Induced, Declared, Accidental, then unsettled). There is no outcome "evaluation", which line 270 gives a
  representing chooser. Audit 15, question 4; Q008.
- **S-5. When the family of variations is fixed.** The text fixes the time of the inputs listed in section 2,
  and not of Draft line 419's family. S-5 asks the same of it as Draft line 262 asks of a population: fixed
  before the assessment, and a variant added after a result a new claim at a new index. It bears on Q002
  (whether rivals may be compared by their changes after refusals; meanwhile the layer shows the history and
  ranks nothing).
- **S-6. Who writes the inputs, and who admits a world.** Section 4.3's rule, as the owner narrowed it. Beyond
  Draft line 712's three kinds the text names no writer, and admission as evidence is not its term.

For the checker, not the text: a declared target-side background (a gap against
Draft line 332: "together with the target's subnetwork background"); upper bounds and conditions over several
ports, which sorts do not give; a query kind for claims (A009); a loader that keeps a stated automatic exclusion
rationale.

## 7. What is not known

- **How a part nobody stated comes to be stated**, and how (New) could be checked for it (section 5).
- **Whether the checker's relation says more than the runner's** on any case other than F1's worlds W0 to W5 at
  their own states (section 3).
- **Whether a reading of a problem's words can be written without the answer** (C023).
- **What makes a world admissible** on the first case, and whether a tie of kind (3) can be told from kind (4)
  (section 4.4a).
- **What guards a directed variant fitted to the worlds it was varied on** (section 4.4).
- **What a world is where the targets are observed.** From literature nothing can be redrawn (A011, C032), and
  exact fit fails on observed targets without a stated tolerance (C010).
- **Whether credit as construction is available** to anything this constructor makes. It turns on Draft line
  264's critic and on S-3, and needs the Part X evaluators, which this plan does not build (audit 15, question
  7); the owner has deferred it (section 9, item 1).

A testing rule the owner accepts: evidence that something *produces* conjectures cannot come from a problem
whose answer the proposing model already holds (brief of the build sessions). The gene-level theory is such a
problem; on the first case, natural selection (section 9, item 3), the milestones test machinery. [Marr:C]

## 8. What cuts against this theory as a whole

- Every input on file was written by the session holding the answer; the narrowed rule names such writers and
  does not undo that, and no world has yet been admitted.
- No source has stated a part outside what it had been shown (section 5), and nothing here remedies that.

## 9. Decisions that are the owner's

1. **What the constructor is for** (audit 15, question 1). *Answered on 2026-12-17:* "A construction is for
   candidates. Construction can come later." It is built as a source of candidates; credited construction, which
   needs the Part X evaluators (question 7) and an answer to S-3, is deferred.
2. **Who admits a world, and the boundary** (S-6; audit 15, question 3). The narrowed rule (section 4.3) was
   written in at the owner's instruction of 2026-12-17 ("Work those two changes into the proposal now"); whether
   it answers this item is the owner's to confirm. Open: who judges admissibility, on what observation; whether
   Q001's assumption (model-written targets are never evidence for a theory) holds for a world a person admits;
   the boundary tag's default; whether the restatement judgment needs someone other than the claimant (ledger,
   second wave, decision 3).
3. **The first case** (`02_milestones.md`). *Answered on 2026-12-17:* "Natural selection is the first case,
   although I will add more detail soon." The detail is to come.
4. **S-1, S-2, S-3, S-5:** amend, keep above the text, or neither; and whether problems are represented (audit
   15, question 5).
5. **Transport-only variants.** The text's family is of "organization edits" (Draft line 419, above); a
   candidate includes its transport
   (Draft line 330: "An explanatory candidate for question \(p\) is an organization \(E\), a transport"), so a
   change of transport alone makes another candidate, which the text does not call a member of \(\mathcal V\).
   Spec 02's tool 9 takes members as candidate handles, which would admit it. Either the family may hold such
   variants, or each transport is assessed as its own candidate and \(\operatorname{Pres}\) ranges over
   organizations only. On F1 the choice changes no verdict at a world's own state (evidence file, section 6d).
6. **\(\operatorname{Pres}\): its rule and its place.** Spec 03 §6.2 item 3 is closed-world: a variant with no
   verified verdict on a job fails it. M5 follows it, reporting apart the variants an unsettled and a timed-out
   cell put out. (a) Unsettled cells: keep spec 03's rule, or extend to \(\operatorname{Pres}\) the joint rule
   the text states for (S), (B) and (D) (Draft line 413, above), which would be this proposal's extension. (b)
   Timed-out cells: the text has none; spec 03 §6.2 counts one as a failure although §7.3 says a timeout "MUST
   NEVER be coerced" into a verdict, a repair inside spec 03. (c) Whether \(\operatorname{Pres}\) is built as
   the kernel's pending item (W4-04) or on the constructor's side.
7. **The checker:** which mode the constructor's checker cells use (second wave, decision 1), and the requests
   at the end of section 6.
8. **What "blind" means** (audit 15, question 2). *Answered in part:* asked a different question that bears on
   it, whether variation meant worlds, accounts or both, the owner said on 2026-12-17: "Both. But only if the
   verifiers output can be used as evidence or refuting competing explanations." Open: reading (A) or (B)
   (section 4.4); whether the search's reading of cells on unadmitted worlds falls under the condition; and
   "blind just means random variation" read as "operators that read no verdict", now one kind of two.
9. **Questions this plan answers by default, for the owner to confirm or overrule:** a small loop on the L1
   language rather than the twelve-tool protocol (audit 15, question 6); the specification before proposer
   experiments (question 9); refusals that say more (question 8), which bears on M2; a proposer shown its
   earlier write-up and the world's answers to records it asked for, once (Q005, in D012's extended form; D005
   is weakened), which bears on M10.
10. **Q008** (does a join made by the layer count as produced?), and two the narrowed rule answers if confirmed
    (section 4.3): **Q003** (a grain an account names is part of it) and a machine adding variants by a
    footprint rule (evidence file, section 6a).
11. **A runner claim that does not apply.** (i) A world where one of a variant's claims does not apply is not
    comparable for that variant; (ii) such a claim, and one whose verdict is neither holds nor fails, drops out
    when another claim applies. On X008's part A, (i) keeps the organism-level account in four worlds and the
    gene-level account in none, because the gene-level account makes one claim more; (ii) keeps the gene-level
    account in all eight. Reading (i) rewards an account for making fewer claims; reading (ii) lets an account
    survive a world on the claims that apply there.
12. **What a world is where targets are observed**, and the tolerance (C010).
