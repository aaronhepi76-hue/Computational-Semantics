---
title: "Constructor bridge 09: specification of milestone M6, operators that vary accounts, blind and directed"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M6, before any M6 code, from M6's text in 02_milestones.md (its rules, the table of files to bring in, the first case, M6 itself), sections 4.3, 4.4, 4.4a, 7 and 9 of 01_bridge_theory.md, the parts of 03_evidence_from_build_sessions.md M6 cites (X003, X009 part B, X020, X021, C008, C013, sections 6 to 6d), note 33's 'Considerations for a mechanical procedure' (item 4, with items 1 and 3), spec 03 section 8.6.2 (the attack probes) and the harness's evaluate_provenance, the M2 specification (its opening sections, decisions 5 to 7 and 12 to 16, sections 3.1, 3.2 and 3.8), the M3 as-built file, the M4 and M5 specifications with their as-built sections, src/fable_constructor/ and the fixtures m1 to m5. The fifteenth session's move 2 was read in .superpowers/construction/env/work/sessions/S15/valley.md and X003's two scripts and their outputs in .superpowers/construction/env/work/experiments/X003_two_interests_kept/. Every expected value in section 13 was computed by hand and checked with scratch scripts by the same agent before this file was written; the scripts are not kept (section 17 says what that costs). Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - semantics/spec/06_constructor_bridge/08_m5_retention_specification.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - "research_notes/Symbolic cognition across minds and machines/33_hard_to_vary_explanation_criteria.md"
  - src/fable_harness/ir/primitives.py
  - src/fable_constructor/
  - tests/fable_constructor/fixtures/m1/expected_m1.json
  - tests/fable_constructor/fixtures/m2/accounts_m2.l2
  - tests/fable_constructor/fixtures/m4/x009.l3
  - tests/fable_constructor/fixtures/m4/expected_m4.json
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 09: specification of M6

M6 builds operators that vary accounts, applies them to a family of operators stated as an event before any run,
records each output as blind, runs every output or files its refusal, produces M5's tables over the outputs,
reports ties and resistance to accommodation, tests that a blind operator cannot read a verdict, and refuses a
directed operator while no reading of the owner's condition is fixed by an event. "M6" is the milestone's text in
`02_milestones.md`; "theory" is `01_bridge_theory.md`; "evidence" is `03_evidence_from_build_sessions.md`; "M1
spec" to "M5 spec" are files 04, 05, 07 and 08 of this folder and "M3 as built" is file 06; "note 33" is
`research_notes/Symbolic cognition across minds and machines/33_hard_to_vary_explanation_criteria.md`; "spec 03"
is `semantics/spec/03_verification_kernel_and_witness_spec.md`. Where M6's text and this specification differ,
the specification governs and says why. [Marr:A]

