---
title: "CFS revision, batch 1 (the base): analysis"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent read the later text in full, re-checked every finding of the batch that no sceptic had judged, trying first to refute it, sorted the standing findings into determined repairs and questions for the owner, and set out the options for each question with their consequences and a recommendation. It ran no kernel code and no test, so every expected kernel result in it is read from the code and the audit and waits for the hand-off runs. It contains no amendment wording. No second agent has checked it, and the repository owner has not reviewed it. Nothing in it is approved."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 1 (the base): analysis

Nothing in this file edits the later text, the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read and what was not

Read in full: the later text (lines 1 to 882); audit 12's index, its report 01 (organizations, questions, Account) and its report 04 (code and specs); the sceptics' verdicts on reports 01, 02 and 04; the batch-1 findings of reports 02 (B-01) and 03 (C-03). Read in part: the revision design (sections 3, 7, 8 and 10); the decisions ledger (section 2, items A7, A8, A11, B1, B4, C7 and X1, and section 8); audit 11 (section 8 and its rows on A7, A11, X1 and B1); audit 10's register entry T-03; the baseline at lines 125 to 160, 295 to 316, 345 to 352, 688 to 705 and 755 to 775. In the code I read, without running anything: `derive_roles` and `DerivedRolesResult` in `kernel/roles.py`, `check_boundary_baseline_closure` in `kernel/algebra_checks.py`, `_intersecting_subnetwork_bg`, `check_f1_single_subset` and `verify_f1_portfolio` in `kernel/f1_portfolio.py`, `check_f2_and_tau` and `check_account` in `kernel/f2_a_nc_nv.py`, and the builders `build_collider_trap`, `build_xor_masker`, `build_bg_cex` and `build_derivation10_S1_variant` in the test builders.

Not read: the audit scripts of reports 02 and 03 beyond B-01 and C-03; specs 00 to 03 except where the audit quotes them; the research notes and verification records; the rest of the kernel; the test suite beyond the two tests named in section 13. No literature was consulted, and none is needed: every claim here is about the two texts and the code.

Three scripts were written for this analysis under `semantics/spec/05_revision/batch_1/scripts/`, each encoding small finite cases of the later text's definitions and printing one line per claim: `b1_roles_cases.py` (27 claims; R1.1 to R1.3, W1.2), `b1_background_kinds.py` (22 claims, with an exhaustive universe of 288 one-port cases; R1.4, W1.1, W1.5, W1.6, W1.10) and `b1_deriv10_exchange.py` (18 claims at three velocity ranges; R1.5). Each exits 0 with every claim holding.

## 2. Every finding of the batch

| Id | Judged by a sceptic | Status | Kind | Question or repair | Reason in one sentence | Script |
|---|---|---|---|---|---|---|
| A-01 | yes | stands | question for the owner | R1.4 | The single-component check joins subnetwork background while the signature stays bare, so Derivation 1 and its corollary fail on a two-value case. | `b1_background_kinds.py` |
| A-02 | yes | stands with correction | question for the owner | R1.4 (background part), W1.7 (replacement part) | Derivation 2's kind conclusion fails through Derivation 1's background failure and, apart from it, because its hypotheses omit replacement alignment. | `b1_background_kinds.py` |
| A-07 | no | stands | determined repair | W1.6 | Part VI's restriction does not say which of Part II's two restrictions a support uses, and one reading makes the support verdict at the full set differ from Account. | `b1_background_kinds.py` |
| A-09 | no | stands | question for the owner | R1.2 (masking), W1.2 (first bullet) | The unknown verdict needs a rule for when a port masks, and the first downstream bullet lets the tested edit set further ports. | `b1_roles_cases.py` |
| A-10 | no | stands | determined repair | W1.5 | With background joined, the right side of (F1) lives on more ports than the left, so the equation cannot hold without a projection. | `b1_background_kinds.py` |
| A-11 | no | stands with correction | determined repair | W1.4 | The idle-part sentence has lost its ground, but the conflict is with the reading of Part VI's supports, which Part I's own sense of the phrase already rules out. | none |
| A-13 | no | stands | determined repair | W1.3 | Target sets are undefined and port-setting preservation runs one way, while the inverses and the isomorphism class presuppose both ways. | none |
| A-14 | no | stands | determined repair | W1.1 | Nothing says background is disjoint from the active components, and a shared component makes removal in Part VI change nothing. | `b1_background_kinds.py` |
| B-01 | yes | stands with correction | question for the owner | R1.5 | On the bounded line the two things' port profiles differ, so the twin-kind claim holds only on an exchange-closed contract the derivation does not list. | `b1_deriv10_exchange.py` |
| C-03 | no | stands with correction | determined repair | W1.9 | Part 0 still says that kinds are nothing over and above response, which the five-clause relation no longer gives, though the audit's own example is a change addressed to one component and not the other. | none |
| D-03 | yes | does not stand | none | none | The later text is explicit that a masked role can be unknown; the kernel's want of an unknown field is a code divergence already recorded as ledger item A11 (section 13). | `b1_roles_cases.py` |
| D-05 | no | stands | code only | none | The IR has no place for a target's own background, which the later text gives every organization. | none |
| D-06 | no | stands with correction | determined repair | W1.5 (text part); code part is code only | The text's three statements of the join reduce to one once the projection is stated, and the kernel's chained join differs from the full join only on an unsatisfiable disconnected component. | `b1_background_kinds.py` |
| D-07 | no | stands | determined repair | W1.8 | Derivation 10's kind claim needs the initial-state components to be outside subnetwork background, which the text does not say. | none |
| D-08 | no | stands | code only | none | The kernel skips a masker that the edit on u moves; the later text has no such proviso and its verdict on the hand case is correct. | `b1_roles_cases.py` |
| D-12 | no | stands | question for the owner | R1.1 | Whether a role comparison may read a pair the contract does not admit is unsettled, and the two kernel modes answer it differently. | `b1_roles_cases.py` |
| N1-01 | no (new) | stands | determined repair | W1.10 | The left side of (F2) lives on all the target's translated ports and the right side on the assembled organization's ports, so (F2) also needs a projection. | `b1_background_kinds.py` |

The four findings a sceptic judged keep the sceptic's verdict. For A-01 I re-ran the case in `b1_background_kinds.py` and found nothing to add to the verdict; the exhaustive one-port universe finds 16 counterexamples to the corollary of Derivation 1 as the later text states it. For A-02 the sceptic's correction (the gap is replacement alignment, not a single anchor) is adopted, and its two parts go to different places. For B-01 the sceptic's port-profile argument is reproduced at three velocity ranges by `b1_deriv10_exchange.py`. For D-03 one remark is added in section 3 under A-09: under the recommended option of R1.2 the Collider Trap's w on u is unknown rather than, as the sceptic read it, not downstream; this does not change the verdict, which concerns the kernel.

