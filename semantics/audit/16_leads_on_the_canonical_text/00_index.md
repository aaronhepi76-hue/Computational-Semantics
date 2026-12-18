---
title: "Leads on the canonical text, checked one by one"
created: 2026-12-18
status: draft
method: "LLM-assisted. The 79 leads came from bulk reading passes over the canonical text by a second reader; each lead was checked here against the text, by reading the passage in its place with the definitions it depends on, and by the two scripts in scripts/ where a finite case can show the outcome. No third party has checked the result."
text: "semantics/claude_fable_semantics.md as placed on 2026-12-15 (line numbers below are lines of that file)"
layer: semantics (audit of the canonical text; see ADR-0005)
---

# Leads on the canonical text, checked one by one

## 1. What this folder is

A second reader went through the canonical text in several passes and listed 79 points against
it, each with a quotation that a script had found in the text. The points were leads, unchecked.
This folder records where each one ends: it **stands**, it **does not stand** (with what the
reader missed), or it **turns on a reading** of a phrase of the text (with the readings and
what each gives). Leads that make one point are treated once, under all their numbers.

Nothing here changes the text, and nothing here is approved. Line numbers are lines of
`semantics/claude_fable_semantics.md`. The leads are in
`leads.jsonl` in this folder; the earlier attack rounds they refer to are in
`semantics/audit/14_rule_attack_round/` (in which "line N" of the draft is line N of the
canonical text).

| File | What it is |
|---|---|
| `leads.jsonl` | The 79 leads as the second reader's passes listed them, one per line, numbered `n` and grouped by `group`; copied unchanged. |
| `scripts/ncd_check.py` | A finite checker for the clauses of non-circular dependence that read supplied relations (line 354) and for non-vacuity (line 356), run on the ten new constructions and on the earlier findings re-run here. 27 claim lines, all `HOLDS`. |
| `scripts/arguments_check.py` | Small cases for leads 42, 43, 47, 48 and 52. 7 claim lines, all `HOLDS`. |

Run either with `python3 NAME.py` from `scripts/`; each exits 0.

**Count.** 37 leads stand, 24 do not stand, and 18 turn on a reading. Most of what stands is
small (idle words, a pointer to the wrong place, a term without a definition). The three that
weigh most are in section 3.1, 3.2 and 4.1.

## 2. Every lead and where it ended

S = stands; N = does not stand; R = turns on a reading. "Point" is the section that treats it.