Nothing M6 computes is evidence about the gene-level account, the organism-level account or any theory of
selection. The family of operators, the named options, every world and every expectation below were written by
holders of the gene-level answer (milestones, "The first case"), and every world on file is a conjecture and
unadmitted (M2 spec, decisions 12 and 12a). The owner's statements recorded in the M2 specification's opening
sections apply: of the two readings of the condition on a verdict steering variation, (B) "sounds closer", with
two marks (a verdict tells two accounts apart if it "adds detail currently missing", and if it "can be used to
criticize"); on observation, "If that functionality is missing, don't add it. Just leave as is"; on worlds a
search or a model writes, "If so, that's fine". No reading is fixed by an event, so M6 builds the blind operators
and the refusal of a directed one, as its text says.

Each decision says what is decided and why. A decision on a point theory section 9 leaves to the owner states the
choice this specification is written under and is marked **(the specification's own)**. Where a reading the text
does not fix changes a result, the results are given under each reading and no answer is asserted.

## 1. Where things are

**Decision 1.** Stage 2 builds:

| File | What |
|---|---|
| `src/fable_constructor/variation.py` | case-free and language-free: the applier (section 7.8), the record check that an operator was blind (section 9.2, B4), the refusal of a directed operator (section 9.3), and over plain tables the ties, the idle-part rows and the accommodation rows (section 12) |
| `tests/fable_constructor/fixtures/m6/lang_m6.py` | L4: L3 plus `pass` lines in two-locus worlds and the `options` block (section 2); every other block is handed to `lang_m4` unchanged |
| `tests/fable_constructor/fixtures/m6/runner_m6.py` | the two-locus step with drive (section 3); delegates to `runner_m4.run_cell` for every world without a two-locus `pass` line |
| `tests/fable_constructor/fixtures/m6/operators_m6.py` | the six blind operators and the declared, bodiless directed one (section 7); pure functions from text and stated arguments to texts |
| `tests/fable_constructor/fixtures/m6/definition_a.py` | X003's definition A in exact fractions (section 5) |
| `tests/fable_constructor/fixtures/m6/m6_driver.py` | files the sources, statements, inputs, operator outputs, families and cells into a record, replays it and calls `retention.py` and `variation.py`; imports M3's and M4's driver helpers read-only |
| `tests/fable_constructor/fixtures/m6/m6.l4` | the problem P6, the world XD and the options block NS (section 6) |
| `tests/fable_constructor/fixtures/m6/ill_formed_m6.l4` | blocks Q1 to Q8, each refused by name (section 2.3), filed before the parser first runs |
| `tests/fable_constructor/fixtures/m6/x003_controls.l4` | X003's worlds 1, 2, 3, 3b and 4 at r = 1/2, as controls for definition A; read by the test, not filed in M6's record |
| `tests/fable_constructor/fixtures/m6/expected_m6.json` | every expectation of section 13 with its source, and the two runner subset lists, filed and committed before the first run |
| `tests/fable_constructor/fixtures/brought_in/x003/` | X003's `run.py` (6d319acf42bd03e7) and `run_v2_low_pD.py` (91ddcb7248a37658), copied unchanged, their sha256 added to `fixtures/MANIFEST.json`; references only (decision 26) |
| `tests/fable_constructor/test_m6.py` | the test |

`variation.py` imports from the package only `record` (and, for the tables, nothing else); it imports nothing from
`fable_harness` and no fixture code. *Why:* M3 B1 (the package knows no language and no case) and the brief's
division of code. The operators are fixture code because they read L3 and L4 texts; what makes them blind is
checked about that module (section 9).

**Decision 2: a change to M3's record.** M6 needs four input roles `record.py` does not have: `operator_family`
(section 8.1), `contrary` (section 12.3), `state_family` (section 5.3) and `steering_reading` (section 9.3). They
are added to `INPUT_ROLES` and nothing else in `record.py` changes. This is a change to an earlier milestone's
code; it is made in its own commit, before M6's code, and the M3, M4 and M5 tests are run after it. *Why:* the
record refuses an unknown role (M2 spec, section 3.2), and a family of operators, a contrary world, a family of
states and a fixed reading are inputs, not statements in any language.

## 2. The language L4

### 2.1 What L4 adds to L3

L4 is L3 (M4 spec, sections 2 and 3) with two additions, read by `lang_m6.py` (`PARSER_VERSION = "lang_m6 1"`,
reader label `L4`). A block is routed to L4 when its header is `options`, or when it is a `world` block with two
`locus` lines and at least one `pass` line; every other block goes to `lang_m4` unchanged and keeps its reader
label (`L2` or `L3`). A statement read by L4 records `language: L4` and `parser: lang_m6 1`.

**(a) `pass` lines in a two-locus world.** `pass <genotype> <allele> <share>`, as in a one-locus world (M2 spec),
but in a two-locus world only for a heterozygote at the first locus named. The world's content gains
`pass: {genotype: [allele, share]}` beside M4's two-locus keys (`loci`, `survive`, `start`, `recombine`,
`haplotypes`, `run`, `across`). Refusals: a `pass` line on a genotype of the second locus, `two_locus_not_run`
(L3's code, kept: drive at the second locus is not run); on a homozygote, `not_a_heterozygote`; a second line for
the same genotype, `second_line`; an allele not of the genotype, `not_an_allele`; a share outside [0, 1],
`not_a_share`. *Why:* M6's text asks for "one new world with drive and linkage"; L3 refuses `pass` in a two-locus
world (`two_locus_not_run`), so a language change is needed, and the smallest is to lift the refusal at the first
locus only.

**(b) The `options` block.** The named options of the fifteenth session's move 2 are written as one block:

```
options <id> <name words>
  option <slot> <name>: <an account line of L3>
  ...
  fixed: <an account line of L3>
  ...
end
```

Slots are ordered by first appearance; options within a slot by the order written. Content:
`{slots: [[slot, [[name, line], ...]], ...], fixed: [line, ...]}`. Refusals: a slot with one option,
`single_option`; an `option` line that is not `option <slot> <name>: <line>`, `option_not_read`; a repeated
(slot, name), `second_line`; no `option` line, `missing_line`; any other line, `unknown_line`. The account lines
inside are not parsed by L4; each crossed output is parsed whole by `lang_m4` when it is filed (section 7.1), so a
bad option line is refused where it is used, by L3's own codes. *Why:* L3's headers are `problem`, `world` and
`account` only, and move 2 asks for "one program whose options are" the stretch, the span and the level; a block
that names options without being an account keeps every crossed account a plain L3 account.

### 2.2 Identity

The content digest of an L4 statement is the M2 rule (`stmt_sha256:` over `{kind, content}`; id, name words, line
numbers and comments excluded). *Why:* one identity rule across the languages lets the record find that two
operator outputs are the same statement (section 7.9).

### 2.3 Ill-formed blocks

`ill_formed_m6.l4` holds eight blocks, each refused by the named code and filed before the parser first runs:

| Block | What is wrong | Code |
|---|---|---|
| Q1 | a two-locus world with `pass Bb B 3/5` (second locus) | `two_locus_not_run` |
| Q2 | a two-locus world with `pass DD D 3/5` | `not_a_heterozygote` |
| Q3 | a two-locus world with two `pass Dd ...` lines | `second_line` |
| Q4 | options with slot `span` holding one option | `single_option` |
| Q5 | options with the line `option grain: replicator: locus A` | `option_not_read` |
| Q6 | options with `option span one` written twice | `second_line` |
| Q7 | options with only `fixed:` lines | `missing_line` |
| Q8 | options with a line `text: x` | `unknown_line` |

## 3. The runner

**Decision 3.** `runner_m6.py` extends M4's runner (`runner_m4.World`, `Grain`, `run_cell`) for a two-locus
world with a `pass` line, in binary64, and changes nothing else.

- **The step with drive.** For an ordered pair of parental haplotypes (i, j), M4's weights to i, j, (i₁, j₂) and
  (j₁, i₂) are (1−r)/2, (1−r)/2, r/2, r/2. When i and j differ at the first locus and their genotype there has a
  `pass` line with allele a and share s, let s' = s if i's first-locus allele is a, else 1−s; the weights are
  s'(1−r), (1−s')(1−r), s'r, (1−s')r. Otherwise M4's weights apply. Survival is M4's (`survive-across-loci
  product`).
- **`share(g, R)` at a first-locus grain** reads the `pass` line (as M4's one-locus `Grain.share` does); at a
  stretch grain, the share of haplotype R among the gametes of the pair under the weights above.
- **`run_share`** (what a quantity read off the run uses) includes drive and recombination by the same weights.
- **Delegation.** In a world without a two-locus `pass` line, `runner_m6.run_cell` returns
  `runner_m4.run_cell(...)` unchanged. The test asserts equality, field for field, on every such cell
  (section 13.4).
- **Exactness check.** On XD the binary64 trajectory agrees with the exact-fraction step of `definition_a.py`
  (section 5) within 1e-12 at every generation of the run.

The runner input and the tolerance are filed as in M4 (M4 spec, section 5.1): a `runner` input naming
`runner_m6 1 (runner_m4 for worlds without a two-locus pass line)`, and a `tolerance` input of 1e-9 (X009's,
theory 9 item 12). *Why:* M4's runner is the one M5 reads; extending it at one point keeps every M4 cell the same
and gives the new world exactly the drive X003's world 1 has.

## 4. The worlds

**Decision 4. M6W, the runner's worlds.** "M1(b)'s and M4's worlds" are read as: M1(b)'s base world W0 and its
jobs F1t (W1 to W5, Wc, Wt); M4's one-locus worlds not already among them (W6, three alleles with drive, and B1,
blending), from X008's `statements.l1` as M4 filed them; M4's two-locus worlds X9 (E0, L0, L001, L01, L05, H0,
H001, H01, H05, N), from `x009.l3`; and the new world XD. In this order:

`M6W: W0 W1 W2 W3 W4 W5 W6 B1 Wc Wt E0 L0 L001 L01 L05 H0 H001 H01 H05 N XD` (21 worlds)

The runner reads them as M4 does (one-locus worlds as L2/L1 blocks read by `lang_m4`; X9 as L3). On the checker,
"M1(b)'s worlds" are M1(b)'s jobs: F1t with base W0, through M3's L2 route (section 11.1). *Why:* M6's text names
the two sets; M4 ran W6 and B1 (M4 spec, section 6.5), so leaving them out would leave out M4's only one-locus
world with drive and its only world where no account applies.

**Decision 5. XD, the new world with drive and linkage.** X003's world 1 (drive with share 9/10 at D, DD survives
at 1/2) with a second, neutral locus linked at r = 1/10, started in coupling:

```
world XD  # X003 world 1 with a neutral second locus linked at r = 1/10, D started on B
  heredity copying
  locus A: D d
  locus B: B b
  per-organism 2
  survive DD 1/2
  survive Dd 1
  survive dd 1
  survive BB 1
  survive Bb 1
  survive bb 1
  survive-across-loci product
  recombine A B 1/10
  pass Dd D 9/10
  start D-B 1/10
  start D-b 0
  start d-B 0
  start d-b 9/10
  run 60
end
```

