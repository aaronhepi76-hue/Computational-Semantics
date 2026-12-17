---
title: "Constructor bridge 02: milestones for building the constructor, in order, each with a test"
created: 2026-12-16
status: draft
method: "LLM-assisted. Derived from 01_bridge_theory.md and from what the build sessions of 2026-12-16 built and ran (03_evidence_from_build_sessions.md). Revised after six rounds of audits (the sixth revision made corrections only, and the seventh, after a seventh round read the passages the sixth changed, made corrections only; the eighth, after the owner's answers of 2026-12-17, works in the owner's choice of first case and the two changes the owner asked for, adding M6b; the ninth made corrections after a reading of the eighth; the tenth works in the owner's answers on ties and on variation of accounts, in M6 and M6b, and leaves M1's text unchanged; the eleventh made corrections after a reading of the tenth, M1's text again unchanged): agents built M1 and M5 in the second and fourth rounds, and a second agent re-ran the fourth round's build in the fifth; readers set the milestones against specs 02 and 03, audit 15, the coverage manifest and the code. The fifth revision moved cell lists and variant lists to the evidence file. Quotations of the canonical text were checked with scripts/check_quotations.py. Nothing here is approved beyond the owner's answers it quotes; the owner answered from a report on the proposal."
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

Each milestone says what the harness has of it (**Exists, extends, new**), what is built, a test, what it leaves
out, and what shows an agent can do it. A step whose method is not known is in theory section 7. Cells, variants
and counts on file are in the evidence file, cited by section.

M1 to M10, with M6b, are this file's milestones. The manifest's `milestone` field names the harness's own (for
example W4-04, "pending Milestone M3 clingo_support.py"); this file writes those as *harness M3*.

Rules for every milestone:

- The expected result, any retention criterion, and the lists of subsets retention is computed over are filed
  before the first run, and a second agent re-runs the test (X011 against X013; C032). An expectation changed
  after a run is recorded as changed, with the run that prompted it.
- Anyone may propose an input, worlds included (theory, section 4.3). Every input records its writer and,
  separately, its acceptor (`null` if none), and is fixed by an event before the run that reads it and any check
  the text says it precedes (theory, section 2). From M3 on, a world records its admission (a person or an
  observation on file; `null` until then), and verdicts on unadmitted worlds say so; every world on file is
  unadmitted.
- Every checker cell names the mode, the commit of the last change to `src/fable_harness` with a clean tree for
  that path, and the solver and runtime versions; a test that finds others fails and says so. A cell that needs
  a restatement judgment records who stated it; a script-stated judgment is marked so.
- Where a reading the text does not fix changes a cell, the milestone reports the cells under each stated
  reading and asserts no answer. Where the proposal and the text or a specification disagree, it follows them or
  the difference is in theory section 9.
- Nothing writes into the build sessions' workspace.
- M1 is fixture code under `tests/fable_constructor/fixtures/`. Each milestone that adds production code (M3 to
  M10) begins with its own specification in this folder and an audit of it; M2 is the first. Where code goes is
  the owner's to say; this file proposes `src/fable_constructor/` and `tests/fable_constructor/`.

## What has to be brought in first

The fixtures live in the build sessions' workspace and in the audit rounds' folders, outside the repository's
tracked layers. Bringing them into `tests/fable_constructor/fixtures/` is a step for the owner to approve; this
revision does not take it. Each file is copied unchanged and its sha256 asserted by the test that uses it (first
16 hex digits; all thirty-two checked in the seventh round).

