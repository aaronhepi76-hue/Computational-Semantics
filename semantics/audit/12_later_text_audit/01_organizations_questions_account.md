---
title: "Later-text audit, report 01: organizations, questions and the account"
created: 2026-12-10
status: draft
method: "LLM-assisted. One auditor read the later text in full and checked every changed or new clause in the Parts named in section 1 against the text's own definitions, its unchanged Parts, the baseline and the open ledger decisions. No kernel, witness or harness code was run, Derivation 11 and the Parts assigned to the other auditors were not re-derived, and the brute-force checks cover only the small finite cases named in the findings. One sceptic then tried to refute each finding rated serious; the verdicts on report 01 are in this folder. The repository owner has not reviewed this report. Nothing in it is approved, and it contains no amendment wording."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
layer: semantics (audit of the later text; see ADR-0005)
---

# Later-text audit, report 01: organizations, questions and the account

Nothing in this file edits either text, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read and what was not

Terms. The later text is `semantics/claude_fable_semantics_later_text.md` and the baseline `semantics/claude_fable_semantics.md`; a later line is a line of the first, a baseline line of the second. Audit 11 is `semantics/audit/11_later_text_comparison.md`; its section 8 lists thirteen problems, called here problem 1 to problem 13. The ledger is `semantics/spec/04_decision_brief.md`. Spec 01 is `semantics/spec/01_cfs_strengthening_proposals.md`, whose candidate strengthenings are CFS-S01 to CFS-S12. The review is the imported `07_prioritized_revisions.md`. Subnetwork background and assembly background are the two sets of later line 129; E|U and E|⟨Γ⟩ are the two restrictions of later line 131.

Read in full: the later text, audit 11, the change map, the ledger's section 2 and the items named in the task, audit 10's sections 2 to 9, stock-take report 01, spec 01's CFS-S01 to CFS-S09, and the review. For each rewritten block in my Parts I read the baseline passage it replaced (baseline lines 103 to 202, 297 to 373, 421 and 683 to 731).

My Parts are II, III, V, VI (unchanged), VII, Derivations 1, 2, 5, 7 and 9, and substantive question construction (later lines 565 to 572) as far as Derivation 5 and Attack E rest on it. I searched the whole later text for each changed notion: the two restrictions, background, unsettled, roles and masking, kinds, the in-scope query, the setting index, scope and restating.

Seven small cases were checked by brute force in `.superpowers/audit/2026-12-10-revision/scratch_audit_A/audit_a_cases.py` (standard library only; the harness was not imported). Cases 1 to 7 there are cited below by number.

## 2. Inventory of changed clauses

