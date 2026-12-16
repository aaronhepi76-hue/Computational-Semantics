---
title: "Constructor bridge 01: how to get from what the semantics states to a constructor of conjectures that can be built"
created: 2026-12-16
status: draft
method: "LLM-assisted. Written from the canonical text (cited by line), the audit of the construction side, the decisions ledger, the checker's code, research note 33 and the record of the build sessions of 2026-12-16 (sixteen sessions and two audits, read in their workspace, which is kept outside the repository; what this file rests on is set out in 03_evidence_from_build_sessions.md). One figure was re-run for this file: the gene-level runs of the sixth build session reproduce on the present checker. Nothing here is approved, and the repository owner has not reviewed it."
sources:
  - semantics/claude_fable_semantics.md
  - semantics/audit/15_construction_side/00_summary.md
  - semantics/spec/04_decision_brief.md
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
text's grain index ℓ.

## 1. The short answer

The semantics is a theory of acceptance. It says what a candidate must satisfy to be an account (lines 330 to
362), what a history must show for a result to count as constructed, new or owned (lines 260 to 270, 553 to
580), and what a question is (lines 187 to 219). It gives no procedure for producing anything, and says so
(lines 45, 91; audit 15, section 1). A constructor cannot be read off it. What can be read off it is where
the line between machine and judgment falls, because the text already draws that line: it derives some things
and takes others as declared inputs (lines 51, 712). [Marr:C]

The bridge proposed here has six parts: (1) a **statement language** above the checker, the owner's "symbolic
dictionary", which compiles to the checker's organizations where it can; (2) a **parser**, the language
model's job, which reads words into statements and keeps each reading as a rival; (3) a **declared family of
variations**, applied by operators that never look at how a variant fares; (4) **retention** by runs and by
the checker, with the text's own hard-to-vary relation (line 437) computed over the variants; (5) an
**append-only record**, which is the history the text's provenance clauses read and the owner's "traversal
space"; (6) a **person**, who declares what the text says must be declared. Nobody yet
knows how to build a step that brings into the pool a part that no source stated (sections 5, 7).

## 2. What the semantics requires of a constructor, and what it already gives it

| The text | Line | What it gives a constructor |
|---|---|---|
| A candidate is \((E,p,t,\Gamma)\); Account is five conditions on supplied relations under the changes of the contract | 330 to 362 | The retention test. It is built: `check_account` (`src/fable_harness/kernel/f2_a_nc_nv.py` line 6029). |
| Declared inputs are recorded and never chosen from the verdict wanted | 51, 712 to 714 | The list of things a constructor may not fill for itself. |
| A family \(\mathcal V\) of organization edits is declared; \(\operatorname{Pres}(F)\) is the set of variants that are accounts for every job in \(F\); more jobs constrain variation | 419, 437 | The hard-to-vary relation, relative to a declared family. Specified (spec 03 §6.2 item 3), not built (manifest row W4-04 is pending). |
| A selected transport is underdetermined only where its population admits a differing survivor; a population that reads aspects or composes reaches only pairs whose aspects or factors the history held | 783 to 789 | A limit on any variation that recombines stated parts (section 5). |
| The population is fixed before the result; a population stated, enlarged or restricted after it is a new claim at a new index, and a restriction by a design has the design's provenance | 262 | The rule for changing the family of variations. |
| A narrowing after failure is a new claim at a new index (goalpost moving fails the record) | 213, 821 | The record's discipline. |
| Constructed: a represented target carried to a process other than the one that exploits it; a choice among candidates one did not prepare prepares nothing; filling a format's slots is not by itself a binding construction | 264, 270, 555 | What the record must show if a credit of construction is ever to be assessed. |
| A checking failure is a criticism only when the method is faithful to the requirement | 518 | A refusal is recorded with its cause, not read as a verdict on the claim by default. |
| A receipt from tests covers the pairs tested; leaves from one generated specification share origin | 540, 542 | What the unchecked ledger must hold, and why worlds and accounts written by one hand are not independent. |
| Output descriptions do not determine accounts; recursion may run through a notation written out and read back | 831, 683 | The record is that notation, and cannot be the model's own text about what it did. |
| Questions whose terms are open are not represented; no notion of a problem | 35, 549 | The constructor's starting object is outside the text (section 6). |

