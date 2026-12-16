---
title: "Constructor bridge 02: milestones for building the constructor, in order, each with a test"
created: 2026-12-16
status: draft
method: "LLM-assisted. Derived from 01_bridge_theory.md and from what the build sessions of 2026-12-16 built and ran (03_evidence_from_build_sessions.md). Revised after a first round of two audits; the revision note is kept with the audits. Two of the sessions' experiments were re-run for this file from copies on a scratch area: the gene-level runs of the sixth session (compile-down verdicts as filed in the checker's default mode, about 5 seconds) and part A of the seventh session's grain runs (failure counts as filed, under a second). Nothing here is approved, and the repository owner has not reviewed it."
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

Each milestone says what is built, what it takes in and puts out, a test that tells whether it is done, what it
leaves out on purpose, and what in the record shows that an agent of the kind that builds this repository can
do it, and what the record does not show. A step whose method is not known is not here; it is in section 7 of
the theory. Identifiers such as X008 are entries of the build sessions' record, set out in the evidence file.

Three rules hold for every milestone. The expected result, and any retention criterion, is written to a file
before the first run, and a second agent, apart from the builder, re-runs the test; the sessions show why (a
count of 13 that the session's own stated rule gives as 6, X011 against X013; a retention test devised after
the results it sorts, C032). Every world, reading or family is recorded with its author, so that a world
written by someone who holds the theory is marked as sharing origin with the account it tests (line 540).
Every checker cell names the checker's mode.

Where the code goes is the owner's to say. This file proposes `src/fable_constructor/` with tests in
`tests/fable_constructor/`. The repository's rule is that a formal spec is audited before production code, so
each milestone that adds code to it (M3 to M7, M9) begins with its own specification in this folder and an
audit of it; M2 is the first of these.

## The first case

The owner has not chosen a first case. What follows is this file's proposal, argued on its merits.

Two kinds of milestone need two kinds of case. M1 to M7 test machinery: whether the language holds a theory and
its rival, whether instances go down to the checker, whether the record replays, whether operators and
retention run. For these, any small case that runs today will do. M8 to M10 test something about producing
conjectures, and for that the testing rule the owner accepts excludes any problem whose answer the proposing
model already holds (theory, section 7).

**Proposed fixture for M1 to M7: the sixth build session's problem P1 and family F1** (X008): one locus, two
copies per organism, eight worlds, among them W3, where a driving variant fixes while mean survival falls from
0.995 to 0.5. From M4 on, the seventh session's two-locus worlds join it (X009).

- For it: it runs today and reproduces on the present checker in about 5 seconds; it holds a theory and a
  rival that disagree in named worlds; it is the only case on file with a statement language, runners, a
  compile-down and a record already written.
- Against it: on F1 the gene-level claim holds by how a copying world is run, so it has no content of its own
  there; the checker's content is the organism-level rival's refutations (X008 result 2; C005). F1 tests the
  language and the compile-down, not a gene-level claim. The worlds and accounts were written by a session
  holding the theory (C002, C013). Every available reader holds its answer, so it can never test the parser
  for independence (M8). And it keeps the work on the case the five bench sessions drifted from, which the
  owner, told of it, questioned.

**Alternatives for the fixture.** The text's two-layer episode (Derivation 10, lines 835 to 847) is smaller,
but has one candidate, no rival and no family of worlds, so it tests the checker, not a constructor. A fresh
one-locus problem written by a session that then withdraws would avoid C002 but has no code yet and would
delay M1.

**Proposed first case for content (M9, M10): a sealed invented problem**, written by a session that then
takes no part, on the pattern of the fourth session's test bench, so that no proposer or reader holds the
answer. The bench itself is a candidate; its generator was written by a session that held the answer, and it
needs language lines L1 lacks (M9).

## M1. Reproduce the gene-level runs as a fixture

- **Built:** a copy of X008's statement parser, runners and compile-down (`lang1.py`, `lang1b.py`, about 630
  lines) and its two statement files, as a test fixture, with one script that prints the verdict table.
