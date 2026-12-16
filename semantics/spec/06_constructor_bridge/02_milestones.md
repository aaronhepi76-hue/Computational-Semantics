---
title: "Constructor bridge 02: milestones for building the constructor, in order, each with a test"
created: 2026-12-16
status: draft
method: "LLM-assisted. Derived from 01_bridge_theory.md and from what the build sessions of 2026-12-16 built and ran (03_evidence_from_build_sessions.md). Revised after three rounds of audits; in the second, an agent built M1 and M5 as first written, and the one-target construction now in M1 and M5 was tried on the present checker (folders build/ and try/ of the second round); in the third, the try was re-run with probe worlds and its anchor map and M5's rule were swapped (folders rerun/ and swap/ of the third round). Nothing here is approved, and the repository owner has not reviewed it."
sources:
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/claude_fable_semantics.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - src/fable_harness/
layer: semantics (proposal for a constructor above the checker; see ADR-0005)
---

# Constructor bridge 02: milestones

Each milestone says what is built, what it takes in and puts out, a test, what it leaves out, and what on file
shows an agent can do it, and what does not. A step whose method is not known is in theory section 7.

Rules for every milestone:

- The expected result and any retention criterion are filed before the first run, and a second agent re-runs
  the test (the sessions show why: X011 against X013; C032).
- Every input records its writer and, separately, who accepted it (theory, section 4.3).
- Every checker cell names the checker's mode and the repository commit of `src/fable_harness`; a test that
  finds another commit fails and says so.
- Nothing writes into the build sessions' workspace. X008's own `run.py` appends to its `record.jsonl`;
  fixtures call its library functions instead.
- Each milestone that adds code (M3 to M10) begins with its own specification in this folder and an audit of
  it; M2 is the first.

Where the code goes is the owner's to say; this file proposes `src/fable_constructor/` and
`tests/fable_constructor/`.

## The first case

The owner has not chosen a first case. This is the file's proposal.

**Fixture for M1 to M7: X008's five two-allele copying worlds W1 to W5, with base W0**
(`.superpowers/construction/env/work/experiments/X008_gene_level_in_L1/`; sha256 prefixes `lang1.py`
cde389c2e4dba916, `lang1b.py` 87d14803a66eeb9c, `statements.l1` 5e8237bdb0029d0d, `statements_b.l1`
cde952cffcfbe85b), compiled as one target with one question per world. M4 adds X009's two-locus worlds on the
runner side.

- For it: it is the only case on file with a family of worlds, two rival accounts and code, and the one place
  where the text's own \(\operatorname{Pres}\) has been computed with the present checker (the try, theory
  section 4.4). It tests machinery: that compiles load and run, that \(\operatorname{Pres}\) and the marks are
  computed, and that a refutation at a state no world has is reported as one.
- Against it: on F1 the checker separates only the worlds the runner separates, under one anchor map chosen
  after the first encoding showed nothing; every refutation is at a state no world has and every certificate
  compares a relation with itself. So F1 carries no content about G or O, and no milestone using it tests for
  any. Its target and worlds were written by an answer holder (C002, C013; Q001). Every available reader holds the answer,
  so it cannot test the parser's independence (M8). And it is the case the owner, told of it, questioned.

**Alternative: Derivation 10** (lines 835 to 847). Its target was written by the text, not by an answer holder;
it has two candidates (\(S_0\) selected, \(S_1\) constructed), a label-swap rival (line 845), and built
witnesses (`tests/fable_harness/test_w1_deriv10.py`, manifest rows
W1-01 onwards present). It has no family of worlds. It could replace F1 in M1 to M3 (compile, record,
replay) as a non-circular companion, with F1 kept for M4 to M7.

**First case for content (M9, M10): a sealed invented problem**, written by a session that then takes no part,
so that no proposer or reader holds the answer.

## M1. The fixture, in two compiles

