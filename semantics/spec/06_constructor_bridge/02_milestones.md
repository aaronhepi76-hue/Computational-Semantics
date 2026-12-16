---
title: "Constructor bridge 02: milestones for building the constructor, in order, each with a test"
created: 2026-12-16
status: draft
method: "LLM-assisted. Derived from 01_bridge_theory.md and from what the build sessions of 2026-12-16 built and ran (03_evidence_from_build_sessions.md). Two of the sessions' experiments were re-run for this file from copies on a scratch area: the gene-level runs of the sixth session (compile-down verdicts as filed, about 5 seconds) and part A of the seventh session's grain runs (failure counts as filed, under a second). Nothing here is approved, and the repository owner has not reviewed it."
sources:
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/claude_fable_semantics.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - src/fable_harness/
layer: semantics (proposal for a constructor above the checker; see ADR-0005)
---

# Constructor bridge 02: milestones

Each milestone says what is built, what it takes in and puts out, a test a person or a script can run to tell
whether it is done, what it leaves out on purpose, and what in the record shows that an agent of the kind that
builds this repository can do it. A step whose method is not known is not here; it is in section 7 of the
theory. Identifiers such as X008 are entries of the build sessions' record, set out in the evidence file.

Two rules hold for every milestone. The expected result is written to a file before the first run, and a
second agent, apart from the builder, re-runs the test; the sessions show why (an agent's count of 13 that its
own stated rule gives as 6, X011 against X013; translations by the builder that dropped stated parts, C028,
C030). And every world, reading or family a milestone uses is recorded with its author, so that a world
written by someone who holds the theory is marked as sharing origin with the account it tests (line 540).

Where the code goes is the owner's to say. This file proposes `src/fable_constructor/` with tests in
`tests/fable_constructor/`, written only after M2's specification has been audited, as the repository's rules
ask of production harness code.

## The first case

**Proposed: the sixth build session's problem P1 and its family F1** (X008): one locus, two copies per
organism, eight worlds, among them W3, where a driving variant goes to fixation while mean survival falls from
0.995 to 0.5, the case in which the gene's interest and the organism's come apart. From M4 on, the seventh
session's two-locus worlds join it (X009); from M6 on, one world with drive and linkage, the coming-apart case
that has not been run.

Why this case:

- It is the owner's case, the one the owner meant when told the checker's format could not hold it ("that's
  the checker I was wanting to build"), and it holds the coming-apart case the owner asked for.
- It runs today. X008's runs reproduce on the present checker in about 5 seconds, so M1 starts from something
  that works, not from a design.
- It is the right size for what M1 to M8 test: whether the language holds a theory and its rival, whether
  instances go down to the checker, whether the record can be gone over again, and whether variation and
  retention run. The testing rule the owner accepts says a problem whose answer the model holds cannot show
  that anything *produces* theories; nothing before M9 claims that.

Why not the others:

- *The snail test bench* (the hidden-mechanism problems of the fourth session): five sessions worked there and
  did not touch the owner's case (both audits); its generator was written by a session that held the answer;
  and its "world answers requests" has no counterpart for the gene-level theory. It is the right place for M9.
- *The text's own two-layer episode* (Derivation 10, lines 835 to 847): small, but it has one candidate and
  no rival, no family of worlds and no theory over worlds, so it tests the checker, not a constructor.

Against the proposal: F1's worlds and both accounts were written by a session holding the gene-level theory
(C002, C013), and part of the theory's content in F1 depends on which worlds the family holds. Every
milestone that uses F1 therefore reports which worlds were written by whom, and M8 is where a reader without
the theory first writes anything.

## M1. Reproduce the gene-level runs as a fixture

- **Built:** a copy of X008's statement parser, runners and compile-down (`lang1.py`, `lang1b.py`, about 630
  lines) and its two statement files, placed as a test fixture, with one script that prints the verdict table.
- **Takes in:** `statements.l1`, `statements_b.l1`; the present checker.
- **Puts out:** the table of X008's README: claim holds/fails per world and account, compile-down verdicts, the
  refusals (T1, W7, M, Xb by name), the unchecked ledger.
- **Done when:** a test asserts, cell for cell, G certified in W1 to W5 and O refuted in W2, W3, W4 and
  certified in W1 and W5; O failing 54 of 67, 80 of 80, 80 of 80, 20 of 120 one-generation checks in W2, W3,
  W4, W6; Cb failing at W5 (40 of 80); the four refusals naming the line they name in X008.
