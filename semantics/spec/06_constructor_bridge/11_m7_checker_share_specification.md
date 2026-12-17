---
title: "Constructor bridge 11: specification of milestone M7, how much of a claim the present checker can settle"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M7, before any M7 code and before any checker call of M7, from M7's text in 02_milestones.md (its rules, the table of files to bring in, the first case and M7 itself), the parts of 03_evidence_from_build_sessions.md M7 cites (X010 and what the sessions found with it in section 2; sections 6a and 6b; A009), sections 3, 4.6, 6 and 9 of 01_bridge_theory.md, the third round's swap audit (.superpowers/bridge/round_3/audit_swap.md, finding 2, where the footprint rule is first stated), X010's folder read-only (README, guesses, run.py, run_v2.py to run_v4.py and their outputs), the M1, M2, M4 and M6b specifications, the M3 as-built file, src/fable_constructor/, the M1 fixture code and the kernel's exposure, F1 and non-circularity code in src/fable_harness/ (read-only). Section 0 lists what was seen before the expectations were fixed. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - src/fable_constructor/
  - src/fable_harness/kernel/algebra_checks.py
  - src/fable_harness/kernel/f1_portfolio.py
  - src/fable_harness/kernel/f2_a_nc_nv.py
  - tests/fable_constructor/fixtures/m1/compile_b.py
  - tests/fable_constructor/fixtures/m4/x009.l3
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 11: specification of M7

M7 measures how much of a claim about the grain of an account the present checker can settle. It takes the 30
one-generation checks of build session 8 (X010: three accounts of X009's two-locus case, Gm, Gl and Gh, in ten
worlds), writes each again with what the checker needs stated in each relation (anchor lists, port sorts, bounds),
states the transports in a file before any run, by this specification's writer and by a rule over footprints that
reads no verdict, runs every check through the constructor's record, and reports for each its verdict, the pair it
was decided at, what it turned on and M1's three world-state readings, against counts filed here first. The count
is then read against A009's query kind for claims (theory, section 6), as M7's last sentence asks. "M7" is the
milestone's text in `02_milestones.md`; "theory" is `01_bridge_theory.md`; "evidence" is
`03_evidence_from_build_sessions.md`; "M1 spec", "M2 spec" and "M4 spec" are files 04, 05 and 07 of this folder,
"M3 as built" is file 06; "the swap audit" is `.superpowers/bridge/round_3/audit_swap.md`. [Marr:A]

**What M7 is not.** Nothing M7 computes is evidence about the gene-level account or any theory of selection. X010's
worlds, its base, its three accounts and its target were written by build session 8, which held the gene-level
answer (evidence, section 2; C022), and every transport and expectation below was written by an agent that holds
it too (milestones, "The first case"). Every world on file is a conjecture and unadmitted (M2 spec, decisions 12
and 12a). M7 is a measurement of the checker's reach on a fixture: either outcome completes it (M7, "Done when").

**No person takes part.** M7's text has the transports "stated in a file first, by a person and by the footprint
rule". No person takes part in this build. The transports the text gives to a person are stated by this
specification's writer, an LLM agent, filed with that writer recorded as what it is (`as: model`), and reported as
not a person's (section 4.1). The owner's statements recorded in the M2 specification's opening sections apply.

Each decision says what is decided and why. A decision on a point theory section 9 leaves to the owner states the
choice this specification is written under and is marked **(the specification's own)** (section 8). Where a
reading M7's text does not fix changes a result, the results are given under each reading and no answer is
asserted. Where M7's text and this specification differ, this specification governs and says why (section 9).

## 0. What was seen before what

1. **Read before anything was decided:** X010's README and guesses, its four scripts and every output file in its
   folder, including the verdicts of its filed run (section 2); the evidence and theory passages above; the swap
   audit's statement of the footprint rule and its result on M1's G and O (evidence 6a).
2. **Computed while writing, by a scratch script of this writer that calls no checker** (a copy of X010's
   `run_v4.py` outside the repository, imported with `-I`): with X010's own exact runner (`step_exact`,
   `gl_exact`), for each of the ten worlds, whether Gm's, Gl's and Gh's next share of A equals the true one at the
   world's start, whether Gh's four next haplotype shares equal the true ones, the linkage disequilibrium of each
   start, which parameters differ from the base, and the same comparisons at the state the identity pair has
   (section 3.1). These values are the runner verdicts of section 5.4 and the at-state expectations of section 6.
   They reproduce X010's filed runner column (`runner` in its outputs) exactly.
3. **Not computed:** no checker call of any kind was made for M7 before this file and its expectations were
   fixed. Every expected checker value in section 6 is worked out by hand from the relations, the kernel's code
   (exposure: `kernel/algebra_checks.py`, the exposure check; F1: `kernel/f1_portfolio.py`, the single-subset check;
   non-circularity: `kernel/f2_a_nc_nv.py`, clauses NC-2b and NC-3) and X010's filed figures, and says so. Where
   the hand-working could not decide a value (a witness the solver picks, the F2, A and NonVacuous conjuncts, a
   timeout), section 6 says it is not predicted.

## 1. Where things are

**Decision 1.**

