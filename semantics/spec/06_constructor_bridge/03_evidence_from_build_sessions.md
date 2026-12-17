---
title: "Constructor bridge 03: findings from the build sessions of 2026-12-16 that the theory and the milestones rest on or that cut against them"
created: 2026-12-16
status: draft
method: "LLM-assisted. Read from the build sessions' workspace, which git does not track: the sessions' brief, the generated index of the record and the entries cited, the sixteenth session's files as they stood when it closed, and the two audits of sessions 11 to 15. Two experiments were re-run for this file from copies on a scratch area (X008's compile-down and X009's part A), and sections 6, 6a and 6b report the second, third and fourth rounds' trials of the proposal itself; every other figure is as the sessions filed it and, for sessions 11 to 15, as the auditors re-ran or read it. No session's work was repeated beyond those two runs. Revised after a first round of two audits, whose re-runs (X008 parts A and B, X009 parts A to C, X013, X021's summaries, X008 in the checker's second mode) are cited where they changed a figure; the revision note is kept with the audits. Revised again after the second to sixth rounds; section 6c reports the fifth round's re-run and the checks run for the fifth revision, and section 6d the sixth round's runs on the checker. A seventh round read the passages the sixth revision changed, and a seventh revision made corrections only. An eighth revision, after the owner's answers of 2026-12-17, updated section 7 for the owner's choice of first case, the narrowed rule on inputs and the search for separating worlds; a ninth made corrections after a reading of the eighth, and a tenth updated section 7 for the owner's answers on ties and on variation of accounts; an eleventh corrected two of its rows. Nothing here is approved; the owner answered two of the proposal's decisions from a report on it."
sources:
  - semantics/spec/06_constructor_bridge/01_bridge_theory.md
  - semantics/spec/06_constructor_bridge/02_milestones.md
  - semantics/audit/15_construction_side/00_summary.md
layer: semantics (evidence for a proposal; see ADR-0005)
---

# Constructor bridge 03: evidence from the build sessions

## 1. What the build sessions were

On 2026-12-16 sixteen build sessions, each a fresh agent of the kind that builds this repository, worked one
after another on the layer above the checker. Each was given the same brief (the owner's words, the constraints
from the text and the checker, what was known), the record its predecessors left, and, from the second session
on, one of a set of working rules of the owner's for the step it took. The record is an event-log index of
accounts (A), criticisms (C), experiments (X), decisions (D), questions for the owner (Q) and session notes (S);
each entry has a file, and the index is generated from the log. Two auditors read sessions 11 to 15 after the
fifteenth ended; a sixteenth session worked after the audits. The workspace is in the working tree but not
tracked by git; this file is where a reader of the repository finds what was found.

Cost, as the brief records it: a reader as served cost about 119,000 tokens on average in sessions 11 to 14, of
which about 66,000 were there before it opened its sheet; a session cost about 217,000.

The brief also carries, in summary, the findings of an earlier trial on the same day; the details below (two
problems, the judges) are from that trial's own report (`.superpowers/audit/2026-12-16-counter/report.md`,
untracked). It was a trial of a procedure for proposing explanations to small invented problems with a sealed
answer (two problems; two writers of different model families; one or two runs a cell; one blind judge a
problem). Plain proposing gave one explanation a run; the procedure gave three or four, of two to four kinds; it
found no more of the hidden mechanism than a one-line instruction; no arm found one essential part of the harder
problem; a list of guesses first did not help; one call per way of varying cost four to six times the tokens for
no more variety; no arm invented an observation. The report's own limits: false claims rose with the number of
candidates, about two a candidate on one problem; the other problem was too easy (every run stated all four
parts), so it cannot show whether the procedure helps find anything. The brief adds
(`brief/02_what_is_known.md`, lines 60 to 61), not from that report, that a criticism method run three times on
one explanation moved it toward saying less: wrong predictions on held-back cases became no prediction, not
right ones. That trial was not audited here.

## 2. The language and the gene-level case (sessions 1 to 10)

No auditor read sessions 1 to 10. Where a session criticised its own work, the criticism is named.

**X001 (session 1).** A drive world, one locus and one generation, written in the checker's present format. The
organism-level instance was refused at component level even where outputs agreed; the gene-level one was
certified, with a target written by the session; on a grid, 233 of 390 points had opposite signs. Against it:
C002, the targets were written by someone holding the gene-level theory, so the result is circular as evidence
about theories.