## 3. The re-checks

Each re-check below first tries to refute the finding, then states what survives.

### A-07: Part VI's restriction is not tied to the two restrictions

Attempt to refute. Part VI calls the restriction a declared operation, and later line 712 lists it among declared inputs. If an assessor is free to declare the assembled restriction, nothing is wrong: the assessor declares it and Account and the support verdict at the full set agree. Against this, Part VI's own notation is the notation Part II now uses for the subnetwork restriction.

Later text line 407: "For \(W\subseteq\Gamma\), let \(E|W\) retain the commitments in \(W\) with the named background fixed"

Part II (later line 131) gives the symbol E|U the meaning of U together with subnetwork background, and Part V (later line 330) repeats that meaning. A reader who takes Part VI's E|W in that sense evaluates (F2) on an organization without assembly background. The script builds the audit's case 3 (a target with an anchored component allowing both values and an unanchored one allowing 0; a model whose active component allows both and whose assembly background allows 0). Account's (F2), on the assembled organization, holds; Part VI's (F2), read with the subnetwork restriction, fails; so the full set of active commitments is not a support although Account holds. The monotone and block theorems would then be about a verdict that is not Account. The refutation fails because the defect is not that the operation is undeclared but that the notation chosen for it already means something else.

Status: stands. The repair is fixed by the text's own structure: Part VI's restriction should keep both background sets in their roles, so that the support verdict at the full set is Account. That is W1.6. It does not choose a theory; Part VI's sentence at later line 410 defines supports as the sets on which Account holds, so the only reading that makes (S) a statement about Account is the one that evaluates Account as Part V does.

### A-09: The masked-role rule depends on the undefined word masks

The finding has two halves, and they come apart.

First half: which port masks. Attempt to refute. Perhaps the word masks is informal and the comparison of later line 142 is simply tried for every port other than u; that is a rule a checker can follow when some comparison shows dependence. It does not settle the verdict when none does: the dependence may be absent, or masked by a port the contract never holds, and line 146 makes the second unknown. Nothing inside the contract tells the two apart unless one reads off the relations which ports would mask (a structural reading) or treats every untried holding as a possible mask (a contract-only reading). The script shows the two readings give different verdicts on the Collider Trap: on the structural reading, w (which copies v) is absent as a dependent of u, and up (which is u XOR v) is unknown; on the contract-only reading both are unknown, because v is never held. They agree on the XOR witness (w downstream under both). So the first half stands: the text does not fix which reading it means, and the two give different verdicts on a suite witness. It goes to the owner as R1.2.

Second half: the first bullet. Attempt to refute. Later line 135 defines an input by an edit that sets the port alone, and line 142's masker sets u′ without setting u; perhaps setting u at line 139 is meant in the same sense. But line 139 asks only for some edit that sets u, and the script's case (u and w independent; an edit that sets both u and w) satisfies it literally, so w comes out downstream of u although no dependence exists. With the tested edit required to set u alone, the spurious verdict disappears under both readings of the first half. Both kernel modes already require it (`_edit_sets_port_alone`). The refutation fails on the letter, but the repair is fixed by the text: line 135 already uses alone for the same notion. That is W1.2.

Status: stands, split between R1.2 and W1.2.

### A-10: The right side of (F1) can live on more ports

Attempt to refute. The baseline's (F2) already compared π of the target's solutions with a restricted organization on possibly fewer ports, so the text may be relying on an implicit projection, and later line 332 says the left side is projected onto the anchors' exposed ports and then translated, which lands it on V_U. But (F1) at later line 334 projects only the left side. The solution set of E|U is a set of valuations on the ports of U together with the ports of whatever subnetwork background it retains. When a background component has a port outside V_U, the two sides are subsets of different product spaces and cannot be equal as sets. The script builds such a case: unprojected, the equation fails for want of a common space; projected onto V_U, the two sides agree.

The finding's second point (later line 332 imposes the anchors' constraints, while later line 131 adds the target's subnetwork background) is a gap of statement, not a conflict: line 131 is explicit, and line 332 should say the same where (F1) is stated.

Status: stands. The repair is a projection of the right side onto V_U and a statement that the anchor side includes the target's subnetwork background, as line 131 already says. That is W1.5, which also takes the text part of D-06.

### A-11: Dropping the ground makes the idle-part sentence conflict with Part VI

Attempt to refute. The sentence refers the reader to Part I.

Later text line 330: "An error in a part that does no work does not count against the account (Part I)."

Part I (later line 91) gives the sense: what cannot count as explanation is an error in the very dependence alleged to do the work. A part that does no work in Part I's sense is a part that is not alleged to do work, that is, one outside the active commitments and outside the background that the checks join. On that sense the sentence is true: (F1) and (F2) never evaluate such a part. The conflict the audit describes arises only on a different sense, Part VI's outside every minimal support; a member of Γ outside every minimal support is still alleged to do work, so (F1) still checks it and the interference case (later line 433) keeps the failure.

Baseline line 299: "They are evaluated on \(E|\Gamma\), so an error in a part that does no work does not count against the account (Part I)."

The baseline's ground made the sense explicit; the later text removed the ground when it split the restriction in two. So the refutation half succeeds: the sentence is not false on the sense Part I fixes. What survives is that, with the ground gone and Part VI's supports in the same Part, the sentence invites the wrong sense.

Status: stands with correction. The correction is that the sentence is ambiguous, not false, and the conflict with Part VI exists only on a reading Part I already rules out. The repair is to restore a ground, naming the two restrictions, so the sentence says which parts are outside every check. That is W1.4. Severity minor, as the audit had it.

### A-13: Kind wording uses undefined target sets and one-way correspondences

Attempt to refute. On a finite contract, a one-to-one map of the contract onto itself that sends port-setting edits to port-setting edits also sends non-port-setting edits to non-port-setting edits, by counting; so for self-correspondences on finite contracts the one-way clause is two-way. And target set may be read as the set of values the replacing relation leaves the port.

Later text line 158: "Correspondences used as isomorphisms have inverses; their composition is the correspondence composed in the obvious order."

The counting argument fails between two different contracts, which line 158 explicitly allows (of the same or different organizations), and on infinite contracts within one organization. In both cases a correspondence can send a non-port-setting edit to a port-setting one, and its inverse is then not a correspondence. Line 158 says correspondences used as isomorphisms have inverses, and line 170 derives symmetry from inverse correspondences and calls a kind an isomorphism class: both presuppose that the inverse is again a correspondence, which needs the clause to run both ways. For target sets: clause 4 (later line 165) quantifies over the target set S_v, and nothing in Part II defines which subset of X_v an edit sets a port to. The reading the set of values the replacing relation leaves the port is natural, but a replacing relation on several ports can constrain v jointly with others, and then there is no single such set unless the relation is a cylinder over v.

