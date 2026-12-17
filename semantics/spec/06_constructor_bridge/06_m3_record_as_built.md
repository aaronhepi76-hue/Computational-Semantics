---
title: "Constructor bridge 06: milestone M3, the record as built"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M3, as it builds, from M3's text in 02_milestones.md and the M2 specification (05_m2_language_and_record_specification.md), which governs where the two differ. Each choice was filed before the run that depends on it; the results of the runs were added after them. After a second agent's review, sections 5 and 6 and the marks of what is observed and not asserted were added, and choices B1, B3, B4, B8, B10 and B11 reworded (fix round 1). Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, M1's or M2's files or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md
  - tests/fable_constructor/fixtures/m1/
  - tests/fable_constructor/fixtures/m2/
  - tests/fable_constructor/fixtures/m3/
  - tests/fable_harness/test_w1_deriv10.py
  - src/fable_constructor/
layer: semantics (record of a build for a proposal; see ADR-0005)
---

# Constructor bridge 06: M3, the record as built

M3 builds the record of the M2 specification ("the specification" here; its decisions are cited by number), with
replay and vary, as the package `src/fable_constructor/`, and shows M3's "Done when" (a) to (e) in
`tests/fable_constructor/test_m3.py` against `fixtures/m3/expected_m3.json`, filed first. The location of the
package is the proposal's and is not confirmed by the owner. [Marr:I]

## 1. What is where

| File | What |
|---|---|
| `src/fable_constructor/record.py` | events, the two digests, append with its refusals, load with the chain and head checks (3.1, 3.2, 3.6, 13b, S5) |
| `src/fable_constructor/cells.py` | the loader record (S7), the checker's provenance and call (3.3), a check run from a stored spec or from built IR, read as M1 reads it, a timed-out call re-run once (S2) |
| `src/fable_constructor/derive.py` | derived statuses (3.5): acceptance, admission and conjecture, a cell's worlds, `no_receipt` (decision 14), completeness, separating pairs (3.8), duplicate filings, narrowing after a refutation, the refusal of a set of cells that mixes digests (S3), and, after the review, the account and job a cell's compile reads and the family report of decision 16 |
| `src/fable_constructor/replay.py` | replay (4.1) and the `vary` event (4.2, S3) |
| `tests/fable_constructor/fixtures/m3/m3_driver.py` | the case: M1's runs made again with the record on, the readings, the vary with W3′, Derivation 10's calls, the parser, compilers and runners replay is given, and, after the review, the second recorded run of section 6 (M2's account statements compiled by M2's compile) |
| `tests/fable_constructor/fixtures/m3/w3prime.l2` | W3′ in L2 |
| `tests/fable_constructor/fixtures/m3/expected_m3.json` | the expected results, filed before the first run |