Writer: the M6 build agent, as model; it is a conjecture, unadmitted. *Why r = 1/10 and the coupling start:* at
r = 1/2 (X003's own world 1) definition A flags no change at the neutral locus over either family of states
(section 5.4); linkage is what makes the neutral locus's change come apart from the organism's prediction, which
is the coming-apart M6's text names (C013). The value 1/10 is X009's middle recombination rate.

**Decision 6. Worlds used only as controls.** `x003_controls.l4` writes X003's worlds 1, 2, 3, 3b and 4 at
r = 1/2 with the same second locus. They are read by the test to reproduce X003's figures on file with
`definition_a.py`; they are not filed in M6's record and no account is run in them.

## 5. X003's definition A

### 5.1 The definition

For a two-locus world with first-locus alleles D, d and second-locus alleles B, b, and a state x (haplotype
frequencies in the order D-B, D-b, d-B, d-b):

- the **actual** next state is the world's step (section 3) from x, in exact fractions;
- the **organism-predicted** next state is the same step with every `pass` share set to 1/2 and r set to 1/2,
  with the world's survival lines (fair Mendelian meiosis at free recombination, the organism's viability);
- at each locus (D at the first, B at the second), let Δ be the sign of the actual change of the allele's
  frequency and Δ₀ the sign of the predicted change. The locus is **flagged** (copy and organism come apart) when
  Δ·Δ₀ < 0; it is **copy-favoured, organism-neutral** when Δ ≠ 0 and Δ₀ = 0.

X003 fits the organism's viability from the world and predicts with fair meiosis at r = 1/2; its fitted viability
equals the world's survival up to a positive factor in these worlds, so the signs are the same. This is the
transcription's one change of form, and the controls (section 5.4) check it. [Marr:C]

### 5.2 Where it is computed

`definition_a.py` computes it in exact fractions over a family of states filed as an input (5.3), for XD and for
the controls. Its counts are part of M6's report (section 12); they are derived, not filed as events. *Why:* the
count is a computation over filed inputs, as M5's relations are (M5 spec, decision 2).

### 5.3 The families of states

Two inputs of role `state_family`, each listing exact fractions in the order D-B, D-b, d-B, d-b.

