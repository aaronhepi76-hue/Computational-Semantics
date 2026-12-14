---
title: Fable Harness adversarial test report
created: 2026-12-14
method: LLM-assisted local testing with independent finite enumeration
revision: 84e1880c021fe6f707640ea8fd0340e530f22fb4
---

# Fable Harness under stress

**The checker can certify a candidate that gives the wrong set of answers on every tested edit.** In [F38](cases/F38.json), the target permits either value of a hidden bit. The candidate forces the bit to equal the lamp. All account checks report true and the diagnostic incorrectly reports that observing the lamp identifies the hidden bit. [C20](cases/C20.json) changes only the name of that bit and catches the mismatch.

Open **[index.html](index.html)** after extracting the ZIP for a searchable offline catalog. [CASES.md](CASES.md) has the same cases in plain Markdown. Start with [F38](results/cli/F38.json), [F01](results/cli/F01.json), [F39](results/cli/F39.json) and [F08](results/cli/F08.json).

I tested the [requested branch](https://github.com/aaronhepi76-hue/Computational-Semantics/tree/claude/symbolic-cognition-literature-review-a8q2bq/src/fable_harness) at [84e1880](https://github.com/aaronhepi76-hue/Computational-Semantics/commit/84e1880c021fe6f707640ea8fd0340e530f22fb4) with the supplied [hard-to-vary checker](hard-to-vary/scripts/htv_fable_check.py). Both originals are unchanged. All new tests are outside the repository snapshot. This is a failure report with rerunnable examples. No fixes have been applied.

## What the numbers mean

[Marr:A] [Evidence:computational] These observations describe the behavior of this implementation on the supplied cases.

| Test set | Result | Evidence |
|---|---|---|
| Original repository suite | 483 passed, 2 failed out of 485 | [Log](results/upstream.log) |
| Attachment CLI | 39 failure scenarios, 21 controls, 5 limits | [Table](results/cli.csv) · [Details](results/cli.json) |
| Additional public API probes | 6 failure scenarios, 4 limits, 24 cross-checks of other cases | [Evidence](results/api.json) |
| Desired-behavior regression tests | 46 failed, 13 controls passed | [Tests](audit/test_regressions.py) · [Log](results/regressions.log) |
| Preset-answer variants | 32 of 40 independent presets certified, 16 without a warning. All 8 genuine connections certified | [Inputs](results/clamps/) · [Table](results/clamps.csv) |
| Every subset of four small networks | 384 subsets. Independent enumeration and the individual kernel checks agree throughout. Three networks receive incorrect summary marks | [Evidence](results/structures.json) |
| Small Boolean relations and projections | 8,879 comparisons per configuration, zero disagreements in each of two configurations | [Relation results](results/boolean-default.json) · [Projection results](results/project-default.json) |

**45 failure scenarios** means 39 CLI cases plus 6 additional API cases. Some expose the same cause. A06 has separate tests for two query types, giving 46 failing regression tests. Nine other observations are labeled limits. Neither the controls nor the repeated test configurations increase the finding count. These deliberately chosen examples do not estimate how often a random model will fail.

The two original failures both concern an expected warning count in [test_validate_repo.py](source/tests/fable_harness/test_validate_repo.py) at lines 166 and 223. The repository validator actually reports **0 errors and 12 warnings**, while the tests expect one warning. [make validate](results/validate.log) exits successfully. These two failures are separate from the checker results.

## Highest-priority findings

### 1. Distinct variables collapse in the solver

[F38 input](cases/F38.json) · [F38 output](results/cli/F38.json) · [C20 control](results/cli/C20.json) · [API cross-checks](results/api.json)

The input names two Boolean ports `lamp` and `lamp\u0000free`. The latter contains an escaped NUL character. JSON and the IR preserve two distinct names. Solver symbol construction collapses them. Reading the four rows in the target and the two rows in the candidate gives the following answers directly.

| Edit | Lamp | Target hidden bit | Candidate hidden bit | Reported query fidelity |
|---|---|---|---|---|
| Baseline | false | false or true | false only | true |
| Toggle | true | false or true | true only | true |

The [independent check](audit/api.py) enumerates these rows without the solver. F06 isolates the naming issue on a two-port relation. The finite path rejects the mismatch. With a 99 ms per-call cap, which disables the finite shortcut, component, global and question fidelity all certify it. Neither result involved a timeout. F38 exhibits the problem with the attachment's ordinary settings.

A03 shows a separate naming error. A satisfiable Boolean component allowing only false is reported in an unsatisfiable core when a port has the same name as the solver's tracking symbol. The ordinary name gives an empty core.

**First repair to test** — use fresh internal solver symbols for every port, tuple field and tracker. Keep a separate mapping to public names. Reject identifiers that cannot round-trip. Replay witnesses and cores against the original relations.

### 2. A redundant input can make a preset look explanatory

[C09](cases/C09.json) sets a coin and an answer independently, first to false and then to true. The checker correctly rejects this as circular. [F01](cases/F01.json) adds `and (x or not x)` to each answer law. The term is true for both coin values. The new account certifies without warning and both parts are marked held. [F02](cases/F02.json) changes only a footprint declaration. [F03](cases/F03.json) adds a separate tautology and earns a held mark for it.

The kernel builds connected groups from declared footprints and tests whether the edit replaces only clamping components. Editing the unrelated input at the same time supplies apparent variation. The wrapper also uses footprint membership as a substitute for testing whether a law actually constrains the answer. This contradicts the broad claim in the [attachment guide](hard-to-vary/references/formal-kernel-check.md) and its [revision 1 discussion of non-circularity](hard-to-vary/references/claude-fable-semantics-revision-1.md), Part V. The repository's specific operational rule is narrower than that claim.

The [48 runs](results/clamps.csv) cross four initial value pairs, two encodings and six layouts. They include equivalent row and formula descriptions. A wider footprint and an explicitly padded row table can have identical encodings. The 32 certificates are repeated observations of related defects. The [genuine bridge](cases/C10.json) is a positive control.

**First repair to test** — verify that changing the proposed upstream value can change the output while the direct preset is disabled. Check semantic dependence before accepting footprint edges. In the wrapper, follow the port mapping from target source ports to model ports. F04 shows that a simple renaming loses a warning. F05 shows that `lamp == lamp` produces a warning.

### 3. Decimal precision is lost before the exact solver runs

In [C21](cases/C21.json) the literal `"1.0000000000000001"` is distinct from `"1.0"` and the claim is refuted. [F39](cases/F39.json) removes the first pair of quotes. The default JSON reader rounds the number to 1.0 and the claim certifies. Reading decimal tokens as text restores the difference of 1/10¹⁶ and the refutation. Preserve the raw files when replaying F37 and F39. A JSON editor may change the evidence by normalizing numbers or removing duplicate keys.

F07 is an output precision issue. The two signs of the square root of two are correctly distinguished. Both exported witnesses are labeled with exact rational fields and both fail the stated equation. The [API record](results/api.json) includes the nonzero residuals. Preserve decimal tokens on input and represent algebraic output exactly or mark the approximations explicitly.

### 4. Backup marks can contradict the actual removal tests

In [F08](cases/F08.json) the checker calls Direct `two_routes` with `route_arity = 1` and no backup partners. Four other parts are called idle. These are the three smallest working sets found by enumerating all 64 subsets.

| Required input | Other surviving parts | Working path |
|---|---|---|
| K_sw | Direct | sw → lamp |
| K_sw | Relay and Bulb | sw → mid → lamp |
| K_sw | R2 and B2 | sw → x → lamp |

[F09](results/F09-subsets.csv) has two direct paths and a serial path. Dropping both direct parts leaves a working serial path, contrary to the summary. In [F10](results/F10-subsets.csv) a tautology receives backup credit in a seven-part group. It occurs in none of the nine smallest working sets.

The [independent enumeration](audit/structures.py) evaluates all Boolean assignments for each survivor set. It also runs the attachment's relaxed question-fidelity test, survivor non-circularity test and full account check on pruned survivors. An empty survivor set has no account by construction. For these four networks the three approaches agree on every subset. The discrepancy arises when the wrapper infers backup partners from single, pair, group and one-part rescue tests. The [bundled theory](hard-to-vary/references/claude-fable-semantics-revision-1.md), Part VI, explicitly allows cases where adding a part destroys a support. These examples do not require that complication.

For small networks, report the minimal successful sets and minimal failing removals directly. For large networks, identify untested combinations and withhold unsupported marks.

### 5. The checked claim can differ from the recorded claim

- **F13** passes in strengthened mode despite a missing baseline for the second boundary. The dedicated closure validator rejects the identical contract. [Spec 03, section 2](source/semantics/spec/03_verification_kernel_and_witness_spec.md) requires this check at the account boundary.
- **F14–F18 and A04** cover a failed pair replaced with a new one, a ledger that disagrees with the question or ID, dry-run and append disagreement, duplicate IDs and mutation through the ledger reader. The repository already discusses the replacement and dry-run issues under [decision A13](source/semantics/spec/04_decision_brief.md). The tests preserve the difference between a pending policy decision and demonstrably inconsistent behavior.
- **A01 and F23** expose model-binding gaps. A caller can supply a model that differs from the embedded candidate or a transport naming unrelated endpoints. The client should bind one canonical model, declared indices and contract to the verdict.
- **F11 and F12** certify the optional two-way comparison with zero contract pairs or zero components. [C13](results/cli/C13.json) detects the opposite bulb when both are present. The dual status is separate from the primary account.
- **F19–F22, F24–F30 and F37** exercise normalization. A string `"false"` enables automatic exclusions. Misspelling the candidate key or providing it twice can replace an incorrect candidate with a self-check. Several malformed coordinates vanish before validation. Reject conflicting or discarded input and show the effective contract and active set before issuing a certificate.
- **F31–F36** distinguish invalid input, unknown laws and false claims. Five optional-diagnostic cases yield tracebacks and no JSON report. Preserve the primary result and report errors per diagnostic. The CLI also returns zero for ordinary refutations, so consumers must inspect the JSON status.

See [the full catalog](CASES.md) for controls, source locations and the remaining cases, including the contradictory query-range result A02.

## Running the files

The report and raw evidence work offline. The Python checks require the packages in [tested-packages.txt](results/tested-packages.txt). From the extracted folder on Linux or macOS, use a Python 3.12 environment.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r results/tested-packages.txt
python run.py --check-files
python run.py --quick
```

On Windows use `py -3.12 -m venv .venv` and `.venv\Scripts\python.exe` in place of `python` for the subsequent commands. The tests were run on Linux.

| Command | Meaning |
|---|---|
| `python run.py --case C20 F38` | Replay the hidden-bit comparison in separate CLI processes |
| `python run.py` | Reproduce all 65 CLI snapshots, the API evidence, structural cases and Boolean comparisons. A successful replay includes the recorded failures |
| `python run.py --regressions` | Test desired behavior. Failures are expected on this revision. Use this suite when evaluating repairs |
| `python run.py --upstream` | Run the original 485 tests using the CI timing scale |
| `python run.py --check-files` | Verify packaged file contents with the standard library |

Replays write new results under `replay/`. The captured evidence stays in `results/`. To see one raw report without the runner use `PYTHONPATH=source/src python hard-to-vary/scripts/htv_fable_check.py --spec cases/F38.json` on a POSIX shell. Pass all files through the checker unchanged.

## Coverage and limits

- The checker was exercised on **CPython 3.12.14 and 3.12.16** on Linux with the repository's pinned dependencies. The second is the version requested by Spec 03. See the [runtime log](results/upstream-3.12.16.log), [regression log](results/regressions-3.12.16.log) and [second replay](results/replay-3.12.16.log). Both runs use the CI timing scale of 2.0 for upstream tests.
- [truth_tables.py](audit/truth_tables.py) compares all 16 relations on two Boolean ports in all 256 ordered target/model combinations, with and without a switch. It tests local and global fidelity, production, partitions, identification, rule status, purpose and consistency, plus observation witnesses. A preliminary comparison had 54 discrepancies because the test expected a switch in a consistency query listing only the relation. The final query explicitly names both axioms when there is a switch. Those preliminary discrepancies are excluded.
- [projections.py](audit/projections.py) checks all 16 two-bit to one-bit functions, all 16 input relations and all four one-bit model relations against direct Python set calculations. Each configuration performs 3,072 comparisons in addition to 5,807 relation checks. The default and 99 ms configurations target the finite shortcut and its fallback. Some calls take the same path in both. The result covers these small inputs and declared mappings only.
- The attachment documentation supplies the claims tested, including the four advertised protections. The simple example, explicit empty commitments, identity-only tests and compensating inversions behaved as advertised. The test suite does not measure how consistently a human or language model follows the prose instructions. It does not establish empirical truth, audit every theorem, test a live service or claim exhaustive coverage of unbounded models. No source was changed or pushed.
- `source/` contains all 970 tracked files from the specified commit, including the upstream tests, specs and supporting material. `hard-to-vary/` contains all 27 supplied files. `original/` contains the exact uploaded ZIP. The bundle omits Git history, Python environments and caches. [SHA256SUMS](SHA256SUMS) lists each packaged file other than itself.
