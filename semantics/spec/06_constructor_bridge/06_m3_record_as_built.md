---
title: "Constructor bridge 06: milestone M3, the record as built"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M3, as it builds, from M3's text in 02_milestones.md and the M2 specification (05_m2_language_and_record_specification.md), which governs where the two differ. Each choice was filed before the run that depends on it; the results of the runs were added after them. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, M1's or M2's files or the other files of the proposal."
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
| `src/fable_constructor/derive.py` | derived statuses (3.5): acceptance, admission and conjecture, a cell's worlds, `no_receipt` (decision 14), completeness, separating pairs (3.8), duplicate filings, narrowing after a refutation, and the refusal of a set of cells that mixes digests (S3) |
| `src/fable_constructor/replay.py` | replay (4.1) and the `vary` event (4.2, S3) |
| `tests/fable_constructor/fixtures/m3/m3_driver.py` | the case: M1's runs made again with the record on, the readings, the vary with W3′, Derivation 10's calls, and the parser, compilers and runners replay is given |
| `tests/fable_constructor/fixtures/m3/w3prime.l2` | W3′ in L2 |
| `tests/fable_constructor/fixtures/m3/expected_m3.json` | the expected results, filed before the first run |

The package imports from `fable_harness` only `load_compact_spec` (the loader, S7), `check_account` and
`KernelResourceCaps` (the call and its caps, 3.3, S2), and `OrganizationIR`, `QuestionIR` and `CandidateAccountIR`
(decision 17's `model_validate`, by class name).

## 2. Choices the specification left, and places it could not be followed as written

Each was filed before the run that depends on it.

**B1. The package knows no language and no case.** The parser (`lang_m2`), the compilers (M1's `compile_b`,
`compile_down`, `compile_a.at_state_call`), the runners (M1's copy of X008's library and `lang1b`) and the
world-state readings are fixture code under `tests/`. The record names each by file and sha256; replay is handed
callables keyed by name and calls one only after checking that the file on disk has the recorded sha256
(otherwise it reports "other version", and the run is a vary, section 4.1). The readings (r1), (r1′), (r2) and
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
states to the compiler as its arguments, so that the vary's compile can take a world that no file of M1 holds.

**B4. Who files what, and the boundary tag.** A statement or input is filed under its writer as `inputs.json` or
`compile_inputs.json` names it, with `as` `model` for a session or round agent and `script` for M1's fixture script.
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
values, and the caps as the values of `KernelResourceCaps()` marked `checker_default`. Replay passes exactly what
is recorded, and refuses to run when the default caps' values, the commit of `src/fable_harness`, its clean tree or
a version differs; it files nothing then. Built IR (decision 17) is checked with `OrganizationIR` objects, from
which `check_account` compiles both organizations in one context; the harness tests pass the organizations
compiled by `validate_static_and_algebra`. No indices are passed, as in those tests.

**B9. Timeouts.** The package re-runs a timed-out call once inside the same check event (`rerun`), and compares
through the effective result (S2). M1's own `with_rerun` is not used.

**B10. What replay stores.** The replay event lists every statement, compile, check and runner cell with its
outcome (`same`, `different` with the fields that differ, `timeout resolved`, `timeout on replay`, `other version`,
`not recompiled`) and the sha256 of the compared fields of the replayed result; it does not store the replayed
results whole. The derived values (`no_receipt` from the recompiled specs; the readings from the replayed cells)
are compared and listed the same way.

**B11. Vary with W3′ (S3).** W3′ is filed as an L2 world statement written by the M3 build agent (`as` `model`, so a
conjecture, unadmitted); a new job-family input lists the eight worlds; `compile_b` compiles a new target with
eight edits in every run and bound setting, and every variant is checked on every job (432 cells). The at-state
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

**(a)** The re-run filed 1906 events (22 MB): 3 sources, 10 world statements, 10 refusals (T1, W7, M, Xb, and
compile (a)'s six "not compiled", W0, W6 and B1 in each mode), 23 inputs, 80 job sets, 862 compiles and 862 checks
(378 one-target and 432 at-state of M1 (b); 20 compile-down and 32 at-state of compile (a)), and 56 runner cells.
Replay re-parsed every statement, recompiled every spec (spec and loader record), re-ran every check and runner
cell and recomputed `no_receipt` and the readings: all 3514 rows `same`, no timeout recorded or on replay. M1's
tables rebuilt from the replayed cells, and from the record as filed, equal M1's run of record and the pinned
values in every field, with one exception, a finding:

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
are complete (378); 148 separating pairs in each of the v1 and assigned runs and none in the unassigned run; no
duplicate filing; no narrowing after a refutation. Replay refuses, and files nothing, when the checker's versions
differ from the record's.

**(b)** Vary with W3′ appended 486 checks (432 one-target on the eight-world target, 54 at-state for W3′) and reused
432 recorded at-state cells after checking their specs' digests; no earlier event's digest changed, and the log
loads clean. Target, every question and every transport have new content digests. The `vary` event pairs 378 old
cells with new ones by world content digest (all labelled "different targets") and lists 54 new only. **No field of
any paired cell differs**: status, conjuncts, `nc_failed_clause`, counterexample with both witness sides and the
details digest are the same on the eight-world target as on M1's seven-world one, although each question's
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
and a relation over them is refused (`no_family`).

## 4. What the tests do not show

- **Timeouts in a real run.** No call timed out in recording or replay; S2's comparison is shown only on results
  written by hand (`test_s2_timeout_comparison`).
- **Another version.** No statement, compile or runner cell met a parser, compiler or runner with another sha256,
  and no vary was made with such a version as the changed input; the `other version` path is not exercised.
- **Vary of other inputs.** Only the vary of M3 (b) (a world added) is built and run. A vary of an anchor list, a
  bound setting or the checker's commit has no driver; `vary_event` is general, the recompiles are the case's.
- **An edit that also rewrites the head** (decision 13b): caught only against the committed history; no record is
  committed by this build (choice B12).
- **Who a writer is.** The record checks the `as` a filer states; it cannot establish that a person wrote an
  admission (decision 12). Every boundary tag of a model event is the M3 build agent's statement (choice B4).
- **The readings are the case's code.** (r1) to (r3) are derived by fixture code from the log; the package does not
  derive them, and nothing shows that another case's readings could be derived the same way.
- **Equivalence.** `no_receipt` and the content digests are textual (specification, section 8); the finding of
  section 3 is a consequence of that.
- **Search, operators and steering.** No `search` event is filed and no verdict steers anything (M6's).
- **The other kernel calls of Derivation 10** (W1-03c's population query, W1-04a's `verify_f1_portfolio`) are not
  recorded (decision 17).
