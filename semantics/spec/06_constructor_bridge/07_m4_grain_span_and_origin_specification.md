---
title: "Constructor bridge 07: specification of milestone M4, grain and span lines, two-locus worlds, and the origin of a runner claim"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M4, before any M4 code, from M4's text in 02_milestones.md (its rules, its row of the bring-in table, M4 itself), sections 4.1 to 4.6 and 9 of 01_bridge_theory.md, A008 and X009 in the build sessions' workspace (read, not written), the evidence file's entry on X009, the M2 specification (05) and the M3 record as built (06), and the code of M1's and M2's fixtures and of src/fable_constructor/. X009's part A was re-run once from a scratch copy to read its first failures. Revised after a reading by a second agent, before any M4 code ran, under the orchestrating session's rulings for stage 2 (section 10 answers every finding). Built and recorded in section 11; revised after a re-run and reading of the build by a second agent, under the rulings of fix round 1 (section 12 answers every finding). Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, the files of M1 to M3 or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - tests/fable_constructor/fixtures/m2/lang_m2.py
  - tests/fable_constructor/fixtures/m1/lang1_m1.py
  - tests/fable_constructor/fixtures/m3/m3_driver.py
  - src/fable_constructor/
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 07: specification of M4

M4 adds to the constructor's language a `replicator:` line and a `span:` line (A008), a claim kind that predicts
the next shares of an account's own replicator, two-locus worlds with recombination, a runner for them, and the
**origin** of a runner claim. "M4" is its text in `02_milestones.md`; "theory" is `01_bridge_theory.md`; "M2 spec"
is `05_m2_language_and_record_specification.md` (its decisions are cited "M2 decision n"); "M3 as built" is
`06_m3_record_as_built.md` (its choices "M3 Bn"); "X009" is the seventh build session's experiment, whose two files
M4's row of the bring-in table names (`run.py`, part A; `run_b.py`, part B). [Marr:A]

**What the owner has said that bears on M4.** The answers quoted in the M2 spec's opening section apply. Every
world M4 states is written from X009, a model session's experiment, so every one is a conjecture and unadmitted
(M2 decision 12a; the owner: "If so, that's fine"). On which verdicts may steer variation the owner said "A
verdict can only tell two accounts apart if it adds detail currently missing. And if it can be used to
criticize." M4 steers nothing; section 4.5 says what the origin field does and does not give those conditions.

Where M4's text and this specification differ, this specification governs and says why. A choice on a point that
theory section 9 leaves to the owner is marked **(the specification's own)** and listed in section 8. Where a
reading M4's text does not fix changes a cell, the cells are reported under each stated reading and not asserted
(milestones, "Rules for every milestone"); section 4.1 states the readings.

## 1. Where things are

**Decision 1.**

| File | What |
|---|---|
| this file | the specification, the reader's findings with their answers (section 10), and "As built" (section 11) |
| `tests/fable_constructor/fixtures/brought_in/x009/run.py`, `run_b.py` | X009's files, copied unchanged (sha256 prefixes `09b18bc3d9e99912`, `196057dee232b411`), entries added to `fixtures/MANIFEST.json` |
| `tests/fable_constructor/fixtures/m4/lang_m4.py` | the parser of **L3** (section 2): it imports `lang_m2` and changes nothing in it |
| `tests/fable_constructor/fixtures/m4/runner_m4.py` | the runner (section 3) and the claim check (section 2.6) |
| `tests/fable_constructor/fixtures/m4/x009.l3` | X009's ten worlds, its problem, the accounts Gm, Gl, Gh, Gr and the span accounts, in L3 |
| `tests/fable_constructor/fixtures/m4/one_locus.l3` | two accounts over X008's one-locus family F1 (decision 13) |
| `tests/fable_constructor/fixtures/m4/ill_formed_m4.l3` | the ill-formed blocks of section 2.7, filed before the parser first runs |
| `tests/fable_constructor/fixtures/m4/expected_m4.json` | section 6 as data, filed before any M4 code runs |
| `tests/fable_constructor/fixtures/m4/m4_driver.py` | files the statements and inputs, runs the cells into a record, replays it, recomputes origin and `no_receipt` from the replayed cells |
| `src/fable_constructor/origin.py` | the origin, derived from a runner cell's `origin_basis` under a named reading (section 4); knows no language |
| `tests/fable_constructor/test_m4.py` | the test |

The parser and runner are fixture code, as M3 B1 keeps the package free of any language and case; the origin's
rule is in the package because it reads only fields of a runner cell. One change to M3's package, in its own
commit: the input role `tolerance`, added to the `INPUT_ROLES` tuple in `record.py`. `replay.py` is not changed
(section 5.3). *Why:* the brief's scope; M3 B1.

## 2. The language: L3

L3 is L2 (M2 spec, section 2) with the lines and primitives of this section. Everything not named here is as in
L2 (blocks, `end`, comments, exact numbers, refusals that fill nothing, references, identity). [Marr:A]

**Which reader a block goes to.** A block is read by L3's rules, and otherwise handed to `lang_m2` and read by
L2's rules exactly (the same parsed content, refusals and content digest), by this rule, applied to the block's
lines with comments removed:

- a **world** block goes to L3 if it has a `locus` line naming a locus other than its first `locus` line's, a
  line whose first word is `recombine`, or a line whose first word is `survive-across-loci`;
- an **account** block goes to L3 if it has a line whose first word is `replicator:` or `span:`, a line whose
  first two words are `claim predicts`, or a `quantity` or `update:` line in which a name beginning `run_` is
  followed by `(`;
- a **problem** block always goes to L2 (L3 adds no problem line).

The first word decides, so L2's `kind replicator: …` lines (`accounts_m2.l2`, `ill_formed.l2`,
`statements_b.l1`) go to L2. Every K block of section 2.7 goes to L3 by this rule; every block of the M2 and M3
sources goes to L2.

### 2.1 World lines for two loci

A **two-locus world** is a world block with two `locus` lines naming two loci. A world block with three or more
`locus` lines naming distinct loci is refused (`too_many_loci`). Its lines:

| Line | Form | Meaning |
|---|---|---|
| heredity | `heredity copying` | as L2; `blending` in a two-locus world is refused (`two_locus_not_run`) |
| locus | `locus <L>: <alleles>` (twice) | the two loci in order; the first is locus 1. Two alleles or more per locus. A locus name, or an allele name, used twice in the block is refused (`second_line`) |
| per-organism | `per-organism 2` | as L2 |
| survive | `survive <genotype> <value>` | `<genotype>` is a genotype **of one locus** (as L2 writes it, `AA`, `Aa`, `aa`); every genotype of each locus is stated (`missing_line`); a value is a nonnegative weight with no upper bound (M2 decision 2a). A name that is no genotype of either locus is refused (`not_a_genotype`) |
| across loci | `survive-across-loci product` | an organism's survival is the product of its two locus genotypes' survivals. Required in a two-locus world (`missing_line`); any word but `product` is refused (`unknown_line`): epistasis is left out (M4) |
| recombine | `recombine <L1> <L2> <r>` | the recombination fraction between the two loci; required (`missing_line`); the two names are the world's two loci in either order (`not_a_locus`); `r` in [0, 1/2] (`value_out_of_range`) |
| start | `start <haplotype> <share>` | `<haplotype>` is an allele of locus 1 and one of locus 2 joined by `-`, in locus order (`A-B`); a name not so read is refused (`not_a_haplotype`). Shares as L2's start shares, over haplotypes: each in [0, 1]; every haplotype stated but the last, or all; the last is 1 minus the rest; all stated sum to 1, fewer to at most 1 |
| run | `run <n>` | as L2 |

`pass` lines in a two-locus world are refused (`two_locus_not_run`): the runner segregates each locus fairly, as
X009's does. A `recombine` line in a world with one locus is refused (`not_a_locus`); a world with one `locus`
line is a one-locus world, the rest of it read as L2 reads a world, and it gets no refusal that says it lacks a
two-locus line (section 12, 1.6). Haplotypes are ordered with
locus 1's alleles outer and locus 2's inner, each in its `locus` line's order (`A-B`, `A-b`, `a-B`, `a-b`: X009's
`HAP`). Repeated lines are `second_line` as in L2.

### 2.2 The `replicator:` line

