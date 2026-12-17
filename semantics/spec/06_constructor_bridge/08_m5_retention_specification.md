---
title: "Constructor bridge 08: specification of milestone M5, retention by the text's Pres and by the runner relation"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M5, before any M5 code, from M5's text in 02_milestones.md (its rules, the table of files to bring in, M5 itself), sections 4.4 and 9 (items 5, 6 and 11) of 01_bridge_theory.md, sections 2 and 6 to 6d of 03_evidence_from_build_sessions.md, spec 03 section 6.2 item 3, section 7.3 and witness W4-04, spec 02 tool 9 and its schema CheckSupportInput, the canonical text's Part VI (Draft lines 413, 419 to 423 and 437), the M1 specification and M1's filed expectations and run of record, the M2 specification, M3's as-built file and src/fable_constructor/, the M4 specification, and the round 4 trial of M5 (.superpowers/bridge/round_4/build/m5/) as a reference. The counts in section 8 were computed by hand and checked with a scratch script that is not kept. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/claude_fable_semantics.md
  - src/fable_harness/ir/mcp_schemas.py
  - src/fable_constructor/
  - tests/fable_constructor/fixtures/m1/expected_m1.json
  - tests/fable_constructor/fixtures/m3/m3_driver.py
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 08: specification of M5

M5 computes retention in two relations and reports them side by side, never merged: the text's
\(\operatorname{Pres}(F)\) over checker cells of one target, by spec 03's rule, and the constructor's runner
relation over runner cells. "M5" is the milestone's text in `02_milestones.md`; "theory" is `01_bridge_theory.md`;
"evidence" is `03_evidence_from_build_sessions.md`; "M1 spec", "M2 spec", "M3 as built" and "M4 spec" are files 04 to
07 of this folder; "spec 03" and "spec 02" are `semantics/spec/03_verification_kernel_and_witness_spec.md` and
`02_cfs_ir_and_driver_protocol_spec.md`. Where M5's text and a later specification differ, the specification
governs and this file says why. [Marr:A]

Nothing M5 computes is evidence about G, O or any theory of selection. Every target, world and variant it reads was
written by holders of the gene-level answer (milestones, "The first case"), and every world on file is a conjecture
and unadmitted (M2 spec, decisions 12 and 12a). The owner's statements recorded in the M2 specification's opening
section apply here: on reading (B), a verdict "can only tell two accounts apart if it adds detail currently missing.
And if it can be used to criticize"; on observation, "If that functionality is missing, don't add it. Just leave as
is"; on worlds written by a model, "If so, that's fine". M5 admits no world and steers nothing.

