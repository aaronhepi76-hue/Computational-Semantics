---
title: "Constructor bridge 07: specification of milestone M4, grain and span lines, two-locus worlds, and the origin of a runner claim"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M4, before any M4 code, from M4's text in 02_milestones.md (its rules, its row of the bring-in table, M4 itself), sections 4.1 to 4.6 and 9 of 01_bridge_theory.md, A008 and X009 in the build sessions' workspace (read, not written), the evidence file's entry on X009, the M2 specification (05) and the M3 record as built (06), and the code of M1's and M2's fixtures and of src/fable_constructor/. X009's part A was re-run once from a scratch copy to read its first failures, which its README does not give; nothing else was run. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, the files of M1 to M3 or the other files of the proposal."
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

**What the owner has said that bears on M4.** The answers quoted in the M2 spec's opening section apply. Two bear
here. Every world M4 states is written from X009, a model session's experiment, so every one is a conjecture and
unadmitted (M2 decision 12a; the owner: "If so, that's fine"). And the owner's two conditions on a verdict that
may steer variation ("if it adds detail currently missing. And if it can be used to criticize"): M4 steers
nothing; section 4.5 says what the origin field gives those conditions.

Where M4's text and this specification differ, this specification governs and says why. A choice on a point that
theory section 9 leaves to the owner is marked **(the specification's own)**. Each decision of section 7 is one
point M4's text leaves open.

## 1. Where things are

**Decision 1.**

| File | What |
|---|---|
| this file | the specification; later the reader's findings with their answers, and "As built" |
| `tests/fable_constructor/fixtures/brought_in/x009/run.py`, `run_b.py` | X009's files, copied unchanged (sha256 prefixes `09b18bc3d9e99912`, `196057dee232b411`), entries added to `fixtures/MANIFEST.json` |
| `tests/fable_constructor/fixtures/m4/lang_m4.py` | the parser of **L3** (section 2): it imports `lang_m2` and changes nothing in it |
| `tests/fable_constructor/fixtures/m4/runner_m4.py` | the runner (section 3) and the claim check (section 2.6) |
| `tests/fable_constructor/fixtures/m4/x009.l3` | X009's ten worlds, its problem and the accounts Gm, Gl, Gh and the span accounts, in L3 |
| `tests/fable_constructor/fixtures/m4/one_locus.l3` | two accounts over X008's one-locus family F1 (decision 13) |
| `tests/fable_constructor/fixtures/m4/ill_formed_m4.l3` | the ill-formed blocks of section 2.7, filed before the parser first runs |
| `tests/fable_constructor/fixtures/m4/expected_m4.json` | section 6 as data, filed before any M4 code runs |
| `tests/fable_constructor/fixtures/m4/m4_driver.py` | files the statements and inputs, runs the cells into a record, replays it |
| `src/fable_constructor/origin.py` | the origin, derived from a runner cell's `origin_basis` (section 4); knows no language |
| `tests/fable_constructor/test_m4.py` | the test |

The parser and runner are fixture code, as M3 B1 keeps the package free of any language and case; the origin's
rule is in the package because it reads only fields of a runner cell. Two changes to M3's package, each in its own
commit (section 5.3): the input role `tolerance` in `record.py`, and the fields replay compares for a runner cell in
`replay.py`. *Why:* the brief's scope; M3 B1.

## 2. The language: L3

L3 is L2 (M2 spec, section 2) with the lines of this section. **A block with no line of this section is read by
L2's rules exactly** (the parser hands it to `lang_m2`): the same parsed content, the same refusals, the same
content digest. A block with such a line is read by the rules here, and everything not named here is as in L2
(blocks, `end`, comments, exact numbers, refusals that fill nothing, references, identity). [Marr:A]

### 2.1 World lines for two loci

A **two-locus world** is a world block with two `locus` lines. In L2 a second `locus` line is refused as
`second_line`; in L3 a second `locus` line with another locus name opens a two-locus world. A world block with
three or more `locus` lines is refused (`too_many_loci`). Its lines:

| Line | Form | Meaning |
|---|---|---|
| heredity | `heredity copying` | as L2; `blending` with two `locus` lines is refused (`two_locus_not_run`) |
| locus | `locus <L>: <alleles>` (twice) | the two loci in order; the first is locus 1. Two alleles or more per locus. A locus name or an allele name used twice in the block is refused (`second_line`) |
| per-organism | `per-organism 2` | as L2 |
| survive | `survive <genotype> <value>` | `<genotype>` is a genotype **of one locus** (as L2 writes it, `AA`, `Aa`, `aa`); every genotype of each locus is stated; a value is a nonnegative weight with no upper bound (M2 decision 2a). A genotype over both loci is refused (`not_a_genotype`) |
| across loci | `survive-across-loci product` | an organism's survival is the product of its two locus genotypes' survivals. Required in a two-locus world (`missing_line`); any word but `product` is refused (`unknown_line`): epistasis is left out (M4) |
| recombine | `recombine <L1> <L2> <r>` | the recombination fraction between the two loci; required (`missing_line`); the two names are the world's two loci in either order (`not_a_locus`); `r` in [0, 1/2] (`value_out_of_range`) |
| start | `start <haplotype> <share>` | `<haplotype>` is an allele of locus 1 and one of locus 2 joined by `-`, in locus order (`A-B`); a name not so read is refused (`not_a_haplotype`). Shares as L2's start shares, over haplotypes: each in [0, 1]; every haplotype stated but the last, or all; the last is 1 minus the rest; all stated sum to 1, fewer to at most 1 |
| run | `run <n>` | as L2 |

`pass` lines in a two-locus world are refused (`two_locus_not_run`): the runner segregates each locus fairly, as
X009's does. A one-locus world with a `recombine` or `survive-across-loci` line is refused (`not_a_locus`,
`unknown_line`). Haplotypes are ordered with locus 1's alleles outer and locus 2's inner, each in its `locus`
line's order (`A-B`, `A-b`, `a-B`, `a-b`: X009's `HAP`). Repeated lines are `second_line` as in L2.

