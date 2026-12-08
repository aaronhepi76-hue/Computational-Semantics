---
title: "Kernel fixes follow-up: implementation plan (review findings on cff6238..08c6610)"
date: 2026-12-08
status: approved
method: "LLM-assisted plan. Findings come from an independent LLM-assisted review of commits cff6238..08c6610 run on 2026-12-08. The owner approved the three changes on 2026-12-08. Nothing in this plan has been executed."
---

# Kernel Fixes Follow-up Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans or superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the three findings of the independent review of the kernel fixes: a spec sentence that disagrees with the kernel about a clamp's background, a queried port in no component that the kernel drops, and budget tests that fail on a loaded machine.

**Architecture:** No new module. Task 1 corrects one spec sentence and the test-tree reference checker to the kernel's existing behaviour and adds test models with background components; the kernel does not change. Task 2 is one kernel change, test-first. Task 3 changes tests and the changelog only.

**Tech Stack:** as in `docs/superpowers/plans/2026-12-08-kernel-fixes.md`.

**Spec:** `semantics/spec/03_verification_kernel_and_witness_spec.md` §4.3 (rule `NC-F`, clause `NC-bg` + `NC-1`) and §3.3. This plan follows `docs/superpowers/plans/2026-12-08-kernel-fixes.md`; where the two differ about the background of a clamp candidate, this plan governs.

## Global Constraints