| Lead | Group | Ends | Point | Lead | Group | Ends | Point |
|---|---|---|---|---|---|---|---|
| 1 | earlier, partly | R | 3.2 | 41 | new construction | N | 3.2 |
| 2 | earlier, partly | R | 3.1 | 42 | argument | S | 4.1 |
| 3 | earlier, partly | R | 3.4 | 43 | argument | S | 4.2 |
| 4 | earlier, not met | S | 3.5 | 44 | argument | S | 4.3 |
| 5 | earlier, not met | S | 3.6 | 45 | argument | S | 4.4 |
| 6 | earlier, not met | N | 3.7 | 46 | argument | S | 4.5 |
| 7 | earlier, not met | S | 3.8 | 47 | argument | R | 4.6 |
| 8 | earlier, not met | R | 3.1 | 48 | argument | S | 4.7 |
| 9 | earlier, partly | R | 3.2 | 49 | argument | S | 4.8 |
| 10 | earlier, not met | S | 3.5 | 50 | argument | S | 4.9 |
| 11 | earlier, not met | S | 3.6 | 51 | argument | S | 4.4 |
| 12 | earlier, not met | N | 3.7 | 52 | argument | S | 4.7 |
| 13 | earlier, not met | S | 3.8 | 53 | argument | N | 6 |
| 14 | earlier, not met | R | 3.1 | 54 | argument | S | 4.10 |
| 15 | new construction | R | 3.2 | 55 | self-reference | S | 5.1 |
| 16 | new construction | N | 3.9 | 56 | self-reference | S | 5.1 |
| 17 | new construction | N | 3.9 | 57 | self-reference | N | 6 |
| 18 | new construction | R | 3.3 | 58 | term | N | 6 |
| 19 | earlier, partly | R | 3.2 | 59 | term | N | 6 |
| 20 | earlier, partly | R | 3.1 | 60 | term | N | 6 |
| 21 | earlier, partly | R | 3.1 | 61 | term | N | 6 |
| 22 | earlier, not met | R | 3.4 | 62 | term | N | 6 |
| 23 | earlier, not met | S | 3.5 | 63 | term | S | 5.2 |
| 24 | earlier, not met | S | 3.6 | 64 | term | S | 5.2 |
| 25 | earlier, partly | S | 3.7 | 65 | term | S | 5.2 |
| 26 | earlier, not met | N | 3.7 | 66 | term | N | 6 |
| 27 | earlier, partly | S | 3.8 | 67 | term | N | 6 |
| 28 | earlier, not met | R | 3.1 | 68 | term | S | 5.2 |
| 29 | earlier, partly | R | 3.2 | 69 | term | N | 6 |
| 30 | earlier, not met | S | 3.5 | 70 | term | N | 6 |
| 31 | earlier, not met | S | 3.6 | 71 | term | N | 6 |
| 32 | earlier, not met | N | 3.7 | 72 | term | S | 5.2 |
| 33 | earlier, partly | S | 3.7 | 73 | term | N | 6 |
| 34 | earlier, partly | S | 3.8 | 74 | term | S | 5.2 |
| 35 | earlier, not met | R | 3.1 | 75 | term | S | 5.2 |
| 36 | new construction | R | 3.2 | 76 | term | S | 5.2 |
| 37 | new construction | R | 3.2 | 77 | term | S | 5.2 |
| 38 | new construction | N | 3.2 | 78 | term | S | 5.2 |
| 39 | new construction | N | 3.2 | 79 | term | N | 6 |
| 40 | new construction | N | 3.10 | | | | |

By group: new constructions (10): 4 R, 6 N. Earlier attack, not met (19): 10 S, 5 R, 4 N.
Earlier attack, partly (12): 4 S, 8 R. Arguments (13): 11 S, 1 R, 1 N. Self-reference (3):
2 S, 1 N. Terms (22): 10 S, 12 N.

## 3. The rule against an account that only restates the answer

### 3.0 What every lead in this section depends on

Line 354 states the clauses that read supplied relations: every port the query reads is
assigned (R1); every component assigns only ports it constrains on the translated pairs (R2);
and a block witness (W). The sentence on a replaced component that "fixes a port" (here CARVE)
ends "so that the account is unsettled there until that judgment is stated". Line 362 says of
the judgment of structural non-restatement: "where it has not been stated, the account is
unsettled wherever its verdict depends on it, and a positive verdict on an account states it".
Line 714 says a verdict depends on a missing input when two ways of supplying it give different
verdicts. Supplying "some component merely restates the answer" makes non-circular dependence
fail, so every candidate that meets the other conditions depends on the judgment. On the text as
written, then, **no positive verdict on any account is given without the judgment stated**,
whether or not CARVE is reached. The narrow reading, under which the judgment is needed only at
CARVE pairs, is not open: line 362 closes it. A construction that passes R1, R2 and W while
escaping CARVE has therefore not passed the rule; it has reached the judgment, as every
candidate does. What it can show is what the judgment then has to decide.

The script reports both: "narrow verdict" lines (line 354 read alone, as the earlier rounds read
it) and, for each case, which components a literal test of the judgment would name (see 3.2).

### 3.1 The active commitments can do no work, and the account still passes (leads 20, 2, 21; with 8, 14, 28, 35) — turns on a reading

**Words.** Line 354: "the block witness shows that active organization does work under change";
"that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary
conditions". Line 356: "A contract consisting only of relabelings, or excluding every change
under which the active commitments could matter to \(\mathcal Q\), does not satisfy
non-circular dependence". Line 348: "\(\nu_p\) may also read the pair".

**Cases** (`ncd_check.py`, sections "lead 20" and "F3 main").