**X008 (session 6).** The gene-level theory and an organism-level rival written in a three-level statement
language (problem, world, account), about 15 lines an account and 10 a world, with a strict parser that refuses
unknown or missing lines by name, runners for copying and blending worlds, claim checks over a family of eight
worlds, compile-down of one-generation two-allele instances to the checker, an unchecked ledger and an
append-only record. Results: G's claim holds wherever it applies; O's fails 54 of 80, 80 of 80, 80 of 80 and 20
of 120 one-generation checks in W2, W3, W4, W6 (the README's 54 of 67 is part B's Ob, whose check skips a
variant once it is lost); in W3 the driving variant fixes while mean survival falls from 0.995 to 0.5; the
checker certified G in W1 to W5 and refuted O in W2 to W4. In part B, with no quantities supplied, each account
defined its quantity in one line and the verdicts were reproduced exactly; a third reading (carriers counted
once, Cb) also failed at W5, 40 of 80, and at W6, 21 of 120. Misses the session reported: refusals name the
language's own lines and steer toward its form (C019); a transient spread in W6 gets no reading; part B loses
the blending world for the organism rivals. Its own reading: G's claim holds everywhere because it is how a
copying world is run, and its certificates carry nothing (result 2; C005); its checkable content is relative to
the rival and to the family, which the session wrote (C002, C013); the primitives are the world description's
vocabulary (C018). *Re-run for this file* on the present checker in its default mode `strengthened_v1`, from a
scratch copy: same compile-down verdicts (W1 to W5; W0 is the base and is not compiled), in 2 to 3 seconds. An
auditor's re-run with the mode set to `strengthened_v2` refuted all ten cells at non-circular dependence, for
want of a declared assigner. *Found in round 2:* the compile made each world its own target with one edit per
differing parameter, so no pair set drive and cost together and W3's coming-apart state never reached the
checker; the target's update was G's relation, and where passing is not varied O's as well, so seven of the ten
cells compare a relation with itself; O's three refutations were decided at the identity pair with a witness
frequency of 2 (a trial build of the first milestone and a re-run by the second round's reader of the text and
code).

**X009 (session 7).** Two loci with recombination. A statement that reads a gene's success off the run's state
(Gm) failed 0 of 600 checks; statements that name a grain and use its own effect (Gl, locus; Gh, haplotype)
failed in worlds with disequilibrium and selection elsewhere (Gh also in N), and neither was right everywhere. A
rule R tying grain to recombination and span made a claim, by its output file, in 42 of 60 cells (the README
says 39); 14 are ties in world N, which cannot fail, and it held in the other 28; it failed in 3 real cells
under epistasis (part C). R ranks the two grains and predicts no value: in L at r = 0.1, k = 100, the grain it
picks is off by 0.29 (C021 point 3). Against it: C021, the grains, worlds and R were written by the answer
holder, and the haplotype grain at r = 0 is again an identity. X009 was plain code outside L1; nothing was added
to the language. *Re-run for this file* (part A): failure counts as filed, in under a second.

**X010 (session 8).** The grain claims sent to the repository checker. Of 30 checks none was settled for the
claim's own reason: the component map had to be one-to-one, so a coarse claim had no part to answer to until the
session wrote one into the target; ports are unbounded reals, so refusals came from empty populations, negative
frequencies and recombination above 1; Gm was certified only where the edit reached it, and refused under
non-circularity elsewhere; one refusal was "outside exposed anchor footprint". X010 did not try holding ports in
range with components. Against it: C022, the encoding was the session's and may be the fault. *Noted for this
file:* the one-to-one requirement is in the glossary builder (`src/fable_harness/ir/builders.py` lines 2285 to
2307), which the compact loader calls only for a transport given as a glossary; given `lam`, the loader builds
anchor lists (`formula_parser.py` lines 2824 to 2831), and an auditor certified a small spec with one coarse
component anchored to two. The text allows such anchors
(Draft line 246: "\(\lambda\) assigns each active component \(k\) of \(E\) a nonempty anchor subnetwork"). X010
chose the glossary form.

