---
title: "Constructor bridge 04: specification of milestone M1, the fixture in two compiles"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M1, before any run of the fixture, and revised after a second agent's re-run and review (decisions 2, 11, 14, 15, 16, 17 and 18 and section 8; marked \"After the review\"), before the run that first applied the revision, from M1's text in 02_milestones.md (its rules, the table of files to bring in, the first case and M1 itself), from sections 2 and 6 to 6d of 03_evidence_from_build_sessions.md, from sections 4.4 and 4.6 of 01_bridge_theory.md, and from the round 4 build and the round 6 scripts as references. It settles what M1's text hands to its specification and what M1 leaves open that a build must decide. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the three proposal files."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - tests/fable_constructor/fixtures/MANIFEST.json
  - tests/fable_constructor/fixtures/m1/inputs.json
  - tests/fable_constructor/fixtures/m1/expected_m1.json
layer: semantics (specification of fixture code for a proposal; see ADR-0005)
---

# Constructor bridge 04: specification of M1

M1 reproduces, on the present checker, the gene-level runs of build session 6 (X008) as two compiles and
reports every cell. It is fixture code and a test under `tests/fable_constructor/`. It adds no production code
and asserts nothing about G or O as theories: its target, worlds and variants were written by holders of the
gene-level answer (milestones, "The first case"). [Marr:A]

Each decision below says what is decided and why. "M1" is the milestone's text in `02_milestones.md`;
"evidence" is `03_evidence_from_build_sessions.md`; "theory" is `01_bridge_theory.md`.

## 1. Where things are

**Decision 1.** The files M1's rows of the table name (21 files, the rows for M1, M1 (b), its probes, its
variants, the round 4 references and the round 6 references) are copied unchanged into
`tests/fable_constructor/fixtures/brought_in/<row>/`. `fixtures/MANIFEST.json` holds each file's full sha256,
its source path and the table's prefix; `test_manifest.py` asserts each digest, that it starts with the table's
prefix, and, where the source is present in the working tree, that the source still has it. The fixture code
is in `fixtures/m1/`; the inputs of (b) are in `fixtures/m1/inputs.json` and the expectations in
`fixtures/m1/expected_m1.json`, both committed before the first run. The test is
`tests/fable_constructor/test_m1.py`. A `conftest.py` keeps pytest from collecting anything under `fixtures/`,
since one brought-in file is the round 4 build's `test_m1.py`, which runs on import. *Why:* M1's rule puts
fixture code under `fixtures/`; the copies must stay byte-identical, so the code that runs is beside them, not
in them.

**Decision 2.** The copy of X008's library that (a) needs is `fixtures/m1/lang1_m1.py`: X008's `lang1.py` with
`compile_down` alone changed. It takes a mode (`strengthened_v1` or `strengthened_v2`) and returns, per cell,
the status, the conjunct statuses, the envelope's details as the checker returns them (`details_json`, parsed),
the counterexample with both sides, and the spec it compiled. *After the review:* `compile_a.py` reads that spec
before it writes a cell's origin: it checks that the target's update is G's update (the candidate relation of the
account whose quantity is `copies`, with its prefix removed) and that the candidate is the account named, and
refuses to write the origin otherwise; the spec itself is not kept in the report. The test asserts that every
top-level definition of the copy other than `compile_down` is identical to the brought-in `lang1.py`, so the
parser is unchanged (M1, "Left out"). Part B runs the brought-in `lang1b.py` unchanged. *Why:* M1 asks for a
copy with `compile_down` changed and forbids a change to the parser; comparing definitions shows both.

## 2. The checker and its record

**Decision 3.** Every checker cell records the mode, the commit of the last change to `src/fable_harness`
(`git log -1 -- src/fable_harness`), whether that path's tree is clean, and the versions of Python, z3-solver,
clingo and pydantic. The expected commit and versions are filed in `expected_m1.json`; a run that finds
another commit, a dirty tree or other versions fails and says which. *Why:* M1's rules; the round 4 build
showed that the repository's head moves with every commit to the proposal, so the path's last commit is the
one named.

## 3. Compile (b): the one target

