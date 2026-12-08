---
title: "Kernel fixes: implementation plan (first phase after the review)"
date: 2026-12-08
status: proposed
method: "LLM-assisted plan. Findings come from semantics/audit/05_owner_additions_audit.md and from probes run against commit cff6238 on 2026-12-08. Nothing in this plan has been executed."
---

# Kernel Fixes Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (recommended for this plan, see Decision 3) or superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Stop the verification kernel from certifying circular accounts, make its finite fast path respect the time budget, reject one kind of silently ignored input, and make the harness test suite green and deterministic, before any interface is built on the kernel.

**Architecture:** Test-first fixes inside the existing modules; no new package. The non-circularity check gets one rule for deciding which answer changes count for a query factor (the edit under test is applied to that factor's components only). The rule is written down once, implemented in the two answer evaluators (finite tables and Z3), and then both evaluators are driven by one shared loop instead of two near-copies. A small brute-force reference evaluator in the test tree, written from the rule and not from the kernel, checks both evaluators.

**Tech Stack:** Python 3.12, z3-solver 5.5.0.0, pydantic 2.14.4, pytest 9.2.0, hypothesis (all pinned in `constraints-harness.txt`).

**Spec:** `semantics/spec/03_verification_kernel_and_witness_spec.md` §3.3, §4.3 and §7.3; `semantics/spec/02_cfs_ir_and_driver_protocol_spec.md` §2.4; findings L5-01, L6-01/L8-01, L7-01 (with its verifier extension), L7-02, L7-03, L7-09, L8-04 and L4-12 in `semantics/audit/05_owner_additions_audit.md`. Executors read the spec sections and the cited findings.

## Global Constraints

- Never edit `semantics/claude_fable_semantics.md` (versioned baseline, `ADR-0005`).
- The only spec text this plan changes is `semantics/spec/03_verification_kernel_and_witness_spec.md` §4.3 and one pointer line in `semantics/spec/01_cfs_strengthening_proposals.md` (`CFS-S01`), both in Task 6, and only if the owner approves Decision 1.
- Spec 03 §7.3: "A `"timeout"` MUST NEVER be coerced into `"certified"` or `"refuted"`."
- Spec 03 §3.3: default budgets `per_call_timeout_ms = 3000` and `per_loop_timeout_ms = 5000`; "Any `z3.unknown` result or remaining-budget exhaustion `<= 0` MUST terminate cleanly and emit `VerdictEnvelope(status="timeout")`."
- The verdict envelope does not change shape: `NonCircularityDefect(kind="non_circularity_defect", failed_clause="NC-1"|"NC-2a"|"NC-2b"|"NC-3", factor_comps=..., clamping_comps=..., reason=...)`; details keys `noncircular`, `failed_clause`, `clamping_comps`, `warnings`; timeout stage names `find_queried_e_ports`, `nc_clamp_check`, `nc_aux_variation`, `nc_variation_check`, `nc_baseline_block`.
- `strict_baseline` mode keeps its verdicts. Its warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` reports what the strengthened check would say, so the warning follows rule `NC-F`.
- No new dependency. No test is skipped, marked xfail or deleted to get a green run.
- Environment (the container may be new): `uv venv --python /usr/bin/python3.12 .venv && uv pip install --python .venv/bin/python -r constraints-harness.txt`.
- Full suite: `FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness -q` (about two minutes). Repository checks: `python3 scripts/validate_repo.py --require-pandoc` must report 0 errors.
- New markdown files carry front matter; provenance says "LLM-assisted"; no model names or versions in any file, commit or pull request.
- Work on branch `claude/symbolic-cognition-literature-review-a8q2bq`. One commit per task, pushed after each task. Every commit message ends with the two trailer lines the session requires (`Co-Authored-By:` and `Claude-Session:`).
- One task at a time. No parallel agents (the owner's usage limit).
- If a step's expected result does not appear, stop and report with the output. Do not adjust a test, the reference evaluator or the kernel to force agreement.

## Review Focus

Five inputs the spec implies and a person driving this kernel will meet. Each has a test in the task named.

1. A model whose own baseline solution set is empty (two components that contradict each other): the check must return `refuted`, not `certified` and not an exception. Test in Task 5 (`T-empty` case), run against both evaluators in Tasks 6 and 7.
2. A port map written as a value table on a *queried* port, not only on a helper port: same verdict as the expression form. Measured on 2026-12-08: the current kernel certifies the circular account in this form on both paths. Test in Task 5 (`pi_form="vmap_queried"`), run in Tasks 6 and 7.
3. A time budget that runs out at different points of a two-factor non-circularity check on a genuine account: the verdict is `timeout` with a `timeout_diagnostic`, or `certified` when the budget suffices, never `refuted`. Test in Task 6 (`test_two_factor_check_times_out_cleanly`), on both paths.
4. A genuine two-factor account whose only varying edit changes both factors at once: it must stay `certified` (the fix must not start refuting honest accounts). Test in Task 5 (family G, `edits="joint"`), run in Tasks 6 and 7.
5. A component cluster just under and just over the finite-enumeration cap (12 and 13 components): same verdict on both sides. Test in Task 4 (`test_verdict_is_the_same_on_both_sides_of_the_cap`).

---

## What this plan does, in plain terms

Measured on commit `cff6238` (2026-12-08):

1. **The kernel certifies circular accounts.** I built 36 variants of two accounts that are circular by construction (one part of the model simply restates the answer). The variants differ only in things that should not matter: how a port map is written, whether the question is asked about one port, two ports or through labels, which of the two evaluation paths runs, and whether the contract also contains an edit that empties an unrelated part of the model. The kernel refutes 10 and certifies 26. Four different defects produce this:
   - the two evaluation paths disagree (audit finding L7-01);
   - both paths credit a factor with an answer change that happened in another factor (the verifier's extension of L7-01);
   - an edit that empties another part of the model counts as an answer change (L7-02; new on 2026-12-08: this also defeats the one-port case, the simplest circular account there is);
   - new on 2026-12-08: when the question is asked through labels, or the map of a queried port is written as a value table, the part that restates the answer is never recognised as doing so.
2. **One fast path ignores its time limit.** With a limit of 0.5 s it ran for about 7 s (L7-03).
3. **The model format accepts a relation that the kernel then ignores** (L5-01), so a mistake in a submitted model can pass silently.
4. **The test suite is red for reasons unrelated to the kernel** (4 failures of 251), which hides real regressions. One of the four is a timing coin flip (L6-01/L8-01), two assert facts about the repository that changed when the review was finished, and one rejects a correct link in the README.

The plan fixes these in ten tasks. Tasks 1 to 4 and 9 are small and independent. Tasks 5 to 8 are the non-circularity work and depend on each other in order.

### Decisions needed from the owner

**Decision 1: adopt the rule "one factor at a time" (`NC-F`) for the non-circularity check.** Recommended: yes.

The spec says the check runs "factor-by-factor so a genuine factor cannot shield a circular factor", but it never defines a factor's answer for questions that are not a plain list of ports (L4-12), and its formula lets an edit elsewhere in the model count (L7-02). The proposed rule closes all four defects above with one definition:

- *Query factor.* A connected part of the model (components of `Γ`, `subnetwork_background` and `assembly_background` that share ports, directly or through other components) that contains at least one queried port.
- *Factor-restricted edit.* When the check examines factor `i` under an edit, the components of factor `i` take the relations the edit gives them, and every other component keeps the relation it has under the identity edit.
- *Answer change (clauses NC-2b′ and NC-3).* Factor `i` counts as changing the answer under `(a, b)` when the answer to the whole question on the model under the factor-restricted edit differs from the answer on the unedited model at the same boundary.
- *Restating component (the spec's `Clamp`).* Component `k` of factor `i` restates the answer when the whole question, asked of the model in which factor `i` is replaced by `k` alone (with the `subnetwork_background` components that share a port with `k`) and everything outside factor `i` is kept, already gives the target's baseline answer.
- Everything else in §4.3 stays as written: NC-1, NC-2a, the auxiliary-port clause, the upstream port-set clause, the definition of "touches only clamps", and `strict_baseline`.

For a plain multi-port question this gives the same result as the spec's per-factor projection whenever no other part of the model is empty at the baseline or emptied by the edit. It differs only where the spec's formula goes wrong or is silent.

What the rule changes in the existing suite, measured on 2026-12-08 with a read-only probe: the suite makes 122 non-circularity checks in 29 tests. In 115 of them the model has one query factor and no other component, and there the rule and the current code compute the same thing. I worked through the other 7 by hand (the two-factor regression case, the two "bell beside tide" witnesses in both modes, and one timeout test): each keeps its verdict and its clause. So no existing expectation changes. The rule changes verdicts only on models like the 36 above, which the suite does not contain.

One limit to know: "restating" is judged against the target's baseline answer, so on a model that already fails question fidelity (A) at the baseline, a standalone non-circularity call can miss a restating component. The complete account check still refutes such a model through (A) and (F2).

This amends the wording of the candidate proposal `CFS-S01`. It does not approve `CFS-S01` or any other candidate strengthening; those stay open for the decision brief.

If you decline: Tasks 5 to 7 are rewritten before execution to the narrow reading (per-factor projection for plain multi-port questions only). That closes L7-01 and its extension. The label case and the "empty another part" case stay open and are recorded as known defects.

**Decision 2: land the change from draft pull request #1 on the development branch.** Recommended: yes. It is 9 added and 14 removed lines in `tests/fable_harness/test_validate_repo.py`; it stops two tests from asserting the live repository's warning count. Task 1 merges it, which marks the pull request as merged.

**Decision 3: how to execute.** Recommended: in this session, one task at a time (superpowers:executing-plans), with one independent review of the whole branch at the end. Tasks 5 to 8 share interfaces, so separate agents would each need the same context again, and you asked to keep usage down. The alternative is a new agent and a new reviewer per task (superpowers:subagent-driven-development): more thorough per task, roughly two to three times the usage.

### Baseline, measured 2026-12-08 on `cff6238`

`4 failed, 247 passed in 115.83s`:

| Failing test | Cause | Task |
|---|---|---|
| `test_validate_repo.py::test_current_repo_passes_default_and_strict_notes` | asserts 1 warning; the finished review has 12 | 1 |
| `test_validate_repo.py::test_cli_require_bib_and_require_synthesis_flags` | asserts `0 errors; 1 warnings` and that `--require-bib` fails | 1 |
| `test_normative_coverage.py::test_docs_links_and_llm_attribution_hygiene` | treats `%20` in a README link literally | 1 |
| `test_track1_m1_ir_solver.py::test_r5_qe_project_enum_and_module_deadline_compliance` | section 8 expects a timeout at 50 ms on a call that takes 55 to 70 ms | 2 |

Non-circularity verdicts for the circular accounts (all 36 must be `refuted`, clause `NC-2b`). "Port maps" says how the map from target ports to model ports is written; every form denotes the same map:

| Family | Contract edits | Question | Port maps | Finite path | Z3 path |
|---|---|---|---|---|---|
| T | `1`, `pull_0`, `del_tide` | one port `q` | all expressions, or `rope` as a table | refuted | refuted |
| T | same | ports `q`, `bell` | all expressions | refuted | refuted |
| T | same | ports `q`, `bell` | `rope` as a table | **certified** | refuted |
| T | same | labels over `q`, `bell` | all expressions, or `rope` as a table | **certified** | **certified** |
| T | same | ports `q`, `bell`, or labels | `bell` as a table | **certified** | **certified** |
| T | plus `kill` | one port `q` | all expressions, or `rope` as a table | **certified** | **certified** |
| T | plus `kill` | ports `q`, `bell` | all expressions | **certified** | **certified** |
| T | plus `kill` | ports `q`, `bell` | `rope` as a table | **certified** | refuted |
| T | plus `kill` | labels over `q`, `bell` | all expressions, or `rope` as a table | **certified** | **certified** |
| C | `1`, `combo`, `del_tide` | ports `q`, `bell` | all expressions | refuted | refuted |
| C | same | ports `q`, `bell` | `rope` as a table | **certified** | **certified** |
| C | same | labels over `q`, `bell` | all expressions, or `rope` as a table | **certified** | **certified** |

Family G (two genuine factors, 16 variants) is `certified` everywhere today and must stay so. The families are defined in Task 5.

## File map

| File | Change | Task |
|---|---|---|
| `tests/fable_harness/test_validate_repo.py` | merge of draft PR #1 | 1 |
| `tests/fable_harness/test_normative_coverage.py` | link helper that decodes `%20` | 1 |
| `tests/fable_harness/test_track1_m1_ir_solver.py` | section 8 of the r5 test | 2 |
| `src/fable_harness/ir/organization.py` | reject unused relation entries | 3 |
| `tests/fable_harness/test_ir_edit_validation.py` | new | 3 |
| `src/fable_harness/kernel/finite_eval.py` | cap and deadline in the finite (F1) path; per-component edits; factor-aware answer closures | 4, 7 |
| `src/fable_harness/kernel/f1_portfolio.py` | pass the deadline | 4 |
| `tests/fable_harness/test_f1_finite_budget.py` | new | 4 |
| `tests/fable_harness/nc_factor_models.py` | new: the three model families | 5 |
| `tests/fable_harness/nc_reference.py` | new: brute-force reference for rule `NC-F` | 5 |
| `tests/fable_harness/test_nc_reference.py` | new | 5 |
| `src/fable_harness/kernel/f2_a_nc_nv.py` | Z3 evaluator obeys `NC-F`; later one shared driver | 6, 8 |
| `tests/fable_harness/test_nc_factor_rule.py` | new | 6, 7, 8 |
| `semantics/spec/03_verification_kernel_and_witness_spec.md`, `semantics/spec/01_cfs_strengthening_proposals.md` | rule `NC-F` in §4.3; pointer in `CFS-S01` | 6 |
| `tests/fable_harness/test_w4_kernel.py` | W4-01 compares the two organizations | 9 |
| `CHANGELOG.md`, `README.md` | record what changed | 10 |

`f2_a_nc_nv.py` has 4,535 lines and `eval_noncircular` about 1,500. This plan does not split the file: the closures share some thirty local variables, and Task 8 already removes the duplicated half.

---

### Task 1: Green suite, part 1: tests that assert the repository's state

**Files:**
- Modify: `tests/fable_harness/test_validate_repo.py` (by merge of `origin/claude/fix-validator-live-repo-tests`, commit `6732677`)
- Modify: `tests/fable_harness/test_normative_coverage.py:214-235`

**Interfaces:**
- Produces: `_resolve_doc_link(doc_path: Path, target: str) -> Path` in `test_normative_coverage.py`. Nothing later depends on it.

- [ ] **Step 1: See the three failures**

Run: `FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_validate_repo.py tests/fable_harness/test_normative_coverage.py -q`
Expected: 3 failed. Messages contain `assert 12 == 1`, `'0 errors; 1 warnings' in`, and `Broken relative link 'reports/Symbolic%20cognition%20across%20minds%20and%20machines.md' in README.md`.

- [ ] **Step 2: Merge the validator-test change (Decision 2)**

```bash
git fetch origin claude/fix-validator-live-repo-tests
git merge --no-ff FETCH_HEAD -m "Merge validator test fix: stop asserting the live repo's warning count" -m "<the two trailer lines>"
```
Expected: `1 file changed, 9 insertions(+), 14 deletions(-)`. The head of that branch is `6732677`; if `git rev-parse FETCH_HEAD` shows another commit, stop and report.

- [ ] **Step 3: Write the failing test for the link helper** (in `test_normative_coverage.py`)

```python
def test_resolve_doc_link_decodes_percent_escapes(tmp_path: Path) -> None:
    doc = tmp_path / "README.md"
    doc.write_text("x", encoding="utf-8")
    (tmp_path / "reports").mkdir()
    (tmp_path / "reports" / "A report with spaces.md").write_text("x", encoding="utf-8")
    assert _resolve_doc_link(doc, "reports/A%20report%20with%20spaces.md#top").exists()
    assert _resolve_doc_link(doc, "reports/A report with spaces.md").exists()
    assert not _resolve_doc_link(doc, "reports/Missing%20file.md").exists()
```

- [ ] **Step 4: Run it and see it fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_normative_coverage.py::test_resolve_doc_link_decodes_percent_escapes -q`
Expected: FAIL with `NameError: name '_resolve_doc_link' is not defined`.

- [ ] **Step 5: Implement `_resolve_doc_link(doc_path: Path, target: str) -> Path`**

Drop the `#fragment`, decode with `urllib.parse.unquote`, resolve against `doc_path.parent`. Use it in `test_docs_links_and_llm_attribution_hygiene` in place of the expression on line 232.

- [ ] **Step 6: Run the two files again**

Run: the command from Step 1.
Expected: 0 failed.

- [ ] **Step 7: Commit and push**

```bash
git add tests/fable_harness/test_normative_coverage.py
git commit -m "Harness tests: decode percent-escapes when checking README links"
git push -u origin claude/symbolic-cognition-literature-review-a8q2bq
```

### Task 2: Green suite, part 2: the deadline test that is a coin flip (L6-01, L8-01)

**Files:**
- Modify: `tests/fable_harness/test_track1_m1_ir_solver.py:3728-3747` (section 8 of `test_r5_qe_project_enum_and_module_deadline_compliance`)

**Interfaces:**
- Consumes: `roles_mod`, `projections_equal`, `monkeypatch` and `scale`, all already in scope in that test (sections 3 and 5 use them at `:3497-3526`).

- [ ] **Step 1: See the flake**

Run: `for i in $(seq 10); do FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest "tests/fable_harness/test_track1_m1_ir_solver.py::test_r5_qe_project_enum_and_module_deadline_compliance" -q -p no:cacheprovider 2>&1 | tail -1; done`
Expected: at least one line with `1 failed` (`DID NOT RAISE TimeoutError`). The call takes 55 to 70 ms against a 50 ms limit. If all ten pass on this machine, continue: the baseline run above recorded the failure.

- [ ] **Step 2: Replace lines 3743-3747** (from `t_bv = time.perf_counter()` to the last assert) with:

```python
    # Deterministic: a clock that advances 30 ms per read passes the 50 ms deadline at the
    # third read on any machine (measured: TimeoutError after 3 reads).
    step_state = {"t": 1000.0, "reads": 0}

    def _stepping_perf() -> float:
        step_state["reads"] += 1
        step_state["t"] += 0.030
        return step_state["t"]

    with monkeypatch.context() as mp:
        mp.setattr(roles_mod.time, "perf_counter", _stepping_perf)
        with pytest.raises(TimeoutError):
            projections_equal(co_bv10, ["u"], bv_chain, bv_chain, max_qf_proj_enum=0, timeout_ms=50)
    assert step_state["reads"] <= 6

    # Real clock: either outcome is correct; the call must stay bounded.
    t_bv = time.perf_counter()
    try:
        assert projections_equal(co_bv10, ["u"], bv_chain, bv_chain, max_qf_proj_enum=0, timeout_ms=50) is True
    except TimeoutError:
        pass
    assert (time.perf_counter() - t_bv) * 1000.0 < 500.0 * scale
```

- [ ] **Step 3: Run the loop from Step 1 again**

Expected: ten lines with `1 passed`.

- [ ] **Step 4: Run the full suite**

Expected: `0 failed`. From here on a red run means a real regression.

- [ ] **Step 5: Commit and push**

```bash
git add tests/fable_harness/test_track1_m1_ir_solver.py
git commit -m "r5 deadline test: deterministic stepping clock for section 8 (audit L6-01, L8-01)"
git push
```

### Task 3: Reject relation entries the kernel would ignore (L5-01)

**Files:**
- Create: `tests/fable_harness/test_ir_edit_validation.py`
- Modify: `src/fable_harness/ir/organization.py:416-448` (the relations loop of `OrganizationIR._validate_structure`)

**Interfaces:**
- Produces: a `CFSIRError` (possibly wrapped in pydantic's `ValidationError`, as for the other structural errors) with `comp_id`, `edit_id` and `boundary_id` set, raised when a `RelationEntry(comp_id=j, edit_id=a, ...)` has `a != identity_edit` and `j not in repl(a)`. Nothing later depends on it.

Scope note. Spec 02 §2.4 also says a `rel_replace` edit needs `len(repl) >= 1`. A probe of the whole suite found three witness models (`E_obs_table`, `E_rev_on_prod`, `E_fibre_drop`) that use a `rel_replace` edit with empty `repl` and no relation entries on purpose, to say "the model ignores this edit". This task leaves that form valid and pins it with a test. Whether to forbid it goes to the decision brief. The same probe found no unused relation entry in any model the suite compiles, so this task should break no existing test.

- [ ] **Step 1: Write the failing tests**

Model for all tests: Bool ports `x`, `y`; components `cx` (footprint `[x]`, baseline `FullRel`) and `cxy` (footprint `[x, y]`, baseline `x == y`); boundary `b0`; identity edit `"1"`. Helpers local to this file:

```python
def _org(*, edits: list[EditDecl], relations: list[RelationEntry]) -> OrganizationIR   # adds the identity edit and the two baseline relations
def _rel_replace(edit_id: str, *, repl: list[str]) -> EditDecl
def _port_set(edit_id: str, *, port: str, comp: str, value: bool) -> EditDecl           # repl == [comp]
def _entry(comp: str, edit: str, spec: RelationSpec) -> RelationEntry                   # boundary b0
def _x_neq_y() -> ExtRel                                                                 # rows (F,T), (T,F)
def _x_is(value: bool) -> ExtRel                                                         # one row over [x]
def _structural_error(build: Callable[[], OrganizationIR]) -> CFSIRError                # the error, raised directly or wrapped in ValidationError (pattern: test_ir_and_algebra.py:280-289)
```

```python
def test_relation_entry_for_component_outside_repl_is_rejected() -> None:
    # audit repro L5/repro_dead_rel.py: a new relation for cxy under edit "m", repl left empty
    err = _structural_error(lambda: _org(
        edits=[_rel_replace("m", repl=[])],
        relations=[_entry("cxy", "m", _x_neq_y())]))
    assert (err.comp_id, err.edit_id, err.boundary_id) == ("cxy", "m", "b0")

def test_relation_entry_inside_repl_is_accepted_and_used() -> None:
    co = validate_static_and_algebra(_org(
        edits=[_rel_replace("m", repl=["cxy"])],
        relations=[_entry("cxy", "m", _x_neq_y())]))
    assert co.get_effective_rel_spec("cxy", "m", "b0") != co.get_effective_rel_spec("cxy", "1", "b0")

def test_port_set_edit_with_entry_for_another_component_is_rejected() -> None:
    err = _structural_error(lambda: _org(
        edits=[_port_set("set_x", port="x", comp="cx", value=True)],
        relations=[_entry("cx", "set_x", _x_is(True)), _entry("cxy", "set_x", _x_neq_y())]))
    assert (err.comp_id, err.edit_id) == ("cxy", "set_x")

def test_noop_rel_replace_without_entries_stays_valid() -> None:
    co = validate_static_and_algebra(_org(edits=[_rel_replace("ignored", repl=[])], relations=[]))
    assert co.get_effective_rel_spec("cxy", "ignored", "b0") == co.get_effective_rel_spec("cxy", "1", "b0")
```

- [ ] **Step 2: Run them and see two fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_ir_edit_validation.py -q`
Expected: the first and third tests FAIL with `DID NOT RAISE`; the other two pass.

- [ ] **Step 3: Add the check to the relations loop**

After the three unknown-id checks: when `rel.edit_id != self.identity_edit` and `rel.comp_id not in edit_map[rel.edit_id].repl`, raise `CFSIRError` naming the component, the edit and the edit's `repl`, with the three id keywords set.

- [ ] **Step 4: Run the new file, then the full suite**

Expected: 4 passed; full suite `0 failed`. If an existing test now fails, the model it builds has an entry the kernel was ignoring: stop and report which one.

- [ ] **Step 5: Commit and push**

```bash
git add src/fable_harness/ir/organization.py tests/fable_harness/test_ir_edit_validation.py
git commit -m "CFS-IR: reject relation entries outside the edit's repl (audit L5-01)"
git push
```

### Task 4: The finite (F1) fast path respects the budget (L7-03)

**Files:**
- Create: `tests/fable_harness/test_f1_finite_budget.py`
- Modify: `src/fable_harness/kernel/finite_eval.py:600-670` (`try_finite_verify_f1_portfolio`)
- Modify: `src/fable_harness/kernel/f1_portfolio.py:2038-2050` (the call)

**Interfaces:**
- Produces: `finite_eval.FINITE_F1_MAX_SUBSETS: int = 4096`.
- Produces: `try_finite_verify_f1_portfolio(co_d, co_e, transport, gamma_list, sub_bg_list, pairs_list, tau_map, sig_map, clusters, cfs_semantics_mode, caps, *, deadline: float | None = None)`, same return type. It returns `None` (the caller goes on to the Z3 stages) when `len(pairs_list) * sum(2**len(c) - 1 for c in clusters) > FINITE_F1_MAX_SUBSETS`, and when `time.perf_counter() >= deadline` before a subset check.

The fast path is an optimisation outside the spec's four stages, so it must never produce a verdict the four stages would not: on either limit it steps aside and returns `None`. It does not emit `timeout` itself.

- [ ] **Step 1: Write the failing tests**

Helper local to this file, `_shared_port_models(n: int) -> tuple[CompiledOrg, CompiledOrg, TransportIR, list[str]]`: the model of `semantics/audit/05_repro/budget_fast.py` (`n` components `j0..`/`k0..` with `FullRel` over one shared port, `u0` in `D` and `w0` in `E`, one identity edit); returns `(co_d, co_e, transport, gamma)` with `gamma = ["k0", ..., f"k{n-1}"]`.

```python
CAPS = KernelResourceCaps(per_call_timeout_ms=200, per_loop_timeout_ms=500)
Z3_STAGES = ["stage1_folded_forward", "stage2_clusters", "stage3_bfs_le2", "stage4_finite_mbqi"]

def test_large_cluster_skips_finite_enumeration() -> None:
    co_d, co_e, t, gamma = _shared_port_models(16)
    v = verify_f1_portfolio(co_d, co_e, t, gamma, [("1", "b0")], caps=CAPS)
    details = json.loads(v.details_json)
    assert v.status == "certified"
    assert details["stages_used"] == Z3_STAGES
    assert details["subsets_checked"] == 136          # 65,535 and about 7 s before the fix

@pytest.mark.parametrize("n, stages, subsets", [(12, ["stage0_finite_rel_join"], 4095), (13, Z3_STAGES, 91)])
def test_verdict_is_the_same_on_both_sides_of_the_cap(n: int, stages: list[str], subsets: int) -> None:
    co_d, co_e, t, gamma = _shared_port_models(n)
    v = verify_f1_portfolio(co_d, co_e, t, gamma, [("1", "b0")], caps=CAPS)
    details = json.loads(v.details_json)
    assert (v.status, details["stages_used"], details["subsets_checked"]) == ("certified", stages, subsets)

def test_finite_enumeration_stops_at_the_deadline(monkeypatch: pytest.MonkeyPatch) -> None:
    co_d, co_e, t, gamma = _shared_port_models(8)      # 255 subsets, under the cap
    clock = {"t": 0.0}
    def _stepping() -> float:
        clock["t"] += 0.010
        return clock["t"]
    monkeypatch.setattr(fin_mod.time, "perf_counter", _stepping)
    res = fin_mod.try_finite_verify_f1_portfolio(
        co_d, co_e, t, gamma, [], [("1", "b0")], {"1": "1"}, {"b0": "b0"}, [gamma],
        "strengthened_v1", KernelResourceCaps(), deadline=0.050)
    assert res is None
```

- [ ] **Step 2: Run them and see them fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_f1_finite_budget.py -q`
Expected: the first test fails after about 7 s on `stages_used` (`['stage0_finite_rel_join']`); the `n=13` case fails the same way after about 1 s; the `n=12` case passes; the deadline test fails with `AttributeError` (`finite_eval` does not import `time` yet).

- [ ] **Step 3: Implement the cap and the deadline in `try_finite_verify_f1_portfolio`; pass `deadline=time.perf_counter() + active_caps.per_loop_timeout_ms / 1000.0` at `f1_portfolio.py:2038`**

The cap is checked once, before the loop. The deadline is checked with `time.perf_counter()` before each call of `try_finite_f1_single_subset`. Like each Z3 stage, the finite stage gets one loop budget of its own.

- [ ] **Step 4: Run the new file, then the full suite**

Expected: 4 passed in under 5 s; full suite `0 failed`.

- [ ] **Step 5: Commit and push**

```bash
git add src/fable_harness/kernel/finite_eval.py src/fable_harness/kernel/f1_portfolio.py tests/fable_harness/test_f1_finite_budget.py
git commit -m "Finite (F1) fast path: enumeration cap and deadline, fall back to the Z3 stages (audit L7-03)"
git push
```

### Task 5: Model families and a brute-force reference for rule `NC-F`

Depends on Decision 1.

**Files:**
- Create: `tests/fable_harness/nc_factor_models.py`
- Create: `tests/fable_harness/nc_reference.py`
- Create: `tests/fable_harness/test_nc_reference.py`

**Interfaces:**
- Produces, in `nc_factor_models.py`:

```python
@dataclass(frozen=True)
class NcCase:
    name: str
    d: OrganizationIR
    e: OrganizationIR
    question: QuestionIR
    cand: CandidateAccountIR
    expected: tuple[str, str | None]              # (status, failed_clause)
    expected_factor: tuple[list[str], list[str]]  # (factor_comps, clamping_comps); ([], []) when certified

def tide_bell_case(*, query: str, pi_form: str, kill: bool) -> NcCase        # family T
def empty_baseline_case() -> NcCase                                          # T-empty
def source_tide_bell_case(*, query: str, pi_form: str) -> NcCase             # family C
def two_genuine_case(*, edits: str, query: str, pi_form: str) -> NcCase      # family G
def all_fixed_cases() -> list[NcCase]                                        # 27 cases
def random_case(seed: int) -> NcCase                                         # expected fields unused
def compiled(case: NcCase) -> tuple[CompiledOrg, CompiledOrg]                # validate_static_and_algebra on case.d and case.e
```

- Produces, in `nc_reference.py`: `reference_noncircular(case: NcCase) -> tuple[str, str | None, list[str], list[str]]` returning `(status, failed_clause, factor_comps, clamping_comps)`. It may import `fable_harness.ir` and may call `validate_static_and_algebra(...)` and `CompiledOrg.get_effective_rel_spec(comp, edit, boundary)` to learn which relation an edit gives a component. It must not import `fable_harness.kernel.finite_eval` or `fable_harness.kernel.f2_a_nc_nv`.

**The families.** All ports are `IntRangeSort(lo=0, hi=1)`; one boundary `b0`; `D` uses component prefix `j_`, `E` uses `k_`; `τ`, `σ` and `λ` map each name to its counterpart; `active_gamma` is every `E` component; no background; `boundary_ans_ports_e=[]`; mode `strengthened_v1`; contract is every edit at `b0`. Port maps are `ExprVar` of the same-named port unless stated. `query`: `"single"` is `QProd(target_ports=["q"])`; `"plain"` is `QProd` over the two answer ports (`q`, `bell` in T and C; `y1`, `y2` in G); `"label"` is the same with `partition_map` giving each value pair its own label (as in Case D, `test_track1_m3_f2_nc_queries.py:750-756`). `pi_form`: `"expr"`; `"vmap_aux"` writes the map of the helper port (`rope` in T and C, `u1` in G) as the value table `0->0, 1->1`; `"vmap_queried"` writes the map of `bell` that way.

| Family | Ports | Components (baseline rows) | Edits besides `1` | Expected |
|---|---|---|---|---|
| T | `q, d, rope, bell` | `tide(q,d)`: `(1,0),(1,1)`; `rope(rope)`: `(1)`; `bell(rope,bell)`: `(0,0),(1,1)` | `pull_0`: port-set `rope := 0` on `rope`; `del_tide`: delete `tide`; with `kill=True` also `kill`: `rel_replace` on `bell` with no rows | `("refuted", "NC-2b")`, factor `["k_tide"]`, clamps `["k_tide"]` |
| T-empty | as T | `D` as T. In `E`, `bell(rope,bell)`: `(0,0)` only, which contradicts `rope = 1`, so `E`'s own baseline solution set is empty. Query `plain`, `pi_form="expr"` | `pull_0`, `del_tide` | `("refuted", "NC-2b")`, factor `["k_tide"]`, clamps `[]` (the current kernel says `NC-3` with clamps `["k_tide"]`) |
| C | `q, d, rope, bell` | `d(d)`: `(1)`; `tide(q,d)`: `(1,0),(1,1)`; `rope(rope)`: `(1)`; `bell(rope,bell)`: `(0,0),(1,1)` | `combo`: `rel_replace` on `d` and `rope` giving `d = 0` and `rope = 0`; `del_tide` | `("refuted", "NC-2b")`, factor `["k_d", "k_tide"]`, clamps `["k_tide"]` |
| G | `u1, y1, u2, y2` | `1u(u1)`: `(0)`; `1y(u1,y1)`: `(0,0),(1,1)`; `2u(u2)`: `(0)`; `2y(u2,y2)`: `(0,0),(1,1)` | `edits="sep"`: port-sets `u1 := 1` on `1u` and `u2 := 1` on `2u`; `edits="joint"`: one `rel_replace` on `1u` and `2u` giving both `1` | `("certified", None)` |

`all_fixed_cases()`: T with `query` in `single, plain, label`, `pi_form` in `expr, vmap_aux`, `kill` in `False, True` (12); T with `pi_form="vmap_queried"`, `query` in `plain, label`, `kill=False` (2); T-empty (1); C with `query` in `plain, label`, `pi_form` in `expr, vmap_aux` (4); G with `edits` in `sep, joint`, `query` in `plain, label`, `pi_form` in `expr, vmap_aux` (8). The audit scripts `nc_shield3.py`, `v7/nc_both2.py` and Case D are worked examples of T, C and G.

`random_case(seed)`: with `random.Random(seed)`, pick the family (T, C or G) and its keyword arguments, then replace the baseline rows of each two-port component (`tide`, `bell`, `1y`, `2y`) by a random non-empty subset of the four possible rows. For even seeds `D` and `E` get the same rows; for odd seeds they are drawn independently, so the model can disagree with the target and either baseline can be empty.

**The reference algorithm** (this is rule `NC-F` plus the unchanged clauses of §4.3, on finite domains by enumeration):

1. `E_comps` is `active_gamma + subnetwork_background + assembly_background`. `rows(k, e, b)` are the rows of the relation `get_effective_rel_spec(k, e, b)` gives.
2. `sol(edit_of, b, comps, ports)`: every assignment to `ports` (product of domains) that satisfies `rows(k, edit_of[k], b)` for each `k` in `comps`.
3. `answer(S, ports)`: let `P` be the set of `D` assignments `z` with `π(z)` defined on `ports` and `π(z)` in `S`. `unmapped` is true when some member of `S` equals `π(z)` for no `z`. The result is `(unmapped, frozenset(ψ(z) for z in P))`, where `ψ(z)` is the tuple of target-port values, or its label when the query has a `partition_map` (rows without a label are dropped).
4. `v_q_e`: the `E` ports whose port map reads a target port of the query. If it is empty: return `refuted`, `NC-1`. `D_answer` is `frozenset(ψ(z) for z in Sol_D(1, b0))`.
5. Query factors: connected components of the port-incidence graph over `E_comps` that contain a port of `v_q_e`, in order of their first component in `E_comps`. A port of `v_q_e` in no component is a factor without components, placed after the others.
6. For each factor `i` with components `net_i`, ports `ports_i`, queried ports `vq_i`, `gamma_i = sorted(net_i ∩ active_gamma)`, `outside_i = E_comps − net_i`, in order:
   1. `gamma_i` empty: return `refuted`, `NC-1`.
   2. `vq_i ∩ boundary_ans_ports_e` not empty: return `refuted`, `NC-2a`.
   3. `clamps_i`: the `k` in `gamma_i` for which `answer(sol(all at τ(1), σ(b0), {k} ∪ bg(k) ∪ outside_i, their ports ∪ v_q_e), ...) == (False, D_answer)`, where `bg(k)` is the `subnetwork_background` components sharing a port with `k`.
   4. `ports_i − vq_i` empty: return `refuted`, `NC-2b`.
   5. No port `p` in `ports_i − vq_i` takes two different values over the union, for `(a, b)` in the contract, of `sol(all at τ(a), σ(b), E_comps, all ports)`: return `refuted`, `NC-2b`.
   6. For `(a, b)` in the contract with `a != 1` and `(1, b)` in the contract, where `a` is a port-set on a non-queried `D` port: if `repl(τ(a)) ∩ net_i` is not empty, every component in it has its footprint inside `vq_i`, and `τ(a)` sets no port outside `vq_i`: return `refuted`, `NC-2b`.
   7. For `(a, b)` in the contract with `a != 1`, `(1, b)` in the contract, `a` setting no queried `D` port and `τ(a)` setting no port of `vq_i`: let `edit_of[k] = τ(a)` for `k` in `net_i` and `τ(1)` otherwise. If `answer(sol(edit_of, σ(b), E_comps, all ports))` differs from `answer(sol(all at τ(1), σ(b), E_comps, all ports))`: let `repl_q = repl(τ(a)) ∩ gamma_i`; the pair is clamp-only when `repl_q` is not empty, `repl_q ⊆ clamps_i` and `τ(a)` sets no port outside `vq_i`; if it is not clamp-only, record `variation`; if `repl_q` is not empty, record `nc3`.
   8. No `variation`: return `refuted`, `NC-2b`. No `nc3`: return `refuted`, `NC-3`.
7. Return `certified`.

Refutations carry `gamma_i` and `clamps_i`. For `NC-1` both lists are empty; for `NC-2a` the clamp list is empty (the kernel has not computed it at that point).

- [ ] **Step 1: Write the failing test**

```python
@pytest.mark.parametrize("case", all_fixed_cases(), ids=lambda c: c.name)
def test_reference_matches_hand_derived_verdicts(case: NcCase) -> None:
    status, clause, factor, clamps = reference_noncircular(case)
    assert (status, clause) == case.expected
    assert (factor, clamps) == case.expected_factor

def test_fixed_cases_are_the_planned_27() -> None:
    cases = all_fixed_cases()
    assert len(cases) == 27 and len({c.name for c in cases}) == 27
    assert sum(c.expected[0] == "certified" for c in cases) == 8

def test_reference_does_not_use_the_kernel_evaluators() -> None:
    src = Path(nc_reference.__file__).read_text(encoding="utf-8")
    assert "finite_eval" not in src and "f2_a_nc_nv" not in src
```

- [ ] **Step 2: Run it and see it fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_nc_reference.py -q`
Expected: collection error, `ModuleNotFoundError: No module named 'tests.fable_harness.nc_factor_models'`.

- [ ] **Step 3: Write `nc_factor_models.py` and `nc_reference.py`** as specified above.

- [ ] **Step 4: Run the test**

Expected: 29 passed. If the reference disagrees with a hand-derived verdict, stop and report the case: either the table above or the rule is wrong, and that is the owner's call.

- [ ] **Step 5: Commit and push**

```bash
git add tests/fable_harness/nc_factor_models.py tests/fable_harness/nc_reference.py tests/fable_harness/test_nc_reference.py
git commit -m "NC++ tests: model families and brute-force reference for the factor rule"
git push
```

### Task 6: The Z3 evaluator obeys rule `NC-F`; the rule enters the spec

**Files:**
- Create: `tests/fable_harness/test_nc_factor_rule.py`
- Modify: `src/fable_harness/kernel/f2_a_nc_nv.py`, inside `eval_noncircular`: `_sol_e` (`:2680`), `_clamp_check_z3` (`:2879`), `_eval_general_e_pair_scalar_or_unmap` (`:3091`), `_pair_ans_eq_z3` (`:3184`), the calls in `_run_nc_pp` (`:3348`, `:3506`) and in the Z3 `strict_baseline` block (`:4006`), and the filter at `:3491-3496`
- Modify: `semantics/spec/03_verification_kernel_and_witness_spec.md` §4.3; `semantics/spec/01_cfs_strengthening_proposals.md` (`CFS-S01`)

**Interfaces:**
- Consumes: `all_fixed_cases()`, `two_genuine_case`, `NcCase`, `compiled` (Task 5).
- Produces (closures of `eval_noncircular`; `factor_comps=None` means the edit applies to every component, which is what `strict_baseline` passes):

```python
def _sol_e(env, dom, ta: str, sb: str, factor_comps: frozenset[str] | None = None) -> z3.BoolRef
def _clamp_check_z3(k: str, v_q_i: Sequence[str], factor_comps: frozenset[str], cur_caps) -> tuple[bool | None, bool, float]
def _eval_general_e_pair_scalar_or_unmap(ta: str, sb: str, factor_comps: frozenset[str] | None, cur_caps) -> tuple[bool, Any] | None
def _pair_ans_eq_z3(ta: str, t1: str, sb: str, proj_ports: Sequence[str], factor_comps: frozenset[str] | None, cur_caps) -> tuple[bool | None, bool, float]
```

- Produces, in `test_nc_factor_rule.py`: `kernel_verdict(case: NcCase) -> tuple[str, str | None, list[str], list[str]]` (calls `eval_noncircular` on the compiled case and reads `status`, `details["failed_clause"]`, and the defect's `factor_comps` and `clamping_comps`) and `force_z3(monkeypatch) -> None` (sets `f2_mod.try_finite_eval_noncircular_answers` to return `None`). Task 7 uses both.

What changes in the evaluator:
- Wherever a pair answer is built for a factor, each component's relation is compiled under `ta` if the component is in `factor_comps` (or `factor_comps is None`), else under `tau_1`. This applies to the one-to-one fast path (through `_sol_e`), the set-valued bridged branch, the scalar branch, and the `QObs` step scope. Cache keys gain `factor_comps`.
- The clamp check evaluates `{k} ∪ bg(k) ∪ (e_comps_all − factor_comps)` under `tau_1`, over those components' ports and `v_q_e`, and compares with the whole baseline answer of `D`. The one-to-one fast path may be used only when every one of those ports and `v_q_e` is a one-to-one `ExprVar` image; it then compares the projection on `v_q_e` with `_get_1to1_d_factor_ans(v_q_e, ...)`.
- The auxiliary-port clause keeps using the unrestricted solution set.
- The `touches_factor_i` filter in `_run_nc_pp` is deleted: the restricted edit makes it unnecessary. The finite driver and its filter are not touched in this task, so until Task 7 the default path still gives the old verdicts wherever the finite evaluator answers.
- The clamp check now joins more components than before. The `[PASS]` lines of the W1 to W5 timing report in the full run show whether that costs time.

- [ ] **Step 1: Write the failing tests**

```python
@pytest.mark.parametrize("case", all_fixed_cases(), ids=lambda c: c.name)
def test_z3_evaluator_matches_expected(case: NcCase, monkeypatch: pytest.MonkeyPatch) -> None:
    force_z3(monkeypatch)
    status, clause, factor, clamps = kernel_verdict(case)
    assert (status, clause) == case.expected
    assert (factor, clamps) == case.expected_factor

@pytest.mark.parametrize("path", ["z3", "default"])
def test_two_factor_check_times_out_cleanly(path: str, monkeypatch: pytest.MonkeyPatch) -> None:
    if path == "z3":
        force_z3(monkeypatch)
    case = two_genuine_case(edits="sep", query="label", pi_form="vmap_aux")
    co_d, co_e = compiled(case)
    stages: list[str] = []
    for step in (0.01, 0.05, 0.25, 1.0):          # seconds added per clock read; the loop budget is 0.5 s
        clock = {"t": 0.0}
        def _stepping() -> float:
            clock["t"] += step
            return clock["t"]
        with monkeypatch.context() as mp:
            mp.setattr(f2_mod.time, "perf_counter", _stepping)
            v = eval_noncircular(co_d, co_e, case.question, case.cand,
                                 caps=KernelResourceCaps(per_call_timeout_ms=200, per_loop_timeout_ms=500))
        assert v.status in ("certified", "timeout")          # the account is genuine: never "refuted"
        if v.status == "timeout":
            assert v.counterexample.kind == "timeout_diagnostic"
            stages.append(v.counterexample.stage)
    assert stages[-1] == "find_queried_e_ports"              # step 1.0: budget gone before the factor loop
    assert any(s.startswith("nc_") for s in stages)          # a smaller step: budget gone inside the factor loop
```

- [ ] **Step 2: Run them and see them fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_nc_factor_rule.py -q`
Expected: at least these 13 cases of `test_z3_evaluator_matches_expected` fail. Twelve report `certified` where `refuted` is expected: T `label` without `kill` (2 forms); T with `kill`: `single` (2), `plain`/`expr`, `label` (2); T `vmap_queried` (2); C `plain`/`vmap_aux` and `label` (2). The thirteenth, T-empty, reports clause `NC-3`. The eight family-G cases pass. Both timeout tests pass already; they pin present behaviour (measured: `nc_clamp_check` or `nc_aux_variation` at step 0.05, `find_queried_e_ports` at step 1.0).

- [ ] **Step 3: Implement the evaluator changes listed above**

- [ ] **Step 4: Run the new file, then the full suite**

Expected: 29 passed. Full suite: `0 failed`. The probe of 2026-12-08 predicts that no existing test changes. If one does, stop and report it with the model; do not edit the test.

- [ ] **Step 5: Amend the spec**

In spec 03 §4.3, after the sentence that introduces the subquery factors, insert a paragraph headed **Factor attribution rule (`NC-F`)** with the four definitions from Decision 1 (query factor, factor-restricted edit, answer change, restating component), the sentence that defines "independent query factor" as a query factor in this sense, the limit about models that fail (A) at the baseline, and a line giving the amendment date and the date on which the owner approved Decision 1. In clause 3 and clause 4 replace "$\operatorname{Ans}_{E|\Gamma, i}(\tau(a), \sigma(b))$" by "$\operatorname{Ans}_{E|\Gamma, i}(\tau(a), \sigma(b))$ as defined by `NC-F`". In spec 01, at the end of the `CFS-S01` amended wording, add: "Factor answers and the meaning of 'independent query factor' are fixed by rule `NC-F` in spec 03 §4.3."

Run: `python3 scripts/validate_repo.py --require-pandoc`
Expected: `0 errors`.

- [ ] **Step 6: Commit and push**

```bash
git add src/fable_harness/kernel/f2_a_nc_nv.py tests/fable_harness/test_nc_factor_rule.py semantics/spec/03_verification_kernel_and_witness_spec.md semantics/spec/01_cfs_strengthening_proposals.md
git commit -m "NC++: Z3 evaluator applies edits one factor at a time; rule NC-F in spec 03 (audit L7-01 ext., L7-02, L4-12)"
git push
```

### Task 7: The finite evaluator obeys rule `NC-F`; the three implementations agree

**Files:**
- Modify: `src/fable_harness/kernel/finite_eval.py`: `finite_sol_subnetwork` (`:222`), `finite_proj_set` (`:314`), and `_clamp_eq`, `_eval_pair_state`, `_pair_ans_eq` inside `try_finite_eval_noncircular_answers` (`:1552-1616`)
- Modify: `src/fable_harness/kernel/f2_a_nc_nv.py`: the calls in `_run_nc_pp_finite` (`:3606-3874`) and in the finite `strict_baseline` block (`:3921`), and the filter at `:3791-3796`, which is deleted
- Modify: `tests/fable_harness/test_nc_factor_rule.py`

**Interfaces:**
- Consumes: `kernel_verdict`, `force_z3`, `all_fixed_cases`, `random_case`, `reference_noncircular`.
- Produces:

```python
def finite_sol_subnetwork(co, comps, port_list, edit_id, bnd_id, max_rows=1024, *, edit_by_comp: Mapping[str, str] | None = None)
def finite_proj_set(co, comps, sub_ports, proj_ports, edit_id, bnd_id, max_rows=1024, *, edit_by_comp: Mapping[str, str] | None = None)
# closures returned by try_finite_eval_noncircular_answers:
_clamp_eq(k: str, v_q_i: Sequence[str], factor_comps: frozenset[str]) -> bool | None
_pair_ans_eq(ta: str, t1: str, sb: str, v_q_i: Sequence[str], factor_comps: frozenset[str] | None) -> bool | None
```

`edit_by_comp` names the edit for the listed components; the others use `edit_id`. It is part of the solution cache key. The closures follow the same two rules as Task 6 (restricted edit for pairs; `{k} ∪ bg(k) ∪ outside` for the clamp check, fast path only when every port involved is one-to-one). `_run_nc_pp_finite` passes `frozenset(comp_net_i)`; the finite `strict_baseline` block passes `None`.

- [ ] **Step 1: Write the failing tests** (append to `test_nc_factor_rule.py`)

```python
@pytest.mark.parametrize("case", all_fixed_cases(), ids=lambda c: c.name)
def test_default_path_matches_expected_and_uses_finite_tables(case: NcCase, monkeypatch: pytest.MonkeyPatch) -> None:
    calls = spy_finite_closures(monkeypatch)      # counts closure calls and None results
    status, clause, factor, clamps = kernel_verdict(case)
    assert (status, clause) == case.expected
    assert (factor, clamps) == case.expected_factor
    assert calls["none_results"] == 0            # the finite evaluator answered everything it was asked

@pytest.mark.parametrize("seed", range(40))
def test_reference_finite_and_z3_agree_on_random_models(seed: int, monkeypatch: pytest.MonkeyPatch) -> None:
    case = random_case(seed)
    ref = reference_noncircular(case)
    fin = kernel_verdict(case)
    with monkeypatch.context() as mp:
        force_z3(mp)
        z3v = kernel_verdict(case)
    assert fin == z3v == ref
```

`spy_finite_closures(monkeypatch) -> dict[str, int]` wraps `f2_mod.try_finite_eval_noncircular_answers` so that the two closures it returns count their calls and their `None` results.

- [ ] **Step 2: Run them and see them fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_nc_factor_rule.py -q`
Expected: the Task 6 tests pass. At least these 15 cases of the default-path test fail: T without `kill`: `plain`/`vmap_aux` and `label` (2); T with `kill` (6); T `vmap_queried` (2); T-empty; C `plain`/`vmap_aux` and `label` (2). Some random seeds fail with `fin != z3v`.

- [ ] **Step 3: Implement `edit_by_comp` and the closure changes; delete the filter in `_run_nc_pp_finite`**

- [ ] **Step 4: Run the new file, then the full suite**

Expected: 96 passed (29 from Task 6, 27 default-path, 40 random). Full suite `0 failed`. If a random seed shows the reference disagreeing with an evaluator, stop and report the seed and the three verdicts: the cause is a defect in the kernel, a defect in the reference, or a case the rule does not settle, and the last two are the owner's call.

- [ ] **Step 5: Commit and push**

```bash
git add src/fable_harness/kernel/finite_eval.py src/fable_harness/kernel/f2_a_nc_nv.py tests/fable_harness/test_nc_factor_rule.py
git commit -m "NC++: finite evaluator applies edits one factor at a time; reference, finite and Z3 agree (audit L7-01)"
git push
```

### Task 8: One non-circularity driver for both evaluators (L7-09)

A refactor: no verdict, clause, reason text or timeout stage changes.

**Files:**
- Modify: `src/fable_harness/kernel/f2_a_nc_nv.py`: `_run_nc_pp` (`:3282-3579`), `_run_nc_pp_finite` (`:3606-3874`), the two `strict_baseline` blocks (`:3881-3962`, `:3967-4049`) and the dispatch between them
- Modify: `tests/fable_harness/test_nc_factor_rule.py`

**Interfaces:**
- Consumes: the closures of Tasks 6 and 7.
- Produces (module level in `f2_a_nc_nv.py`):

```python
class _NcOracleDeclined(Exception):
    """The finite evaluator cannot answer this probe; the caller reruns the check with Z3."""

_NcProbe = tuple[bool | None, bool, float]    # (answer, or None on timeout; throttled_by_loop; limit_ms)

@dataclass(frozen=True)
class _NcOracle:
    name: str                                 # "finite" or "z3"
    clamp_eq: Callable[[str, Sequence[str], frozenset[str], KernelResourceCaps], _NcProbe]
    aux_varies: Callable[[str, KernelResourceCaps], _NcProbe]
    pair_ans_eq: Callable[[str, str, str, Sequence[str], frozenset[str] | None, KernelResourceCaps], _NcProbe]
```

- Produces (closures of `eval_noncircular`): `_run_nc_pp(oracle: _NcOracle) -> VerdictEnvelope` and `_run_nc_strict(oracle: _NcOracle) -> VerdictEnvelope`. `_run_nc_strict` calls `_run_nc_pp(oracle)` for its warning, as both strict blocks do today. The finite oracle raises `_NcOracleDeclined` where the old finite code returned `None` or set `fin_fallback`. Dispatch: try the finite oracle when `try_finite_eval_noncircular_answers` returned closures, and on `_NcOracleDeclined` run the same driver from the start with the Z3 oracle, which is what the present fall-through does.

- [ ] **Step 1: Write the failing test** (append to `test_nc_factor_rule.py`)

```python
@pytest.mark.parametrize("text", [
    "lacks answer variation outside standalone",
    "remain constant across all contract pairs in C",
    "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK",
])
def test_each_refutation_is_produced_in_one_place(text: str) -> None:
    src = Path(f2_mod.__file__).read_text(encoding="utf-8")
    assert src.count(text) == 1               # 2 before: once per copied driver
```

- [ ] **Step 2: Run it and see it fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_nc_factor_rule.py -q -k one_place`
Expected: 3 failed, each `assert 2 == 1`.

- [ ] **Step 3: Introduce `_NcOracle`, build the two oracles from the existing closures, merge the two strengthened drivers into `_run_nc_pp(oracle)` and the two strict blocks into `_run_nc_strict(oracle)`, delete the copies**

- [ ] **Step 4: Run the new file, then the full suite twice**

Expected: 99 passed; full suite `0 failed` both times, with every `[PASS]` line of the W1 to W5 timing report still present (the SLA checks guard against a slowdown).

- [ ] **Step 5: Commit and push**

```bash
git add src/fable_harness/kernel/f2_a_nc_nv.py tests/fable_harness/test_nc_factor_rule.py
git commit -m "NC++: one driver parameterised by the answer oracle (audit L7-09)"
git push
```

### Task 9: W4-01 compares the two organizations it is about (L8-04)

**Files:**
- Modify: `tests/fable_harness/test_w4_kernel.py:51-65`

**Interfaces:**
- Produces, in `test_w4_kernel.py`: `_io_table(co: CompiledOrg) -> dict[tuple[bool, bool], frozenset[bool]]`: for each `(x1, x2)`, the set of `y` values that `co.sol_formula("1", "b0")` admits (one solver per input and output value, `co.eq_port_val` constraints, as lines 67-71 already do for the intervention half).
- Produces, in `test_w4_kernel.py`: `_with_baseline_relation(org: OrganizationIR, *, comp: str, spec: RelationSpec) -> OrganizationIR` (a validated copy with that component's entry for edit `"1"` replaced) and `_u1_is_not_x1() -> SymFiniteRel` (the relation `u1 == not x1`, built with `ExprBuilder` as the builder at `m2_witness_builders.py:1758-1760` builds `u1 == x1`).

- [ ] **Step 1: Write the failing tests**

```python
EXPECTED_OR_TABLE = {(False, False): frozenset({False}), (False, True): frozenset({True}),
                     (True, False): frozenset({True}), (True, True): frozenset({True})}

def test_w4_01_io_tables_come_from_both_organizations() -> None:
    d_par, d_pri = build_deriv9_par_vs_pri_or()
    assert _io_table(validate_static_and_algebra(d_par)) == EXPECTED_OR_TABLE
    assert _io_table(validate_static_and_algebra(d_pri)) == EXPECTED_OR_TABLE

def test_w4_01_io_table_detects_a_mutant() -> None:
    _, d_pri = build_deriv9_par_vs_pri_or()
    mutant = _with_baseline_relation(d_pri, comp="cu1", spec=_u1_is_not_x1())   # audit mutant: y becomes NOT x1
    assert _io_table(validate_static_and_algebra(mutant)) != EXPECTED_OR_TABLE
```

- [ ] **Step 2: Run them and see them fail**

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_w4_kernel.py -q -k io_table`
Expected: 2 failed with `NameError: name '_io_table' is not defined`.

- [ ] **Step 3: Implement `_io_table`, `_with_baseline_relation` and `_u1_is_not_x1`; in `test_w4_01_derivation9_parallel_vs_priority_or_wiring` replace the self-comparison at lines 59-65 with `assert _io_table(co_par) == _io_table(co_pri) == EXPECTED_OR_TABLE`**

- [ ] **Step 4: Run the file**

Expected: all tests in `test_w4_kernel.py` pass, including the `check_sla("W4-01", ...)` limit.

- [ ] **Step 5: Commit and push**

```bash
git add tests/fable_harness/test_w4_kernel.py
git commit -m "W4-01: derive the I/O tables from both organizations and add a mutant control (audit L8-04)"
git push
```

### Task 10: Close-out

**Files:**
- Modify: `CHANGELOG.md` (new entry under `## 2026-12-08` or the day of completion), `README.md` (Status section)

- [ ] **Step 1: Run the full suite three times and the repository checks**

Run: `for i in 1 2 3; do FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness -q -p no:cacheprovider 2>&1 | tail -1; done; python3 scripts/validate_repo.py --require-pandoc | tail -1`
Expected: three lines with `0 failed`; `0 errors`.

- [ ] **Step 2: Write the CHANGELOG entry**

State, with finding ids: what was fixed (L5-01 in part, L6-01/L8-01, L7-01 and its extension, L7-02, L7-03, L7-09, L8-04, L4-12 through rule `NC-F`); the two defects found on 2026-12-08 and closed by `NC-F`; what is not fixed (list under "Not in this plan" below); and that `CFS-S01` to `CFS-S12` remain unapproved. Add one line to the README Status section. No model names.

- [ ] **Step 3: Commit and push**

```bash
git add CHANGELOG.md README.md
git commit -m "CHANGELOG, README: kernel fixes after audit 05"
git push
```

- [ ] **Step 4: Request the independent review of the branch** (superpowers:requesting-code-review), then report to the owner.

---

## Not in this plan

These are known and deliberately left out. The first group needs the owner's decisions and goes into the decision brief; the second group needs witness design from the spec, not kernel changes, and gets its own plan.

**For the decision brief (CFS v1.1 and the candidate strengthenings):**

- Whether a `rel_replace` edit with empty `repl` stays a valid way to say "the model ignores this edit" (three witnesses rely on it; spec 02 §2.4 forbids it outside an "explicit no-op test" the format cannot express). Related: L6-02 (deleted components may carry relations).
- Whether "restating" should be judged against the model's own baseline answer instead of the target's (the limit noted under Decision 1).
- Hard or soft deadlines (spec 00 Decision 5, `CFS-S12`).
- L4-01 (`strict_baseline` certifies "p because p" and is described as the literal reading), L4-03, L4-04, L4-05/L4-06, L4-10 (the kernel defaults to `strengthened_v1` while Decision 1 of spec 00 is open), L5-03, L6-03, L7-06, L7-07, L7-08, L9-05.
- Found while writing the relation sections: the specs' Mystery Blocksworld figures match neither source; `evaluate_provenance` marks every induced transport undirected; stale statements in specs 00, 02 and 03 ("no src/ code", "not repo code"); `DerivedRolesResult` cannot separate "no admissible edit" from "tested, no dependence"; the metamorphic gate of spec 02 §3.4 tests the kernel's invariance, not an LLM's sensitivity to labels.

**For a later plan on the witness suite:**

- L8-03: the coverage gate accepts a row that points at an unrelated test.
- L8-05: the W1-03a "surprise" assertion is a tautology and the W5-02 "unreachable" check does not use the dynamics.
- L8-06: manifest rows that differ from or omit the spec's expected outputs (W3-04a, W1-03c and ten partial rows).
- L7-04, L8-09: differential tests whose "independent" oracle calls the kernel. (Task 5 adds a truly independent one for non-circularity only.)

## After this plan

1. **Interface redesign.** The direction is agreed: no large form; small tools that build a model one step at a time, or a compact language compiled to CFS-IR. This starts with a design conversation with the owner (superpowers:brainstorming), produces a design document, and then gets its own plan.
2. **Failure-type probe.** A small experiment on how an LLM driver fails on the new interface compared with the full form (made-up fields, schema rejection, wrong roles, wrong edits). It depends on the interface and uses model calls, so it gets its own plan and budget.
3. **Decision brief for CFS v1.1**, in parallel and at the owner's pace: one document listing each open decision above with the evidence, the options and a recommendation.