- **Takes in:** `statements.l1`, `statements_b.l1`; the present checker in mode `strengthened_v1`, pinned.
- **Puts out:** the table of X008's README: claim holds/fails per world and account, compile-down verdicts, the
  refusals, the unchecked ledger.
- **Done when:** a test asserts, cell for cell: O refuted in W2, W3, W4 and certified in W1, W5; G certified in
  W1 to W5 and marked bookkeeping (the target is written from G's own relation); O failing 54 of 67, 80 of 80,
  80 of 80, 20 of 120 one-generation checks in W2, W3, W4, W6; Cb failing at W5 (40 of 80); refusals of T1
  (four reasons), W7 (one), M (one) and Xb (three) at the lines X008 names. A second assertion records that in
  mode `strengthened_v2` the same inputs are refuted in all ten cells for want of a declared assigner.
- **Left out:** any new line kind; any change to the parser's behaviour; the blending world's speed.
- **Shown doable by:** X008 was built in one session; its compile-down was re-run for this file and by an
  auditor, with the filed verdicts; the auditor's `strengthened_v2` run gave the second assertion.

## M2. Specify the language and the record, and audit the specification

- **Built:** a specification in this folder of (a) the language as F1 uses it, in part B's form (accounts
  define their own quantities; the menu form of `statements.l1` is refused by name), with the refusal rule
  that fills nothing; (b) the record: events (statement, reading, input with who stated it, operator, run,
  check with checker identity and mode, refusal with cause), an author and boundary tag required with no
  default, statuses derived from events; and (c) replay and vary. For (b) and (c) it says whether it adopts
  spec 02 §3.2's content-addressed handles and replay log and the built `ScopeLedgerEntry` and
  `evaluate_append` (`src/fable_harness/ir/primitives.py` lines 354 to 396), or why not. Then an audit by two
  agents working apart.
- **Takes in:** M1's fixture; theory sections 4.1, 4.5, 4.6.
- **Puts out:** the specification and the audit.
- **Done when:** a script parses every block X008 accepted except the menu-form accounts (P1 and the worlds W0 to
  W6 and B1 of `statements.l1`; P2, Gb, Ob and Cb of `statements_b.l1`); refuses T1, W7, M and Xb at the lines
  X008 names, G and O of `statements.l1` as menu forms, and five ill-formed blocks written
  beforehand, each at the line the specification says; the audit lists its findings and the specification
  records the answer to each.
- **Left out:** grain lines, readings, options (later milestones add them, each with its own specification).
- **Shown doable by:** specs 02 and 03 and audit 15 were written and checked by agents; X008's parser is the
  grammar in code.

## M3. The record, with replay and traversal

- **Built:** M2's record and two commands: *replay* (re-run a recorded problem space from the log) and *vary*
  (re-run it with one stated input changed, reporting the cells that changed).
- **Takes in:** M1's runs written as events.
- **Puts out:** the record; a replay report; a difference report.
- **Done when:** (a) a replay of F1 from the log gives M1's table with no difference; (b) adding a world W3′ (W3
  with the driver's passing share 9/10 changed to 6/10) and running *vary* reports new cells for W3′ only, and
  the digest of every earlier event is unchanged; (c) an event with no author or boundary tag is refused; (d) an
  edit of an earlier event is refused; (e) a narrowing of F1's contract after a result is written as a new index
  through the built scope ledger, and a query at the old index returns the old verdicts (lines 213, 821; the
  guard's details are the owner's item A13).
- **Left out:** provenance classification under Part IV; any search over the record; the timing of a family of
  operators (S-5, until the owner rules).
- **Shown doable by:** the sessions kept an event-log index for sixteen sessions, and auditors re-ran figures
  from the experiment folders. Not shown: replay from a log, refusal of untagged events, append-only enforcement.
  The log carried no author or boundary tags and was edited in place twice (X010, X011). These are new work.

## M4. Grain and span lines, two-locus worlds, and the bookkeeping flag

- **Built:** specification and audit, then `replicator:` and `span:` lines in the language (A008); two-locus
  worlds with a recombination line in the runner; a flag computed by the machine on any claim that (i) reads its
  quantity off the run's own state, or (ii) holds exactly in every world and generation where it applies.