- **Built:** (a) a copy of X008's library (`lang1.py`, `lang1b.py`, 630 lines) with `compile_down` given a mode
  argument (it hard-codes `strengthened_v1` twice) and returning, per verdict, the relations compared and the
  conjunct statuses; (b) a one-target compile of W1 to W5 as in the try: parameters as components at W0's
  values, one joint edit per world, one question per world with contract {identity, that world's edit}, bounds
  in [0, 1] and a positivity bound (mean survival above zero) written into each update relation on both sides,
  and an anchor map stated in a file before the run.
- **Takes in:** the four X008 files above (digests asserted); the checker at a named commit, in both modes.
- **Puts out:** a table per compile: each cell's status, conjunct statuses, the pair at which a refutation was
  decided and its witness, and the *same relation* mark (theory, section 4.6).
- **Done when:** (a) X008's compile, `strengthened_v1`: G certified in W1 to W5; O certified in W1 and W5, refuted
  in W2 to W4 at the identity pair with witness \(p_0=2\); seven cells marked *same relation* (G in W1 to W5, O in
  W1 and W5). Runner counts: O fails 54 of 80, 80 of 80, 80 of 80, 20 of 120 one-generation checks in W2, W3,
  W4, W6; in part B, Ob 54 of 67 in W2 and Cb 40 of 80 in W5 and 21 of 120 in W6. Refusals: T1 (four reasons;
  lines 107 and 108 for the two that carry a line), W7 (one), M (one), Xb (three, lines 33 to 35), as in X008's
  output files; a refusal for a missing line carries none. In `strengthened_v2`, every cell has
  `NonCircular` false with `read_port_assigned` (read from the conjunct statuses, not the envelope's single
  counterexample). (b) The one-target compile, both modes, reproduces a choice made after the
  fact, so it checks machinery only: G certified in W1 to W5; O, anchored to the target's update and the
  passing-share component, certified in W1 and W5, refuted in W2, W3 and W4 at each world's own edit, with
  conjunct statuses (in W2, `NonVacuous` and `NonCircular` false as well); every certified cell, O's in W1 and
  W5 included, marked *same relation* as computed on the target side after the transport; every refutation's
  witness reported as no world's state. The seven anchor maps of the third round's swap (`swap/results_runs.md`)
  give their filed verdicts. Two probe worlds give O certified (cost varied alone) and refuted (share 51/100,
  start 1/2). Timeouts are recorded as such, and the test re-runs a timed-out cell once. One further map, stated before any run by someone
  other than the try's writer with its expected verdicts filed, is run and reported whatever it gives.
- **Left out:** any change to X008's parser; worlds outside one target (W6, B1); the unchecked ledger and the
  other columns of X008's README.
- **Shown doable by:** an agent built (a) from the first draft in about 245 lines with one cell wrong in the
  draft, not the code (54 of 67 belongs to Ob); the try built (b) in about 200 lines, ten checks in 2 to 3
  seconds. Not shown: (b) from a stated specification by someone other than its writer.

## M2. Specify the language and the record, and audit the specification

- **Built:** a specification of (a) the language: problem, world and account blocks; quantities defined by
  expression (part B); the `update:` line, a relation over the world's named parameters, as the only route to
  the checker; refusals that fill nothing; (b) the record: events with writer, acceptor and boundary tag
  required, no defaults; check events with checker commit and mode; compiled specs stored as inputs; statuses
  derived; identity by digests over the constructor's own events (not kernel handles); whether it extends
  `ReplayLogEntry` (`ir/mcp_schemas.py` lines 38 to 58, which has no writer or boundary field) or keeps its own
  event type; (c) replay and vary. Then an audit by two agents working apart.
- **Takes in:** M1; theory sections 4.1, 4.5, 4.6.
- **Done when:** a script parses P1, W0 to W6 and B1 of `statements.l1` and P2, Gb, Ob and Cb of
  `statements_b.l1`; refuses T1, W7, M and Xb as M1 records, G and O of `statements.l1` as menu forms, and five
  ill-formed blocks written beforehand; parses `update:` lines for G and O that compile to M1(b)'s relations;
  the audit's findings each have a recorded answer.
- **Left out:** grain lines, readings, options (later milestones add them, each with its specification).
- **Shown doable by:** specs 02 and 03 and audit 15 were written and checked by agents; X008's parser is the
  grammar in code. Not shown: a compile from `update:` lines (the try wrote the relations by hand).

## M3. The record, with replay and vary

- **Built:** M2's record; *replay* (re-run a recorded problem space from its recorded inputs, compiled specs
  included) and *vary* (re-run with one stated input changed, reporting the cells that changed).
- **Done when:** (a) replay of M1's runs from the log gives M1's tables with no difference, at the same commit;
  (b) adding W3′ (W3 with passing 6/10 for 9/10) and running *vary* reports new cells for W3′ only, every earlier
  event's digest unchanged; (c) an event without writer or boundary tag is refused; (d) an edit of an earlier
  event is refused; (e) dropping a world from a stated set of jobs after a result is recorded as a new index,
  and the old index's verdicts stay readable. The built scope ledger (`ir/primitives.py` lines 354,
  413) may classify that transition; verdicts are kept by the record. Its rule is
  the owner's open item A13.
