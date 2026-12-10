---
title: "Later-text audit, report 02: layers, transports, composition and the derivations that rest on them"
created: 2026-12-10
status: draft
method: "LLM-assisted. One auditor read the later text in full and checked every changed or new clause in the Parts named in section 1 against the text's own definitions, its unchanged Parts, the baseline and the open ledger decisions. It ran no kernel, witness or test, gave no machine proof, read the research files behind CFS-S03 and CFS-S06 only through spec 01, and checked the derivations by hand and with one throwaway standard-library script. One sceptic then tried to refute each finding rated serious; the verdicts on report 02 are in this folder. The repository owner has not reviewed this report. Nothing in it is approved, and it contains no amendment wording."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
layer: semantics (audit of the later text; see ADR-0005)
---

# Later-text audit, report 02: layers, transports, composition and the derivations that rest on them

Nothing in this file edits the later text, the baseline, a spec, the kernel or the tests, and nothing in it is approved.

Terms. "The later text" is `semantics/claude_fable_semantics_later_text.md`, and "later line N" is a line of it; "the baseline" is `semantics/claude_fable_semantics.md`, and "baseline line N" is a line of it. "Audit 11" is `semantics/audit/11_later_text_comparison.md`; its section 8 lists thirteen problems, cited as "problem 1" to "problem 13". "The ledger" is `semantics/spec/04_decision_brief.md`. CFS-S01 to CFS-S12 are the candidate strengthenings of spec 01; CP-L1 to CP-L6 are audit 06's six loose spots as the ledger names them; LA-11 is a finding of the stock-take file `semantics/audit/09_revision_stocktake/01_ledger_and_audits.md`. "The script" is `.superpowers/audit/2026-12-10-revision/scratch_audit_B/cfs_b_checks.py`, a throwaway brute-force check written for this report. "The assembled source" is the organization E with its active set Γ and both background sets, from which a second transport now starts (later line 850).

## 1. What was read and what was not

Read in full: the later text, audit 11, the mechanical map, and baseline lines 206 to 296 and 773 to 785. Read in part: the ledger (section 2; B1, B4, B6, B8, B9, X2, X8; section 8), audit 10 (G-01, T-13 to T-15), audit 06 (L1 to L6), the stock-take file (LA-11, LA-16), spec 01 (CFS-S03, CFS-S06, CFS-S09), the outside review's sections 1 to 3 and 7, and spec 03's witness row W1-01.

My Parts are Part IV (later lines 222 to 327) and Part VIII (later lines 475 to 505), Derivations 3, 4, 8, 10 and 11, the category sentences (later lines 33 and 862) and graded composition (later line 398). The social section (later lines 274 to 285) was read only for its bearing on formal clauses; Parts II, III, V, VI and VII were read for definitions only.

## 2. Inventory of changed clauses