**Decision 4 (bound settings).** "Both bound settings" are *pos* and *nopos*. In both, every port has sort
`nonneg_real` (the lower bounds come from the sorts, as M1 says), and each update relation, on the target side
and on the candidate side, carries `<= 1` on the frequency `p0` and on each parameter it reads. *pos* adds the
positivity bound (mean survival `> 0`) to each update relation; *nopos* leaves it out. *Why:* M1 lists the
three bounds and asks for "both bound settings" without naming them; the only pair of bound settings the
evidence reports on this compile is with and without positivity (evidence 6b), which the round 4 build ran.
Lower bounds are not repeated as conjuncts, since M1 says they come from sorts.

**Decision 5 (modes).** Three runs: `strengthened_v1`; `strengthened_v2` with declared assignment (each port
assigned to the component whose relation writes it) and the judgment `no_component_restates`, stated by the
script and marked so in every cell; `strengthened_v2` with no assignment and no judgment. *Why:* M1, "Takes
in". The unassigned run carries no judgment because X008's own compile states neither, and M1 names only the
assignment; with no assigner the rule NC-1 decides before any judgment is read.

**Decision 6 (target, jobs, contracts, exclusions).** One target. Every parameter is a component at W0's
value: `Init` (`p0`), `KsAA`, `KsAa`, `Ksaa`, `Kt`; `Gen` is the update, written from G's update (it reads the
passing share `t`). Each world is one joint `rel_replace` edit `e_W` replacing the components whose values it
changes. The seven worlds W1 to W5, Wc and Wt are edits of this one target (M1: the probes are "further edits of
the same target"); no five-edit target is run. One question per world, `contract_pairs: [id, e_W]`. The other
six edits are excluded by `scope_exclusions`, given explicitly, never `auto_exclude_other_edits`; each has
`reason_kind: formal_scope` and a rationale that says the edit is another world's question and that a script
stated it (`inputs.json`). `contract_provenance` is given as `declared` (the fixture's writer declared it);
`author_boundary_tag` is left to the loader's default, `inside_beta`, and recorded in each cell. *Why:* M1,
"Built" (b); the rationale is true of this target; the boundary tag is a question M2 must settle (M2, "The
specification must settle"), so M1 records the default rather than choose.

**Decision 7 (variants).** Nine: G under the glossary transport, and eight variants of O, each X008's O
without the `t` port (its update passes 1/2), differing only in the anchor list of O's update: the eight of
evidence 6b, stated with their writers in `inputs.json` before the run. Every O parameter component is
anchored to its counterpart. *Why:* M1, "Built" (b), "the variants of evidence section 6b stated in a file
before the run".

## 4. What each cell carries

**Decision 8 (status, conjuncts, pair, witness).** Each cell carries the envelope's status; the conjunct
statuses (`F1`, `F2`, `A`, `NonCircular`, `NonVacuous`, `ExposureComplete`) and `nc_failed_clause` read from the
details, never from the counterexample; for a refutation, the counterexample's kind and, if it is an
`F1Counterexample`, its `edit_id` (the pair it was decided at), `direction`, the model side `y_witness` and,
for a forward failure, the target side `z_witness`. A counterexample of another kind is kept as the checker
returns it, with no pair. *Why:* M1, "Puts out"; theory 4.6.

**Decision 9 (origin).** Each checker cell carries `origin`: who wrote the target, from which update it was
written, and `no_receipt: true` where the target was written from the candidate's own update (G's cells, in
both compiles). Each runner cell carries the part of the runner its verdict is read from (for G's `follows`
claim, the sign of next frequency against the sign of the copy ratio, both computed by the runner's own step:
X008 result 2), and `no_receipt: true` there. *Why:* theory 4.6, "A cell whose target was written from the
candidate's own update, or a runner claim read off how the runner computes the world, is no receipt for that
candidate".

## 5. The three world-state readings

The readings ask whether a refutation can be witnessed at a state some world has. A *state* is a value of the
frequency `p0` and of the parameters `sAA`, `sAa`, `saa`, `t`; the output `p1` is not part of it. The *worlds*
compared are the eight states of (b)'s target: W0 to W5, Wc and Wt (W6 has three alleles and B1 no alleles, so
neither is a state of this target).

**Decision 10 (when the readings are asked).** (r1), (r2) and (r3) are asked of a cell only if its `F1`
conjunct is false: only then has the checker reported a pair and an `F1` witness. A certified cell, and a cell
refuted by another conjunct alone (in the unassigned v2 run, every cell where `F1` holds), is reported as "not
asked" with that reason. *Why:* M1 says each reading "is read from `F1` and its witness".

**Decision 11 ((r1), how the returned witness is compared).** The witness point is the union of the target
side (`z_witness`, target port names) and the model side (`y_witness`, mapped to target port names by the
transport's port map); where both carry a port, the target side is used, and a disagreement is reported. The
side that *has* the point is the target side for a forward failure and the model side for a backward failure.
(r1) is true if some world W of the eight agrees with the point on every state variable the point carries,
and, for a state variable it does not carry, either the side that has the point does not read it (then it is
free), or the value that side's update needs at the point equals W's. For this fixture that variable is `t`;
the value the target's update needs is \(t = (p_1 m - p_0^2 s_{AA}) / (2 p_0 (1-p_0) s_{Aa})\), with \(m\) the
mean survival; if the denominator is zero, `t` is free. An empty-anchor refutation carries no point: (r1) is
false, reported as "no state witness". *Why:* the round 4 build found that (r1) turns on which world is
compared and whether `t` is imputed (evidence 6c: 0 to 7 cells). Comparing with every world removes the first
choice (M1's (r1) is "some world's state"); requiring the side that has the point to reach it at the world's
share settles the second without imputing a share the point does not need.

*After the review.* Two further rules the code applied and this decision did not state: a world matches only if
the point's `p0` is strictly between 0 and 1 (always so when a world matches, since every world's is); and the
needed `t` is also free when an input to it (`p0`, `p1` or a survival) is missing from the point. Neither changes
a cell here. And (r1) is reported and asserted under two named readings, since the evidence's "0 to 7" spans
them (review F3): **(r1)**, as above, reading both sides; and **(r1′), model side only**: the point is the model
side alone (`y_witness`, mapped), every state variable it does not carry is free, and it is compared with all
eight worlds (round 4's reading without imputing `t`). The difference is S1f: its identity-pair witness is W0's
state on the model side, but its target side carries `t = 23/36`, so it counts under (r1′) and not under (r1).

**Decision 12 ((r2) and (r3), how they are asked).** Both are asked of the checker in the rebased form of
evidence 6d (`round_6_m1/m1b_atstate.py`), never in the pinned one-target form, which gives false refutations
(6d). For each variant, each world X of the eight, each run of decision 5 and each bound setting, the target
and the candidate are rebuilt with X's state as the base, no edit, contract `{id}`, and each parameter pinned as
a conjunct of both update relations (`t` only on a side that reads it). A witness exists at X's state if and
only if that call's `F1` conjunct is false with direction `forward` or `backward`; an `empty_anchor` failure
there is no witness at a state. (r2) asks this for X the world of the pair the cell was decided at (`id` is W0;
`e_W` is W). (r3) asks it for each world of a pair of the cell's contract (W0 and W) and is true if either has
one. *Why:* M1 hands "how (r2) and (r3) are asked" to this specification and names 6d; the pinned form failed.

**Decision 13 (backward failures and empty anchors).** A backward failure is read by decision 11 with the model
side as the side that has the point; for (r2) and (r3) it is a witness like a forward one. An empty anchor gives
false under every reading and is reported as such. (On this fixture no such cell is expected; the rule is filed
so that one cannot be read after the fact.)

**Decision 14 (the readings in compile (a)), after the review.** (r1) and (r1′) are reported for (a)'s cells.
(r2) and (r3) are asked for (a)'s cells whose `F1` is false, wherever a pair is a world's state. The first text
of this decision said no pair of (a) was a world's state; that was false (review F2). In X008's compile a
parameter that is not a knob is written in at the world's value, which equals the base's, and `p0` at the
world's value, so a pair's state is: the knobs at the base's values at `id`, and at `edit_k` knob `k` at the
world's value and the others at the base's. In W2's job, `id` is W0's state and `edit_t` W2's; in W3's, `id` is
W0's, `edit_sAA` W1's and `edit_t` W2's; in W4's (`p0` 1/20) no pair is any world's state, and its cells are
reported as "no world at the pair". The question is asked of the checker in X008's own encoding rebased at the
world's state: `compile_down`'s target and candidate with no knob (every parameter written in at the world's
value), `p0` fixed by `Init` at the world's value, contract `{id}`, in the cell's mode; a witness exists iff `F1`
is false, forward or backward (decision 12). (r2) asks it at the reported pair's world; (r3) at each pair of the
contract that is a world's state, true if any is.

## 6. Compile (a) and the runner

**Decision 15.** (a) compiles W1 to W5 against W0 in both modes (W0, W6 and B1 are not compiled, for the
reasons `compile_down` gives). *After the review:* (a)'s `strengthened_v2` is run without assignment and without
judgment only, as X008's own compile writes it (no `assigns`), because (a) is to reproduce X008's figures; the
`strengthened_v2` run with declared assignment and a script-stated judgment that M1's "Takes in" names is (b)'s
(decision 5). The runner runs every claim of G and O over F1 (part A) and every claim of Gb,
Ob and Cb (part B), with counts as X008 filed them (generations times alleles in part A; checks of present
variants in part B). The refusals of T1, W7, M and Xb are recorded with their lines. How a claim that does not
apply enters a relation is M5's question (theory section 9, item 11); M1 reports each claim's verdict and
combines none.

## 7. Timeouts, the report, and what the test asserts

**Decision 16 (timeouts).** A call that returns `timeout` is recorded as such and re-run once; both results are
kept in the cell, and the cell's status stays `timeout` with the re-run beside it. A timed-out at-state call
makes the reading that needs it "undecided", counted apart. *After the review:* this holds in compile (a) too
(a world whose compile returns a timed-out cell is compiled once more and that account's cell kept as the
re-run; an exception is recorded as an `error` cell, not raised). The number of timeouts is reported, not
asserted; a timed-out cell is compared with the expectations through its re-run, and its readings are read from
the re-run, so a timeout whose re-run gives the expected cell does not fail the test. A cell whose re-run also
times out, or errs, fails.

**Decision 17 (the report).** The run writes `m1_cells.json` (every cell with everything decision 8 to 13 lists,
the inputs, the checker record and the subset lists of M1) and `m1_report.txt` (one line a cell, then the
counts, the world-state counts beside the evidence's values, and every difference from the expectations) to a
directory given by `M1_REPORT_DIR`, else to pytest's temporary directory. The run of record is kept in
`fixtures/m1/report/`. The *same relation* mark is not computed (evidence 6c: it equalled the `F1` conjunct on
every cell and was taken out).

**Decision 18 (what fails the test).** A cell, count or reading that differs from `expected_m1.json` fails the
test, which names it; the world-state counts are also printed beside the evidence's values with a mark where
they differ, and that comparison asserts nothing (M1: "a difference is reported, not fixed"). An expectation
found wrong by a run is changed in a later commit naming the run; the comparison code changes with it only where
the expectation's form changes, and the commit says so.

*After the review.* The expectations filed first did not cover every field a cell carries (review F1). Every
checker cell of both compiles is now also compared, field by field, with `pinned_from_run_2.json`: status, all
six conjunct statuses, `nc_failed_clause`, the counterexample's kind, pair, direction and both witness sides,
and the origin field. Those values were taken from the run of record (run 2) after it ran, and are marked so;
they guard against change, and are not predictions. The subset lists themselves are filed in
`expected_m1.json` and compared, not only their counts.

## 8. What M1's text could not have built as written, and what is done instead

- "lower bounds from sorts" and "both bound settings": settled by decision 4.
- "the pair at which a refutation was decided" for a cell refuted by `NonCircular` alone: there is none; such a
  cell reports the counterexample the envelope returns, with no pair (decision 8).
- (r2) and (r3) for compile (a): asked where a pair is a world's state, not for W4's job (decision 14, after the
  review).
- The subset lists of M1 are filed and put out with the report; they are used by M5, not by M1.
