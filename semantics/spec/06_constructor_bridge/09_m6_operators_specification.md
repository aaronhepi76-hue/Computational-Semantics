---
title: "Constructor bridge 09: specification of milestone M6, operators that vary accounts, blind and directed"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M6, before any M6 code, from M6's text in 02_milestones.md (its rules, the table of files to bring in, the first case, M6 itself), sections 4.3, 4.4, 4.4a, 7 and 9 of 01_bridge_theory.md, the parts of 03_evidence_from_build_sessions.md M6 cites (X003, X009 part B, X020, X021, C008, C013, sections 6 to 6d), note 33's 'Considerations for a mechanical procedure' (item 4, with items 1 and 3), spec 03 section 8.6.2 (the attack probes) and the harness's evaluate_provenance, the M2 specification (its opening sections, decisions 5 to 7 and 12 to 16, sections 3.1, 3.2 and 3.8), the M3 as-built file, the M4 and M5 specifications with their as-built sections, src/fable_constructor/ and the fixtures m1 to m5. The fifteenth session's move 2 was read in .superpowers/construction/env/work/sessions/S15/valley.md and X003's two scripts and their outputs in .superpowers/construction/env/work/experiments/X003_two_interests_kept/. Every expected value in section 13 was computed by hand and checked with scratch scripts by the same agent before this file was written; the scripts are not kept (section 17 says what that costs). Revised in stage 2 after a second agent's reading (section 18 answers every finding, under the orchestrating session's rulings), before any M6 code ran; the revised expectations were filed in tests/fable_constructor/fixtures/m6/expected_m6.json in the same commit. Section 19 (as built) was added after the build's runs. Fix round 1 (a second agent's review of the build, with the orchestrating session's rulings) corrected the passages named in section 20 and added that section; the round's expectations were filed before its code. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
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
reports ties and resistance to accommodation, tests that the operator functions have no channel to a verdict, and
refuses a directed operator while no reading of the owner's condition is fixed by an event. "M6" is the
milestone's text in `02_milestones.md`; "theory" is `01_bridge_theory.md`; "evidence" is
`03_evidence_from_build_sessions.md`; "M1 spec" to "M5 spec" are files 04, 05, 07 and 08 of this folder and "M3 as
built" is file 06; "note 33" is
`research_notes/Symbolic cognition across minds and machines/33_hard_to_vary_explanation_criteria.md`; "spec 03"
is `semantics/spec/03_verification_kernel_and_witness_spec.md`; "the reading" is the second agent's reading of
the first draft (its findings are numbered A1 to A11, B1 to B8 and C1 to C7, and answered in section 18); "ruling
n" is the orchestrating session's ruling n on them. Where M6's text and this specification differ, the
specification governs and says why. [Marr:A]

**What M6 does not show, first.** The family of operators, its arguments, the named options, the worlds and the
contrary worlds were chosen by an agent that had computed every verdict before stating them. The blind-operator
test shows that the operator functions have no channel to the record or the cells and that their outputs do not
vary with them; it does not show that the family is blind (ruling 7; section 9). The report the build produces
says this in its first lines.

**The guard is not a boundary** (fix round 1, ruling 1). The guard of B2 (section 9.2) runs inside the same Python
process as the operators. It is not a boundary against an operator written to get round it: it shows that the
operators as filed, named by their digest, cause no event the guard refuses, and that the routes tried against it
(section 9.2, B6) are stopped. This matters once an operator is written by something other than this build; no
boundary at the level of the operating system is built. The report says this in its first lines as well.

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
| `src/fable_constructor/variation.py` | case-free and language-free: the applier (section 7.8), the static check of an operators' module and the record check that operator outputs were filed blind (section 9.2), the refusal of a directed operator (section 9.3), and over plain tables the tie groups, the idle-part rows, the neighbourhoods and the accommodation rows (section 12) |
| `tests/fable_constructor/fixtures/m6/lang_m6.py` | L4: its own block splitter, `pass` lines in two-locus worlds, the `options` block, and stretches in one order; every other block is parsed by `lang_m4`'s per-block functions unchanged (section 2) |
| `tests/fable_constructor/fixtures/m6/runner_m6.py` | the two-locus step with drive (section 3); delegates to `runner_m4.run_cell` for every world without a two-locus `pass` line |
| `tests/fable_constructor/fixtures/m6/operators_m6.py` | the six blind operators and the declared, bodiless directed one (section 7); pure functions from text and stated arguments to texts |
| `tests/fable_constructor/fixtures/m6/guarded_apply.py` | the process the filed outputs are made in: it installs an audit hook, then imports `operators_m6`, then applies the family (section 9.2, B2) |
| `tests/fable_constructor/fixtures/m6/definition_a.py` | X003's definition A in exact fractions (section 5) |
| `tests/fable_constructor/fixtures/m6/m6_driver.py` | files the sources, statements, inputs, operator outputs, families and cells into a record, replays its statements and runner cells, and calls `retention.py` and `variation.py`; imports M3's and M4's fixture helpers read-only |
| `tests/fable_constructor/fixtures/m6/m6.l4` | the problem P6, the world XD and the options block NS (section 6) |
| `tests/fable_constructor/fixtures/m6/ill_formed_m6.l4` | blocks Q1 to Q8, each refused by name (section 2.4), filed before the parser first runs |
| `tests/fable_constructor/fixtures/m6/x003_controls.l4` | X003's worlds 1, 2, 3, 3b and 4 at r = 1/2, as controls for definition A; read by the test, not filed in M6's record |
| `tests/fable_constructor/fixtures/m6/expected_m6.json` | every expectation of section 13 with its source, X003's control figures with the files they were read from and their sha256, filed and committed before the first run |
| `tests/fable_constructor/fixtures/brought_in/x003/` | X003's `run.py` (6d319acf42bd03e7) and `run_v2_low_pD.py` (91ddcb7248a37658), copied unchanged, their sha256 in `fixtures/MANIFEST.json`; references only, not run (decision 26) |
| `tests/fable_constructor/test_m6.py` | the test |

`variation.py` imports from the package only `record` and `derive`; it imports nothing from `fable_harness` and no
fixture code. *Why:* M3 B1 (the package knows no language and no case) and the brief's division of code. The
operators are fixture code because they read L3 and L4 texts; what is checked about them is checked about that
module and the process it runs in (section 9).

**Decision 2: a change to M3's record.** M6 needs four input roles `record.py` does not have: `operator_family`
(section 8.1), `contrary` (section 12.3), `state_family` (section 5.3) and `steering_reading` (section 9.3). They
are added to `INPUT_ROLES` and nothing else in `record.py` changes. This is a change to an earlier milestone's
code, made in its own commit before M6's code, with the M2 to M5 tests run after it. *Why:* the record refuses an
unknown role (M2 spec, section 3.2), and a family of operators, a contrary world, a family of states and a fixed
reading are inputs, not statements in any language.

## 2. The language L4

### 2.1 The reader

`lang_m6.py` (`PARSER_VERSION = "lang_m6 1"`, reader label `L4`) reads a whole source, as `lang_m4.parse` does,
and is what M6 files every statement with (ruling 10):

1. **Its own block splitter.** L2's `split_blocks` knows the headers `world`, `account` and `problem` only, and
   would refuse the lines of an `options` block as `outside_block`. L4's splitter is L2's with `options` added to
   the headers; it is otherwise the same (a header inside an open block closes it as `no_end`; comments are cut
   at `#`).
2. **Routing, block by block.** An `options` block goes to L4's options reader (2.3). A `world` block with two
   `locus` lines and at least one `pass` line goes to L4's world reader (2.2). Every other block is handed to
   `lang_m4` unchanged: its reader is `lang_m4.reader_of(b)`, and it is parsed by `lang_m4.parse_world3` or
   `parse_account3` (reader L3) or by `lang_m2.parse_world`, `parse_account` or `parse_problem` (reader L2),
   exactly the functions `lang_m4.parse` calls. The block keeps that reader label.
3. **One order for a stretch** (ruling 9). After an account is parsed by any reader, a `stretch` grain's loci are
   put in sorted order in its content, so `stretch B-A` and `stretch A-B` have one content and one digest. No
   account M4 filed changes (each writes `stretch A-B`).
4. **References.** Sources are resolved by `lang_m2.resolve` over every source parsed in filing order, so a
   reference resolves against its own and earlier sources. XD, read by L4, is among the blocks resolved, so P6's
   family resolves it. An `options` block is filed under its id and refers to nothing.

A statement read by L4's reader records `language` as its block's reader label (`L2`, `L3` or `L4`) and `parser`
as the `lang_m6` ref (file, sha256, version, data files: `lang_m4.py`, `lang_m2.py`, the driver).

### 2.2 `pass` lines in a two-locus world

`pass <genotype> <allele> <share>`, as in a one-locus world (M2 spec), but in a two-locus world only for a
heterozygote at the first locus named. The world is read by `lang_m4.parse_world3` with its `pass` lines held
apart, then the `pass` lines are read: the content gains `pass: {genotype: [allele, share]}` beside M4's two-locus
keys. Refusals: a `pass` line on a genotype of the second locus, `two_locus_not_run` (L3's code, kept: drive at the
second locus is not run); on a homozygote, `not_a_heterozygote`; a second line for the same genotype,
`second_line`; an allele not of the genotype, `not_an_allele`; a share outside [0, 1], `not_a_share`; a genotype of
neither locus, `not_a_genotype`. *Why:* M6's text asks for "one new world with drive and linkage"; L3 refuses
`pass` in a two-locus world, so a language change is needed, and the smallest is to lift the refusal at the first
locus only.

### 2.3 The `options` block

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
inside are not parsed by L4; each crossed output is parsed whole when it is filed (section 7.9), so a bad option
line is refused where it is used, by L3's own codes. *Why:* L3's headers are `problem`, `world` and `account` only,
and move 2 asks for "one program whose options are" the stretch, the span and the level; a block that names options
without being an account keeps every crossed account a plain L3 account.

The content digest of every statement is the M2 rule (`stmt_sha256:` over `{kind, content}`; id, name words, line
numbers and comments excluded), over the content of 2.1, item 3.

### 2.4 Ill-formed blocks

`ill_formed_m6.l4` holds eight blocks, each refused and filed before the parser first runs. Where a block gets two
codes, both are listed in the parser's order, and the test compares the whole list (fix round 1, ruling 10):

| Block | What is wrong | Codes |
|---|---|---|
| Q1 | a two-locus world with `pass Bb B 3/5` (second locus) | `two_locus_not_run` |
| Q2 | a two-locus world with `pass DD D 3/5` | `not_a_heterozygote` |
| Q3 | a two-locus world with two `pass Dd ...` lines | `second_line` |
| Q4 | options with slot `span` holding one option | `single_option` |
| Q5 | options with the line `option grain: replicator: stretch A-B` | `option_not_read`, `single_option` (slot `grain` is left with one option) |
| Q6 | options with `option span one` written twice | `second_line`, `single_option` (neither line is chosen, which leaves `five` alone) |
| Q7 | options with only `fixed:` lines | `missing_line` |
| Q8 | options with a line `text: x` | `unknown_line` |

## 3. The runner

**Decision 3.** `runner_m6.py` extends M4's runner for a two-locus world with a `pass` line, in binary64, and
changes nothing else.

- **The step with drive.** For an ordered pair of parental haplotypes (i, j), M4's weights to i, j, (i₁, j₂) and
  (j₁, i₂) are (1−r)/2, (1−r)/2, r/2, r/2. When i and j differ at the first locus and their genotype there has a
  `pass` line with allele a and share s, let s' = s if i's first-locus allele is a, else 1−s; the weights are
  s'(1−r), (1−s')(1−r), s'r, (1−s')r (X003's `meiosis`, the reading checked). Otherwise M4's weights apply.
  Survival is M4's (`survive-across-loci product`).
- **Primitives keep M4's meaning** (ruling 1). L4 gives no existing primitive a new meaning. `share(g, R)` is
  M4's: at a locus grain, the world's `pass` line for g if the world has one (M4's text, "the world's pass line
  for g if it has one", wrote "one-locus worlds only" because only they had pass lines), else copies of R in g
  over 2; at a stretch grain, copies of haplotype R in g over 2, "the stretch passed unbroken", with no drive and
  no r. `run_share` is M4's: R's share among the gametes the runner makes from the pair, which in a world with
  drive includes the drive (it is the runner's own transmission). No NS member uses a `run_` primitive.
- **The other reading, reported.** Which of the two is "the stretch account" in a world with drive decides whether
  XD is contrary to it, so the report also gives the stretch members' figures at XD with `share` at a stretch
  grain read under the drive and recombination weights above (the reader found 0 failures for the transmission
  stretch members); these are reported, not asserted, and enter no table.
- **Delegation.** In a world without a two-locus `pass` line, `runner_m6.run_cell` returns
  `runner_m4.run_cell(...)` unchanged. The test asserts equality, field for field, on every such cell.
- **Exactness check** (ruling 4). For each state of XD's binary64 trajectory, the state is converted exactly to
  fractions, the exact step of `definition_a.py` is applied to it, and the result is compared with the binary64
  next state: the largest difference over the run is at most 1e-12. (Iterating in exact fractions is out of reach:
  the denominators' digits roughly double each generation.)

The runner input and the tolerance are filed as in M4 (M4 spec, section 5.1): a `runner` input naming
`runner_m6` (file, sha256; data files `runner_m4.py` and the driver; binary64), and a `tolerance` input of 1e-9
(X009's, theory 9 item 12). *Why:* M4's runner is the one M5 reads; extending it at one point keeps every M4 cell
the same and gives the new world exactly the drive X003's world 1 has.

## 4. The worlds

**Decision 4. M6W, the runner's worlds.** "M1(b)'s and M4's worlds" are read as: M1(b)'s base world W0 and its
jobs F1t (W1 to W5, Wc, Wt); M4's one-locus worlds not already among them (W6, three alleles with drive, and B1,
blending), from X008's `statements.l1` as M4 filed them; M4's two-locus worlds X9 (E0, L0, L001, L01, L05, H0,
H001, H01, H05, N), from `x009.l3`; and the new world XD. In this order:

`M6W: W0 W1 W2 W3 W4 W5 W6 B1 Wc Wt E0 L0 L001 L01 L05 H0 H001 H01 H05 N XD` (21 worlds)

On the checker, "M1(b)'s worlds" are M1(b)'s jobs: F1t with base W0, through M3's L2 route (section 11.1). *Why:*
M6's text names the two sets; M4 ran W6 and B1 (M4 spec, section 6.5), so leaving them out would leave out M4's
only one-locus world with drive and its only world where no account applies.

**Decision 5. XD, the new world with drive and linkage.** X003's world 1 (drive with share 9/10 at D, DD survives
at 1/2) with a second, neutral locus linked at r = 1/10, started in coupling; written in `m6.l4`:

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

Writer: the M6 build agent, as model; it is a conjecture, unadmitted. *Why linkage:* at r = 1/2 (X003's own world
1) definition A flags no change at the neutral locus (section 5.4); linkage is what makes the neutral locus's change
come apart from the organism's prediction, which is the coming-apart M6's text names (C013). *Why 1/10:* it is
X009's rate in L01, H01, E0 and N. It is not critical: over S24, B is flagged in 18 states for every r ≤ 1/5, then
16 at 3/10, 6 at 2/5, 4 at 9/20 and 0 at 1/2 (the reader's scan). D nears fixation early in XD (p_D is about
0.993 at generation 10), so most of the run's 60 checks are made close to it. In binary64 the d-haplotypes never
reach 0 in the 60 generations (about 5e-18 at x48, still positive at x60); D is "fixed" only in the rounded
families of 5.3 (from x35 at 12 digits, from x20 at 6 digits). (Corrected in fix round 1, finding 3.1.)

**Decision 6. Worlds used only as controls.** `x003_controls.l4` writes X003's worlds 1, 2, 3, 3b and 4 at
r = 1/2 with the same second locus (X003's S/s, written B/b). They are read by the test to reproduce X003's figures
on file with `definition_a.py`; they are not filed in M6's record and no account is run in them.

## 5. X003's definition A

### 5.1 The definition

For a two-locus world with first-locus alleles D, d and second-locus alleles B, b, and a state x (haplotype
frequencies in the order D-B, D-b, d-B, d-b):

- the **actual** next state is the world's step (section 3) from x, in exact fractions;
- the **organism-predicted** next state is the same step with every `pass` share set to 1/2 and r set to 1/2,
  with the world's survival lines (fair Mendelian meiosis at free recombination, the organism's viability);
- the state x is first divided by its sum, so that the change compares a normalised next state with a normalised
  current state (a binary64 state can be off 1 by a few units in the last place; fix round 1, ruling 8). Over S16
  and S24, whose states sum to 1 exactly, this changes nothing;
- at each locus (D at the first, B at the second), let Δ be the sign of the actual change of the allele's
  frequency and Δ₀ the sign of the predicted change. The locus is **flagged** (copy and organism come apart) when
  Δ·Δ₀ < 0; it is **copy-favoured, organism-neutral** when Δ ≠ 0 and Δ₀ = 0.

X003 fits the organism's viability from the world and predicts with fair meiosis at r = 1/2; its fitted viability
equals the world's survival up to a positive factor in these worlds, so the signs are the same. This is the
transcription's one change of form, and the controls (section 5.4) check it. [Marr:C]

### 5.2 Where it is computed

`definition_a.py` computes it in exact fractions over a family of states filed as an input (5.3), for XD and for
the controls. Its counts are part of M6's report (section 12); they are derived, not filed as events.

### 5.3 The families of states

Two inputs of role `state_family`, each listing exact fractions in the order D-B, D-b, d-B, d-b, reading the
source events of X003's two scripts.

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
checked against those figures.

**The family along XD's trajectory, reported with its rounding** (ruling 13). A third family, XD's own 61 states
(x₀ to x₆₀), was computed in scratch and not filed, because near fixation the sign of a change depends on how a
binary64 state is turned into a fraction. The report gives its flags at D under three roundings, not asserted:
the binary64 states taken exactly, rounded to 12 digits, and rounded to 6 digits (the reader found 61 of 61, 35 of
35 and 20 of 20). The choice not to file it was made after its result was seen. Each state is normalised before
the step (5.1); without that, at full precision the states from x45 on are off 1 by more than their change and go
unflagged (section 20, row 2.1).

### 5.4 The controls against X003's figures on file

At r = 1/2 the second locus is free. `expected_m6.json` holds, for each control world, the figures of X003's
`output_run.json` (over S16) and `output_run_v2_low_pD.json` (over S24), with those files' paths and sha256
(ruling 11; the files are not brought in):

| X003 world | S16, D flagged | S24, D flagged | D copy-favoured organism-neutral (S16; S24) | B flagged (S16; S24) |
|---|---|---|---|---|
| 1 (drive 9/10, DD 1/2) | 16 | 24 | 0; 0 | 0; 0 |
| 2 (drive 9/10, DD 1) | 0 | 0 | 16; 24 | 0; 0 |
| 3 (fair, DD 1/2) | 0 | 0 | 0; 0 | 0; 0 |
| 3b (fair, DD 1/2, Dd 1, dd 7/10) | 0 | not on file | 0; not on file | 0; not on file |
| 4 (drive 11/20, DD 1/2) | 0 | 8 | 0; 0 | 0; 0 |

World 3b is on file over S16 only (`run_v2_low_pD.py` omits it); its S24 figures are reported. Every figure in the
table is on file (X003's `A_flags` and `A_copy_favoured_organism_neutral`, its second locus named S). *Why B is
never flagged at r = 1/2:* with free recombination the second-locus allele of a gamete is independent of which
first-locus allele is transmitted, so drive does not move B; the actual and predicted changes at B are equal, and
Δ·Δ₀ = Δ² ≥ 0 (the reader's argument; recombination itself changes no allele frequency).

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

From `accounts_m2.l2` the driver files P1t, Wc, Wt, Gu and O_anch, and nothing else of that file. *Why:* the
transport operator (section 7.6) makes S1a, S1c, S1d, S1e and B9 from O_anch; filing them too would make its
outputs duplicates of filed statements and hide whether the operator made them. The test checks the outputs'
digests against those blocks parsed apart (section 13.3).

## 7. The operators

Each operator is a pure function `op(source_id, text, args)` returning a list of `(tag, text)` outputs or of
refusals `{tag, code, reason}`. It is handed one filed statement's id and text and the arguments the family
states, and nothing else (section 9). Output ids are the source's id with a tag appended; an output's header is
`account <source id><tag> <operator> of <source id>` for every operator (cross included: `account
NS.locus.transmission.one cross of NS`, whose tag is `.locus.transmission.one`); the name words are excluded from
the digest. Tags are built by one rule: a term's parentheses and comma are written as underscores and a closing
parenthesis is dropped (`start(D)` → `start_D`, `pass(Dd,D)` → `pass_Dd_D`), a grain's space and hyphen as
underscores (`locus A` → `locus_A`, `stretch A-B` → `stretch_A_B`), and a line's first word without its colon.

### 7.1 `cross` (cross named options)

- **Takes:** an `options` block's text. **Writes:** one account per element of the product of its slots, slots in
  order and options in the order written; lines are the chosen options in slot order, then the `fixed` lines; the
  id is `NS.<grain>.<level>.<span>` by the options' names.
- **Refused:** `no_options` if the text is not an options block.
- **On NS:** 8 outputs, in order `NS.locus.transmission.one`, `.locus.transmission.five`, `.locus.carriers.one`,
  `.locus.carriers.five`, `.stretch.transmission.one`, `.stretch.transmission.five`, `.stretch.carriers.one`,
  `.stretch.carriers.five`. Below they are called C, and abbreviated lt1, lt5, lc1, lc5, st1, st5, sc1, sc5
  (l/s: locus or stretch grain; t/c: transmission or carriers; 1/5: span).

### 7.2 `drop` (drop a part)

- **Takes:** an account's text. **Writes:** (a) for each line other than the header and `end`, the account
  without that line, tag `.drop_<the line's first word without its colon>` (`.drop_replicator`,
  `.drop_quantity`, `.drop_span`, `.drop_claim`); (b) for each genotype primitive in the quantity lines (`freq`,
  `survive`, `share`, `count`; not `sum`, `p` or `run_*`), in order of first appearance, the account with every
  call of that primitive removed, tag `.drop_<primitive>`.
- **The removal rule** (on the expression's syntax tree): a call that is an operand of `*` is removed and the
  other operand stands; a call that is the left operand of `/` becomes `1`; a call that is the whole argument of
  `sum` or `run_sum` (the M4 language's running sum) becomes `1`; any other place refuses the output as
  `drop_not_factor`, a call of the primitive anywhere inside another call (`p(freq(g))`) among them (fix round 1,
  ruling 6).
- **Refused:** an output that the parser refuses is filed as a refusal carrying every code the parser gives. For a
  C account the four line drops are refused:

| Line dropped | Codes, in the parser's order |
|---|---|
| `replicator:` | `grain_not_stated` (at `span:`), `grain_not_stated` (at the claim), `missing_line` |
| `quantity` | `undefined_quantity` (at the claim) |
| `span:` | `missing_line` |
| `claim` | `missing_claim` |

### 7.3 `mirror` (mirror a role)

- **Takes:** an account's text and the family's stated role pairs, here `roles: [["A", "B"]]` (the two loci).
- **Writes:** the account with the two names of each pair swapped in its `replicator:` line (`locus A` becomes
  `locus B`; `stretch A-B` becomes `stretch B-A`), tag `.mirror`.
- **Refused:** `no_role_to_mirror` if the account names neither name of a pair.
- *Why this reading* **(the specification's own):** X021's mirror swapped two roles a program names; an L3
  account names no roles but names loci, and the two loci are the only pair it can swap. With stretches in one
  order (2.1, item 3; ruling 9), the mirror of a stretch account is that account (a duplicate of its source), and
  the mirror of a locus account is what `stretch_locus_B` makes. Read as a swap of loci, mirror reaches no account
  the stretch operator does not (section 16). It is still applied and recorded: every stated variant runs or is
  refused by name.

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
- **On O_anch** (anchors `update pass(Dd,D)`): 6 outputs, `O_anch.transport_add_start_D`, `_add_survive_DD`,
  `_add_survive_Dd`, `_add_survive_dd`, `_drop_pass_Dd_D`, `_glossary`. By content digest the first three and the
  last two are the rivals S1d, S1e, B9, S1a and S1c of `accounts_m2.l2`; `add_survive_dd` is new.
- *What it is* (the reading, B1): a rule of one-term edits over a stated pool, **(the specification's own)**. It
  is not evidence section 6a's footprint rule, which derives one anchor map from an update's footprint and was
  tried on O and G only; M1(b)'s variants were written by hand (evidence 6b), and two of them (S1f and far) are
  not one-term edits of O_anch, so the operator does not repeat how M1(b)'s variants were made. It reaches five of
  them.

### 7.7 `transport_towards` (directed; declared, not built)

A directed operator is declared with a name and kind `directed` and no body. A request to apply it is refused
(section 9.3). *Why:* M6's "Left out" excludes any directed operator; the refusal is what is built.

### 7.8 The applier, and where it runs

The applier (`variation.apply_family`, kept in `applier.py`, which imports nothing but `__future__`, and
re-exported by `variation`) takes the steps of the operator family (8.1), the source texts by id, and
the operator functions, and applies the steps in order; within a step, for each operator, each source in order,
each argument in order; an output of an earlier step is a source of a later one only through the family's naming
of it (step 3 onward name the outputs of step 1). It returns the outputs in that order. A step whose kind is not
`blind` is not applied; the driver files a refusal for each (9.3). It runs in the guarded
process (`guarded_apply.py`, section 9.2, B2), started by the driver with the family and the source texts on its
standard input; the driver files what the process returns (7.9). The process holds no record, no cell and no
verdict.

### 7.9 How an output is filed

Each output text is parsed by `lang_m6` as one more source, resolved after every source filed so far.

- **A parsed output** is a `statement` event: writer `{as: operator, name: <operator name>}`, boundary
  `inside_beta`, payload as every M6 statement (text, language, parser, id, name, block_kind, content,
  content_digest) plus `operator: {name, kind: "blind", sources: [digests], args, tag, step}`; reads exactly the
  source statements and the `operator_family` input.
- **A duplicate** (an output whose content digest equals a statement filed earlier in M6's record) is filed the
  same way, with `same_content_as: <digest of the earlier statement>`. It is not a member of a family: its
  verdicts are the earlier statement's.
- **A refused output** is a `refusal` event: writer `{as: operator, name}`, payload `{operator, kind: "blind",
  source, args, tag, step, text, parser, refusals: [{block, line_no, line, code, reason}]}`, reads as above. An
  operator's own refusal (`no_options`, `no_grain`, ...) is filed the same way with `text: null`.

## 8. The family

### 8.1 The family of operators, as an event

Before any compile, job set, check or runner cell, the driver files one input of role `operator_family`, writer
the M6 build agent (as model), reading the statements NS, O_anch and Gu:

```
{name: "M6-ops",
 steps: [
   1: [cross NS],
   2: [transport O_anch, pool [start(D), survive(DD), survive(Dd), survive(dd), pass(Dd,D)]],
   3: [drop, the outputs of step 1],
   4: [mirror, the outputs of step 1, roles [["A","B"]]],
   5: [stretch, the outputs of step 1, grains [locus A, locus B, stretch A-B]],
   6: [span, the outputs of step 1, spans [1, 5, 20]],
   7: [transport_towards O_anch (directed)]],
 small_edits: [drop, mirror, stretch, span, transport],
 starts: {runner: "the outputs of step 1", checker: [Gu, O_anch]},
 not_applied: {transport: [Gu]}}
```

Cross is not a small edit: it makes the starting accounts. Gu is a start on the checker only, as itself; it is
given to no operator. Only the order of steps 4 and 5 matters to a result (it decides which of two outputs with one
content is filed first, and so which is the duplicate).

### 8.2 The two families of variants

After every output is filed and before any run, the variation script files two `family` inputs (M2 spec, decision
16), each member naming its statement event:

- **V_rn**, for the runner: the 40 parsed, non-duplicate outputs of steps 1, 3, 4 and 6, in filing order: C (8);
  the primitive drops of each C account (24); the mirrors of the four locus accounts (4); the `span_20` outputs of
  the four one-span accounts (4).
- **V_ck**, for the checker: Gu, O_anch and the six outputs of step 2 (8).

Totals: 110 outputs (step 1: 8; step 2: 6; step 3: 56; step 4: 8; step 5: 16; step 6: 16) = 46 parsed members (40
in V_rn, 6 in V_ck) + 32 duplicates + 32 refusals. The 32 duplicates: the four stretch accounts' mirrors (each its
own source); all 16 stretch outputs (`stretch_stretch_A_B` of a locus account is the stretch account of the same
level and span; `stretch_locus_A` of a stretch account is the locus account; `stretch_locus_B` of either is the
locus account's mirror); and 12 span outputs (`span_5` of a one-span account and `span_1` of a five-span account
are the C siblings; `span_20` of a five-span account is the one-span account's `span_20`). The 32 refusals are the
four line drops of each C account.

### 8.3 "Within the family's stated small edits"

**Decision 7** **(the specification's own).** For a start A (a C account or O_anch), its **neighbourhood** N(A) is
the set of members of V_rn or V_ck, other than A, that an application of a small-edit operator to A output, or
whose statement such an output duplicates. One application only; neither the closure nor crossing is counted. A
test applies the rule by reading the record: the statement events whose `operator.sources` is [A] and whose
`operator.name` is in `small_edits`, mapped through `same_content_as`, A removed. In full (ruling C2):

| Start | N(start) |
|---|---|
| lt1 | lt1.drop_freq, lt1.drop_survive, lt1.drop_share, lt1.mirror, lt1.span_20, st1, lt5 |
| lt5 | lt5.drop_freq, lt5.drop_survive, lt5.drop_share, lt5.mirror, st5, lt1, lt1.span_20 |
| lc1 | lc1.drop_freq, lc1.drop_survive, lc1.drop_count, lc1.mirror, lc1.span_20, sc1, lc5 |
| lc5 | lc5.drop_freq, lc5.drop_survive, lc5.drop_count, lc5.mirror, sc5, lc1, lc1.span_20 |
| st1 | st1.drop_freq, st1.drop_survive, st1.drop_share, st1.span_20, lt1, lt1.mirror, st5 |
| st5 | st5.drop_freq, st5.drop_survive, st5.drop_share, lt5, lt5.mirror, st1, st1.span_20 |
| sc1 | sc1.drop_freq, sc1.drop_survive, sc1.drop_count, sc1.span_20, lc1, lc1.mirror, sc5 |
| sc5 | sc5.drop_freq, sc5.drop_survive, sc5.drop_count, lc5, lc5.mirror, sc1, sc1.span_20 |
| O_anch | the six outputs of step 2 |

Each has 7 members. *Why one step:* note 33 item 4 speaks of "a small permitted edit", one edit; the closure under
drop alone would reach accounts with no primitive left.

## 9. Blind and directed

### 9.1 What blind means, and what the test shows

**Decision 8** **(the specification's own; theory 9 item 8).** An operator is recorded as blind when (i) it is
handed only filed statement texts and the family's stated arguments, (ii) its code has no channel to a verdict,
cell, file, record, network or other process, (iii) it is applied to every source and argument the family names,
in the stated order, with no random draw and no choice among outputs, and (iv) its outputs are filed before the
first run.

**What this does not cover** (B8, ruling 7). The owner's "blind just means random variation" guards against the
chooser. Here the operators, their arguments, the pool, the spans, the grains and the contrary worlds were chosen
by a writer who had computed the verdicts (section 17). The six checks below show that the operator functions
have no channel to the record or the cells and that their outputs do not vary with them; they do not show that the
family is blind. The test is named for what it shows (`test_operators_have_no_channel_to_verdicts`), and the
report says so in its first lines.

### 9.2 The six checks

| Check | What it checks |
|---|---|
| B1 (static) | `variation.static_check` over `operators_m6.py`'s syntax tree: imports only from {`__future__`, `ast`, `itertools`, `re`} (`typing` and `dataclasses` taken out in fix round 1: `dataclasses.inspect` reaches frames); no `Name` and no `Attribute` whose name is one of `open`, `eval`, `exec`, `compile`, `__import__`, `globals`, `locals`, `vars`, `getattr`, `setattr`, `delattr`, `input`, `breakpoint`, `importlib`, `sys`, `os`, `builtins`, `subprocess`, `socket`, `pathlib`, `io`, `modules`, `inspect`, `linecache`, `traceback`, `gc`, `ctypes`, `getmembers`, and the frame and traceback attributes `f_back`, `f_locals`, `f_globals`, `f_builtins`, `f_code`, `tb_frame`, `tb_next`, `gi_frame`, `cr_frame`, `ag_frame`; no attribute whose name begins with an underscore (one beginning with two is reported apart, as a dunder attribute; this closes `ast.sys.modules`, `typing.sys`, `__subclasses__`, `__globals__`, `__builtins__`, `sys._getframe` and the like, A7) |
| B2 (the guarded process) | the filed outputs are made in `guarded_apply.py`, run as `python -I -B`: it reads its input, loads the applier by its path (`applier.py`, so that no other part of `fable_constructor` and nothing it imports is loaded) and the allowed standard modules, writes the names of the modules loaded, installs an audit hook, and only then imports `operators_m6` and applies the family. The hook keeps no state the guarded code can reach or change: what it allows is fixed when it is made (its default arguments) and nothing refers to it once it is installed. It allows only these events, in both phases: the import of the operators module by name; the opening of its source or of its cached bytecode; the listing of its folder; `compile` (`ast.parse` raises it) of a string or of its source; `exec` of its own code; `marshal.loads`. At the first other event, at import or while the family is applied, it writes the event and ends the process at once (exit code 97), so nothing the guarded code does afterwards can be returned. The driver files nothing unless the process ended normally with no event refused (ruling 3). An import of a module already loaded raises no event, which is why the process loads as little as it can before the hook, and the test checks that none of `subprocess`, `socket`, `inspect`, `linecache`, `ctypes`, `pathlib`, `shutil`, `dataclasses`, `typing`, `gc`, `traceback` or `fable_constructor` is among the modules loaded |
| B3 (what it is handed) | in the guarded process every operator function is wrapped; each call's arguments are returned, and the driver checks that each text is a filed statement's `text`, each id that statement's id, and each other argument a value of the family input |
| B4 (the record) | `variation.record_check`: every operator output event (statement or refusal with writer `operator`) has `operator.kind == "blind"`, reads only its sources and the `operator_family` input, and has a seq below the first compile, job set, check and runner cell; the closure of its reads holds no check, runner cell, replay, vary or search event |
| B5 (invariance) | after every cell is filed, the guarded process is run again on the same input: the same output texts, tags and refusals in the same order |
| B6 (negative controls) | the static check flags a code string that imports `json`, one that calls `open`, one that reaches `ast.sys.modules`, one that reaches `(lambda: 0).__globals__` (the rule on names beginning with two underscores), and the reviewer's escape module (`guard_controls/escape_frames.py`, which walked to the driver's frame through `dataclasses.inspect.trace()` and changed the first guard's state); the guarded process stops each of these routes, in the phase named: the escape module (at import), opening `expected_m6.json` at import, `import subprocess` at import, opening `expected_m6.json` while the family is applied, `sys._getframe` while it is applied, and `import linecache` while it is applied (`guard_controls/`; `expected_m6.json`, `blind`) |

*Why the guarded process:* in the driver's process the record and, later, the cells are in memory, and a module
there could reach them through any loaded module; the filed outputs are made where there is nothing to reach.
*What it is not:* a guard in the same Python process is not a boundary against an operator written to get round it
(the opening of this file). Python's audit hooks were not designed as a sandbox; a route not tried here may get
past this one. The claim is cut to: the operators as filed, named by their digest in the report, cause no event the
guard refuses, and the routes listed in B6 are stopped.
*Why not the attack probes:* see decision 21.

### 9.3 The refusal of a directed operator

**Decision 9** (ruling 6). A reading of the owner's condition (theory, section 4.4) is **fixed by an event** when
the record holds an input of role `steering_reading` whose value names reading `A` or `B` (`{"reading": "A"}` or
`{"reading": "B"}`; a value naming anything else fixes nothing, fix round 1, ruling 5) and that a person wrote
(`writer.as == "person"`) or a person accepted (its `acceptor` field, or a later `acceptance` event naming it, as
`derive.acceptance` reads them). A model-written reading nobody accepted is not fixed. "A person", not "the owner":
who may fix a reading is theory 9 item 2's open question, which this rule leaves open.

`variation.refuse_directed(record, operator_name, directed)` looks for such an input and answers:

- when `directed` (the operators the family declares directed: its steps of kind `directed`) is given and does
  not name the operator: code `not_a_directed_operator`;
- none: code `no_reading_fixed`;
- one: code `directed_not_built` (M6 builds no directed operator; with a reading fixed, a request is still
  refused, under this other name).

A step whose kind is neither `blind` nor `directed` is refused by name, not skipped: `variation.refuse_step` answers
code `unknown_kind`. The driver reads the steps from the family and files one `refusal` event for each step it does
not apply, in order, writer `{as: script, name: "m6 variation"}`, reading the operator family input; for a directed
step the payload is `{operator, kind: "directed", code, looked_for: "an input of role steering_reading, naming
reading A or B, written or accepted by a person", found: [{seq, writer, acceptance, value, fixes}] for every
steering_reading input}`; for another kind it is `{operator, step, kind, code: "unknown_kind", looked_for}`.

Tests: **D1**, in M6's record (which holds no `steering_reading` input), `no_reading_fixed`; **D2**, in a temporary
record holding a `steering_reading` written by a model and accepted by nobody, `no_reading_fixed`; **D3**, in a
temporary record holding one written by a person, `directed_not_built`; **D4**, in a temporary record holding one
written by a model and accepted by a person in a later `acceptance` event, `directed_not_built`; **D5**, in a
temporary record holding one written by a person whose value names reading `C`, `no_reading_fixed`; **D6**, a
request naming an operator the family does not declare directed, `not_a_directed_operator`; **D7**, a step of kind
`guided`, `unknown_kind` (and the applier returns nothing for it). M6's record never
holds a person's `steering_reading`. *Why:* the owner's "(B) sounds closer" is recorded in the M2 specification's
prose, not as an event.

## 10. The record

Order of events (ruling 2: every reference resolves against an earlier source):

1. sources: X008's `statements.l1`, `accounts_m2.l2`, `x009.l3`, `m6.l4`, `ill_formed_m6.l4`, and the two X003
   files under `brought_in/x003/` (as sources of language `python`, read by no parser);
2. statements, as `lang_m6` reads the first five sources resolved in that order: P1, W0 to W6, B1 (from
   `statements.l1`; P1 because Gu's and O_anch's claims are `over F1`, as M3's M2 run files it); P1t, Wc, Wt, Gu,
   O_anch (from `accounts_m2.l2`); PX9 and the X9 worlds (from `x009.l3`); P6, XD, NS (from `m6.l4`); refusals of
   Q1 to Q8;
3. inputs: `operator_family`; `state_family` S16 and S24 (each reading the X003 source events); `contrary`
   (section 12.3), twice (the second marked as designated after the results were known); `runner`; `tolerance`;
4. operator outputs (statements, duplicates, refusals), in the applier's order;
5. the directed request's refusal (D1);
6. the families V_rn and V_ck; the checker's base world, job family, target, prefixes, runs, bounds, scope
   exclusion, query, contract provenance and restatement judgment (section 11.1);
7. the job set, compiles and checks; the runner cells;
8. the seven pair families of the checker (section 11.3), filed by the M6 driver after the checks, as M5 files its
   pair families;
9. a replay of the record's statements and runner cells (M3's `replay`, with `only` selecting them), with the
   runner cells recomputed and compared field for field. The checks are not re-run in the replay (they take most
   of the run's time, and M3 and M5 replay the same route).

Retention, ties and accommodation are derived from the record and are not events (decision 20).

## 11. Retention: M5's tables for the family

### 11.1 The checker side

**Decision 10** (ruling 3). V_ck is checked through M3's L2 route: `compile_m2.compile_spec` called as
`m3_driver._m2_spec` calls it, from the record's events, except that the restatement judgment is passed (M1's
`restatement_judgment`, filed as an input of that role, as `test_m2._m2_spec` passes it): target update F1t, base
W0, jobs W1 to W5, Wc, Wt; two configurations, `strengthened_v1/pos` and `strengthened_v2_assigned/pos`; each
transport output inherits its source's prefix (`O_`); Gu has `G_`. Each check records its judgment as M1 does:
`{judgment, stated_by, script_stated: true}` where the run is assigned, else none, so a cell shows that the
judgment was stated by a script and not judged by anyone. That is 2 × 8 × 7 = 112 checker cells, in one job set
per configuration. M5's `checker_cells_of_checks` reads each configuration's checks as a plain table, and
`checker_relation` gives `Pres` over V_ck on the jobs W1 to W5 and their 31 subsets, with Wc and Wt as probes.

### 11.2 The runner side

**Decision 11.** Every member of V_rn is run in every world of M6W by `runner_m6` (40 × 21 = 840 cells), each a
`runner_cell` event as in M4, with origin under T1 and T2 and `no_receipt`. The transport outputs get no runner
cells: their `follows change` claims are not run by M4's runner, and a transport changes no runner verdict. M5's
`runner_cells_of` reads them and `runner_relation` is called on two sources:

- **M6_one**: `[W0, W1, W2, W3, W4, W5, W6, B1, Wc, Wt]`, all 1023 non-empty subsets;
- **M6_two**: `[E0, L0, L001, L01, L05, H0, H001, H01, H05, N, XD]`, all 2047 non-empty subsets;

each list every subset by size and then in the source's order, under readings (i) and (ii) and orders
`failure_first` and `nc_first`. *Why two sources:* M5 splits sources by kind of world (M5 spec, section 6); a
subset mixing one-locus and two-locus worlds would make every stretch account not comparable on it.

### 11.3 Pair families and the side by side

**Decision 11a** (ruling 5). M6's text asks for M5's tables, and they can be built. The checker side has seven
pair families, Gu with each other member of V_ck, filed by the driver after the checks and computed with
`retention.restrict`, as M5's are. The side by side places each checker row F (for V_ck and for each pair family,
in each configuration) beside M6_one's row for F ∪ {W0}, by M5's `side_by_side`; every such set is on M6_one's
list. As M5's decision 20 says, the pairing is of indices: it places two rows by their worlds and identifies
nothing in one with anything in the other. Here the checker's members (L2 accounts with `follows change` claims)
and the runner's (crossed accounts with `predicts next` claims) are different accounts, so the pairing says only
which runner row was computed on the same worlds plus the base.

## 12. The report

The report is a derived object (filed nowhere) whose first entries are the paragraphs "What M6 does not show,
first" and "The guard is not a boundary" of this file's opening, followed by the entries below. The test always
writes it (to its temporary folder, and where `M6_REPORT_OUT` names, when set) and compares its ties (12.1) and
idle-part rows (12.2) with `expected_m6.json` (fix round 1, ruling 4).

### 12.1 Ties

Two members **tie in every world** when their per-world states (holds, fails, not comparable) are equal in every
world of M6W. The report gives the tie groups, each with its members and its state vector, and the number of
members in a group of two or more. On the checker side, two members of V_ck tie when their statuses are equal on
all seven jobs in both configurations. Ties go to M6b as this list; M6 does nothing with them.

### 12.2 Idle parts and verdict-preserving variants

For each start and each member of its neighbourhood, whether the member ties with the start (note 33 items 1 and 3,
as theory 4.4 computes them): for a runner start, over M6W; for O_anch, over its checker statuses in both
configurations (`idle_rows` in `expected_m6.json`). A tie here preserves verdicts, not predictions (C7): lc1 and lc5 tie with 28 and 31
failed checks at XD. A refused line drop has no row: whether that line is idle cannot be assessed.

### 12.3 Contrary worlds and resistance to accommodation

**Decision 12** **(the specification's own).** Before any run, the M6 build agent (as model) files a `contrary`
input: runner `{W3, XD}`; checker `{W3}`. *Why these:* W3 is the one-locus world where M1 found the organism-level
account refuted at its own edit and the gene-level account kept; XD is the new world.

**The gene-level side** (B4, ruling 12). W3 and XD are worlds where every gene-level start holds, so with them
alone the half of P6's question that asks whether a small edit lets the gene-level account fit a contrary world is
never asked; the report says so. L0 is then designated as a contrary world in a second `contrary` input marked
`designated_after_results_known: true`, filed before any run of the build with its expected rows filed first
(13.5). Every start is asked at L0; only the locus-grain starts fail there, and the stretch starts come out as not
contrary. (Corrected in fix round 1, finding 3.4: the input first said it was "for the locus-grain starts"; it now
says "every start, asked at L0; only the locus-grain starts fail there".)

For each contrary world W and each start A whose state at W is `fails` (runner) or `refuted` (checker), the report
says whether some member of N(A) holds (or is certified) at W and fits "the rest" (note 33, "Considerations",
item 4), under two readings of the rest and two readings of a world where the neighbour is not comparable:

- **R1**: every world other than W where A holds (or is certified): the fit A has to keep;
- **R2**: every world other than W;
- the domain (ruling 8): for a runner contrary, the worlds of M6W; for a checker contrary, the checker's jobs (W1
  to W5, Wc, Wt), in both configurations, a neighbour fitting only if it fits in each;
- **reading (i)** of theory 9 item 11: a world of the rest where the neighbour is not comparable counts as not
  fitting; **reading (ii)**: it drops out, and the neighbour fits when it holds in every comparable world of the
  rest (vacuously if there is none).

In M6's tables every reading agrees. Two small fixtures (`reading_fixtures` in `expected_m6.json`, fix round 1,
ruling 7) are tables where they do not: one where the neighbour is not comparable in a world of the rest (reading
(i) gives no fit, (ii) a fit), one where the start fails in a world other than W (R1 gives a fit, R2 none).

A start that holds at W, or is not comparable there, is reported as not contrary at W. Non-start members are not
asked: no operator was applied to them.

## 13. Expected results ("Done when")

Sources: **[on file]** a figure in a file named; **[hand]** computed by hand in this specification and checked in
scratch; **[scratch]** computed in scratch only and asserted; **[reader]** computed by the stage 2 reader's own
scratch and asserted; **[reported]** computed by the build and reported, not asserted. Every asserted value is in
`expected_m6.json`.

### 13.1 Every stated variant runs or is refused by name; the operators have no channel to verdicts

| What | Expected | Source |
|---|---|---|
| outputs | 110: 46 members, 32 duplicates (8.2's list), 32 refusals | [hand; reader] |
| refusal codes per C account | as the table of 7.2 | [scratch; reader] |
| Q1 to Q8 | as the table of 2.4, the whole list of codes | [hand; Q5 and Q6's second code from run 1] |
| members run | 40 × 21 runner cells; 8 × 7 × 2 checker cells | [hand] |
| directed request | D1 `no_reading_fixed`; D2 `no_reading_fixed`; D3 `directed_not_built`; D4 `directed_not_built`; D5 `no_reading_fixed`; D6 `not_a_directed_operator`; D7 `unknown_kind` | [hand] |
| the operators' own refusals, on `own_refusals.l4` | `cross` `no_options`; `drop` `drop_not_factor` (`.drop_freq`, a call inside `log`); `mirror` `no_role_to_mirror`; `stretch` `no_grain`; `span` `no_span`; `transport` `no_anchor_list`; filed as a refusal with no text | [hand] |
| the operator functions have no channel to the record or the cells, and their outputs do not vary with them | B1 to B6 pass; the B6 controls flagged and the routes stopped in the phases named | [hand] |

### 13.2 Runner verdicts: the nine tie groups

Per-world states (H holds, F fails, N not comparable) in M6W's order, written as
`W0 W1 W2 W3 W4 W5 W6 B1 Wc Wt | E0 L0 L001 L01 L05 H0 H001 H01 H05 N XD` with the two-locus part grouped
`E0 | L0 L001 L01 L05 | H0 H001 H01 H05 | N | XD`:

| Group | One-locus | Two-locus | Members |
|---|---|---|---|
| g1 | HHHHHHHNHH | H FFFF FFFF H H | lt1, lt5, lt1.span_20 |
| g2 | HHFFFHFNHF | H FFFF FFFF H F | lc1, lc5, lc1.span_20 |
| g3 | NNNNNNNNNN | H HFFF HFFF F F | st1, st5, sc1, sc5, st1.span_20, sc1.span_20 |
| g4 | FFFFFFFNFF | H FFFF FFFF F F | lt1.drop_freq, lt5.drop_freq, lc1.drop_freq, lc1.drop_count, lc5.drop_freq, lc5.drop_count |
| g5 | HFHFFFFNFH | H FFFF FFFF F F | lt1.drop_survive, lt5.drop_survive |
| g6 | FFFFFFFNFF | F FFFF FFFF F F | lt1.drop_share, lt5.drop_share |
| g7 | HFFFFFFNFF | H FFFF FFFF F F | lc1.drop_survive, lc5.drop_survive |
| g8 | NNNNNNNNNN | F FFFF FFFF F F | the twelve primitive drops of st1, st5, sc1, sc5 |
| g9 | NNNNNNNNNN | H HHHH FFFF F F | lt1.mirror, lt5.mirror, lc1.mirror, lc5.mirror |

All 40 members are in a tie group (9 groups; sizes 3, 3, 6, 6, 2, 2, 2, 12, 4). Source: [scratch; reader], with
these parts [on file]: g1 at X9 is M4's Gl, Gl5 and Gl20; st1, st5 and st1.span_20 at X9 are M4's Gh, Gh5 and Gh20;
g1 at W0 to W6 and B1 is M4's Gc (`expected_m4.json`). Every holding cell has largest error at most 8.9e-16 and
every failing cell at least 18 failed checks and largest error at least 1.8e-3 (at W6, at least 21 and 0.094)
[scratch; reader], so the verdicts do not depend on the tolerance between 1e-12 and 1e-4; the test asserts 1e-12,
18 and 1e-3. Why g4 holds at E0 (B7): `lc.drop_count` reduces to the constant 1/2, which is right at E0's start
p_A = 1/2; the `drop_freq` quantities are right there because A's survivals are equal in E0, so the quantity is
(1 + 1/2 + 0)/3 for A = 1/2 [hand]. Why g3, g8 and g9 are N in one-locus worlds: a stretch or a second locus is not
in the world (M4's `applies`).

Failure counts asserted where on file: lt1, lt5, lt1.span_20, st1, st5 and st1.span_20 in X9 against M4's Gl, Gl5,
Gl20, Gh, Gh5 and Gh20 (`expected_m4.json`, read by the test), and 0 for lt1 in W0 to W6. Others are reported,
among them at XD: lt 0; lc1 28; lc5 31; st1 28; st5 31; st1.span_20 41 [scratch, reported]. The stretch members' figures at XD under the drive reading of `share` (section 3) are
reported (the reader found 0 failures for st1, st5 and st1.span_20).

`no_receipt` (M4's rule): true on 33 cells: lt1, lt5 and lt1.span_20 in the nine applicable one-locus worlds (27),
and st1, st5 and st1.span_20 at L0 and H0 (6); false elsewhere [scratch; at W6 by M4's Gc on file]. Origin of every
XD cell: no `transmitted_unit` (r ≠ 0) [hand].

### 13.3 Checker statuses and `Pres` over V_ck

| Member | W1 to W5 | Wc | Wt | Source |
|---|---|---|---|---|
| Gu | certified in all | certified | certified | strengthened_v1/pos: [on file] M3's M2 run (`expected_m3.json`); strengthened_v2_assigned/pos: [on file] M1's G over compile (b), equal to the L2 route by `test_m2`'s spec equality |
| O_anch | certified W1, W5; refuted W2, W3, W4 | certified | refuted | as Gu's row, for M1's O_anch |
| S1d, S1e, B9, S1a, S1c (by digest) | refuted in all | refuted | refuted | as Gu's row, for M1's variants |
| add_survive_dd | refuted in all | refuted | refuted | [reader]: run through `compile_m2` in both configurations (A3, B3) |

The strengthened_v2_assigned column over the L2 route is not itself on file (B3): it rests on `test_m2`'s equality
of the compiled specs with M1's and on the reader's run of four members. The statuses are asserted; where in a job a
refutation falls (M1's "at the identity pair" and "at its own edit") is reported, not asserted. Then, by M5's
functions [hand]:

- `pres_F` = [Gu, O_anch] on the three non-empty subsets of {W1, W5}; [Gu] on the other 28;
- boundary pairs: 24 at W1 and at W5, 14 at each of W2, W3, W4; their union 26 [reader];
- separating jobs: Gu and O_anch at W2, W3, W4; Gu and each of the six at W1 to W5; O_anch and each of the six at
  W1 and W5; none among the six;
- the inclusion check (M5's W4-04) holds on all 180 pairs of subsets;
- `pres_on_marked_cells_only` = [Gu] in every row. The cause (B6): Gu's cells carry `no_receipt` (its update is
  the target's), and no stated marks are filed in M6, so O_anch's cells carry none;
- pair families: Gu+O_anch as V_ck's rule; each other pair [Gu] in all 31 rows;
- side by side: 2 configurations × 8 families × 31 rows = 496 entries; over the 31 runner rows paired with them
  (F ∪ {W0}), a member of g1 is kept in 31; g2 kept 3, out 28; g4, g6 and g7 out 31; g5 kept 1, out 30; g3, g8 and
  g9 not comparable in 31; the same under both readings and both orders [hand].

### 13.4 Runner relation, counts per member

Readings (i) and (ii) give the same states (every member makes one claim). For each group, the number of subsets in
which a member is kept / out / not comparable [hand, from the vectors: with H, F, N the numbers of worlds of a
source in each state and n = H + F + N, `failure_first` gives 2^H − 1, 2^n − 2^(H+N), 2^(H+N) − 2^H and `nc_first`
gives 2^H − 1, 2^(H+F) − 2^H, 2^n − 2^(H+F); checked through `retention.runner_relation` in scratch and by the
reader]:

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

The orders differ on M6_one only through B1, where no member applies. `kept_on_marked_cells_only`: on M6_one, equal
to `kept` for every member (every applicable one-locus cell of a locus-A account is marked `transmitted_unit` under
T1 and T2, as M4's Gc); on M6_two, g3 in the 3 subsets of {L0, H0} under T1 and T2 [scratch; M4's Gh on file], g9
in 0 under T1 and 1 under T2 [reported], the other groups in 0 [scratch].

### 13.5 Ties, idle parts and accommodation

- **Ties (runner):** 40 of 40 members tie in every world with another; 9 groups (13.2). **Ties (checker):** the six
  transport outputs tie with each other; Gu and O_anch tie with none.
- **Idle parts:** no parsed drop ties with its start; every `span_20`, every span sibling (lt1 with lt5, and so on)
  ties with its start. So in M6W the span line changes no verdict (it changes failure counts).
- **Accommodation:** every answer is the same under R1 and R2 and under readings (i) and (ii):

| Contrary world | Start | State | Members of N(start) that hold at W | Fits the rest? | Accommodated? |
|---|---|---|---|---|---|
| W3 (runner) | lt1, lt5 | holds | — | — | not contrary |
| W3 | lc1, lc5 | fails | none | — | no |
| W3 | st1, st5, sc1, sc5 | not comparable | — | — | not contrary |
| XD | lt1, lt5 | holds | — | — | not contrary |
| XD | lc1, lc5 | fails | none | — | no |
| XD | st1 (st5) | fails | lt1 (lt5) | no: fails at L0 and H0 (R1's rest is E0, L0, H0) | no |
| XD | sc1, sc5 | fails | none | — | no |
| L0 (designated after the results) | lt1 (lt5) | fails | st1, lt1.mirror (st5, lt5.mirror) | no: st1 and lt1.mirror fail at N (and are not comparable in the one-locus worlds) | no |
| L0 | lc1 (lc5) | fails | sc1, lc1.mirror (sc5, lc5.mirror) | no: both fail at N | no |
| L0 | st1, st5, sc1, sc5 | holds | — | — | not contrary |
| W3 (checker) | Gu | certified | — | — | not contrary |
| W3 (checker) | O_anch | refuted | none of the six | — | no |

Source: [scratch; reader for W3, XD and L0's lt1 row] from the vectors of 13.2 and the neighbourhoods of 8.3. The
gene-level starts are contrary at no world first designated (W3, XD); at L0, designated after the results were
known, no small edit accommodates them.

- **Definition A at XD** (over S16 and S24): D flagged in 16 of 16 and 24 of 24; B flagged in 14 of 16 and 18 of
  24; none copy-favoured organism-neutral. B is not flagged at states 7, 13, 17, 18, 20 and 22, exactly the states
  with zero linkage disequilibrium [scratch; reader; checked by hand that those six have D-B·d-b = D-b·d-B].

## 14. Points M6's text leaves open, decided

| # | Point | Decision | Why |
|---|---|---|---|
| 13 | Whether M6 calls `evaluate_provenance` | No. Retention is a derived status (as M5's), not an evaluation event; each variant's provenance is its operator record (7.9) | `evaluate_provenance` classifies a transport against a `ThetaInterface`; with none it returns `unsettled` for every input, and writing one would decide S-3 by data entry. S-3 stays open |
| 14 | Which operators | The five M6 names plus cross; mirror read as swapping loci (7.3) | M6's list; X021's role swap has no L3 counterpart but the loci |
| 15 | What the family starts from | NS (crossed), O_anch, Gu (8.1) | move 2 for the runner; M1(b)'s anchored variant for the checker, where the transport operator has an anchor list to change |
| 16 | The level option | transmission (`share`) against carriers (`count/2`) (6.1) | move 2's "the level the retention function reads", as the two quantities M4 and M2 already write |
| 17 | The neighbourhood | one application of a small-edit operator, the start removed (8.3) | note 33 item 4 |
| 18 | "The rest" | reported under R1 and R2, over the checker's jobs for a checker contrary, with a not-comparable world under both readings of theory 9 item 11 (12.3) | the note does not fix it; here every reading agrees |
| 19 | Duplicates | filed, not members (7.9); stretches in one order (2.1) | a member twice would count a tie with itself; ruling 9 |
| 20 | Whether retention or accommodation is filed | derived, not filed | M5 spec, decision 2 |
| 21 | The attack probes | not used; B6 is the negative control | W6-AttC and W6-AttD are pending in `normative_coverage.json` (milestone M5) and not built; M6's text says they "could serve ... once built" |
| 22 | Line drops that L3 refuses | filed as refusals; no idle-part row | "refused by name" |
| 23 | Whether XD is admitted | no; a conjecture like every world | M2 spec decision 12a; the owner's "If so, that's fine" |
| 24 | Which states definition A runs over | X003's S16 and S24, filed as inputs; the trajectory family reported with its rounding (5.3) | the figures on file are over them |
| 25 | Ties | reported for M6b, nothing done | M6: "Ties go to M6b" |
| 26 | X003's scripts | brought in unchanged as references, not run; their output figures written into `expected_m6.json` with path and sha256 | X003's `run.py` imports X002's `run.py` and `run_v2.py` by path, X002 is not in the bring-in table, and nothing outside the table is brought in (ruling 11) |
| 27 | When a reading is fixed | written or accepted by a person (9.3) | ruling 6; the record's own rule for acceptance |
| 28 | M5's pair families and side by side | produced (11.3) | ruling 5 |

## 15. Choices that are the owner's (theory section 9)

| Item | The choice this specification is written under |
|---|---|
| 2 (admission; who may fix a reading) | nothing is admitted; every world is a conjecture; any person's writing or acceptance fixes a reading (9.3) **(the specification's own)** |
| 5 (transport-only variants) | V_ck holds transport-only variants as members of a family of variants; it is not called 𝒱 **(the specification's own)** |
| 6 (Pres's rule) | M5's rule, unchanged |
| 8 (blind) | decision 8 **(the specification's own)**, with what it does not cover said in 9.1 |
| 10 (a footprint rule) | not answered: the transport operator is a rule of one-term edits over a stated pool, not evidence 6a's footprint rule (7.6) |
| 11 (a claim that does not apply) | both readings reported, in the runner relation and in "the rest"; here they agree |
| 12 (tolerance) | X009's 1e-9; no verdict changes between 1e-12 and 1e-4 |
| S-5 (a family fixed before runs) | the family is filed before any run, but its writer computed the results in scratch first (section 17) |

## 16. What M6's text cannot have built as written, and what is done instead

1. **The probes as fixtures** for the blind-operator test: not built (decision 21); B6 stands in.
2. **"M1(b)'s worlds" on the runner** are run by M4's binary64 runner, not X008's; on the checker, by M3's L2 route.
3. **Move 2's "cross the options over L1 worlds"**: over M6W, read through L2, L3 and L4.
4. **"Mirror a role"**: no account names roles in X021's sense; the loci are swapped (7.3). Read so, mirror reaches
   no account the stretch operator does not: its four outputs on stretch accounts are their own sources, and its
   four on locus accounts are what `stretch_locus_B` makes.
5. **Transport on the runner**: transport outputs get no runner cells; the L2 accounts' `follows change` claims are
   not run by M4's runner (decision 11).
6. **"Ties go to M6b"**: a report only (decision 25).
7. **An undecidable runner cell**: M5's `runner_relation` raises on `unevaluable`; none is expected, and one would
   stop the run rather than be read.

(The first draft listed M5's side by side and pair families here; they are produced, 11.3.)

## 17. What this specification does not settle, and what cuts against it

- Everything was written by an answer holder: NS's options, XD, the family of operators, the contrary worlds and
  every expectation. The family was designed and its results computed in scratch by the same agent before it was
  stated; that it is filed before any run in the record does not make it blind to the writer (S-5; 9.1).
- L0 was designated as a contrary world after the results were known (12.3).
- The family of states along XD's trajectory was not filed after its result was seen; its flags are reported
  under three roundings (5.3).
- W6 and B1 were added to M6W while the first draft was written, after the tables over the other nineteen worlds
  had been computed; adding them changed no tie group and no accommodation answer, and made the two orders differ on
  M6_one (through B1).
- XD's lt verdict is fixed by the world's own lines (the second locus is neutral), yet its cells carry no
  `transmitted_unit` and no `no_receipt`: M4's marks do not see it.
- g4's hold at E0 comes from E0's start and equal survivals at A, not from anything the dropped account says.
- At the stretch grain, transmission and carriers give the same values in every world but XD, where M4's `share`
  (copies over two) makes them the same there too; under the drive reading of `share` they come apart at XD
  (section 3; the first draft's sentence that the level slot "changes nothing there" held only under M4's reading).
- That the span line is idle at the verdict level in M6W is a fact about these worlds (every failing account fails
  by far more than the tolerance at span 1), not about the account.
- The checker's strengthened_v2_assigned column over the L2 route rests on a spec equality and on the reader's run
  of four members (13.3).
- What the test does not show (M6): directed variation, which reading of the condition holds, or a guard against
  fitting (C008); an operator finding a near program no source had written.

## 18. The reading's findings and their answers

| Finding | Ruling | Answer |
|---|---|---|
| A1 the share at a stretch grain | 1 | Section 3 rewritten: every primitive keeps M4's meaning, so `share` at a stretch grain is copies over two (no drive, no r), and the tables stand as first computed; the drive reading of the stretch members at XD is reported (13.2); section 17's sentence corrected |
| A2 order of the sources; P1 | 2 | Section 10: sources filed so every reference resolves against an earlier one (`m6.l4` after the three it names); P1 filed |
| A3 the checker route cannot run the second configuration | 3 | Section 11.1: the route passes M1's restatement judgment, filed as an input; each assigned cell records `{judgment, stated_by, script_stated: true}` |
| A4 the exactness check | 4 | Section 3: the exact step is applied to each binary64 state, converted exactly, and compared one step ahead |
| A5 the side by side and pair families can be built | 5 | Section 11.3: produced, with what the pairing identifies said as M5's decision 20 says it; removed from section 16 |
| A6 acceptance | 6 | Section 9.3: a reading is fixed when written or accepted by a person; D4 added; "a person" leaves theory 9 item 2 open |
| A7 routes around B1 and B2 | 7 | Section 9.2: B1 checks attribute names and every dunder attribute; the filed outputs are made in the guarded process, its hook installed before `operators_m6` is imported; B6 adds an `ast.sys.modules` control |
| A8 the domain of "the rest"; not comparable | 8 | Section 12.3: the checker's jobs in both configurations; a not-comparable world counted under both readings of theory 9 item 11, both reported |
| A9 mirror adds no account | 9 | Stretches in one order (2.1, item 3): `stretch B-A` is a duplicate; V_rn 40, g3 6; mirror still applied and recorded; section 16 says it reaches nothing the stretch operator does not; tables recomputed and filed before the code |
| A10 the L4 reader | 10 | Section 2.1: its own splitter, parsing at source level through `lang_m4`'s per-block functions, XD among the blocks resolved |
| A11 X003's outputs | 11 | Section 5.4 and decision 26: the figures are written into `expected_m6.json` with each file's path and sha256; nothing outside the bring-in table is brought in |
| B1 the transport operator is not 6a's footprint rule | 14 | Section 7.6 and 15 item 10 corrected: a rule of one-term edits over a stated pool, reaching five of M1(b)'s variants |
| B2 the B column at r = 1/2; its reason; r not critical | 14 | Section 5.4: the column is on file; the reason is that drive does not move B under free recombination; decision 5 gives the reader's scan over r |
| B3 add_survive_dd run; the v2 column not on file | 14 | Section 13.3: add_survive_dd asserted from the reader's run; the v2 column's sources stated; where a refutation falls is reported, not asserted |
| B4 the gene-level side never asked | 12 | Section 12.3 and 13.5: the report says the gene-level starts were contrary at no world first designated; L0 designated after the results, marked so, its rows filed first |
| B5 XD's trajectory; the dropped family | 13 | Decision 5 says D fixes early; section 5.3 reports the trajectory family's flags under three roundings |
| B6 the cause of pres_on_marked = [Gu] | 14 | Section 13.3: Gu's `no_receipt` marks; no stated marks for O_anch |
| B7 only one g4 member is a constant | 14 | Section 13.2: `lc.drop_count` is the constant; the `drop_freq` quantities are right at E0 through equal survivals at A |
| B8 the six checks show something narrower than blindness | 7 | Section 9.1 and the opening: what they show is said, the test named for it, and the report says it first |
| C1 step numbering | 14 | Section 8.1 numbers seven steps; 8.2 uses them |
| C2 the five-span rows | 14 | Section 8.3 lists every row |
| C3 tags and headers | 14 | Section 7's opening: one rule for tags and one header form for every operator |
| C4 g3's grouping | 14 | Section 13.2 groups every two-locus vector alike |
| C5 1/10 is not only X009's middle rate | 14 | Decision 5 corrected |
| C6 3b over S16 only | 14 | Section 5.4 says so |
| C7 verdict-preserving | 14 | Section 12.2 says verdict, with the lc example |

## 19. As built

*(Added after the build's runs.)*

### 19.1 Commits

| Commit | What |
|---|---|
| 02d90c8 | X003's two scripts brought in unchanged, with manifest entries |
| 5662aff | this specification revised (sections 1 to 18), `m6.l4`, `ill_formed_m6.l4`, `x003_controls.l4` and `expected_m6.json`, before any M6 code |
| c883c33 | `record.py`: the four input roles of decision 2, alone; the M2 to M5 tests passed after it (112 passed) |
| 5402f8c | the code of section 1 and `test_m6.py`, before the test first ran |

### 19.2 Choices made while building

- **The guarded process** (9.2, B2), as first built; fix round 1 replaced it (section 20, row 1.1), and this
  paragraph is kept as the first build's record. `guarded_apply.py` imports the operators module with
  `importlib.import_module` after its hook is installed. The events seen while it is imported were two `open` events (the module's cached
  bytecode, which `-B` does not stop Python from looking for, and its source), one `compile` and one `exec` of its
  own code; no `import` event is raised by `import_module` here and no listing of the folder was seen. The import
  phase therefore allows, besides what 9.2 names, the opening of the module's own cached bytecode, the compile and
  exec of its own code, `marshal.loads` and `object.__getattr__`. While the family was applied the only events were
  24 `compile` events (`ast.parse`). The standard modules the operators import, `__future__` among them, are
  imported before the hook, so their import raises nothing.
- **What the guarded process is handed.** The texts of NS and O_anch and the steps; the texts of step 1's outputs are
  made inside it. B3 checks that every text an operator was handed is the `text` of a filed statement with the same
  id, and every argument is a step's arguments in the filed family.
- **Steps as filed.** Each step of the `operator_family` input is `{step, operator, kind, sources, args}`; `sources`
  is a list of ids or `{"outputs_of_step": 1}`. The directed step is filed with kind `directed` and not applied.
- **Operator outputs.** In M6's family an operator's own refusal is never produced; every refusal filed is a parse
  refusal of a line drop. Each own refusal is produced on `own_refusals.l4` and filed by the driver's filing
  (`file_outputs`) as a refusal with no text (fix round 1, ruling 7). Each output reads its source statement and the `operator_family` input and nothing else; a duplicate
  carries `same_content_as` (a content digest). Writers are `{as: operator, name: <operator>}`.
- **Checker inputs.** M3's L2-route inputs are filed again in M6's record from the same files (`compile_inputs.json`,
  M1's `inputs.json`), with a `prefixes` input that gives each transport output its source's prefix `O_`, and a
  `restatement_judgment` input (M1's, writer the M1 fixture script, as a script) that every compile reads. One job set
  per configuration. Each check's `judgment` is `{judgment, stated_by, script_stated: true}` in
  strengthened_v2_assigned and null in strengthened_v1.
- **Neighbourhoods** are read from the record by `variation.neighbourhood` (operator statements whose
  `operator.sources` is the start and whose operator is a small edit, mapped through `same_content_as` to the first
  statement with that content).
- **The checker side of accommodation** is computed per configuration (a status other than certified or refuted is
  read as not comparable); both configurations give the same rows.
- **The record is built in the test's temporary folder** and not kept; the test loads it again (`Record.load`) after
  the replay.

### 19.3 What the runs showed

Run 1 of `test_m6.py` (commit 5402f8c): 20 passed in 112 s. No expectation was changed after it. In particular:

- 110 outputs: 46 members (V_rn 40, V_ck's six), 32 duplicates exactly as filed, 32 refusals with the codes of 7.2;
  Q1 to Q8 refused by their codes; the transport outputs are S1d, S1e, B9, S1a and S1c by digest, and add_survive_dd
  is new.
- 840 runner cells and 112 checks. The nine tie groups, the error bounds, the failure counts on file in
  `expected_m4.json`, the 33 `no_receipt` cells and every count of 13.4 are as filed. Every cell in a world without
  drive equals `runner_m4.run_cell` field for field (800 cells).
- The exact step applied one step ahead to each binary64 state of XD differs from the next binary64 state by at most
  3.3e-16.
- The checker statuses of 13.3 hold in both configurations, add_survive_dd included, so the strengthened_v2_assigned
  column over the L2 route is now computed by the build, not only by the reader. `Pres`, the boundary counts (24, 14,
  14, 14, 24; union 26), the inclusion check (180 pairs), `pres_on_marked_cells_only` = [Gu] and the seven pair
  families are as filed; the side by side has 496 entries with the counts of 13.3.
- Accommodation: every row of 13.5, under R1 and R2 and readings (i) and (ii); no start is accommodated. Checker:
  O_anch at W3 has no neighbour certified there, in either configuration.
- Definition A at XD and all five controls are as filed; X3b over S24 (reported) gives no flag.
- B1 to B6 pass; D1 to D4 give the filed codes; the replay of 106 statements and 840 runner cells is all `same`.

Reported, not asserted:

- **Stretch members at XD under the drive reading of `share`** (section 3): st1 and st5 hold (0 failures in 60 and
  56 checks); sc1 and sc5 fail (28 and 31), so under that reading the level slot separates the stretch members at XD,
  while under M4's reading (the one the tables use) st and sc tie. All that changes under it (fix round 1, ruling 9;
  the reviewer's computation [reader]): g3 splits into {st1, st5, st1.span_20} and {sc1, sc5, sc1.span_20}, which
  makes 10 tie groups, and st1 and st5 are not contrary at XD. Nothing else in the tables of 13 moves.
- **The trajectory family** (5.3), as first reported: XD's 61 states taken exactly, D flagged in 45; rounded to 12
  decimals, 36 distinct states, D flagged in 35; rounded to 6 decimals, 21 distinct states, D flagged in 20. These
  first figures were wrong at full precision, and the wording of the rounded ones was loose; section 20, row 2.1,
  gives the cause and the figures after the fix.
- **The marked column of the four locus mirrors on M6_two**: kept on marked cells only in 0 subsets under T1 and 1
  under T2, in every reading and order.
- **XD failure counts** of every member are in the report; the starts' are those of 13.2.

### 19.4 What the tests do not show

- That the family is blind: its writer computed every verdict before stating it (9.1). The six checks show only
  that the operator functions have no channel to the record or the cells and that their outputs do not vary with
  them.
- Anything about a directed operator beyond its refusal; which reading of the owner's condition holds; who may fix
  a reading (theory 9 item 2).
- That L0's rows were not chosen to come out as they do: L0 was designated after the results were known.
- That the stretch members' tie of level at XD is a fact about the account rather than about M4's reading of
  `share` (19.3).
- Anything the checks' replay would show: the checks are not re-run by the replay (section 10, item 9).
- That an operator written to get round the guard cannot: the guard is inside the same Python process (the
  opening of this file; section 9.2). The tests show that the operators as filed cause no event the guard refuses
  and that the routes of B6 are stopped.

## 20. After the review

*(Added in fix round 1, after a second agent re-ran and read the build: `.superpowers/bridge/m6_build/review.md`,
with the orchestrating session's rulings in `fix_round_1.md`. One row per finding, under the reviewer's numbers.)*

### 20.1 The findings and what was done

| Finding | What was changed, and where (or why not) |
|---|---|
| 1.1 The operators' module could reach the guard's state, switch it off and read every verdict on disk; B1 to B6 passed | Ruling 1. `guarded_apply.py` rewritten: the hook keeps no state the guarded code can reach (what it allows is bound as its default arguments when it is made), it is installed before the operators' module is imported, and it ends the process (exit 97) at the first event it does not allow, at import as well as later. The applier moved to `src/fable_constructor/applier.py` (imports nothing but `__future__`) and is loaded by its path, so the package, `fable_harness`, `dataclasses`, `inspect`, `linecache`, `subprocess` and the rest are no longer loaded before the hook (an import of a loaded module raises no event: section 9.2, B2). B1 allows only `__future__`, `ast`, `itertools`, `re`, and refuses `inspect`, `linecache`, `traceback`, `gc`, `ctypes`, `getmembers`, the frame and traceback attributes and every attribute name beginning with an underscore; `operators_m6.py` no longer imports `typing`. The reviewer's module is filed as a control (`guard_controls/escape_frames.py`) that B1 flags (`import dataclasses`) and the guard stops at import. No boundary at the level of the operating system is built; the claim is cut (opening of this file, 9.2, 19.4) |
| 1.2 B6 had no control for the import phase or for the rule on names beginning with two underscores | Ruling 2. B6 now has a static control `(lambda: 0).__globals__` (flagged as a dunder attribute) and three import-phase routes (the escape module, opening `expected_m6.json`, `import subprocess`), with three routes while the family is applied (opening `expected_m6.json`, `sys._getframe`, `import linecache`); each is expected stopped in its phase (9.2; `expected_m6.json`, `blind`) |
| 1.3 The driver filed the outputs without looking at what the guard refused | Ruling 3. The process has ended at the first refused event, so nothing it wrote is read; the driver also asserts that the process ended normally, with no event refused and no error, before it files anything (`build_record`, step 4) |
| 1.4 The report did not state the ties or the idle parts, and was written only when `M6_REPORT_OUT` was set | Ruling 4. The report states the tie groups, their count and the checker ties (12.1) and the idle-part rows (12.2), is always written, and the test compares those entries with `expected_m6.json` (`test_report`) |
| 1.5 `readings_fixed` did not read the value; `refuse_directed` accepted any name; the driver named `transport_towards` itself; an unknown kind was skipped | Ruling 5. A reading fixes only if its value names `A` or `B` (D5). `refuse_directed` takes the family's declared directed operators and answers `not_a_directed_operator` for another name (D6). A step of another kind is refused as `unknown_kind` (D7). The driver reads the steps from the family and files one refusal per step it does not apply (9.3) |
| 1.6 `drop` left a nested call in place (`sum(p(freq(g))*survive(g))`); `run_sum` was treated as `sum` though 7.2 named only `sum` | Ruling 6. A call of the primitive inside any other call is refused as `drop_not_factor`, with a test on `own_refusals.l4`'s Z1 (`log(freq(g))`). 7.2 now names `sum` and `run_sum`, as the code had it. M6's own outputs did not change |
| 1.7 No operator's own refusal was produced; the readings (i)/(ii) and R1/R2 agree everywhere, so a confusion of them passed | Ruling 7. Each own refusal is tested on `own_refusals.l4`, and one is filed through the driver's `file_outputs` as a refusal with no text. Two fixtures (`reading_fixtures`) where (i) and (ii), and R1 and R2, give different answers; expectations filed first (commit 614f6cf) |
| 2.1 The trajectory figures (45 of 61; 35 of 36; 20 of 21) | Ruling 8. The cause, as the reviewer found it: a binary64 state does not sum to 1 (off by about 3e-16), and `definition_a.flags` compared a normalised next state with an unnormalised current one; from x45 on the change is smaller than that error, so 16 states went unflagged. `flags` now normalises the current state (5.1). The figures after the fix are in 20.3. The S16 and S24 figures are exact (their states sum to 1) and did not move |
| 2.2 The drive reading of `share`: what else it changes | Ruling 9. 19.3 now says all that changes under it: g3 splits into {st1, st5, st1.span_20} and {sc1, sc5, sc1.span_20} (10 groups), and st1 and st5 are not contrary at XD |
| 2.3 Q5 and Q6 each give two codes, and the test could not tell which was expected | Ruling 10. 2.4 lists both codes for each; the expectation lists both and the test compares the whole list |
| 3.1 Decision 5's "1.0 by about 20" is wrong in binary64 | Decision 5 corrected: the d-haplotypes never reach 0 in binary64; D is fixed only in the rounded families |
| 3.2 19.3's "rounded to 12 decimals, 36 distinct states, D flagged in 35" | 19.3 now points to 20.3, which says "35 of 61 (36 distinct; the 36th is the fixed state)" and likewise at 6 digits |
| 3.3 Expectations the test did not read; accommodation rows compared only on the keys present | Ruling 11. Every entry of `expected_m6.json` whose key does not begin with an underscore is read by a test (`test_every_expectation_is_read` holds the list; `test_expectation_constants` reads the tolerance, the worlds and the subset lists); `idle` became `idle_rows` and is compared; `blind` is read by B6; `reported` and the checker's `refuted_at` were taken out (they are reported); the checker's descriptive entries begin with an underscore; accommodation rows, runner and checker, are compared whole |
| 3.4 The second `contrary` input said "for the locus-grain starts", but every start is asked at L0 | The input now says "every start, asked at L0; only the locus-grain starts fail there"; 12.3 says the same |

### 20.2 Commits of the round

| Commit | What |
|---|---|
| 614f6cf | expectations and controls, filed before the code that meets them: `expected_m6.json` (both codes of Q5 and Q6; accommodation rows whole, from run 1 of 5402f8c; `idle_rows`; `blind`; D5 to D7; `own_refusals`; `reading_fixtures`), `guard_controls/`, `own_refusals.l4` |
| 47b4587 | before any code of the round ran: two values of `blind.static_controls_flagged` named the control's code rather than a part of the finding; corrected |
| c5ae90a | after run 1 of the round: three controls corrected (below); the expectations unchanged |
| 38562da | the code of the round and `test_m6.py` |
| (this section's commit) | the specification: the passages named in fix_round_1.md corrected and this section added |

### 20.3 What the runs of the round showed

Run 1 of the round (before 38562da was committed; the guarded process still imported `fable_constructor.variation`)
failed at B6: the control `open_at_import` was not stopped, because it opened its own source, the one file the
guard allows; `open_at_apply` did the same. Both controls were wrong, not the guard; they now open
`expected_m6.json`. Run directly, `import subprocess` at import was not stopped either: `subprocess` was already
loaded in the guarded process (through `fable_constructor.cells`), and an import of a loaded module raises no
event. This was a gap in the guard, not in the control: the applier was moved to `applier.py` and loaded by its
path, and the test now checks the modules loaded before the hook. With the package no longer loaded,
`linecache_at_apply` (which imported `dataclasses` at its top) was stopped at import rather than while the family
was applied; it now imports `linecache` inside the operator. These changes are in c5ae90a and 38562da.

Run 2 (the code of 38562da, in one process with `test_m6b.py`): `test_m6.py` 24 passed. In that run `test_m6b.py` gave 31 passed and 1 failed:
`test_found_O_anch_direction` found a counterexample with no direction for O_anch in one found world. Run alone
on the same code (`-k "direction or checker_searches"`), it passed, as it did on the commit before the round
(03f277b); the run of the whole folder `tests/fable_constructor` on 38562da gave 233 passed in 1958 s, M6b's tests
among them. The round changed nothing on the checker's route; the kernel's portfolio has time limits, and the one
failure is put down to them, not shown to be.

After the fix of 5.1, reported, not asserted:

- **The trajectory family**: XD's 61 states taken exactly, D flagged in 61 of 61 and B in 61 of 61 (61 distinct);
  rounded to 12 digits, D and B flagged in 35 of 61 (36 distinct; the 36th is the fixed state, where both changes
  are 0); rounded to 6 digits, D and B flagged in 20 of 61 (21 distinct; the 21st is the fixed state). The cause
  of the first figures is in 20.1, row 2.1: at the roundings normalising changes nothing at D, and at B it moves 34
  to 35 and 19 to 20, as the reviewer found.
- **S16 and S24**: definition A at XD over them is as filed (S16: D 16, B 14; S24: D 24, B 18; B unflagged in
  states 7, 13, 17, 18, 20, 22) and every control is as filed: the figures did not move, as ruling 8 said they
  should not.
- **The guard**: the operators as filed (`operators_m6.py`, sha256 in the report) cause no event the guard
  refuses; at import the events are the opening of their source or cached bytecode, `marshal.loads` and `exec`; while
  the family is applied, only `compile` (`ast.parse`). The six routes of B6 are stopped in their phases; the escape
  module is now stopped at its first import of a module not loaded (`typing`).

### 20.4 Rulings not followed, and expectations a run showed wrong

Every ruling was followed. The expectations a run showed wrong were the three controls of 20.3 (two opened the file
the guard allows; one was stopped one phase earlier once the guard was tightened); they were corrected in c5ae90a
and the expectations they stand under were left as filed. No expectation of M6b's was found not to hold because of this
round's change: the one M6b failure (20.3) did not recur, and M6b's files were left as they are.