**X011 and X013 (sessions 9 and 10).** Operations on the problem before any theory, run mechanically on 285
one-locus worlds: clash cases found from the problem's words, the lines each clash rests on by minimal resets,
groups, splits and shared lines. 222 clash cases under one reading of "the organisms that carry them" (each
counted once), 216 under the other (weighted by copies). Under the first, cases occur with fair passing (22);
under the second, none, and the passing line repairs every case: read by copies, the problem's words describe
only drive. Against: a problem worded in terms of survival does not reach drive without a cost, the case that
most separates the theories (X011 miss 1); both readings, the base and the split rule were the session's (C023);
which clash splits depends on the declared base (X013, C024); and X011's count of 13 splits came from a looser
rule than the one it stated, which gives 6 (X013); under the `min` base reading A's first clash does not split,
under `mean` nearly everything does, and only the fair-passing contrast survives every base, "a consequence of
the reading, not a finding about the space" (X013); against a rival list holding Cb, the step found no new
world: "noise" (X011 result 3).

**A007 to A010.** The accounts drawn from these: three levels (A007); the replicator's stretch and span named in
the account, bookkeeping claims marked (A008); claims, not mechanism parts, as what should go down, needing a
part map that lets one coarse part answer for several, a domain of states and a bookkeeping flag (A009, a
proposal touching the checker); the problem computed before any theory, readings kept as rivals (A010).

## 3. Variation and operators

**X002 (session 2).** A grain operator over a family of one- and two-locus worlds: an organism-grain table could
fit drive only by retuning per world; a copy grain respecting parts fit with one table; 60 random targets were
classified as generated. Against: a free copy grain overfit a frequency-dependent target (C008); the operator
chooses among parts the world description names and does not invent one (C009).

**X003 and X004 (session 3).** A mechanical definition of the two interests coming apart (observed change
against organism accounting) flagged 0 of 15 organism-only worlds and 13 of 15 drive worlds. Its first miss: in
a weak-drive world with costly DD it flagged nothing over the 16 states written for another purpose, and 8 of 24
once 8 low-frequency states were added; the family of states decided what could be found (C013). A
token-factorising operator fitted Mendelian and drive tables and refused blending, uniparental and 40 random
tables, but had to be told the arity and the hidden splitting: it checks a proposed part, it does not propose
one (C014).

**X020 (session 15).** A keyless translator's program for one reply, with named options, crossed by code without
looking at fits: all ran (54, as C031 counts them, with the translator's grid; the output files hold 47 fit
rows); the 26 crossings the translator had not written gave 2 near (18.9, 23.4), both drive variants of the
16.0. The 16.0 itself, the proposer's best (1870.9 behind) joined with its fifth-listed candidate for another
sub-question, was written by translator t2b, asked for "the combinations", and refitted by X020 as a control.
Crossing found nothing near that the translator had not joined. Stock pairings of one weight gained nothing
(2170.5, 2171.7, 1862.8). A sex mirror of one stated part, chosen by the session, gave 9.7, the nearest on file.
Gains were in the yearly-series term, about 99% of every total; nothing was redrawn. Audits: re-run, 9.7 and
1862.8 as filed; "crossing stated parts is mechanical, but the operator list and the one operator that did best
were written by the holder of the answer, and the pool cannot hold" the unstated parts (audit B); "the mirror
that did best was the holder's choice" (audit A).

