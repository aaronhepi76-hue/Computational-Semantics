---
title: "Constructor bridge 08: specification of milestone M5, retention by the text's Pres and by the runner relation"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M5, before any M5 code, from M5's text in 02_milestones.md (its rules, the table of files to bring in, M5 itself), sections 4.4, 4.6 and 9 (items 5, 6 and 11) of 01_bridge_theory.md, sections 2 and 6 to 6d of 03_evidence_from_build_sessions.md, spec 03 section 6.2 item 3, section 7.3 and witness W4-04, spec 02 tool 9 and its schema CheckSupportInput, the canonical text's Part VI (Draft lines 413, 419 to 423 and 437), the M1 specification and M1's filed expectations and run of record, the M2 specification, M3's as-built file and src/fable_constructor/, the M4 specification with its as-built section, and the round 4 trial of M5 as a reference. Revised after a second agent's reading, under the orchestrating session's rulings for stage 2 (section 13 answers every finding), before any M5 code ran. The counts in section 8 were computed by hand and checked with scratch scripts that are not kept. Section 14 (as built) was added after the build's runs, and corrected with section 15 (after the review) in fix round 1. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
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
  - tests/fable_constructor/fixtures/m4/m4_driver.py
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 08: specification of M5

M5 computes retention in two relations and reports them side by side, never merged: the text's
\(\operatorname{Pres}(F)\) over checker cells of one job set, by spec 03's rule, and the constructor's runner
relation over runner cells. "M5" is the milestone's text in `02_milestones.md`; "theory" is `01_bridge_theory.md`;
"evidence" is `03_evidence_from_build_sessions.md`; "M1 spec", "M2 spec", "M3 as built" and "M4 spec" are files 04 to
07 of this folder; "spec 03" and "spec 02" are `semantics/spec/03_verification_kernel_and_witness_spec.md` and
`02_cfs_ir_and_driver_protocol_spec.md`; "the reading" is the second agent's reading of the first draft, answered in
section 13. Where M5's text and a later specification differ, the specification governs and this file says why.
[Marr:A]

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
| `src/fable_constructor/retention.py` | case-free. Two layers: functions over **plain tables** (a checker cell or a runner cell as a small dict; section 3, 5), which compute \(\operatorname{Pres}\), \(\operatorname{Boundary}\), the runner relation, the side-by-side pairing and the report; and a separate step that **reads tables out of a record** (decision 2a) |
| `tests/fable_constructor/fixtures/m5/m5_driver.py` | the case: obtains the records (decision 2), files the pair families (decision 4), names the configurations, the runner sources, the subset lists and the correspondence of nothing to nothing (section 6), and calls `retention.py` |
| `tests/fable_constructor/fixtures/m5/hand_tables.json` | the hand-made tables of section 8.5, filed before any run |
| `tests/fable_constructor/fixtures/m5/stated_marks.json` | the cells marked by a stated identity (decision 19), each with its writer and its source, filed before any run |
| `tests/fable_constructor/fixtures/m5/expected_m5.json` | every expectation of section 8, with its source, and the X9 subset list, filed and committed before the first run |
| `tests/fable_constructor/fixtures/brought_in/round_4_m5/` | the three round 4 files M5's row of the bring-in table names (`retention.py` c742ccef83cbf925, `test_m5.py` 6192ddb6fa6d2318, `expected_m5.md` c1d318d56b5343dd), copied unchanged, their sha256 added to `fixtures/MANIFEST.json`; references only, not imported |
| `tests/fable_constructor/test_m5.py` | the test |

The other rows of the bring-in table that name M5 (X008's four files and the round 4 M1 references) are already
under `brought_in/x008/` and `brought_in/round_4_m1/`. `retention.py` imports `clingo` and, from the package,
`record`, `cells.effective` and `derive`; it imports nothing from `fable_harness` and no fixture code. *Why:* the
brief's division of code, M3 B1 (the package knows no language and no case), and ruling 5: the hand-made tables go
through the same functions as the recorded cells.

## 2. What M5 computes over

### 2.1 The records

**Decision 2 (where the cells come from).** The checker cells and the part A and part B runner cells are read from
the record M3's driver writes when it makes M1's runs once more with the record on
(`fixtures/m3/m3_driver.build_m1_record`). The M4 runner cells are read from the record M4's driver writes
(`fixtures/m4/m4_driver.build_record`). The test builds each record once per session in its own temporary directory.
If the environment variable `M5_M1_RECORD` (or `M5_M4_RECORD`) names an existing log, that log and its head file
are **copied** into the test's temporary directory and the copy is loaded with `Record.load` (chain and head
checked); the named log is never written. The running checker's provenance is compared with the copy's cells'; a
difference fails the test and says which. The report cites, for each record, the head (`seq`, digest) of the log as
read, before M5 files anything, and the head after M5's filings. *Why:* M5 asks for \(\operatorname{Pres}\) "for
checker cells"; the record is where cells live, and M3 keeps no record on disk (M3 as built, B12). Ruling 4: filing
does not write into a log that was loaded.

**Decision 2a (reading tables out of a record).** `retention.checker_cells_of_job_set(rec, job_set_digest,
family_digest)` takes the checks of one job set (`derive.checks_of_job_set`) that read the named family and passes
them to `retention.checker_cells_of_checks(rec, checks, what)`, which refuses an empty selection (`empty_table`),
runs `derive.relation_cells` on them (refusing `no_family` and `mixed_digests`), and returns a pair `(cells, meta)`:
`meta` holds the configuration, the job set, the mode, the target digest and the checker; `cells` is a plain table,
per check,
`variant` (`derive.member_name` of `derive.account_of`), `job` (`derive.job_of`), `result`, `rerun`, `mode` (the
compiled spec's `question.cfs_semantics_mode`), `target` and `transport` (the compile's content digests), `checker`
(the check's checker record), `marks` (`["no_receipt"]` where `derive.no_receipt` is true, else empty), and `event`
(its digest). The six job sets of M1 (b)
are found as the `one_target` job sets that read the **first** `job_family` input of the log (M1's; a vary files its
own job family, so M3 (b)'s eight-world job set is not selected); each job set's configuration is read from its
checks' labels (`run`, `bound`), and a job set whose checks disagree on them is refused (`mixed_labels`).
`retention.runner_cells_of(rec, events)` returns the given runner cells as a plain table: `account`, `world`,
`claim` (decision 15), `verdict`, `marks` under T1 and under T2 (`no_receipt` where `derive.no_receipt` is true,
then the marks `origin.origin` gives, none for a cell with no `origin_basis`), and `event`. Worlds' admission and conjecture marks are read by `derive.world_status` from the world
statements the cells read. *Why:* ruling 3 (a relation is taken over the cells of one job set) and ruling 5.

**Decision 3 (part A is read from the record).** M5's text has part A's runner relation computed "from M1's copy
of X008's library, outside the record". Since M3, part A's runner cells are in the record, run by that library. M5
reads them there. *Why:* the runner named is the one M5 names; the text's "outside the record" was written before
the record held runner cells.

### 2.2 Families

**Decision 4 (the families, and the choice on theory 9 item 5).** Nine checker families per configuration, named:

- `V9` = [G, O_anch, S1a, S1c, S1d, S1e, S1f, far, B9]: the `family` input M3's driver files for M1 (b), in its
  filed order, which every one-target check reads;
- for each O_x of the eight, `G+O_x` = [G, O_x]: **two members**, filed by the M5 driver as an `input` of role
  `family` listing G's and O_x's `variant` input events, writer `{name: "the M5 driver (milestones, M5, Families)",
  as: "script"}`.

No check reads a pair family. Its table is V9's table of the same job set restricted to its two members, after the
completeness of V9's table is checked (decision 9); the members are read back from the filed event (role `family`),
not from the driver's own list (fix round 1, ruling 3). The report lists each family with its input event and whether
it was **fixed before the checks it is computed over** (its `seq` below the first of them): `V9` yes; every pair
family no, filed after every verdict it is computed from, with those verdicts known (evidence 6c). *Why:* M5:
"\(\operatorname{Pres}\) is computed for the family of G and every transport variant of O, and for each family of G
and one variant of O, so either answer to theory section 9, item 5 can be read off". \(\operatorname{Pres}(F)\) tests
each member on its own cells, so a member's place in it is the same in either family; \(\operatorname{Boundary}\) and
the separating jobs depend on the family and are reported per family. No claim is made for a pair family that the
theory's candidate S-5 (a family fixed before the assessment) would need. **(The specification's own**, item 5:
both kinds of family are reported and neither is called \(\mathcal V\).)

Runner sources, each over its own subset list (section 2.4), accounts in the order of their source:

| Source | Accounts | Worlds | Record |
|---|---|---|---|
| `part A` | G, O (`statements.l1`) | F1 = W0 to W6, B1 | M1 record (M3) |
| `part B` | Gb, Ob, Cb (`statements_b.l1`) | F1 | M1 record (M3) |
| `M4 two loci` | Gm, Gl, Gh, Gr (`x009.l3`) | X9 = E0, L0, L001, L01, L05, H0, H001, H01, H05, N | M4 record |
| `M4 span` | Gl5, Gh5, Gl20, Gh20 | X9 | M4 record |
| `M4 one locus` | Gc, Gcm (`one_locus.l3`) | F1 | M4 record |

### 2.3 Configurations

**Decision 5.** The checker relation is computed for each of M1 (b)'s six configurations (`strengthened_v1`,
`strengthened_v2_assigned`, `strengthened_v2_unassigned`, each with `pos` and `nopos`; M1 spec, decisions 4 and 5),
named `<run>/<bound>`: one `one_target` job set each. The six job sets have four distinct target digests (v1 and v2
unassigned share one under each bound setting, the mode being in the question) and one transport digest per
variant; so what keeps a relation to one configuration is its job set, not the digests. The table function refuses
two cells for one (variant, job) (`duplicate_cell`), a mix of modes (`mixed_modes`), of targets (`mixed_digests`),
of transports for one variant (`mixed_digests`) or of checkers (`mixed_checkers`). *Why:* M5 asks for "the checker
relation over all families and both modes"; ruling 3.