- **Left out:** provenance classification; search over the record; the timing of a family of operators (S-5).
- **Shown doable by:** nothing on file replays from a log; the sessions' log had no tags and was edited in place
  twice. New work.

## M4. Grain and span lines, two-locus worlds, and the *same relation* mark on runner claims

- **Built:** `replicator:` and `span:` lines (A008); two-locus worlds with recombination in the runner; the
  runner's *same relation* mark: the claim reads its quantity off the run's own state, or its grain is the unit
  the runner transmits in that world (the haplotype at recombination 0).
- **Takes in:** X009's worlds and Gm, Gl, Gh as account blocks.
- **Done when:** X009's part A table is reproduced from the language (Gm 0 of 600; Gl and Gh with the filed
  counts, for example in world L, Gl and Gh 60 of 60 at r = 0.01, and Gl 24 and Gh 26 of 60 at r = 0.5); Gm marked by its quantity; Gh
  marked in the r = 0 worlds; Gl in E0 and N and Gh in E0, which fail 0 of 60 there, not marked.
- **Left out:** rule R (X009 part B), written by the answer holder; epistasis.
- **Shown doable by:** X009's arithmetic, in plain code outside L1, re-run by an auditor. Not shown: a two-locus
  runner in the language, or a computed mark (A008's was by hand).

## M5. Retention: the text's Pres and the runner relation

- **Built:** a function that takes a stated set of variants, a stated set of jobs and the marked cells, and
  returns: for checker cells, \(\operatorname{Pres}(F)\) (line 437) for every \(F\) in a list of subsets filed
  before the runs (all subsets, or named ones); for runner cells, the runner relation for the same list; for each
  pair of variants, the worlds that separate them. Its rules, settled here:
  - *The two relations are never merged.* A checker verdict compares mechanisms at one generation; a runner
    verdict tests claims over runs. They are reported side by side.
  - *A cell* is one check (variant, job) or one claim (variant, claim, world, span); a variant's runner verdict in
    a world is the conjunction of its claims there.
  - *Not applicable:* a world where a variant's claims do not apply cannot be in a subset with that variant; such
    a subset is reported as not comparable, never as a failure or a pass.
  - *Same relation:* the pass is kept, as the text's relation keeps it, and reported in a second column; it
    adds nothing to a content count. Marks stay on cells; no variant-level flag.
  - *Criterion:* per-cell certified or holds; no criterion on failure counts or on the whole family. A different
    criterion is a stated input for the owner (the bench's fit thresholds were one).
  - *Separating world:* a world where two variants' verdicts differ (certified against refuted, or holds against
    fails); not applicable separates nothing.
  - *Subsets:* only the list filed before the runs; a subset named after them is recorded as a new index.
- **Takes in:** M1(b)'s checker cells for {G, O}; M1's part B runner cells for {Gb, Ob, Cb}; from M4, its
  worlds and marks.
- **Done when:** with expectations filed first: \(\operatorname{Pres}(\{W1,W5\})=\{G,O\}\) and
  \(\operatorname{Pres}(F)=\{G\}\) for every filed \(F\) holding one of W2 to W4, with G's column all *same
  relation*, and O's in W1 and W5 also, so no certified cell carries content; runner relation on F1, Ob out at W2 to W4 and W6, Cb out at W2 to W6, Gb kept in W0 to W6, W5 the
  only world separating Ob from Cb; B1 not comparable; on M4's worlds, the filed outcomes; hand-made tables with
  known answers pass. A case where the two relations disagree, filed first, shows that they are kept apart
  (the F1 subsets cannot: merged and separate agree on all 31, third round's swap): M1(a)'s
  `strengthened_v2` cells, which refute G in W1 to W5 with `NonCircular` false, beside the runner cells, where
  G holds; the report keeps G in the runner column and out of the checker column, and no merged row exists.
- **Left out:** supports and critical blocks (lines 410, 416), which need subset verdicts (spec 03 §6.2;
  manifest W4-02, W4-03 pending).
- **Shown doable by:** an agent built the runner half of the first draft (about 130 lines) and named the
  decisions settled above; the try computed \(\operatorname{Pres}\) from ten checks.

## M6. Operators that vary without reading how a variant fares

- **Built:** operators on account blocks (cross named options, drop a part, mirror a role, propose a changed
  stretch or span), applied only to a family stated as an event before any run; a test that the operator module
  cannot read a verdict. A changed stretch or span is recorded as proposed until stated (Q003's assumption).
- **Takes in:** the gene-level account and its rivals as named options (the fifteenth session's move 2); M1(b)'s
  worlds; M4's worlds; one new world with drive and linkage, its coming-apart detected by X003's definition A over a
  family of states that is a stated input (X003 found none over its 16 states and 8 of 24 once 8 low-frequency
  states were added; C013).
- **Done when:** every stated variant runs or is refused by name; M5's tables are produced; the report states
  how many variants tie in every world, and, for each world filed as contrary, whether any variant within the
  family's stated small edits survives it and the rest (note 33's item 4 at the family's level); the module
  passes the no-verdict test.
- **Left out:** any operator not stated; any bound on crossing; any new part.
- **Shown doable by:** running such operators (X020, X021, X009 part B). Not shown: an operator finding a near
  program no source had written.

## M7. How much of a claim the present checker can settle

- **Built:** X010's 30 grain-claim checks written again with anchor lists (`lam`; `formula_parser.py` lines
  2824 to 2831) and with bounds and a positivity bound written into each relation; the anchor maps stated in a file first, both
  by a person and by the footprint rule of theory section 4.3.
- **Puts out:** per check, the verdict, the pair it was decided at, and what it turned on.
- **Done when:** all 30 are run and each is classed as settled at a world's own edit, decided at the identity pair
  by the relations' form, turning on the edit or the contract rather than the claim (as Gm's six refusals in
  X010 did), or timed out (timeouts re-run once and recorded; they are not deterministic), with the expected count
  filed first, and each refutation's witness reported as a world's state or not. The verdicts under the
  footprint rule's maps are compared with those under the stated maps. Either outcome completes the milestone;
  the count decides whether A009's query kind goes to the owner.
- **Left out:** any change to the kernel.
- **Shown doable by:** the try's bounds in relations put witnesses' values in [0, 1] on one-locus worlds, but
  admitted the empty population. Not shown: two-locus worlds compiled this way.

## M8. The parser: words into statements

- **Built:** a sheet that hands a reader words and the language's specification and asks for statements, each
  line quoting its words, every reading kept as its own block; a script that lists the sentences no line quotes.
- **Takes in:** P1's problem text; the words of X008's accounts G and O; one passage on a topic the owner
  chooses.
- **Done when:** two readers' replies are on file with expectations written before; M5 is run on each reader's
  accounts; the report says which readings each wrote, under which base they change a detector's report (X013),
  and how the readers differ from each other and from X008's accounts.
- **Left out:** proposing; ranking; any claim of independence from the answer. On P1 every reader holds it, and
  two readers that are the same model are close to one opinion.
- **Shown doable by:** keyless readers wrote runnable programs from replies (X018, X019). Not shown: a reader
  writing this language. Cost on file: about 119,000 tokens a reader.

## M9. World lines for the sealed problem

- **Built:** world lines the bench's kind of mechanism needs and L1 lacks (one locus, no sexes, random mating in
  X008's runner): sexes, parent-of-origin transmission, unequal numbers from the two parents, a factor carried
  by the egg, a yearly series.
- **Done when:** summaries of records drawn from a world written in these lines (brood ratios per cross, the
  yearly series) match summaries of the fourth session's generator within a tolerance filed first, over at
  least 12 draws each.
- **Shown doable by:** the generator exists as plain code. Nothing on file writes such a world in a statement
  language.

## M10. A measured run on a sealed problem

A measurement, done when run and recorded, whatever it finds.

- **Built:** a new hidden mechanism in M9's lines, written by a session that then takes no part; records drawn
  from it; proposers asked only to explain; M8's parser on their replies; M6's operators; M5's retention.
- **Takes in:** the stated inputs, filed before the replies: retention criterion, treatment of the yearly-series
  term (about 99% of every bench total), tolerance.
- **Done when:** the survivors and, for each, which of its parts appears in anything any source was shown, are on
  file; a second agent re-runs the retention.
- **Shown doable by:** each piece exists as bench code, not in the language. The sealing is an arrangement of
  sessions, not a method to be found.

## After M10

Whether a part absent from every pool ever enters it, and by what, is the open problem of theory section 5. M10
is the first place it could be seen; if it is not, the record says where every survivor's parts came from.
