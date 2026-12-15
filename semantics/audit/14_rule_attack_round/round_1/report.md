---
title: "Attack round on the rule against an answer that moves only when it is overwritten: round 1"
created: 2026-12-15
status: draft
method: "LLM-assisted. One research agent read only the five paragraphs and the draft, and nothing of the earlier audits or of the code. Its report is filed as it was handed in; this header replaces the agent's own."
text: "semantics/spec/05_revision/draft/cfs_revision_draft.md as the closing batch left it (draft lines 121, 354, 362, 370 and 729; the five paragraphs are in piece.txt)"
layer: semantics (attack on a rule of the revision draft; see ADR-0005)
---

# Audit round: the rule against an answer that moves only when it is overwritten

All scripts are in `scripts/`. Each one exits 0, and every claim line ends in `HOLDS`. Run them with
`/home/user/Computational-Semantics/.venv/bin/python scripts/<name>.py`. The shared checker, `scripts/ncd.py`,
encodes my reading of line 354. Its docstring quotes the words read. In short:

- **R1** is "Every port of the assembled candidate that the query reads there ... is assigned by a component of the assembled candidate".
- **R2** is "each component of the assembled candidate assigns only ports that it constrains on the translated pairs", with *constrains* taken as defined at line 121.
- **W** is the block witness, beginning "There exists \((a,b)\in C\) ...". "Block" is read as "nonempty subset".
- **CARVE** is the sentence beginning "where a replaced component fixes a port from which a port the query reads follows only through other components". I read "fixes" three ways: `single` (the component's own baseline relation admits one value of the port), `constrains` (the line 121 sense), and `determines` (the port is a function of the component's other ports, which is the usage of "fixed" at lines 146 and 445). I read "y follows from v only through other components" as: in the solutions of the other components at the unedited pair, y is a non-constant function of v.
- The verdict is FAIL when R1, R2 or W fails. It is UNSETTLED when every witness pair falls under CARVE, and PASS otherwise.

Every case uses the identity transport from an organization to itself. Translated pairs are then the pairs themselves, and (F1), (F2) and (A) hold trivially.

## Findings

**F1. Kind A (trick).** The words concerned are "where a replaced component fixes a port from which a port the query reads follows only through other components" (line 354).

A restating component can be written so that it fixes no single port, or so that it fixes a port from which the answer does not follow on its own. It then passes every clause a machine can check, and the text never sends it to the judgment.

- **Case 1.** The law is G: y = [u = v]. The restater is R: u = v, which assigns both u and v. R's relation is exactly the preimage of the answer 1 under G, so it says "answer = true" in the coordinates u and v. Every pair of the contract that moves the answer overwrites R. The verdict is PASS under all three readings of "fixes", because y follows from no single port that R fixes.
- **Case 2.** The law is G: y = [u ≥ 1] and the restater is R: u ∈ {1,2}. The verdict is PASS under the `single` and `determines` readings.
- **Case 0.** The canonical u = 1 is sent to the judgment under every reading.

Line 727 says that "an answer that moves only when it is overwritten, fail[s] non-circular dependence", and line 370 says the same of a restating component. Neither holds for cases 1 and 2.

- **Evidence:** `f1_restater_not_fixing.py`, all lines. The key lines are "case1: machine verdict PASS, 'fixes' read as ..." and "case2: machine verdict PASS ...".
- **How settled:** shown by a script, under the reading of line 354 that sends a case to the judgment only at CARVE. Under the reading of line 362 (see F7), the case is unsettled until a judgment is stated, and the judgment would probably refuse it.

**F2. Kind A (trick).** The words concerned are "under which the answer profile differs from its value at \((1,b)\)" (line 354), together with "\(\nu_p\) may also read the pair" (line 348).

A query whose reading reads the edit gives an answer that moves exactly when an edit overwrites an idle component of Γ. In the case, g is w = 0, the edit e replaces it with w = 1, and the reading is ν = [a = e]. The query reads no port, so R1 is vacuous and the "such a port" exclusions are empty. The witness holds, CARVE is never reached, and the verdict is PASS under every reading. Deleting every component changes no answer.

A truthful judgment that no component restates the answer does not block this case, because the answer is carried by the pair and not by a component.

- **Evidence:** `f2_pair_reading_query.py`, lines "machine verdict PASS ..." and "deleting every component leaves every answer unchanged".
- **How settled:** shown by a script.

**F3. Kind C (false clause, and a collision between two lines).** The words concerned are "the block witness shows that active organization does work under change" (line 354). This collides with line 356: "A contract ... excluding every change under which the active commitments could matter to \(\mathcal Q\), does not satisfy non-circular dependence".

The witness only requires that some edit replaces some block of Γ and that the answer moves. The answer may move because the same edit replaces a background component. In the case, Γ = {g} is idle, and the edit replaces g together with the background input Ix (x = 1), whose value reaches y through the background readout y = x. No part of Γ matters at any pair of C, yet the checkable clauses pass. In the main case the judgment is reached, but it concerns restatement, not idleness. In the variant (x ∈ {1,2}, y = [x ≥ 1]), the verdict is PASS outright.

F2 is a second instance. So the sentence at line 354 is false, and the claim at line 356 is not delivered by the rule as written.

- **Evidence:** `f3_idle_active_set.py`, lines "main: Gamma never matters ...", "main: verdict UNSETTLED ..." and "variant: machine verdict PASS ...".
- **How settled:** shown by a script.

**F4. Kind B (refusal).** The words concerned are "that removes or replaces a nonempty block of \(\Gamma\)" (line 354).