### 2.2 The `replicator:` line

`replicator: locus <L>` or `replicator: stretch <L1>-<L2>`, at most one per account (`second_line`). It names the
account's **grain**: one locus, or a stretch of two loci with distinct names (`stretch A-A`, a stretch of one or of
three names, and any other form are refused, `replicator_not_read`). The grain is part of the account (theory 4.3,
"a grain or span an account names (A008) is part of it"), not an input. In a world, the grain's **units** are:
for `locus L`, the alleles of L; for `stretch L1-L2`, the haplotypes over L1 and L2 in the world's haplotype order.
A stretch is matched to a world as a set of two loci, so `stretch B-A` and `stretch A-B` name one grain; the
parsed content keeps the loci in the order written (decision 6).

### 2.3 The `span:` line

`span: <n>`, `n` an integer at least 1 (`number_not_read`, `value_out_of_range`), at most one per account
(`second_line`). The number of generations each claim of the account predicts ahead (section 2.6). An account
with a `predicts` claim and no `span:` line is refused (`missing_line`); nothing is filled from a default
(decision 7). A `span:` line in an account with no `replicator:` line is refused (`grain_not_stated`).

### 2.4 Expressions at a grain, and expressions that read the run

An account with a `replicator:` line reads L2's primitives **at its grain**, in each world, from that world's lines
and the run's current shares of the grain's units:

| Primitive | At grain `locus L` | At grain `stretch L1-L2` |
|---|---|---|
| `p(R)` | R's share among L's alleles now (the marginal of the run's haplotype shares; in a one-locus world, the run's share) | haplotype R's share now |
| `sum(e)` | over the genotypes g of L: unordered pairs of L's alleles in `combinations_with_replacement` order | over unordered pairs of haplotypes, in that order |
| `freq(g)` | g's share under random union of the grain's units at their current shares: `p(u)^2` for g = uu, `2 p(u) p(v)` otherwise | the same over haplotypes |
| `survive(g)` | the world's `survive` line for g at locus L | the product over the stretch's two loci of each locus genotype's `survive` value |
| `share(g,R)` | R's share among g's gametes at L: the world's `pass` line for g if it has one (one-locus worlds only), else copies of R in g over 2 | copies of haplotype R in g over 2: the stretch passed unbroken |
| `count(g,R)` | copies of R in g | copies of haplotype R in g |