| Later lines | What the clause says (at most fifteen words) | Baseline counterpart | Verdict | Finding |
|---|---|---|---|---|
| 111 | The organization tuple carries a declared background pair | 110 | sound | none |
| 117 | An unsupplied relation is unstated, not the full relation | 119 | sound | A-08 |
| 129 | Background split into disjoint subnetwork and assembly sets, fixed first | new | sound with a wording slip | A-14 |
| 131, first sentence | D\|U adds subnetwork background; D\|⟨U⟩ adds both sets | new | sound | none |
| 131, visibility | Background touching active ports is recorded and never moved for a verdict | new | sound | none |
| 131, last sentence | In transport checks a solution set includes subnetwork background | new | conflicts with another clause | A-01, A-10 |
| 142 to 145 | Masking compares the composite of a_u and a_m with a_m | 140 | uses something undefined | A-09 |
| 146, boundary | A declared fixed boundary may serve as the masker | new | sound | none |
| 146, collider | No observational selection on a downstream collider | new | sound | none |
| 146, unknown | Without a comparison, the masked role is unknown, not absent | new | uses something undefined | A-08, A-09 |
| 158 | Correspondences used as isomorphisms have inverses | new | sound with a wording slip | A-13 |
| 162 to 163 | Footprint bijection and full value bijections | 152 | sound | none |
| 164 | Exact replacement alignment | 152 | sound | none |
| 165 | Exact port-setting alignment with target sets | 152 | uses something undefined | A-13 |
| 166 to 168 | Signature agreement through the product bijection | 152, 155 | sound | none |
| 170 | Kind is an equivalence; signatures form a category | 158 | sound with a wording slip | A-13 |
| 189 | The question tuple gains the setting index ζ_p | 177 | needs the owner's intent | A-12 |
| 197 | ζ_p is an organization; a factor is changed or fixed | new | cannot be checked as written | A-12 |
| 203 | Public agreement and group output are different questions | new | sound | none |
| 209 | Contributors recorded; final formulator not presumed constructor | new | sound | none |
| 219, first sentence | Missing scope, setting or relation leaves the assessment unsettled | new | conflicts with another clause | A-03, A-08 |
| 219, second sentence | Stated-but-unjustified exclusion distinguished from silent exclusion | new | needs the owner's intent | A-05 |
| 219, third sentence | No rescue by choosing the missing input from the answer | new | sound | none |
| 330, restrictions | E\|U has subnetwork background; E\|⟨Γ⟩ has both | 299 | sound | none |
| 330, ground removed | Errors in idle parts do not count; the ground is dropped | 299 | conflicts with another clause | A-11 |
| 336 | Singleton (F1) includes subnetwork background | 307 | breaks a derivation or a condition | A-01, A-10 |
| 340 | (F2) on E\|⟨Γ⟩ | 312 | sound | none |
| 342 | Kind correspondence deferred to Derivation 1's conditions | 315 | breaks a derivation or a condition | A-01 |
| 346 to 348 | In-scope solutions; π assessed there; induced-query condition | 317 | uses something undefined | A-06 |
| 350 to 352 | (A) read on the assembled candidate; no stronger requirement | 320, 323 | sound with a wording slip | A-06 |
| 354, assembled | Non-circularity evaluated on the assembled candidate | 325 | sound | none |
| 354, restatement | A restating component stays a restatement beside a genuine account | new | uses something undefined | none (ledger A5, A6) |
| 354, separation | Non-restatement and the block witness are separate requirements | new | sound | none |
| 356 | Undeclared setting or map class leaves the assessment unsettled | new | sound with a wording slip | A-08, A-12 |
| 378 | The anchoring argument is exact only under Derivation 1's conditions | 351 | breaks a derivation or a condition | A-01 |
| 382 | Composition claim made conditional on Derivation 11 | 355 | sound | none |
| 386 | A standard's measure has w(C) > 0 | 359 | sound | none |
| 392 to 396 | The uncovered region and its relative measure are reported | new | sound | none |
| 398 | Graded composition conditional on Derivation 11's conditions | 367 | sound | none |
| 407 (unchanged) | Supports restrict E with the named background fixed | 379 | conflicts with another clause | A-07 |
| 449 | (I2) with f̄ on attainable readings; empty Z allowed | 421 | sound | none |
| 565 | Local difference between the constructed and the closest prior contract | new | uses something undefined | A-04 |
| 567 to 570 | Four clauses for a substantive difference | new | cannot be checked as written | A-04 |
| 572 | Inert additions fail every clause; no weaker empty baseline | new | breaks a derivation or a condition | A-04 |
| 756 | Derivation 1's proof adds a background sentence | 693 | breaks a derivation or a condition | A-01 |
| 760 to 766 | Corollary hypotheses: single anchor, bijections, alignments | 695 | breaks a derivation or a condition | A-01 |
| 768 | Kind is an exact isomorphism class, not a label | new | sound | none |
| 800 to 804 | Derivation 5 made conditional on substantive construction | 727 to 731 | cannot be checked as written | A-04 |

## 3. Findings

Ledger check. Where audit 11 says the later text takes a position, I agree for A2, A4, A5, A6, A8, A9, B3, X3 and X15. I disagree, or find the position does not do what the option describes, for A3 (A-03), A7 (A-01: option 3 is taken, but it breaks Derivation 1), A11 (A-09), A12 (A-06), X1 (A-01), X4 (A-04) and, within B1, CFS-S02 and CFS-S03 together (A-01), CFS-S03's Part VI clause (A-07), CFS-S04 (A-09), CFS-S05 (A-06) and CFS-S07's replacement (A-04).

### A-01: Singleton background breaks Derivation 1 and its corollary

- **where:** later lines 131, 336, 342, 378, 756 and 760 to 766.