Each decision says what is decided and why. A decision on a point theory section 9 leaves to the owner states the
choice this specification is written under and is marked **(the specification's own)**.

## 1. Where things are

**Decision 1.** This file is the specification. Stage 2 builds:

| File | What |
|---|---|
| `src/fable_constructor/retention.py` | the case-free part: \(\operatorname{Pres}\) and \(\operatorname{Boundary}\) from `acc` facts in Clingo (section 3), the checker relation from `check` events (section 3), the runner relation from `runner_cell` events (section 5), the side-by-side pairing and the report (sections 6 and 7) |
| `tests/fable_constructor/fixtures/m5/m5_driver.py` | the case: obtains the records (decision 2), files the families of section 2.2, names the configurations, the runner sources and the subset lists, and calls `retention.py` |
| `tests/fable_constructor/fixtures/m5/hand_tables.json` | the hand-made tables of section 8.5, filed before any run |
| `tests/fable_constructor/fixtures/m5/expected_m5.json` | every expectation of section 8, with its source, and the subset lists of section 2.4 not already filed by M1, filed and committed before the first run |
| `tests/fable_constructor/fixtures/brought_in/round_4_m5/` | the three round 4 files M5's row of the bring-in table names (`retention.py` c742ccef83cbf925, `test_m5.py` 6192ddb6fa6d2318, `expected_m5.md` c1d318d56b5343dd), copied unchanged, their sha256 added to `fixtures/MANIFEST.json`; references only, not imported |
| `tests/fable_constructor/test_m5.py` | the test |

The other rows of the bring-in table that name M5 (X008's four files and the round 4 M1 references) are already
under `brought_in/x008/` and `brought_in/round_4_m1/`. `retention.py` imports `clingo` and, from the package,
`record`, `cells.effective` and `derive`; it imports nothing from `fable_harness` and no fixture code. *Why:* the
brief's division (constructor code in `src/fable_constructor/`, fixture and driver code under `fixtures/m5/`) and M3
B1 (the package knows no language and no case).

## 2. What M5 computes over

### 2.1 The records

**Decision 2 (where the cells come from).** The checker cells and the part A and part B runner cells are read from
the record M3's driver writes when it makes M1's runs once more with the record on
(`fixtures/m3/m3_driver.build_m1_record`; M3 as built, section 3 (a)): its 378 `one_target` checks of M1 (b), its
20 `compile_down` checks of M1 (a), and its 56 `runner_cell` events. The M4 runner cells are read from the record
M4's driver writes (M4 spec, section 5.1). The test builds each record once per session in a temporary directory.
If the environment variable `M5_M1_RECORD` (or `M5_M4_RECORD`) names an existing log, that log is loaded instead
with `Record.load` (chain and head checked) and its checker provenance compared with the running checker's; a
difference fails the test and says which. *Why:* M5 asks for \(\operatorname{Pres}\) "for checker cells"; the M2
specification makes the record the place cells live, and M3 does not keep a record on disk (M3 as built, B12), so
M5 makes one by M3's own code rather than reading M1's report, which is not a record. Building the M1 record takes
several minutes; the variable lets a second agent re-use one.

**Decision 3 (part A is read from the record).** M5's text has part A's runner relation computed "from M1's copy
of X008's library, outside the record". Since M3, part A's runner cells are in the record, run by that library
(`runner_cell` events whose runner is M1's `lang1_m1.py`, M3 as built, choice B13). M5 reads them there. *Why:* the
runner named is the one M5 names; the text's "outside the record" was written before the record held runner cells,
and reading part A from the record keeps both relations on one footing (derived from events, with the events
listed).

### 2.2 Families

**Decision 4 (the families, and the choice on theory 9 item 5).** Nine checker families per configuration:

- \(\mathcal V_9\) = {G, O_anch, S1a, S1c, S1d, S1e, S1f, far, B9}: the family M3's record files as the `family`
  input of M1 (b) (M3 as built, B2), which holds G and every transport variant of O;
- for each of the eight variants O_x of O, \(\mathcal V_{G,x}\) = {G, O_x}.

The eight pair families are filed by the M5 driver as `input` events of role `family`, each listing the same
`variant` input events as \(\mathcal V_9\), writer `{name: "M5 specification (milestones, M5, Families)", as:
"script"}`, before the relation is computed. No check reads them: a pair family's relation is computed from the
cells of \(\mathcal V_9\), restricted to its two members, and the report names the family input it was computed
for. *Why:* M5: "\(\operatorname{Pres}\) is computed for the family of G and every transport variant of O, and for
each family of G and one variant of O, so either answer to theory section 9, item 5 can be read off."
\(\operatorname{Pres}(F)\) tests each member on its own cells, so a member's place in it does not depend on the other
members; \(\operatorname{Boundary}\) and the separating jobs do, and are reported per family. Restricting cells of one
job set is exact because each pair family's members were checked on that job set with their own transports.
**(The specification's own**, item 5: both families are reported and neither is called \(\mathcal V\).)

Runner families, each over its own runner subsets (section 2.4):

| Source | Accounts | Worlds | Record |
|---|---|---|---|
| part A | G, O (`statements.l1`) | F1 = W0 to W6, B1 | M1 record (M3) |
| part B | Gb, Ob, Cb (`statements_b.l1`) | F1 | M1 record (M3) |
| M4, two loci | Gm, Gl, Gh (`x009.l3`) | X9 = E0, L0, L001, L01, L05, H0, H001, H01, H05, N | M4 record |
| M4, span | Gl5, Gl20, Gh5, Gh20 | X9 | M4 record |
| M4, one locus | Gc, Gcm (`one_locus.l3`) | F1 | M4 record |

### 2.3 Configurations

**Decision 5.** The checker relation is computed for each of M1 (b)'s six configurations (`strengthened_v1`,
`strengthened_v2` with declared assignment, `strengthened_v2` with no assignment; each with bound setting `pos` and
`nopos`; M1 spec, decisions 4 and 5): one `one_target` job set each, so one target digest each. *Why:* M5 asks for
"the checker relation over all families and both modes"; v2 is run two ways in M1, and the bound settings change the
target's relations and so its digest, which a relation may not mix (M2 spec, S3).

Compile (a)'s checks (ten per-world targets, X008's compile) enter no relation. The test asserts that the package
refuses them as a set (`derive.relation_cells`, code `no_family`, since they read no family; were a family given,
`mixed_digests`). *Why:* \(\operatorname{Pres}(F)\) takes one transport per variant across the jobs of one target
(theory 4.4; S-1).

### 2.4 Subsets

**Decision 6.** The checker relation is computed for every \(F\) in M1's checker list (`expected_m1.json`,
`subset_lists.checker_lists`: the 31 non-empty subsets of {W1, ..., W5}, in that order). The runner relation of
parts A and B is computed for every subset in M1's runner list (`subset_lists.runner_lists`: the 255 non-empty subsets
of F1). M4's two-locus and span sources are computed over the 1023 non-empty subsets of X9 and its one-locus source
over M1's runner list; the X9 list is filed in `expected_m5.json` before the first run, ordered by size and then by
the order of X9 as written in `x009.l3` (`E0 L0 L001 L01 L05 H0 H001 H01 H05 N`), as `itertools.combinations` gives
them. A subset not on a filed list is computed only under a new list filed later with its own name, never added to
a filed one. *Why:* the milestones' rule ("the lists of subsets retention is computed over are filed before the
first run"); M1 filed the checker and runner lists over F1; X9 is not in them.

The probe jobs Wc and Wt are in M1 (b)'s job set but in no subset of M1's checker list. Their cells are reported per
variant beside the relation (section 7) and enter no \(\operatorname{Pres}\) row. They have no runner cells (M5).

## 3. \(\operatorname{Pres}(F)\) from checker cells

### 3.1 The rule

