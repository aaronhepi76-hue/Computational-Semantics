---
title: "Constructor bridge 14: specification of milestone M10, a measured run on a sealed problem (a hidden mechanism written by a session that then takes no part, records drawn from it, proposers asked to explain them, their replies read into statements, varied, retained, and the survivors' parts set against what every source was shown and, at the end, against the opened mechanism)"
created: 2026-12-17
status: draft
method: "LLM-assisted. Written by the agent that builds M10, before any M10 code, from M10's text and the rules for every milestone in 02_milestones.md, the parts of 03_evidence_from_build_sessions.md M10 cites (X005, X006, X015 to X021 in sections 3 and 4, section 7), sections 4, 5 and 9 of 01_bridge_theory.md, the owner questions and decisions M10 cites (Q005, D005, D012, read in the build sessions' workspace and quoted, not copied), the M9 specification (13) with its reading and the rulings on it, the M8 specification (12) with its reading and the rulings on it, the M6 specification (09: sections 1, 7 to 12 and as built), the M5 specification (08: section 5 and as built), the M3 record as built (06), src/fable_constructor/ (record.py, replay.py, retention.py, variation.py, applier.py), tests/fable_constructor/fixtures/m6/guarded_apply.py, and X005's gen.py, mech.py, README.md and L0_notation.txt (read; X005's hidden/ folder, records files, prompts and replies were not opened). The writer of this file does not know the mechanism M10 will measure: it does not exist yet, and the procedure below keeps it from this writer until the survivors are filed. No code of M10 exists; nothing was run for this file. Nothing here is approved; it changes nothing in the canonical text, the kernel, the harness tests, the files of M1 to M9 or the other files of the proposal."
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
layer: semantics (specification for a proposal; see ADR-0005)
---

# Constructor bridge 14: specification of M10