- Lead 20 (round 1, F2): one active component g, \(w=0\); the edit e replaces it by \(w=1\); the
  query reads no port and its reading is \([a=e]\). R1 and both exclusions are vacuous; the
  witness holds; no component's relation holds the answer; and replacing every active
  component by the full relation leaves the answer profile unchanged at every pair ("active set
  idle: True").
- Leads 2 and 21 (round 1, F3): one idle active component g; the edit replaces g and also the
  background input \(x=1\), whose value reaches the read port through a background readout. The
  clauses that read relations pass, and the active set is idle.

Output, in part:

```
-- lead 20: idle g, reading [a=e]
   answers: {'(1,b)': [0], '(e,b)': [1]}
   R1 True  R2 True  NV True  witnesses [('e', 'b')]
   literal restaters: []  active set idle: True
HOLDS  20: the checkable clauses pass
HOLDS  20: no component's relation holds the answer, and the active set is idle
HOLDS  2/21: on the FORMAL reading the checkable clauses pass and the active set is idle
HOLDS  2/21: on the INPUTS reading of 'preserving the other boundary conditions' it has no witness
```

In both cases a judgment that no component merely restates the answer is true: nothing restates
it. In lead 20 the answer is carried by the pair; in leads 2 and 21 by background. So these pass
every stated condition with a truthful judgment, while the active commitments matter to the
query at no pair of the contract. That is the case line 356 says "does not satisfy non-circular
dependence", and the sentence of line 354 says the witness rules out.

**Readings.**

1. *Line 356 is a consequence claimed of the conditions of line 354* (its grammar: "does not
   satisfy non-circular dependence"). Then it is false, and so is "the block witness shows that
   active organization does work": leads 20, 2 and 21 stand, as counterexamples of the kind
   Attack A asks for (line 727), with the identity transport.
2. *Line 356 adds a condition*: a contract on which the active commitments matter to the query at
   no pair fails. Then all three cases fail, but "could matter" has no definition; the script's
   "idle" test (replace every active component by the full relation, pair by pair, and compare
   answers) is one candidate.
3. *"While preserving the other boundary conditions" reads background inputs as boundary
   conditions.* Line 354 opens with "evaluating the assembled candidate under its independent
   boundary conditions", and line 127 names "input" components in the assembly background, so
   the witness edit may not replace a background input. Then leads 2 and 21 fail (the script's
   INPUTS line), but lead 20 still passes: it replaces no background.

On the formal reading of "boundary conditions" (a boundary \(b\) is the second coordinate of a
pair, and an edit replaces only components, line 115), the phrase adds nothing, since the
compared pair \((1,b)\) has the same \(b\): leads 8, 14, 28 and 35 stand on that reading and
fail on reading 3. Which reading of line 356 the text intends decides whether a candidate whose
active part does nothing can be an account.

### 3.2 What "merely restates" reaches (leads 1, 9, 19, 29, 15, 36, 37; with 38, 39, 41 and 17) — turns on a reading

**Words.** Line 354: "A component whose role is merely to restate the target's answer is a
restatement even if the candidate also contains a genuine account of a different question."
Line 362: the judgment "that no component of an account merely restates the target's answer"
(also lines 51 and 712). Line 370: "packaging a genuine dependence that answers a different
question beside it does not repair this". Line 727: "conclusion-as-premise, and an answer that
moves only when it is overwritten, fail non-circular dependence".

**Cases** (`ncd_check.py`).

| Lead | Construction | Clauses that read relations | CARVE reached | Literal test names |
|---|---|---|---|---|
| 1, 19 (round 1 F1) | \(u=v\) beside \(y=[u=v]\); \(u\in\{1,2\}\) beside \(y=[u\ge1]\) | pass | on some readings of "fixes" | none |
| 9, 29 (round 2 F1) | \(y=1\) relayed to the read port \(q\) by \(x=y\), \(q=x\) | pass | no | none (the read port is \(q\)) |
| 15 | common source \(u=r\), \(v=r\) beside \(y=[u=v]\) | pass | joint reading only | none |
| 36 | shares \(r_0=2\), \(r_1=3\) beside \(y=r_1-r_0\) | pass | every reading | none |
| 37 | one component fusing \(u=1\) with \(z=x+1\), beside \(y=u\) | pass | every reading | none |

Since the judgment is required for every positive verdict (3.0), the outcome of each is the
outcome of the judgment, and the question is what it counts as "merely restating".

1. *Literal reading*: a component restates when its own relation holds the answer asked about.
   This is the test the text applies each time it states the judgment: line 467, "none is the
   singularity asked about"; line 843, "its initial-state components fix only the things'
   starting positions and velocities, and none of them holds the occupancy asked about"; and
   line 451, where the calibration replaces the component of \(b_A\), from which the answer
   follows through the balances, and the judgment is stated over the kinds of component. Line
   843 is itself the CARVE case (a component that fixes a port from which the read port follows
   through others), passed by this test. On this reading every row above passes with a truthful
   judgment, and so does the one-step case \(u=1\) beside \(y=u\) that the earlier rounds call the
   canonical restater. Line 727's claim then holds only for an answer whose own port is
   overwritten, which W excludes structurally; it does not hold for an answer that moves only when
   a component one step back is overwritten.
2. *Role reading*: a component restates when its relation is there only to produce the answer,
   however many steps back and however split or fused. Then every row fails, as the leads
   intend. But the text never states this reading or applies it; it cannot be read off the
   relations (line 362 says no rule certifies it); and the per-component wording ("no component")
   leaves open whether a restatement split across several components (15, 36) is one.

Lead 37 adds one more turn: line 370 covers a genuine dependence packed *beside* the restating
component, not fused into it, and "merely" in line 354 then lets the fused component's other job
count. On the literal reading the point is moot (the fused component does not hold \(y\)); on the
role reading it needs line 370's principle extended from "beside" to "inside".

One caution against the leads. Every construction uses the identity transport, so each
"restating" component is a component of the target itself, and (F1) holds it to the target under
the contract's changes. "Why is \(y=1\)? Because \(r_1=3\), \(r_0=2\) and \(y=r_1-r_0\)" is, for a
target built so, a shallow but correct account, and so is the common-source wiring of lead 15.
Whether these are restatements is exactly the criticizable judgment the text declines to
certify; the constructions show that the clauses a machine can check do not decide it, which
line 362 already concedes.

Leads 38, 39 and 41 add devices to lead 36 that change nothing (do not stand beyond 36):

- 38: a component H empty at \((1,b)\) and freed at \((e,b)\) supplies the witness, so the shares
  are never replaced and CARVE is not reached. The judgment is required anyway (3.0). One fact
  worth recording: W asks for a solution at the edited pair and not at \((1,b)\), so an edit that
  restores solvability counts as a witness (script, lead 17 and 38 lines).
- 39: H assigns an unread port and constrains it only at a pair that a background component
  makes unsolvable. R2 is met there, but H touches nothing the query reads; the witnesses and
  verdicts are those of 36 (script line "39: H changes no verdict").
- 41: cutting the contract to the baseline and the deletion of \(S_0\) by a stated scope is what
  line 219 allows; the verdicts are those of 36 (script line "41").

### 3.3 A query that reads no port (lead 18) — turns on a reading

The query "is there a solution?" reads no port (\(\nu\) constant, the answer the set of readings).
R1, both exclusions of W and CARVE are then vacuous, and a component R, satisfiable at \(b_0\)
and empty at \(b_1\), supplies the witness by being freed at \(b_1\) (script, lead 18: passes on
every narrow reading). Line 348 allows such set-level queries ("the absence of a kind of
solution"). So for any query that reads no port, the exclusion of a restatement rests on the
judgment alone. Whether R "merely restates" the answer turns on 3.2: on the literal reading
there is no read port for R to hold and it passes; on the role reading it fails.

### 3.4 A production account whose contrasts set only inputs (leads 3, 22) — turns on a reading

Words: line 127, "**Assembly background** consists of context, input, readout, or institutional
components"; line 201, "A production question has a \(\mathcal Q\) that reads an output port and a
\(C\) containing interventions on upstream ports"; line 841, "which \(S_1\) declares as assembly
background, as inputs and readouts are (Part II)". With \(G: y=x\) active and the input as
background, the only contrasts replace the input, which is not in \(\Gamma\), and replacing \(G\)
is barred: no witness (script, "F4, input as assembly background": FAIL). Declared active from
the outset, the input gives a witness that goes to the judgment (script).

- If line 127 only says what assembly background may contain, the refusal is avoidable by a
  declaration made before assessment, which line 129 does not forbid: lead 3's reading, and the
  refusal does not stand.
- If line 127, with line 841's "as inputs and readouts are", says inputs *are* assembly
  background, the standard production account is refused, and Attack B (line 729) does not list
  the case: lead 22's reading, and it stands.

### 3.5 A contrast that edits the law assigning the read port (leads 4, 10, 23, 30) — stands

W bars an edit that "replaces no component that assigns such a port and none that constrains
such a port". An account whose only contrast edits the law assigning the read port (\(y=x\) to
\(y=1-x\); OR to AND; a shift of the supply or demand relation in an equilibrium) has no witness
and is refused (script, "F5, law edit": FAIL, though the answer moves). Line 178 makes such edits
what distinguishes a rule application. Attack B (line 729) lists a contrast replacing a
component "that constrains a port the query reads without assigning it", an unassigned read
port, an idle assigner and an unsolvable contrast; it does not list this case. The same
variation carried by a parameter port (\(y=x\oplus k\), with a component \(k=0\) and a contrast
setting \(k\)) has a witness and goes to the judgment (script, "F5, parameter port"), so the
refusal falls on the organization as modelled, not on every model of the explanation; Attack B
still omits it.

### 3.6 "Replaces no component that assigns such a port and" decides nothing (leads 5, 11, 24, 31) — stands

R2 requires every component to constrain, on the translated pairs, every port it assigns. So a
component that assigns a read port constrains it on those pairs, and the clause "none that
constrains such a port on the translated pairs" already bars its replacement; where R2 fails,
non-circular dependence fails before W is read. Both clauses read the same components and the
same set of pairs with the same definition (line 121). The argument is general; the earlier
enumerations (87,408 and 15,358 organizations) only illustrate it. Removing the words would make
no restatement pass.

### 3.7 The last clause of CARVE adds no verdict (leads 25, 33) — stands; "fixes" decides nothing (leads 6, 12, 26, 32) — does not stand

Given 3.0, "so that the account is unsettled there until that judgment is stated" repeats for one
case what line 362 says for all; there is no contradiction between lines 354 and 362, and no
verdict depends on the clause. The working part of the sentence is its opening, "These
requirements read each component's own relation", which settles that the exclusions of W are
read on a replaced component's own relation. Because that opening is general, and the judgment
is needed for every positive verdict, no verdict turns on what "fixes a port" or "follows only
through other components" means. The earlier rounds found different verdicts under different
readings of "fixes" only by reading line 354 alone (PASS against UNSETTLED); on the text as a
whole both cases are unsettled until the judgment is stated. The words are loose, but leads 6,
12, 26 and 32 claim more than that: that the readings change verdicts.

### 3.8 The witness pair is said to replace components of the candidate (leads 7, 13, 27, 34) — stands, in part

"There exists \((a,b)\in C\) ... that removes or replaces a nonempty block of \(\Gamma\)": \(a\) is
an edit of the target and \(\Gamma\) a set of components of the candidate, so only \(\tau(a)\) can
replace them, as the next clause says ("whose translated edit \(\tau(a)\) replaces no
component"). The intended reading is recoverable, but the words are mistyped. The other half of
these leads does not stand: "block" is not undefined or circular. Part VI uses it of any
nonempty set of commitments ("For nonempty \(K\subseteq W\)", line 413; "A block may be critical
while no singleton in it is", line 419), "critical" is a further property, and "nonempty block"
in line 354 only makes sense if a block is a set.

### 3.9 Leads 16 and 17 — do not stand

- 16: the restating component \(R: y=1\) holds the answer. A truthful judgment names it on either
  reading of 3.2 (script: "literal test names R"), and the first sentences of line 354 ("The
  target's answer does not appear ... as a component") exclude it in so many words. Its witness
  device, a pair-reading query on an idle component, is lead 20 (3.1).
- 17: the witness at \((e,b_1)\) avoids CARVE because \(R\) is empty at \(b_1\) and fixes \(u=1\)
  only at \(b_0\) (script: CARVE reached when "fixes" is read at \(b_0\), not at \(b_1\)). Since the
  judgment is needed anyway (3.0), avoiding CARVE gains nothing; what is left is the one-step
  case of 3.2, and the one-sided solvability noted under 38.

### 3.10 Lead 40 — does not stand

The construction compares the candidate's answer at the translated pair \((\tau(a),\sigma(b))\)
with the candidate's answer at the untranslated \((1,b)\). Line 354 compares "the answer
profile", \(\operatorname{Ans}_p\) (line 193), at \((a,b)\) with its value at \((1,b)\), both
target pairs; by (A) these equal the candidate's answers at \((\tau(a),\sigma(b))\) and
\((1,\sigma(b))\). In the construction both are 1, so \((a,b)\) is no witness:

```
   target (1,b): [(1,)];  candidate at translation (1,bp): [(1,)]
   target (a,b): [(1,)];  candidate at translation (d,bp): [(1,)]
   candidate at the untranslated (1,b): [(0,)]
HOLDS  40: the answer profile at (a,b) equals its value at (1,b), so (a,b) is no witness
```

## 4. Arguments

### 4.1 "A coarser contract identifies more components" is false (lead 42) — stands

Line 172. Two components \(j\) (on port \(p\), \(p=0\)) and \(k\) (on \(q\), \(q=0\)), edits deleting
each. On \(C'=\{1,a_1,a_2\}\) they are of one kind across the self-correspondence that swaps
\(a_1\) and \(a_2\). On the coarser \(C=\{1,a_1\}\) the only self-correspondence is the identity,
and replacement alignment fails (\(j\in\operatorname{Repl}(a_1)\), \(k\notin\)). So two components
of one kind on a finer contract need not be of one kind on a coarser one: the witness of kind on
the finer contract need not restrict to the coarser.

```
lead 42: j and k on C' = {1, a1, a2}: True ; on C = {1, a1}: False
```

The second half of the sentence ("two components of one kind on \(C\) may separate on a finer
contract") is right. The first half holds only for kind witnesses that map the coarser contract
onto itself. Grievance 2 (line 59) leans on the right half only.

### 4.2 A table can pass (F1) under a contract that contains an intervention (lead 43) — stands

Line 366: "it fails (F1) under any contract containing one". A table \(T=\{(1,1)\}\) over
\((x,y)\), anchored to \(\{X, G\}\) (\(x=1\), \(y=x\)), under a contract that also holds an
intervention on an unrelated port \(z\), satisfies (F1) and (F2): the intervention leaves the
anchors' solutions as they were (`arguments_check.py`, lead 43). It fails (F1) under an
intervention that moves the tabulated ports. The sentence needs "an intervention that changes
the anchors' solutions".

### 4.3 Derivation 1 claims every set \(U\), (F1) gives nonempty ones (lead 44) — stands, trivially

Line 752 says "every set \(U\) of active components"; (F1) (line 332) ranges over nonempty sets.
At \(U=\varnothing\) the two sides read only the two subnetwork backgrounds and can differ where
one is unsolvable. Nothing later uses the empty case.

### 4.4 The corollary of Derivation 1 and its closing sentence name one condition of four (leads 45, 51) — stands

Line 758: the condition "adds nothing to (F1) on any contract, for components on which declared
background makes no difference ... where it does not, they are one kind on that contract".
Line 769: "for components on which declared background makes no difference, its elimination
loses no case". The "More exactly" paragraph (lines 760 to 767) shows that a single anchor,
bijective value maps and a one-to-one, structure-preserving translation are needed as well, and
ends "If any of these conditions is absent, the corollary is not claimed". With a many-to-one
map, (F1) holds and a same-kind condition would fail, so it would not add nothing. The paragraph
in the middle is right; the sentence before it and the sentence after it state the corollary
with the background condition alone.

### 4.5 Finiteness of \(H\) is not used by Derivation 3's proof (lead 46) — stands, harmlessly

The proof (line 785) uses only that retention reads behaviour on \(H\). Finiteness is part of the
definition of a selected provenance (line 260), so it is not an extra hypothesis; the theorem is
stated more narrowly than it is proved.

### 4.6 "The population fixes it" (lead 47) — turns on a reading

Line 785: "Where \(\mathcal T\) contains no such transport, \(H\) is silent on the value at
\((a,b)\) and the population fixes it". With a population read through an aspect and a retention
condition that keeps every member (`arguments_check.py`, lead 47), no survivor agrees with \(t\) on
\(H\) and differs at the unseen pair, yet the survivors take both values there.

- "It" as the value of \(t\), given \(t\)'s behaviour on \(H\): the population fixes it. True.
- "It" as the value of the transport that selection retains: not fixed, since retention on \(H\)
  keeps members that differ on \(H\) and at the pair. The claim's definition of underdetermination
  requires agreement on \(H\) (line 783), but a retention condition that need not require fidelity
  (line 260) cannot "select between" two survivors that disagree on \(H\) either.

### 4.7 Surprise can come at a new instance of an old kind of change (leads 48, 52) — stands

Line 789: "It is also why surprise is possible, and why it comes at new kinds of change rather
than at new instances of old ones." The corollary (line 787) fixes a member's values at pairs
whose aspect \(H\) contains; it says nothing about the world's answers there. Surprise is a
violation, a wrong expectation (line 320). Where the world's answer differs between two pairs of
one aspect, every member retained for fidelity on \(H\) is violated at the unseen one
(`arguments_check.py`); and a member retained without fidelity carries its error on \(H\) to every
new instance of the aspect. What comes only at new kinds of change is the *underdetermination* of
Derivation 3, not surprise.

### 4.8 Derivation 10 needs a stated rule for \(S_0\) (lead 49) — stands

Lines 837 to 839: \(S_0\) "predicts occupancy from recent occupancy", is faithful on \(H_0\) (no
occlusions), and "is violated when the thing re-emerges at cell 3". A function from the earlier
occupancies \(\{1,5\},\{5\}\) to \(\{3,5\}\) is faithful on an \(H_0\) in which that history never
occurs, so whether \(S_0\) is violated depends on its rule or on what \(H_0\) contains (for
instance a run that displaces the first thing onto cell 5). The phrase "has nothing at the hidden
cell to carry forward" assumes a rule that carries forward filled cells; the text should state
it. The next paragraph's argument, over the extended history, does not need it.

### 4.9 Derivation 10 asserts an account without its witness (lead 50) — stands; the step can be supplied

Line 843: "that candidate is an account because the candidate of \(S_1\) is one". Line 841 shows
(F1) and (F2) for \(t_1\) and line 843 states the judgment; (A), R1, R2 and the block witness are
not shown. They can be: a velocity change of the first thing at a step after the first replaces
its persistence component (active), which neither assigns nor constrains the occupancy ports
(the background readout assigns them); the candidate has a solution there and the occupancy
changes.

### 4.10 Derivation 9's instance stops short of an account claim (lead 54) — stands; the step can be supplied

Line 831 shows the two wirings agree on inputs and differ under an edit, but names no question.
Take a contract holding that edit, with parallel wiring as the target: the parallel candidate is
faithful and the priority candidate fails (F2) at the edit, so they differ on an account claim
with one input–output projection.

## 5. Self-references and terms that stand

### 5.1 "(Part XII, grades)" points away from where the text puts the index (leads 55, 56) — stands

Line 500 sends "a resource index" of a tractability claim to Part XII, grades, which states
capability grades \((q,r)\) without saying what \(r\) is (line 658). Part XIV puts "the resource
index of a reason-use or tractability claim" in Part IX (line 716), where it is described (line
524).

### 5.2 Terms

- 63, *correspondence*: defined in bold twice, as a representational relation with a provenance
  (line 33) and as a one-to-one map between contracts (line 158). Context separates them; the
  noun does not.
- 64, *level*: Grievance 2 (line 59) speaks of "a finer level with more admitted changes" and
  indexes kinds to "its level"; kinds are indexed to contracts (line 172), and line 716 makes
  level the part–whole grain and says refining a model at a level and changing level are two
  operations.
- 65, *content*: line 226 makes a content an organization with its commitments; line 578 lets it
  be a transport or a contract. Derivation 5 encodes a contract as an organization; no encoding
  of a transport is given.
- 68, *episode*: used generically (line 264, "There is an episode (Part X)"; Attempt, line 574)
  but Part X defines only complete and creative critical episodes; the nearest generic notion is
  Build's "subhistory ... delimited at \(e\)" (line 553).
- 72, *nontrivial binding construction*: line 555 says what is not one (filling a format) and when
  a binding is constructed inside a format; "binding" and "nontrivial" have no general
  definition.
- 74, \(\xi\): a state at lines 549, 597 and 699; "a system \(\xi\)" at line 664.
- 75, *target coupling* of a question (lines 570, 801): a question (line 189) has no coupling;
  the coupling \(\kappa\) of line 288 relates a carrier and its target.
- 76, *achievement predicate* (line 656): not given by \(p\), not an argument of CanAdv, not
  among the declared inputs (line 712).
- 77, *structural map*, and 78, *transition* (line 522): the reason-use condition rests on both;
  neither has a type or definition.

## 6. Leads that do not stand

- 53: "it is the signature of a selected transport meeting a change ... outside its history"
  (line 797) says that surprise is a mark of such a meeting, that is, surprise implies it, which
  is what the proof gives. The reader read it as the converse.
- 57: at line 538 "(K3)" cites the schema of line 534 as the ground of the conclusion
  (reliability and held claim in the places of \(T\) and \(B\)); it does not label a second
  statement.
- 58, 59, 60, 61, 62, 70, 73: forward uses with a pointer (construction witness, line 207 via
  Part IV to Part X; organization, transport, faithful, query in Part 0, whose sections point to the Parts
  that define them; induced query at line 320, "(Part V)"; Result at line 584, "(Part XI)").
- 66: *contract-relative commitments* are the active commitments \(\Gamma\) of Part V on a contract,
  as (EK)'s "the candidate whose organization and commitments make up the content \(c\)" (line
  608) reads them.
- 67: the three histories have three symbols, each defined where introduced: \(H\subseteq C\)
  (line 260), \(e_o\) (line 266), \(h\) (line 508).
- 69: line 144 ties intervention to port-setting edits ("a genuine port-setting intervention"),
  and Part II defines those.
- 71: line 234 glosses an expectation informally; line 319 defines it as the answer, which is the
  set of values when the query returns one.
- 79: "connected to its inquiry" is defined by the clause after its colon (line 584): "the content
  of that instance is in \(\operatorname{Result}(\Delta)\)".
- 6, 12, 26, 32, 16, 17, 38, 39, 40, 41: see sections 3.7, 3.9, 3.2 and 3.10.

## 7. Limits

- Every rule case uses the identity transport except lead 40, as the earlier rounds did; Attack A
  asks for a non-declared transport, and no case here supplies one.
- The scripts encode one reading of R1, R2, W and CARVE, stated in each docstring; the "literal
  test" and the "idle" test are diagnostics of this audit, not conditions of the text.
- The judgments of section 3.2 on what the text's worked cases apply are read from three places
  (lines 451, 467 and 843); the text states no rule for the judgment, by design (line 362).
- Terms were checked briefly, against the places the leads name and a search of the text.