Status: stands. The repair is to define a target set as the set of values a port-setting edit's replacing relation imposes on the port, with port-setting meaning that the replacing relation is a cylinder on that port, and to make the preservation of port-setting edits run both ways. That is W1.3. It does not change what the theory claims, because lines 158 and 170 already claim the consequences that need these.

### A-14: Background is not said to be disjoint from the active components

Attempt to refute. Later line 131 says that the restriction retains U together with the subnetwork background, which suggests two distinct sets, and later line 129 says the background sets are declared and fixed before assessment. But neither excludes a component lying in both Γ and a background set; joining two sets is a union whether or not the sets overlap. The script builds a component that is both active and subnetwork background and shows that removing it from W leaves E|W unchanged, so a Part VI support or a critical block that removes it changes nothing.

Status: stands. The repair is a statement that both background sets are disjoint from the active components. That is W1.1. Nothing in the later text uses an overlap.

### C-03: Part 0 still equates inseparable components with one kind

Attempt to refute. The audit's example has two components j and j′ with the full relation, a contract with the identity and an edit a that replaces j by the same full relation and leaves j′. The audit says no change separates them by response, and the five-clause relation fails at replacement alignment. But the edit a is addressed to j and not to j′: it replaces one and not the other. On the ordinary sense of separate an edit that acts on one component and not on the other is an admitted change that separates them, even though it does not move the solutions. So the example does not show that two components no admitted change separates can fail to be one kind; it shows that separate in Part 0 has to mean something finer than move the solutions differently.

Later text line 33: "Two components no admitted change can separate are one kind at that level, whatever labels anyone attaches to them"

What survives is the other sentence on the same line: that a kind is no more than how a component responds to the changes its level admits. Under the five-clause relation, kind depends also on how the contract's edits are addressed (replacement alignment) and on the footprint and value bijections; response alone, in the sense of the solutions under change, does not settle it. Later line 61 makes the same claim in its reply to the operationalism grievance, and later line 59 relies on it.

Status: stands with correction. The correction is that the defect lies in the sentence equating a kind with response and in its echoes, not in the sentence about components no admitted change separates, which remains true if separation is read as failing one of the five clauses. The repair is to state Part 0's kind criterion as the body's five clauses. That is W1.9, and its exact scope follows whichever option R1.4 takes, since R1.4 decides whether the body's kind criterion reads the bare relation or the relation joined with background.

### D-05: The target's own background has no place in the IR

Attempt to refute. No witness gives the target a background, and the background could be folded into each anchor. Folding changes what the anchors are, and line 131 reads the anchors with the target's own subnetwork background, so such a target cannot be represented faithfully. By reading, `CandidateAccountIR` carries the two background lists and `OrganizationIR` does not.

Status: stands, as code only. The text is clear and consistent once W1.5 states the anchor side; the IR cannot express it. The kernel run K1.1 notes that the A-01 variant with background on the target side cannot be built for this reason.

### D-06: Which background joins (F1), and on which ports, is stated three ways

Attempt to refute. Line 131 joins all subnetwork background; line 336 joins only background that constrains the singleton; the kernel joins the background connected to the set's ports through shared ports (`_intersecting_subnetwork_bg`). These differ only when some joined component makes a difference. If constraining, at line 336, means changing the projection onto the component's ports, then a background component that shares no port and is satisfiable does not constrain, and the three agree. They disagree only when a disconnected background component is empty at some pair: the full join is then empty and the chained join is not. The script builds that case: an edit empties a background component on a port no active component touches, at a pair where the target as a whole has no solutions (so (F2) still holds) while the anchor alone allows both values. The full join gives an empty right side against a nonempty left side, so (F1) fails; the chained join ignores the emptied component, and (F1) passes.

So the text's three statements reduce to one (the full join of line 131, with line 336's constraining read as changing the projection), once the projection of A-10 is stated: under the full join, a satisfiable disconnected component changes nothing after projection, and an unsatisfiable one empties the whole restricted organization, which is what line 131 says. The difference with the kernel's chained join is then a code divergence on a degenerate case.

Status: stands with correction. The correction is that the text's three statements are not three rules but one rule stated without its projection; the text part goes to W1.5, and the chained join is code only. Whether the chained and full joins differ on any suite witness is item (b) of section 10 and run K1.6.

### D-07: Derivation 10's twin kinds rest on an unstated background placement

Attempt to refute. Later line 129 names input components among assembly background, and an initial state is plausibly an input; the derivation also says the initial-state assignments are separate components that are not fused into the laws. On that reading the initial states are assembly background, the singleton checks of the persistence components join nothing, and the kind claim is unaffected by background.

Later text line 840: "the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws."