- **Left out:** any new line kind; any change to the parser's behaviour; the blending world's speed.
- **Shown doable by:** X008 was built in one session; its compile-down was re-run for this file and gave the
  filed verdicts.

## M2. Specify the statement language and the record, and audit the specification

- **Built:** a specification in `semantics/spec/06_constructor_bridge/` of the language as F1 uses it (problem,
  world and account blocks, part B's quantity definitions, the refusal rule that fills nothing) and of the
  record's events (statement, reading, declaration with its declarer, operator, run, check with the checker's
  identity, refusal with its cause), with the author tag required and no default. Then an audit by two agents
  working apart.
- **Takes in:** M1's fixture; theory sections 4.1, 4.5 and 4.6.
- **Puts out:** the specification and the audit.
- **Done when:** a script parses every block of M1's two statement files under the specification's grammar,
  and refuses each of five ill-formed blocks written beforehand, each by the line the specification says; the
  audit lists its findings and the specification records the answer to each.
- **Left out:** grain lines, readings, options (later milestones add them to the specification).
- **Shown doable by:** the repository's specs 02 and 03 and audit 15 were written and checked by agents; the
  build sessions' X008 parser is the grammar in code.

## M3. The record, with replay and traversal

- **Built:** the append-only record of M2, statuses derived from events, and two commands: *replay* (re-run a
  recorded problem space) and *vary* (re-run it with one declared input changed, reporting the cells that
  changed).
- **Takes in:** M1's runs written as events.
- **Puts out:** the record; a replay report; a difference report.
- **Done when:** (a) a replay of F1 gives M1's table with no difference; (b) adding a world W3′ (W3 with the
  driver's passing share 9/10 changed to 6/10) and running *vary* reports new cells for W3′ only, and a hash of
  every earlier event is unchanged; (c) an event with no author tag is refused; (d) a narrowing of F1 after a
  result is written as a new index, and a query at the old index returns the old verdicts (lines 213, 821).
- **Left out:** provenance classification under Part IV; any search over the record.
- **Shown doable by:** the sessions' event-log index tool, written in the first session and used by sixteen,
  from whose log two auditors re-ran figures that all came out as filed.

## M4. Grain and span lines, and the bookkeeping flag

- **Built:** `replicator:` and `span:` lines in the language (A008); two-locus worlds with a recombination line;
  a flag, computed by the machine, on any claim whose quantity is read off the run's own state.
- **Takes in:** X009's ten worlds and three statements Gm, Gl, Gh written as account blocks.
- **Puts out:** per world and statement, failures of 60 one-generation checks; the flag.
- **Done when:** X009's part A table is reproduced from the language (Gm 0 of 600 and flagged; Gl and Gh with
  the filed counts, for example 60/60 at r = 0.01, 24/26 at r = 0.5 in world L); Gl and Gh are not flagged.
- **Left out:** rule R and its thresholds (X009 part B), which were written by the answer holder; epistasis.
- **Shown doable by:** X009 was built in plain code in one session; its part A was re-run for this file and
  gave the filed counts.

## M5. Retention: supports, boundaries and Pres(F) from verdicts

- **Built:** a function that takes, for a declared family of variants and a declared set of jobs (worlds, each
  with its question), the verdict of each (variant, job), and returns \(\operatorname{Pres}(F)\) (line 437),
  the boundary (line 422) and, for one account, its supports and critical blocks (lines 410, 416). A verdict
  comes from the checker where the instance compiles and from the runner otherwise, and says which.
- **Takes in:** verdict tables from M1 and M4.
- **Puts out:** \(\operatorname{Pres}(F)\) for every \(F\) asked; the boundary pairs; the marks of theory
  section 4.6 per cell.
