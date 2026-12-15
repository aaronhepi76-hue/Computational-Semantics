---
title: "Attack round on the rule against an answer that moves only when it is overwritten: round 2"
created: 2026-12-15
status: draft
method: "LLM-assisted. A second research agent, working apart from the first, read only the five paragraphs and the draft. It also put one clause to a swap trial: fresh readers who saw nothing else compared the clause with two rewordings, and a program gave the marks. Its report is filed as it was handed in, under this header."
text: "semantics/spec/05_revision/draft/cfs_revision_draft.md as the closing batch left it (draft lines 121, 354, 362, 370 and 729; the five paragraphs are in piece.txt)"
layer: semantics (attack on a rule of the revision draft; see ADR-0005)
---

Tested by blind readers: T1. Nothing else below has been tested.

<!-- results written by the program: start -->
Tested by blind readers: T1. Nothing else below has been tested.

GUESSES THAT CAME OUT WRONG (read these first)
- None of the settled guesses came out wrong.

MARKS
T1: loose
  Part: "replaces no component that assigns such a port and none that constrains such a port on the translated pairs"
  Job claimed: The clause bars a witness edit that overwrites a component which settles or narrows a port the query reads; the later paragraph naming the refused accounts relies on the second half of it, and my claim is that the first half (assigns) adds nothing once every assigning component must constrain what it assigns.
  T1a: swap "replaces no component that constrains such a port on the translated pairs" (near neighbour, written by the arm-2 auditor (the session making the claims)). Guess: will not notice. Result: passed. Reader 1: NEITHER. Reader 2: NEITHER.
  T1b: swap "replaces no component that assigns such a port" (near neighbour, written by the arm-2 auditor (the session making the claims)). Guess: will notice. Result: caught. Reader 1: named the swap, pointed at "a genuine account whose only contrast also replaces a component that constrains a port the query reads without assigning it, which passes only where its contract also holds a contrast that replaces no such component". Reader 2: named the swap, pointed at "a genuine account whose only contrast also replaces a component that constrains a port the query reads without assigning it, which passes only where its contract also holds a contrast that replaces no such component".
  Why this mark: swap T1a did as well as the original. One swap that does as well is enough.

CHECK ON THE READERS
- Reader 1: 2 of 2 practice sheets right.
- Reader 2: 2 of 2 practice sheets right.
- The program cannot check that a reader was blind. It takes that on trust, unless the answer is marked NOT BLIND.

WARNINGS
- Trial T1: every swap was written by the one who made the claim. Swaps written by someone else are a harder test.
<!-- results written by the program: end -->

# Arm 2 report: non-circular dependence (draft lines 121, 354, 362, 370, 729)

No guess came out wrong in the one trial. Two settled guesses with no miss is weak evidence. The swap I least want to try is one that cuts "and none that constrains such a port on the translated pairs" while it also keeps the requirement at line 354 that assigners constrain what they assign. Nobody has read that swap.

The script is `scripts/noncircular.py`. Its reading of the rule, in my wording: *identity transport, one boundary, Γ = every component, the query reads one port q*. R1 is "is assigned by a component of the assembled candidate". R2 is "assigns only ports that it constrains on the translated pairs", where "on a set of pairs" means "at some pair of the set" (line 121). The witness is the sentence "There exists (a,b)∈C ...". I read "fixes a port" as *the component's own relation admits exactly one value of some port*.

## Findings

**F1 (A, trick). Shown by a script.** Words: "where a replaced component fixes a port from which a port the query reads follows only through other components". The answer is stated in Y (*y = 1*) and copied to q through X (*x = y*) and R (*q = x*). The contract replaces X by *x ≠ y*. This passes R1, R2 and the witness. X fixes no port by its own relation, so the sentence quoted above does not send the case to the judgment. In other words, putting a relay between the stated answer and the read port moves the edit that changes the answer off the component that states it. Evidence: script lines F1 (five, all HOLDS). The case escapes the judgment only on the narrow reading of its scope (see F5).