But being unfused with the laws says they are separate components, not which background set they belong to, and Derivation 10 never says. If they were subnetwork background, line 336 would join each persistence component with its own initial state in its singleton check, the joined relations would differ (cell 1 against cell 5), and under any reading of R1.4 that lets background enter the kind criterion (option B) the twins would not be of one kind; under option C the corollary would not be claimed for them. The harness already places them in assembly background (W1-04a's builder), so code and the natural reading agree; only the text is silent.

Status: stands. The repair is to say in Derivation 10 that the initial-state components are not subnetwork background. That is W1.8. It is needed under R1.4's options B and C, and harmless under option A.

### D-08: The kernel's interventional masking adds a proviso no text states

Attempt to refute. The proviso guards against downstream maskers, which the later text's ban on observational selection on a collider also targets; and the audit's counterexample was not run. The script runs it: u′ copies u, w is u XOR u′, the edits are set u to 1, set u′ to 0, their composite, and set w to 0. The composite gives w equal to 1; set u′ to 0 alone leaves w free. By later line 142 the comparison shows dependence, so w is downstream of u, under both readings of R1.2. This verdict is correct on the relations: w does depend on u once u′ is held. The ban at later line 146 concerns selecting on a downstream collider, which an edit that sets u′ is not: it is a port-setting intervention, which line 146 expressly allows.

Status: stands, as code only. The text needs no change; the kernel's proviso is a remnant of the baseline and is not in the later text. Run K1.4.

### D-12: The strengthened mode's boundary-baseline closure is not in the later text

Attempt to refute. The first bullet compares a pair with the unedited organization at the same boundary; perhaps the comparison only needs (1, b) to be well defined, which it always is because the interpretation fixes every component's relation at every pair. On that reading the contract need not contain (1, b), and the later text matches strict mode. Against this, three sentences tie the comparisons to the contract.

Later text line 146: "A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer."

Later line 142 requires the composite to be admitted by C, and later line 191 says the contract is the set of pairs the claim ranges over. A boundary that fixes a masker v is exactly a boundary b1 whose relation holds v; comparing (a_u, b1) with (1, b1) is then a boundary-masker comparison, and line 146 allows it only when the contract admits both. The script shows that on the Collider Trap with a boundary b1 fixing v to 0, the dependence of up on u is shown when (1, b1) is in the contract and not established when it is missing (under the reading that the compared pairs must be in the contract), while reading the reference regardless gives the dependence in both cases. So the text's own boundary-masker rule settles the case where b fixes a masker, but the first bullet in general does not say whether (1, b) must be admitted. The refutation fails: the point is open, and the two kernel modes take different sides.

Status: stands, as a question for the owner. That is R1.1.

### N1-01 (new): (F2)'s two sides can live on different ports

While checking A-10 I tested (F2) at later line 340 the same way. Its left side is the image under π of the target's solutions, on all of the model's ports that π reaches; its right side is the solution set of the assembled organization, on the ports of Γ and of the two background sets. A port of E that belongs to no active and no background component is reached by π but absent on the right. The script builds such a case: unprojected, the two sides lie in different spaces; projected onto the assembled organization's ports, (F2) holds. The baseline has the same form, so this is inherited, not introduced.

Status: stands; minor; determined repair W1.10 (project the left side of (F2) onto the ports of the assembled organization). It is the same repair as W1.5 on the other side of the other equation.

## 4. Questions for the owner

The five questions are listed in the order of their dependence. R1.1 and R1.2 concern the roles of Part II; R1.3 depends on R1.2; R1.4 concerns background and kinds; R1.5 depends on R1.4 only through the repair W1.8.

### R1.1: Must every pair a role comparison reads be in the contract?

**Question.** When the definition of downstream compares an edited pair with the unedited organization at the same boundary, must that unedited pair be in the contract, or may it be read from the interpretation whether or not the contract admits it?

**Settles.** D-12. It also fixes how the first downstream bullet (later line 139) and the boundary masker (later line 146) relate.

**Depends on.** Nothing. It interacts with R1.2: under R1.2's contract-only option, a comparison the contract does not supply leaves the role unknown, so this question decides which comparisons count as supplied.

**Evidence of the owner's intent.** Three sentences tie role comparisons to the contract. Later line 142 requires the masking composite to be admitted by C. Later line 191 says the contract is the set of pairs the claim ranges over. Later line 146 allows a boundary to play the masker only when the contract admits both comparisons.

Later text line 146: "Where the contract supplies no such comparison, the masked role is unknown rather than absent."

Against these, the first bullet itself writes the comparison as a solution set at (1, b) without saying that (1, b) is admitted, and later line 191 guarantees only the baseline pair at the base boundary. A comparison at a boundary that fixes a masker is the same comparison whether one calls it the first bullet or the boundary-masker case; the text restricts it in the second guise and not in the first.

**Option A.** Every pair a role comparison reads must be in the contract. A comparison whose reference pair is missing is not supplied; the role it would have shown is then not established (unknown, under R1.2's option A). This makes the first bullet and the boundary-masker case agree.

Cost: a contract that uses several boundaries must list the unedited pair at each, or the roles at those boundaries stay unestablished. The strengthened mode's error turns into a verdict that the role is not established, instead of a refusal; strict mode's verdicts at boundaries without their reference pair change.

**Option B.** The reference pair is read from the interpretation whether or not the contract admits it. This is what strict mode does. The boundary-masker clause of later line 146 then needs a reason why its requirement that the contract admit both comparisons applies when the first bullet's does not.

Cost: two descriptions of one comparison get different admissibility rules; and a role can rest on a pair the claim does not range over, against later line 191.

**Option C.** Make the contract closed under the reference pairs a well-formedness condition: for every boundary used, the unedited pair at that boundary is in the contract, and a contract without it is ill-formed. This is close to strengthened mode, which raises an error.

Cost: it adds a condition on contracts that the text does not state anywhere, and it turns an incomplete contract into a refusal rather than an unsettled role, which sits less well with later line 714's rule that a missing input leaves a verdict unsettled.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 142, 146 and 191 each tie a comparison to what the contract admits, and option A is the only one under which the first bullet and the boundary-masker case, which can be the same comparison, get the same rule. Option C reaches the same verdicts where the contract is complete but refuses where line 714 points to unsettled.

**What would show the recommendation to be wrong.** A statement by the owner that the contract restricts only the edits a claim ranges over, not the references against which an edit's effect is measured; or a case in the suite where option A leaves a role unestablished that the owner regards as plainly shown.

### R1.2: When no comparison shows a dependence, is it absent or unknown?

**Question.** When none of the contract's comparisons shows that one port depends on another, is the dependence absent, or unknown unless the contract has held every port that could mask it?

**Settles.** The first half of A-09 (which port masks), and with it what the unknown verdict of later line 146 is for.

**Depends on.** R1.1 fixes which comparisons count as supplied. R1.3 depends on this question.

**Evidence of the owner's intent.** The later text makes direction a consequence of the admitted edits.

Later text line 148: "The admitted edits give it one, or nothing does."

Later text line 150: "The direction of an organization is a consequence of which edits it admits and how its solutions move under them, not a stipulation about which way an equation is read."

Line 146 adds that a masked role is unknown where the contract supplies no such comparison, and the audit's index records that the later text adopts the ledger's A11 option 2 (report untested dependences separately). These favour a reading on which roles are fixed by what the contract's comparisons show, and on which a dependence the contract never tested is reported as untested. Nothing in the text says how to tell, from inside the contract, that a port would mask.

**Option A.** Contract-only. A dependence is absent only when the contract's comparisons exhaust the ways the other ports could be held: for every set of ports other than u and w, at every combination of their values, and for every value of u, the contract supplies the composite and the holding alone at some boundary, and none of those comparisons shows the dependence. Otherwise it is unknown. (This is how the script encodes it; a weaker exhaustiveness condition, such as holding each port singly, is a variant the owner could choose within option A.) No port has to be identified as the masker in advance. The verdict is computed from the contract's comparisons alone.

Cost: more roles come out unknown. On the Collider Trap, w (which copies v) on u becomes unknown because v is never held, where the D-03 sceptic and the audit read it as not downstream. On the XOR witness nothing changes (w downstream). Neither kernel mode reports unknown, so the kernel needs the unknown list the ledger's A11 option 2 already asks for.

**Option B.** Structural. Whether a port masks is decided by computing, from the supplied relations, what the solutions would be if that port were held, even though no admitted edit holds it. A dependence is unknown only when such a hypothetical holding would show it and the contract does not supply the comparison.

Cost: it reads roles from holdings no admitted edit performs, which sits against later lines 148 and 150; and it needs the relations of components the contract never edits to be supplied, which later line 117 does not guarantee. On the Collider Trap it gives up on u unknown and w on u absent, which is the sceptic's reading.

**Option C.** Declared maskers. The assessor declares, for each role claim, which ports are candidate maskers; the role is unknown when a declared masker is never held, and absent otherwise.

Cost: it adds a declared input to the list at later line 712, which the theory has kept short, and it lets a role verdict turn on a declaration rather than on the admitted edits.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: lines 148 and 150 make direction depend on the admitted edits and on nothing else, and line 146's unknown verdict is about what the contract supplies. Option A is the only option on which every role verdict is computed from the contract's comparisons alone. Its cost is a larger unknown list, which is what A11's option 2 asked for.

**What would show the recommendation to be wrong.** The owner's statement that the Collider Trap's w is meant to come out not downstream of u (the structural reading); or a witness the owner relies on whose absent verdicts option A turns unknown in a way that defeats the witness's purpose. The script shows only the Collider Trap's w changes among the cases it encodes.

### R1.3: What do output and observation give when a downstream role is unknown?

**Question.** When some downstream role that an output or observation needs is unknown, is the output or observation role unknown as well, or is it settled wherever every way of resolving the unknown gives the same answer?

**Settles.** Item (a) of section 10, which the D-03 sceptic raised and no finding states.

**Depends on.** R1.2: under option B fewer roles are unknown, but the question arises under every option. The answer should match how batch 2 answers A-08 (how an unsettled conjunct combines with a failed one in (E)); if the two answers differ, this question is reopened.

**Evidence of the owner's intent.** An output (later line 148) is a port downstream of the other ports of its component, a conjunction over several downstream roles; an observation (later line 150) is a downstream role together with an edit condition. Neither line says what an unknown conjunct gives. Later line 714 says that where an input is missing the verdict is unsettled, and that the semantics says so rather than choosing the input from the verdict wanted. Later line 146 says unknown rather than absent. Both point against turning unknown into a settled answer by choice, and neither forbids giving a settled answer that every resolution agrees on.

**Option A.** A role built from other roles is settled wherever every resolution of the unknown parts gives the same answer, and unknown otherwise. A conjunction with one false conjunct is false; with all conjuncts true, true; otherwise unknown.

Cost: a verdict can be settled although some role it mentions is unknown, which a reader may find surprising. In the script's propagation case (component j with w equal to u XOR v; component k with y copying w; edits setting u, w and y), w on u and w on v are unknown and w on y is false, so under option A w is not an output of j.

**Option B.** Unknown if any part is unknown.

Cost: in the same case w's output role is unknown although one conjunct is false, so a role the contract already refutes is reported as open. The observation of y on u is unknown under both options.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: line 714 forbids choosing a missing input from the verdict wanted, and option A never does that: it gives a settled verdict only where no choice of the missing roles could change it. Option B reports as open what the contract has already settled, which line 148's claim that the admitted edits give direction counts against.

**What would show the recommendation to be wrong.** Batch 2 answering A-08 the other way (an unsettled conjunct makes (E) unsettled even beside a failed one), so that the theory treats three-valued combination differently in two places; or the owner's statement that a role is to be reported only when every role it rests on is settled.

### R1.4: How does background enter the single-component check, and what follows for kinds?

**Question.** With subnetwork background joined in the single-component check of (F1), should the kind relation read the signature with that background, should the single-component check drop the background, or should the claims that (F1) yields kinds be restricted to components on which background makes no difference?

**Settles.** A-01; the background part of A-02; audit 11's problem 1; Attack C's reach (later line 731) and the mathematical-error clause at later line 744 as they bear on Derivations 1 and 2; the claims at later lines 342, 378 and 768; and part of later line 756.

**Depends on.** Nothing in this batch. W1.8 (Derivation 10's initial states) is needed under options B and C, and W1.9 (Part 0's kind criterion) takes its scope from the option chosen. Option A would require batch 3 to re-check condition 3 of Derivation 11 for single components.

**Evidence of the owner's intent.** The later text states the single-component join explicitly and rules out using background selectively.

Later text line 336: "For a single component \(k\), the right-hand side is its own relation together with any declared subnetwork background that constrains it."

Baseline line 307: "For a single component \(k\) the right-hand side is its own relation, \(L_k(\tau(a),\sigma(b))\)."

The change from the baseline is deliberate and comes with the sentence that background cannot be used selectively to make singleton and group checks agree; this is the later text's position on ledger item A7 (option 3). Derivation 1 then says the left side for one component is its signature and that the background discipline is the same on both sides.

Later text line 756: "For a single component \(k\), the left-hand side is its signature, read at the translated pairs."

Read with line 336, line 756 can be taken as identifying the signature with the joined relation, which leans to option B. Line 342 (that (F1) entails each component has its anchor's signature) leans the same way. Against B, the signature (K) at later line 156 is still the bare relation, unchanged from the baseline, and Derivation 1's corollary (later lines 760 to 766) is written as a conditional, withheld when any condition is absent, which is the style of option C. The evidence between B and C is mixed.

**Option A.** Drop background from the single-component check on both sides: the single-component (F1) compares bare relations, as the baseline did.

Cost: it reverses the later text's explicit position at line 336 and contradicts its second sentence, since group checks would join background and singleton checks would not. The script finds that it changes (F1) verdicts: 16 cases in the one-port universe that the later text accepts are rejected. It is what strict mode does for single components. Derivation 11's condition 3 would need re-checking for single components in batch 3.

**Option B.** Read the signature with background: the signature of a component is its relation joined with the subnetwork background that constrains it, projected onto its ports, and the kind relation compares those. Derivation 1's singleton sentence, the claims at lines 342, 378 and 768, and Attack C then stand as stated.

Cost: it changes (K), and with it kind verdicts wherever background constrains a component: the script finds 68 cases in the one-port universe where the bare and joined kinds differ. Kind becomes relative to the declared background partition, so the dependence order at later line 718 changes (kinds would depend on the background partition). The characterisations that read (K) directly (causal assignment and its relatives at later lines 176 to 180, classifiers at line 236, rule relations at line 471) would need checking against the joined signature.

**Option C.** Keep (F1) as line 336 has it and keep (K) bare. Restrict Derivation 1's singleton sentence and corollary, Derivation 2's kind conclusion, and the claims at lines 342, 378, 768 and 59, to components on which background is idle, on the model side and on the anchor side, at every pair of the contract: joining the background leaves the projection of the relation onto the component's ports unchanged. Outside that class the kind claim is not made.

Cost: no verdict changes (the script finds none), but 26 faithful cases in the one-port universe fall outside the corollary, so the reach of the eliminability claim shrinks and Attack C's target narrows to components where background is idle. Line 378's claim that there is no third case, and line 342's entailment, hold only within that class.

**Recommendation.** Option C.

**Basis of the recommendation.** Default: least change. The evidence rules out option A, since line 336 states the join and forbids the selective use that option A would reintroduce. Between B and C the evidence is mixed: lines 756 and 342 lean to B, the unchanged bare (K) and the corollary's conditional form lean to C. Option C changes no verdict and no definition; option B changes (K), the dependence order and every kind verdict where background constrains a component. All three options remove the counterexamples (the script finds none under any of them).

**What would show the recommendation to be wrong.** The owner's statement that line 756 was meant to identify the signature with the joined relation (option B), or that line 336 was not meant to reach single components (option A). A case in the suite where a kind claim the owner relies on concerns a component that background constrains would also count against C, since C withdraws the claim there; run K1.5 bears on one such case.

### R1.5: Is Derivation 10's extended contract closed under exchanging the two things?

**Question.** Is the extended contract of Derivation 10 the part of the in-line edits that is closed under exchanging the two things, with the in-line edits whose exchanged counterparts leave the line listed as stated exclusions, or is the twin-kind claim to be made only on a subcontract, or dropped?

**Settles.** B-01, and with it the later text's position on the CFS-S06 part of ledger item B1.

**Depends on.** Nothing in this batch beyond W1.8, which is needed for the claim under R1.4's options B and C whichever option is taken here.

**Evidence of the owner's intent.** Later line 834 bounds the line and says transitions leaving it are listed as explicit exclusions. Later line 844 then describes the extended contract with a relative clause.

Later text line 844: "Within \(S_1\), the two persistence components are of one kind on the extended contract, which admits each edit addressed to one thing for the other as well"

The relative clause reads as a description of the contract the owner had in mind: one that admits each edit for both things. Line 834 shows the owner wants exclusions stated, not silent. Together they point to a contract closed under the exchange, with what that closure drops stated.

**Option A.** The extended contract is the exchange-closed part of the in-line edits, and the in-line edits it drops are listed as stated exclusions beside the transitions that leave the line. The script finds the drop at velocities from -1 to 1: 5 of 43 in-line single edits (setting the first thing's velocity to 1 at steps 1 and 2; displacing the second thing to cell 4 or 5 at step 1 and to cell 5 at step 2), and 133 of 870 pairs. On the closed part the two things' port profiles match, the part is closed under the exchange, and displacing the first thing (to cell 0 at step 1) stays in it and still separates the relabelled rival, so the rest of Derivation 10 stands.

Cost: the exclusion list grows, and its length depends on the velocity range, which the text does not state (8 dropped singles at -2 to 2, 12 at -3 to 3).

**Option B.** Keep the full in-line contract as the extended contract, and make the twin-kind claim only on its exchange-closed subcontract, saying that on the full contract the ends of the line separate the two things.

Cost: two contracts in one derivation, with the kind claim on one and the other results on the other; the separating role of the line's ends becomes a stated result.

**Option C.** Drop the twin-kind claim from Derivation 10.

Cost: it removes a headline of the derivation and the case CFS-S06 was written for, and leaves the swap edit's invisibility without the within-candidate half of its contrast at line 844.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: the relative clause of line 844 describes an exchange-closed contract, and line 834 asks that exclusions be listed. Option A reads the two together and keeps every result of the derivation (script, at three velocity ranges).

**What would show the recommendation to be wrong.** The owner's statement that the extended contract was meant to include every in-line edit (then option B), or that the ends of the line are meant to break the twinning (then option B or C). A velocity range at which the closed part no longer separates the rival would also count against A; the script found none at the three ranges tried.

## 5. Determined repairs

Each repair below is fixed by the later text's own commitments; none needs the owner's choice. The descriptions say what changes, not how it is worded.

| Id | Findings | Later lines | Kind of change, in one line | Derivations touched | Why it does not change what the theory claims |
|---|---|---|---|---|---|
| W1.1 | A-14 | 129 | State that both background sets are disjoint from the active components. | none | Line 131 already treats active components and background as distinct sets that are joined; nothing uses an overlap. |
| W1.2 | A-09 (second half) | 139 | Require the edit the first downstream bullet tests to set u alone, as the input definition does. | none | Line 135 already requires an input edit to set its port alone, line 142's masker must not set u, and both kernel modes already require it; it removes only a spurious verdict. |
| W1.3 | A-13 | 158, 165, 170 | Define a target set as the set of values a port-setting edit's replacing relation imposes on the port, with port-setting meaning that relation is a cylinder on the port; make the preservation of port-setting edits by a correspondence run both ways. | Derivation 1 (hypothesis 3), Derivation 2 | Line 158 already says correspondences used as isomorphisms have inverses, and line 170 derives symmetry from them and calls a kind an isomorphism class; both need the two-way clause. |
| W1.4 | A-11 (with correction) | 330 | Restore a ground for the idle-part sentence that names the two restrictions, so it says which parts no check evaluates. | none | Part I (line 91) already fixes the sense; the baseline gave the ground; only the restriction's name changed. |
| W1.5 | A-10, D-06 (text part) | 332, 334, 336 | Project the right side of (F1) onto the ports of U; say where (F1) is stated that the anchor side includes the target's subnetwork background, as line 131 says; read line 336's constrains as changing that projection. | Derivation 1 (its display at line 754) | Without the projection the equation compares sets in different spaces and cannot hold; line 332 already projects the left side; line 131 already states the anchor side. |
| W1.6 | A-07 | 407 | Make Part VI's restriction keep both background sets in their roles, so that the support verdict at the full active set is Account; keep it distinct from Part II's subnetwork notation. | the monotone and block theorems of Part VI (their subject, not their proofs) | Line 410 defines supports as the sets on which Account holds, and Part V evaluates Account with both background sets; this makes Part VI say what line 410 already means. |
| W1.7 | A-02 (replacement part) | 772 | State Derivation 1's replacement alignment, port-setting alignment and value-bijection hypotheses among the added conditions of Derivation 2's second part. | Derivation 2 | The proof at line 774 already invokes Derivation 1, whose corollary is withheld without these conditions; the sceptic's case meets every stated hypothesis and fails replacement alignment. |
| W1.8 | D-07 | 834, 840 | State that the initial-state components of Derivation 10 are not subnetwork background (they are assembly background, as inputs are by line 129). | Derivation 10 | The harness already places them so, line 129 already names inputs as assembly background, and line 840's argument needs them outside the persistence components' single-component checks. |
| W1.9 | C-03 (with correction) | 33, 61 | Make Part 0 state the kind criterion as the body's five clauses, in the scope that R1.4's chosen option gives the body, rather than as response alone. | none (Part 0) | Line 57 promises Part 0 states nothing the body does not; the body's criterion is the five-clause relation of lines 160 to 170. |
| W1.10 | N1-01 (new) | 340 | Project the left side of (F2) onto the ports of the assembled organization. | Derivation 2 (its use of (F2)), Derivation 11 (its use of (F2)) | It is the same repair as W1.5 on the other equation; without it (F2) fails for want of a common space whenever a model port lies outside every active and background component. |

## 6. The later text's positions on open ledger items

| Ledger item | Position | Kept, corrected or reversed | By which question or repair | Note |
|---|---|---|---|---|
| A7 | Option 3: subnetwork background joins every (F1) check, single components included (later line 336). | kept, under the recommendation | R1.4 (option C keeps it; option A would reverse it) | The position stands; what follows from it for kinds is what R1.4 settles. |
| A11 | Option 2: a dependence no comparison tests is reported as unknown, not absent (later line 146). | corrected | R1.2, R1.3, W1.2 | R1.2 fixes when unknown applies, R1.3 how it combines in outputs and observations, W1.2 removes the first bullet's spurious verdicts. The kernel still has no unknown list (code only). |
| X1 | Settled another way: the kind relation gets footprint and value bijections, replacement and port-setting alignment (later lines 160 to 170), and Derivation 1 gains a corollary with three hypotheses. | corrected | R1.4, W1.3, W1.7 | The corollary fails with background (R1.4), target sets and two-way preservation are missing (W1.3), and Derivation 2 lacks the hypotheses (W1.7). Hypothesis-drop controls remain code work. |
| B1, CFS-S02 (kinds) | Carried as the five-clause relation and Derivation 1's corollary. | corrected | W1.3, R1.4 | As for X1. |
| B1, CFS-S03 (background) | Carried as the two-set partition and the two restrictions (later lines 129 to 131), with the single-component join. | kept, with corrections | W1.1, W1.5, W1.6 | Disjointness from the active set, the projection, and Part VI's restriction. CFS-S03's Part VI clause, which the later text did not carry, returns through W1.6. |
| B1, CFS-S04 (roles) | Carried as interventional masking with the boundary masker and the unknown verdict, without CFS-S04's cylinder definition, its requirement that the tested edit set u alone, or its closure under (1, b). | corrected | R1.1, R1.2, W1.2, W1.3 | The cylinder definition returns through W1.3, the requirement through W1.2, the closure question is R1.1. |
| B1, CFS-S06 (Derivation 10 twins) | Carried as the twin-kind claim on an extended contract over a bounded line. | corrected | R1.5, W1.8 | The claim holds on the exchange-closed part (R1.5 option A) once the initial states' placement is stated (W1.8). |
| A8 | No position: the later text names what assembly background is (line 129) but says nothing on what may be subnetwork background. | not applicable | none | Stays open in the ledger; W1.8 is one instance of placement, stated for Derivation 10 only. |
| C7 | No position. | not applicable | none | The kernel's chained join is code only (D-06); it differs from line 131's full join only on an emptied disconnected component (section 10, item (b)). |
| B4 | No position: Derivation 10's role witnesses and their contracts are a matter of spec 03 and the tests. | not applicable | none | R1.5 bears on the kind claim, not on the role witnesses W1-02a/b. |

## 7. Register entries

There are none for this batch. No finding of batch 1 is a gap of audit 10's register, and none of the questions above opens one. The only register entry the batch touches is T-03, treated in section 8 as a choice of theory.

## 8. Choices of theory

| Id | Choice | Stays | Note |
|---|---|---|---|
| T-03 | Rivals that agree on a contract stay underdetermined, and the semantics reports this rather than ranking them. | yes | No option of R1.4 or W1.7 moves it: they bear only on Derivation 2's kind conclusion; its agreement part and lines 776 to 778 stand under every option. |

## 9. The problems of audit 11

- **Problem 1 (background enters (F1) but not (K)).** This is A-01, and it goes to R1.4. Under the recommended option C, (K) stays bare and the claims that (F1) yields kinds are restricted to components on which background is idle.
- **Problem 2 (Part VI keeps the old restriction).** This is A-07, and it goes to W1.6.
- **Problem 13 (Part 0 not aligned).** Its first point (later line 33 against the new (K)) is C-03 and goes to W1.9, with the correction stated in section 3. Its second point (line 37 against line 804, questions as inputs) and its third (the constitutive conjecture at line 39 has no social component for Attack F to test) are outside the base and belong to batch 4.

## 10. What the audit left unchecked

**(a) Output and observation under an unknown role.** The D-03 sceptic noted that the output and observation definitions (later lines 148 and 150) are built on downstream and say nothing about an unknown downstream role. I checked it in `b1_roles_cases.py`: in the propagation case, an output conjunction with one false and two unknown conjuncts is false under a reading that settles a verdict wherever every resolution agrees and unknown under a reading that makes any unknown part unknown; an observation resting on an unknown downstream role is unknown under both. The text does not choose, and it goes to the owner as R1.3. No code covers it, since neither kernel mode has an unknown role.

**(b) Whether the chained and the full background joins differ on a suite witness.** Not checked here, since it needs the harness builders, which this analysis does not run. What was checked is the text side: the two joins agree, after projection, unless a joined background component is empty at some pair; the script builds such a case and they then differ. Whether any suite builder has a disconnected background component that some edit empties is run K1.6 in section 12. No recommendation rests on it: the text side of D-06 is W1.5 whatever the run finds, and the chained join is code only.

## 11. Sentences elsewhere that restate what this batch may change

| Later line | What it restates | Follows which question or repair |
|---|---|---|
| 33 | Kinds are nothing over and above response; no admitted change separates means one kind (Part 0). | W1.9, scope from R1.4 |
| 59 | Fidelity finds any separating change; a declared label adds nothing (grievance 1). | R1.4 (option C restricts the eliminability claim it relies on), W1.9 |
| 61 | A kind is what a level's admitted changes can distinguish (grievance 2). | W1.9, scope from R1.4 |
| 79 | A rule and a cause differ in edit-signature (grievance 11). | R1.4, only under option B (signature read with background) |
| 83 | Attack C as the eliminability of kinds (summary of load-bearing claims). | R1.4 |
| 236 | Classifiers and valuators have measurement signatures by (K). | R1.4, only under option B |
| 250 | Faithful transport uses the background discipline of Part II. | W1.5 |
| 342 | (F1) entails each active component has its anchor's signature. | R1.4 |
| 378 | No third case: a same-kind condition is redundant or unevaluable. | R1.4 |
| 407 | Part VI's restriction with the named background fixed. | W1.6 |
| 433 | The interference case, evaluated on restrictions. | W1.6 |
| 710 | Kinds are derived from signatures as isomorphism classes; roles from admitted edits. | R1.4, W1.3, R1.2 |
| 712 | The restriction operation of Part VI is a declared input. | W1.6; R1.2 option C would add a declared input |
| 718 | The dependence order: roles on (O) and admitted edits; (K) on (O), a contract and correspondences. | R1.1, R1.2 option B, R1.4 option B |
| 731 | Attack C refutes Derivations 1 and 2. | R1.4, W1.7 |
| 744 | A counterexample to Derivations 1 to 3 under their stated assumptions is a mathematical error. | R1.4, W1.7 |
| 768 | The word kind is eliminable with no case lost. | R1.4 |
| 776 to 778 | Without matched anchors the candidates remain different decompositions. | none (T-03 stays) |

## 12. Hand-off for the code runs

None of these runs was made; this analysis does not run the harness. Expected results are read from the code and the audit. Each run should be made in both kernel modes unless the row says otherwise.

| Id | What to run | Expected | Bears on | A recommendation rests on it |
|---|---|---|---|---|
| K1.1 | The A-01 two-port case in both modes: a model component allowing both values with subnetwork background allowing 0, anchored to a target component allowing 0, built as `build_bg_cex` builds its case; `check_f1_single_subset` on the singleton and `verify_f1_portfolio` on the whole. | Strengthened mode passes the singleton (it joins background); strict mode refutes it. The target-side variant cannot be built (D-05); the nearest case passes an anchor set holding the component and a background-like component of the target. | R1.4 (shows which option each mode already implements) | no |
| K1.2 | A-02's case 2: two candidates on the same target, one with background and one without, through `check_account`. | Both certified in strengthened mode; in strict mode the background candidate fails its singleton check. No kinds checker exists. | R1.4, W1.7 | no |
| K1.3 | Report 04 run 2: `derive_roles` on `build_collider_trap` with an added boundary b1 fixing v to 0, with (1, b1) and (set u to 1, b1) in the contract. | Both modes report up downstream of u; strict mode also reports the w artefact. | R1.1, R1.2 | no |
| K1.3b | As K1.3 without (1, b1). | Strengthened mode raises the boundary-baseline closure error; strict mode warns and reports up downstream of u. | R1.1 (shows the two modes take options C and B) | no |
| K1.4 | Report 04 run 3 (D-08): `derive_roles` on Boolean ports u, u′ and w with u′ copying u and w their exclusive-or; edits set u to 1, set u′ to 0, their composite, set w to 0. | Strengthened mode reports w not downstream of u (its proviso skips u′); the later text gives downstream. | D-08 (code only) | no |
| K1.5 | Report 04 run 4 (D-07): no (K) checker exists, so run the nearest case, `check_f1_single_subset` on each persistence component of the W1-04a builder, once with the initial states as assembly background (as built) and once with them passed as subnetwork background. | As built, both singletons pass; with the initial states as subnetwork background, the joined relations of the two components differ. | W1.8, R1.4 | no |
| K1.6 | Section 10 item (b): for every suite builder with background, compare the set `_intersecting_subnetwork_bg` returns with the full subnetwork background list, and where they differ, whether some admitted edit empties a component in the difference. | No builder is expected to have an emptied disconnected component, so no verdict should differ. | D-06 (code only), C7 | no |
| K1.7 | The unmodified Collider Trap and the XOR witness through `derive_roles` in both modes. | Collider: strict reports up and w downstream, strengthened neither; XOR: both report w downstream. Neither reports unknown. | R1.2, D-03 | no |
| K1.8 | The A-09 second-half case: independent u and w, an edit setting both. | Both modes report w not downstream of u (they require setting u alone). | W1.2 | no |
| K1.9 | The R1.3 propagation case (w the exclusive-or of u and v in one component, y copying w in another; edits set u, set w, set y): outputs and observations. | Neither mode can report unknown; record what each reports for j's output. | R1.3 | no |
| K1.10 | A-07's case 3 through `check_account`, once with the assembly background component in place and once with it removed. | Certified with it; refuted without. The kernel has no Part VI support function, so this is the nearest run. | W1.6 | no |
| K1.11 | N1-01's case through `check_f2_and_tau`: a model port reached by the transport but lying outside every active and background component. | The kernel is expected to project, and so to pass; if it does not, it fails for want of a common space. | W1.10 | no |

No recommendation rests on a run. The runs show what the code does, and each option is stated on the text's evidence; K1.1 and K1.3 are cited in R1.4 and R1.1 only to say which option each mode already follows.

## 13. Findings about the code

- **No unknown role.** `DerivedRolesResult` has no field for an unknown role, so both modes report an untested dependence as absent (D-03, ledger A11). Witness W4-06 asserts the strengthened mode's empty list on the Collider Trap; under the later text up on u is unknown, and under R1.2 option A so is w on u.
- **The masking proviso.** `derive_roles` skips a masker whose values the edit on u changes (D-08); the later text has no such proviso, and its verdict on the hand case is correct.
- **The boundary-baseline closure.** Strengthened mode raises an error when (1, b) is missing; strict mode warns and reads the reference anyway (D-12). Under R1.1 option A the comparison should instead be reported as not supplied.
- **The target's background.** `OrganizationIR` has no background partition, and the anchor side of (F1) is built from the anchors' relations alone (D-05).
- **The chained join.** `_intersecting_subnetwork_bg` joins only background connected to the set's ports; it differs from line 131's full join only when an edit empties a disconnected component (D-06, C7; K1.6).
- **No kinds checker and no supports.** Nothing checks (K) or the five-clause relation, so Derivation 1's corollary, Derivation 2's kind conclusion and Derivation 10's twins are unexecuted (W1-05a/b pending). The W1-01 builder's six excluded edits should be compared with R1.5 option A's five dropped single edits when W1-05 is built. The kernel computes no Part VI supports, so A-07 cannot be run directly.

## 14. What this analysis did not check

- It ran no kernel code and no test; every expected kernel result is read from the code and report 04.
- The scripts' cases are small and finite. The one-port universe for R1.4 is exhaustive only for single ports of two or three values with one background component: evidence about the options, not a general proof.
- R1.2 option A was encoded with the strongest exhaustiveness condition; weaker variants were not encoded.
- Derivation 10's velocity range is not stated in the text; three ranges were tried, without occlusion edits or compositions of more than two edits.
- It did not check the characterisations at later lines 176 to 180, 236 and 471 against a joined signature (needed under R1.4 option B), Derivation 11's condition 3 for single components (needed under R1.4 option A), or how batch 2 will answer A-08 (assumed by R1.3).
- It read specs 00 to 03 only where the audit quotes them, so restatements in the specs were not listed.
