---
title: "Constructor bridge 11: specification of milestone M7, how much of a claim the present checker can settle"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M7, before any M7 code and before any checker call of M7, from M7's text in 02_milestones.md (its rules, the table of files to bring in, the first case and M7 itself), the parts of 03_evidence_from_build_sessions.md M7 cites (X010 and what the sessions found with it in section 2; sections 6a and 6b; A009), sections 3, 4.6, 6 and 9 of 01_bridge_theory.md, the third round's swap audit (.superpowers/bridge/round_3/audit_swap.md, finding 2, where the footprint rule is first stated), X010's folder read-only (README, guesses, run.py, run_v2.py to run_v4.py and their outputs), the M1, M2, M4 and M6b specifications, the M3 as-built file, src/fable_constructor/, the M1 fixture code and the kernel's exposure, F1 and non-circularity code in src/fable_harness/ (read-only). Section 0 lists what was seen before the expectations were fixed. Stage 2 (same day): revised after a second agent's reading (.superpowers/bridge/m7_build/audit.md, with its runs) and the coordinator's rulings (stage_2.md); the reading's findings are answered in section 12 and the build is described in section 13. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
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
was decided at, what it turned on and M1's three world-state readings, against counts filed here first, under the
alternatives of section 3.7. The counts are set out for the owner's open item on A009's query kind for claims
(theory, sections 6 and 9; section 6.8); nothing in M7 decides it. "M7" is the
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
4. **Seen before the stage 2 expectations were filed:** the second agent's reading (`audit.md`) and its runs of 40
   cells built as this file wrote them and 6 control cells, through `check_account` at the caps of decision 7
   (`audit_scratch/`, read-only). The stage 2 compile was checked to build, for every cell the reader ran, relations,
   edits, anchor lists and questions identical to the reader's builder (no checker call), so those runs are runs of
   these cells. Every stage 2 expectation about a cell the reader ran is marked in `expected_m7.json` as seen in that
   run (`seen`). No M7 checker call of this build was made before `expected_m7.json` was committed (a3d64b9).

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
| `tests/fable_constructor/fixtures/m7/report/` | the run of record: `m7_cells.json` (with the record's head), `m7_report.txt`; `m7_longcap.json`, the long second cap (ruling 4) |
| `tests/fable_constructor/fixtures/m7/pinned_from_run_of_record.json` | what the solver chose in the run of record (subsets, readings), marked so, committed after it |
| `tests/fable_constructor/test_m7.py` | the test |

The compile, the driver and the case's inputs are fixture code, as M3 B1 keeps the package free of any case; the
footprint rule is in the package because it is the one new operator M7 names ("New: the footprint rule as an
operator") and it reads only organizations. No change to an earlier milestone's package code was made: the subset
a refutation was read at is kept in M7's own check event (section 5.1, B6), not by changing `cells.read_verdict`; the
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
that table, whose rows name v4 for Gm, v3 for Gl and "v2, v3" for Gh (v3 with cap 20000 is this file's choice
among Gh's two, C8); `run_v4.py`'s `build_spec` is `run_v3.py`'s for Gl and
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
the base's r and A survivals. Since none of the ten worlds has r = 1/4, **the identity pair is the state of none of
the ten worlds in any of the ten targets** (worked out from section 2's table; in N it is W with r = 1/4, in L and H
it is W's start with r = 1/4 and A neutral). In E0's target it is exactly X010's base, which X010 calls a base
world but never checks a claim at (C1): M7 reads "a world" as one of the ten of the job family, so (r2) at `id` is
`null` there with that reason; under M1's convention (asked at the base) it would be false for every account, since
the base's start has no linkage disequilibrium, and no count moves.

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

*Why:* M7 rewrites "X010's checks", not X010's accounts; v4's form of Gm existed only to match `PM`. X010's form,
with `PM` and v4's Gm, is run beside it as an alternative (section 3.7).

**The update component of each account (B11).** Gm: `Gm_M`; Gl: `Gl_L0`; Gh: `Gh_G0_0` to `Gh_G0_3` (the components
that write the next state; `inputs_m7.json`, `update_components`). M2 decision 14's textual rule is applied to each
update component against each of its anchors: `no_receipt` (textual) is true iff one of them is the update
component's text without the prefix. It is true for v4's Gm against `PM` (variant Gm4-X of section 3.7) and false for
every other variant here; decision 14's `run_state` mark makes `no_receipt` true for every Gm cell in any case.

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
reaches them). `box` is M1's form carried to two loci, not its effect: under `box` the witnesses are still empty
populations (`x0_* = 0`), a point no world reaches, as the reader's runs show (B4, C3); only `state` gives
population states. Both are run on the main form, and a difference between them is reported.

**Decision 6's gap (fix round 1, review 1.3).** The simplex goes "in each relation that mentions all four of
`x0_0` to `x0_3`". v4's `M` and X010's `PM` (A3) mention `x0_0`, `x0_2`, `x0_3` and `pA0`. They write `x0_1` as
`pA0 − x0_0`, so neither gets the simplex, and the sort of the implicit `x0_1` (`pA0 − x0_0 ≥ 0`) is stated nowhere.
3.7 says A3's bounds are "as A0" and did not adapt the rule. The compile follows the rule as written. The cells
`Gm4-Bv` (14.1) write the bound over v4's own ports in `Gm_M`. They show that stating it does not turn Gm4-B's
refutation into a statement about the account. [Marr:A]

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
   names no statement, since X010's worlds are not statements of a language). B10: the record's validator reads
   a dict value's keys `base`, `worlds[].statement`, `statement` and `left_out` as statement digests, so the values
   use none of them: `base_world` is `{"x010_base": <world>, "from": "run.py worlds()"}` and `job_family`
   `{"from": "run.py worlds()", "world_list": [<world>, ...]}`, a world being `{"tag", "x010_id", "start", "wA",
   "wB", "r"}` with exact fractions as strings; `bound_setting` (two), `run`
   (mode `strengthened_v1`, no assignment declared to the checker), `resource_caps`, `query`, `contract_provenance`,
   `port_naming` (model port `<Acc>_<n>` to target port `<n>`), `assignment` (the writer assignments of sections
   3.1 and 3.2, read by the footprint rule only; never passed to the checker), each with its writer.
3. `variant` inputs: each (account, transport) pair (section 4.4), the stated ones written by this writer, the
   rule's by the operator; each reads the source and the inputs it names.
4. `job_set` events, one per alternative, world and bound setting, form `compile_down` (one world's own target
   against a base, as X008's compile-down). One per form, world and bound setting of form `at_state` (section 5.3),
   which every variant's at-state compile reads; as built this is one per form, not one per variant (review 3.2).
   One per world of form `compile_down` for the control (section 5.6). The like-for-like control reads it too, and
   the Gm4-Bv cells read A3's (fix round 1).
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

### 3.7 The alternatives (rulings 2 and 3)

The milestones' rule for a reading that changes a cell is that the cells are reported under each reading. The
reading found that three choices of this file carry the count (B2, B3), so the thirty checks are run under each:

| Alternative | Form | Base | Contract | Bounds | Targets |
|---|---|---|---|---|---|
| **A0** (the main form) | sections 3.1 to 3.6 | X010's (r = 1/4, A neutral, B favoured) | `[id, e_<tag>]` | `box`, `state` | the ten |
| **A1** | as A0 | X010's | `[e_<tag>, id]` | `state` | the ten |
| **A2** | as A0 | a world: the member of the target's family (the worlds with its start and constants: L0 to L05, H0 to H05) with r = 0, or for that member the one with r = 1/2 | `[id, e_<tag>]` | `state` | L0 to L05, H0 to H05 |
| **A3** | X010's: the target keeps `PM`, Gm is v4's (Gm4: `M` writes `x0_1` as `pA0 − x0_0`, word for word `PM`); joint edit, sorts and bounds as A0 | X010's | `[id, e_<tag>]` | `state` | the ten |

**What was cut (ruling 3):** `box` is run on A0 only; the alternatives are not combined with each other. E0 and N
have no other world with their start and constants, so A2 has no target for them (reported, not compiled). In A2
only r differs between a target's base and its world (the H family shares its A survivals), so each target's edit
is r alone. *Why A2's base:* it is the nearest form to X010's in which `id` is a world's state, so that (r2) can be
true at `id`; X010's own `base0` option (r = 0 for every target) makes `id` a world only in the L targets. *Why A3:*
`PM` and v4's Gm are what X010 filed; A3 puts the anchors, sorts and bounds on them.

In A3 the stated maps are **X010's own one-to-one glossary**, written as anchor lists without change of pairing
(`transports_m7.json`, `x010_form`, writer X010, `as: model`): Gm4 `Gm_M → [PM]`, Gl `Gl_I → [P0]`, `Gl_L0 → [PM]`, Gh
every component to its namesake. The rule's maps in A3: Gm4 under a `Gm_M → [P1, G0_0, G0_1]` (Gm4-A, refused for
exposure: `Gm_pA0`'s image is in none of their footprints), under b `[P1, G0_0, G0_1, P0]` (Gm4-B); Gl and Gh as in
A0 (`PM` writes no port, so the rule never reaches it). Variant names: A0 to A2 use Gm-A, Gl-B, Gl-A, Gh-N, Gh-R
(section 4.3); A3 uses Gm4-X, Gm4-A, Gm4-B, Gl-X, Gl-A, Gl-B, Gh-N, Gh-R. Labels: in A3, *stated* is (Gm4-X, Gl-X,
Gh-N), *rule a* (Gm4-A, Gl-A, Gh-R), *rule b* (Gm4-B, Gl-B, Gh-R).

Cells: A0 100, A1 50, A2 40, A3 80; at-state 100 (A0's variants, both bounds), and A3's where its own variants
need them (section 5.3); control 30; the long second cap 20 (section 7). [Marr:A]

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
rule's under reading b. That agreement is **not independent** and is reported as such. So "stated" and "by the rule"
differ only in Gh (Gh-N against Gh-R) in A0 to A2, and the comparison M7 asks for has content there alone (C7); A3's
stated maps are X010's glossary, written before the rule existed, and differ from the rule's for every account.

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

*Why:* M7: "New: the footprint rule as an operator". Reading a is the sentence, with one reading of its own: a
component's counterpart is taken to be the holder of the image of a port it writes; in the swap audit's trial on M1
the counterpart was the namesake, and by name `Gm_M`, `Gl_I` and `Gl_L0` have none (C7). The sentence does not say what to
do when a model component reads a port that neither its counterpart nor the counterpart's holders expose, which
the checker refuses ("outside exposed anchor footprint", `algebra_checks.py`; X010 met it); reading b adds the
holder of that port and nothing more. Reading b was written knowing the refusal reading a meets: it reads no
verdict when it runs, but it is fitted to the checker, which bears on the independence section 10 already
disclaims (C7). Neither reading adds holders transitively: a holder of a port the model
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
envelope's counterexample (its kind; for an `F1Counterexample` its pair `edit_id`, direction, the model side and,
forward, the target side; for other kinds the raw counterexample); the details' sha256; the call with its caps; the
checker (commit of the last change to `src/fable_harness`, whether that path is clean, the versions); the context;
a timed-out call's re-run. **The subset (B6):** `read_verdict` drops `subset_U`, so M7's own check filer
(`m7_driver.file_check_m7`) runs the stored spec as `cells._run_spec` does, keeps `read_verdict`'s result unchanged
(so M3's replay compares it as it compares any check), and files the subset beside it in the check event's payload
under `m7_subset` (for the first call and the re-run). `cells.py` is not changed. **Re-runs (M6b's convention):** a
cell is read through its re-run; a cell whose first call timed out and whose re-run settled is listed under
"read through a re-run" in the report; a cell that times out twice is a timeout. Beside it the driver derives, never stores in the check event: the variant and its labels, the world, the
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
| `exposure` | the counterexample is an `ExposureDefect` (B7, W1: an exposure refusal returns flat details with no `conjunct_status`, so no conjunct is read; the report says Gl-A's other conjuncts are not computed) |
| `claim_at_world_state` | `F1` is false and (r2) is true: the refutation was decided at a pair that is a world's state and the claim fails there |
| `claim_off_world_state` | `F1` is false and (r2) is not true: decided at a pair that is no world's state, or where no witness exists at the pair's world |
| `contrast_does_not_move_query` | `F1` is true and `NonCircular` is false with clause NC-2b or NC-3 |
| `other_conjunct` | `F1` and `NonCircular` true, the status refuted (`F2`, `A` or `NonVacuous` false) |
| `no_receipt` | certified, with `no_receipt` true |
| `claim_certified` | certified, with `no_receipt` false |

The report also gives, per cell, every conjunct, so a reader can see what each label hides (for instance a cell
refuted at `F1` whose `NonCircular` is false too). An exposure refusal is reported with both of its fields: the
`ExposureDefect`'s `target_port` holds the *model* port (`Gl_pA0`) and `offending_source_ports` the target port
(`pA0`) (W2).

**Whether the pair carries anything (ruling 2).** For each `F1` refutation the cell records `pair_dependent`: whether
some component of the subset U, or of U's anchors, is replaced by the world's edit (on the model side by τ's edit,
on the target side by `e_<tag>`). Where it is not, U's two sides are the same at every pair, the refutation would be
found at whichever pair the portfolio tries first, and the report gives the pair as **an effect of the order**, not
as where the claim failed. Worked out: Gl-B, Gl-X and Gh-N are pair-independent everywhere; Gh-R is pair-dependent
(its `Kr`). A1 shows the order's effect on the cells.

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
  model side alone (M1 spec, decision 11, after the review). **Vacuity (B5, ruling 6):** a point that carries no
  state variable agrees with every candidate; its reading is reported as `vacuous`, not true, and counted apart. Gl's
  model side carries only `Gl_pA0`, `Gl_pA1` outside the H worlds, and `pA0` is not a state variable, so (r1′) of
  every Gl refutation in E0, L0 to L05 and N is vacuous.
- **The at-state form** (decision 12, rebased): for variant V, world W and bound setting B, W's target with every
  knob component at W's value and no edit but `id`, the model likewise, contract `["id"]`, question `q_at_state`, no
  exclusions; and in every relation of both sides that is not a parameter component, after the bounds, a pin
  `<port> == <W's value>` for each state variable it mentions and for `pA0` wherever it is mentioned. That is
  `Gl_L0`, where it is read, and also `P0`, `Gm_P0`, `Gh_P0`, `PM` and v4's `M`. There the `x0` pins already fix it, so
  the extra pin changes nothing (review 3.1; the code pins `pA0` in every such relation). The order is `x0_0` to
  `x0_3`, `pA0`, `r`, `sA1`, `sA2`. A witness exists at W's state iff that call's `F1` is false with direction
  forward or backward; an exposure or empty-anchor failure there is "no witness: exposure" (decision 13).
- **(r2)** asks it at the world of the reported pair: `e_<tag>` is W; `id` is, with X010's base (A0, A1, A3), the
  state of none of the ten worlds (3.1), so (r2) is reported `null`, "X010's base (not one of the ten worlds)", and
  counts as not true; in A2 `id` is the base world's state, and (r2) is asked there.
- **(r3)** asks it at the cell's world W: true iff a witness exists at W.
- **A timeout at a state (B8, ruling 6)** leaves the reading `not decided`: it counts as not true and is listed.
- **Which at-state cell:** a variant's at-state cell is built with A0's form (100 calls, both bounds, whether or not
  a main cell needs it); A3's variants that A0 has too (Gl-A, Gl-B, Gh-N, Gh-R) read A0's, since `PM` is in none of
  their anchor lists and so in neither side of any subset; A3's own (Gl-X, Gm4-*) get an at-state cell of A3's form
  at each world where one of their cells needs it.
- **Solver-dependent readings (ruling 6):** (r1) and (r1′), where not vacuous, depend on the witness the solver
  returns; they are not predicted and are pinned after the run of record (`pinned_from_run_of_record.json`).

The at-state calls of A0's form are run for all five variants, ten worlds and both bound settings (100 calls),
whether or not a main cell needs them, so that the readings of every variant can be shown beside each other.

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
| **S2W** | as S0 | `F1` false, (r2) true and the pair's world is W itself (differs from S2 only in A2, where `id` is the base world) |
| **S3** | as S0 | `F1` false and (r3) true |

A timed-out or erring cell is settled under none. A cell settled under S1 or S1′ only because its reading is
vacuous is counted apart ("by vacuity only"), not as settled. S2 asks that the refutation was decided at a world's
state where a witness exists; S2W that this world is W; S3 only that a witness exist at W; S0 only that the verdict
agree. No reading is privileged: section 6.5 sets out the counts under each (ruling 1). *Why:* X010's README took "the claim's own reason" to
exclude refutations "by a point it can never reach" and an identity's certificate; M1's readings are the text's
ways of asking where a refutation lands (theory 4.6), and M7 asks for them.

### 5.6 The control: X010's thirty as filed

**Decision 16.** The thirty checks are also run as X010 filed them (decision 2): `run_v4.build_spec(world, base,
account, 1)` from the brought-in `run_v4.py`, unchanged (target with `PM`, glossary transports, real sorts, X010's
separate knob edits and `auto_exclude_other_edits`), through the record as decision 8 (compiler: the brought-in file;
job sets of form `compile_down`), with X010's caps. Their verdicts are compared with the figures on file (section 2).
As built, the control's cells record status, outcome, clause, pair, direction, subset and witnesses, and the
runner's verdicts beside them; no world-state reading is computed for them (no at-state form of X010's encoding is
built, and every refutation on file is at `id`, X010's base), so the settled readings are given for A0 to A3 only.
*Why:* it shows whether the figure on file reproduces on the present checker (X010 ran on the build sessions' copy
of the harness), and it puts the rewrite's counts beside the same measure on X010's own encoding.

### 5.7 The report

**Decision 17.** The run writes `m7_cells.json` (every main, at-state and control cell with everything 5.1 to 5.5
lists, the inputs, the maps and their writers) and `m7_report.txt`: first the lines "No person took part; the
transports labelled stated were written by an LLM agent holding the gene-level answer" and "Every world is a
conjecture and unadmitted"; then one line per main cell (label(s), account, world, bound, status, conjuncts,
`nc_failed_clause`, counterexample kind, pair, subset, witness, turned-on, (r1), (r1′), (r2), (r3), both runner
verdicts, settled under S0 to S3 for each runner reading); then, per account, the rule's variants beside the stated
one, world by world (in `m7_cells.json`, `variants`); then the at-state cells, the control, and the counts per
alternative, label and bound (section 6.7). The report's first lines after the two above give the first result on
two-locus worlds (ruling 4): Gm-A's cells in A0, the caps tried and the control's Gm beside them; then the cells
read through a re-run. To a directory given by
`M7_REPORT_DIR`, else pytest's temporary directory; the run of record is kept in `fixtures/m7/report/` with the
record's head (seq and digest).

## 6. Expected results ("Done when"), filed before any M7 checker call

Stage 2 replaces stage 1's section 6, whose Gm values, Gl-B's N under `box`, Gh's timeouts and counts the reader's
runs showed wrong (B1, B4, B8; section 12). The expectations are data in `fixtures/m7/expected_m7.json`, committed
(a3d64b9) before the code of stage 2 and before any M7 checker call: per-cell rules (alternative, variant, bound,
worlds), each with the outcomes allowed, the non-circularity status where predicted, `pair_dependent` where
predicted, (r1′) where it is vacuous, `seen` (the cells the reader ran, so filed after that run was seen) and its
source. Outcomes: `F1@id`, `F1@e` (refuted by `F1` at that pair), `NC` (refuted by `NonCircular` with `F1` true),
`certified`, `exposure`, `timeout` (after one re-run), `other`, `error`. Where this file does not predict between
outcomes (a timeout, ruling 6), the rule allows several and the report pins what came. "Worked out" means by hand
from the relations and the kernel's code; "runner" with X010's exact runner; "on file" X010's outputs. An expectation
a run shows wrong is changed in a later commit whose message names the run.

### 6.1 A0, per cell

| Variant | Bound | Worlds | Expected | `NonCircular` | Seen in the reader's run | Source |
|---|---|---|---|---|---|---|
| Gm-A | both | all ten | timeout | (not reported) | E0 both, L0 box, N state, H0 both (first call, 20 s) | B1, filed as timeout (ruling 4) |
| Gl-B | `box` | all ten | `F1@id` | E0, L, N: NC-2b; H: true | E0, L0, N, H0 | worked out; B4 (N corrected) |
| Gl-B | `state` | E0, L, H | `F1@id` | E0, L: NC-2b; H: true | E0, L0 | worked out |
| Gl-B | `state` | N | `NC` | NC-2b | N | worked out |
| Gl-A | both | all ten | `exposure` (`Gl_L0`, model port `Gl_pA0`, target port `pA0`) | not computed | E0 box | worked out |
| Gh-N, Gh-R | `box` | all ten | `F1@id` | E0, L, N: NC-2b; H: true | E0, H0 | worked out |
| Gh-N, Gh-R | `state` | E0, L, N | `F1@id` | NC-2b | L001 | worked out |
| Gh-N | `state` | H0 | timeout | | H0 (`nc_semantic_recheck`, 32 s) | B8 |
| Gh-N | `state` | H001, H01, H05 | `F1@id` or timeout | true | | not predicted (B8) |
| Gh-R | `state` | H0 to H05 | `F1@id` or timeout | true | | not predicted (B8) |

How these were worked out (the stage 1 reasoning, kept where the runs bore it out):

- **`F1` for Gm-A** holds as an identity by the hand-working of stage 1 (the haplotypes carrying A receive A's
  copies over 2 whatever r), but the checker does not show it within the caps: every Gm-A cell the reader ran timed
  out in F1 (stages 1 and 3, subsets `[Gm_M]`, `[Gm_I_h, Gm_M]`), at 20 s, at 150 s and with no bounds, while X010's
  v4 Gm, word for word `PM`, settles in under a second. That is M7's first result on two-locus worlds (ruling 4) and
  is reported first (5.7).
- **`NonCircular`:** where the edit sets r alone (E0, L0 to L05, N) it moves no next share of A in one generation, so a
  cell whose `F1` holds is refuted by NC-2b; in H0 to H05 the edit sets the A survivals too, which move `pA1`.
- **`F1` for Gl-B and Gh at `id`:** neither map pins the start on the target side for the update component, so the
  state is free in [0, 1] (`box`) or on the simplex (`state`); a start with linkage disequilibrium makes A's share
  move with B's, which Gl's update does not give and Gh's (r = 0) gives differently on the haplotype shares. Under
  `box` the free state includes the empty population, where the target's `pA1` is free and Gl's is pinned, so Gl-B
  is refuted in N too (B4); only under `state` does N's neutrality make Gl's update the true marginal.
- **Gl-A:** `Gl_L0` reads `Gl_pA0`, whose image is in the footprint of none of `P1`, `G0_0`, `G0_1`; the exposure check
  refuses it before any conjunct is computed (B7).

### 6.2 A1 to A3, per cell (all under `state`)

| Alternative | Variant | Worlds | Expected | Source |
|---|---|---|---|---|
| A1 | Gm-A | all ten | timeout | by extension of B1 (not seen) |
| A1 | Gl-B | E0, L, H; N | `F1@e` (same subset as A0); `NC` | B2; the reader's L0 (same subset and witness, at `e_L0`) |
| A1 | Gh-N | E0, L, N; H | `F1@e`; `F1@e` or timeout | B2; the reader's L001 |
| A1 | Gh-R | E0, L001, L01, L05, N; H001, H01, H05; L0, H0 | `F1@e`; `F1@e` or timeout; `F1@id` or timeout | `Kr` is in the anchors; at `e_L0`, `e_H0` Gh's r = 0 is the world's (the reader's H0 under `box` timed out) |
| A2 | Gm-A | all eight | timeout | by extension of B1 |
| A2 | Gl-B | all eight | `F1@id` | the state is free at both pairs |
| A2 | Gh-N | L; H | `F1@id`; `F1@id` or timeout | `Kr` not anchored: r free on the target side |
| A2 | Gh-R | L001, L01, L05, H001, H01, H05; L0; H0 | `F1@e` or timeout; `F1@id`; `F1@id` or timeout | at `id` the base's r is 0 (Gh's) except for L0's and H0's bases (r = 1/2) |
| A3 | Gm4-X | E0, L, N; H | `NC`; certified | X010's v4 on file and the reader's control (another encoding) |
| A3 | Gm4-A | all ten | `exposure` | reading a leaves `Gm_pA0` unexposed |
| A3 | Gm4-B | E0, L, N; H | timeout or `NC`; timeout or certified | not predicted |
| A3 | Gl-X | all ten | `F1@id` | `PM` leaves `x0_0`, `x0_2`, `x0_3` free and has no simplex (in N its `pA1` is `pA0` over their sum) |
| A3 | Gl-A, Gl-B, Gh-N, Gh-R | as A0 under `state` | as A0 (Gh in H: `F1@id` or timeout) | `PM` is in none of their anchor lists |

Gl-A is `exposure` in every alternative. `NonCircular` is predicted as in A0 (NC-2b wherever the edit is r alone,
which is every A2 target).

### 6.3 At-state cells (A0's form, both bounds; A3's own variants where needed)

| Variant | A witness at W's state | No witness | Source |
|---|---|---|---|
| Gm-A | none | all ten | runner (Gm equals the truth in every world); the reader's E0 `box` |
| Gl-B, Gl-X | L0 to L05, H0 to H05 | E0, N | runner, (pA); the reader's L0 `box` |
| Gl-A | none: `exposure` in all ten | | worked out; the reader's E0 `box` |
| Gh-N, Gh-R | L001, L01, L05, H001, H01, H05, N | E0, L0, H0 (or timeout: not decided) | runner, (grain); the reader's N `box` (witness), E0 `box` (none, 16 s of 20), H0 `state` (timeout, Gh-R) |

### 6.4 Readings

(r2): `null` for every refutation at `id` in A0, A1 and A3 (X010's base); at `e_<tag>` the at-state value at W (so
(r2) = (r3) in A1); in A2 at `id` the at-state value at the base world. (r1′): `vacuous` for every Gl refutation in
E0, L0 to L05 and N (and in A2's H targets, where `Gl_L0` has no survival port). (r1), and (r1′) where not vacuous:
not predicted, pinned after the run of record. `pair_dependent`: false for Gl-B, Gl-X and Gh-N, true for Gh-R.
`no_receipt`: textual for Gm4-X only; `run_state` for every Gm and Gm4 cell. Runner: section 5.4.

### 6.5 The control

| Account | Worlds | Expected | Source |
|---|---|---|---|
| Gm (v4) | E0, L, N; H | `NC` (NC-2b); certified | on file; the reader's E0, H0 |
| Gl (v3) | all ten | `F1@id`, forward, subset `[Gl_L0]` | on file; the reader's E0 |
| Gh (v3) | E0, L, H001, H05, N | `F1@id`, forward, subset `[Gh_G0_3]` | on file; the reader's E0 |
| Gh | H0 | timeout | on file; the reader's H0 (38 s) |
| Gh | H01 | timeout or `F1@id` | on file timeout (20.6 s); the reader's run resolved it (6.3 of stage 1 allowed "timeout resolved") |

Witness values are reported, not asserted (X010 ran on another copy of the harness).

### 6.6 The operator

On M1 (b)'s G and O, both readings give G's namesakes and `O_Gen → [Gen, Kt]` (evidence 6a); on every target of
every alternative and at every at-state target, the maps of 4.3 and 3.7 under the labels of `expected_m7.json`
(`labels`); its parameters are the six of decision 10; two calls give equal output; every variant input it files
reads no `check` or `runner_cell` event and precedes every job set and check.

### 6.7 Counts, and what fixed them before the run

**The table below is the one filed before run 1 (a3d64b9).** Fifty-two of run 2's counts fall outside its ranges (13.4).
The test asserted ranges regenerated after run 1 (20a2faa). Since fix round 1 it asserts ranges over the settled cells
of each run (14.2). (Review 3.5.)

The counts per alternative, label and bound were generated from the per-cell rules of 6.1 to 6.4 by
`m7_driver.expected_count_table()` before any checker call and filed in `expected_m7.json` (`counts`) as
[least, greatest]; the test asserts each count of the run lies in its range. A selection (a single number where the
expectations fix the count):

| Alternative, label, bound | cells | cert. | timeout | exposure | F1 false | at id | at e | NC | pair indep. | (r1′) vac. | (r2) | (r3) | S0 pA | S0 grain | S2 pA | S2 grain | S2W pA | S2W grain | S3 pA | S3 grain |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A0, rule a, box | 30 | 0 | 10 | 10 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 7 |
| A0, rule a, state | 30 | 0 | 10–14 | 10 | 6–10 | 6–10 | 0 | 0 | 0 | 0 | 0 | 4–7 | 0 | 4–7 | 0 | 0 | 0 | 0 | 0 | 4–7 |
| A0, rule b, box | 30 | 0 | 10 | 0 | 20 | 20 | 0 | 0 | 10 | 6 | 0 | 15 | 8 | 15 | 0 | 0 | 0 | 0 | 8 | 15 |
| A0, rule b, state | 30 | 0 | 10–14 | 0 | 15–19 | 15–19 | 0 | 1 | 9 | 5 | 0 | 12–15 | 8 | 12–15 | 0 | 0 | 0 | 0 | 8 | 12–15 |
| A0, stated, box | 30 | 0 | 10 | 0 | 20 | 20 | 0 | 0 | 20 | 6 | 0 | 15 | 8 | 15 | 0 | 0 | 0 | 0 | 8 | 15 |
| A0, stated, state | 30 | 0 | 11–14 | 0 | 15–18 | 15–18 | 0 | 1 | 15–18 | 5 | 0 | 12–15 | 8 | 12–15 | 0 | 0 | 0 | 0 | 8 | 12–15 |
| A1, rule a, state | 30 | 0 | 10–15 | 10 | 5–10 | 0–2 | 5–8 | 0 | 0 | 0 | 4–7 | 4–7 | 0 | 4–7 | 0 | 4–7 | 0 | 4–7 | 0 | 4–7 |
| A1, rule b, state | 30 | 0 | 10–15 | 0 | 14–19 | 0–2 | 14–17 | 1 | 9 | 5 | 12–15 | 12–15 | 8 | 12–15 | 8 | 12–15 | 8 | 12–15 | 8 | 12–15 |
| A1, stated, state | 30 | 0 | 10–14 | 0 | 15–19 | 0 | 15–19 | 1 | 15–19 | 5 | 12–15 | 12–15 | 8 | 12–15 | 8 | 12–15 | 8 | 12–15 | 8 | 12–15 |
| A2, rule a, state | 24 | 0 | 8–15 | 8 | 1–8 | 1–2 | 0–6 | 0 | 0 | 0 | 1–8 | 0–6 | 0 | 0–6 | 0 | 0–6 | 0 | 0–6 | 0 | 0–6 |
| A2, rule b, state | 24 | 0 | 8–15 | 0 | 9–16 | 9–10 | 0–6 | 0 | 8 | 0 | 9–16 | 8–14 | 8 | 8–14 | 8 | 8–14 | 0 | 0–6 | 8 | 8–14 |
| A2, stated, state | 24 | 0 | 8–12 | 0 | 12–16 | 12–16 | 0 | 0 | 12–16 | 0 | 9–10 | 11–14 | 8 | 11–14 | 8 | 8 | 0 | 0 | 8 | 11–14 |
| A3, rule a, state | 30 | 0 | 0–4 | 20 | 6–10 | 6–10 | 0 | 0 | 0 | 0 | 0 | 4–7 | 0 | 4–7 | 0 | 0 | 0 | 0 | 0 | 4–7 |
| A3, rule b, state | 30 | 0–4 | 0–14 | 0 | 15–19 | 15–19 | 0 | 1–7 | 9 | 5 | 0 | 12–15 | 8 | 12–15 | 0 | 0 | 0 | 0 | 8 | 12–15 |
| A3, stated, state | 30 | 4 | 0–4 | 0 | 16–20 | 16–20 | 0 | 6 | 16–20 | 6 | 0 | 12–15 | 8 | 12–15 | 0 | 0 | 0 | 0 | 8 | 12–15 |

What fixed a count before any check ran, by how the checks were written (filed in `expected_m7.json`,
`fixed_before_run`):

- **A0 and A3, every label and bound: (r2) true, S2, S2W and `claim_at_world_state` are 0.** Fixed by the order
  `[id, e_<tag>]` (the F1 portfolio tries the contract's pairs in the order listed), by X010's base (`id` is the state
  of none of the ten worlds), and by anchor lists whose subsets do not change between the pairs (Gl-B, Gl-X, Gh-N,
  Gm-A) or, for Gh-R, whose anchor `Kr` holds the base's r = 1/4 at `id` where Gh has 0 (B2). A1 and A2 are run to
  show what these counts are when the order or the base is changed.
- **Every alternative and label: no certified cell is settled.** Fixed by decision 14 (Gm's certificates are no
  receipt, by the `run_state` mark of X009's Gm) and by Gm being the only account whose cells can be certified (B9).
- **NC-2b wherever `F1` holds in a target whose edit is r alone** (A0, A1, A3 in E0, L0 to L05 and N; A2 in every
  target). Fixed by the form: the start is written into the target, so the edit of those targets moves no next share
  of A in one generation.
- **`exposure` for Gl-A in every alternative and Gm4-A in A3.** Fixed by reading a of the footprint rule.
- **(r1′) vacuous for Gl's refutations outside the H worlds.** Fixed by the state variables (B5).
- **A1: (r2) = (r3).** Fixed by the order: the world at `e_<tag>` is W.
- **Not fixed by the writing:** S0 and S3 (they rest on the runner and the at-state witnesses), A2's (r2), Gh-R's
  pair in A1 and A2, every timeout, and (r1), (r1′) where not vacuous.

### 6.8 The counts set out for the owner

Stage 1's decision 18 (a rule reading the S2 count as "goes" or "does not go") is withdrawn (ruling 1): as built its
count was 0 under every label before any check ran, and its other branch could not occur (B2, B9). M7 is a
measurement, and nothing in it decides. The query kind for claims (A009: "claims, not mechanism parts, as what
should go down, needing a part map that lets one coarse part answer for several, a domain of states and a
bookkeeping flag") is already among the owner's open items: theory section 9, item 7, takes up the requests at the
end of theory section 6, which list "a query kind for claims (A009)". M7 adds evidence to that item and sends
nothing. [Marr:A]

What M7 states in what the present checker takes: the part map as anchor lists, and the domain of states as sorts
and bounds; two of A009's three needs (C5). The bookkeeping flag is not something the checker takes: `no_receipt`
is derived by the constructor (decision 14). The report ends with the counts under each alternative, label, bound,
reading of "settled" and runner reading, each marked with what fixed it before the run where something did, and the
first result on two-locus worlds (6.1, first row), for the owner to read against item 7. Section 13 gives them as
the run of record returned them.

## 7. Points M7's text leaves open, decided

| Point | Decision | Reason |
|---|---|---|
| Which thirty checks | decision 2: v4's Gm, v3's Gl and Gh, k = 1, the ten worlds | the README's results table (C8: its Gh rows name v2 and v3) |
| The target's form | decision 3 (A0), and X010's form as A3 | ruling 3 |
| Which Gm | decision 4 (A0); v4's in A3 | ruling 3 |
| Sorts and bounds | decisions 5, 6: `nonneg_real`; `box` and `state` on A0, `state` on A1 to A3 | ruling 3's cut |
| The base and the contract's order | A0, with A1 (order reversed) and A2 (a base that is a world) | rulings 2, 3 |
| Mode, caps | decision 7: `strengthened_v1`, 20000 / 40000 ms; a longer second cap, 60000 / 120000 ms, once, on A0's Gm-A cells | X010's; ruling 4 |
| Route | decision 8: the record, `compile_down` and `at_state` job sets | the constructor's route; filing order checkable |
| "by a person" | decision 9: the writer, `as: model`, reported as not a person's; in A3 X010's glossary | no person takes part |
| The footprint rule | decision 10: an operator, readings a and b | the sentence leaves exposure open; both run |
| Equal maps | decision 11: one variant, several labels | identity by content |
| The subset | kept in M7's own check event (`m7_subset`) | B6, ruling 7; `cells.py` unchanged |
| What a cell turned on | section 5.2; `exposure` read from the counterexample's kind | B7 |
| Whether the pair carries anything | `pair_dependent`, structural (5.2) | ruling 2 |
| The world-state readings for two loci | section 5.3, with vacuity, at-state timeouts not decided, solver-dependent readings pinned | ruling 6 |
| Which claim the runner checks | decision 13: (pA) and (grain), both | they differ for Gh in seven worlds |
| "Settled for the claim's own reason" | decisions 14, 15: S0, S1, S1′, S2, S2W, S3; none privileged | ruling 1 |
| Timeouts | a timeout is a result, recorded through the caps passed to the call; a timed-out call is re-run once and the cell read through the re-run (M6b's convention); a cell that times out twice is a timeout, counted apart and settled under no reading; where the expectations do not predict between a timeout and a verdict, both are allowed and the run pins which came | rulings 4, 6; theory 4.6 |
| The control | decision 16 | whether the figure on file reproduces |

## 8. Choices that are the owner's (theory section 9)

| Item | The choice here | Where |
|---|---|---|
| 2: boundary tag | `inside_beta`, stated by this writer for its own events and the variants, as M3 B4; not a judgment | 3.4 |
| 5: transport-only variants | separate variants, reported under labels; no family, no Pres | 4.4 |
| 6 (b): timed-out cells | re-run once, kept, counted apart, never a verdict | 7 |
| 7: the checker's mode | `strengthened_v1` only | 3.4 |
| 7: the requests of theory section 6, among them a query kind for claims (A009) | not decided here; M7's counts are set out for it (6.8) | 6.8 |
| 10: a machine adding variants by a footprint rule | run, its variants filed by the operator and reported beside the stated ones, not merged | 4.2 |

Each choice made here is **(the specification's own)**.

## 9. What M7's text cannot have built as written, and what is done instead

- **"by a person":** no person takes part; the writer states the maps and the report says so (4.1); A3 uses X010's
  own glossary, also a model's.
- **"the pair it was decided at"** for a cell refuted by `NonCircular` or exposure: there is none (5.2; M1 spec,
  section 8). For an `F1` refutation whose subset does not depend on the pair (every Gl-B, Gl-X and Gh-N
  refutation), the pair carries no information about where the claim failed: it is the first pair the portfolio
  tries, an effect of the order, and the report says so (5.2, A1; C6 (c)).
- **"M1's three world-state readings"** were defined on M1's one-locus target; here they are carried to two loci
  (5.3), with vacuity counted apart; with X010's base (r = 1/4, the state of none of the ten worlds) (r2) can be
  true only of a refutation decided at `e_<tag>`, which A1 and A2 are run to reach.
- **"the footprint rule"** is one sentence, tried on two variants (evidence 6a); as written (reading a) it leaves a
  coarse part's read port unexposed, which the checker refuses; reading b is added, knowing that refusal, and both
  are run (4.2).
- **"the count decides whether A009's query kind goes to the owner":** the query kind is already among the owner's
  open items (theory 9, item 7), so no count of M7 can send it; M7 sets out its counts for that item (6.8; C6 (b)).
- **"X010's 30 checks written again"** departs from X010 in three ways, not one (C6 (a)): one joint edit per world
  (decision 3), the removal of `PM` (decision 3) and `run.py`'s Gm in place of v4's (decision 4). A3 restores the
  second and third; the control runs X010's encoding as filed.
- **"Not shown: two-locus worlds"** (M7's "Shown doable by"): there is now a first result there (C6 (d)), against:
  the many-to-one anchor list of Gm does not settle within the caps tried (6.1; 13).

## 10. What this specification does not settle, and what cuts against it

- **Who wrote it.** The target, worlds and accounts are X010's; the bounds, the stated maps of A0 to A2, the
  readings, the alternatives' choices and every expectation are this writer's, who holds the gene-level answer and
  knew X010's verdicts, the footprint rule and, in stage 2, the reader's runs before filing. The stated maps equal
  the rule's for Gm and Gl; the agreement is not evidence that the rule matches a person's judgment (the swap
  audit's test, "a machine-fixed input gives the same verdicts as a person-stated one, on a case where the person
  does not hold the answer", is not met).
- **The base and the order decide much.** With X010's base and the order `[id, e_<tag>]`, S2 is 0 before any check
  (6.7). A1 and A2 show the counts under another order and another base; they are two readings among many, and
  A2's base is this writer's choice of a world.
- **The form decides NC.** With the start written into the target, the edit of six worlds (all eight in A2) is r
  alone, which moves no next share of A in one generation; NC-2b then refutes every account there whatever its claim.
  M1 (b)'s one-target form with the starts as edited components is not run (ruling 3 named the form with `PM` and
  v4's Gm instead).
- **Timeouts are the machine's as much as the checker's.** Which calls time out changes between runs on this machine
  (stage_2.md, from M6b); the report lists the cells read through a re-run so that a count that moves between runs
  shows which cells moved.
- **One mode.** `strengthened_v2` is not run; X010 ran none, and with no assigner it refutes every cell at NC-1
  (evidence section 2 for X008).
- **Two loci, one generation, ten worlds, one case.** k > 1 (X010's v2 ran k = 3) and other cases are not run.
- **No replay.** The record is written so that M3's replay could re-run it (the result of each check is
  `read_verdict`'s; the subset is beside it); M7's test does not replay it.
- **Equivalence of relations is textual** (M2 spec, section 8): two maps equal as sets but listed in another order
  would be two variants; the stated maps are listed in the rule's order so that this does not arise.

## 11. Stage 2: the plan as run

The reader's findings are answered in section 12. Then: X010's two files brought in (4d6c3ca) and the one-line
change to `test_manifest.py` (6dd7b67); the expectations, the stated transports and the inputs committed (a3d64b9)
in a commit before the code's (a20d48d), both in the same second (18:11:35 UTC, when run 1 began), so that the order
shown is an order of commits only (review 2.8), and before any M7 checker call; the test run once as the run of record
(`FABLE_SLA_SCALE=2.0 M7_REPORT_DIR=tests/fable_constructor/fixtures/m7/report PYTHONPATH=src .venv/bin/python -m pytest
tests/fable_constructor/test_m7.py -q -p no:cacheprovider`); the long second cap run once
(`PYTHONPATH=src .venv/bin/python tests/fable_constructor/fixtures/m7/m7_driver.py longcap
tests/fable_constructor/fixtures/m7/report/m7_longcap.json`), stored, and read by the test; what the solver chose
pinned after the run of record. The test makes about 450 checker calls (A0 100, A1 50, A2 40, A3 80, at-state about
110, control 30) with caps of 20 s a call and one re-run of a timed-out call; its run time is in section 13. **A
second agent re-runs the tests after the build** (milestones, "Rules for every milestone", first bullet; C9);
because which calls time out changes between runs, the re-run is read through the allowed outcomes and the list of
cells read through a re-run.

## 12. The reader's findings, answered

The reading is `.superpowers/bridge/m7_build/audit.md`; its numbers are kept. "Done" names where the answer is.

| # | Finding | Answer |
|---|---|---|
| B1 | Gm-A times out in F1 (20 s, 150 s, no bounds); X010's Gm settles in under 1 s | Accepted. Filed as timeout in every Gm-A cell, marked as seen in the reader's run; reported as M7's first result on two-locus worlds in the report's first lines, with the caps tried and the control beside it (5.7, 6.1); a longer second cap (60 s / 120 s) run once on A0's Gm-A cells (11, 13). |
| B2 | The pair is fixed by the contract's order, so (r2), S2 and c are 0 by construction | Accepted. Both orders are run (A0, A1); each refutation records whether its subset depends on the pair (`pair_dependent`, 5.2), and where it does not the pair is reported as an effect of the order; what fixed each count is stated (6.7). |
| B3 | The base and the form are run under one reading only | Accepted. A2 (a base that is a world) and A3 (X010's form: `PM`, v4's Gm) are run (3.7); `box` only on A0 (ruling 3's cut, stated). M1 (b)'s one-target form is not run (10). |
| B4 | Gl-B in N under `box` is refuted at F1 (empty population) | Accepted. Expectation corrected (6.1); 3.3 says `box` still gives empty-population witnesses and only `state` gives population states. |
| B5 | (r1′) is vacuously true for Gl | Accepted. A reading true only because the point carries no state variable is `vacuous`, reported and counted apart, and never settles (5.3, 5.5). `pA0` is not made a state variable. |
| B6 | `read_verdict` drops the subset | M7's own cell keeps it (`m7_subset` in the check event; 5.1); `cells.py` is not changed, so the result stays replay's. |
| B7 | An exposure refusal has no conjunct statuses | Accepted. `exposure` is read from the counterexample's kind; the report says Gl-A's (and Gm4-A's) other conjuncts are not computed (5.2). |
| B8 | Timeouts outside Gm, and none provided for at-state calls | Accepted. Gh-N H0 `state` filed as timeout (seen); Gh's other H cells under `state` allow `F1@id` or timeout; an at-state timeout leaves its reading not decided (5.3); the count table carries ranges (6.7). |
| B9 | Decision 18's "does not go" is unreachable | Accepted. Decision 18 is withdrawn (ruling 1); 6.8 sets the counts out with no rule. |
| B10 | The input value shapes fail the validator | Accepted. The shapes are given (3.5, item 2) and the test files them into a record (`test_inputs_are_accepted_by_the_record`). |
| B11 | Which component is the update component | Named for each account (3.2): `Gm_M`, `Gl_L0`, `Gh_G0_0` to `Gh_G0_3`; the textual rule is applied against each anchor, which gives v4's Gm `no_receipt` against `PM` (A3). |
| C1 | `id` in E0 is X010's base | Accepted (3.1). (r2) at `id` stays `null` with the reason "X010's base (not one of the ten worlds)"; under M1's convention it would be false and no count moves. |
| C2 | (r1) cannot be both "not predicted" and "expected false" | Accepted. (r1) and (r1′) are not predicted where not vacuous and are pinned after the run of record (5.3, 6.4). |
| C3 | `box` does not keep witnesses to population states | Accepted (3.3). |
| C4 | "NC fails every account where only r is edited" holds only where returned | Accepted. The claim is limited to what the checker returns: Gm-A's main cells time out before NC is reported, Gl-A's conjuncts are not computed (6.1, 6.7). |
| C5 | Two of A009's three needs, not three | Accepted (6.8): `no_receipt` is the constructor's, not the checker's. |
| C6 | Section 9 is incomplete | Accepted. Section 9 now names the three departures, the query kind already open, the pair that carries nothing, and the first two-locus result. |
| C7 | The footprint rule's readings and the stated maps | Accepted. 4.2 says the counterpart's definition is itself a reading and that reading b was written knowing reading a's refusal; 4.1 says stated and rule differ only in Gh in A0 to A2, and that the stated maps were written knowing the rule; A3's stated maps are X010's glossary, written before the rule. |
| C8 | X010's README names v2, v3 for Gh | Accepted (decision 2): v3 is this file's choice. |
| C9 | The second agent's re-run is not in the plan | Accepted (11). |
| W1 | 5.2's `exposure` row gives two tests | Kept the second: the counterexample's kind (5.2). |
| W2 | `ExposureDefect`'s fields | The report names both: `target_port` (the model port) and `offending_source_ports` (the target port) (5.2). |
| W3 | Section 2 lists survivals aa, Aa, AA and BB last; M4 lists AA, Aa, aa first | Both are right; section 2 follows X010's `wA[c]`, c the number of A copies (0, 1, 2), so `[1, 19/20, 361/400]` is aa, Aa, AA. |
| W4 | 6.2's "turned on: `no_receipt` 4" and "certified 4" read as results | Withdrawn with stage 1's section 6; the new counts are ranges generated from the per-cell rules, each rule naming its source and whether it was seen (6, 6.7). |

## 13. As built

Written after the run of record. "Run 1" is the first run of `test_m7.py` alone (2026-12-17, 18:11 to 19:00 UTC);
"run 2" is the run of record: the whole `tests/fable_constructor` folder, with `M7_REPORT_DIR` set to
`fixtures/m7/report/` (19:26 to 20:42 UTC). Both ran on the checker at commit bbe94755 with a clean tree (Python
3.12.3, z3 5.5.0.0, clingo 5.8.3, pydantic 2.14.4), with `FABLE_SLA_SCALE=2.0`.

### 13.1 What is built

| File | What it is |
|---|---|
| `src/fable_constructor/footprint.py` | the footprint rule as an operator (4.2): `footprint_anchors(target, model, target_writes, model_writes, port_map, reading)`, readings a and b, and `FootprintRefusal` (`no_counterpart`, `no_holder`, `no_image`, `reading`) |
| `tests/fable_constructor/fixtures/brought_in/x010/run.py`, `run_v4.py` | X010's two files, unchanged (sha256 in `MANIFEST.json`, `"for": "M7"`) |
| `tests/fable_constructor/fixtures/m7/compile_m7.py` | the targets and accounts of 3.1 to 3.3 for each alternative, form and bound setting; the at-state form; the control through `run_v4.build_spec` |
| `tests/fable_constructor/fixtures/m7/transports_m7.json`, `inputs_m7.json`, `expected_m7.json` | the stated transports (spec form: this writer; X010 form: X010's glossary; both `as: model`), the inputs (with the value shapes of 3.5), the expectations and their counts |
| `tests/fable_constructor/fixtures/m7/m7_driver.py` | the route of 3.5 through the record, the readings of 5.2 to 5.5, the report, the long second cap, the pinning |
| `tests/fable_constructor/test_m7.py` | in stage 2: 21 tests (9 that call no checker, 10 over the run, 2 over stored files). Since fix round 1: 34 tests (14.2). |
| `tests/fable_constructor/fixtures/m7/report/` | run 2's `m7_cells.json` (with the record's head, seq 1516), `m7_report.txt` and `m7_longcap.json`. Since fix round 1 it also holds run 2's record and the long cap's record, compressed (`m7_record.jsonl.xz`, 234 KB of 67.6 MB; `m7_longcap_record.jsonl.xz`), and sidecars read from those records that name the mode, checker and caps (`provenance.json`, `m7_longcap_provenance.json`). |
| `tests/fable_constructor/fixtures/m7/pinned_from_run_of_record.json` | what the solver chose in run 2: per main cell the outcome, subset, pair and (r1) to (r3) |
| fix round 1 | `indep_text_m7.py`, `compiled_digests_m7.json`, `runs_on_hand_m7.json`, `report_run1/m7_cells.json.xz` (run 1's cells, kept by the builder in its scratch space and brought in), `report_run3/` (this round's run); see 14.2 |

One earlier milestone's file changed, in its own commit: `test_manifest.py`'s exclusion tuple gained
`"brought_in/x010/"` (one line; 6dd7b67). `src/fable_harness/`, `cells.py` and `record.py` are unchanged.

Choices made in building, not fixed above:

- **The subset (ruling 7)** is kept in M7's own check event, under `m7_subset` (the first call's and the re-run's
  `F1Counterexample.subset_U`), beside `result`, which is `read_verdict`'s unchanged; `cells.py` is not changed.
- **`no_receipt` from `run_state`** is read from M4's parse of `fixtures/m4/x009.l3`, filed as a source in the
  record before any check.
- **At-state cells:** A3's Gl-A, Gl-B, Gh-N and Gh-R read A0's at-state cells (5.3); A3's own variants get at-state
  cells of A3's form only where one of their cells needs one (20 calls: Gl-X 10, Gm4-B 10).
- **S2W** (5.5) is computed beside S2; it differs from S2 only in A2.
- **Exposure** is read from the counterexample's kind; both `target_port` and `offending_source_ports` are kept.

### 13.2 The first result on two-locus worlds (ruling 4; corrected in fix round 1, rulings 3 and 4)

**Headline.** At these caps, showing the many-to-one identity through the step does not settle, under either
encoding. Fix round 1 replaced the stage 2 wording, "Gm-A settles in no cell, while the control's Gm settles in
under a second", because the two calls ask different questions (review 1.2).

**Gm-A.** Gm is written with the many-to-one anchor list `Gm_M -> [P1, G0_0, G0_1]`. Every Gm-A cell timed out on
both calls at 20 s a call, in run 1, in run 2 and in the second agent's run:
- A0: 20 of 20. In run 2, 17 timed out in `f1_stage3_bfs_le2` and 3 of the H worlds under `box` in
  `f1_stage1_folded_forward`.
- A1: 10 of 10.
- A2: 8 of 8.

At the long second cap (60 s a call, 120 s a loop, once, no re-run; 19:03 to 19:25 UTC), all 20 of A0's cells
time out again, every one in `f1_stage3_bfs_le2` (`m7_longcap.json`). [Marr:A]

**The control's Gm is another question.** It is X010's v4 Gm. Its glossary maps `PM -> Gm_M`. `PM`'s relation is
`Gm_M`'s text without the prefix, word for word, so the control's F1 compares Gm with a copy of itself, which X010
added to the target for that purpose. Gm-A's F1 has to show that `Gm_M` equals the sum of two haplotype updates once
`x1_0`, `x1_1` and r are eliminated (review 1.2).

The control's Gm settled in every world in run 1 and run 2:
- NC-2b in E0, L0 to L05 and N;
- certified in H0 to H05.

It is not always fast:
- X010's filed H001 took 6.01 s.
- The second agent's run took 5.39 s in H01 and timed out on both calls in H05 (review 2.2).

**The like-for-like control (14.1).** This is X010's encoding with `Gm_M -> [P1, G0_0, G0_1, P0]`. The second agent's
calls refuted it at E0, at a degenerate point (subset `[Gm_I_1, Gm_M]`, backward), and timed out at H01. Section
14.1 gives this round's run.

**The reviewer's experiments (review 1.2), none run by the test.** These do not decide the timeout:
- bounds;
- sorts;
- the joint edit;
- λ against a glossary;
- adding `Kr` to Gm-A's anchors.

Wherever `Gm_M` must be shown equal to the step, the solver either finds a degenerate point (where `P0` is an
anchor) or times out. The timeout belongs to the many-to-one anchor list at these caps. It does not belong to the
claim, which is true by hand and by X010's runner in all ten worlds, and it does not belong to how `compile_m7.py`
writes the cell. [Marr:A]

**Against this.** Most namesake and one-to-one lists settle in about a second, but not all (review 2.1). In run 2, 40
of the 219 settled main cells took more than 1 s on the call read, and 41 if the first call of a cell read through its
re-run counts:
- Seven of Gh-R's cells in A1 and A2 took 9.2 to 10.5 s.
- Most of the rest took 1 to 2 s.
- The longest single calls outside these were A1 Gh-N in H0 (5.8 s) and A3 Gh-R in H001 (5.5 s).
- Gh in the H worlds sometimes settles only on the re-run. A0 Gh-N H01 settled after first calls of 20.7 s and
  21.2 s, and the second agent's run read four other Gh cells through a re-run.

Gh-N, Gh-R and Gl-B are refuted by `F1` in every world where they do not time out. X010's own anchor lists of A3
(Gm4-X `Gm_M -> [PM]`, Gl-X) settle in all ten. Gl-B under `state` in H0 to H05 times out in every run on hand (A0,
A1, A3); under `box` it is refuted at `id`.

**Gm4-B (A3, rule b) is reported apart.** It is refuted at `id` in all ten worlds, subset `[Gm_M]`. The witness is
backward and its start shares do not sum to one: `x0_1` is not mentioned by v4's `M`, and the witness puts
`pA0 = 1/2` with the other three start shares at 0. This is a refutation off the simplex and says nothing about the
account. Stating the bound does not change that (review 2.6):
- With the bound over v4's own ports, the second agent's call is still refuted off-world in E0, on subset
  `[Gm_I_1, Gm_M]`, at a point of no world.
- It times out in H01.

Section 14.1 gives the cells `Gm4-Bv` of this round's run. Every count that includes Gm4-B's cells is given with them
and without them (13.4).

So, within these caps, the present checker:
- does not settle a claim whose coarse part answers for several fine parts at once, under this specification's
  encoding or X010's;
- settles one-to-one claims at the cost of the pair that decides them.

The timeouts are this machine's under these caps. Nothing shows that a longer cap would not settle them (13.6).
[Marr:A]

### 13.3 The thirty checks under each alternative (run 2)

Outcomes per variant, all ten worlds (A2: its eight targets), as returned:

| Alternative | Gm-A | Gl-B | Gl-A | Gh-N | Gh-R |
|---|---|---|---|---|---|
| A0, `box` | timeout 10 | F1@id 10 | exposure 10 | F1@id 10 | F1@id 10 |
| A0, `state` | timeout 10 | F1@id 5, NC 1 (N), timeout 4 (H) | exposure 10 | F1@id 10 | F1@id 10 |
| A1, `state` | timeout 10 | F1@e 5, NC 1 (N), timeout 4 (H) | exposure 10 | F1@e 10 | F1@e 8, F1@id 1 (L0), timeout 1 (H0) |
| A2, `state` | timeout 8 | F1@id 8 | exposure 8 | F1@id 8 | F1@id 2 (L0, H0), F1@e 6 |

A3 (X010's form, `state`): Gm4-X NC 6 (E0, L0 to L05, N; NC-2b), certified 4 (H); Gm4-A exposure 10; Gm4-B F1@id 10;
Gl-X F1@id 10; Gl-A exposure 10; Gl-B F1@id 5, NC 1 (N), timeout 4 (H); Gh-N F1@id 10; Gh-R F1@id 10.

The control (X010's thirty as filed): Gm as filed (NC-2b 6, certified 4); Gl refuted at `id` in all ten, subset
`[Gl_L0]`, forward, as filed; Gh refuted at `id` (`[Gh_G0_3]`, forward) in eight worlds and timed out on both calls in
H001 and H05 (`nc_semantic_recheck`). On file, H0 and H01 timed out; in the reader's run H0 timed out and H01 was
refuted; in run 1 H0 was read through its re-run as refuted and H01 timed out; in run 2 H0 and H01 were refuted on the
first call. In the second agent's run, Gh in H001 and H05 was refuted, and the control's Gm in H05 timed out on both
calls where every other run certified it (review 2.3). Which of the control's H cells time out at X010's caps
changes from run to run, Gm's as well as Gh's. Gl's cells reproduce, and so do the E0, L and N cells of Gm and Gh.

**Pair dependence (ruling 2).** Every Gl-B, Gl-X and Gh-N refutation has a subset whose components and anchors the
edit does not replace (`pair_dependent` false): the pair it was decided at is the first the portfolio tries, as A1
shows (the same refutations move from `id` to `e_<tag>` when the order is reversed). Gh-R's refutations depend on the
pair (`Kr` is replaced): in A1 and A2 they are decided at `e_<tag>` except in L0 and H0, where they are decided at
`id`, and in A1's H0 in run 2 the cell timed out (in run 1 it was read through its re-run as F1@id). [Marr:A]

**The world-state readings.** (r1) is false for every `F1` refutation of the run; (r1′) is false or vacuous (vacuous
for Gl-B outside the H worlds, as fixed by the state variables; in A2 for all of Gl-B's). (r2) is `null` at `id`
under X010's base (A0, A1's `id` cells, A3) and is true only where the refutation was decided at `e_<tag>` (A1) or at
A2's base world. (r3), from the at-state cells: Gh has no witness at the state of E0, L0, H0 (where its grain-level
claim holds) and has one in the seven other worlds; Gl-B has one in L0 to L05 and H0 to H05 and none in E0 and N; Gm-A
has none in any world, under either bound; Gl-A is refused for exposure there too. Of A3's own: Gl-X has a witness in
eight worlds, none in E0 and N; Gm4-B has none in any. No at-state cell timed out on both calls.

### 13.4 The counts (run 2)

Per alternative, label and bound, as `m7_cells.json` (`counts`) gives them. "(r1′) vac." counts vacuous readings
apart; "re-run" counts cells read through a re-run. No cell is settled under S1 or S1′ ((r1) and (r1′) are never
true), so those columns, 0 in every row, are not shown. Counted apart, "settled under S1′ by vacuity only" (under
either runner reading) is 4 in the rule b and stated rows of A0, A1 and A3 and 8 in A2's: Gl-B's refutations in worlds
where its claim fails, whose (r1′) is vacuous; (r1) is never vacuous.

| Alternative, label, bound | cells | cert. | timeout | exposure | F1 false | at id | at e | NC | pair indep. | (r1) | (r1′) | (r1′) vac. | (r2) | (r3) | S0 pA | S0 grain | S2 pA | S2 grain | S2W pA | S2W grain | S3 pA | S3 grain | re-run |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A0, rule a, box | 30 | 0 | 10 | 10 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 7 | 0 |
| A0, rule a, state | 30 | 0 | 10 | 10 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 7 | 0 |
| A0, rule b, box | 30 | 0 | 10 | 0 | 20 | 20 | 0 | 0 | 10 | 0 | 0 | 6 | 0 | 15 | 8 | 15 | 0 | 0 | 0 | 0 | 8 | 15 | 0 |
| A0, rule b, state | 30 | 0 | 14 | 0 | 15 | 15 | 0 | 1 | 5 | 0 | 0 | 5 | 0 | 11 | 4 | 11 | 0 | 0 | 0 | 0 | 4 | 11 | 0 |
| A0, stated, box | 30 | 0 | 10 | 0 | 20 | 20 | 0 | 0 | 20 | 0 | 0 | 6 | 0 | 15 | 8 | 15 | 0 | 0 | 0 | 0 | 8 | 15 | 1 |
| A0, stated, state | 30 | 0 | 14 | 0 | 15 | 15 | 0 | 1 | 15 | 0 | 0 | 5 | 0 | 11 | 4 | 11 | 0 | 0 | 0 | 0 | 4 | 11 | 1 |
| A1, rule a, state | 30 | 0 | 11 | 10 | 9 | 1 | 8 | 0 | 0 | 0 | 0 | 0 | 7 | 7 | 0 | 7 | 0 | 7 | 0 | 7 | 0 | 7 | 0 |
| A1, rule b, state | 30 | 0 | 15 | 0 | 14 | 1 | 13 | 1 | 5 | 0 | 0 | 5 | 11 | 11 | 4 | 11 | 4 | 11 | 4 | 11 | 4 | 11 | 0 |
| A1, stated, state | 30 | 0 | 14 | 0 | 15 | 0 | 15 | 1 | 15 | 0 | 0 | 5 | 11 | 11 | 4 | 11 | 4 | 11 | 4 | 11 | 4 | 11 | 0 |
| A2, rule a, state | 24 | 0 | 8 | 8 | 8 | 2 | 6 | 0 | 0 | 0 | 0 | 0 | 8 | 6 | 0 | 6 | 0 | 6 | 0 | 6 | 0 | 6 | 0 |
| A2, rule b, state | 24 | 0 | 8 | 0 | 16 | 10 | 6 | 0 | 8 | 0 | 0 | 8 | 16 | 14 | 8 | 14 | 8 | 14 | 0 | 6 | 8 | 14 | 0 |
| A2, stated, state | 24 | 0 | 8 | 0 | 16 | 16 | 0 | 0 | 16 | 0 | 0 | 8 | 10 | 14 | 8 | 14 | 8 | 8 | 0 | 0 | 8 | 14 | 0 |
| A3, rule a, state | 30 | 0 | 0 | 20 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 7 | 0 |
| A3, rule b, state | 30 | 0 | 4 | 0 | 25 | 25 | 0 | 1 | 15 | 0 | 0 | 5 | 0 | 11 | 4 | 11 | 0 | 0 | 0 | 0 | 4 | 11 | 0 |
| A3, stated, state | 30 | 4 | 0 | 0 | 20 | 20 | 0 | 6 | 20 | 0 | 0 | 6 | 0 | 15 | 8 | 15 | 0 | 0 | 0 | 0 | 8 | 15 | 0 |

The "stated" rows are this writer's maps, not a person's. In A0 to A2 they equal rule b's for Gm and Gl, so they
differ from rule b only for Gh (4.1; review 3.4). In A3 they are X010's glossary.

**Gm4-B apart (ruling 4).** Without Gm4-B's ten cells, A3 rule b `state` has 20 cells, of which:
- `F1 false` 15, decided at `id` 15;
- pair-independent 5;
- (r3) 11;
- S0 pA 4 and S0 grain 11, the same for S3;
- the other counts as in the row above.

Gm4-B's cells add 10 refutations at `id` and 10 pair-independent subsets. They add nothing to (r3), S0 or S3: Gm's
claim holds, and Gm4-B has no witness at any world's state.

**The counts filed first (review 1.5, 2.4).** Fifty-two of run 2's counts fall outside the ranges filed before any
run (a3d64b9). Among them:
- S0 pA in A0 and A1, stated and rule b, under `state`: filed 8, returned 4. With S3 and S0 grain, these follow
  from Gl-B's H cells timing out.
- A1's (r2), (r3), S2 and S2W.
- A2's (r1′) vacuous: filed 0, returned 8.
- A3 rule b's `F1 false`: filed 15 to 19, returned 25, from Gm4-B.

The full list is the second agent's `exp_a3d64b9.json`, recomputed by this builder from the two files. The test of
stage 2 asserted ranges regenerated after run 1. "With the expected counts filed first" therefore holds as an order
of filing, not as counts that held.

Read against 6.7: what was fixed before the run held (S2, S2W and (r2) are 0 in A0 and A3; no certified cell is
settled, A3's four certificates being Gm4-X's, which carry `no_receipt`; NC-2b where `F1` holds and the edit is r
alone; exposure for Gl-A and Gm4-A). Run 1's counts differ from run 2's only in A1 (Gh-R in H0: F1@id in run 1, so
A1's rule a and rule b rows had one more refutation at `id` and one fewer timeout) and in the re-run column. Run 1's
cells are kept since fix round 1 (`report_run1/m7_cells.json.xz`), so a reader can check this; before then no file
supported it (review 2.5). The
table in 6.7 is as filed before run 1; the ranges the test asserts were regenerated after run 1 (13.5) and are in
`expected_m7.json`. These counts are set out for the owner's item 7 (6.8); M7 reads none of them as deciding.
[Marr:A]

### 13.5 Expectations changed after a run

After run 1 (commit 20a2faa, naming it; driver change d3e40c4): Gl-B under `state` in H0 to H05 (A0, A1, A3) was
filed as refuted at the pair and timed out: now `timeout`; A0's Gh-N in H0 under `state` was filed as timeout (the
reader's run) and was refuted at `id`: both allowed; Gm4-B was not predicted (timeout, NC or certified allowed) and
was refuted at `id` in all ten: now F1@id with `pair_dependent` false; the control's Gh in H0 was filed as timeout
and was read through its re-run as refuted: both allowed; A2's Gl-B (r1′) is vacuous; the counts were regenerated;
the expected count of cells read through a re-run ranges over all cells.

After run 2 (commit 3c5631c, naming it): the control's Gh in H001 and H05 was filed as refuted at `id` (on file, in the
reader's run and in run 1) and timed out on both calls: both allowed. Both runs' cells pass the expectations as now
filed and the pinned choices. This was checked offline against run 1's cells, which this builder kept in its
scratch space and which are kept in the repository since fix round 1 (review 2.5). No other expectation was changed
after a run.

This pattern did not converge: the second agent's run would have needed a third change, for the control's Gm in
H05 (review 1.1). Fix round 1 replaced it with ruling 1's form of expectation (14.2).

### 13.6 Run times, test results, and what the tests do not show

Run 1 (`test_m7.py` alone): 49 min, about 2921 s of checker calls, 1517 events; 3 failed (the expectations of 13.5),
16 passed, 2 skipped. Run 2 (the folder): 76 min 53 s; 308 passed, 1 failed (`test_control_as_filed`, 13.5), 1 skipped
(`test_pinned_from_run_of_record`, before the pin existed); M7's checker calls took about 3092 s. The long second cap
took 23 min. `test_m7.py` alone takes about 50 minutes; most of it is Gm-A's timeouts (about 76 calls of 20 s, each
run twice).

The second agent's run (`test_m7.py` alone, at c113752, 20:48 to 21:38 UTC) took 50 min 01 s, with about 2985 s of
checker calls. It had 1 failure and 20 passes; the failure was the control's Gm in H05 (review 0). Run 3, this round's
run, is in 14.3.

What the tests do not show:

- **Replay.** The record is written so that M3's replay could re-run it. No test replays it. Before fix round 1 the
  record was not kept, so replay was impossible from what was kept (review 1.6). Since then run 2's record is kept,
  and the cells are derived from it again with no checker call (14.2).
- **Timeouts are the machine's.** Over run 1, run 2 and the second agent's run, five cells changed between a timeout
  and a settled outcome (review 2.7; `runs_on_hand_m7.json`):
  - A1 Gh-R H0;
  - the control's Gh in H001, H01 and H05;
  - the control's Gm in H05.

  No main outcome other than A1 Gh-R H0 moved, and no at-state outcome moved. The cells read through a re-run changed
  in each run. The reader's timeout of A0's Gh-N in H0 did not recur in any of the three.
- **The pin test checks reproduction, not correctness (review 1.7).** Its pins are run 2's choices, so against run 2
  it cannot fail. Against another run it shows whether the solver's choices reproduce where the outcome is the same.
  In the second agent's run, all 148 F1 witnesses reproduced. It cannot show that a pin is right.
- **That a longer cap would not settle Gm-A.** Two caps were tried; a third is not run.
- **That the stated maps are a person's**, or that the rule matches a person's judgment (section 10).

A second agent re-runs the tests after this build (section 11).

### 13.7 "Done when", item by item (fix round 1, ruling 10; review 1.8)

| M7's item | What is shown | What is narrower |
|---|---|---|
| "All 30 are run" | Every row is run under every alternative and label. The control and, since fix round 1, the like-for-like control and Gm4-Bv are run too. | Nothing narrower. |
| "each reported with its verdict" | An outcome for each cell. | 51 of 270 main cells timed out in run 2: A0 24, A1 15, A2 8, A3 4. For the Gm row (10 of the 30) no verdict was returned in any world in this specification's form. Gm4-X's verdicts in A3 are against `PM`, a copy of itself (13.2). |
| "the pair it was decided at" | The pair of every F1 refutation. | For pair-independent subsets (Gl-B, Gl-X, Gh-N and Gm4-B), the pair is the first one the contract lists (5.2), as A1 shows. |
| "what it turned on" | One label per cell. | 51 cells carry "timeout". |
| "M1's three world-state readings" | All three for every F1 refutation. | (r2) is null at every refutation at `id` under X010's base, by construction (A0, A3, and A1's `id` cells). (r1) is never true; (r1′) is false or vacuous. In A0 and A3 only (r3) carries information. For Gh at H0, (r3) rests on at-state calls that finish in 37 to 40 s against a 40 s loop cap. |
| "with the expected counts filed first" | The counts were filed first, as an order of commits. | 52 of them did not hold and were regenerated after run 1 (13.4). The expectations' commit and the code's were made in the same second (11). Since fix round 1, the counts are asserted over settled cells, as ranges that follow from the per-cell expectations (14.2). |
| "the footprint rule's variants reported beside the person's" | The rule's variants are reported beside the stated ones. | No person took part. In A0 to A2, the stated maps of Gm and Gl are rule b's, written by a model that knew the rule, so "beside" has content only for Gh (A0 to A2) and in A3 (X010's glossary) (4.1, 10). |
| "the count decides whether A009's query kind goes to the owner" | Not done, by ruling 1 of stage 2: the query kind is already the owner's open item (6.8). | Not applicable. |

## 14. Fix round 1: what was changed, and run 3

A second agent re-ran `test_m7.py` at c113752 and read the build (`.superpowers/bridge/m7_build/review.md`). Its run
had 1 failure and 20 passes. The failure was the control's Gm in H05, which timed out on both calls. The coordinator's
rulings are in `fix_round_1.md`, in the same folder. The changes were committed in this order:
1. the expectations and controls (bff6a7f);
2. the code (8517092);
3. one run, run 3 (b227aa1);
4. this section and section 13 corrected.

"Run 3" is `test_m7.py` alone at 8517092, 2026-12-17, 22:10 to 23:06 UTC, with `M7_REPORT_DIR` set to
`fixtures/m7/report_run3/`.

### 14.1 The cells added (rulings 3 and 4)

**The like-for-like control (`control_step`, ten worlds).** This is X010's encoding as `run_v4.build_spec` writes it:
`PM` in the target, real sorts, no bounds, X010's knob edits and `auto_exclude_other_edits`. Its glossary is
rewritten as a λ transport, with `Gm_M -> [P1, G0_0, G0_1, P0]` in place of `PM` (`compile_m7.control_step_spec`).

**Gm4-Bv (A3, `state`, ten worlds).** This is Gm4-B's map with decision 6's state bound written over v4's own ports
in `Gm_M`: `(Gm_pA0 - Gm_x0_0) >= 0` and `Gm_pA0 + Gm_x0_2 + Gm_x0_3 == 1`. `PM` is in no Gm4 anchor list and is
unchanged.

**What was filed.** Both were filed after the second agent's two calls on each were seen (E0 refuted, H01 timed out).
For every world the filed outcome, if the cell settles, is `F1@id`. The reason: the backward subset
`[Gm_I_1, Gm_M]` does not hold `Gm_P0`, so `M`'s implicit `x0_1` (`pA0 − x0_0`) is tied to `Gm_I_1`'s `x0_1` in no
world.

**Run 3.** Both settled as filed in E0, L0 to L05 and N, and both timed out on both calls in the four H worlds.

| Cells | E0, L0 to L05, N | H0, H001, H01, H05 |
|---|---|---|
| like-for-like control | F1@id in under 0.6 s, subset `[Gm_I_1, Gm_M]`, backward | timeout, `f1_stage1_folded_forward` |
| Gm4-Bv | F1@id in 0.6 to 1.7 s, subset `[Gm_I_1, Gm_M]`, backward | timeout, `f1_stage3_bfs_le2` |

In every one of these witnesses, `pA0 − x0_0` differs from the `x0_1` that `Gm_I_1` writes:
- E0: the like-for-like control has 0 against 9/20, and Gm4-Bv has 1 against 9/20.
- L0 to L05 and N: −1 against 0 under real sorts, and 1 against 0 under the bound.

The model's own `P0`, which is not in the subset, forbids such a point. So these refutations are at points the
model's own organization excludes, and say nothing about the account. Where no such point is found (the H worlds),
the solver times out.

This holds under X010's encoding (real sorts, no bounds, `PM` in the target) as under this specification's: anchored
to the step, Gm's claim is not settled at these caps. The control's Gm, anchored to `PM`, settled as filed in all ten
worlds in run 3 (H01 in 4.5 s). [Marr:A]

### 14.2 What the tests now assert (rulings 1, 2 and 5 to 9)

**Expectations.**
- Each cell files `settles_as`, the one outcome it must have if it settles, and nothing about whether it settles.
  A timed-out cell passes, whichever cell it is.
- Where the filed rule names them, a settled cell must also have its clause (`nc`), its pair-dependence and the
  vacuity of (r1′).
- A reading resting on an at-state call that timed out is "not decided" and counts as not true.
- Gm-A files NC (NC-2b) where the edit is r alone and certified in the H worlds. The claim holds by hand and by the
  runner, and NC-2b refutes every account whose F1 holds where only r is edited (6.7). This is ruling 1's "certified"
  read with 6.7.
- Gl-B's twelve H cells under `state` file their refutation of before run 1. A cell whose rule allowed two outcomes
  files the settled one of the two.
- The control's Gh has one rule, with subset `[Gh_G0_3]` and direction forward, in all ten worlds.

**Counts.**
- The live test computes the counts over the settled cells. It compares them with
  `expected_count_table(timed_out, at_timed_out)`, the ranges the per-cell expectations give for the cells that
  settled in that run.
- `timeout`, `turned on: timeout` and `read through re-run` are reported and asserted by nothing.
- `expected_m7.json` files the table for the case where every cell settles.
- A3 rule b is also counted without Gm4-B.

**What run 2 showed** is asserted by static tests over its stored files: the counts (13.4's table), which main,
at-state and control cells timed out, and the Gm-A line of its report. The same rules and count check are applied
statically to run 2's and run 3's stored cells.

**The compile.** Two tests fix it:
- `indep_text_m7.py` compares all 4312 relations of the ten worlds, two forms, four organizations, two bound settings,
  both bases and the at-state form with `run.py`'s and `run_v4.py`'s text and decision 6's conjuncts, pins, knobs and
  edit values. The second agent wrote the core of it; it does not import `compile_m7`.
- A digest of each of the 600 compiled specs, with its caps, is compared with `compiled_digests_m7.json`, taken
  from the code after it was written.

Run on a copy, the 24 mutations of review 1.4 were all noticed by the M7 tests that call no checker, except the
manifest's `table_prefix`, which `test_manifest.py` notices. Among the 24 are the ten compile mutations and the four
static ones that passed before: the writer as "person", the manifest's `for`, the manifest entry removed and Gl's
update components emptied.

**The record (ruling 6).**
- Run 2's record and the long cap's are kept, xz-compressed (234 KB and 40 KB). So is run 3's (241 KB).
- A static test loads each with the stored head as its head file, so M3's `Record.load` checks the chain and the
  head. It then derives every stored cell from the record with no checker call. Run 2's 270 main, 120 at-state and 30
  control cells, and run 3's 440 cells, are derived exactly.
- Run 3's cells file carries a `provenance` block, naming the mode, the checker, the caps, the re-run and the long
  cap, and every cell names it. Run 2's files predate this, so sidecars read from their records name the same, and a
  test checks both against the records.
- The report's first block (filed in `expected_m7.json`, `report_head`) names the mode, commit, versions and caps,
  and what the milestone does not show. A test compares it whole.

**The runs on hand (ruling 2).** `runs_on_hand_m7.json` (143 KB) gives, per cell, the outcome, timeout stage and
seconds in run 1, run 2, the second agent's run and run 3. Its writer and source are stated per run.

**The pins (ruling 7).** The pins stay run 2's. The test is a check of reproduction between two runs. Cells whose
outcome moved against the pins are listed in the report and printed by the test.

**The report (ruling 9).** It now leads with:
- the filed block;
- the timeouts of the run;
- the cells that moved in the runs on hand;
- the cells that moved against the pins.

Then come the two-locus result as reworded, Gm4-B apart, and Gm4-Bv. Each cell line carries the conjuncts, the
counterexample kind, the settled marks and where the witness is. Counts are marked with what fixed them before the
run.

### 14.3 Run 3

**Result:** 31 passed, 3 skipped, in 55 min 39 s, with about 3303 s of checker calls and 1557 events. The three skips
are the static tests over `report_run3/`, which ran before the run wrote it. After the run, the 22 static tests,
including those over run 3's files, passed. Then the tests of the folder that call no checker were run (14.4).

**What reproduced.** Every main and at-state outcome is run 2's, except A1 Gh-R in H0. That cell timed out in run 2 and
in the second agent's run, and was refuted at `id` in run 3, as in run 1. It is the one cell that moved against the
pins, and the report lists it. Where the outcome matched the pins, every subset, pair and reading matched.

**What timed out:**
- 50 of the 270 main cells: Gm-A's 38 and Gl-B's 12 H cells under `state`, as in every run.
- no at-state cell;
- the control's Gh in H01 and H05;
- the four H cells of the like-for-like control and of Gm4-Bv.

**What moved.** Over the four runs on hand, five cells moved between a timeout and a settled outcome:

| Cell | run 1 | run 2 | the second agent's run | run 3 |
|---|---|---|---|---|
| A1 Gh-R H0 | F1@id | timeout | timeout | F1@id |
| control Gh H001 | F1@id | timeout | F1@id | F1@id |
| control Gh H01 | timeout | F1@id | F1@id | timeout |
| control Gh H05 | F1@id | timeout | F1@id | timeout |
| control Gm H05 | certified | certified | timeout | certified |

No settled cell had an outcome other than its filed one. No expectation was changed after run 3. [Marr:A]


### 14.4 The folder's tests that call no checker

After run 3, at b227aa1, these were run together. They were every test file of `tests/fable_constructor/` but
`test_m4.py`, `test_m6.py`, `test_m6b.py` and `test_m7.py`, plus `test_m7.py`'s 22 static tests.

**Result:** 177 passed, 12 deselected (the 12 live M7 tests), in 14 min 58 s. The whole folder is the orchestrating
session's run.

## 15. The second agent's findings, answered (fix round 1)

The review is `.superpowers/bridge/m7_build/review.md`; its numbers are kept. "Done" names where each answer is. The
rulings are those of `fix_round_1.md`.

| # | Finding | Answer | Done |
|---|---|---|---|
| 1.1 | The re-run fails: the control's Gm in H05 timed out on both calls | Accepted (ruling 1). Each cell now files the one outcome it must have if it settles, and nothing about whether it settles. A timed-out cell passes, whichever cell it is. Gm-A's settled outcome is "certified" in the H worlds, and NC (NC-2b) where the edit is r alone, for A0 and A1 (A2: NC everywhere). This departs from the ruling's word "certified" because NC-2b refutes every account whose F1 holds where only r is edited (6.7). | `expected_m7.json` (`settles_as`); 14.2 |
| 1.2 | Gm-A and the control's Gm ask two questions | Accepted (ruling 3). The control's Gm is checked against `PM`, a copy of itself. The like-for-like control is run as cells of its own, filed after the second agent's two calls were seen. The headline is reworded to what the calls support. | 13.2; 14.1; the report's first block and two-locus lines |
| 1.3 | Gm4-B's refutations are an artefact, and stating the bound does not rescue them | Accepted (ruling 4). The cells stay as built and are reported apart. Every count that includes them is given with and without them. Gm4-Bv (the bound over v4's ports) is run in the ten worlds, filed after the two calls were seen. Decision 6's gap is stated where decision 6 is. | 3.3; 13.2; 13.4; 14.1 |
| 1.4 | No test fixes the compiled rows | Accepted (ruling 5). Two static tests were added. The first compares every compiled relation (4312) with the scripts' text, decision 6's conjuncts, the pins and the knob and edit values; its module does not import `compile_m7`. The second compares a digest of each compiled spec (600), with its caps, against a filed value taken from the code. The ten compile mutations are now noticed, and so are the four static ones that passed. | 14.2 |
| 1.5 | What the expectations fix, and the counts filed first | Accepted (rulings 1, 8). Multi-outcome rules are replaced by one settled outcome each. The control's Gh has one rule, with its subset and direction, in all ten worlds. Counts are asserted over settled cells. The 52 counts that missed the first filing are said and listed. | 13.4; 6.7; 14.2 |
| 1.6 | The record is not kept, and the stored files do not name the mode | Accepted (ruling 6). Run 2's record (234 KB compressed) and the long cap's are kept. A test derives the stored cells from them with no checker call. Every stored file, or a sidecar read from its record, names the mode, the checker and the caps, and every cell of round 1's files names that block. | 13.1; 13.6; 14.2 |
| 1.7 | The pin test shows reproduction, not correctness | Accepted (ruling 7). The pins stay run 2's. The test is called a reproduction check. Cells that moved against the pins are listed in the report and printed by the test. | 13.6; 14.2 |
| 1.8 | "Done when" is narrower than each item | Accepted (ruling 10). | 13.7 |
| 1.9 | The report lacks what 5.7 and 6.8 say, and its first lines do not say what is not shown | Accepted (ruling 9). Each cell line now carries the conjuncts, the counterexample kind, the settled marks and where the witness is. Counts are marked with what fixed them before the run. The first block (provenance and what is not shown) is filed, and a test compares it whole. | 14.2; `report_run3/m7_report.txt` |
| 2.1 | "Well under a second" | Corrected. 40 of 219 settled cells took more than 1 s on the call read, and Gh-R in A1 and A2 took about 10 s. | 13.2 |
| 2.2 | The control's Gm is not always under a second | Corrected. | 13.2 |
| 2.3 | "The others reproduce" | Corrected. The control's Gm in H05 is named too. | 13.3 |
| 2.4 | "What was fixed before the run held" says nothing of the 52 | Corrected. | 13.4 |
| 2.5 | Claims about run 1 that no file supports | Run 1's cells were in this builder's scratch space and are now kept (`report_run1/m7_cells.json.xz`, in `runs_on_hand_m7.json`). | 13.4; 13.5 |
| 2.6 | Gm4-B with the simplex stated | Added. | 13.2 |
| 2.7 | Run 2's re-run lists are one draw | Accepted (ruling 2). The runs on hand are given per cell, and the count over three runs is in 13.6. | 13.6; `runs_on_hand_m7.json` |
| 2.8 | "Filed before the code" | Worded as an order of commits made in the same second. | 11; 13.7 |
| 3.1 | `pA0` pinned in more relations than 5.3 says | The text is corrected to the code. | 5.3 |
| 3.2 | At-state job sets are per form, not per variant | The text is corrected to the code. | 3.5 |
| 3.3 | The pin test's docstring says moved cells are "reported" | They are now reported, in the report and in the test's output. | 14.2 |
| 3.4 | The stated rows of 13.4's table | Said beside the table. | 13.4 |
| 3.5 | The table of 6.7 is the one filed before run 1 | Said at the table. | 6.7 |
| 3.6 | The report's line 2 joins two lines | The first block is now filed whole and compared whole. | 14.2 |

Each answer above is a claim about what the build, its tests and its runs show, not about the account the cells check. [Marr:A]