- **Done when:** unit tests on hand-made tables pass, including the redundant-route and interference cases of
  lines 431 and 433; on F1 with the variants {G, O, Cb}, \(\operatorname{Pres}(F)\) is computed for every
  subfamily of F1 and \(\operatorname{Pres}(F')\subseteq\operatorname{Pres}(F)\) holds for every nested pair;
  a bookkeeping-flagged variant is reported apart, not counted as preserved content.
- **Left out:** the hitting-set shortcut of spec 03 §6.2 and any solver beyond plain enumeration.
- **Shown doable by:** nothing yet shows \(\operatorname{Pres}\) built (manifest row W4-04 is pending). The
  pieces are shown: verdict tables (X008, X009), enumeration of variants with retention by worlds (X002).

## M6. Operators that vary without seeing how a variant fares

- **Built:** operators on account blocks (cross named options, drop a part, mirror a role, change the stated
  stretch or span), applied only to a family declared as an event before any run; a test that the operator
  module cannot read a verdict.
- **Takes in:** the gene-level account and its rivals as named options (the fifteenth session's move 2: stretch,
  span, and the level the retention reads); F1 with M4's worlds and one new world with drive and linkage.
- **Puts out:** every variant, run, with M5's \(\operatorname{Pres}(F)\) and boundaries.
- **Done when:** every declared variant runs or is refused by name; the report states how many variants tie in
  every world, and if all tie in bookkeeping form, says so as the result (the noise sign the fifteenth session
  named); the module passes the no-verdict test.
- **Left out:** any operator not declared; any bound on crossing (none is known); any new part.
- **Shown doable by:** X020 crossed a factored program, 54 of 54 ran; X021 applied a mirror as a rule to every
  role-reading part; X009 part B crossed grain with span over worlds.

## M7. How much of a claim the present checker can settle

- **Built:** X010's 30 grain-claim checks written again through the full transport format, with anchor lists
  in place of one-to-one maps (`src/fable_harness/ir/transport.py` line 30; the text allows it, line 246) and
  with components that hold frequencies in [0, 1] and recombination in [0, 1/2].
- **Takes in:** M4's worlds and statements.
- **Puts out:** per check, the verdict and what it turned on.
- **Done when:** all 30 are run and each is classed as settled for the claim's own reason, refused on an
  encoding cause, or timed out, with the expected count filed first. Either outcome completes the milestone;
  the count decides whether A009's query kind goes to the owner as a checker change.
- **Left out:** any change to the kernel.
- **Shown doable by:** X010 wrote four encodings in one session; the full transport format is built and tested.

## M8. The parser: words into statements, by readers without the answer

- **Built:** a sheet that hands a reader words and the language's specification (M2, M4) and asks for
  statements, each line quoting the words it comes from, every reading kept as its own block; a script that
  checks every line has a quotation and lists the sentences of the words that no line quotes.
- **Takes in:** P1's two sentences of problem text; the "words" lines of X008's accounts G and O; and one
  passage on the gene-level theory chosen by the owner.
- **Puts out:** two readers' statements, apart; the unquoted-sentence lists; the readings each wrote for P1.
- **Done when:** both replies are on file with expectations written before; the script's lists are reported;
  M5 is run on each reader's accounts over F1; the report says whether either reader wrote the two readings of
  X011 (carriers counted once, by copies) or others, and how far the two readers differ from each other and
  from X008's accounts.
- **Left out:** asking a reader to propose a theory; ranking; a reader who holds the answer.
- **Shown doable by:** keyless readers wrote runnable programs from replies (X018: 68 and 47 programs; X019).
  Nothing yet shows a reader writing this language, or writing a reading of a problem's words. Cost on file:
  about 119,000 tokens a reader.

## M9. A measured run on a sealed problem

This is a measurement, not a capability: it is done when run and recorded, whatever it finds.

- **Built:** a hidden mechanism written as a world in the language by a session that then takes no further part
  (it does not propose, read, translate or judge); records drawn from it; proposers asked only to explain; M8's
  parser on their replies; M6's operators on the pool; retention by M5 with the own-fit test (C032) for
  "near".
- **Takes in:** the sealed world; the records; the proposers' replies.
- **Puts out:** the near set; for each member, which of its parts appears in anything any source was shown.
- **Done when:** the expected outcome is filed before the replies; the near set and the part-by-part table are
  on file; a second agent re-runs the retention.
- **Left out:** any claim that the constructor produces theories beyond what the table shows.
- **Shown doable by:** every piece has been built on the bench (the fourth session's generator, X005's
  proposers, X019's judge, X021's own-fit test). The sealing has not been done; it is an arrangement of
  sessions, not a method to be found.

## What follows M9, and is not a milestone

Whether a part absent from every pool ever enters it, and by what, is the open problem of theory section 5. M9
is the first place it could be seen. If it is, the next step is to find what did it; if not, the record says
where every near rival's parts came from, which is what the next attempt would start from.