[Marr:C] for the left two columns; the right column is a reading of them for a procedure, [Marr:A].

## 3. Two facts that shape the bridge

**A theory is not a mechanism, and the checker checks mechanisms.** The gene-level theory says which changes
in a quantity follow across many worlds; a single world, or a model of one, is a mechanism. When the sixth
build session wrote the theory and its organism-level rival in a small statement language and ran them over
eight worlds, the claims could be checked world by world, and one-generation instances went down to the
checker, which certified the gene-level update in W1 to W5 and refuted the organism-level update in the three
drive worlds (X008; re-run for this file on the present checker, same verdicts, about 5 seconds). But the
eighth session found that a claim about a quantity at a grain coarser than the target's parts is not
something the checker settles: of 30 such checks, none turned on whether the claim holds (X010). The
checker compares parts with parts over all real values; refusals came from points no world reaches. [Marr:A]

**Wherever a declared input was left to the building side, the answer entered there.** In every session that
built something, the worlds, families, quantities, readings, bases, operators or translations were written by
the session, which already held the theory being tested (C002, C009, C013, C015, C018, C021, C023, C024).
Two translations by the answer holder dropped parts the proposer had stated, and the
conclusion reversed both times, by about 1200 and 1085 in log units (C028, C030). Most of those places are
declared inputs or stated judgments of the text: the family of variations (line 419), the population (line
262), the map class (line 248), the scope (line 213), the restatement judgment (line 362). The rest (who
writes a world, who translates) are supplied inputs, which the text forbids choosing from the verdict wanted
(line 714). [Marr:C]

The first fact says the constructor needs a level the checker does not have; the second, where it must stop
and ask.

## 4. The six parts

### 4.1 The statement language (the "symbolic dictionary")

The owner chose this reading of the dictionary: a representation language for conjectures that a proposer
writes in (ledger, end of section 8). The proposal is the language the build sessions grew, called L1 there,
with every line kind kept only where a finding put it in.

- **Three levels: problem, world, account** (A007). A *problem* is words, families of worlds and an open list
  of rivals. A *world* is a runnable mechanism. An *account* names kinds in words, defines its quantities,
  states claims over a family, and lists what it leaves unchecked. *Lost without it:* with worlds alone, every
  proposer reply in the build sessions was a mechanism, and a mechanism says nothing about any other world
  (X008, result 5); the gene-level theory cannot be written at all.
- **Accounts define their own quantities from the world's primitives** (X008 part B). *Lost:* a menu of
  quantities supplied by the language writes the answer in.
- **A replicator line and a span line** (A008). *Lost:* a gene-level claim that reads a gene's success off the
  state of the run never fails in a copying world, 0 of 600 checks (X009); it is how the runner counts, not a
  claim. Once the account names its stretch and uses that stretch's own effect, the claim fails where the
  stretch is broken or is not what selection sees, and a rule tying the stretch to recombination and span held
  in 39 cells where it could have failed and failed in 3 under epistasis (X009 parts B and C).
- **Readings of the problem's words, each kept as its own statement** (A010). *Lost:* the problem's first clash
  splits under one reading of "the organisms that carry them" and not under another; with a single reading,
  the choice between them is made silently by whoever writes the detector (X011, X013). This is the owner's
  "exploration of multiple different semantic interpretations".
- **Named options inside one account** (A012). *Lost:* the near rivals on the test bench were joins of stated
  parts that no proposer had joined (C031; X020: a proposer's answer on one sub-question, 1870.9 behind, crossed
  with its fifth-listed candidate on another, 16.0).
