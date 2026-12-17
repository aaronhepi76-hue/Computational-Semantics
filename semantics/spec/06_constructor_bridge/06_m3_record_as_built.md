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
inputs. The compile of a cell reads its variant's input.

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
and world. The content digest of a job set covers its target digest, form and questions.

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

(Added after the runs.)

## 4. What the tests do not show

(Added after the runs.)
