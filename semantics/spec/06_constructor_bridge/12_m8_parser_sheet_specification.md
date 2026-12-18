---
title: "Constructor bridge 12: specification of milestone M8, the parser: a sheet that hands a reader words and the language, and a script that lists the sentences no line quotes"
created: 2026-12-17
status: draft
revised: "2026-12-18, stage 2 (LLM-assisted): the reading's findings answered by the rulings of stage 2, in the body and in section 12; the sheet now says which lines each block has, that ids are distinct and that a block naming a set-aside block is set aside. 2026-12-18, fix round 1 (LLM-assisted): the review of the build answered by the rulings of the round, in the body, in section 13 (corrected where it said more than the run shows) and in section 14"
method: "LLM-assisted. Written by the agent that builds M8, before any M8 code and before any reader is started, from M8's text in 02_milestones.md (its rules, the first case and M8 itself), the parts of 03_evidence_from_build_sessions.md M8 cites (X018 and X019, the reader's cost in section 1, the table of claims), audit 15's F7 (semantics/audit/15_construction_side/02_what_the_code_builds.md), sections 1, 4.1 to 4.3, 7 and 9 of 01_bridge_theory.md, the M2 specification (its opening sections, sections 2 and 3), the M4 specification (sections 2 and 3), the M3 as-built file, the M5 specification and src/fable_constructor/retention.py, the parsers and accounts on file (tests/fable_constructor/fixtures/m2/, m4/, brought_in/x008/) and the brief of the build. The owner's remarks on writing for a model reader are those the brief records. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md
  - semantics/spec/06_constructor_bridge/08_m5_retention_specification.md
  - semantics/audit/15_construction_side/02_what_the_code_builds.md
  - semantics/audit/09_revision_stocktake/09_source_text_ch01_04.md
  - src/fable_constructor/
  - tests/fable_constructor/fixtures/brought_in/x008/
  - tests/fable_constructor/fixtures/m2/
  - tests/fable_constructor/fixtures/m4/
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 12: specification of M8

**What M8 does not show, first.** Every reader that can be started here knows the case: the gene-level account of
natural selection and its organism-level rival are widely written about, and the readers are the same kind of model
as the build sessions that wrote X008. Three of the four texts handed to them (Texts 1, 2 and 3) are the answer
holder's own words (C002; Text 1 is P1's two `text:` lines, written by X008), and the fourth is a summary written by
an agent of this repository. The sheet's descriptions of the language's own terms (`freq`, `survive`, `share`) carry
the gene-level form: a reader who follows them arrives at X008's quantity, and the trial reply (ruling 8 of stage 2)
shows it, its G quantity being X008's ratio character for character. The second unit of the passage (T4.2) cannot be
stated in the language (B4, section 12). So nothing M8 runs shows that
words can be read into statements without the answer (theory 7, "Whether a reading of a problem's words can be
written without the answer"; C023), and nothing it reports tests what theory 4.2 says would show the model-as-parser
wrong ("Two keyless parsers of one text whose statements differ by more than the parser and the answer holder
differ"): no reader here is keyless. Every world a reader writes is a conjecture and unadmitted (M2 spec, decisions
12 and 12a). M8's text leaves out "any claim of independence from the answer"; the report opens with this paragraph.
(Added after the review of the build, fix round 1:) No one has judged whether a reader's account restates X008's or
the other reader's, so the comparisons (c1) to (c4) and the pool rows say which accounts agree in text, value, sign and
behaviour, and nothing on whether agreement is restatement. The sheet's own example of a world line ("for forty
generations", `run 40`) is the run length of X008's worlds W0 to W6, which one reader (R1) then wrote in both its
worlds. [Marr:A]

M8 builds a sheet and a script, runs neither reader, and runs on what the readers send back the language's parser,
the runners, the checker where an account reaches it, and M5. "M8" is the milestone's text in `02_milestones.md`;
"theory" is `01_bridge_theory.md`; "evidence" is `03_evidence_from_build_sessions.md`; "M2 spec", "M3 as built", "M4
spec" and "M5 spec" are files 05 to 08 of this folder. The language a reader writes is **L3** (M4 spec, section 2:
L2 with grain, span and the `predicts next` claim). Where M8's text and this specification differ, this file says
why (section 10).

What the owner has said that this file is built on: wording that sounds like an authority draws early agreement;
forms to fill draw effort into filling them; asking for generalisation draws confabulation; a hint of a grader or
an answer sheet draws searching for it; naming what a reader should stay away from tells it what is there. So the
sheet says what the reader has and what is wanted, in plain words, and leaves the rest out. The owner's answers
recorded in the M2 specification's opening sections apply here (on reading (B); "If that functionality is missing,
don't add it. Just leave as is"; on worlds a model writes, "If so, that's fine").