| For | From | File: sha256 prefix |
|---|---|---|
| M1, M2, M5, M6b | `.superpowers/construction/env/work/experiments/X008_gene_level_in_L1/` | `lang1.py` cde389c2e4dba916; `lang1b.py` 87d14803a66eeb9c; `statements.l1` 5e8237bdb0029d0d; `statements_b.l1` cde952cffcfbe85b |
| M1 (b) | `.superpowers/bridge/round_2/try/` | `params.py` 923d5bbe21cbc6f5; `one_target.py` fde9b4b16d3a6e6c; `anchored.py` 0ca3242cbc3d2c7e; `anchored_full.py` 98aca1c6f2b0eea0 |
| M1 (b), probes | `.superpowers/bridge/round_3/rerun/try/` | `probe_anchored.py` 40b9d7225fa8e23e; `probe_anch_pos.py` e1e70371e3b8f225 |
| M1 (b), variants | `.superpowers/bridge/round_3/swap/run/` | `swap1.py` 8e599cb77e5cfc13; `swap2.py` eca5ea2744b50687 |
| M1, M5, as references | `.superpowers/bridge/round_4/build/m1/` | `m1a.py` 664f67166c796c1a; `m1b.py` a06ff3774aaa9e55; `same_relation.py` 8b307ed7b27675ab; `test_m1.py` 6afa401a965799ea; `anchor_maps.json` a7c47dc9c37b2a11; `expected_m1.md` 8d715a6f2c2299f8; `lang1_changes.diff` 2f044f239e3a84ff |
| M5, as references | `.superpowers/bridge/round_4/build/m5/` | `retention.py` c742ccef83cbf925; `test_m5.py` 6192ddb6fa6d2318; `expected_m5.md` c1d318d56b5343dd |
| M1 (b), references for (r2) and (r3) | `.superpowers/bridge/round_6/rerun/m1/` | `m1b_atstate.py` 8e2a52eb3261b385 (the rebased form); `m1b_pinned.py` 31bd88df0b4ad489 (the form that gives false refutations) |
| M6 | `.superpowers/construction/env/work/experiments/X003_two_interests_kept/` | `run.py` 6d319acf42bd03e7; `run_v2_low_pD.py` 91ddcb7248a37658 |
| M4, M6b | `.superpowers/construction/env/work/experiments/X009_grain_of_the_claim/` | `run.py` 09b18bc3d9e99912; `run_b.py` 196057dee232b411 |
| M7 | `.superpowers/construction/env/work/experiments/X010_checker_share/` | `run.py` 7ea74da58bde811a; `run_v4.py` f0d30ab92c935b77 |
| M9 | `.superpowers/construction/env/work/experiments/X005_blind_proposers/` | `gen.py` 7b67262854b11b39; `mech.py` 923d109495565f51 |

The round 4 files are references; the specifications decide whether they are adopted or rewritten. X005's
`hidden/` folder is the bench's answer key; it is not brought in, and nothing a proposer or reader sees may be
derived from it.

## The first case

The owner: "Natural selection is the first case, although I will add more detail soon." The detail is to come;
what follows is this file's way into the case, which the detail may change.

**Fixture for M1 to M7 and M6b: X008's two-allele copying worlds W1 to W5, with base W0**, compiled as one
target with one question per world; M4 adds X009's two-locus worlds on the runner side.

- For it: it is the only case on file in L1 with a family of worlds, two rival accounts and code, and the one
  place where \(\operatorname{Pres}\) has been computed with the present checker. It tests machinery only.
- Against it: its target, worlds and variants were written by an answer holder (C002, C013; Q001), and one
  variant was added after the first had shown nothing. G's claim holds in every copying world because that is
  how such a world is run (X008 result 2; C005). Under the testing rule the owner accepted (theory, section 7),
  no milestone using it tests for content about G or O. Every available reader holds the answer, so it cannot
  test the parser's independence (M8).

**Beside it, for M3 only: Derivation 10** (Draft lines 835 to 847). Its target was written by the text; the
kernel's encoding by agents who knew the verdict. Its witnesses are in `tests/fable_harness/test_w1_deriv10.py`;
rows W1-05a, W1-05b, W1-07a, W1-07b and W1-08 are pending. It has no worlds and is not in L1, so it serves M3's
record and replay of kernel checks from its built IR.

**The later measurement (M9, M10): a sealed invented problem**, written by a session that then takes no part.

## M1. The fixture, in two compiles

- **Exists, extends, new.** Exists: `load_compact_spec`, `check_account` in three modes, anchor lists (`lam`),
  port sorts, a refutation's witness (`F1Counterexample`). Extends: X008's `compile_down`. New: the one-target
  compile and the cell report, as fixture code.
- **Built:** (a) a copy of X008's library with `compile_down` given a mode argument and returning, per cell, the
  conjunct statuses and the envelope's details. (b) A one-target compile of W1 to W5: parameters as components
  at W0's values, one joint edit per world, one question per world with contract {identity, that world's edit};
  each job's scope exclusions given explicitly (`scope_exclusions`, never `auto_exclude_other_edits`) with a
  writer and a true rationale; lower bounds from sorts, upper bounds and a positivity bound in each update
  relation on both sides; the variants of evidence section 6b stated in a file before the run; probe worlds Wc
  and Wt as further edits of the same target.