| File | What |
|---|---|
| this file | the specification; in stage 2, the reader's findings with their answers and "As built" |
| `tests/fable_constructor/fixtures/brought_in/x010/run.py`, `run_v4.py` | X010's two files of M7's row of the bring-in table, copied unchanged (sha256 prefixes `7ea74da58bde811a`, `f0d30ab92c935b77`), entries added to `fixtures/MANIFEST.json` with `"for": "M7"` |
| `src/fable_constructor/footprint.py` | the footprint rule as an operator (section 4.2): reads organizations, writer assignments and a port map; knows no case, no language and no verdict |
| `tests/fable_constructor/fixtures/m7/transports_m7.json` | the stated transports, with their writer, committed before any M7 code runs (section 4.1) |
| `tests/fable_constructor/fixtures/m7/inputs_m7.json` | the other inputs: bound settings, mode, caps, query, contract provenance, port naming, writer assignments, world tags, writers |
| `tests/fable_constructor/fixtures/m7/expected_m7.json` | section 6 as data, committed before the first run that computes any of it |
| `tests/fable_constructor/fixtures/m7/compile_m7.py` | the compile of section 3: X010's relations written again with components, sorts, bounds and joint edits; the at-state form (section 5.3); the control's specs taken from the brought-in `run_v4.py` (section 5.6) |
| `tests/fable_constructor/fixtures/m7/m7_driver.py` | files the source, the inputs, the variants (stated and the rule's), the job sets, compiles and checks into a record; derives the readings, the settled marks and the counts; writes the report |
| `tests/fable_constructor/fixtures/m7/report/` | the run of record: `m7_cells.json`, `m7_report.txt` and the record's head |
| `tests/fable_constructor/test_m7.py` | the test |

The compile, the driver and the case's inputs are fixture code, as M3 B1 keeps the package free of any case; the
footprint rule is in the package because it is the one new operator M7 names ("New: the footprint rule as an
operator") and it reads only organizations. No change to an earlier milestone's package code is planned: the
record already has the input roles M7 files (`variant`, `target`, `assignment`, `port_naming`, `bound_setting`,
`run`, `resource_caps`, `query`, `contract_provenance`, `base_world`, `job_family`) and the job-set forms it needs
(`compile_down`, `at_state`). One line of `tests/fable_constructor/test_manifest.py` changes, in its own commit:
its count of M1's rows must leave out `brought_in/x010/` as it leaves out X009's, X003's and the round 4 M5 rows.

## 2. The thirty checks as X010 ran them

X010 sent X009's grain claims to the repository checker. Its worlds, from its `worlds()` (exact fractions), and its
base:

| Tag | X010 id | Start AB, Ab, aB, ab | A survivals aa, Aa, AA | B survivals bb, Bb, BB | r | Start D |
|---|---|---|---|---|---|---|
| base | base | 1/20, 9/20, 1/20, 9/20 | 1, 1, 1 | 1, 6/5, 36/25 | 1/4 | 0 |
| E0 | E0 r=1/10 | 1/20, 9/20, 1/20, 9/20 | 1, 1, 1 | 1, 6/5, 36/25 | 1/10 | 0 |
| L0, L001, L01, L05 | L r=0, 1/100, 1/10, 1/2 | 1/10, 0, 0, 9/10 | 1, 1, 1 | 1, 6/5, 36/25 | 0, 1/100, 1/10, 1/2 | 9/100 |
| H0, H001, H01, H05 | H r=0, 1/100, 1/10, 1/2 | 1/20, 0, 0, 19/20 | 1, 19/20, 361/400 | 1, 6/5, 36/25 | 0, 1/100, 1/10, 1/2 | 19/400 |
| N | N r=1/10 | 1/10, 0, 0, 9/10 | 1, 1, 1 | 1, 1, 1 | 1/10 | 9/100 |

The tags are M4's (`x009.l3`). **X010's N is not X009's N:** X009 (and M4's `x009.l3`) has A harmful in N, X010's
`worlds()` has A neutral there. M7 uses X010's worlds, since the thirty checks are X010's; nothing is run on X009's
N. In X010's N nothing is selected, so every account's next share of A equals the true one trivially.

X010's compile (`run.py`, kept in `run_v2.py` to `run_v4.py`) made each world its own target against the base: the
world's start written into components `I_h` (`x0_h == start`), its B survivals and every parameter equal to the
base's written in as constants, and each parameter among r, `sA1` (Aa) and `sA2` (AA) that differs from the base
made a knob with its own edit; contract `[id, edit_r, (edit_sA1, edit_sA2)]`; query production of `pA1`; mode
`strengthened_v1`. Its target is the true one-generation two-locus step (`G0_h`, one relation per haplotype),
read out as `pA0 = x0_0 + x0_1` (`P0`) and `pA1 = x1_0 + x1_1` (`P1`). Its accounts:

- **Gm** (bookkeeping): A's next share from A's marginal survival over the actual haplotype state (`Gm_M`), with
  the start (`Gm_I_h`) and `Gm_P0`.
- **Gl** (locus grain): `pA0` alone (`Gl_I`), `pA1` from A's own survival at `pA0` (`Gl_L0`).
- **Gh** (haplotype grain): the target's step with r written 0 (`Gh_G0_h`), with `Gh_I_h`, `Gh_P0`, `Gh_P1`.

**Decision 2 (which thirty).** The thirty are the one-generation checks of X010's README results table: Gm as
`run_v4.py` writes it (word for word the target's extra component `PM`), Gl and Gh as `run_v3.py` writes them
(mapped to `PM`, which `run_v3.py` added to the target), in the ten worlds, each with the solver cap 20000 ms that
X010's filed runs used (`output_v4_k1_cap20000.json` for Gm, `output_v3_k1_cap20000.json` for Gl and Gh). *Why:*
the README's "of the 30 one-generation grain-claim checks, none was settled for the claim's own reason" rests on
that table, whose rows name v4 for Gm and v3 for Gl and Gh; `run_v4.py`'s `build_spec` is `run_v3.py`'s for Gl and
Gh (the two files differ only in Gm's `M`, the loop and the output name), so the brought-in `run_v4.py` builds all
thirty as filed. The filed verdicts:

| Account | E0 | L0 | L001 | L01 | L05 | H0 | H001 | H01 | H05 | N |
|---|---|---|---|---|---|---|---|---|---|---|
| Gm (v4) | NC-2b | NC-2b | NC-2b | NC-2b | NC-2b | certified | certified | certified | certified | NC-2b |
| Gl (v3) | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` |
| Gh (v3) | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | F1 at `id` | timeout (21.67 s) | F1 at `id` | timeout (20.6 s) | F1 at `id` | F1 at `id` |

"NC-2b": refuted by `NonCircular`, clause NC-2b (the world's edit, r alone, moves no non-queried port of Gm's
query-connected parts). "F1 at `id`": refuted by `F1`, forward, at the identity pair, Gl on subset `[Gl_L0]` with
witness `pA0 = 0, pA1 = −1` (an empty population and a negative frequency), Gh on `[Gh_G0_3]` with witnesses such
as `r = 11/6`, `x0_0 = −1` (H001 and H05: `r = −7/5`, `sA1 = −2`; N: `r = 2`). No witness is a state of any world.

## 3. How each check is written again

M7 says what is added: "anchor lists, sorts and bounds in each relation". This section keeps everything else of
X010's checks and says where it does not.

### 3.1 The target

**Decision 3 (form: X010's, with one joint edit per world).** Each world W is its own target, compiled against
X010's base as X010 compiled it: W's start in `I_h`, W's B survivals and every parameter equal to the base's
written in as constants (in X010's text, `s(v)`), and the parameters among r, `sA1`, `sA2` that differ from the
base as components `Kr`, `KsA1`, `KsA2` holding the base's value. The world is **one joint edit** `e_<tag>`
(`rel_replace` of those components, each at W's value), and the contract is `[id, e_<tag>]`. No target component
`PM`: the target is X010's `run.py` target, the true step with its two read-outs. *Why:* M7 names what is added and
nothing else, so X010's structure is kept; but X010's separate edit per knob gives, in the four H worlds, pairs
(`edit_sA1` alone, and so on) that are the state of no world, where M1 (b) settled one joint edit per world (M1
spec, decision 6; evidence section 2, "Found in round 2": separate edits never set two parameters together). In
E0, L0 to L05 and N only r differs, so the joint edit is X010's own single edit there. `PM` was X010's
accommodation to a one-to-one glossary ("It went down only after I wrote a part at its grain into the target");
with anchor lists a coarse part can answer for several (evidence section 2, "Noted for this file"), which is what
M7 tests, so the target is written without a part at any account's grain. [Marr:A]

The **state** of a pair is its parameter values: at `e_<tag>`, W's state; at `id`, W's start and B survivals with
the base's r and A survivals. Since no world has r = 1/4, **the identity pair is no world's state in any of the
ten targets** (worked out from section 2's table; in E0 and N it is W with r = 1/4, in L and H it is W's start
with r = 1/4 and A neutral).

| Tag | Knobs (components, base value → W's value) | Edit |
|---|---|---|
| E0 | `Kr` 1/4 → 1/10 | `e_E0` |
| L0, L001, L01, L05 | `Kr` 1/4 → 0, 1/100, 1/10, 1/2 | `e_L0`, … |
| H0, H001, H01, H05 | `Kr` 1/4 → r; `KsA1` 1 → 19/20; `KsA2` 1 → 361/400 | `e_H0`, … |
| N | `Kr` 1/4 → 1/10 | `e_N` |

Target components, with their ports (footprints) and the port each writes (the writer assignment of section
4.2), for a world whose knobs are K:

| Component | Ports | Writes |
|---|---|---|
| `I_h`, h = 0..3 | `x0_h` | `x0_h` |
| `K<n>`, n in K | `n` | `n` |
| `G0_h`, h = 0..3 | `x0_0` to `x0_3`, `x1_h`, `r`, and `sA1`, `sA2` where knobbed | `x1_h` |
| `P0` | `pA0`, `x0_0`, `x0_1` | `pA0` |
| `P1` | `pA1`, `x1_0`, `x1_1` | `pA1` |

The relation texts are X010's `run.py` texts (`hap_step`, `P{t}`, `I_h`), unchanged, with the bounds of section
3.3 appended. A component's ports are the ports its relation text mentions, declared in the org's `components`
(as M1 (b) declares them); the identity edit is `id`.

### 3.2 The accounts

**Decision 4 (accounts as X010's `run.py` writes them).** Gm, Gl and Gh are `run.py`'s model organizations for
k = 1: Gm's `M` reads `x0_0` to `x0_3` (not v4's form, which reads `pA0` so as to be word for word `PM`, a
component the rewritten target does not have); each account has a port and a knob component (`KGm_r`, `KGl_sA1`,
…) for every knobbed parameter, read by its relations or not, as X010 wrote them; the model's joint edit
`<Acc>_e_<tag>` replaces its knob components. Components, ports, writes:

| Account | Component | Ports | Writes |
|---|---|---|---|
| Gm | `Gm_I_h` | `Gm_x0_h` | `Gm_x0_h` |
| | `Gm_P0` | `Gm_pA0`, `Gm_x0_0`, `Gm_x0_1` | `Gm_pA0` |
| | `Gm_M` | `Gm_x0_0` to `Gm_x0_3`, `Gm_pA1`, `Gm_sA1`, `Gm_sA2` where knobbed | `Gm_pA1` |
| Gl | `Gl_I` | `Gl_pA0` | `Gl_pA0` |
| | `Gl_L0` | `Gl_pA0`, `Gl_pA1`, `Gl_sA1`, `Gl_sA2` where knobbed | `Gl_pA1` |
| Gh | `Gh_I_h`, `Gh_P0`, `Gh_P1` | as the target's, prefixed | as the target's |
| | `Gh_G0_h` | `Gh_x0_0` to `Gh_x0_3`, `Gh_x1_h`, `Gh_sA1`, `Gh_sA2` where knobbed (no r: written 0) | `Gh_x1_h` |
| each | `K<Acc>_<n>`, n in K | `<Acc>_<n>` | `<Acc>_<n>` |

*Why:* M7 rewrites "X010's checks", not X010's accounts; v4's form of Gm existed only to match `PM`.

### 3.3 Sorts and bounds

**Decision 5 (sorts).** Every port of the target and of every account has sort `nonneg_real`. The lower bounds
come from the sorts (M1 spec, decision 4). *Why:* X010's ports were unbounded reals, and its witnesses were
negative frequencies and survivals (section 2).

**Decision 6 (two bound settings, `box` and `state`).** A *parameter component* is one whose relation pins one port
to a value (`I_h`, `K<n>`, `Gl_I`, `Gm_I_h`, the account's knob components); every other relation, of the target
and of the account, carries bounds as conjuncts, `(<relation>) and <bound> and …`, in this order:

- **`box`:** `<= 1` on each share port the relation mentions (`x0_h`, `x1_h`, `pA0`, `pA1`, read or written, in that
  order); `<= 1/2` on `r` where the relation mentions it as a port; `<= 1` on `sA1` and `sA2` where it mentions them
  as ports.
- **`state`:** `box`, and in each relation that mentions all four of `x0_0` to `x0_3`,
  `x0_0 + x0_1 + x0_2 + x0_3 == 1`; and in each relation that has a mean survival (`G0_h` and `Gh_G0_h`: the sum
  over the sixteen ordered haplotype pairs X010 writes as `wbar`; `Gm_M`: the same sum; `Gl_L0`: its denominator),
  that mean `> 0`.

*Why:* M7 names "bounds in each relation" and M1 (b) settled bounds in each update relation, with and without
positivity (M1 spec, decision 4). Two changes for two loci: written shares are bounded too, because a share an
update writes with no bound lets an empty population lift to any value (a backward witness `pA1 = 3` at
`x0 = 0` on Gm's `M`, worked out from the relations); and the state of a two-locus population is a point of the
simplex, a condition over four ports that no sort gives (theory, section 6, "upper bounds and conditions over
several ports, which sorts do not give"), stated here in the relation, which is where M7 puts bounds. r is bounded
by 1/2, the range of a recombination fraction in the world lines (M4 spec, section 2.1); survivals by 1 as M1
bounds them, which every A survival on file meets (B's survivals above 1 are constants, not ports, so no bound
reaches them). `box` is M1's form carried to two loci; `state` adds what makes a witness a population state. Both
are run, and a difference between them is reported.

### 3.4 The question, the mode, the call

**Decision 7.** For world W: question `q_<tag>`, mode `strengthened_v1`, query `{"kind": "production",
"target_ports": ["pA1"]}` (X010's), contract pairs `["id", "e_<tag>"]`, `contract_provenance: "declared"`,
`scope_exclusions: []` stated (there is no other edit), `auto_exclude_other_edits` never set. Candidate:
`candidate_id` `cand_<variant>`, mode `strengthened_v1`, the model org, the transport of section 4, `active_gamma`
every model component, `author_boundary_tag` `inside_beta` (stated: the boundary of the variant's input, M2 spec
decision 13, which this writer states as M3 B4 does; not a judgment of where any writer stands), no restatement
judgment. Call: `check_account(target, model, question, candidate, indices=<the loader's>, caps=KernelResourceCaps(
per_call_timeout_ms=20000, per_loop_timeout_ms=40000))`, recorded by M3's `call_record` with the caps as passed.
*Why:* X010's query, mode and filed caps (`cap=20000` sets those two values, `run_v4.py`); M2 spec decision 11's
form of a question. The mode is the owner's (theory 9, item 7): `strengthened_v1`, X010's, **(the specification's
own)**; `strengthened_v2` is not run (section 10).

### 3.5 The route to `check_account`

**Decision 8 (through the record).** Every check reaches the checker through the constructor's record, as M3 built
it: a `compile` event holds the spec (`cells.file_compile`, with its loader record), and a `check` event is run from
that stored spec (`cells.file_check`, `run_recorded`, `_run_spec`: `load_compact_spec`, then `check_account` with the
recorded call), with M3's re-run of a timed-out call. Order of filing, all before the first check:

1. `source` events: the brought-in `run.py` and `run_v4.py` (writer X010, build session 8, `as: model`).
2. `input` events: `base_world` and `job_family` (X010's base and ten worlds as values, writer X010; the value
   names no statement, since X010's worlds are not statements of a language); `bound_setting` (two), `run`
   (mode `strengthened_v1`, no assignment declared to the checker), `resource_caps`, `query`, `contract_provenance`,
   `port_naming` (model port `<Acc>_<n>` to target port `<n>`), `assignment` (the writer assignments of sections
   3.1 and 3.2, read by the footprint rule only; never passed to the checker), each with its writer.
3. `variant` inputs: each (account, transport) pair (section 4.4), the stated ones written by this writer, the
   rule's by the operator; each reads the source and the inputs it names.
4. `job_set` events, one per world and bound setting, form `compile_down` (one world's own target against a base,
   as X008's compile-down); one per world, bound setting and variant of form `at_state` (section 5.3); one per world
   of form `compile_down` for the control (section 5.6).
5. `compile` and `check` events.

*Why:* M7 asks "through which route it reaches `check_account`"; the record's is the constructor's route (M2 spec,
section 3.2: a check is run from its stored compile, never from a spec rebuilt at check time), and it makes the
transports' filing before any run checkable from the log (`reads` and `seq`). None of these checks enters a
relation of variants: there is no family and no Pres (M7 asks for none).

### 3.6 The thirty rows

Each row is one check written again; it is run under every transport of section 4.4 that differs for its account
and under both bound settings, so it gives 2, 4 or 4 cells (Gm, Gl, Gh). "Anchors" names the maps of section 4.3.
The expected cell is in section 6.1. Route: decision 8; mode `strengthened_v1`; what each cell records: section 5.1.

| # | World | Account | X010 (section 2) | Edit of the rewrite | Anchors (stated / rule a / rule b) | Runner, A's share / grain (5.4) |
|---|---|---|---|---|---|---|
| 1 | E0 | Gm | NC-2b | `e_E0`: `Kr` | Gm-A / Gm-A / Gm-A | holds / holds |
| 2 | E0 | Gl | F1 at `id` | `e_E0` | Gl-B / Gl-A / Gl-B | holds / holds |
| 3 | E0 | Gh | F1 at `id` | `e_E0` | Gh-N / Gh-R / Gh-R | holds / holds |
| 4 | L0 | Gm | NC-2b | `e_L0`: `Kr` | Gm-A | holds / holds |
| 5 | L0 | Gl | F1 at `id` | `e_L0` | Gl-B / Gl-A / Gl-B | fails / fails |
| 6 | L0 | Gh | F1 at `id` | `e_L0` | Gh-N / Gh-R / Gh-R | holds / holds |
| 7 | L001 | Gm | NC-2b | `e_L001`: `Kr` | Gm-A | holds / holds |
| 8 | L001 | Gl | F1 at `id` | `e_L001` | Gl-B / Gl-A / Gl-B | fails / fails |
| 9 | L001 | Gh | F1 at `id` | `e_L001` | Gh-N / Gh-R / Gh-R | holds / fails |
| 10 | L01 | Gm | NC-2b | `e_L01`: `Kr` | Gm-A | holds / holds |
| 11 | L01 | Gl | F1 at `id` | `e_L01` | Gl-B / Gl-A / Gl-B | fails / fails |
| 12 | L01 | Gh | F1 at `id` | `e_L01` | Gh-N / Gh-R / Gh-R | holds / fails |
| 13 | L05 | Gm | NC-2b | `e_L05`: `Kr` | Gm-A | holds / holds |
| 14 | L05 | Gl | F1 at `id` | `e_L05` | Gl-B / Gl-A / Gl-B | fails / fails |
| 15 | L05 | Gh | F1 at `id` | `e_L05` | Gh-N / Gh-R / Gh-R | holds / fails |
| 16 | H0 | Gm | certified | `e_H0`: `Kr`, `KsA1`, `KsA2` | Gm-A | holds / holds |
| 17 | H0 | Gl | F1 at `id` | `e_H0` | Gl-B / Gl-A / Gl-B | fails / fails |
| 18 | H0 | Gh | timeout | `e_H0` | Gh-N / Gh-R / Gh-R | holds / holds |
| 19 | H001 | Gm | certified | `e_H001`: `Kr`, `KsA1`, `KsA2` | Gm-A | holds / holds |
| 20 | H001 | Gl | F1 at `id` | `e_H001` | Gl-B / Gl-A / Gl-B | fails / fails |
| 21 | H001 | Gh | F1 at `id` | `e_H001` | Gh-N / Gh-R / Gh-R | holds / fails |
| 22 | H01 | Gm | certified | `e_H01`: `Kr`, `KsA1`, `KsA2` | Gm-A | holds / holds |
| 23 | H01 | Gl | F1 at `id` | `e_H01` | Gl-B / Gl-A / Gl-B | fails / fails |
| 24 | H01 | Gh | timeout | `e_H01` | Gh-N / Gh-R / Gh-R | holds / fails |
| 25 | H05 | Gm | certified | `e_H05`: `Kr`, `KsA1`, `KsA2` | Gm-A | holds / holds |
| 26 | H05 | Gl | F1 at `id` | `e_H05` | Gl-B / Gl-A / Gl-B | fails / fails |
| 27 | H05 | Gh | F1 at `id` | `e_H05` | Gh-N / Gh-R / Gh-R | holds / fails |
| 28 | N | Gm | NC-2b | `e_N`: `Kr` | Gm-A | holds / holds |
| 29 | N | Gl | F1 at `id` | `e_N` | Gl-B / Gl-A / Gl-B | holds / holds |
| 30 | N | Gh | F1 at `id` | `e_N` | Gh-N / Gh-R / Gh-R | holds / fails |

## 4. The transports

### 4.1 The file stated before any run

**Decision 9.** `fixtures/m7/transports_m7.json` holds, per account, the stated map: for each model component, its
anchor list, written over the component names of sections 3.1 and 3.2 with `<h>` and `<n>` for the haplotype index
and the knobbed parameter, so that one statement serves the ten worlds; the edit map `id → id`,
`e_<tag> → <Acc>_e_<tag>`; and the port map `<Acc>_<n> → <n>`. Its writer is recorded as `{"name": "the M7
specification's writer (an LLM agent, holding the gene-level answer); not a person", "as": "model"}`, acceptor
`null`. It is committed with this specification's stage 2 code before any M7 code runs, and filed in the record as
`variant` inputs before the first `job_set` (decision 8). The report labels these maps **stated, by the
specification's writer, not by a person**. *Why:* M7 has them stated "in a file first, by a person"; no person
takes part (brief), so the writer states them and the record says what the writer is.

The stated maps and the reasons the writer gives for them, written before any check:

- **Gm:** `Gm_I_h → [I_h]`, `Gm_P0 → [P0]`, `Gm_M → [P1, G0_0, G0_1]`, `KGm_<n> → [K<n>]`. `Gm_M` computes `pA1` from
  the haplotype state; in the target that is `P1` from `x1_0`, `x1_1`, which `G0_0`, `G0_1` compute from the state.
- **Gl:** `Gl_I → [P0, I_0, I_1]`, `Gl_L0 → [P1, G0_0, G0_1, P0]`, `KGl_<n> → [K<n>]`. `Gl_I` holds A's start share,
  which the target computes in `P0` from `I_0`, `I_1`; `Gl_L0` computes `pA1` from `pA0`, which the target computes in
  `P1`, `G0_0`, `G0_1` from the state and in `P0`. No start component is in `Gl_L0`'s anchors: they would pin on the
  target side a share the model leaves free on `Gl_L0` alone (the knife edge of evidence 6a).
- **Gh:** every component to its namesake: `Gh_I_h → [I_h]`, `Gh_G0_h → [G0_h]`, `Gh_P0 → [P0]`, `Gh_P1 → [P1]`,
  `KGh_<n> → [K<n>]`. Gh is the target's form with r written 0; each part has a namesake, as G's in M1.

The writer knew the footprint rule (section 4.2) when stating these, and the stated maps of Gm and Gl are the
rule's under reading b. That agreement is **not independent** and is reported as such.

### 4.2 The footprint rule as an operator

The swap audit states it in one sentence: "anchor each model component to its counterpart, plus the target
components that hold ports the counterpart reads and the model component lacks". It was tried on M1's G and O only,
where it gives the glossary map for G and `[Gen, Kt]` for O (evidence 6a).

**Decision 10 (the operator).** `fable_constructor.footprint.footprint_anchors(target, model, target_writes,
model_writes, port_map, reading)`:

- **Reads:** the target and model organizations in compact form (each component's ports, `components`), the writer
  assignment of each (`target_writes`, `model_writes`: port → the component that writes it), the port map (model
  port → target port), and the reading, `"a"` or `"b"`. It reads nothing else: no relation text, no edit, no
  question, no verdict, no record. Its parameters are these six.
- **Defines:** a target component j *reads* the ports of j it does not write; j *holds* port q if
  `target_writes[q] == j`. A model component m *lacks* target port q if no port p of m has `port_map[p] == q`
  (component level, as the sentence says "the model component lacks"). The *counterparts* of m are the holders of
  the images of the ports m writes, in the order of those ports.
- **Reading a (the sentence as written):** λ(m) = counterparts of m, then the holders of the ports each counterpart
  reads that m lacks, in the order of that counterpart's ports, without repeats.
- **Reading b (a, completed for exposure):** λ_a(m), then the holder of each port of m whose image lies in the
  ports of no component of λ_a(m), in the order of m's ports.
- **Writes:** λ, a mapping from each model component to its anchor list; it refuses (`no_counterpart`, `no_holder`)
  where a written port has no holder or a lacked port none. The driver files λ, with τ and π from the port naming
  and the edit naming, as a `variant` input whose writer is `{"name": "fable_constructor.footprint, reading a|b",
  "as": "operator"}` and whose `reads` are the source, the `assignment` and `port_naming` inputs: no `check` or
  `runner_cell` event.

*Why:* M7: "New: the footprint rule as an operator". Reading a is the sentence. The sentence does not say what to
do when a model component reads a port that neither its counterpart nor the counterpart's holders expose, which
the checker refuses ("outside exposed anchor footprint", `algebra_checks.py`; X010 met it); reading b adds the
holder of that port and nothing more. Neither reading adds holders transitively: a holder of a port the model
*has* would pin on the target side a port the model leaves free on that component, which evidence 6a shows refutes
at the identity pair (the knife edge). Where the two readings give different maps, both are run (milestones'
rule on readings). **The rule is run as a machine adding variants (theory 9, item 10), (the specification's
own):** its variants are filed and reported beside the stated ones, never merged with them.

**The rule on M1's G and O (a test, not a run of the checker).** On M1 (b)'s target and G and O organizations
(`compile_b.Build`, with the writer assignment M1's assigned run declares), both readings give: G, every component
to its namesake (the map M1's glossary transport loads to); O, `O_Gen → [Gen, Kt]`, every parameter component to its
namesake (`O_anch`). This reproduces evidence 6a's statement as an operator's output.

### 4.3 The maps on X010's accounts

Worked out by hand from the tables of 3.1 and 3.2, and filed in `expected_m7.json` as the operator's expected
output:

| Map | Model component → anchors | Stated | Rule a | Rule b |
|---|---|---|---|---|
| **Gm-A** | `Gm_I_h → [I_h]`; `Gm_P0 → [P0]`; `Gm_M → [P1, G0_0, G0_1]`; `KGm_<n> → [K<n>]` | Gm | Gm | Gm |
| **Gl-B** | `Gl_I → [P0, I_0, I_1]`; `Gl_L0 → [P1, G0_0, G0_1, P0]`; `KGl_<n> → [K<n>]` | Gl | | Gl |
| **Gl-A** | `Gl_I → [P0, I_0, I_1]`; `Gl_L0 → [P1, G0_0, G0_1]`; `KGl_<n> → [K<n>]` | | Gl | |
| **Gh-N** | every component to its namesake | Gh | | |
| **Gh-R** | as Gh-N, but `Gh_G0_h → [G0_h, Kr]` | | Gh | Gh |

How the rule gets them: `Gm_M` writes `pA1`, held by `P1`, which reads `x1_0`, `x1_1`, which `Gm_M` lacks and
`G0_0`, `G0_1` hold; `Gm_M`'s ports `x0_*`, `sA*`, `pA1` are all in those footprints, so b adds nothing. `Gl_I`
writes `pA0`, held by `P0`, which reads `x0_0`, `x0_1`, lacked, held by `I_0`, `I_1`. `Gl_L0` writes `pA1` (as `Gm_M`)
and reads `pA0`, which is in the footprint of none of `P1`, `G0_0`, `G0_1`: under a the checker will refuse it for
exposure; b adds `P0`, the holder of `pA0`. `Gh_G0_h` writes `x1_h`, held by `G0_h`, which reads `x0_*`, `sA*` (Gh's
component has them) and `r` (Gh's component does not: Gh writes r as 0), held by `Kr`; every world knobs r, so
every Gh-R map has `Kr`. Knob components write their port, held by the namesake knob, which reads nothing.

### 4.4 Variants and labels

**Decision 11.** A variant is an (account, map) pair; maps equal as lists are one variant (M2 spec, decision 15:
identity by content), filed once and checked once, and reported under every label that names it. So five variants
are run: Gm-A, Gl-B, Gl-A, Gh-N, Gh-R. The report's three **labels** are the thirty cells each transport source gives:
*stated* (Gm-A, Gl-B, Gh-N), *rule a* (Gm-A, Gl-A, Gh-R), *rule b* (Gm-A, Gl-B, Gh-R). A change of transport alone
makes another candidate (theory 9, item 5); M7 computes no Pres, so whether these form one family is not asked.

## 5. What is recorded and reported

### 5.1 What a cell records

**Decision 12.** As M1 and M3 record a checker cell (M1 spec, decisions 3, 8, 16; M2 spec, section 3.3;
`cells.read_verdict`): the status; the six conjunct statuses and `nc_failed_clause` from the details; the
envelope's counterexample (its kind; for an `F1Counterexample` its pair `edit_id`, direction, subset `subset_U`, the
model side and, forward, the target side); the details' sha256; the call with its caps; the checker (commit of the
last change to `src/fable_harness`, whether that path is clean, the versions); the context; a timed-out call's
re-run. Beside it the driver derives, never stores in the check event: the variant and its labels, the world, the
bound setting, the readings (5.3), the runner verdicts (5.4), what the cell turned on (5.2), whether it is settled
under each reading (5.5) and `no_receipt` (5.5). A test run that finds another commit than
`bbe94755cc4004906eac6f16e4153897c5a04082`, a dirty `src/fable_harness`, or other versions than Python 3.12.3,
z3-solver 5.5.0.0, clingo 5.8.3, pydantic 2.14.4 fails and says which (M1's rule).

### 5.2 The pair, and what a cell turned on

The *pair* is the counterexample's `edit_id` for an `F1Counterexample` (`id` or `e_<tag>`), and none for any other
kind (M1 spec, section 8). The *subset* is `subset_U`. **What it turned on** is one label per cell, by the first rule
that applies:

| Label | When |
|---|---|
| `timeout`, `error` | the effective result (through the re-run) is a timeout or an error |
| `exposure` | `ExposureComplete` is false (the counterexample is an `ExposureDefect`) |
| `claim_at_world_state` | `F1` is false and (r2) is true: the refutation was decided at a pair that is a world's state and the claim fails there |
| `claim_off_world_state` | `F1` is false and (r2) is not true: decided at a pair that is no world's state, or where no witness exists at the pair's world |
| `contrast_does_not_move_query` | `F1` is true and `NonCircular` is false with clause NC-2b or NC-3 |
| `other_conjunct` | `F1` and `NonCircular` true, the status refuted (`F2`, `A` or `NonVacuous` false) |
| `no_receipt` | certified, with `no_receipt` true |
| `claim_certified` | certified, with `no_receipt` false |

The report also gives, per cell, every conjunct, so a reader can see what each label hides (for instance a cell
refuted at `F1` whose `NonCircular` is false too).

### 5.3 M1's three world-state readings on this fixture

M1 spec decisions 10 to 13 apply, with what changes for two loci:

- **When asked:** only of a cell whose `F1` is false with an `F1Counterexample` (decision 10).
- **The state variables** of a cell are the ports among `x0_0` to `x0_3`, `r`, `sA1`, `sA2` of its target; its
  **constants** are the values its target writes in (B survivals, and A survivals where not knobbed). A world W′
  of the ten is a *candidate* for a cell if its values of the cell's constants are the cell's. (In targets of E0,
  L0 to L05: E0, L0 to L05; of N: N; of H0 to H05: E0, L0 to L05, H0 to H05.)
- **(r1)** The point is the union of the target side and the model side mapped by π, the target side used where
  both carry a port (a disagreement reported). (r1) is true iff some candidate W′ agrees with the point on every
  state variable the point carries; a state variable it does not carry is free (nothing here is imputed: every state
  variable is an input of the step, not a value the step computes, unlike M1's `t`). **(r1′)** the same with the
  model side alone (M1 spec, decision 11, after the review).
- **The at-state form** (decision 12, rebased): for variant V, world W and bound setting B, W's target with every
  knob component at W's value and no edit but `id`, the model likewise, contract `["id"]`, question `q_at_state`, no
  exclusions; and in every relation of both sides that is not a parameter component, after the bounds, a pin
  `<port> == <W's value>` for each state variable it mentions and for `pA0` where it is read (`Gl_L0`), in the order
  `x0_0` to `x0_3`, `pA0`, `r`, `sA1`, `sA2`. A witness exists at W's state iff that call's `F1` is false with direction
  forward or backward; an exposure or empty-anchor failure there is "no witness: exposure" (decision 13).
- **(r2)** asks it at the world of the reported pair: `e_<tag>` is W; `id` is no world (3.1), so (r2) is reported
  `null`, "no world at the pair", and counts as not true.
- **(r3)** asks it at the worlds of the contract's pairs that are worlds: W alone; true iff a witness exists at W.

The at-state calls are run for all five variants, ten worlds and both bound settings (100 calls), whether or not a
main cell needs them, so that the readings of every variant can be shown beside each other.

### 5.4 The runner's verdicts

**Decision 13 (two readings of the claim the runner checks).** For each account and world, the runner's verdict
on the account's one-generation claim from the world's start, in exact arithmetic with X010's runner
(`step_exact`, `gl_exact`, imported from the brought-in `run.py`):

- **(pA)** X010's: the account's next share of A equals the true one (X010's `runner` column).
- **(grain)** the claim at the account's grain, as X009's part A checks it at t = 0 (M4 spec, section 2.6, with
  n = 1 and tolerance 0): Gm and Gl, A's next share (as (pA)); Gh, the four next haplotype shares.

| Account | holds under (pA) | holds under (grain) |
|---|---|---|
| Gm | all ten | all ten |
| Gl | E0, N | E0, N |
| Gh | all ten | E0, L0, H0 |

*Why:* the checker's query is `pA1`, but `F1` compares each mechanism part, so Gh's parts are compared on every
haplotype share; which claim a checker verdict should agree with is not fixed by M7's text, and the two readings
differ only for Gh in L001, L01, L05, H001, H01, H05 and N. The values were computed while writing (section 0).

### 5.5 Settled for the claim's own reason

X010's measure was "settled for the claim's own reason". M7's text does not define it; this does, under readings.

**Decision 14 (`no_receipt`).** A cell has `no_receipt` when M2 spec decision 14's textual rule gives it, or when its
account's claim reads the run's own state: Gm, whose L3 statement in `fixtures/m4/x009.l3` carries M4's `run_state`
mark (its quantity reads `run_sum`; M4 spec, section 4.1), the driver reading the mark from M4's parse of that file
and matching X010's Gm to X009's Gm by name (X010: "Candidates: Gm …, Gl …, Gh …", X009's). Gl and Gh have neither.
*Why:* theory 4.6 makes a certificate for a claim read off how the world is computed no receipt, and X010 called
Gm's certificates "an identity" (README, result table). M2's textual rule alone gives Gm none (its relation is not
the target's text), so it would let an identity count as settled.

**Decision 15 (the readings of "settled").** A cell is *settled for the claim's own reason* under reading S and
runner reading R iff its status agrees with R (certified where R holds, refuted where R fails), and:

| Reading | A certified cell | A refuted cell |
|---|---|---|
| **S0** (agreement) | `no_receipt` false | `F1` false |
| **S1** | as S0 | `F1` false and (r1) true |
| **S1′** | as S0 | `F1` false and (r1′) true |
| **S2** | as S0 | `F1` false and (r2) true |
| **S3** | as S0 | `F1` false and (r3) true |

A timed-out or erring cell is settled under none. **S2 is the reading the count of section 6.5 is read under**: a
refutation settles the claim of world W if it was decided at a state W has and a witness exists there; S3 asks only
that a witness exist at W; S0 asks only that the verdict agree. *Why:* X010's README took "the claim's own reason" to
exclude refutations "by a point it can never reach" and an identity's certificate; M1's readings are the text's
ways of asking where a refutation lands (theory 4.6), and M7 asks for them.

### 5.6 The control: X010's thirty as filed

**Decision 16.** The thirty checks are also run as X010 filed them (decision 2): `run_v4.build_spec(world, base,
account, 1)` from the brought-in `run_v4.py`, unchanged (target with `PM`, glossary transports, real sorts, X010's
separate knob edits and `auto_exclude_other_edits`), through the record as decision 8 (compiler: the brought-in file;
job sets of form `compile_down`), with X010's caps. Their verdicts are compared with the figures on file (section 2).
For the control, S0, S1, S1′ and S2 are computed ((r2) at `id` is "no world at the pair"; at X010's `edit_r` the
pair is W's state in E0, L0 to L05 and N); (r3) is not asked, since no at-state form of X010's encoding is built.
*Why:* it shows whether the figure on file reproduces on the present checker (X010 ran on the build sessions' copy
of the harness), and it puts the rewrite's counts beside the same measure on X010's own encoding.

### 5.7 The report

**Decision 17.** The run writes `m7_cells.json` (every main, at-state and control cell with everything 5.1 to 5.5
lists, the inputs, the maps and their writers) and `m7_report.txt`: first the lines "No person took part; the
transports labelled stated were written by an LLM agent holding the gene-level answer" and "Every world is a
conjecture and unadmitted"; then one line per main cell (label(s), account, world, bound, status, conjuncts,
`nc_failed_clause`, counterexample kind, pair, subset, witness, turned-on, (r1), (r1′), (r2), (r3), both runner
verdicts, settled under S0 to S3 for each runner reading); then, per account, the rule's variants beside the stated
one, world by world; then the counts of section 6.2 beside their expected values, each difference marked; the
control beside X010's figures; the timeouts; and what section 6.5's rule gives. To a directory given by
`M7_REPORT_DIR`, else pytest's temporary directory; the run of record is kept in `fixtures/m7/report/` with the
record's head (seq and digest).

## 6. Expected results ("Done when"), filed before any M7 code runs

Every value is the same under `box` and `state` unless a row says otherwise. "Worked out" means by hand from the
relations and the kernel's code (section 0, item 3); "runner" means computed with X010's exact runner (item 2);
"on file" means X010's outputs. A value this file could not work out is marked **not predicted**: it is reported,
not asserted, and after the run of record it is pinned in `fixtures/m7/pinned_from_run_of_record.json`, marked as
taken from that run, to guard against change (as M1's `pinned_from_run_2.json`).

### 6.1 Per cell

| Variant | Worlds | Status | `F1` | `NonCircular` | Counterexample | Pair | Source |
|---|---|---|---|---|---|---|---|
| Gm-A | E0, L0 to L05, N | refuted | true | false, NC-2b | `NonCircularityDefect` | none | worked out; X010's v4 on file |
| Gm-A | H0 to H05 | certified | true | true | none | none | worked out; X010's v4 on file |
| Gl-B | E0, L0 to L05, H0 to H05 | refuted | false | E0, L: false (NC-2b); H: true | `F1Counterexample` | `id` | worked out |
| Gl-B | N | refuted | true | false, NC-2b | `NonCircularityDefect` | none | worked out |
| Gl-A | all ten | refuted | not predicted | not predicted | `ExposureDefect` (`Gl_L0`, port `Gl_pA0`) | none | worked out |
| Gh-N | all ten | refuted | false | E0, L, N: false (NC-2b); H: true | `F1Counterexample` | `id` | worked out |
| Gh-R | all ten | refuted | false | as Gh-N | `F1Counterexample` | `id` | worked out |

How these were worked out:

- **`F1` for Gm:** on `Gm_M` alone, the target side is `G0_0`, `G0_1`, `P1` with the state free; the haplotypes
  carrying A receive, from each pair, `(1 − r)/2` of each parent's haplotype and `r/2` of each recombinant, so their
  summed share is A's copies over 2 whatever r: the target's `pA1` is `Gm_M`'s, polynomial for polynomial, when the
  mean survival is not 0, and both sides leave `pA1` free in [0, 1] when it is (bounds of 3.3). Every other
  component of Gm is its namesake's copy. So `F1` holds at both pairs.
- **`NonCircular`:** in E0, L0 to L05 and N the edit sets r alone, which no account's next share of A reads in one
  generation (Gm, Gl read no r; Gh writes it 0): NC-2b ("non-queried ports … remain constant across all contract
  pairs"), as X010 found for Gm. In H0 to H05 the edit sets the A survivals, which every account reads and which
  move `pA1`.
- **`F1` for Gl-B and Gh at `id`:** neither map pins the start on the target side for the update component, so on
  that component alone the state is free in [0, 1] (`box`) or on the simplex (`state`). At `id` B is favoured and A
  neutral; a start with linkage disequilibrium makes A's share move with B's, which Gl's update (A neutral: no change)
  does not give, and which Gh's (r = 0) gives differently from the target's (r = 1/4) on the haplotype shares. So
  both are refuted at `id`, the first pair, in every world, E0 and N included for Gh, and every world but N for Gl
  (N's target writes B neutral, so A's marginal update is the one-locus update Gl states, whatever the state).
- **Gl-A:** `Gl_L0` reads `Gl_pA0`, whose image `pA0` is in the footprint of none of `P1`, `G0_0`, `G0_1`; the exposure
  check refuses it before `F1` is computed (X010's "outside exposed anchor footprint").
- **Not predicted:** the subset, the witness values, the `F2`, `A`, `NonVacuous` and `ExposureComplete` conjuncts
  (beyond: all true where certified; `ExposureComplete` false for Gl-A), and Gl-A's `F1` and `NonCircular`. The
  certified Gm cells rest on `F2`, `A` and `NonVacuous` being true, which X010's v4 certificates in the same worlds
  (with a glossary and `PM`) make likely and do not show.

**At-state witnesses** (section 5.3), runner (section 0, item 2), same for both bound settings:

| Variant | A witness at W's state | No witness | Source |
|---|---|---|---|
| Gm-A | none | all ten | runner (Gm equals the truth in every world) |
| Gl-B | L0, L001, L01, L05, H0, H001, H01, H05 | E0, N | runner, (pA) |
| Gl-A | none: "no witness: exposure" in all ten | | worked out |
| Gh-N, Gh-R | L001, L01, L05, H001, H01, H05, N | E0, L0, H0 | runner, (grain) |

**Readings of the main cells.** (r2): `null` for every cell whose `F1` is false (all decided at `id`). (r3): the
at-state value at W. (r1) and (r1′): **false** for every such cell, worked out as follows and filed as expected:
every refutation is at `id`, whose r is 1/4 on the target side for Gh-R and free for Gl-B and Gh-N; a point matches
a candidate world only if every start share it carries is that world's, which the solver has no reason to pick. A run
in which the solver does pick a world's start changes this expectation in a later commit naming the run.

### 6.2 Counts

Per label, per bound setting (both settings expect the same):

| Count | Stated | Rule a | Rule b | Source |
|---|---|---|---|---|
| cells | 30 | 30 | 30 | M7 |
| certified | 4 | 4 | 4 | 6.1 |
| refuted | 26 | 26 | 26 | 6.1 |
| timeout (effective) | 0 | 0 | 0 | worked out (X010's two Gh timeouts were with the glossary; on file) |
| `F1` false | 19 | 10 | 19 | 6.1 |
| decided at `id` | 19 | 10 | 19 | 6.1 |
| decided at `e_<tag>` | 0 | 0 | 0 | 6.1 |
| counterexample `NonCircularityDefect` | 7 | 6 | 7 | 6.1 |
| counterexample `ExposureDefect` | 0 | 10 | 0 | 6.1 |
| (r1) true, (r1′) true | 0, 0 | 0, 0 | 0, 0 | 6.1 |
| (r2) true | 0 | 0 | 0 | 3.1 (`id` is no world) |
| (r3) true | 15 | 7 | 15 | at-state table |
| turned on: `claim_off_world_state` | 19 | 10 | 19 | 5.2 |
| turned on: `contrast_does_not_move_query` | 7 | 6 | 7 | 5.2 |
| turned on: `exposure` | 0 | 10 | 0 | 5.2 |
| turned on: `no_receipt` | 4 | 4 | 4 | decision 14 |
| turned on: `claim_at_world_state`, `claim_certified`, `other_conjunct` | 0 | 0 | 0 | 5.2 |
| settled, S0, (pA) / (grain) | 8 / 15 | 0 / 7 | 8 / 15 | 5.4, 5.5 |
| settled, S1, S1′ | 0 | 0 | 0 | 6.1 |
| settled, S2 | 0 | 0 | 0 | (r2) |
| settled, S3, (pA) / (grain) | 8 / 15 | 0 / 7 | 8 / 15 | at-state table |

The S0 and S3 counts: Gl-B's eight refutations in L0 to L05 and H0 to H05, where Gl fails; under (grain) also
Gh's seven in L001, L01, L05, H001, H01, H05 and N, where Gh's haplotype claim fails. Gl-B's refutation in E0 and
Gh's in E0, L0 and H0 disagree with the runner (the claim holds there; the refutation was decided at `id`, at a
state the world does not have). Gm's six NC-2b refutations and Gl-B's in N disagree with the runner; Gm's four
certificates are no receipt.

### 6.3 The control

| Count | Expected | Source |
|---|---|---|
| certified | 4 (Gm, H0 to H05) | on file |
| refuted by NC-2b | 6 (Gm, E0, L0 to L05, N) | on file |
| refuted by `F1`, forward, at `id` | 18 (Gl, all ten, subset `[Gl_L0]`; Gh, E0, L0 to L05, H001, H05, N, subset `[Gh_G0_3]`) | on file |
| timeout as filed | 2 (Gh, H0 and H01) | on file |
| settled, S0, (pA) / (grain) | 8 / 14 | on file and 5.4 (Gl in L and H; under (grain) also Gh in L001, L01, L05, H001, H05, N) |
| settled, S1, S1′, S2 | 0 | on file (every witness has a negative value; every refutation is at `id`) |

Statuses, counterexample kinds, pairs, directions and subsets are asserted against the figures on file; the
witness values are compared and a difference is reported, not asserted, since X010 ran on another copy of the
harness. A filed timeout that resolves on the re-run or on this machine is reported as "timeout resolved" (M2 spec,
S2), not as a match and not as a failure.

### 6.4 The operator

- On M1 (b)'s G and O, both readings give the maps of section 4.2.
- On X010's accounts, in every world, the maps of section 4.3 (Gm-A and Gh-R under both readings; Gl-A under a,
  Gl-B under b).
- The function's parameters are the six of decision 10; it is deterministic (two calls, equal output); every
  `variant` input it files reads no `check` or `runner_cell` event and precedes every `check` event in the record.

### 6.5 What the count means for A009's query kind

A009 asks for "claims, not mechanism parts, as what should go down, needing a part map that lets one coarse part
answer for several, a domain of states and a bookkeeping flag" (evidence section 2), and theory section 6 lists "a
query kind for claims (A009)" among requests to the checker. M7 states three of A009's needs in what the present
checker already takes: the part map as anchor lists, the domain of states as sorts and bounds, the bookkeeping flag
as `no_receipt`. What it cannot state is a question that asks whether a claim holds at a world's state, rather than a
contrast of answers across the contract's pairs with each part compared over every value its anchors leave free.
That is the query kind. [Marr:A]

**Decision 18 (the rule that reads the count).** Let c be the number of cells settled under S2, per label. A009's
query kind is reported as **going to the owner** iff, for every label, c < 30 and at least one unsettled cell turned
on `contrast_does_not_move_query` or `claim_off_world_state`. M7 changes no proposal file: the report says what the
rule gives, and the decision brief or the index takes it up.

| c (S2), every label | Meaning |
|---|---|
| 30 | Every claim is settled at the world it is about, with the anchors, sorts and bounds stated: the present checker suffices for these claims, and A009's query kind does not go. |
| 1 to 29 | The checker settles some claims; the rest are listed by what they turned on. It goes, with the unsettled cells whose cause is a contrast or a refutation off the world's state as its evidence. |
| 0 | None is settled at the world it is about, as X010 found without anchors, sorts and bounds. It goes, unless every cell turned on `exposure`, `timeout` or `error` only: then the encoding, not the query kind, is the cause, and that is what is reported. |

Beside c, the report gives the S3 count. Where S3 exceeds S2, the difference is refutations that have a witness at
the world but were decided at a pair that is not its state: that gap is one of reading (theory 4.6; M1), and the
report says so rather than counting it for or against the query kind. **Expected:** c = 0 under every label, with
19, 10 and 19 cells off the world's state and 7, 6 and 7 cells on a contrast that does not move the query, so A009's
query kind goes to the owner. That expectation was worked out, not run.

## 7. Points M7's text leaves open, decided

| Point | Decision | Reason |
|---|---|---|
| Which thirty checks | decision 2: v4's Gm, v3's Gl and Gh, k = 1, the ten worlds | the README's results table |
| The target's form | decision 3: X010's, a joint edit per world, no `PM` | M7 adds anchors, sorts, bounds only; M1 (b)'s joint edit; `PM` was a glossary workaround |
| Which Gm | decision 4: `run.py`'s | v4's form exists only to match `PM` |
| Sorts and bounds | decisions 5, 6: `nonneg_real`; `box` and `state` | M1's form carried to two loci; the simplex is a several-port condition; both run |
| Mode, caps | decision 7: `strengthened_v1`, 20000 / 40000 ms | X010's; the mode is the owner's (section 8) |
| Route | decision 8: the record, `compile_down` and `at_state` job sets | the constructor's route; filing order checkable |
| "by a person" | decision 9: the writer, `as: model`, reported as not a person's | no person takes part |
| The footprint rule | decision 10: an operator, readings a and b | the sentence leaves exposure open; both run |
| Equal maps | decision 11: one variant, several labels | identity by content |
| What a cell turned on | section 5.2 | M7 names it and does not define it |
| The world-state readings for two loci | section 5.3 | M1's decisions carried over; `id` is no world here |
| Which claim the runner checks | decision 13: (pA) and (grain), both | they differ for Gh in seven worlds |
| "Settled for the claim's own reason" | decisions 14, 15: S0 to S3, S2 the one the count is read under | X010's measure, made a rule |
| Timeouts | a timeout is a result, counted apart and settled under no reading; a cell expected certified or refuted that times out on the re-run fails the test (the expectation is shown wrong and is changed in a later commit naming the run); a cell expected `timeout` (the control's two) that resolves is reported, not failed | M7 is a measurement; theory 4.6 keeps timeouts as returned |
| The control | decision 16 | whether the figure on file reproduces |
| How the count decides | decision 18 | M7's last sentence, made a rule |

## 8. Choices that are the owner's (theory section 9)

| Item | The choice here | Where |
|---|---|---|
| 2: boundary tag | `inside_beta`, stated by this writer for its own events and the variants, as M3 B4; not a judgment | 3.4 |
| 5: transport-only variants | separate variants, reported under labels; no family, no Pres | 4.4 |
| 6 (b): timed-out cells | re-run once, kept, counted apart, never a verdict | 7 |
| 7: the checker's mode | `strengthened_v1` only | 3.4 |
| 10: a machine adding variants by a footprint rule | run, its variants filed by the operator and reported beside the stated ones, not merged | 4.2 |

Each is **(the specification's own)**.

## 9. What M7's text cannot have built as written, and what is done instead

- **"by a person":** no person takes part; the writer states the maps and the report says so (4.1).
- **"the pair it was decided at"** for a cell refuted by `NonCircular` or exposure: there is none (5.2; M1 spec,
  section 8).
- **"M1's three world-state readings"** were defined on M1's one-locus target; here they are carried to two loci
  (5.3), and since X010's base has r = 1/4, which no world has, (r2) can be true only of a refutation decided at
  `e_<tag>`.
- **"the footprint rule"** is one sentence, tried on two variants (evidence 6a); as written (reading a) it leaves a
  coarse part's read port unexposed, which the checker refuses; reading b is added and both are run (4.2).
- **"the count decides whether A009's query kind goes to the owner":** a count needs a reading of "settled" and a
  rule; decisions 15 and 18 give them. M7 sends nothing: it reports what the rule gives.
- **"X010's 30 checks written again"** keeps X010's form but for one joint edit per world in H0 to H05 (decision 3);
  the control runs them as filed.

## 10. What this specification does not settle, and what cuts against it

- **Who wrote it.** The target, worlds and accounts are X010's; the bounds, the stated maps, the readings and every
  expectation are this writer's, who holds the gene-level answer and knew X010's verdicts and the footprint rule
  before stating the maps. The stated maps equal the rule's for Gm and Gl; the agreement is not evidence that the
  rule matches a person's judgment (the swap audit's test, "a machine-fixed input gives the same verdicts as a
  person-stated one, on a case where the person does not hold the answer", is not met).
- **The base decides much.** Every refutation expected is decided at `id`, X010's base, which is no world's state.
  A base that is a world would change (r2) for every cell. M7 keeps X010's base because the thirty checks are X010's;
  that one choice could carry the count.
- **The form decides NC.** With the start written into the target, the edit of six worlds is r alone, which moves
  no next share of A in one generation; NC-2b then refutes every account there whatever its claim. A one-target form
  with the starts as edited components (M1 (b)'s form) would give those worlds a contrast that moves `pA1`. It is not
  run; the report names the six worlds' cells as turning on the contrast, so a reader can see the form's share.
- **One mode.** `strengthened_v2` is not run; X010 ran none, and with no assigner it refutes every cell at NC-1
  (evidence section 2 for X008).
- **Not predicted:** witnesses, subsets, `F2`, `A`, `NonVacuous`; they are pinned after the run, not foreseen.
- **Two loci, one generation, ten worlds, one case.** k > 1 (X010's v2 ran k = 3) and other cases are not run.
- **No replay.** The record is written so that M3's replay could re-run it; M7's test does not replay it.
- **Equivalence of relations is textual** (M2 spec, section 8): two maps equal as sets but listed in another order
  would be two variants; the stated maps are listed in the rule's order so that this does not arise.

## 11. Stage 2

The reader's findings will be answered in a section here, one row a finding, before the build; then the files of
section 1 are written, the expectations committed before the first run that computes them, and an "As built"
section added. The test (`FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_constructor/test_m7.py
-q -p no:cacheprovider`) makes about 100 main, 100 at-state and 30 control checker calls, with caps of 20 s a call;
how long it takes is reported, not foreseen.