- **Takes in:** X009's ten worlds and three statements Gm, Gl, Gh written as account blocks.
- **Puts out:** per world and statement, failures of 60 one-generation checks; the flag, with which test raised it.
- **Done when:** X009's part A table is reproduced from the language (Gm 0 of 600, flagged by (i); Gl and Gh with
  the filed counts, for example 60/60 at r = 0.01 and 24/26 at r = 0.5 in world L); Gh flagged by (ii) in the r
  = 0 worlds; Gl and Gh at r > 0 not flagged.
- **Left out:** rule R and its thresholds (X009 part B), written by the answer holder; epistasis.
- **Shown doable by:** X009's arithmetic, in plain code outside L1, re-run for this file and by an auditor. Not
  shown: a two-locus runner in the language (L1 runs one locus) or a computed flag (A008's mark was by hand).

## M5. Retention over a family of worlds

- **Built:** specification and audit, then a function that takes a stated set of variants, a stated set of
  worlds and the verdict of each (variant, world) cell with its mark (theory, section 4.6), and returns which
  variants survive which subsets of worlds, which worlds separate which pairs, and which variants are flagged.
  It is the constructor's own relation (theory, section 4.4; S-1), named as not the text's
  \(\operatorname{Pres}\); it reads runner and checker cells and keeps their marks. The retention criterion is
  stated as an input.
- **Takes in:** M1's part B accounts {Gb, Ob, Cb} over F1 (runner cells only: X008's part B has no compile-down)
  and M4's tables.