- Never edit `semantics/claude_fable_semantics.md`.
- The only spec text this plan changes is one parenthesis in the `NC-F` paragraph of `semantics/spec/03_verification_kernel_and_witness_spec.md` §4.3, in Task 1, plus the amendment date at the end of that paragraph.
- Spec 03 §7.3: a `"timeout"` is never turned into `"certified"` or `"refuted"`.
- The verdict envelope keeps its shape (`NonCircularityDefect` fields, details keys, timeout stage names) as listed in the first plan's Global Constraints.
- No new dependency. No test is skipped, marked xfail or deleted.
- Full suite: `FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness -q`. Baseline at `08c6610`: 2 failed (the two `test_validate_repo` tests; draft pull request #1 is not merged) and 388 passed. Any other failure is a defect.
- `python3 scripts/validate_repo.py --require-pandoc` must report 0 errors.
- No model names or versions in any file; provenance says "LLM-assisted".
- Branch `claude/symbolic-cognition-literature-review-a8q2bq`. One commit per task, pushed after each task.
- One task at a time. No parallel agents.
- If a step's expected result does not appear, stop and report with the output. Do not adjust a test, the reference checker or the kernel to force agreement.

## Findings addressed

| Id | Finding | Decision (owner, 2026-12-08) |
|---|---|---|
| R-1 | Spec 03 §4.3 says a clamp candidate `k` is checked with the `subnetwork_background` components "that share a port with `k`". The kernel (`_intersecting_subnetwork_bg` in `f1_portfolio.py`, `_intersecting_sub_bg` in `finite_eval.py`) takes every `subnetwork_background` component reachable from `k` through shared ports, directly or through other `subnetwork_background` components. It did so before `cff6238`. Verdicts differ between the two readings in both directions. No shipped test model has a background component. | Correct the spec sentence and the reference checker to the chained reading. Kernel unchanged. Add models with background. |
| R-2 | A queried E port that belongs to no component of `Γ ∪ subnetwork_background ∪ assembly_background` is dropped by `_find_queried_e_ports`, which scans only the ports of those components. Spec §4.3 `NC-1` requires each query factor to contain a component of `Γ`; a factor with no components fails it. The kernel certifies. | The kernel reports `NC-1`. |
| R-3 | The three real-clock tests in `tests/fable_harness/test_f1_finite_budget.py` use a fixed 500 ms loop budget that `FABLE_SLA_SCALE` does not scale; under load they fail. `test_default_path_matches_expected_and_uses_finite_tables` would pass if the finite evaluator declined outright. | Scale the budgets; assert the finite evaluator answered. |

Not addressed here (recorded in the changelog in Task 3): spec 03's `strict_baseline` text names a check `len(V_aux) > 0` that the kernel has never made; the reference checker covers product queries only; the real-clock half of the r5 deadline test is weaker than before the first plan.

---

### Task 1: The clamp background is the chained background (R-1)

**Files:**
- Modify: `semantics/spec/03_verification_kernel_and_witness_spec.md` (the `NC-F` paragraph in §4.3)
- Modify: `tests/fable_harness/nc_reference.py`
- Modify: `tests/fable_harness/nc_factor_models.py`
- Modify: `tests/fable_harness/test_nc_reference.py`, `tests/fable_harness/test_nc_factor_rule.py`
- Do not modify: anything under `src/`.

**Interfaces:**
- Consumes: `NcCase`, `all_fixed_cases()`, `random_case(seed)`, `compiled(case)`, `reference_noncircular(case)`, `kernel_verdict`, `force_z3` as they exist at `08c6610`.
- Produces: `background_cases() -> list[NcCase]` (family B, at least 4 cases) and `random_bg_case(seed: int) -> NcCase` in `nc_factor_models.py`. `all_fixed_cases()` keeps returning the same 27 cases.

Family B, each case with one edit unless stated, product query over the queried port(s), expression port maps:

| Case | E model | Expected under the chained reading |
|---|---|---|
| `B-chain-clamp` | ports q, d, e, f; `Γ` = tide(q,d) with q = d; `subnetwork_background` = b1(d,e) with d = e, b2(e) = {1}, b3(e,f) = {(1,0),(1,1)}; edit deletes tide | refuted, `NC-2b`, clamps `[tide]` (the direct reading gives certified) |
| `B-direct-clamp` | as above without b2 and b3, and with b1(d) = {1} | derive by hand; the two readings agree |
| `B-chain-frees` | a model in which the chained background makes the candidate fail to restate the baseline answer while the direct background alone restates it (the direction of review seed 2156); the brief writer constructs it and derives the verdict by hand | certified under the chained reading |
| `B-asm-only` | the `B-chain-clamp` shape with b1, b2, b3 declared as `assembly_background` | derive by hand; `assembly_background` is never part of a candidate's background |

The brief writer derives every expected tuple by hand from the amended sentence and confirms it against the kernel at `08c6610` on both paths. If a hand derivation and the kernel differ, stop and report: that is a new finding, not a number to adjust. The review's scratch models may still exist at `/tmp/claude-0/s/926410731695/scratchpad/review/` (`bgcase.py`, `fuzz.py`, `hand.py`); they are source material only.

`random_bg_case(seed)` draws 3 to 5 binary ports, 2 to 4 components split at random among `Γ`, `subnetwork_background` and `assembly_background` (at least one in `Γ`, at least one in `subnetwork_background`), and one or two edits. Every port must belong to at least one component (ports in no component are Task 2).

- [ ] **Step 1: Write the failing tests.** In `test_nc_reference.py` add `test_reference_matches_expected_on_background_cases` (parametrised over `background_cases()`, asserts `reference_noncircular(case) == case.expected`). In `test_nc_factor_rule.py` add `test_background_cases_agree_on_both_paths` (parametrised over `background_cases()`: default path and forced Z3 path both equal `case.expected`) and `test_reference_finite_and_z3_agree_on_random_background_models` (parametrised over `range(60)`, same body as the existing random test with `random_bg_case`).
- [ ] **Step 2: Run them.** `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_nc_reference.py tests/fable_harness/test_nc_factor_rule.py -q`. Expected: the kernel-side fixed test passes for all family B cases; the reference test fails on `B-chain-clamp` and `B-chain-frees` (reference still uses the direct reading); some random background seeds fail with the reference as the odd one out and the two kernel paths equal. Record the failing ids. If the two kernel paths ever differ from each other, stop and report.
- [ ] **Step 3: Change the reference checker.** In `reference_noncircular`, the background of a clamp candidate becomes the set of `subnetwork_background` components reachable from the candidate through shared ports, directly or through other `subnetwork_background` components. Written from the sentence, not by calling kernel helpers; `nc_reference.py` keeps importing nothing from `finite_eval` or `f2_a_nc_nv`.
- [ ] **Step 4: Amend the spec sentence.** In the `NC-F` paragraph replace "(with the `subnetwork_background` components that share a port with $k$)" by "(with the `subnetwork_background` components connected to $k$ through shared ports, directly or through other `subnetwork_background` components)". Replace the paragraph's last sentence by "Amended 2026-12-08 (rule `NC-F`, approved by the owner on 2026-12-08; the background of a restating component was corrected to the connected reading on 2026-12-08 after review)."
- [ ] **Step 5: Run.** The two test files: all pass (29 + 4 or more in `test_nc_reference.py`; 99 + 4 or more + 60 in `test_nc_factor_rule.py`). Full suite: 2 failed (the two known), and 388 plus the new tests passed. `validate_repo`: 0 errors.
- [ ] **Step 6: Commit.** `git add` the five files; message `NC-F: a restating component's background is the connected background; models with background (review R-1)`.

### Task 2: A queried port in no component fails `NC-1` (R-2)

**Files:**
- Modify: `src/fable_harness/kernel/f2_a_nc_nv.py` (`_find_queried_e_ports`, about line 938, and the factor build in `eval_noncircular`)
- Modify: `tests/fable_harness/nc_factor_models.py`, `tests/fable_harness/test_nc_factor_rule.py`
- Modify only if needed: `tests/fable_harness/nc_reference.py` (the review reports it already returns `NC-1` here)

**Interfaces:**
- Produces: `orphan_port_cases() -> list[NcCase]` in `nc_factor_models.py`.
- Behaviour: when a queried E port belongs to no component of `Γ ∪ subnetwork_background ∪ assembly_background`, `eval_noncircular` returns `refuted` with `failed_clause="NC-1"`, `factor_comps=[]`, `clamping_comps=[]`, on both paths. "Queried" is decided by the criterion `_find_queried_e_ports` already applies to component ports; that criterion does not change. In `strict_baseline` mode the verdict follows what spec 03 §4.3 says for that mode: the brief writer reads the spec's `strict_baseline` text and states in the hand-off whether `NC-1` applies there; if the text does not settle it, `strict_baseline` verdicts stay as they are and the warning reports the `NC-1`.

Cases:

| Case | E model | Expected |
|---|---|---|
| `O-orphan-with-genuine` | components ka(a), ky(a,y) in `Γ`; port q in no component; query over (q, y); one edit that genuinely changes y through a | refuted, `NC-1`, `[]`, `[]` |
| `O-orphan-only` | the only queried port is in no component | refuted, `NC-1`, `[]`, `[]` |
| `O-unqueried-orphan` | an E port in no component that is not queried, beside a genuine factor | certified (an unqueried orphan port is not a factor) |

- [ ] **Step 1: Measure the blast radius before any change.** With a temporary wrapper (not committed), count over the full suite the `eval_noncircular` calls in which a queried E port lies in no component, and list the tests. Expected: none. If any existing test has such a call, stop and report the tests and their current verdicts.
- [ ] **Step 2: Write the failing tests.** `test_orphan_port_cases_agree_on_both_paths` in `test_nc_factor_rule.py`, parametrised over `orphan_port_cases()`: default path, forced Z3 path and `reference_noncircular` all equal `case.expected`.
- [ ] **Step 3: Run.** Expected: the two `NC-1` cases fail with the kernel returning `certified`; `O-unqueried-orphan` passes.
- [ ] **Step 4: Change the kernel.** Queried E ports outside every component enter the factor build as factors with no components, which the existing `NC-1` check refutes. The empty-`v_e_sub` fallback at the top of `_find_queried_e_ports` keeps its behaviour. Timeout handling in stage `find_queried_e_ports` is unchanged.
- [ ] **Step 5: Run.** The new test: 3 passed. `test_nc_factor_rule.py` and `test_nc_reference.py`: all pass. Full suite: 2 failed (the two known), all others pass, all timing lines `[PASS]`. `validate_repo`: 0 errors.
- [ ] **Step 6: Commit.** Message `NC-1: a queried port in no component is a factor without components (review R-2)`.

### Task 3: Budget tests scale; the default-path test proves the finite path answered; close-out (R-3)

**Files:**
- Modify: `tests/fable_harness/test_f1_finite_budget.py`, `tests/fable_harness/test_nc_factor_rule.py`
- Modify: `CHANGELOG.md`, `README.md`

- [ ] **Step 1: Show the fragility.** Run `tests/fable_harness/test_f1_finite_budget.py` five times while 8 busy loops run (`for i in $(seq 8); do (while :; do :; done) & done`; kill them afterwards). Record passes and failures. Expected: at least one failing run. If all five pass, record that and continue.
- [ ] **Step 2: Scale the budgets.** `CAPS` in `test_f1_finite_budget.py` becomes `KernelResourceCaps(per_call_timeout_ms=int(200 * s), per_loop_timeout_ms=int(500 * s))` with `s = get_sla_scale()` from `tests/fable_harness/sla_telemetry.py`. The stepping-clock deadline test keeps its own fake clock and is not scaled. The cap `FINITE_F1_MAX_SUBSETS` and the three assertions on stages and subset counts do not change.
- [ ] **Step 3: Strengthen the default-path test.** In `test_default_path_matches_expected_and_uses_finite_tables` also assert `spy.declined == 0` and `spy.calls > 0` (use the spy's existing attribute names).
- [ ] **Step 4: Run.** The budget file ten times unloaded at `FABLE_SLA_SCALE=2.0`: 10 of 10 pass. The budget file five times under the Step 1 load at `FABLE_SLA_SCALE=4.0`: record the result; failures here are reported, not fixed by raising numbers further. Full suite: 2 failed (the two known), all others pass.
- [ ] **Step 5: Changelog and README.** Add a subsection under the 2026-12-08 kernel-fixes entry: the three review findings and what was done; the corrected statement that reference, finite and Z3 evaluators agree on the fixed families, the background family, the orphan-port cases and both random grids; the final test counts from Step 4; and under known limitations: the `strict_baseline` text names a check `len(V_aux) > 0` that the kernel does not make, the reference checker covers product queries only, the real-clock half of the r5 deadline test only bounds the elapsed time, and the result of the loaded run in Step 4. Replace the earlier limitation note about the n=12 timing margin with the scaled-budget statement. The README status line gets the new counts. State the 2 known failures plainly.
- [ ] **Step 6: Commit.** Message `Budget tests scale with FABLE_SLA_SCALE; default-path test asserts the finite path answered; changelog (review R-3)`.