| Later lines | What the clause says (at most fifteen words) | Baseline counterpart | Verdict | Finding |
|---|---|---|---|---|
| 244 | Transport tuple, now followed by a comma. | 229 | sound | none |
| 246 | Every active component gets a nonempty anchor. | 232 | sound | none |
| 248 | Admissible forms of the maps are part of the claim. | new | sound with a wording slip | B-12 |
| 248 | A map-class restriction is declared before fidelity is assessed. | new | needs the owner's intent | B-12 |
| 250 | Subnetwork checks use subnetwork background; assembled checks add assembly background. | new | sound | none |
| 250 | Every anchor is nonempty and exposure-complete. | new | sound with a wording slip | B-15 |
| 252 | Second transport starts from the assembled source. | 234 | uses something undefined | B-02, B-04 |
| 252 | Composite anchors each component of F to the anchors of its anchors. | 234 | breaks a derivation or a condition | B-02 |
| 252 | Identity anchors each component to itself, all ports exposed. | 234 | conflicts with another clause | B-02 |
| 254 | Faithful composition needs Derivation 11's conditions and background compatibility. | 234 | sound with a wording slip | B-15 |
| 262 | Population fixed before Derivation 3 is applied. | 240 | needs the owner's intent | B-11 |
| 262 | Population specified by architecture, construction or documented learning arrangement. | new | sound | none |
| 262 | No enlarging or restricting after an unseen result merely to suit it. | new | cannot be checked as written | B-11 |
| 272 | Drops "which is what lets criticism reach it". | 250 | sound | none |
| 274 to 280 | Social and distributed production (auditor C's). | 250 (part) | sound with a wording slip | section 7 |
| 282 | Normal conditions of transports, now under the social heading. | 252 | sound with a wording slip | B-15 |
| 284 | Physical module supplies separate normal operating conditions. | new | conflicts with another clause | B-09 |
| 297 | Fidelity in (R) carries a declared contract pair. | 265 | sound | none |
| 299 | Carrier contract, content contract, and an interpretation between them. | 265 | uses something undefined | B-06 |
| 299 | Content's answers read at the interpreted pairs. | new | conflicts with another clause | B-06 |
| 301 | (R) with fidelity on the carrier contract. | 268 | sound | none |
| 303 | Carrier-contract fidelity exact unless a standard is declared. | 271 | sound | none |
| 305 | Carrier–content relation adds an explicit contract interpretation. | 273 | sound with a wording slip | B-06 |
| 313 | Value domains read under physical normal operating conditions. | 281 | sound | none |
| 317 | Expectation on a selected transport with declared contract and named simulation organization. | 285 | sound | none |
| 320 | Violation: claimed fidelity fails, relative to the same query and target. | 288 | uses something undefined | B-07 |
| 323 | Surprise needs a declared contract larger than the history. | 291 | sound | B-08 |
| 323 | Violation inside the history is designed error or malfunction (unchanged). | 291 | cannot be checked as written | B-14 |
| 398 | Graded composition holds under Derivation 11's conditions. | 367 | sound | B-04 |
| 496 | Metric, nonnegative Lipschitz constant, zero to the zero is one. | new | sound with a wording slip | B-13 |
| 496 | Reactive target: target, maps and errors indexed by step. | new | uses something undefined | B-13 |
| 33 | Category of organizations and faithful transports, under Derivation 11's conditions. | 33 | uses something undefined | B-04 |
| 826 | Content-preserving recoding is not equal tractability. | new | sound | B-10 |
| 834 | Bounded line; leaving transitions excluded from the contract. | 759 | breaks a derivation or a condition | B-01 |
| 834 | Shared-form continuity components; separate initial-state components. | 759 | sound | none |
| 840 | Factored persistence components keep their kind correspondence. | 765 | breaks a derivation or a condition | B-01 |
| 850 | Second transport from the assembled source, faithful on the translated contract. | 775 | uses something undefined | B-02 |
| 852 | Condition 1: anchors nonempty and exposure-complete. | new | sound | none |
| 853 | Condition 2: translated contract inside the second transport's contract. | new | sound | none |
| 854 to 860 | Condition 3: background compatibility on ports the second transport reads. | new | uses something undefined | B-03 |
| 862 | Composite faithful; such transports form a category. | 775 | uses something undefined | B-02, B-04 |
| 864 to 876 | Proof of (F2) and (F1) through background compatibility. | 777 to 783 | sound with a wording slip | B-03 |
| 877 | Identity satisfies (F1) and (F2); composition associative. | 783 | uses something undefined | B-02, B-04 |
| 879 | Pairwise composition; a changing assembly constraint voids the claim. | 783 | sound | none |
| 881 | Consequence restated with background and exposure. | 785 | sound | none |

The inventory has 45 rows.

## 3. Findings

### B-01: Derivation 10's twin-kind claim fails on its own bounded contract

- where: later lines 834, 840 and 844, with the kind relation at later lines 158 to 166.

Later text line 834: "Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell."

- what is wrong: The new kind relation needs a correspondence α of the contract onto itself (later line 158), and its clause 4 makes an edit set a port of the first persistence component exactly when its image sets the matching port of the second. So the pairs setting a thing-1 port and those setting a thing-2 port must be equally many. The first thing moves right and the second rests at cell 5, so the exclusions are asymmetric: displacing the first thing to cell 5 at step 1 leaves the line, displacing the second does not. With single edits (displace to any cell at steps 1 to 3; set velocity to -1, 0 or 1 at steps 1 and 2) the script counts 21 in-line pairs setting thing-1 ports against 22 for thing 2, and 682 against 693 with pairs of edits; with wraparound the counts agree (24 and 24; 825 and 825). So on the contract later line 834 describes, the claim at later line 844 that the two components are of one kind fails.
- severity: serious.
- against: Later line 844 says the extended contract "admits each edit addressed to one thing for the other as well", which may define it as closed under exchange; the script finds such a subcontract (39 of 44 single-edit pairs), but it needs a stated exclusion of in-line pairs whose counterparts leave the line, which later line 834 does not list. The asymmetry comes from the different velocities, not from the unstated value ranges; spec 03 row W1-01 also excludes displacing thing 1 to cell 5.
- ways to repair: state the extended contract as the largest exchange-closed in-line subcontract, with its exclusions; restrict the kind claim to edits both things admit; leave it and say the kind claim needs an exchange-closed contract.
- owner: yes.
- relation: independent of audit 11's problems; touches B1 (CFS-S06), B4 and X1.

### B-02: Composite anchors are undefined when the second transport anchors to background

- where: later lines 252, 850 and 877.

Later text line 252: "it anchors each active component \(m\) of \(F\) to \(\lambda(\lambda'(m))\), with exposed ports \(\partial\lambda(\lambda'(m))\)"

- what is wrong: The assembled source contains E's background components (later line 131), so the second transport may anchor to them, but the first transport's anchor map is defined only on active components (later line 246). Example: E has one port w, active component k (w free) and assembly background g (w = 0); F's one component is anchored to {g}; conditions 1 and 3 can hold while the composite has no anchor. The same gap blocks the identity law: the identity on the assembled source anchors background components to themselves, so composing it after a transport asks for an anchor of a background component. With the added hypothesis that the second transport anchors only inside Γ, the proof goes through (section 4).
- severity: serious.
- against: Later line 252's "each active component m of F" may presuppose anchors among active components; the baseline's source E|Γ also held background (baseline line 299). The fix is one hypothesis, and the claim is undefined, not refuted.
- ways to repair: require the second transport's anchors to lie inside Γ; give the identity the non-background components as its active set; leave it and say composition is defined only for such anchors.
- owner: no.
- relation: confirms problem 10 (first half); touches X2 and A8.

### B-03: The restricted assembled source in condition 3 has three readings

- where: later lines 856, 860 and 875, with later lines 129 to 131.

Later text line 860: "The left side uses the second transport's assembled source and the right side uses the subnetwork relations used by the first transport."

- what is wrong: Part II defines restriction for an organization with a declared background (later line 131), not for the assembled source. If the assembled source keeps E's partition, its restriction to V equals E restricted to V, condition 3 compares a set with itself, and the clause barring assembly constraints is idle. If its backgrounds are dropped, condition 3 bars subnetwork background instead. Only if all its backgrounds count as subnetwork background for the second transport does condition 3 do the stated work; but then the second transport's subnetwork checks include assembly background, which later line 129 reserves for assembled evaluation. In the script's case (a diagonal constraint in D, an assembly-background diagonal in E, one diagonal component in F) the second transport is faithful only on the third reading, where condition 3 fails, as the failing composite requires.
- severity: moderate.
- against: Later line 860 and CFS-S03 point to the third reading. "Exposure-complete", which problem 10 calls undefined, is defined in substance at later line 246.
- ways to repair: define restriction of an assembled organization in Part II; state that the second transport treats the first's backgrounds as subnetwork background; leave it and say which reading the proof uses.
- owner: yes.
- relation: confirms problem 10 (the notation) and corrects it (exposure-complete); touches X2, A7 and A8.

### B-04: The category claim is not typed; closure and associativity follow easily

- where: later lines 33, 398, 862 and 877.

Later text line 862: "Organizations with their contracts, and faithful transports satisfying these conditions between them, form a category with identity transports."

- what is wrong: In a category the target of one arrow is the source of the next. A transport from D to E is followed by one from the assembled source (later line 850), which differs from E when E has components neither active nor background, so the objects and arrows are not stated. With arrows landing on assembled sources, closure follows easily: condition 3 for a composite followed by a third transport concerns only the middle organization and the third transport, so it is the condition for the second and third alone, and condition 2 composes by inclusion; this needs B-02's hypothesis and is not shown. An identity exists if its active set excludes background; asserted, not shown. Associativity holds where both sides are defined (later line 877). Graded composition (later line 398) may use condition 3 at one pair, since it is stated pair by pair.
- severity: moderate.
- against: Later line 33's "under the exposure, background, and scope conditions of Derivation 11" signals a partial structure; no counterexample to closure or associativity was found.
- ways to repair: state the objects and arrows; add the closure argument; leave it and say "category" means the partial structure the conditions allow.
- owner: no.
- relation: corrects problem 11; touches X2.

### B-05: Derivation 3's corollary needs one combining rule for the whole population

- where: later line 786 (unchanged from the baseline).

Later text line 786: "Likewise, if every member's value at a composite edit, under a fixed boundary, is fixed by its values at the factors"

- what is wrong: The corollary concludes that differing survivors exist only at pairs whose decomposition is new to H, which needs every member to combine factor values by the same rule. Read member by member, it fails: two members with value 0 at a1 and 1 at a2 agree on H = {a1, a2}; one takes its composite value from the first factor, the other from the second, so they differ at the composite of two edits in H (checked in the script).
- severity: moderate.
- against: "Is fixed by its values at the factors" can be read as one dependence across the population, under which the corollary holds.
- ways to repair: state that the combining rule is common to the population; restrict the case to members whose values compose as the target's edits do; leave it and say the per-member reading is not intended.
- owner: no.
- relation: independent; touches Attack D (later line 735) and "A mathematical error" (later line 744).

### B-06: The interpretation in (R) is idle and unconnected to the transport's translation

- where: later lines 299, 301 and 712.

Later text line 299: "A declared interpretation \(\iota_{o,c}\) maps each pair of \(C_o\) to the corresponding pair of \(C_c\), preserving identity and the composition needed by the claim."

- what is wrong: The transport already translates carrier pairs to content pairs, and nothing requires the interpretation to agree with that translation. (R) (later line 301) uses neither the interpretation nor the content contract, and tracking (later line 288) uses the transports' translations, so "the content's answers" read at interpreted pairs enter no formal clause; where the translations differ, fidelity is checked at one content pair and the answer read at another. The interpretation is in the dependence order (later line 718) but not among the declared inputs (later line 712).
- severity: moderate.
- against: The interpretation may serve later uses such as accuracy; if it equals the transport's translation on the carrier contract, nothing conflicts.
- ways to repair: require the interpretation to equal the transport's translation on the carrier contract; drop it and the content contract from (R); list it among the declared inputs.
- owner: yes.
- relation: confirms problem 5 and part of problem 12; touches B6.

### B-07: A violation is defined relative to a query that fidelity does not mention

- where: later lines 319, 320 and 374.

Later text line 320: "a **violation** occurs when the claimed fidelity of \(t\) fails at \((a,b)\) on \(C_t\), relative to the same query and target;"

- what is wrong: (F1) and (F2) mention no query (later line 374), so "relative to the same query" acts only if a violation is a failure of question fidelity (A) at the pair, a wrong expectation. A transport failing (F1) at a grouping the query does not read fails fidelity while its expectation is right, a violation (and, outside H, a surprise) on the first reading and neither on the second. Where the query reads only solutions and is induced through the map (later line 348), (F2) at a pair gives (A) there, so wrong expectations are violations on both readings.
- severity: moderate.
- against: The expectation at later line 319 and the surprise in Derivation 10 suggest the second reading is meant.
- ways to repair: define a violation as failure of question fidelity at the pair; drop "relative to the same query"; leave it and say fidelity failure suffices.
- owner: yes.
- relation: confirms problem 6; touches B9.

### B-08: Derivation 4 still glosses the contract as what the world admits

- where: later lines 792, 213, 323 and 836.

Later text line 792: "strictly smaller than the contract \(C\) of changes the world admits."

- what is wrong: Surprise is now defined on a declared contract (later lines 317 and 323), and every contract is a declared subset of the admitted changes (later line 213), so the gloss is wrong. The claim still holds: surprise needs a pair of the declared contract outside H, so H is strictly smaller than the declared contract and hence than the admitted changes. But the consequence (later line 796) speaks of any change outside the history, while a change outside the declared contract cannot surprise. Derivation 10 calls the re-emergence a surprise (later line 838) without declaring the contract of the transport selected on H_0 (later line 836).
- severity: moderate.
- against: The proof does not use the gloss.
- ways to repair: align Derivation 4 with later line 323; declare the Derivation 10 transport's contract; leave it and say the gloss is informal.
- owner: no.
- relation: confirms problem 3; touches B9 and CP-L4.

### B-09: Two rules for limit and malfunction disagree in one direction

- where: later lines 282, 284, 305 and 636.

Later text line 305: "A failure outside the normal conditions is a **limit**, not a malfunction."

- what is wrong: Later line 305 classifies tracking failures by the transport's normal conditions (later line 282): inside, designed error or malfunction; outside, a limit. Later line 636 says a failure under conditions the physical organization was not organized to meet "is a limit". A pair inside the transport's history but outside the physical operating conditions is then both. The other direction is no conflict: later line 636 says only that a failure under the physical conditions "can be" a malfunction.
- severity: moderate.
- against: Later line 636 may classify failures of physical tasks, not of tracking; later line 284 calls the fields separate.
- ways to repair: state which classification wins; confine later line 636 to physical task failures; leave it and record both.
- owner: yes.
- relation: confirms problem 7 and corrects it (one direction only).

### B-10: Equivariance needs the new declared inputs transported too

- where: later lines 824 and 826, with later line 248.

Later text line 824: "Transporting all carriers, relations, transports, histories, and contracts along structure-preserving bijections preserves (E), (G), (P), (EK)."

- what is wrong: An account claim now carries a map class (later line 248), a background partition, possibly a setting and a standard; Derivation 8 transports none of them. A map class fixed by description or resource (later line 248 allows both) need not be label-free: with one port valued 0 to 3 on each side, π the identity and the class the monotone maps, a non-monotone relabelling of E's values carries π outside the class, so the transported claim is no longer admissible.
- severity: moderate.
- against: "Transports" may include the class of admissible transports, and "structure-preserving" may preserve what the class uses; then the claim holds.
- ways to repair: list the declared inputs among what is transported; require map classes stated invariantly; leave it and say resource-defined classes are not covered.
- owner: no.
- relation: independent; touches X8 and B10.

### B-11: The population's timing rule is analyst-relative and motive-relative

- where: later lines 262 and 668.

Later text line 262: "It may not be enlarged or restricted after an unseen result merely to make the result appear determined or surprising."

- what is wrong: "Fixed before Derivation 3 is applied" ties the population to the analyst's act, not to the unseen result, so a population fixed after the result and before the derivation passes. The next sentence closes this only for changes made "merely" to obtain a verdict, a test of motive, whereas later line 65 catches scope-protection by statement, not intention, and normal conditions are fixed "before any later failure" (later line 282).
- severity: moderate.
- against: "Before Derivation 3 is applied" may mean before the result is known.
- ways to repair: tie the fixing to the time of the unseen result; state the rule as one of record without "merely"; leave it and say the timing is the analyst's.
- owner: yes.
- relation: independent; touches B8 (CP-L3) and T-13.

### B-12: The map-class clause permits a restriction but requires no declaration

- where: later lines 248, 356 and 712.

Later text line 248: "A map class may be restricted by physical, computational, descriptive, or resource constraints, but the restriction is declared before fidelity is assessed"

- what is wrong: A restriction is optional and only timed; an unrestricted class "can make a fidelity result uninformative" but that result gets no verdict. Later line 356 leaves an assessment unsettled for an undeclared map class "on which the verdict depends", and every existence claim over transports depends on it, so either all such claims without a declared class are unsettled or the default is unrestricted; the text does not say.
- severity: minor.
- against: Audit 11's "map class declared first" is right for restricted classes; leaving triviality to criticism may be deliberate.
- ways to repair: name the default class; list the map class as an input of every fidelity claim; leave it and say an unrestricted class is allowed and uninformative.
- owner: yes.
- relation: independent; touches X8.

### B-13: The step-indexed (T2) bound is not stated, and one convention is misplaced

- where: later lines 493 and 496.

Later text line 496: "the Lipschitz constant is nonnegative, with \(0^0=1\) at the initial step."

- what is wrong: The convention is needed in the sum's first term at every step from 1 on, not only at the initial step: with a zero-Lipschitz model whose one-step defect is 1, the error after one step is 1, which the bound gives only with the convention in the sum (checked in the script). For a reactive target the constants are indexed by step but the single-constant formula is kept; the step argument gives a product-and-sum bound the text does not state.
- severity: minor.
- against: Using the suprema of the step constants recovers the stated formula when they are finite.
- ways to repair: state the step-indexed bound; place the convention in the sum; leave it and say suprema are meant.
- owner: no.
- relation: independent; touches B1 (CFS-S09) and X3.

### B-14: "A violation inside H is designed error or malfunction" is not derived

- where: later lines 305 and 323 (both unchanged from the baseline).

Later text line 323: "A violation inside \(H\) is designed error or malfunction, not surprise."

- what is wrong: Designed error and malfunction are failures of tracking at target pairs (later line 305); a violation is a fidelity failure at a pair of the transport's own contract (later line 320). A violation at a pair of H that is not the coupling image of a target pair (later line 288) is neither, and the text does not say that "within the normal conditions" means the coupled pair lies in H.
- severity: minor.
- against: As a gloss on the usual case, where every pair of H is a coupling image, it is harmless.
- ways to repair: state that pairs of H are coupling images; reword as the usual case; leave it and say so.
- owner: no.
- relation: independent; touches B9.

### B-15: Port sets and placement differ between Part IV and Derivation 11

- where: later lines 246, 250, 254, 282 and 854.

Later text line 254: "the source relations used by the second transport agree, on the exposed anchor boundary, with the relations used by the first transport at the corresponding subnetwork."

- what is wrong: Part IV states compatibility on the exposed anchor boundary for every active U; Derivation 11 states it on every intermediate port the second transport reads, for every nonempty U. "Exposure-complete" (later line 250) is not tied to the sentence at later line 246 that defines it. The formal paragraph on normal conditions (later line 282) sits under the heading "Social and distributed production".
- severity: minor.
- against: The two port sets agree on the only use the proof makes of them.
- ways to repair: use one port set in both places; point "exposure-complete" to later line 246; move later line 282 under "Provenance".
- owner: no.
- relation: corrects problem 10 (on exposure-complete); touches X2.

## 4. Derivations

For Derivation 11, (F1) at U with anchor set V was re-derived by projecting the first transport's (F1) at V onto the second's exposed ports, substituting by condition 3 and applying the second's (F1) at U.

| Derivation | Verdict | Reason in one sentence | Finding |
|---|---|---|---|
| 3 (later line 780) | holds with an extra hypothesis | The unchanged claim is sound; its corollary's composite case needs one combining rule across the population. | B-05 |
| 4 (later line 790) | holds as stated | Surprise needs a pair of the declared contract outside H, so H is strictly smaller than the declared contract and the admitted changes; only the gloss is wrong. | B-08 |
| 8 (later line 822) | holds with an extra hypothesis | Map classes, background partitions, settings and standards must be transported with the data. | B-10 |
| 10 (later line 832) | fails | The kind claim at later line 844 fails on the bounded contract (21 against 22 port-setting pairs); the occupancy runs, the structural failure of occupancy predictors and the swap argument check out. | B-01 |
| 11 (later line 848) | holds with an extra hypothesis | Holds when the second transport anchors inside Γ, the restricted assembled source has a fixed reading and (F1)'s right side is read on the ports of U; no counterexample under those. | B-02, B-03 |
| Category (later lines 33, 862) | the proof has a gap | Closure and identity follow easily once arrows are typed and B-02's hypothesis holds; associativity is shown; the typing is not stated. | B-04 |
| Graded composition (later line 398) | holds with an extra hypothesis | Holds pair by pair with condition 3 at the pair; an uncountable contract needs measurable fidelity sets and pair translation. | B-04 |

## 5. The comparer's problems

| Problem | Verdict | Reason in one sentence | Finding |
|---|---|---|---|
| 3 | confirmed | Derivation 4 still glosses its contract as the changes the world admits, though its claim survives. | B-08 |
| 5 | confirmed | Nothing ties the interpretation to the transport's translation, and (R) uses neither it nor the content contract. | B-06 |
| 6 | confirmed | (F1) and (F2) mention no query, and the two readings give different verdicts when the expectation is right. | B-07 |
| 7 | corrected | Only a pair inside the transport's history and outside the physical operating conditions gets two classifications. | B-09 |
| 10 | corrected | The composite anchor and the restricted assembled source are undefined, but "exposure-complete" is defined in substance at later line 246. | B-02, B-03, B-15 |
| 11 | corrected | Closure follows because condition 3 concerns only the middle organization and the second transport, and its pairwise use is sound; the gaps are typing and anchors in background. | B-04 |

Ledger. B1: CFS-S06 is carried, as audit 11 says, but on the contract it describes it breaks the twin-kind claim it was meant to secure (B-01), and CFS-S09's time index in (FC) is not carried (B-13). B6: the text settles whose contract (the carrier's), as audit 11 says, but the added interpretation is not a rule carrying a content contract back to the carrier and does no formal work (B-06). B8: the timing is analyst-relative and the prohibition rests on motive, so it does not match the rule for scopes as the ledger's option describes (B-11). X8: "declared first" holds only for a restricted class; no class must be declared and the trivial result gets no verdict (B-12). On B4, B9 and X2 I agree with audit 11; the outside review's test that the empty-anchor case be proved or disproved is not met, since the text excludes it.