- **Subset lists, filed here.** For the checker, all 31 non-empty subsets of {W1, …, W5}; for the runner, all
  255 non-empty subsets of F1 (W0 to W6 and B1).
- **Takes in:** the files of the table above; the checker at a named commit, in both modes; in
  `strengthened_v2`, once with declared assignment and a script-stated judgment, once with no assignment.
- **Puts out:** per cell, its status, conjunct statuses, the pair at which a refutation was decided, its witness
  (both sides for a forward failure, the model side otherwise), its origin, and whether it is at a world's state
  under each of three readings: (r1) the returned witness is some world's state; (r2) some witness exists at the
  state of the world of the pair the checker reported; (r3) some witness exists at the state of the world of
  some pair of the contract. M1's specification settles how (r1) is compared, how (r2) and (r3) are asked, and
  what each means for a backward failure or an empty anchor; each is read from `F1` and its witness (evidence
  file, section 6d).
- **Done when:** (a) reproduces X008's figures as filed (evidence file, section 2 and 6b), with `NonCircular` in
  `strengthened_v2` read from the details (`nc_failed_clause`); (b) every cell is reported in both modes and
  both bound settings, against expectations filed first; the three world-state counts are reported beside the
  values the evidence file (sections 6c and 6d) found by arithmetic and on the checker, and a difference is
  reported, not fixed. Timeouts are recorded as such and re-run once.
- **Left out:** any change to X008's parser; worlds outside one target (W6, B1).
- **Shown doable by:** the fourth round's builder passed the previous text's test (98 assertions, one of them a
  report), and a second agent re-ran it with identical cells (evidence file, sections 6b and 6c). (r2) and (r3)
  have been run only by a sixth-round reader's script (evidence file, section 6d). Not run by anyone: reading
  `nc_failed_clause`, the origin field, the no-assignment v2 run.

## M2. Specify the language and the record, and audit the specification

- **Exists, extends, new.** Exists: spec 02's IR and record pieces (`ReplayLogEntry` with runtime versions and
  seed; `HistoryRecord`; `ScopeAndNormalLedger`; `SelectionThetaRecord`); spec 02 §3.2's registry and replay,
  specified, not built; X008's parser, the L1 grammar in code. New: the constructor's language and record.
- **Built:** a specification of (a) the language: problem, world and account blocks; quantities defined by
  expression; the `update:` and `transport:` lines; refusals that fill nothing; (b) the record: events with
  writer, acceptor and boundary tag required, and for a world its admission and, if a search found it, the
  search, the two accounts it aimed at and the set searched; check events with commit, mode, versions and
  judgment; compiled specs stored as inputs; statuses derived; identity by digests over the constructor's
  events; (c) replay and vary. Then an audit by two agents working apart.
- **The specification must settle:** whether the record extends `ReplayLogEntry` (and inherits spec 02 §3.2's
  determinism, which timed-out cells do not meet), `HistoryRecord`, or neither; what replay compares for a
  timed-out cell; what *vary* does when a world is added to one target (re-run every job on the new target, or
  keep old cells with the digests of the target and transports they were computed on and refuse to mix digests);
  whether a set of jobs is an entry of `ScopeAndNormalLedger`, which keys on one contract and refuses any
  narrowing under one contract id; that background, boundary and family are recorded before the checks that read
  them; a variant's identity; the loader defaults a compile states (boundary tag, contract provenance) and that
  exclusions are given explicitly, since the loader ignores a stated automatic rationale; refusals that say more
  (audit 15, question 8).
- **Done when:** a script parses P1, W0 to W6 and B1 of `statements.l1` and P2, Gb, Ob and Cb of
  `statements_b.l1`; refuses T1, W7, M and Xb as M1 records them, G and O of `statements.l1` as menu forms, and
  five ill-formed blocks written beforehand; parses `update:` and `transport:` lines for G and the variants of
  M1(b) that compile to M1(b)'s relations and transports; the audit's findings each have a recorded answer.
- **Left out:** grain lines, readings, options.
- **Shown doable by:** specs 02 and 03 and audit 15 were written and checked by agents. Not shown: a compile
  from these lines (the try wrote relations and transports by hand).