- **Strict refusals that name the missing or unknown line, and fill nothing** (A005, A007). *Lost:* a gap filled
  by the parser is the answer holder's choice again.

It is not mathematics in the sense of the text's organizations; it compiles to them at bounded worlds where
it can (section 4.6), which is the working assumption of the sessions (D002, item 4). [Marr:A]

*Against it.* The primitives that carry the gene-level content (`share`, `count`, `pass`) are the world
description's vocabulary and were written by the answer holder (C018); a world language without a `pass`
primitive, which would test this, has been named as a next step since the sixth session and not built.
Refusals that name the language's own lines steer a writer toward its form (C019). Whether anyone but the
answer holder can write it without filling forms is untested (C006); given large nested forms, models invented
content or declared the form broken (notation probe of 2026-12-09; audit 15, section 3).

*What would show it wrong.* A rival the owner cares about that cannot be stated as claims over worlds (a
kin-level or group-level account that is not a choice of stretch is the nearest candidate; A008); or a
world language written without `pass` on which the gene-level claim's content disappears.

### 4.2 The model as semantic parser

The owner: "That requires human input. And exploration of multiple different semantic interpretations. This
is exactly the role I envisioned an LLM to have. A semantic parser." The model's job here is to read words
into statements: problems into readings and detectors, a proposer's reply into an account with named options,
a passage into a world. It quotes the words each line comes from, keeps hedges as entries, writes each
distinct reading as a rival, and fills no gap. [Marr:A]

The reason for this assignment is the second fact of section 3. Translation is where the answer holder's
choices entered; readers that did not hold the hidden mechanism kept parts the holder dropped, and with their
translations the conclusion went the other way (the holder's 1101 against a keyless reader's 16.0 on the same
replies; C030; D013). The same reason forbids the parser to hold the answer the run is about.

The model is also a source of parts: asked to explain, it states parts, hedges and rivals for the pool. It is
not asked to rank, list ten, generalise or fill a large form, which the owner reports as triggers of
divergence, confabulation or form filling (brief of the build sessions); one call per way of varying cost four
to six times as much for no more variety (evidence file, section 1).

*Against it.* A reader as served cost about 119,000 tokens on average, 66,000 of them before it read its sheet.
Two readers wrote 68 and 47 programs from one reply, which the session and one auditor call the owner's
"filling correctly" at full size. Within a pair of readers, choices differed by up to about 1200 on one hypothesis (X018). No
reading of a problem's words has yet been written by a reader without the answer; both readings in X011 were
the answer holder's (C023).

*What would show it wrong.* Two keyless parsers of one text whose statements differ by more than the
difference between the parser and the answer holder; or a parser that, given a problem in words, cannot write
a reading without being handed the line kinds that carry the answer.

### 4.3 Who does what, and why

| Who | Does | Reason |
|---|---|---|
| Machine | Runs worlds; checks claims cell by cell; compiles instances to the checker; applies declared operators; computes \(\operatorname{Pres}(F)\), boundaries (line 422) and supports (line 410); keeps the record; derives statuses from events | These are what the text derives once inputs are fixed (lines 710, 718). A derived item needs no judgment. |
| Model | Parses words into statements and readings; supplies parts when asked to explain; proposes, as candidates only, a change to a declared input (a new world, a new operator, a new reading) | The owner's assignment; translation without the key carries results (D013). A proposal of a declared input becomes one only when declared (next row). |
| Person | Declares the inputs of line 712 that a run needs: the family of worlds and its scope, the family of variations, the base of a clash computation, the boundary and setting, the restatement judgment where the checker leaves it open; says where a world comes from (literature, an experiment, a generator) | The text forbids choosing these from the verdict wanted (line 714). In the sessions, every one of them left to the builder was filled by the answer holder (section 3). |

The organizing rule is short: derived means machine, declared means person, words means model. It is a rule
and not a taste because each row follows from a line of the text and a finding. [Marr:C]