**Decision 7 (spec 03's rule, in Clingo).** For a family \(\mathcal V\) and a set of jobs \(J\) of one target,
`retention.py` grounds, in one `clingo.Control` per table (clingo 5.8.3, the version every cell records):

```
variant(V).            % for each member of the family, as a quoted string
job(P).                % for each job of J, as a quoted string
acc(V,P).              % for each verified cell (decision 8)
#external in_f(P) : job(P).
fail_f(V) :- variant(V), in_f(P), not acc(V,P).
pres_f(V) :- variant(V), not fail_f(V).
boundary(U,V,P) :- variant(U), variant(V), job(P), acc(U,P), not acc(V,P).
boundary(U,V,P) :- boundary(V,U,P).
#show pres_f/1.
#show boundary/3.
```

and, for each \(F\) of the list, assigns `in_f(P)` true exactly for \(P \in F\) and solves (multi-shot, as spec 03
§6.2 item 1 toggles externals). The program has one answer set; \(\operatorname{Pres}(F)\) is the set of `pres_f`
atoms, written as the sorted list of variant names (`pres_F`, the key tool 9's details use). The same values are
also computed in plain Python (a variant is in \(\operatorname{Pres}(F)\) iff it has an `acc` fact for every job of
\(F\)); a difference between the two raises an error and is not reported as a result. A solve is given spec 03 §7.3's
`clingo_solve_timeout_ms`, 5000 ms; a solve that does not finish is recorded as `timeout` for that \(F\), with no
\(\operatorname{Pres}\) value, never as an empty set. *Why:* M5: "by spec 03's rule"; the rule is stated in Clingo
(§6.2 item 3) and is closed-world: `not acc(V,P)` makes a variant with no verified verdict on a job fail it. The
Python twin guards the encoding; the timeout follows §7.3's rule that a timeout "MUST NEVER be coerced". Spec 03's
`in_fp` is the same external read for a second set \(F'\); since every \(F\) of the list is computed, the pair \((F,
F')\) is read off two rows (decision 11).

**Decision 8 (what counts as a verified cell).** A cell's verdict is its *effective* result (M2 spec, S2;
`cells.effective`): the first result, or the re-run's where the first timed out. `acc(V,P)` is filed iff the
effective status is `certified`. Every other effective status keeps `acc(V,P)` out and so, by the rule, puts \(V\) out
of every \(\operatorname{Pres}(F)\) with \(P \in F\): `refuted` (a decided failure); `unsettled` (the checker's
status for a missing input); `timeout` (the first call and its re-run both timed out); `error` (an exception M3's
`_timed` recorded). A status outside these five raises. The world's admission does not enter `acc`: every world on
file is unadmitted (M2 spec, 12), and the report says so for every row (section 7). *Why:* spec 03's `acc` facts are
"verified" verdicts, and the checker's certification is the only verification M1's cells carry; reading through the
re-run is M1's and M2's rule (M1 spec, decision 16; M2 spec, S2), and it turns no timeout into a verdict: a cell
read through its re-run carries the re-run's own verdict. Making admission a condition of `acc` would empty every
row on file and say nothing the admission column does not.

### 3.2 What the rule puts out, reported apart

**Decision 9 (variants put out by an undecided cell).** For each \(F\), beside \(\operatorname{Pres}(F)\), the
report lists, for each variant not in it:

- `out_refuted`: \(V\) has an effective `refuted` cell on some job of \(F\);
- `out_unsettled`: \(V\) has no `refuted` cell on \(F\) and has an `unsettled` cell on some job of \(F\);
- `out_timeout`: \(V\) has no `refuted` cell on \(F\) and has a `timeout` cell on some job of \(F\);
- `out_error`: \(V\) has no `refuted` cell on \(F\) and has an `error` cell on some job of \(F\).

A variant can be in more than one of the last three (an unsettled and a timed-out cell on two jobs). Beside them:
`read_through_rerun`, the cells of \(F\) whose effective result is a re-run's, and `missing`, a (variant, job) of
\(F\) with no cell, which makes the relation refuse the table (`derive.completeness`), since closed-world reading would
otherwise turn an absent check into a failure. *Why:* M5: "with, beside it, the variants an unsettled cell put out
and, separately, those a timed-out cell put out". A refuted cell decides the variant's exclusion whatever the
others are, so only variants with no decided failure on \(F\) are put out by an undecided cell. With these lists a
reader can recompute \(\operatorname{Pres}\) under either answer to theory 9 item 6: under the joint rule of Draft
line 413 (a verdict is settled where every way of supplying the missing input gives it), a variant in
`out_unsettled` alone is neither in nor out but unsettled.

**Decision 10 (the choices on theory 9 item 6). (The specification's own.)** (a) Unsettled cells: spec 03's rule
is kept, and the variants it puts out are listed apart (decision 9). (b) Timed-out cells: kept out of `acc`, as
spec 03 §6.2's closed-world rule does, listed apart, never written as refuted and never as a verdict on the
candidate; a cell is never re-run beyond M1's one re-run. (c) Place: \(\operatorname{Pres}\) is built on the
constructor's side, in `src/fable_constructor/retention.py`; the kernel's pending item (W4-04, "pending Milestone
M3 clingo_support.py" in the harness's own milestones) is not built and `src/fable_harness/` is not touched. *Why:*
M5's text follows spec 03 and asks for the lists; the brief keeps `src/fable_harness/` read-only.

**Decision 11 (inclusion).** For every pair \(F \subsetneq F'\) of the checker list (180 pairs over the 31 subsets
of five jobs), the report states whether \(\operatorname{Pres}(F') \subseteq \operatorname{Pres}(F)\) and lists any
pair where it fails. *Why:* spec 03 §6.2 item 3: "Verify monotonic inclusion"; the text (Draft line 437): "More
reach constrains variation; the containment need not be strict". Under the closed-world rule it cannot fail; the
check guards the code, not the rule.

### 3.3 The harness's interface

**Decision 12 (tool 9 and `CheckSupportInput` are not used).** M5 neither builds nor calls `check_support`, and
writes no `CheckSupportInput`. The report's key names follow tool 9's details where they mean the same (`pres_F`,
`boundary_pairs`), so a later `check_support` can be compared with it. *Why:* `CheckSupportInput` is a schema
(`ir/mcp_schemas.py`) with no function behind it; it takes one `account_handle` and variants as `cand_sha256`
handles of the MCP session's registry, which the constructor's record does not use (M2 spec, S1); its other fields
(receipts, standings, K3 rules) are support and open-world receipts, which M5 leaves out (M5, "Left out"); and
building tool 9 is the harness's M3, in `src/fable_harness/`.

## 4. \(\operatorname{Boundary}\) and the separating jobs

**Decision 13 (\(\operatorname{Boundary}\) is per job).** `boundary_pairs[P]` is the set of ordered pairs \((U,V)\)
of the family with `boundary(U,V,P)`: exactly one of \(U\), \(V\) has `acc` on \(P\). *Why:* (D) defines
\(\operatorname{Boundary}_{E,p}\) for one question \(p\). Spec 03's rule as written (`boundary(U, V) :- variant(U),
variant(V), acc(U, P), not acc(V, P).`) has no job in its head, so over several jobs it collects pairs that differ on
any job; W4-04's expected "`boundary_p1`: 8 differing pairs" comes out only when the rule is read for \(p_1\) alone
(over W4-04's facts the literal rule gives 10 ordered pairs, adding \((v_0,v_1)\) and its reverse from `acc(v0,p2)`).
The job index is that reading made explicit.

**Decision 14 (separating jobs, within the checker relation).** For each unordered pair of a family's members, the
jobs of the checker list's union (W1 to W5) at which one cell is effectively `certified` and the other `refuted`.
Pairs in `boundary_pairs[P]` that are not separating at \(P\) (one side undecided) are listed apart as
`boundary_undecided[P]`. *Why:* M5: "within each relation, the worlds separating each pair of variants"; under the
closed-world rule a certified and an unsettled cell are in \(\operatorname{Boundary}\) though nothing tells them
apart, which the owner's condition ("tell two accounts apart") would not count. The probe jobs are reported with the
probe cells, not here (decision 6).

## 5. The runner relation

### 5.1 Definition

The theory: "A variant survives a stated set of worlds when its claims hold by the runner in each. It is the
constructor's own relation, reported beside \(\operatorname{Pres}\), never merged with it" (theory 4.4). [Marr:A]

**Decision 15 (a runner cell's claim and verdict).** Every `runner_cell` of the account in the source enters
("Every claim of an account enters", M5). A cell's claim is its payload's `claim` (the claim's line) where present,
else `claim <args.claim_index>`; its verdict is one of `holds`, `fails`, `not applicable`, `read`; any other value
raises. A verdict that is neither `holds` nor `fails` is *no verdict*. *Why:* M3's part B cells carry no `claim`
field (one claim per account); `read` is X008's verdict for `knowledge-of` (`lang1_m1.py`), and M4's cells use the
same four values (M4 spec, 2.6).

**Decision 16 (a variant's state in one world, under each reading of theory 9 item 11).**

- **(i)** A world is *not comparable* for a variant if any of its claims there has no verdict; otherwise the
  variant *holds* there if every claim holds, and *fails* if any fails.
- **(ii)** The claims with no verdict there drop out. If no claim is left, the world is not comparable for the
  variant; otherwise it holds if every claim left holds, and fails if any fails.

Both are computed and reported for every source, with neither called the relation. **(The specification's own**,
item 11.) *Why:* M5: "A claim that does not apply, or whose verdict is neither holds nor fails, is handled under each
reading of theory section 9, item 11, and both are reported." The theory's (i) names only a claim that does not
apply; this file extends it to a `read` verdict on the reading's own reason (a variant is compared in a world only
on all its claims). On the records this changes no result: G's `knowledge-of` claim is `read` only in W0 to W6, where
its `fades-without-copying` claim does not apply (round 4, `g_all_claims_output.txt`; `expected_m1.json`,
`runner_A`). Under (ii), a world where only no-verdict claims remain is not comparable rather than kept, since
nothing held there.

**Decision 17 (a variant on a set of worlds).** For a subset \(S\) of a filed list:

- **kept** if every world of \(S\) is comparable for the variant and it holds in each;
- **out** if it fails in some world of \(S\);
- **not comparable** otherwise (no failure, and some world of \(S\) not comparable).

Each row also lists, per variant, the worlds of \(S\) that were not comparable (`nc_worlds`). *Why:* the theory's
definition: a variant survives when its claims hold in each world; a failure in one world makes that false whatever
the other worlds are, so a failure is decisive, and only where no world fails does a non-comparable world leave the
question open. The round 4 trial took the other order (any non-comparable world makes the subset not comparable);
on part B the two differ (for Ob, 120 of the 255 subsets are out under round 4's order and 240 here, since the 120
subsets holding B1 and a failing world are out here; section 8.2). `nc_worlds` lets the round 4 order be read off
every row. This file holds that the theory's sentence fixes the order; a second reader should check that it does.

**Decision 18 (separating worlds, within the runner relation).** For each unordered pair of a source's accounts and
each reading, the worlds of the source at which both are comparable and one holds while the other fails. *Why:* M5;
as for the checker (decision 14), a world where one side has no verdict separates nothing.

**Decision 19 (no receipt, beside each relation).** Each \(\operatorname{Pres}\) row lists
`pres_on_no_receipt_cells_only`: members of \(\operatorname{Pres}(F)\) every cell of which on \(F\) has the derived
`no_receipt` (`derive.no_receipt`, M2 spec, decision 14). Each runner row lists `kept_on_no_receipt_cells_only`:
kept variants every cell of which that entered under the reading, in every world of \(S\), has `no_receipt`. Neither
changes the relation. *Why:* theory 4.6: a cell whose target was written from the candidate's own update, or a runner
claim read off how the runner computes the world, "is no receipt for that candidate"; the owner's condition that a
verdict tell accounts apart only "if it adds detail currently missing" (M2 spec, 3.8) is what a reader needs this
for. M4's `origin` marks are not added: M4 computes them only for its own cells, and M4 spec decision 10 leaves
their bearing on `no_receipt` open.

## 6. Which runner subset a checker job is compared with

**Decision 20.** A checker row \(F \subseteq\) {W1, ..., W5} is set beside the runner rows of parts A and B for
\(F \cup \{\mathrm{W0}\}\), under each reading. *Why:* every checker job is a question with contract {identity, that
world's edit}; the identity pair reads W0's state (M1 spec, decision 6), so a certificate on job W is a verdict at
W0's state and at W's (M5: "since every checker job holds the identity pair at W0"). The runner's counterpart is the
set of worlds whose states the jobs' contracts contrast. \(F\) alone would leave out a world every checker job reads;
\(F\cup\{\mathrm{W0}\}\) is in M1's runner list for each of the 31. The M4 sources are set beside no checker row
(M4 compiles nothing to the checker; M4 spec, decision 12).

The pairing places rows; it compares no verdicts. A checker variant and a runner account are each shown under their
own name (G and O_anch on the checker side, G and O on the runner side), and nothing in the report identifies one
with the other.

## 7. The report

**Decision 21 (form).** `retention.report(...)` returns a JSON object, derived from the records as of their last
`seq` and filed in neither (a relation is a derived status, M2 spec, 3.5; no event kind holds one):

```
{"derived_from": {"m1_record": {"head": ..., "seq": ...}, "m4_record": {...}},
 "clingo": {"version": "5.8.3", "program_sha256": ...},
 "checker": {<configuration>: {<family>: {
     "family_input": <event digest>, "target_content_digest": ..., "checker": {commit, tree_clean, versions},
     "members": [...], "jobs": ["W1",...,"W5"],
     "cells": {<variant>: {<job>: {"event", "status", "effective_status", "read_through_rerun", "no_receipt"}}},
     "rows": [{"F": [...], "pres_F": [...], "out_refuted": [...], "out_unsettled": [...], "out_timeout": [...],
               "out_error": [...], "read_through_rerun": [...], "pres_on_no_receipt_cells_only": [...],
               "solve": "ok" | "timeout", "worlds": {"unadmitted": [...], "conjecture": [...]}}],
     "inclusion": {"pairs": 180, "holds": true, "violations": []},
     "boundary_pairs": {<job>: [[u, v], ...]}, "boundary_undecided": {<job>: [[u, v], ...]},
     "separating": {"<u>|<v>": [jobs]},
     "probe_cells": {<variant>: {"Wc": <effective status>, "Wt": <effective status>}}}}},
 "runner": {<source>: {"accounts": [...], "worlds": [...], "list": <name of the filed list>,
     "cells": {<account>: {<world>: {<claim>: {"event", "verdict", "no_receipt"}}}},
     "readings": {"i": {"per_world": {<account>: {<world>: "holds" | "fails" | "not comparable"}},
                        "rows": [{"S": [...], "kept": [...], "out": [...], "not_comparable": [...],
                                  "nc_worlds": {<account>: [...]}, "kept_on_no_receipt_cells_only": [...],
                                  "worlds": {"unadmitted": [...], "conjecture": [...]}}],
                        "separating": {"<u>|<v>": [worlds]}},
                  "ii": {...}}}},
 "side_by_side": [{"configuration", "family", "F", "checker_row": <index>,
                   "runner": {"part A": {"S": F + W0, "i": <index>, "ii": <index>}, "part B": {...}}}],
 "refused": [{"what": "compile (a)", "code": "no_family"}]}
```

`retention.render(report, configuration, family)` writes one line per \(F\): the checker cell of the row on the left,
the runner rows of parts A and B under (i) and (ii) on the right, each variant under its own name, a variant with no
cells on one side shown as "no cells" there. *Why:* M5: "The two relations are reported side by side, never merged,
each variant under its own name". Rows hold indices into the two relations, so no field is computed from both.

**Decision 22 (what the report refuses).** It refuses (raising `RecordError`) a set of checker cells that mixes
target or transport digests or has no family (`derive.relation_cells`), a family with a missing (variant, job) cell
(decision 9), and a set whose cells name more than one checker (commit, tree, versions; code `mixed_checkers`, new in
`retention.py`). *Why:* M2 spec, S3; the milestones' rule that every checker cell names its checker.

## 8. Expected results ("Done when")

All go into `expected_m5.json` before the first run, each with its source. "Hand" means computed in this file.
Lists of variants are sorted by the order of the family as filed; jobs and worlds by their list's order.

### 8.1 The checker relation (M5: "over all families and both modes")

Source: `expected_m1.json`, `b.with_assignment_or_v1` (G certified in W1 to W5 and the probes; O_anch certified in
W1, W5, Wc, refuted at its own edit in W2, W3, W4, Wt; the other seven refuted at the identity pair everywhere) and
`b.unassigned` (every cell refuted, `NonCircular` false, NC-1); evidence 6c (\(\operatorname{Pres} =
\{G, O_{\text{anch}}\}\) on the subsets of {W1, W5} and \(\{G\}\) on the 28 others); the rest by hand from these.

| Configuration | Family | \(\operatorname{Pres}(F)\), \(F \subseteq\) {W1, W5} (3 rows) | \(\operatorname{Pres}(F)\), the 28 other rows |
|---|---|---|---|
| v1 and v2 assigned, pos and nopos | \(\mathcal V_9\) | [G, O_anch] | [G] |
| same | {G, O_anch} | [G, O_anch] | [G] |
| same | {G, O_x}, x ≠ anch (7 families) | [G] | [G] |
| v2 unassigned, pos and nopos | every family | [] | [] |

In every row of every configuration and family: `out_unsettled`, `out_timeout`, `out_error`, `read_through_rerun`
and `missing` empty (no cell of M1's run of record or M3's re-run timed out or was unsettled; a timeout in this run
whose re-run gives the expected cell does not fail, M1 spec, decision 16); `out_refuted` is the family's other
members; `pres_on_no_receipt_cells_only` is [G] wherever G is in \(\operatorname{Pres}(F)\) (G's cells have
`no_receipt` true and every O variant's false, M3 as built, section 3 (a)); every world of \(F\) and W0 is listed
unadmitted and a conjecture; `solve` is `ok`; inclusion holds on all 180 pairs.

Boundary and separating jobs, by hand from the same cells:

| Configuration | Family | `boundary_pairs`, ordered pairs per job | Separating jobs |
|---|---|---|---|
| v1, v2 assigned | \(\mathcal V_9\) | W1, W5: 28 (2 certified × 7 refuted × 2); W2, W3, W4: 16 (1 × 8 × 2) | G\|O_anch: W2, W3, W4; G\|each other: W1 to W5; O_anch\|each other: W1, W5; between two of the other seven: none |
| same | {G, O_anch} | W1, W5: 0; W2, W3, W4: 2 | W2, W3, W4 |
| same | {G, O_x}, x ≠ anch | 2 at every job | W1 to W5 |
| v2 unassigned | every family | 0 at every job | none |

`boundary_undecided` is empty everywhere. Probe cells: v1 and v2 assigned, G certified in Wc and Wt, O_anch certified
in Wc and refuted in Wt, the other seven refuted in both; v2 unassigned, every probe cell refuted.

And: the 20 compile (a) checks are refused as a relation (`no_family`).

### 8.2 The runner relation, parts A and B, under both readings

Per world, source `expected_m1.json` (`a.runner_A`, `a.runner_B`) and evidence 6c's last bullet; the readings by
hand (decision 16).

| Account | (i) | (ii) |
|---|---|---|
| G | not comparable in all eight | holds in all eight (W0 to W6 on `follows`, B1 on `fades-without-copying`) |
| O | holds W0, W1, W5, B1; fails W2, W3, W4, W6 | the same |
| Gb | holds W0 to W6; not comparable at B1 | the same |
| Ob | holds W0, W1, W5; fails W2, W3, W4, W6; not comparable at B1 | the same |
| Cb | holds W0, W1; fails W2 to W6; not comparable at B1 | the same |

Over the 255 subsets of M1's runner list (by hand, decision 17):

| Account | Reading | Kept | Out | Not comparable |
|---|---|---|---|---|
| G | (i) | 0 | 0 | 255 |
| G | (ii) | 255 | 0 | 0 |
| O | both | 15 (the non-empty subsets of {W0, W1, W5, B1}) | 240 | 0 |
| Gb | both | 127 (the subsets without B1) | 0 | 128 |
| Ob | both | 7 (the non-empty subsets of {W0, W1, W5}) | 240 | 8 ({B1} with any subset of {W0, W1, W5}) |
| Cb | both | 3 (the non-empty subsets of {W0, W1}) | 248 | 4 |

Separating worlds: part A, (i) none, (ii) G|O: W2, W3, W4, W6. Part B, both readings: Gb|Ob: W2, W3, W4, W6;
Gb|Cb: W2 to W6; Ob|Cb: W5 (evidence 2: Cb fails at W5 where Ob holds). `kept_on_no_receipt_cells_only`: part A,
(i), none; (ii), G on the 127 subsets without B1 (its `follows` cells have `no_receipt` true; at B1 the cell that enters is
`fades-without-copying`, whose quantity is read from `run_blending`, false; M3's `runner_part`); O on none; part B,
none (each cell's quantity is the account's own line, M3's `runner_part`). Every world unadmitted and a conjecture.

### 8.3 The checker beside the runner (decision 20)

For each \(F\) of the 31, the runner rows at \(F \cup \{\mathrm{W0}\}\), by hand:

| Account | Reading | Kept | Out | Not comparable |
|---|---|---|---|---|
| G | (i) | 0 | 0 | 31 |
| G | (ii) | 31 | 0 | 0 |
| O | both | 3 (\(F \subseteq\) {W1, W5}) | 28 | 0 |
| Gb | both | 31 | 0 | 0 |
| Ob | both | 3 (\(F \subseteq\) {W1, W5}) | 28 | 0 |
| Cb | both | 1 (\(F\) = {W1}) | 30 | 0 |

These are placed beside 8.1's rows; no count of agreement between the two sides is computed or asserted.

### 8.4 M4's worlds

From the M4 spec, section 6.1 (X009's part A table: failure counts as X009 filed them) and 6.5 (the one-locus
accounts, M4's filed expectation); the relation by hand. Each account has one claim and every claim applies in X9, so
(i) and (ii) agree.

| Source | Account | Holds in | Kept (of 1023) | Out |
|---|---|---|---|---|
| two loci | Gm | all ten | 1023 | 0 |
| two loci | Gl | E0, N | 3 | 1020 |
| two loci | Gh | E0, L0, H0 | 7 | 1016 |

Separating worlds: Gm|Gl: L0, L001, L01, L05, H0, H001, H01, H05; Gm|Gh: L001, L01, L05, H001, H01, H05, N; Gl|Gh:
L0, H0, N. `kept_on_no_receipt_cells_only`: Gm on all 1023 (M4 spec 4.3: `no_receipt` true for Gm), Gl and Gh on
none. One locus, over the 255 subsets of F1: Gc and Gcm hold in W0 to W6 and are not applicable at B1, so each is
kept on 127 and not comparable on 128 under both readings; they separate in no world; `kept_on_no_receipt_cells_only`
is Gcm on the 127 (M4 spec 6.5: `no_receipt` Gc false, Gcm true). The span accounts' relation is computed and
reported, not asserted: no figure on file predicts their failures (M4 spec 6.3).

If M4's run of record differs from M4's filed expectations, M5's expectations for this section follow M4's run of
record and the change is made in a later commit naming it.

### 8.5 Hand-made tables

Filed in `hand_tables.json` before any run; the expected results below were computed by hand.

**W4-04** (spec 03, section 8): \(\mathcal V\) = {v0, v1, v2, v3}, jobs p1, p2, facts `acc(v0,p1)`, `acc(v1,p1)`,
`acc(v0,p2)`, \(F\) = {p1}, \(F'\) = {p1, p2}, given to the Clingo function as `acc` facts. Expected:
`pres_F = ['v0','v1']`, `pres_F_prime = ['v0']`, inclusion holds, `boundary_pairs[p1]` the 8 ordered pairs
\(\{v_0,v_1\}\times\{v_2,v_3\}\) and their reverses; and the literal job-free rule of spec 03, computed beside it once,
gives 10 (decision 13).

**H1** (checker cells with every status), given as cells with first result and re-run, jobs p1, p2, p3:

| Variant | p1 | p2 | p3 |
|---|---|---|---|
| a | certified | certified | certified |
| b | certified | unsettled | certified |
| c | certified | timeout, re-run timeout | certified |
| d | refuted | unsettled | certified |
| e | timeout, re-run certified | certified | certified |
| f | certified | error | certified |
| g | unsettled | timeout, re-run timeout | certified |

| \(F\) | `pres_F` | `out_refuted` | `out_unsettled` | `out_timeout` | `out_error` |
|---|---|---|---|---|---|
| {p1} | a, b, c, e, f | d | g | — | — |
| {p2} | a, e | — | b, d | c, g | f |
| {p3} | a, b, c, d, e, f, g | — | — | — | — |
| {p1, p2} | a, e | d | b, g | c, g | f |
| {p1, p3} | a, b, c, e, f | d | g | — | — |
| {p2, p3} | a, e | — | b, d | c, g | f |
| {p1, p2, p3} | a, e | d | b, g | c, g | f |

`read_through_rerun` is e/p1 in every row whose \(F\) holds p1. `boundary_pairs`: p1 20 ordered pairs (5 with `acc`
× 2 without × 2), p2 20 (2 × 5 × 2), p3 0. Separating (decided) jobs: d|a, d|b, d|c, d|e, d|f at p1; no other pair at
any job. `boundary_undecided`: at p1 the pairs of g with each of a, b, c, e, f; at p2 every boundary pair. Inclusion
holds on all 12 strict pairs of the seven subsets. A table with a (variant, job) removed is refused (`missing`).

**H2** (runner cells with every verdict), worlds w1, w2, w3:

| Account | Claim | w1 | w2 | w3 |
|---|---|---|---|---|
| x | c1 | holds | holds | fails |
| y | c1 | holds | holds | holds |
| y | c2 | not applicable | holds | read |
| z | c1 | not applicable | not applicable | holds |
| z | c2 | read | not applicable | fails |
| u | c1 | holds | fails | not applicable |

Per world: (i) x H H F; y NC H NC; z NC NC F; u H F NC. (ii) x H H F; y H H H; z NC NC F; u H F NC.

| Subset | x | y (i) | y (ii) | z | u |
|---|---|---|---|---|---|
| {w1} | kept | nc | kept | nc | kept |
| {w2} | kept | kept | kept | nc | out |
| {w3} | out | nc | kept | out | nc |
| {w1, w2} | kept | nc | kept | nc | out |
| {w1, w3} | out | nc | kept | out | nc |
| {w2, w3} | out | nc | kept | out | out |
| {w1, w2, w3} | out | nc | kept | out | out |

(x, z and u are the same under both readings.) Separating worlds: (i) x|u w2, y|u w2, no other pair; (ii) x|y w3,
x|u w2, y|z w3, y|u w2, no other pair. The row {w2, w3} for u is `out` with `nc_worlds` [w3] (decision 17).

### 8.6 The layout case

M1 (b)'s `strengthened_v2` unassigned cells (both bound settings, family \(\mathcal V_9\)) beside the runner rows of
parts A and B. Expected: every checker row has `pres_F` [] and `out_refuted` all nine; beside it, part A (ii) keeps G
on all 31 and O on 3, part A (i) has G not comparable on 31; part B as 8.3. And on the form, for every configuration:
the report's `checker` and `runner` objects are separate and every `side_by_side` entry holds only a configuration,
a family, \(F\) and indices into the two (no verdict field); every checker variant appears under its own name in
the checker rows and every runner account under its own in the runner rows, with no name shared by a mapping;
`render` gives one line per \(F\), 31 lines, each with the checker part left of a single separator and the runner part
right of it, and "no cells" for Gb, Ob, Cb on the checker side and for the nine checker variants on the runner side.

## 9. Points M5's text leaves open, decided

| # | Point | Decision | Why |
|---|---|---|---|
| 1 | Where the cells come from | M3's record, built by M3's driver, or a log named by `M5_M1_RECORD` (decision 2) | M5 computes "for checker cells"; the record is where cells live |
| 2 | Part A "outside the record" | read from the record's `runner_cell` events (decision 3) | M3 put them there with the runner M5 names |
| 3 | What a verified cell is | effective status `certified`; admission not read (decision 8) | spec 03's `acc` is the checker's verdict; every world is unadmitted |
| 4 | Unsettled, timed-out, error cells | out by closed world, listed apart; error is a fourth list (decisions 9, 10) | M5 names two lists; M3's cells can also be `error` |
| 5 | "Put out by" an undecided cell | only where no refuted cell on \(F\) (decision 9) | a refutation decides exclusion alone |
| 6 | Boundary over several jobs | per job (decision 13) | (D) is per question; W4-04's 8 needs it |
| 7 | Separating jobs and worlds | decided on both sides only; undecided boundary pairs apart (decisions 14, 18) | a missing verdict tells nothing apart |
| 8 | Pair families | filed as `family` inputs, computed from \(\mathcal V_9\)'s cells (decision 4) | \(\operatorname{Pres}\) is per member; the cells are the same |
| 9 | Modes | six configurations (decision 5) | M1 runs v2 two ways and two bound settings |
| 10 | `read` under reading (i) | not comparable, like not applicable (decision 16) | (i)'s reason; changes no result on file |
| 11 | Failure against a non-comparable world | failure decisive (decision 17); `nc_worlds` reported | the theory's "hold in each" |
| 12 | Runner subsets for M4 | all 1023 of X9, filed in `expected_m5.json`; one-locus over M1's list (decision 6) | X9 is not in M1's lists |
| 13 | Probe jobs | reported per variant, in no row (decision 6) | M1's checker list has none |
| 14 | Which runner subset a checker \(F\) meets | \(F \cup\) {W0} (decision 20) | every job reads W0's state at the identity pair |
| 15 | Tool 9 | not used (decision 12) | a schema without a function; the constructor has no MCP handles |
| 16 | A Clingo solve that does not finish | `timeout` for that \(F\), no value (decision 7) | spec 03 §7.3 |
| 17 | No receipt | beside each relation, not in it (decision 19) | theory 4.6; the owner's condition |
| 18 | Compile (a) | refused as a relation (decision 5) | ten targets |

## 10. Choices that are the owner's

| Theory 9 item | Choice this file is written under | Where |
|---|---|---|
| 2: who admits a world | none admitted; admission does not enter `acc`; every row lists its worlds as unadmitted and conjectures | decision 8 |
| 5: transport-only variants | both: \(\mathcal V_9\) and the eight pair families, neither called \(\mathcal V\) | decision 4 |
| 6 (a): unsettled cells | spec 03's closed-world rule; the variants put out listed apart, so the joint rule can be read off | decisions 9, 10 |
| 6 (b): timed-out cells | out by closed world, listed apart, never a verdict | decisions 8 to 10 |
| 6 (c): where Pres is built | the constructor's side, `src/fable_constructor/retention.py` | decision 10 |
| 11: a claim that does not apply | both readings reported; (i) extended to `read` | decision 16 |

## 11. What M5's text cannot have built as written, and what is done instead

- **"by spec 03's rule" and W4-04's `boundary_p1`.** Spec 03's boundary rule has no job in its head; read literally
  over W4-04's two jobs it gives 10 ordered pairs, not 8. Done instead: the rule per job (decision 13); both counts
  are put out for W4-04.
- **"part A ... outside the record".** M3 has since filed part A in the record; it is read from there (decision 3).
- **"the runner relation for every subset in M1's runner list" for "M4's worlds".** M1's runner list is over F1;
  X009's worlds are not in it. Done instead: a list of X9's 1023 subsets filed before the run (decision 6).
- **The family of G and "every transport variant of O" as a family of \(\operatorname{Pres}\).** The text's
  \(\mathcal V\) is a family of "organization edits" (Draft line 419); whether transport-only variants are members
  is the owner's (item 5). Done: both families, neither called \(\mathcal V\) (decision 4).
- **"the variants an unsettled cell put out".** Under spec 03's rule no cell is "unsettled" in the relation; a
  variant is in or out. Done: the lists of decision 9, which name the variants whose exclusion rests on an undecided
  cell alone. On the records none is expected (8.1); only H1 exercises them.
- **"M4's worlds"** depend on M4's build, which is under way. If M4's driver or record is not available when M5 is
  built, section 8.4 is not run, the test says so, and the "As built" section records it; nothing is filled from M4's
  expectations instead of its record.

## 12. What this specification does not settle, and what cuts against it

- **The relations cannot disagree in a way that tests the rule against merging.** On F1's 31 subsets the merged and
  separate relations never differ (evidence 6a); the layout case shows the form, not that keeping them apart
  matters. The seven O variants refuted at the identity pair are out of every checker row while the runner's O is
  kept on three; that difference comes from the anchor maps (evidence 6a, swaps), not from content.
- **Pairing \(F\) with \(F \cup\) {W0} is this file's.** A reader could set \(F\) beside \(F\) alone; on parts A and
  B it changes no count in 8.3 (W0 is a world where every account holds), but it would where an account fails at
  the base.
- **The failure-decisive order (decision 17)** differs from the round 4 trial's and changes part B's counts; this file
  holds that the theory's sentence fixes it.
- **No receipt is textual** (M2 spec, decision 14; M3's finding on compile (a)): `pres_on_no_receipt_cells_only`
  marks G because its update is the target's text, not because anything was shown equivalent.
- **Everything here runs on an answer holder's case.** \(\operatorname{Pres}\) on F1 is \(\{G\}\) or
  \(\{G, O_{\text{anch}}\}\) because of how the target and the anchor maps were written (evidence 6, 6a); the
  relation is machinery, tested on known answers, and says nothing about which account is right.
- **Not computed:** supports, critical blocks and the theorem guard (spec 03 §6.1, §6.2 items 1, 2; W4-02, W4-03;
  M5's "Left out"); the joint rule of Draft line 413 as a computed relation; the world-state readings as a condition
  on \(\operatorname{Pres}\) (they are M1's and M3's, derived per cell, and are not read here).