These are the grain's **own effect** (A008 point 2): its own survival from the world's declared survival at the
stated grain, its own transmission, its units at random union. At `stretch` they say that the stretch is passed
whole, whatever the world's recombination; that is the claim's content, which a world with recombination can
refute.

**Primitives that read the run.** L3 adds `run_sum(e)`, inside which `run_freq(g)`, `run_survive(g)`,
`run_share(g,R)` and `count(g,R)` may be read. `run_sum` ranges over **the run's genotypes**: unordered pairs of
the world's haplotypes (in a one-locus world, its alleles). `run_freq(g)` is g's share in the run now (the runner's
genotypes are formed by random union of haplotypes, section 3.2); `run_survive(g)` the organism's survival by the
world's lines (in a two-locus world the product across loci); `run_share(g,R)` the share of grain unit R among g's
gametes as the runner makes them, recombination included; `count(g,R)` the copies of grain unit R in g (for a
locus grain, the copies of allele R in the two haplotypes). These read what the runner computes the world from: they are how a
statement "reads a gene's success off the run's state" (theory 4.1; X009's Gm).

Rules, beside L2's (section 2.4 of the M2 spec): `run_sum` is not nested and is not inside `sum`, nor `sum` inside
`run_sum`; the `run_` primitives appear only inside `run_sum`, and `freq`, `survive`, `share` only inside `sum`
(`count` may appear in either); a violation is `quantity_not_read` (or `update_not_read` in an `update:` line). An
account with no `replicator:` line that reads a `run_` primitive is refused (`grain_not_stated`). **A quantity
reads the run** when its expression contains `run_sum`; this is read from the parsed expression, not from its
values (decision 3).

An account with no `replicator:` line reads L2's primitives as L2 does, over its one-locus world; L3 gives it no
grain (decision 5).

### 2.5 `update:` and `transport:` lines in L3

Unchanged from L2. An account with a `replicator:` line may state them, but the compile of M2 decision 5 takes only
one-locus targets and refuses the rest (`not_one_target`); M4 compiles nothing to the checker (decision 12).

### 2.6 The claim kind `predicts next`

`claim predicts next <q> over <family>`, where `<q>` is a quantity the account defines (`undefined_quantity`
otherwise) and `<family>` resolves as in L2 (M2 decision 9). It requires a `replicator:` line (`grain_not_stated`)
and a `span:` line (`missing_line`).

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
`run_world`). With n > 1 at t = 0 it is X009's part B iteration (`run_b.py`, `iterate_Gl` and `iterate_Gh`, which
iterates the runner's step with r = 0, the stretch passed whole).

**Span and the run's primitives.** A quantity that reads the run cannot be applied a second time: after the first
application there is a predicted state at the grain but no run state at the predicted generation. A `predicts`
claim over such a quantity with a span above 1 is refused (`span_not_run`). *Why:* filling the second application
from the run's actual state at t+1 would be reading the answer.

**Where it does not apply** (verdict `not applicable`, with the reason, a cell still filed): a world of the family
that has no locus the grain names; a `blending` world. Where it applies, the units are the world's, so a locus
grain over `locus A` applies to X008's one-locus worlds (their locus is named A) and to X009's.

**L2's `follows change` claim in L3.** Unchanged in a one-locus world, run by M3's runners. M4's runner does not
run it: in a two-locus world its cell is `not applicable` ("the claim kind is not run on two loci"). An account
with a `replicator:` line may state it; its meaning is L2's, which reads no grain.

### 2.7 Refusals

L2's codes and decision 8 (a refusal says what was not read and why, lists no forms, offers no repair) hold. New
codes:

| Code | Refused |
|---|---|
| `too_many_loci` | a world with three or more `locus` lines |
| `two_locus_not_run` | a `pass` line or `heredity blending` in a two-locus world |
| `not_a_locus` | a `recombine` line not naming the world's two loci; a `recombine` line in a one-locus world |
| `not_a_haplotype` | a start line whose name is not a haplotype of the world |
| `replicator_not_read` | a `replicator:` line not of the two forms |
| `grain_not_stated` | a `predicts` claim, a `span:` line or a `run_` primitive in an account with no `replicator:` line |
| `span_not_run` | a `predicts` claim with span above 1 over a quantity that reads the run |