**What M10 does not show, first.** M10 is one run on one sealed problem. The session that writes the hidden
mechanism, the proposers, the readers and every agent that builds or checks the run are of one model family, so a
proposer that states a part of the hidden mechanism may share a prior with the session that wrote it rather than
have found it in the records; nothing in M10 can tell those apart. The lines the hidden mechanism is written in
(M9's L5) were chosen by agents who knew the bench's mechanism and its rivals (M9 spec, section 13), and the
session that writes it is handed those lines, so the family the measurement ranges over was shaped by holders of
the bench's answer. Whether a part of a survivor appears in anything a source was shown is an upper bound on
newness, not (New) (theory, section 5): it cannot see what a proposer already knew, and the proposers are shown
records and no statement, so every part they state passes that check by construction. Retention is a test at a
stated tolerance on finite records: a kept account is one the records do not refute at that tolerance, not one they
confirm; the controls run on the opened mechanism (section 11.6) say which of its parts the records can tell from
their neighbours, and on the bench the records did not force the parts the key scored (C027). Survivors made by the
fill script were fitted to the first records and are tested only on records nobody was shown; survivors made by
operators were made by rules chosen by an agent that holds the bench's answer. Nothing compiles to the checker, so
\(\operatorname{Pres}\) is not computed. The record shows what each event read and that no statement of the hidden
mechanism was filed before the opening; it cannot show that nobody read the sealed file: that rests on the
procedure of section 3.3. Every world is a conjecture and unadmitted, and nothing here is evidence about any
natural process. The report opens with this paragraph. [Marr:A]

M10 runs the constructor on a problem whose answer no agent of the run holds: a fresh session writes a world in
L5 and takes no part after; scripts draw records from it without showing it; four proposers are asked what lies
behind the records, in two rounds; two readers per reply read each reply into L5 worlds by M8's method; every
parsed world becomes an account by rule; a stated fill rule and a stated family of operators vary the worlds; M5's
runner relation, over record sets in place of worlds, retains them; the survivors are filed with, for each part,
whether it or a relabelling of it appears in anything a source was shown; a second agent re-runs the retention;
only then is the mechanism opened and the survivors' parts set against its parts. "M10" is the milestone's text in
`02_milestones.md`; "theory" is `01_bridge_theory.md`; "evidence" is `03_evidence_from_build_sessions.md`; "M3 as
built" is file 06 and "M5 spec", "M6 spec", "M8 spec", "M9 spec" are files 08, 09, 12 and 13 of this folder; "M8
ruling n" and "M9 ruling n" are the orchestrating session's rulings in `.superpowers/bridge/m8_build/stage_2.md`
and `.superpowers/bridge/m9_build/stage_2.md`; "the generator" is X005's `gen.py` with `mech.py`. The language with
M10's account line is called **L6**. Where M10's text and this specification differ, this file governs and says why
(section 18).

**What the owner has said that bears on M10.** The answers recorded in the M2 spec's opening sections apply: no
world is admitted from a filed measurement ("If that functionality is missing, don't add it. Just leave as is"),
and a world a model writes is a conjecture ("If so, that's fine"); the records drawn here are a world's, not
observations. On variation, reading (B) "sounds closer", and no reading is fixed by an event (M6 spec, section
9.3), so no directed operator is built. On writing for a model reader (the brief of this build): wording that
sounds like an authority draws early agreement; forms to fill draw effort into filling them; asking for
generalisation draws confabulation; a hint of a grader or an answer sheet draws searching for it; naming what a
reader should stay away from tells it what is there. The owner's instruction for this run is to build through to
the last milestone without stopping to consult, leaving files 01 to 03 as they stand. On Q005 the owner has not
answered; theory 9 item 9 takes, by default, "a proposer shown its earlier write-up and the world's answers to
records it asked for, once (Q005, in D012's extended form; D005 is weakened)", and this file is written under that
default.

Each decision says what is decided and why. A choice on a point theory section 9 leaves to the owner is marked
**(the specification's own)** and listed in section 17.

## 1. Where things are

**Decision 1.** Stage 2 builds, after M8 and M9 are built:

| File | What |
|---|---|
| `tests/fable_constructor/fixtures/m10/inputs_m10.json` | every value of section 13 (the "Takes in" of M10 and the other inputs filed before the sealing session starts), each with its writer |
| `tests/fable_constructor/fixtures/m10/sheets/sealing.txt` | the sealing sheet, exactly the text of section 3.1 |
| `tests/fable_constructor/fixtures/m10/sheets/round1.txt`, `round2.txt` | the proposers' messages of sections 5.2 and 5.4, with the one place-holder `{records}` |
| `tests/fable_constructor/fixtures/m10/sheets/reader.txt` | the reader sheet of section 6.1, with the place-holders `{kinds}` and `{text}` |
| `tests/fable_constructor/fixtures/m10/seal_m10.py` | the only code that reads the sealed folder: `salt`, `check`, `draw`, `open` (section 3) |
| `tests/fable_constructor/fixtures/m10/lang_m10.py` | the reader of L6: an `account` block whose claim line is `claim drawn from ...` is read here; every other block goes to `lang_m9` as M9 routes blocks to `lang_m6` (M9 ruling 4) |
| `tests/fable_constructor/fixtures/m10/draws_m10.py` | draws for the designs of section 4.1 (equal to `runner_m9`'s at the base design) and the rendering of section 4.3 |
| `tests/fable_constructor/fixtures/m10/claim_m10.py` | the runner of the `drawn from` claim (section 7): each statistic's mean and variance from the account world's exact law, and the cell |
| `tests/fable_constructor/fixtures/m10/fill_m10.py` | the fill rule (section 8) |
| `tests/fable_constructor/fixtures/m10/operators_m10.py` | the blind operators on sexed worlds (section 9.2), applied in M6's guarded process as built |
| `tests/fable_constructor/fixtures/m10/parts_m10.py` | parts, relabellings, first staters and the appears-in rules (section 11) |
| `tests/fable_constructor/fixtures/m10/units_m10.py` | a reply's units by rule, and quotations matched by M8's rule (section 6.3) |
| `tests/fable_constructor/fixtures/m10/m10_driver.py` | phase A (everything before the opening) and phase C (after it): files, runs, retains, compares, replays, writes the report |
| `tests/fable_constructor/fixtures/m10/fixture_worlds.l5` | worlds written by the M10 build agent for the tests of section 14.1 (seal-check cases, operator, fill and parts cases), filed before the code that reads them first runs |
| `tests/fable_constructor/fixtures/m10/expected_m10.json` | every expectation of section 14 with its source, and the guesses of 14.3, filed and committed before any M10 code runs and before the sealing session is started |
| `tests/fable_constructor/fixtures/m10/start_sessions.txt` | what the orchestrating session does, in words (section 2) |
| `tests/fable_constructor/fixtures/m10/seal/`, `draws/`, `records/`, `replies/`, `requests/`, `readers/`, `rerun/`, `opened/`, `report/` | what the steps of section 2 file, each by the step that names it |
| `src/fable_constructor/seal.py` | case-free: the commitment and its check (section 3.3) |
| `src/fable_constructor/fit.py` | case-free: the outcome of a table of statistics (observed, mean, variance) under a factor z, compared exactly (section 7.4) |
| `tests/fable_constructor/test_m10.py` | the test: everything of 14.1 runs always; the parts that read replies or the opened world are skipped, saying so, until their files are on file |

`seal.py` and `fit.py` import nothing from the package but `record`; neither knows a language or a case (M3 B1).
Everything that reads L5 or L6 is fixture code, as M9's runner and M8's quoting script are.

**Decision 2: a change to M3's record**, in its own commit before M10's code, with the tests of M2 to M9 run
after it. `record.py` gains the kind `opening`; the input roles `sealed_world`, `seal_check`, `kind_names`,
`retention_criterion`, `series_treatment`, `rounds`, `fill_rule`, `survivors` and `prior_record`; and these rules:
(a) a `draw` may read one `sealed_world` input in place of the one world statement or `generator_parameters` input
M9's rule allows, and then names `sealed` (the commitment) in its payload and no `world`; (b) an `opening` reads
exactly one `sealed_world` input, its writer is a machine, and its payload holds `salt`, `file_sha256`,
`commitment` and `matches`; (c) a statement whose payload has `sealed_by` (the digest of a `sealed_world` input)
reads an `opening` of that input; (d) a `seal_check` input reads exactly one `sealed_world` input. `replay.py`
lists a draw that reads a `sealed_world` input as `sealed, not replayed` until the record holds an opening of that
input. *Why:* the record refuses an unknown kind or role (M2 spec, section 3.2); a commitment, a check that learns
nothing, and an opening are not statements, and filing the hidden world as a statement before the opening would
put it where anyone who reads the log reads it (M9's reading, B8; M9 ruling 7). M9 added `draw` the same way. The
commit stages `record.py` and `replay.py` by name after checking that their diff is this change alone.

## 2. The run, step by step

| Step | Who | Handed | Files, and where |
|---|---|---|---|
| 0 | the M10 build agent (stage 2, part 1) | this specification, the code and files of M2 to M9 | the files of decision 1 but the replies; `inputs_m10.json` and `expected_m10.json` committed before any M10 code runs; then the code, the test, the manifest entries; commits; hand-back |
| 1 | the orchestrating session | `start_sessions.txt` | a new folder outside the repository, named in no file of the repository and no brief (the **sealed folder**); `seal_m10.py salt <folder>` writes 32 random bytes there (`salt.txt`, hex) and prints nothing |
| 2 | the **sealing session**: a fresh agent started in the sealed folder with file tools, no other tools, no settings or instruction files of this repository, an empty system prompt and `sheets/sealing.txt` as its one message (section 3.1) | the sealing sheet only | `world.l5` in the sealed folder; its reply and the client's raw output also go there, unread |
| 3 | a script: `seal_m10.py check <folder>`, run by the orchestrating session | the sealed folder | prints only the codes of section 3.2 and the commitment; writes `seal/commitment.json` (commitment, codes, try number, the sealing sheet's sha256, what the session was started with, its token counts read by the script from the raw output; no model name) |
| 3a | if refused: steps 1 to 3 again, in a new sealed folder, with a new fresh session and the same sheet; at most three tries | as above | each try's folder kept; each try's codes in `seal/commitment.json`; after three refusals M10 stops, and that is its result (section 3.4) |
| 4 | a script: `seal_m10.py draw <folder> R1 T1 T2 T3` | the sealed folder, `inputs_m10.json` | `draws/<set>.json` (the draw payloads: the record with the kinds renamed by rule, the seed, the design's digest, the commitment; no state, no world line); `records/R1.txt` (R1 rendered, section 4.3) |
| 5 | four **proposers**, each a fresh agent started as M8's readers are (M8 ruling 1: an empty folder outside the repository, no tools of any kind, no connected servers, no settings or instruction files, an empty system prompt) | `sheets/round1.txt` with `records/R1.txt` in place of `{records}`, the one message; one turn | `replies/p<n>_r1.txt` (the reply exactly as received) and `replies/started_with.json` (per proposer: time started, how, tokens in and out, whether it was started more than once and why, how the conversation can be resumed; no model name) |
| 6 | the M10 build agent | the four round-1 replies, section 5.3 | `requests/p<n>.json`: each request the reply makes, quoted, and whether and how the design of section 4.1 states it (section 5.3); committed before step 7 |
| 7 | a script: `seal_m10.py draw <folder> R2_1 R2_2 R2_3 R2_4` | the sealed folder, `requests/` | `draws/R2_<n>.json`, `records/R2_<n>.txt` |
| 8 | the four proposers again: each conversation of step 5 resumed with `sheets/round2.txt`, `records/R2_<n>.txt` in place of `{records}`, as its second message; one turn | its own conversation and that message | `replies/p<n>_r2.txt`; `started_with.json` extended (resumed or not, section 5.4) |
| 9 | the orchestrating session runs `m10_driver.py sheets` | the eight replies | `readers/sheets/p<n>_r<r>.txt`: the reader sheet with the reply in place of `{text}` and the renamed kinds in place of `{kinds}`; `readers/units/p<n>_r<r>.json` (section 6.3) |
| 10 | sixteen **readers**, two a reply, each a fresh agent started as the proposers are | one reader sheet, the one message; one turn | `readers/p<n>_r<r>_<a|b>.txt`; `readers/started_with.json` |
| 11 | the M10 build agent (stage 2, part 2) runs `m10_driver.py phase-a` | everything filed so far; never the sealed folder (the driver takes no path to it, asserted) | the phase-A record; `report/phase_a.json` and `.txt`: statements, accounts, fills, operator outputs, cells, M5's tables, the survivors, their parts and the appears-in table (sections 6 to 11.4); the `survivors` input filed in the record; committed |
| 12 | a **second agent** started by the orchestrating session, with file tools in this repository, handed section 10 of this file, the phase-A record and the fixtures; not the sealed folder's path | as said | `rerun/report.json`: the cells and M5's rows recomputed by its own run of the driver's retention from the filed statements, draws and inputs; the driver files it as a `source` and compares it field by field; committed |
| 13 | the orchestrating session runs `seal_m10.py open <folder>` for each try's folder | the sealed folders | `opened/try<k>/world.l5`, `salt.txt` and the sealing session's reply text (not the client's raw output, which carries a model name); prints whether each commitment matches; committed |
| 14 | the M10 build agent (stage 2, part 3) runs `m10_driver.py phase-c` | everything | the phase-C record (section 12.2); `report/phase_c.json` and `.txt`: the opening, the hidden world, the draws replayed from it, its controls (section 11.6), the comparison of section 11.5; the as-built section of this file; the whole test folder once |

The orchestrating session hands back between steps where an agent must be started (after 0, 3, 5, 8, 10, 11, 12 and
13). *Why this order:* every input M10 "takes in" is filed and committed before the sealing session exists
(section 13), so nothing about the hidden world can shape them; the survivors and the re-run of the retention are
committed before the opening, so nothing about the hidden world can shape them either; and the agents that read
replies and write requests (the build agent in steps 6 and 11) do not know the hidden world.

## 3. The hidden mechanism

### 3.1 The sealing sheet, in full

The text between the two lines `=====` is `sheets/sealing.txt`. The test asserts the file is this text, UTF-8,
ending in one newline, and contains none of the words of section 13, row "words". [Marr:A]

=====
In this folder, write a file named world.l5 that holds one world, written in the language described below, and
nothing else. The world is of your own choosing. It will be kept apart, and records drawn from it will be shown to
others. When the file is written, reply with the one word: done.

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
one word of letters, digits and underscores. There is one statement to a line. A # starts a comment, which is not
part of the statement. A number is a whole number or a fraction (3, 9/10), never written with a decimal point. A
block with a line the language does not read is set aside whole; nothing in it is filled in from anywhere else.

A world describes a population followed year by year. Each year's young hatch; some live to breed; the adults pair
at random, a mother with a father, to give the next year's young. Every individual is female or male with even
chances, whatever else it carries. Each individual carries a fixed number of units, each of one of a few sorts,
which cannot be seen, and it may carry one factor that only a mother passes on, in her egg. What an individual
carries is its state; what can be seen of it is its kind, which it has from hatching for life.

  sexes female male                  the two sexes, as above; one line, written so
  heredity copying                   units are passed on as copies; one line, written so
  locus <name>: <units>              the sorts of unit, at least two, each named by one letter, as in  locus U: X Y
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
choosing" and told only that the world "will be kept apart, and records drawn from it will be shown to others". It
is not handed M9's worlds, the generator, X005's records, the bench's history or anything of this repository, and
it is not told that anyone will try to find the world or that anything will be compared with it. **(The
specification's own.)** *Why:* M10's "a new hidden mechanism in M9's lines"; the owner's remarks (a hint of an
answer sheet draws searching; naming what to stay away from tells it what is there), applied to the writer as to
the readers; the conditions are stated so that a world that would be refused can be avoided without trying it.
*Against it:* the language lists weights, unequal numbers and an egg factor as lines, and a writer handed a list
tends to use it; the example's shape (two units, one from each parent) may be copied or avoided. Neither is
measured; both are reported (the parts of the hidden world that appear in the example, section 11.5).

**Decision 4 (the sealing session).** A fresh agent, started by the orchestrating session in the sealed folder,
with file tools (the brief: "a fresh agent with file tools in a folder of its own"), and as M8's readers are in all
else: no other tools, no connected servers, no settings or instruction files of this repository, an empty system
prompt, the sheet as its one message. Its raw output is written into the sealed folder by the command that starts
it, so the orchestrating session does not see the reply. It is not resumed, asked anything or started again for
this world: it "then takes no part". *Why file tools:* the world is to be kept as a file the orchestrating session
need not read; a reply holding the world would put it in the orchestrating session's view.

### 3.2 What makes a world acceptable, and who checks it

`seal_m10.py check <folder>` reads `world.l5` and prints one line: `accepted <commitment>` or `refused <codes>
<commitment>`, codes in this order, and nothing else. **(The conditions are the specification's own.)**

| Code | The world is refused when |
|---|---|
| `no_file` | the folder holds no `world.l5` |
| `not_one_world` | the file's blocks, comments removed, are not exactly one `world` block |
| `not_sexed` | the block has no `sexes` line (it would be read by L2 to L4) |
| `not_parsed` | `lang_m9` refuses the block (its codes are not printed) |
| `years_not_17` | the `years` line is not 17 |
| `kinds_out_of_range` | it has fewer than two or more than four kinds |
| `kind_too_rare` | some kind's share of the young hatched in year 1 is below 1/20 |
| `cannot_draw` | a draw of the base design (section 4.1) at the seed `check` uses (0, filed) is refused (`no_parent`, `no_hatchling`), or the series ends before year 17 |
| `no_change` | no kind's share at hatching differs between years 1 and 17 by 1/20 or more |
| `same_as_on_file` | its visible law equals that of a world on file, up to a renaming of kinds: for some bijection of its kinds onto the other world's, every kind's share at hatching in years 1 to 17 is within 1e-12, every cross's distribution of young's kinds with parents of year 1 is within 1e-12, and every kind's mean survival in year 1 is within 1e-12. The worlds on file: M9's G1, G2, N1, N2, H1, C1 to C4, and the example world Z of the sheets |

Checks stop at the first code of the first four rows (nothing later can be read); of the other six, every one that applies is reported.
The orchestrating session reads that line and nothing else of the folder. *Why these conditions:* the first six
make a world the run can draw from and render (2 to 4 kinds fit the record's layout and keep the crosses at 4 to 16);
`kind_too_rare` keeps every cross's broods drawable and every kind present in the records; `no_change` keeps a
yearly series that has something to explain (M10 measures explanation of records, and a flat series is a weaker
problem, not a different one); `same_as_on_file` keeps the problem new against everything the agents of this
repository wrote in these lines, the bench generator's instances included through G1 and G2. *What it learns:* the
orchestrating session learns that the world meets the conditions, which the sheet states anyway, and on a refusal
which ones it did not meet.

### 3.3 Where the world is kept, who can read it, and how the record shows it

**Decision 5.** The world stays in the sealed folder, outside the repository, whose path the orchestrating session
gives to `seal_m10.py` on its command line and writes in no file and no brief. Who can read it at each step:

| Step | Can read the sealed folder |
|---|---|
| 2 | the sealing session (it writes it), then no one: it ends |
| 3, 4, 7 | the process `seal_m10.py check` or `draw`, started by the orchestrating session, which prints only what section 3.2 and 4.2 say |
| 5, 8, 10 | no one: proposers and readers have no tools |
| 6, 11, 12 | no one: the build agent and the second agent are given no path; `m10_driver.py` takes none (the test asserts that its code names no environment variable and no argument for a sealed folder, and reads no file outside the repository and the test's scratch directory) |
| 13 on | everyone, through `opened/` |

**The commitment.** `seal.commitment(salt, world_bytes)` is the sha256, in hex, of the salt's 32 bytes followed by
the file's bytes. `check` prints it; `draw` writes it into every draw payload; `open` recomputes it from the files
and prints whether it matches. The salt keeps anyone who reads the record from recovering a small world by trying
candidates against the commitment. *How the record shows it* (section 12): a `sealed_world` input (writer the
sealing session, value the commitment and the sheet's sha256) is filed before any draw; a `seal_check` input
(writer `seal_m10 check`) reads it; every draw of a sealed set reads it and names the commitment, not a world; no
statement with `sealed_by` exists before the `opening` event, which every such statement reads; and the `survivors`
input and the second agent's re-run have seqs below the opening (phase A ends before phase C begins, section 12).
*What the record cannot show:* that no agent opened the folder out of band. That rests on the procedure above, on
the folder being named nowhere, and on the agents that read replies having no path to it; the report says so in its
first lines.

### 3.4 Tries

**Decision 6.** If `check` refuses, the orchestrating session starts a new sealing session with the same sheet in a
new sealed folder (new salt), up to three tries in all. No refusal's codes are passed to a later session. Every
try's commitment and codes are filed; every try's folder is opened at step 13, and the refused worlds are filed as
statements and reported (what the sealing sessions wrote, and which conditions they missed). If all three are
refused, M10 stops after step 3 and reports that as its result. *Why not tell the next session the codes:* it would
make the session's world a reply to a check, which the sheet does not ask for; the conditions are on the sheet.

### 3.5 When the world is opened

**Decision 7.** At step 13, after the `survivors` input is filed (step 11) and the second agent's re-run is filed
and compared (step 12), both committed. *Why:* M10's "Done when" reads the survivors and their parts against what
sources were shown (needs no opening) and a re-run of the retention (needs none either); the comparison with the
opened mechanism comes after both, so neither can be shaped by it.

## 4. The records

### 4.1 Designs, seeds, names

A design is M9's `draw_design` (M9 spec, section 3.1) with two optional keys added, read only by `draws_m10.py`:
`broods.crosses`, a list `[mother_kind, father_kind, broods]` used in place of every ordered pair with `per_cross`
broods; and `years.which`, a list of years used in place of 1 to n. A design may leave out any of its three sections
but not all.

| Set | Design | Seed | Shown to |
|---|---|---|---|
| R1 | the **base design**: `{"broods": {"per_cross": 8, "young": 10, "parents_year": 1}, "survival": {"marked": 1000, "year": 1}, "years": {"form": "census", "counted": 1000}}` | 1001 | every proposer, in round 1 and (in its conversation) round 2; no reader |
| R2_n | the design of `requests/p<n>.json` (section 5.3), or the base design where the request names nothing a design states | 2000 + n | proposer n in round 2 |
| T1, T2, T3 | the base design | 3001, 3002, 3003 | no one |

**Kind names.** The records name the hidden world's kinds by rule, not by the names the sealing session wrote: the
i-th kind in the order of its `shows` lines is named the i-th of `moss`, `rust`, `chalk`, `flint`. **The creature**
is "the fen hoppers of the east pools" (singular "fen hopper"). Both are **(the specification's own)**. *Why rename:*
a writer's kind names may describe the mechanism (a kind called `carrier`); renaming by a filed rule loses nothing
the records hold and is undone exactly at the opening. *Why these words:* colours and stones that name no state, and
none of the kind names of X005's records, M9's worlds or the sheets' example.

### 4.2 How a draw is made

`draws_m10.draw(content, design, seed)` follows M9's section 3.2 exactly (one `random.Random(seed)`, every random
number `Fraction(rng.random())`, exact categorical draws, the fixed order of broods, survival, census), with
`broods.crosses` taken in its listed order and `years.which` in its listed order; refusals `no_parent` and
`no_hatchling` as M9's, and a census year after the series ends refused as `series_ended`. At the base design its
record equals `runner_m9`'s draw at the same seed, field for field (asserted on fixture worlds, 14.1). Kinds are
renamed by the rule of 4.1 after the draw. `seal_m10.py draw` prints, per set, `drawn <set>` or `refused <set>
<code>`, and nothing else.

### 4.3 How records are rendered, in full

`draws_m10.render(record, design, kinds, creature)` writes the text below (M9 spec 3.5's layout, M9 ruling 6
keeping the generator's own layout to its design, so M10 writes its own, which follows the generator's words where
they fit). `<k>` is the number of kinds in words (two, three, four); `<young>` the brood size in words up to ten;
column widths as the generator's (kind names right-aligned in 7 characters for the counts; `{km:<8} {kf:<8}`). A
section the design leaves out is not written, and the sections are numbered in the order written.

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

With `years.which` the third section's first line reads "counted at hatching in years <list>". The test asserts the
rendering of a filed record payload against a filed text written by hand before `render` first runs (14.1).

### 4.4 The yearly series **(the specification's own**, M10's "treatment of the yearly-series term")

**Decision 8.** The yearly series is shown and tested as a **census**: each year, 1000 young drawn at hatching and
counted by kind, so the years carry sampling noise as the broods and survival do. In the claim (section 7) each
year's count of each kind is a statistic of its own, held to the same rule as every other; no statistic is summed
into a total with others, so no one term can carry most of a score. Retention is also reported with the yearly
statistics left out (section 10.3), as a second criterion beside the filed one, so that how much the years decide is
read off. *Why:* the bench's years were noise-free expected values to three decimals, "far more informative than any
real census" (X005 README), and about 99% of every bench total (evidence, section 3, X020); X006's broods alone did
not separate the best replies from the hidden mechanism and the yearly series did (evidence, section 4). M9 built
the census form for this choice (M9 spec, decision 13). *Against it:* a census of 1000 a year still carries most of
the records' power over the series (M9 reading, A2: every control but the mirror was decided by the series), and K is
this file's number.

## 5. The proposers

### 5.1 How many, how started

**Decision 9.** Four proposers, each started as M8's readers are (step 5). Each has two rounds (decision 10). No
proposer sees another's reply, a reading of a reply, a verdict, a cell or any number derived from its reply. *Why
four:* X005 ran four copies; the cost of each (one message of about 3,000 tokens of records, one reply) is small, and
the readers double it; more proposers widen the pool without changing what one run can show. Two or four are equally
one anecdote on a difference between proposers; four give more parts for the appears-in table.

### 5.2 Round 1, in full

`sheets/round1.txt` is the text between the lines `=====`, with `{records}` replaced by `records/R1.txt` without its
last newline. The same text goes to all four.

=====
These are records kept on the fen hoppers of the east pools.

{records}

What lies behind these records? Say what you think is going on.

If other records could be kept that would help, say which.
=====

*Why so short:* M10: "proposers asked only to explain". The sheet names no checking, score, answer, number of
explanations, ranking or form (X005's own rules for its prompts, README), and no language: handing L5 would hand the
lines the hidden world is written in, a menu that "writes the answer in" (theory 4.1). The last sentence is what lets
round 2 be the world's answer to what the proposer asked for (D012's extended form); it asks for nothing to be
filled. *Against it:* "what lies behind" invites a mechanism rather than a description; that is what M10 measures.

### 5.3 Requests

**Decision 11.** After round 1 the M10 build agent reads each reply and files `requests/p<n>.json`: every passage
that asks for records, quoted exactly; for each, whether the design of 4.1 states it and the design part it gives.
What a design states: broods of named pairings of kinds (any number up to 80 a pairing; 8 where none is named), with
parents taken from the adults of a named year 1 to 17 (1 where none is named); survival of young of each kind
hatched in a named year (1000 marked where no number is named, at most 10000); counts of young at hatching in named
years (1000 a year where no number is named, at most 10000). Anything else (parents chosen otherwise than by kind and
year, pedigrees, broods of broods, marking parents, measuring units, different sizes of brood, more years than 17,
experiments on the population) is filed as not stated by a design. R2_n's design is the union of the stated parts;
if a reply asks for nothing a design states, R2_n is the base design. The file is committed before step 7. *Why the
build agent:* it does not know the hidden world, so its reading of a request cannot be steered by it; it is recorded
as the writer (theory 4.3: anyone may propose an input), and the quotation shows what each design part came from.
*Against it:* the agent holds the bench's answer and wrote the design language, so what counts as stated is its; the
most informative requests (crosses of known parentage) are the ones a design cannot state.

### 5.4 Round 2, in full

**Decision 10 (rounds) (the specification's own**, theory 9 item 9 by default). Each proposer has two rounds. Round 2
is the **second message of the same conversation**: the orchestrating session resumes the round-1 conversation and
sends `sheets/round2.txt` with `{records}` replaced by `records/R2_<n>.txt`:

=====
Since then, these records were kept:

{records}

What lies behind the records now? Say what you think is going on.
=====

Between rounds a proposer is shown only this: its own round-1 reply is already in its conversation, and the new
records are the world's answer to what it asked for, or more records of the same design where it asked for nothing a
design states. It is shown no verdict, score, reading of its reply, other proposer's words, or word about how its
explanation fared. *Why resumed:* the proposer is then shown its own earlier write-up as its own, which a fresh agent
told "you wrote" would not be. If the client cannot resume a conversation started as step 5 starts it, the
orchestrating session starts a fresh agent the same way with one message: the round-1 text, then the line
`Your answer then was:`, the round-1 reply, then the round-2 text; `started_with.json` records which was done. *Why
two rounds and no more:* the default of theory 9 item 9 ("once"); D012's extended form, the one kind of hand-back X017
found worth a round; D005's control was "weakened" (D012) because its measure was not forced by the records (C027),
so a no-new-information arm is not run here.

## 6. From replies to statements

### 6.1 The reader sheet, in full

`sheets/reader.txt` is the text between the lines `=====`; `m10_driver.py sheets` writes one per reply with
`{kinds}` replaced by the four or fewer renamed kinds joined by ", " and `{text}` by the reply exactly as filed. The
language part is the sealing sheet's, word for word.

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

**Decision 12 (what the reader is handed).** M8's form (M8 spec, section 2.2: words, the language in the sheet's own
words, quotations, each reading its own block, fences), with L5's sexed-world lines in place of L3's, the kinds and
the 17 years (which a reader needs to write `shows` and `years` lines and which the reply's words may not all give),
and one reply as the one text. It is not handed the records: a reader handed the records would fit numbers itself and
become a proposer (M8: the parser "fills no gap"; a number with no quotation shows where it was filled, M8 decision
6). It is not asked for accounts: every world is an account by rule (decision 15), and asking for the claim line in
every block would be a form. The words of section 13, row "words", are absent (asserted).

### 6.2 Readers

**Decision 13.** Two readers a reply (M8: "two readers' replies"), sixteen in all, started as the proposers are. A
reader's writer is `{name: "M10 reader <p><r><a|b>, a fresh agent started by the orchestrating session with one
reader sheet", as: "model"}`, acceptor `null`, boundary `inside_beta` stated by the M10 build agent (M8 decision 12).
*Why two:* no agent of the run holds the answer, so here, for the first time, two keyless readers of one text can be
compared (theory 4.2). There is no answer holder's reading to set beside them (the sealing session wrote a world,
not a reading of the replies), so theory 4.2's test (two keyless parsers differing by more than a parser and the
answer holder) cannot be completed; the readers' differences are reported (section 10.4), not asserted.

### 6.3 Statements text, resolution, units, quotations

- **Statements text:** M8 decision 7 (between fences, else the whole reply).
- **Parse and resolution:** `lang_m10.parse`, resolved within each reader's reply alone (M8 decision 13). Ids are
  prefixed `P<n>R<r><a|b>.` (`P2R1a.W1`).
- **Units:** a reply's units, fixed by rule before any reader runs, written to `readers/units/p<n>_r<r>.json` by
  `units_m10.py`: the reply is cut into lines; a line inside a fence, a line of a table (beginning with `|`) and a
  list item are each one unit; other lines are cut after `.`, `?` or `!` followed by a space and an upper-case
  letter, and at `; `; empty units are dropped. Ids are `U1`, `U2`, ... in order. **(The specification's own.)** *Why:*
  M8's units were cut by hand before the replies existed (M8 decision 8); M10's texts do not exist when the rule is
  filed, so the rule is mechanical.
- **Quotations:** M8 decision 9, as M8 ruling 7 amended it (the quotations of `parse` followed by `resolve`; a
  quotation found only outside the text listed apart; both readings of "found" side by side), with the one text being
  the reply. M8's quoting script is called with the reply and its units if it takes them as arguments; otherwise
  `units_m10.py` holds a copy of its matching rule, run on M8's quoting cases (M8 spec 6.3) to show it gives M8's
  results. A line **comes from words** when it carries a quotation found in the reply.
- **Refusals** are filed as M8 files them, each marked as the block's own or following from a named refused block
  (M8 ruling 3).

### 6.4 The account line (L6) and accounts by rule

**Decision 14 (the claim).** L6 is L5 with one account form:

```
account <id> <name words>
  claim drawn from <world id>
  words: <words>                  (optional, kept verbatim)
end
```

`claim drawn from W` says: the records were drawn from world W. It names a sexed world of the same source (refused
`not_a_sexed_world` otherwise; `undefined_reference` as M2's rule). An account has exactly one claim line here
(`second_line` otherwise) and no other L2 to L4 line (`unknown_line`). Parsed content: `{claims: [{kind: "drawn",
world: <reference>}], words}`. A block with a `claim drawn` line goes to L6's reader; every other block to `lang_m9`
unchanged, and no source filed before M10 has such a line (asserted, as M9's 8.1).

**Decision 15 (an account for every world).** For every world statement of phase A that parses as a sexed world (a
reader's world, a fill output, an operator output that is not a duplicate), the driver files one account statement
`A.<world id>`, text `account A.<world id> drawn from <world id>` / `  claim drawn from <world id>` / `end`, parsed by
`lang_m10` as one more source, writer `{name: "m10 accounts by rule", as: "script"}`, reading the world statement.
*Why:* a proposer's explanation of records is the claim that the records came from the mechanism it describes; the
world is the mechanism and the account is that claim (theory 4.1: "a world is a runnable mechanism; an account ...
states claims"). Asking a reader to write the same line under every world would be a form (decision 12).

## 7. The claim and how it is run against records

### 7.1 What a cell is

**Decision 16.** A cell is one account on one **record set** (R1, R2_1 to R2_4, T1 to T3): the record set stands
where a world stands in M5's runner relation. `claim_m10.run_cell(world_content, design, record)` returns `holds`,
`fails` or `not applicable` with a reason, and the statistics. It reads the world's lines and the record set's design
and record; it never reads the sealed world. *Why:* M9 runs no claim in a sexed world (M9 spec 2.6) and gives no way
to set an account against records (M9 ruling 7); M10's records are drawn, not run, so the claim is a statement about
data, decided by the law the account's world gives the data.

### 7.2 The statistics

For a record set with design D and an account world W (its content, with every state's exact law from M9's runner):

- **B (broods):** for each cross (km, kf) in the record and each kind k of W: the number of young of kind k over that
  cross's broods.
- **S (survival):** for each kind k: the number of marked young that lived to breed.
- **Y (census):** for each counted year t and kind k: the number of young of kind k among those counted.
- **V (brood spread):** for each cross and kind, the sample variance of the per-brood counts; reported, and not part
  of the claim (its spread needs simulation, and the claim's rule is exact).

### 7.3 Mean and variance under W, exactly

With x_t W's state shares at hatching in year t (M9's binary64 series, each value converted exactly to a fraction),
A_t(s) ∝ x_t(s)·surv(s) the adults, Y(m, f) W's exact young's distribution (M9 spec 2.4), and p_k(m, f) = Σ_{s of kind
k} Y(m, f)(s):

- **B:** a brood's mother m is drawn from A_t restricted to km and normalised, its father f from A_t restricted to kf,
  its `young` young independently with p = p_k(m, f). Per brood, mean young·E[p] and variance young·E[p(1 − p)] +
  young²·Var(p), E and Var over (m, f); over the cross's broods, both times the number of broods.
- **S:** marked young of kind k are drawn from x_t restricted to k; each lives with its state's chance; the count is
  binomial with marked trials and chance s̄_k = Σ_{s of k} x_t(s)·surv(s) / Σ_{s of k} x_t(s).
- **Y:** binomial with `counted` trials and chance y_t(k) = Σ_{s of k} x_t(s).

All in fractions. *Why from the law:* a tolerance filed first and computed from the account's own world, not from
the draws it judges (M9 spec 6.3's reason); and it needs no seed.

### 7.4 The outcome **(the tolerance; the specification's own**, theory 9 item 12)

**Decision 17.** A statistic with observed value o, mean μ and variance v under W **holds** when (o − μ)² ≤ z²·v, with
**z = 4**, computed exactly in fractions (`fit.outcome`). Where v = 0 the statistic holds only if o = μ: a count W
cannot give is a decisive failure, marked `decisive`. The cell **holds** when every B, S and Y statistic holds, and
**fails** otherwise. It also **fails**, decisively, when W cannot give the record at all: a cross whose mother's or
father's kind has no adult in W in the parents' year, marked young of a kind W does not hatch in that year, or a
counted year after W's series ends. *Why 4:* as M9's (M9 spec 6.3): a mismatch by chance about 6·10⁻⁵ per statistic
by the normal approximation; a base-design record of three kinds has 27 B, 3 S and 51 Y statistics, about 0.5% in all
for a world that is the hidden world (more where counts are small and binomial tails are heavier; the opened world's
own cells measure it, section 11.6). *Against it:* one record set of the base design is weak on broods (a cross's 80
young give a tolerance of about ±18 young), so a cell that holds on broods says little; the families are reported
apart.

### 7.5 Not applicable

**Decision 18.** A cell is **not applicable** when W's kinds are not the record's kinds (as sets of names; reason
`kinds_differ`), or W's `years` line is shorter than the record needs (`years_short`), or W is not a sexed world
(`not_sexed`). Otherwise it holds or fails. *Why:* a world whose kinds are other than the ones counted says nothing
about these counts; theory 9 item 11's two readings then apply (section 10).

### 7.6 Worked by hand, filed before `claim_m10` first runs

On M9's world H1 (one unit, from the mother only; `shows kx: X`, `shows ky: Y`; survive X 1/2, Y 1; start X 1/2;
years 3) with the base design shortened to 3 years:

- S: kx, mean 500, variance 250; ky, mean 1000, variance 0 (a record with 999 surviving ky fails decisively).
- B: (kx mother, ky father): every young is kx (the mother's one unit): kx mean 80, variance 0; ky mean 0, variance 0.
- Y: kx in years 1, 2, 3: means 1000 times x = 1/2, 1/3, 1/5 (in binary64, converted exactly), variances
  1000·x(1 − x): 250, 2000/9, 160; with z = 4, a year-3 kx count holds from 150 to 250 (since (o − 200)² ≤ 2560 gives
  |o − 200| ≤ 50.596...), and 251 fails.

## 8. The fill rule **(the specification's own)**

**Decision 19.** `fill_m10.fill(world_text, lines_from_words, R1)` makes, from a reader's parsed world W whose kinds
are R1's, one output `<W id>.fill`, or none if nothing is replaced:

- every `survive` line that does not come from words (6.3) gets, as its chance, its state's kind's survival in R1:
  survivors over marked, exact;
- if any `start` line does not come from words, every start line is replaced: each kind's total is R1's year-1 count
  of that kind over the number counted; within a kind the states keep W's own shares in proportion (the unstated last
  state's share being 1 minus the others), or, where W gives the kind's states no share, share it equally; all start
  lines are written out.

The output is a statement written by `{name: "fill_m10", as: "script"}`, reading the world statement, the `fill_rule`
input and R1's draw, with payload `filled: [the lines replaced]`. *Why:* a world needs numbers the proposer's words
do not give, and a reader fills them with no quotation (M8 decision 6); a test at the census's power then fails a world
on a guessed start before its mechanism is tested at all. Survival and start are what the records give most directly;
lines that come from the proposer's words are kept. *Against it:* the fill is accommodation by construction: a filled
world is fitted to R1, so its cells on R1 are no test and are reported apart; it is retained only on T1 to T3, which no
one was shown (section 10.2). Its estimates carry R1's own noise, so a filled world that is the hidden world fails on
a T set more often than the 0.5% of 7.4 (the opened world filled from R1 measures it, 11.6). The fill reads records,
not verdicts: it is neither blind nor directed in M6's sense, and is recorded as a script, not an operator.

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
| `mirror_sex` | the world with `mother` and `father` swapped in its `transmit` and `weight` lines, tag `.mirror_sex` (X021's mirror of a role) | none; an output equal to its source by content is filed as a duplicate |
| `drop` | for each `weight` line, the world without it, tag `.drop_weight_<sex>_<unit>`; for each key of its `egg-pass` lines, the world without that key's lines, tag `.drop_eggpass_<key>` (`/` written `_`) | an output the parser refuses is filed as a refusal with every code |
| `shift` | the world with one unit moved from father to mother (a + 1, b − 1), tag `.shift_mother`, and from mother to father, tag `.shift_father`, each where the result is at least 0 | as `drop` (a weight line left in a sex that now passes nothing is `weight_not_used`) |

Each reads only the text and the arguments the family states. `operators_m10.py` passes `variation.static_check`
with the default allowed imports. **(The operators are the specification's own.)** *Why these:* `mirror` is the
operator with the best record on the bench (X020's 9.7; X021); `drop` is M6's test of an idle part (theory 4.4: "no
idle part"); `shift` proposes a changed number from a stated rule, as M6's `span` proposes a changed span. *Not built:*
crossing two worlds. M6's applier hands an operator one source text and the family's arguments, so a cross of two
worlds would need the applier changed or a source that holds both; and X020's crossing of stated parts "found nothing
near that the translator had not joined" (evidence, section 3). *Against them:* the operators were chosen by an agent
that holds the bench's answer, and `shift` moves towards the bench's off-menu part (unequal numbers, X005); a survivor
reached only through `shift` is reported apart.

### 9.3 The family, filed before any reply

The `operator_family` input of section 13 is a rule: `{name: "M10-ops", steps: [[mirror_sex, sources], [drop,
sources], [shift, sources]], sources: "every sexed world of a reader's reply that parses, and every fill output, in
filing order", small_edits: [mirror_sex, drop, shift]}`. After the fill outputs are filed, the driver files a second
`operator_family` input, reading the first and the source statements, with the sources named by id; the guarded
process applies that one, and `variation.record_check` is run against its digest. One application each; operators
are not applied to one another's outputs (M6 decision 7: "One application only"). A directed operator is neither
declared nor requested.

## 10. Retention

### 10.1 The table

**Decision 20.** M5's `retention.runner_relation`, as built, on one plain table: accounts, every account statement of
phase A (decision 15), in filing order; "worlds", the record sets `R1, R2_1, R2_2, R2_3, R2_4, T1, T2, T3`; one cell
per account and record set, claim `drawn from <world>`; verdicts `holds`, `fails`, `not applicable` (which M5 reads;
no cell is `unevaluable`); marks: none in phase A (section 11.6 names the one mark of phase C). Subsets: each record set
alone; `{T1, T2, T3}`; `{R1, T1, T2, T3}`; all eight. Both readings of theory 9 item 11 and both orders are computed,
as M5 computes them. With one claim an account, readings (i) and (ii) give the same state in every record set, and
the two orders give the same kept set; the driver asserts both and reports any difference as a fault.

No checker relation: nothing compiles (a sexed world is not a parameter edit of one target; theory S-1; M9 spec 2.6),
so \(\operatorname{Pres}\) and M5's checker side are not run.

### 10.2 The retention criterion **(the specification's own)**

**Decision 21.** An account is a **survivor** when it is `kept` on `{T1, T2, T3}`: its claim holds on each of the
three record sets no one was shown. *Why:* records a proposer or the fill was shown cannot test what was fitted to
them (C032: the bench's redraw criterion was devised after the results it sorts; the fill fits R1 by construction);
three sets each tested apart give three chances to refute a wrong world, and the false failure of the right world on
any of them is measured on the opened world (11.6). *Against it:* three sets of the base design have modest power on
broods; a test pooled over the three would be stronger, and this file chose sets apart so that M5's subsets read them.

### 10.3 Reported beside it

The rows on `{R1}`, on each R2_n, on `{R1, T1, T2, T3}` and on all eight; the same rows with **Y left out** (B and S
only), so that how much the census decides is read off (decision 8); per account and record set, per family B, S, Y,
the number of statistics outside, the largest (o − μ)²/(z²·v), and the decisive count; V beside. **Ties** among the
survivors (`variation.tie_groups` over their states on the eight sets: the survivors the records cannot tell apart).
**Neighbourhoods and accommodation:** for each reader world and fill output that fails on a T set, `neighbourhood`
over the operators and `accommodation` with that record set as contrary: whether a one-edit variant holds where its
source failed and on the rest.

### 10.4 The readers compared

For each reply, M8's comparisons (M8 decision 21) adapted: worlds by content digest; by parts (section 11.1, as
themselves and up to relabelling); by state on the eight record sets; and the units each reader quotes. Reported, not
asserted.

### 10.5 The second agent's re-run

**Decision 22.** At step 12 a second agent, handed section 10 of this file, the phase-A record and the fixtures (not
the sealed folder's path), re-runs every cell from the filed world statements, designs and draw payloads, and M5's rows
and the survivors from those cells, by its own run of `claim_m10` and `retention.py`, and writes `rerun/report.json`.
The driver files it as a `source` (writer the second agent, as model) and compares it field by field with the phase-A
cells and rows; a difference is reported, not resolved. M3's `replay` of phase A also re-parses every statement and
re-runs every cell (draws of sealed sets are listed `sealed, not replayed`). *Why both:* M10's "a second agent re-runs
the retention" (the milestones' rule: "a second agent re-runs the test"); replay checks the code against itself, the
re-run checks the run against a second runner of the same specification.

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

### 11.2 Relabellings

A part's **relabelling** is its value under a renaming of unit sorts, of F's states (and F's name), of kinds, or, for
`transmit` and `weight`, a swap of mother and father. Each part has a canonical form per group of renamings (the least
canonical JSON over the group, by brute force: at most 4! of each), and two parts are **the same up to relabelling**
when their canonical forms are equal. Reported apart: equal as itself; equal by a renaming of units, F's states or
kinds only; equal only with mother and father swapped (the mirror, which the bench's record treats as an operator, not
a recoding). Kind names are compared after the rule of 4.1 is applied to the hidden world (`moss` for its first kind,
...), so "as itself" means as the records name it. **(The specification's own**, spec 03 §5.3's \(\equiv_\ell\) not
being built; theory 5.)

### 11.3 The first stater of a part, and what it was shown

**Decision 24.** For each part of each survivor, its **first stater** is found by following the survivor back:

- an operator output: if its source has the part as itself, follow the source; else the operator is the first
  stater (`mirror_sex` of a transmit or weight part; `shift` of a transmit part; `drop` of a weight or egg part);
- a fill output: for `survive` and `start` where lines were replaced, the fill script; else follow the reader world;
- a reader world: if every line the part is made of comes from words of the reply (6.3), the proposer of that reply,
  in that round; if a round-2 part also appears, as itself or relabelled, in a world of either reader of the same
  proposer's round-1 reply whose lines come from words, the round-1 proposer; if no line comes from words, the reader;
  if some do, both, reported as mixed.

What each source was shown: the sealing session, the sealing sheet; a round-1 proposer, the round-1 message; a round-2
proposer, that and its round-1 reply and the round-2 message; a reader, its sheet (with the reply); an operator, its
source statement; the fill script, its source statement and R1. A part **was shown to its first stater** when it, or a
relabelling of it, is a part of a world in what that stater was shown: the example world Z (sealing sheet, reader
sheet); for a round-2 proposer, the worlds read from its round-1 reply by lines that come from words; for an operator,
its source; for the fill, the values R1 gives (a filled survival is R1's survivors over marked). Records hold no other
part. Each survivor part gets one of: **shown as itself**, **shown as a relabelling** (which), **shown to no source
before its first stater stated it**.

### 11.4 "Appears in anything any source was shown"

**Decision 25.** M10's phrase is computed as its words say, beside 11.3: a part appears in anything any source was
shown when it or a relabelling of it is a part of the example world Z, of any world statement shown to an operator
(any source of an operator output), or of any reader world whose lines making it come from words of a reply (every
reply was shown to its readers; a round-1 reply was shown to its proposer in round 2). Records and sheets hold no other
part. *Why both:* read literally, every part a proposer put into words appears in what its readers were shown, so the
union rule marks nearly every part that came from a proposer as appearing; the question the theory asks (section 5:
"no source stated a part absent from everything it had been shown") is per source, which 11.3 answers. Both are
upper bounds on newness, not (New): neither sees what a source already knew, and a round-1 proposer was shown no world,
so every part it states is "shown to no source" by construction.

### 11.5 The comparison with the opened mechanism

After the opening (phase C), for each part of the hidden world H: which survivors have it, as itself, up to a renaming,
or only with the sexes swapped; which readers' worlds (survivors or not) have it, and from whose words; which proposer
first stated it, in which round; and whether it appears in what the sealing session was shown (the example world Z).
For each survivor: which of its mechanism parts are H's. **What this does not show:** that a proposer found a part (it
may share the sealing session's prior); that the records force a part (11.6 answers that, for H's neighbours only);
that a survivor without H's part is wrong (the records may not tell them apart); and anything about (New).

### 11.6 Controls on the opened world

In phase C, run as accounts on the eight record sets, reported and, where marked, asserted:

- **H itself.** Asserted: H holds on every record set it was drawn for (R1, R2_1 to R2_4, T1 to T3), with the chance of a
  failure by chance computed from H's law and reported (about 0.5% a set by 7.4); a failure is reported and nothing is
  redrawn. Its cells carry the mark `drawn_by_this_rule`: the records were drawn by the rule the claim is checked
  under (theory 4.6's "a runner claim read off how the runner computes the world", by analogy); the mark changes no
  relation.
- **H filled from R1** (section 8, every survive and start line treated as not from words): reported; it measures how
  often the fill rule fails the right mechanism on T.
- **H's one-edit neighbours:** `mirror_sex`, `drop` and `shift` applied to H in the guarded process, and `transmit`
  values and weights the parts of H's survivors carry where they differ from H's (each as H with that one part
  replaced, a statement written by the driver, `script`): reported, per neighbour, whether it is kept on T. These say
  which of H's parts the records can tell from a stated alternative (as M9's C1 to C4 did for G1), and so how far a
  survivor's having or lacking a part of H is forced by the records.

### 11.7 The survivors on file

At the end of phase A the driver files the `survivors` input (writer `{name: "m10 retention", as: "script"}`, reading
the cells): the survivors' account and world statements, each with its lineage, its parts, the first stater and the
shown/appears-in rows of 11.3 and 11.4, under the filed criterion; the survivors under the Y-left-out criterion beside.
The phase-A report holds the same; both are committed at step 11, before the opening.

## 12. The record

### 12.1 Phase A (one log, rebuilt from the fixtures by each run of the driver, as M8's is)

1. `source` events: the four sheets, `fixture_worlds.l5` (refused and parsed blocks are filed as M9 files them), the
   example world Z read from the sheet text.
2. `input` events, writer the M10 build agent (`model`, `inside_beta` stated by it), acceptor `null`, all before the
   `sealed_world` input: `draw_design` (base design), `seeds`, `kind_names`, `summaries` (the statistic families of
   7.2), `tolerance` (z = 4, the rule of 7.4; M4's role, reused with this value, as M9 reused it), `retention_criterion`
   (10.2), `series_treatment` (4.4), `rounds` (5.4), `fill_rule` (8), `operator_family` (the rule, 9.3), and `runner`
   inputs for `draws_m10.py`, `claim_m10.py`, `runner_m9.py` and their data files (sha256).
3. `sealed_world` inputs, one a try (writer the sealing session of that try, as model; value `{commitment, sheet_sha256,
   try}`), each with its `seal_check` input (writer `seal_m10 check`, script; value the codes).
4. `draw` events for R1, T1, T2, T3 (writer `{name: "seal_m10 draw", as: "runner"}`), each reading the runner input,
   its `draw_design`, the `seeds` input and the accepted `sealed_world`; payload as M9's with `sealed` in place of
   `world`.
5. The round-1 messages as shown (`source`, language `message`, writer the build agent, reading the sheet and R1's draw)
   and the replies (`source`, language `reply`, writer the proposer, reading its message); the request designs (input
   `draw_design`, writer the build agent, reading the reply); R2 draws; round-2 messages and replies.
6. Reader sheets (`source`, reading the reply), readers' replies (`source`), their statements and refusals.
7. Accounts by rule for reader worlds; fill outputs and their accounts; the expanded `operator_family`; operator
   outputs (statements, duplicates, refusals, as M6 section 7.9) and accounts for the parsed, non-duplicate ones.
8. A `family` input listing the table's accounts and the subsets of 10.1.
9. `runner_cell` events (writer `{name: "claim_m10", as: "runner"}`), each reading the account, its world, the draw,
   the `summaries` and `tolerance` inputs; payload: verdict, reason, the statistics with their outcomes.
10. A `replay` event (statements, accounts, cells; sealed draws listed).
11. The `survivors` input.
12. The second agent's re-run (`source`, step 12) and its comparison (`source`, writer the driver).

### 12.2 Phase C (a second log)

1. A `prior_record` input naming phase A's head (seq and digest) and the sha256 of its log file.
2. An `opening` event per try (writer `{name: "seal_m10 open", as: "script"}`), reading that try's `sealed_world` input
   (carried into phase C as an input copied with its digest from phase A's, `prior_record` naming where).
3. The statement of each opened world (writer the sealing session; `sealed_by`; reading the opening); refused worlds as
   refusals.
4. The draws replayed from H: every draw of phase A re-drawn from H with its design and seed, compared field by field
   with the filed payload (asserted equal: this is what shows the records came from the committed world).
5. H's controls of 11.6: the fill output, the operator family `M10-controls` (H as the one source) and its outputs,
   the one-part replacements, their accounts, cells.
6. A `replay` event.

*Why two logs:* `variation.record_check` requires operator outputs to come before the first cell of their log, and H's
controls are made after phase A's cells; a second log that names the first by its head keeps both rules as built.

## 13. What M10 takes in, filed before the sealing session starts

All in `inputs_m10.json`, filed as inputs (12.1, item 2) and committed at step 0, before the sealing session exists
and so before any reply.

| Input | Value | Section |
|---|---|---|
| Retention criterion | a survivor is kept on `{T1, T2, T3}` by M5's runner relation (both readings, both orders, asserted equal); Y-left-out reported beside | 10.2 |
| Treatment of the yearly series | census, 1000 counted a year, each year's count of each kind a statistic held to the same rule as the rest; never summed; shown to proposers as counts | 4.4 |
| Tolerance | z = 4 on each statistic, (o − μ)² ≤ 16·v exactly, μ and v from the account world's exact law; v = 0 means equality | 7.4 |
| Rounds | two; round 2 the second message of the proposer's conversation, holding the world's answers to the records it asked for, or more records of the base design; no verdict, score, reading or other proposer's words | 5.4 |
| Proposers, readers | four proposers; two readers a reply | 5.1, 6.2 |
| Designs and seeds | base design; R1 1001, R2_n 2000 + n, T1 to T3 3001 to 3003; the check's seed 0 | 4.1 |
| Kind names, creature | `moss`, `rust`, `chalk`, `flint` in `shows` order; "the fen hoppers of the east pools" | 4.1 |
| Seal conditions | the table of 3.2 and the list of worlds on file | 3.2 |
| Fill rule | section 8 | 8 |
| Operator family | `M10-ops`, section 9.3 | 9 |
| Units rule | section 6.3 | 6.3 |
| Words | no sheet contains `test`, `grade`, `score`, `correct`, `expected`, `answer`, `verdict`, `check`, `checker`, `parser`, `script`, `hidden`, `puzzle`, `solve`, `true`, `truth`, `model`, `generator`, `milestone`, `M10`, `fixtures`, `.py`, `.md`, `.json` (case ignored; whole words for the words) | 3.1, 5, 6.1 |

## 14. Expectations, filed before the run

In `expected_m10.json` with their sources, committed before any M10 code runs and before the sealing session is
started. An expectation changed after a run is recorded as changed, with the run that prompted it.

### 14.1 Asserted, needing no reply and no opened world

- **Sheets.** Each sheet is its section's text; the reader sheet's language part equals the sealing sheet's; no sheet
  has a word of the list; each sheet's sha256 is filed when written and asserted after.
- **The seal check**, on blocks of `fixture_worlds.l5` written by the build agent, each in a folder of the test's
  scratch directory and each meeting every condition but the one named: a world meeting every condition, `accepted`; no file, `no_file`; two blocks, `not_one_world`; an
  L2 world, `not_sexed`; a refused sexed world, `not_parsed`; `years 16`, `years_not_17`; five kinds and one kind,
  `kinds_out_of_range`; a kind at 1/40 in year 1, `kind_too_rare`; a world whose shares at hatching do not move,
  `no_change`; the example world Z, `years_not_17`, `kinds_out_of_range`, `cannot_draw`, `no_change` and `same_as_on_file`; G1 with its kinds and units renamed and its lines
  reordered, `same_as_on_file`; a world in which one kind's every state has survival 0 (so no adult of that kind to
  parent a brood), `cannot_draw`. The printed line has the codes and the commitment and nothing else.
- **The commitment.** It round-trips; a changed byte of the world or the salt gives `matches: false`.
- **Draws.** At the base design, `draws_m10.draw` equals `runner_m9`'s draw at seeds 1 to 5 on G1 and N1 (after
  renaming); a design with `crosses` and `which` gives rows in the listed order; `series_ended` on a world whose series
  ends; renaming by the rule.
- **Rendering.** A filed record payload (three kinds, base design shortened to 3 years) renders to a text filed by hand
  before `render` first runs, byte for byte; a design without broods renders sections 1 and 2 as survival and counts.
- **The claim.** H1's figures of 7.6; a hand-made record that holds and one that fails at the year-3 count; G1's claim on
  G1's own draws at seeds 1 to 20: holds on each (risk about 0.5% each, by 7.4; a failure is reported, not redrawn);
  C3's claim on those draws: fails on each (its series differs from G1's by up to 0.909, M9 spec 5.3); N1's claim on
  them: not applicable (`kinds_differ`); a record with a brood of a cross W cannot parent: fails, decisive.
- **The fill.** On a fixture world with some lines quoted and some not, and a fixed R1 payload: the exact output text.
- **Operators.** On G1, N1, N2 and H1 with their kinds renamed by the rule, and on a fixture world F1 (`transmit
  mother 1`, `transmit father 1`, `weight father X 3`): the exact outputs, duplicates and refusals of 9.2. For
  instance: G1's `shift_mother` (mother 3, father 0, its mother's weight kept) parses; H1's `shift_mother` is not made
  (b would be −1); H1's `mirror_sex` parses (mother 0, father 1); N1's `drop_eggpass_on` parses (a mother `on` then
  passes `on`); F1's `shift_mother` (mother 2, father 0, a father's weight left) is refused `weight_not_used`; N1's
  `mirror_sex` is a duplicate of N1 (one from each parent, no weight). The full lists are written into
  `expected_m10.json` from the rule before `operators_m10` first runs. `variation.static_check` passes on `operators_m10.py`; the guarded process applies the family with no
  event refused; `variation.record_check` finds nothing on a scratch record of the fixtures.
- **Parts and relabellings.** G1 and C1: `transmit` equal only with the sexes swapped; G1 and C2: `weight` equal only
  with the sexes swapped; G1 and C4: `weight.mother` not equal; G1 and a copy with units X and Y renamed P and Q: every
  part equal up to a renaming of units, none as itself where a unit is named; G1 and G2: `units` equal, `transmit`
  equal with the sexes swapped.
- **First stater and shown**, on a scratch record of fixture statements (a reader world with quoted and unquoted lines,
  its fill, its operator outputs): every row of 11.3 and 11.4, filed when written.
- **The record.** A draw reading a `sealed_world` input is accepted; a statement with `sealed_by` and no opening is
  refused; an opening's `matches` is false for a wrong salt; `record_check` passes; the driver's code names no sealed
  folder (the test reads its source).
- **L6.** The account form parses; `claim drawn from` naming an L2 world is refused `not_a_sexed_world`; every source
  filed by M2 to M9 parses under `lang_m10` as under `lang_m9`.

### 14.2 Reported, not asserted

Every seal try's codes; the sealing sessions', proposers' and readers' token counts and how each was started; what
each proposer asked for and which requests a design states; every reply's units, quotations and unquoted units; every
reader's parsed worlds and refusals; how the two readers of a reply differ (10.4); the fill outputs; the operator
outputs; every cell with its families; M5's rows; the survivors and their lineage, ties, neighbourhoods and
accommodation rows; the Y-left-out survivors; the parts table of 11.3 and 11.4; the re-run's comparison; after the
opening, the comparison of 11.5 and the controls of 11.6 (H's own cells asserted as said there); the time taken.

### 14.3 Guesses of the build agent, who does not know the hidden world

Filed in `expected_m10.json` and reported beside what happened, so that what an agent that knows the bench but not
this world foresaw can be told from what the run did:

1. Every proposer, in round 1, states a hidden unit passed from parents to young.
2. At least one proposer states, in round 1, a difference between what mothers and fathers pass on.
3. At least one request names something no design states.
4. No reader's world as written survives; at least one fill output does.
5. For at least half the replies, the two readers' worlds differ in a mechanism part.
6. More accounts are kept on T with Y left out than with it.
7. At least one survivor has a mechanism part shown to no source before its first stater, and every such part's first
   stater is a proposer or `shift`.
8. After the opening: no survivor has every mechanism part of H; H's `mirror_sex` neighbour, if it differs from H, is
   not kept on T.

## 15. The report's first lines

`report/phase_a.txt` and `report/phase_c.txt` open with the paragraph "What M10 does not show, first", then: the
seal tries and their codes; the started-with records; any expectation missed, first; then the tables. Phase C's report
adds after the paragraph: whether every commitment matched and every draw replayed equal from the opened world.

## 16. Points M10's text leaves open, decided

| # | Point | Decision | Reason |
|---|---|---|---|
| 1 | Who writes the hidden mechanism and what it is handed | a fresh agent with file tools in a sealed folder, the sealing sheet alone (decisions 3, 4) | "written by a session that then takes no part"; the owner's remarks on model readers |
| 2 | What makes a world acceptable; who checks without learning it | the conditions of 3.2, checked by a script that prints only codes | a world the run can draw from, with something to explain, new against everything on file |
| 3 | Where it is kept, who reads it, how the record shows it | the sealed folder; the scripts only; a salted commitment, draws reading it, no statement before an opening (decision 5) | M9 gives no sealing (M9 ruling 7) |
| 4 | Retries | up to three fresh sessions, codes not passed on (decision 6) | a refusal is not a hint |
| 5 | When it is opened | after the survivors and the re-run are committed (decision 7) | neither can then be shaped by it |
| 6 | What records are drawn | the bench's design with a census; R1 shown, T1 to T3 held out, R2 per proposer (4.1) | the bench's records, made noisy in the years; held-out sets for retention |
| 7 | Kind names and creature | by rule (4.1) | names could carry the mechanism |
| 8 | The yearly series | census, a statistic per year and kind, never summed; Y-left-out reported (decision 8) | the 99% term (evidence, section 3) |
| 9 | Proposers: how many, how started | four, as M8's readers (decision 9) | X005; M8 ruling 1 |
| 10 | What a proposer is asked | round 1 and 2 texts (5.2, 5.4) | "asked only to explain"; D012's extended form |
| 11 | Requests | read by the build agent into designs, quoted (decision 11) | it does not know the world |
| 12 | Rounds, and what is shown between | two, in one conversation (decision 10) | theory 9 item 9's default |
| 13 | Replies into statements | M8's sheet with L5, two readers a reply, units by rule (6.1 to 6.3) | "M8's parser" |
| 14 | What an account of records is | `claim drawn from W`, one for every world, by rule (decisions 14, 15) | a world is the mechanism; the claim is that the records came from it |
| 15 | How the claim is run | B, S, Y statistics, law mean and variance, z = 4, exact (section 7) | a tolerance from the account's own law, filed first |
| 16 | Numbers the words do not give | the fill rule, tested only on held-out sets (decision 19) | otherwise a guessed start decides the cell |
| 17 | M6's operators | M6's machinery as built; three new blind operators; no cross (section 9) | M6's functions read no sexed world |
| 18 | M5's retention | the runner relation on record sets; no checker side (decision 20) | nothing compiles |
| 19 | The retention criterion | kept on T1 to T3 (decision 21) | no fit to what is tested |
| 20 | Parts and relabellings | section 11.1, 11.2 | spec 03's recoding is not built |
| 21 | "Appears in anything any source was shown" | both the first-stater reading and the literal union (decisions 24, 25) | the literal reading marks nearly everything |
| 22 | The comparison with the opened mechanism, and its limits | 11.5, 11.6 | M10's "Done when"; C027 |
| 23 | The second agent | re-runs cells and rows before the opening (decision 22) | the milestones' rule |
| 24 | Two logs | phase A and phase C (12.2) | M6's record check as built |

## 17. Choices that are the owner's

| Theory 9 item | The choice here | Where |
|---|---|---|
| 1: what the constructor is for | candidates; nothing here is credited construction | throughout |
| 2: admission, the boundary tag | nothing admitted; every world a conjecture; tags stated by the build agent for model writers | 6.2, 12 |
| 6: \(\operatorname{Pres}\) | not computed (nothing compiles) | 10.1 |
| 8: blind | M6's decision 8 for the three operators; the fill is recorded as a script reading records, neither blind nor directed | 8, 9 |
| 9: what a proposer is shown | the default, in one conversation, with the world's answers to what it asked, else more of the same | 5.4 |
| 11: a claim that does not apply | both readings and both orders, which coincide here | 10.1 |
| 12: tolerance (C010) | z = 4 from the account's law; the records are a world's, not observations | 7.4 |
| Q005 | the default as in theory 9 item 9 | 5.4 |

## 18. What M10's text cannot have built as written, and what is done instead

- **"M6's operators".** None of M6's operator functions reads a sexed world or an L6 account (9.1). Done instead: M6's
  applier, guarded process, static check, record check and filing rules, unchanged, with three operators on sexed
  worlds; crossing is not built (9.2).
- **"M5's retention".** M5's checker side needs compiled cells on one target, which sexed worlds are not; its runner
  side needs runner cells on worlds, and a claim about records is run on record sets. Done instead: the runner relation
  as built, with record sets in the column of worlds (decision 20).
- **"M8's parser".** M8's sheet is the first case's, in L3, and its units were cut by hand. Done instead: M8's form and
  quotation rule with an L5 sheet, one reply a sheet, and units by rule (section 6).
- **"Proposers asked only to explain".** D012's extended form needs requests; round 1 also says that other records may
  be asked for (5.2), and round 2 answers (5.4).
- **"Whether it or a relabelling of it appears in anything any source was shown".** Read literally, every part a
  proposer put into words appears in what its readers were shown. Done: the literal rule and the per-source rule side by
  side (11.3, 11.4); words are compared through quotations, and relabellings as in 11.2.
- **"A new hidden mechanism in M9's lines"** is new against what is on file (3.2), not against what the sealing
  session knew.
- **"Takes in ... tolerance"** is a tolerance on records drawn from a world, not on observations (C010 stays open).

## 19. What must exist before M10 is built that M7, M8 and M9 as specified do not give

- **From M9:** sealing (M9 ruling 7: M9 "gives no way to keep a world statement from a reader of the record"), built here
  (decisions 2, 5); a claim run in a sexed world, built here (section 7); records in a layout for two to four kinds and a
  census (M9 ruling 6 keeps its rendering to the generator's design), built here (4.3); `broods.crosses` and
  `years.which`, added here in M10's own draw function, which must equal `runner_m9`'s at the base design; and, from
  M9's build, its runner's exact law Y(m, f) and binary64 series as functions M10 can call read-only, under names M9's
  as-built section gives. If `runner_m9` keeps them private, M10 needs them exposed, in a commit of its own with M9's
  test run after.
- **From M8:** a quoting rule callable on any text with any units (M8's script reads `units.json` and the sheet's four
  texts); where it is not, M10 holds a copy run on M8's cases (6.3). A reader started with no tools, as M8 ruling 1 says,
  is relied on; a **resumed conversation** for round 2 is not shown by M8 and is first tried at step 8, with the
  fallback of 5.4; a **sealing session with file tools in a folder of its own** is what the brief says the orchestrating
  session can start, and is first done at step 2.
- **From M6:** nothing new; `guarded_apply.py` already takes the operators module by name.
- **From M7:** nothing; no M10 claim reaches the checker.
- **From M3:** the record change of decision 2.

## 20. What this specification does not settle, and what cuts against it

- **One model family throughout** (the opening paragraph). The sealing session and the proposers share a prior; a
  match between a survivor's part and H's is as well explained by that as by the records.
- **The family was shaped by the bench.** L5's lines were chosen by agents who knew X005's mechanism and its rivals
  (M9 spec 13); the sealing sheet hands them as a list; H is therefore in a family where the bench's parts are named
  options. A mechanism outside L5 (M9 spec 5.4) cannot be sealed, and a proposer's account outside L5 is read only as
  far as L5 states it (its unquoted units are reported).
- **The records' power is limited and stated, not tuned.** One base-design set gives about ±18 young a cross on broods;
  three held-out sets each tested apart; z = 4 throughout. A finer test would keep fewer survivors and fail the right
  world more often; the controls of 11.6 show where this run stands, after the fact.
- **The fill is accommodation.** It is kept to held-out sets, and its outputs are marked; a reader who would rather
  quote no number leaves more to it.
- **The operators and the requests' reading are the build agent's**, an agent that holds the bench's answer; `shift`
  in particular moves towards the bench's off-menu part.
- **The first-stater rule rests on quotations.** A reader who quotes loosely moves a part from the reader to the
  proposer, or the other way; the quotation rule is M8's and the units are by rule, both stated.
- **The record cannot show the seal held.** It shows the order of events and the commitment; that nobody opened the
  folder is the procedure's.
- **Nothing here bears on (New).** The appears-in tables are upper bounds that cannot see what any source already
  knew (theory 5; the owner's Decision 6 reads newness "relative to what the LLM already knows").