**X021 (session 16, after the audits).** The mirror applied as a rule to every part the session read as reading
a role: on the pairing part it gives the 9.7 program with no choice of pairing (which lines read a role was the
session's choice); the mirror there yields a relation no source stated in that form, the mother's kind; the
other mirrors failed outright (two, gaps over 13,000,000), were clearly worse (76.3, 64.0), gained slightly far
from near (552.0 to 545.6), or could not be told apart by the records (the drive's sex, 21.8 and 11.5 against
16.0 and 9.7). Redraws: the earlier criterion (observed gap ordinary under the rival's own world) puts out the
hidden mechanism as well (16.0: z -3.07; 9.7: z -1.90). A replacement, each program's own fit on the records
against its fit on its own 12 redraws, keeps the hidden mechanism (1 of 12 draws higher) and puts out both near
rivals (12 of 12 higher, by at least 95 and 121) (C032). Against: the test is one-sided; the hidden mechanism
fits the real records better than 11 of its 12 draws, which may mean the redraw design differs from how the
records were made; and it needs worlds to draw from, which the gene-level case has only where a session writes
them. No auditor has read session 16.

**A012 (session 15).** The account drawn from X020: pool every stated part, factor by a keyless translator,
cross and mirror blind to fit, select by runs. Its own list against it: pool closure (no crossing reaches a part
not in the pool), the operator set is a menu written by the answer holder, "near" by size, growth without a
bound, and whether factoring and crossing count as preparation.

## 4. Proposers, readers and translators

**X005 and X006 (sessions 4 and 5).** Two invented problems with a hidden mechanism made by a generator the
session wrote; four fresh copies proposed explanations. No reply stated the off-menu parts (three units, key
item K2; unequal numbers from the two parents, the narrow reading of K3); all housed the father/mother split
elsewhere. X006 ran 14 stated proposals as programs: broods alone did not separate the best replies from the
hidden mechanism (-148.9 against -148.8), the yearly series did (gaps 254 to 21829). Against: the key's item K3
admitted the commonest alternative and its reading was fixed only after the replies (C016); the run form and the
translations were the answer holder's (C017).

**X015 and X016 (sessions 11 and 12).** Second-round readers given an earlier write-up with residual tables,
with nothing, or with a bare verdict; none stated the off-menu parts. Run through the judge, a reply's masking
plus drive (two units, equal numbers) came within 18 of the hidden mechanism on the first records: those records
do not force the parts the key scored (C027). Audits: re-run, 18 as filed; "good and reproduced"; session 11's
reading of one hypothesis as the nearest reply is not borne out (21366 behind as stated).

**X017 (session 12).** The world's answers to the records a proposer had itself asked for, against more records
of the old design. Both readers given the answers stated the father-line contrast and drive, and the session
reported that the reader given more of the same stated neither; all kept their favoured core. Audits: the
contrast could not appear in the other sheet's records, that reader does list drive, and on drive the two
readers given the answers differ from each other as much as from the third, so no measurable difference exceeds
the within-pair difference.

**X018 and X019 (sessions 13 and 14).** Replies translated into runs by readers without the key (68 and 47
programs from one reply). The answer holder's translation had dropped a stated part, worth about 1200 (C028);
the two keyless readers differed from each other by 3 on H3 (19.4 against 22.7) and 17.5 on H1. On later records
the holder translated one reply's H1, 1101 behind; the keyless reader of that reply got 1100.6, "my figure to
the decimal"; the 16.0 came from the other reply, which the holder had not translated (C030; X019). So C028 is
the one same-words case; C030 is the holder's choice of what to run. Practice changed: readers without the key
translate (D013). Audits: re-run, 19.4, 121.5 and 16.0 as filed; "the strongest evidence on file for" keyless
translation (audit A); the redraw criterion as applied would also put out the hidden mechanism (both).

**What no source did.** Both auditors went through sessions 11 to 15 item by item: every new item was a join of
stated parts, a selection by a fit, or a mirror; no source stated a part absent from everything it had been
shown, and the off-menu parts were stated by nobody. Session 16 added no such item. Two items mark the edge: the
mirror's relation in X021 (the mother's kind), and drive in mothers only, first stated by a fit's choice among
options a reader had listed, which audit B calls the "nearest thing to a part from a program".

## 5. The record and the practice

- **The index.** Written in the first session; used by all sixteen. Both auditors re-ran figures from the
  experiment folders it points to (seven and three) and all came out as filed; neither found an invented figure.
  That was re-running programs, not replay: the index tool lists, shows, greps, adds, renders and checks. The
  index has no author or boundary field, though D002 item 2 asked for boundary tags; and the record was edited
  in place twice (X010's `run.py`; X011's "Correction made in place").
- **Stale statuses.** Two standing decisions rested on facts that had stopped being true; session 12 found one
  "false on its face" (C026, D012).
- **The fault that keeps coming back.** In each session that built something, the worlds, families, primitives,
  readings, bases, forms or operators were written by the session that held the answer (C002, C009, C013, C015,
  C017, C018, C021, C023, C024, and A012's own list). A world description with no copies or `pass` in it, a step
  against it, was named from session 6 on and not done.
- **Drift.** Sessions 11 to 15 worked on the test bench and did not touch the language, the checker or the
  gene-level case (both audits); the two written steps back to that case (session 14's reframing 3, session 15's
  move 2) were not tried. Session 16's map of the record: every item compared on the gene-level case dates from
  sessions 6 to 8 and was written by the answer holder.
- **The working rules.** After the audits three of the owner's working rules were reworded (one no longer counts
  sessions without a new account as a sign; one asks for two parts; one says a check that needs an experiment is
  run as one). Both audits rated the five steps 2, 3, 2, 2, 2 on their scale. Audit B adds that in two of the
  five steps the facts handed over already named the step, and audit A that the run one rule is credited with
  had already been planned, so a rule's own share is unclear.
- **Questions left with the owner.** Q001 to Q008 are open; among them Q003, may the layer propose a grain? C010
  (observed targets need a declared tolerance) is open. Q008 (filed by session 16 from an auditor): does a
  theory joined by a translator or the layer from stated parts count as produced?

## 6. Trials of this proposal (round 2, not build sessions)

- **A trial build of M1 and M5 as first drafted.** M1's test failed on one cell, copied wrong into the draft (54
  of 67 for O); every other cell matched X008. M5's runner half passed on F1; its builder had to decide eight
  matters the draft left open, two of which changed which accounts survive. The second milestones draft settles
  them.