and the L2 codes `missing_line` (no `recombine`, no `survive-across-loci`, a missing locus genotype's survival, a
`predicts` claim with no `span:`), `value_out_of_range` (r outside [0, 1/2], span below 1, start shares), `second_line`,
`not_a_genotype`, `unknown_line`, `number_not_read`, `quantity_not_read`, `undefined_quantity` with their L2
meanings. **Ill-formed blocks, filed before the parser runs** (`ill_formed_m4.l3`), each with its expected codes in
`expected_m4.json`:

| Block | What is wrong | Expected |
|---|---|---|
| K1 | two loci, no `recombine` line | `missing_line` |
| K2 | `recombine A B 3/5` | `value_out_of_range` |
| K3 | three `locus` lines | `too_many_loci` |
| K4 | a `pass` line in a two-locus world | `two_locus_not_run` |
| K5 | `start A-C 1/10` where locus 2's alleles are B, b | `not_a_haplotype` |
| K6 | no `survive-across-loci` line | `missing_line` |
| K7 | `survive AABB 1`, every locus genotype also stated | `not_a_genotype` |
| K8 | `recombine A C 1/10` | `not_a_locus` |
| K9 | an account with a `predicts` claim and no `replicator:` line | `grain_not_stated` (and `missing_line` for its absent span) |
| K10 | `replicator: stretch A-A` | `replicator_not_read` |
| K11 | `span: 0` | `value_out_of_range` |
| K12 | two `span:` lines | `second_line` |
| K13 | a `predicts` claim, replicator, no `span:` line | `missing_line` |
| K14 | span 5 over a quantity that reads the run | `span_not_run` |
| K15 | `run_freq(g)` inside `sum` | `quantity_not_read` |
| K16 | `freq(g)` inside `run_sum` | `quantity_not_read` |
| K17 | `run_sum(...)` in an account with no `replicator:` line | `grain_not_stated` |

`expected_m4.json` records for each block the exact list of (line number, code) pairs, written before the parser
first runs; where the table says "and", both are expected.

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

- f = x_i · x_j (random union of gametes); w = w1(genotype of i and j at locus 1) · w2(genotype at locus 2);
  the organism's survival;
- w̄ accumulates f · w;
- the pair's gametes: haplotype i with weight (1 − r)/2, haplotype j with (1 − r)/2, i's locus-1 allele with j's
  locus-2 allele with r/2, j's locus-1 allele with i's locus-2 allele with r/2; each adds f · w times its weight to
  that haplotype's next share;
- x_{t+1} is the next shares divided by w̄.

This is X009's `step` (`run.py`), and the runner follows its order of operations, so that the run's state agrees
with X009's to the last bit wherever the same operations are done (decision 2). For a one-locus copying world the
step is X008's `step_copying` as M2 spec section 2.5 writes it as an update,
`next(R) = sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))`, in binary64, with `share` from the
world's `pass` lines (1/2 per copy without one). A blending world is not run by this runner.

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
  quantity nextm(R) = run_sum(run_freq(g)*run_survive(g)*count(g,R)) / (2*run_sum(run_freq(g)*run_survive(g)))
  claim predicts next nextm over X9
end

account Gl gene-level, locus grain
  replicator: locus A
  span: 1
  quantity nextl(R) = sum(freq(g)*survive(g)*count(g,R)) / (2*sum(freq(g)*survive(g)))
  claim predicts next nextl over X9
end

account Gh gene-level, haplotype grain
  replicator: stretch A-B
  span: 1
  quantity nexth(R) = sum(freq(g)*survive(g)*count(g,R)) / (2*sum(freq(g)*survive(g)))
  claim predicts next nexth over X9