A "person" may be a session that has not seen the answer, if the owner allows it (section 9, item 2). Every
record carries its author and boundary tag with no default (the sessions' assumption, D002 item 2); the
checker's loader defaults the tag to inside (audit 15, section 2), and the constructor must not.

*Against it.* The owner said "much of the creativity has to be left to the machine" and "self organisation of
the machine itself is probably required". This table leaves the machine no creative step beyond variation
within a declared family: a finding about what is known how to build, not about what is possible (section 7).
Its self-organisation here is the model proposing changes to declared inputs from the record (line 675).

*What would show it wrong.* A declared input that a machine fixes in a build without the answer entering
there, shown by a run in which a reader without the answer, using the machine-fixed input, reaches the same
verdicts as with a person-declared one.

### 4.4 Variation, and how much of hard to vary is mechanical

The owner: "We already know there are mechanical constraints that apply to any variation given the hard to
vary property. Blind just means random variation." and "But we have no way of implementing it mechanically."

The text has the constraint already. For a declared family \(\mathcal V\) of organization edits, each giving a
variant, and a set \(F\) of jobs, each a question, \(\operatorname{Pres}(F)\) is the set of variants that are
accounts for every job, and \(F\subseteq F'\) gives \(\operatorname{Pres}(F')\subseteq\operatorname{Pres}(F)\)
(line 437). Read the jobs as the worlds of a family, each with its question, and a theory's variants as the
accounts its operators make. Then every condition of note 33's mechanical list that is relative to a fixed
variant space is computable (note 33, "Considerations for a mechanical procedure", items 1 to 4 and 8): no
idle part is a critical block test (line 416); no prediction-preserving variant is
\(\operatorname{Pres}(F)\) holding nothing but the account itself; resistance to accommodation is whether
\(\operatorname{Pres}(F\cup\{w\})\) is empty for a contrary world \(w\). [Marr:C] for the relation; [Marr:A]
for the computation.

So the owner's first sentence holds: the constraint acts on retention, and variation can be blind to how a
variant fares, because the operators never read a verdict. This has been done. Crossing a translator's
named options ran 54 of 54 programs and found the near rivals (X020); a sex mirror applied as a rule to every
role-reading part, with no choice by the answer holder, reached the best program on file (9.7) and gained
nothing near it elsewhere (X021). And the owner's second sentence holds too, at one place: the family
\(\mathcal V\) itself. Note 33 finds that every formal reconstruction of hard to vary must fix a variant space
and that the criterion supplies none (note 33, KQ2 takeaway; "What the literature says cannot be captured
mechanically"). The text agrees by making the family a declared input (lines 419, 712).

*Lost without the declaration made first:* an operator set chosen after seeing fits is a menu that selects the
answer, which is what the sessions found of every judge and operator list they wrote (C015, A012).

How much is mechanical, then: everything after the family is declared. What is not: the family; the level of
description at which a part is idle rather than robustly irrelevant (note 33, item 41 and its limits);
independent support of a part, which is the owner's "relative to what the LLM already knows and can verify
externally" (ledger, Decision 6) and needs a world outside the run; and any part that is not in the pool.

*Against it.* On the gene-level case the bookkeeping form of the claim never fails, so crossing gene-level
options may tie everywhere (S15's move 2, not tried). On the bench, "near" was set mostly by one term of the
fit (about 99% of every total) and its first criterion, by redraws, put out the hidden mechanism with the
rival (C029); a test of each program's fit on its own redraws replaced it (C032), and it needs worlds one can
draw from, which the literature is not. Crossing multiplies programs, and no rule bounds it (A012).

*What would show it wrong.* A declared family over which the computed \(\operatorname{Pres}(F)\) disagrees with
a person's judgment of which variants still account for the family, on a case where the person does not hold
the answer; or crossing over the gene-level options that ties everywhere even after the claims use their own
stretch's effect.

### 4.5 The record and the traversal space

The owner: "the record shouldn't just be destroyed after one use of the tool. There needs to be a traversal
space for when a verdict fails to implement, or when a user may want to go over a past problem space to
refine it based on new data." The record is an append-only log of events: a statement with its words, a
reading, a declaration of an input with who declared it, an operator applied, a run, a check with the
checker's identity, a refusal with its cause. Statuses are derived from events, never written by hand. Each
claim carries the indices it was made at; a change of contract, family or population after a result is a new
event at a new index (lines 213, 262, 821). Traversal is replay: re-run any past problem space with one input
changed (a new world, a new record, a new reading), and report which cells changed. [Marr:A]

*Why this and not a store of results.* The text's provenance, ownership and shared-origin verdicts read
histories (lines 258 to 282, 540), and the model's own report of what it did cannot stand in for one (line
831). A store of results would make every later credit claim unsettled.

*For it.* The sessions' event log carried sixteen sessions; two auditors re-ran figures from it (seven and
three) and every one came out as filed (evidence file, section 5). *Against it.* Statuses written by hand went stale: two
decisions stood on facts that had stopped being true (C026, D012). Hence derived statuses.