A line whose first word is `replicator:`: `replicator: locus <L>` or `replicator: stretch <L1>-<L2>`, at most one
per account (`second_line`). It names the account's **grain**: one locus, or a stretch of two loci with distinct
names (`stretch A-A`, a stretch of one or of three names, and any other form are refused, `replicator_not_read`).
The grain is part of the account (theory 4.3: "a grain or span an account names (A008) is part of it"), not an
input. In a world, the grain's **units** are: for `locus L`, the alleles of L; for `stretch L1-L2`, the haplotypes
over L1 and L2 in the world's haplotype order. A stretch is matched to a world as a set of two loci, so
`stretch B-A` and `stretch A-B` name one grain; the parsed content keeps the loci in the order written
(decision 6).

An account with a `replicator:` line may not state L2's `follows change` claim: such a claim line is refused
(`claim_not_run`). L2's claim reads no grain and no runner of M3 or M4 runs it over a grain (decision 5).

### 2.3 The `span:` line

A line whose first word is `span:`: `span: <n>`, `n` an integer at least 1 (`number_not_read`,
`value_out_of_range`), at most one per account (`second_line`). The number of generations each claim of the
account predicts ahead (section 2.6). An account with a `predicts` claim and no `span:` line is refused
(`missing_line`, block level); nothing is filled from a default (decision 7). A `span:` line in an account with no
`replicator:` line is refused (`grain_not_stated`).

### 2.4 Expressions at a grain, and expressions that read the run

An account with a `replicator:` line reads L2's primitives **at its grain**, in each world, from that world's lines
and the run's current shares of the grain's units:

| Primitive | At grain `locus L` | At grain `stretch L1-L2` |
|---|---|---|
| `p(R)` | R's share among L's alleles now (the marginal of the run's haplotype shares; in a one-locus world, the run's share) | haplotype R's share now |
| `sum(e)` | over the genotypes g of L: unordered pairs of L's alleles in `combinations_with_replacement` order | over unordered pairs of haplotypes, in that order |
| `freq(g)` | g's share under random union of the grain's units at their current shares: `p(u)*p(u)` for g = uu, `2*p(u)*p(v)` otherwise | the same over haplotypes |
| `survive(g)` | the world's `survive` line for g at locus L | the product over the stretch's two loci, locus 1 first, of each locus genotype's `survive` value |
| `share(g,R)` | R's share among g's gametes at L: the world's `pass` line for g if it has one (one-locus worlds only), else copies of R in g over 2 | copies of haplotype R in g over 2: the stretch passed unbroken |
| `count(g,R)` | copies of R in g | copies of haplotype R in g |

These are the grain's **own effect** (A008 point 2): its own survival from the world's declared survival at the
stated grain, its own transmission, its units at random union. At `stretch` they say that the stretch is passed
whole, whatever the world's recombination; that is the claim's content, which a world with recombination can
refute.