end
```

Gm is X009's `pred_Gm` (A's marginal survival over the actual genotype state); Gl is `pred_Gl` (locus A's own
survival at the current p_A, Hardy–Weinberg proportions); Gh is `pred_Gh` (haplotypes as alleles of one locus,
genotype survival, no recombination). Gl and Gh share their quantity's text; they differ only in the
`replicator:` line, which is A008's point 4 (rivals that differ only in grain). Span accounts `Gl5`, `Gl20`, `Gh5`,
`Gh20` are Gl and Gh with `span: 5` and `span: 20` (section 6.3). Each account and world is filed with writer
`{name: "X009 (build session 7), stated in L3 by the M4 build agent", as: "model"}`, `inside_beta` as M3 B4 tags
model events.

## 4. The origin of a runner claim

### 4.1 The rule

M4: "whether its quantity is read off the run's own state, or its grain is the unit the runner transmits in that
world." The origin of a runner cell is a set of at most two **marks**:

- **`run_state`**: the claim's quantity reads the run (section 2.4: its expression contains `run_sum`). It depends
  on the account only, so it is the same in every world.
- **`transmitted_unit`**: the account's grain is **the unit the runner transmits in that world**, defined from the
  world's lines: in a one-locus copying world, its locus; in a two-locus world with `recombine … 0`, the stretch over
  both loci; in a two-locus world with r > 0, none. A grain equals it when it names the same set of loci.

A cell with neither mark has origin `[]` ("carries neither", M4). A cell can carry both. Origin is `null` for a cell
whose claim has no grain (L2's `follows change` claims, M3's runner cells): those cells carry no `origin_basis`.
[Marr:A]

**Why "the unit the runner transmits" is the whole of the runner's state unit, passed whole, and not any unit the
runner passes intact** (decision 4). The runner's state is a distribution over haplotypes over all the world's loci,
and its step is selection on organisms followed by transmission of those haplotypes. A claim that uses its grain's
own effect is the runner's step written again exactly when its grain's units are the state's units and the runner
passes them whole: then the grain's random union, survival and unbroken transmission (section 2.4) are the runner's.
That holds for the locus of a one-locus world and for the two-locus stretch at r = 0, and fails at r > 0, where the
runner breaks haplotypes. A single locus's allele in a two-locus world is passed intact by every segregation, but its
share is not the runner's state, and the runner's step for it reads the other locus (through the organism's survival
and the association between loci); calling it "transmitted" would mark Gl in E0 and N, which M4 says carry neither.

### 4.2 How it is recorded

The runner computes, per cell, an **`origin_basis`** in the cell's payload: `reads_run` (bool, from the parsed
quantity), `grain` (the sorted list of the loci the grain names, or `null`), and `transmitted_unit` (the sorted list
of the world's loci if the runner transmits a unit as above, else `null`). `src/fable_constructor/origin.py`
derives `origin(cell)` from it alone: `run_state` if `reads_run`; `transmitted_unit` if `grain` is not `null` and
equals `transmitted_unit`; `null` if the cell has no `origin_basis`. The origin is a derived status (M2 spec, 3.5)
and is never stored. Replay compares `origin_basis` (section 5.3) and recomputes the origin from the replayed cell.

### 4.3 What the origin does not do

- **It does not change `no_receipt`.** M2 decision 14's runner rule, as M3 built it (`quantity_from ==
  runner_step`), stays. M4's runner cells write `runner_part` with `runner_step: "step_two_locus"` (or
  `"step_copying"` in a one-locus world) and `quantity_from` equal to it when the quantity reads the run, else
  `"grain <grain>"`. So `no_receipt` is true for Gm and false for Gl and Gh in every world, **including Gh at r = 0,
  where the claim is again an identity** (C021: "the haplotype grain at r = 0 is again an identity"). Whether a
  `transmitted_unit` mark should also give `no_receipt` is not decided here (decision 10).
- **It does not say whether a claim holds.** It is computed from lines, not runs. A `transmitted_unit` mark alone
  does not make a claim an identity: an account at the transmitted unit whose quantity is not the grain's own
  effect (X008's O, counted by carriers, at the locus of a one-locus world) would carry the mark and fail. Origin
  marks where a pass may be how the world is run; with the verdict beside it, a reader sees which passes are left.
- **It is not computed for checker cells.** A checker cell's origin is the target's writer and `written_from` and
  `no_receipt` (M2 decision 14; M3 B2).

### 4.4 On X009's worlds

| Account | E0 | L0 | L001, L01, L05 | H0 | H001, H01, H05 | N |
|---|---|---|---|---|---|---|
| Gm | `run_state` | `run_state` | `run_state` | `run_state` | `run_state` | `run_state` |
| Gl | `[]` | `[]` | `[]` | `[]` | `[]` | `[]` |
| Gh | `[]` | `transmitted_unit` | `[]` | `transmitted_unit` | `[]` | `[]` |

This is M4's "Gm's origin is the run's state; Gh's, in the r = 0 worlds, the transmitted unit; Gl in E0 and N and
Gh in E0 carry neither", over all thirty cells.

### 4.5 What it gives the owner's conditions

Of the owner's two conditions on a verdict that may steer variation, origin bears on "adds detail currently
missing": a pass with a mark may be fixed by how the world is run and so add nothing about the account; a pass with
neither mark (Gl in E0 and N, Gh in E0) is one the runner's construction did not fix. It is not a mark that steers:
M6 decides which verdicts steer. On "can be used to criticize": on X009's worlds every failing cell carries neither
mark (Gm, the one account marked `run_state`, never fails), and a failure records its first generation and largest
error, so a critic can see where and by how much the grain's own effect missed.

## 5. The record

### 5.1 Events M4 writes

In order, into a new log (M3's package, no M3 event touched):

1. `statement` events for every block of `x009.l3`, `one_locus.l3` and `ill_formed_m4.l3`, language `L3`, parser
   `lang_m4` with its `PARSER_VERSION` (`"lang_m4 1"`), refused blocks as `refusal` events (M2 spec, 3.2). For
   `one_locus.l3`, whose accounts claim over F1, `statements.l1`'s problem and worlds are filed first as L2
   statements (their L3 reading is L2's, section 2), as M3 B3 files them.
2. `input` events: the **runner** (role `runner`: `fixtures/m4/runner_m4.py` with its sha256, and `arithmetic:
   "binary64"`), writer the M4 build agent as `script`; the **tolerance** (role `tolerance`, new: value `"1/1000000000"`,
   read exactly and converted to binary64 as X009's `1e-9`), writer `{name: "X009 (build session 7)", as: "model"}`.
3. A `runner_cell` per (account, claim, world of its family): X009's three accounts over ten worlds (30), the four
   span accounts over the same ten (40), and the two one-locus accounts over F1's eight worlds (16): 86 cells. It reads the world's statement, the account's statement, the runner input
   and the tolerance input.
4. A `replay` event (M2 spec, 4.1): every statement re-parsed, every runner cell re-run with the recorded runner.

No `job_set`, `compile`, `check`, `family` or `admission` event: M4 compiles nothing to the checker, computes no
relation, and admits no world.

### 5.2 A runner cell's payload

M3's fields (`world`, `account`, `claim`, `verdict`, `counts`, `failures`, `first_failures`, `runner`,
`runner_part`, `args`) with, for a `predicts` claim: `counts` = `{"checks": run − n + 1}`; `failures` the number of
failed checks; `first_failures` the first failed t or `null`; and new fields `span` (n), `max_error` (the largest
error over all checks, as a binary64 written by `repr`), `origin_basis` (section 4.2), and `not_applicable_reason`
(a string, or `null`). `args` holds what replay hands the runner: the world's and account's statement texts, the
claim's line, and the tolerance.

### 5.3 What has to grow, and the two changes to M3's package

- **`record.py`: the input role `tolerance`** is added to `INPUT_ROLES`. *Why:* what counts as passing is an input
  (theory 4.3, "tolerance on observed targets"); M3 added roles the same way (M3 B2). One line, its own commit.
- **`replay.py`: a runner cell is compared on `RUNNER_FIELDS` and, where the recorded cell carries them, on
  `span`, `max_error` and `origin_basis`.** M3's runner cells carry none, so their comparison is unchanged and
  `test_m3.py` is not affected. *Why:* otherwise replay would not see a change in the fields the origin is derived
  from. Its own commit.
- **New:** `src/fable_constructor/origin.py` (section 4.2).

`record.py`'s check of a runner cell's payload (verdict, runner, runner part) needs no change.

## 6. Expected results ("Done when"), filed before any M4 code runs

All in `expected_m4.json`. Integer counts are compared exactly; errors as stated.

### 6.1 X009's part A table, reproduced from L3

Failed checks of 60 (span 1, tolerance 1e-9), the first failed generation, and the largest error. The counts and
first failures are X009's (README's table and, for the first failures, X009's `output.json` from the scratch re-run
of `run.py`); the test also runs the brought-in `run.py`'s `run_world` on each world and asserts equality with it.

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

Gm: 0 failed of 600, largest error ≤ 1e-12 in every world. A failing cell's largest error is compared with the table
to three significant figures (X009 rounds so). Verdicts: `holds` where 0, `fails` elsewhere. M4's own figures (Gm 0
of 600; L001: Gl and Gh 60 of 60; L05: Gl 24 and Gh 26) are rows of this table.

### 6.2 Origins

Section 4.4's table, cell by cell (30 cells); `no_receipt` (M3's rule): Gm true, Gl and Gh false, in all ten.

### 6.3 Span

For Gl5, Gl20, Gh5, Gh20 in each of the ten worlds of X9 (part B used L, H and N; E0 is added), the prediction at t = 0, A's share after
n applications, equals `run_b.py`'s `iterate_Gl(pA(x0), wA, n)` and `iterate_Gh(x0, wA, wB, n)` within 1e-12
(both in binary64; the order of operations differs, so not bit for bit). The span cells' failure counts are
**reported, not asserted**: no figure on file predicts them, and none is filed. Gl with span 1 and Gh with span 1
agree with `iterate_Gl` and `iterate_Gh` at n = 1 in the same way.

### 6.4 Parsing

- Every block of `x009.l3` and `one_locus.l3` parses; every K block is refused with exactly the (line, code) pairs
  filed.
- **L3 reads L2's sources as L2 does:** for every block of `statements.l1`, `statements_b.l1`, `accounts_m2.l2`,
  `ill_formed.l2`, `ill_formed_2.l2` and `m3/w3prime.l2`, `lang_m4` gives the same refusals (block, line, code) and,
  for a parsed block, the same content digest as `lang_m2`.
- Gl and Gh have different content digests; Gl5 and Gl differ only by span and have different digests.
- Refusal reasons list no forms (M2 decision 8; the test of M2's form is reused).

### 6.5 The one-locus case (decision 13)

`one_locus.l3` holds `Gc` (`replicator: locus A`, `span: 1`, the quantity
`sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))`) and `Gcm` (the same with `run_sum`, `run_freq`,
`run_survive`, `run_share`), each claiming `predicts next` over F1. Expected: in W0 to W6, 0 failed checks of `run`
(each world's `run` line), largest error ≤ 1e-12, origin `[transmitted_unit]` for Gc and `[run_state,
transmitted_unit]` for Gcm; in B1, `not applicable` (blending), origin computed as for any cell (Gc `[]`, since a
blending world has no transmitted unit by section 4.1, and Gcm `[run_state]`). `no_receipt`: Gc false, Gcm true.

### 6.6 The record

The log loads clean (chain and head); the runner cells carry the fields of 5.2; the tolerance input precedes every
runner cell; replay of the log gives `same` for every statement and runner cell and the same derived origin for
every cell; every world of `x009.l3` is unadmitted and a conjecture; `test_m3.py`'s runner-cell replay is unchanged
(run once, in the full-folder run of stage 2).

## 7. Points M4's text leaves open, decided

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | Where the parser, runner and origin go | Parser and runner as fixtures; origin rule in the package (section 1) | M3 B1: the package knows no language; the rule reads only cell fields |
| 2 | Exact or floating arithmetic in the runner | binary64, world values read exactly and rounded once; X009's order of operations in the step | Exact fractions over 60 two-locus generations grow without bound; X009's counts at r = 1/2 come from an error decaying through `tol`, so the arithmetic should be X009's. The risk that a check near `tol` flips is reported in "As built" with the margin at the crossing generation |
| 3 | What "read off the run's own state" is | A quantity whose expression contains `run_sum`: read from the text, as M2 decision 14 reads `no_receipt` from text | A test by values would mark Gh at r = 0 and Gl in E0 as read off the state (their values equal the runner's there), against M4's expected origins; deciding equivalence of expressions is left out (M2 spec, section 8) |
| 4 | What "the unit the runner transmits" is | The runner's state unit passed whole: the locus of a one-locus world; the two-locus stretch at r = 0; none at r > 0 | Section 4.1. The reading "any unit passed intact" marks Gl in E0 and N, against M4 |
| 5 | An account without a `replicator:` line | Read as L2; no grain; its `follows change` claims keep L2's meaning; a `predicts` claim or `run_` primitive needs a grain | A008: the grain is stated, not taken from a world line; M2's blocks must keep their identity (section 6.4) |
| 6 | A stretch written in either order | Matched to worlds as a set of loci; the parsed content keeps the written order, so `stretch B-A` and `stretch A-B` are two statements with one grain | Identity is textual (M2 decision 15); matching by set keeps the origin from depending on spelling |
| 7 | Span: default, meaning, and with the run's primitives | Required with a `predicts` claim, no default; n applications of the quantity at the grain from the run's state at t; refused with a run-reading quantity above 1 | Refusals fill nothing; X009 part B iterates each grain's own predictor; a second application of a run-reading quantity would read the run at t+1, the answer |
| 8 | One check per generation, or per unit | One per generation, failing on the largest error over the grain's units | X009 counts "fails of 60 one-generation checks", Gh by the largest haplotype error |
| 9 | The claim kind | A new kind, `predicts next`, beside L2's `follows change` | X009's claims are exact predictions within a tolerance, not signs of change (M2 decision 4 left other kinds "with their milestones") |
| 10 | Whether origin changes `no_receipt` | No; origin is a second derived status beside it | M4 asks for the origin field, not a change to decision 14; the `transmitted_unit` mark alone does not make a claim an identity (4.3). M5 and M6 can read both |
| 11 | Whether origin is a single value | A set of marks, `[]` for neither | A stretch-grain account reading the run at r = 0 would carry both; M4's "carry neither" is the empty set |
| 12 | Checker side | Nothing compiled; X010's findings (one-to-one maps, unbounded ports) are not taken up | M4's text has no checker clause; theory S-1: X009's worlds differ in components (recombination, a second locus) from any one-locus target |
| 13 | Whether to run one-locus worlds | Yes, F1's, with two accounts (6.5) | Without it the one-locus branch of the rule (the locus is the transmitted unit) is untested; it is where C005 and X008 result 2 put the identity |
| 14 | Where the tolerance comes from | An input of role `tolerance`, written by X009 | Theory 4.3: what counts as passing is an input with a writer |
| 15 | More than two loci, epistasis, `pass` in two-locus worlds, rule R | Refused or left out | M4's "Left out"; the runner built is X009's |

## 8. Choices that are the owner's

| Theory 9 item | The choice here | Where |
|---|---|---|
| 2: admission | every world here is a model's conjecture, unadmitted; nothing admits | 5.1 |
| 10: Q003, a grain an account names is part of it | the `replicator:` and `span:` lines are account lines, in the account's identity, not inputs **(the specification's own**, following the narrowed rule the owner asked to be worked in) | 2.2, 2.3 |
| 11: a claim that does not apply | `not applicable` cells are filed with their reason; how they enter a relation is M5's | 2.6 |

## 9. What this specification does not settle, and what cuts against it

- **The `run_state` mark is textual.** A quantity that equals the run's computation but is written with grain
  primitives (Gh at r = 0, Gc in a one-locus world) carries no `run_state` mark; it is caught, where it is, by the
  `transmitted_unit` mark, which is a rule about worlds written for these two kinds of world. A three-locus world,
  or a grain that is a proper part of the state at r = 0, is not covered.
- **The grain primitives are the answer holder's.** The grain's random union, survival product and unbroken
  transmission (2.4) restate X009's predictors in a language that a session holding the gene-level theory wrote; the
  `run_` primitives are the runner's vocabulary (C018). That Gl and Gh share their quantity's text shows the
  `replicator:` line doing work; it does not show anyone else would write these lines.
- **A008 point 3 is assumed, not tested:** the worlds carry two grains because the answer holder gave them two.
- **The span counts are not predicted.** Section 6.3 asserts agreement with part B's iteration at t = 0 and reports
  the rest.
- **Floating arithmetic.** Counts near the tolerance can depend on the order of operations; the r = 1/2 counts are the
  ones at risk.
- **Nothing here is evidence about selection.** The worlds and accounts were written by an answer holder (C021); the
  fixture tests machinery only (milestones, "The first case").