*What would show it wrong.* A replay after a change that cannot say which earlier verdicts the change touched,
or a verdict that a replay cannot reproduce on the same inputs.

### 4.6 What goes down to the checker, and what is marked

Each cell (account, claim, world, span) gets one of four marks: *checked by the checker*, for instances
compiled as mechanisms (X008); *checked by the layer's runner only*, a stand-in that the record names as such
(A009, point 3); *unchecked*, for the universal beyond the family and the span, which a receipt from tests
never covers (line 542); *not applicable*, where the claim does not apply to the world (blending worlds for a
claim about copies). Bookkeeping claims, those whose quantity is read off the run's state, are flagged and
never counted as content (A008, point 2; X009). A refusal whose witness is not a state any world reaches is
recorded as a refusal of the encoding, not of the claim (line 518; X010). *Lost without the marks:* a
certificate of a bookkeeping claim, or of the runner's own count, reads as content (C005), and a refusal from a
point no world reaches reads as a criticism. [Marr:A]

A finding of this file bears on the second mark. X010's coarse claims could not go down because the
transport was built through the compact glossary path, which demands a one-to-one map of components
(`src/fable_harness/ir/builders.py` lines 2304 to 2306). The text lets an anchor be a subnetwork of several
target components (line 246), and the full transport format carries anchor lists
(`src/fable_harness/ir/transport.py` line 30). So part of what X010 found is a limit of a loader, not of the
semantics, and C022's "my encoding may be the fault" may be right in part. The other two causes X010 names
(no domain of states; non-state witnesses) remain. [Marr:I]

*What would show it wrong.* Grain claims written with anchor lists and with components that bound the ports
to reachable values, still unsettled for the claim's own reason; then claims need their own query kind
(A009), which is a change to the checker for the owner.

## 5. Why recombination cannot make a part

Across five sessions no source stated a part that was absent from everything it had been shown; every new item
was a join, a selection by a fit, or a mirror (both audits; evidence file, section 4). Crossing and mirroring
a pool cannot produce a part not in the pool (A012): the reach of such variation is the closure of its pool.
The text has a result of the same shape for selection: in a population whose members read only aspects, or
compose their values from their factors by one rule, a differing survivor can exist only where an aspect or a
decomposition is new to the history (line 787). That corollary is about transports, not the parts of
theories, so it is an analogy here, not a consequence. [Marr:C]

The text also says what bringing a new part in is. It enlarges the population, and a population enlarged after
a result is a new claim at a new index whose restriction has the provenance of whatever designed it (line 262).
So the open problem has a place in the record: it is an event that declares a new part or a new operator,
with its author. What produces a good such event is not known.

## 6. What the semantics does not state, and a constructor needs

These are candidates for the owner. None edits the text; each names the line it would touch.

