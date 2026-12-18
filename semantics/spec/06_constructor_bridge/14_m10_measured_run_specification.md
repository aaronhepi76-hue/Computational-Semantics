---
title: "Constructor bridge 14: specification of milestone M10, a measured run on a sealed problem (a hidden mechanism written by a session that then takes no part, records drawn from it, proposers asked to explain them, their replies read into statements, varied, retained, and the survivors' parts set against what every source was shown and, at the end, against the opened mechanism)"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M10, before any M10 code, from M10's text and the rules for every milestone in 02_milestones.md, the parts of 03_evidence_from_build_sessions.md M10 cites (X005, X006, X015 to X021 in sections 3 and 4, section 7), sections 4, 5 and 9 of 01_bridge_theory.md, the owner questions and decisions M10 cites (Q005, D005, D012, read in the build sessions' workspace and quoted, not copied), the M9 specification (13) with its reading and the rulings on it, the M8 specification (12) with its reading and the rulings on it, the M6 specification (09: sections 1, 7 to 12 and as built), the M5 specification (08: section 5 and as built), the M3 record as built (06), src/fable_constructor/ (record.py, replay.py, retention.py, variation.py, applier.py), tests/fable_constructor/fixtures/m6/guarded_apply.py, and X005's gen.py, mech.py, README.md and L0_notation.txt (read; X005's hidden/ folder, records files, prompts and replies were not opened). Revised after a reading by a second agent (.superpowers/bridge/m10_build/audit.md: 19, 11 and 7 findings) under the orchestrating session's rulings (stage_2.md in that folder); section 21 answers every finding. The revision used the reading's simulated figures as it reports them; no code of M10 exists and nothing was run for this file. The writer of this file does not know the mechanism M10 will measure: it does not exist yet, and the procedure below keeps it from this writer until the survivors are filed. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, the files of M1 to M9 or the other files of the proposal."
sources:
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/03_evidence_from_build_sessions.md
  - semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md
  - semantics/spec/06_constructor_bridge/06_m3_record_as_built.md
  - semantics/spec/06_constructor_bridge/08_m5_retention_specification.md
  - semantics/spec/06_constructor_bridge/09_m6_operators_specification.md
  - semantics/spec/06_constructor_bridge/12_m8_parser_sheet_specification.md
  - semantics/spec/06_constructor_bridge/13_m9_world_lines_specification.md
  - src/fable_constructor/record.py
  - src/fable_constructor/retention.py
  - src/fable_constructor/variation.py
  - src/fable_constructor/applier.py
  - tests/fable_constructor/fixtures/m6/guarded_apply.py
  - .superpowers/construction/env/work/experiments/X005_blind_proposers/gen.py
  - .superpowers/construction/env/work/experiments/X005_blind_proposers/mech.py
  - .superpowers/bridge/m10_build/audit.md
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 14: specification of M10

**What M10 does not show, first.** M10 is one run on one sealed problem. The session that writes the hidden
mechanism, the proposers, the readers and every agent that builds or checks the run are of one model family, so a
proposer that states a part of the hidden mechanism may share a prior with the session that wrote it rather than
have found it in the records; nothing in M10 can tell those apart. The lines the hidden mechanism is written in
(M9's L5) were chosen by agents who knew the bench's mechanism and its rivals (M9 spec, section 13), and the
session that writes it is handed those lines as a list, with conditions it cannot check without computing a series,
which push it towards strong effects (section 3.2); so the family the measurement ranges over was shaped by holders
of the bench's answer. Whether a part of a survivor appears in anything a source was shown is an upper bound on
newness, not (New) (theory, section 5): it cannot see what a proposer already knew, and the proposers are shown
records and no statement, so every mechanism part they state passes that check by construction; read literally,
"appears in anything any source was shown" marks every part of every reader's world (section 11.4). Retention is a
test at a stated level on finite records: a kept account is one the records do not refute at that level, not one
they confirm. Numbers the proposers' words do not give are filled from the first records, and how often the right
mechanism, so filled, is kept, and how often its wrong neighbours are, was measured on fixture worlds before any
reply (section 10.2) and is measured again on the opened mechanism (section 11.6); on the reading's trial the right
mechanism and wrong ones were kept at comparable rates under some criteria, and the criterion the survivors are named
under was chosen by a filed rule from that table. Nothing compiles to the checker, so \(\operatorname{Pres}\) is not
computed. The record shows what each event read and that no statement of the hidden mechanism was filed before the
opening; it cannot show that no agent with file tools read the sealed folder or the held-out records out of band:
that rests on the procedure of section 3.3. Every world is a conjecture and unadmitted, and nothing here is evidence
about any natural process. The report opens with this paragraph. [Marr:A]

M10 runs the constructor on a problem whose answer no agent of the run holds: a fresh session writes a world in
L5 and takes no part after; scripts draw records from it without showing it; four proposers are asked what lies
behind the records, in two rounds; two readers per reply read each reply into L5 worlds by M8's method; every
parsed world becomes an account by rule; a stated fill rule and a stated family of operators vary the worlds; M5's
runner relation, over record sets in place of worlds, retains them under three criteria side by side, one of which
names the survivors by a rule fixed before any reply; the survivors are filed with, for each mechanism part,
whether it or a relabelling of it appears in anything a source was shown; a second agent recomputes every cell with
code of its own; only then is the mechanism opened and the survivors' parts set against its parts. "M10" is the
milestone's text in `02_milestones.md`; "theory" is `01_bridge_theory.md`; "evidence" is
`03_evidence_from_build_sessions.md`; "M3 as built" is file 06 and "M5 spec", "M6 spec", "M8 spec", "M9 spec" are
files 08, 09, 12 and 13 of this folder; "M8 ruling n" and "M9 ruling n" are the orchestrating session's rulings in
`.superpowers/bridge/m8_build/stage_2.md` and `.superpowers/bridge/m9_build/stage_2.md`; "the reading" is
`.superpowers/bridge/m10_build/audit.md` (findings A1 to A19, B1 to B11, C1 to C7) and "ruling n" the orchestrating
session's ruling n on it (`stage_2.md` beside it); "the generator" is X005's `gen.py` with `mech.py`. The language
with M10's account line is called **L6**. Where M10's text and this specification differ, this file governs and says
why (section 18).

**What the owner has said that bears on M10.** The answers recorded in the M2 spec's opening sections apply: no
world is admitted from a filed measurement ("If that functionality is missing, don't add it. Just leave as is"),
and, in the owner's words, "Which is false because the world in this situation is like a conjecture? If so,
that's fine" (ledger, section 8); that a world a search or a model writes is itself a conjecture is the orchestrating
session's reading of those words, not the owner's (corrected 2026-12-18, section 22). The records drawn here are a
world's, not observations. On variation, reading (B) "sounds closer", and no reading is fixed by an event (M6 spec, section
9.3), so no directed operator is built. On writing for a model reader (the brief of this build): wording that
sounds like an authority draws early agreement; forms to fill draw effort into filling them; asking for
generalisation draws confabulation; a hint of a grader or an answer sheet draws searching for it; naming what a
reader should stay away from tells it what is there. The owner's instruction for this run is to build through to
the last milestone without stopping to consult, leaving files 01 to 03 as they stand. On Q005 the owner has not
answered; theory 9 item 9 takes, by default, "a proposer shown its earlier write-up and the world's answers to
records it asked for, once (Q005, in D012's extended form; D005 is weakened)", and this file is written under that
default.

Each decision says what is decided and why. A choice on a point theory section 9 leaves to the owner, or that the
rulings name as made in the owner's place, is marked **(the specification's own)** and listed in section 17.

## 1. Where things are

**Decision 1.** Stage 2 builds, after M8 and M9 are built:

| File | What |
|---|---|
| `tests/fable_constructor/fixtures/m10/inputs_m10.json` | every value of section 13, each with its writer and the record role it is filed under |
| `tests/fable_constructor/fixtures/m10/sheets/sealing.txt` | the sealing sheet, exactly the text of section 3.1 |
| `tests/fable_constructor/fixtures/m10/sheets/round1.txt`, `round2_*.txt` | the proposers' messages of sections 5.2 and 5.4, with their place-holders |
| `tests/fable_constructor/fixtures/m10/sheets/reader_r1.txt`, `reader_r2.txt` | the reader sheets of section 6.1, with their place-holders |
| `tests/fable_constructor/fixtures/m10/seal_m10.py` | the only code that reads the sealed folder: `salt`, `capture`, `check`, `draw`, `release`, `open` (section 3) |
| `tests/fable_constructor/fixtures/m10/lang_m10.py` | the reader of L6: an `account` block whose claim line is `claim drawn from ...` is read here; every other block goes to `lang_m9` as M9 routes blocks to `lang_m6` (M9 ruling 4) |
| `tests/fable_constructor/fixtures/m10/draws_m10.py` | draws for the designs of section 4.1 (equal to `runner_m9`'s at the base design) and the rendering of section 4.3 |
| `tests/fable_constructor/fixtures/m10/claim_m10.py` | the runner of the `drawn from` claim (section 7): each statistic's exact law under the account world, and the cell |
| `tests/fable_constructor/fixtures/m10/fill_m10.py` | the fill rule and its refits (sections 8 and 10.2) |
| `tests/fable_constructor/fixtures/m10/operators_m10.py` | the blind operators on sexed worlds (section 9.2), applied in M6's guarded process as built |
| `tests/fable_constructor/fixtures/m10/parts_m10.py` | parts, the world's renaming, first staters and the appears-in rules (section 11) |
| `tests/fable_constructor/fixtures/m10/units_m10.py` | a reply's units by rule, the markdown layer, and quotations matched by M8's rule (section 6.3) |
| `tests/fable_constructor/fixtures/m10/requests_m10.py` | the request rule of section 5.3, applied to the requests the build agent marks |
| `tests/fable_constructor/fixtures/m10/calibrate_m10.py` | the measurements filed before any reply: each fixture world's refusal rate by its own claim (7.5) and the criterion table (10.2) |
| `tests/fable_constructor/fixtures/m10/m10_driver.py` | phase A (in two parts, before and after the held-out sets are released) and phase C (after the opening): files, runs, retains, compares, replays, writes the report |
| `tests/fable_constructor/fixtures/m10/fixture_worlds.l5` | worlds written by the M10 build agent for the tests of 14.1 and the neighbours of the criterion table, filed before the code that reads them first runs |
| `tests/fable_constructor/fixtures/m10/brought_in_reading/` | the reading's `world_by_sheet.l5` and `fen_bykind.l5`, copied unchanged with their sha256 and their writer (the second reader of this specification, as model; not a clean writer), as fixture worlds of the criterion table |
| `tests/fable_constructor/fixtures/m10/expected_m10.json` | every expectation of section 14 with its source, the guesses of 14.3, the measurements of 7.5 and 10.2 (marked as filed after their own runs), the criterion named by the rule of 10.2, and the sha256 of every M10 file that bears on a cell (section 13, row "code"), committed before the sealing session is started |
| `tests/fable_constructor/fixtures/m10/start_sessions.txt` | what the orchestrating session does, in words (section 2) |
| `tests/fable_constructor/fixtures/m10/seal/`, `draws/`, `records/`, `replies/`, `requests/`, `readers/`, `rerun/`, `opened/`, `report/` | what the steps of section 2 file, each by the step that names it |
| `src/fable_constructor/seal.py` | case-free: the commitment and its check (section 3.3) |
| `src/fable_constructor/fit.py` | case-free: the outcome of a table of statistics, each with an exact distribution or a mean and variance, at a filed level (section 7.4) |
| `tests/fable_constructor/test_m10.py` | the test: everything of 14.1 runs always; the parts that read replies or the opened world are skipped, saying so, until their files are on file |

`seal.py` and `fit.py` import nothing from the package but `record`; neither knows a language or a case (M3 B1).
Everything that reads L5 or L6 is fixture code, as M9's runner and M8's quoting script are.

**Decision 2: a change to M3's record**, in its own commit before M10's code, with the tests of M2 to M9 run
after it. `record.py` gains the kind `opening`; the input roles `sealed_world`, `seal_check`, `seal_conditions`,
`kind_names`, `participants`, `units_rule`, `sheet_words`, `request_rule`, `retention_criterion`, `criterion_table`,
`series_treatment`, `rounds`, `fill_rule`, `subsets`, `code_digests`, `survivors` and `prior_record`; and these rules:
(a) a `draw` may read one `sealed_world` input in place of the one world statement or `generator_parameters` input
M9's rule allows, and then names `sealed` (the commitment) in its payload and no `world`; its `side` is `world` and its
seed is in the `seeds` input's list for that side, as M9's rule has it; (b) an `opening` reads exactly one
`sealed_world` input, its writer is a machine, and its payload holds `salt`, `file_sha256`, `commitment` and
`matches`; (c) a statement whose payload has `sealed_by` (the content digest of a `sealed_world` input) reads an
`opening` of that input; (d) a `seal_check` input reads exactly one `sealed_world` input. `replay.py` lists a draw that
reads a `sealed_world` input as `sealed, not replayed` until the record holds an opening of that input. *Why:* the
record refuses an unknown kind or role (M2 spec, section 3.2); a commitment, a check that learns nothing, and an
opening are not statements, and filing the hidden world as a statement before the opening would put it where anyone
who reads the log reads it (M9's reading, B8; M9 ruling 7). Every input of section 13 has a role (ruling 8). The
commit stages `record.py` and `replay.py` by name after checking that their diff is this change alone.

## 2. The run, step by step

"Handed" is what the procedure gives a party. Agents with file tools (the orchestrating session, the build agent,
the second agent) can reach more than they are handed; the record cannot show that they did not (section 3.3).

| Step | Who | Handed | Files, and where |
|---|---|---|---|
| 0 | the M10 build agent (stage 2, part 1) | this specification, the code and files of M2 to M9 | the files of decision 1 but the replies; the measurements of 7.5 and 10.2 run and filed; the criterion named; `inputs_m10.json` and `expected_m10.json` with the code digests committed; commits; hand-back |
| 1 | the orchestrating session | `start_sessions.txt` | a new folder outside the repository, named in no file of the repository and no brief (the **sealed folder**); `seal_m10.py salt <folder>` writes 32 random bytes there (`salt.txt`, hex) and prints nothing |
| 2 | the **sealing session**: a fresh agent started as M8's readers are (M8 ruling 1: from the command line, in an empty folder outside the repository, no tools of any kind, no connected servers, no settings or instruction files, an empty system prompt), `sheets/sealing.txt` as its one message, one turn | the sealing sheet only | its output is piped by the starting command into `seal_m10.py capture <folder>`, which writes the raw output and the reply's text into the sealed folder and prints only the token counts |
| 3 | a script: `seal_m10.py check <folder>`, run by the orchestrating session | the sealed folder | prints only the codes of section 3.2 and the commitment; writes `seal/commitment.json` (commitment, codes, try number, the sealing sheet's sha256, how the session was started, its token counts; no model name) |
| 3a | if refused: steps 1 to 3 again, in a new sealed folder, with a new fresh session and the same sheet; at most three tries | as above | each try's folder kept; each try's codes in `seal/commitment.json`; after three refusals M10 stops, and that is its result (section 3.4) |
| 4 | a script: `seal_m10.py draw <folder> R1 T1 T2 T3` | the sealed folder, `inputs_m10.json` | `draws/R1.json` and `records/R1.txt` in the repository; T1 to T3's draw payloads **in the sealed folder only** |
| 5 | four **proposers**, each started as the sealing session is | `sheets/round1.txt` with `records/R1.txt` in place of `{records}`, the one message; one turn | `replies/p<n>_r1.txt` (the reply exactly as received) and `replies/started_with.json` (per proposer: time started, how, tokens in and out, whether it was started more than once and why; no model name) |
| 6 | the M10 build agent | the four round-1 replies, the request rule (5.3) | `requests/p<n>.json`: the passages it marks as requests, quoted, and the design parts `requests_m10.py` gives each by the rule, or `not drawn` with the rule's reason; committed before step 7 |
| 7 | a script: `seal_m10.py draw <folder> R2_<n>.<i> ...` | the sealed folder, `requests/` | `draws/R2_<n>.<i>.json`, `records/R2_<n>.txt` (all of proposer n's sets, rendered in order); a set the draw refuses is filed as refused and listed as not met |
| 8 | the four proposers again: each conversation of step 5 continued with its round-2 message (section 5.4) as the second message; one turn | its own conversation and that message | `replies/p<n>_r2.txt`; `started_with.json` extended |
| 9 | the orchestrating session runs `m10_driver.py sheets` | the eight replies | `readers/sheets/p<n>_r<r>.txt` (section 6.1); `readers/units/p<n>_r<r>.json` (section 6.3) |
| 10 | sixteen **readers**, two a reply, each started as the sealing session is | one reader sheet, the one message; one turn | `readers/p<n>_r<r>_<a|b>.txt`; `readers/started_with.json` |
| 11a | the M10 build agent (stage 2, part 2) runs `m10_driver.py phase-a-statements` | everything filed so far, never the sealed folder (the driver takes no path to it, asserted) | the phase-A record up to and including every account, fill output, operator output, the `subsets` input and the code digests asserted (12.1, items 1 to 9); committed |
| 11b | the orchestrating session runs `seal_m10.py release <folder> T1 T2 T3` | the sealed folder | `draws/T1.json` to `T3.json` copied into the repository; committed |
| 11c | the M10 build agent runs `m10_driver.py phase-a-cells` | everything filed so far | the rest of the phase-A record (cells, replay, survivors); `report/phase_a.json` and `.txt`; committed |
| 12 | a **second agent** started by the orchestrating session, with file tools in this repository | sections 4.2, 7, 8 and 10 of this file, the phase-A record and the fixtures; not the sealed folder's path, not the build's `claim_m10.py` or `fit.py` to run | `rerun/report.json`: every cell and M5's rows computed by code of its own (decision 22); the driver files it as a `source` and compares each cell's verdict and each kept list with phase A's (all the re-run report holds; audit 18, 22.16); committed |
| 13 | the orchestrating session runs `seal_m10.py open <folder>` for each try's folder | the sealed folders | `opened/try<k>/world.l5`, `salt.txt`, the sealing session's reply text (not the client's raw output, which carries a model name); prints whether each commitment matches; committed |
| 14 | the M10 build agent (stage 2, part 3) runs `m10_driver.py phase-c` | everything | the phase-C record (section 12.2); `report/phase_c.json` and `.txt`; the as-built section of this file; the whole test folder once |

The orchestrating session hands back between steps where an agent must be started. *Why this order:* every input
M10 "takes in", the measurements that choose the criterion, and the digests of the code that computes cells are
filed and committed before the sealing session exists (sections 7.5, 10.2, 13); the request designs are written by a
rule before the records they ask for are drawn; the accounts are filed before the held-out sets are in the repository
(ruling 10); the survivors and the second agent's cells are committed before the opening, so nothing about the hidden
world can shape them.

## 3. The hidden mechanism

### 3.1 The sealing sheet, in full

The text between the two lines `=====` is `sheets/sealing.txt`. The test asserts the file is this text, UTF-8,
ending in one newline, and contains none of the words of section 13, row "words". [Marr:A]

=====
Write one world in the language described below, of your own choosing. Reply with the world between two lines of
three backticks (```), and nothing else.

The records drawn from the world will be these. Broods: for each pairing of a mother's kind with a father's kind,
eight broods of ten young, each young counted by kind at hatching, the parents taken from the adults of the first
year. Survival: in the first year, a thousand newly hatched young of each kind, marked and followed to see how many
live to breed. Counts: each year for 17 years, a thousand young taken at random at hatching and counted by kind.
Only kinds are seen.

The world must have the line years 17; two, three or four kinds; every kind making up at least one twentieth of
the young hatched in year 1; and some kind whose share of the young hatched in year 17 differs from its share in
year 1 by at least one twentieth. The population must not die out before year 17.


THE LANGUAGE

Blocks. A world is written as a block. The block starts with a line world <id> and ends with a line end. An id is
one word of letters, digits and underscores, and every block has an id of its own. There is one statement to a
line. A # starts a comment, which is not part of the statement. A number is a whole number or a fraction (3, 9/10),
never written with a decimal point. A block with a line the language does not read is set aside whole; nothing in it
is filled in from anywhere else.

A world describes a population followed year by year. Each year's young hatch; some live to breed; the adults pair
at random, a mother with a father, to give the next year's young. Every individual is female or male with even
chances, whatever else it carries. Each individual carries a fixed number of units, each of one of a few sorts,
which cannot be seen, and it may carry one factor that only a mother passes on, in her egg. What an individual
carries is its state; what can be seen of it is its kind, which it has from hatching for life.

  sexes female male                  the two sexes, as above; one line, written so
  heredity copying                   units are passed on as copies; one line, written so
  locus <name>: <units>              the sorts of unit, two to four, each named by one letter, as in  locus U: X Y
  per-organism <n>                   each individual carries n units; n is from 1 to 6
  transmit mother <a>                a young gets a units from its mother
  transmit father <b>                and b units from its father; a + b is n; either may be 0
  weight <mother|father> <unit> <w>  in a parent of that sex the units passed on are drawn one at a time, without
                                     putting back, and a unit of this sort is drawn w times as readily as a unit
                                     of a sort with no weight line, whose weight is 1; w is above 0
  egg <F>: <states>                  a factor F that every individual carries in one of two to four states, each
                                     named by a word; it is passed on only by the mother, in her egg
  egg-pass <key> <state> <share>     the chance that a mother of this key puts this state of F in her egg. A key
                                     is a state of F (every mother carrying it) or a whole state of the mother
                                     (as XY/on); one world uses one form of key; for each key named the shares
                                     sum to 1; a mother no key names puts her own state of F in her egg
  shows <kind>: <states>             the kind, seen by eye, of each state listed; every state is listed once
                                     over the block's shows lines
  survive <state> <chance>           the chance that a young in this state lives to breed, from 0 to 1; one line
                                     for every state
  start <state> <share>              the share of this state among the young hatched in year 1; for every state
                                     but the last, which takes the rest, or for all, summing to 1
  years <n>                          the number of years the population is followed, at least 1

A state is written as its units, n letters in the order of the locus line (with units X and Y and n = 2: XX, XY,
YY). With a factor F it is the units, a /, and F's state (XY/on). States are ordered units first.

A world written as a block:

  world Z
    sexes female male
    heredity copying
    locus U: X Y
    per-organism 2
    transmit mother 1
    transmit father 1
    shows plain: XX XY YY
    survive XX 1/2
    survive XY 1/2
    survive YY 1/2
    start XX 1/4
    start XY 1/2
    years 10
  end
=====

**Decision 3 (what the sealing session is handed and asked).** It is handed the language of M9's lines in plain
words, what records will be drawn, the conditions of section 3.2 that a world can be seen to meet, and one example
world in which nothing acts (one kind, equal survival, no weight, no factor). It is asked for one world "of your own
choosing", as its reply. It is not told what the world is for, that anyone will see records drawn from it, or that
anything will be compared with it, and it is handed nothing of M9's worlds, the generator, X005's records, the bench's
history or this repository. **(The specification's own.)** *Why:* M10's "a new hidden mechanism in M9's lines"; the
owner's remarks (a hint of an answer sheet draws searching; naming what to stay away from tells it what is there),
applied to the writer as to the readers; the reading's writer, told that others would see the records, wanted "a
world that is not obvious" (B10), so that sentence is gone (ruling 10). *Against it, as the reading found* (B4, B10):
the language lists weights, unequal numbers and an egg factor as lines, and the reading's writer used `weight` and
unequal `transmit` "because they were there"; the condition that some kind's share move by one twentieth cannot be
checked without computing a series, which a session with no tools cannot do, so it writes an effect strong enough to
be sure of (the reading's writer chose a weight of 3 "to be safe"; its series moved by 0.37), and that pushes the hidden
world towards strong drive or selection and towards kinds becoming rare within 17 years; the example's shape (two
units, one from each parent) is the commonest reading's and steered the reading's reader. None of these is measured;
the parts of the hidden world that appear in the example are reported (11.5).

**Decision 4 (the sealing session) (ruling 10).** A fresh agent started as M8's readers are, with no tools, the sheet
as its one message, one turn. Its reply is the world. The starting command pipes the client's output into
`seal_m10.py capture <folder>`, which writes the raw output and the reply's text into the sealed folder and prints
only the token counts, so the orchestrating session does not see the reply. It is not resumed, asked anything or
started again for this world: it "then takes no part". *Why no tools:* a session with file tools could reach the
repository and the build sessions' workspace, and its reach would have to be recorded and read (the reading, A15); with
no tools it reaches nothing and its reply is the world.

### 3.2 What makes a world acceptable, and who checks it

`seal_m10.py check <folder>` takes the reply's statements text (M8 decision 7: between fences, else the whole reply),
writes it into the folder as `world.l5`, and prints one line: `accepted <commitment>` or `refused <codes>
<commitment>`, codes in this order, and nothing else. **(The conditions are the specification's own.)**

| Code | The world is refused when |
|---|---|
| `no_reply` | the folder holds no reply text |
| `not_one_world` | the statements text's blocks, comments removed, are not exactly one `world` block |
| `not_sexed` | the block has no `sexes` line (it would be read by L2 to L4) |
| `not_parsed` | `lang_m9` refuses the block (its codes are not printed) |
| `years_not_17` | the `years` line is not 17 |
| `kinds_out_of_range` | it has fewer than two or more than four kinds |
| `kind_too_rare` | some kind's share of the young hatched in year 1 is below 1/20 |
| `cannot_draw` | a draw of the base design (section 4.1) at the seed `check` uses (0, filed) is refused (`no_parent`, `no_hatchling`), or the series ends before year 17 |
| `no_change` | no kind's share at hatching differs between years 1 and 17 by 1/20 or more |
| `same_as_on_file` | its visible law equals that of a world on file, up to a renaming of kinds, over the years both define (years 1 to the smaller of 17 and the other world's `years`; the law of a world on file is not run past its own `years` line): for some bijection of its kinds onto the other world's, every kind's share at hatching in those years is within 1e-12, every cross's distribution of young's kinds with parents of year 1 is within 1e-12, and every kind's mean survival in year 1 is within 1e-12. The worlds on file: M9's G1, G2, N1, N2, H1, C1 to C4, and the example world Z of the sheets |

Checks stop at the first code of the first four rows (nothing later can be read); of the other six, every one that
applies is reported. The orchestrating session reads that line and nothing else of the folder. *Why these
conditions:* the first six make a world the run can draw from and render (2 to 4 kinds keep the crosses at 4 to 16);
`kind_too_rare` keeps every cross's broods drawable and every kind present in the first records; `no_change` keeps a
yearly series that has something to explain. *What shapes the world* (the reading, B4): `same_as_on_file` is an exact
equality and refuses only a copy of a world on file (G1 and G2 are the generator's instances at seeds 9101 and 9102,
not the bench's instances A and B); `no_change`, with no means of computing a series, is the condition that shapes the
world (decision 3). *What the orchestrating session learns:* that the world meets the conditions, which the sheet
states anyway, and on a refusal which ones it did not meet.

### 3.3 Where the world and the held-out records are kept, who is handed them, and how the record shows it

**Decision 5.** The world, its reply and the held-out draw payloads T1 to T3 stay in the sealed folder, outside the
repository, whose path the orchestrating session gives to `seal_m10.py` on its command line and writes in no file and
no brief, until the steps below copy them out. Who **is handed** them (ruling 10; the reading, B1):

| Step | Is handed the world | Is handed T1 to T3 |
|---|---|---|
| 2 | the sealing session writes it, then ends | no one |
| 3, 4, 7 | the process `seal_m10.py check` or `draw`, which prints only what 3.2 and 4.2 say | `draw` writes them into the sealed folder |
| 5, 8, 10 | no one: proposers and readers have no tools | no one |
| 6, 11a | no one: the build agent is given no path; `m10_driver.py` takes none (the test asserts that its code names no environment variable and no argument for a sealed folder, and reads no file outside the repository and the test's scratch directory) | no one |
| 11b to 12 | no one | the build agent and the second agent, through `draws/` |
| 13 on | everyone, through `opened/` | everyone |

**The commitment.** `seal.commitment(salt, world_bytes)` is the sha256, in hex, of the salt's 32 bytes followed by
the bytes of `world.l5`. `check` prints it; `draw` writes it into every draw payload; `open` recomputes it from the
files and prints whether it matches. The salt keeps anyone who reads the record from recovering a small world by
trying candidates against the commitment. *How the record shows it* (section 12): a `sealed_world` input is filed
before any draw, its writer `{name: "seal_m10 check", as: "script"}`, reading nothing in the record, its value the
commitment, the sheet's sha256 and the try (the sealing session wrote the world, not these; it is the writer of the
world's statement at the opening; the reading, B9); a `seal_check` input reads it; every draw of a sealed set reads it
and names the commitment, not a world; no statement with `sealed_by` exists before the `opening` event, which every
such statement reads; every account, fill output and operator output has a seq below the first `draw` of a T set,
and the `survivors` input and the second agent's re-run have seqs below the opening (phase A ends before phase C
begins). *What the record cannot show:* that no agent with file tools (the orchestrating session, the build agent, the
second agent) read the sealed folder, or the held-out sets before step 11b, out of band. That rests on the procedure
above and on the folder being named nowhere; the report says so in its first lines.

### 3.4 Tries

**Decision 6.** If `check` refuses, the orchestrating session starts a new sealing session with the same sheet and a
new sealed folder (new salt), up to three tries in all. No refusal's codes are passed to a later session. Every try's
commitment and codes are filed; every try's folder is opened at step 13, and the refused worlds are filed as
statements (or refusals) and reported. If all three are refused, M10 stops after step 3 and reports that as its
result. *Why not tell the next session the codes:* it would make the world a reply to a check, which the sheet does not
ask for; the conditions are on the sheet.

### 3.5 When the world is opened

**Decision 7.** At step 13, after the `survivors` input is filed (step 11c) and the second agent's re-run is filed
and compared (step 12), both committed. *Why:* M10's "Done when" reads the survivors and their parts against what
sources were shown (needs no opening) and a re-run of the retention (needs none either); the comparison with the
opened mechanism comes after both, so neither can be shaped by it.

## 4. The records

### 4.1 Designs, seeds, names

A design is M9's `draw_design` (M9 spec, section 3.1) with two optional keys added, read only by `draws_m10.py`:
`broods.crosses`, a list `[mother_kind, father_kind, broods]` used in place of every ordered pair with `per_cross`
broods; and `years.which`, a list of years used in place of 1 to n. A design may leave out any of its three sections
but not all. *As built* (audit 18, 22.16): `draws_m10.draw` does not refuse a design with none of them; it draws a
record of `extinct_after` alone, on which the claim is `not applicable`. The code is left as the run used it, because a
changed `draws_m10.py` would make every filed draw the replay re-runs `other version` to M3's replay. No design on file is empty.

| Set | Design | Seed | Shown to |
|---|---|---|---|
| R1 | the **base design**: `{"broods": {"per_cross": 8, "young": 10, "parents_year": 1}, "survival": {"marked": 1000, "year": 1}, "years": {"form": "census", "counted": 1000}}` | 1001 | every proposer, in round 1 and (in its conversation) round 2; the readers of a round-2 reply do not see it |
| R2_n.i | the i-th design `requests_m10.py` gives proposer n's requests (5.3), or the base design (i = 1) where none is drawn | 2000 + 10n + i | proposer n in round 2 |
| T1, T2, T3 | the base design | 3001, 3002, 3003 | no one |

**Kind names (the reading, C6).** The records name the hidden world's kinds by rule, not by the names the sealing
session wrote: its kinds ordered by their share of the young hatched in year 1, largest first (ties by the order of
the `shows` lines), are named `moss`, `rust`, `chalk`, `flint` in that order. **The creature** is "the fen hoppers of
the east pools" (singular "fen hopper"). Both are **(the specification's own)**. *Why rename:* a writer's kind names
may describe the mechanism (the reading's writer named its kinds by dosage); *why order by share:* the order of the
`shows` lines carries how the world was written (dosage order, in the reading's trial), while the year-1 shares are in
the records anyway. *Why these words:* colours and stones that name no state, and none of the kind names of X005's
records, M9's worlds or the sheets' example.

### 4.2 How a draw is made

`draws_m10.draw(content, design, seed)` follows M9's section 3.2 exactly (one `random.Random(seed)`, every random
number `Fraction(rng.random())`, exact categorical draws, the fixed order of broods, survival, census), with
`broods.crosses` taken in its listed order and `years.which` in its listed order; refusals `no_parent` and
`no_hatchling` as M9's, and a census year after the series ends refused as `series_ended`. At the base design its
record's `broods`, `survival` and `years` equal `runner_m9`'s draw at the same seed (asserted on fixture worlds, 14.1);
its record also has the field `which`, which `runner_m9`'s has not (audit 18, 22.16). Kinds are
renamed by the rule of 4.1 after the draw. `seal_m10.py draw` prints, per set, `drawn <set>` or `refused <set>
<code>`, and nothing else.

### 4.3 How records are rendered, in full

`draws_m10.render(record, design, kinds, creature)` writes the text below (M9 ruling 6 keeps M9's rendering to the
generator's design, so M10 writes its own, which follows the generator's words where they fit). `<k>` is the number
of kinds in words (two, three, four); `<young>` the brood size in words up to ten; column widths as the generator's
(kind names right-aligned in 7 characters for the counts; `{km:<8} {kf:<8}`). A section the design leaves out is not
written, and the sections are numbered in the order written.

```
RECORDS KEPT ON THE FEN HOPPERS OF THE EAST POOLS

Every fen hopper is one of <k> kinds, told apart by eye: <kinds, joined by ", ">.
Each young has one mother and one father. Young are counted at hatching.

1. Broods. For each brood: the mother's kind, the father's kind, and how many of the <young>
   young in the brood were of each kind. Parents were taken from the wild population
   in year <parents_year> of the records.

   mother   father   |    moss     rust    chalk
   moss     moss     |       7        2        1
   ...

2. Survival. In year <year> of the records, <marked> newly hatched young of each kind were marked
   and followed; the number that lived to breed:
   moss     812 of 1000
   ...

3. The wild population, counted at hatching each year for <n> years (one generation a year):
   of <counted> young taken at random each year, the number of each kind.
   year  |    moss     rust    chalk
      1  |     312      401      287
   ...
```

With `years.which` the third section's first line reads "counted at hatching in years <list>". Where a round's
records are several sets (R2_n.1, R2_n.2, ...), each is rendered and the texts are joined by one empty line, each set
headed `RECORDS KEPT ON THE FEN HOPPERS OF THE EAST POOLS (<i> OF <m>)`. The test asserts the rendering of a filed
record payload against a filed text written by hand before `render` first runs (14.1).

### 4.4 The yearly series **(the specification's own**, M10's "treatment of the yearly-series term")

**Decision 8.** The yearly series is shown and tested as a **census**: each year, 1000 young drawn at hatching and
counted by kind, so the years carry sampling noise as the broods and survival do. In the claim (section 7) each
year's count of each kind is a statistic of its own, held to the same rule as every other, and no statistic is summed
into a total with others. *Why:* the bench's years were noise-free expected values to three decimals, "far more
informative than any real census" (X005 README), and about 99% of every bench total (evidence, section 3, X020);
X006's broods alone did not separate the best replies from the hidden mechanism and the yearly series did (evidence,
section 4). M9 built the census form for this choice (M9 spec, decision 13). *Against it* (the reading, B2): not
summing removes a total, not the series' power. On the reading's trial world, with the right numbers, the census alone
refused every wrong neighbour it tried in all of 400 runs but the sex mirror, which has the hidden world's series
exactly; broods alone refused them in 99.5%, 65%, 14%, 0.5%, 12% and 100% of runs; survival alone none but the egg
factor (`audit_scratch/run_sim_400.txt`). So the census still decides most outcomes where the numbers are right, and
where numbers are filled from records the census is also what refuses the right mechanism (A2; section 10.2). Retention
is therefore run under three criteria, one of which leaves the census out (10.2).

## 5. The proposers

### 5.1 How many, how started

**Decision 9.** Four proposers, each started as M8's readers are (step 5). Each has two rounds (decision 10). No
proposer sees another's reply, a reading of a reply, a verdict, a cell or any number derived from its reply. *Why
four:* X005 ran four copies; the cost of each (one message of about 3,000 tokens of records, one reply) is small, and
the readers double it; more proposers widen the pool without changing what one run can show.

### 5.2 Round 1, in full

`sheets/round1.txt` is the text between the lines `=====`, with `{records}` replaced by `records/R1.txt` without its
last newline. The same text goes to all four.

=====
These are records kept on the fen hoppers of the east pools.

{records}

What lies behind these records? Say what you think is going on.

Records of these sorts could also be kept: broods from chosen pairings of kinds, with the parents taken in a chosen
year; survival of the young hatched in a chosen year; and counts of the young hatched in chosen years. If any of
these would help, say which.
=====

*Why so short:* M10: "proposers asked only to explain". The sheet names no checking, score, answer, number of
explanations, ranking or form (X005's own rules for its prompts, README), and no language: handing L5 would hand the
lines the hidden world is written in, a menu that "writes the answer in" (theory 4.1). The last paragraph says which
sorts of record exist to be asked for (ruling 6), so that a request can be met by a rule; it lists the three sorts the
records already hold, which a proposer has before it in any case. *Against it:* "what lies behind" invites a mechanism
rather than a description, which is what M10 measures; the list is a short menu, and a proposer handed it tends to use
it.

### 5.3 Requests

**Decision 11 (ruling 6).** After round 1 the M10 build agent reads each reply and marks, by quoting them, the
passages that ask for records (the one judgment left to it, recorded with its quotations). `requests_m10.py` then turns
each marked passage into a design part by this rule, filed as the `request_rule` input before step 5, which the build
agent applies without choosing:

| Step of the rule | Rule |
|---|---|
| Sort | broods if the passage names broods, crosses, pairings, matings, or the young of parents of named kinds; survival if it names survival, marking or living to breed; counts if it names counts, a census, proportions or the population over years (as built, `population` alone is enough, over all of the world's years: audit 18, 22.16). A passage naming none of these, or more than one sort, is `not drawn` (`sort_not_decided`) |
| Kinds (broods) | a mother's kind and a father's kind named: that cross; one side named: every cross with that side; neither: every cross. A kind name not among the records' kinds: `not drawn` (`kind_not_known`) |
| Year | one year from 1 to 17 named (a number, or "first", "last"): that year; "later" or "later years" with no number: 17; none: 1; two or more years named for broods or survival: `not drawn` (`two_years`); a year outside 1 to 17: `not drawn` (`year_out_of_range`) |
| Number | broods per cross, marked young per kind, or young counted a year: a number named (capped at 80, 10000, 10000); "more", "larger" or "many" with no number: three times the base (24, 3000, 3000); none: the base (8, 1000, 1000) |
| Counts' years | the years named, else all 17 |
| Anything else | parents chosen otherwise than by kind and year, pedigrees, broods of broods, the sex of the young, marking parents, measuring units, other brood sizes, more than 17 years, experiments on the population: `not drawn` (`not_a_sort`) |

Each passage drawn is one set R2_n.i, in the order of the passages. A set the draw refuses (`no_parent`,
`no_hatchling`, `series_ended`) is listed as not met with the words "could not be kept". If no passage of a reply is
drawn, R2_n.1 is a set of the base design. `requests/p<n>.json` holds each passage, its quotation, the rule's outcome
and reason, and is committed before step 7. *Why a rule:* the reading found that three requests of its trial reply
needed guesses the first version did not make (A9); a rule written before the replies leaves only the marking of a
passage to the build agent. *Against it:* the agent holds the bench's answer and wrote the rule; the most informative
requests (crosses of known parentage) are the ones the rule cannot draw.

### 5.4 Round 2, in full

**Decision 10 (rounds) (the specification's own**, theory 9 item 9 by default). Each proposer has two rounds. Round 2
is the **second message of the same conversation** (the orchestrating session has continued a conversation started as
step 5 starts it, on a two-line exchange). The message is the text below, its parts chosen by what step 7 gave:

=====
{met}{not_met}

{records}

What lies behind the records now? Say what you think is going on.
=====

- `{met}`, where at least one request was drawn: `Of the records you asked for, these were kept: <each set
  described in words, joined by "; ">.` A set is described from its design: "broods from the pairing of a <km>
  mother with a <kf> father (<b> broods), the parents taken in year <t>", "survival of young hatched in year <t>
  (<m> of each kind marked)", "counts of <c> young at hatching in years <list>".
- `{met}`, where nothing was drawn: `More records of the same sorts as before were kept, on other broods, other
  marked young, and other young counted in the same years.`
- `{not_met}`, where some request was not drawn or could not be kept: a new line, then `These could not be kept: `
  and each such passage's quotation in double quotation marks, joined by "; ", and a full stop. Empty otherwise.

Between rounds a proposer is shown only this: its own round-1 reply is already in its conversation; the records are
the world's answer to what it asked for, or more records of the base design, and the message says which and which
requests were not met (ruling 6; the reading, A10). It is shown no verdict, score, reading of its reply, other
proposer's words, or word about how its explanation fared. *Why the same conversation:* the proposer is then shown its
own earlier write-up as its own. If a conversation cannot be continued, the orchestrating session starts a fresh
agent the same way with one message: the round-1 text, the line `Your answer then was:`, the round-1 reply, then the
round-2 text; `started_with.json` records which was done. *Why two rounds and no more:* the default of theory 9 item 9
("once"). D012 chose the world's answers to a proposer's own requests as the one kind of hand-back never tried; in
X017 "no measurable difference exceeds the within-pair difference" (evidence, section 4), so whether such a round moves
a proposer is open, and M10 reports it without a control. D005 was weakened (D012) because its control was defined for
copies told not to run code (C026) and its measure was not forced by the records (C027) (the reading, B5); no
no-new-information arm is run.

## 6. From replies to statements

### 6.1 The reader sheets, in full

`sheets/reader_r1.txt` is the text between the lines `=====`; `m10_driver.py sheets` writes one per round-1 reply with
`{kinds}` replaced by the renamed kinds joined by ", " and `{text}` by the reply exactly as filed. The language part is
the sealing sheet's, word for word, with the sentence "every block has an id of its own" (ruling 5; the reading, A7).

=====
You have a text, below, and the description of a language for writing down how living things of two sexes pass on
units to their young.

What is wanted: what the text says is going on, written as statements in this language. Where a line comes from
words of the text, end the line with those words, copied exactly, in double quotation marks after a #. For instance,
if a text said "each young gets one unit from its father", a line transmit father 1 would read
  transmit father 1   # "each young gets one unit from its father"
A line that comes from no words carries no quotation. Where words can be read in more than one way, or the text
gives more than one account of what is going on, write each as a world of its own.

Put the statements between two lines of three backticks (```). Anything you want to say about them can go outside
those lines.

The records the text speaks of were kept for 17 years on creatures of these kinds, told apart by eye: {kinds}.


THE TEXT

{text}


THE LANGUAGE

<the part of section 3.1 from "Blocks." to the end of the example world, word for word>
=====

`sheets/reader_r2.txt`, for a round-2 reply, is the same text with `THE TEXT` and `{text}` replaced by (ruling 6; the
reading, A8):

=====
THE TEXT

The text is the second of two messages written one after the other about the same records; the first is given
before it. What is wanted is what the second says is going on, reading the first where the second leaves something
as it was.

The first message:

{earlier}

The second message:

{text}
=====

Quotations from either message count (6.3).

**Decision 12 (what the reader is handed).** M8's form (M8 spec, section 2.2: words, the language in the sheet's own
words, quotations, each reading its own block, fences), with L5's sexed-world lines in place of L3's, the kinds and
the 17 years, and the reply (with its round-1 reply for round 2) as the text. It is not handed the records: a reader
handed the records would fit numbers itself and become a proposer (M8: the parser "fills no gap"; a number with no
quotation shows where it was filled, M8 decision 6). It is not asked for accounts: every world is an account by rule
(decision 15), and asking for the claim line in every block would be a form. The words of section 13, row "words", are
absent from the templates (asserted; a filled sheet carries the reply, whose words are the proposer's; the reading,
C2).

### 6.2 Readers

**Decision 13.** Two readers a reply (M8: "two readers' replies"), sixteen in all, started as the proposers are. A
reader's writer is `{name: "M10 reader <p><r><a|b>, a fresh agent started by the orchestrating session with one
reader sheet", as: "model"}`, acceptor `null`, boundary `inside_beta` stated by the M10 build agent (M8 decision 12).
*Why two:* keyless readers have been compared before (X018 and X019: "the two keyless readers differed from each other
by 3 on H3"; evidence, section 4; the reading, B8); what is new is that no agent of the run holds the answer, so there
is no answer holder's reading to set beside them and theory 4.2's test cannot be completed. The readers' differences
are reported (10.4), not asserted.

### 6.3 Statements text, ids, resolution, units, quotations

- **Statements text:** M8 decision 7 (between fences, else the whole reply).
- **Parse and resolution of a reply:** `lang_m10.parse`, resolved within that reader's reply alone (M8 decision 13),
  for its refusals.
- **Ids (ruling 5; the reading, A6).** Each world of a reader's reply that parses is then filed again under an id
  carrying the proposer, round and reader: the driver rewrites its header line `world W1` as `world P2R1a.W1` (ids with
  dots, as M6's outputs have) and files that text, parsed by `lang_m10`, as the statement the rest of the run reads;
  its content digest is the original's, the id being outside the content (M2 decision 15), and its payload names the
  reply's statement it re-files. Account statements (6.4), fill outputs (8) and operator outputs (9) are parsed as one
  more source each and resolved against every statement filed so far (M6 section 7.9), so a reference resolves to a
  prefixed world; a reference that resolves to nothing is `unresolved_reference` (M2's code; the reading, C1).
- **The markdown layer (ruling 4; the reading, A5)**, M10's own over M8's rule: before matching, in both the reply and
  a quotation, `**`, `__` and backticks are removed, and a single `*` or `_` is removed where a letter or digit is on
  one side of it and not on the other; `#` signs and the following space at the start of a line are removed.
- **Units (the specification's own):** after the markdown layer, the reply is cut into lines; a line inside a fence, a
  line of a table (beginning with `|`), a heading (a line that began with `#`) and a list item (a line beginning, after
  spaces, with `-`, `*` or `+` and a space, or with digits and `.` or `)` and a space) are each one unit; other lines
  are cut after `.`, `?` or `!` followed by a space and an upper-case letter, and at `; `; empty units are dropped. A
  round-2 reply's units are numbered after its round-1 reply's (`E1`, `E2`, ... for the earlier message, `U1`, ... for
  the second). Cases filed before any reply (14.1) include the reading's trial reply and its reader's three
  quotations, which must be found.
- **Quotations:** M8 decision 9, as M8 ruling 7 amended it, with the text being the reply (and, for a round-2 reader,
  both messages, each matched apart). "Found" has the two readings M8 ruling 7 gives: **any** (found at one place or
  more) and **single** (found at exactly one place). A line **comes from words**, under a reading, when it carries a
  quotation found under that reading. The fill and everything after it are run under both readings side by side
  (ruling 3; the reading, A4; section 10). A line that comes from words and carries a number whose quotation holds no
  numeral, fraction word or percentage is counted apart (`number_not_in_words`) and reported; it still comes from
  words. **As built** (audit 18, 22.16): the flag's word list is wider (it also counts `twice`, `double`, `none`,
  `all`, `every` and `no`), and the flag is raised on a line that carries a number and any quotation, found or not,
  with every quotation read, not from the words of the reading in use. The filed figure is the built flag's: 72 lines
  in 37 worlds. Recomputed from the filed replies (`test_number_not_in_words_under_each_rule`): with the word list
  written here, 122 lines in 44 worlds; under the reading in use with the built list, 72 in 37 under `any` and 69 in
  34 under `single`; under both, 122 in 44 and 119 in 44. Which rule a later run uses is left to the second pass.
- **Refusals** are filed as M8 files them, each marked as the block's own or following from a named refused block
  (M8 ruling 3).

M8's quoting script is called with the text and the units if it takes them as arguments; otherwise `units_m10.py`
holds a copy of its matching rule, run on M8's quoting cases (M8 spec 6.3) to show it gives M8's results.

### 6.4 The account line (L6) and accounts by rule

**Decision 14 (the claim).** L6 is L5 with one account form:

```
account <id> <name words>
  claim drawn from <world id>
  words: <words>                  (optional; stored stripped, a trailing comment dropped)
end
```

`claim drawn from W` says: the records were drawn from world W. W must resolve to a sexed world (refused
`not_a_sexed_world` otherwise; `unresolved_reference` as M2's rule). An account has exactly one claim line here
(`second_line` otherwise) and no other L2 to L4 line (`unknown_line`). Parsed content: `{claims: [{kind: "drawn",
world: <reference>}], words}`. A block with a `claim drawn` line goes to L6's reader; every other block to `lang_m9`
unchanged, and no source filed before M10 has such a line (asserted, as M9's 8.1).

**Decision 15 (an account for every world of the table) (ruling 5; the reading, A13).** For every prefixed reader
world that parses as a sexed world, every fill output, and every operator output that parses and is not a duplicate,
the driver files one account statement `A.<world id>`, text `account A.<world id> drawn from <world id>` /
`  claim drawn from <world id>` / `end`, writer `{name: "m10 accounts by rule", as: "script"}`, reading the world
statement. No other world gets an account: the fixture worlds and the example world Z are filed in the test's scratch
records only, not in phase A's. *Why:* a proposer's explanation of records is the claim that the records came from the
mechanism it describes (theory 4.1: "a world is a runnable mechanism; an account ... states claims"); asking a reader
to write the same line under every world would be a form (decision 12).

## 7. The claim and how it is run against records

### 7.1 What a cell is

**Decision 16.** A cell is one account on one **record set** (R1, each R2_n.i, T1 to T3): the record set stands
where a world stands in M5's runner relation. `claim_m10.run_cell(p, design, rec, families=("B", "S", "Y"), normal=None)` returns
`holds`, `fails` or `not applicable` with a reason, and the statistics with their outcomes. It reads the world's lines,
the record set's design and record, the criterion's families (`families`) and, under criterion K3 only (10.2), the
means and variances carried over refits (`normal`); it never reads the sealed world (the interface as built; audit 18,
22.16). *Why:* M9 runs no claim in a sexed world (M9 spec 2.6) and gives no way to set an account against
records (M9 ruling 7); M10's records are drawn, not run, so the claim is a statement about data, decided by the law the
account's world gives the data.

### 7.2 The statistics

For a record set with design D and an account world W:

- **B (broods):** for each cross (km, kf) in the record and each kind k of W: the number of young of kind k over that
  cross's broods.
- **S (survival):** for each kind k: the number of marked young that lived to breed.
- **Y (census):** for each counted year t and kind k: the number of young of kind k among those counted.
- **V (brood spread):** for each cross and kind, the sample variance of the per-brood counts; reported, not part of
  the claim.

Within a year the kinds' counts sum to the number counted, and in a cross where two kinds can occur their counts sum
to the broods' young; one statistic of each such group repeats the others, and several B statistics have one possible
value by construction (the reading, C7). They are all tested; the counts of statistics reported are of tests, not of
independent ones.

### 7.3 Each statistic's law under W, exactly

With x_t W's state shares at hatching in year t (M9's binary64 series, each value converted exactly to a fraction),
X_t = Σ_s x_t(s) (not exactly 1 in binary64), A_t(s) ∝ x_t(s)·surv(s) the adults, Y(m, f) W's exact young's
distribution (M9 spec 2.4), and p_k(m, f) = Σ_{s of kind k} Y(m, f)(s):

- **B:** a brood's mother m is drawn from A_t restricted to km and normalised, its father f from A_t restricted to kf,
  its `young` young independently with p = p_k(m, f). A brood's count has the distribution Σ_{m,f} A(m)·A(f)·Bin(young,
  p_k(m, f)), a mixture computed exactly; the cross's count is the convolution of as many such distributions as the
  cross has broods.
- **S:** binomial with `marked` trials and chance s̄_k = Σ_{s of k} x_t(s)·surv(s) / Σ_{s of k} x_t(s).
- **Y:** binomial with `counted` trials and chance y_t(k) = Σ_{s of k} x_t(s) / X_t, the chance M9's census draw gives
  (it draws with weights the binary64 shares; the reading, C4).

The chances and mixture weights are exact fractions; the distributions and their tails are computed in Python's
`decimal` module at 60 significant digits, rounding half even, in a fixed order (pmf by the recurrence from the mode
outwards, tails summed from the far end in), which gives the same digits on every platform. *Why exact laws:* a test
filed first and computed from the account's own world, not from the draws it judges (M9 spec 6.3's reason), with no
seed and no normal approximation where the count is binomial or a known mixture (ruling 1).

### 7.4 The outcome **(the level; the specification's own**, theory 9 item 12)

**Decision 17 (ruling 1; the reading, A1).** A statistic with observed value o and exact law P under W **holds** when
P(X ≤ o) > α/2 and P(X ≥ o) > α/2, with **α = 10⁻⁴**, computed by `fit.outcome_exact`. Where P(X = o) = 0 the statistic
fails and is marked `decisive`. The **normal rule** is used only where a statistic's law is not binomial or a computed
mixture, which in M10 is only under criterion K3 (10.2), where the law is a mixture over refits known by its mean μ and
variance v: the statistic holds when (o − μ)² ≤ z²·max(v, 1), **z = 4**, exactly in fractions (`fit.outcome_normal`);
the floor of 1 keeps a count whose mean is near 0 from failing on a single young (the reading's A1 in another form).
The cell **holds** when every statistic the criterion tests holds, and **fails** otherwise. It also **fails**,
decisively, when W cannot give the record at all: a cross whose mother's or father's kind has no adult in W in the
parents' year, marked young of a kind W does not hatch in that year, or a counted year after W's series ends. *Why α =
10⁻⁴:* about the two-sided tail of the first version's z = 4 where the normal approximation holds, so a world with no
small counts is refused about as often as measured there (0.53% of sets for the reading's world); and, unlike the
normal rule, an exact tail does not refuse a count of 1 where the mean is 0.036 (P(X ≥ 1) ≈ 0.035), which refused
G1-like worlds on about one set in ten (the reading's A1: G1 10.5%, N1 7.9%). *Against it:* a per-statistic level over
some 80 statistics a set is a family-wise rate of up to about 0.8% a set, more over the eight sets of a table; the rate
for each fixture world is measured before any reply (7.5) and for the opened world after (11.6).

### 7.5 The rate at which a world is refused by its own claim, measured before any reply

**Decision 18a (ruling 1).** At step 0 `calibrate_m10.py` draws, for each of G1, G2, N1, N2, H1 (base design shortened
to its years), the reading's `fen` and `fen_bykind` (kinds renamed by the rule of 4.1), 2000 record sets of the base
design at seeds 100001 to 102000, and runs each world's own claim (as written) on each: the share refused, in all and
by family, with its 95% binomial interval. These are filed in `expected_m10.json`, marked as filed after their own run,
before any reply and before the sealing session. The two assertions the reading showed would fail are rewritten from
them (14.1, "The claim"; 11.6, "H itself").

### 7.6 Not applicable

**Decision 18.** A cell is **not applicable** when W's kinds are not the record's kinds (as sets of names; reason
`kinds_differ`), or W's `years` line is shorter than the record needs (`years_short`), or W is not a sexed world
(`not_sexed`). Otherwise it holds or fails. *Why:* a world whose kinds are other than the ones counted says nothing
about these counts; theory 9 item 11's two readings then apply (section 10).

### 7.7 Worked by hand, filed before `claim_m10` first runs

On M9's world H1 (one unit, from the mother only; `shows kx: X`, `shows ky: Y`; survive X 1/2, Y 1; start X 1/2;
years 3) with the base design shortened to 3 years:

- S: kx, binomial with 1000 trials and chance 1/2; ky, chance 1, so a record with 999 surviving ky fails decisively.
- B: (kx mother, ky father): every young is kx (the mother's one unit): kx count 80 with probability 1, ky 0.
- Y: kx in years 1, 2, 3: binomial with 1000 trials and chances 1/2, 1/3, 1/5 (in binary64, converted exactly and
  divided by X_t). At α = 10⁻⁴ the year-3 kx counts that hold are those with both tails above 5·10⁻⁵; the bounds are
  computed by `fit.outcome_exact` and written into `expected_m10.json` with a hand check of the pmf at the bounds by a
  second method (the binomial pmf in exact fractions) before `claim_m10` first runs. (The first version's normal bounds
  were 150 to 250.)

## 8. The fill rule **(the specification's own)**

**Decision 19 (rulings 2 and 3; the reading, A3).** `fill_m10.fill(world_text, lines_from_words, R)` makes, from a
reader's prefixed world W whose kinds are R's, one output `<W id>.fill.<reading>` for each reading of "found" (`any`,
`single`; 6.3), or none for a reading under which nothing is replaced. Every line that comes from words is kept, start
lines included. From record set R (R1 in the run):

- **Survival.** For each kind k with at least one `survive` line that does not come from words: let q_k be R's
  survivors of kind k over marked, the target. The states of k whose lines come from words keep their chances. The
  other states of k keep the ratios of W's own chances among them and are scaled by one factor so that the kind's
  survival, weighted by W's year-1 start shares within k (equal weights where those are all 0), equals q_k. A scaled
  chance above 1 is set to 1 and the kind is listed as `not_kept` (the fill could not keep W's ratios and meet q_k);
  where the states from words already put the kind above or below what the others can reach, the others are set to
  the bound and the kind is listed as `not_met` (where the others carry no weight they keep W's chances, capped at 1,
  and the kind is `not_met`: so since audit 18, 22.16). Where W gives every state of k the same chance, this is q_k for each.
- **Start.** Let t_k be R's year-1 count of kind k over the number counted. The start lines that come from words keep
  their shares (the unstated last state counts as a line not from words). For each kind with a state not from words,
  that kind's states not from words share max(t_k − (its states' shares from words), 0) in proportion to W's own
  shares (equally where those are all 0); then all shares not from words are scaled by one factor so that every share
  sums to 1. A kind whose shares from words exceed t_k is listed as `not_met`. All start lines are written out.

The output is a statement written by `{name: "fill_m10", as: "script"}`, reading the world statement, the `fill_rule`
input and R's draw, with payload `{reading, filled: [lines replaced], not_kept: [...], not_met: [...]}`. The report
counts the worlds with survival that differs within a kind and says, for each, what the fill did (ruling 2).

*Why:* a world needs numbers the proposer's words do not give, and a reader fills them with no quotation (M8 decision
6); a census test then fails a world on a guessed start before its mechanism is tested. Survival and start are what
the records give most directly; lines that come from the proposer's words are kept; within-kind differences W states
are kept where they can be (the first version set every state of a kind to the kind's mean, which made the filled
world another mechanism: the reading's `fen`, filled, was kept on held-out sets in 0.7% of runs against 42% for the
same world with survival by kind; A2, A3). *Against it:* the fill is accommodation by construction, so a filled world
is never tested on the set it was filled from (10.2); its estimates carry R1's sampling noise, which compounds over
sixteen generations of selection (A2: about ±0.013 on 1000 marked), and the criteria of 10.2 are what deal with that.
The fill reads records, not verdicts: it is neither blind nor directed in M6's sense, and is recorded as a script, not
an operator.

## 9. Variation

### 9.1 What of M6 applies as built

M6's operator functions (`operators_m6.py`: `cross`, `drop`, `mirror`, `stretch`, `span`, `transport`) read L3 and
L4 account texts: an options block, a `replicator:` line, a `span:` line, a `transport:` line, genotype primitives in
quantity lines. A sexed world and an L6 account have none of these, so each would return its own refusal or nothing;
they are not in M10's family. What applies as built, and is used unchanged: the applier (`variation.apply_family` in
`applier.py`), the guarded process (`guarded_apply.py`, which takes the operators module's name and path as input),
the static check (`variation.static_check` with its allowed imports `__future__`, `ast`, `itertools`, `re`), the
record check of blind filing (`variation.record_check`), the filing rules of M6 section 7.9 (outputs parsed as one more
source; duplicates by content digest with `same_content_as`; refusals by name), `neighbourhood`, `tie_groups` and
`accommodation`. *Why:* M10's text names "M6's operators"; what makes them M6's (blind, stated, filed before any
cell, made where no verdict can be reached) is the machinery, which takes any operators module.

### 9.2 The operators on sexed worlds

`operators_m10.py`, pure functions from a world's id and text and stated arguments to texts, in the form of M6 section
7 (ids: source id and a tag; header `world <source id><tag>`; tags by M6's rule):

| Operator | Writes | Refused |
|---|---|---|
| `mirror_sex` | the world with `mother` and `father` swapped in its `transmit` and `weight` lines, tag `.mirror_sex` (X021's mirror of a role); the lines it rebuilds lose their comments (`shift` keeps a weight line's comment), which are not content (audit 18, 22.16) | none; an output equal to its source by content is filed as a duplicate |
| `drop` | for each `weight` line, the world without it, tag `.drop_weight_<sex>_<unit>`; for each key of its `egg-pass` lines, the world without that key's lines, tag `.drop_eggpass_<key>` (`/` written `_`) | an output the parser refuses is filed as a refusal with every code |
| `shift` | the world with one unit moved from father to mother (a + 1, b − 1), tag `.shift_mother`, and from mother to father, tag `.shift_father`, each where the result is at least 0 | as `drop` (a weight line left in a sex that now passes nothing is `weight_not_used`) |

Each reads only the text and the arguments the family states. `operators_m10.py` passes `variation.static_check`
with the default allowed imports. **(The operators are the specification's own.)** *Why these:* `mirror` is the
operator with the best record on the bench (X020's 9.7; X021); `drop` is M6's test of an idle part (theory 4.4: "no
idle part"); `shift` proposes a changed number from a stated rule, as M6's `span` proposes a changed span.

**What they reach, and what they carry (ruling 12; the reading, B3).** From the commonest reading on the bench and in
the reading's trial (two units, one from each parent, a weight in one sex or none): `mirror_sex` gives the weight in
the other sex, or a duplicate where there is no weight; `drop` gives the world without its weight; `shift` gives (2, 0)
and (0, 2), worlds where one parent passes all the units, and never a world with three units; it reaches (2, 1) only
from (1, 2), of which (2, 1) is the sex mirror. The operator that carries the bench's finding is `mirror_sex`: it was
chosen because a sex mirror did best on the bench, where replies put the parent-of-origin part on the wrong side.
The report gives, per table, how many kept accounts are operator outputs (`operator_outputs_kept`), not a count by
operator; on file it is 0 in every table, so no survivor was reached through either (audit 18, 22.16).

*Not built:* crossing two worlds. M6's applier hands an operator one source text and the family's arguments, so a
cross of two worlds would need the applier changed or a source that holds both; and X020's crossing of stated parts
"found nothing near that the translator had not joined" (evidence, section 3).

### 9.3 The family, filed before any reply

The `operator_family` input of section 13 is a rule: `{name: "M10-ops", steps: [{kind: "blind", operator:
"mirror_sex", sources: "S", args: []}, {kind: "blind", operator: "drop", sources: "S", args: []}, {kind: "blind",
operator: "shift", sources: "S", args: []}], sources_rule: {"S": "every prefixed reader world that parses as a sexed
world, and every fill output, in filing order"}, small_edits: ["mirror_sex", "drop", "shift"]}`, each step in the
form the applier reads (`kind: "blind"`, the operator, the sources, the arguments; the reading, A19 e). After the fill
outputs are filed, the driver files a second `operator_family` input, reading the first and the source statements,
with `S` expanded to ids; the guarded process applies that one, and `variation.record_check` is run against its
digest. One application each; operators are not applied to one another's outputs (M6 decision 7: "One application
only"). A directed operator is neither declared nor requested.

## 10. Retention

### 10.1 The tables

**Decision 20.** M5's `retention.runner_relation`, as built, on plain tables built by the driver (not by
`retention.runner_cells_of`, whose reading of `runner_part` M10's cells do not need; the reading, A19 g): "worlds",
the record sets `R1`, each `R2_n.i` in order, `T1`, `T2`, `T3`; one cell per account and record set, claim `drawn from
<world>`; verdicts `holds`, `fails`, `not applicable` (which M5 reads; no cell is `unevaluable`); marks: none in phase
A (11.6 names the one mark of phase C, carried in the payload only). **Subsets**, filed as the `subsets` input at step
0 as a rule and expanded to names in a second `subsets` input before the first cell (ruling 8; the reading, A12): each
record set alone; `{T1, T2, T3}`; `{R1, T1, T2, T3}`; all. Both readings of theory 9 item 11 and both orders are
computed, as M5 computes them. With one claim an account, readings (i) and (ii) give the same state in every record
set, and the two orders give the same kept set; the driver compares the kept set on T1 to T3 across both readings and orders and files a `FAULT` note on a
difference (none on file), and the test asserts both over every row and record set of the 10 tables
(`test_phase_a_figures_recomputed`; audit 18, 22.16).

One table per criterion and reading of "found" (10.2): its accounts are the criterion's in filing order.

No checker relation: nothing compiles (a sexed world is not a parameter edit of one target; theory S-1; M9 spec 2.6),
so \(\operatorname{Pres}\) and M5's checker side are not run.

### 10.2 The criteria, the table drawn before any reply, and the rule that names one **(the specification's own**, in the owner's place, ruling 2)

**Decision 21.** Three criteria are run side by side, each under both readings of "found" where a fill is involved.
In each, an account is **kept** when it is `kept` on `{T1, T2, T3}`: its claim holds on each of the three record sets no
one was shown. They differ in which accounts and which statistics:

| Criterion | Accounts | Statistics, and law |
|---|---|---|
| **K1, as written** | prefixed reader worlds and their operator outputs | B, S, Y; exact laws (7.3, 7.4) |
| **K2, filled, census left out** | fill outputs and their operator outputs | B and S only; exact laws |
| **K3, filled, the fill carried forward** | fill outputs and their operator outputs | B, S, Y; each statistic's law under refits (below), normal rule with floor (7.4) |

**K3's law.** For an account whose world was filled from R1 (directly, or as the source of an operator output): draw
M = 50 record sets of the base design from the filled world itself, at seeds 500001 to 500050 (`draws_m10`), refill the
original reader world from each of them by the fill rule (and, for an operator output, apply the same operator to the
refilled world), and compute each statistic's exact mean μ_r and variance v_r under each refilled world. The
statistic's law is taken to have mean μ = mean_r μ_r and variance v = mean_r v_r + var_r μ_r. *Why this way among the
reading's (testing Y with a variance that carries R1's estimation error; fitting and testing B and S only; refitting on
each held-out set; dropping the fill):* it keeps the census, which is where the records' power lies (4.4), and widens
each statistic's spread by exactly the spread of the fill's own estimates, drawn from the account's own world; K2 is
the "B and S only" way and is run beside it; refitting on each held-out set would leave the compounding of the
estimate's noise over sixteen years in place, and dropping the fill leaves K1. *Against it:* a parametric bootstrap
from the filled world itself, not from the hidden one; M = 50 refits; a normal rule on a mixture.

**The criterion table, drawn before any reply (ruling 2).** At step 0 `calibrate_m10.py` takes as right mechanisms the
fixture worlds G1, G2, N1, N2 (M9's, kinds renamed by the rule) and the reading's `fen` and `fen_bykind`, and for each
the wrong neighbours by these rules, filed in `fixture_worlds.l5` before the table is drawn: other numbers from the
parents (`shift` both ways, where made); the bias moved to the other parent (the world's weight lines with the sex
changed, `transmit` kept), where it has a weight; no bias (every weight line dropped), where it has a weight; a bias
added (`weight mother <its first unit> 3`), where it has none; an egg factor in its place (written by the build agent
for each world with a weight, after the reading's `egg_in_place`, filed before the table); the sex mirror
(`mirror_sex`). For each right mechanism, N = 400 runs: draw R1 and T1 to T3 (seeds 600000 + 4j + 0..3 for run j);
make, for each of the right mechanism and its neighbours, (K1) the world as a reader who read R1 would write it: its
survival and start replaced by R1's estimates rounded to the nearest 1/100 (survival per kind applied to each state
by the fill rule's ratios, start as the fill gives it); (K2, K3) its fill from R1 with every survive and start line
treated as not from words; and record whether each is kept on T1 to T3 under each criterion. The table gives, per
criterion and right mechanism, r (the share of runs keeping the right mechanism) and f (the largest share keeping any
one wrong neighbour), each with its 95% interval.

**The rule that names the criterion.** For each criterion c, s(c) = the least, over the right mechanisms, of r − f. The
survivors are named under the c with the largest s(c), provided s(c) > 0.2; ties go to K2, then K3, then K1. If no
criterion has s(c) > 0.2, no criterion names survivors: the kept accounts of all three are reported side by side and
called kept, not survivors, and the comparison of 11.5 is made for each. The table, s(c) and the criterion named are
filed in `expected_m10.json` before the sealing session is started. *Why this rule:* M10 asks for survivors; a
criterion that keeps the right mechanism no more often than a wrong neighbour names survivors that say nothing about
the records (the reading, A2: under the first version's criterion the filled right mechanism was kept in 0.7% of runs
and a filled wrong one in 0.3%); the least margin over the fixture worlds guards against a criterion that does well on
one shape of world only; 0.2 is a margin a run of four proposers can be read by. *Against it:* the fixture worlds were
written by holders of the bench's answer (G1 and G2 are the generator's instances), the neighbours by rules this file
wrote, and K1's stand-in for a reader's numbers is this file's.

The other two criteria are reported beside the one named. The Y-left-out rows of K1 and K3 are not built (each
criterion has one table, with Y); recomputed from the filed cells, they repeat the filed kept lists (main K1 25, K3 18;
outside K1 20, K3 4: audit 18, `filed_run_checks.py`). After the opening the
same table is drawn from the opened world (11.6).

### 10.3 Reported beside it

The rows on `{R1}`, on each R2_n.i, on `{R1, T1, T2, T3}` and on all; per account and record set, per family B, S, Y,
the number of statistics outside and the decisive count (each statistic's tails and V are in the record's `runner_cell`
payloads, `statistics` and `spread`, not in the report: audit 18, 22.16). **Ties** among the kept accounts
(`variation.tie_groups` over their states: those the records cannot tell apart). **Neighbourhoods and accommodation:**
for each reader world and fill output that fails on a T set, `variation.neighbourhood` over the operators (which
returns world statements; the driver maps each to its account `A.<world id>`) and `variation.accommodation` with that
record set as contrary, the states keyed by world statement through the same map (the reading, A19 a).

### 10.4 The readers compared

For each reply, M8's comparisons (M8 decision 21) adapted: worlds by content digest, and by mechanism parts under the
world's renaming (11.2). Reported, not asserted. By state on the record sets and by the units each reader quotes are
not built (22.7; audit 18, 22.16).

### 10.5 The second agent's re-run

**Decision 22 (ruling 7; the reading, A11).** At step 12 a second agent is handed sections 4.2, 7, 8 and 10 of this file,
the phase-A record and the fixtures (not the sealed folder's path), and is asked to compute every cell and M5's rows
from the filed world statements, designs, draw payloads and refits' seeds **with code of its own** (it may call
`retention.runner_relation` and M9's runner for the law, not `claim_m10.py`, `fit.py`, `fill_m10.py` or the driver; it fills by section 8, which it is also handed), and to
write `rerun/report.json`. The driver files it as a `source` (writer the second agent, as model) and compares each
cell's verdict and each kept list with phase A's (the re-run report holds no statistics, reasons, counts or spread;
audit 18, 22.16); a difference is reported, not resolved. M3's `replay` of phase A also
re-parses every statement and re-runs every cell with the build's code (draws of sealed sets are listed `sealed, not
replayed`). *What this claims:* that a second implementation of sections 7 and 10, by another agent of the same model
family from the same text, gives the same cells; not that the text is right.

## 11. Survivors, parts, and what each source was shown

### 11.1 Parts

**Decision 23.** The parts of a sexed world, from its parsed content (M9 spec 2.2), with unstated values filled by the
runner's rules only where a part's meaning needs them:

| Part | Value | Kind of part |
|---|---|---|
| `units` | (n, number of unit sorts) | mechanism |
| `transmit` | (a from the mother, b from the father) | mechanism |
| `weight.mother`, `weight.father` | the sex's weights over all unit sorts, unstated ones 1, divided by the least; a part only if not all equal | mechanism |
| `egg` | the factor's states and its passing rule as a whole function from a mother's state to a distribution over F's states (keys and defaults applied); a part only if the world has an `egg` line | mechanism |
| `shows` | the map from states to kinds | mechanism |
| `survive` | the map from states to chances | values |
| `start` | the map from states to shares at year 1 (the last state's filled) | values |

The tables of 11.3 and 11.4 are of mechanism parts only; values parts are given in each survivor row (`values`). That a
value a proposer read off the records is not "shown" by these rules though the records showed it (the reading, B7) is
said here, not in the report (audit 18, 22.16).

### 11.2 The world's renaming (ruling 9; the reading, A14)

A **renaming** of a world is one permutation of its unit sorts' names and one of its factor's state names (with the
factor's name), applied to the whole world, with or without the swap of mother and father; kinds are never renamed:
they are what the records name (for the hidden world, after the rule of 4.1). For two worlds S and T, S's **best
renaming** onto T is, among the renamings without the swap, the one under which most of S's mechanism parts equal T's
(ties: one under which `shows` is equal, then the identity, then the least in a fixed order of permutations); likewise
with the swap. A part of S is **equal to T's as itself** when it equals under the identity, **under the world's
renaming** when it equals under the best renaming without the swap, and **only with the sexes swapped** when it equals
under the best renaming with the swap and under no renaming without it. Equality part by part under a renaming chosen
for that part alone is not used: it equates mechanisms that drive the other kind. **(The specification's own**, spec
03's \(\equiv_\ell\) not being built; theory 5.)

### 11.3 The first stater of a part, and what it was shown

**Decision 24.** For each mechanism part of each survivor, under each reading of "found", its **first stater** is
found by following the survivor back:

- an operator output: if its source has the part as itself, follow the source; else the operator is the first stater
  (`mirror_sex` of a transmit or weight part; `shift` of a transmit part; `drop` of a weight or egg part);
- a fill output: follow the reader world (the fill changes values parts only);
- a prefixed reader world: if every line the part is made of comes from words of the reply, the proposer of that
  reply in that round; for a round-2 reader, a line whose quotation is found only in the earlier message comes from
  the round-1 proposer; if a round-2 part also appears, as itself or under a renaming, in a world of either reader of
  the same proposer's round-1 reply whose lines come from words, the round-1 proposer; if no line comes from words,
  the reader; if some do, both, reported as mixed.

What each source was shown: a round-1 proposer, the round-1 message; a round-2 proposer, that and its round-1 reply
and the round-2 message; a reader, its sheet (with the reply, and the earlier reply for round 2); an operator, its
source statement. A part **was shown to its first stater** when it, as itself or under the world's renaming (or only
with the sexes swapped, reported apart), is a part of a world in what that stater was shown: the example world Z (the
reader sheets); for a round-2 proposer, the worlds read from its round-1 reply by lines that come from words; for an
operator, its source. Records hold no mechanism part. Each survivor part gets one of: **shown as itself**, **shown
under a renaming** (the label only: neither the renaming nor the world is kept; on file no survivor part has it), **shown only with the sexes swapped**, **shown to no source before its first stater
stated it**.

### 11.4 "Appears in anything any source was shown"

**Decision 25.** M10's phrase is computed as its words say, beside 11.3: a part appears in anything any source was
shown when it, as itself or under the world's renaming, is a part of the example world Z, of any world statement shown
to an operator, or of any reader world whose lines making it come from words of a reply. **As the reading found it**
(B6): every prefixed reader world and every fill output is a source of an operator (9.3), so every part of every reader
world and fill appears, whether quoted or written by the reader; only a part an operator made and no other world has
can fail to appear. The literal reading is degenerate by construction and is reported for M10's words' sake; the
per-source reading of 11.3 is the one that can say anything. Both are upper bounds on newness, not (New): neither sees
what a source already knew, and a round-1 proposer was shown no world, so every part it states is "shown to no source"
by construction.

### 11.5 The comparison with the opened mechanism

After the opening (phase C), under H's renaming onto each world (11.2), for each mechanism part of the hidden world H:
which survivors have it, as itself, under the world's renaming, or only with the sexes swapped; which readers' worlds
(survivors or not) have it, and from whose words; which proposer first stated it, in which round; and whether it
appears in what the sealing session was shown (the example world Z). For each survivor: which of its mechanism parts
are H's. **What this does not show:** that a proposer found a part (it may share the sealing session's prior); that
the records force a part (11.6 answers that, for H's neighbours); that a survivor without H's part is wrong (the
records may not tell them apart); and anything about (New).

### 11.6 Controls on the opened world (ruling 2; the reading, A18)

In phase C, with H's law known:

- **H itself.** H's own claim is run on the record sets drawn from it. Asserted: the number of those sets on which it
  is refused is at most the 99.9% upper binomial quantile, for that number of sets, of H's refusal rate measured by
  2000 record sets drawn from H at the seeds of 7.5 (computed in phase C before the assertion is checked); a failure is
  reported and nothing is redrawn. H's cells carry, in their payload only, the note `drawn_by_this_rule`: the records
  were drawn by the rule the claim is checked under (theory 4.6's "a runner claim read off how the runner computes the
  world", by analogy); it is not one of M5's marks and changes no relation (the reading, A19 b).
- **The criterion table drawn from H.** The table of 10.2 with H as the right mechanism and its neighbours by the same
  rules, N = 400 runs: how often each criterion keeps H filled, and each neighbour filled. This is what says how far
  the run's survivors, made under R1's noise, were decided by the records rather than by chance.
- **H's one-part replacements.** For each mechanism part of a survivor (of either arm, under every criterion and reading: as
  built, audit 18, 22.16) that differs from H's, H with that one part replaced (a statement written by the driver, `script`), through the same 400 runs: how often it is kept under each
  criterion.

### 11.7 The survivors on file

At the end of phase A the driver files the `survivors` input (writer `{name: "m10 retention", as: "script"}`, reading
the cells): under the criterion named (or, if none was, the kept accounts of each), the survivors' account and world
statements, each with its lineage, its mechanism parts, the first stater and the shown and appears-in rows of 11.3 and
11.4, under each reading of "found"; the other criteria's kept accounts beside. The phase-A report holds the same; both
are committed at step 11c, before the opening.

## 12. The record

### 12.1 Phase A (one log, rebuilt from the fixtures by each run of the driver, as M8's is)

1. `source` events: the sheet templates.
2. `input` events, writer the M10 build agent (`model`, `inside_beta` stated by it), acceptor `null`, all before the
   first `sealed_world` input, each under its role (ruling 8): `draw_design` (base design), `seeds` (`{world: [...]}`:
   R1, the R2 seeds by rule, T1 to T3, the refits', the calibration's; as built, the step-0 input lists R1, T1 to T3, the
   seal check's seed 0 and every R2 seed the rule can give, and names the refits', the calibration's and the criterion
   table's in its `rule` text without listing them; the refits' seeds are listed in a second `seeds` input (22.7); the
   calibration's draws are not events of the record: audit 18, 22.16), `kind_names`, `seal_conditions` (3.2 with the
   list of worlds on file), `participants` (four proposers, two readers a reply, two rounds), `units_rule` (6.3 with
   the markdown layer), `sheet_words` (13), `request_rule` (5.3), `summaries` (7.2), `tolerance` (α, z, the floor; M4's
   role reused with this value, as M9 reused it), `fill_rule` (8), `retention_criterion` (10.2: the three criteria, the
   rule that names one), `criterion_table` (10.2's table, s(c), the criterion named, and 7.5's rates), `series_treatment`
   (4.4), `rounds` (5.4), `operator_family` (the rule, 9.3), `subsets` (the rule, 10.1), `code_digests` (13), and
   `runner` inputs for `draws_m10.py`, `claim_m10.py`, `fill_m10.py`, `runner_m9.py` and their data files.
3. `sealed_world` inputs, one a try (writer `seal_m10 check`, script; value `{commitment, sheet_sha256, try}`), each with
   its `seal_check` input (writer `seal_m10 check`, script; value the codes).
4. The `draw` event for R1 (writer `{name: "seal_m10 draw", as: "runner"}`), reading the runner input, its
   `draw_design`, the `seeds` input and the accepted `sealed_world`; payload as M9's with `side: "world"` and `sealed`
   in place of `world`.
5. The round-1 messages as shown (`source`, language `message`, writer the build agent, reading the sheet and R1's
   draw) and the replies (`source`, language `reply`, writer the proposer, reading its message); the request designs
   (input `draw_design`, writer `requests_m10` (script), reading the reply and the `request_rule` input, with the build
   agent's quotations in the value); R2 draws; round-2 messages; round-2 replies, each reading its round-1 message, its
   round-1 reply and its round-2 message (the reading, C5).
6. Reader sheets (`source`, reading the reply and, for round 2, the earlier reply), readers' replies (`source`), their
   statements and refusals; the prefixed worlds (6.3).
7. Accounts by rule for prefixed worlds; fill outputs and their accounts; the expanded `operator_family`; operator
   outputs (statements, duplicates, refusals, as M6 section 7.9) and accounts for the parsed, non-duplicate ones; the
   expanded `subsets` input; a `family` input per table listing its accounts.
8. A `source` holding the sha256 of every file of the `code_digests` input as found at this step, and the comparison
   (ruling 11): any change is listed with the run that prompted it.
9. End of step 11a. Then (after 11b) the `draw` events for T1 to T3, reading as R1's.
10. The K3 refits' draws (`draw` events from fill outputs as worlds, seeds of the `seeds` input) and `runner_cell` events
    (writer `{name: "claim_m10", as: "runner"}`), each reading the account, its world, the draw, the `summaries` and
    `tolerance` inputs, and for K3 the refits' draws; payload: criterion, reading of "found", verdict, reason, the
    statistics with their outcomes.
11. A `replay` event (statements, accounts, cells; sealed draws listed).
12. The `survivors` input.
13. The second agent's re-run (`source`, step 12) and its comparison (`source`, writer the driver).

### 12.2 Phase C (a second log)

1. A `prior_record` input naming phase A's head (seq and event digest) and the sha256 of its log file.
2. Each try's `sealed_world` input, filed again with its value unchanged and `copied_from: {seq, event_digest,
   payload_digest}`; matched with phase A's by its payload's digest, an event digest covering seq, prev and time
   (the reading, A19 c).
3. An `opening` event per try (writer `{name: "seal_m10 open", as: "script"}`), reading that try's `sealed_world` input.
4. The statement of each opened world (writer the sealing session of that try, as model; `sealed_by`; reading the
   opening); refused worlds as refusals.
5. The draws replayed from H: every draw of phase A re-drawn from H with its design and seed, compared field by field
   with the filed payload (asserted equal: this is what shows the records came from the committed world).
6. H's controls of 11.6: the calibration draws, the criterion table's draws and outputs, the one-part replacements,
   their accounts, cells.
7. A `replay` event.

*Why two logs:* `variation.record_check` requires operator outputs to come before the first cell of their log, and H's
controls are made after phase A's cells; a second log that names the first by its head keeps both rules as built.

## 13. What M10 takes in, filed before the sealing session starts

All in `inputs_m10.json`, filed as inputs under the roles of 12.1 item 2, and committed at step 0, before the sealing
session exists and so before any reply.

| Input | Value | Section |
|---|---|---|
| Retention criterion | three criteria (K1 as written; K2 filled, census left out; K3 filled, the fill carried forward), each kept on `{T1, T2, T3}` by M5's runner relation (both readings, both orders, asserted equal), each under both readings of "found"; the rule that names one | 10.2 |
| Criterion table | drawn at step 0 on six fixture worlds and their neighbours; s(c); the criterion named or none | 10.2 |
| Refusal rates | each fixture world's rate of refusal by its own claim, 2000 sets | 7.5 |
| Treatment of the yearly series | census, 1000 counted a year, each year's count of each kind a statistic held to the same rule as the rest; never summed; shown to proposers as counts; left out under K2 | 4.4 |
| Tolerance | α = 10⁻⁴ two-sided on exact laws; z = 4 with variance floor 1 under K3 only | 7.4 |
| Rounds | two; round 2 the second message of the proposer's conversation, holding the world's answers to the records it asked for, or more records of the base design, and saying which requests were not met | 5.4 |
| Participants | four proposers; two readers a reply | 5.1, 6.2 |
| Designs and seeds | base design; R1 1001, R2_n.i 2000 + 10n + i, T1 to T3 3001 to 3003; the check's seed 0; refits 500001 to 500050; calibration 100001 to 102000; criterion table 600000 + 4j + 0..3 | 4.1, 7.5, 10.2 |
| Kind names, creature | `moss`, `rust`, `chalk`, `flint` by year-1 share; "the fen hoppers of the east pools" | 4.1 |
| Seal conditions | the table of 3.2 and the list of worlds on file | 3.2 |
| Request rule | 5.3 | 5.3 |
| Fill rule | section 8 | 8 |
| Operator family | `M10-ops`, section 9.3 | 9 |
| Subsets | the rule of 10.1 | 10.1 |
| Units rule | 6.3, with the markdown layer | 6.3 |
| Words | no sheet template contains `test`, `grade`, `score`, `correct`, `expected`, `answer`, `verdict`, `check`, `checker`, `parser`, `script`, `hidden`, `puzzle`, `solve`, `true`, `truth`, `model`, `generator`, `milestone`, `M10`, `fixtures`, `.py`, `.md`, `.json` (case ignored; whole words for the words) | 3.1, 5, 6.1 |
| Code | the sha256 of `draws_m10.py`, `claim_m10.py`, `fill_m10.py`, `operators_m10.py`, `parts_m10.py`, `units_m10.py`, `requests_m10.py`, `lang_m10.py`, `m10_driver.py`, `src/fable_constructor/fit.py`, `src/fable_constructor/seal.py`, and of M9's `runner_m9.py` and `lang_m9.py` as M10 calls them (ruling 11) | 12.1 item 8 |

**Decision 26 (code fixed before results) (ruling 11; the reading, A16).** The digests of the row "code" are filed at
step 0 and asserted at steps 11a and 11c and in phase C. A change to any of those files after step 0 is a change after
a run: it is committed on its own, with the run (and, from step 11c, the results) that prompted it named in its
message and in a `source` event of the record, and the report lists it among its first lines.

## 14. Expectations, filed before the run

In `expected_m10.json` with their sources, committed before the sealing session is started. Those computed by
`calibrate_m10.py` are marked as filed after their own run. An expectation changed after a run is recorded as changed,
with the run that prompted it.

### 14.1 Asserted, needing no reply and no opened world

- **Sheets.** Each template is its section's text; the reader sheets' language part equals the sealing sheet's; no
  template has a word of the list; each template's sha256 is filed when written and asserted after.
- **The seal check**, on blocks of `fixture_worlds.l5` written by the build agent, each as a reply in a folder of the
  test's scratch directory and each meeting every condition but the one named: a world meeting every condition,
  `accepted`; no reply, `no_reply`; two blocks, `not_one_world`; an L2 world, `not_sexed`; a refused sexed world,
  `not_parsed`; `years 16`, `years_not_17`; five kinds and one kind, `kinds_out_of_range`; a kind at 1/40 in year 1,
  `kind_too_rare`; a world whose shares at hatching do not move, `no_change`; the example world Z, `years_not_17`,
  `kinds_out_of_range`, `cannot_draw`, `no_change` and `same_as_on_file` (compared over its 10 years); G1 with its
  units renamed and its lines reordered, `same_as_on_file`; a world in which one kind's every state has survival 0,
  `cannot_draw`. The printed line has the codes and the commitment and nothing else; `capture` prints only token
  counts.
- **The commitment.** It round-trips; a changed byte of the world or the salt gives `matches: false`.
- **Draws.** At the base design, `draws_m10.draw` equals `runner_m9`'s draw at seeds 1 to 5 on G1 and N1 (after
  renaming); a design with `crosses` and `which` gives rows in the listed order; `series_ended` on a world whose series
  ends; renaming by the rule of 4.1 (order by year-1 share).
- **Rendering.** A filed record payload (three kinds, base design shortened to 3 years) renders to a text filed by hand
  before `render` first runs, byte for byte; a design without broods renders sections 1 and 2 as survival and counts;
  two sets render with their headings `(1 OF 2)`, `(2 OF 2)`.
- **The claim.** H1's figures of 7.7; a hand-made record that holds and one that fails at a year-3 count outside the
  filed bounds (under a design of counts only; since audit 18); G1's claim on G1's own draws at seeds 1 to 20 (renamed): refused on at most the 99.9% upper binomial
  quantile, for 20 sets, of G1's rate measured in 7.5 (ruling 1; the reading, A1); C3's claim on those draws: fails on
  each (its series differs from G1's by up to 0.909, M9 spec 5.3); H1's claim (two kinds) on them: not applicable
  (`kinds_differ`; the reading, A19 f: G1 and N1 both have three kinds, so after the rule both are applicable); a
  record with a brood of a cross W cannot parent: fails, decisive; under K3's normal rule, a count of 1 where μ is
  0.04 and v 0.04 holds (the floor).
- **The fill.** On fixture worlds with some lines quoted and some not, and a fixed R1 payload: the exact output texts
  under each reading of "found", including a world with survival differing within a kind (ratios kept), a world whose
  scaled survival would pass 1 (`not_kept`), and a quoted start line kept.
- **Units and quotations.** The reading's trial reply (`reply_p1_r1.txt`) and its reader's quotations: the three
  quotations the first version did not find ("a rust mother passes her two alleles fairly", "a rust father passes the
  C allele to far more than half of his young", "call the alleles M and C") are found; `dominance.** Moss` cuts; a
  heading and a list item are one unit each; filed before `units_m10` first runs, with the reply and the reader's text
  copied into `brought_in_reading/`.
- **Requests.** The reading's three requests (U21 to U23) by the rule of 5.3: "Broods with rust fathers counted in
  larger numbers" gives every cross with a rust father, 24 broods each, parents in year 1; "The sex of each young in
  the broods", `not drawn` (`not_a_sort`); "Survival of chalk young in later years", survival of every kind in year 17,
  1000 marked. Further cases filed with the rule.
- **Operators.** On G1, N1, N2 and H1 with their kinds renamed by the rule, and on a fixture world F1 (`transmit
  mother 1`, `transmit father 1`, `weight father X 3`): the exact outputs, duplicates and refusals of 9.2. For
  instance: G1's `shift_mother` (mother 3, father 0, its mother's weight kept) parses; H1's `shift_mother` is not made
  (b would be −1); H1's `mirror_sex` parses (mother 0, father 1); N1's `drop_eggpass_on` parses (a mother `on` then
  passes `on`); F1's `shift_mother` (mother 2, father 0, a father's weight left) is refused `weight_not_used`; N1's
  `mirror_sex` is a duplicate of N1. The full lists are written into `expected_m10.json` from the rule before
  `operators_m10` first runs. `variation.static_check` passes on `operators_m10.py`; the guarded process applies the
  family with no event refused; `variation.record_check` finds nothing on a scratch record of the fixtures.
- **Parts and the world's renaming.** G1 and C1: `transmit` equal only with the sexes swapped; G1 and C2: `weight.mother`
  of G1 equal to C2's `weight.father` only with the sexes swapped; G1 and C4: `weight.mother` not equal; G1 and a copy
  with units X and Y renamed P and Q: every mechanism part equal under the world's renaming; a copy of G1 with its weight
  on Y instead of X (so the other kind is driven): `weight.mother` not equal under the world's renaming (it would be
  equal part by part).
- **First stater and shown.** *As built* (audit 18, 22.16): the first stater, what it was shown and where each part
  appears are rebuilt for the 133 filed survivor rows from the replies and their quotations on a scratch record
  (`test_first_staters_from_the_quotations`); the operator branch, which no filed survivor takes, is driven by a hand
  case under both readings of "found" (`test_first_stater_and_shown_through_an_operator`). No rows were filed for a
  fixture record before the code ran.
- **The record.** A draw reading a `sealed_world` input is accepted; a statement with `sealed_by` and no opening is
  refused; an opening's `matches` is false for a wrong salt; every input of section 13 is filed under a role the record
  accepts; `record_check` passes; the driver's code names no sealed folder (the test reads its source); the code
  digests are those filed.
- **L6.** The account form parses; `claim drawn from` naming an L2 world is refused `not_a_sexed_world`; a prefixed id
  with dots parses; every source filed by M2 to M9 parses under `lang_m10` as under `lang_m9` (17 statement files and M8's two readers'
  statements; since audit 18, all 19).
- **The measurements of 7.5 and 10.2** are filed with their seeds. They are filed and not drawn again by a test
  (audit 18, 22.16): a world's rate takes about two minutes for 2000 sets and 10.2's table took 1816 s. A test draws 50
  of G2's verdicts twice from their seeds and compares them (`test_a_rate_replays_from_its_seeds`).

### 14.2 Reported, not asserted

Every seal try's codes; the sealing sessions', proposers' and readers' token counts and how each was started; what
each proposer asked for and the rule's outcome for each request; every reply's units and `number_not_in_words` lines (the
quotations' matches and the unquoted units are computed in the run, not filed or reported: audit 18, 22.16); every reader's parsed worlds and refusals; how the two readers of a reply differ (10.4);
the fill outputs, with the worlds whose within-kind survival the fill could not keep; the operator outputs; every cell
with its families; M5's rows under each criterion and reading; the kept accounts and survivors and their lineage, ties,
neighbourhoods and accommodation rows; how many kept accounts are operator outputs, per table; the parts tables of
11.3 and 11.4; the second agent's comparison; any change after a run (decision 26); after the opening, the comparison
of 11.5 and the controls of 11.6 (H's own refusals asserted as said there); the time taken.

### 14.3 Guesses of the build agent, who does not know the hidden world

Filed in `expected_m10.json` and reported beside what happened, so that what an agent that knows the bench but not
this world foresaw can be told from what the run did:

1. Every proposer, in round 1, states a unit passed from parents to young that cannot be seen.
2. At least one proposer states, in round 1, a difference between what mothers and fathers pass on.
3. At least one request is `not drawn`.
4. Under K1 no reader's world is kept. (Revised after the reading's simulation, A2, before any code or reply: the first
   version's "at least one fill output does" was written for a criterion no longer run.)
5. For at least half the replies, the two readers' worlds differ in a mechanism part under the world's renaming.
6. More accounts are kept under K2 than under K3.
7. At least one survivor has a mechanism part shown to no source before its first stater, and every such part's first
   stater is a proposer, `shift` or `mirror_sex`.
8. After the opening: no survivor has every mechanism part of H; H's `mirror_sex` neighbour, if it differs from H, is
   kept under K2 more often than under K3 in the table drawn from H.

## 15. The report's first lines

`report/phase_a.txt` and `report/phase_c.txt` open with the paragraph "What M10 does not show, first", then: the seal
tries and their codes; the started-with records; the criterion named and the table it was named from; any change after
a run (decision 26); any expectation missed, first; then the tables. Phase C's report adds after the paragraph: whether
every commitment matched and every draw replayed equal from the opened world, and the table drawn from H.

## 16. Points M10's text leaves open, decided

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | Who writes the hidden mechanism and what it is handed | a fresh agent with no tools, the sealing sheet alone, its reply the world (decisions 3, 4) | "written by a session that then takes no part"; the owner's remarks on model readers |
| 2 | What makes a world acceptable; who checks without learning it | the conditions of 3.2, checked by a script that prints only codes | a world the run can draw from, with something to explain, not a copy of one on file |
| 3 | Where it is kept, who is handed it, how the record shows it | the sealed folder with the held-out sets; the scripts only; a salted commitment, draws reading it, no statement before an opening, accounts before the held-out sets (decision 5) | M9 gives no sealing (M9 ruling 7) |
| 4 | Retries | up to three fresh sessions, codes not passed on (decision 6) | a refusal is not a hint |
| 5 | When it is opened | after the survivors and the re-run are committed (decision 7) | neither can then be shaped by it |
| 6 | What records are drawn | the bench's design with a census; R1 shown, T1 to T3 held out, R2 per proposer by rule (4.1, 5.3) | the bench's records, made noisy in the years; held-out sets for retention |
| 7 | Kind names and creature | by rule, ordered by year-1 share (4.1) | names and order could carry the mechanism |
| 8 | The yearly series | census, a statistic per year and kind, never summed; left out under K2 (decision 8) | the 99% term (evidence, section 3) |
| 9 | Proposers: how many, how started | four, as M8's readers (decision 9) | X005; M8 ruling 1 |
| 10 | What a proposer is asked | round 1 and 2 texts (5.2, 5.4) | "asked only to explain"; D012's extended form |
| 11 | Requests | marked by the build agent, turned into designs by a filed rule (decision 11) | no choice after the replies |
| 12 | Rounds, and what is shown between | two, in one conversation, saying which requests were met (decision 10) | theory 9 item 9's default |
| 13 | Replies into statements | M8's sheet with L5, two readers a reply, the earlier reply for round 2, ids prefixed, units by rule with a markdown layer, both readings of "found" (6.1 to 6.3) | "M8's parser" |
| 14 | What an account of records is | `claim drawn from W`, one for every world of the table, by rule (decisions 14, 15) | a world is the mechanism; the claim is that the records came from it |
| 15 | How the claim is run | B, S, Y statistics, exact laws, α = 10⁻⁴ (section 7) | a level from the account's own law, filed first, right for small counts |
| 16 | Numbers the words do not give | the fill rule, keeping every line from words and within-kind ratios (decision 19) | otherwise a guessed start decides the cell |
| 17 | M6's operators | M6's machinery as built; three new blind operators; no cross (section 9) | M6's functions read no sexed world |
| 18 | M5's retention | the runner relation on record sets; no checker side (decision 20) | nothing compiles |
| 19 | The retention criterion | three side by side; one named by a filed rule from a table drawn before any reply (decision 21) | the first version's criterion decided almost nothing (A2) |
| 20 | Parts and renamings | 11.1, 11.2, one renaming a world, kinds as the records name them | part-by-part renaming equates other mechanisms (A14) |
| 21 | "Appears in anything any source was shown" | the first-stater reading and the literal union, which is degenerate (decisions 24, 25) | B6 |
| 22 | The comparison with the opened mechanism, and its limits | 11.5, 11.6, with the table drawn from H | M10's "Done when"; C027; A18 |
| 23 | The second agent | computes every cell with code of its own before the opening (decision 22) | the milestones' rule; A11 |
| 24 | Two logs | phase A and phase C (12.2) | M6's record check as built |
| 25 | Code after a result | digests filed at step 0, changes recorded (decision 26) | A16 |

## 17. Choices that are the owner's

| Theory 9 item, or ruling | The choice here | Where |
|---|---|---|
| 1: what the constructor is for | candidates; nothing here is credited construction | throughout |
| 2: admission, the boundary tag | nothing admitted; every world a conjecture; tags stated by the build agent for model writers | 6.2, 12 |
| 6: \(\operatorname{Pres}\) | not computed (nothing compiles) | 10.1 |
| 8: blind | M6's decision 8 for the three operators; the fill is recorded as a script reading records, neither blind nor directed | 8, 9 |
| 9: what a proposer is shown | the default, in one conversation, with the world's answers to what it asked by a filed rule, else more of the same, saying which | 5.3, 5.4 |
| 11: a claim that does not apply | both readings and both orders, which coincide here | 10.1 |
| 12: tolerance (C010) | α = 10⁻⁴ on exact laws; z = 4 with a floor under K3; the records are a world's, not observations | 7.4 |
| Ruling 2: in the owner's place | the three criteria, the level, the criterion table, the rule naming a criterion, the margin 0.2 | 10.2 |
| Q005 | the default as in theory 9 item 9 | 5.4 |
| Fix round 1, ruling 5 (added 2026-12-18) | the kept rule reads only T1 to T3; R1 and the R2 sets enter reported rows only, so a survivor can fail a set on file outside T (in this run, two K1 survivors and two fills under K3 do). Whether evidence on file outside T1 to T3 should enter the kept rule is open | 10.1, 22.10 |

## 18. What M10's text cannot have built as written, and what is done instead

- **"M6's operators".** None of M6's operator functions reads a sexed world or an L6 account (9.1). Done instead: M6's
  applier, guarded process, static check, record check and filing rules, unchanged, with three operators on sexed
  worlds; crossing is not built (9.2).
- **"M5's retention".** M5's checker side needs compiled cells on one target, which sexed worlds are not; its runner
  side needs runner cells on worlds, and a claim about records is run on record sets. Done instead: the runner relation
  as built, with record sets in the column of worlds (decision 20).
- **"M5's retention" with one "retention criterion"** filed: as the reading showed (A2), no one criterion on file both
  keeps the right mechanism filled from records and refuses its neighbours; done instead: three criteria, one named by a
  filed rule from a table drawn before any reply, or none (10.2).
- **"M8's parser".** M8's sheet is the first case's, in L3, and its units were cut by hand. Done instead: M8's form and
  quotation rule with an L5 sheet, one reply (and its earlier reply) a sheet, units by rule and a markdown layer
  (section 6).
- **"Proposers asked only to explain".** D012's extended form needs requests; round 1 also names the sorts of record
  that can be asked for (5.2), and round 2 answers and says what was not met (5.4).
- **"Whether it or a relabelling of it appears in anything any source was shown".** Read literally, every part of every
  reader world appears. Done: the literal rule and the per-source rule side by side (11.3, 11.4); words are compared
  through quotations, and relabellings are the world's renaming (11.2).
- **"A second agent re-runs the retention"** is a second implementation by another agent of one model family (10.5).
- **"A new hidden mechanism in M9's lines"** is new against what is on file (3.2), not against what the sealing
  session knew.
- **"Takes in ... tolerance"** is a level on records drawn from a world, not on observations (C010 stays open).

## 19. What must exist before M10 is built that M7, M8 and M9 as specified do not give

- **From M9:** sealing (M9 ruling 7), built here (decisions 2, 5); a claim run in a sexed world, built here (section 7);
  records in a layout for two to four kinds and a census, built here (4.3); `broods.crosses` and `years.which`, in M10's
  own draw function, which must equal `runner_m9`'s at the base design; and, from M9's build, its runner's exact law
  Y(m, f), its binary64 series and its draw as functions M10 can call read-only, under names M9's as-built section
  gives. If `runner_m9` keeps them private, M10 needs them exposed, in a commit of its own with M9's test run after.
  M9's census draw must draw with weights the binary64 shares as its specification says (7.3 depends on it).
- **From M8:** a quoting rule callable on any text with any units (M8's script reads `units.json` and the sheet's four
  texts); where it is not, M10 holds a copy run on M8's cases (6.3); M8 ruling 7's two readings of "found" as named
  outputs. A reader started with no tools, as M8 ruling 1 says, is relied on for the sealing session, the proposers and
  the readers; a continued conversation for round 2 has been tried by the orchestrating session on a two-line exchange.
- **From M6:** nothing new; `guarded_apply.py` already takes the operators module by name.
- **From M7:** nothing; no M10 claim reaches the checker.
- **From M3:** the record change of decision 2.

## 20. What this specification does not settle, and what cuts against it

- **One model family throughout** (the opening paragraph). The sealing session and the proposers share a prior; a
  match between a survivor's part and H's is as well explained by that as by the records.
- **The family was shaped by the bench, and the conditions push towards strong effects** (decision 3). A mechanism
  outside L5 (M9 spec 5.4) cannot be sealed, and a proposer's account outside L5 is read only as far as L5 states it
  (its unquoted units are reported).
- **The records' power and the fill.** On the reading's trial, where numbers were right the census decided nearly
  everything, and where numbers were filled from R1 the census also refused the right mechanism; the criteria of 10.2
  and the table drawn before any reply are what this file does about it, and the table drawn from H says afterwards how
  well. If no criterion clears the rule's margin, M10 reports kept accounts under each and names no survivors.
- **The operators, the request rule and the criterion rule are the build agent's**, an agent that holds the bench's
  answer; `mirror_sex` carries the bench's finding.
- **The first-stater rule rests on quotations.** A reader who quotes loosely moves a part from the reader to the
  proposer, or the other way; the quotation rule is M8's with a markdown layer, the units are by rule, and both readings
  of "found" are run.
- **The record cannot show the seal held**, or that the held-out sets were not read before step 11b. It shows the order
  of events and the commitment; the rest is the procedure's.
- **Nothing here bears on (New).** The appears-in tables are upper bounds that cannot see what any source already
  knew (theory 5; the owner's Decision 6 reads newness "relative to what the LLM already knows").

## 21. The reading's findings and their answers

Under the reader's numbers. "Ruling n" is the orchestrating session's (`stage_2.md`).

| Finding | Answer |
|---|---|
| A1 the normal rule refuses the right world where a count is small; two assertions would fail | Ruling 1: exact binomial and mixture tails at α = 10⁻⁴ (7.3, 7.4); the normal rule only under K3, with a variance floor of 1; refusal rates of every fixture world measured by 2000 sets and filed before any reply (7.5); 14.1's G1 assertion and 11.6's H assertion rewritten as bounds from the measured rate |
| A2 fill with census keeps the right mechanism almost never | Ruling 2: the combination is no longer the criterion; three criteria side by side (K1 as written; K2 filled, census left out; K3 filled with refits carrying the fill's error forward, chosen and reasoned in 10.2); a criterion table drawn on six fixture worlds and their neighbours before any reply; a filed rule names the criterion, or none (10.2); guess 4 revised (14.3) |
| A3 the fill flattens survival within a kind and overwrites quoted start lines | Ruling 2: every line from words is kept, start lines included; unquoted survival is scaled keeping W's within-kind ratios; worlds where that cannot be kept are listed `not_kept` or `not_met` and counted (section 8) |
| A4 two readings of "found" | Ruling 3: the fill and everything after it run under both, side by side (6.3, 8, 10, 11.3); a line from words whose quotation holds no number counted apart (`number_not_in_words`) |
| A5 markdown defeats matching; units unclear | Ruling 4: a markdown layer over M8's rule, M10's own, on both reply and quotation; units rule says what a heading, a list item and a sentence ending in emphasis are; the reading's reply and quotations filed as cases (6.3, 14.1) |
| A6 ids collide; where references resolve | Ruling 5: reader worlds re-filed under prefixed ids (content digest unchanged); accounts, fills and operator outputs resolved against every statement filed so far (6.3) |
| A7 the sheet lost "every block has an id of its own" | Added to the shared language part of the sealing and reader sheets (3.1, 6.1) |
| A8 round-2 replies read without round 1 | Ruling 6: round-2 readers are handed the round-1 reply marked as the earlier message (6.1); quotations from either count; first stater follows (11.3) |
| A9 requests need guesses | Ruling 6: round 1 names the sorts of record (5.2); a filed rule turns a marked passage into a design or `not drawn` with a reason; several sets per proposer; refused draws listed as not met; the reading's three requests are cases (5.3, 14.1) |
| A10 round 2 misdescribes base-design records and is silent on unmet requests | Ruling 6: the round-2 text says in plain words what was kept, or that more of the same sorts were kept, and quotes what could not be kept (5.4) |
| A11 the re-run is the same code | Ruling 7: the second agent is handed 4.2, 7, 8 and 10 and computes every cell with code of its own; the claim is cut to that (10.5) |
| A12 inputs without roles; subsets filed late | Ruling 8: every input of section 13 has a role (decision 2, 12.1); the subsets rule filed at step 0 and expanded before the first cell (10.1) |
| A13 fixture worlds enter the table | Decision 15 limits accounts to prefixed reader worlds, fill outputs and operator outputs; fixtures are filed in scratch records only |
| A14 part-by-part renaming equates other mechanisms | Ruling 9: one renaming for the whole world, kinds never renamed; part-by-part equality dropped (11.2); a case in 14.1 |
| A15 the sealing session could read the container | Ruling 10: it is started with no tools; its reply is the world, captured into the sealed folder by a script (3.1, decision 4) |
| A16 code could change after results | Ruling 11: digests of every file bearing on a cell filed at step 0 and asserted at 11a, 11c and phase C; changes recorded as after a run (decision 26) |
| A17 `same_as_on_file` over years a world lacks | Ruling 10: compared over the years both define; a world on file is not run past its `years` line (3.2) |
| A18 controls on H are one draw, with H's own numbers | Ruling 2: after the opening the criterion table is drawn from H, 400 runs, H filled and each neighbour filled; H's refusal rate drawn by 2000 sets (11.6) |
| A19 (a) neighbourhood keyed by world | The driver maps world statements to accounts `A.<world id>` (10.3) |
| A19 (b) `drawn_by_this_rule` | In the payload only; not an M5 mark (11.6) |
| A19 (c) copy across logs | The copy names `copied_from` with the payload digest, matched on it (12.2) |
| A19 (d) seeds and side | Draws carry `side: "world"`; the `seeds` input is keyed by that side (decision 2, 12.1) |
| A19 (e) family steps' form | Steps in the applier's form with `kind: "blind"` and `args` (9.3) |
| A19 (f) N1 applicable after renaming | The not-applicable case uses H1 (two kinds) (14.1) |
| A19 (g) `runner_cells_of` | The driver builds the plain tables itself (10.1) |
| B1 "can read" is "is handed" | Table of 3.3 says "is handed"; the record's limits name agents with file tools and the held-out sets (opening paragraph, 3.3); T1 to T3 stay in the sealed folder until accounts and code digests are filed (step 11b) |
| B2 the census still decides | 4.4 rewritten with the reading's census figures; K2 leaves it out |
| B3 what the operators carry | 9.2 says what each reaches from the commonest reading; `mirror_sex` named as carrying the bench's finding; survivors through it reported apart |
| B4 what shapes the world | 3.2 and decision 3 say so as the reading found it; the bench-instances overstatement removed |
| B5 X017 and D005 | 5.4 quotes X017's result and gives both of D005's reasons |
| B6 the literal union is degenerate | 11.4 says so as the reading found it |
| B7 values parts | The shown and appears-in tables are of mechanism parts only; values reported beside, with the note (11.1) |
| B8 keyless readers compared before | 6.2 cites X018 and X019; what is new is that no agent holds the answer |
| B9 the `sealed_world` writer | The script that computes the commitment; the sealing session writes the world's statement at the opening (3.3, 12.1, 12.2) |
| B10 the sheet tells the writer of an audience | The sentence is gone (3.1, decision 3) |
| B11 the fill's cost misstated | Section 8's "Against it" and section 20 rewritten from the reading's figures |
| C1 `unresolved_reference` | Corrected (6.3, 6.4) |
| C2 words list applies to templates | Said so (6.1, 13, 14.1) |
| C3 locus has no upper bound on the sheet | "two to four" (3.1) |
| C4 Y's chance unnormalised | Divided by X_t, as the census draws (7.3) |
| C5 what a round-2 reply reads | Its round-1 message, round-1 reply and round-2 message (12.1 item 5) |
| C6 kind order carries how the world was written | Kinds ordered by year-1 share before naming (4.1) |
| C7 statistics counted as independent | 7.2 says one in each group repeats the others; counts are of tests |

No ruling was left unfollowed. Two choices the rulings left to this file are marked: K3's way of carrying the fill
forward (a parametric bootstrap of the fill from the filled world, M = 50) and the rule naming a criterion (least
margin over the fixture worlds above 0.2).

## 22. Dated additions at the build (2026-12-18, step 0)

Written by the M10 build agent at step 0, under the orchestrating session's `stage_3.md`, before the sealing session
exists. Where this section and an earlier one differ, this section governs. Nothing here was changed after any
measurement of 7.5 or 10.2 had run except where it says so.

### 22.1 What M8's and M9's builds showed, and what changed here for it

- **M9's functions.** M10 calls `runner_m9.Law`, `series` and `draw` as M9's section 15 names them, and also two
  helpers M9 keeps private, `_Cat` (an exact categorical draw) and `_year_weights` (the year weights a draw uses: exact
  in year 1, the binary64 shares converted exactly after), read-only, so that M10's draws and laws are those of M9's
  draws by construction. The census draw uses the binary64 shares as weights, as 7.3 assumes. An id with dots is
  accepted in a sexed world. M10's laws are compared with M9's independent law (`indep_law_m9.py`) in the test (22.6).
- **The record's rules as they now are** (`ae9afb9`). A draw of side `world` reads a statement and names its content
  digest. Decision 2 is built against that: a draw may read one `sealed_world` input in place of the statement; it is
  then of side `world`, names the input's commitment as `sealed`, and names no `world`. Also added: a draw whose
  design has no `broods` section need not hold broods (a request may ask for survival or counts alone; M9's rule
  required broods in every record). Committed on its own (`86bee07`); the tests of M3 and M9 were run after the first
  part of the change (63 passed) and again after the second (63 passed).
- **How a no-tools session is recorded.** As M8's fix found: the client adds context the session cannot see, and
  what is sent is the sheet less its final line break. `seal_m10.py check` records `sent_sha256`, `sent_bytes` and
  `sent_note` beside the sheet's sha256; the proposers' and readers' `started_with` files take M8's form.
- **The owner's words.** The opening's "What the owner has said" paragraph gave a paraphrase beside a fragment of the
  owner's words; it now gives the owner's words (ledger, section 8) and names the paraphrase as the orchestrating
  session's reading.

### 22.2 Sizes of the measurements, changed before they ran

The criterion table of 10.2 is drawn with **N = 200 runs** per right mechanism (not 400), and K3 uses **M = 20
refits** (not 50), in the table and in the run. A refit draws only what the fill reads, survival in year 1 and the
year-1 census (`calibrate_m10.REFIT_DESIGN`), at seeds 500001 to 500020, which has the law of those parts of a full
record set but not its random stream; each refit's means and variances are computed in binary64 from the refilled
world's moments and converted exactly to fractions for the normal rule. *Why:* at 400 runs and 50 full refits the
table needed some five hours on the machine as it is loaded today, and the outside arm (22.5) has a deadline today;
at 200 runs a share's 95% interval is at most about ±0.07, which the margin of 0.2 in the rule of 10.2 exceeds.
*Against it:* the intervals are wider than the specification planned, and a fifth of the refits.

The rates of 7.5 are as specified: 2000 record sets a world, seeds 100001 to 102000, for G1, G2, N1, N2, H1, `fen` and
`fen_bykind` with their kinds renamed by the rule of 4.1 (`calibration/rates.json`). H1 is drawn at the base design over
its own three years (the census of the base design counts every year of the world), not "shortened".

**What they gave** (filed at step 0, before the sealing session; `calibration/`, digests in `inputs_m10.json`). Own-claim
refusals in 2000 sets: G1 6, G2 7, N1 11, N2 9, H1 0, `fen` 9, `fen_bykind` 12. The criterion table (200 runs a right
mechanism, every run drawn, 1816 s), r and the worst wrong neighbour's f:

| right | K1 r / f | K2 r / f (neighbour) | K3 r / f (neighbour) |
|---|---|---|---|
| G1 | 0.62 / 0 | 0.965 / 0 | 0.975 / 0 |
| G2 | 0.19 / 0 | 0.955 / 0.005 (bias added) | 0.975 / 0 |
| N1 | 0.865 / 0 | 0.98 / 0.345 (bias added) | 0.925 / 0 |
| N2 | 0.56 / 0 | 0.965 / 0.23 (bias moved) | 0.98 / 0.02 (bias moved) |
| `fen` | 0.45 / 0 | 0.945 / 0.76 (egg in place) | 0.98 / 0.035 (bias moved) |
| `fen_bykind` | 0.43 / 0 | 0.925 / 0.71 (egg in place) | 0.99 / 0.02 (bias moved) |

s(K1) = 0.19, s(K2) = 0.185, s(K3) = 0.925: the rule of 10.2 names **K3** (`calibration/named.json`). K1's least
margin is G2's (its r, 0.19, is low; why was not examined at step 0); K2's is `fen`'s, against the egg factor in the
weight's place, which K2's families (B and S, no census) kept in 76% of runs.

### 22.3 Choices made at the build

- **Code digests in two parts** (ruling 11 asks for them "before the replies are read"). At step 0, in
  `inputs_m10.json`: every file the draws, the claim, the fill, the operators, the units, the request rule, the seal
  and the measurements run (`m10_driver.CODE_FILES_STEP0`). Before the first reply is read (step 6): `parts_m10.py` and
  `m10_driver.py`, whose phase commands are written while the sealing session and the proposers run.
- **Brood rows of the sealed world** are drawn with the crosses listed in the records' kind order (moss first), so the
  order of the rows does not carry the order of the world's `shows` lines (the reasoning of 4.1, C6). At the base
  design a fixture world's draw still has `runner_m9.draw`'s `broods`, `survival` and `years` at the same seed; the sealed world's does up to that
  order, not field for field.
- **The fill** fills start first and weights survival by the filled world's year-1 shares within a kind, which is the
  weighting the claim's S law reads (section 8 said "W's year-1 start shares", which leaves open whether before or
  after the fill).
- **Exact tails.** `fit.binomial` computes the pmf from 0 upward (pmf(0) = (1 − p)^n, then the ratio recurrence), not
  from the mode outward: Decimal's exponent range keeps every term at n up to 10^5, so the order changes no digit
  that matters; the tails are summed from the far end inward as 7.3 says.
- **The request rule** (5.3) is written out as the word lists in `requests_m10.py`'s docstring, filed at step 0: the
  words that make a passage `not_a_sort` are checked first, so "the sex of each young in the broods" is `not_a_sort`
  though it names broods, and "counted" (a verb) does not name the counts sort. The outside arm's sets are named
  `R2_o<n>.<i>` with seeds 2500 + 10n + i.
- **The sealing check's fixtures** are in `fixture_seal_worlds.l5`, apart from the worlds of the measurements
  (`fixture_worlds.l5`). `S_years16` is refused `years_not_17` and `cannot_draw`: a world of 16 years has no year 17, so
  "meeting every condition but the one named" cannot hold for it.
- **The wrong neighbour "an egg factor in its place"** is written by a rule (`calibrate_m10.egg_in_place`): the weight
  lines removed; a factor F (on, off) that a mother carrying `on` always passes and one carrying `off` passes one time in
  five; a young with `on` lives a tenth more often for each unit of the sort the weight favoured. Duplicates of the
  right mechanism or of an earlier neighbour are left out (none were, but N1's and G2's have no weight, so they have
  "a bias added" in place of three of the rules).
- **`capture`** reads the client's JSON output for the token counts and the reply; plain text is taken as the reply
  with the counts `unknown`.

### 22.4 Expectations filed after their code ran

Section 14 asks for expectations filed before the code they check first runs. At step 0 these were not: the seal
check's codes on the fixture worlds; G1's kind order; the rendering of the H1 record (not written by hand first:
`render`'s output was read against 4.3 and filed); H1's year-3 bounds (checked in the test by a second method, the
binomial pmf in exact fractions); the fill's four cases; the operators' outputs. `expected_m10.json` marks each
`_filed_after`. They hold the code to what it did when first run, not to values fixed beforehand. The rewritten
assertions of 14.1 and 11.6 (G1's refusals on 20 sets, H's own refusals) are bounds from rates measured first, as
ruling 1 asks.

### 22.5 The outside arm (ruling of stage 3), and what it can and cannot show

On 2026-12-18 the owner allowed one outside model service, to be used as much as possible while an allowance lasts
(until about 15:00 UTC that day). Under the orchestrating session's ruling on the detail:

- Four further proposers are run by the orchestrating session's own script on that service: the round-1 message
  (`messages/round1.txt`) exactly as the main proposers get it, as the one message, with no system prompt; round 2 as
  the second message of the same conversation, sent with the first message and the reply because the service keeps no
  conversation (the record says so).
- Replies are filed as received under names that keep the arms apart (`replies/po<n>_r<r>.txt`), with
  `replies/started_with_outside.json` of the main arm's form, naming "an outside model service" and no model or
  service name.
- They take the same route: requests by the same rule (sets `R2_o<n>.<i>`), readers started as the main arm's are,
  statements, fill, claim, retention under the criterion named by the rule of 10.2. Everything about them is in tables
  of their own: their accounts enter no table of the main arm, and the survivors M10 names are the main arm's; the
  report says what the outside arm's accounts did under the same criterion.
- **Asserted** about the outside arm: only what the route guarantees: each reply is filed as received with its
  started-with entry; each passage the build agent marks gets the rule's outcome; each reader reply is parsed or
  refused by the same parser; each account's cells are computed by the same code as the main arm's and replayed. **Not
  asserted**: anything about what its proposers state, how its accounts fare, or how they compare with the main arm's.
- **What it can show.** If the service's model is not of the family of the sealing session, a part of the opened
  world that one of its proposers states is not explained by a prior shared with the sealing session in the way the
  opening paragraph names for the main arm. **What it cannot show:** the record cannot show which family the
  service's model is of; its replies are read into L5 by readers of the main family, who can carry that family's
  prior into the statements (the first-stater rule of 11.3 separates what comes from words, which bounds this); four
  proposers give no rate; and its round 2 is a reconstructed conversation, not a continued one.
- If the allowance or the clock does not allow the arm, or part of it, the report says what was run and what was
  not, and M10 is not held for it. Nothing about the order of sealing, filing and opening changes for it.

### 22.6 Not done at step 0

- M10's laws are compared with M9's independent law (`indep_law_m9.py`) at the base design on G1, G2, N1, N2 and H1
  (`test_laws_against_the_independent_law`): B's and S's means and B's variance exactly, Y's shares to 10⁻¹² against
  its Decimal series, each exact tail's mean against its moment (B's at step 0; S's and Y's since audit 18). It was added at step 0, after the rest of the test.
- `parts_m10.py` and the driver's phase commands are written before step 6, and their digests filed then (22.3).
- The first-stater and shown tables (14.1, "First stater and shown") and "Parts and the world's renaming" are tested
  with `parts_m10.py`.

### 22.7 The driver's phase commands, before any reply was read (2026-12-18, stage 4)

Written by the M10 build agent after steps 1 to 5 of the main arm had run and before it read any reply; the digests of
`parts_m10.py` and `m10_driver.py` are in `code_digests_before_replies.json`, committed before the requests of step 6
were marked. A later change to either file is listed by the phase-A record's code-digest source (12.1 item 8) with
`code_changes.json`, which says why.

- **Commands.** `phase-a-statements` (step 11a: 12.1 items 1 to 8), `phase-a-cells` (step 11c: items 1 to 13, the
  record rebuilt from item 1), `phase-c` (step 14), `digests-before-replies`. Each takes `--files <dir>` for the run's
  files (default: the fixture folder), so that the test runs them on a fixture run in a scratch folder; the driver
  imports nothing that reads the sealed folder (it carries its own copy of `seal_m10`'s design renaming and of the
  example world's extraction, asserted by the test).
- **Each arm's tables have the record sets of its own requests**: R1, that arm's R2 sets in order, T1 to T3 (22.5 put
  the outside arm's accounts in tables of their own; its R2 sets are kept out of the main arm's tables too, so that
  nothing the outside arm asked for can change the main arm's survivors).
- **A set the draw refuses** is filed as refused and is not a world of the tables (5.3 lists it as not met).
- **K1 fills nothing**, so its cells are computed once per arm; its `family` input is filed under each reading of
  "found" so that every table has both, and the report lists it under `any`.
- **K3's law is computed for each record set's design.** The refits are drawn once per fill output, at the refit design
  of 22.2 (seeds and design filed as a second `seeds` and `draw_design` input, since a draw reads exactly one of each);
  the reader world is refilled from each with the lines that come from words under that output's reading kept (at
  step 0's table every line was free, the fixture worlds carrying no quotations), and the normal law of each statistic
  is computed under the design of the set the cell is on. Statistics are those of 7.2 for that design; a statistic the
  refills do not give falls back to the account's own moments.
- **A cell is computed from the record alone** (`compute_cell`: the world statement, the draw, and for K3 the reader
  world, its words and the refits' draws), so the replay runs the same function; replay of a refit draw draws again from
  the fill output's statement.
- **A world with every survive and start line from words** has no fill output under that reading (section 8: "or none
  ... under which nothing is replaced"), so it is in no K2 or K3 table; the report's notes list each.
- **Phase C as built** files: the `prior_record` input, each try's `sealed_world` copied with `copied_from`, an `opening`
  per try, the opened world's statement (`sealed_by`) or its refusal, the phase-A draws re-drawn from H and compared
  (a `source` holding the rows), and the controls of 11.6 and the comparison of 11.5 as a `source` holding their
  results. *Not as 12.2 item 6 says:* the controls' own draws, accounts and cells are not filed one by one, only their
  results; H's one-part replacements are listed per survivor part, not run through the table. H's table is drawn at
  22.2's size (200 runs). These are said again in the report.
- **Not built:** 10.3's `accommodation`, and 10.4's comparison of the two readers by state on the record sets (by
  content digest and by mechanism parts is built). Ties among kept accounts and each failing world's operator
  neighbours holding on its failing held-out set are reported.
- **Tested** on a fixture run (`test_phase_a_and_c_on_fixture_files`): the reading's `fen` sealed as a sealing session
  would, its trial reply as p1's and po1's, three passages marked, a round-2 reply, five reader replies (one of them
  `fen` itself, kinds renamed). It asserts that the record loads, the operator outputs precede every cell, each arm's
  cells are its own, every account is by rule, the replay gives `same` for every cell and refit and lists the eight
  sealed draws as not replayed, the readings and orders agree, the filled `fen` is the one account kept under the
  criterion named in each reading, the opening matches, and every phase-A draw of the sealed world is re-drawn the
  same in phase C.

### 22.8 Step 6: the requests of p1 to p4, and what changed in doing it (2026-12-18)

- **The marking.** The build agent first marked each list item under each reply's heading "Records that would help",
  quoted whole with its reasons. Run through `requests_m10.py`, the rule's `not_a_sort` words then read the reasons:
  p1's "More moss × moss broods, parents taken in year 1." was refused because its reasons speak of "the simple one-gene
  recessive model". Section 5.3 has the agent mark "the passages that ask for records", and the reasons ask for none, so
  the marking was replaced, **after its outcomes had been seen**, by the request sentence of each item (its first
  sentence; where that sentence ends with a colon and sub-items follow, the item with its sub-items). That rule is
  written down as `mark_m10.py`, which gives the four markings exactly (asserted), and is what marks the outside
  arm's replies; a reply it cannot mark (no heading naming records with list items under it) is marked by the build
  agent by hand. Each `requests/marked_p<n>.json` keeps the first marking beside the one used.
- **The rule's code changed** (`code_changes.json`, listed again by the phase-A record's code-digest source). Applied to
  the marked sentences, `requests_m10.py` as filed at step 0 missed forms that the 5.3 table covers: "year 5 or 10" and
  "year 15–17" were read as one year where 5.3 says two years named is `two_years`; "years (18 onward)" and "before
  year 1" name years outside 1 to 17 (`year_out_of_range`) and were not read; the ratio "3:1" before "broods" was read
  as one brood a cross; "30 or more" names a number and was read as "more" (24). Only those forms were added; the word
  lists are unchanged, the filed request cases give the same outcomes, and the eight outcomes that changed are listed
  with both values. **What this costs:** under the table as written, every request for broods or survival in later
  years that a proposer gave as a list of examples ("e.g. years 5, 10, 17") is not drawn, so no R2 set has parents or
  marked young from a year after 1; the code as filed at step 0 drew three of them, by misreading the years. The
  orchestrating session may rule otherwise before step 7; the step-0 code is in commit `767bb89`.
- **The outcomes.** p1: R2_1.1 (broods, every cross, 24 a cross, parents of year 1), R2_1.2 (the same); not drawn
  `two_years` (2), `year_out_of_range` (1). p2: R2_2.1 (broods, every cross, 24, year 1), R2_2.2 (counts of 3000 in
  every year); not drawn `two_years` (2). p3: R2_3.1 and R2_3.2 (broods, every cross, 24, year 1); not drawn
  `two_years` (2), `year_out_of_range` (1). p4: R2_4.1 (broods, every cross, 30, year 1), R2_4.2 (broods, every cross,
  24, year 1); not drawn `two_years` (2). No passage named a mother's or a father's kind as 5.3 reads it ("moss × rust"
  names neither side), so every broods set has every cross.

### 22.9 Step 11c: the phase-A cells, and two points the report must carry (2026-12-18, stage 5)

- **What ran.** The phase-A statements were committed at step 11a (`b5b8cfc`, 470 events); T1 to T3 were released
  after that commit (`27befd0`); then `m10_driver.py phase-a-cells` ran with the driver and the parts as filed in
  `code_digests_before_replies.json` (the record is `record/phase_a.log`, 2925 events; the report is
  `report/phase_a.json` and `.txt`). Replay: 2826 events the same, 12 sealed draws listed "sealed, not replayed".
  Under each criterion, readings (i) and (ii) and both orders of `retention.runner_relation` agree in every table.
- **Kept on T1, T2 and T3, main arm.** K1 (`any` only): 25 of 64 (every reader world but
  `P2R2b.selection_total_cost_s_11_20`; no operator output). K2: 18 of 22 under `any`, 18 of 18 under `single`. K3,
  the criterion named by the rule of 10.2: 18 of 22 under `any`, 18 of 18 under `single`. Under K2 and K3 the
  survivors are the same eighteen fills under each reading, and no operator output survives. On R1 alone K1 keeps
  23, K2 (`any`) 18 and K3 (`any`) 16. The outside arm's tables (R1, T1 to T3) are empty: its replies were not filed
  when this ran.
- **No second-round set from a year after 1.** No second-round set has parents or marked young from a year after 1.
  The proposers asked for such sets (each of p1 to p4 asked for broods or survival in later years). The words of the
  rule that refused them are, in 5.3's table, two years named (`two_years`: lists of examples such as "e.g. years 5,
  10, 17", "year 15–17", "year 5 or 10") and a year outside 1 to 17 (`year_out_of_range`: "years (18 onward)",
  "before year 1"). Section 22.8 gives the counts and what the change of the rule's code cost.
- **The outside arm's ordering.** The last sentence of 22.5 ("Nothing about the order of sealing, filing and opening
  changes for it") does not hold for the outside arm's statements. Under the orchestrating session's ruling: the
  outside arm's statements will be filed after T1 to T3 are in the repository; what protects them is that the outside
  proposers and their readers have no access to the repository and that the marking and operators are scripts with
  filed digests. The ordering the main arm has (statements committed before T1 to T3 are released) is not claimed
  for the outside arm.

### 22.10 Fix round 1: the second agent's review, the rulings on it, and what changed (2026-12-18)

The second agent's review (`.superpowers/bridge/m10_build/review.md`) found no wrong cell: its recomputation agreed
with the build on all 1728 cells and the five kept lists. Its points changed what the run shows and what is built. The
orchestrating session ruled on them (`fix_round_1.md` beside it); this section says what was done for each ruling and
corrects the claims of the text above that the review showed wrong. The main arm's phase A had run when this was done.
The outside arm had not, and the opening waits for it.

**The driver changed, and what shows that the main arm's result did not.** Rulings 1, 2, 5, 7 and 8 changed
`m10_driver.py`. The digests filed before the replies stay on file (`code_digests_before_replies.json`) as the record
of what ran phase A for the main arm. The change is listed in `code_changes.json` with that digest, the digest now and
the reason. The changed driver was run once on copies of the filed run's files in a scratch folder (`phase-a-statements`,
then `phase-a-cells`). Its `report/phase_a.json` was compared with the filed one by a script: every cell's verdict keyed
by table, account and record set; each kept list on T1 to T3; the replay's summary. The script asserted them equal:
1728 of 1728 cells, the five kept lists, and replay `{same: 2826, sealed, not replayed: 12}`. The second agent's report
was compared again in that run (1728 cells, 0 differences). The result is filed as
`report/phase_a_changed_driver_comparison.json`, with the driver's digest. `test_filed_phase_a_rebuilds_from_its_record`
(ruling 4) also rebuilds the filed report from the filed record.

**The request rule's version in the record.** Phase A's `request_rule` input is the value filed in `inputs_m10.json`.
Its `summary` is the rule's text at step 0, which is neither the text of the code that made the main arm's requests
(changed at step 6, 22.8) nor that of the code that will make the outside arm's (changed at this round, ruling 9). The
input now keeps that summary, says what it is, and adds `by_arm`. For each arm it gives the version named in that
arm's filed `requests/p<tag>.json`, the code's digest and commit, and the rule's text, read from
`requests/rule_versions.json`: `requests_m10 1` (step 6's code, `e26be164…`) for the main arm, and `requests_m10 2`
(this round's) for the outside arm.

- **Ruling 1 (review A1): phase C.**
  - **Stopping.** `phase-c` now stops with exit 4 before writing anything, when the accepted try's opened world does
    not match its commitment, when it is refused by the parser, when a try's `world.l5` or `salt.txt` is missing (the salt since audit 18; `reply.txt` is
    not read by phase C, and its absence is not a stop), or when any
    phase-A draw of the sealed world re-drawn from it differs from its filed payload. The old log is not removed
    either.
  - **H's own refusals (11.6).** These are checked against the bound. Past it, the report's first lines say so, and
    the command exits 5 after writing everything, without redrawing anything.
  - **H's one-part replacements (12.2 item 6)** are built. For each mechanism part of each survivor that differs from
    H's under the comparison of 11.5, H's lines for that part are replaced by the survivor's (`one_part_replacement`).
    A result that does not parse is listed as not made, with the reason. Each one made is filed as a statement
    (writer `m10_driver one-part replacement`, as script) with its account by rule, and is run through the same draws
    as the table drawn from H.
  - **Filed as counts.** As for the table (22.7), the table's cells are filed as counts in a result source, not one
    by one. A replacement is not counted as a wrong neighbour when the table's f is taken.
  - **Tests.** A false `matches` (a changed opened world: exit 4, no phase-C file touched), a re-drawn set that
    differs (exit 4, no phase-C file written), and a survivor whose weight is on the other parent (a replacement
    made, with its statement and account in the record and its counts in the table).
- **Ruling 2 (A2): the report in section 15's order.** `report/phase_a.txt` now opens with these, in order:
  1. The paragraph "What M10 does not show, first", read from this specification.
  2. The sentence of ruling 5.
  3. The seal tries and their codes.
  4. How each session was started, from the started-with records. This includes a proposer started with no tools
     that wrote tool calls as text in its reply: p2's round-2 reply holds three, and says "I worked them out by hand,
     because my quick script's output didn't display". The reply is filed as received.
  5. The criterion named beside its table, and what the table measured (ruling 6).
  6. The code changed after a run.
  7. Expectations missed.
  8. 22.9's two points.

  Phase C's report opens with the same paragraph, then any missed assertion, then the openings and re-draws.
- **Expectations missed.** 14.3 says the build agent's guesses are filed in `expected_m10.json`. They are not there:
  their filed form is this specification's text of 14.3, committed before any reply. The report checks those the
  record decides:
  - Guess 3 held.
  - Guess 4 missed: K1 keeps 25 reader worlds.
  - Guess 5 missed: no reply's two readers differ in a mechanism part.
  - Guess 6 missed: K2 and K3 each keep 18.
  - Guess 7 missed: the parts shown to no source have first staters `proposer` and `mixed`, and `mixed` is not among
    those the guess names.
  - Guesses 1 and 2 are not computed (they are read in the replies), and guess 8 is phase C's.
- **Ruling 3 (A3)** is in 22.11 below.
- **Ruling 4 (A4).** `test_filed_phase_a_rebuilds_from_its_record`:
  - It loads `record/phase_a.log` against its head.
  - From the record's `runner_cell` events it rebuilds every cell of `report/phase_a.json` and, with M5's relation on
    the record's `subsets` input, every kept list (relations and survivors).
  - It checks the replay's summary against the record's `replay` event, and `seal/commitment.json`'s accepted
    commitment against the record's `sealed_world` input of the accepted try.
  - The reviewer's four unnoticed changes to filed outputs, and a changed filed commitment, are cases that fail it.
- **Ruling 5 (A5).** Beside each kept list the report gives:
  - the kept worlds by distinct content: K1 18 of 25; K2 and K3 14 of 18 under each reading;
  - whether each also holds on every set of its arm on file (R1, its R2 sets, T1 to T3);
  - whether they share one mechanism (each pair compared in both directions since audit 18).

  Under K3 (named), 16 of 18 hold on every set on file; `P4R2a.from_broods` and `P4R2b.brood_carrier_share` (filled)
  fail a set on file outside T. Under K1, 23 of 25 do, and the same two reader worlds do not. The report's first lines
  carry the sentence: every survivor has one mechanism, and the held-out sets do not decide between their values. The
  survivors named are unchanged. Whether evidence on file outside T1 to T3 should enter the kept rule is in section 17
  as a question for the owner.
- **Ruling 6 (A6): what the criterion table measured.**
  - **What its neighbours are.** The table's wrong neighbours (other numbers from the parents, the bias moved, removed
    or added, an egg factor, the sex mirror) are other mechanisms. None is the same mechanism with other numbers, and
    that is the only difference among this run's survivors. So the table measured a power to tell mechanisms apart
    that the run's survivors never needed, and says nothing of telling values apart.
  - **G2's low K1 rate.** I checked the reviewer's account with a script of my own
    (`calibration/sensitivity_m10.py`, output `calibration/sensitivity.json`). For each right world of the table, it
    adds 1/100 to one state's survival and gives the largest change of a kind's census share over 17 years, in
    standard deviations of a count of 1000.
  - **What it found.** G1 at most 0.66, N1 0.52, N2 0.78, `fen` 1.48, `fen_bykind` 1.42; G2 3.89 (XXX) and 2.93
    (XYY). This is what the review reports for G1, G2, N1 and N2. G2's census is several times more sensitive to a
    survival estimate than the others'. K1's stand-in rounds R1's estimates to 1/100, and R1's sampling noise is about
    ±0.013 on 1000 marked (8), so G2 filled that way fails its own census often. That is a property of G2's series, not
    a sign that K1 refuses wrong mechanisms. K1's s of 0.19, just under the 0.2 margin, rests on it.
- **Ruling 7 (A7).** Each K3 cell records the number of refills its law was computed from (`refills_used`). A K3
  cell with fewer than the 20 filed is filed `not applicable` with the reason `refused: refills_short` and the number
  used, and is not computed. This run has no such cell: 480 K3 cells, every one on 20 refills (the report's line
  "K3 refills" and its `refills` field).
- **Ruling 8 (A8, A9).**
  - **No-fill worlds.** Beside each K2 and K3 kept list, the report names the eight worlds with no fill (every number
    in them quoted). They can be kept under K1 only.
  - **What the operators made on this mechanism.**
    - `mirror_sex` made 62 outputs, all duplicates.
    - `drop` made none: no world has a weight or egg line it could drop.
    - `shift` made 124, of which 82 are duplicates, leaving 42 accounts.
  - **Which tables they entered.** K1 38 (every one failing a held-out set: clonal worlds the broods refute); K2 and
    K3 `any` 4 each, failing likewise; none under `single`.
  - **Filing order.** Which account a duplicate content gets depends on the order of filing. The report says so.
- **Ruling 9 (A10)** is in 22.11 below.
- **Ruling 10 (A11).** The end-to-end fixture test runs every driver command through a wrapper that installs
  `sys.addaudithook` on the `open` event before the driver is loaded. It asserts that every path opened is in the
  repository, the interpreter's own folders, or the run's files folder. The allowed scratch is not the whole scratch
  space, which also holds the fixture's sealed folders. A test runs the same wrapper on a script that opens a file
  under `/etc` and sees it refused. The name check (`test_driver_names_no_sealed_folder`) stays beside it. The hook
  sees the driver's own process only: the guarded operator process has its own hook (M6), and phase C's worker
  processes are not watched.
- **Ruling 11 (A12): fixture cases.**
  - **Covered now:**
    - a false `matches` (phase C stops);
    - a re-drawn set that differs (phase C stops);
    - two tries, the first refused (`years_not_17,cannot_draw`), both opened, the second used;
    - a reply `mark_m10.py` cannot mark: exit 3, nothing filed (`mark_m10.py` now takes `--files`);
    - a survivor differing from H in one part.
  - **What a real run can meet that no fixture covers:**
    - in phase C, an opened world refused by L6 (stops, but not tested);
    - an H whose kinds rename otherwise than the fixture's (the driver's copy of the renaming is now compared
      directly with `seal_m10`'s on four designs, ruling 12);
    - refits refused on H's fills;
    - H's own refusals past the bound (exit 5; tested on the fixture run since audit 18);
    - a replacement of `units` or `shows`, which will usually not parse and is listed as not made.
  - **In the outside arm:**
    - replies marked by hand;
    - passages of the forms ruling 9 added (cased, but not met on real replies yet);
    - readers of replies longer, or headed differently, than the main arm's;
    - statements filed after T1 to T3 are in the repository (22.9).
- **Ruling 12 (B1 to B8): corrections to the text above.**
  - **B1.** M10's "Done when" (whether each part of each survivor, or a relabelling of it, appears in anything any
    source was shown) is met only by the per-source column of 11.3 (`shown`). The literal union of 11.4 (`appears`) is
    "itself" for every part row by construction, since every reader's and fill's world, the survivor's own included,
    is among the worlds compared. Neither column measures newness: 11.3's marks every round-1 proposer part "shown to
    no source" by construction, because proposers are shown records and no statement.
  - **B2.** Section 8's "a filled world is never tested on the set it was filled from" should read "never kept on" it:
    cells of fills on R1 are computed, recorded and reported (22.9's "on R1 alone"), and do not enter the kept rule.
  - **B3.** 22.3 and 22.7 say the driver's digests were filed before the first reply was read. In the repository's
    order, the round-1 replies were committed at 06:32:11 (61e0049) and `code_digests_before_replies.json` at 06:46:41
    (2e2e0a5): the orchestrating session ran step 5 before the phase commands were built. So "before the first reply
    is read" rests on the build agent's word, not on the order of commits. `test_driver_digests_before_replies` cannot
    tell when a digest was filed.
  - **B4.** 22.7's "asserted by the test", for the driver's copies of the design renaming and the example world's
    extraction, was true only indirectly (the end-to-end test). `test_design_renaming_copies_agree` now compares them
    directly.
  - **B5.** 22.8's "only those forms were added; the word lists are unchanged" was true, and left the rule short of
    5.3's table in the forms of A10. After ruling 9 (22.11) the rule reads 5.3's table as listed there. It reads
    "<kind> × <kind>" and "<kind> parents" as naming neither side, as the main arm's requests were read.
  - **B6.** 22.9 gives the record as 2925 events. The filed log has 2927: the last two are the second agent's report
    and the comparison (`source` events), added when `phase-a-cells` was run again at step 12 (a10231c).
  - **B7.** Section 8 should carry 22.3's order: start is filled first, and survival is weighted by the filled
    year-1 shares within a kind. The second agent read W's own shares; the two readings give the same cells in this
    run.
  - **B8.** What each proposer was told holds under the rule's reading of "moss × moss" as naming neither side (22.8).
    So p1, who asked for "More moss × moss broods", was told that broods of all four pairings were kept, and its set
    has all four. p3 and p4 (moss × moss and moss × rust) were told the same of theirs.
- **Ruling 13 (C1 to C3).**
  - **C2.** 5.3 keeps "could not be kept" for sets the draw refuses. 5.4's template tells refusals by the rule (such
    as `two_years`) in the same words, and the main arm received them so. 5.3 is read with 5.4: both kinds of request
    not met are told "These could not be kept", and the template is left as the main arm received it so that both
    arms get the same words.
  - **C3.** The test file's header now says which asserted values are regression values (`_filed_after`), which are
    checked by a second method (`h1`), and which were written from this text before the code ran (the request cases).
  - **C1.** The round-2 messages quote refused passages with their markdown (`"**Moss × rust broods … (e.g. year
    15–17).**"`), where 5.4 says the passage's quotation. The messages stay as sent.
- **The reviewer's changed copies that passed unnoticed, and what notices each now:**
  - a cell's verdict, a kept list's member, or the replay count in `report/phase_a.json`: notices it,
    `test_filed_phase_a_rebuilds_from_its_record`;
  - a `runner_cell` verdict in the log: notices it, the same test (the log no longer loads);
  - the commitment in `seal/commitment.json`: notices it, the same test, and `seal_m10 release` refuses it
    (`commitment_differs`);
  - `replay.py`'s draw comparison made always "same": notices it, `test_replay_notices_a_draw_that_differs`;
  - phase C's commitment check made always true: notices it, the end-to-end test (a changed opened world must stop
    phase C);
  - the driver reading a sealed path given on its command line: notices it, the open hook (the sealed folders are
    outside the allowed files folder);
  - the driver reading the environment by `getattr`: noticed only if what it reads leads to a file opened outside the
    allowed folders; reading the environment itself is not watched;
  - the driver changed and its digest refiled: not noticed by any test. The filed digests are in git history, and
    `test_driver_digests_before_replies` now asks that a change be listed in `code_changes.json` with the digest filed
    before the replies. A change listed there with a new digest passes, as it should.

### 22.11 Fix round 1, rulings 3 and 9: the seal script and the request rule (2026-12-18)

- **`seal_m10.py` (ruling 3, A3).**
  - **No default output.** `check`, `draw`, `release` and `open` write only into the folder `--files` names, and
    without it they refuse (`refused <command> no_files_folder`, exit 1, nothing written). The variable `M10_OUT` and
    its default, the fixture folder, are gone. `salt` and `capture` write only into the sealed folder.
  - **`release`** copies only when:
    - `report/phase_a_statements.json` exists;
    - the phase-A record loads and holds that report's head;
    - the record's accepted `sealed_world` commitment is the accepted one in `seal/commitment.json`;
    - the folder's salt and world give it;
    - each T draw names it.
  - **`open`** compares with the commitment filed in `seal/commitment.json` and prints which.
  - **Tests.** `test_seal_commands_refuse_without_a_files_folder` runs the default and sees the refusals, with the
    fixture folder untouched; `test_seal_release_and_open_refuse` covers each refusal.
  - **The main arm's release.** T1 to T3 of the main arm were released (27befd0) under the earlier code, so these
    checks did not stand behind that release.
- **`requests_m10.py`, version `requests_m10 2` (ruling 9, A10).** The rule as now read from 5.3's table:
  - **`not_a_sort` only where 5.3 says so.**
    - A number of years counts only above 17 (10 to 17 years are not refused).
    - Units, genes, alleles and genotypes refuse only when they are being measured: a measuring word before them,
      "what/which units", DNA, or genotyping.
    - Brood sizes other than 10 are `not_a_sort`, where they were read as numbers of broods.
    - Larger or smaller broods, parents chosen otherwise than by kind and year (carriers, heterozygous parents, known
      genotype or parentage), marking parents, and broods of broods are `not_a_sort`.
  - **Sort.** The young of parents of named kinds are broods.
  - **Years.**
    - Ordinal words ("the twelfth year") are read.
    - Number words are read.
    - A range of years names every year of it.
  - **Numbers.** A number after its noun ("30 of them", "30 per cross") is read.
  - **Kinds.** `kind_not_known` is built: a word joined by "×" or "x" that is not among the records' kinds.
  - **Cases.** 21 cases written from 5.3's table are in `expected_m10.json`.
  - **The main arm.** `test_main_arm_requests_unchanged_by_fix_round_1` asserts that each of the main arm's 18 marked
    passages has the same outcome under version 2 as filed under version 1. The main arm's files keep `requests_m10 1`.
  - **The outside arm.** After `mark_m10.py` and `requests_m10.py` have run on its replies and before its draw, the
    build agent reads each marking against its reply and files what it finds (agreed, or marked by hand with both
    kept).

### 22.12 The outside arm's round-1 replies: marking and requests (2026-12-18, stage 6)

- **What was read.** The four replies `replies/po1_r1.txt` to `po4_r1.txt` (filed at 7fd178a) and 5.3, and nothing
  else. The sealed folder was not opened. The outside arm's statements are filed after T1 to T3 are in the
  repository; what protects them is that the outside proposers and their readers have no access to the repository and
  that the marking and operators are scripts with filed digests. The ordering the main arm has is not claimed for this
  arm.
- **Marking.**
  - **o1 to o3, by hand.** `mark_m10.py` exited 3 on each ("not marked: no heading naming records with list items
    under it"). o1's list sits under "What would help check this?", which does not name records. o2 and o3 have a
    heading that names records, but the script takes an all-bold line under it as the first heading (o2: "Controlled
    broods would help most."; o3: the numbered bold items). Each `requests/marked_po<n>.json` says it was marked by
    hand, gives the script's command, exit and text, and keeps to the script's rule otherwise: the first sentence of
    each top-level item under the heading meant, and nothing outside a list.
  - **o4, by the script.** `mark_m10.py` marked 4 passages. The build agent read them against the reply and agreed;
    `marked_po4.json` records that.
  - **Left unmarked, outside a list.** A paragraph on further annual or hatching counts in o1 and in o4.
  - **o3's alternative.** Marking o3 by the bullets under its first numbered item, rather than the three numbered
    items, would have given three brood sets in place of one brood, one survival and one count set. It is kept in
    `marked_po3.json` as `alternative_not_used`.
- **Requests, by `requests_m10 2`.** 14 passages; 9 drawn, 5 not drawn.

  | Proposer | Passages | Drawn | Not drawn |
  |---|---|---|---|
  | o1 | 3 | R2_o1.1 broods, every cross, year 1; R2_o1.2 survival, year 17 | 1: `two_years` (year 10 or 17) |
  | o2 | 4 | R2_o2.1 broods, every cross, year 1; R2_o2.2 counts, years 1 to 17 | 2: `sort_not_decided` (testcrosses), `not_a_sort` (young of known genotype) |
  | o3 | 3 | R2_o3.1 broods, every cross, year 1; R2_o3.2 survival, year 1; R2_o3.3 counts, years 1 to 17 | 0 |
  | o4 | 4 | R2_o4.1 broods, every cross, year 1; R2_o4.2 survival, year 17 | 2: `not_a_sort` (parents of known genotype), `sort_not_decided` (testcrosses) |

- **Where the rule's reading and the replies part.** These are filed, not changed; the rule was not altered after its
  outcomes were seen.
  - **"Testcross(es)"** is not read as naming crosses (`sort_not_decided`), though 5.3 makes a request broods when it
    names crosses.
  - **"A late year"** is not read as "later". o3's "an early and a late year" gave year 1 only.
  - **"Continue the hatching counts"** (o2) means years after 17. The rule has no place for that and drew counts of
    years 1 to 17.
- **Late-year sets.** Two survival sets (R2_o1.2, R2_o4.2) are of year 17. The main arm's second round has no survival
  set; its sets are broods of year-1 parents and one count of years 1 to 17 (R2_2.2).

### 22.13 The outside arm's phase A (2026-12-18, stage 7)

- **Rulings carried.** The request rule stands as it was run on the outside arm (version 2). Its three departures
  (22.12) are filed and not repaired, and o3's marking by its numbered items stands. The report says that the outside
  proposers got less than a person reading them would have given, and names the three cases.
- **Runs.**
  - `m10_driver.py phase-a-statements` and then `phase-a-cells`, with the driver unchanged since fix round 1. The
    statements were committed (52b93e4) before any cell was computed; the cells are in 9692b01.
  - The driver rebuilds the record from every file on hand, so `record/phase_a.log` and `report/phase_a*` now hold
    both arms. The record they replace, the main arm's alone, is at a10231c. The message of 52b93e4 says 2339c46,
    which is wrong.
- **What this arm cannot claim.** Its statements were filed after T1 to T3 were in the repository. What protects
  them is that its proposers and readers had no access to the repository, and that the marking and operators read no
  held-out set. Nothing in 22.5's "not asserted" list is asserted.
- **Results.** The tables of both arms are in `report/phase_a_outside_arm.txt`. For the outside arm:
  - 24 reader worlds. 15 of the 16 readers' replies parsed; po4r2b's block was refused for a second `shows moss`
    line.
  - 8 fills, all of po4's round-1 worlds. po1 to po3's 20 worlds take every number from the reply's words and have
    no fill.
  - 38 operator outputs with accounts.
  - Kept on T1 to T3:
    - K1: 20 of 60;
    - K2 and K3: 4 fills under each reading (two distinct by content);
    - no operator output is kept.
  - The survivors under the criterion named have one mechanism in both arms taken together. It is the main arm's:
    the `shows` lines are the same up to renaming the alleles.
- **What changed in the filed main-arm outputs, and why.**
  - Unchanged: the main arm's cells, relations and kept lists, the same as filed at a10231c (1728 cells).
  - Changed because the outside arm is now on file:
    - the record's head;
    - the counts that sum over both arms: worlds, fills, operator outputs, accounts and duplicates;
    - the replay, now 4248 same and 21 sealed, where it was 2826 and 12. The nine added sealed events are the outside
      arm's R2 draws;
    - the number of reader sessions the report states (32, from the larger `readers/started_with.json`);
    - guess 5, which counts both arms (15 replies with two readers' worlds, none differing; still missed);
    - the re-run comparison.
  - The second agent's re-run covered the main arm only, so the driver now counts 1045 differences. All of them are
    outside-arm cells (1040) and kept lists (5) for which the re-run has no entry; on the main arm there is no
    difference.
  - `report/phase_a_changed_driver_comparison.json` is about the superseded record and is left as filed.
- **Test.** `test_outside_arm_phase_a_kept_apart` checks four things:
  - the main arm's table sizes are as filed;
  - no account of one arm is in the other arm's tables;
  - every re-run difference is an outside-arm entry the re-run lacks;
  - the named criterion's survivors, across both arms, share one mechanism.

  `test_filed_phase_a_rebuilds_from_its_record` now checks the two-arm record.

### 22.14 Phase C, after the opening (2026-12-18, stage 8)

- **Run.**
  - The opening is at 36628a3: try 1, which matched its commitment.
  - `m10_driver.py phase-c` was run from the repository root, with the driver unchanged since fix round 1 and 3
    workers. It exited 0 after 210 s.
  - It wrote `record/phase_c.log` and `.head` (7 events, naming phase A's head, seq 4409) and `report/phase_c.json`
    and `.txt`.
  - The closing report is `report/closing.txt`.
  - While it ran, the kernel killed a process in this session's memory limit. Phase C's table drew all 200 runs and
    exited 0, so the killed process was not one of its own that it lacked. Which process it was is not known.
- **What phase C settles.**
  - **The re-drawn sets.** All 21 phase-A draws of the sealed world, drawn again from the opened world, equal their
    filed payloads: R1, T1 to T3, the main arm's eight R2 sets and the outside arm's nine.
  - **Each survivor against H (11.5).** H has one locus with two forms, one from each parent, one form dominant, and
    the recessive homozygote surviving at 1/2. Every survivor in every table of both arms has every mechanism part of
    H: `units` and `transmit` as H's own, and `shows` under the world's renaming. So no one-part replacement is
    listed or made.
    - The survivors' numbers differ from H's. The main arm's K3 survivors have the recessive's survival at 0.475 to
      0.515 and its starting share at 0.245 to 0.267; none has H's numbers exactly.
    - In the outside arm, 2 of its 4 K3 survivors and 11 of its 20 K1 survivors have H's numbers exactly. This is
      reported under 22.5 and 22.13, not asserted.
  - **The guesses (14.3).**
    - Guess 8's first half is missed: survivors have every part of H.
    - Its second half is not decided: H's sex mirror is H itself, so the table drawn from H has no mirror neighbour.
    - The others are as in phase A: 3 held; 4 to 7 missed; 1 and 2 not computed.
  - **H's own refusals against the bound (11.6).**
    - H's claim is refused on 0 of the 21 sets drawn from it, and the 99.9% bound is 1. The bound comes from H's rate,
      2 refused in 2000 sets.
    - The table drawn from H (200 runs):

      | | K1 | K2 | K3 |
      |---|---|---|---|
      | r | 0.96 | 0.975 | 0.97 |
      | f | 0 | 0.395 | 0 |

      K2's f is from H with a bias added. H's neighbours are `shift_mother`, `shift_father` and `bias_added`; the two
      shifts are kept in no run.
- **Where this specification's wording and the code as run differ.**
  - **11.6 and table A18 say 400 runs.** The table drawn from H uses 22.2's 200 (said at 22.7).
  - **12.2 item 6.** H's controls are filed as counts in a result source, not draw by draw (22.7, 22.10).
  - **11.5 is built only in part.**
    - Built: for each survivor, its parts against H, beside phase A's first-stater and shown rows.
    - Not built: which readers' worlds, kept or not, have each of H's parts, and whether a part appears in the
      example world Z.
  - **Decision 26 says the code digests are asserted in phase C.** The driver does not check them; the test
    `test_code_digests_are_those_filed` does, and passes at this commit.
  - **Section 15 asks phase C's report to open in a set order.** The order is the paragraph, then the seal tries,
    started-with records, criterion, code changes and expectations missed. `report/phase_c.txt` opens with the
    paragraph, then any missed assertion, then the openings, the re-draws and the table (22.10). Guess 8's miss is
    in its last lines. `report/closing.txt` puts the misses first.
  - **The replay of the phase-C log** gives `same` for 1 event, the opened world's statement. The other events are
    inputs, the opening and result sources.
  - **Guess 8's check counts every table of both arms**, where 14.3 says "survivor". Under the criterion named alone
    the outcome is the same.
- **Tests.** `test_filed_phase_c` runs `_check_phase_c_files`, which checks six things:
  - the log against its head;
  - `prior_record` against phase A's head and log digest;
  - the copied `sealed_world` against phase A's;
  - the opening against `seal/commitment.json`;
  - every sealed draw of phase A, drawn again in the test from the opened world and compared;
  - H's claim run in the test on those sets, its count of refusals, and the bound recomputed from the filed rate.

  Three changes each fail it: an opened world with one number changed, H's refusals changed in the report, and a
  phase-A log cut by its last event.

### 22.15 Fix round C: the reading of the outside arm, the opening and phase C (2026-12-18)

The reading is `.superpowers/bridge/m10_build/review_phase_c.md` and the rulings are `fix_round_c.md`, beside it. The
changes are in ae57991. There is one row per point.

| Point | What was done, or why it stands |
|---|---|
| 1. H against Z | 11.5's comparison with Z is built in `closing_m10.py` (below). H is Z with `shows` (dominance) and `survive XX 1`, `survive XY 1` and `years 17` changed. Its `units`, `transmit`, `survive YY 1/2` and start shares are Z's. `report/closing.txt` opens with this and what follows from it (the paragraph is under the table). |
| 2. Tests read no finding | `closing.txt` and `closing.json` are generated from the filed files, and four tests check the findings (below). All eleven of the reader's changed copies are noticed (below). |
| 3. The outside arm's paragraph | It now leads with the parts of H its proposers state, by the first-stater rule, with whether each part was on the sheet. The exact-number comparison is below it, marked as reported and not asserted. The paragraph says those numbers are the proposers' own roundings ("the natural round-value model", po1_r2; q_1 = 0.5 and s about 0.5, po2_r2), and that they are Z's numbers as well as H's. |
| 4. K3 survivors failing a set on file | The report gives them: `P4R2a.from_broods` and `P4R2b.brood_carrier_share` (fills under each reading). Each fails R1 and R2_2.2. |
| 5. The table drawn from H | The report says its neighbours are two worlds in which one parent passes both units (refuted outright by the broods) and one with a bias in transmission. No neighbour has H's mechanism with other numbers, so f = 0 says nothing about telling H's values from near values. The driver labels the shifts "other numbers from the parents"; the report says what they are. |
| 6. The re-run comparison | Changed in `m10_driver.py`'s `report_text` only; `code_changes.json` lists it, chained to fix round 1's entry. It now prints "0 differences among the entries both have; 1045 entries of this run and 0 of the re-run without a counterpart". `report/phase_a.txt` is regenerated from the filed `phase_a.json`, and a test asserts the regeneration. The record and `phase_a.json` are unchanged. The regenerated text also differs from the old one in key order inside three printed dicts, because the filed JSON is key-sorted. `phase_a_outside_arm.txt` is corrected the same way. |
| 7. M9 3.2's x_1 | A dated correction is added in M9's specification after 3.2 item 2: read x_t of the design's year. No code changes. The code already takes the design's year: `draws_m10.py` lines 52 and 81 (`R._year_weights(L, ser, br["parents_year"])` and `sv["year"]`) and `runner_m9.py` lines 247 and 270. `_year_weights` (`runner_m9.py` line 227) is exact for year 1 and gives the binary64 shares read exactly after it. |
| 8. 22.9's line | The closing report gives the second-round sets from a year after 1 by arm: none in the main arm, and R2_o1.2 and R2_o4.2 in the outside arm. |
| 9. The replay line | It says the 21 re-draws are a check made by the driver and the test, not part of the replay. |
| Not sure: first staters | `test_first_staters_from_the_quotations` rebuilds the first stater, what it was shown and where each part appears, from the replies, the readers' replies and their quotations. It does this by running the driver's statements part on a scratch record. For all 133 survivor rows the result equals `phase_a.json`. It uses the driver's own code (`parts_m10.first_stater`), not a second implementation. |
| Not sure: survivors to texts | The driver maps a survivor to its world text by the statement's **event digest** (`row["statement"]`, read with `_world_text_of`), not by the payload's `id`. `closing_m10.py` and the new tests do the same. Stage 7's `test_outside_arm_phase_a_kept_apart` maps by `id`. The two agree here, because each `id` is filed once. |

- **`closing_m10.py`.** It writes `report/closing.json` (every figure) and `report/closing.txt` from:
  - `phase_a.json`, `phase_c.json`, `record/phase_a.log`;
  - the opened world and its reply;
  - `sheets/sealing.txt`'s Z;
  - `requests/*.json`;
  - the outside replies.

  For H it gives each line as Z's line, Z's by content (Z leaves YY's start as the rest, 1/4), or not Z's, with Z's
  line beside. For every survivor of both arms it gives:
  - each mechanism part: equal to H's, and equal to Z's;
  - each survive and start number, with the survivor's states named as H's: equal to H's, Z's, both, or neither;
  - the first stater, from the survivor rows.

  Not built: which readers' worlds that were not kept have each part of H.
- **What the files say on why H is close to Z.** The sealing session's reply (`opened/try1/reply.txt`) is the world
  between two lines of backticks and nothing else, as the sheet asked. It says nothing on why. The report says that,
  notes that Z itself does not meet the sheet's conditions, and goes no further.
- **Tests added.**
  - `test_phase_a_reports_regenerate`.
  - `test_closing_report_regenerates`.
  - `test_first_staters_from_the_quotations`.
  - `test_phase_c_findings_recomputed`, which checks five things against what they rest on:
    - each survivor's parts against H, recomputed from its statement in the phase-A record and the opened world;
    - guess 8, by the test's own count, with `m10_driver.guess_8` on the filed inputs compared with it;
    - the tries, against the phase-C openings and `seal/commitment.json`;
    - the one-part replacements, which must be none because no part differs;
    - the table drawn from H: its neighbours recomputed from H; r, f and f's neighbour derived from its kept counts in
      the driver's neighbour order; and runs 0 to 4 drawn again, each consistent with the filed counts (a count of 0
      means not kept in that run, a count of 200 means kept). **Held only by the filed value:** the kept counts of the
      other 195 runs, and H's refusal rate (2 in 2000), since 2000 sets take about two minutes.
- **The eleven changed copies.** The reader's `mutate_c.py` was run on a worktree of ae57991, one case at a time
  under `ulimit -v 4000000`. The only change to the script was the closing-report case's text, now "(main arm: 1 of
  25)" changed to "3 of 25". After the fix every case is noticed:

  | Changed copy | Noticed by |
  |---|---|
  | `guess_8.first_half_held` true | `test_closing_report_regenerates`, `test_phase_c_findings_recomputed` |
  | K3's r 0.5 | both of those |
  | a survivor's `H_parts.shows` none | `test_phase_c_findings_recomputed` |
  | a member dropped from `survivors_with_every_part_of_H` | `test_phase_c_findings_recomputed` |
  | a count in `closing.txt` | `test_closing_report_regenerates` |
  | a re-draw marked differing | `test_filed_phase_c`, `test_closing_report_regenerates` |
  | `tries.1.matches` false | `test_closing_report_regenerates`, `test_phase_c_findings_recomputed` |
  | `one_part_replacements.runs` 400 | `test_phase_c_findings_recomputed` |
  | the driver's re-draw stop removed | `test_phase_c_stops_on_a_differing_draw_and_runs_one_part_replacements` |
  | the driver's match stop removed | `test_phase_a_and_c_on_fixture_files` |
  | the driver's `guess_8` always "held", digest refiled | `test_phase_c_findings_recomputed` |

- **Standing.** The closing report's numbers (survival 0.475 to 0.515, and so on) are now exact fractions counted by
  `closing_m10.py` and no longer the build agent's counts by hand. Its table figures are `phase_c.json`'s, with the
  limits above.

### 22.16 Audit 18, point by point (2026-12-18)

Audit 18 (`semantics/audit/18_leads_on_the_measured_run_and_the_text/`: `00_index.md`, `leads.jsonl`, `scripts/`)
checked leads on M10 against this file as it stands after the record schema's changes to the driver. The rulings are
`.superpowers/bridge/m10_build/fix_round_audit18.md`. The rule for the round: nothing on file moves a reported value,
and the two logs on file stay byte for byte (their anchors are in `fixtures/record_schema/logs_on_file.json`). The
sentences the rows name are corrected in place, each marked "audit 18, 22.16" or "since audit 18".

**What moved on file: nothing.** The two logs keep their anchored digests, and every report on file is unchanged. Three
code files changed (ruling 2): `fill_m10.py`, `parts_m10.py` and `m10_driver.py`, each listed in `code_changes.json`,
chained to the entry before it. None is the `draws` runner's file, so the filed draws replay as before. `fill_m10.py`
and `m10_driver.py` are data files of the `claim` runner, whose cells were already `other version` to the replay
because the driver had changed since the run. A replay of each filed log, with the runners giving back
the filed payloads (so that only which events' code files are as recorded is in question), gives the same outcomes
before and after this round: phase A `other version` 2768, `same` 1480, `sealed, not replayed` 21; phase C `same` 1. The figures that
the changed code feeds are recomputed by tests to the filed values: the readers' comparisons, `beside_kept` (one
mechanism among them), the survivors' rows, and phase C's parts against H.

| Lead | What it says | What was done |
|---|---|---|
| 1 (reading) | The step-0 `seeds` input does not list the refits', the calibration's or the criterion table's seeds | The code reads "names" as met by a rule that names them. The step-0 input lists R1, T1 to T3, the check's seed 0 and every R2 seed the rule can give, and its `rule` text names the refits', the calibration's and the table's ranges. The refits' seeds are listed in a second input (22.7), and the calibration's draws are not events of the record. 12.1 item 2 now says so. |
| 3 | An empty design is drawn, not refused | **Not changed** (ruling 2's exception). Its digest is the `draws` runner's in every draw event of the filed record, so a changed `draws_m10.py` makes every filed draw that the replay re-runs `other version` to M3's replay (the 880 refit draws; the sealed draws are not replayed), and `test_replay_notices_a_draw_that_differs` then fails. The change was made, that test failed, and the change was reverted. 4.1 now says what the code does. `test_an_empty_design_is_drawn_not_refused` holds that behaviour and that no design on file is empty. |
| 4 (reading) | Bare "population" is sorted as counts | The code reads "over years" as qualifying nothing: "population" alone gives counts over all of the world's years. No filed request turns on it. 5.3's table now says so. |
| 6 | The `words:` value is not kept verbatim | 6.4 now says it is stored stripped, with a trailing comment dropped. `lang_m10.py`'s docstring keeps the old words, because the file's digest is filed. |
| 7, 8 | `number_not_in_words` uses a wider word list and is raised from any quotation | The code and the filed figure (72 lines in 37 worlds) stay. 6.3 now says what the flag as built does and gives the counts under the text's list and under the reading in use, each recomputed by `test_number_not_in_words_under_each_rule` from the filed replies. Under the text's list it is 122 lines in 44 worlds. Under the reading in use it is 72 in 37 under `any` and 69 in 34 under `single`, and with the text's list too, 122 in 44 and 119 in 44. The test also rebuilds the filed flag world by world. The rule for a later run is left to the second pass. |
| 9 | 14.2 lists quotations and unquoted units, which are not filed | 14.2 now says they are computed in the run and are neither filed nor reported. |
| 10 | `run_cell`'s interface | 7.1 now gives `run_cell(p, design, rec, families, normal)`. |
| 11 | `_scale` gives no `not_met` when the free states carry no weight | **Changed** (`fill_m10.py`). There it now gives `not_met`, and the values are unchanged. `test_scale_with_no_weight_on_the_free_states_is_not_met` failed before the change. None of the 44 filed fills takes the path. Section 8 now says so. |
| 12 | `mirror_sex` drops comments | 9.2's table now says that the lines it rebuilds lose their comments, while `shift` keeps a weight line's comment. Comments are not content. |
| 13 | Survivors through `mirror_sex` and `shift` are not reported apart | 9.2 and 14.2 now say what the report gives: per table, the number of kept accounts that are operator outputs, which is 0 in every table on file. |
| 14 | Readings and orders are compared on T1 to T3 only, with a note rather than an assert | 10.1 now says so. `test_phase_a_figures_recomputed` asserts, in all 10 tables, that readings (i) and (ii) give the same state in every set and that both readings and both orders give the same kept set on every row. |
| 15 | The Y-left-out rows are not built | 10.2 now says so in one line. Audit 18's recomputation repeats the filed kept lists (main K1 25, K3 18; outside K1 20, K3 4; `filed_run_checks.py`). |
| 16 | The smallest tail per family and V are not in the report | 10.3 now says they are in the record's `runner_cell` payloads (`statistics`, `spread`). |
| 17 | Readers are not compared by units | 10.4 now says that the comparisons by state and by units are not built. |
| 18 | The re-run is not compared field by field | Step 12's row and 10.5 now say that each cell's verdict and each kept list are compared, which is all the re-run report holds. |
| 19 | The values note is not in the report | 11.1 now says the note is this file's. |
| 20 | `shown` keeps no renaming | 11.3 now says the label only is kept. On file no survivor part has it. |
| 22 | One-part replacements are tried over both arms and every criterion | 11.6 now says so. On file none is made. |
| 24 | A missing `salt.txt` raises instead of stopping | **Changed** (`m10_driver.py`). Phase C stops with exit 4, before any output, when an opened try's `world.l5` or `salt.txt` is missing. `reply.txt` is not read by phase C. `test_phase_c_stops_when_the_salt_is_missing` failed before the change. 22.10 now says so. |
| 25 | `one_mechanism` compares in one direction | **Changed** (`parts_m10.py`, `m10_driver.py`). `compare` now takes the mechanism parts of either world: a part of the second alone is `swapped` when the first's part in the other sex, swapped, equals it, and None otherwise. `one_mechanism` compares each pair both ways. `test_one_mechanism_and_compare_in_both_directions` failed before the change. Every figure on file it feeds recomputes to the filed value. |
| 26 | The draw equals `runner_m9`'s "field for field" | 4.2 and 22.3 now say: `broods`, `survival` and `years`, which the test compares; the record also has `which`. |
| 28, 44 | No test runs the operator branch of `first_stater` | `test_first_stater_and_shown_through_an_operator` covers it, with a hand case (G1 and its `mirror_sex` output) under both readings, through `first_stater`, `shown` and the driver's `shown_to`. The 133 filed rows were already rebuilt. 14.1 now says what is tested; no rows were filed for a fixture record before the code ran. |
| 29 | Two of the 19 earlier sources are parsed | `test_l6_reads_earlier_sources_as_l5` now parses all 19 (block id, content digest, refusal codes) and checks that none has a `claim drawn from` line. |
| 30 | The rates and 10.2's table are not replayed | **Filed and not held.** A world's rate takes about two minutes for 2000 sets, and the table took 1816 s, so neither fits the test's time. 14.1 now says so. |
| 31 | S's and Y's tail means are not checked | `test_laws_against_the_independent_law` now checks them, on the five worlds. |
| 43 | The H1 hand-made records are not run through the cell | `test_h1_hand_made_records_through_the_cell` covers them, under a design of counts only. The year-3 count one above the filed upper bound fails on year 3's two statistics. The bound itself holds. |
| 47, 49, 53 to 56, 62 to 66 | Report figures no test holds | `test_phase_a_figures_recomputed` (below). |
| 52 | The exit-5 path is not tested | `test_phase_c_stops_on_a_differing_draw_and_runs_one_part_replacements` now runs phase C again with the bound set below H's refusals. It checks exit 5, the report's first lines, a report otherwise equal to the run within the bound, and the log written. |
| 61 | The sensitivity figures of 22.2 | Not among this round's rulings: filed and not held. |

**The report figures (ruling 5).** `_phase_a_figures` runs the driver's statements part again on a scratch record from
the filed files and reads the cells back from the filed record's `runner_cell` events. Over them it runs M5's relation
with the driver's own `relations`. It then compares every figure of `report/phase_a.json` that rests on more than
the cells:

- the relation rows on every subset;
- the survivors;
- `beside` (ties, neighbours, the readers compared);
- `beside_kept`;
- `operators_on_this_run`;
- the second agent's re-run compared again with the record's cells;
- the refills;
- section 15's first lines, except `code_changed`, which names the code now;
- the statements' summary, except `code`, `log` and `head`.

Statement event digests are read as the statement's kind and id, because the scratch record's earlier events differ
from the filed record's. `test_phase_a_figures_recomputed` runs it on the filed files and asserts the figures that
section 22 quotes:

- on R1 alone, 23, 18 and 16 (47);
- 1728 main-arm cells, with no main-arm difference from the re-run (49);
- p2_r2's three tool calls and its sentence (53);
- guess 5's 15 replies and 43 pairs, none differing (54);
- guess 7's staters, `mixed` and `proposer`, 97 and 230 parts over every survivor row of both arms (55);
- distinct contents 18 of 25 and 14 of 18 (56);
- 8 and 20 no-fill worlds (62);
- main-arm `mirror_sex` 62 made, all duplicates; `shift` 124 made, 82 duplicates (63, 65);
- `drop` none, and no operator source with a weight or egg-pass line (64);
- operator outputs per table, 38, 4 and 4, every one failing a held-out set, and none under `single` (66).

**Held only by the filed text:** lead 66's reason ("clonal worlds the broods refute"); its counts are held. Audit 18's `unnoticed_changes.py` was run with its checks extended by
`_phase_a_figures` (its control and its six changed copies). The control (a report cell flipped) is noticed by
`_check_phase_a_files`, as before. Every one of the six changed copies is noticed by the new check, and none was
noticed before.

**Leads that are history** (36 to 41, 45, 46, 48, 50, 51, 60, 67 and 68: figures of the reading, of past runs or of
past changes) are filed and not held, as audit 18 says. The text leads (32 to 35) are the owner's. The leads that do
not stand are not answered.

**Tests.** `test_m10.py` has 55 tests (eight added in this round), and `test_record_schema.py` is unchanged.
