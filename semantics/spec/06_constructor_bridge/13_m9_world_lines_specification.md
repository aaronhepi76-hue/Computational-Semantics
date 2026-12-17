---
title: "Constructor bridge 13: specification of milestone M9, world lines for the sealed problem (sexes, parent-of-origin transmission, unequal numbers from the two parents, a factor carried by the egg, a yearly series), records drawn from such a world, and their comparison with the bench generator's"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M9, before any M9 code, from M9's text and its row of the bring-in table in 02_milestones.md (with the rules for every milestone and M10), the parts of 03_evidence_from_build_sessions.md M9 cites (X005, X006, X015 to X021 in section 4, X020 in section 3), sections 3, 4.1 to 4.5 and 9 of 01_bridge_theory.md, the M2 specification (opening sections, sections 2 and 3), the M4 specification (sections 2, 3 and 5), the M6 specification (sections 1 to 3), the M3 record as built and src/fable_constructor/ (record.py, replay.py), and the bench generator: gen.py and mech.py of X005 with its README.md and L0_notation.txt (read; X005's hidden/ folder, its records files and its baseline outputs were not opened). The generator's draw_instance was run from a scratch copy at two seeds the agent chose, and the generator's mech.py functions were run from that copy to compute the laws, spreads and control figures of sections 4 to 8; no code of M9 exists yet. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, the files of M1 to M8 or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - semantics/spec/06_constructor_bridge/09_m6_operators_specification.md
  - src/fable_constructor/record.py
  - src/fable_constructor/replay.py
  - tests/fable_constructor/fixtures/m2/lang_m2.py
  - tests/fable_constructor/fixtures/m4/lang_m4.py
  - tests/fable_constructor/fixtures/m6/lang_m6.py
  - .superpowers/construction/env/work/experiments/X005_blind_proposers/gen.py
  - .superpowers/construction/env/work/experiments/X005_blind_proposers/mech.py
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 13: specification of M9

**What M9 does not show, first.** Every world below was written by an agent that had read the generator and its
README, which states the shape of X005's instance A (three units, two from the mother and one from the father, a
bias for X in mothers); so every world here is an answer holder's world (C002), a conjecture and unadmitted (M2
spec, decisions 12 and 12a). A match shows that the lines and the runner restate the generator's family and its
way of drawing records within the filed tolerance; it does not show that anyone without the generator would write
such a world, and it shows nothing about M10's newness. A match is statistical and partial: at the filed number of
draws the broods do not separate the generator's world from one whose mother's weight is 4 instead of 5 (control
C4, predicted), and the yearly series cannot tell "two units from the mother, bias in mothers" from "two units from
the father, bias in fathers" (controls C1 and C2 give the same series, section 6.5). The generator's instances
compared are drawn at seeds this agent chose, not X005's instances A and B, whose parameters are the bench's answer
key (decision 4). Nothing is compiled to the checker. The report opens with this paragraph. [Marr:A]

M9 adds to the constructor's language a kind of world, the **sexed world**, with lines for two sexes,
parent-of-origin transmission, unequal numbers of units from the two parents, a factor carried by the egg and a
yearly series; a runner that computes such a world's yearly series and draws records from it; the bench generator's
mechanism written as worlds in these lines; and a comparison of records drawn from those worlds with records the
generator's own code draws. "M9" and "M10" are the milestones' texts in `02_milestones.md`; "theory" is
`01_bridge_theory.md`; "evidence" is `03_evidence_from_build_sessions.md`; "M2 spec", "M4 spec", "M6 spec" are files
05, 07 and 09 of this folder and "M3 as built" is file 06; "the generator" is X005's `gen.py` with `mech.py`, cited by
function and line. The language with M9's lines is called **L5** (L4 is M6's). Where M9's text and this
specification differ, this file governs and says why (section 12).