Compile (a)'s twenty checks (five targets, one per world W1 to W5 shared by both modes and both accounts; ten job sets)
enter no relation. The test asserts that the record step refuses them as a set (`no_family`: they read no family).
*Why:* \(\operatorname{Pres}(F)\) takes one transport per variant across the jobs of one target (theory 4.4; S-1).

### 2.4 Subsets

**Decision 6.** The checker relation is computed for every \(F\) in M1's checker list (`expected_m1.json`,
`subset_lists.checker_lists`: the 31 non-empty subsets of {W1, ..., W5}, in that order); its jobs \(J\) are those
five. Parts A and B, and M4's one-locus source, are computed over M1's runner list (`subset_lists.runner_lists`, 255
subsets of F1). M4's two-locus and span sources are computed over the 1023 non-empty subsets of X9, filed in
`expected_m5.json` before the first run, ordered by size and then by X9's order as written in `x009.l3`, as
`itertools.combinations` gives them. A subset not on a filed list is computed only under a new list filed later
with its own name. *Why:* the milestones' rule ("the lists of subsets retention is computed over are filed before
the first run"); X9 is not in M1's lists.

The probe jobs Wc and Wt are in M1 (b)'s job set but in no subset of M1's checker list and not in \(J\). Their cells
are reported per variant beside the relation (`probe_cells`) and enter no \(\operatorname{Pres}\) row and no
boundary. They have no runner cells (M5).

**Decision 6a (one order for lists).** Every list of variants or accounts is in its family's or source's filed order
(V9: G, O_anch, S1a, S1c, S1d, S1e, S1f, far, B9; a pair family: G, O_x; runner sources as in 2.2); every list of
jobs or worlds in its list's order; an unordered pair is keyed `u|v` with \(u\) before \(v\) in that order. *Why:*
ruling 1.

## 3. \(\operatorname{Pres}(F)\) from checker cells

### 3.1 The rule