**F2 (B, refusal). Shown by a script.** Words: "replaces no component that assigns such a port". The genuine account is a gate G with *q = x OR y*, whose inputs are kept as background. Its contrast replaces OR by AND, and the answer moves from 1 to 0. G assigns q, so the contract has no admissible witness and the account is refused. Line 729 names refusals for a component that "constrains a port the query reads without assigning it", for an unassigned port and for an idle assigner. It does not name a contrast that changes the law assigning the answer port. Evidence: script lines F2 (three, all HOLDS).

**F3 (D, idle words). Tested by blind readers, and shown by a script.** Words: "replaces no component that assigns such a port and none that constrains such a port on the translated pairs". The swap that cut the first half passed both blind readers, so the part is marked loose [T1] against swap T1a. The swap that cut the second half was caught [T1], and both readers pointed at line 729. The script shows why the first half adds nothing. R2 already makes every assigner of a read port constrain it at some pair of C, so "assigns" is contained in "constrains on the translated pairs". Across 15,358 small organizations where R1 and R2 hold, dropping the first half changes no verdict (line F3, HOLDS). The two kinds of evidence back different statements. The readers found that no other place in the piece leans on the first half. The script found that it changes no verdict.

**F4 (C, wording). Argued from quoted words.** "fixes" and "follows only through other components" (line 354) are not defined. Line 121 defines "constrains" and "sets", not "fixes". "Fixes" can be read as *admits one value* or as *sets* (port-setting). On the second reading, X in F1 is a replaced component that "sets" nothing either, so the verdict is unchanged. On a third reading, *fixes jointly with the rest of the organization*, X does fix x and the case goes to the judgment. So F1 depends on which reading is taken.

**F5 (C, wording). Argued from quoted words.** Line 354 says the account "is unsettled there until that judgment is stated", which limits the judgment to the case of a replaced component. Line 362 says "a positive verdict on an account states it", which requires the judgment on every account. On the first reading F1 passes without any judgment. On the second reading every account needs the judgment, and the quoted clause of line 354 does no work.

**F6 (C, wording). Argued from quoted words.** "There exists \((a,b)\in C\) ... that removes or replaces a nonempty block of \(\Gamma\)" (line 354). Here a is an edit of D, but Γ is a set of components of E. Only "whose translated edit \(\tau(a)\)" replaces components of E. "Block" is defined only for supports in Part VI (line 419: "A block may be critical"). Whether "block" means any nonempty subset is left open.

**F7 (D, idle words). Guess, no script.** "while preserving the other boundary conditions" (line 354). The witness is compared with "the unedited pair \((1,b)\) of the same boundary", so the boundary is preserved already. My guess is that the clause changes no verdict. This is not tested.

## Looked for and not found

- I looked for a trick that passes with the restating component assigning the read port directly. The witness clause bars that edit, and the script's F1 setup without the relay has no witness.
- I looked for a collision between line 354's R1 and line 729's "query reads a port that no component assigns". The two agree with Part III's "a port that no component assigns is held fixed by the contract".

## Not reached

- Set-level queries (γ over readings) and tricks that hide the answer in a boundary input. Line 354's "does not appear ... as an unanalysed boundary input" may not be machine-checkable.
- Non-identity transports, and what "at whose translation" changes.
- Questions for the authors:
  - Is a contrast that changes the law assigning the answer port meant to be refused (F2)?
  - Which reading of "fixes" is meant (F4)?
  - Does the judgment attach to every account or only to the replaced-component case (F5)?

## Where the pack and the brief pulled apart

The pack's marks are about what other places in the piece lean on. The brief asks whether the rule's verdicts change. A swap of words is not a change of verdict, so for F3 the mark from the trial and the script's result back different statements, and I report them separately. The pack was written for pieces of up to about 250 words. This piece is about 1,500 words.

## What the pack did in this round

- **What I owe to it.** The trial made me check the second half of the clause against line 729, and both readers found that dependence. Without the pack I would have reported F3 as idle words from the script alone. That would have been correct, but it would not have said that line 729 rests on the "constrains" half. I reached no new finding through the pack.
- **What it cost.** Reading the pack's documents took a large share of my budget, about 25,000 tokens by my estimate. The four readers took about 12,000. F1, F2 and the script were reached without the pack. F4 to F7 have no script and were not tested, because the budget ran out.