The package imports from `fable_harness` only `load_compact_spec` (the loader, S7), `check_account` and
`KernelResourceCaps` (the call and its caps, 3.3, S2), and `OrganizationIR`, `QuestionIR` and `CandidateAccountIR`
(decision 17's `model_validate`, by class name).

## 2. Choices the specification left, and places it could not be followed as written

Each was filed before the run that depends on it.

**B1. The package knows no language and no case.** The parser (`lang_m2`), the compilers (M1's `compile_b`,
`compile_down`, `compile_a.at_state_call`), the runners (M1's copy of X008's library and `lang1b`) and the
world-state readings are fixture code under `tests/`. The record names each by file and sha256 and, after the
review, lists under `data_files` every other file it reads from disk when replay calls it (the fixture modules it
imports, M1's `inputs.json`, and the driver that wraps it), each with its sha256; replay is handed callables keyed
by name and calls one only after checking every one of those files (otherwise it reports "other version", section
4.1; see section 5 for what the code then files). A recompiler or runner is called with the recorded arguments,
the record and the event, and takes what it reads (source texts, statements' content, the job family, the variant
and target inputs) from the record, not from the files on disk. The readings (r1), (r1′), (r2) and
(r3) are derived in the fixture from the log alone, with M1's `readings.py`; the package derives the statuses
that need no knowledge of the case. *Why:* the brief keeps the package self-contained and importing only what the
specification names; the specification puts the parser and compiles in fixtures (decision 1).

**B2. M1 (b)'s variants are inputs, not statements (the specification not followed as written).** Decision 16 has
the family of variants list account statements. M1 (b)'s compiler, `compile_b.py`, reads its variants from M1's
`inputs.json`, not from any statement; the L2 accounts of `accounts_m2.l2` compile to the same candidates (M2's
test) but are not what M1's run read. Each variant is filed as an `input` of role `variant` (a role the
specification's list does not have) with its writer from `inputs.json`, and the family of variants lists those
inputs. The compile of a cell reads its variant's input. The target's writer and `written_from`, which decision 14 compares with
M1's origin, are an input of role `target`, also not in the list.

**B3. World statements.** W0 to W6 and B1 of `statements.l1` and Wc and Wt of `accounts_m2.l2` are filed as L2
statement events, parsed by `lang_m2`; the job family lists W1 to W5, Wc and Wt by event digest and the base world
input names W0. `compile_b` reads the states through X008's parser and `inputs.json`; the driver asserts, before it
files any compile, that the states read from the filed statements equal `compile_b.states()`, and passes the
states to the compiler, so that the vary's compile can take a world that no file of M1 holds. After the review the
recompile reads those states from the statements the compile's job set reads (their filed content), not from the
compile's arguments, which now hold only form, run, bound and job.

**B4. Who files what, and the boundary tag.** A statement or input is filed under its writer as `inputs.json` or
`compile_inputs.json` names it, with `as` `model` for a session or round agent and `script` for M1's fixture script.
In code (`m3_driver.as_of`) the rule is applied by the substring "script" in the writer's name: a name that contains
it is filed as `script`, any other as `model`. In the M1 record that gives five inputs as `script`.
Every `person` or `model` event is tagged `inside_beta` by the M3 build agent, as the M2 test did (decision 13);
that is not a judgment of where any writer stands. Compiles, checks, runner cells, refusals, replays and varies are
filed by the record's own processes (`script`, `checker`, `runner`), `inside_beta` by definition; a machine writer
that states `outside_beta` is refused.

**B5. How M1's runs are made again (section 4.1).** The driver calls M1's compilers as M1 calls them and captures
each spec at the loader call (as `test_m2.py` does): `compile_b.load_compact_spec` and
`compile_a.load_compact_spec` are replaced by a capture; `compile_down` imports the loader inside the function, so
`fable_harness.ir.load_compact_spec` is replaced while it runs, and the error record `compile_down` then writes is
discarded. Each captured spec is filed as a `compile` event, with its loader record, and its check is run from the
stored spec by the package, never by M1's own call. M1's tables are then rebuilt from the record (cells, the target
inputs and the derived readings) and compared with `m1_cells.json` and `pinned_from_run_2.json`. M1's
`W3_run` figures (mean survival over W3's run) are a run summary, not a cell; they are not recorded.

**B6. Job sets.** One `one_target` job set per run and bound setting (seven jobs each); one `at_state` job set per
run, bound setting and world for M1 (b), and per mode and world for compile (a); one `compile_down` job set per mode
and world. A job set of the `one_target` form reads its job family (section 3.2); the
at-state and compile-down job sets have no job family and read the world's statement (and, for compile (a), the
source) instead.

**B7. What a compile event names.** Its compiler (name, file, sha256), the arguments the compiler was called with
(JSON), the spec, the loader record, the content digests of spec, target and transport, and the **update
component** of target and candidate with the candidate's prefix, which decision 14 compares. For compile (a) it
also names the knobs and constants `compile_down` returned, which the readings of (a) use.

**B8. The call.** M1 passes the loader's `indices` and no caps: the record writes `indices` as passed, with their
values, and the caps as the values of `KernelResourceCaps()` marked `checker_default`. The call record also writes
`require_scope_exclusions` (true), `relabelling_edits` (none), `enforce_respect` (false) and, after the review,
`claim_name` (`check_account`); these are constants of the driver's calls and equal `check_account`'s defaults.
Replay passes each of them as recorded. The indices it passes are those the loader fills again from the stored
spec; before passing them it checks that they equal the recorded `indices` and refuses the run if not
(`indices_differ`). A call recorded with a ledger cannot be replayed (`call_not_replayable`); none is. Replay
refuses to run when the default caps' values, the commit of `src/fable_harness`, its clean tree or a version
differs; it files nothing then. Built IR (decision 17) is checked with `OrganizationIR` objects, from
which `check_account` compiles both organizations in one context; the harness tests pass the organizations
compiled by `validate_static_and_algebra`. No indices are passed, as in those tests.

**B9. Timeouts.** The package re-runs a timed-out call once inside the same check event (`rerun`), and compares
through the effective result (S2). M1's own `with_rerun` is not used.

**B10. What replay stores.** The replay event lists every statement, compile, check and runner cell with its
outcome (`same`, `different` with the fields that differ, `timeout resolved`, `timeout on replay`, `other version`
when a file the record names has another sha256, `not recompiled` when no parser, compiler or runner of that name
was handed in) and the sha256 of the compared fields of the replayed result; it does not store the replayed
results whole. The derived values (`no_receipt` from the recompiled specs; the readings from the replayed cells)
are compared and listed the same way.

**B11. Vary with W3′ (S3).** W3′ is filed as an L2 world statement written by the M3 build agent (`as` `model`, so a
conjecture, unadmitted); a new job-family input lists the eight edited worlds beside the base (nine worlds, as S3
counts them); `compile_b` compiles a new target with eight edits in every run and bound setting, and every variant
is checked on every job (432 cells). The at-state
cells of W0 to Wt do not depend on the job family (a world's state with no edits): the vary recompiles
each, checks that its spec has the content digest of the recorded compile, and reuses the recorded compile and
check instead of filing them again; only W3′'s 54 at-state calls are new. Jobs are paired by the world statement's content digest.

**B12. The head file and what is committed.** The head is written to `<log>.head` after every append. The
test's logs, among them the M1 record of about 30 MB, are written to temporary directories; no record is committed
by this build. Decision 13b's last case (an edit that also rewrites the head) is caught only against the committed
history and is not shown.

**B13. Runner cells.** A runner cell names its runner part and, as two fields, the part of the runner the claim's
quantity is read from and the runner's step; `no_receipt` is derived as their equality (decision 14). M1's
refusals of T1, W7 and M (M1's copy of X008's parser) and Xb (`lang1b`) are filed as `refusal` events reading the
source they were refused from, with M1's line numbers.

**B14. Derivation 10 (decision 17).** Each of the seven `check_account` calls is one `built_ir` input (the four
objects as `model_dump(mode="json")` with their class names), written by "Derivation 10 (Draft lines 835 to 847),
encoded by the harness build agents (tests/fable_harness/m2_witness_builders.py)", `as` `model`; its check reads
that input alone.

## 3. What the runs showed

Runs in order (all on `src/fable_harness` at `bbe94755`, clean, python 3.12.3, z3-solver 5.5.0.0, clingo 5.8.3,
pydantic 2.14.4, M1's run of record's checker; `FABLE_SLA_SCALE=2.0`):

1. `-k "test_c or test_e"`: the (c) and (e) tests passed; the selection also took `test_checker_as_m1`, which
   failed on a fault in the test (it compared the expectation's `_source` key). Fixed before commit `f92df32`.
2. The whole of `test_m3.py`: 17 passed, 2 failed, both on one finding (below). The expectation was changed in
   commit `def0e4c`, which names the run.
3. The whole of `test_m3.py`: 19 passed (651 s).
4. `test_s2_timeout_comparison`, filed after run 2 (expectations in `b410f0b`), first run: passed.

The runs after the review are in section 6. What follows is asserted by a test unless it is marked *(observed, not
asserted)*: a figure read from the log or the test's output that no test checks. The figures are those of the run
before the review; section 6 says which the runs after it changed.

**(a)** The re-run filed 1906 events (22 MB; the total, the size and the counts of sources, statements, inputs
and job sets observed, not asserted): 3 sources, 10 world statements, 10 refusals (T1, W7, M, Xb, and
compile (a)'s six "not compiled", W0, W6 and B1 in each mode), 23 inputs, 80 job sets, 862 compiles and 862 checks
(378 one-target and 432 at-state of M1 (b); 20 compile-down and 32 at-state of compile (a)), and 56 runner cells.
Replay re-parsed every statement, recompiled every spec (spec and loader record), re-ran every check and runner
cell and recomputed `no_receipt` and the readings: every row `same` (3514 rows, and no timeout recorded or on
replay: observed, not asserted). M1's tables rebuilt from the replayed cells, and from the record as filed, equal
M1's run of record and the pinned values in every field the test compared (before the review a narrower list,
`expected_m3.json` `a.compare_with_m1_cells._fields`; after it every field M1 keeps, section 5.2), with one
exception, a finding:

**Finding: decision 14's sentence about M1's cells is not true of compile (a).** The specification says that on
M1's cells the derived rule and M1's give the same `no_receipt` (G true, every O variant false). On compile (b) they
do. On compile (a) the rule gives **true for O in W1 and W5**, in both modes (four cells), where M1 stores false. In
W1 and W5 the passing share is not a knob (they change survivals only), so `compile_down` writes it into both
relations as the constant `(1/2)`, and O's update relation with its prefix removed is the target's text. Read by the
rule's own reason (the candidate's verdict is fixed by how the target was written), these cells have no receipt: in
those worlds the target written from G's update is O's update. M1's stored value comes from M1's rule (the target is
written from G's update), which does not look at O's relation. The expectation was changed after run 2 to name these
four cells and their pinned twins as the only differences, each in `no_receipt` alone; the specification is not
revised here.

Also derived on the record: the boundary tag of every compile is the loader's `inside_beta`, shown as filled in the
loader record; every contract world of every one-target cell is unadmitted and a conjecture; the one-target job sets
are complete (378); 148 separating pairs in each of the v1 and assigned runs and none in the unassigned run (the
counts asserted after the review; before it only that they were non-empty and empty); no duplicate filing; no
narrowing after a refutation (observed, not asserted). Replay refuses, and files nothing, when the checker's
versions differ from the record's.

**(b)** Vary with W3′ appended 486 checks (432 one-target on the eight-world target, 54 at-state for W3′) and reused
432 recorded at-state cells after checking their specs' digests; no earlier event's digest changed, and the log
loads clean. Target, every question and every transport have new content digests. The `vary` event pairs 378 old
cells with new ones by world content digest (all labelled "different targets") and lists 54 new only. **No field of
any paired cell differs** (asserted after the review; before it the test asserted only status and conjuncts and
logged the rest): status, conjuncts, `nc_failed_clause`, counterexample with both witness sides and the
details digest are the same on the target with eight edits (nine worlds with the base) as on M1's with seven
(eight worlds), although each question's
exclusions differ. W3′'s cells follow W3's as filed (G certified, O_anch refuted at its own edit, the other seven at
the identity pair, all NC-1 refuted in the unassigned run; at-state F1 false for every O variant, forward, target
side p1 113/995), and the counts and readings per configuration are as filed (72 cells, 11 certified, 61 refuted;
r1 0, r1′ 8, r2 5, r3 40). A relation over old and new cells is refused (`mixed_digests`).

**(c)** Each of the eleven faults filed is refused on append, and an event line without writer or boundary is
refused on load. A person's admission and acceptance are accepted, and an admitted world stays a conjecture.

**(d)** On a copy of the M1 record, an edit to event 40 is refused at event 40 (`digest_mismatch`) when the chain
is left broken, and at the head (`head_mismatch`) when every later digest, `prev` and `reads` is recomputed.

**(e)** The seven `check_account` calls of W1-03c, W1-04a/b and W1-06a to d, recorded as built IR and run from it,
give the verdicts and conjunct values of `test_w1_deriv10.py`; replay gives the same; their `no_receipt` is `null`
and a relation over them is refused (`no_family`). After the review: the same seven calls made as
`test_w1_deriv10.py` makes them, with organizations compiled by `validate_static_and_algebra`, give the recorded
status and the same `details_json` (by sha256) as the calls from round-tripped IR (asserted).

## 4. What the tests do not show

- **Timeouts in a real run.** No call timed out in recording or replay; S2's comparison is shown only on results
  written by hand (`test_s2_timeout_comparison`).
- **Another version.** No statement, compile or runner cell met a parser, compiler or runner with another sha256,
  and no vary was made with such a version as the changed input; the `other version` path is not exercised.
- **Vary of other inputs.** Only the vary of M3 (b) (a world added) is built and run. A vary of an anchor list, a
  bound setting or the checker's commit has no driver; `vary_event` is general, the recompiles are the case's.
- **An edit that also rewrites the head** (decision 13b): caught only against the committed history; no record is
  committed by this build (choice B12). After the review a rewrite must also recompute every content digest it
  disturbs (an input whose value names a remapped event), or load refuses it there; one that does is still not
  caught.
- **Who a writer is.** The record checks the `as` a filer states; it cannot establish that a person wrote an
  admission (decision 12). Every boundary tag of a model event is the M3 build agent's statement (choice B4).
- **The readings are the case's code.** (r1) to (r3) are derived by fixture code from the log; the package does not
  derive them, and nothing shows that another case's readings could be derived the same way.
- **Equivalence.** `no_receipt` and the content digests are textual (specification, section 8); the finding of
  section 3 is a consequence of that.
- **Search, operators and steering.** No `search` event is filed and no verdict steers anything (M6's).
- **The other kernel calls of Derivation 10** (W1-03c's population query, W1-04a's `verify_f1_portfolio`) are not
  recorded (decision 17).

## 5. Where the build goes beyond or against the specification

This section was written after the review of the build by a second agent (fix round 1). The specification's file
is left as its writer left it; where the build compares, refuses or files more than the specification says, or
something other, it is listed here. [Marr:I]

**5.1 What replay compares (the review's 1.3; ruling 2).** The specification's table in section 4.1 compares a
checker cell's status, conjuncts, `nc_failed_clause` and counterexample by "kind, pair, direction and both witness
sides", and a runner cell's "verdict, counts, failures, first failures". The build compares every field a cell
carries and leaves out only those named here, with the reason:

| What | Compared | Left out, and why |
|---|---|---|
| checker cell (one-target, at-state, compile-down, built IR) | every field of the result as read: `status`, `conjunct_status`, `nc_failed_clause`, `nv_defect_kind`, `unsettled_reasons`, the counterexample whole (kind, pair, direction, both witness sides, and the envelope's `raw` for one that is not an `F1Counterexample`), `details_sha256`, and `error` where the call raised | `secs`: wall-clock time, context and not a result (`replay.CHECK_LEFT_OUT`) |
| runner cell | every key of the runner's result: `verdict`, `counts`, `failures`, `first_failures`, and `read` for a knowledge-of claim; a key a runner returns later is compared with no change to the code | `secs` (none is recorded; `replay.RUNNER_LEFT_OUT`); the keys the filer writes beside the result (`part`, `key`, `account`, `claim`, `world`, `runner`, `runner_part`, `args`: `replay.RUNNER_CELL_META`) are not the runner's output: `args` and the events the cell reads are what replay calls the runner with, and `runner` is checked by sha256 before the call |
| compile | the recompiled spec and its loader record, by digest, and the stored spec digested again (`stored_spec`), since the check runs the stored spec | none |
| statement | the identity the parser gives the text, and the stored content digested again (`content`), since the states are read from it | none |

**5.2 What the comparison with M1 compares (the review's 2.1; ruling 2).** Every field M1's run of record keeps
for a cell is compared (`m3_driver.compare_with_m1`):

| Cells | Fields M1 keeps, all compared |
|---|---|
| (b) one-target (378) | status, conjunct_status, nc_failed_clause, nv_defect_kind, unsettled_reasons, counterexample whole, author_boundary_tag, scope_exclusions (edit ids), contract, compile, run, mode, bound, variant, world, checker, judgment, origin, r1, r1′, r2, r3 |
| (b) at-state (432) | status, conjunct_status, nc_failed_clause, nv_defect_kind, unsettled_reasons, counterexample whole, author_boundary_tag, scope_exclusions, run, bound, variant, world, witness_at_state |
| compile (a) (20) | status, claim_quantity, mode, conjunct_status, nc_failed_clause, counterexample, compile, world, variant, knobs, pair_worlds, checker, origin, r1, r1′, r2, r3 |
| compile (a) at-state (32) | status, conjunct_status, nc_failed_clause, nv_defect_kind, unsettled_reasons, counterexample whole, mode, variant, world, witness_at_state |
| runner cells (32 of part A, 24 of part B) | every field, and the set of fields: account, claim, world, verdict, failures, checks, origin whole (runner part, no_receipt, and why where M1 gives one) |
| pinned values (20 and 378) | the five fields the file keeps: status, conjunct_status, nc_failed_clause, the counterexample's kind, pair, direction and witness sides, origin |

Left out: `secs` (wall-clock time); the raw counterexample of compile (a)'s cells, which M1's report does not keep
(`compile_a.py` drops it); `subset_lists` and `W3_run`, which are not cells (choice B5). What the record carries
and M1 does not keep (`details_sha256`, `first_failures`, a knowledge-of cell's `read`, compile (a)'s
`nv_defect_kind` and `unsettled_reasons`) cannot be compared with M1; replay compares it.

**5.3 Who may file what (the review's 1.4 and 1.5; ruling 3).** The specification makes checker and runner events
the record's own processes (decision 13) but does not say the record refuses another writer. The record refuses:
a `check` not filed by a `checker`, a `runner_cell` not filed by a `runner`, and a `compile`, `job_set`, `replay`
or `vary` not filed by a machine (`writer_of_kind`); a compile that reads no account (an account statement, a
variant input, or, for compile (a), the source whose block it compiles: a world statement is not one); a one-target
check whose family has no member (`empty_family`) or does not hold the account its compile reads (`not_in_family`);
an admission whose content digest is not that of the statement it reads (`admission_digest`). On append and on
load it digests again a source's text, a statement's content, an input's role and value and a compile's spec,
target, question and transport (`content_digest`), and checks that each event digest a payload names (a job
family's base and worlds, a family's members, a statement's source) is an earlier event of the right kind that the
event reads (`payload_ref`). **A filed status is tested by replay and by nothing else**: the record checks who
filed a check and what it reads, not that the checker returned the result it holds.

**5.4 Roles and families.** The roles `variant`, `target` and `built_ir` are not in the specification's list of
input roles; a family of variants that lists `variant` inputs, not account statements, is not what decision 16
describes (choice B2). The M1 record keeps B2, so that its tables are M1's; the second recorded run (section 6)
files account statements and lists them in the family, as decision 16 does.

**5.5 Another version (the review's 2.7).** Section 4.1 (1) says that a parser or compiler of another version
makes the run "a vary with it as the changed input". The code instead files a `replay` event with `is_replay`
false and the rows `other version`, naming the files that differ. This is left as it is: no run meets another
version (section 4), and the vary such a run would be is not built.

**5.6 What still rests on what the driver wrote (the review's 1.8; ruling 5).** The tables, the readings, the
separating pairs by run and the vary's pairing read a cell's variant, world, run, bound and mode from the events
its compile reads (`m3_driver.facts`): the variant input or account statement the compile reads, the job whose
question is the compiled question (one-target), or the one world statement the job set reads (at-state and
compile-down); the mode from the compiled question; run and bound from the arguments the compiler was called with,
which replay recompiles from, so that other arguments would give another spec. The label the driver writes beside
each cell is kept and a test asserts it agrees with these reads. Three things still rest on what the driver wrote:
- compile (a)'s variant is the compiler's `account` argument, because the account compiled is a block of the
  source the compile reads, not an event of its own; replay's recompile ties the argument to the spec;
- the job names of a job set (`W1`, `at:W1`) are the driver's, but each job's question is filed with it;
- a runner cell's `no_receipt` compares the two strings `runner_part` writes per claim kind (the part the claim's
  quantity is read from, the runner's step), because the runner's code is not in a form the record can read.

**5.7 Two findings against the specification.**
1. Decision 14's sentence that the derived rule and M1's agree on M1's cells is not true of compile (a): the rule
   gives true for O in W1 and W5 (section 3 (a)).
2. **S7's last row fires** (the review's 1.7). S7 says the row for automatic exclusions "never fires: a compile
   never sets `auto_exclude_other_edits`", and decision 11 asks every exclusion to have a stated `reason_kind` and a
   rationale from a stated template. M1's compile (a) (`lang1_m1.compile_down`) sets `auto_exclude_other_edits`;
   the loader record lists `question.scope_exclusions(automatic)` as filled by the loader on all 20 compile (a)
   compiles and on none of compile (b)'s (asserted, `test_a_s7_automatic_exclusions`). Compile (a)'s exclusions
   carry the loader's rationale, not a stated one. Like the first, this holds of M1's compile (a) and not of M2's
   compile.

## 6. After the review (fix round 1)

A second agent re-ran the build and read it against the specification; the owner's coordinator gave rulings on
its findings. What changed, in short:

- **Replay rests on the record** (ruling 1). Recompilers and runners take the source texts, the statements'
  content, the job family and the variant and target inputs from the record; every file they read from disk is
  listed in their ref and checked first (choice B1). Load and append digest again a source's text, a statement's
  content, an input's role and value and a compile's spec, target, question and transport; replay digests again
  the stored statement content and the stored spec it uses and refuses a check whose stored spec or built IR no
  longer has its digest. An argument passed to `check_account` is passed as recorded (choice B8).
- **Every field compared** (ruling 2): section 5.1 and 5.2.
- **Who may file what** (ruling 3): section 5.3.
- **A second recorded run** (ruling 4), below.
- **Reads, not labels** (ruling 5): section 5.6.
- **The second finding** (ruling 6): section 5.7.
- **Claims and tests** (ruling 7): section 3 now marks what is observed and not asserted; the three counts the
  second agent confirmed by hand are asserted (148, 148 and 0 separating pairs; no field differs in the 378 pairs
  of the vary, whose event now also lists the 432 reused and 54 new at-state cells the new readings read; the
  Derivation 10 calls the same from compiled organizations and from round-tripped IR). The head-rewrite case
  stays not shown (section 4).

**The second recorded run (decisions 15 and 16).** Clause (a) stays as built, with M1's own specs (choice B2). In a
second, smaller record (`build_m2_record`) the L2 account statements of `accounts_m2.l2` are filed (Gu and the eight
O variants), with the problems P1 (from `statements.l1`) and P1t and the worlds they name; the family of variants
lists the nine account statements by event; one job set of the `one_target` form holds P1t's seven jobs; each
account is compiled by M2's compile (`compile_m2.compile_spec`) for every job in `strengthened_v1` with `pos`,
reading its account statement, and checked: 63 cells. The compile takes the boundary tag from the event that filed
the account statement (decision 13), so the loader fills none. Asserted (`test_m2_run_*`): nine account statements
with nine identities and no duplicate filing; complete (63), matched by the account statement each compile reads;
the family report gives no member outside P1t's rivals, no P1t rival outside the family, and P1's rivals G and O
outside it (neither is filed: `lang_m2` refuses both blocks of `statements.l1`); every cell's boundary tag is its
account statement event's (`inside_beta`), its candidate is `cand_` and the account's id; `no_receipt` is true for
Gu and false for every O variant; the 63 cells form a relation; replay gives every row `same` (208 rows, observed).
The cells equal M1's (b) cells of `strengthened_v1` and `pos` in every field of the checker's result (`secs` left
out), the loader's boundary tag, exclusions and contract, mode, run, bound, world, variant (Gu read as M1's G),
checker, judgment and `no_receipt`. Not compared: the candidate's id (by construction), the origin's target writer
and source (M2's target input names other writers than M1's), and the readings (this run files no at-state cell).
The expectation filed before the run says "every field compared ... except the candidate's id and the boundary
tag"; the comparison as built leaves out the origin's texts and the readings as well, for the reasons given.

**Runs after the review** (same checker and settings as section 3):

- A. `-k "test_c or test_e or test_s2 or test_m2 or checker"` on the code before commit `9077113` (expectations
  committed first, `d0332e0`; one smoke run of the M2 run's builder was made while writing it, before that commit):
  11 passed.
- B. The whole of `test_m3.py`: 25 passed, 2 failed, both on faults of the code, not of an expectation: the runner
  table left out `failures` and `checks` where the runner reported counts with null values (part B, world B1),
  which M1 keeps as null; and the test's rewrite of the chain in (d) did not recompute the content digest of an
  input whose value names a remapped event, so load refused it there (`content_digest`) before reaching the head.
  Fixed in `388772f`. Run B's record had 1906 events before the replay, as before (40 MB with the data files named);
  replay gave 3514 rows `same`, no timeout; the vary paired 378 cells, none differing in any field.
- C. The two tests of run B: passed.
- D. The whole of `tests/fable_constructor`, once, at the end: 94 passed (963 s). Its M1 record: 1906 events
  before the replay, 3514 replay rows `same`, no timeout, no field differing in the vary's 378 pairs; its M2 run:
  159 events, 208 replay rows `same` (observed, not asserted).

**The second agent's scripts on the new code.** Adapted copies of `mutate.py` and `s5_small.py` (imports and the
case the record now refuses on load; the second agent's files are unchanged) were run on a record left by a run after
the fixes. Now noticed, of the changes it found unnoticed: a check re-filed or appended by a model
(`writer_of_kind`); a statement's content and a compile's spec edited with their digests kept (`content_digest` on
load; replayed from the events held in memory, the statement and the compile come out `different`, with the
stored content and the stored spec named, and the compile's check is refused, `content_digest`); `nv_defect_kind`,
`unsettled_reasons`, a NonCircularityDefect's raw counterexample and a runner cell's `read` changed (replay
`different`); the same fields and an at-state cell's `nc_failed_clause` changed (the comparison with M1 names them);
a compile reading a world as its account, a check over an empty family and an admission of another digest
(refused). Run on run B's record after the driver's fix of `388772f`, the same replay reported `other version`
for both: the driver is among the files the record names, and it had changed. The edit with chain and head rewritten by the second agent's script is now refused, at the first input
whose value names a remapped event (`content_digest`), because the script does not recompute that input's digest;
a rewrite that does is not caught (section 4). Still unnoticed, as stated: the last events dropped with the head
rewritten. The script's own check of the vary (stored digest fields after an in-memory edit) is unnoticed as
before; the test now recomputes the digests (`test_b_no_earlier_event_changed`), which notices it.