## M3. The record, with replay and vary

- **Exists, extends, new.** Exists: `compute_ir_handle`, the `ReplayLogEntry` schema, and `ScopeAndNormalLedger`
  (append-only, refuses duplicates, refuses a narrowing under the same contract id; `ir/primitives.py` lines 399
  to 462). Extends, if M2 so settles: spec 02 §3.2's registry and replay, and the ledger's rule to sets of jobs.
  New: replay and vary over the constructor's events.
- **Built:** M2's record; *replay* and *vary* (re-run with one stated input changed, reporting the cells that
  changed).
- **Done when:** (a) replay of M1's runs gives M1's tables at the same commit and versions, a timed-out cell
  compared as M2 settled; (b) adding W3′ (W3 with passing 6/10 for 9/10) and running *vary* does what M2
  settled, with no earlier event's digest changed; (c) an event without writer or boundary tag is refused; (d)
  an edit of an earlier event is refused; (e) Derivation 10's present `check_account` witnesses (W1-03c,
  W1-04a/b, W1-06a to d), recorded and replayed from their built IR, give their verdicts.
- **Left out:** provenance classification; search over the record.
- **Shown doable by:** the ledger's guard is built and tested; nothing on file replays from a log.

## M4. Grain and span lines, two-locus worlds, and origin on runner claims

- **Exists, extends, new.** Exists: X009's arithmetic as plain code. New: the lines, a two-locus runner in the
  language, the origin field on runner claims.
- **Built:** `replicator:` and `span:` lines (A008); two-locus worlds with recombination in the runner; the
  origin of a runner claim: whether its quantity is read off the run's own state, or its grain is the unit the
  runner transmits in that world.
- **Done when:** X009's part A table is reproduced from the language (Gm 0 of 600; in world L, Gl and Gh 60 of
  60 at r = 0.01, Gl 24 and Gh 26 of 60 at r = 0.5); Gm's origin is the run's state; Gh's, in the r = 0 worlds,
  the transmitted unit; Gl in E0 and N and Gh in E0 carry neither.
- **Left out:** rule R (X009 part B), written by the answer holder; epistasis.
- **Shown doable by:** X009's arithmetic, re-run by two auditors. Not shown: a two-locus runner in the language.

## M5. Retention: the text's Pres and the runner relation

- **Exists, extends, new.** Exists, specified, not built: \(\operatorname{Pres}(F)\) and
  \(\operatorname{Boundary}_{E,p}\) in Clingo over verified `acc(v, p)` facts (spec 03 §6.2 item 3), its witness
  W4-04 (pending, harness M3), and its interface (spec 02, tool 9), built as a schema (`CheckSupportInput`);
  M5's specification says whether it uses it. New: the runner relation and the report. Where
  \(\operatorname{Pres}\) is built is the owner's (theory, section 9, item 6).
- **Built:** a function that returns, for checker cells, \(\operatorname{Pres}(F)\)
  (Draft line 437: "each job \(f\) a question \(p_f\)") by spec 03's rule for every \(F\) in M1's checker list,
  with, beside it, the variants an unsettled cell put out and, separately, those a timed-out cell put out; for
  runner cells, the runner relation for every subset in M1's runner list; within each relation, the worlds
  separating each pair of variants. The two relations are reported side by side, never merged, each variant
  under its own name; M5's specification states which runner subset a checker job is compared with, since every
  checker job holds the identity pair at W0; the probe worlds have no runner cells.
- **Families.** \(\operatorname{Pres}\) is computed for the family of G and every transport variant of O, and
  for each family of G and one variant of O, so either answer to theory section 9, item 5 can be read off.
- **Runner claims.** Every claim of an account enters. A claim that does not apply, or whose verdict is neither
  holds nor fails, is handled under each reading of theory section 9, item 11, and both are reported.
- **Done when**, with expectations filed first: the checker relation over all families and both modes; the
  runner relation for part A (G, O, from M1's copy of X008's library, outside the record) and part B (Gb, Ob,
  Cb) under both readings; M4's worlds; W4-04's expected values (`pres_F = ['v0','v1']`, `pres_F_prime =
  ['v0']`, inclusion holds, `boundary_p1` with 8 differing pairs); hand-made tables with known answers, among
  them one with an `unsettled` and one with a `timeout` cell; and a layout case, M1(b)'s no-assignment v2 cells
  beside the runner cells, which tests the report's form.