- **The one-target try.** X008's W1 to W5 written as one target, one joint edit per world, one question per
  world, one model and transport per account: loads and runs on the present checker in both modes, ten checks in
  about 3 seconds. With O written as X008 wrote it, every world gives the same verdicts (G certified, O refuted
  at the identity pair), so \(\operatorname{Pres}(F)=\{G\}\) for every \(F\). With O written without the
  passing-share port and anchored to the target's update and passing-share component, O is certified in W1 and
  W5 and refuted in W2, W3 and W4 at each world's own edit. Anchored to every parameter component, O is refuted
  everywhere at the identity pair. Bounds in the model's background alone made G fail. The target, worlds and
  anchor maps were written by this proposal's writer, who holds the gene-level theory; the second map was chosen
  after the first had shown nothing, with no expectations file.

## 6a. Trials of this proposal (round 3, not build sessions)

- **The try re-run with probes** (the third round's evidence reader; re-run again for the third revision, same
  output). O's refutations all have one witness, frequency 3/4, homozygote fitnesses 0, heterozygote 1/2, with
  the world's own passing share: no world's state. Probe worlds varying cost alone or heterozygote fitness alone
  certify O; one with share 51/100 refutes it. So under the anchor map the verdict turns on the passing share
  alone, and separates the worlds the runner already separates. A positivity bound changes no verdict; the
  all-parameter map's witness is an empty population; one re-run gave a refutation where the filed run timed
  out.
- **Swaps** (the third round's swap reader; two runs repeated for the third revision). The anchor list, not
  dropping the port, is what makes O's verdicts depend on the worlds: X008's O exactly, under the same map,
  gives the same verdicts. Of seven maps, only that one does; the others refute O everywhere at the identity
  pair. A rule over footprints that reads no verdict gives that map for O and the glossary map for G (tried on
  these two only). On F1's 31 subsets the merged relation and the separate ones never differ, in either mode, so
  F1 cannot test M5's rule against merging.

## 6b. Trials of this proposal (round 4, not build sessions)

- **A second trial build of M1 and M5**, from the milestones as revised in round 3, with expectations filed
  before each first run (`.superpowers/bridge/round_4/build/`). M1 passed 98 assertions (one of them a report
  that asserts nothing), both modes, with and without the positivity bound, in 432 checker calls with no
  timeout; M5 passed 35. Both passed only after the builder settled readings the text left open
  (`round_4/audit_build.md`, findings 1 to 14). The world-state reading was changed after the first run failed
  four filed assertions, and one M5 count (24 for 28, an arithmetic slip) after its first run.
- **The variants of O** (`round_4/build/m1/anchor_maps.json`). Each is the try's O (X008's O without the `t`
  port), differing only in the anchor list of O's update component; every other component is anchored to its
  counterpart. Filed (\(O_{\text{anch}}\)): [Gen, Kt]. S1a: [Gen]. S1c: the glossary transport
  (\(O_{\text{gloss}}\)). S1d: [Gen, Kt, Init]. S1e: [Gen, Kt, KsAA]. S1f: [Gen, Init, KsAA, KsAa, Ksaa]. Far:
  [Gen, Kt, KsAA, KsAa, Ksaa]. B9: [Gen, Kt, KsAa], stated before its run by the builder. The filed list was
  chosen after S1c had shown nothing. Probe worlds: Wc is W0 with `sAA` 1/100; Wt is W0 with start 1/2 and
  passing share 51/100.