Later text line 756: "For a single component \(k\), the left-hand side is its signature, read at the translated pairs."

- **what is wrong:** Later line 336 puts subnetwork background into every singleton (F1) check, and later line 131 puts the target's subnetwork background into the anchors' solution set. The signature (K) at later line 156 is still the bare relation L_k, so the left side of Derivation 1 for one component is no longer its signature. Counterexample (case 1): target port u in {0,1} with component j equal to {0}; model port w in {0,1} with component k equal to {0,1} and a subnetwork background component equal to {0}; one anchor, identity maps; contract {(1,b0), (set0,b0)}, where set0 replaces j and k and sets u and w to {0}. (F1) and (F2) hold at both pairs and all three corollary hypotheses hold, yet L_j(1) is {0} and L_k(1) is {0,1}, so k and j are not of one kind. A variant with the background on the target side fails the same way. The claims at later lines 342 and 378 (that (F1) gives each component its anchor's signature, and that there is no third case) fail on the same example.
- **severity:** serious.
- **against:** Later line 756 adds that the background discipline is the same on both sides, which may be meant to restrict the corollary to organizations without background; spec 01's own CFS-S03 notes that the singleton relation equals the solution set only when no subnetwork background constrains the component. Neither text states this as a hypothesis.
- **ways to repair:** keep singleton checks free of background (ledger A7 option 2); add a no-background hypothesis to the corollary; redefine the signature as the relation joined with its background.
- **owner:** yes.
- **relation:** confirms problem 1; ledger A7, X1, B1 (CFS-S02 with CFS-S03); review 1.1.

### A-02: Derivation 2's kind conclusion fails for the same reason

- **where:** later lines 772 to 774.

Later text line 772: "then corresponding components are of one kind across that correspondence."

- **what is wrong:** Derivation 2 is unchanged, but its second part cites Derivation 1, which now needs single anchors, full value bijections and replacement and port-setting alignment. Derivation 2 states only same anchors, port bijections and a correspondence that respects structure. Counterexample (case 2): with the target of A-01, candidate E has k equal to {0,1} plus background {0}, and candidate E' has k' equal to {0}, with the same anchor, an identity port bijection and an identity contract correspondence. Both satisfy (F1), (F2) and (A) with the query reading the port, yet k and k' are not of one kind.
- **severity:** serious.
- **against:** Respects its structure could be read to include every hypothesis of Derivation 1; the background failure remains on any reading.
- **ways to repair:** state Derivation 1's hypotheses in Derivation 2; repair A-01 first; leave it and say so.
- **owner:** no.
- **relation:** independent (extends problem 1); X1; register T-03; Attack C (later line 731) names Derivations 1 and 2.

### A-03: A missing scope is also a silent exclusion, with two verdicts

- **where:** later lines 213, 219, 356 and 372.

Later text line 219: "A missing scope, an undeclared setting on which the question depends, or an unstated component relation leaves the corresponding assessment unsettled."

- **what is wrong:** A scope is needed only when the contract leaves out admitted changes, and a stated scope is what makes a contract one (later line 213). So a missing scope is a contract that leaves out admitted changes without a stated scope. That is also what later line 219 calls a silent exclusion: one found only by comparing the claim with the target's admitted changes. Later line 219 makes the first unsettled, while later lines 356 and 372 make the second fail non-vacuity. Account then comes out unsettled on one clause and false on the other. The ledger's A3 option 3 needed the two cases kept apart, so the position audit 11 records is not cleanly taken.
- **severity:** serious.
- **against:** A missing scope may mean that the target's admitted changes are not supplied, so no comparison can be made; the text never says so.
- **ways to repair:** state which governs when both descriptions apply; define a missing scope as an unsupplied admitted set; leave it and say so.
- **owner:** yes.
- **relation:** independent (adjacent to problem 9); ledger A3; stock-take LA-4; register T-11.

### A-04: Substantive question construction does not separate padding from finding

- **where:** later lines 565 to 572, 740 and 800 to 804.

Later text line 572: "An inert addition or relabelling fails every clause because removing it leaves the inquiry unchanged."

- **what is wrong:** By (Q) at later line 193, Ans_p(a,b) is 𝒬(D,a,b), which does not depend on C, so removing an added pair changes the answer profile only by shrinking its domain. Clause 1 is then met by every added pair, or by none if profiles are compared on shared pairs. Clause 3 is met by every added pair, since each pair is a test (later line 542). In case 7 (target y equal to x), adding a no-op replacement edit removes a candidate that translates it as setting y, and adding an intervention on y removes the reversed candidate, so clause 4 read loosely is met by both. Later line 572's claim is asserted, not derived: on every reading I tried, the clauses either admit padding or reject a genuine new contrast, and Attack E's exclusion (later line 740) inherits this.
- **severity:** serious.
- **against:** Clause 4 asks for a change in the target coupling or obligations, not in the pairs, so the loose reading may not be meant. And Build's rule that filling a format with a value of its own kind is not a nontrivial binding (later line 555) may already reject padding, though it would equally reject a genuine added pair for a selected or induced format. The review asked for a witness and a near-neighbour control; none is given.
- **ways to repair:** tie substantive to a stated change in which candidates pass, with a padding witness and a control; test Build first, as the review asked; leave it and say so.
- **owner:** yes.
- **relation:** independent; ledger X4, B1 (CFS-S07 replaced); register G-03; comparer's problem 12 names closest prior contract undefined.

### A-05: A stated-but-unjustified exclusion is a defect no condition reads

- **where:** later lines 213, 219 and 356.

Later text line 356: "every admitted edit excluded from \(C\) is excluded by a stated scope, not silently."

- **what is wrong:** An exclusion stated without a reason is stated, so it meets non-vacuity. No other conjunct of (E) consults the reason, and later line 213 supplies no certifying rule, so (E) can hold. Later line 219 calls the case a defect. Its last sentence says neither kind of exclusion is converted into a successful account by back-filling, which leaves open whether an un-back-filled one is an account. The label therefore changes no verdict.
- **severity:** moderate.
- **against:** A recorded, criticizable defect beside a successful account may be deliberate (later line 213; register T-11 treats scope as a choice of theory).
- **ways to repair:** state that such an account holds with a recorded defect; make the reason a declared input whose absence leaves the verdict unsettled; leave it and say so.
- **owner:** yes.
- **relation:** confirms problem 9; ledger A3; register T-11.

### A-06: The in-scope query clause is typed on valuations

- **where:** later lines 193, 246, 348, 352, 382, 451 and 467.

Later text line 348: "if two in-scope target valuations have the same image, they must have the same query answer for the induced query to be well-defined."

- **what is wrong:** (Q) is an operation on D, its solutions and its components at a pair, but the new condition asks for the query answer of a single valuation. Part VII's own examples have set-level queries: the skew-symmetric answer is the absence of invertible matrices in the family (later line 467), and identification computes a fibre (later lines 201, 451). For these the condition cannot be applied, and reading a query through π stays undefined. The union over pairs also forces agreement across pairs, although 𝒬(D,a,b) may read the pair. Separately, (F1) applies π to subnetwork values outside the in-scope solutions: the example at later line 382 translates 0 and 2 although the only solution is 1 (case 4).
- **severity:** moderate.
- **against:** The baseline already left reading through π undefined (baseline line 323); CFS-S05's state observable makes the condition well typed for valuation-wise queries, and the later text kept its typing without it.
- **ways to repair:** define the induced query for set-level operations; restrict the clause to valuation-wise queries and say so; state that the in-scope restriction governs only (A).
- **owner:** no.
- **relation:** confirms problem 4; ledger A12, B1 (CFS-S05).

### A-07: Part VI's restriction is not tied to the two restrictions

- **where:** later lines 131, 407 and 410.

Later text line 407: "let \(E|W\) retain the commitments in \(W\) with the named background fixed"

- **what is wrong:** Part VI is unchanged, so which of later line 131's restrictions a support uses is left to a declared restriction operation (later lines 407 and 712). Nothing requires that operation, at W equal to Γ, to reproduce Account(𝓔). Case 3: target u with components {0,1} (anchor) and {0} (unanchored); model w with active k equal to {0,1} and an assembly background component {0}. Account holds, but if E|Γ is read as line 131's subnetwork restriction, (F2) fails, so Γ is not a support. The monotone and block theorems would then concern a verdict other than Account.
- **severity:** moderate.
- **against:** The restriction is expressly a declared input, so an assessor can declare the assembled restriction; the baseline's E|Γ carried all background.
- **ways to repair:** name the assembled restriction in Part VI; require the declared restriction at Γ to agree with Account; leave it and say so.
- **owner:** no.
- **relation:** corrects problem 2; B1 (CFS-S03's Part VI clause not carried); X15 untouched.

### A-08: Unsettled has no rule for combining with failed conditions

- **where:** later lines 117, 146, 219, 356, 360, 410 and 714.

Later text line 714: "where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted."

- **what is wrong:** Later line 714 gives a rule at the level of verdicts, so (E) need not be three-valued. Missing is how an unsettled conjunct combines with a false one, and what supports (S), critical blocks (B) and boundaries (D) are when Account is unsettled for some W. The rule also over-reports: if the target's one component is unstated with u in {0,1} and the model allows {0,1,2} under the identity map, (F2) fails for every completion, yet later line 219 says unsettled.
- **severity:** moderate.
- **against:** Reading unsettled as undefined under a strong-Kleene conjunction would settle the combination; the text may intend that.
- **ways to repair:** state the combination rule; say that a verdict fixed by every completion is given; carry unsettled into Part VI.
- **owner:** yes.
- **relation:** corrects problem 8; ledger A3, A4, A11.

### A-09: The masked-role rule depends on the undefined word masks

- **where:** later lines 139 and 142 to 146.

Later text line 146: "Where the contract supplies no such comparison, the masked role is unknown rather than absent."

- **what is wrong:** Unknown applies only when the contract lacks a comparison with the masking port, but which port masks a dependence is what the test is meant to find. In the collider case (an output equal to u XOR v, no edit setting v), a reader who does not already know v masks has no rule for reporting unknown rather than absent. The first bullet (later line 139) still lets a_u set further ports: with u and w independent, an edit setting both makes w downstream of u. CFS-S04 required a_u to set u alone, defined assigning by cylinder sets and put (1,b) in every contract (stock-take LA-9); the later text carries none of these.
- **severity:** moderate.
- **against:** Audit 10 lists masks as undefined wording in the baseline (its section 7), and the unknown verdict is still a clear gain on the collider case once the masker is known.
- **ways to repair:** quantify over candidate masking ports; require a_u to set u alone; leave it and say so.
- **owner:** no.
- **relation:** independent; ledger A11, B1 (CFS-S04); stock-take LA-8, LA-9.

### A-10: The right side of (F1) can live on more ports

- **where:** later lines 131, 332, 334 and 336.

Later text line 336: "For a single component \(k\), the right-hand side is its own relation together with any declared subnetwork background that constrains it."

- **what is wrong:** Sol of E|U is a set of valuations on the ports of U and of the subnetwork background, while the left side of (F1) lands on V_U through φ_U. When a background component has a port outside V_U, the two sides lie in different product spaces and cannot be equal. Later line 332 also says the left side imposes the anchors' constraints, while later line 131 adds the target's subnetwork background.
- **severity:** moderate.
- **against:** A projection onto V_U is the obvious reading, and the baseline's (F2) already compared π[Sol_D] with a restriction on fewer ports.
- **ways to repair:** project the right side onto V_U; align later line 332 with line 131.
- **owner:** no.
- **relation:** independent; ledger A7.

### A-11: Dropping the ground makes the idle-part sentence conflict with Part VI

- **where:** later lines 330, 332 and 433; baseline line 299.

Later text line 330: "An error in a part that does no work does not count against the account (Part I)."

Baseline line 299: "They are evaluated on \(E|\Gamma\), so an error in a part that does no work does not count against the account (Part I)."

- **what is wrong:** Without its ground, a part that does no work can be read in Part VI's sense: a member of Γ outside every minimal support. But (F1) checks every grouping of Γ, so an error in such a part fails the account, and Part VI's interference case (later line 433) keeps it failing. The sentence holds only if a part that does no work means one outside Γ and the background.
- **severity:** minor.
- **against:** Part I (later line 91) gives the intended sense, and the baseline reading is available.
- **ways to repair:** restore a ground naming the two restrictions; leave it and say so.
- **owner:** no.
- **relation:** independent; audit 11 section 6 notes the removal.

### A-12: The setting index has no place in the contract or in (E)

- **where:** later lines 189, 197, 356, 712 and 716.

Later text line 197: "A claim that a social factor matters must admit a change to it or mark the factor as fixed background."

- **what is wrong:** ζ_p is a separate organization, but C ranges over the edits of D and background belongs to 𝒢_D, so a change to a setting factor cannot be admitted in C unless the factor is part of D, which the text never says. No conjunct of (E) reads ζ_p; a setting can change an Account verdict only through later line 356's unsettled rule.
- **severity:** moderate.
- **against:** The factors may be meant as components of D, with ζ_p marking which ones; audit 11 section 5 item 2 already asks for a witness in which a verdict changes with ζ.
- **ways to repair:** state that setting factors are part of D; say how ζ's edits enter C; leave ζ as an index only and say so.
- **owner:** yes.
- **relation:** independent; ledger A3, X12, X13; Attack F (later line 742).

### A-13: Kind wording uses undefined target sets and one-way correspondences

- **where:** later lines 123, 158, 165 and 170.

Later text line 165: "an edit sets a port \(v\) to a target set \(S_v\subseteq X_v\) exactly when its image sets \(f(v)\) to \(g_v[S_v]\)"

- **what is wrong:** Setting a port to a target set, and the component that assigns a port, are not defined; CFS-S04 defined both by cylinder sets. A correspondence sends port-setting edits to port-setting edits in one direction only, so its inverse need not be a correspondence. A bijection may send a deletion to an edit that sets a port, and on an infinite contract a shift can do this within one organization. Symmetry at later line 170 then needs the unstated assumption that the inverses of later line 158 are correspondences.
- **severity:** minor.
- **against:** On a finite contract a self-correspondence preserves port-setting both ways, and later line 158 likely intends the inverse to be a correspondence.
- **ways to repair:** define target sets; make port-setting preservation two-way.
- **owner:** no.
- **relation:** independent; ledger X1, B1 (CFS-S02, CFS-S04).

### A-14: Background is not said to be disjoint from the active components

- **where:** later lines 129, 131 and 407.

Later text line 129: "The two sets are disjoint and fixed before assessment."

- **what is wrong:** The two background sets are disjoint from each other, but nothing says either is disjoint from Γ. A component in both Γ and the subnetwork background stays in every E|U, so removing it in a Part VI support or a critical block changes nothing.
- **severity:** minor.
- **against:** Later line 131's wording, active components together with background, suggests the two sets are distinct.
- **ways to repair:** state disjointness from Γ.
- **owner:** no.
- **relation:** independent; ledger A8.

## 4. Derivations

| Derivation | Verdict | Reason in one sentence | Finding |
|---|---|---|---|
| 1 (later line 750) | fails | The display holds trivially, but the singleton sentence and the corollary fail when subnetwork background constrains the component or its anchor (case 1); it holds with the extra hypothesis that none does. | A-01 |
| 2 (later line 770) | fails | Agreement of answers and matches holds by (A) and (F2), but the kind conclusion fails on case 2 and cites Derivation 1 under weaker hypotheses than Derivation 1 now needs. | A-02 |
| 5 (later line 798) | the proof has a gap | The step that makes a contract a D in the sense of (O) gives no value domains or relations; the step saying Deploy, Build and New apply does not say what target a represented contract has under (R); and the substantive test is not shown to separate a genuine case from padding; no counterexample to the existence claim was found. | A-04 |
| 7 (later line 814) | unchanged and unaffected by the changes | It uses Derivation 5 only for building C′ with a construction witness, which the new condition does not touch, and the historical index of Part VIII is unchanged. | none |
| 9 (later line 828) | unchanged and unaffected by the changes | A function of equal inputs gives equal outputs; the wiring instance checks (case 6: both output x1 or x2, and holding u1 at 0 gives 1 and 0). | none |

## 5. The comparer's problems

| Problem | Verdict | Reason in one sentence | Finding |
|---|---|---|---|
| 1 | confirmed | Case 1 meets (F1), (F2) and every corollary hypothesis, yet the component and its anchor are not of one kind. | A-01 |
| 2 | corrected | Part VI does make the restriction a declared input (later lines 407 and 712); the defect is that nothing ties it to the two restrictions or makes Γ a support exactly when Account holds (case 3). | A-07 |
| 4 | confirmed | The well-definedness condition needs a query answer per valuation, while (Q) and Part VII's skew and identification examples use set-level answers. | A-06 |
| 8 | corrected | Later line 714 gives unsettled at the level of verdicts; what is missing is the rule for combining it with failed conjuncts and its effect on Part VI. | A-08 |
| 9 | confirmed | A stated exclusion without a reason passes non-vacuity and no other conjunct reads the reason, so calling it a defect changes no verdict. | A-05 |

## 6. What the later text gets right

- (I2) at later line 449 is correct: identification on every attainable reading is equivalent to a factorization on g[Z], empty when Z is. Case 5 found no mismatch over all small cases, against eight for the baseline's total f̄. This closes the (I2) half of ledger X3, stock-take LA-12 and review item 1.3.
- The five-clause kind relation (later lines 160 to 170) closes stock-take LA-10's replacement-alignment gap when there is no background, and Derivation 1's corollary now says it is not claimed without its hypotheses (later line 766).
- Later line 117 separates an unstated relation from a deleted one, as ledger A4 option 2 describes.
- Masking is now interventional and refuses observational selection on a collider (later line 146), with unknown rather than absent when no comparison exists; this fixes CFS-S04's false positives and takes A11 option 2 once the masker is known.
- One definition of the two background sets (later lines 129 to 131) serves Parts IV and V, as review item 1.2 asked, and forbids silent moves between roles.
- (A) is assessed on in-scope solutions (later lines 346 to 352), which follows ledger A12 option 1 and drops the full-domain test that audit 05 found over-rejects.
- Later line 354 keeps both non-restatement and the block witness and says they are separate, matching the review's warning not to reduce non-circularity to block removal.
- The uncovered region of a graded standard (later lines 392 to 396) follows CFS-S08 almost word for word and ledger B3 option 1, and the new w(C) > 0 makes the relative measure defined.

## 7. Seen in other Parts

- Derivation 10 (later line 840) gives the persistence components the signature of things by Derivation 1, which holds only if no subnetwork background constrains them (A-01).
- Derivation 11 (later line 852) anchors through λ(λ′(m)), undefined when λ′(m) holds background components of E|⟨Γ⟩, and the (F1) step for t at V needs V to be active; this agrees with problem 10.
- Part 0 (later line 33) says components no admitted change separates are one kind, which the five-clause relation qualifies (problem 13).
- Build (later line 555) treats filling a format with a value of its own kind as no nontrivial binding, which would reject a genuine added pair as readily as padding (A-04).
- Part IV (later line 246) defines π on the stated scope, which bears on the in-scope reading of A-06.

## 8. What this audit did not check

- Problems 3, 5, 6, 7 and 10 to 13 of audit 11, except where noted in section 7.
- Derivation 11, Parts IV and VIII to XV beyond the uses of my notions, and Derivations 3, 4, 6, 8, 10 and 11.
- Proofs for infinite contracts. The brute-force cases are small finite witnesses, not proofs; case 7 tests three hand-chosen candidates only.
- Whether Build already rejects padding (section 7), which the review asked for first.
- The kernel, the IR and the specs against the later text, which are auditor D's.
- The sceptic's pass, which is reported separately.

## 9. Questions only the owner can answer

1. Should subnetwork background join singleton (F1) checks, given that this breaks Derivation 1's corollary, or should singletons stay bare?
2. When a contract leaves out admitted changes and states no scope, is the verdict unsettled or a failure of non-vacuity?
3. Is an exclusion stated without a reason compatible with a successful account, or does it block one?
4. Are the factors of the setting index ζ_p part of the target D, so that their changes can enter the contract?
5. What should make an added difference in a contract substantive: a change in which candidate accounts pass, or something else?
6. Should an unsettled conjunct beside a failed one give a failed account?