Each decision says what is decided and why. A decision on a point theory section 9 leaves to the owner states the
choice this specification is written under and is marked **(the specification's own)**.

## 1. Where things are

**Decision 1.** Stage 2 builds:

| File | What |
|---|---|
| `tests/fable_constructor/fixtures/m8/sheet.txt` | the sheet: the source bytes of this file between the two `=====` lines of section 2.2 (not a rendering of them), UTF-8, ending in one newline |
| `tests/fable_constructor/fixtures/m8/passage.txt` | the chosen passage (decision 3), copied from its source line, with no newline |
| `tests/fable_constructor/fixtures/m8/units.json` | the twelve units of section 3.2, each with its text, its text number on the sheet, its source file, line and the sha256 of that line |
| `tests/fable_constructor/fixtures/m8/quotes_m8.py` | the quoting script (section 3): reads a reply, writes a JSON listing |
| `tests/fable_constructor/fixtures/m8/runner_m8.py` | the runner of L2's `follows change` claim on statements (decision 10) |
| `tests/fable_constructor/fixtures/m8/m8_driver.py` | files the sheet, the reference statements and each reply in a record; parses, runs, compiles, checks, computes M5's relations and the comparisons, replays, writes the report (section 4) |
| `tests/fable_constructor/fixtures/m8/reference_reply.txt` | the reference reply of section 6.2, written before any reader runs |
| `tests/fable_constructor/fixtures/m8/quote_cases.txt` | the quoting cases of section 6.3, written before the script first runs |
| `tests/fable_constructor/fixtures/m8/checker_case.txt` | two accounts that exercise the checker route (section 6.5) |
| `tests/fable_constructor/fixtures/m8/expected_m8.json` | every expectation of section 6 as data, committed before any reader was started (section 6 says what the history shows of the order) |
| `tests/fable_constructor/fixtures/m8/start_readers.txt` | what the orchestrating session does (section 5) |
| `tests/fable_constructor/fixtures/m8/replies/` | `reader_1.txt`, `reader_2.txt` and `started_with.json`, written by the orchestrating session (section 5) |
| `tests/fable_constructor/fixtures/m8/report/` | `report.json` and `report.txt`, written by the driver after the replies are on file (section 7), with `cells.json`, the record (`m8_record.jsonl.xz` and its head), `description.json` (decision 22) and, from fix round 1, `first_run/cells.json.xz` (the first run of record's cells) |
| `tests/fable_constructor/fixtures/m8/cases/` | fix round 1: `apostrophe.txt` (a quotation that ends before an apostrophe), `several_claims.txt` ((c1b) and (c2) under both rules), `marks.txt` (`no_receipt` decided by a quantity's text) |
| `tests/fable_constructor/test_m8.py` | the test: the parts that need no reply run always; the parts that read replies are skipped, saying so, until both are on file |
| `tests/fable_constructor/fixtures/brought_in/m8_audit/my_reply.txt` | the trial reply (ruling 8 of stage 2): the reply the reader of this specification wrote to the sheet, copied unchanged, with a manifest entry |

Nothing is added to `src/fable_constructor/`. One earlier milestone's file is changed, in a commit of its own:
`lang_m2.resolve` refuses a family id stated a second time with other worlds within one source, as M2 decision 9
says (ruling 4, finding A4), with a test in `test_m2.py`. `fixtures/MANIFEST.json` gets the trial reply's entry, and
`test_manifest.py`'s count of M1's rows leaves its folder out. *Why:* M3 B1 keeps the package free of any language
and case; the quoting script reads the language's comment and block rules, and the runner adapter reads L2's claim,
so both are fixture code like M2's parse script. The record's existing event kinds and input roles suffice (section
4.1). The passage's source is a tracked file and its digest is asserted from `units.json`.

## 2. The sheet

### 2.1 What it hands, and where each text comes from

M8: "Takes in: P1's problem text; the words of X008's accounts G and O; one passage the owner chooses."

| On the sheet | Source | Lines | sha256 of each line without its newline, leading spaces included (first 16 hex digits) |
|---|---|---|---|
| Text 1 | `tests/fable_constructor/fixtures/brought_in/x008/statements.l1` (sha256 `5e8237bdb0029d0d`), P1's `text:` lines | 6, 7 | `c59de12b617939de`, `ebadef726cf0e4ce` |
| Text 2 heading | the same file, G's header | 124 | `bab9fec994e51e3a` |
| Text 2 | G's two `kind` lines, its second `unchecked:` line and its `words:` line | 125, 126, 131, 132 | `06f891b3ac26b519`, `19958f55084e5ce2`, `949befa28ceabb3b`, `45a96d2ddde2210b` |
| Text 3 heading | O's header | 135 | `abc8621bf6b9f7a8` |
| Text 3 | O's `kind` line, its second `unchecked:` line and its `words:` line | 136, 139, 140 | `3e1f396bc6fee024`, `4f81e38e1a15e96b`, `13433649f9632ef5` |
| Text 4 | `semantics/audit/09_revision_stocktake/09_source_text_ch01_04.md` (sha256 at commit `ec1d238` `529fc0f469c60901`), the entry D1-26, from "Evolution" to "harmful" | 126 | line `c503e0602a761d10`; the passage itself `de02dce60283af98` |

**Decision 2 (what is handed of G and O).** Each handed line is the text after the line's keyword (`text:`,
`unchecked:`, `words:`), or, for a `kind` line, the kind's name, a colon and its words (`replicator: something of
which ...`), verbatim. Left out: the `claim` and `knowledge-of` lines (L1's menu forms, which L2 refuses, M2 decision
3; they are statements, not words), and each account's first `unchecked:` line ("every replicator in every world,
beyond the worlds of F1"; "every heritable variant in every world, beyond the worlds of F1"), which names X008's
family F1 and has no sense without it. The headings keep X008's names and the words after them ("gene-level",
"organism-level"), which are X008's words too. *Why:* M8 hands "the words of X008's accounts"; handing F1 would hand
X008's worlds, which are the answer holder's readings of P1; the names are left in because removing them hides
nothing from a reader who knows the case, and the sheet does not pretend otherwise.

**Decision 3 (the passage). (The specification's own; the owner has chosen none.)** The passage is the first
sentence of the stocktake's entry D1-26, without its page reference: "Evolution optimizes neither species nor
individual function but a gene's ability to spread against rivals; an optimal nesting date can be displaced, and the
peacock's tail is believed harmful". It is a summary written by an agent of this repository of pages of a book
(the entry gives pp. 89 to 92), not the book's words. *Why:* it is text already in the repository about the first
case; it was written by a writer other than X008, so it is not the answer holder's framing of P1; it makes claims
(a gene's spread against rivals, a displaced optimum, a harmful ornament) that the language can state only in part,
so what a reader leaves unwritten is informative; and it states the gene-level view, which a reader can read as
either account's support or as neither. Against it: it is a paraphrase, not a primary text, and its view is the
answer the case is about. A passage from outside the case (theory 4.2 asks for words the parser does not hold the
answer to) would need a case whose answer no reader holds, which M10's sealed problem is for.

### 2.2 The sheet, in full

The text between the two lines `=====` below is the sheet. The test asserts that `sheet.txt` is this text and that
each handed line in it is the source line of 2.1 as decision 2 cuts it.

=====
You have four short texts, below, and the description of a language for writing about worlds in which living things
carry copies that they pass on to their young.

What is wanted: what the texts say, written as statements in this language. Where a line comes from words of the
texts, end the line with those words, copied exactly, in double quotation marks after a `#`. For instance, if a text
said "for forty generations", a line `run 40` would read `  run 40   # "for forty generations"`. A line that comes
from no words carries no quotation. Where words can be read in more than one way, write each reading as a block of
its own.

Put the statements between two lines of three backticks (```). Anything you want to say about them can go outside
those lines.


THE TEXTS

Text 1

some heritable variants spread while the organisms that carry them survive less often than others
and some variants that help their carriers survive do not spread

Text 2, an account named G, gene-level

replicator: something of which copies are made, each copy made from an earlier copy, whose make-up can affect how many copies are made
vehicle: something a replicator is carried in, which lives or dies with the replicators in it
an adaptation is for the replicators whose copying it raises, which need not be the vehicle's survival
what spreads is what gets copied more; the organism is how copies are made and carried, not what is counted

Text 3, an account named O, organism-level

organism: something that lives or dies and leaves young that resemble it
an adaptation is for the organism that carries it
what spreads is what helps the organisms that carry it to survive and leave young

Text 4

Evolution optimizes neither species nor individual function but a gene's ability to spread against rivals; an optimal nesting date can be displaced, and the peacock's tail is believed harmful


THE LANGUAGE

Blocks. Statements come in blocks. A block starts with a line `problem <id>`, `world <id>` or
`account <id> <name words>`, and ends with a line `end`. An id is one word of letters, digits and underscores, and
every block has an id of its own: no two blocks share one. There is one statement to a line. A `#` starts a comment, which is not part of the statement. In world lines a number is a
whole number or a fraction (`3`, `9/10`); in expressions every number is a whole number. Numbers are never written
with a decimal point. A block with a line the language does not read is set aside whole; nothing in it is filled in
from anywhere else.

Ids refer to blocks of the same reply: a family names worlds, a claim names a family of a problem. A block that
names a block that is set aside is set aside too: a problem whose family names a world that is set aside, and an
account whose claim names a family of a problem that is set aside.

A problem block has at least one `text:` line, at least one `family` line and one `rivals:` line:

  text: <words>                       the problem in words
  family <id>: <world ids>            a named set of worlds; each names at least one world; a family id is
                                      stated once
  rivals: <account ids>               the accounts proposed for the problem; they need not all be written

A world block, with one locus. A world is run generation by generation from its start. In each generation organisms
are formed by pairing copies at random at their current shares; each organism survives in proportion to its
genotype's weight; the survivors pass on copies; the shares of the next generation are the shares among the copies
passed on. A world block of this kind has each line below; a `pass` line is written only where it is wanted.

  heredity copying
  locus <name>: <alleles>             the locus and its alleles, each a single letter, as in  locus A: D d
  per-organism 2                      each organism carries two copies
  survive <genotype> <weight>         one line for every genotype; a genotype is its two alleles written in the
                                      locus line's order (DD, Dd, dd); a weight is 0 or more
  pass <genotype> <allele> <share>    for a genotype of two different alleles: the share of the copies it passes on
                                      that are that allele; without this line each allele is passed with share 1/2
  start <allele> <share>              the allele's share among copies at the start, for every allele but the last
                                      (the last takes the rest) or for all (summing to 1)
  run <n>                             the number of generations, 1 or more

A world block with two loci has two `locus` lines and no `pass` line. It has each of its other lines:

  survive <genotype> <weight>         one line for every genotype of each locus (AA, Aa, aa, BB, Bb, bb)
  survive-across-loci product         an organism's weight is the product of its two genotypes' weights
  recombine <locus> <locus> <r>       the chance, from 0 to 1/2, that a copy passed on joins the first locus of one
                                      of the parent's two strands to the second locus of the other
  start <allele>-<allele> <share>     the share of a strand at the start: an allele of the first locus joined to
                                      one of the second (A-B, A-b, a-B, a-b); every strand but the last, or all

with `heredity copying`, `per-organism 2` and `run <n>` as above.

A world block with blending heredity, in which each young takes the mean of its two parents' values, has each of
these lines:

  heredity blending
  trait <name>
  survive <trait> <a> <b>             an organism with value z survives in proportion to the larger of 0 and a + b*z
  start <value>:<share> ...           the values at the start and their shares, summing to 1
  run <n>

An account block:

  kind <name>: <words>                a kind of thing the account speaks of
  quantity <name>(R) = <expression>   a quantity of R, defined by the account; each name once
  claim follows change <quantity> over <family>
                                      in every world of the family, at every generation, for every allele present:
                                      the allele's share rises where the quantity is above 1, falls where it is
                                      below 1, and stays where it is 1
  replicator: locus <L>               what the account's claims are about: the alleles of locus L,
  replicator: stretch <L1>-<L2>       or the strands over two loci
  span: <n>                           how many generations ahead each claim reaches
  claim predicts next <quantity> over <family>
                                      in every world of the family that has the replicator, from the run's shares at
                                      each generation t: the quantity applied span times (each time reading the
                                      shares the last application gave) gives the run's shares at generation
                                      t + span, for every allele or strand, to within 1/1000000000
  update: next(R) = <expression>      the account's own rule for R's share in the next generation; it goes with one
  transport: glossary                 transport line, which says which parts of a world the rule's parts stand for:
  transport: anchors <entry>; ...     glossary, each to the world's part of the same kind; or anchors, each entry
                                      `<part> -> <part> <part> ...`, a part of the account and the world's parts it
                                      stands for, a part written update, start(<allele>), survive(<genotype>) or
                                      pass(<genotype>,<allele>); the entry `parameters -> same` sends each start,
                                      survive and pass part to the world's part of the same name. Anchors name the
                                      update, and, for each kind of part the rule reads (start shares through freq
                                      or p, weights through survive, passing through share), an entry or
                                      `parameters -> same`
  unchecked: <words>                  what the account says lies beyond its families
  words: <words>                      the account in words

An account has at least one claim. An account with a `replicator:` line makes only `predicts next` claims and needs
a `span:` line; an account without one makes only `follows change` claims.

Expressions are built from whole numbers, + - * /, brackets and these:

  p(R)                 R's share now
  sum(<expression>)    the sum over the genotypes g of the locus; no sum inside a sum. Only inside a sum:
    freq(g)            g's share among organisms before survival, by random pairing at the current shares
    survive(g)         g's weight
    share(g,R)         R's share among the copies g passes on
    count(g,R)         the number of copies of R in g

In an account with a `replicator:` line these are read at the replicator: for a stretch, g runs over pairs of
strands, survive(g) is the product of the two loci's weights, and share(g,R) is the copies of strand R in g over 2
(the strand passed on whole). Such an account may also use `run_sum(<expression>)`, the sum over the genotypes as
the run forms them, inside which `run_freq(g)`, `run_survive(g)`, `run_share(g,R)` (as the run passes copies on,
recombination included), `count(g,R)` and `p(R)` are read; a quantity with `run_sum` is applied once only, so a claim
over it has span 1. A quantity's name does not appear in an expression.

A world written as a block:

  world Z
    heredity copying
    locus B: B b
    per-organism 2
    survive BB 1
    survive Bb 1
    survive bb 1
    start B 1/2
    run 10
  end
=====

**Decision 4 (the language in the form a reader gets it).** The sheet describes L3's lines and their meaning in its
own words; it does not hand the M2 or M4 specification. It gives one world block as an example, written for the
sheet and on file nowhere else, in which nothing acts, and no account block. *Why:* the specifications carry
decisions, audit findings, the names of the build sessions and, as examples, accounts written by answer holders
(`accounts_m2.l2`'s `Gu` states the copying step, the gene-level quantity); handing them is handing the answer's form
and an authority's voice. An account example would carry a quantity, and every quantity on file was written by an
answer holder. The world example shows the block form; its content (no selection, fair passing, start 1/2) is the
plainest a world can be. Against it: a reader without an account example may write accounts the parser refuses; that
is reported (section 7), and whether anyone else can write the language "without filling forms is untested" (theory
4.1, C006), which is what M8 can begin to show.

**Decision 5 (what the sheet leaves out).** The sheet does not mention a script, a parser, a run of what the reader
writes, a comparison, a record, the case's name, the build sessions or this repository; it names no file and asks for
no form beyond the language's lines and the quotation. It does not tell the reader what to avoid. It names no
refusal code and lists none. *Why:* the owner's remarks (introduction); M2 decision 8 (a refusal names no forms). The
test asserts that the sheet contains none of the words `test`, `grade`, `score`, `correct`, `expected`, `answer`,
`verdict`, `checker`, `parser`, `script`, `milestone`, `M8`, `fixtures`, `.py`, `.md`, `.json` (case ignored, whole
words for the words).

**Decision 6 (what the sheet asks for).** It asks for "what the texts say, written as statements", each line quoting
the words it comes from, each reading its own block. It does not ask for every reading, for a number of blocks, for a
ranking or for an explanation; it does not ask the reader to fill every line or to mark lines that come from no
words (a line with no quotation is the mark). *Why:* M8's "Built"; theory 4.2 ("It is not asked to rank, list ten or
fill a large form"); "fills no gap" is not asked for by name, since a world needs numbers the words do not give, and
asking for no gap to be filled while the language requires one would be a contradiction a reader resolves by
guessing; a number with no quotation shows where it was filled.

## 3. The reply and the quoting script

### 3.1 The statements text of a reply

**Decision 7.** A reply is the reader's last message as the orchestrating session receives it, filed unchanged. Its
**statements text** is: if the reply has one or more lines that, stripped of spaces, begin with three backticks, the
lines between each such line and the next such line (an opening fence and its closing fence; an opening fence with
no closing fence runs to the end), joined in order with newlines; otherwise the whole reply. Every line number the
script and the driver report is a line of the statements text, with the reply's own line number beside it. Text
outside the fences is filed with the reply and reported, and not parsed. *Why:* the sheet asks for the statements
between fences, so that prose said about them is not refused line by line as outside any block; a reply without
fences is still read.

### 3.2 Units: what counts as a sentence

**Decision 8.** The sheet's texts are divided, before any reply, into twelve **units**: each handed line, and each
part of a handed line between `; `. The texts are not divided at full stops: P1's two lines are one sentence in
X008's two `text:` lines, and Text 4 is one sentence. A unit is the script's "sentence".

| Unit | Text | Words |
|---|---|---|
| T1.1 | 1 | some heritable variants spread while the organisms that carry them survive less often than others |
| T1.2 | 1 | and some variants that help their carriers survive do not spread |
| T2.1 | 2 | replicator: something of which copies are made, each copy made from an earlier copy, whose make-up can affect how many copies are made |
| T2.2 | 2 | vehicle: something a replicator is carried in, which lives or dies with the replicators in it |
| T2.3 | 2 | an adaptation is for the replicators whose copying it raises, which need not be the vehicle's survival |
| T2.4 | 2 | what spreads is what gets copied more |
| T2.5 | 2 | the organism is how copies are made and carried, not what is counted |
| T3.1 | 3 | organism: something that lives or dies and leaves young that resemble it |
| T3.2 | 3 | an adaptation is for the organism that carries it |
| T3.3 | 3 | what spreads is what helps the organisms that carry it to survive and leave young |
| T4.1 | 4 | Evolution optimizes neither species nor individual function but a gene's ability to spread against rivals |
| T4.2 | 4 | an optimal nesting date can be displaced, and the peacock's tail is believed harmful |

*Why:* M8 asks for "the sentences no line quotes"; the sheet's texts are not all divided into sentences, and a
division by line and `; ` is fixed before any reply, follows X008's own lines and needs no judgment.

### 3.3 What counts as a quotation, and what it quotes

**Decision 9.**

- **Statement lines.** A line of the statements text is a statement line when it lies inside a block (by the
  parser's rule: a header line whose first word is `problem`, `world` or `account` with at least one more word opens
  a block, `end` closes it, a header inside an open block closes that block and opens the next; M2 spec 2.1) and is
  not empty once its comment is removed, and is not `end`. A header is a statement line.
- **Quotations.** A statement line's quotations are read from its comment (the text after its first `#`): every
  stretch between two double quotation marks, straight (`"`) or curly (`“` `”`). The marks pair in order, the first
  with the second, the third with the fourth; an unpaired last mark opens no quotation, and the line is listed under
  `unpaired_marks`. A quotation that contains
  `...` or `…` is split there into pieces, each read as a quotation of its own. A comment-only line, a line outside
  any block and the `end` line quote nothing, whatever their comments hold.
- **Matching.** Each text of the sheet is one string: its handed lines joined by single spaces. Both a quotation and
  the text are normalised: lower case; curly apostrophes and quotation marks made straight; every run of white space
  made one space. The quotation is stripped of white space and of `.`, `,`, `;`, `:`, `!`, `?` at either end. It is
  *found* at each place where it occurs in a text, starting and ending at a word boundary (the character before and
  the character after are not letters, digits or apostrophes, or are the string's ends). An apostrophe is part of a
  word: `"the peacock"` is not found in "the peacock's tail", as `"rival"` is not found in "rivals". A quotation that
  is empty after stripping is not read. A quotation found in no text is looked for in the whole sheet; one found
  there (in a heading, say) is listed under `quotations_found_elsewhere_on_sheet`, apart from one found nowhere.
- **What a quotation quotes.** Each place it is found covers a stretch of its text; it quotes every unit whose stretch
  that place overlaps. A quotation found at more than one place is listed as found more than once. What it quotes is
  given under two readings side by side (ruling 7): **any_place**, in which it quotes the units of every place it is
  found at, and **single_place**, in which only a quotation found at exactly one place quotes anything. No smallest
  length is set.
- **Refused blocks.** A block is refused when `lang_m4.parse` followed by `lang_m4.resolve([("reply", blocks)])`
  refuses it (as the driver files it, decision 13). A line of a refused block still quotes; the listing marks the
  units quoted only by lines of refused blocks.

*Why:* the sheet asks for words "copied exactly"; normalising case, white space and quotation marks keeps a quotation
copied from the sheet exact in what matters to a reader's eye and cannot join words the text does not join; the word
boundary keeps "rival" from quoting "rivals". The parser removes comments, so a quotation changes no statement's
content or identity (M2 decision 15).

### 3.4 What the script lists

**Decision 10a.** `quotes_m8.py <reply>` writes one JSON object:

| Key | What |
|---|---|
| `unquoted_units` | under each reading (`any_place`, `single_place`), the ids of the units no statement line quotes, in the order of section 3.2: **M8's list**, under two readings |
| `only_refused` | under each reading, the units quoted only by lines of refused blocks |
| `units` | per unit: its id, words, and the statement lines that quote it under `any_place` (block id, line numbers, the quotation, the number of places it is found at, whether the block is refused) |
| `lines_without_quotation` | the statement lines with no quotation that is found (block id, line numbers, line) |
| `quotations_not_found` | each quotation found nowhere on the sheet (block id, line numbers, quotation) |
| `quotations_found_elsewhere_on_sheet` | each quotation found in no text and elsewhere on the sheet |
| `unpaired_marks` | each statement line whose comment has an unpaired last quotation mark |
| `quotations_found_more_than_once` | each such quotation with the units of each place |
| `outside_blocks` | the non-empty, non-comment lines outside any block, and the lines outside the fences, counted |

The script reads the sheet's units from `units.json`, the sheet from `sheet.txt`, and which blocks are refused from
`lang_m4.parse` of the statements text followed by `lang_m4.resolve`; it reads nothing else. The rule is the function
`quote_listing(texts, units, reply, sheet)`, which takes any texts, any list of units and a reply and returns the two
readings under the names above (ruling 11); `listing(reply)` calls it on M8's sheet and adds `read_from`: the script,
`units.json` and `sheet.txt`, each by path and sha256 (fix round 1, ruling 6). The record names the same three files on
each reply's source event (decision 11 item 4), so M8's list can be made again from the record: the reply's text is
the source, and the script and the units are the files of those digests. *Why:* M8: "a script that lists the sentences no line quotes"; the other keys
are what a quotation can show beside it (where a line comes from no words, where a reader misquoted).

## 4. How a reply is filed and what is run on it

### 4.1 The record

**Decision 11.** One record per run of the driver, in a temporary directory, with the head file of M3 (M2 decision
13b). Events, in order:

1. a `source` event for the sheet (language `sheet`), writer `{"name": "the M8 build agent", "as": "model"}`;
2. the reference statements (section 4.3): `statements.l1` and `statements_b.l1` as `source` events (language L1 and
   L1b), writer X008 (build session 6), model; and, read by `lang_m4` from those texts resolved together, the world
   statements W0 to W6 and B1 and the problem statement P1 of `statements.l1`, and the problem statement P2 and the
   account statements Gb, Ob and Cb of `statements_b.l1`, each a `statement` event under X008 as writer naming its
   source. What each reads (A12): a world nothing; P1 and P2 the worlds of their family F1; Gb, Ob and Cb both P1 and
   P2, the parsed problems that state F1;
3. the runner input: one `runner` input for `runner_m8.py`, whose ref lists among its data files M4's `runner_m4.py`
   (which it calls for `predicts next` claims), M1's `lang1_m1.py`, X008's `lang1b.py` and `lang1.py`, and the
   driver; and M4's `tolerance` input (`1/1000000000`, writer X009, as M4's driver files it);
4. for each reply: a `source` event (language `reply`) holding the whole reply and its sha256, reading the sheet's
   event, writer the reader (decision 12); from fix round 1 its payload also names the reply's table prefix
   (`table_prefix`) and the quoting rule's ref (`quoting`: `quotes_m8.py` with `units.json` and `sheet.txt` as data
   files; ruling 6), and the parser's ref on every statement lists `quotes_m8.py` among its data files, since the
   script cuts the statements text a statement is parsed from (decision 7). M2's table of event kinds gives a source no reads; this one reads the
   sheet's source, which `record.py` allows, so that the record says what the reader was answering (B7). Then a
   `statement` event for each parsed block, in the order worlds, problems, accounts, each kind in the order of the
   text (so that each reads, filed before it, the statements its references resolve to: a problem the worlds of its
   families, an account the parsed problems of the same reply that state its claims' families), writer the reader,
   naming the reply through `payload.source`; then a `refusal` event for each refused block, in the order of the
   text, writer `{"name": "lang_m4.parse", "as": "script"}`, as M4's driver files refusals (C6);
5. runner cells (4.4); then, if an account of a reply reaches the checker, the checker route's statements, inputs,
   compile refusals, families, job sets, compiles and checks (4.5);
6. a `replay` event (4.8).

Admission is never filed. No event kind or input role is added. *Why:* M2 spec 3.1 and 3.2; theory 4.3 ("Accounts
and readings are not inputs"): a reply is a source and its blocks statements, while the worlds in it, being worlds,
are conjectures written by a model (M2 decision 12a).

**Decision 12 (the reader as writer). (The specification's own**, theory 9 item 2, for the boundary.) Each reader is
a writer `{"name": "M8 reader <n>, a fresh agent started by the orchestrating session with the sheet as its one
message (replies/started_with.json)", "as": "model"}` (reworded in fix round 1, review 2.5: a reader had, beside the
sheet, what the client adds, which cannot be seen, so the name no longer says "the sheet alone"); its acceptor is
`null`. The record requires a boundary tag a model states (M2 decision 13); the sheet does
not ask the reader for one (decision 5: no form beyond the language), so the M8 build agent states `inside_beta` for
the reader's events, as the M3 to M6b build agents did for theirs ("not a judgment"), and the reply's source event
records `"boundary_stated_by": "the M8 build agent, not the reader"`. A compiled reader account's
`author_boundary_tag` is that tag. *Why:* the theory's table gives the model the parser's role inside the
constructor (4.3); the value matches every earlier milestone's and the loader's default, so no verdict differs from
one the earlier milestones would give; the field says who stated it.

### 4.2 The parse

**Decision 13.** The statements text of each reply is parsed by `lang_m4.parse` (L3, which hands L2's blocks to
`lang_m2`; M4 spec 2) and resolved alone: `lang_m4.resolve([("reply", blocks)])`, so a reference resolves
only to a block of the same reply, earlier or later, as M2 decision 9 gives within one source. Each reply is resolved
apart from the other and from X008's statements. A block refused for any reason is a `refusal` event and enters
nothing else. `lang_m4`'s version string is `lang_m4 2` from fix round 1 (ruling 9, review 3.1): `lang_m4.resolve`
refuses more since `lang_m2 3` (decision 1), and no stored record or digest of an earlier milestone names
`lang_m4.py`'s digest, so the string was raised; the parser's ref on each statement records it and, as `over`, the
version of `lang_m2` beneath it. *Why:* the sheet says ids refer to blocks of the same reply; a reader saw no other block, so a
reference to an id it never saw is not to be resolved to X008's block of that name; two readers' `W1`s are different
worlds, and resolving them together would refuse one as `duplicate_id`.

Names in tables are the source's prefix and the block's id: `R1.` and `R2.` for the readers, `X.` for X008's
statements, `REF.` for the reference reply, `TRIAL.` for the trial reply, `CASE.` for the checker case (`R1.W3`,
`X.Gb`); on the checker side the nine of `accounts_m2.l2` are named as M1 (b) names them (`G`, `O_anch`, ...).

**Decision 13a (refusals that follow from a refusal; ruling 3, A2).** The sheet says that a block naming a block that
is set aside is set aside too. The report marks each refusal of each refused block as the block's own or as following
from a named refused block of the same reply: an `unresolved_reference` of a problem's family that names a refused
world block, or of an account's claim whose family a refused problem block of the reply states. For a block whose
refusals all follow, the report says whether its text parses taken by itself (`lang_m4.parse` of the block's text
alone gives no refusal).

### 4.3 The reference statements

**Decision 14.** X008's accounts "as written in the language" are Gb, Ob and Cb of `statements_b.l1`, with W0 to W6
and B1 of `statements.l1`. G and O of `statements.l1` are refused by L2 as menu forms (M2's "Done when"), so they have
no statement in the language; Gb and Ob are X008's own statements of G and O with quantities defined (X008 part B),
and Cb is X008's third reading, "each carrier counted once". *Why:* M8 compares the readers "with X008's accounts";
part B is where X008 wrote them in a form L2 reads, and Cb is X008's own second reading of O's words, which belongs
beside the readers' readings.

### 4.4 Runner cells

**Decision 15 (which cells).** One table, the **pool**: every claim of every account statement (the readers', and
X's Gb, Ob, Cb) in every world statement of the pool, which is X's W0 to W6 and B1 and every world statement of every
reply. A claim is run in every pool world whatever family it names; the cell's `args` record `{"account", "claim_index",
"world", "scope": "pool"}`. *Why:* the readers' accounts claim over their own worlds and X008's over F1; only cells on
common worlds compare them, and M5's runner relation needs a cell for every account in every world of a table
(`retention.runner_relation` refuses a missing cell). The as-written relation (4.6) is derived from the pool cells,
not run again.

**Decision 16 (which runner).**

- `claim predicts next` (L3, an account with a `replicator:` line): `runner_m4.run_cell` with the tolerance input,
  as M4 runs it, on the world's parsed content, called by `runner_m8.run_cell`.
- `claim follows change` (L2): `runner_m8.run_cell`, which gives the claim to X008's `lang1b.check_follows_defined`
  (fractions, `limit_denominator` each generation, as part B ran), with the world read from the world statement's
  text by M1's copy of X008's library (`lang1_m1.parse`, as M6b's `l1_world` does) and the account built from the
  statement's parsed quantities by `lang1b`'s own expression reader. A two-locus world is not read by that library:
  the cell is `not applicable` with the reason "a two-locus world: this claim's runner takes one-locus worlds". A
  blending world is `not applicable` by `lang1b`'s rule. A world whose mean survival is 0 at some generation (L2
  allows weights of 0) makes `lang1`'s step divide by zero; the cell is then `unevaluable`, with the generation, as
  M4's runner gives it (ruling 5, A6). A one-locus world L2 reads and X008's library refuses is `not applicable`, the
  library's refusal as the reason.
- The runner part (M2 spec 3.3; `derive.no_receipt` compares `quantity_from` with `runner_step`): where the runner
  returns `not applicable`, the step is not run: `runner_step` is `not run`, so no mark is derived for that cell, as
  M4's runner part does for a blending world (ruling 5, A5). Otherwise, for `predicts next`, M4's `runner_part`; for
  `follows change`, `quantity_from` is `step_copying` when the quantity is the text of X008's ratio
  `sum(freq(g)*survive(g)*share(g,R)) / (p(R) * sum(freq(g)*survive(g)))` (Gb's `copies`, X008 result 2: the copying
  step written as a ratio), both sides compared after `ast.unparse` (the parser's normalised text is
  `sum(freq(g) * survive(g) * share(g, R)) / (p(R) * sum(freq(g) * survive(g)))`; C4), and `quantity <text>`
  otherwise; `runner_step` is `step_copying`.

*Why:* L2's claim has no runner in the package or in M4 (M4 decision 5; M6 decision 11 leaves L2's claims unrun on
M4's runner); X008's part B runner is the one that defines the claim (M2 decision 4 cites it) and the one M3 ran Gb,
Ob and Cb with, so X's cells here must equal M3's part B cells (section 6.4). The textual mark follows M2 decision 14's
rule (a verdict fixed by how the runner is written); M5 marked Gb's cells by a stated identity (`stated_marks.json`)
because M3's part B cells carry no such runner part; here the rule is textual and covers any reader account that
writes the same ratio. The mark is decided by the quantity's text (fix round 1, review 2.10): the same quantity with
its factors in another order carries none, for `follows change` here and for `predicts next` by M4's rule
(`runner_m4.GRAIN_STEP`); `cases/marks.txt` has both, and the test asserts each.

**Decision 17 (an undecided cell).** M4's runner can return `unevaluable` (M4 decision 17), which M5's
`runner_relation` does not read (its verdicts are `holds`, `fails`, `not applicable`, `read`). In the plain table
handed to M5, a cell whose verdict is `unevaluable` enters as `not applicable`; the filed cell keeps `unevaluable`, and
the report lists every such cell. *Why:* theory 9 item 11's reading (ii) drops a claim "whose verdict is neither holds
nor fails" as it drops one that does not apply; under reading (i), `retention.world_state` makes any verdict other
than holds or fails "not comparable", so entering `unevaluable` as `not applicable` gives the same state there too (B2). `retention.py` is not changed.

### 4.5 Checker cells

**Decision 18 (ruling 6).** An account statement of a reply that has `update:` and `transport:` lines is compiled by
M2's `compile_m2.compile_spec` as a candidate on M1 (b)'s one target: W0 as base and **seven jobs**, W1 to W5, Wc and
Wt (P1t's family F1t in `accounts_m2.l2`), of which M5's 31 checker subsets read the five W1 to W5 and the other two
are probe jobs (A7 (a)). Filed for it, as M3's second recorded run files them (with the problem statement P1t and
the world statements Wc and Wt of `accounts_m2.l2`, P1t reading its seven worlds): the base world, the job family,
the target, the prefixes, the runs, the bound settings, the scope exclusion, the query, the contract provenance,
and M1's `restatement_judgment` (stated by the M1 fixture script, "nobody judged it").

- **Configurations (A7 (b)).** No one has judged whether a reader's account restates anything, and M1's
  script-stated judgment was written for other accounts. A reply's account is therefore run in the four
  configurations that need no judgment (`strengthened_v1` and `strengthened_v2_unassigned`, each with bound `pos`
  and `nopos`); the two `strengthened_v2_assigned` configurations are not run for it, and the report says so and why.
  The nine of `accounts_m2.l2` (G and the eight variants of O of M1 (b), written in L2, each statement reading P1 and
  P2) are run in all six, with M1's script-stated judgment in the two that need one, marked `script_stated`.
- **Names (A7 (c)).** A reply's account `<id>` of table name `<prefix>.<id>` is compiled under the compile id
  `<prefix>_<id>`: candidate `cand_<prefix>_<id>`, prefix `<prefix>_<id>_` (filed in the `prefixes` input beside the
  nine's), so that no two filed candidates share a name. The compile's arguments name the compile id, the run, the
  bound setting and the job. Checker cells are named by table name, not by statement id.
- **Duplicates (A7 (d)).** A reply's account whose content key (c1, the family id left out) equals one of the nine's
  is a duplicate filing (M2 decision 15) and enters the family once, as that account.
- **Refusals.** Each other account is compiled once (`strengthened_v1`, `pos`, W1) before any job set is filed; an
  account the compile refuses (`no_route`, `not_one_target`, `update_not_compiled`, an anchor not in the target, ...)
  is a `refusal` event (writer `{"name": "compile_m2.compile_spec", "as": "script"}`, reading the account statement)
  and gets no cell.
- **Families and job sets.** If at least one reply account compiles: one `family` input holds the nine and the
  compiled reply accounts, read by the checks of the four configurations without a judgment; another holds the nine
  alone, read by the checks of the two with one. One job set per configuration (its questions depend on the mode).
  If no reply account compiles, no checker cell is run, and the report says so.

Checker cells are read through one re-run (`cells.file_check` re-runs a cell that times out once); a cell that times
out on both calls is filed as a timeout. *Why:* the checker takes only worlds that are parameter edits of one target
(theory S-1; M2 decision 5), and M1 (b)'s is the one on file; M5's relation is taken over the cells of one job set
(M5 decision 2a), so X's accounts are checked again beside the readers'. The nine are M2's transcription of X008's G
and of M1 (b)'s variants of O, not X008's own text; on the checker side nothing of X008's own is on file in L2.

### 4.6 M5

**Decision 19 (the runner relation).** `retention.runner_relation` on plain tables made from the pool cells
(`retention.runner_cells_of`, then decision 17), under both readings of theory 9 item 11 and both orders (M5
decisions 16 and 17), with marks as M5 gives them (`no_receipt`; M4's origin marks under T1 and T2 for cells with an
`origin_basis`). Tables:

| Table | Accounts | Worlds | Subsets |
|---|---|---|---|
| **as written**, one per reply | that reply's parsed accounts | that reply's parsed worlds | each world alone; each family a parsed problem of the reply states; all the reply's worlds |
| **X on F1** | X.Gb, X.Ob, X.Cb | X.W0 to X.W6, X.B1 | M1's runner list (the 255 non-empty subsets of F1) |
| **pool** | every parsed account of every reply, and X.Gb, X.Ob, X.Cb | the pool's worlds | each world alone; F1; each reply's worlds; each family a parsed problem states; the whole pool |

In an **as written** table, a cell whose world is not in the family the claim names enters as `not applicable`
(reason: outside the claim's family); the filed pool cell is unchanged. From fix round 1 (ruling 2), each as-written
table is also given under a second rule, added after the result under the first was seen and marked so in the report:
a claim whose family does not hold the world is **left out** of that world's verdicts, and an account none of whose
claims names a family holding the world is not comparable there (computed by `retention.world_state` and
`retention.set_state` on the claims left in; `retention.runner_relation` is not used for it, since it asks for a cell
of every claim in every world). Under the first rule, reading (i) is "not comparable" in every world for any account
whose claims are over separate families. The report gives both and asserts neither; which rule an as-written table
should use is the owner's (section 9). *Why:* "M5 is run on each reader's accounts"
(M8): as written, a claim says nothing about a world outside its family, which theory 9 item 11 calls a claim that
does not apply; on the pool, accounts are compared on common worlds. All non-empty subsets of a reader's worlds may
number more than a million; the subsets are chosen by a rule filed now, before any reply's size is known.

**Decision 20 (the checker relation).** If checker cells were run (decision 18): `retention.checker_cells_of` on
each configuration's checks (variants renamed to table names, decision 18) and `retention.checker_relation` per
configuration over M1's 31 checker subsets with Wc and Wt as probe jobs, as M5 computes them, for the family of
decision 18, for the nine alone, and for each reply's compiled accounts alone. Nothing is set beside it; M5's pairing of a checker row
with the runner (M5 decision 20) is for F1's parts A and B only.

### 4.7 Comparisons

**Decision 21.** Every comparison is derived from the record by a rule stated here; none is a judgment.

- **(c1) Identity.** A world's content digest (M2 decision 13a). An account's **content key**: the canonical JSON of
  its parsed content without id, name, comments and line numbers, with every claim's family id replaced by `*`.
  (The content digest covers the family id, which in each reply names that reply's own family.) The key compares
  text, not claims: it holds the kinds, the `words:` and `unchecked:` lines and the quantity's name, so two accounts
  with one expression under two names differ by it (B6).
- **(c1b) Expressions.** An account's **expression key**: the canonical JSON of the **set** of its distinct (kind,
  expression) entries, one per distinct quantity however many claims state it, each expression as the parser
  normalises it, with its `replicator:` and `span:`; nothing else (ruling 10, B6; the set rule is fix round 1's ruling
  1, review 1.1). The rule as first written listed one entry per claim, in the order of the claims, so two accounts
  that state one quantity over different numbers of families differed by it; it is reported beside the rule as it
  now stands, under the name `c1b expressions, first rule`. The rule as it now stands was written after the replies
  had been read and after the run of record on them was seen.
- **(c2) Values on F1's states.** For each `follows change` quantity, its value at every state of X008's runs of W0
  to W6, the states as `lang1b`'s check steps them (`step_copying` with `limit_denominator` each generation,
  generations 0 to `run − 1`, every allele present; `lang1.run_world` stores floats, B3), exact, by `lang1b`'s
  evaluator; two
  quantities **agree in value** when every value is equal, and **agree in sign** when every sign of the value minus 1
  is equal (what the claim reads). A division by zero is a value of its own (`undefined`). For each `predicts next`
  quantity whose replicator is `locus A` (F1's locus), its one-step prediction from every state of `runner_m4`'s runs
  of W0 to W6, compared within 10^-12; a reader's own locus name thus decides whether its `predicts next` quantity is
  compared at all (C5), and one not compared matches nothing. Quantities of the two claim kinds are not compared with
  each other by value, and predictions are not compared by sign. Two accounts agree when every claim of each agrees with some
  claim of the other. This rule was written in stage 2, part 2, after the replies had been read (both readers state
  one quantity once per family); the history holds the change, the run of record and the report in one commit
  (`0d35a56`), so it does not show whether the route had run on the replies before. The rule as first written (`acc311d`:
  as many claims, the i-th of one kind, every claim's values agreeing) is reported beside it under the names `c2
  value, first rule` and `c2 sign, first rule` (fix round 1, ruling 1). Under the first rule nothing matches across
  any pair on these replies (only R1.G with R1.T4 inside R1, in value); the report gives the classes each rule gives.
- **(c3) Behaviour on the pool.** An account's state in each pool world under each reading (decision 19). Two accounts
  **behave alike** when their states are equal in every pool world under both readings.
- **(c4) Between sets.** For two sets of accounts A and B (R1, R2, X), and each of (c1), (c1b) under both rules, (c2)
  in value and in sign under both rules, and (c3): the accounts of A that match no account of B, and those of B that
  match none of A. Beside it, for each comparison, the **classes** it gives over the pool's accounts (the accounts
  joined by the relation, directly or through others).
- **(c5) Units.** The units each reply quotes, and those both quote.

The report gives (c4) for the three pairs (R1, R2), (R1, X), (R2, X) side by side. *Why:* M8: "how the readers differ
from each other and from X008's accounts"; theory 4.2's test compares a difference between parsers with a difference
between a parser and the answer holder; these numbers are what such a comparison would use, and here they are
reported without that reading (introduction).

**Decision 22 (which readings each reader wrote).** For each unit, the blocks of each reply whose statement lines
quote it, grouped by block kind and marked parsed or refused; a unit quoted by two or more parsed blocks of one kind in
one reply is reported as read in that many blocks. Beside this mechanical table, the report has a short description
of each reply's readings written by the M8 build agent after reading the replies, headed as a model's description
and not derived. *Why:* M8: "the report says which readings each wrote"; the language has no reading block (section
10), so a reading is recognised by the words it quotes; the description says what the table cannot.

### 4.8 Replay

**Decision 23.** M3's `replay` on the record, with the parser `lang_m4`, the runner `runner_m8` (taking world,
account and tolerance from the events a cell reads) and a recompiler of M2's compile that reads the compile id, run,
bound and job from the compile's arguments and everything else from the events it reads; every statement, compile
and runner cell must replay as the same. Checks are left out of the replay: a checker call's first result is not
stable on this machine (the first run of record's cell B9/W3 in `strengthened_v1/pos` timed out on its first call and
settled on its re-run, and settled on its first call in two later runs; section 14), so a replayed check could differ
from the filed one with nothing wrong; the filed cells are read through their re-run as filed, and are checked by
running the route again, not by replay. *Why:* M2 spec 4.1; the record is what the report's numbers are derived from.

**Decision 23a (what the record holds, and what it does not; fix round 1, ruling 6).** From the record alone, with
no checker call, `m8_driver.derived_again` makes again every part of the report derived from it: each reply's parse
and refused list (the reply's text is its source event), the quoting listing under both readings (the script,
`units.json` and the sheet are named by digest on each reply's source, decision 10a), the runner tables under both
rules and readings, the marks, the comparisons under both rules, the checker cells and relations, the cells read
through a re-run, the worlds' marks and the guesses' outcomes; the run of record asserts it before it writes, and the
test asserts it against the stored report. Not in the record, and reported beside it: `description.json` (decision
22, a model's description of the replies, not derived), the guesses as filed (decision 25, in `expected_m8.json`;
their outcomes are derived, by code written after the replies had been read, section 13), `started_with.json`
(decision 24, the orchestrating session's account of how the readers were started) and the comparison of runs
(decision 26). These are statements by their writers about the run, not results of it, so the record does not file
them as events.

## 5. What the orchestrating session does

**Decision 24 (ruling 1, A11).** `start_readers.txt` says, for the orchestrating session:

- **Two readers** (M8: "two readers' replies"), each a fresh agent, started apart; neither sees the other's reply. No
  third: a reply that the cascade of decision 13a empties is a result and is reported as one.
- **How each is started:** from the command line, in an empty folder outside this repository, with no tools of any
  kind, no connected servers, no settings or instruction files and an empty system prompt; the whole of `sheet.txt`
  as the one message, nothing added before or after it; one turn. The orchestrating session has tried this and can
  start a reader so. With no tools, a reader reads no file, so no reply is classified by the files it read.
- **One reply each.** The reader's last message is the reply. No follow-up is sent; a question in place of statements
  is the reply. A reader is started again only if it ends with no message or a technical error, and that is recorded.
- **Where a reply lands:** `tests/fable_constructor/fixtures/m8/replies/reader_1.txt` and `reader_2.txt`, the message
  exactly as received (UTF-8), and `replies/started_with.json`: per reader, the time started, how it was started,
  the context the client itself sends before the message (about a thousand tokens), that the reader brings its own
  knowledge of the case, the count of tokens in and out, and whether it was started more than once and why. (As it
  went, section 13: the client's context cannot be seen and is not recorded, so a reader did not have the sheet alone
  in the strict sense; and the sheet was sent without its final line break, whose digest `started_with.json` names
  beside the file's, as corrected after the review.) No model
  name is recorded in the repository; the raw output of the start, which carries one, stays in local working
  material.
- The session commits the replies and hands back; the M8 build agent then runs stage 2's second part.

*Why:* the brief: the readers are "fresh agents the orchestrating session starts with the sheet and nothing else";
the cost on file is about 119,000 tokens a reader, about 66,000 of it there before the sheet was opened (evidence,
section 1), and a sheet alone should cost far less; what was in a reader's context bears on everything the report
says, so it is recorded rather than assumed.

## 6. Expectations, filed before any reader runs

Everything in this section is in `expected_m8.json`. An expectation changed after a run is recorded as changed, with
the run that prompted it. What the history shows of when they were filed (corrected in fix round 1, review 2.3): the
entries under `filed_before_runs` were first committed in `acc311d`, together with the quoting script, the runner
adapter and the driver and with `filed_after_run` entries that record those scripts' first runs, so the history does
not show that they were filed before the scripts first ran; it shows that they were filed before either reader was
started (`acc311d` precedes the replies' commit `744018b`, and the start times in `started_with.json` follow it), and
that `expected_m8.json` did not change between `acc311d` and `0d35a56`. Every figure under `filed_before_runs` equals
this section as committed at `20f0d07`. Entries under `filed_fix_round_1` were written in fix round 1 with the cases of
`cases/`, before the round's code and before the driver ran on those cases, and after the run of record of stage 2
was seen. The tests read `filed_before_runs` (sheet, units, reference reply, quoting cases, X on F1, checker case,
guesses), `filed_after_run` (the reference reply's and quoting cases' second halves, the trial reply, and from fix round
1 the checker case's marked rows) and `filed_fix_round_1`; `pool_with_ref`, `checker_ref` and `for_any_reply` are prose
that the tests restate in code.

### 6.1 The sheet

`sheet.txt` is section 2.2's text; its handed lines equal the source lines of 2.1 as decision 2 cuts them, each source
line with the sha256 of the table; `passage.txt` has sha256 `de02dce60283af986ebb29d5c81c483be109b98787c76282c9bbf5f69f0a8727`;
the sheet contains none of decision 5's words. The sheet's own sha256 is computed when the file is written, filed in
`expected_m8.json` and asserted after.

### 6.2 The reference reply

`reference_reply.txt` is a reply written by the M8 build agent before any reader runs, the reference for the script
and the driver: one fenced section holding `statements_b.l1`'s P2, `statements.l1`'s W0 to W6 and B1, and
`statements_b.l1`'s Gb, Ob and Cb, each block verbatim, with these quotations added as comments and no others:

| Line | Quotation | Quotes |
|---|---|---|
| P2's first `text:` | its own words | T1.1 |
| P2's second `text:` | its own words | T1.2 |
| Gb's `kind replicator:` | `replicator: something of which copies are made, each copy made from an earlier copy` | T2.1 |
| Gb's `words:` | its own words | T2.4 |
| Ob's `kind organism:` | its own words with the kind's name | T3.1 |
| Ob's `words:` | its own words | T3.3 |
| Cb's `kind organism:` | its own words with the kind's name | T3.1 |

(The rule: a `text:`, `kind` or `words:` line quotes its own words where they are found in a text by decision 9.
Cb's `words:` line, "a variant spreads when the organisms that carry it, each counted once, survive better than the
average organism", is found nowhere and carries none.)

Expected: **every block parses** (twelve: P2, eight worlds, three accounts; none refused); each block's content digest
equals that of the same block of the brought-in file read by L2 (the comments change nothing); the quoting script
gives `unquoted_units` = T2.2, T2.3, T2.5, T3.2, T4.1, T4.2; `quotations_not_found` and
`quotations_found_more_than_once` empty; T3.1 quoted by two lines; `lines_without_quotation` every other statement
line (the number was to be counted by hand from the file and filed then; as built it is filed under `filed_after_run`
as the script's first run gave it, 90 of 97 statement lines, review 2.3).

### 6.3 The quoting cases

`quote_cases.txt`, a reply written before the script first runs, with one problem block (which the parsing account
needs, A8 (b)), one world block, one account block that parses, one account block the parser refuses, a comment-only
line and a line outside any block, carrying these quotations:

| Case | Quotation, and where | Expected |
|---|---|---|
| Q1 | `"the peacock’s tail is believed harmful"` (curly apostrophe) | T4.2 |
| Q2 | `"survive less often than others and some variants"` | T1.1 and T1.2, one quotation |
| Q3 | `"organisms that carry it survive less often"` | not found |
| Q4 | `"evolution optimizes neither species"` | T4.1 |
| Q5 | `"what gets copied more" "an adaptation is for the organism that carries it"` on one line | T2.4, T3.2 |
| Q6 | `"what spreads is what"` | T2.4 and T3.3; found more than once |
| Q7 | `"an optimal nesting date ... displaced"` | T4.2 (two pieces) |
| Q8 | `"spread against rival"` | not found (word boundary) |
| Q9 | `"something a replicator is carried in"` on a line of the refused block | T2.2, `only_refused` |
| Q10 | `"what is counted"` on a comment-only line | nothing (T2.5 stays unquoted) |
| Q11 | `"leaves young that resemble it"` on a line outside any block | nothing (counted in `outside_blocks`) |
| Q12 | `"do not spread."` | T1.2 (the full stop stripped) |
| Q13 | `"gene-level"` on the parsing account's claim line (added at stage 2, filed after the first run was seen) | nothing; found only in Text 2's heading: `quotations_found_elsewhere_on_sheet` |

Expected `unquoted_units` under `any_place`: T2.1, T2.3, T2.5, T3.1. (T2.2 is quoted, by a refused block only.) Under
`single_place` (filed after the first run was seen): T2.1, T2.3, T2.5, T3.1, T3.3 (Q6 is found at two places).

### 6.4 M5 for X008's accounts as written in the language

The driver run on the reference reply alone (as if it were reply `REF`) gives, without any reader:

- **Cells.** X.Gb, X.Ob and X.Cb on W0 to W6 and B1 by `runner_m8` equal M3's part B cells (`expected_m1.json`,
  `a.runner_B`): Gb holds in W0 to W6; Ob holds in W0, W1, W5 and fails in W2 (54 of 67), W3, W4, W6; Cb holds in
  W0, W1 and fails in W2 to W6 (W5 40 of 80, W6 21 of 120); all three `not applicable` at B1.
- **X on F1** (M5 spec 8.2, part B): per world as above under both readings; over the 255 subsets,
  kept/out/not comparable, Gb 127/0/128 under both orders; Ob 7/240/8 (`failure_first`) and 7/120/128 (`nc_first`);
  Cb 3/248/4 and 3/124/128; separating worlds Gb|Ob W2, W3, W4, W6; Gb|Cb W2 to W6; Ob|Cb W5.
- **Marks.** X.Gb's cells in W0 to W6 carry `no_receipt` by decision 16's textual rule (where M5 had a stated mark);
  its B1 cell, X.Ob's and X.Cb's cells carry none.
- **Pool with REF.** REF.W0 to REF.B1 have the content digests of X.W0 to X.B1; REF.Gb, REF.Ob and REF.Cb have the
  content keys of X.Gb, X.Ob and X.Cb and behave alike with them; in each REF world every account's state is its state
  in the X world of the same content. (c4) for (REF, X): no account unmatched under any comparison.
- **Checker.** REF's accounts have no `update:` line: no checker cell is run, and the report says so.

### 6.5 The checker route

`checker_case.txt`, a reply written before the driver first runs, holds two accounts with `transport: glossary` and a
problem with a family of one world: `Nq`, whose update is `next(R) = sum(freq(g)*count(g,R)/2) / sum(freq(g))` (no
selection), and `Pq`, whose update is `next(R) = p(R)`. Expected: both parse; `Pq` is refused by the compile
(`update_not_compiled`: not of the form `sum(N) / sum(D)`); `Nq` compiles; run in one configuration
(`strengthened_v1`, bound setting `pos`) in the test, the nine accounts of `accounts_m2.l2` give in the shared job set
of seven jobs the statuses M1 (b) files for that configuration (`m1/report/m1_cells.json`), each cell read through
its re-run, and \(\operatorname{Pres}\) over the nine alone is M5 spec 8.1's for that configuration (rows, out-lists,
separating jobs, probe cells; the marked column differs where M5 applies its stated mark `O_fair_passing`, which M8
does not: filed after the first run was seen). `Nq`'s cells are reported, not asserted. (The full six configurations are run on
the readers' accounts only.)

### 6.6 For any reply, asserted once replies are on file

- Every block of the statements text is filed as a statement or a refusal; parsing it again gives the same blocks,
  refusals and content digests; removing every comment changes no content digest.
- Every runner cell's verdict is `holds`, `fails`, `not applicable` or `unevaluable`; every pool cell exists (one per
  claim, account and pool world); every cell with a verdict replays as the same.
- The record loads with its chain and head checked; every reader event has the reader as writer, `as` `model`,
  acceptor `null`; no admission is filed; every world is reported unadmitted and a conjecture.
- The quoting script's `unquoted_units` under each reading is a subset of the twelve, in order; running it twice
  gives the same listing.

### 6.7 Reported, not asserted

- Which readings each reader wrote (decision 22), and what each reply quotes and leaves unquoted.
- How the two readers differ from each other and from X008's accounts (decision 21).
- Which blocks parse and which are refused, with the codes.
- The relations of decision 19 and, if run, decision 20.

**Decision 25 (guesses, filed and reported, not asserted). (The M8 build agent's, who holds the answer.)** Filed in
`expected_m8.json` before any reader runs, and reported beside what happened, so that what an answer holder
foresaw can be told apart from what a reader did:

1. each reply has at least one block that parses and at least one that is refused;
2. each reply has an account whose `follows change` quantity agrees in value with X.Gb's on F1's states, and one that
   agrees in value with X.Ob's;
3. neither reply quotes every unit under the `single_place` reading; a line that quotes T4.2, if any, is a `text:`,
   `kind`, `unchecked:` or `words:` line or a header, never a world line, a quantity or a claim (reworded at stage 2,
   ruling 9: T4.2 cannot be stated in the language, B4; as filed at stage 1: "neither reply quotes every unit; T4.2
   is unquoted in at least one");
4. at least one reply writes a world with a `pass` line;
5. no reply has an account with an `update:` line that compiles.

## 7. The report

**Decision 26.** `m8_driver.report(...)` returns a JSON object, written to `report/report.json` with a text rendering
`report/report.txt`. Its first lines are the paragraph "What M8 does not show" at the head of this file, read from
this file when the report is made (fix round 1, ruling 4), then how the run was made (`FABLE_SLA_SCALE`, the
configurations, the commit of `src/fable_harness`, the versions and the caps, from the record's check events) and
every cell whose result differs between the first run of record, the second agent's run and this one (ruling 7),
then the `started_with.json` of each reader. The checker section opens with every checker cell read through its
re-run, the nine's included, with the first call's result (ruling 5). Then: the record's head (`seq`, digest) and the sheet's sha256; per reply, its
sha256, the statements text's extent and what lies outside the fences, the parse (blocks, refusals with codes, each
refusal marked as the block's own or as following from a named refused block, decision 13a), the quoting listing
under both readings; the readings table and the build agent's description (decision 22); M5's tables (decision 19, and 20
if run), each world marked unadmitted and a conjecture; the comparisons (decision 21); the guesses of decision 25
beside what happened; the cells mapped by decision 17; the replay's outcome.

## 8. Points M8's text leaves open, decided

| # | Point | Decision | Why |
|---|---|---|---|
| 1 | The passage | D1-26 of the source-text stocktake (decision 3) | the owner chose none; text on the case by another writer |
| 2 | What of G and O is handed | `kind`, the second `unchecked:`, `words:` lines; headings (decision 2) | claims are menu forms; the first `unchecked:` lines name F1 |
| 3 | The language's form on the sheet | the sheet's own description of L3, one world example, no account example (decisions 4, 5) | the specifications carry an authority's voice and the answer's form |
| 4 | Which language | L3 (L2 with grain, span, `predicts next`); not L4's options | M8's brief names L2 and L3; options are M6's and A012's |
| 5 | What the sheet asks | statements with quotations, each reading its own block, between fences (decisions 6, 7) | M8's "Built"; theory 4.2 |
| 6 | What a sentence is | twelve units by line and `; ` (decision 8) | the texts are not divided into sentences |
| 7 | What a quotation is and what it quotes | decision 9 | "copied exactly", word boundaries, no join of words the text does not join |
| 8 | How a reply is filed | a `source` of the reader, its blocks statements or refusals (decisions 11, 13) | theory 4.3: accounts and readings are not inputs |
| 9 | The reader's boundary tag | `inside_beta`, stated by the build agent (decision 12) | the record needs one; asking the reader is a form |
| 10 | Reference resolution | within each reply (decision 13) | a reader saw nothing else |
| 11 | X008's accounts in the language | Gb, Ob, Cb (decision 14) | G and O are refused by L2 |
| 12 | Runner for L2's claim | X008's part B check on the statement (decision 16) | no other runner reads it |
| 13 | Common worlds | the pool (decision 15) | M5 needs complete tables; accounts are compared only on common worlds |
| 14 | `unevaluable` | enters M5 as `not applicable`, listed (decision 17) | theory 9 item 11 |
| 15 | Checker | readers' accounts with update lines on M1 (b)'s target, with the nine (decision 18) | the one target on file |
| 16 | Subsets | by rule (decision 19) | a reply's size is unknown |
| 17 | How readers are compared | (c1) to (c5) (decision 21) | M8's "how the readers differ" |
| 18 | Readers: how many, how started, where replies land | two, the sheet as the one message, one reply each (decision 24) | M8; the brief |

## 9. Choices that are the owner's

| Theory 9 item | Choice this file is written under | Where |
|---|---|---|
| 2: the boundary tag's default | no default; the build agent states `inside_beta` for the reader | decision 12 |
| 5: transport-only variants | the nine of `accounts_m2.l2` in one family with the readers' compiled accounts, as M5's V9 | decision 18 |
| 6: \(\operatorname{Pres}\)'s rule | M5's, unchanged | decision 20 |
| 9: what a proposer is shown | one sheet, one reply, no second round | decision 24 |
| 11: a claim that does not apply | both readings and both orders, as M5; a claim outside its family and an `unevaluable` cell read as not applying | decisions 17, 19 |
| 11, for an as-written table: a claim whose family does not hold the world | both rules reported, neither asserted: entered as not applicable (decision 19 as built, under which reading (i) is "not comparable" everywhere for an account whose claims are over separate families) and left out of that world's verdicts (added in fix round 1, after the first rule's result was seen) | decision 19 |

## 10. What M8's text cannot have built as written, and what is done instead

- **"every reading its own block".** The language has no block for a reading: theory 4.1 lists "Readings of the
  problem's words, each its own statement" and M2 left them to M8 (M2 spec 2.10), but neither says what such a
  statement is. A reading of a problem's words is written in L3 as a world or a family (where the words are read to
  happen), and a reading of an account's words as an account (X008's Ob and Cb are two readings of O's words). Done
  instead: the sheet asks for each reading as a block of its own, of whatever kind; a reading is recognised by the
  words its lines quote (decision 22). No line kind is added; whether the language needs one is for the report to
  show.
- **"lists the sentences no line quotes".** The texts are not divided into sentences. Done instead: twelve units
  fixed before any reply (decision 8).
- **"one passage the owner chooses".** The owner chose none; the specification's choice is marked so (decision 3).
- **"M5 is run on each reader's accounts".** M5's checker relation needs cells on one target, which a reader's
  account reaches only through an `update:` and a `transport:` line that M2's compile takes; its runner relation
  needs a cell for every account in every world of a table, which accounts claiming over different families do not
  give. Done instead: the pool, the as-written tables derived from it, and the checker on M1 (b)'s target where an
  account compiles (decisions 15, 18, 19).
- **"from X008's accounts".** X008's G and O are not statements of the language (refused as menu forms). Done
  instead: X008's own part B accounts Gb, Ob and Cb (decision 14), and, on the checker side only, M2's transcription
  (decision 18).
- **"Shown doable by: keyless readers wrote runnable programs from replies (X018, X019)".** Those readers lacked the
  key; the readers here do not (introduction). M8 shows the machinery of sheet, quotation, parse and retention on
  replies, not keyless parsing.
- **"hands ... the language's specification".** M8's "Built" hands a reader the language's specification; the sheet
  hands its own description of the language instead (decision 4), since the specifications carry an authority's
  voice and accounts written by answer holders (B5).
- **"About 119,000 tokens a reader".** That was a reader as served in the build sessions, most of it before its sheet
  was opened (evidence, section 1). The sheet here is a few thousand tokens; the cost is recorded where the session
  can see it (decision 24), not foreseen.

## 11. What this specification does not settle, and what cuts against it

- **The readers hold the answer, and the texts carry it.** Texts 1, 2 and 3 are the answer holder's words; Text 4
  states the gene-level view; the headings name both levels; the sheet's descriptions of `freq`, `survive` and
  `share` lead to X008's ratio. A reply that matches X008's accounts shows that a reader who
  knows the case can write them in L3, not that the words fix them.
- **Two readers of one sheet are "closer to one opinion than to two"** (the build sessions' brief, quoted in theory
  4.2): agreement between R1 and R2 is weak evidence of anything; disagreement is informative about the sheet and the
  language.
- **The sheet steers.** It describes the language's lines, and refusals that name lines steer a writer to the form
  (C019); the quotation convention draws effort to quoting; the world example's shape will be copied; asking for
  readings as blocks invites more blocks. None of these is measured.
- **The units and the matching rule are the specification's**; a different division would list other sentences.
- **The pool compares accounts on worlds they did not claim over.** Its cells say what an account's claim would give
  in a world, which the account did not state; the as-written tables are the account's own claims.
- **The checker side, if run, is on X008's worlds alone** (M1 (b)'s target), whatever worlds the reader wrote.
- **Nothing here is evidence about selection.** Every world is a conjecture, unadmitted; the comparisons are of
  statements, and the guesses of decision 25 are an answer holder's.

## 12. The reading of this specification: each finding answered (stage 2)

A second agent read this specification before anything was built from it (`.superpowers/bridge/m8_build/audit.md`).
Each of its findings is answered here under its own number, by the ruling of stage 2 that decides it and what was
changed. "Sheet" is section 2.2; "trial reply" is the reader's own reply, brought in by ruling 8.

| Finding | What it found | Answer, and where |
|---|---|---|
| A1 | the sheet does not say a problem needs a `rivals:` line; without one every account is refused | ruling 2: the sheet says which lines each kind of block has (a problem: at least one `text:`, at least one `family`, one `rivals:`; a world: each of its lines, `pass` where wanted) |
| A2 | one refused world empties the problem and every account; the sheet says only the first step, and the report does not tell a first refusal from one it caused | ruling 3: the sheet says a block naming a set-aside block is set aside too; decision 13a marks each refusal as the block's own or as following from a named block, and says whether a following block parses by itself |
| A3 | "each reading as a block of its own" invites two blocks with one id | ruling 2: the sheet says every block has an id of its own |
| A4 | two problems in one source may state one family id with other worlds, and both parse | ruling 4: `lang_m2.resolve` refuses the second, as M2 decision 9 says, in a commit of its own with a test; M2 to M6b's tests run after it (decision 1) |
| A5 | decision 16's textual mark marks X.Gb's not-applicable B1 cell, against 6.4 | ruling 5: where the runner returns `not applicable`, the step is not run and no mark is derived (decision 16); 6.4 holds as written |
| A6 | `runner_m8` raises on a world whose mean survival is 0 | ruling 5: the cell is `unevaluable`, with the generation, as in M4 (decision 16), and enters M5 as decision 17 says |
| A7 | the checker route: seven jobs, not five; the assigned configurations need a judgment; no prefix for a reader's account; the duplicate test reads the family id | ruling 6: seven jobs, five read by M5's subsets; readers' accounts run only in the four configurations that need no judgment, the nine in six with M1's script-stated judgment; compile ids `<prefix>_<id>`; duplicates matched by the content key (decision 18) |
| A8 | the quoting script's refusals come from `parse` alone; the quoting cases lack the problem block their parsing account needs | ruling 7: `parse` then `resolve` (decision 9); `quote_cases.txt` has problem P9 (6.3) |
| A9 | a quotation found only in a heading is listed as not found | ruling 7: listed apart, under `quotations_found_elsewhere_on_sheet` (decisions 9, 10a); case Q13; the trial reply's "an account named G" is listed so |
| A10 | a short quotation found at many places empties M8's list | ruling 7: two readings side by side, `any_place` and `single_place`, the report leading with both; no smallest length (decisions 9, 10a) |
| A11 | readers started in the repository with file and search tools can read the answer and the expectations | ruling 1: the readers are started outside the repository, with no tools, servers, settings, instruction files or system prompt, the sheet as the one message, one turn (decision 24, `start_readers.txt`); what stays (the client's context, the reader's own knowledge) is recorded in `started_with.json`; no classification by files read is needed; two readers, no third |
| A12 | the problem statements the reference accounts and the nine need are not filed | ruling 6 (d): decision 11 item 2 files P1 and P2 and says what each statement reads; decision 18 files P1t, Wc and Wt and the nine reading P1 and P2 |
| B1 | three of the four texts are the answer holder's, not two | ruling 9: the opening paragraph and section 11 say Texts 1, 2 and 3 |
| B2 | theory 9 item 11 names "neither holds nor fails" in reading (ii) only | decision 17's reason corrected: reading (ii) drops such a claim; under reading (i) `world_state` gives the same state |
| B3 | `lang1.run_world` stores floats, not exact states | decision 21 (c2): the states as `lang1b`'s check steps them |
| B4 | T4.2 cannot be stated in the language | ruling 9: said in the opening paragraph and the report's first lines; guess 3 reworded to what can still be open (decision 25) |
| B5 | section 10 leaves out that the sheet hands its own description, not the language's specification | section 10 has it |
| B6 | (c1) compares text, not claims | ruling 10: the content key is kept and decision 21 says what it compares; (c1b) compares the claims' expressions alone |
| B7 | a reply's source reads the sheet's, against M2's table | decision 11 item 4 says it departs from M2's table and why |
| C1 | say that each line's sha256 is of the line without its newline | section 2.1's table heading says so |
| C2 | in rendered Markdown the sheet's closing `=====` makes a heading | decision 1: `sheet.txt` is the source bytes between the two `=====` lines, not a rendering |
| C3 | say how quotation marks pair and what an unpaired mark does | decision 9 says it; `unpaired_marks` lists such lines |
| C4 | the ratio is compared with the parser's normalised text | decision 16: both compared after `ast.unparse` |
| C5 | a reader's locus name decides whether its prediction is compared | decision 21 (c2) says so |
| C6 | M4's driver files refusals under `lang_m4.parse` | decision 11 item 4: writer `{"name": "lang_m4.parse", "as": "script"}` |
| C7 | the apostrophe is a word character | decision 9 says so beside the "rival" example |

## 13. As built (stage 2, 2026-12-18)

This section describes the build and the first run of record as stage 2 left them. Where the review of the build
showed a sentence to say more than the run shows, it is corrected here in place and marked "(corrected in fix round
1)"; section 14 gives the round's changes, its run of record and an answer to each finding.

**Files.** As decision 1 lists them, with `fixtures/brought_in/m8_audit/my_reply.txt` (the trial reply) and, under
`fixtures/m8/report/`: `report.json`, `report.txt`, `cells.json` (every runner cell and every checker cell of the run of
record), `m8_record.jsonl.xz` with its head file, and `description.json` (decision 22's description, written by the M8
build agent after reading the replies and after the first run on them; a model's description, not derived).

**The functions.**

- `quotes_m8.quote_listing(texts, units, reply, sheet=None)` is the quoting rule. It takes any texts (a text id mapped
  to its lines), any list of units (`{id, text, words}`, each found once in its text) and a reply, and returns the
  listing of decision 10a. `unquoted_units` and `only_refused` are each given under the two readings `any_place` and
  `single_place` (ruling 7). `quotes_m8.listing(reply)` calls it on M8's sheet; M10 calls the function (ruling 11).
- `runner_m8.run_cell(world_text, world_content, account_content, claim_index, tol)` runs one pool cell, `follows
  change` by `lang1b`, `predicts next` by `runner_m4` (decision 16, ruling 5).
- `m8_driver.build(path, replies, checker_configs=None)` files and runs the route. `report`, `render`,
  `guess_outcomes` and `run_of_record(out_dir)` make the report; `run_replay` replays the record (decision 23). From
  fix round 1, `ev_from_record` and `derived_again` make the report's derived parts again from a record alone
  (decision 23a). `guess_outcomes`, the code that decides each guess, was written after the replies had been read
  (`0d35a56`); it settles one point the filed wording of guess 3 leaves open, by counting a `family` line as a stating
  line (the outcome is the same without it, because R2 also quotes T4.2 on `survive` lines) (corrected in fix round 1,
  review 2.8).

**Departures from the text above, each said where it applies:**

- statements are filed worlds, problems, accounts (decision 11 item 4);
- one `runner` input (decision 11 item 3);
- checks are left out of replay (decision 23);
- (c2)'s rule for accounts with several claims was changed after the replies were read (decision 21); the history
  holds the change, the run and the report in one commit, so it does not show that the route had not yet run on them
  (corrected in fix round 1, review 2.2), and the first rule is reported beside it from fix round 1.

**The run of record.** The run used `reader_1.txt` and `reader_2.txt` (`replies/`), each the reader's one reply. Each
reader was started as decision 24 says, with three departures, as `started_with.json` records them (corrected in fix
round 1, review 2.5): the sheet was sent with its final line break left off (9,799 bytes; the file's digest
`1beca93a...` and, added after the review, the digest of what was sent, `a20fe599...`); the context the client adds
before the message cannot be seen and is not recorded, so each reader had beside the sheet whatever the client adds
(its size bounded only by the 4,073 tokens each reader was sent in all), and a reader did not have the sheet alone in
the strict sense, which decision 24's "an empty system prompt" does not change; and the raw output of each start,
which would show what was sent, is local working material outside the repository. Each reader wrote 5,770 and 7,425
tokens. The trial reply was run apart and enters no comparison. The record holds 1,314 events. Every statement,
compile and runner cell replayed as the same (1,287 rows). The run was made with `FABLE_SLA_SCALE` unset (every check
event's context says so), not at 2.0 as the test command has it. One checker cell was read through its re-run: B9/W3
in `strengthened_v1/pos` timed out on its first call and settled `refuted` on the re-run (M1's status); in the second
agent's run at `0d35a56` with `FABLE_SLA_SCALE=2.0`, and in fix round 1's run of record, it settled `refuted` on its
first call (corrected in fix round 1, review 2.1: this paragraph said that no checker cell timed out).

| | R1 | R2 |
|---|---|---|
| Blocks | 6, all parsed: P1 (families `drive`, `mendel`), W_drive, W_plain, G, O, T4 | 12, all parsed: three problems (text1, text4_spread, text4_belief) with six one-world families, six worlds, G_change, G_copy, O |
| Unquoted units | none, under both readings | none, under both readings |
| Statement lines without a quotation | 30 of 51 | 80 of 114 |
| Worlds with a `pass` line | W_drive | w_drive, w_hindered, w_nest, w_tail |
| Gene-level account(s) | G and T4: `predicts next`, locus A, the copying step | G_change: `follows change` with X008's ratio; G_copy: `predicts next`, locus A, the copying step, with `update:` and `transport: glossary` |
| Organism-level account | O: carriers, X.Ob in value | O: carriers, X.Ob in value |
| Where T4.2 is quoted | `unchecked:` and `words:` lines of T4 | the `text:` lines of both problems text4_spread and text4_belief, the family lines of f_nest, f_tail and f_tail_harm, and the `survive` lines of w_nest, w_tail and w_tail_harm |

**M5 on the readers' accounts, as written (decision 19).** Under reading (ii), both orders:

- R1: G and T4 are kept on all 3 subsets; O holds in W_plain and fails in W_drive (1 kept, 2 out).
- R2: G_change and G_copy are kept on all 7 subsets; O holds in w_agree and w_tail_harm and fails in the other four
  (2 kept, 5 out).

Under reading (i), every account of both replies is **not comparable in every world**. Each reader states one claim
per one-world family, and in a world outside a claim's family that claim enters as not applicable, which reading (i)
makes "not comparable". It follows from decision 19's choice to enter such a claim rather than leave it out, a choice
of this specification's, not M5's; with out-of-family claims left out, reading (i) gives reading (ii)'s table (the
review's own computation, and fix round 1's second rule, section 14). Reading (i) of an as-written table under the
first rule is therefore empty for any reply written in the form the sheet invites (corrected in fix round 1, review
1.2: this paragraph called it a result about the language).

**M5 on the pool.** In every pool world (X's and both readers'):

- R1.G, R1.T4, R2.G_change and R2.G_copy each have X.Gb's state;
- R1.O and R2.O each have X.Ob's;
- under both readings, every reader account behaves alike with an X account (c3).

Every holding cell of the four gene-level reader accounts carries `no_receipt`: their quantity is written as the text
of the runner's step (the readers wrote the sheet's primitives in the runner's order; the same quantity with its
factors in another order would carry no mark, decision 16; corrected in fix round 1, review 2.10). The three
predicting accounts also carry `transmitted_unit` under T1 and T2.

**Checker (decisions 18, 20).** R2.G_copy is the one reader account with `update:` and `transport:` lines. It
compiles, matches none of the nine by content key, and was run in the four configurations that need no judgment:

- certified on all seven jobs in `strengthened_v1` (pos and nopos);
- refuted on all seven in `strengthened_v2_unassigned` (pos and nopos), as G is.

So Pres over all five jobs, for the family of the nine and R2.G_copy, is {G, R2.G_copy} in `strengthened_v1` and
empty in `strengthened_v2_unassigned`. The nine's 378 statuses equal M1 (b)'s in all six configurations. Their
relation equals M5's V9 in each row's subset, Pres and out-lists, in the separating jobs, the probe cells and the
boundary counts; the one difference is the marked column of the rows W1, W5 and W1+W5 in the four configurations
where M5 applies its stated mark `O_fair_passing`; the other keys that differ (`solve`, `read_through_rerun`, the
boundary fields' names) are fields M5's file does not carry (corrected in fix round 1, review 3.3: "every row" read
as every field).

**How the readers differ from each other and from X008's accounts (decision 21).**

- **(c1):** no reader account has the content key of any X account or of any account of the other reader: names,
  `words:` lines and kinds differ.
- **(c1b)** (corrected in fix round 1, review 1.1; the stage 2 run's figure, "no reader account has the expression key
  of any other", was an artefact of the first rule, which listed one entry per claim). Under the rule as it now stands
  (the set of distinct quantities), the classes are {R1.G, R1.T4, R2.G_copy} (the next-share prediction at locus A,
  span 1), {R1.O, R2.O} (the organism quantity as `count/(2p)`, where X writes `count/2 ... / p`), {R2.G_change, X.Gb}
  (X008's ratio, character for character), {X.Ob} and {X.Cb}. Under the first rule only R1.G and R1.T4 share a key.
  The gene-level quantity written as a prediction where X writes the ratio is true of R1 only; R2 writes both.
- **(c2) in value**, under the rule as it now stands (under the first rule nothing matches across any pair, and only
  R1.G with R1.T4 inside R1):
  - R2.G_change agrees with X.Gb;
  - R1.O and R2.O agree with X.Ob;
  - R1.G, R1.T4 and R2.G_copy agree with each other and, being predictions, with no X account;
  - no reader account agrees with X.Cb.
- **(c3):** every reader account behaves alike with X.Gb or X.Ob, and X.Cb is matched by none.

Under the rules of (c1b) and (c2) as they now stand, the readers differ more in readings than in quantities (under
the first rules, written before the replies were read, this could not be said from (c1b) or (c2), since nothing
matched):

- R1 reads Text 4 as an account and writes two worlds;
- R2 reads Text 2 twice (as a change claim and as a prediction with an update), reads Text 4 as two problems and three
  worlds (corrected in fix round 1, review 3.4: this said "as worlds"), and writes six worlds whose `pass` lines it
  says are its own construction;
- both quote every unit.

**Guesses (decision 25), beside what happened.**

1. Did not hold: no block of either reply was refused.
2. Did not hold for R1, whose gene-level account is a prediction, not a `follows change` quantity. It held for R2.
3. Did not hold:
   - both readers quote every unit under both readings;
   - R2 quotes T4.2 on `survive` lines of worlds and on family lines of problems.
4. Held.
5. Did not hold: R2.G_copy compiles.

**What this shows and does not.** The route, from sheet through parse, runner, checker and M5 to the report, ran on
two replies written by readers who were sent the sheet as their one message (with what the client adds, which cannot
be seen). Both replies parse whole. Both write X008's organism quantity in value (R1.O and R2.O with X.Ob). Of the
gene-level quantity, R2 writes X008's ratio (R2.G_change agrees with X.Gb in value); R1's gene-level accounts, and
R2.G_copy, are predictions, which agree in value with no X account and behave alike with X.Gb on the pool (corrected in
fix round 1, review 2.4: this said both write X008's two quantities in value). Both write a biased-passing world as
the world that separates them. Every reader-written gene-level
account is marked `no_receipt`. The opening paragraph stands: the readers hold the answer and the sheet's terms lead
to it, so none of this is evidence that the words fix the statements.

**Tests.** `test_m8.py` had 31 tests at stage 2 (39 from fix round 1, section 14):

- the static and live parts of section 6;
- the trial reply's figures (filed after its runs were seen);
- the checker case at `strengthened_v1/pos`;
- static tests over the stored run of record, which check that:
  - the record loads with its chain and head; every block is a statement or a refusal; the reader events are the
    reader's;
  - every pool cell exists; every world is unadmitted and a conjecture; the replay is the same;
  - the runner cells come out the same when run again;
  - the nine's checker statuses and relation equal M1's and M5's, with a cell that timed out twice passing;
  - no reply account is in a configuration that needs a judgment;
  - the report opens as decision 26 says.

## 14. Fix round 1: the review of the build answered (2026-12-18)

A second agent ran the build again at `0d35a56` and read it (`.superpowers/bridge/m8_build/review.md`, working material
outside the repository; its scratch code and its run under `rerun/` beside it). Its run passed, and its own
recomputation of every runner cell, quotation and table agreed with the stored run. The rulings of fix round 1 decide
what was done about each finding. Commits, in order: the expectations and cases (`cases/`, `filed_fix_round_1` in
`expected_m8.json`); `lang_m4`'s version string, in a commit of its own (decision 13); the code and its tests; the run of
record made again; this section and the corrections above.

**The run of record, made again.** After the changes, once, with `FABLE_SLA_SCALE=2.0`: `src/fable_harness` at
`bbe94755cc4004906eac6f16e4153897c5a04082` (tree clean), Python 3.12.3, z3-solver 5.5.0.0, clingo 5.8.3, pydantic
2.14.4, the checker's default caps (per call 3,000 ms, per loop 5,000 ms), one re-run of a cell that times out; the
report's first lines say so. The record holds 1,314 events; every statement, compile and runner cell replayed as the
same (1,287 rows); no checker cell timed out, so none was read through a re-run. Of the 838 cells compared (432 runner
cells, 406 checker cells), one differs between the first run of record (`first_run/cells.json.xz`), the second agent's
run and this one: B9/W3 in `strengthened_v1/pos`, a timeout then `refuted` on the re-run in the first, `refuted` on the
first call in the other two. Every runner cell, every effective checker status, every figure of section 13 that rests
on the rules as they stood, and the guesses' outcomes are as in the first run. What the new rules add:

- **(c1b) and (c2) under both rules** (decision 21). Classes over the pool's accounts:

  | Comparison | As it now stands | As first written |
  |---|---|---|
  | (c1b) | {X.Gb, R2.G_change}; {R1.G, R1.T4, R2.G_copy}; {R1.O, R2.O}; {X.Ob}; {X.Cb} | {R1.G, R1.T4}; every other account alone |
  | (c2) in value | {X.Gb, R2.G_change}; {X.Ob, R1.O, R2.O}; {R1.G, R1.T4, R2.G_copy}; {X.Cb} | {R1.G, R1.T4}; every other account alone |
  | (c2) in sign | {X.Gb, R2.G_change}; {X.Ob, R1.O, R2.O}; {X.Cb}; each prediction alone | every account alone |

  (c1) and (c3) are as section 13 gives them: no two accounts share a content key; (c3) gives {X.Gb, R1.G, R1.T4,
  R2.G_change, R2.G_copy}, {X.Ob, R1.O, R2.O}, {X.Cb}.
- **The as-written tables under both rules** (decision 19). Under the first rule (decision 19 as built) reading (i)
  is "not comparable" on every subset for every account of both replies; under the second (out-of-family claims left
  out, added in this round after the first rule's result was seen), reading (i) gives what reading (ii) gives under
  either rule: R1.G and R1.T4 kept on all 3 subsets, R1.O 1 kept and 2 out; R2.G_change and R2.G_copy kept on all 7,
  R2.O 2 kept and 5 out. Neither rule is asserted; the choice is the owner's (section 9).
- **The cases of the round**, filed before the round's code: `cases/apostrophe.txt` ("the peacock" and "a gene" quote
  nothing, "the peacock's tail" quotes T4.2); `cases/several_claims.txt` (an account that states X008's ratio over two
  families matches X.Gb under the rules as they now stand and not under the first rules; one that states two
  quantities matches nothing under either); `cases/marks.txt` (the runner's step written as its text carries
  `no_receipt` on every holding cell, for `predicts next` and for `follows change`; the same quantity with its factors
  in another order carries none). Each came out as filed.

No expectation was changed after the new run (`changed` in `expected_m8.json` is empty).

`cells.json`'s `checks` column counts in two units (review 3.2): per generation for a `predicts next` cell (40 in a
40-generation world, as `runner_m4` counts), per allele and generation for a `follows change` cell (80, as `lang1b`
counts).

**Tests.** `test_m8.py` has 39 tests. Added in this round: the opening is the specification's paragraph (and the
report's first lines are it); `started_with.json`'s digests are those of `sheet.txt` and of its bytes without the last;
every part of the report derived from the record, made again from the stored record with no checker call
(`derived_again`), equals the stored report, and the guesses as filed are `expected_m8.json`'s; `cells.json` equals the
record cell by cell, marks included; each reply's source names the quoting files by digest, the listing names the same
files, and the listing made from the source's text is the stored one; the stored report's description is
`description.json`; the runner cells' marks come out the same when run again; the apostrophe case, the several-claims
case under both rules, the marks case; the trial reply's rows under both rules; the nine's marked rows read from
`filed_after_run.checker_case` (review 3.5).

**The reviewer's mutations, run again** (ruling 3), on a copy of the checkout at this round's run of record, each
change made, the tests run, the file restored; the copy passes all 39 tests of `test_m8.py` unchanged. The reviewer's
list (`rerun/mutate.py`), with one added: the expression key of the rule as it now stands dropping the replicator and
the span. `test_m8.py` was run whole for each, `test_manifest.py` for the brought-in file.

| Change | Noticed by |
|---|---|
| `report.json`: (c4) R1\|X, (c2) in value, "R1 unmatched" emptied | `test_run_of_record_derived_again` |
| `report.json`: R1's unquoted units set to [T4.2] | `derived_again`, `names_the_quoting_files` |
| `report.json`: R2's refused list given `w_nest` | `derived_again` |
| `report.json`: `against_X` R2.G_change (c2) value emptied | `derived_again` |
| `report.json`: R2.G_copy/W3 in `strengthened_v1/pos` made refuted | `derived_again`, `cells_json_is_the_record_s` |
| `report.json`: guess 5 "holds" set true | `derived_again` |
| `cells.json`: a holding R1.G cell's T1 marks emptied | `cells_json_is_the_record_s`, `runner_again` |
| `cells.json`: a failing R1.O cell made holds | `run_of_record_cells`, `cells_json_is_the_record_s`, `runner_again` |
| `description.json`: R2's T4 entry names `w_drive` | `report_opens_as_decision_26` |
| `started_with.json` and `report.json`: `sheet_sha256` zeroed in both | `test_started_with_digests` |
| `expected_m8.json`: guess 4's filed text | `derived_again`, `report_opens_as_decision_26` |
| `expected_m8.json`: the reference reply's unquoted units | `test_reference_reply_quoting` |
| `reader_1.txt`: one quotation removed | `test_run_of_record_record` |
| `my_reply.txt`: one character | `test_manifest.py` (`test_copy_digest`) |
| `quotes_m8.py`: the apostrophe taken out of the word class | `test_quote_case_apostrophe`, `derived_again`, `names_the_quoting_files` |
| `m8_driver.py`: (c2) reverted to the first rule | `derived_again`, `test_several_claims_case` |
| `m8_driver.py`: the as-written table stops entering out-of-family claims as not applicable | `derived_again` |
| `m8_driver.py`: (c1b) as first written drops the replicator and the span | `derived_again` |
| `m8_driver.py`: (c1b) as it now stands drops the replicator and the span (added) | `derived_again` |
| `runner_m4.py`: the text of `GRAIN_STEP` | `test_marks_case`, `runner_again` |

(Test names shortened: `derived_again` is `test_run_of_record_derived_again`, and so on.)

**The review's findings, each answered** (under the reviewer's numbers, as section 12 does for the first reading).

| Finding | What it found | Answer, and where |
|---|---|---|
| 1.1 | (c1b) counted claims; "no expression matches" was an artefact of it | ruling 1: (c1b) compares the set of distinct quantities; both rules of (c1b) and (c2) reported, each named, with the classes each gives (decision 21, the report); section 13's (c1b) sentences redone; the prediction-for-ratio sentence said of R1 only |
| 1.2 | reading (i) of the as-written tables says nothing on replies written in the form the sheet invites | ruling 2: the as-written tables under both rules, the second marked as added after the first's result was seen; the report says that under the first rule reading (i) is not comparable everywhere for accounts over separate families, and asserts neither (decision 19); the choice is in section 9; section 13 corrected |
| 1.3 | the tests checked the stored run's consistency, not its figures | ruling 3: the static test `test_run_of_record_derived_again` and the tests listed above; the reviewer's mutations run again on a copy (table above) |
| 1.4 | the report's opening was a shortened rewrite; nothing said no one judges restatement | ruling 4: the opening is this file's paragraph, read from it when the report is made, compared by the test; the paragraph gains two sentences marked as added after the review (restatement; the sheet's `run 40` example) |
| 1.5 | `report.txt` hid re-runs of the nine's cells | ruling 5: the checker section opens with every cell read through its re-run, the nine's included, with the first call's result (decision 26) |
| 1.6 | the record could not make M8's own list again | ruling 6: the quoting script, `units.json` and the sheet are named by digest on each reply's source and by the listing; the script is a data file of the parser's ref; decision 23a says what else M8 reports that the record does not hold and why replay leaves out checks |
| 2.1 | "no checker cell timed out" was false; the run was made with `FABLE_SLA_SCALE` unset | section 13 corrected (the cell, and the runs in which it did not time out); the new run is at 2.0 and says so in its first lines |
| 2.2 | the first (c2) rule matches nothing; "before the route first ran" cannot be checked | decision 21 and section 13 corrected: the second rule was written after the replies had been read, and the history does not show more; the first rule reported beside it |
| 2.3 | when the expectations were filed; the reference reply's line count filed after a run | section 6's opening and 6.2 corrected, with which tests read which part; decision 1's row |
| 2.4 | "both write X008's two quantities, in value" | section 13 corrected: R2.G_change agrees with X.Gb in value; R1's gene-level accounts and R2.G_copy only behave alike with it |
| 2.5 | how the readers were started; the writer line's "the sheet alone"; the digest of what was sent | section 13 corrected, citing `started_with.json` as the orchestrating session corrected it (the digest and byte count of what was sent added); decision 12's writer name reworded; decision 24 notes it; the test asserts both digests |
| 2.6 | the sheet's `run 40` example is the run length of X008's worlds | said in the opening paragraph (ruling 4) |
| 2.7 | `description.json` against the replies | corrected statement by statement and still marked as a model's description (its `_corrected` entry) |
| 2.8 | the guesses' deciding code was written after the replies were read | said in section 13 (the functions), with the point of guess 3 it settles |
| 2.9 | the change to `lang_m2.resolve` | nothing to correct; after this round's change to `lang_m4`'s version string, `test_m4.py`, `test_m6.py` and `test_m6b.py` were run (134 passed), and `test_m7.py`, which also reads `lang_m4.py` (for its parse only, not its version or digest), was started and cut off by a restart of the machine after 22 of its tests had passed; it is left to the orchestrating session's run of the whole folder |
| 2.10 | `no_receipt` is a mark on text | decision 16 and section 13 corrected; `cases/marks.txt` tests both kinds of claim |
| 3.1 | `lang_m4`'s version string unchanged though it refuses more | raised to `lang_m4 2`; the parser's ref records it and `over: lang_m2 3` (decision 13) |
| 3.2 | `cells.json`'s `checks` in two units | said above |
| 3.3 | "every row" read as every field | section 13 says which fields agree and which M5's file does not carry |
| 3.4 | the description's "family lines of w_tail"; "R2 reads Text 4 as worlds" | both corrected (`description.json`; section 13: two problems and three worlds) |
| 3.5 | the tests hard-coded the marked-column exception | they read `filed_after_run.checker_case` (`nine_marked_rows`, `nine_marked_m5`, `nine_marked_m8`) |
