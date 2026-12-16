---
title: "Constructor bridge 02: milestones for building the constructor, in order, each with a test"
created: 2026-12-16
status: draft
method: "LLM-assisted. Derived from 01_bridge_theory.md and from what the build sessions of 2026-12-16 built and ran (03_evidence_from_build_sessions.md). Revised after four rounds of audits. In the second an agent built M1 and M5 as first written and the one-target construction was tried on the present checker; in the third the try was re-run with probe worlds and its anchor list and M5's rule were swapped; in the fourth an agent built M1 and M5 again from this file and a reader set every milestone against specs 02 and 03, audit 15 and the harness's coverage manifest. Quotations of the canonical text were checked with scripts/check_quotations.py. Nothing here is approved, and the repository owner has not reviewed it."
sources:
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/claude_fable_semantics.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - semantics/audit/15_construction_side/02_what_the_code_builds.md
  - tests/fable_harness/normative_coverage.json
  - src/fable_harness/
layer: semantics (proposal for a constructor above the checker; see ADR-0005)
---

# Constructor bridge 02: milestones

Each milestone says what is built, what it takes in and puts out, a test, what it leaves out, what on file shows
an agent can do it and what does not, and, under **Exists, extends, new**, what of it the harness already has
(specified in specs 02 and 03, built in `src/fable_harness/`, or listed in the coverage manifest), what it
extends, and what is new. A step whose method is not known is in theory section 7.

M1 to M10 are this file's milestones. The manifest's `milestone` field names the harness's own milestones (for
example W4-04, "pending Milestone M3 clingo_support.py"); this file writes those as *harness M3* and so on.

Rules for every milestone:

- The expected result, any retention criterion, and the lists of subsets retention is computed over are filed
  before the first run, and a second agent re-runs the test (X011 against X013; C032).
- Every input records its writer and, separately, who accepted it, `null` where nobody did (theory, section
  4.3).