- **What came out.** G certified in W1 to W5, on a target written from G's update (`org("", True)`, X008's
  `lang1.py` line 435). \(O_{\text{anch}}\) certified in W1 and W5 and in Wc, refuted in W2, W3, W4 and Wt at
  each world's own edit, with the returned witness \(p_0=3/4\), survivals 0, 1/2, 0. The other seven variants
  refuted in W1 to W5 at the identity pair. In W2 every variant of O also fails `NonVacuous` and `NonCircular`.
  Positivity changes no verdict or witness. Adding the probes moves no verdict in W1 to W5.
- **Not applicable changes who survives.** G has three runner claims, one holding in W0 to W6, one only at B1,
  one with the verdict "read". If a claim that does not apply makes the world not comparable, G is kept nowhere
  on F1; if it drops out when another claim applies, G is kept in all eight worlds. The build's E8 passed only
  because its fixture kept G's `follows` claims alone.
- **The text and code reader** re-ran X008 in `strengthened_v2` (ten cells refuted, `nc_failed_clause` NC-1) and
  the try with bounds in the model's background (G refuted with witness `G_t = -1`, a value those bounds
  exclude, so from the target side).

## 6c. Trials of this proposal (round 5, not build sessions)

- **A second agent re-ran the round 4 build** from a copy (`.superpowers/bridge/round_5/rerun/`): 98 and 35
  again, every cell identical apart from timings. Ports of sort `nonneg_real` and scope exclusions written by a
  script change no cell. Over all nine variants of \(\mathcal V\), both modes, with and without positivity,
  \(\operatorname{Pres}=\{G,O_{\text{anch}}\}\) on the subsets of {W1, W5} and \(\{G\}\) on the 28 others (round
  4 `retention.py`; no cell was undecided, so spec 03's rule gives the same sets).
- **The checker returns both sides of a witness on a forward failure.** `F1Counterexample` has `z_witness`, the
  target side, filled on a forward failure (`ir/verdicts.py` lines 241 to 251; `kernel/f1_portfolio.py` lines
  876 to 897). The round 4 build read a key that does not exist, so its target-side witnesses were empty; a
  backward failure or an empty anchor has no target side in any case.
- **At each world's own state O's update and the target's differ where the passing share is not 1/2**: next
  frequency W2 43/250 against 1/10; W3 167/995 against 19/199; W4 214/3995 against 39/799; Wt 101/200 against
  1/2; equal in W0, W1, W5 and Wc (exact arithmetic on the two relations, `world_state_witness.py`, run again
  for this revision; asked of the checker in round 6, section 6d). Since every parameter is fixed at a world's
  state, every variant of O has the same update there. So, whether a refutation is at a world's state, by
  reading: of the returned witness, under the round 4 choices, 0 to 7 cells by which world is compared and
  whether `t` is imputed (`ws_readings.py`); of any witness at the world of the reported pair,
  \(O_{\text{anch}}\)'s in W2 to W4 and Wt, and none of the seven refuted at the identity pair (W0's share is
  1/2); of any witness at the world of any pair of the contract, every variant's in W2 to W4 and Wt.
- **The *same relation* mark equals the `F1` conjunct** on all 452 cell records of the round 4 build's nine
  output files, many of which repeat one variant, world and mode under other bound settings or world sets
  (tabulated for this revision; true on 82, false on 370, no exception). It added nothing and was taken out.
- **Part A under the two not-applicable readings** (`partA_all_claims.py`, run again for this revision): under
  (i), G is not comparable in all eight worlds and O is kept in W0, W1, W5 and B1 and out in W2, W3, W4, W6;
  under (ii), G is kept in all eight and O as under (i).

## 6d. Trials of this proposal (round 6, not build sessions)