**Decision 7 (spec 03's rule, in Clingo).** For a family and the jobs \(J\) (decision 6), `retention.py` grounds, in
one `clingo.Control` per table (clingo 5.8.3, the version every cell records):

```
variant(V).            % for each member of the family, as a quoted string
job(P).                % for each job of J, as a quoted string
acc(V,P).              % for each verified cell (decision 8)
#defined acc/2.
#external in_f(P) : job(P).
fail_f(V) :- variant(V), in_f(P), not acc(V,P).
pres_f(V) :- variant(V), not fail_f(V).
boundary(U,V,P) :- variant(U), variant(V), job(P), acc(U,P), not acc(V,P).
boundary(U,V,P) :- boundary(V,U,P).
#show pres_f/1.
#show boundary/3.
```

and, for each \(F\) of the list, assigns `in_f(P)` true exactly for \(P \in F\) and solves. Spec 03 §6.2 item 3
grounds `in_f(p).` and `in_fp(p).` as facts; the external is this file's encoding of the same set, toggled per \(F\)
as item 1 toggles `in_w`, so that the 31 sets are solved on one grounding; `in_fp` is not needed, since every \(F\) of
the list is computed and a pair \((F, F')\) is read off two rows (decision 11). The program has one answer set;
\(\operatorname{Pres}(F)\) is the set of `pres_f` atoms, written as a list in the family's order (`pres_F`). The same
values are also computed in plain Python (a variant is in \(\operatorname{Pres}(F)\) iff it has an `acc` fact for
every job of \(F\)); a difference raises and is not reported as a result. A solve is given spec 03 §7.3's
`clingo_solve_timeout_ms`, 5000 ms; one that does not finish is recorded as `timeout` for that \(F\), with no value,
never as an empty set: such a row has no out-lists and no marked column, decides no pair of the inclusion check
(decision 11), and `render` writes it as not decided. The boundary is taken from a solve of its own, made first and
under the same limit (the boundary does not depend on `in_f`); if that solve does not finish, `boundary_solve` is
`timeout` and the boundary lists are `null`. *Why:* M5: "by spec 03's rule", which is stated in Clingo and is closed-world (`not acc(V,P)`
makes a variant with no verified verdict on a job fail it). `#defined acc/2.` keeps Clingo from warning when a table
has no verified cell (every v2-unassigned table).

**Decision 8 (what counts as a verified cell).** A cell's verdict is its *effective* result (M2 spec, S2;
`cells.effective`): the first result, or the re-run's where the first timed out and a re-run exists. `acc(V,P)` is
filed iff the effective status is `certified`. Every other effective status keeps `acc(V,P)` out: `refuted` (a
decided failure); `unsettled` (the checker's status for a missing input); `timeout` (the first call and its re-run
both timed out); `error` (an exception M3's `_timed` recorded). Any other status raises, among them
`conditional_certified`, which `VerdictEnvelope.status` allows and `check_account` does not return (spec 02: only
(G), (P), (EK) and (R) passes give it); the raise is a stated choice. The world's admission does not enter `acc`:
every world on file is unadmitted (M2 spec, 12), and the report says so for every row. *Why:* spec 03's `acc` facts
are "verified" verdicts, and certification is the only verification M1's cells carry; reading through the re-run is
M1's and M2's rule. Making admission a condition of `acc` would empty every row on file.

### 3.2 What the rule puts out, reported apart

**Decision 9 (variants put out by an undecided cell; re-reads; missing cells).** For each \(F\), beside
\(\operatorname{Pres}(F)\), the row lists, among the variants not in it:

- `out_refuted`: \(V\) has an effective `refuted` cell on some job of \(F\);
- `out_unsettled`: \(V\) has no `refuted` cell on \(F\) and an `unsettled` cell on some job of \(F\);
- `out_timeout`: \(V\) has no `refuted` cell on \(F\) and a `timeout` cell on some job of \(F\);
- `out_error`: \(V\) has no `refuted` cell on \(F\) and an `error` cell on some job of \(F\).

A variant can be in more than one of the last three. `read_through_rerun` lists, as `variant/job`, the cells of
\(F\) whose **first call timed out and whose re-run returned something other than a timeout**; a re-run that also
timed out is not a verdict read through a re-run. A (variant, job) of the family and \(J\) with no cell is not a row
field: the table is refused (`missing_cell`), since the closed-world rule would otherwise turn an absent check into a
failure; for a pair family the check is made on V9's table before restricting. What the lists give: which exclusions
rest on an undecided cell alone. They do not give \(\operatorname{Pres}\) under the joint rule of Draft line 413
(missing inputs supplied "one way for all the candidates at once"): a variant in `out_unsettled` may be out under
every way, and two variants' undecided cells may hang on one input. *Why:* M5: "with, beside it, the variants an
unsettled cell put out and, separately, those a timed-out cell put out"; ruling 2.

**Decision 10 (the choices on theory 9 item 6). (The specification's own.)** (a) Unsettled cells: spec 03's rule is
kept, the variants it puts out listed apart (decision 9). (b) Timed-out cells: `pres_F` follows spec 03 and so
**does** exclude a variant with a timed-out cell; that exclusion is the coercion item 6 (b) names (spec 03 §6.2
against §7.3's "MUST NEVER be coerced"). The cell itself is never written as refuted, and `out_timeout` keeps the
exclusion visible as resting on a timeout. No call is re-run beyond M1's one re-run. (c) Place: \(\operatorname{Pres}\)
is built on the constructor's side, in `src/fable_constructor/retention.py`; the kernel's pending item (W4-04, "pending
Milestone M3 clingo_support.py" in the harness's coverage manifest) is not built and `src/fable_harness/` is not
touched. *Why:* M5's text follows spec 03 and asks for the lists; the brief keeps `src/fable_harness/` read-only.

**Decision 11 (inclusion).** For every pair \(F \subsetneq F'\) of the checker list (180 pairs over the 31 subsets
of five jobs), the report states whether \(\operatorname{Pres}(F') \subseteq \operatorname{Pres}(F)\) and lists any
pair where it fails; a pair with a row whose solve did not finish is listed apart (`undecided`) and is not a
failure. *Why:* spec 03 §6.2 item 3, "Verify monotonic inclusion"; Draft line 437. Under the
closed-world rule it cannot fail; the check guards the code.

### 3.3 The harness's interface

**Decision 12 (tool 9 and `CheckSupportInput` are not used).** M5 neither builds nor calls `check_support`, and
writes no `CheckSupportInput`. *Why:* `CheckSupportInput` is a schema (`ir/mcp_schemas.py`) with no function behind
it; it takes one `account_handle` and variants as `cand_sha256` handles of the MCP session's registry, which the
constructor's record does not use (M2 spec, S1); its other fields are support and open-world receipts, which M5
leaves out; and building tool 9 is the harness's M3. **Mapping, for a later comparison:** tool 9's details give one
`pres_F` and one `pres_F_prime` for one \(F\) and one \(F'\), and one flat `boundary_pairs`. Here `pres_F` is per row;
tool 9's `pres_F` and `pres_F_prime` are this report's rows for \(F\) and \(F'\). Tool 9's flat `boundary_pairs`, if
computed by spec 03's job-free rule over the jobs \(J\), is the union over \(P \in J\) of this report's
`boundary_pairs[P]`, which the report also gives (`boundary_pairs_union`).

## 4. \(\operatorname{Boundary}\) and the separating jobs

**Decision 13 (\(\operatorname{Boundary}\) is per job).** `boundary_pairs[P]` is the list of ordered pairs \((U,V)\)
of the family with `boundary(U,V,P)`: exactly one of \(U\), \(V\) has `acc` on \(P\). `boundary_pairs_union` is
their union over \(J\) (decision 12). *Why:* (D) defines \(\operatorname{Boundary}_{E,p}\) for one question \(p\).
Spec 03's rule as written (`boundary(U, V) :- variant(U), variant(V), acc(U, P), not acc(V, P).`) has no job in its
head, so over several jobs it collects pairs that differ on any job; W4-04's expected "`boundary_p1`: 8 differing
pairs" comes out only when the rule is read for \(p_1\) alone (over W4-04's facts the literal rule gives 10).

**Decision 14 (separating jobs, within the checker relation).** For each unordered pair of a family's members, the
jobs of \(J\) at which one cell is effectively `certified` and the other `refuted`. Pairs in `boundary_pairs[P]` that
are not separating at \(P\) (one side undecided) are listed apart as `boundary_undecided[P]`. A pair where neither
side has `acc` and one is undecided (H1: d|g at p1) is in neither list; under the joint rule of Draft line 413 it
could be unsettled in \(\operatorname{Boundary}\), which this report does not compute. *Why:* M5: "within each
relation, the worlds separating each pair of variants"; a missing verdict tells nothing apart.

## 5. The runner relation

### 5.1 Definition

The theory: "A variant survives a stated set of worlds when its claims hold by the runner in each. It is the
constructor's own relation, reported beside \(\operatorname{Pres}\), never merged with it" (theory 4.4). [Marr:A]

**Decision 15 (a runner cell's claim and verdict).** Every `runner_cell` of the account in the source enters
("Every claim of an account enters", M5). A cell's claim is its payload's `claim` (the line, in M3's part A; the
parsed claim, in M4's cells, written as canonical JSON) where present, else `claim <args.claim_index>` (M3's part B);
its verdict is one of `holds`, `fails`, `not applicable`, `read`; any other value raises. A verdict that is neither
`holds` nor `fails` is *no verdict*.

**Decision 16 (a variant's state in one world, under each reading of theory 9 item 11).**

- **(i)** A world is *not comparable* for a variant if any of its claims there has no verdict, even where another
  claim fails there; otherwise the variant *holds* there if every claim holds, and *fails* if any fails.
- **(ii)** The claims with no verdict there drop out. If no claim is left, the world is not comparable for the
  variant; otherwise it holds if every claim left holds, and fails if any fails.

Both are computed and reported for every source, with neither called the relation. **(The specification's own**,
item 11.) The theory's (i) names only a claim that does not apply; this file extends it to `read` on the reading's
own reason (a variant is compared in a world only on all its claims). On the records this changes no result: G's
`knowledge-of` claim is `read` only in W0 to W6, where its `fades-without-copying` claim does not apply.

**Decision 17 (a variant on a set of worlds: two orders, both reported). (The specification's own**, item 11.) For a
subset \(S\) and a reading, each variant's state in each world of \(S\) is one of holds, fails, not comparable. The
theory's sentence gives two values (survives, or not: a non-comparable world fails "hold in each" as much as a failing
world does); which of *out* and *not comparable* a set with both takes is not fixed by the theory, whose item 11
speaks of a world, not a set. Both orders are computed and reported, each asserted against a table filed first, and
neither is called the answer:

- **`failure_first`**: kept if every world of \(S\) holds; out if some world fails; not comparable otherwise;
- **`nc_first`** (the round 4 trial's order): kept if every world holds; not comparable if some world is not
  comparable; out otherwise.

Every row lists, for every variant (kept, out or not comparable), the worlds of \(S\) that were not comparable
(`nc_worlds`) and those that failed (`failed_worlds`). A reason for `failure_first`, on file but not deciding: the
owner's condition that a verdict count only "if it can be used to criticize"; a failure in one world is a criticism
whatever another world says, and a world with no verdict is none. Within a world, reading (i) puts no-verdict before
failure (decision 16); `failure_first` puts them the other way across worlds, so it is not reading (i)'s own rule.
The orders differ on part B: Ob 7/240/8 under `failure_first` and 7/120/128 under `nc_first`; Cb 3/248/4 and
3/124/128 (kept/out/not comparable); Gb, part A and the M4 sources are the same under both. *Why:* ruling 6; the
milestones' rule that where a reading the text does not fix changes a result, each is reported and no answer
asserted.

**Decision 18 (separating worlds, within the runner relation).** For each unordered pair of a source's accounts and
each reading, the worlds of the source at which both are comparable and one holds while the other fails. The order
of decision 17 does not enter.

**Decision 19 (marked cells, beside each relation).** A cell is *marked* when the theory's description of a
no-receipt cell covers it (theory 4.6: a cell "whose target was written from the candidate's own update, or a runner
claim read off how the runner computes the world"), by any of:

- `no_receipt`: the derived mark (M2 spec, decision 14; M4 spec 4.3), textual;
- `run_state`, `transmitted_unit`: M4's origin marks (M4 spec 4.1), under each reading T1 and T2 of "the unit the
  runner transmits", for runner cells that carry an `origin_basis`;
- `stated`: an identity stated in `stated_marks.json`, with its writer and source, for cells the textual rules miss.
  It holds two entries, from the reading's list: Gb's cells in W0 to W6 (its quantity `copies(R)` is the copying
  step written out, X008 result 2), and every O variant's checker cell on jobs W1 and W5 in every configuration (on
  both pairs of those jobs' contracts the passing share is 1/2, where O's update, without the `t` port, is the
  target's; evidence 6c).

Each \(\operatorname{Pres}\) row lists `pres_on_marked_cells_only`: members of \(\operatorname{Pres}(F)\) every cell
of which on \(F\) is marked. Each runner row lists `kept_on_marked_cells_only` under T1 and under T2: kept variants
every cell of which that entered under the reading, in every world of \(S\), is marked. Each cell in the report
carries its marks. Neither column changes a relation. The column does not say that an unmarked pass adds detail: M4's
as-built section shows passes with no mark that the world's lines fix (Gl in E0 and N, Gh in E0; M4 spec 4.1), and
the stated entries are only those the reading found. *Why:* ruling 7; the owner's condition that a verdict tell
accounts apart only "if it adds detail currently missing".

## 6. Which runner subset a checker job is compared with

**Decision 20.** A checker row \(F \subseteq\) {W1, ..., W5} is set beside the runner rows of parts A and B for
\(F \cup \{\mathrm{W0}\}\), under each reading and each order. *Why:* every checker job is a question with contract
{identity, that world's edit}; the identity pair holds the parameters at W0's values with the frequency free (M1 spec,
decision 6), and the edit pair at W's. So a checker job reads W0's parameters and W's; the runner's counterpart is the
set of worlds whose parameters the jobs' contracts read. It is placement only: a verdict at the identity pair is not a
verdict at W0's state (evidence 6d: at W0's state every variant's `F1` is true, while seven variants are refuted at
the identity pair with a witness at no world's state), so a checker refutation set beside the runner's W0 is not a
failure at W0. \(F \cup \{\mathrm{W0}\}\) is in M1's runner list for each of the 31. The M4 sources are set beside no
checker row (M4 compiles nothing to the checker).

The pairing places rows; it compares no verdicts. A checker variant and a runner account are each shown under their
own name on their own side (G, O_anch, ... on the checker side; G, O, Gb, Ob, Cb on the runner side), and nothing in
the report identifies one with the other, the two G's included.

## 7. The report

**Decision 21 (form).** `retention.report(...)` returns a JSON object, derived from the records and filed in neither:

```
{"derived_from": {"m1_record": {"as_read": {"seq", "digest"}, "after_m5": {"seq", "digest"}, "copied_from": path|null},
                  "m4_record": {...}},
 "clingo": {"version": "5.8.3", "program_sha256": ...},
 "families": {<family>: {"input": <event digest>, "seq": n, "members": [...], "fixed_before_checks": bool}},
 "checker": {<configuration>: {"job_set": <digest>, "target_content_digest": ..., "checker": {...}, "mode": ...,
     "families": {<family>: {
       "members": [...], "jobs": ["W1",...,"W5"],
       "cells": {<variant>: {<job>: {"event", "status", "effective_status", "read_through_rerun", "marks"}}},
       "rows": [{"F": [...], "pres_F": [...], "out_refuted": [...], "out_unsettled": [...], "out_timeout": [...],
                 "out_error": [...], "read_through_rerun": [...], "pres_on_marked_cells_only": [...],
                 "solve": "ok" | "timeout", "worlds": {"unadmitted": [...], "conjecture": [...]}}],
       "inclusion": {"pairs": 180, "holds": true, "violations": [], "undecided": []},
       "boundary_solve": "ok" | "timeout",
       "boundary_pairs": {<job>: [[u, v], ...]} | null, "boundary_pairs_union": [[u, v], ...] | null,
       "boundary_undecided": {<job>: [[u, v], ...]}, "separating": {"<u>|<v>": [jobs]},
       "probe_cells": {<variant>: {"Wc": <effective status>, "Wt": <effective status>}}}}}},
 "runner": {<source>: {"accounts": [...], "worlds": [...], "list": <name of the filed list>,
     "cells": {<account>: {<world>: {<claim>: {"event", "verdict", "marks": {"T1": [...], "T2": [...]}}}}},
     "readings": {"i" | "ii": {"per_world": {<account>: {<world>: "holds" | "fails" | "not comparable"}},
        "separating": {"<u>|<v>": [worlds]},
        "orders": {"failure_first" | "nc_first": {"rows": [{"S": [...], "kept": [...], "out": [...],
            "not_comparable": [...], "nc_worlds": {<account>: [...]}, "failed_worlds": {<account>: [...]},
            "kept_on_marked_cells_only": {"T1": [...], "T2": [...]},
            "worlds": {"unadmitted": [...], "conjecture": [...]}}]}}}}}},
 "side_by_side": [{"configuration", "family", "F", "checker_row": <index>,
                   "runner": {"part A": {"S": [...], "row": <index>}, "part B": {...}}}],
 "refused": [{"what": "compile (a)", "code": "no_family", "checks": 20}]}
```

Family names are `V9` and `G+O_x`; source names as in 2.2; configuration names `<run>/<bound>`.
`retention.render(report, configuration, family)` writes one line per \(F\) (31 lines): the checker row on the left
(each checker variant by name, `in`, or `out` with the lists it is in, as `d out (refuted)`; a row whose solve did
not finish as `not decided (solve timeout)`), one separator ` || `, and on the right the runner rows of
parts A and B at \(F\cup\{\mathrm{W0}\}\) under (i) and (ii) and each order (each runner account by name). *Why:* M5:
"The two relations are reported side by side, never merged, each variant under its own name". `side_by_side`
entries hold indices into the two relations and no verdict, so no field is computed from both.

**Decision 22 (what is refused).** `RecordError` with the code: `empty_table` (no check selected), `no_family`,
`mixed_digests` (`derive.relation_cells`, in the record step); `mixed_labels` (decision 2a); `duplicate_cell`,
`missing_cell`, `no_checker` (a checker cell without a checker), `mixed_modes`, `mixed_digests`, `mixed_checkers`
(where any cell of a table carries a mode, a target, a transport or a checker, a cell without it counts as a
second value), `status` (an unknown status or verdict), `missing_claim` (a runner claim with a cell in one world
of the table and none in another), `not_in_table` (a cell whose variant or job is not the family's or \(J\)'s,
probe jobs being given apart; a subset naming a job or world not in the table; an `acc` fact naming neither; a
runner cell's world; in `side_by_side`, a set not on the runner list) in the table functions. When each can fire
on the records (the reviewer's note): `mixed_digests` in the record step on checks of two configurations with
different targets; `mixed_labels` only between configurations that share a target (v1 and v2 unassigned under one
bound setting), since otherwise `mixed_digests` fires first; `mixed_modes` only from a malformed single job set,
since two job sets of one target give `duplicate_cell` first. *Why:* M2 spec, S3; ruling 3; the
milestones' rule that every checker cell names its checker.

## 8. Expected results ("Done when")

All go into `expected_m5.json` before the first run, each with its source. "Hand" means computed in this file.
Lists are in the order of decision 6a. Counts are kept/out/not comparable where three are given.

### 8.1 The checker relation (M5: "over all families and both modes")

Source: `expected_m1.json`, `b.with_assignment_or_v1` (G certified in W1 to W5 and the probes; O_anch certified in
W1, W5, Wc, refuted at its own edit in W2, W3, W4, Wt; the other seven refuted at the identity pair everywhere) and
`b.unassigned` (every cell refuted); evidence 6c; the rest by hand.

| Configuration | Family | `pres_F`, \(F \subseteq\) {W1, W5} (3 rows) | `pres_F`, the 28 other rows |
|---|---|---|---|
| v1 and v2 assigned, pos and nopos | V9 | [G, O_anch] | [G] |
| same | G+O_anch | [G, O_anch] | [G] |
| same | G+O_x, x ≠ anch (7 families) | [G] | [G] |
| v2 unassigned, pos and nopos | every family | [] | [] |

In every row: `out_refuted` is the family's other members, in order; `out_unsettled`, `out_timeout`, `out_error`
and `read_through_rerun` empty (no cell of M1's run of record or M3's re-run timed out or was unsettled; a timeout
here whose re-run gives the expected cell does not fail, M1 spec, decision 16); `pres_on_marked_cells_only` equals
`pres_F` (G's cells carry `no_receipt`; O_anch is in `pres_F` only on subsets of {W1, W5}, where its cells carry the
stated mark); every world of \(F\) and W0 unadmitted and a conjecture; `solve` `ok`; inclusion holds on 180 pairs; no
table is refused.

| Configuration | Family | `boundary_pairs`, ordered pairs per job | Separating jobs |
|---|---|---|---|
| v1, v2 assigned | V9 | W1, W5: 28 (2 certified × 7 refuted × 2); W2, W3, W4: 16 (1 × 8 × 2); union 30 (G with each of 8, O_anch with each of the other 7, both ways) | G\|O_anch: W2, W3, W4; G\|each of the other seven: W1 to W5; O_anch\|each of the other seven: W1, W5; none between two of the other seven |
| same | G+O_anch | W1, W5: 0; W2, W3, W4: 2; union 2 | W2, W3, W4 |
| same | G+O_x, x ≠ anch | 2 at every job; union 2 | W1 to W5 |
| v2 unassigned | every family | 0 at every job; union 0 | none |

`boundary_undecided` empty everywhere. Probe cells: v1 and v2 assigned, G certified in Wc and Wt, O_anch certified
in Wc and refuted in Wt, the other seven refuted in both; v2 unassigned, every probe cell refuted. Compile (a)'s
twenty checks are refused (`no_family`). The six job sets have four target digests.

### 8.2 The runner relation, parts A and B

Per world, source `expected_m1.json` (`a.runner_A`, `a.runner_B`) and evidence 6c's last bullet; the readings by
hand.

| Account | (i) | (ii) |
|---|---|---|
| G | not comparable in all eight | holds in all eight (W0 to W6 on `follows`, B1 on `fades-without-copying`) |
| O | holds W0, W1, W5, B1; fails W2, W3, W4, W6 | the same |
| Gb | holds W0 to W6; not comparable at B1 | the same |
| Ob | holds W0, W1, W5; fails W2, W3, W4, W6; not comparable at B1 | the same |
| Cb | holds W0, W1; fails W2 to W6; not comparable at B1 | the same |

Over the 255 subsets of M1's runner list:

| Account | Reading | `failure_first` | `nc_first` |
|---|---|---|---|
| G | (i) | 0/0/255 | 0/0/255 |
| G | (ii) | 255/0/0 | 255/0/0 |
| O | both | 15/240/0 | 15/240/0 |
| Gb | both | 127/0/128 | 127/0/128 |
| Ob | both | 7/240/8 | 7/120/128 |
| Cb | both | 3/248/4 | 3/124/128 |

Separating worlds: part A, (i) none, (ii) G|O: W2, W3, W4, W6. Part B, both readings: Gb|Ob: W2, W3, W4, W6;
Gb|Cb: W2 to W6; Ob|Cb: W5. `kept_on_marked_cells_only` (T1 and T2 alike, these cells have no origin): part A, (i)
none, (ii) G on the 127 subsets without B1 (its `follows` cells carry `no_receipt`; at B1 the cell that enters is
`fades-without-copying`, unmarked); O on none; part B, Gb on its 127 (stated), Ob and Cb on none. Every world
unadmitted and a conjecture.

### 8.3 The checker beside the runner (decision 20)

For each \(F\) of the 31, the runner rows at \(F \cup \{\mathrm{W0}\}\), by hand; the two orders agree (no such set
holds B1): G (i) 0/0/31, (ii) 31/0/0; O 3/28/0 (kept where \(F \subseteq\) {W1, W5}); Gb 31/0/0; Ob 3/28/0; Cb 1/30/0
(kept at \(F\) = {W1}). No count of agreement between the two sides is computed or asserted.

### 8.4 M4's worlds

Source: M4 spec 6.1 and M4's run of record (as-built 11.2: Gr 0 of 60 in E0 and failing in the other nine; the span
table), and 6.5; the relation by hand. Every claim applies in X9, so readings and orders agree.

| Source | Account | Holds in | Kept / out of 1023 | `kept_on_marked_cells_only` (T1 = T2) |
|---|---|---|---|---|
| two loci | Gm | all ten | 1023/0 | 1023 (`no_receipt`, `run_state` everywhere) |
| two loci | Gl | E0, N | 3/1020 | 0 |
| two loci | Gh | E0, L0, H0 | 7/1016 | 3 (the subsets of {L0, H0}: `no_receipt` and `transmitted_unit` there) |
| two loci | Gr | E0 | 1/1022 | 1 (`run_state`) |
| span | Gl5, Gl20 | E0, N | 3/1020 | 0 |
| span | Gh5, Gh20 | E0, L0, H0 | 7/1016 | 3 (`transmitted_unit` at L0, H0) |

Separating worlds: Gm|Gl: L0, L001, L01, L05, H0, H001, H01, H05; Gm|Gh: L001, L01, L05, H001, H01, H05, N; Gm|Gr:
the nine but E0; Gl|Gh: L0, H0, N; Gl|Gr: N; Gh|Gr: L0, H0. Span: Gl5|Gh5 and Gl20|Gh20 as Gl|Gh; Gl5|Gl20 and
Gh5|Gh20 none; Gl5|Gh20 and Gl20|Gh5 as Gl|Gh. One locus, over the 255 subsets of F1: Gc and Gcm hold in W0 to W6 and
are not applicable at B1, so each is 127/0/128 under both readings and orders; they separate in no world;
`kept_on_marked_cells_only` 127 each. Every world unadmitted and a conjecture.

### 8.5 Hand-made tables

Filed in `hand_tables.json` before any run; expected results computed by hand. H1 meets M5's "one with an
`unsettled` and one with a `timeout` cell" in one table.

**W4-04** (spec 03, section 8): members v0, v1, v2, v3; jobs p1, p2; facts `acc(v0,p1)`, `acc(v1,p1)`, `acc(v0,p2)`;
\(F\) = {p1}, \(F'\) = {p1, p2}; given to the function that takes `acc` facts. Expected: `pres_F = ['v0','v1']`,
`pres_F_prime = ['v0']`, inclusion holds, `boundary_pairs[p1]` the 8 ordered pairs \(\{v_0,v_1\}\times\{v_2,v_3\}\)
and their reverses, `boundary_pairs[p2]` 6, `boundary_pairs_union` 10 (the literal job-free rule's count).

**H1** (checker cells), jobs p1, p2, p3, members a to g in that order:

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

`read_through_rerun` is [e/p1] in every row whose \(F\) holds p1 and empty otherwise (c/p2 and g/p2 timed out
again). `boundary_pairs`: p1 20, p2 20, p3 0. Separating jobs: a|d, b|d, c|d, d|e, d|f at p1; none else.
`boundary_undecided`: p1, the 10 ordered pairs of g with a, b, c, e, f; p2, all 20. Inclusion holds on the 12 strict
pairs. Refused: H1 with d/p3 removed (`missing_cell`); H1 with a second a/p1 (`duplicate_cell`); H1 with a/p1's
status `conditional_certified` (`status`); H1 with one cell's mode changed (`mixed_modes`).

**H2** (runner cells), worlds w1, w2, w3, accounts x, y, z, u, t in that order:

| Account | Claim | w1 | w2 | w3 |
|---|---|---|---|---|
| x | c1 | holds | holds | fails |
| y | c1 | holds | holds | holds |
| y | c2 | not applicable | holds | read |
| z | c1 | not applicable | not applicable | holds |
| z | c2 | read | not applicable | fails |
| u | c1 | holds | fails | not applicable |
| t | c1 | fails | holds | holds |
| t | c2 | not applicable | holds | holds |

Per world (H, F, NC): (i) x H H F; y NC H NC; z NC NC F; u H F NC; t NC H H. (ii) x H H F; y H H H; z NC NC F; u H F
NC; t F H H. `t` pins reading (i)'s order within a world (a failing claim beside a claim that does not apply).

Rows, subsets in the order {w1}, {w2}, {w3}, {w1,w2}, {w1,w3}, {w2,w3}, {w1,w2,w3} (k kept, o out, n not comparable):

| Account | (i) `failure_first` | (i) `nc_first` | (ii) `failure_first` | (ii) `nc_first` |
|---|---|---|---|---|
| x | k k o k o o o | k k o k o o o | k k o k o o o | k k o k o o o |
| y | n k n n n n n | n k n n n n n | k k k k k k k | k k k k k k k |
| z | n n o n o o o | n n o n n n n | n n o n o o o | n n o n n n n |
| u | k o n o n o o | k o n o n n n | k o n o n o o | k o n o n n n |
| t | n k k n n k n | n k k n n k n | o k k o o k o | o k k o o k o |

Separating worlds: (i) x|u w2, x|t w3, y|u w2, z|t w3, u|t w2; (ii) x|y w3, x|u w2, x|t w1, w3, y|z w3, y|u w2, y|t w1,
z|t w3, u|t w1, w2. The row {w2, w3} for u has `failed_worlds` [w2] and `nc_worlds` [w3].

### 8.6 The layout case

M1 (b)'s `strengthened_v2_unassigned/pos` and `/nopos` cells, family V9, beside the runner rows of parts A and B.
Expected: every checker row has `pres_F` [] and `out_refuted` all nine; beside it, part A (ii) keeps G on all 31 and
O on 3, part A (i) has G not comparable on 31; part B as 8.3. On the form, for every configuration: `checker` and
`runner` are separate objects; every `side_by_side` entry has exactly the keys `configuration`, `family`, `F`,
`checker_row`, `runner` (and under `runner` only `S` and `row`); the checker side of every row names exactly the
nine checker variants and the runner side exactly G, O (part A) and Gb, Ob, Cb (part B), no name mapped to another;
`render` gives 31 lines, each with one ` || ` separator.

## 9. Points M5's text leaves open, decided

| # | Point | Decision | Why |
|---|---|---|---|
| 1 | Where the cells come from | M3's and M4's records, built by their drivers, or copies of logs named by environment variables (decision 2) | M5 computes "for checker cells"; the record is where cells live |
| 2 | Part A "outside the record" | read from the record (decision 3) | M3 put it there with the runner M5 names |
| 3 | What a verified cell is | effective `certified`; admission not read (decision 8) | spec 03's `acc` is the checker's verdict |
| 4 | Unsettled, timed-out, error cells | out by closed world, listed apart (decisions 9, 10) | M5 names two lists; M3's cells can also be `error` |
| 5 | "Put out by" an undecided cell | only where no refuted cell on \(F\) (decision 9) | a refutation decides exclusion alone |
| 6 | Boundary over several jobs | per job, with the union beside it (decisions 12, 13) | (D) is per question; W4-04's 8 needs it |
| 7 | Separating jobs and worlds | decided on both sides only (decisions 14, 18) | a missing verdict tells nothing apart |
| 8 | Pair families | two members, filed after the checks, computed from V9's cells (decision 4) | \(\operatorname{Pres}\) is per member |
| 9 | Modes | six configurations, one job set each (decisions 2a, 5) | M1 runs v2 two ways and two bound settings |
| 10 | `read` under reading (i) | not comparable (decision 16) | (i)'s reason; changes no result on file |
| 11 | Failure against a non-comparable world in a set | both orders (decision 17) | the theory does not fix it |
| 12 | Runner subsets for M4 | 1023 of X9, filed; one-locus over M1's list (decision 6) | X9 is not in M1's lists |
| 13 | Probe jobs | reported per variant, in no row (decision 6) | M1's checker list has none |
| 14 | Which runner subset a checker \(F\) meets | \(F \cup\) {W0} (decision 20) | every job reads W0's parameters |
| 15 | Tool 9 | not used; mapping stated (decision 12) | a schema without a function |
| 16 | A Clingo solve that does not finish | `timeout` for that \(F\) (decision 7) | spec 03 §7.3 |
| 17 | Marked cells | beside each relation, with M4's origin and stated identities (decision 19) | theory 4.6; ruling 7 |
| 18 | Compile (a) | refused as a relation (decision 5) | five targets |
| 19 | One order for lists | the family's filed order (decision 6a) | ruling 1 |

## 10. Choices that are the owner's

| Theory 9 item | Choice this file is written under | Where |
|---|---|---|
| 2: who admits a world | none admitted; admission does not enter `acc`; every row lists its worlds as unadmitted and conjectures | decision 8 |
| 5: transport-only variants | both: V9 and the eight two-member families, neither called \(\mathcal V\); the pair families fixed after the verdicts | decision 4 |
| 6 (a): unsettled cells | spec 03's closed-world rule; the variants put out listed apart | decisions 9, 10 |
| 6 (b): timed-out cells | excluded by spec 03's rule (the coercion item 6 (b) names), listed apart, the cell never written as refuted | decisions 8 to 10 |
| 6 (c): where Pres is built | the constructor's side, `src/fable_constructor/retention.py` | decision 10 |
| 11: a claim that does not apply | both readings; (i) extended to `read`; across worlds, both orders (`failure_first`, `nc_first`) | decisions 16, 17 |

## 11. What M5's text cannot have built as written, and what is done instead

- **"by spec 03's rule" and W4-04's `boundary_p1`.** Spec 03's boundary rule has no job in its head; read literally
  over W4-04's two jobs it gives 10 ordered pairs, not 8. Done instead: the rule per job, the union beside it
  (decisions 12, 13).
- **"part A ... outside the record".** M3 has since filed part A in the record; it is read from there (decision 3).
- **"the runner relation for every subset in M1's runner list" for "M4's worlds".** M1's runner list is over F1. Done
  instead: a list of X9's 1023 subsets filed before the run (decision 6).
- **The family of G and "every transport variant of O" as a family of \(\operatorname{Pres}\).** The text's
  \(\mathcal V\) is a family of "organization edits" (Draft line 419); whether transport-only variants are members is
  the owner's (item 5). Done: both families, neither called \(\mathcal V\) (decision 4).
- **"the variants an unsettled cell put out".** Under spec 03's rule a variant is in or out. Done: the lists of
  decision 9, which name the variants whose exclusion rests on an undecided cell alone. On the records none is
  expected (8.1); only H1 exercises them.

## 12. What this specification does not settle, and what cuts against it

- **The relations cannot disagree in a way that tests the rule against merging.** On F1's 31 subsets the merged and
  separate relations never differ (evidence 6a); the layout case shows the form, not that keeping them apart matters.
  The seven O variants refuted at the identity pair are out of every checker row while the runner's O is kept on
  three; that comes from the anchor maps (evidence 6a, swaps), not from content.
- **Pairing \(F\) with \(F \cup\) {W0} invites a misreading.** Set beside the runner's W0, a refutation at the
  identity pair reads as a failure at W0's state, which it is not (decision 20; evidence 6d). Set beside \(F\) alone,
  parts A and B give the same counts in 8.3 (G is not comparable everywhere under (i), and every other account holds
  at W0); they would differ where an account fails at the base.
- **Both orders of decision 17 are reported;** the owner's condition favours `failure_first` but does not fix it.
- **The marked-cell column under-marks wherever no rule or stated entry covers a cell.** `no_receipt` is textual (M2
  spec, decision 14; M3's finding on compile (a)); M4's origin marks are read from a quantity's text and two facts of a
  world's lines and miss identities the lines fix (Gl in N and E0, Gh in E0; M4 spec 4.1); the stated entries are those
  the reading listed (Gb; O on W1 and W5), found after the results were known. An unmarked kept row does not show that
  a pass adds detail.
- **The pair families are fixed after every verdict they are computed from** (decision 4): `pres_F` does not depend on
  it, but each pair family's `boundary_pairs` and separating jobs are reported for a family chosen with the results
  known.
- **Everything here runs on an answer holder's case.** \(\operatorname{Pres}\) on F1 is \(\{G\}\) or
  \(\{G, O_{\text{anch}}\}\) because of how the target and the anchor maps were written (evidence 6, 6a); the relation
  is machinery, tested on known answers, and says nothing about which account is right.
- **Not computed:** supports, critical blocks and the theorem guard (spec 03 §6.1, §6.2 items 1, 2; W4-02, W4-03;
  M5's "Left out"); the joint rule of Draft line 413 as a computed relation; the world-state readings as a condition on
  \(\operatorname{Pres}\).

## 13. The reading's findings and their answers

The reading recomputed every table of the first draft's section 8 from M1's run of record (clingo and Python) and
agreed with all but one sentence of H1. Each row is one finding under the reading's own number; rulings are the
orchestrating session's for stage 2.

| Finding | Answer |
|---|---|
| B1, two orders for lists | Changed: one order, the family's or source's filed order, everywhere (decision 6a; ruling 1). |
| B2, `read_through_rerun` against H1 | Changed: defined as cells whose first call timed out and whose re-run did not; H1's rows unchanged (e/p1 only) (decision 9; ruling 2). |
| B3, `missing` as refusal, field and assertion | Changed: a refusal only (`missing_cell`), no row field; 8.1 asserts no table refused (decisions 9, 22). |
| B4, the layout case's "no cells" | Changed: the checker side names the nine checker variants and the runner side G, O, Gb, Ob, Cb, each under its own name; "no cells" dropped (8.6; ruling 9). |
| B5, one relation per job set | Changed: a relation is taken over the checks of one `one_target` job set, selected as decision 2a says (M1's first job family, so a vary's job set is not taken); two cells for one (variant, job), a mix of modes, targets, transports or checkers refused (decisions 2a, 5, 22; ruling 3). |
| B6, pair families | Changed: two members each; completeness checked on V9's table before restricting; filed into the test's own record, or into a copy of a loaded log; the report cites the head as read and after M5's filings (decisions 2, 4; ruling 4). |
| B7, no interface for the hand tables | Changed: table-level functions take plain cells; the record step is separate; the hand tables go through the table-level functions, W4-04 through the one taking `acc` facts (decisions 1, 2a; ruling 5). |
| B8, M4's origin left out for the wrong reason | Changed: the column takes M4's origin marks under T1 and T2 (decision 19; ruling 7). |
| B9, H2 does not pin reading (i)'s order within a world | Changed: account `t` added (8.5; ruling 8). |
| C1, decision 17's warrant | Changed: the theory does not fix the order; both orders computed, reported and asserted, marked the specification's own under item 11, with the owner's condition as a reason on file and Cb's figures beside Ob's (decision 17; section 10; ruling 6). `nc_worlds` and `failed_worlds` are filled for every variant. |
| C2, decision 20's reason | Changed: the identity pair holds W0's parameters with the frequency free; the misreading is named in section 12 and the "every account holds at W0" slip corrected (ruling 10). |
| C3, target counts | Changed: four distinct targets for the six configurations; compile (a) five targets, ten job sets (decision 5). |
| C4, the lists and the joint rule | Changed: decision 9 says what the lists give and that they do not give the joint rule's \(\operatorname{Pres}\); decision 14 names the pair (d\|g at p1) in neither boundary list. |
| C5, timeouts are coerced by the rule | Changed: decision 10 (b) says `pres_F` excludes, which is the coercion item 6 (b) names, and `out_timeout` keeps it visible. |
| C6, the column under-marks | Changed: stated marks for Gb and for O on W1 and W5; M4's origin marks; section 12 says what is still unmarked (ruling 7). |
| C7, pair families fixed after the verdicts | Changed: said in decision 4, section 10, section 12 and the report (`fixed_before_checks`) (ruling 4). |
| C8, comparison with tool 9 | Changed: the mapping stated, and `boundary_pairs_union` reported (decisions 12, 13; ruling 10). |
| W1, `in_fp` is not an external | Changed: decision 7 says the external is this file's encoding. |
| W2, which jobs \(J\) is | Changed: the five jobs W1 to W5 (decisions 6, 7). |
| W3, Clingo's warning with no `acc` | Changed: `#defined acc/2.` (decision 7). |
| W4, `conditional_certified` | Changed: named; it raises, a stated choice (decision 8). |
| W5, family names | Changed: `V9` and `G+O_x` (decisions 4, 21). |
| W6, H1 holds both an unsettled and a timeout cell | Said in 8.5. |
| On decisions 8, 13, 16 | Kept as the reading found them sound; decision 13 gains the mapping (C8). |

## 14. As built

Written after the runs, by the agent that built M5 (LLM-assisted). The code is `src/fable_constructor/retention.py`,
`tests/fable_constructor/fixtures/m5/m5_driver.py` and `tests/fable_constructor/test_m5.py`, committed together
(00f3087) after the expectations (6c90131) and before the first run of the test.

### 14.1 Choices made while building

- **The driver reads everything from the records.** V9 is the log's first `family` input; the six job sets are
  `retention.one_target_job_sets`; compile (a)'s checks are those whose job set has the form `compile_down`; parts A
  and B are the runner cells whose payload `part` is `A` or `B`; the M4 sources are the M4 record's runner cells of
  their accounts. Nothing is taken from a driver's in-memory context, so a log copied from `M5_M1_RECORD` or
  `M5_M4_RECORD` is read exactly as a built one.
- **Admission and conjecture marks** are read once per world (`derive.world_status`) and looked up per row: for
  the checker from the statements the first job family names (W0 and the jobs), for the runner from the world
  statement each runner cell reads (one statement per world, asserted).
- **Stated marks** enter a cell's marks as `stated:<id>` (for a runner cell under both T1 and T2). `O_fair_passing`
  marks every O variant's cells on W1 and W5, refuted ones included; a mark changes no relation. Since fix round 1
  an entry's `configurations` field is read (`"all"`, or a list of configuration names); in stage 2 it was not read
  and the mark applied in every configuration, which is what `"all"` says.
- **The running checker is compared with the cells' checker** only when a log was copied; a log built in the test
  carries the running checker by construction.
- **Pair families**: before each restriction the V9 table is checked again (`checker_table`), so a missing V9 cell
  refuses every family of that job set.
- **`side_by_side`** is written for every configuration and family (6 × 9 × 31 = 1674 entries), indices only.
- **The compile (a) refusal** records the number of checks refused (20) beside its code.
- **`render`** writes, right of the separator, one clause per runner source, reading and order, each naming every
  account of the source with `kept`, `out` or `nc`.
- **Test-only checks not in section 8**: `test_records` asserted in stage 2 that M5 files exactly eight events
  into the M1 log and none into the M4 log (since fix round 1 it compares the filed events' kind, role, members and
  reads with the families of section 2.2, ruling 3); `test_named_log_is_copied_not_written` names the M4 log the test
  built, files an event into the copy and checks the named log's sha256 is unchanged; a runner table with an
  unknown verdict is refused (`status`) and one with a missing (account, world) is refused (`missing_cell`).

### 14.2 What the runs showed

- **Before the test was committed**, `retention.py` was imported once on W4-04 and H1 to check that it ran; the
  printed values agreed with section 8.5. The expectations were already committed (6c90131) and nothing was changed
  after it.
- **Run 1** (00f3087; records copied from logs built by M3's and M4's drivers at this commit, with `-x`): stopped at
  `test_w4_04` on a fault of the test's code, a chained comparison (`a <= b is True`). Fixed in c8831f8; no
  expectation changed.
- **Run 2** (c8831f8, the same copied logs): 29 passed in 4.3 s. The copied logs' checker matched the running one.
- **Run 3** (c8831f8, records built by the test, as the brief runs it): 29 passed in 259 s, almost all of it
  building M1's record.
- On the records: M1's log as read ends at seq 1905, after M5's filings at seq 1913; V9 is seq 28, the pair families
  1906 to 1913, so `fixed_before_checks` is true for V9 and false for the eight. Four target digests over the six
  job sets. Clingo 5.8.3; the program's sha256 is `bb6406bd...`. Every expectation of section 8 held as filed:
  8.1 (all six configurations and nine families), 8.2 (both readings and both orders, with the marked counts under
  T1 and T2), 8.3, 8.4, 8.5 and 8.6. No expectation was changed after a run.

### 14.3 What the tests do not show

As corrected in fix round 1 (section 15); the stage 2 list is summarised at the end.

- **The twin is not a second reading.** The Clingo program and the Python twin take the same `acc` set, built once
  from decision 8's status mapping, and the twin transcribes the same quantifier and the same per-job boundary. It
  catches a slip in the Clingo encoding; it cannot catch a misreading the two share (which statuses give `acc`, the
  closed world, per-job against job-free boundary). The out-lists, `read_through_rerun`, the inclusion check,
  `boundary_undecided`, the separating jobs and the whole runner relation are computed once, with no twin. The
  reviewer's recomputation, from the raw events and spec 03's literal program, is the only independent reading on
  file; it agreed on its sample.
- **A timeout is shown only by forcing it.** No solve has timed out on its own; the tests replace the wait on a
  solve (`retention._wait`) to report one row's solve, or every solve, as not finished.
- **Undecided cells occur only in H1.** On the records every checker cell is certified or refuted; `out_unsettled`,
  `out_timeout`, `out_error`, `read_through_rerun` and `boundary_undecided` are empty there.
- **`render`** is compared line by line on H1 (left side), on G+O_anch under v1/pos (left side) and for structure on
  V9 under every configuration; the right side is checked for structure only. The layout test's split of the left
  side on ", " would break on a variant in two out-lists, which no record row has.
- **Boundary pairs** are compared as lists for V9 and G+O_anch under v1/pos and v2 unassigned/pos; elsewhere by
  count.
- **The marked column equals `pres_F` on the records** because the stated mark was written, after the results were
  known, to cover O_anch on W1 and W5 (section 12); the column shows which cells a rule or a stated identity covers,
  not that an unmarked pass adds detail. The M4 cells' marks are compared with a rule over `expected_m4.json`,
  whose origins under T1 and T2 M4's fix round now asserts for every reading (its `_fix_round_1`).
- **The side-by-side pairing compares nothing**; the layout case shows the form only (section 12).
- **The difference check on the checker** never saw a difference; its failure path is untested.
- **Stage 2's list**, for the record: it named the untested timeout row, the four refusals no test reached, the
  runner rows asserted by count and `render` checked for structure only; it did not name the boundary asserted by
  count, the pair families not read back, the per-cell marks checked for type only, the missing-claim hazard, a
  cell without a checker or mode, or that the twin is one reading written twice (review A2, A3, A4, A5, B2, B3).

### 14.4 Fix round 1's runs

- Expectations filed in 8c6778e, before the round's code; the code in 8b8a2fb.
- **Run 4** (8b8a2fb before commit, records copied from logs built by M3's driver and by M4's driver after M4's fix
  round): 43 passed in 6.2 s, at the first run.
- **Run 5** (8b8a2fb, records built by the test): 43 passed in 244 s.
- No expectation was changed after a run.

## 15. After the review

A second agent re-ran the build (29 passed) and recomputed a sample of `expected_m5.json` from the raw events with
no difference; its findings are answered here under its numbers, under the orchestrating session's rulings for
fix round 1. Expectations added are in `expected_m5.json` (`_fix_round_1` says they are filed after the runs they
come from).

| Finding | Answer |
|---|---|
| A1, a timed-out solve read as a failure | Changed (ruling 1): a timed-out row has no value and no out-lists, decides no inclusion pair (`inclusion.undecided`), and `render` writes it as `not decided (solve timeout)`; every solve, the boundary's included, runs under the limit (the boundary has a solve of its own, made first; the unbounded fallback is gone). `test_h1_timeout` forces H1's {p1, p2} row and `test_h1_all_timeout` every solve, against `h1_timeout` (decisions 7, 11, 21). |
| A2, boundary by count | Changed (ruling 2): `boundary_pairs_lists` for V9 and G+O_anch under v1/pos and v2 unassigned/pos, compared as lists, per job and union. |
| A3, pair families not read back | Changed (ruling 3): the driver reads each family's members back from its filed event and computes the restriction from them; `test_records` compares the filed events' kind, role, members and reads with section 2.2's families, and the report's input digests with the filed events (decision 4). |
| A4, a missing claim | Changed (ruling 4): refused, `missing_claim` (decision 22); tested on H2 with y's c2 dropped at w3. |
| A5, cells without a checker or mode | Changed (ruling 5): `no_checker`; a missing mode, target, transport or checker counts as a second value where any cell has it. H1 now carries a target, a transport per variant and a checker (`hand_tables.json`), so it reaches the mix checks (decision 22). |
| A6, `render` without the out-list | Changed (ruling 6): `render_checker_row` writes `out (refuted)`, `out (unsettled, timeout)` and so on; compared on H1 and on G+O_anch (decision 21). |
| A7, W4-04's inclusion by the test | Changed (ruling 7): W4-04 also goes through `checker_relation` as a certified-or-refuted table and the package's inclusion check is asserted (`w4_04.inclusion_by_code`). |
| A8, an empty selection | Changed (ruling 8): `empty_table`, in `checker_cells_of_checks`; tested with a pair family no check reads. |
| B1, refusals no test reached | Changed (ruling 9): tests for `mixed_digests` (two targets, a missing target, two transports; on the record, v1/pos with v1/nopos), `mixed_checkers`, `mixed_labels` (v1/pos with v2 unassigned/pos) and `not_in_table` (a variant, a job, a subset, an `acc` fact, a runner world, `side_by_side`); the reviewer's note on when each fires is in decision 22. |
| B2, the twin | Said in 14.3 (ruling 10); no second implementation. |
| B3, per-cell marks by type | Changed (ruling 11): every checker cell's marks (`checker_cell_marks`), parts A and B's runner cells (`runner_cell_marks`) and the M4 cells (`m4_cell_marks_rule`) by value. |
| B4, `render` on V9 only | Changed (ruling 11): also on G+O_anch under v1/pos; 14.3 says what is still structure only. |
| 14.3's runner rows by count | Changed (ruling 11): every runner row of every source, reading and order compared by letter (`runner_row_letters`), with `failed_worlds` and `nc_worlds` from the filed per-world states. |
| C1, decision 2a's signatures | Changed: 2a gives `(cells, meta)`, `runner_cells_of(rec, events)`, `checker_cells_of_checks`, and `no_receipt` and `origin` folded into `marks`. |
| C2, `#defined acc/2.`'s place | Not changed: the code passes the facts and then the program, which begins with `#defined acc/2.`, the order of decision 7's listing; the place has no effect either way. |
| C3, `configurations` not read | Changed: `mark_checker` reads it (14.1). |
| C4, `not_in_table`'s uses | Changed: decision 22 lists them. |