- **Left out:** supports and critical blocks (spec 03 §6.1 to §6.2; W4-02, W4-03 pending).
- **Shown doable by:** the fourth round's builder passed the previous text's test (35 assertions) on one
  variant, and the fifth round's re-run gave identical output and extended it to all nine variants (evidence
  file, section 6c). Not run by anyone: spec 03's rule, the unsettled table, the layout case, W4-04.

## M6. Operators that vary accounts, blind and directed

- **Exists, extends, new.** Nothing in the harness generates variants of an account. Its attack probes (W6-AttA
  to W6-AttE, spec 03 §8.6.2, pending) test the checker; W6-AttD and W6-AttC could serve as fixtures for the
  blind-operator test once built. `evaluate_provenance` classifies a selection record (theory, S-3); the
  specification says whether M6 calls it or records retention as an evaluation. New: operators on account
  blocks, blind and directed.
- **Built:** operators (cross named options, drop a part, mirror a role, change a transport, propose a changed
  stretch or span), applied only to a family stated as an event before any run, each recorded as blind or
  directed (theory, section 4.4); a test that a blind operator cannot read a verdict; a refusal to run a
  directed operator while no reading of the owner's condition is fixed by an event. A changed stretch or span
  makes another account (theory, section 4.3).
- **Takes in:** the gene-level account and its rivals as named options (the fifteenth session's move 2); M1(b)'s
  and M4's worlds; one new world with drive and linkage, its coming-apart detected by X003's definition A over a
  stated family of states (C013).
- **Done when:** every stated variant runs or is refused by name; M5's tables are produced; the report states
  how many variants tie in every world and, for each world filed as contrary, whether any variant within the
  family's stated small edits survives it and the rest (note 33, "Considerations", item 4); the module passes
  the blind-operator test and refuses a directed operator. Ties go to M6b.
- **Left out:** any operator not stated; any bound on crossing; any new part; any directed operator.
- **What the test does not show.** Directed variation, which reading of the condition holds, or a guard against
  fitting (C008).
- **Shown doable by:** running such operators (X020, X021, X009 part B). Not shown: an operator finding a near
  program no source had written; any directed operator.

## M6b. A search for a world that separates two accounts

- **Exists, extends, new.** Exists as plain code: X001's grid (233 of 390 points of opposite sign); X003's
  definition A, whose family of states decided what was found (C013); X011 and X013's clash cases, which turned
  on reading and base (C023, C024). New: the search, its record and its report (theory, section 4.4a). Needs
  M1(b), M4 and M5.
- **Built:** a search, by the runner and, for edits of M1(b)'s target, by the checker in both modes, over a set
  filed first: one-locus two-allele copying worlds with `survive` DD, Dd, dd each in {1/2, 7/10, 1}, `pass Dd D`
  absent or in {11/20, 9/10}, `start D` in {1/20, 1/10, 1/2}; and each tie world changed in one line, which may
  add a line of an existing kind (`pass Dd D 9/10` to W0). It is given, per world, only whether the two verdicts
  are the same, and a test checks that it reads nothing else. Found worlds are recorded with the search as
  writer, the two accounts, the set and admission `null`; each tie is reported with its readings, base,
  transport and background, its set as swept or sampled, and as (1) separated within the tie worlds' lines, so
  the tie set missed a world; (2) separated only by adding a line of a kind they lack; or none found in the set,
  leaving (1) beyond it, (3) and (4) open.
- **Takes in:** G and O (M1's copy of X008's library), tied by leaving out the F1 worlds that separate them (W2,
  W3, W4, W6; on the checker W2 to W4). Runner: with the `follows` claims alone they tie on W0, W1, W5; with
  every claim, under reading (ii) of theory section 9, item 11, also on B1, whose changes are left out; under
  (i) there is no tie. Checker: \(O_{\text{anch}}\) ties with G on W1, W5 and Wc; the other seven variants are
  separated at the identity pair, through the transport (evidence file, section 6b). On the runner G and O are
  expected to be (2) (W0, W1 and W5 lack `pass`); on the checker, whose target holds the passing share, (1).
  Controls: O and Ob, expected none found, which cannot show (4); Gl and Gh, expected none found at one-locus
  lines, then separated by two-locus lines (M4), the pair the theory reads as (3).
- **Done when:** the search has run on the three pairs, each result beside an expectation filed first, either
  outcome completing it; for O and Ob the report says only that none was found; the reads-nothing-else test
  passes; a second agent re-runs it.
- **Left out:** admitting a world; adding a line kind; telling (3) from (4).
- **What the test does not show.** On the first case it tests search, record and report, not finding the
  unknown: the tie leaves out separating worlds the expectation's writer can read; the passing share is a line
  the answer holder wrote (C018; C024 point 3); Wt already separates G and O on the checker. G holds in every
  copying world by how the world is run (C005), so there reading only "same or different" cannot be told from
  aiming at O's failure; Gl and Gh, which separate both ways (X009 part A), can. They show a tie broken by
  adding lines, not the search adding them. Checker cells cover one target's parameter edits only (S-1). "None
  found" is relative to a set an answer holder writes (C013); each result holds under one reading of item 11 and
  one transport; no found world is shown admissible.
- **Shown doable by:** X001, X003 and X011, as plain code; the checker on Wt. Not shown: a search over the
  language's lines, the reads-nothing-else test.

## M7. How much of a claim the present checker can settle

- **Exists, extends, new.** Exists: `lam`, sorts, `check_account`; X010's 30 checks as plain code. Extends:
  X010's checks. New: the footprint rule as an operator.
- **Built:** X010's 30 grain-claim checks written again with anchor lists, sorts and bounds in each relation;
  the transports stated in a file first, by a person and by the footprint rule (evidence file, section 6a).
- **Done when:** all 30 are run, each reported with its verdict, the pair it was decided at, what it turned on,
  and M1's three world-state readings, with the expected counts filed first; the footprint rule's variants are
  reported beside the person's. Either outcome completes the milestone; the count decides whether A009's query
  kind goes to the owner.
- **Left out:** any change to the kernel.
- **Shown doable by:** the witnesses of the try's bounded runs are in [0, 1] on one-locus worlds (evidence file,
  sections 6a and 6b). Not shown: two-locus worlds.