- **Readings (r2) and (r3) asked of the checker** (the sixth round's evidence reader,
  `.superpowers/bridge/round_6/rerun/m1/m1b_atstate.py`; run again from a copy for this revision, both modes,
  same cells). The target was rebuilt with each world's state as its base and the identity pair alone. The `F1`
  conjunct is false for all eight variants of O in W2, W3, W4 and Wt, forward, with the world's state as witness
  (target side: next frequency 43/250, 167/995, 214/3995 and 101/200), and true in W0, W1, W5 and Wc; G's is
  true in all eight worlds. On W0 to W5 the variants' `F1` verdicts are the runner's one-generation verdicts for
  O on part A (section 6c, last bullet: out in W2, W3, W4; kept in W0, W1, W5); Wc and Wt have no runner
  verdict. Every status is `refuted` (no edit, so `NonVacuous` and `NonCircular` fail); the reading is taken
  from `F1`.
- **A first form of the call gives false refutations.** Adding the pins to each relation of M1(b)'s one target
  with a one-edit contract (`m1b_pinned.py`) left cells decided at the identity pair, where the pins contradict
  the base; `far` came out refuted there in W1, W5 and Wc, where the rebased form gives `F1` true.

## 7. Which claims of the other two files rest on what

| Claim | For it | Against it |
|---|---|---|
| The checker computes \(\operatorname{Pres}\) on parameter-varied worlds of one target (theory §3, §4.4) | the try; the round 4 build and its round 5 re-run, all nine variants | one case; target, worlds and variants written by an answer holder, one variant added after the first showed nothing; C022 |
| What the checker adds to the runner is settled on one case only (theory §3) | §6d with §6c's part A: at the states of W0 to W5 every variant of O gets the runner's one-generation verdict | one case; target, worlds and variants written by an answer holder |
| Retention by spec 03's \(\operatorname{Pres}\) and a runner relation by its own list (milestones, M5) | spec 03 §6.2 item 3 and §7.3; round 4 build and round 5 re-run (which tested the round 3 rules, not spec 03's) | not-applicable reading changes survivors; W4-04 pending; no case where the relations disagree on content |
| Who writes an input matters, so the record names each writer (theory §3, §4.3) | C002 to C024 as listed; X003, X013, the try (inputs decide verdicts); C028 (one same-words case) | C030 is a choice of what to run, not of how to translate; steering not shown beyond C028; no world on file has been admitted by anyone |
| A search finds separating worlds cheaply; admission is what matters; on the first case a tie is of missing content (theory §4.4a; M6b) | X001's grid (233 of 390 points); X003's definition A; X011 and X013's clash cases on 285 worlds; X011 part A (Ob fails only where `pass` is stated); Wt on the checker (§6b) | X003's family decided what was found (C013); X011 and X013 turned on reading and base (C023, C024); X011 result 3 ("noise"); every family searched was written by an answer holder |
| The language's line kinds each do work (theory §4.1) | X008; X009 (outside L1; 28 non-trivial cells for R); X020 | X011 result 3 ("noise"); X013 (base-dependent split); C006, C018, C019 |
| The model as parser, without the answer (theory §4.2) | D013, C028; X018 readers differ by 3.3 and 17.5 | cost; readers are the same model; C023; every reader holds the gene-level answer |
| Directed variation, not built until a reading of the owner's condition is fixed (theory §4.4; M6) | none on file | never run; the try's \(O_{\text{anch}}\), chosen after verdicts; C008; no world admitted |
| Blind variation; retention by the two relations (theory §4.4) | X021's pairing; X009 part B; X002 | X020 crossing found nothing the translator had not joined; on the bench retention was by fit; C029; C032 devised after the results; the try's \(O_{\text{anch}}\), added after the first variant's verdicts |
| Recombination does not make a part (theory §5) | both audits; A012 | edge: X021's mother's kind; drive in mothers only (audit B) |
| The record carries replay and tags (theory §4.5) | the index carried sixteen sessions; auditors re-ran programs; the ledger's built guard | no author or boundary field; two in-place edits; no replay |
| F1 as a machinery fixture (milestones) | X008 re-run; the try; the round 4 build and round 5 re-run | C002, C013; C005; the owner chose natural selection as the first case, with detail to come, not this fixture by name; Derivation 10's target is the text's, though its encoding was written by agents who knew the verdict, and five of its rows are pending |
| Each milestone can be built by such an agent | X008, X009, X010, X020, the index; M1 and M5 built twice and re-run once | X011 count; C028; clauses of M1 and M5 never run (milestones); two-locus runner, replay and world lines for the bench are not on file |