**What the owner has said that bears on M9.** The answers recorded in the M2 spec's opening sections apply: on
observation, "If that functionality is missing, don't add it. Just leave as is" (no world is admitted from a filed
measurement; the records drawn here are a world's, not observations); on worlds a model writes, "A world that a
search or a model writes is itself a conjecture" and "If so, that's fine". The owner's instruction for this run is
to build through to the last milestone without stopping to consult, leaving files 01 to 03 as they stand. Each
decision says what is decided and why; a choice on a point theory section 9 leaves to the owner is marked **(the
specification's own)** and listed in section 11.

## 1. Where things are

**Decision 1.** Stage 2 builds:

| File | What |
|---|---|
| `tests/fable_constructor/fixtures/brought_in/x005/gen.py`, `mech.py` | the generator, copied unchanged (sha256 prefixes `7b67262854b11b39`, `923d109495565f51`), with entries in `fixtures/MANIFEST.json`; nothing else of X005 is copied |
| `tests/fable_constructor/fixtures/m9/lang_m9.py` | the reader of L5 (section 2): its own reader for sexed worlds; every other block handed to `lang_m6.parse` unchanged |
| `tests/fable_constructor/fixtures/m9/runner_m9.py` | the runner (sections 2.4 and 3): the exact law of a sexed world, its yearly series in binary64, and draws |
| `tests/fable_constructor/fixtures/m9/generator_m9.py` | the generator side (section 4.5): derives the generator's parameters from a sexed world, calls the brought-in generator, computes the tolerances' spreads (section 6.3) |
| `tests/fable_constructor/fixtures/m9/m9.l5` | the worlds G1, G2 (the generator's), N1, N2, H1 and the controls C1 to C4 (sections 4 and 5) |
| `tests/fable_constructor/fixtures/m9/ill_formed_m9.l5` | the ill-formed blocks of section 2.5, filed before the reader first runs |
| `tests/fable_constructor/fixtures/m9/expected_m9.json` | every expectation of section 8 with its source, and the per-statistic tolerances of section 6.3, filed and committed before `runner_m9` first runs |
| `tests/fable_constructor/fixtures/m9/m9_driver.py` | files statements and inputs, makes the draws on both sides, files the comparisons, replays, writes the report |
| `src/fable_constructor/draws.py` | language-free and case-free: the summaries of a set of draw payloads, the comparison of two sets under a tolerance table, and the record check of a draw and a comparison (section 6) |
| `tests/fable_constructor/test_m9.py` | the test |

**Decision 2: a change to M3's record**, in its own commit before M9's code, with the M2 to M8 tests run after it:
`record.py` gains the event kinds `draw` and `comparison`, their writers in `WRITERS_OF_KIND` (`draw`: `runner`;
`comparison`: a machine), their read rules (section 7.2), and the input roles `draw_design`, `seeds`, `summaries`
and `generator_parameters`; `replay.py` replays a `draw` as it replays a `runner_cell` (the same branch, by the
runner's name and sha256, comparing every payload key outside `RUNNER_CELL_META`) and lists draws among the events a
replay reads. Nothing else in either file changes. *Why:* the record refuses an unknown kind or role (M2 spec,
section 3.2); a draw is not a claim's cell (it has no claim and no verdict) and a comparison reads two sets of
draws, so filing either as a `runner_cell` would give that kind's `verdict` field a second meaning that M5 (which
raises on an unknown verdict) would meet. M6b added the `search` kind the same way. Because other agents commit in
this working tree, the commit stages `record.py` and `replay.py` by name after checking that their diff is this
change alone.

The parser, runner and generator side are fixture code (M3 B1: the package knows no language and no case);
`draws.py` reads only payload fields (kinds, counts, shares), as `origin.py` does for M4.

## 2. The language: L5

L5 is L4 (M6 spec, section 2) with the sexed world. Everything not named here is as in L2 to L4: blocks, `end`,
comments, exact numbers (`-?digits` or `-?digits/digits`; M2 spec, section 2.1), refusals that fill nothing and say
what was not read without listing forms or offering a repair (M2 decision 8), references and identity (M2
decisions 9, 10 and 15). [Marr:A]

### 2.1 The reader and its routing

`lang_m9.py` (`PARSER_VERSION = "lang_m9 1"`, reader label `L5`) reads a whole source with `lang_m6`'s block
splitter. **A `world` block goes to L5 if one of its lines, comments removed, has the first word `sexes`.** Every
other block (worlds without such a line, accounts, problems, options) is handed to `lang_m6.parse` exactly: the same
reader label (L2, L3 or L4), refusals and content digest. References are resolved by `lang_m2.resolve` over every
source in filing order, as M6 does. No earlier source on file has a line whose first word is `sexes`, so no block
filed before M9 changes reader (asserted, section 8.1).

### 2.2 The lines of a sexed world

| Line | Form | Required | Meaning; refused for |
|---|---|---|---|
| sexes | `sexes female male` | yes, once | Two sexes. Each young is female or male with chance 1/2, independently of its state; its mother is an adult female and its father an adult male; adults mate at random. Nothing but transmission depends on sex. Any other words: `unknown_line` (and then `missing_line`) |
| heredity | `heredity copying` | yes | As L2. `blending`: `sexed_not_run` (and then `missing_line`) |
| locus | `locus <L>: <units>` | yes, once | The kinds of hidden unit, at least two, each named by **one letter** (`unit_name` otherwise); their order is the line's. A second `locus` line: `sexed_one_locus` (at the line; the first is used) |
| per-organism | `per-organism <n>` | yes | Each individual carries n units, 1 ≤ n ≤ 6 (`value_out_of_range`; and then `missing_line`) |
| transmit | `transmit mother <a>`, `transmit father <b>` | both | A young gets a units from its mother and b from its father, a, b ≥ 0 integers; a + b = n (`transmit_sum`, block level). **Unequal numbers from the two parents** are a ≠ b; a parent may give none |
| weight | `weight <mother|father> <unit> <w>` | no | **Parent-of-origin transmission**: in a parent of that sex, a unit of that kind is drawn with weight w > 0 against the weights of the other kinds (`value_out_of_range` for w ≤ 0; `not_an_allele` for a unit the locus lacks; `weight_not_used` when that sex transmits 0 units; a second line for the same sex and unit, `second_line`). A unit kind with no line has weight 1 in that sex: the runner's rule, as L2's unstated `pass` is 1/2 (decision 9) |
| egg | `egg <F>: <states>` | no, at most once | **A factor carried by the egg**: every individual carries the factor F in one of its states (two to four, word names without `/`; fewer: `value_out_of_range`, and the factor is then absent); it is passed only from the mother, in her egg |
| egg-pass | `egg-pass <key> <state> <share>` | no | The chance that a mother of the key puts that state of F in her egg. A key is either a state of F (every mother carrying it) or a whole state (section 2.3) of the mother (`AA/on`), so that the mother's units may set the egg; one world uses one form of key (`egg_keys_mixed`). For each key named, the shares over F's states sum to exactly 1 (`value_out_of_range`, block level); a mother no key names puts her own state of F in her egg (the runner's rule, decision 9). Without an `egg` line: `not_an_egg_state` |
| shows | `shows <kind>: <states>` | yes | The kind seen by eye, at hatching and for life, of each state listed. Every state is listed exactly once over the block's `shows` lines (`missing_line`; a second listing, `second_line`); a name that is no state, `not_a_state`; a kind named in two `shows` lines, `second_line`. Kinds are ordered by first `shows` line |
| survive | `survive <state> <chance>` | every state | The chance that a young in that state lives to breed, in [0, 1] (`value_out_of_range`; in a sexed world a survival is a chance, not L2's weight) |
| start | `start <state> <share>` | every state but the last, or all | The shares of the states among young at hatching in year 1, as L2's start shares over states |
| years | `years <n>` | yes | **A yearly series**: one generation a year, the population counted at hatching each year, for years 1 to n, n ≥ 1 (`value_out_of_range`; and then `missing_line`). `run` is not read in a sexed world (`unknown_line`) |

A `pass` line in a sexed world is refused (`sexed_not_run`): transmission there is by `transmit` and `weight` lines.
A line of any other kind is `unknown_line`. Repeated lines are `second_line` as in L2. Survival and start lines
name states (2.3); while the locus, the per-organism count or (where the block has an `egg` line that was read) the
factor is not read, no state is known and those lines are not checked; the block is refused by the code that left
the slot empty and by `missing_line` (decision 18).

**Parsed content** (its digest by M2's rule, over `{kind, content}` without id, name words, line numbers or
comments): `sexes`, `heredity`, `locus`, `units`, `per_organism`, `transmit` (`{mother, father}`), `weight` (only the
stated lines, `{mother: {unit: w}, father: {unit: w}}`), `egg` (`{name, states}` or `null`), `egg_pass` (only the
stated lines, `{key: {state: share}}`), `states` (2.3), `shows` (`[[kind, [states]], ...]` in the written order),
`kinds`, `survive`, `start` (stated lines only), `years`. A world that states `weight father X 1` and one that leaves
it out run the same and have different digests: identity is textual (M2 decision 15).

### 2.3 States and their order

A **genotype** is a multiset of n units, written as n letters in the locus line's order (with units X, Y and n = 3:
`XXX`, `XXY`, `XYY`, `YYY`). Genotypes are ordered as `itertools.combinations_with_replacement(units, n)` gives them.
Without an egg factor a **state** is a genotype; with one, it is `<genotype>/<F state>`, ordered genotype outer and
F's states inner in the `egg` line's order. All distributions, sums and draws run over states in this order.

### 2.4 What a sexed world means as a step of a run

The run's state in year t is x_t, the shares of the states among young at hatching; x_1 is the `start` lines. One
year, x_t to x_{t+1}:

1. **Survival.** An adult in state s has weight x_t(s)·surv(s); the adults' shares A(s) are these weights over their
   sum w̄. Sex is independent of state and survival does not depend on sex, so adult females and adult males have the
   same shares A.
2. **Mating.** Each young of year t+1 has a mother in state m and a father in state f with chance A(m)·A(f).
3. **Transmission of units.** The young's genotype is the a units drawn from the mother's n and the b units drawn
   from the father's n, together. Each parent's units are drawn **one at a time without replacement**; at each draw
   a unit kind u left c_u times in the parent is drawn with chance c_u·w(sex, u) / Σ_v c_v·w(sex, v). This is the
   generator's `draw_dist` (mech.py lines 21 to 37), generalised from two kinds of unit to the locus's kinds.
4. **The egg factor.** The young's state of F is drawn from the `egg-pass` shares of the mother's key (her state of
   F, or her whole state), independently of the units drawn; the father's state of F plays no part.
5. x_{t+1}(s) = Σ_{m,f} A(m)·A(f)·Y(m, f)(s), where Y(m, f) is the young's distribution over states from 3 and 4.

The **yearly series** is x_1 to x_n and, from it, each kind's share at hatching each year (the sum over its states).
It is the population's expected shares, without sampling, as the generator's `history` is. If w̄ = 0 in some year,
no later year is defined; the series ends there and says so (`extinct_after: t`).

**Arithmetic.** Y(m, f) is computed **exactly**, in fractions, from the world's exact values. The series is
computed in **binary64**: every world value and every entry of Y is converted once by correct rounding, and each
year is computed in this order, which is `mech.next_gen`'s: `adult[s] = x[s]*surv[s]` in state order; `S` their sum
left to right from `0.0`; `adult[s] = adult[s]/S`; then for m in state order (skipping `adult[m] == 0`), for f in
state order (likewise), `p = adult[m]*adult[f]` and for s in state order `out[s] += p*Y[m][f][s]`. A kind's share is
the sum of its states' shares in state order. *Why binary64:* exact fractions over sixteen years grow without bound
(M4 decision 2; M6 section 3). *Why exact Y:* the draws (section 3) need exact chances.

### 2.5 Refusals and the ill-formed blocks

New codes: `sexed_not_run` (`heredity blending`, a `pass` line, in a sexed world), `sexed_one_locus`, `unit_name`,
`transmit_sum`, `weight_not_used`, `not_a_state`, `not_an_egg_state`, `egg_keys_mixed`; L2's `unknown_line`,
`missing_line`, `second_line`, `value_out_of_range`, `number_not_read`, `not_an_allele` (M6's) with their meanings.
Refusals cascade as in L2 to L4: a refused line leaves its slot empty, and a required slot left empty is also
`missing_line`. **`ill_formed_m9.l5`**, filed before the reader first runs, each block's exact (line, code) pairs in
`expected_m9.json` (a block-level refusal with line `null`); every block otherwise well formed:

| Block | What is wrong | Codes |
|---|---|---|
| R1 | `run 16` in place of `years` | `unknown_line`; `missing_line` |
| R2 | per-organism 3, `transmit mother 2`, `transmit father 2` | `transmit_sum` |
| R3 | no `transmit father` line | `missing_line` |
| R4 | `weight mother Z 3`, units X Y | `not_an_allele` |
| R5 | `weight father X 0` | `value_out_of_range` |
| R6 | `weight father X 2` with `transmit father 0` | `weight_not_used` |
| R7 | a state in no `shows` line | `missing_line` |
| R8 | a state in two `shows` lines | `second_line` |
| R9 | an extra line `shows teal: XXZ` | `not_a_state` |
| R10 | `survive XXY 6/5` | `value_out_of_range`; `missing_line` |
| R11 | a second `locus` line | `sexed_one_locus` |
| R12 | `egg-pass on on 9/10` and no other line for `on` | `value_out_of_range` |
| R13 | `egg-pass on on 1` with no `egg` line | `not_an_egg_state` |
| R14 | `per-organism 7` | `value_out_of_range`; `missing_line` |
| R15 | `locus U: XX YY` | `unit_name`; `missing_line` |
| R16 | `heredity blending` | `sexed_not_run`; `missing_line` |
| R17 | a `pass XXY X 3/5` line | `sexed_not_run` |
| R18 | `sexes female` | `unknown_line`; `missing_line` |
| R19 | start shares summing to 11/10 | `value_out_of_range` |
| R20 | `years 0` | `value_out_of_range`; `missing_line` |
| R21 | `egg F: on` (one state), states written as bare genotypes | `value_out_of_range` |
| R22 | an `egg` line, and `survive XXY 1/2` with no egg state | `not_a_state`; `missing_line` |
| R23 | `egg-pass on on 1` and `egg-pass XXY/off on 1` in one world | `egg_keys_mixed` |

### 2.6 How L5 sits with L2 to L4

- **Earlier worlds.** A world without a `sexes` line is read by L2, L3 or L4 exactly as before and run by M4's or
  M6's runner, unchanged; `runner_m9` runs sexed worlds only and refuses others (`not_sexed`). Every block of every
  source filed by M2 to M8 parses under `lang_m9` with the same reader, refusals and digest as under `lang_m6`
  (asserted over the sources on file when stage 2 runs, section 8.1).
- **Lines that change meaning inside a sexed world**, and only there: `per-organism` (1 to 6, where L2 runs only 2),
  `survive` (a chance per state, where L2 has a weight per genotype), `start` (over states), and `run`, replaced by
  `years`. L4's `pass` share at one heterozygote and L5's weight are related, for n = 2 and one unit drawn, by
  w = s/(1 − s); L5 does not read `pass` (decision 10).
- **Sexed and two-locus lines are not combined**: a second locus in a sexed world is refused.
- **Accounts.** M9 adds no account line and runs no claim. A problem's family or an account's `over` may name a
  sexed world (references resolve), but no runner on file runs L2's, L3's or L4's claims in one, and M9 files no
  claim cell. How an account is set against records drawn from a sexed world is M10's; the comparison of section 6
  is the form on file for setting one sexed world's draws against another's.
- **Checker.** Nothing compiles: sexed worlds are not parameter edits of one one-locus target (theory S-1; M2
  decision 5 refuses them as `not_one_target`).

## 3. Records drawn from a world

### 3.1 The design of a record

What a record holds is an input of role `draw_design`, not a world line, because it is a choice about what is
recorded, not about the mechanism. The design filed is the generator's (`write_records` and `families`, gen.py lines
64 to 119):

```json
{"broods": {"per_cross": 8, "young": 10, "parents_year": 1},
 "survival": {"marked": 1000, "year": 1},
 "years": {"form": "expected", "digits": 3}}
```

- **Broods**: for each ordered pair of kinds (mother's kind outer, father's kind inner, in the world's kind order),
  `per_cross` broods; each brood has a mother drawn from the adults of year `parents_year` of the mother's kind, a
  father likewise, and `young` young, each counted by kind at hatching.
- **Survival**: for each kind, `marked` young drawn from the hatchlings of year `year` of that kind, each followed to
  see whether it lives to breed.
- **Years**: each kind's share at hatching for years 1 to n. Form `expected`: the series of 2.4 (the generator's
  form, which its README calls the bench's "plain softness": noise-free values, "far more informative than any real
  census"). Form `census` (`{"form": "census", "counted": K}`) is also built: each year, K hatchlings drawn from x_t
  and counted by kind. The generator has no census form, so a census is compared with nothing of the generator's
  (decision 13). `digits` is used only when a record is rendered as text (3.5).

### 3.2 How a draw is made

A draw is a function of the world's parsed content, the design and one integer seed. **Random numbers:**
`rng = random.Random(seed)`, and every random number is `U = Fraction(rng.random())`, the exact value of the double
returned. No other method of `rng` is called. **A categorical draw** over items with exact nonnegative weights w_1 ...
w_k (in a stated order) takes one U and picks the first i with U·W < w_1 + ... + w_i, W the total, compared exactly.
**The order of the random numbers is fixed:**

1. Broods, crosses in the design's order; per brood: one U for the mother's state (weights x_1(s)·surv(s) over the
   states of her kind), one for the father's (likewise), then one per young (weights Y(m, f), over all states), each
   young counted by its state's kind.
2. Survival, kinds in order; per marked young: one U for its state (weights x_1(s) over the kind's states), then one
   U; it lives if U < surv(state).
3. Years: form `expected` takes no random number; form `census`, for t = 1 to n, K categorical draws over the states
   with weights the exact values of the binary64 shares x_t.

If a kind has no adult weight in year `parents_year` (a brood's parent cannot be drawn) or no hatchling share in year
`year`, the draw is refused (`no_parent`, `no_hatchling`), filed as a draw with its refusal and no record. If the
series ends before year n (2.4), the record's years stop there and say so.

### 3.3 The same draws on a second machine

The only random source is `random.Random(seed).random()` with an integer seed, the one part of Python's `random`
module whose sequence its documentation promises not to change across versions; every comparison that turns a
random number into an outcome is exact on fractions, so a draw does not depend on floating-point rounding at all.
The binary64 series depends only on IEEE 754 operations Python's floats perform correctly rounded (`+`, `*`, `/`,
conversion from a fraction) in the fixed order of 2.4, which every platform CPython runs on gives alike. So the same
world, design and seed give the same record, bit for bit, on another machine and another Python 3. The test pins
the stream: `random.Random(1).random()` gives 0.13436424411240122, 0.8474337369372327, 0.763774618976614 (known
values, filed). Replay re-draws every recorded draw with the recorded runner and compares the payload; the second
agent's re-run is the second machine. The generator side (4.5) uses `random.choices` with float weights, which is
deterministic on one Python version but not promised across versions; its draws are replayed and the Python version
is recorded beside them.

### 3.4 What a draw holds

The payload: `side` (`world` or `generator`), `world` (the world statement's content digest), `seed`, the design's
digest, and the **record**: `broods` (a list of `[mother_kind, father_kind, {kind: count}]` in drawing order),
`survival` (`{kind: survivors}`), `years` (a list of `{kind: share}` as JSON numbers, binary64, unrounded, or counts
for a census) and `extinct_after` (`null` or a year); or `refused` with its code. **No hidden state is filed**: the
parents' and young's states are not in the record, as a describer could not keep them. `runner`, `runner_part` and
`args` as M3's runner cells carry them (`args`: the world's statement digest or the generator parameters' input, the
seed, the side).

### 3.5 Rendering a record as text

`runner_m9.render(record, kinds, creature)` writes a record in the generator's layout (`write_records`, gen.py lines
90 to 116: its three sections, column widths and three-decimal years). For a generator-side draw, the rendering of
the record the generator returned equals, byte for byte, the file `write_records` wrote (asserted). *Why:* M10 shows
proposers records, and the form on file that proposers were shown is this one; rendering is not filed in the record
and decides nothing in the comparison.

## 4. The generator's mechanism as worlds in these lines

### 4.1 Which instances (decision 4)

`gen.draw_instance(seed, kinds, bias)` draws an instance of the family: n = 3, (a, b) in {(1, 2), (2, 1)}, a map from
the count of X units onto three kinds, a survival chance per kind in [0.45, 0.95] to two decimals, a weight 3, 4 or
5 on X in one sex if `bias`, and a random start; it redraws until its criteria hold (gen.py lines 28 to 61). The
worlds compared are drawn at **seeds 9101 (bias, kinds amber, slate, rose) and 9102 (no bias, kinds dun, jade,
plum)**, chosen by the M9 build agent before any draw. *Why not X005's seeds 501 and 502:* their output is the bench's
answer key, which "is not brought in, and nothing a proposer or reader sees may be derived from it" (milestones,
after the bring-in table); writing it as a world would put the key in the repository. **Rounding.** The start the
generator draws is four floats; the worlds write each share but the last rounded to the nearest 1/1000 and the last
as 1 minus the others. Both draws' criteria (`vstock` at least 0.08 per kind; for 9101, X's share rises by more than
0.15 and mean survival falls by more than 0.03 over the sixteen steps; for 9102, some year's change in X's share is
at least 0.005) hold again at the rounded start (computed: 9101, X 0.5113 to 0.9979 and survival 0.706 to 0.620;
9102, X 0.589 to 0.783). The generator side is run at the rounded values (4.5), so the comparison is of one
mechanism.

What `draw_instance` returned (from a scratch copy, stage 1): 9101 after 13 tries: n 3, a 2, b 1, wm 5, wf 1, vis
[amber, rose, slate, slate] by count of X from 0 to 3, surv amber 0.79, slate 0.62, rose 0.82, start 0.21886,
0.24384, 0.32080, 0.21651. 9102 after 9 tries: n 3, a 1, b 2, wm 1, wf 1, vis [plum, dun, dun, jade], surv dun 0.72,
jade 0.87, plum 0.92, start 0.12273, 0.40031, 0.06395, 0.41300.

### 4.2 G1, line by line beside the generator

```
world G1  # X005's generator, draw_instance(9101, [amber, slate, rose], bias), start rounded to 1/1000
  sexes female male
  heredity copying
  locus U: X Y
  per-organism 3
  transmit mother 2
  transmit father 1
  weight mother X 5
  shows amber: YYY
  shows slate: XXY XXX
  shows rose: XYY
  survive XXX 62/100
  survive XXY 62/100
  survive XYY 82/100
  survive YYY 79/100
  start XXX 216/1000
  start XXY 321/1000
  start XYY 244/1000
  start YYY 219/1000
  years 17
end
```

| Line of G1 | The generator |
|---|---|
| `sexes female male` | mech.py docstring: "sex is 1:1 and independent of everything else; adults mate at random"; `next_gen` draws mother and father from one adult distribution (lines 55 to 68) |
| `heredity copying`, `locus U: X Y` | mech.py docstring: "n hidden units, each of one of two sorts (call them X and Y)"; units are copied, not blended |
| `per-organism 3` | `n = 3` (gen.py line 33) |
| `transmit mother 2`, `transmit father 1` | `a, b = (2, 1)` (gen.py line 34); `young_dist` draws `a` from the mother, `b` from the father (mech.py lines 41 to 49) |
| `weight mother X 5`; no `weight father` line | `wm = 5.0`, `wf = 1.0` (gen.py lines 38 to 44); `draw_dist`'s weight w on X against 1 on Y (mech.py lines 21 to 37) |
| the three `shows` lines | `vis = [amber, rose, slate, slate]`: c X units shows `vis[c]` (gen.py line 35; mech.py `visible`); the kind order is `kinds` (gen.py line 125) |
| the four `survive` lines | `surv[kind]`, by kind (gen.py line 45; mech.py line 55): each state's chance is its kind's |
| the four `start` lines | `stock[c]` (gen.py lines 46 to 47), rounded (4.1); YYY is c = 0 |
| `years 17` | `history(stock, mech, 16)`: years 1 to 17 (gen.py lines 52 and 110 to 115) |
| — (the draw design, 3.1) | `families` and `write_records` (gen.py lines 64 to 119) |
| — (the runner's order of draws, 3.2) | `rng.choices` and `rng.random` (gen.py lines 73 to 89); not reproduced: the world side draws by its own rule, and only the summaries are compared |

### 4.3 G2

```
world G2  # X005's generator, draw_instance(9102, [dun, jade, plum], no bias), start rounded to 1/1000
  sexes female male
  heredity copying
  locus U: X Y
  per-organism 3
  transmit mother 1
  transmit father 2
  shows dun: XXY XYY
  shows jade: XXX
  shows plum: YYY
  survive XXX 87/100
  survive XXY 72/100
  survive XYY 72/100
  survive YYY 92/100
  start XXX 413/1000
  start XXY 64/1000
  start XYY 400/1000
  start YYY 123/1000
  years 17
end
```

G2 maps to the generator as G1 does, with a 1, b 2, no weight line (wm = wf = 1) and vis [plum, dun, dun, jade].

### 4.4 Who wrote these worlds

The M9 build agent, filed as `{as: "model"}`, which read gen.py, mech.py and X005's README before writing them and
ran `draw_instance` at the two seeds; the parameter values are the generator's draws, the rounding and the lines are
the agent's. Every world is a conjecture and unadmitted; no admission is filed. The agent did not open X005's
`hidden/` folder, `records_A.txt`, `records_B.txt` or the baseline outputs.

### 4.5 The generator side

`generator_m9.parameters(world)` derives the generator's `mech` dictionary and `stock` from a sexed world, and
refuses (`not_in_generator_family`) a world outside mech.py's family: more or fewer than two unit kinds, an egg
factor, or survival that differs between two states of one kind. X is the first unit of the locus line; `vis[c]` is
the kind of the genotype with c X units; `surv[kind]` its states' common chance; `wm` = w(mother, X)/w(mother, Y)
and `wf` likewise (a ratio, since the draw depends on weights only through their ratio); `stock[c]` and the
survivals are the exact values converted to binary64. These are filed as an input of role `generator_parameters`,
writer the M9 driver (`script`), reading the world's statement.

A generator-side draw with seed s calls the brought-in `gen.write_records(name, creature, kinds, mech, stock, hist, s)`
with `hist = mech.history(stock, mech, years − 1)`, and with the module's `HERE` set, for the call only, to a scratch
directory, so that the file it writes goes there and nothing is written into the fixtures (asserted: the brought-in
folder's files keep their sha256). It returns the generator's broods (whose hidden `cm`, `cf` are dropped before
filing) and survival counts, drawn by `random.Random(s + 1000)` as the generator draws; the years are
`mech.visible` of `hist`. Every line of the generator that draws is the generator's own.

## 5. Other worlds the lines state

### 5.1 The family

The lines state every world with: one locus of two to four unit kinds; 1 to 6 units an individual; any split a + b
of them between mother and father, zero included; a weight per sex and unit kind; at most one egg factor of two to
four states whose passing is set by the mother's state of it or by her whole state; any map from states onto kinds;
a survival chance per state; any start; any number of years. mech.py's family is the part with two unit kinds, no
egg factor and survival by kind; `draw_instance`'s is the part of that with n = 3, (a, b) in {(1, 2), (2, 1)}, three
kinds, a weight in {3, 4, 5} in at most one sex and survival in [0.45, 0.95].

### 5.2 Worlds in the family that are not the generator's

M10 needs a new mechanism. Two worlds that `draw_instance` cannot produce, and one worked by hand:

```
world N1  # an egg-borne factor that masks the kind and costs survival; Mendelian units
  sexes female male
  heredity copying
  locus A: A a
  per-organism 2
  transmit mother 1
  transmit father 1
  egg F: on off
  egg-pass on on 9/10
  egg-pass on off 1/10
  shows dark: AA/off Aa/off
  shows grey: aa/off
  shows pale: AA/on Aa/on aa/on
  survive AA/on 3/5
  survive AA/off 1
  survive Aa/on 3/5
  survive Aa/off 1
  survive aa/on 3/5
  survive aa/off 4/5
  start AA/on 1/20
  start AA/off 1/5
  start Aa/on 1/10
  start Aa/off 2/5
  start aa/on 1/20
  years 17
end

world N2  # in mech.py's family, outside draw_instance's: four units, one from the mother and three from the father, bias in fathers
  sexes female male
  heredity copying
  locus V: X Y
  per-organism 4
  transmit mother 1
  transmit father 3
  weight father X 2
  shows ash: YYYY XYYY
  shows fawn: XXYY
  shows sable: XXXY XXXX
  survive XXXX 1/2
  survive XXXY 1/2
  survive XXYY 9/10
  survive XYYY 3/4
  survive YYYY 3/4
  start XXXX 1/5
  start XXXY 1/5
  start XXYY 1/5
  start XYYY 1/5
  years 17
end

world H1  # worked by hand: one unit, from the mother only
  sexes female male
  heredity copying
  locus U: X Y
  per-organism 1
  transmit mother 1
  transmit father 0
  shows kx: X
  shows ky: Y
  survive X 1/2
  survive Y 1
  start X 1/2
  years 3
end
```

N1 is outside mech.py's family (an egg factor); its kind of part, a factor in the egg that changes what a young looks
like, is the bench proposers' commonest rival on file (X005's replies placed the sex split "in the egg"; X006 ran "a
mother-only factor" and "a mother's masking"; X019 translated "the r1 replies' patched egg-factor theory"). N2 is in
mech.py's family, so the generator's code runs it and it is compared like G1 and G2; `draw_instance` cannot draw it
(n = 4). All three were written by the M9 build agent (`model`), conjectures, unadmitted.

### 5.3 Controls: G1 with one part changed

| World | Change from G1 | What the generator's code predicts (stage 1, N = 60, law spreads) |
|---|---|---|
| C1 | the transmit lines swapped (`mother 1`, `father 2`) | broods: 18 statistics beyond 8 spreads (largest 118, slate × amber, slate); years differ by up to 0.0587 |
| C2 | `weight father X 5` in place of `weight mother X 5` | broods: 13 beyond 8 (largest 40); years differ by up to 0.0587, **the same series as C1** |
| C3 | no `weight` line | broods: 12 beyond 8 (largest 38); years differ by up to 0.909 |
| C4 | `weight mother X 4` | broods: 2 beyond 4, none beyond 8 (largest 4.02); years differ by up to 0.0436 |

C1 and C2 have the same yearly series (largest difference 4.4e-16 over 17 years): with both sexes' adults alike, a
young draws one unit with weight 5 from one parent and two fairly from the other in both, and the series does not
record which parent is which; the broods do, since they are sorted by the mother's and the father's kind. The
controls are written by the M9 build agent (`model`) from G1.

### 5.4 What the lines cannot state

A second locus or linkage (with sexes); sex-linked units; sex-dependent survival or display; a sex ratio other than
1:1 or sex set by units; a kind that changes between hatching and adulthood (X006's "masking that differs between
hatchling and adult"); expression that depends on which parent a unit came from (imprinting), as against transmission
that depends on it; a father's effect on the egg; mate choice or pairing by kind (X006's "pairing by colour");
deaths before hatching or broods of other sizes (every egg hatches, every brood has `young` young); fecundity
differing by state; overlapping generations or ages; a finite population, drift, density or frequency dependence;
parameters that change from year to year; mutation; more than six units or four unit kinds. A proposer's account
whose mechanism needs one of these is outside L5 and cannot be drawn from or compared by M9's machinery; M10 has to
say what it does with such an account.

## 6. The comparison

### 6.1 Summaries

Computed by `draws.py` from a set of N draw payloads with one design and one kind order:

- **B** (brood shares): for each cross (km, kf) and kind k, the share of kind k among the cross's young in a draw
  (per_cross × young = 80); the statistic is its mean over the N draws. 27 statistics for three kinds.
- **V** (brood spread): for each cross and kind, the sample variance (divisor per_cross − 1) of the per_cross brood
  counts of kind k in a draw; mean over the N draws. 27 statistics. *Why:* B alone does not see whether parents are
  drawn per brood; V does (it carries the mixing of parents' states within a kind).
- **S** (survival): for each kind, survivors over `marked` in a draw; mean over draws. 3 statistics.
- **Y** (years): each kind's share at hatching in each year; the same in every draw of the `expected` form, so
  compared directly. 51 values for three kinds and 17 years.

### 6.2 How many draws, and what "each" ranges over

**N = 60 draws on each side of each comparison.** "At least 12 draws each" is read as: each world compared and each
side of the comparison (the world in the lines, and the generator at that world's parameters) has its own N draws.
World-side seeds are 1 to 60; generator-side seeds are 1 to 60, which the generator turns into `Random(1001)` to
`Random(1060)`. The controls are compared with G1's generator-side draws. *Why 60:* the tolerance of 6.3 shrinks as 1/√N; for
the amber × slate brood share it is about 0.115 at N = 12 and 0.052 at N = 60. C1 to C3 would be separated at 12 as
well (their largest predicted differences are 17 to 53 spreads there), but a difference of a few hundredths in a
brood share, C4's size, would pass unseen at 12 and is at the line at 60 (5.3). 60 draws of both sides of eight
comparisons take seconds, so the larger number costs nothing; it is still a choice, and C4 shows its limit.

### 6.3 The tolerance, and its reason **(the specification's own**, theory 9, item 12)

A statistic of B, V or S matches when |mean_world − mean_generator| ≤ t, with

  t = 4 · σ_g · √(2/N),

σ_g the standard deviation of the per-draw statistic under the generator's mechanism. For B and S σ_g is computed
exactly from the generator's law with mech.py's functions: for B, the variance of a brood's count of kind k is
young·E[p(1 − p)] + young²·Var(p), p the chance of kind k given the parents' states, over the parents' draw, divided
by per_cross·young²; for S, s(1 − s)/marked. For V, σ_g is the sample standard deviation of V over 4000
generator-side draws at seeds 100001 to 104000 (none used in a comparison). Where σ_g = 0 (a kind no young of that
cross can have, or the only kind it can have), t = 0 and the means must be equal. **Y** matches when every value
differs by at most 1e-12 (the two sides compute one series in binary64 in different orders of states; the bench's
three-decimal values are also compared, a difference allowed only where the generator's value is within 1e-12 of a
rounding boundary, and reported). These t are computed by `generator_m9.py` from the generator's code alone, filed
in `expected_m9.json` and committed **before `runner_m9` first runs**; at filing time they are also the value of the
`tolerance` input (7.1), which the comparison reads; the test asserts the input equals the file.

*Why.* Theory 4.3 makes what counts as passing an input; C010 asks a tolerance on observed targets, and none is on
file for records. Four standard errors of a difference of two means of N draws makes a mismatch by chance, if the
world is the generator's mechanism, about 6·10⁻⁵ per statistic; over the 30 to 40 statistics of a world with σ_g > 0
about 0.3% in all, by the normal approximation (V's per-draw distribution is skewed, so its share is less certain).
The seeds are fixed, so the outcome is fixed: a mismatch on G1, G2 or N2 would be reported as such and not re-drawn.
A spread from the generator's law rather than from the draws makes t a number filed first, not one computed from
the draws it judges. Example (G1): the amber × slate cross gives amber with chance 0.1993, σ_g 0.0707, so t =
0.0516; slate × slate gives rose with chance 0.0289, σ_g 0.0228, t = 0.0167.

### 6.4 What counts as a match

A world **matches** the generator when every statistic of B, V and S is within its t and Y within 1e-12. The report
gives, per comparison, each family apart (B, V, S, Y) with the number of statistics outside tolerance and the largest
|difference|/t, so that "broods alone" and "years alone" can be read off: X006 found the broods did not separate
replies the yearly series did (evidence, section 4), and M10 has to file a treatment of the yearly series.

### 6.5 The law, compared exactly beside the draws

Not asked by M9's text, and asserted: for G1, G2 and N2, for every pair of parent states, the world's exact Y(m, f)
converted to binary64 equals mech.py's `young_dist` at the corresponding counts within 1e-12; the year-1 adults'
shares within each kind equal the generator's `adult` weights normalised within the kind (gen.py line 66) within
1e-12; and the series equals `mech.history` within 1e-12. *Why:* the statistical comparison has limited power (C4);
the law check shows the world and the generator are one mechanism where they are, independently of any draw.

## 7. The record

### 7.1 Events, in order, into a new log

1. `statement` events (language `L5` for sexed worlds, else the reader label lang_m6 gives; parser `lang_m9` with its
   `PARSER_VERSION`): every block of `m9.l5` and `ill_formed_m9.l5` (refused blocks as `refusal` events). Writer the
   M9 build agent, `model`, `inside_beta` stated by the agent (M4 decision 19).
2. `input` events, acceptor `null` on all:

| Role | Value | Writer | Reads |
|---|---|---|---|
| `runner` | `runner_m9.py` with sha256, data files `lang_m9.py`, `lang_m6.py`, `lang_m4.py`, `lang_m2.py`; arithmetic "exact draws, binary64 series" | M9 build agent, `script` | — |
| `runner` | the generator: `gen.py`, `mech.py` (brought-in paths, sha256), `generator_m9.py`, the Python version | M9 build agent, `script` | — |
| `draw_design` | 3.1 | `{name: "X005 (build session 4)", as: "model"}`, tagged `inside_beta` by the M9 build agent | — |
| `seeds` | `{world: [1..60], generator: [1..60], spread: [100001..104000]}` | M9 build agent, `model` | — |
| `summaries` | the families B, V, S, Y of 6.1, N, the rule of 6.3 with z = 4 and the series' 1e-12, and the match rule of 6.4 | M9 build agent, `model` | — |
| `generator_parameters` | per world G1, G2, N2 (and G1's for C1 to C4): 4.5 | M9 driver, `script` | the world's statement |
| `tolerance` | per generator world, each statistic's σ_g and t (6.3) | M9 driver, `script` | that world's `generator_parameters`, `draw_design`, `seeds`, `summaries` |

3. `draw` events, writer `runner`: world side `{name: "runner_m9", as: "runner"}`, 60 per world for G1, G2, N1, N2,
   C1 to C4 (480); generator side `{name: "X005 gen.py via generator_m9", as: "runner"}`, 60 for each of G1, G2, N2
   (180). Each reads its runner input, the `draw_design`, the `seeds` and either the world's statement or its
   `generator_parameters` input. The 4000 spread draws per generator world are not filed: their result is the
   `tolerance` input, which replay recomputes (7.3).
4. `comparison` events, writer `{name: "draws.py via the M9 driver", as: "script"}`: G1, G2, N2 world against
   generator; C1 to C4 world against G1's generator side; C1 against C2 (Y only, and B, V, S reported). Payload: the
   two sides' statistics with their means and standard deviations, each statistic's t, difference and outcome, each
   family's counts, and `match`. Reads: the draws of both sides, the `summaries` input and the `tolerance` input.
5. A `replay` event (M3's replay with decision 2's change): statements re-parsed, draws re-drawn; the driver then
   recomputes every comparison from the replayed draws and the tolerance from the generator, compares each with the
   recorded one, and reports a difference.

No `job_set`, `compile`, `check`, `runner_cell`, `family`, `search` or `admission` event.

### 7.2 What the record checks of the new kinds

A `draw` reads exactly one `runner` input, one `draw_design`, one `seeds`, and one world statement or one
`generator_parameters` input, nothing else; its payload names `side`, `seed`, `runner`, `runner_part` and either
`record` or `refused`; its seed is in the `seeds` input's list for its side. A `comparison` reads draws, exactly one
`summaries` and one `tolerance` input, and nothing else; every draw it reads has the same design. A
`generator_parameters` input reads exactly one statement. These are rules of `record.py`, checked on append and on
load like the others (M3 as built).

### 7.3 Replay

World-side draws are deterministic everywhere (3.3); a replayed draw is `same` only if every payload key outside
`RUNNER_CELL_META` is equal. Generator-side draws are replayed with the recorded `gen.py` and `mech.py` (sha256
checked first, as M3 does for any runner file). The tolerance is recomputed by `generator_m9.py` and compared with
the recorded input; the comparisons are recomputed from the replayed draws and compared field by field.

## 8. Expectations, filed before the first run

All in `expected_m9.json`, with their sources, committed before `runner_m9` first runs; `generator_m9.py` may run
before (it computes the tolerances and the generator-side figures from the generator's code). An expectation changed
after a run is recorded as changed, with the run that prompted it.

### 8.1 Asserted: parsing

- Every block of `m9.l5` parses under L5; every block of `ill_formed_m9.l5` is refused with exactly its filed (line,
  code) pairs; refusal reasons list no forms (M2's check).
- For every block of every source filed by M2 to M8 that is on file when stage 2 runs, `lang_m9` gives the same reader
  label, refusals and content digest as `lang_m6` (the list of sources is filed).
- G1 and C4 differ in digest. A copy of G1 under another id with its `survive` and `start` lines in another order
  has G1's digest (they are stored as mappings); a copy with its `shows` lines in another order has another digest,
  since the `shows` lines' order is the kinds' order, which sets the order of a record's crosses.

### 8.2 Asserted: worked by hand or from the generator's code

- **The random stream**: `Random(1).random()` gives 0.13436424411240122, 0.8474337369372327, 0.763774618976614.
- **Transmission**: in G1, a mother XXY draws two units with X weighted 5: X then X with 10/11 · 5/6 = 25/33; one X
  with 10/11 · 1/6 + 1/11 · 1 = 8/33. With a father YYY, Y(XXY, YYY) = {XXY: 25/33, XYY: 8/33}. A father XXY (weight 1,
  one unit) with a mother YYY: {XYY: 2/3, YYY: 1/3}. With weight 3 (mech.py's `draw_dist(2, 3, 2, 3.0)`): {2 X: 9/14,
  1 X: 5/14}.
- **H1's series** of X at hatching: years 1 to 3, exactly 1/2, 1/3, 1/5 (adults X: (1/2·1/2)/(1/4 + 1/2) = 1/3; then
  (1/3·1/2)/(1/6 + 2/3) = 1/5); the binary64 series within 1e-15. mech.py's `history` at the same values (n 1, a 1, b 0, X's kind
  surviving 0.5) gives X's share 0.5, 0.3333, 0.2000: the same.
- **N1, worked exactly.** Year-1 adults: AA/on 3/88, AA/off 5/22, Aa/on 3/44, Aa/off 5/11, aa/on 3/88, aa/off 2/11.
  A mother Aa/on with a father aa/off: {Aa/on 9/20, Aa/off 1/20, aa/on 9/20, aa/off 1/20}. Year 2: AA/on 621/19360,
  AA/off 4669/19360, Aa/on 27/440, Aa/off 1059/2420, aa/on 567/19360, aa/off 3843/19360; kinds: year 1 dark 3/5,
  grey 1/5, pale 1/5; year 2 dark 13141/19360, grey 3843/19360, pale 27/220. The runner's exact law gives these
  fractions and its binary64 series these values within 1e-15.
- **The law against the generator** (6.5) for G1, G2 and N2, within 1e-12.
- **The generator's world** at the rounded start: G1's year-1, -2 and -17 kind shares are amber 0.219, 0.136, 0.000;
  slate 0.537, 0.563, 1.000; rose 0.244, 0.301, 0.000 (three decimals); G2's dun 0.464, 0.617, 0.499; jade 0.413,
  0.280, 0.488; plum 0.123, 0.103, 0.012.
- **Draw shapes**: every brood row sums to `young`; 72 rows in cross order; survivors at most `marked`; a kind whose
  law chance in a cross is exactly 0 never appears there (G1: amber × amber gives only amber, 1.0; amber × slate never
  slate). Two draws with one seed are identical; two seeds give different records (any of the first five seeds).
- **Rendering**: a generator-side record rendered (3.5) equals the file `write_records` wrote, byte for byte; the
  brought-in folder's sha256s are unchanged after all generator-side draws.

### 8.3 Asserted: the comparisons ("Done when")

| Comparison | Expected |
|---|---|
| G1 world, G1 generator | match: every B, V, S statistic within t; Y within 1e-12 |
| G2 world, G2 generator | match |
| N2 world, N2 generator | match |
| C1 world, G1 generator | no match; at least one B statistic outside t; Y outside 1e-12 |
| C2 world, G1 generator | no match; at least one B statistic outside t; Y outside 1e-12 |
| C3 world, G1 generator | no match; at least one B statistic outside t; Y outside 1e-12 |
| C4 world, G1 generator | Y outside 1e-12 (so no match); B, V, S **reported, not asserted** (predicted largest about 4 spreads) |
| C1 world, C2 world | Y within 1e-12 (the same series); B outside t somewhere (asserted) |

The predicted margins for C1 to C3 (5.3: 12 to 18 statistics beyond 8 spreads) make the asserted mismatches safe;
the chance that G1, G2 or N2 fails to match although it is the generator's mechanism is about 0.3% each (6.3) and is
not hedged: a failure is reported and the expectation is not changed.

### 8.4 Reported, not asserted

Every statistic's difference over t for every comparison; C4's B, V and S; which family (B, V, S, Y) separates each
control; N1's summaries (no generator side exists); a census-form draw set of G1 (K = 1000 a year, 60 draws), with
each year's mean count over draws against the expected share (reported with its binomial spread); the year-17 values
of N1 and N2; the time taken.

## 9. The report's first lines

The driver writes `report.txt` and `report.json` under the test's scratch directory, the first lines being the
paragraph "What M9 does not show, first" above, followed by: the comparisons' outcomes against section 8.3; any
expectation missed, first; then the tables.

## 10. Points M9's text leaves open, decided

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | Where the lines go and how a block is routed | A sexed world, by its `sexes` line; everything else to `lang_m6` unchanged (2.1) | Earlier sources keep reader and digest; no earlier block has the word |
| 2 | What "sexes" is | Two sexes 1:1, independent of state, random mating; only transmission depends on sex (2.2) | The generator's mechanism (mech.py docstring); a sex ratio is idle under these rules, so no line states one |
| 3 | What "parent-of-origin transmission" is | A weight per sex and unit kind in a sequential draw without replacement (2.4) | The generator's `wm`, `wf` and `draw_dist`; imprinted expression is not stated (5.4) |
| 4 | Which instances are compared | `draw_instance` at seeds 9101 and 9102, start rounded to 1/1000; not X005's 501 and 502 | The bench's answer key is not brought in and nothing a proposer or reader sees may be derived from it (4.1) |
| 5 | What "unequal numbers" is | `transmit` lines, a + b = n, zeros allowed | gen.py lines 33 to 34; a zero gives uniparental units (H1) |
| 6 | What "a factor carried by the egg" is | A factor with states, passed only by the mother, set by her state of it or her whole state; it may change kind and survival through the states | Not in the generator: it is the bench proposers' commonest rival (5.2), which M10's proposers may state; the whole-state key lets a mother's units set her eggs (a maternal effect) |
| 7 | What "a yearly series" is | A world line `years n` (one generation a year, counted at hatching), the series being expected shares; the record's form is in the design | The generator's `history` and section 3 of its records; the census form is built for M10's choice |
| 8 | Survival in a sexed world | A chance per state in [0, 1] | Records count survivors of marked young; by state, so that an egg factor can cost survival; the generator's is by kind, written as equal chances within a kind |
| 9 | Defaults | An unstated weight is 1; a mother no `egg-pass` key names passes her own state of F; neither is filled into the content | L2's precedent for `pass` ("the runner's rule"); the content keeps what was stated |
| 10 | L4's `pass` in a sexed world | Refused | Two ways of stating one transmission would give one mechanism two forms; the relation w = s/(1 − s) is stated (2.6) |
| 11 | Unit names | One letter | A genotype is written by concatenation, as L2 writes `Aa`; longer names make it ambiguous |
| 12 | What a record is | The design of 3.1 as an input; the visible record only, no hidden state | A design is a choice about recording, not mechanism; a describer could not keep states |
| 13 | Census years | Built, compared with nothing of the generator's | The README names noise-free years as the bench's softness; M10 files the treatment |
| 14 | Draws and machine independence | `Random(seed).random()` only, exact categorical draws; binary64 series in a fixed order | 3.3 |
| 15 | Which summaries | B, V, S, Y (6.1) | The three sections of the generator's records, and V for how parents are drawn |
| 16 | The tolerance | 4 · σ_g · √(2/N), σ_g from the generator's law (B, S) or 4000 generator draws (V); Y 1e-12 **(the specification's own)** | 6.3 |
| 17 | How many draws; "each" | 60 per side per comparison; each world compared and each side | 6.2 |
| 18 | Lines naming states when no state is known | Not checked; the block is refused by the code that emptied the slot and `missing_line` | Otherwise one fault gives a refusal per state line, and the codes would depend on the fault's position |
| 19 | Who writes the worlds and the inputs | 4.4, 5.2, 7.1 | M3 B4; theory 4.3 |
| 20 | A law check beside the statistical one | Asserted (6.5) | The draws' comparison has limited power (C4) |
| 21 | Where the generator writes | A scratch directory, by setting `gen.HERE` for the call | Nothing writes into the fixtures or the build sessions' workspace |
| 22 | Record kinds | `draw`, `comparison`, four input roles; replay of draws by M3's runner branch (decision 2) | A draw has no claim or verdict |

## 11. Choices that are the owner's

| Theory 9 item | The choice here | Where |
|---|---|---|
| 2: admission | every world here is a model's conjecture, unadmitted; nothing admits | 4.4, 5.2 |
| 12: a world where targets are observed, and the tolerance (C010) | the tolerance of 6.3 **(the specification's own)**; records drawn here are a world's, not observations | 6.3 |
| 9: what a proposer is shown (bears on M10) | nothing: M9 shows no proposer anything; it renders records in the form proposers were shown | 3.5 |

## 12. What M9's text cannot have built as written, and what is done instead

- **"Match the generator's"**: the generator's records on file are of X005's hidden instances, whose parameters are
  the answer key, not brought in. M9 compares with records the generator's own code draws at instances it drew at
  other seeds (4.1), and at the parameters of N2, which it did not draw.
- **"Within a tolerance filed first"**: both sides are random, so a tolerance is a rule with a spread, and a match is
  a statement at a stated chance of error, not a proof that the world is the generator's mechanism (C4 at 60 draws;
  C1 and C2 on the years alone). The law check (6.5) is added for that reason.
- **"World lines the bench's kind of mechanism needs"**: of the five things M9 names, a factor carried by the egg is
  not in the generator, and a yearly series is a part of the records more than of the mechanism. The first is built
  as the proposers' kind of part (5.2); the second as a world line for the census plus a design input for the record.
- **"L1 lacks"**: L1's successors L2 to L4 lack them too; the lines are added to L4 (L5).

## 13. What this specification does not settle, and what cuts against it

- Every world was written by an answer holder; the family's edges (one locus, at most one egg factor, nothing
  sex-dependent but transmission) were set by an agent that knew which parts the bench's mechanism and its rivals
  have. A mechanism outside the family (5.4) cannot be the sealed problem of M10, and a proposer's account outside it
  cannot be drawn from; the family therefore shapes what M10 can measure (C009, C018 in another form).
- The tolerance's 4 and N = 60 are this file's; a different choice moves C4 across the line. What a tolerance on
  real records should be (C010) is not answered.
- The yearly series in the `expected` form is noise-free, as the generator's is, and dominated the bench's fits
  (about 99% of every total, evidence section 3); M9 compares it exactly and leaves its treatment to M10.
- Rounding the start to 1/1000 changes the generator's instance; the comparison is at the rounded values on both
  sides, so it does not hide a difference, but G1 and G2 are not exactly what `draw_instance` returned.
- `random.choices` on the generator side is not promised stable across Python versions; a generator-side replay on
  another version may differ while the world side cannot.
- Whether a statistical match between two worlds' draws is the right relation for M10's retention, or only a fit, is
  not settled here (evidence: "on the bench retention was by fit", section 7).