## M8. The parser: words into statements

- **Exists, extends, new.** Spec 02's driver exists as schemas only (audit 15, `02_what_the_code_builds.md`, F7)
  and is not used. New: the sheet and the quoting script.
- **Built:** a sheet that hands a reader words and the language's specification and asks for statements, each
  line quoting its words, every reading its own block; a script that lists the sentences no line quotes.
- **Takes in:** P1's problem text; the words of X008's accounts G and O; one passage the owner chooses.
- **Done when:** two readers' replies are on file with expectations written before; M5 is run on each reader's
  accounts; the report says which readings each wrote and how the readers differ from each other and from X008's
  accounts.
- **Left out:** proposing; ranking; any claim of independence from the answer.
- **Shown doable by:** keyless readers wrote runnable programs from replies (X018, X019). Not shown: a reader
  writing this language. About 119,000 tokens a reader.

## M9. World lines for the sealed problem

- **Exists, extends, new.** Exists: the bench generator as plain code. New: world lines.
- **Built:** world lines the bench's kind of mechanism needs and L1 lacks: sexes, parent-of-origin transmission,
  unequal numbers from the two parents, a factor carried by the egg, a yearly series.
- **Done when:** summaries of records drawn from a world written in these lines match the generator's within a
  tolerance filed first, over at least 12 draws each.
- **Shown doable by:** the generator exists. Nothing on file writes such a world in a statement language.

## M10. A measured run on a sealed problem

A measurement, done when run and recorded, whatever it finds.

- **Built:** a new hidden mechanism in M9's lines, written by a session that then takes no part; records drawn
  from it; proposers asked only to explain; M8's parser; M6's operators; M5's retention.
- **Takes in**, filed before the replies: retention criterion; treatment of the yearly-series term (about 99% of
  every bench total); tolerance; how many rounds a proposer has and what it is shown between them (Q005, in
  D012's extended form, theory section 9, item 9; D005 is weakened).
- **Done when:** the survivors are on file and, for each part of each, whether it or a relabelling of it appears
  in anything any source was shown; a second agent re-runs the retention. That comparison is an upper bound on
  newness, not (New) (theory, section 5): it cannot see what the proposer already knew.
- **Shown doable by:** each piece exists as bench code, not in the language.