- Every checker cell names the checker's mode and the commit of the last change to `src/fable_harness` (`git log
  -1 -- src/fable_harness`), and the test checks that the tree under that path is clean; a test that finds
  another commit or a changed tree fails and says so.
- A cell that needs a restatement judgment records who stated it; in a trial with no person it is stated by a
  script, and the cell is marked so.
- Nothing writes into the build sessions' workspace. X008's own `run.py` appends to its `record.jsonl`; fixtures
  call its library functions instead.
- M1 is fixture code, kept under `tests/fable_constructor/fixtures/`, not production code. Each milestone that
  adds production code (M3 to M10) begins with its own specification in this folder and an audit of it; M2 is
  the first. Where the code goes is the owner's to say; this file proposes `src/fable_constructor/` and
  `tests/fable_constructor/`.
- Where the build of a milestone needed a reading the text did not give, this file takes the fourth round's
  builder's reading and says so; where a reading changes which variants survive and there is a reason on each
  side, it is listed for the owner. The rest of a procedure's detail is the milestone's specification's, and the
  milestone names what that specification must settle.

## What has to be brought in first

The fixtures live in the build sessions' workspace and in the audit rounds' folders, outside the repository's
tracked layers. Bringing them into `tests/fable_constructor/fixtures/` is a step for the owner to approve; this
revision does not take it. Each file is copied unchanged and its sha256 is asserted by the test that uses it
(first 16 hex digits below, computed on 2026-12-16).

| For | From | File: sha256 prefix |
|---|---|---|
| M1, M2, M5 | `.superpowers/construction/env/work/experiments/X008_gene_level_in_L1/` | `lang1.py` cde389c2e4dba916; `lang1b.py` 87d14803a66eeb9c; `statements.l1` 5e8237bdb0029d0d; `statements_b.l1` cde952cffcfbe85b |
| M1 (b) | `.superpowers/bridge/round_2/try/` | `params.py` 923d5bbe21cbc6f5; `one_target.py` fde9b4b16d3a6e6c; `anchored.py` 0ca3242cbc3d2c7e; `anchored_full.py` 98aca1c6f2b0eea0 |
| M1 (b), probes | `.superpowers/bridge/round_3/rerun/try/` | `probe_anchored.py` 40b9d7225fa8e23e; `probe_anch_pos.py` e1e70371e3b8f225 |
| M1 (b), variants | `.superpowers/bridge/round_3/swap/run/` | `swap1.py` 8e599cb77e5cfc13; `swap2.py` eca5ea2744b50687 |
| M1, M5, as references | `.superpowers/bridge/round_4/build/m1/` | `m1a.py` 664f67166c796c1a; `m1b.py` a06ff3774aaa9e55; `same_relation.py` 8b307ed7b27675ab; `test_m1.py` 6afa401a965799ea; `anchor_maps.json` a7c47dc9c37b2a11; `expected_m1.md` 8d715a6f2c2299f8; `lang1_changes.diff` 2f044f239e3a84ff |
| M5, as references | `.superpowers/bridge/round_4/build/m5/` | `retention.py` c742ccef83cbf925; `test_m5.py` 6192ddb6fa6d2318; `expected_m5.md` c1d318d56b5343dd |
| M6 | `.superpowers/construction/env/work/experiments/X003_two_interests_kept/` | `run.py` 6d319acf42bd03e7; `run_v2_low_pD.py` 91ddcb7248a37658 |
| M4 | `.superpowers/construction/env/work/experiments/X009_grain_of_the_claim/` | `run.py` 09b18bc3d9e99912; `run_b.py` 196057dee232b411 |
| M7 | `.superpowers/construction/env/work/experiments/X010_checker_share/` | `run.py` 7ea74da58bde811a; `run_v4.py` f0d30ab92c935b77 |
| M9 | `.superpowers/construction/env/work/experiments/X005_blind_proposers/` | `gen.py` 7b67262854b11b39; `mech.py` 923d109495565f51 |

The round 4 files are references: the specification of M1 and M5 decides whether they are adopted or rewritten.
X005's `hidden/` folder (`key.md`, `truth.json`) is the bench's answer key; it is not brought in, and nothing a
proposer or reader sees may be derived from it.

## The first case

The owner has not chosen a first case. This is the file's proposal.

**Fixture for M1 to M7: X008's five two-allele copying worlds W1 to W5, with base W0**, compiled as one target
with one question per world. M4 adds X009's two-locus worlds on the runner side.

- For it: it is the only case on file with a family of worlds, two rival accounts and code, and the one place
  where \(\operatorname{Pres}\) has been computed with the present checker (theory, section 4.4). It tests
  machinery: that compiles load and run, that \(\operatorname{Pres}\) and the marks are computed, that a
  refutation at a state no world has is reported as one.
- Against it: on F1 the checker separates only the worlds the runner separates, and only for a variant added
  after the first had shown nothing; every refutation is at a state no world has, under section 4.6's reading;
  every certificate is G's on a target written from G, or O's where its relation after transport is the
  target's. So F1 carries no content about G or O, and no milestone using it tests for any. Its target and
  worlds were written by an answer holder (C002, C013; Q001). Every available reader holds the answer, so it
  cannot test the parser's independence (M8). And the owner, told of it, questioned it.

**Beside it, for M3 only: Derivation 10** (Draft lines 835 to 847). Its target was written by the text; the
kernel's encoding of it was written by agents who knew the text's verdict. It has two candidates (\(S_0\)
selected, \(S_1\) constructed) and a label-swapped rival
(Draft line 845: "set \(t_1\) beside the rival that is \(S_1\) with its two things' labels exchanged"). Its
witnesses are in `tests/fable_harness/test_w1_deriv10.py`; manifest rows W1-05a, W1-05b, W1-07a, W1-07b and
W1-08 are pending, and the present witnesses do not encode the composed occlusion runs
(`semantics/spec/05_revision/batch_3/02_code_runs.md` line 193). It is not written in L1 and has no worlds, so
it can serve M3's record and replay of kernel checks from its built IR, not M1 or M2.

**First case for content (M9, M10): a sealed invented problem**, written by a session that then takes no part,
so that no proposer or reader holds the answer.

## M1. The fixture, in two compiles

- **Exists, extends, new.** Exists: `load_compact_spec`, `check_account` in three modes, anchor lists (`lam`,
  `ir/formula_parser.py` lines 2824 to 2831), port sorts. Extends: X008's `compile_down`. New: the one-target
  compile, and the three marks of theory section 4.6, as fixture code.
- **Built:** (a) a copy of X008's library (`lang1.py`, `lang1b.py`, 630 lines) with `compile_down` given a mode
  argument (it hard-codes `strengthened_v1` twice) and returning, per verdict, the conjunct statuses and the
  envelope's details. (b) A one-target compile of W1 to W5 as in the try: parameters as components at W0's
  values, one joint edit per world, one question per world with contract {identity, that world's edit}. Each
  job's scope exclusions are stated with a writer and a rationale that is true when written (the loader's
  automatic exclusion writes "pre-failure formal scope", false once a world is added after a result). Lower
  bounds and strict positivity of one port come from sorts (`nonneg_real`, `pos_real`); upper bounds of [0, 1]
  and a positivity bound (mean survival above zero) are written into each update relation on both sides, since
  the kernel takes no target-side background (theory, section 4.4). Variants of O stated in a file before the
  run (below). Probe worlds Wc (W0 with homozygote cost `sAA` 1/100) and Wt (W0 with start 1/2 and passing share
  51/100) as two further edits of the same target.
- **The variants.** \(\mathcal V\) is G with its glossary transport and eight variants of O, each the try's O
  (X008's O without the `t` port; O with the port gives the same verdicts under the filed list), differing only
  in the anchor list of O's update component; every other O component is anchored to its counterpart. Filed
  (\(O_{\text{anch}}\)): [Gen, Kt]. S1a: [Gen]. S1c: the glossary transport (\(O_{\text{gloss}}\)). S1d: [Gen,
  Kt, Init]. S1e: [Gen, Kt, KsAA]. S1f: [Gen, Init, KsAA, KsAa, Ksaa]. Far: [Gen, Kt, KsAA, KsAa, Ksaa]. B9:
  [Gen, Kt, KsAa], stated before its run by the fourth round's builder. The filed list was chosen after S1c
  showed nothing.
- **Subset lists, filed here.** For the checker, all 31 non-empty subsets of {W1, …, W5}; for the runner, all
  255 non-empty subsets of F1 (W0 to W6 and B1). M5 uses these lists; a subset named later is a new index.
- **Takes in:** the files of the table above (digests asserted); the checker at a named commit, in both modes;
  in `strengthened_v2`, declared assignment and a restatement judgment stated by the script and marked so.
- **Puts out:** a table per compile: each cell's status, conjunct statuses, the pair at which a refutation was
  decided, its witness, and the three marks.
- **Marks, as the fourth round's builder read them.** *Same relation* (a diagnostic): the target side is the
  relations of the components in the candidate's anchor list (or its glossary counterpart), each at the pair's
  edit; the relations are compared at every pair of the contract; target ports with no counterpart are projected
  out existentially; equivalence is decided by z3. *World state*: a witness is compared with the pair's own
  world (W0 at the identity pair); a parameter the candidate has no port for takes the value the target's update
  needs at that witness. *Origin*: who wrote the target, and from which candidate's update.
- **Done when.** (b) checks machinery only: it reproduces a choice made after the fact. (a) X008's compile,
  `strengthened_v1`: G certified in W1 to W5; O certified in W1 and W5, refuted in W2 to W4 at the identity pair
  with witness \(p_0=2\); seven cells marked *same relation* (G in W1 to W5, O in W1 and W5). Runner counts: O
  fails 54 of 80, 80 of 80, 80 of 80, 20 of 120 one-generation checks in W2, W3, W4, W6; in part B, Ob 54 of 67
  in W2, and Cb 40 of 80 in W5 and 21 of 120 in W6. Refusals as in X008's output files: T1 four reasons, two
  carrying lines 107 and 108 of `statements.l1`; W7 one; M one; Xb three, at lines 33 to 35 of
  `statements_b.l1`; a refusal for a missing line carries none. In `strengthened_v2` every cell is refuted with
  `NonCircular` false, read from the details (`nc_failed_clause` NC-1, rule `read_port_assigned`), not from the
  envelope's counterexample; this follows from `compile_down` declaring no assignment and says nothing about G
  or O. (b) Both modes, with and without the positivity bound: G certified in W1 to W5, every cell with origin
  "target written from G's update"; \(O_{\text{anch}}\) certified in W1 and W5 and refuted in W2, W3 and W4 at
  each world's own edit (in W2, `NonVacuous` and `NonCircular` false as well), each refutation with witness
  \(p_0=3/4\), survivals 0, 1/2, 0; the other seven variants refuted in W1 to W5 at the identity pair; every
  certified cell marked *same relation* and no refuted cell; every refutation's witness no world's state; Wc
  certifies \(O_{\text{anch}}\) and Wt refutes it at its own edit, and adding the probes moves no verdict in W1
  to W5. Timeouts are recorded as such, and the test re-runs a timed-out cell once.
- **Left out:** any change to X008's parser; worlds outside one target (W6, B1); the unchecked ledger and the
  other columns of X008's README.
- **Shown doable by:** the fourth round's builder built M1 from this file's previous text and passed 98 of 98
  assertions (about 540 lines and a 36-line diff to `lang1.py`; (b) about 300 lines with the marks; 432 checker
  calls, no timeout), after settling the readings above. Not shown: a second agent's re-run.

## M2. Specify the language and the record, and audit the specification

- **Exists, extends, new.** Exists: spec 02's typed IR and its record pieces: `ReplayLogEntry`
  (`ir/mcp_schemas.py` lines 38 to 58), `HistoryRecord` (`ir/primitives.py` lines 84 to 110), the scope ledger
  (lines 354 to 396), `SelectionThetaRecord` (line 243); spec 02 §3.2's registry and replay, specified, not
  built; X008's parser, the L1 grammar in code. New: the constructor's language and its record.
- **Built:** a specification of (a) the language: problem, world and account blocks; quantities defined by
  expression; the `update:` line as the only route to the checker; refusals that fill nothing; (b) the record:
  events with writer, acceptor and boundary tag required; check events with checker commit, mode and judgment;
  compiled specs stored as inputs; statuses derived; identity by digests over the constructor's events; (c)
  replay and vary. Then an audit by two agents working apart.
- **The specification must settle:** whether the record extends `ReplayLogEntry` (and so inherits spec 02 §3.2's
  requirement that replay reproduce "identical `VerdictEnvelope` results (`100%` deterministic)", which
  timed-out cells do not meet), `HistoryRecord`, or neither; what replay compares for a timed-out cell (this
  file proposes its status class); what *vary* does when a world is added to one target, since the target and
  every transport change with it: re-run every job on the new target, or keep old cells with the digests of the
  target and transports they were computed on, with \(\operatorname{Pres}\) refusing to mix digests; how the set
  of jobs and a change to it are recorded, since the scope ledger keys on one contract's pairs and sees no
  dropped job; the three marks, with M1's readings stated or replaced; a variant's identity (an account, its
  stated variants and each one's transport); the loader defaults a compile must state (boundary tag
  `ir/formula_parser.py` line 2852, contract provenance line 2748, automatic exclusion rationale
  `ir/builders.py` lines 1149 to 1154); refusals that say more (audit 15, question 8).
- **Takes in:** M1; theory sections 4.1, 4.5, 4.6.
- **Done when:** a script parses P1, W0 to W6 and B1 of `statements.l1` and P2, Gb, Ob and Cb of
  `statements_b.l1`; refuses T1, W7, M and Xb as M1 records, G and O of `statements.l1` as menu forms, and five
  ill-formed blocks written beforehand; parses `update:` lines for G and O that compile to M1(b)'s relations;
  the audit's findings each have a recorded answer.
- **Left out:** grain lines, readings, options (later milestones add them, each with its specification).
- **Shown doable by:** specs 02 and 03 and audit 15 were written and checked by agents. Not shown: a compile
  from `update:` lines (the try wrote the relations by hand).

## M3. The record, with replay and vary

- **Exists, extends, new.** Exists: `compute_ir_handle` (`ir/schema_adapters.py` lines 49 to 53), the
  `ReplayLogEntry` schema. Extends, if M2 so chooses: spec 02 §3.2's registry and replay. New: replay and vary
  over the constructor's events.
- **Built:** M2's record; *replay* (re-run a recorded problem space from its recorded inputs, compiled specs
  included) and *vary* (re-run with one stated input changed, reporting the cells that changed).
- **Done when:** (a) replay of M1's runs from the log gives M1's tables, at the same commit, with a timed-out
  cell compared by status class; (b) adding W3′ (W3 with passing 6/10 for 9/10) and running *vary* does what M2
  settled: either the old jobs re-run on the new target give their old verdicts, or the old cells are kept with
  their digests and a \(\operatorname{Pres}\) over cells of two digests is refused; in both, no earlier event's
  digest changes; (c) an event without writer or boundary tag is refused; (d) an edit of an earlier event is
  refused; (e) dropping a world from a stated set of jobs after a result is recorded as a new index under the
  record's own rule for sets of jobs (S-5), and the old index's verdicts stay readable; (f) Derivation 10's
  present witnesses, recorded and replayed from their built IR, give their verdicts.
- **Left out:** provenance classification; search over the record.
- **Shown doable by:** nothing on file replays from a log; the sessions' log had no tags and was edited in place
  twice. New work.

## M4. Grain and span lines, two-locus worlds, and origin on runner claims

- **Exists, extends, new.** Exists: X009's arithmetic as plain code. New: the lines, a two-locus runner in the
  language, the origin mark on runner claims.
- **Built:** `replicator:` and `span:` lines (A008); two-locus worlds with recombination in the runner; the
  origin mark on a runner claim: its quantity is read off the run's own state, or its grain is the unit the
  runner transmits in that world (the haplotype at recombination 0).
- **Takes in:** X009's worlds and Gm, Gl, Gh as account blocks.
- **Done when:** X009's part A table is reproduced from the language (Gm 0 of 600; in world L, Gl and Gh 60 of
  60 at r = 0.01, Gl 24 and Gh 26 of 60 at r = 0.5); Gm marked by its quantity; Gh marked in the r = 0 worlds;
  Gl in E0 and N and Gh in E0, which fail 0 of 60 there, not marked.
- **Left out:** rule R (X009 part B), written by the answer holder; epistasis.
- **Shown doable by:** X009's arithmetic, re-run by an auditor. Not shown: a two-locus runner in the language,
  or a computed mark (A008's was by hand).

## M5. Retention: the text's Pres and the runner relation

- **Exists, extends, new.** Exists, specified, not built: \(\operatorname{Pres}(F)\) and
  \(\operatorname{Boundary}_{E,p}\) in Clingo over verified `acc(v, p)` facts with the inclusion check (spec 03
  §6.2, item 3), its witness W4-04 (pending, harness M3), and its tool interface (spec 02, tool 9
  `check_support`, with `organization_edits_V_handles` and `additional_job_question_handles`,
  `ir/mcp_schemas.py` lines 139 to 146). New: the runner relation and the side-by-side report. Whether
  \(\operatorname{Pres}\) is built as the kernel's item and called, or on the constructor's side, is the owner's
  (theory, section 9, item 5); either build passes W4-04's expected values (`pres_F = ['v0','v1']`,
  `pres_F_prime = ['v0']`, inclusion holds).
- **Built:** a function that takes a stated family of variants, a stated set of jobs and the marked cells, and
  returns: for checker cells, \(\operatorname{Pres}(F)\) (Draft line 437: "each job \(f\) a question \(p_f\)")
  for every \(F\) in M1's checker list; for runner cells, the runner relation for every subset in M1's runner
  list; within each relation, for each pair of variants, the worlds that separate them.
- **Rules, as the fourth round's builder read them, except where marked for the owner:**
  - *Two relations, never merged*, reported side by side; each variant under its own name, with "no cells" in a
    relation it is absent from; no pairing across relations.
  - *A cell* is one check (variant, job) or one claim (variant, claim, world, span).
  - *Membership in* \(\operatorname{Pres}(F)\): in where every cell of \(F\) is certified; out where one is
    refuted; otherwise undecided (an `unsettled` or `timeout` cell, which the checker never turns into a
    verdict, spec 03 §7.3). `conditional_certified`, which the checker does not issue today (audit 15,
    `02_what_the_code_builds.md`, F5), is read as undecided. An undecided variant separates nothing.
  - *Not applicable*: **for the owner** (theory, section 9, item 11). Reading (i), the builder's: a world where
    one of a variant's claims does not apply is not comparable for that variant. Reading (ii): a claim that does
    not apply, or whose verdict is neither holds nor fails (X008's `knowledge-of`, "read"), drops out when
    another claim applies. On F1, (i) keeps G nowhere and (ii) keeps G in all eight worlds. M5 runs and reports
    both until the owner decides.
  - *Marks* stay on cells and are reported in their own columns; a mark subtracts nothing from a verdict.
  - *Criterion*: per cell; no criterion on failure counts or on the whole family. Another is a stated input for
    the owner.
  - *Separating world*: a world where two variants of one relation differ, certified against refuted or holds
    against fails.
- **Takes in:** M1(b)'s checker cells for \(\mathcal V\) (G and the eight O variants), both modes, as separate
  runs; M1's part A and part B runner cells; M4's worlds and marks.
- **Done when**, with expectations filed first:
  - checker, both modes: \(\operatorname{Pres}(F)=\{G, O_{\text{anch}}\}\) for \(F\subseteq\{W1,W5\}\) and
    \(\{G\}\) for each of the 28 filed subsets holding one of W2 to W4; no other O variant in any
    \(\operatorname{Pres}\); G's cells carry the origin "target written from G's update";
  - runner, under reading (i): Ob out at W2, W3, W4, W6; Cb out at W2 to W6; Gb kept in W0 to W6; W5 the only
    world separating Ob from Cb; B1 not comparable; under reading (ii), the outcomes filed before the run;
  - on M4's worlds, the filed outcomes;
  - hand-made tables with known answers pass, among them one with an `unsettled` and one with a `timeout` cell;
  - the layout case: M1(b) in `strengthened_v2` with no assignment declared, set beside the runner cells (the
    ledger's second wave: `strengthened_v2` "refuses every input that declares no assignment"); the report has
    two columns and no merged row. This tests the report's form, not a disagreement on content; none is on file
    (theory, section 7).
- **Left out:** supports and critical blocks (Draft lines 410 and 416; spec 03 §6.1 to §6.2; W4-02, W4-03
  pending).
- **Shown doable by:** the fourth round's builder passed 35 of 35 assertions on the filed variant (about 250
  lines), under the readings above; the layout case as built there used M1(a)'s per-world cells, which are not
  jobs of one \(\operatorname{Pres}\). Not shown: the v2 case without assignment, or W4-04.

## M6. Operators that vary without reading how a variant fares

- **Exists, extends, new.** Exists, specified, not built: W6-AttA's bounded twelve-candidate enumerator,
  W6-AttC's label-relabelling enumerator and the metamorphic relabelling gate W6-Meta (all pending);
  `SelectionThetaRecord`, which records a selection episode's variation operator and retention condition. New:
  operators on account blocks. The specification says whether a run of operators and retention is recorded as a
  `SelectionThetaRecord` (S-3).
- **Built:** operators on account blocks (cross named options, drop a part, mirror a role, propose a changed
  stretch or span), applied only to a family stated as an event before any run; a test that the operator module
  cannot read a verdict. A changed stretch or span is recorded as proposed until stated (Q003's assumption).
- **Takes in:** the gene-level account and its rivals as named options (the fifteenth session's move 2); M1(b)'s
  worlds; M4's worlds; one new world with drive and linkage, its coming-apart detected by X003's definition A
  over a family of states that is a stated input (X003 found none over its 16 states and 8 of 24 once 8
  low-frequency states were added; C013).
- **Done when:** every stated variant runs or is refused by name; M5's tables are produced; the report states
  how many variants tie in every world, and, for each world filed as contrary, whether any variant within the
  family's stated small edits survives it and the rest (note 33, "Considerations for a mechanical procedure",
  item 4, at the family's level); the module passes the no-verdict test.
- **Left out:** any operator not stated; any bound on crossing; any new part.
- **Shown doable by:** running such operators (X020, X021, X009 part B). Not shown: an operator finding a near
  program no source had written.

## M7. How much of a claim the present checker can settle

- **Exists, extends, new.** Exists: `lam`, port sorts, `check_account`; X010's 30 checks as plain code. Extends:
  X010's checks, with anchor lists and sorts. New: the footprint rule as an operator.
- **Built:** X010's 30 grain-claim checks written again with anchor lists, lower bounds and positivity of one
  port from sorts, and upper bounds and conditions over several ports in each relation; the variants' anchor
  lists stated in a file first, both by a person and by the footprint rule (theory, section 4.3), applied before
  any run.
- **Puts out:** per check, the verdict, the pair it was decided at, what it turned on, and the marks.
- **Done when:** all 30 are run and each is classed as settled at a world's own edit, decided at the identity
  pair by the relations' form, turning on the edit or the contract rather than the claim (as Gm's six refusals
  in X010 did), or timed out (re-run once and recorded), with the expected count filed first, and each
  refutation's witness reported as a world's state or not. The footprint rule's variants are reported beside the
  person's as variants of their own. Either outcome completes the milestone; the count decides whether A009's
  query kind goes to the owner.
- **Left out:** any change to the kernel.
- **Shown doable by:** the try's bounds in relations put witnesses' values in [0, 1] on one-locus worlds. Not
  shown: two-locus worlds compiled this way.

## M8. The parser: words into statements

- **Exists, extends, new.** Spec 02's driver protocol (twelve tools) exists as schemas only (audit 15, finding
  F7) and is not used here (theory, section 9, item 9). New: the sheet and the quoting script.
- **Built:** a sheet that hands a reader words and the language's specification and asks for statements, each
  line quoting its words, every reading kept as its own block; a script that lists the sentences no line quotes.
- **Takes in:** P1's problem text; the words of X008's accounts G and O; one passage on a topic the owner
  chooses.
- **Done when:** two readers' replies are on file with expectations written before; M5 is run on each reader's
  accounts; the report says which readings each wrote, under which base they change a detector's report (X013),
  and how the readers differ from each other and from X008's accounts.
- **Left out:** proposing; ranking; any claim of independence from the answer. On P1 every reader holds it.
- **Shown doable by:** keyless readers wrote runnable programs from replies (X018, X019). Not shown: a reader
  writing this language. Cost on file: about 119,000 tokens a reader.

## M9. World lines for the sealed problem

- **Exists, extends, new.** Exists: the bench generator as plain code (X005 `gen.py`, `mech.py`). New: world
  lines.
- **Built:** world lines the bench's kind of mechanism needs and L1 lacks (one locus, no sexes, random mating in
  X008's runner): sexes, parent-of-origin transmission, unequal numbers from the two parents, a factor carried
  by the egg, a yearly series.
- **Done when:** summaries of records drawn from a world written in these lines (brood ratios per cross, the
  yearly series) match summaries of the generator within a tolerance filed first, over at least 12 draws each.
- **Shown doable by:** the generator exists as plain code. Nothing on file writes such a world in a statement
  language.

## M10. A measured run on a sealed problem

A measurement, done when run and recorded, whatever it finds.

- **Exists, extends, new.** New throughout; it uses M5, M6, M8 and M9.
- **Built:** a new hidden mechanism in M9's lines, written by a session that then takes no part; records drawn
  from it; proposers asked only to explain; M8's parser on their replies; M6's operators; M5's retention.
- **Takes in:** the stated inputs, filed before the replies: retention criterion, treatment of the yearly-series
  term (about 99% of every bench total), tolerance.
- **Done when:** the survivors and, for each, which of its parts appears in anything any source was shown, are
  on file; a second agent re-runs the retention.
- **Shown doable by:** each piece exists as bench code, not in the language. The sealing is an arrangement of
  sessions, not a method to be found.

## After M10

Whether a part absent from every pool ever enters it, and by what, is the open problem of theory section 5. M10
is the first place it could be seen; if it is not, the record says where every survivor's parts came from.