**Primitives that read the run.** L3 adds `run_sum(e)`, inside which `run_freq(g)`, `run_survive(g)`,
`run_share(g,R)`, `count(g,R)` and `p(R)` may be read. `run_sum` ranges over **the run's genotypes**: unordered
pairs of the world's haplotypes (in a one-locus world, its alleles), in `combinations_with_replacement` order.
`run_freq(g)` is g's share in the run now (`x_u*x_u`, or `2*x_u*x_v`; the runner forms genotypes by random union of
haplotypes, section 3.2); `run_survive(g)` the organism's survival by the world's lines (in a two-locus world the
product across loci, locus 1 first); `run_share(g,R)` the share of grain unit R among g's gametes as the runner
makes them, recombination included (for a locus grain, the copies of allele R in g over 2, or the world's `pass`
share in a one-locus world); `count(g,R)` the copies of grain unit R in g (for a locus grain, the copies of allele
R in the two haplotypes); `p(R)` the grain's share now, as outside `run_sum`. These read what the runner computes
the world from: they are how a statement "reads a gene's success off the run's state" (theory 4.1; X009's Gm).

Rules, beside L2's (section 2.4 of the M2 spec): `run_sum` is not nested and is not inside `sum`, nor `sum` inside
`run_sum`; `run_freq`, `run_survive` and `run_share` appear only inside `run_sum`, and `freq`, `survive` and `share`
only inside `sum` (`count` may appear in either, `p` anywhere); a violation is `quantity_not_read` (or
`update_not_read` in an `update:` line). An account with no `replicator:` line that reads a `run_` primitive is
refused (`grain_not_stated`). **A quantity reads the run** when its expression contains `run_sum`; this is read
from the parsed expression, not from its values (decision 3).

**Its type is set by the claim.** A `quantity` line defines an expression; a `predicts next` claim reads its value
as a next share, L2's `follows change` claim as a ratio compared with 1. The line does not say which.

An account with no `replicator:` line reads L2's primitives as L2 does, over its one-locus world; L3 gives it no
grain (decision 5).

### 2.5 `update:` and `transport:` lines in L3

Unchanged from L2. An account with a `replicator:` line may state them, but the compile of M2 decision 5 takes only
one-locus targets and refuses the rest (`not_one_target`); M4 compiles nothing to the checker (decision 12).

### 2.6 The claim kind `predicts next`

`claim predicts next <q> over <family>`, where `<q>` is a quantity the account defines (`undefined_quantity`
otherwise) and `<family>` resolves as in L2 (M2 decision 9). It requires a `replicator:` line (`grain_not_stated`,
on the claim line) and a `span:` line (`missing_line`).

**What it claims.** Write the run's shares of the grain's units at generation t as x_t (for a locus grain, the
marginals of the run's haplotype shares). In each world of the family where it applies, for every t from 0 to
`run − n` (n the span), starting from the run's shares x_t, the account's quantity is applied n times **at its own
grain**: the first application reads the run's state at t (the grain's shares are x_t; a `run_` primitive reads the
run at t); each later application reads the grain's shares that the previous one gave, `y_{k+1}(R) = q(R)` evaluated
with `p` reading `y_k`. The claim holds at t when, for every unit R of the grain,
`|y_n(R) − x_{t+n}(R)| ≤ tol`, `tol` the tolerance input (section 5.1). One check per t: `run − n + 1` checks in a
world. A check fails when the largest error over the units exceeds `tol`. The cell's verdict is `holds` with no
failed check and `fails` with one or more.

With n = 1 this is X009's part A check: Gm and Gl compare A's share (and, here, a's as well, which with two alleles
has the same error up to rounding), Gh compares the four haplotype shares by their largest error (X009 `run.py`,
`run_world`). With n > 1 the value predicted at t = 0 is the value X009's part B iterates (`run_b.py`,
`iterate_Gl`, and `iterate_Gh`, which iterates the runner's step with r = 0); the check is not part B's, which
compares only p_A between the two grains, with no tolerance (decision 18).

**Span and the run's primitives.** A quantity that reads the run cannot be applied a second time: after the first
application there is a predicted state at the grain but no run state at the predicted generation. A `predicts`
claim over such a quantity with a span above 1 is refused (`span_not_run`). *Why:* filling the second application
from the run's actual state at t+1 would be reading the answer.

**Where it does not apply** (verdict `not applicable`, with the reason, a cell still filed): a world of the family
that has no locus the grain names; a `blending` world; a world whose `run` is less than the span, where no check
can be made (decision 16; such a cell does not hold by default). Where it applies, the units are the world's, so a
locus grain over `locus A` applies to X008's one-locus worlds (their locus is named A) and to X009's.

**Where the quantity cannot be evaluated** (decision 17). If at some check t, for some unit R, the quantity's value
cannot be computed (a division by zero) or is not finite, or the run's own mean survival is 0 so that x_{t+1} cannot
be computed, the cell's verdict is `unevaluable`: it neither holds nor fails. The cell records the generation, the
unit and the reason (`unevaluable_at`), and the checks made before it with their failures; no later check is made.
The generation `t` is that of the check that could not be made, the check from x_t, whatever the span; the unit is
the grain's unit whose value could not be computed, and `null` where the run itself stops (its mean survival is 0),
which is no unit's value. With a span above 1 the run may have stopped at any generation from t to t + n − 1; that
generation is not recorded (section 12, 1.4 and 3.3).
Every unit of the grain is checked, present or not (2.6 above); a quantity that divides by the share of an absent
unit is therefore unevaluable in that world, which L2's rule "for every allele present" (M2 decision 4) would have
skipped.

### 2.7 Refusals

L2's codes and M2 decision 8 (a refusal says what was not read and why, lists no forms, offers no repair) hold. New
codes:

| Code | Refused |
|---|---|
| `too_many_loci` | a world with three or more `locus` lines naming distinct loci |
| `two_locus_not_run` | a `pass` line or `heredity blending` in a two-locus world |
| `not_a_locus` | a `recombine` line not naming the world's two loci; a `recombine` line in a world with one locus |
| `not_a_haplotype` | a start line whose name is not a haplotype of the world |
| `replicator_not_read` | a `replicator:` line not of the two forms |
| `grain_not_stated` | a `predicts` claim, a `span:` line or a `run_` primitive in an account with no `replicator:` line |
| `span_not_run` | a `predicts` claim with span above 1 over a quantity that reads the run |
| `claim_not_run` | a `follows change` claim in an account with a `replicator:` line |

and the L2 codes `missing_line` (no `recombine`, no `survive-across-loci`, a missing locus genotype's survival, a
`predicts` claim with no `span:`), `value_out_of_range` (r outside [0, 1/2], span below 1, start shares),
`second_line`, `not_a_genotype`, `unknown_line`, `number_not_read`, `quantity_not_read`, `undefined_quantity` with
their L2 meanings. **Ill-formed blocks, filed before the parser runs** (`ill_formed_m4.l3`), each with its exact
list of (line number, code) pairs in `expected_m4.json` (a block-level refusal has line `null`):

| Block | What is wrong | Expected codes |
|---|---|---|
| K1 | two loci, no `recombine` line | `missing_line` |
| K2 | `recombine A B 3/5` | `value_out_of_range` (line), `missing_line` (block) |
| K3 | three `locus` lines | `too_many_loci` |
| K4 | a `pass` line in a two-locus world | `two_locus_not_run` |
| K5 | `start A-C 1/10` where locus 2's alleles are B, b | `not_a_haplotype` |
| K6 | no `survive-across-loci` line | `missing_line` |
| K7 | `survive AABB 1`, every locus genotype also stated | `not_a_genotype` (at the line, where L2 refuses it at block level) |
| K8 | `recombine A C 1/10` | `not_a_locus` (line), `missing_line` (block) |
| K9 | a `predicts` claim, no `replicator:` and no `span:` line | `grain_not_stated` (claim line), `missing_line` (block) |
| K10 | `replicator: stretch A-A` | `replicator_not_read`; `grain_not_stated` on the `span:` line and on the claim line; `missing_line` (block: no span read) |
| K11 | `span: 0` | `value_out_of_range` (line), `missing_line` (block) |
| K12 | two `span:` lines | `second_line` (second line), `missing_line` (block) |
| K13 | a `predicts` claim, replicator, no `span:` line | `missing_line` |
| K14 | span 5 over a quantity that reads the run | `span_not_run` |
| K15 | `run_freq(g)` inside `sum` | `quantity_not_read`; `undefined_quantity` on the claim line |
| K16 | `freq(g)` inside `run_sum` | `quantity_not_read`; `undefined_quantity` on the claim line |
| K17 | `run_sum(...)` in an account with no `replicator:` line (and a `follows change` claim) | `grain_not_stated` (quantity line); `undefined_quantity` on the claim line |
| K18 | a `follows change` claim in an account with `replicator: locus A` | `claim_not_run` |

**Refusals cascade as in L2:** a refused line leaves its slot empty, and every check that needs the slot then fires as if the line were absent (a required line refused for its value is also `missing_line`, as L2's `run 0` is; a quantity refused is undefined for the claim that names it). The ill-formed blocks' families resolve (they claim over X9 of `x009.l3`, filed before them), so no
`unresolved_reference` is expected.

## 3. The runner

### 3.1 State

The run's state at generation t is a vector x_t of haplotype shares in the world's haplotype order (in a one-locus
world, allele shares in the `locus` line's order). x_0 is the world's start lines. Numbers: every world value is
read exactly (M2's rule) and converted once, by correct rounding, to IEEE binary64; the run is computed in binary64
(decision 2). The conversion gives the same doubles as X009's decimal literals (for instance `19/20` and `0.95`,
`361/400` and `0.9025`, `36/25` and `1.44`).

### 3.2 One generation

For a two-locus world with survivals w1 (locus 1) and w2 (locus 2) and recombination fraction r. For every ordered
pair (i, j) of haplotypes, in order i outer, j inner:

- f = x_i · x_j (random union of gametes); w = w1(genotype of i and j at locus 1) · w2(genotype at locus 2),
  the organism's survival;
- w̄ accumulates f · w;
- the pair's gametes: haplotype i with weight (1 − r)/2, haplotype j with (1 − r)/2, i's locus-1 allele with j's
  locus-2 allele with r/2, j's locus-1 allele with i's locus-2 allele with r/2, in that order; each adds f · w
  times its weight to that haplotype's next share;
- x_{t+1} is the next shares divided by w̄.

This is X009's `step` (`run.py`), with its order of operations; the test asserts that the runner's x_t equals
X009's `step` iterated from X009's own world values, bit for bit, for t = 0 to 60 in all ten worlds (section 6.1).
For a one-locus copying world the step is the one M2 spec section 2.5 writes as an update,
`next(R) = sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))`, with `share` from the world's `pass`
lines (1/2 per copy without one), computed in binary64 over unordered genotypes in `combinations_with_replacement`
order. This is X008's `step_copying` in value, not in arithmetic: X008 runs it in fractions with
`limit_denominator` each generation (`lang1.py`), so on F1 the M4 runner is another runner, and its cells are not
compared with X008's. A blending world is not run by this runner.

### 3.3 X009's worlds in L3

`x009.l3` holds problem `PX9` with family `X9: E0 L0 L001 L01 L05 H0 H001 H01 H05 N`, the ten world blocks, and the
accounts. One world in full:

```
world H001             # X009 "H r=0.01": A harmful to its carriers, in coupling with a favoured B
  heredity copying
  locus A: A a
  locus B: B b
  per-organism 2
  survive AA 361/400
  survive Aa 19/20
  survive aa 1
  survive BB 36/25
  survive Bb 6/5
  survive bb 1
  survive-across-loci product
  recombine A B 1/100
  start A-B 1/20
  start A-b 0
  start a-B 0
  start a-b 19/20
  run 60
end
```

| World | X009 name | start A-B, A-b, a-B, a-b | locus A survivals AA, Aa, aa | locus B survivals BB, Bb, bb | r |
|---|---|---|---|---|---|
| E0 | E0 LE start, A neutral | 1/20, 9/20, 1/20, 9/20 | 1, 1, 1 | 36/25, 6/5, 1 | 1/10 |
| L0, L001, L01, L05 | L, A neutral in coupling | 1/10, 0, 0, 9/10 | 1, 1, 1 | 36/25, 6/5, 1 | 0, 1/100, 1/10, 1/2 |
| H0, H001, H01, H05 | H, A harmful in coupling | 1/20, 0, 0, 19/20 | 361/400, 19/20, 1 | 36/25, 6/5, 1 | 0, 1/100, 1/10, 1/2 |
| N | N r=0.1 B neutral, D ≠ 0 | 1/10, 0, 0, 9/10 | 361/400, 19/20, 1 | 1, 1, 1 | 1/10 |

Every world states all four start shares and `run 60`. X009's `wA` lists survival by copies of A (0, 1, 2), so its
`[1.0, 0.95, 0.9025]` is `aa 1`, `Aa 19/20`, `AA 361/400`. The test asserts that the ten parsed worlds, converted to
binary64, are X009's `worlds()` value for value (by importing the brought-in `run.py`, which runs nothing on import).

The accounts (span 1), each `over X9`:

```
account Gm gene-level, read off the run's state
  replicator: locus A
  span: 1
  quantity nextm(R) = run_sum(run_freq(g)*run_survive(g)*run_share(g,R)) / run_sum(run_freq(g)*run_survive(g))
  claim predicts next nextm over X9
end

account Gl gene-level, locus grain
  replicator: locus A
  span: 1
  quantity nextg(R) = sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))
  claim predicts next nextg over X9
end

account Gh gene-level, haplotype grain
  replicator: stretch A-B
  span: 1
  quantity nextg(R) = sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))
  claim predicts next nextg over X9
end

account Gr reads the run without survival
  replicator: locus A
  span: 1
  quantity nextr(R) = run_sum(run_freq(g)*count(g,R)) / 2
  claim predicts next nextr over X9
end
```

Gm is X009's `pred_Gm` in value (A's marginal survival over the actual genotype state: with fair segregation at
locus A, `run_share(g,A)` is A's copies in g over 2 whatever the recombination); Gl is `pred_Gl` (locus A's own
survival at the current p_A, Hardy–Weinberg proportions); Gh is `pred_Gh` (haplotypes as alleles of one locus,
genotype survival, no recombination). Gl and Gh share their quantity's text; they differ only in the `replicator:`
line, which is A008's point 4 (rivals that differ only in grain). **Gr** is not X009's: it reads the run and leaves
out survival, so its value is A's share now, and it fails wherever A's share changes. It is the fixture ruling 2 of
stage 2 asks for, a quantity that reads the run and fails. Span accounts `Gl5`, `Gl20`, `Gh5`, `Gh20` are Gl and Gh
with `span: 5` and `span: 20` (section 6.3).

**Writers (decision 19).** X009's worlds, problem and Gm, Gl, Gh are filed with writer `{name: "X009 (build session
7), stated in L3 by the M4 build agent", as: "model"}`; Gr, the span accounts, Gc and Gcm (section 6.5) and the K
blocks with `{name: "the M4 build agent", as: "model"}`. Every model event is tagged `inside_beta` by the M4 build
agent, as M3 B4 does; that is not a judgment of where any writer stands.

## 4. The origin of a runner claim

### 4.1 The rule, and its readings

M4: "whether its quantity is read off the run's own state, or its grain is the unit the runner transmits in that
world." The origin of a runner cell is a set of at most two **marks**, both syntactic:

- **`run_state`**: the claim's quantity reads the run (section 2.4: its expression contains `run_sum`). It is read
  from the quantity's text and is the same in every world.
- **`transmitted_unit`**: the account's grain is the unit the runner transmits in that world. M4's text does not fix
  what that unit is. Two readings fit every cell M4's "Done when" lists, and both are stated:
  - **(T1)** the runner's whole state unit, when passed unbroken: in a one-locus copying world, its locus; in a
    two-locus world with r = 0, the stretch over both loci; with r > 0, none.
  - **(T2)** at r = 0, every grain inside what the runner passes unbroken: in a one-locus copying world, its locus;
    in a two-locus world with r = 0, each locus and the stretch; with r > 0, none.

  Both read only the world's number of loci and whether its recombination fraction is 0. A grain equals a unit when
  it names the same set of loci. A blending world transmits no unit under either.

A cell with neither mark has origin `[]` ("carries neither", M4). A cell can carry both. Origin is `null` for a cell
whose claim has no grain (L2's `follows change` claims, M3's runner cells): those cells carry no `origin_basis`.
[Marr:A]

**What the rule rests on** (ruling 4). The marks are read from a quantity's text and from two facts of a world's
lines: how many loci it has and whether r is 0. They are not a test of whether a claim's pass is fixed by how the
world is run. The reading "any unit passed intact" (each locus at any r) is excluded, because it marks Gl in E0 and
N, which M4 says carry neither. But the marks do not track the identities they are named for. In N, locus B is
neutral, so the organism's survival does not read locus B and Gl's step is the runner's step for A's share
exactly, from the world's lines; in E0, the start has no association between the loci and survival is a product
across loci, so the association stays 0 and Gl and Gh are exact (the reader's runs: Gl's largest error 2e-16 to
8e-16 with B neutral over random starts and r; Gh's 5.6e-16 in an E0-like world with A selected). These passes carry
neither mark under either reading. **An empty origin does not show that a pass adds anything the world's lines had
not already fixed** (section 9).

### 4.2 How it is recorded

The runner computes, per cell, an **`origin_basis`** in the cell's payload: `reads_run` (bool, from the parsed
quantity), `grain` (the sorted list of the loci the grain names, or `null`), `world_loci` (the sorted list of the
world's loci, or `[]` for a blending world) and `r_zero` (true for a one-locus copying world and for a two-locus
world with r = 0; false otherwise). `src/fable_constructor/origin.py` derives `origin(cell, reading)`, for reading
`T1` or `T2`, from it alone: `run_state` if `reads_run`; `transmitted_unit` if `grain` is not `null`, `r_zero` is
true, and `grain` equals `world_loci` (T1) or is a non-empty subset of `world_loci` (T2); `null` if the cell has no
`origin_basis`. The origin is a derived status (M2 spec, 3.5) and is never stored. The driver recomputes it from
the replayed cells and compares (section 5.3).

### 4.3 `no_receipt` on runner cells (decision 10)

M2 decision 14's runner rule, as M3 built it (`derive.no_receipt`: `runner_part.quantity_from ==
runner_part.runner_step`), is the one rule. M4 says how its runner fills the two fields, **by text**, as decision 14
reads checker cells by text:

- `runner_step` is `"step_two_locus"` in a two-locus world, `"step_copying"` in a one-locus copying world, and
  `"not run"` in a world the runner does not run (blending), where `quantity_from` is always `"quantity <text>"`;
- `quantity_from` equals `runner_step` when the claim's quantity, as the parser normalizes it (`ast.unparse`), is
  **the runner's step written in L3** for that world: either the run form
  `run_sum(run_freq(g) * run_survive(g) * run_share(g, R)) / run_sum(run_freq(g) * run_survive(g))`, at any grain
  (it is how the runner computes the next share of any unit it holds); or the grain form
  `sum(freq(g) * survive(g) * share(g, R)) / sum(freq(g) * survive(g))` when the grain is the runner's whole state
  unit and r = 0 (T1's unit; there the grain's primitives are the runner's). Otherwise `quantity_from` is
  `"quantity <text>"`.

So: Gm true in every world (theory 4.6 names X009's Gm); Gc and Gcm true in F1's copying worlds (X008 result 2, the
same identity M3 holds true for G); Gh true at r = 0 (C021: "the haplotype grain at r = 0 is again an identity") and
false at r > 0; Gl false everywhere; **Gr false everywhere**, though it carries `run_state`. This rule does not
depend on the open reading of 4.1: it names T1's unit, the runner's state unit, not "the unit transmitted". On M3's
cells it changes nothing (their `runner_part` is filed and is not recomputed). Like decision 14 it is textual: a
quantity equal in value to the step but written otherwise (X009's own `pred_Gm`, written with `count(g,R)/2`) gets
`false`; section 9.

### 4.4 What the origin does not do

- **It does not say whether a claim holds.** It is computed from lines, not runs. A `transmitted_unit` mark alone
  does not make a claim an identity (an account counted by carriers at a one-locus world's locus would carry it and
  fail), and a `run_state` mark does not either (Gr).
- **It is not computed for checker cells.** A checker cell's origin is the target's writer and `written_from` and
  `no_receipt` (M2 decision 14; M3 B2).

### 4.5 On X009's worlds

| Account | E0 | L0 | L001, L01, L05 | H0 | H001, H01, H05 | N |
|---|---|---|---|---|---|---|
| Gm (T1) | `run_state` | `run_state` | `run_state` | `run_state` | `run_state` | `run_state` |
| Gm (T2) | `run_state` | `run_state`, `transmitted_unit` | `run_state` | `run_state`, `transmitted_unit` | `run_state` | `run_state` |
| Gl (T1) | `[]` | `[]` | `[]` | `[]` | `[]` | `[]` |
| Gl (T2) | `[]` | `transmitted_unit` | `[]` | `transmitted_unit` | `[]` | `[]` |
| Gh (both) | `[]` | `transmitted_unit` | `[]` | `transmitted_unit` | `[]` | `[]` |
| Gr (T1) | `run_state` | `run_state` | `run_state` | `run_state` | `run_state` | `run_state` |
| Gr (T2) | `run_state` | `run_state`, `transmitted_unit` | `run_state` | `run_state`, `transmitted_unit` | `run_state` | `run_state` |

M4's "Done when" holds under both: Gm's origin includes `run_state` everywhere; Gh's is `transmitted_unit` at r = 0;
Gl in E0 and N and Gh in E0 carry neither. The cells of Gm, Gl and Gr in L0 and H0 differ between the readings, and
so do those of the span accounts Gl5 and Gl20 there (not in the table above): ten cells, reported under each reading
(section 11.2). Since the review, each reading's value is compared with the value filed for it, a check of the
rule's code that answers nothing about which reading is meant (section 12, 1.2).

**What it gives the owner's conditions.** M6 decides which verdicts steer; M4 computes no steering mark. On "adds
detail currently missing": a mark says the claim's quantity is written from the runner's state, or its grain is the
runner's unit in a world of that shape; an empty origin says neither, and **does not** say the pass adds detail (N
and E0 above; section 9). On "can be used to criticize": a failure records its first generation and largest error,
and a mark does not discount it (Gr fails with `run_state` and `no_receipt` false).

## 5. The record

### 5.1 Events M4 writes

In order, into a new log (M3's package, no M3 event touched):

1. `statement` events, language `L3` for blocks read by L3's rules and `L2` for blocks handed to `lang_m2`, parser
   `lang_m4` with its `PARSER_VERSION` (`"lang_m4 1"`) and file; refused blocks as `refusal` events (M2 spec, 3.2).
   Order: from `statements.l1`, the problem P1 and the worlds W0 to W6 and B1, which F1 needs to resolve (T1, W7,
   G, O and M of that file are refused by L2 and read by nothing here, so they are not filed); then every block of
   `x009.l3`, `one_locus.l3` and `ill_formed_m4.l3`.
2. `input` events: the **runner** (role `runner`: `fixtures/m4/runner_m4.py` with its sha256 and its data files,
   and `arithmetic: "binary64"`), writer the M4 build agent as `script`; the **tolerance** (role `tolerance`, new:
   value `"1/1000000000"`, read exactly and converted to binary64, which gives X009's `1e-9`), writer
   `{name: "X009 (build session 7)", as: "model"}`, tagged `inside_beta` by the M4 build agent (decision 19).
3. A `runner_cell` per (account, claim, world of its family): Gm, Gl, Gh and Gr over X9's ten worlds (40), the four
   span accounts over the same ten (40), and Gc and Gcm over F1's eight worlds (16): 96 cells. Each reads the world's
   statement, the account's statement, the runner input and the tolerance input, writer the runner (`as:
   "runner"`).
4. A `replay` event (M2 spec, 4.1): every statement re-parsed, every runner cell re-run with the recorded runner.

No `job_set`, `compile`, `check`, `family` or `admission` event: M4 compiles nothing to the checker, computes no
relation, and admits no world.

### 5.2 A runner cell's payload

The filer's fields (`account`, `claim`, `world`, `runner`, `runner_part`, `args`; M3's `RUNNER_CELL_META`) and the
runner's result:

| Field | Type | On a `predicts` cell that applies | On `not applicable` |
|---|---|---|---|
| `verdict` | string | `holds`, `fails` or `unevaluable` | `not applicable` |
| `not_applicable_reason` | string or `null` | `null` | the reason |
| `span` | integer | n | n |
| `counts` | object | `{"checks": c}`, the checks made (`run − n + 1`, fewer if unevaluable) | `null` |
| `failures` | integer | failed checks | `null` |
| `first_failures` | integer or `null` | the first failed t (for M3's `follows change` cells this field holds a structure: its type is the claim kind's) | `null` |
| `max_error` | JSON number or `null` | the largest error over the checks made, a finite binary64 written as a JSON number; `null` if no check was made | `null` |
| `unevaluable_at` | object or `null` | `{"t", "unit", "reason"}` when `unevaluable`, else `null` | `null` |
| `origin_basis` | object | section 4.2 | section 4.2 (a blending world: `world_loci` `[]`, `r_zero` false) |

`args` holds what replay hands the runner (the account and claim by name); the runner takes the statements' texts
from the record events the cell reads, as M3's fixed runners do.

### 5.3 What has to grow

- **`record.py`: the input role `tolerance`**, added to the `INPUT_ROLES` tuple. *Why:* what counts as passing is
  an input (theory 4.3, "tolerance on observed targets"); M3 added roles the same way (M3 B2). Its own commit.
- **Replay, without a change to `replay.py`.** M3's fix round made replay compare every key of a runner cell that is
  not in `RUNNER_CELL_META`, so `verdict`, `span`, `counts`, `failures`, `first_failures`, `max_error`,
  `unevaluable_at`, `not_applicable_reason` and `origin_basis` are compared. `runner_part` is in `RUNNER_CELL_META`
  and is not compared by replay; the replay runner returns it as well, and **the driver** compares it with the
  recorded one, and recomputes from the replayed cells the origin under T1 and T2 and `no_receipt`, comparing each
  with the value derived from the recorded cell (ruling 6).
- **New:** `src/fable_constructor/origin.py` (section 4.2).

## 6. Expected results ("Done when"), filed before any M4 code runs

All in `expected_m4.json`. Integer counts are compared exactly; errors as stated.

### 6.1 X009's part A table, reproduced from L3

Failed checks of 60 (span 1, tolerance 1e-9), the first failed generation, and the largest error. The counts and
first failures are X009's (README's table and, for first failures, X009's `output.json` from the scratch re-run).

| World | Gm fails | Gl fails (first) | Gh fails (first) | Gl max error | Gh max error |
|---|---|---|---|---|---|
| E0 | 0 | 0 | 0 | ≤ 1e-12 | ≤ 1e-12 |
| L0 | 0 | 60 (0) | 0 | 0.0455 | ≤ 1e-12 |
| L001 | 0 | 60 (0) | 60 (0) | 0.0407 | 0.00224 |
| L01 | 0 | 60 (0) | 60 (0) | 0.0192 | 0.0111 |
| L05 | 0 | 24 (0) | 26 (0) | 0.0176 | 0.0519 |
| H0 | 0 | 60 (0) | 0 | 0.0455 | ≤ 1e-12 |
| H001 | 0 | 60 (0) | 60 (0) | 0.0333 | 0.00185 |
| H01 | 0 | 60 (0) | 60 (0) | 0.00925 | 0.00546 |
| H05 | 0 | 24 (0) | 25 (0) | 0.00898 | 0.0267 |
| N | 0 | 0 | 60 (0) | ≤ 1e-12 | 0.00864 |

Gm: 0 failed of 600, largest error ≤ 1e-12 in every world. **What is asserted equal with X009** (ruling 7), against
this table and, live, against the brought-in `run.py`'s `run_world` on each world: the failure count and the first
failed generation of every cell (exact); for a failing cell, the largest error rounded to three significant figures
(X009 rounds so: `float(f"{e:.3g}")`); for a cell with no failure, only that its largest error is at most 1e-12
(X009's values there are of A alone, from another order of summation, and are not compared). Verdicts: `holds` where
0, `fails` elsewhere. M4's own figures (Gm 0 of 600; L001: Gl and Gh 60 of 60; L05: Gl 24 and Gh 26) are rows of
this table. Also asserted: the runner's state x_t equals X009's `step` iterated from `worlds()`, bit for bit, for
t = 0 to 60 in all ten worlds.

**The margins at the tolerance** (decision 2; the reader's independent implementation, another order of summation,
gives every count): the closest check is L05 Gh at t = 25, error 1.00696e-9, 0.7% above 1e-9; next L05 Gl at t = 24,
9.23e-10, 7.7% below. Order-of-operations differences are about 1e-16 absolute. The counts do not hang on X009's
order; the bit-for-bit state does.

### 6.2 Origins and `no_receipt`

Asserted (same under T1 and T2): every cell of section 4.5's table outside Gm, Gl and Gr in L0 and H0, that is 34 of
40 cells, including all of M4's "Done when". Reported under each reading, not asserted: Gm, Gl and Gr in L0 and H0 (6
cells; ten with Gl5 and Gl20 in L0 and H0, section 11.2; since the review every cell's value under each reading is
compared with the value filed for it, the span accounts' included, section 12). `no_receipt` (decision 10, asserted): Gm true in all ten; Gh true in L0 and H0, false in the other eight; Gl
and Gr false in all ten.

**Gr** (expected, filed): verdict `holds` in E0 (A neutral, no association: A's share does not move); `fails` in the
other nine, with first failure 0; its failure counts are reported, not asserted (no figure on file predicts them).

### 6.3 Span

For Gl5, Gl20, Gh5, Gh20 in each of the ten worlds of X9 (part B used L, H and N; E0 is added), the predicted share
of A at t = 0 after n applications (for Gh, the sum of the predicted shares of A-B and A-b) equals `run_b.py`'s
`iterate_Gl(pA(x0), wA, n)` and `iterate_Gh(x0, wA, wB, n)` within 1e-12; and Gl, Gh at n = 1 likewise. The span
cells' failure counts are **reported, not asserted** (since the review they are filed values the test compares the
cells with, outside "Done when"; section 12, 1.1).

### 6.4 Parsing

- Every block of `x009.l3` and `one_locus.l3` parses; every K block is refused with exactly the (line, code) pairs
  filed (and, since the review, a block-level refusal with its reason; section 12, 1.5); each block goes to the reader section 2's rule gives it (filed per block).
- **L3 reads L2's sources as L2 does:** for every block of `statements.l1`, `statements_b.l1`, `accounts_m2.l2`,
  `ill_formed.l2`, `ill_formed_2.l2` and `m3/w3prime.l2`, `lang_m4` hands it to L2 and gives the same refusals
  (block, line, code) and, for a parsed block, the same content digest as `lang_m2`.
- Gl and Gh have different content digests; Gl5 and Gl differ only by span and have different digests.
- Refusal reasons list no forms (M2 decision 8; the check of M2's test is applied to L3's reasons).

### 6.5 The one-locus case (decision 13)

`one_locus.l3` holds `Gc` (`replicator: locus A`, `span: 1`, the quantity
`sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))`) and `Gcm` (the run form of 4.3), each claiming
`predicts next` over F1. Expected: in W0 to W6, `holds`, 0 failed of `run` checks (each world's `run` line), largest
error ≤ 1e-12, origin `[transmitted_unit]` for Gc and `[run_state, transmitted_unit]` for Gcm (both readings);
`no_receipt` true for both. In B1, `not applicable` (blending), origin Gc `[]`, Gcm `[run_state]`.

### 6.6 The record

The log loads clean (chain and head); the runner cells carry the fields of 5.2; the tolerance input precedes every
runner cell; replay gives `same` for every statement and runner cell; the driver's comparison of `runner_part`, of
the origin under T1 and T2 and of `no_receipt` finds no difference; every world of `x009.l3` is unadmitted and a
conjecture. `test_m3.py` passes unchanged (run once, in the full-folder run).

## 7. Points M4's text leaves open, decided

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | Where the parser, runner and origin go | Parser and runner as fixtures; origin rule in the package (section 1) | M3 B1: the package knows no language; the rule reads only cell fields |
| 2 | Exact or floating arithmetic in the runner | binary64, world values read exactly and rounded once; X009's order of operations in the step | Exact fractions over 60 two-locus generations grow without bound; X008 bounded them with `limit_denominator`, which would not reproduce X009's binary64 run. The margins are in 6.1 |
| 3 | What "read off the run's own state" is | A quantity whose expression contains `run_sum`: read from the text, as M2 decision 14 reads `no_receipt` from text | A test by values would mark Gh at r = 0, Gl in N and Gl and Gh in E0 (their values equal the runner's there), against M4's expected origins; deciding equivalence of expressions is left out (M2 spec, section 8) |
| 4 | What "the unit the runner transmits" is | Not decided: readings T1 and T2, both reported; cells that differ are not asserted | Section 4.1. Both fit M4's "Done when"; "any unit passed intact" does not |
| 5 | An account without a `replicator:` line; L2's claim with one | Without: read as L2, no grain, a `predicts` claim or `run_` primitive refused. With: `follows change` refused (`claim_not_run`) | A008: the grain is stated, not taken from a world line; M2's blocks keep their identity (6.4); no runner runs L2's claim over a grain |
| 6 | A stretch written in either order | Matched to worlds as a set of loci; the parsed content keeps the written order, so `stretch B-A` and `stretch A-B` are two statements with one grain | Identity is textual (M2 decision 15); matching by set keeps the origin from depending on spelling |
| 7 | Span: default, meaning, and with the run's primitives | Required with a `predicts` claim, no default; n applications of the quantity at the grain from the run's state at t; refused with a run-reading quantity above 1 | Refusals fill nothing; X009 part B iterates each grain's own predictor; a second application of a run-reading quantity would read the run at t+1, the answer |
| 8 | One check per generation, or per unit | One per generation, failing on the largest error over the grain's units | X009 counts "fails of 60 one-generation checks", Gh by the largest haplotype error |
| 9 | The claim kind | A new kind, `predicts next`, beside L2's `follows change` | X009's claims are exact predictions within a tolerance, not signs of change (M2 decision 4 left other kinds "with their milestones") |
| 10 | `no_receipt` on M4's runner cells | M3's one rule; `quantity_from` equals the step when the quantity's text is the runner's step written in L3 (4.3) | Ruling 2: it gives M3's values on M3's cells (untouched) and the theory's on 4.6's examples (Gm; G's identity, here Gc); textual, as decision 14 |
| 11 | Whether origin is a single value | A set of marks, `[]` for neither | A cell can carry both (Gm under T2 at r = 0); M4's "carry neither" is the empty set |
| 12 | Checker side | Nothing compiled; X010's findings (one-to-one maps, unbounded ports) are not taken up | M4's text has no checker clause; theory S-1: X009's worlds differ in components (recombination, a second locus) from any one-locus target |
| 13 | Whether to run one-locus worlds | Yes, F1's, with two accounts (6.5) | Without it the one-locus branch of the rule is untested; it is where C005 and X008 result 2 put the identity |
| 14 | The tolerance | 1e-9, X009's, an input of role `tolerance` written by X009 **(the specification's own**, theory 9, item 12) | Theory 4.3: what counts as passing is an input with a writer; the tolerance on file is X009's, and C010 is open |
| 15 | More than two loci, epistasis, `pass` in two-locus worlds, rule R | Refused or left out | M4's "Left out"; the runner built is X009's |
| 16 | A span that leaves no check (run < n) | `not applicable`, with the reason | A claim checked nowhere does not hold by default (M2 decision 2); it is a property of the world's `run`, known only per world, so not a parse refusal |
| 17 | A quantity that cannot be evaluated | Verdict `unevaluable` with the generation, unit and reason; checks before it kept | Ruling 5: neither holds nor fails; a non-finite value is never compared |
| 18 | What the span check is | Every unit at every t within the tolerance; only the value at t = 0 coincides with part B's | Part B compares grains on p_A with no tolerance; the claim's form is part A's |
| 19 | Who files the M4 blocks and inputs, and their tags | Section 3.3 and 5.1 | M3 B4 |

## 8. Choices that are the owner's

| Theory 9 item | The choice here | Where |
|---|---|---|
| 2: admission | every world here is a model's conjecture, unadmitted; nothing admits | 5.1 |
| 10: Q003, a grain an account names is part of it | the `replicator:` and `span:` lines are account lines, in the account's identity, not inputs **(the specification's own**, following the narrowed rule the owner asked to be worked in) | 2.2, 2.3 |
| 11: a claim that does not apply | `not applicable` cells (and `unevaluable` ones) are filed with their reason; how they enter a relation is M5's | 2.6 |
| 12: the tolerance | X009's 1e-9 as an input written by X009 **(the specification's own)** | decision 14, 5.1 |

## 9. What this specification does not settle, and what cuts against it

- **An empty origin does not show that a pass adds detail.** The marks read a quantity's text and a world's number
  of loci and whether r = 0. In N and in E0, Gl's (and in E0 Gh's) pass is fixed by the world's lines as surely as
  Gm's is by the runner: the account's step is the runner's step there. Both carry neither mark. A later milestone
  that reads the origin for the owner's condition "adds detail currently missing" (M5's report, M6's steering, M6b's
  separating worlds) must not read `[]` as "adds detail". Nothing in M4 computes whether a pass adds detail.
- **The marks are textual and keyed to two kinds of world.** A quantity equal in value to the runner's step but
  written otherwise gets no `no_receipt` (X009's `pred_Gm` with `count(g,R)/2` would not); a three-locus world, or a
  grain that is a proper part of the state at r = 0, is covered only by T2's guess.
- **The unit the runner transmits is not decided.** T1 and T2 give different marks to ten cells here (six of section
  4.5's table, and Gl5 and Gl20 in L0 and H0; section 11.2).
- **The grain primitives are the answer holder's.** The grain's random union, survival product and unbroken
  transmission (2.4) restate X009's predictors in a language that a session holding the gene-level theory wrote; the
  `run_` primitives are the runner's vocabulary (C018). That Gl and Gh share their quantity's text shows the
  `replicator:` line doing work; it does not show anyone else would write these lines.
- **A008 point 3 is assumed, not tested:** the worlds carry two grains because the answer holder gave them two.
- **The span counts are not predicted.** Section 6.3 asserts agreement with part B's iteration at t = 0 and reports
  the rest.
- **Nothing here is evidence about selection.** The worlds and accounts were written by an answer holder (C021); the
  fixture tests machinery only (milestones, "The first case").

## 10. The reader's findings and their answers

Each row is a finding of the reading of this specification (`.superpowers/bridge/m4_build/audit.md`, under its own
numbers), with the ruling of stage 2 where one applies.

| Finding | Answer |
|---|---|
| B1, which reader a block goes to; K17; worlds | Changed: section 2 states the rule for worlds, accounts and problems; K17 and every K block go to L3, every M2 and M3 block to L2 (ruling 1); filed per block in `expected_m4.json` (6.4). |
| B2, `no_receipt` for Gc reverses M3's value | Changed: one rule, M3's, with `quantity_from` filled by the step's text in L3 (4.3, decision 10); Gc and Gcm true, as M3's G; Gm true, as theory 4.6; Gh true at r = 0 (ruling 2). The fixtures' Gm, Gl and Gh are written in the step's form, equal in value to X009's. |
| B3, values asserted that the rule says to report | Changed: readings T1 and T2 of "the unit the runner transmits" (4.1); the six cells that differ are reported under each and not asserted (4.5, 6.2); `no_receipt` is now decided (4.3) and does not depend on the open reading (ruling 3). |
| B4, a run-reading quantity that fails gets `no_receipt` | Changed: `no_receipt` no longer follows from `run_state` (4.3); the account Gr reads the run, fails, carries `run_state` and has `no_receipt` false, its marks filed (3.3, 6.2; ruling 2). |
| B5, span leaving no check; non-evaluable quantity | Changed: `not applicable` with the reason (decision 16); verdict `unevaluable` with generation, unit and reason (2.6, 5.2, decision 17; ruling 5). |
| B6, where replay recomputes the origin; `runner_part` | Changed: replay compares every non-meta field (M3's fix round); the driver compares `runner_part` and recomputes origin under both readings and `no_receipt` from the replayed cells (5.3; ruling 6). `replay.py` is not changed. |
| B7, equality with `run_world` field by field | Changed: 6.1 says which fields are asserted equal and to what rounding (ruling 7). |
| C1, the reason for decision 4 is false in N and E0 | Changed: 4.1 says the marks are syntactic and what they rest on, with the N and E0 cases; the sentence that an unmarked pass is one the runner's construction did not fix is removed; 4.5 and section 9 say an empty origin does not show a pass adds detail (ruling 4). |
| C2, the tolerance is the owner's | Changed: decision 14 marked the specification's own; section 8 (ruling 8). |
| C3, decision 2's risk; X008's arithmetic | Changed: margins quoted in 6.1; 3.2 says the one-locus runner is X008's step in value, not in arithmetic; decision 2 names `limit_denominator`. |
| C4, the span claim is part B's iteration, not its check | Changed: 2.6 and decision 18. |
| C5, 2.4 and 2.6 disagree on `follows change` with a grain | Changed: refused (`claim_not_run`), K18 (2.2, 2.7, decision 5). |
| C6, "every failing cell carries neither mark" | Changed: removed; Gr fails with `run_state` (4.5). |
| C7, decision 3's reason undercounts | Changed: decision 3 lists Gl in N and Gl and Gh in E0. |
| W1 | Changed: lines are recognised by their first word (2, 2.2, 2.3). |
| W2 | Changed: a JSON number, finite, or `null` (5.2). |
| W3 | Changed: the type is the claim kind's (5.2). |
| W4 | Changed: 5.2's table. |
| W5 | Changed: 6.3 says the sum of A-B and A-b. |
| W6 | Changed: section 3.3 ("Writers") and 5.1. |
| W7 | Changed: 2.4 ("Its type is set by the claim"). |
| W8 | Changed: 5.1 files P1 and F1's worlds and says T1, W7, G, O and M are not filed. |
| W9 | Changed: `p(R)` may appear inside `run_sum` and reads the grain's share now (2.4). |
| W10 | Changed: the state is asserted bit for bit against X009's `step` (3.2, 6.1). |

## 11. As built

Built after section 10, in this order of commits: the X009 files brought in (`64b82d2`, with the one change to an
earlier test, below); fixtures and expectations (`a8e9120`, K10's corrected before any run in `f3a73dd`); the role
`tolerance` (`123d765`); the code (`7002f97`); one expectation changed after run 1 (below). [Marr:I]

### 11.1 Choices made while building

- **`test_manifest.py`.** Its first test asserted that the manifest has exactly 21 rows. Adding X009's two rows, as
  the brief asks, broke that count; the test now counts the rows outside `brought_in/x009/`. One line, in the commit
  that brings the files in. The parametrized digest tests check X009's two copies like the others.
- **Refusal cascades** (2.7). A refused line leaves its slot empty and the checks that need it fire as if it were
  absent, as L2 does; K10's filed expectation left out the `missing_line` this gives (no span read) and was
  corrected before the parser first ran.
- **Two-locus world content.** A two-locus world's parsed content holds `loci` (name and alleles), `survive` per
  locus, `across`, `recombine` (loci and r), `haplotypes`, `start` and `run`; `not_a_genotype` is refused at the
  line (L2 refuses it at block level, 2.7).
- **The record of M4** files sources for its four files, and statements of P1, W0 to W6 and B1 (writer X008's
  session), of every parsed block of `x009.l3` and `one_locus.l3`, and the K blocks as `refusal` events with the
  reader each went to. 30 statements, 18 refusals, 2 inputs, 96 runner cells, 1 replay.
- **Reported values** are written by `test_report` to `m4_report.json` beside the record (in the test's temporary
  directory) and printed; the test asserts only which cells differ between the readings.

### 11.2 What the runs showed

Runs of `test_m4.py` (`FABLE_SLA_SCALE=2.0`):

1. 19 passed, 1 failed: `test_report`. The filed list of cells whose origin differs between T1 and T2 named Gm, Gl
   and Gr in L0 and H0 and left out the span accounts Gl5 and Gl20 in L0 and H0, which differ for the same reason
   (a locus grain at r = 0). The expectation was changed after this run, in the commit that names it; no code was
   changed.
2. 20 passed (10 s).

The whole folder (`tests/fable_constructor`, M1 to M4 and the manifest) was then run once: 118 passed (1113 s);
`test_m3.py` passes with the role `tolerance` added.

Every figure of 6.1 is reproduced: the failure counts and first failures of all 30 cells equal X009's table and
its live `run_world`; the failing cells' largest errors equal X009's to three figures; Gm's largest error is at most
6.7e-16 (0 of 600 failed); the runner's state equals X009's `step` bit for bit for t = 0 to 60 in all ten worlds.
The margins at the tolerance in this implementation: L05 Gh at t = 25, 1.00696e-9 (fails, 0.7% above); L05 Gl at
t = 24, 9.23e-10 (holds); H05 Gl at t = 23, 1.33e-9, and at t = 24, 5.72e-10; H05 Gh at t = 24, 1.48e-9, and at
t = 25, 6.24e-10.

All of M4's "Done when" is shown: X009's part A table from the language (Gm 0 of 600; L001 Gl and Gh 60 of 60; L05
Gl 24 and Gh 26); Gm's origin includes `run_state` in every world under both readings; Gh's is `transmitted_unit`
in L0 and H0; Gl in E0 and N and Gh in E0 carry neither. The 34 cells of section 4.5 that are the same under both
readings are asserted; the six that differ, and Gl5 and Gl20 in L0 and H0, are reported:

| Cell | T1 | T2 |
|---|---|---|
| Gm in L0, H0 | `run_state` | `run_state`, `transmitted_unit` |
| Gl, Gl5, Gl20 in L0, H0 | `[]` | `transmitted_unit` |
| Gr in L0, H0 | `run_state` | `run_state`, `transmitted_unit` |

`no_receipt` as filed: Gm true in all ten; Gh true in L0 and H0 only; Gl and Gr false. Gr (reported counts): 0 of
60 in E0, 24 of 60 in L05, 60 of 60 in the other eight, first failure 0 wherever it fails. The one-locus case: Gc
and Gcm hold in W0 to W6 with largest error at most 1e-12, origin and `no_receipt` as filed, and do not apply in B1.
Span: the predicted share of A at t = 0 agrees with `run_b.py`'s iterations within 1e-12 for n = 1, 5 and 20 in all
ten worlds. (As built in stage 2 this was a property of `predicted_at`, a second copy of the iteration, not of the
cells; since the review the cells and `predicted_at` use one function, `predict`, so what is compared with
`run_b.py` is the cells' own iteration; section 12, 1.1 and 2.3.) Span failure counts (reported; checks 56 at n = 5, 41 at n = 20):

| World | Gl5 | Gl20 | Gh5 | Gh20 |
|---|---|---|---|---|
| E0 | 0 | 0 | 0 | 0 |
| L0 | 56 | 41 | 0 | 0 |
| L001, L01 | 56 | 41 | 56 | 41 |
| L05 | 25 | 25 | 26 | 26 |
| H0 | 56 | 41 | 0 | 0 |
| H001, H01 | 56 | 41 | 56 | 41 |
| H05 | 24 | 23 | 26 | 25 |
| N | 0 | 0 | 56 | 41 |

The record loads clean; replay re-parsed all 30 statements and re-ran all 96 runner cells with outcome `same`; the
driver's comparison of the runner part, the origin under T1 and T2 and `no_receipt` found no difference; every world
of `x009.l3` is unadmitted and a conjecture. L3 reads every block of the M2 and M3 sources as L2 does (same reader,
refusals and content digests).

### 11.3 What the tests do not show

- **That a pass with an empty origin adds detail.** Gl in N and E0 and Gh in E0 pass with neither mark, and their
  passes are fixed by the worlds' lines (section 4.1). Nothing here computes whether a pass adds anything the
  world's lines had not already fixed; a later milestone reading the origin for "adds detail currently missing"
  has to compute that itself.
- **Which reading of "the unit the runner transmits" is meant.** Ten cells are reported under T1 and T2.
- **`unevaluable` and a span longer than the run on a cell of X009's worlds.** No world of `x009.l3` or
  `one_locus.l3` reaches either path. Since the review, `paths.l3` reaches both, and a span longer than the run, each
  with a test against a cell filed first (section 12, 1.4). The reviewer's `drive_paths.py`, run again after the
  round's code, files these cells in a small record; replay and the driver's comparison give `same` on all six.
  The tests themselves do not file them in a record. A run that stops after generation 0 is in no fixture.
- **That `no_receipt` recognises the step in value.** It does not. The 40 asserted values of `no_receipt` on X009's
  worlds show that the fixtures are spelled as the runner's constants `RUN_STEP` and `GRAIN_STEP`, which the same
  agent wrote; an account equal in value to the step and spelled otherwise is not marked. `respelled.l3` shows it:
  Gm with its factors reordered, Gm in X009's own form and Gh with its factors reordered hold or fail as Gm and Gh do
  and carry `no_receipt` false in every world (section 12, 1.3).
- **Another author.** Every world and account was written by the answer holder or the M4 build agent (C021, C018).
- **The rule beyond these worlds.** The reader's runs outside the table (B neutral at r > 0, a monomorphic second
  locus) show identities that carry no mark; no such world is in the fixture.
- **That replay sees a change of version.** The tests replay an unchanged record only. The reviewer built a record
  with the unchanged code and replayed it with a runner whose result lowers Gr's failure count by one and sets the
  span-5 accounts' `quantity_from` to the step: replay reported 9 runner cells `different` (Gr in the nine worlds
  where it fails) and the driver's comparison 18 rows `different` (on `runner_part` and `no_receipt`). Not tried: a
  runner or parser file of another sha256, replay's "other version" path (section 12, 2.1).

## 12. After the review

A second agent, who did not see the build being made, re-ran `test_m4.py` and a scratch copy of X009's `run.py`,
recomputed the margins and the 40 span counts, and ran mutations of copies of the fixtures and code. All 30 cells of
part A, the runner's state, the margins and the span counts agreed, and it found nothing that changes a figure of
M4's "Done when". Its findings and the orchestrating session's rulings on them (fix round 1) are answered here, one
row per finding under the reviewer's numbers. The expectations added in the round were filed in `35f717f`, before
the code that meets them (`79bb3dd`). [Marr:I]

| Finding | What was changed, and where (or why not) |
|---|---|
| 1.1, the span cells' predictions tested by nothing | `runner_m4.predict` is now the one iteration: `run_cell` and `predicted_at` both call it, so the comparison with `run_b.py` (6.3) is a comparison of the cells' own iteration. The 40 span counts of 11.2 are filed in `expected_m4.json` (`span.failures`), marked as filed after run 2 of stage 2 and as agreeing with the reviewer's recomputation from X009's `pred_Gl` and `step`; `test_span_checks` compares every span cell's failures and verdict with them. They stay outside "Done when". |
| 1.2, reported origins compared with nothing | `test_origins_by_reading` compares every cell's origin under T1 and under T2 with the value filed for that reading (80 cells of X009's worlds, 160 values); the one-locus cells were already compared under both. This checks the rule's code and asserts nothing about which reading is meant; the report still gives the ten reading-dependent cells under both (`test_report`). `test_run_state_every_cell` asserts `run_state`, filed per account, for all 96 cells under both readings. `origin_asserted` is gone from the expectations. |
| 1.3, `no_receipt` follows the order of factors | Not changed in the rule: the mark stays textual (4.3), as this specification chose; recognising reordered factors would catch one respelling, still miss X009's own form, and make the mark look like more than it is. Its limit is shown: `respelled.l3` holds Gmo (Gm, factors reordered), Gmx (Gm in X009's form, copies over two) and Gho (Gh, factors reordered), filed first with verdict, failures, origin under each reading and `no_receipt` false in all ten worlds; `test_respelled_accounts_not_marked`. Section 11.3 says it in plain words. |
| 1.4, `unevaluable_at` never records the unit | `predict` raises with the unit whose value could not be computed and `run_cell` records it; where the run itself stops the unit is `null`, and 2.6 now says so and which generation `t` names. `paths.l3` (the reviewer's cases): Qdiv in Wabs (unit `A`, a division by zero), Qstep and Qspan5 in Wdead (unit `null`, the run's mean survival is 0, t = 0), each filed first; `test_unevaluable_unit`, `test_unevaluable_run_stops`. |
| 1.5, block-level refusals compared by code alone | The filed block-level refusals carry their reason (which line is missing), and `test_k_blocks_refused_as_filed` compares (None, code, reason) for them, so a block refused for another cause fails. Line refusals are still compared by (line, code). |
| 1.6, a one-locus world with a `recombine` line | `lang_m4.parse_world3` hands a world with one `locus` line to `parse_one_locus3`: its `recombine` lines get `not_a_locus`, a `survive-across-loci` line `unknown_line`, and the rest is read by L2's world parser. K19 is added to `ill_formed_m4.l3` with its expected refusal (line 259, `not_a_locus`, and nothing else); the record's refusals go from 18 to 19. 2.1 says it. |
| 1.7, the span accounts' origins and `no_receipt` neither filed nor asserted | Filed for Gl5, Gh5, Gl20 and Gh20 in all ten worlds under each reading, with `no_receipt` (Gh5 and Gh20 true in L0 and H0 only), and asserted by the tests of 1.2 and `test_no_receipt` (80 values). |
| 1.8, the brought-in files imported in-process | `test_m4.py` loads `run.py`, gives it to `run_b.py`'s own `import run` through `sys.modules`, with bytecode writing off, and restores `sys.path`, `sys.modules` and the flag; `test_brought_in_left_alone` checks that nothing from `brought_in/x009/` is on the path or among the modules and that the folder holds only the two files. The `__pycache__` folder the stage-2 runs had left there (ignored by git) was removed. |
| 2.1, "That replay sees a change" | 11.3 now says what the reviewer showed (9 runner cells and 18 rows of the driver's comparison flagged `different` under a changed runner) and what was not tried (a runner or parser file of another sha256). |
| 2.2, `unevaluable` and a span longer than the run "code that no test reaches" | 11.3 now says that `paths.l3` reaches both, and a span longer than the run (Qspan5 in Wshort, `not applicable`, test `test_span_longer_than_run`), and that the unit is now recorded (1.4). |
| 2.3, the sentence on `run_b.py` | 11.2 names what is compared: since the round, the cells' own iteration (`predict`); before it, `predicted_at`. |
| 3.1, six cells or ten | 4.5, 6.2 and section 9 now say ten, or point to 11.2. |
| 3.2, `reads_run` read from the text | `runner_m4.origin_basis` reads it from the parsed expression (`reads_run`: a call of `run_sum` in the tree), as 2.4 and 4.2 say. On every quantity L3 accepts the two agree; the record's cells are unchanged. |
| 3.3, which generation `unevaluable_at.t` names | 2.6: the check from x_t that could not be made, whatever the span; the generation at which the run stopped is not recorded. |

**Runs in the round** (`FABLE_SLA_SCALE=2.0`). `test_m4.py`, run 1 of the round: 26 passed (10 s), the 20 tests
of stage 2 and 6 new ones (`test_origins_by_reading` replaces `test_origins_asserted`). No expectation filed in
`35f717f` was shown wrong.
The whole folder (`tests/fable_constructor`, M1 to M5 and the manifest), once after the round's code: 159 passed
(1173 s). `make validate`: 0 errors.