- **S-1. A theory as claims over a family of worlds.** The text's account is relative to one question; a theory
  in the gene-level sense is an assignment of candidates to the questions of many worlds. Reading the worlds as
  the jobs of line 437 may be enough, with no amendment; if not, Part VI (line 437) would gain a sentence saying
  a job set may be a family of targets with one query.
- **S-2. A starting object.** A constructor starts from a problem, or from a question whose terms are open;
  the text represents neither (lines 35, 549), and construction "from an available problem" (line 555) cannot
  be checked. Options: keep problems in the constructor's language, outside the text (the sessions' assumption,
  D002 item 3); or amend lines 35 and 549.
- **S-3. "Prepare".** Whether a variant made by the constructor's operators and retained by a run was
  prepared, and by whom, turns on a word the text does not define (line 264 against line 270; audit 15,
  question 4). The build sessions filed the same question for joins (Q008: does a theory joined by a translator
  or the layer from stated parts count as produced?).
- **S-4. Bookkeeping as restatement at the level of a theory.** A claim whose quantity is the run's own count
  looks like the restatement the text leaves to a stated judgment (line 362); the checker refused such a claim
  under non-circular dependence in six worlds and certified it in four (X010). A mechanical sufficient condition
  (the claim's quantity is read off the state it predicts) could be offered as a checkable rule touching line
  354, as Decision 5 did for an answer that moves only when overwritten.

For the checker, not the text: a domain of reachable states; anchor lists through the compact format; the
checker's own provenance in every refusal (line 280); every refuted conjunct, not only the first (audit 15,
section 3).

## 7. What is not known

- **How a part nobody stated comes to be stated.** Section 5 says where it sits; nothing on file does it.
- **Whether a reading of a problem's words can be written without the answer.** Every reading on file was the
  answer holder's (C023).
- **What the world is in the owner's case.** On the bench a generator answered requests; for the gene-level
  theory a request goes to literature or to an experiment, and nothing can be redrawn from literature (A011;
  C032). The fourteenth session wrote this down as a reframing and did not try it.
- **Whether credit as construction is available** to anything this constructor makes (S-3), and whether the
  owner wants it (audit 15, question 1).
- **Whether the parser can carry the language** without the form-filling the owner warns of (C006).

A testing rule the owner accepts: evidence that something *produces* conjectures cannot come from a problem
whose answer the proposing model already holds. The gene-level theory is such a problem: it can test the
language and the machinery, not that anything finds theories (brief of the build sessions). [Marr:C]

## 8. What cuts against this theory as a whole

- Its central rule, that a person declares, was in every session played by the session holding the answer
  (section 3). A rule never kept in practice has not been tested.
- Its comparisons on the owner's case date from sessions six to eight, by the answer holder; since the
  eleventh, all were on the test bench (S16's map of the record).
- Sixteen sessions produced no part absent from what its source was shown. Section 5 explains this and does
  not remedy it.
- A restated answer could be certified in the checker's default mode (audit 15, section 3); a constructor that
  retains by the checker inherits that.

## 9. Decisions that are the owner's

1. **What the constructor is for:** credited construction, a useful source of candidates, or both as separate
   claims (audit 15, question 1). The sessions assumed both (D002).
2. **Who declares, and the boundary:** may a session without the answer declare inputs in the owner's place,
   and is the model inside the boundary (audit 15, question 3)?
3. **The first case** (`02_milestones.md`, "The first case").
4. **S-1 to S-4:** amend, keep above the text, or neither.
5. **Changes to the checker:** a state domain, anchor lists in the compact format, a query kind for claims
   (A009); these touch built code and the specs.
6. **Q008:** does a join made by the layer count as produced?
7. **What a world is in the owner's case:** literature, an experiment, or a generator written by someone who
   then does not propose or judge.
8. **"Prepare"** (S-3), and whether a critic inside the preparing episode credits the generator's output
   (audit 15, question 4).