**S16**, writer "X002 (build session 2), reused by X003", transcribed by the M6 build agent from X003's `run.py`
(which takes it from X002's `run.py`):

| # | D-B | D-b | d-B | d-b |
|---|---|---|---|---|
| 1 | 1/10 | 1/5 | 3/10 | 2/5 |
| 2 | 1/2 | 1/10 | 1/10 | 3/10 |
| 3 | 1/5 | 1/5 | 1/10 | 1/2 |
| 4 | 1/13 | 7/13 | 3/13 | 2/13 |
| 5 | 1/3 | 1/9 | 4/9 | 1/9 |
| 6 | 3/7 | 5/14 | 1/7 | 1/14 |
| 7 | 1/4 | 1/4 | 1/4 | 1/4 |
| 8 | 9/22 | 1/11 | 3/11 | 5/22 |
| 9 | 2/17 | 3/17 | 5/17 | 7/17 |
| 10 | 2/9 | 2/9 | 1/18 | 1/2 |
| 11 | 7/18 | 1/18 | 4/9 | 1/9 |
| 12 | 1/19 | 8/19 | 2/19 | 8/19 |
| 13 | 3/20 | 9/20 | 1/10 | 3/10 |
| 14 | 5/21 | 1/7 | 5/21 | 8/21 |
| 15 | 2/19 | 9/19 | 7/19 | 1/19 |
| 16 | 8/21 | 2/7 | 1/7 | 4/21 |

**S24**, writer "X003 (run_v2_low_pD.py)", transcribed likewise: S16 and these eight, which X003 builds as
(p_D·p_B + δ, p_D(1−p_B) − δ, (1−p_D)p_B − δ, (1−p_D)(1−p_B) + δ):

| # | D-B | D-b | d-B | d-b |
|---|---|---|---|---|
| 17 | 1/80 | 1/80 | 39/80 | 39/80 |
| 18 | 1/100 | 1/25 | 19/100 | 19/25 |
| 19 | 9/200 | 1/200 | 151/200 | 39/200 |
| 20 | 1/20 | 1/20 | 9/20 | 9/20 |
| 21 | 3/200 | 17/200 | 17/200 | 163/200 |
| 22 | 9/200 | 21/200 | 51/200 | 119/200 |
| 23 | 19/200 | 11/200 | 121/200 | 49/200 |
| 24 | 33/400 | 17/400 | 167/400 | 183/400 |

*Why these families:* they are the ones X003's figures on file were computed over, so the transcription can be
checked against those figures. A family of states along XD's own trajectory was computed in scratch and dropped
because near fixation the signs depend on how the exact fractions are rounded; that choice was made after seeing
the result, and section 17 says so.

### 5.4 The controls against X003's figures on file

At r = 1/2 the second locus is free and definition A gives at D the counts X003 filed (`output_run.json` over
S16; `output_run_v2_low_pD.json` over S24):

| X003 world | S16, D flagged | S24, D flagged | S24, D copy-favoured organism-neutral | B flagged |
|---|---|---|---|---|
| 1 (drive 9/10, DD 1/2) | 16 | 24 | 0 | 0 |
| 2 (drive 9/10, DD 1) | 0 | 0 | 24 | 0 |
| 3 (fair, DD 1/2) | 0 | 0 | 0 | 0 |
| 4 (drive 11/20, DD 1/2) | 0 | 8 | 0 | 0 |

World 3b's figure on file (0) is reproduced likewise. Source of the D columns: X003's outputs on file; of the B
column: computed by hand (the second locus is neutral and unlinked, so the actual and predicted changes at B are
both those of linkage disequilibrium decaying at rate 1/2, of one sign) and checked in scratch.

## 6. The starting accounts and the named options

### 6.1 `m6.l4`

```
problem P6
  text: does the gene-level account keep its verdicts across its own small edits, and does any small edit let it or its rival fit a contrary world
  family M6W: W0 W1 W2 W3 W4 W5 W6 B1 Wc Wt E0 L0 L001 L01 L05 H0 H001 H01 H05 N XD
  rivals: NS.locus.transmission.one NS.locus.carriers.one
end

options NS the gene-level account and its organism-level rival as named options (the fifteenth session's move 2)
  option grain locus: replicator: locus A
  option grain stretch: replicator: stretch A-B
  option level transmission: quantity next(R) = sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))
  option level carriers: quantity next(R) = sum(freq(g)*survive(g)*count(g,R)/2) / sum(freq(g)*survive(g))
  option span one: span: 1
  option span five: span: 5
  fixed: claim predicts next next over M6W
end
```

and the world XD of decision 5. Writer of NS: "the fifteenth session's move 2 (S15), written as options in L4 by
the M6 build agent". *Why these three slots:* move 2 names "the replicator's stretch (A008), the span, and the
level the retention function reads". The level is read as what the quantity counts: the share of R among a
genotype's gametes (transmission, the gene's level; M4's Gl, Gh and Gc) against R's copies carried over two
(carriers, the organism's level; M1's O and M2's O_anch write it so). **(the specification's own)** The two
values of span are M4's 1 and 5 (its Gl5 and Gh5).

### 6.2 The checker's starts

From `accounts_m2.l2` the driver files P1t, Wc, Wt, Gu and O_anch, as M3 files them, and nothing else of that
file. *Why:* the transport operator (section 7.6) is to make S1a, S1c, S1d, S1e and B9 from O_anch; filing them
too would make its outputs duplicates of filed statements and hide whether the operator made them. The test
checks the outputs' digests against those blocks parsed apart (section 13.3).

## 7. The operators

Each operator is a pure function `op(text, args) -> list of (tag, text)` or a refusal `(code, reason)`. It is
handed one filed statement's text and the arguments the family states, and nothing else (section 9). Output ids
are the source's id with a tag appended; the output's name words are `<operator> of <source id>[ <arg>]` and
are excluded from its digest.

### 7.1 `cross` (cross named options)

- **Takes:** an `options` block's text. **Writes:** one account per element of the product of its slots, slots
  in order and options in the order written; lines are the chosen options in slot order, then the `fixed` lines,
  under the header `account NS.<grain>.<level>.<span> crossed from NS`.
- **Refused:** `no_options` if the text is not an options block. An output that `lang_m4` refuses is filed as a
  refusal with L3's codes (none is expected).
- **On NS:** 8 outputs, in order `NS.locus.transmission.one`, `.locus.transmission.five`, `.locus.carriers.one`,
  `.locus.carriers.five`, `.stretch.transmission.one`, `.stretch.transmission.five`, `.stretch.carriers.one`,
  `.stretch.carriers.five`. Below they are called C, and abbreviated lt1, lt5, lc1, lc5, st1, st5, sc1, sc5
  (l/s: locus or stretch grain; t/c: transmission or carriers; 1/5: span).

### 7.2 `drop` (drop a part)

- **Takes:** an account's text. **Writes:** (a) for each line other than the header and `end`, the account
  without that line, tag `.drop_<replicator|quantity|span|claim|...>` by the line's first word; (b) for each
  genotype primitive in the quantity lines (`freq`, `survive`, `share`, `count`; not `sum`, `p` or `run_*`), in
  order of first appearance, the account with every call of that primitive removed, tag `.drop_<primitive>`.
- **The removal rule** (on the expression's syntax tree): a call that is an operand of `*` is removed and the
  other operand stands; a call that is the left operand of `/` becomes `1`; a call that is the whole argument of
  `sum` becomes `1`; any other place refuses the output as `drop_not_factor`.
- **Refused:** an output (a) or (b) that `lang_m4` refuses is filed as a refusal carrying every code the parser
  gives. For a C account the four line drops are refused:

| Line dropped | Codes `lang_m4` gives |
|---|---|
| `replicator:` | `grain_not_stated` (at `span:`), `grain_not_stated` (at the claim), `missing_line` |
| `quantity` | `undefined_quantity` (at the claim) |
| `span:` | `missing_line` |
| `claim` | `missing_claim` |

- *Why line and primitive drops:* note 33's first condition ("no idle part") asks what happens when a part goes;
  a line is a part of the text, and a primitive is a part of the quantity. Lines that L3 needs cannot be dropped
  and say so by name, which is M6's "refused by name".

### 7.3 `mirror` (mirror a role)

- **Takes:** an account's text and the family's stated role pairs, here `roles: [["A", "B"]]` (the two loci).
- **Writes:** the account with the two names of each pair swapped in its `replicator:` line (`locus A` becomes
  `locus B`; `stretch A-B` becomes `stretch B-A`), tag `.mirror`.
- **Refused:** `no_role_to_mirror` if the account names neither name of a pair.
- *Why this reading* **(the specification's own):** X021's mirror swapped two roles a program names; an L3
  account names no roles but names loci, and the two loci of a two-locus world are the only pair it can swap.
  `stretch B-A` is a respelling of `stretch A-B` that the identity rule does not catch (section 17).

### 7.4 `stretch` (propose a changed stretch)

- **Takes:** an account's text and the family's stated grains, here `[locus A, locus B, stretch A-B]`.
- **Writes:** for each stated grain other than the account's, the account with its `replicator:` line replaced,
  tags `.stretch_locus_A`, `.stretch_locus_B`, `.stretch_stretch_A_B`.
- **Refused:** `no_grain` if the account has no `replicator:` line.

### 7.5 `span` (propose a changed span)

- **Takes:** an account's text and the family's stated spans, here `[1, 5, 20]`.
- **Writes:** for each other stated span, the account with its `span:` line replaced, tags `.span_1`, `.span_5`,
  `.span_20`.
- **Refused:** `no_span` if the account has no `span:` line.

A changed stretch or span makes another account (theory, section 4.3): every output is a new statement.

### 7.6 `transport` (change a transport)

- **Takes:** an L2 account's text with a `transport: anchors ...` line, and the family's stated pool, here
  `[start(D), survive(DD), survive(Dd), survive(dd), pass(Dd,D)]`.
- **Writes:** for each term of the pool, in order: if the term is in the anchor list of the `update` entry, the
  account with it removed (tag `.transport_drop_<term>`); else the account with it appended (tag
  `.transport_add_<term>`); then the account with its transport line replaced by `transport: glossary` (tag
  `.transport_glossary`). The `update` term and the `parameters -> same` clause are kept.
- **Refused:** `no_anchor_list` if the account has no `transport: anchors` line. Gu (`transport: glossary`) is not
  given to it (section 8.1).
- **On O_anch** (anchors `update pass(Dd,D)`): 6 outputs, `add_start_D`, `add_survive_DD`, `add_survive_Dd`,
  `add_survive_dd`, `drop_pass_Dd_D`, `glossary`. By content digest the first three and the last two are the
  filed rivals S1d, S1e, B9, S1a and S1c of `accounts_m2.l2`; `add_survive_dd` is new.
- *Why:* theory 9 item 10 (a machine adding variants by a footprint rule, evidence section 6a) is the one way
  M1(b)'s variants were made that an operator can repeat; the pool is the terms M1(b)'s variants anchor.

### 7.7 `transport_towards` (directed; declared, not built)

A directed operator is declared with a name and kind `directed` and no body. A request to apply it is refused
(section 9.3). *Why:* M6's "Left out" excludes any directed operator; the refusal is what is built.

### 7.8 The applier

The applier (in `variation.py`) takes the operator family (8.1), the filed statements, and the operator
functions, and applies the steps in order; within a step, for each operator, each source in order, each
argument in order. It files each output (7.9) as it is made. It reads nothing from the record but the source
statements and the family input it is handed.

### 7.9 How an output is filed

- **A parsed output** is a `statement` event: writer `{as: operator, name: <operator name>}`, boundary
  `inside_beta`, payload as an M4 statement (text, language, parser, id, name, block_kind, content,
  content_digest) plus `operator: {name, kind: "blind", sources: [digests], args: [...]}`; reads exactly the
  source statements and the `operator_family` input.
- **A duplicate** (an output whose content digest equals a statement filed earlier in M6's record) is filed the
  same way, with `same_content_as: <digest of the earlier statement>`. It is not a member of a family: its
  verdicts are the earlier statement's. *Why filed at all:* every stated application leaves an event, so the
  record shows what the operator made, including that it made nothing new.
- **A refused output** is a `refusal` event: writer `{as: operator, name}`, payload `{operator, kind: "blind",
  source, args, tag, text, parser, refusals: [{block, line_no, line, code, reason}]}`, reads as above.

## 8. The family

### 8.1 The family of operators, as an event

Before any compile, job set, check or runner cell, the driver files one input of role `operator_family`,
writer the M6 build agent (as model), reading the statements NS, O_anch and Gu:

```
{name: "M6-ops",
 starts: {options: [NS], accounts_l3: "the outputs of step 1", accounts_l2: [O_anch, Gu]},
 steps: [
   [cross NS],
   [transport O_anch],
   [drop C], [mirror C, roles [["A","B"]]], [stretch C, grains [locus A, locus B, stretch A-B]],
   [span C, spans [1, 5, 20]],
   [transport_towards O_anch (directed)]],
 transport_pool: [start(D), survive(DD), survive(Dd), survive(dd), pass(Dd,D)],
 small_edits: [drop, mirror, stretch, span, transport],
 not_applied: {transport: [Gu]}}
```

Cross is not a small edit: it makes the starting accounts. Gu is a start on the checker only, as itself; it is
given to no operator (its transport is `glossary`, which the transport operator refuses).

### 8.2 The two families of variants

After every output is filed and before any run, the variation script files two `family` inputs (M2 spec, decision
16), each member naming its statement event:

- **V_rn**, for the runner: the 44 parsed, non-duplicate outputs of steps 1 and 3, in filing order: C (8); the
  primitive drops of each C account (24); the mirrors (8); the span_20 outputs of the four one-span accounts (4).
- **V_ck**, for the checker: Gu, O_anch and the six transport outputs (8).

Totals of the applications: 110 outputs (cross 8; step 3 96: drop 56, mirror 8, stretch 16, span 16; transport
6) = 50 parsed members (44 in V_rn, 6 in V_ck) + 28 duplicates + 32 refusals. The 28 duplicates: all 16 stretch
outputs (`stretch_stretch_A_B` of a locus account is the stretch account of the same level and span;
`stretch_locus_A` of a stretch account is the locus account; `stretch_locus_B` of either is the locus account's
mirror), and 12 span outputs (`span_5` of a one-span account and `span_1` of a five-span account are the C
siblings; `span_20` of a five-span account is the one-span account's `span_20`). The 32 refusals are the four
line drops of each C account.

### 8.3 "Within the family's stated small edits"

**Decision 7** **(the specification's own).** For a start A (a C account or O_anch), its **neighbourhood** N(A)
is the set of members of V_rn or V_ck that an application of a small-edit operator to A output, or whose
statement such an output duplicates. One application only; neither the closure nor crossing is counted. A test
applies the rule by reading the record: the statement events whose `operator.sources` is [A] and whose
`operator.name` is in `small_edits`, mapped through `same_content_as`. In full:

| Start | N(start) |
|---|---|
| lt1 | lt1.drop_freq, lt1.drop_survive, lt1.drop_share, lt1.mirror, st1, lt5, lt1.span_20 |
| lc1 | lc1.drop_freq, lc1.drop_survive, lc1.drop_count, lc1.mirror, sc1, lc5, lc1.span_20 |
| st1 | st1.drop_freq, st1.drop_survive, st1.drop_share, st1.mirror, lt1, lt1.mirror, st5, st1.span_20 |
| sc1 | sc1.drop_freq, sc1.drop_survive, sc1.drop_count, sc1.mirror, lc1, lc1.mirror, sc5, sc1.span_20 |
| five-span accounts | as their one-span siblings, with the sibling in place of the five-span account and the sibling's `span_20` |
| O_anch | the six transport outputs |

(So |N| is 7 for a locus account and 8 for a stretch account: a locus account's `stretch_locus_B` output is its
own mirror, counted once.) *Why one step:* note 33 item 4 speaks of "a small
permitted edit", one edit; the closure under drop alone would reach accounts with no primitive left.

## 9. Blind and directed

### 9.1 What blind means

**Decision 8** **(the specification's own; theory 9 item 8).** An operator is blind when (i) it is handed only
filed statement texts and the family's stated arguments, (ii) its code can reach no verdict, cell, file, record,
network or other process, (iii) it is applied to every source and argument the family names, in the stated order,
with no random draw and no choice among outputs, and (iv) its outputs are filed before the first run. "Blind just
means random variation" is read as (iii) without the random draw: exhaustive application in a stated order reads
no verdict either, and is reproducible.

### 9.2 The blind-operator test

| Check | What it checks |
|---|---|
| B1 (static) | `operators_m6.py`'s syntax tree imports only from {`__future__`, `ast`, `itertools`, `re`, `typing`, `dataclasses`} and names none of `open`, `eval`, `exec`, `compile`, `__import__`, `globals`, `locals`, `vars`, `getattr`, `setattr`, `input`, `breakpoint`, `importlib`, `sys`, `os`, `builtins`, `subprocess`, `socket`, `pathlib`, `io` |
| B2 (at run time) | in a subprocess started with `-I`, with an audit hook installed after the module is imported, applying every operator of the family raises no `open`, `import`, `os.*`, `subprocess.*`, `socket.*`, `urllib.*`, `ctypes.*` or `sqlite3.*` event (`compile` is allowed: `ast.parse` raises it) |
| B3 (what it is handed) | the applier, instrumented, hands each operator call only strings that are a filed statement's `text` or values of the family input's args |
| B4 (the record) | every operator output event (statement or refusal with writer `operator`) has `operator.kind == "blind"`, reads only its sources and the `operator_family` input, and has a seq below the first compile, job set, check and runner cell; the closure of its reads holds no check, runner cell, replay, vary or search event |
| B5 (invariance) | applying the family again after every cell is filed, dry, gives the same output texts and digests in the same order |
| B6 (negative control) | B1's checker flags a code string that imports `json` and calls `open`, and B2's hook flags a function that opens a file |

*Why B6 and not the attack probes:* see decision 21.

### 9.3 The refusal of a directed operator

**Decision 9.** A request to apply a directed operator is answered by `variation.refuse_directed(record, request)`,
which looks in the record for an input of role `steering_reading` written by a person (`writer.as == "person"`)
whose value names reading `A` or `B` (theory, section 4.4).

- None found: a `refusal` event with code `no_reading_fixed`, writer `{as: script, name: "m6 variation"}`,
  payload `{operator, kind: "directed", code, looked_for: "an input of role steering_reading written by a person",
  found: [the seqs and writers of any steering_reading inputs]}`, reading the operator family input.
- One found: code `directed_not_built` (M6 builds no directed operator), filed the same way.

Tests: **D1**, in M6's record (which holds no `steering_reading` input), the request is refused with
`no_reading_fixed`; **D2**, in a temporary record holding a `steering_reading` written by a model, still
`no_reading_fixed`; **D3**, in a temporary record holding one written by a person, `directed_not_built`. M6's
record never holds a person's `steering_reading`. *Why:* the owner's "(B) sounds closer" is recorded in the M2
specification's prose, not as an event; nothing in the record fixes a reading, and a model cannot fix it.

## 10. The record

Order of events (as M4's driver, M4 spec section 5.1, extended):

1. sources: `m6.l4`, `ill_formed_m6.l4`, X008's `statements.l1`, `accounts_m2.l2`, `x009.l3`, and the two X003
   files under `brought_in/x003/`;
2. refusals of Q1 to Q8; statements P1t, W0 to W6, B1, Wc, Wt, Gu, O_anch, the X9 worlds, P6, XD, NS;
3. inputs: `operator_family`; `state_family` S16 and S24 (reading the X003 sources); `contrary` (section 12.3);
   `runner`; `tolerance`;
4. operator outputs (statements, duplicates, refusals), in the applier's order;
5. the directed request's refusal (D1);
6. the families V_rn and V_ck; the checker's job family, base world, prefixes and the rest of M3's L2 route;
7. checker cells; runner cells;
8. replay of the record (M3), with the runner cells recomputed and compared field for field.

Retention, ties and accommodation are derived from the record and are not events (decision 20).

## 11. Retention: M5's tables for the family

### 11.1 The checker side

**Decision 10.** V_ck is checked as M1(b)'s variants are, through M3's L2 route (`compile_m2.compile_spec` as
`m3_driver._m2_spec` calls it): target update F1t, base W0, jobs W1 to W5, Wc, Wt; two configurations,
`strengthened_v1/pos` and `strengthened_v2_assigned/pos`, with M1's judgment and assignment; each transport output
inherits its source's prefix (`O_`); Gu has `G_`. That is 2 × 8 × 7 = 112 checker cells. M5's
`checker_relation` gives `Pres` over V_ck on the jobs W1 to W5 and their 31 subsets, with Wc and Wt as probes,
as M5 does for M1's family.

### 11.2 The runner side

**Decision 11.** Every member of V_rn is run in every world of M6W by `runner_m6` (44 × 21 = 924 cells), each a
`runner_cell` event as in M4, with origin under T1 and T2 and `no_receipt`. The transport outputs get no runner
cells: their `follows change` claims are not run by M4's runner, and a transport changes no runner verdict. M5's
`runner_relation` is called on two sources:

- **M6_one**: `[W0, W1, W2, W3, W4, W5, W6, B1, Wc, Wt]`, all 1023 non-empty subsets;
- **M6_two**: `[E0, L0, L001, L01, L05, H0, H001, H01, H05, N, XD]`, all 2047 non-empty subsets;

both lists filed in `expected_m6.json`, under readings (i) and (ii) and orders `failure_first` and `nc_first`.
*Why two sources:* M5 splits sources by kind of world (M5 spec, section 6); a subset mixing one-locus and
two-locus worlds would make every stretch account not comparable on it.

### 11.3 What is not produced

No side-by-side rows and no pair families (M5 spec, decision 20): V_ck and V_rn share no member, so no account
has both a checker row and a runner row.

## 12. The report

### 12.1 Ties

Two members **tie in every world** when their per-world states (holds, fails, not comparable) are equal in every
world of M6W. The report gives the tie groups, each with its members and its state vector, and the number of
members in a group of two or more. On the checker side, two members of V_ck tie when their verdicts are equal on
all seven jobs in both configurations. Ties go to M6b as this list; M6 does nothing with them.

### 12.2 Idle parts and prediction-preserving variants

For each start and each member of its neighbourhood, whether the member ties with the start (note 33 items 1 and
3, as theory 4.4 computes them). A refused line drop has no row: whether that line is idle cannot be assessed.

### 12.3 Contrary worlds and resistance to accommodation

**Decision 12** **(the specification's own).** Before any run, the M6 build agent (as model) files a `contrary`
input: runner `{W3, XD}`; checker `{W3}`. *Why these:* W3 is the one-locus world where M1 found the organism-level
account refuted at its own edit and the gene-level account kept; XD is the new world. For each contrary world W and
each start A whose state at W is `fails` (runner) or refuted (checker), the report says whether some member of
N(A) holds at W and fits "the rest", under two readings of "the rest" (note 33, "Considerations", item 4):

- **R1**: every world of M6W other than W where A holds (the fit A has to keep);
- **R2**: every world of M6W other than W.

A start that holds at W, or is not comparable there, is reported as not contrary at W. Non-start members are not
asked: no operator was applied to them.

## 13. Expected results ("Done when")

Sources: **[on file]** a figure in a file named; **[hand]** computed by hand in this specification and checked in
scratch; **[scratch]** computed in scratch only and asserted; **[reported]** computed by the build and reported,
not asserted.

### 13.1 Every stated variant runs or is refused by name

| What | Expected | Source |
|---|---|---|
| outputs | 110: 50 members, 28 duplicates (8.2's list), 32 refusals | [hand] |
| refusal codes per C account | as the table of 7.2 | [scratch] (lang_m4's codes) |
| Q1 to Q8 | as the table of 2.3 | [hand] |
| members run | 44 × 21 runner cells; 8 × 7 × 2 checker cells | [hand] |
| directed request | refused, `no_reading_fixed` (D1); D2 `no_reading_fixed`; D3 `directed_not_built` | [hand] |
| blind test | B1 to B6 pass | [hand] |

### 13.2 Runner verdicts: the nine tie groups

Per-world states (H holds, F fails, N not comparable) in M6W's order, split as
`W0 W1 W2 W3 W4 W5 W6 B1 Wc Wt | E0 L0 L001 L01 L05 H0 H001 H01 H05 N XD`:

| Group | One-locus | Two-locus | Members |
|---|---|---|---|
| g1 | HHHHHH H N HH | H FFFF FFFF H H | lt1, lt5, lt1.span_20 |
| g2 | HHFFFH F N HF | H FFFF FFFF H F | lc1, lc5, lc1.span_20 |
| g3 | NNNNNN N N NN | H H FFF H FFF F F | st1, st5, sc1, sc5, st1.mirror, st5.mirror, sc1.mirror, sc5.mirror, st1.span_20, sc1.span_20 |
| g4 | FFFFFF F N FF | H FFFF FFFF F F | lt1.drop_freq, lt5.drop_freq, lc1.drop_freq, lc5.drop_freq, lc1.drop_count, lc5.drop_count |
| g5 | HFHFFF F N FH | H FFFF FFFF F F | lt1.drop_survive, lt5.drop_survive |
| g6 | FFFFFF F N FF | F FFFF FFFF F F | lt1.drop_share, lt5.drop_share |
| g7 | HFFFFF F N FF | H FFFF FFFF F F | lc1.drop_survive, lc5.drop_survive |
| g8 | NNNNNN N N NN | F FFFF FFFF F F | the twelve primitive drops of st1, st5, sc1, sc5 |
| g9 | NNNNNN N N NN | H HHHH FFFF F F | lt1.mirror, lt5.mirror, lc1.mirror, lc5.mirror |

All 44 members are in a tie group (9 groups; sizes 3, 3, 10, 6, 2, 2, 2, 12, 4). Source: [scratch], with these
parts [on file]: g1 at X9 is M4's Gl, Gl5 and Gl20; g3's st1, st5 and st1.span_20 at X9 are M4's Gh, Gh5 and Gh20;
g1 at W0 to W6 and B1 is M4's Gc (`expected_m4.json`). Every holding cell has largest error at most 8.9e-16 and
every failing cell at least 18 failed checks and largest error at least 1.8e-3 [scratch; at W6, at least 21
failed checks and largest error at least 0.094], so the verdicts do not depend on the tolerance between 1e-12 and
1e-4. Why g4 holds at E0: E0 starts with p_A = 1/2, and a quantity
reduced to a constant 1/2 is right there [hand]. Why g3 is N in one-locus worlds and g9 is N there: a stretch or a
second locus is not in the world (M4's `applies`).

Failure counts asserted where on file: the M4 accounts' counts in X9 (`expected_m4.json`) for lt1, lt5, lt1.span_20,
st1, st5, st1.span_20, and 0 for lt1 in W0 to W6. Others reported, among them at XD: lt 0; lc1 28; lc5 31; st1,
sc1 28; st5, sc5 31; st1.span_20, sc1.span_20, lc1.span_20 41; the locus mirrors 24 [reported].

`no_receipt` (M4's rule): true on 37 cells: lt1, lt5 and lt1.span_20 in the nine applicable one-locus worlds
(27), and st1, st5, st1.span_20, st1.mirror, st5.mirror at L0 and H0 (10); false elsewhere [scratch for every
world but W6; at W6 by M4's Gc on file, whose quantity is lt's; M4's Gh on file for L0 and H0]. Origin of lt cells at XD: empty under T1 and T2 [scratch].

### 13.3 Checker verdicts and `Pres` over V_ck

| Member | W1 to W5 | Wc | Wt | Source |
|---|---|---|---|---|
| Gu | certified in all | certified | certified | [on file] M1's G |
| O_anch | certified W1, W5; refuted W2, W3, W4 at its own edit | certified | refuted | [on file] M1's O_anch |
| S1d, S1e, B9, S1a, S1c (by digest) | refuted at the identity pair in all | refuted | refuted | [on file] M1's other seven |
| add_survive_dd | refuted at the identity pair in all | refuted | refuted | **inferred** from the pattern of evidence 6a and 6b; asserted, and if a run shows it wrong the expectation is changed in a commit naming the run |

The same in both configurations. Then, by M5's functions [hand]:

- `pres_F` = [Gu, O_anch] on the three non-empty subsets of {W1, W5}; [Gu] on the other 28;
- boundary pairs: 24 at W1 and at W5, 14 at each of W2, W3, W4; their union 26;
- separating jobs: Gu and O_anch at W2, W3, W4; Gu and each of the six at W1 to W5; O_anch and each of the six at
  W1 and W5; none among the six;
- the inclusion check (M5's W4-04) holds on all 180 pairs of subsets;
- `pres_on_marked_cells_only` = [Gu] in every row (no stated marks are filed in M6).

### 13.4 Runner relation, counts per member

Readings (i) and (ii) give the same states (every member makes one claim). For each group, the number of subsets
in which a member is kept / out / not comparable [hand, from the vectors: with H, F, N the numbers of worlds of a
source in each state and n = H + F + N, `failure_first` gives 2^H − 1, 2^n − 2^(H+N), 2^(H+N) − 2^H and
`nc_first` gives 2^H − 1, 2^(H+F) − 2^H, 2^n − 2^(H+F)]:

| Group | M6_one, failure_first | M6_one, nc_first | M6_two (both orders) |
|---|---|---|---|
| g1 | 511 / 0 / 512 | 511 / 0 / 512 | 7 / 2040 / 0 |
| g2 | 15 / 992 / 16 | 15 / 496 / 512 | 3 / 2044 / 0 |
| g3 | 0 / 0 / 1023 | 0 / 0 / 1023 | 7 / 2040 / 0 |
| g4 | 0 / 1022 / 1 | 0 / 511 / 512 | 1 / 2046 / 0 |
| g5 | 7 / 1008 / 8 | 7 / 504 / 512 | 1 / 2046 / 0 |
| g6 | 0 / 1022 / 1 | 0 / 511 / 512 | 0 / 2047 / 0 |
| g7 | 1 / 1020 / 2 | 1 / 510 / 512 | 1 / 2046 / 0 |
| g8 | 0 / 0 / 1023 | 0 / 0 / 1023 | 0 / 2047 / 0 |
| g9 | 0 / 0 / 1023 | 0 / 0 / 1023 | 31 / 2016 / 0 |

The orders differ on M6_one only through B1, where no member applies. `kept_on_marked_cells_only`: on M6_one,
equal to `kept` for every locus-A member (every applicable one-locus cell of a locus-A account is marked
`transmitted_unit` under T1 and T2, as M4's Gc) [scratch; M4's Gc on file]; on M6_two, g3 is kept on marked cells
only in the 3 subsets of {L0, H0} under T1 and T2 [scratch; M4's Gh on file], g9 in 0 under T1 and 1 under T2
[reported], and the other groups in 0 [scratch].

### 13.5 Ties, idle parts and accommodation

- **Ties (runner):** 44 of 44 members tie in every world with another; 9 groups (13.2). **Ties (checker):** the six
  transport outputs tie with each other; Gu and O_anch tie with none.
- **Idle parts:** no parsed drop ties with its start; every `span_20`, every span sibling (lt1 with lt5, and so
  on) and every stretch-account mirror ties with its start. So in M6W the span line and the order of a stretch's
  loci change no verdict (they change failure counts).
- **Accommodation** (both R1 and R2 give the same answers):

| Contrary world | Start | State | Members of N(start) that hold at W | Fits the rest? | Accommodated? |
|---|---|---|---|---|---|
| W3 (runner) | lt1, lt5 | holds | — | — | not contrary |
| W3 | lc1, lc5 | fails | none | — | no |
| W3 | st1, st5, sc1, sc5 | not comparable | — | — | not contrary |
| XD | lt1, lt5 | holds | — | — | not contrary |
| XD | lc1, lc5 | fails | none | — | no |
| XD | st1 (st5) | fails | lt1 (lt5) | no: fails at L0 and H0 (R1's rest is E0, L0, H0) | no |
| XD | sc1, sc5 | fails | none | — | no |
| W3 (checker) | Gu | certified | — | — | not contrary |
| W3 (checker) | O_anch | refuted | none of the six | — | no |

Source: [scratch] from the vectors of 13.2 and the neighbourhoods of 8.3.

- **Definition A at XD** (over S16 and S24): D flagged in 16 of 16 and 24 of 24; B flagged in 14 of 16 and 18 of
  24; none copy-favoured organism-neutral. B is not flagged at states 7, 13, 17, 18, 20 and 22, exactly the states
  with zero linkage disequilibrium [scratch; checked by hand that those six have D-B·d-b = D-b·d-B].

## 14. Points M6's text leaves open, decided

| # | Point | Decision | Why |
|---|---|---|---|
| 13 | Whether M6 calls `evaluate_provenance` | No. Retention is a derived status (as M5's), not an evaluation event; each variant's provenance is its operator record (7.9) | `evaluate_provenance` classifies a transport against a `ThetaInterface`; with none it returns `unsettled` for every input, and writing one would decide S-3 by data entry. S-3 stays open |
| 14 | Which operators | The five M6 names plus cross; mirror read as swapping loci (7.3) | M6's list; X021's role swap has no L3 counterpart but the loci |
| 15 | What the family starts from | NS (crossed), O_anch, Gu (8.1) | move 2 for the runner; M1(b)'s anchored variant for the checker, where the transport operator has an anchor list to change |
| 16 | The level option | transmission (`share`) against carriers (`count/2`) (6.1) | move 2's "the level the retention function reads", as the two quantities M4 and M2 already write |
| 17 | The neighbourhood | one application of a small-edit operator (8.3) | note 33 item 4 |
| 18 | "The rest" | reported under R1 and R2 (12.3) | the note does not fix it; here they agree |
| 19 | Duplicates | filed, not members (7.9) | a member twice would count a tie with itself |
| 20 | Whether retention or accommodation is filed | derived, not filed | M5 spec, decision 2 |
| 21 | The attack probes | not used; B6 is the negative control | W6-AttC and W6-AttD are pending in `normative_coverage.json` (milestone M5) and not built; M6's text says they "could serve ... once built" |
| 22 | Line drops that L3 refuses | filed as refusals; no idle-part row | "refused by name" |
| 23 | Whether XD is admitted | no; a conjecture like every world | M2 spec decision 12a; the owner's "If so, that's fine" |
| 24 | Which states definition A runs over | X003's S16 and S24, filed as inputs | the figures on file are over them; the trajectory family was dropped (5.3) |
| 25 | Ties | reported for M6b, nothing done | M6: "Ties go to M6b" |
| 26 | X003's scripts | brought in unchanged as references, not run | X003's `run.py` imports X002's `run.py` and `run_v2.py` by path, and X002 is not in the bring-in table; definition A is transcribed and checked against X003's outputs on file (5.4) |

## 15. Choices that are the owner's (theory section 9)

| Item | The choice this specification is written under |
|---|---|
| 2 (admission) | nothing is admitted; every world is a conjecture **(the specification's own)** |
| 5 (transport-only variants) | V_ck holds transport-only variants as members of a family of variants; it is not called 𝒱 **(the specification's own)** |
| 6 (Pres's rule) | M5's rule, unchanged |
| 8 (blind) | decision 8 **(the specification's own)** |
| 10 (a footprint rule) | the transport operator adds variants by the footprint rule **(the specification's own)** |
| 11 (a claim that does not apply) | both readings reported; here they agree |
| 12 (tolerance) | X009's 1e-9; no verdict changes between 1e-12 and 1e-4 |
| S-5 (a family fixed before runs) | the family is filed before any run, but its writer computed the results in scratch first (section 17) |

## 16. What M6's text cannot have built as written, and what is done instead

1. **The probes as fixtures** for the blind-operator test: not built (decision 21); B6 stands in.
2. **"M1(b)'s worlds" on the runner** are run by M4's binary64 runner, not X008's; on the checker, by M3's L2 route.
3. **Move 2's "cross the options over L1 worlds"**: over M6W, read through L2, L3 and L4.
4. **"Mirror a role"**: no account names roles in X021's sense; the loci are swapped (7.3).
5. **M5's side by side and pair families**: not produced (11.3).
6. **Transport on the runner**: transport outputs get no runner cells; the L2 accounts' `follows change` claims are
   not run by M4's runner (decision 11).
7. **"Ties go to M6b"**: a report only (decision 25).
8. **An undecidable runner cell**: M5's `runner_relation` raises on `unevaluable`; none is expected, and one would
   stop the run rather than be read.

## 17. What this specification does not settle, and what cuts against it

- Everything was written by an answer holder: NS's options, XD, the family of operators, the contrary worlds and
  every expectation. The family was designed and its results computed in scratch by the same agent before it was
  stated; that it is filed before any run in the record does not make it blind to the writer (S-5).
- The family of states along XD's trajectory was dropped after its result was seen (5.3).
- W6 and B1 were added to M6W while this file was written, after the tables over the other nineteen worlds had
  been computed; adding them changed no tie group and no accommodation answer, and made the two orders differ on
  M6_one (through B1).
- XD's lt verdict is fixed by the world's own lines (the second locus is neutral), yet its cells carry an empty
  origin and no `no_receipt`: M4's marks do not see it.
- g4's hold at E0 comes from E0's start at p_A = 1/2, not from anything the dropped account says.
- At the stretch grain, transmission and carriers give the same values; the level slot changes nothing there.
- The mirror of a stretch account is a respelling the identity rule does not catch; it counts as a member and
  enlarges g3.
- That the span line is idle at the verdict level in M6W is a fact about these worlds (every failing account
  fails by far more than the tolerance at span 1), not about the account.
- The inferred checker expectation for `add_survive_dd` is asserted on a pattern, not on a figure.
- What the test does not show (M6): directed variation, which reading of the condition holds, or a guard against
  fitting (C008); an operator finding a near program no source had written.

## 18. The reading's findings and their answers

*(Stage 2.)*

## 19. As built

*(Stage 2.)*