Line 127 lists "input" components as assembly background, and line 201 says a production question has "a \(C\) containing interventions on upstream ports". Take a genuine production account, G: y = x with Gamma = {G}. Its only contrasts set the input x, whose assigner is background. No edit replaces a block of Γ, so the rule refuses the account, even though G does the work (delete G and the intervention no longer moves y). Moving Ix into Γ only makes the verdict UNSETTLED, and line 129 forbids moving background "in order to obtain a verdict". Line 729 does not name this case.

- **Evidence:** `f4_f5_refusals.py`, the lines beginning "F4:".
- **How settled:** shown by a script.

**F5. Kind B (refusal).** The words concerned are "replaces no component that assigns such a port" (line 354).

Take an account whose contrasts edit the rule that assigns the queried port. Line 178 says a rule application is "variable under edits to the rule". In the case, G: y = x is edited to y = 1 − x, and the account is refused. Line 729 names only a component that "constrains a port the query reads without assigning it". In an equilibrium (supply q = p, demand q = 4 − p, query p), shifts of either curve are refused whichever curve is said to assign p. So the classic explanation of a price by a shift in supply or demand fails outright.

- **Evidence:** `f4_f5_refusals.py`, the lines beginning "F5:" and "F5b".
- **How settled:** shown by a script. Whether a rule-edit contrast alone makes the account genuine is argued, not shown.

**F6. Kind D (idle).** The words concerned are "replaces no component that assigns such a port and" (line 354).

Given R2, the component that assigns a read port constrains that port on the translated pairs, so the following clause, "none that constrains such a port on the translated pairs", already excludes it. If R2 fails, non-circular dependence fails before the witness is reached.

I enumerated 87,408 organizations (two binary ports, two components, every footprint, relation and assignment, and one single-replacement edit). Removing this clause changed no verdict. Removing R1, R2, the "constrains" clause or the solution clause each changed some verdicts (528, 48, 6,592 and 496 cases).

- **Evidence:** `f6_idle_clauses.py`, all lines.
- **How settled:** argued from the quoted words, and confirmed by a script on that family.

**F7. Kind C (two readings).** Line 354 says "so that the account is unsettled there until that judgment is stated". Line 362 says "The judgment is a declared input of an account claim ...: where it has not been stated, the account is unsettled wherever its verdict depends on it, and a positive verdict on an account states it". Lines 712 and 718 say the same, and line 714 says a verdict depends on a missing input when two ways of supplying it give different verdicts.

On line 354, the judgment is needed only at CARVE pairs. On line 362 with line 714, any account that passes the other clauses depends on the judgment, so the CARVE sentence decides nothing (it is idle). The two readings give different verdicts on F1, case 1: PASS against UNSETTLED.

- **Evidence:** the quotations above.
- **How settled:** argued from quoted words.

**F8. Kind C (undefined terms).** The words concerned are "fixes a port" and "a port from which a port the query reads follows" (line 354).

Neither is defined. Elsewhere "fixed" means functional determination by other ports (lines 146 and 445). The readings give different verdicts: on F1, case 2, `single` and `determines` give PASS while `constrains` gives UNSETTLED. On F1, case 1, the verdict is UNSETTLED only if "a port" is read as "the ports it fixes, jointly".

- **Evidence:** `f1_restater_not_fixing.py`, the lines "case2: ..." and "case1: judgment clause reached only if ...".
- **How settled:** shown by a script.

**F9. Kind C (undefined or circular; wrong side).** The words concerned are "\((a,b)\in C\) ... that removes or replaces a nonempty block of \(\Gamma\)" (line 354).

"Block" is defined only in Part VI: "\(\operatorname{CriticalBlock}(K;W,p)\)" at line 416, and "A block may be critical" at line 419. If "block" means critical block, the definition is circular, because "(S), (B), (D) depend on (E)" (line 718). If it means "nonempty subset", it is an undefined word. Also, a is an edit of the target D, while Γ is a set of components of E. Only τ(a) can replace them.

- **Evidence:** the quotations above.
- **How settled:** argued from quoted words.

**F10. Kind D (idle).** The words concerned are "while preserving the other boundary conditions" (line 354).

Edits only replace components (line 115: "Each edit \(a\) replaces a set of components"). The compared pair (1,b) has "the same boundary". Nothing remains for the clause to preserve, and "the other" has no antecedent.

- **Evidence:** the quotations above.
- **How settled:** argued from quoted words. I did not script it.

## Looked for and not found

- **Overwriting the assigner of y.** I tried a trick in which the restater assigns y. It is excluded, because the assigner of y constrains y.
- **Installing a y-constraint through an idle component.** I tried replacing an idle component with a relation that constrains y. It is excluded, because the replacement relation at the edited pair counts under "constrains ... on the translated pairs".
- **Moving the answer through unsolvability.** This is excluded by the solution clause.
- **Other idle clauses.** R1, R2, the "constrains" clause and the solution clause each change verdicts (F6).
- **Contradiction between line 370 and line 354 for the canonical u = 1.** None: the canonical case is always sent to the judgment (F1, case 0).

## Not reached

- Non-identity transports, where translated pairs and the reading "through \(\pi\) as (A) reads it" can differ from the target's.
- Contracts with several boundaries.
- Composite edits beyond those used above.
- The first sentences of line 354 ("independent boundary conditions", "at the declared grain"), which no script can test.
- A check that cases F1 to F3 also satisfy every other condition of (E) under a non-trivial target.
- "ceases to be determined in the claimed way" for answers that are not single values.