- **Puts out:** the survival table per subset; separating worlds; flags.
- **Done when:** the expected table is filed first; on F1 (X008's part B output), Ob is out at W2 to W4 and W6, Cb at
  W2 to W6, Gb kept in W0 to W6 and flagged as bookkeeping, reported apart, and W5 is the one world that
  separates Ob from Cb; on M4's worlds, Gm kept and flagged, Gl and Gh out where X009
  filed failures; hand-made tables with known answers pass.
- **Left out:** the text's \(\operatorname{Pres}\), supports and critical blocks (lines 410, 416, 437). These need
  subset verdicts \(\operatorname{Account}(E,p,t|_W,W)\) and jobs sharing a target, and are specified in spec 03
  §6.2 as kernel work (`check_support`, manifest W4-02 to W4-04). Building them is a kernel milestone the owner
  may order separately; this plan does not need it until S-1 is decided.
- **Shown doable by:** verdict tables (X008, X009); enumeration with retention by worlds (X002). Nothing on file
  computes this relation as specified.

## M6. Operators that vary without reading how a variant fares

- **Built:** specification and audit, then operators on account blocks (cross named options, drop a part,
  mirror a role, propose a changed stretch or span), applied only to a family stated as an event before any
  run; a test that the operator module cannot read a verdict. A changed stretch or span is recorded as proposed,
  not declared, until stated (Q003's assumption, pending the owner).
- **Takes in:** the gene-level account and its rivals as named options (the fifteenth session's move 2: stretch,
  span, and the level the retention reads); F1 with M4's worlds, and one new world with drive and linkage,
  whose coming-apart is detected by X003's definition A.
- **Puts out:** every variant, run, with M5's table.
- **Done when:** every stated variant runs or is refused by name; the report states how many variants tie in
  every world, and if all tie in bookkeeping form, says so as the result (the noise sign the fifteenth session
  named); the module passes the no-verdict test.
- **Left out:** any operator not stated; any bound on crossing (none is known); any new part.
- **Shown doable by:** running such operators: X020 crossed a translator's options, X021 applied a mirror as a
  rule, X009 part B crossed grain with span. Not shown: operators finding a near program no source had
  written. X020's crossings found none; X021's mirror ran over lines the session chose.

## M7. How much of a claim the present checker can settle

- **Built:** specification and audit, then X010's 30 grain-claim checks written again with the compact format's
  `lam` anchor lists in place of the glossary (`formula_parser.py` lines 2824 to 2831; line 246), and with
  components that keep haplotype frequencies non-negative and summing to 1 and recombination in [0, 1/2]. The
  specification says whether those components are declared background in target and model (lines 330, 354).
- **Takes in:** M4's worlds and statements; the checker in a named mode.
- **Puts out:** per check, the verdict and what it turned on.
- **Done when:** all 30 are run and each is classed as settled for the claim's own reason, refused at a state the
  encoding admits and no world reaches, turning on the edit or the contract rather than the claim, or timed out,
  with the expected count filed first. Either outcome completes the milestone; the count decides whether A009's
  query kind goes to the owner.
- **Left out:** any change to the kernel. If the bounds cannot be held inside the present format, the milestone
  stops there and the state domain goes to the owner as a checker change.
- **Shown doable by:** X010 wrote four encodings in one session; an auditor certified a small compact spec with
  an anchor list. Not shown: bounding ports with components inside the present format (X010 did not try it).

## M8. The parser: words into statements

- **Built:** a sheet that hands a reader words and the language's specification (M2, M4) and asks for
  statements, each line quoting its words, every reading kept as its own block; a script that checks every line
  has a quotation and lists the sentences no line quotes.
- **Takes in:** P1's two sentences of problem text; the "words" lines of X008's accounts G and O; one passage on
  a topic chosen by the owner.
- **Puts out:** two readers' statements, apart; the unquoted-sentence lists; the readings each wrote for P1.
- **Done when:** both replies are on file with expectations written before; the lists are reported; M5 is run on
  each reader's accounts over F1; the report says which readings each wrote, under which base they change a
  detector's report (X013), and how the readers differ from each other and from X008's accounts.
- **Left out:** asking a reader to propose; ranking; any claim that a reading was written without the answer.
  On P1 every reader holds it; this milestone tests whether a reader can write the language from words and
  whether it fills forms. Two readers that are the same model are closer to one opinion than to two.
- **Shown doable by:** keyless readers wrote runnable programs from replies (X018: 68 and 47; X019). Not shown: a
  reader writing this language, or a reading of a problem's words. Cost on file: about 119,000 tokens a reader.

## M9. World lines for the sealed problem

- **Built:** specification and audit, then world lines the bench's kind of mechanism needs and L1 lacks (X008's
  runner has one locus, no sexes, random mating): sexes, parent-of-origin transmission, unequal numbers from
  the two parents, a factor carried by the egg, a yearly series.
- **Takes in:** the fourth session's generator as a reference.
- **Puts out:** the bench's mechanism written as a world; records drawn from it.
- **Done when:** summaries of records drawn from the world (brood ratios per cross, the yearly series) match
  summaries of the generator's records within a tolerance filed first, over at least 12 draws each.
- **Left out:** proposers; retention.
- **Shown doable by:** the generator exists as plain code (the fourth session); C017 lists what the bench's run
  form could not hold. Nothing on file writes such a world in a statement language.

## M10. A measured run on a sealed problem

This is a measurement, not a capability: it is done when run and recorded, whatever it finds.

- **Built:** a new hidden mechanism written with M9's lines by a session that then takes no part (it does not
  propose, read, translate or judge); records drawn from it; proposers asked only to explain; M8's parser on their
  replies; M6's operators on the pool; retention by M5.
- **Takes in:** the sealed world; the records; the replies; the stated inputs: the retention criterion, the
  treatment of the yearly-series term (about 99% of every bench total), and the tolerance.
- **Puts out:** the survivors; for each, which of its parts appears in anything any source was shown.
- **Done when:** the inputs and the expected outcome are filed before the replies; the survivors and the
  part-by-part table are on file; a second agent re-runs the retention.
- **Left out:** any claim that the constructor produces theories beyond what the table shows.
- **Shown doable by:** each piece exists as bench code (the fourth session's generator, X005's proposers, X019's
  judge, X021's own-fit test), not in the language; M9 is the step between. The sealing is an arrangement of
  sessions, not a method to be found.

## What follows M10, and is not a milestone

Whether a part absent from every pool ever enters it, and by what, is the open problem of theory section 5. M10
is the first place it could be seen. If it is, the next step is to find what did it; if not, the record says
where every surviving rival's parts came from, which is where the next attempt would start.