## 6. What the later text gets right

- The category sentence is no longer unconditional (later lines 33, 254, 862), answering LA-11 and the review's item 1.2.
- Derivation 11's proof is valid under a fixed reading and one added hypothesis, and the script's diagonal case shows condition 3 rejecting the kind of composite CFS-S03's witness built.
- Graded composition (FC) is sound pair by pair.
- (R) now says fidelity is checked on the carrier's contract (later lines 299 to 301) closing the core of CP-L1.
- Surprise names its transport and contract (later lines 317 and 323), closing the first half of CP-L4.
- The population is part of the claim and fixed before Derivation 3 (later lines 262 and 668), a first answer to CP-L3.
- (T2) states its metric, nonnegative Lipschitz constant and convention, and its bound is correct under them.
- Derivation 10's bounded line removes the wraparound and clamping ambiguity and keeps its occupancy runs exact.

## 7. Seen in other Parts

- Part V, later lines 332 to 336: with subnetwork background in (F1), the right side lives on more ports than the left side's image, so a projection onto the ports of U is needed.
- Part II, later line 131: restriction is not defined for an assembled organization (B-03).
- Part XII, later line 636: conflicts with later line 305 in one direction (B-09).
- Social section, later line 276: "boundary" may mean a system boundary or a boundary condition.

## 8. What this audit did not check

It gives no harness verdict and did not check the kernel, IR, witnesses or tests. It did not read the research witnesses behind CFS-S03 and CFS-S06, gave no machine proof of Derivation 11, and counted Derivation 10's contract only for displacement and velocity edits under one choice of values. It did not audit other auditors' Parts or problems other than 3, 5, 6, 7, 10 and 11.

## 9. Questions only the owner can answer

1. In Derivation 10, is the extended contract meant to be closed under exchanging the two things, even where that drops in-line edits?
2. May a second transport anchor to background components of the assembled source, and if so, what is the composite's anchor?
3. Does the restriction of an assembled organization keep its assembly background?
4. Is the interpretation in (R) meant to equal the transport's own translation of pairs?
5. Is a violation a failure of fidelity, or a failure of the expectation at the pair?
6. Where a transport's normal conditions and the physical operating conditions disagree, which classification of a failure wins?
