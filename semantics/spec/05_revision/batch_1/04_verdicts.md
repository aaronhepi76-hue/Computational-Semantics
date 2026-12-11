---
title: "CFS revision, batch 1 (the base): the sceptic's verdicts on the amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent built the candidate draft from the amendments, tried to find a counterexample to every derivation and attack the batch touches, checked every changed clause against the unchanged text, and checked that each amendment does what its finding and the recorded answer say and no more. An amendment the sceptic could not confirm does not stand. It did not run the kernel or the test suite, proved nothing mechanically, and searched only small hand-built and random finite cases. No second sceptic checked a verdict, except in the re-check that the last section records if there was a repair round. The repository owner has not reviewed it. After one repair round a second sceptic re-checked the faulted amendments once; section 9 records the result. After a second, narrow correction of the role definitions a third sceptic re-checked them once; section 10 records the result."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
amendments: "semantics/spec/05_revision/batch_1/03_amendments.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 1 (the base): the sceptic's verdicts on the amendments

This file judges the thirty-five amendments of batch 1 against the findings, the answers recorded in the ledger and the unchanged text, and nothing in it is approved.

## 1. What was checked and what was not

"The draft" here is the candidate draft that I built myself with the batch's build command, writing to `.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate_sceptic/`. The build succeeded: thirty-five amendments applied, 870 lines in and 873 lines out. Its draft lines equal the later text's lines minus two up to later line 150, equal them from later line 151 to later line 764, and are one more from later line 765 on. "R1.k" names a question of the batch and "W1.k" a determined repair, as in the analysis (`semantics/spec/05_revision/batch_1/01_analysis.md`).

Checked:

- The later text, Parts 0 to VI and XIV to XVI in full, and the rest by search for every use of a notion an amendment changes (setting, port-setting, downstream, unknown, background, active component, (F1), (F2), kind, correspondence, restriction).
- The difference file the build wrote, word by word under each amendment.
- The findings of the batch in their reports, with the verdicts of the audit's sceptics on A-01, A-02, B-01 and D-03, the analysis, the code-runs file and the recorded answers in section 8 of the ledger (`semantics/spec/04_decision_brief.md`).
- Every derivation and attack the batch touches, re-derived from the draft before reading the drafter's account. The drafter's three scripts were run and pass; they encode the draft's definitions as the drafter reads them.
- Three scripts of my own, in `semantics/spec/05_revision/batch_1/scripts/sceptic/`, all exiting 0: `sk_b1_roles_rulechange.py` (two stated counterexamples to the roles amendments), `sk_b1_portset_corr.py` (two stated counterexamples on setting and correspondences) and `sk_b1_kinds_search.py` (a random search of 60000 two-port cases for Derivation 1, 11220 of which meet (F1) and all four hypotheses, and one stated case for Derivation 2). A search that finds no counterexample is evidence, not a proof.

Not checked: see section 8.

## 2. Verdicts on the amendments

| Amendment | Verdict | Reason in one sentence |
|---|---|---|
| 1.01 | stands | Part 0 now names the five clauses the body's kind relation reads, which closes C-03 as corrected and needs no background scope under R1.4 option C. |
| 1.02 | stands | Grievance 1 is scoped as R1.4 option C requires. |
| 1.03 | stands | Grievance 2 restates the kind criterion in the words of 1.01. |
| 1.04 | stands with correction | The definition of setting closes A-13's undefined target sets, but it lets the whole value domain be a target set, so deleting the component that assigns a port becomes port-setting, which changes the block witness of non-circular dependence and the input role without a decision. |
| 1.05 | stands | Background is now disjoint from the active components, which closes A-14 and changes no other verdict. |
| 1.06 | stands | It carries out R1.1 option A. |
| 1.07 | stands with correction | "Sets u alone" still lets the tested edit change another component's rule in the same edit, and then an independent port comes out downstream, the defect of A-09's second half by another route. |
| 1.08 | stands with correction | The exhaustive-holding condition counts holding edits that also change rules, and on such a contract it declares absent a dependence that plainly exists. |
| 1.09 | stands with correction | Its first sentence states the rule for every verdict built from parts, beyond R1.3's roles, and so already contradicts later line 219 on an unstated relation; and it presupposes an unknown value for the second downstream condition that no clause defines. |
| 1.10 | stands with correction | The new claim that inverses are again correspondences "because each of these conditions runs both ways" is false: the identity clause runs one way, and the action on edits need not be one-to-one. |
| 1.11 | stands | The idle-part sentence has its ground again, as W1.4 says. |
| 1.12 | stands | The statement of component fidelity now names both backgrounds and the projection. |
| 1.13 | stands with correction | Sound in itself, but Derivation 11's displays at later lines 869 to 875 still state (F1) without the projection, a conflict this amendment creates. |
| 1.14 | stands with correction | The join is now one rule, but the clause defining "constrains" is used by nothing, since the word's only use was removed. |
| 1.15 | stands | It defines the port set that 1.16 uses. |
| 1.16 | stands with correction | Sound in itself, but Derivation 11's display at later line 866 still states (F2) without the projection. |
| 1.17 | stands | It defines "makes no difference" and scopes the entailment as R1.4 option C says. |
| 1.18 | stands | The anchoring argument is scoped as R1.4 option C says. |
| 1.19 | stands with correction | It fixes Part VI's restriction, but leaves the same paragraph and later line 712 saying that a restriction operation is declared, which now has nothing to declare. |
| 1.20 | stands | (S) now evaluates Account on E with W as the active set. |
| 1.21 | stands | The dependence order now names the contract for roles. |
| 1.22 | stands | Attack C's scope now matches the derivations it attacks. |
| 1.23 | stands | Derivation 1's display follows (F1). |
| 1.24 | stands | The singleton reading is scoped. |
| 1.25 | stands | The short corollary is scoped. |
| 1.26 | stands | Hypothesis 3 runs both ways, as clauses 3 and 4 need. |
| 1.27 | stands | Hypothesis 4 is added. |
| 1.28 | stands | The reason for hypothesis 4 is given. |
| 1.29 | stands | The eliminability claim is scoped. |
| 1.30 | stands | Derivation 2 gets the hypotheses Derivation 1's kind clauses need. |
| 1.31 | stands | Derivation 2 gets the background hypothesis; its reach is narrower than needed (section 5). |
| 1.32 | stands | The proof names the added conditions. |
| 1.33 | stands | The target layer's initial states are not background, which hypothesis 4's anchor side needs. |
| 1.34 | stands | It carries out R1.5 option A. |
| 1.35 | stands | The simulation layer's initial states are assembly background, which closes D-07. |

### 1.01: stands

Checked: the old and new line word by word; the kind relation at later lines 160 to 170; C-03 as the analysis corrects it.
Draft line 31: "which of them replace it, and which set its ports to what values"
Reason: The added words name clauses 3, 4 and 5, and "under one correspondence of the changes and of the components' ports and values" names clauses 1 and 2 and the correspondence. Under R1.4 option C the kind relation reads bare relations, so no background scope is due here. C-03's own case (an edit that replaces j by its own relation and leaves j′) is now one in which an admitted change separates the two components by replacement, so the sentence is true of it.

### 1.02: stands

Checked: R1.4 option C; Derivation 1 as amended. The added scope is the one the recorded answer names. The grievance does not mention hypotheses 1 to 3 of the corollary; that was already so in the later text and is a summary pointing to Derivation 1, so it is not a fault of this amendment.

### 1.03: stands

Checked: agreement with 1.01 and the body. No change beyond the restatement.

### 1.04: stands with correction

Checked: A-13, W1.3, every use of "set", "sets" and "port-setting" in the draft (draft lines 121, 133 to 144, 158, 165, 354, 764, 773).
Draft line 121: "A deleted component imposes the full relation on its ports."
Reason: The definition closes the undefined target set. But nothing bars the target set from being the whole domain X_v, and the cylinder with S_v = X_v is the full relation, which is what a deleted component imposes. So deleting the component that assigns v now sets v. Three things change without a decision. Non-circular dependence asks for a block witness that "does not itself set the queried port":
Later text line 354: "and that does not itself set the queried port"
Under the draft, deleting the component that assigns the queried port can no longer be that witness. `sk_b1_portset_corr.py` (part A) builds the case: E has x fixed at 0 by background and one active component k with y = x; the query reads y; C holds the identity and the deletion of k. Deleting k makes the answer cease to be determined, so on the reading on which a deletion sets no port it is a witness; under the draft it sets y to X_y and is not, and non-circular dependence fails. Second, every port whose assigning component some admitted edit deletes becomes an input (draft line 133). Third, deletions now fall under clause 4 of the kind relation and the port-setting clause of correspondences. The later text listed deletion and setting as two operations (later line 123), which favours keeping them apart.
What a correct amendment must do: keep the definition but say that a deletion sets no port, for example by requiring the target set to be a proper subset of X_v, or else leave deletion inside the definition and send its consequence for the block witness to the owner as a question (it belongs with group 8 of the audit, batch 2). Either way the analysis's W1.3 should say which.

### 1.05: stands

Checked: every use of "active component" (draft lines 129, 246, 252, 332, 342, 752, 773, 851). The amendment does not say whether a transport's anchors count as active components of the target. It therefore does not decide B-02 (anchors in background, batch 3), and no clause of this batch needs it to.

### 1.06: stands

Checked: R1.1 option A; the three kinds of comparison in the roles paragraph (the first test, the second condition, masking, with the boundary masker). The rule covers all three. What it leaves open for the second condition is taken up under 1.09.

### 1.07: stands with correction

Checked: A-09's second half, W1.2, the input definition (draft line 133), draft line 121.
Draft line 137: "some edit \(a_u\) in \(C\) that sets \(u\) alone changes the values \(w\) takes"
Reason: Under draft line 121 an edit sets a port only by replacing that port's assigning component by a cylinder. An edit that sets u and, in the same edit, replaces some other component by a relation that is not a cylinder (a changed rule, which later line 123 admits) still sets u alone. `sk_b1_roles_rulechange.py` (case 1): u and w independent, x a copy of w; the edit sets u to 1 and changes x's rule to "x = 0 and w = 0". It sets only u, it changes the values w takes, the edit setting w leaves u as it was, so w comes out downstream of u although no edit that replaces only u's component moves w. This is the defect A-09's second half names, reached through a rule change instead of a second setting. The input definition already says "replacing the component that assigns it", which W1.2 meant to match.
What a correct amendment must do: require that a_u replace only the component assigning u, as the input definition does, for example "sets u alone, replacing only the component that assigns it".

### 1.08: stands with correction

Checked: R1.2 option A as recorded; draft lines 135, 140 and 144; the drafter's and the analysis's encodings, which build holding edits that replace only the assigning components and so cannot see this case.
Draft line 144: "an edit that sets exactly those ports to those values (the identity, for the empty set)"
Reason: A holding edit may set exactly the other ports and also change a rule. `sk_b1_roles_rulechange.py` (case 2): w is the exclusive-or of u and v; each holding edit sets v to a value and changes w's rule to w = v, which is not a cylinder on w and so sets no port. The contract lists, at one boundary, the identity and setting u alone to each value, and each holding edit with its composites with setting u alone to each value. No supplied comparison shows a dependence, the condition of draft line 144 is met, and the draft declares the dependence of w on u absent. With holding edits that replace only v's component, the masking comparison shows the dependence. The recorded answer says the contract's comparisons "hold" the other ports; an edit that also rewrites w's rule does more than hold them. So the wording admits a false absent verdict that the recorded option does not.
What a correct amendment must do: require that the holding edits, and the edit that sets u, replace only the components assigning the ports they set. The same phrase as in the correction to 1.07 would serve both. The shorter statement the brief invited was rightly not used: the drafter shows that holding all other ports at once gives different verdicts.

### 1.09: stands with correction

Checked: R1.3 option A as recorded; the ledger's note that batch 2's question on unsettled verdicts is to be answered the same way; every use of "unknown", "unstated" and "unsettled" (later lines 117, 146, 219, 311, 356, 714).
Draft line 150: "A verdict built from parts, some of them unknown, is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise."
Reason, first point: the recorded answer concerns "a role built from other roles". The first sentence is about every verdict, and the text calls an unstated relation unknown:
Later text line 117: "Unknown behaviour is marked as unstated and cannot be used as a witness that a deleted component is unconstrained."
So the sentence now settles, for example, an (F2) verdict that every completion of an unstated target relation fails, while later line 219 still says the assessment is unsettled:
Later text line 219: "or an unstated component relation leaves the corresponding assessment unsettled."
That is finding A-08's case, which belongs to batch 2. Before this amendment the text was only silent on combination; after it, two clauses disagree. The brief asked for wording that batch 2 can reuse, not for a rule that already reaches (E).
Reason, second point: the second sentence makes downstream a conjunction of the dependence and "its second condition" and says it "is unknown otherwise". Draft line 144 says when the dependence is unknown; nothing says when the second condition is. Under 1.06 a comparison of an edit setting w at a boundary whose unedited pair is missing "establishes nothing", which is neither true nor false. The drafter's script treats it as unknown; the text does not say so.
What a correct amendment must do: confine the first sentence to roles in this batch (for example "A role built from parts, some of them unknown, ..."), leaving batch 2 to widen it and to align later line 219 at the same time; and say that a part of a role whose comparison is not supplied is unknown, so that the second condition has the three values the second sentence uses.

### 1.10: stands with correction

Checked: A-13; draft line 158; the symmetry and isomorphism-class claims at later line 170.
Draft line 158: "Correspondences used as isomorphisms have inverses, which are again correspondences because each of these conditions runs both ways"
Reason: The port-setting clause now runs both ways, which is what A-13 asked. But the added reason is false for the rest of the definition. The identity clause says only that the identity goes to the identity, and the action on edits is not required to be one-to-one (only the map on pairs is). `sk_b1_portset_corr.py` (part B): C = {(1, b0), (e, b1)} with e a non-identity edit that sets no port and composes with itself to itself; C′ = {(1, c0), (1, c1)}; the map sends e to the identity and b0, b1 to c0, c1. It meets every condition of draft line 158. Its inverse sends the identity edit of C′ to both 1 and e, so it does not act on edits by a map and is not a correspondence. Two one-port components with the same relation are of one kind across it, and no correspondence from C′ onto C exists, so the relation is not symmetric on that pair of contracts. Within one finite contract a counting argument restores the identity clause, so the claims of later line 170 about one contract are safe there; the new sentence speaks of every correspondence.
What a correct amendment must do: make the identity clause and the action on edits run both ways too, for example "sends an edit to the identity edit exactly when it is the identity edit" and "acting on edits and boundaries by one-to-one maps", or drop the added reason and keep only the port-setting change.

### 1.11: stands

Checked: every condition of (E) reads E only through E|U or E|⟨Γ⟩; with 1.16, (F2) no longer reads idle ports either. A-11 as corrected by the analysis is closed.

### 1.12: stands

Checked: Part II at draft line 129 already joins the target's subnetwork background in a transport check; the amendment says so where (F1) is stated and names V_U. D-05 stays a code matter.

### 1.13: stands with correction

Checked: every restatement of (F1). Derivation 1's display is amended (1.23). Derivation 11's are not.
Later text line 869: "(F1) for \(t\) at \(V\) gives"
Reason: After this amendment the display that follows (draft line 872) and the display for t′ (draft line 876) no longer say what (F1) gives. I checked that the proof goes through with the projections when the second transport's anchors are active components of E (projection onto the exposed ports factors through the projection onto V_V); when they are not, the step already failed in the later text (B-02, batch 3). The drafter records the stale displays (its section 10) but leaves them, against the design's rule that the draft agree with itself after every batch.
What a correct amendment must do: add amendments in this batch that put the projection onto V_V and V_U into the right-hand sides of the displays at later lines 871 and 875, as 1.23 does for Derivation 1, or state in the batch's hand-over that the draft does not agree with itself until batch 3.

### 1.14: stands with correction

Checked: every use of "constrain" in the draft.
Draft line 336: "background constrains \(k\) exactly where it changes this projection."
Reason: The join is now the one rule of Part II with its projection, which settles the text part of D-06. But the amendment removed the only use of "constrains" (the old relative clause) and then defines the word; no condition, derivation or attack uses it, and 1.17 defines "makes no difference" separately. That is an unused clause.
What a correct amendment must do: drop the clause after the semicolon, or define "makes no difference" in 1.17 through it.

### 1.15: stands

Checked: the new symbol is defined before use and used by 1.16.

### 1.16: stands with correction

Checked: every restatement of (F2).
Reason: The composite's (F2) in Derivation 11 (later line 866, draft line 867) still writes π applied to the target's solutions as equal to the assembled solutions without the projection. The proof goes through with the projection; the display is stale for the same reason as under 1.13.
What a correct amendment must do: amend that display with the projection, together with the correction to 1.13.

### 1.17: stands

Checked: the definition against R1.4 option C ("on the model side and on the anchor side" in the analysis), Derivation 1's proof and the A-01 case. The definition is used by 1.18, 1.22, 1.24, 1.25, 1.27, 1.29, 1.31 and 1.35. Its anchor-side half is stronger than Derivation 2 needs (section 5).

### 1.18: stands

Checked: within the scope, the redundant-or-unevaluable argument holds on the grounds of Derivation 1. The pointer "(see (F1))" points to the paragraph after (F2) where the term is defined; that is loose but findable.

### 1.19: stands with correction

Checked: A-07, W1.6, later line 712.
Draft line 407: "evaluate (E) with \(W\) as the active set and both background sets in the roles Part II gives them"
Reason: The new evaluation makes (S) at W = Γ be Account, which closes A-07. But the paragraph still opens by fixing "a declared restriction operation", and later line 712 still lists it among declared inputs, while the paragraph now fixes the restriction completely. Either the declared operation does nothing, or it conflicts with the fixed evaluation.
Later text line 712: "the restriction operation and the family of variations in an assessment of support or boundary (Part VI)"
What a correct amendment must do: drop "and a declared restriction operation" from draft line 407 and "the restriction operation and" from later line 712, or say what of the restriction is still declared.

### 1.20 to 1.35: stand

1.20 writes (S) with E and W as the active set, as 1.19 says. 1.21 carries R1.1 into the dependence order. 1.22, 1.24, 1.25, 1.27, 1.28 and 1.29 carry R1.4 option C into Attack C and Derivation 1, and 1.23 follows 1.13. 1.26 makes hypothesis 3 run both ways, which clauses 3 and 4 of the kind relation need; the old one-way hypothesis let a translated edit replace k where the original did not replace j, which fails clause 3. 1.30 to 1.32 put into Derivation 2 the value, replacement and port-setting conditions (W1.7) and the background hypothesis (R1.4); I found no counterexample (section 3). 1.33 and 1.35 place the initial states (W1.8): not background in P, which hypothesis 4's anchor side needs, and assembly background in S₁, which its model side needs. 1.34 carries out R1.5 option A; the drafter's script, re-run, shows the closed contract is exchange-closed, the port profiles match and the displacement that separates the relabelled rival stays in it at three velocity ranges. None of them writes anything about the document's history.

## 3. Derivations and attacks

| Derivation or attack | The drafter's status | Result | Counterexample or reason | Script |
|---|---|---|---|---|
| Derivation 1, claim and corollary | holds with a hypothesis the amended text states | confirmed | Under hypothesis 4 both joins leave the singleton sides bare, so (F1) gives clause 5; hypotheses 1 to 3 give clauses 1 to 4. No counterexample in 11220 random two-port cases meeting (F1) and all four hypotheses, with background reaching a further port on both sides; 12 cases show hypothesis 4 does work. | `sk_b1_kinds_search.py`; drafter's `b1d_background_kinds_amended.py` |
| Derivation 2 | holds with a hypothesis the amended text states | confirmed | The added conditions give every clause; the agreement part rests on (A) and the projected (F2). Its background hypothesis is stronger than needed: with background only on the target side, two candidates can be of one kind and the claim is silent (section 5). | `sk_b1_kinds_search.py` |
| Derivation 10 | holds with a hypothesis the amended text states | confirmed | The exchange is a self-correspondence of the closed contract; with the initial states outside subnetwork background the two laws are bare and of one form. One modelling point is unstated (section 8): if a persistence component is a single component over all steps, a displacement translated into S₁ must be a changed rule, not a port-setting edit, or (F1) fails after it. | drafter's `b1d_deriv10_amended.py` |
| Attack C (as far as it rests on Derivation 1's corollary) | holds with a hypothesis the amended text states | confirmed | Its scope now matches the derivations' claims. | none |
| Part V, the inference that a same-kind condition is idle | holds with a hypothesis the amended text states | confirmed | Same grounds as Derivation 1. | as Derivation 1 |
| Derivation 11 | holds as stated | confirmed, with a conflict in its displays | The proof goes through with the projections when the second transport's anchors are active; its displays at later lines 866, 871 and 875 now misstate (F1) and (F2) (section 4). | none |
| Part VI, finite monotone and block theorems | holds as stated | confirmed | The proofs use only upward closure, finiteness and Γ being a support. | none |
| (FS) and (FC) | holds as stated | confirmed | The fidelity set takes the projections with (F1) and (F2). | none |
| Part VII, production and direction | holds as stated | confirmed | s is downstream of h and θ (shown, and the second condition holds); h is not downstream of s (its second condition fails); h is not the shadow relation's output (that relation does not assign h). Those verdicts are settled. h on θ is unknown, since real values can never be held exhaustively, but the paragraph claims nothing about it. | drafter's `b1d_roles_amended.py` |
| Roles of Part II (downstream, absent and unknown) | every finite case gives the analysis's verdicts | refuted | Case 1 makes an independent port downstream through a rule change riding on the tested edit; case 2 declares a real dependence absent through holding edits that change a rule. | `sk_b1_roles_rulechange.py` |
| Non-circular dependence, block witness (later line 354) | not listed | refuted (reach changed) | Under 1.04 the deletion of the component assigning the queried port sets that port, so it is no longer a block witness; a candidate whose only witness it is passes on the other reading and fails under the draft. | `sk_b1_portset_corr.py` |
| Symmetry of "of one kind across" (later line 170, with draft line 158) | not listed | refuted for correspondences between two contracts | The map of 1.10's counterexample is a correspondence whose inverse is not; the relation is not symmetric on that pair. Within one finite contract the claim survives. | `sk_b1_portset_corr.py` |

The drafter's three scripts encode the amended definitions, not the old ones, and they test what the drafter's section 4 says they test, with two limits: the roles script builds every edit as pure settings, so it cannot meet the rule-change cases, and it gives the second condition an unknown value that the text does not define (1.09). The Derivation 10 script models a displacement as keeping the law after the displaced step, which is the changed-rule reading noted in the table.

## 4. Conflicts with the unchanged text

1. Derivation 11's displays against the amended (F1) and (F2). Created by 1.13 and 1.16. Later text line 866 states the composite's (F2) without the projection, and the displays after later lines 869 and 873 state (F1) without it. Composition and anchors in background are audit group 3 (batch 3), but this textual disagreement is new: before the batch the displays copied (F1) and (F2) exactly.
2. Draft line 150 against later line 219. Created by the general first sentence of 1.09: a verdict that every completion of an unstated relation settles is settled by draft line 150 and unsettled by later line 219. The underlying question is A-08, batch 2.
3. Draft line 407 against itself and later line 712. Created by 1.19: a restriction operation is still said to be declared, and listed as a declared input, while the paragraph now fixes it.
4. Draft line 121 against later line 354. Created by 1.04: the block witness's exclusion of edits that set the queried port now excludes the deletion of the answer's assigning component (section 5).
5. Not a conflict, but an interaction to watch: 1.05 makes background disjoint from "the active components" without saying whether a transport's anchors in the target are active. Batch 3 (B-02) should read it together with that finding.
6. Already in the later text and listed under a later batch, not faults of this batch: the composite translation π′π at later line 252 needs the projection onto the intermediate assembled organization's ports to be typed (group 3); question fidelity's induced query at later line 348 reads through π and not through the projection (group 5, as the drafter notes).

## 5. Changes in what the theory claims without a decision

- **1.04 (marked "wording").** Deleting the component that assigns a port now sets that port. This changes which edits can be block witnesses of non-circular dependence (later line 354), which ports are inputs (later line 133, draft line 133), and which edits the port-setting clauses of correspondences and of the kind relation cover. No question of the batch decides it.
- **1.09 (decision R1.3).** The first sentence reaches every verdict built from parts, not only roles, and so decides for (E) and its unstated relations what batch 2's question on unsettled verdicts is meant to decide.
- **1.07 and 1.08 (W1.2 and R1.2).** As worded they give verdicts the recorded answer and the determined repair do not: an independent port downstream (1.07), and a dependence absent that exists (1.08). These are faults of wording against the decision rather than new decisions, and the corrections in section 2 restore the decided content.

### Answers left to the recommendation

- **R1.1 (option A).** Nothing found in the text that points the other way. A consequence the analysis did not state: with the drafter's reading of the second condition, adding to a contract one pair that sets w at a boundary whose unedited pair is missing turns a settled "downstream" into unknown, so adding pairs can unsettle a role. The text itself does not yet say this (see 1.09).
- **R1.2 (option A, strongest condition).** Consequences the analysis did not state, though the drafter notes the first: a boundary that fixes a masker can show a dependence (later line 146) but never counts towards its absence, since draft line 144 counts only edits; a dependence can never be absent when some other port has no assigning component or an infinite domain, so in Part VII's real-valued shadow example every dependence that no comparison shows is unknown. On evidence of intent, later line 146 speaks of "the masked role", which presupposes a known masker and so leans to the structural option B; the analysis weighed this.
- **R1.3 (option A).** Found no evidence against the option. Its drafted wording reaches beyond roles (section 5), so batch 2's answer is in effect already given unless the correction is made.
- **R1.4 (option C).** A consequence the analysis did not state: the defined term includes the anchor side, and Derivation 2 now requires it of both candidates, although both share the anchor and so its joined relation. With subnetwork background only on the target side (`sk_b1_kinds_search.py`, last claim) two candidates meet (F1) and are of one kind, and the amended Derivation 2 is silent on a case that the unamended text claimed and that is true. A model-side hypothesis would be enough for Derivation 2. On intent: draft line 756 keeps the sentence "The background discipline is the same on both sides by Part II", which was the later text's hint towards option B and now does no work.
- **R1.5 (option A).** The exclusion is written into the description of P (draft line 835), so it binds every contract of Derivation 10, the sensory contract and the history H₀ included, not only "the extended contract" that the recorded answer names. No result of the derivation changes by it, so this is a reach the owner should see rather than a fault. Which in-line edits are excluded depends on a velocity range the text does not state, as the analysis said.

## 6. The table of outcomes

Every finding of the batch appears exactly once (sixteen, and the analysis's new N1-01). Two points are wrong:

- D-03 is recorded as "does not stand" with "By: none", while amendment 1.09 lists D-03 among its findings. One of the two must change; the simplest is to cite the unchecked item (a) in 1.09 rather than D-03.
- A-09 and A-13 are recorded as amended; on the corrections to 1.07, 1.08, 1.04 and 1.10 above, they are amended only once those corrections are made.

The reasons for "no change needed"-type outcomes hold: D-05 and D-08 are code matters, and the text's verdict on D-08's hand case is correct (the draft keeps no proviso); D-03 does not stand as a defect of the text.

## 7. The sentences that restate the batch

- Part 0: later lines 33, 59 and 61 are amended and agree with the body. Draft line 81 names Attack C as "the eliminability of kinds", which is still a fair name for the scoped claim.
- Part VI: later line 407 is amended, with the leftover named under 1.19. The redundant-routes and interference examples (later lines 431 and 433) stipulate supports and still read correctly.
- Part XIV: the dependence order (later line 718) is amended. Missed: the declared inputs at later line 712 still list the restriction operation of Part VI (see 1.19). The derived list at later line 710 ("Roles, from admitted edits") does not mention the contract; it is a paraphrase and not wrong.
- Part XV: Attack C (later line 731) is amended; the mathematical-error clause at later line 744 says "under their stated assumptions", so hypothesis 4 is covered.
- Part XVI: Derivation 11's displays are missed (section 4).
- Section 9 of the amendments file sends nothing to the owner. Three things should go: the consequence of 1.04 for the block witness, unless the correction keeps deletion apart from setting; the reach of 1.09's first sentence, unless it is confined to roles; and the reach of R1.4 option C into true cases of Derivation 2 (section 5).

## 8. What this check did not cover

- No proof was checked mechanically. My search for Derivation 1 is random over Boolean two-port components with one edit kind per pair and no composition of non-identity edits; Derivation 2 was checked by reasoning and one stated case.
- I did not build an exhaustive search over roles; the two role cases are hand-built counterexamples.
- Derivation 10 was not encoded as organizations with (F1) checked pair by pair. I re-ran the drafter's exchange script and reasoned about the rest. Whether a persistence component is one component over all steps or one per step is not stated; under the draft's definition of setting the first reading forces displacements in S₁ to be changed rules.
- "Assigns" stays undefined, and both an initial-state component and a continuity component constrain a thing's first position; this predates the batch and is noted by the drafter.
- I did not run the kernel, the harness or the test suite, and I did not read specs 00 to 03 beyond the definition of setting in CFS-S04.
- I did not check Derivations 3 to 9 beyond searching them for amended notions.

## 9. Re-check after the repair round

A second sceptic, a fresh research agent working LLM-assisted, made this re-check once. In this section "the draft" is the candidate draft rebuilt from the corrected amendments file into `.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate_recheck/` (forty amendments applied, 870 lines in, 873 lines out, the same body checksum of the later text). Its line numbers equal those of the first sceptic's draft except where an amendment was added. "The repair agent" is the agent that corrected the amendments file and recorded its work in that file's section 11. "Ruling k" is the k-th of the rulings on the choices the first sceptic left open, recorded with the batch. A "pure" edit, below, is an edit that replaces only the components that assign the ports it sets. A "masker" is the edit a_m of the masking comparison.

What I did: I read the later text's Parts 0, II, V, VI and XVI and the rest by search; this file; the corrected amendments file, with its sections 4, 5, 7, 9 and 11; the difference file of the rebuild; the design's sections 3, 7 and 8; and finding A-09 in the audit's first report. I re-ran the first sceptic's three scripts, the repair agent's four and the drafter's three; all exit 0. I wrote one script of my own, `semantics/spec/05_revision/batch_1/scripts/sceptic/sk_b1r_masker_recheck.py`, which exits 0 and prints one line per claim. It checks one stated counterexample and one small exhaustive case; it is evidence for those cases and not a proof of anything general. I did not run the kernel, the harness or the test suite.

| Item | First verdict | After the repair | Reason in one sentence |
|---|---|---|---|
| Amendment 1.04 | stands with correction | repaired | A target set is now a proper subset of the domain, so a deletion sets no port and the block witness, the input role and the port-setting clauses read as on the later text's reading. |
| Amendment 1.07 | stands with correction | repaired | The edit of the first downstream test must be pure, so the first sceptic's case 1 no longer makes an independent port downstream. |
| Amendment 1.08 | stands with correction | still fails | The false absent verdict is gone, but the new masker sentence only permits pure maskers, while later line 142 still admits a masker that carries a changed rule, which makes an independent port downstream. |
| Amendment 1.09 | stands with correction | repaired | The rule now speaks only of roles, a part whose comparison is not supplied is unknown, and the second condition's three values are stated, with later line 219 untouched. |
| Amendment 1.10 | stands with correction | repaired | Edit and boundary maps are one-to-one and every contract contains the baseline, so every clause runs both ways and the first sceptic's map is no correspondence. |
| Amendment 1.13 | stands with correction | repaired | Amendments 1.38 and 1.39 put the projection into Derivation 11's two (F1) displays. |
| Amendment 1.14 | stands with correction | repaired | The idle definition of "constrains" is gone and the sentence keeps the one join rule. |
| Amendment 1.16 | stands with correction | repaired | Amendment 1.37 puts the projection into Derivation 11's composite (F2). |
| Amendment 1.19 | stands with correction | repaired | Nothing about Part VI's restriction is left to declare, and 1.19 and the new 1.36 remove it from the paragraph and from the list of declared inputs. |
| Roles of Part II (downstream, absent, unknown) | refuted | still fails | The masker route still makes an independent port downstream, and a changed rule riding on the second condition's edit can still make a genuine downstream port come out not downstream. |
| Non-circular dependence, block witness | refuted (reach changed) | repaired | The deletion of the queried port's assigning component sets no port, so it can be a witness again. |
| Symmetry of "of one kind across" | refuted between two contracts | repaired | Inverses of correspondences are correspondences, so the relation is symmetric across contracts. |
| Conflict: Derivation 11's displays | conflict | repaired | The three displays carry the projections; the prose of draft line 878 is left to batch 3 by ruling 6. |
| Conflict: draft line 150 against later line 219 | conflict | repaired | The rule is confined to roles and no longer reaches an unstated relation. |
| Conflict: the declared restriction operation | conflict | repaired | Neither draft line 407 nor draft line 712 calls the restriction declared. |
| Conflict: draft line 121 against later line 354 | conflict | repaired | Same reason as 1.04. |
| Change without a recorded answer: 1.04 | change | repaired | Deletion and setting are two operations again, as ruling 1 requires. |
| Change without a recorded answer: 1.09 | change | repaired | Same reason as 1.09. |
| Change without a recorded answer: 1.07 and 1.08 | change | still fails | 1.07 is repaired, but through the masker the draft still gives a verdict the decided content does not allow. |
| Table of outcomes: D-03 | wrong | repaired | D-03 does not stand, with "By: none", and 1.09 no longer names it. |
| Table of outcomes: A-09 and A-13 | wrong until corrected | still fails | A-13 is fully amended, but A-09 is recorded as amended although its second half survives through the masker. |
| Restating sentences: later line 712 | missed | repaired | Amendment 1.36 removes the item. |
| Restating sentences: Derivation 11's displays | missed | repaired | Amendments 1.37 to 1.39. |
| Section 9 of the amendments file | sent nothing | repaired | It sends the three points asked for and seven more, though its sixth point describes the masker as restricted when the text does not restrict it. |
| Reach of R1.4 option C in Derivation 2 (section 5) | doubt for the owner | repaired | Following ruling 9, Derivation 2's kind conclusion needs background to make no difference on the model side only, and the argument for that holds. |
| Reach of R1.5's exclusions (section 5) | doubt for the owner | repaired | Following ruling 10, the exclusions are stated where the extended contract is named and bind it alone. |
| Derivation 10, how a displacement is modelled (section 8) | not stated | repaired | Amendment 1.40 states the translation that the faithfulness claim needs. |

### Amendment 1.04

Checked: the new definition, every use of "set", "sets" and "port-setting" listed in section 7 of the amendments file, and the first sceptic's case A.
Draft line 121: "Deleting a component therefore sets no port."
Reason: The cylinder with target set equal to the whole domain is the full relation, which is what a deleted component imposes, and a proper subset excludes it. On case A the deletion of k is therefore no setting, and it is a block witness as it was on the reading that keeps deletion and setting apart (later line 123); the repair agent's `b1r_roles_setting.py` shows it, and I confirmed it by hand. The input role (draft line 133) and clause 4 of the kind relation read the same word and come back to where they were. One consequence is new and reported by the repair agent (its section 9, point 2): a port with a one-valued domain cannot be set at all, so it can never be held towards absence. The empty target set is a proper subset, so an edit that sets a port to no value is a setting; the later text did not exclude this either, and no clause of the batch turns on it. No new fault.

### Amendment 1.07

Checked: draft line 137 against the first sceptic's case 1 and the input definition (draft line 133).
Draft line 137: "that sets \(u\) alone, replacing only the components that assign the ports it sets"
Reason: In case 1 the edit that sets u also replaces the component of x, so it is not pure and cannot be a_u; with no other edit moving w, the dependence is not shown. The phrase is the one 1.08 uses, as ruling 2 asks. Since the edit sets u alone, the phrase amounts to "replacing only the component that assigns u", which is what the input definition says. No new fault in this amendment; the same defect survives by another route, under 1.08.

### Amendment 1.08

Checked: draft line 144 against the first sceptic's case 2, the masking paragraph at later line 142 (draft line 140, unchanged), ruling 2 and the repair agent's report.
Reason, the objection: answered. The holding edits of case 2 change the rule of w, so they are not pure, the exhaustive condition is not met, and the dependence is unknown rather than absent; with pure holdings the masking comparison shows it.
Reason, what still fails: ruling 2 says that every holding edit of a role comparison is pure, and the repair agent reports that "the masker and every holding edit must" be pure. The text does not say that. The masker is defined in the unchanged paragraph:
Draft line 140: "where \(a_m\) sets the masking port \(u'\) without setting \(u\)"
and the amended sentence only adds pure edits to the maskers allowed:
Draft line 144: "Any edit that sets ports other than \(u\) and \(w\), replacing only the components that assign the ports it sets, may serve as \(a_m\)"
"May serve" widens the class and restricts nothing, and an edit that sets u′ and also changes a rule is still "a genuine port-setting intervention" in the words of the same paragraph. `sk_b1r_masker_recheck.py` builds the case: ports u, u′ and w, all two-valued; w's component has footprint {u, w} and relation w = 0, so w is independent of u; the masker sets u′ to {0} and changes w's rule to w = u; the contract holds, at one boundary, the identity, the pure edit setting u to {1}, the masker, their composite and a pure edit setting w. The first test shows nothing, the masking comparison shows w moving with u, the second condition holds with one part, and the draft makes w downstream of u, settled, although no pure edit moves w with u (claims M1 to M4). If maskers had to be pure, the dependence on this contract would be unknown (claim M5). This is the defect of A-09's second half that ruling 2 was meant to close, reached through the masker instead of a_u, and it is a verdict the decided content (R1.2 option A, W1.2) does not allow. The repair agent's random search did not see it because its script requires the masker to be pure (line 158 of `b1r_roles_setting.py`), which encodes the reading it reports, not the words of the draft.
What a correct amendment must do: make the masker pure in the text, for example by changing the new sentence of draft line 144 to say that a_m, whichever ports other than u and w it sets, replaces only the components that assign the ports it sets, so that no port need be known in advance to mask. This changes no recorded answer; it carries out ruling 2.

### Amendment 1.09

Checked: draft line 150 against the recorded answer to R1.3, ruling 4, later line 219 and the R1.1 case.
Draft line 150: "A part of a role whose comparison \(C\) does not supply is unknown."
Reason: The first sentence now speaks of "a role built from parts", so it no longer reaches (E) or an unstated relation, and later line 219 stands unchanged and uncontradicted. The parts of the second condition and their three values are stated, and the combination of those values (fails if there is no such pair or a part fails, holds if there is one and all hold, unknown otherwise) is the general rule applied, so the two sentences agree. The consequence of R1.1 with R1.3 that ruling 4 records for the owner now comes out without ambiguity: a pair that sets w at a boundary whose unedited pair is missing is an unknown part, so a settled downstream becomes unknown (the repair agent's claim D, which I re-ran). The findings line names A-09 and the analysis's unchecked item (a), not D-03. No new fault.

### Amendment 1.10

Checked: draft line 158, every use of the defined word listed by the repair agent, the definition of contract in Part III, and Derivations 1, 2 and 10.
Draft line 158: "acting on edits and boundaries separately by one-to-one maps"
Reason: The edit map is one-to-one, so the first sceptic's map, which sends both the identity and e to the identity, is excluded. The identity clause now runs both ways because every contract contains the baseline:
Later text line 191: "it contains the baseline \((1,b_0)\)"
so both contracts of a correspondence contain the identity edit, it goes to the identity edit, and by one-to-one-ness nothing else does. I looked for a counterexample with a contract that lacks the identity (an idempotent rule change sent to the identity) and it fails only because such a contract is not a contract; claim I1 of my script checks the counting step. Composition and port-setting are stated both ways. So inverses are correspondences, symmetry holds across two contracts, and a kind is an isomorphism class, as later line 170 says. The false reason is gone; the sentence after it is the later text's own. Derivation 1's translation qualifies by hypothesis 3 as corrected; Derivation 2's by its hypothesis that the two translations correspond in a way that respects the contract's structure, which the repair agent reads as a correspondence of Part II, a fair reading; Derivation 10's exchange is an involution on edits that fixes boundaries. No new fault.

### Amendment 1.13

Checked: amendments 1.38 and 1.39, draft lines 872 and 876, and the proof step after them.
Reason: Both displays now project the model side onto the ports of V and of U, so they restate (F1) as draft line 334 states it. Ruling 6 confines the batch to the displays. What is left, as the repair agent's section 4 says: the prose at draft line 878 still says that the step turns the right-hand side into the model's solution set, not its projection:
Draft line 878: "therefore turns the right-hand side into \(\operatorname{Sol}_{F|U}\)"
This is a small disagreement inside Derivation 11 that ruling 6 sends to batch 3, together with B-02 and the typing of π′π. It is not a fault of the repair.

### Amendment 1.14

Checked: draft line 336 and every use of "constrain".
Draft line 336: "the right-hand side is its own relation together with the declared subnetwork background, projected onto \(V_k\)."
Reason: The defining clause is dropped, as ruling 7 allows, and nothing else changed. No new fault.

### Amendment 1.16

Checked: amendment 1.37 and draft line 867.
Draft line 867: "\operatorname{proj}_{V_{\langle\Gamma'\rangle}}\pi'\pi[\operatorname{Sol}_D(a,b)]"
Reason: The composite's (F2) now carries the projection. The second equality is (F2) for the second transport, whose source is E's assembled organization; the first needs π′ to read only the ports of that organization, which is the typing question the first sceptic already sent to batch 3 (section 4, point 6). The notation for the ports of F's assembled organization borrows that of draft line 338, as the repair agent records. No new fault.

### Amendment 1.19

Checked: draft lines 407 and 410, amendment 1.36 and draft line 712, and whether anything about the restriction is still to be declared.
Draft line 407: "let \(t|_W\) be the transport restricted to the commitments in \(W\)"
Draft line 712: "the family of variations in an assessment of support or boundary (Part VI)"
Reason: The restricted transport keeps the anchors and value maps of the members of W; π, τ and σ are not given per component; the active set is W and both background sets keep their roles, so (E) at W is fully fixed. I found nothing left for an assessor to declare, so removing the word "declared" from the paragraph and the item from the list is right, and the list of declared inputs is one item shorter (reported in section 9 of the amendments file). The family of variations stays, as it should. No new fault.

### Roles of Part II (downstream, absent, unknown)

Checked: the two cases of `sk_b1_roles_rulechange.py`, the repair agent's claims B, C, E and G, and my own case.
Reason: Both of the first sceptic's cases are answered (see 1.07 and 1.08). The claim that every finite case gives the decided verdicts still fails in two places. First, the masker route of 1.08 above makes an independent port downstream. Second, the edit of the second condition is unrestricted:
Later text line 140: "\(C\) contains an edit that sets \(w\) without setting \(u\), and no such edit changes the values \(u\) takes."
An edit that sets w and also changes the rule of a component upstream of u moves u, so the second condition fails and a genuine downstream port comes out not downstream, settled (the repair agent's claim G, which I re-ran). No ruling covers this edit, and the repair agent rightly left it open rather than repair it without a decision; it is open.

### Non-circular dependence, block witness

Checked: later line 354 under draft line 121, and case A.
Later text line 354: "and that does not itself set the queried port"
Reason: As under 1.04. Repaired.

### Symmetry of "of one kind across"

Checked: as under 1.10. Repaired; the first sceptic's map is no longer a correspondence (the repair agent's `b1r_correspondence.py`, claim 1), and the exhaustive check of that script over 1086 small contracts finds no correspondence whose inverse is not one.

### Conflicts with the unchanged text

Checked: each of the four conflicts of section 4.
Reason: Derivation 11's displays agree with (F1) and (F2), with the prose of draft line 878 left to batch 3 by ruling 6; draft line 150 no longer reaches later line 219; neither draft line 407 nor draft line 712 calls the restriction declared; deletion no longer narrows the block witness. All four repaired.

### Changes in what the theory claims without a recorded answer

Checked: the three entries of section 5.
Reason: 1.04 and 1.09 are repaired as above. For 1.07 and 1.08 the entry still fails: through a masker that carries a changed rule, the draft gives a verdict (an independent port downstream) that the recorded answer and the determined repair do not allow.

### Table of outcomes

Checked: section 5 of the amendments file.
Reason: D-03 now reads "does not stand", with "By: none", and amendment 1.09 lists A-09 alone; repaired. A-13 is amended by 1.04, 1.10, 1.26 and 1.40, and I found nothing left of it. A-09 is recorded as amended, but its second half (an independent port made downstream by an edit that does more than set u) survives through the masker; until 1.08 is corrected, A-09 is amended only in part, so this entry still fails.

### Restating sentences

Checked: later line 712 and Derivation 11's displays.
Reason: Both repaired by amendments 1.36 to 1.39.

### Section 9 of the amendments file

Checked: its ten points against rulings 3, 4, 9, 10, 11 and 12.
Reason: It sends the reach of option C of R1.4, the limits on absence (ruling 3), adding pairs that can unsettle a role and the rule stated for roles only (ruling 4), and the other points the rulings named, and it adds the unrestricted edit of the second condition. One point is inaccurate: its sixth point says the masker is pure, which the text does not say (see 1.08). That should be corrected with 1.08; the section otherwise does what was asked, so I count it repaired.

### Reach of R1.4 option C in Derivation 2

Checked: amendments 1.17, 1.31 and 1.32, draft lines 342, 756, 773 and 775, and the repair agent's `b1r_deriv2_model_side.py`.
Draft line 773: "and declared background makes no difference to corresponding components on the model side (Part V)"
Reason: The argument holds. For corresponding components k and k′ with the common anchor, (F1) gives the projection of k's relation joined with the model's background as φ_k applied to the anchor's joint solutions joined with the target's background, and likewise for k′ with φ′; the model-side hypothesis makes each projection the component's own relation; the bijections carry φ_k onto φ′, so they carry one signature onto the other. The anchor-side join is the same set on both sides and does no harm. The script's 10250 covered cases are all of one kind, 4809 of them with background that makes a difference on the anchor side, and 1110 cases without the hypothesis are not of one kind, so the hypothesis does work. The definition of "makes no difference" at draft line 342 keeps its content; the model-side half is used by draft lines 773 and 775. The sentence at draft line 756 is still true. Attack C keeps the two-sided scope, so it is narrower than Derivation 2's claim; the repair agent argues, correctly in my reading, that the mathematical-error clause at later line 744 still covers Derivation 2 under its stated assumptions. Repaired.

### Reach of R1.5's exclusions

Checked: draft line 841 and draft line 835.
Draft line 841: "whose stated exclusions also list the edits that stay on the line but whose counterparts, with the two things exchanged, would leave it"
Reason: The exclusions are named by their rule and stated where the extended contract is named, so the sensory contract and the history are not bound by them. With the extended contract admitting every in-line edit except these, an edit in it has its counterpart in it, so it is closed under the exchange, which is what draft line 845 says. Repaired.

### Derivation 10: how a displacement is modelled (amendment 1.40)

Checked: draft line 841, the repair agent's `b1r_deriv10_displacement.py`, and the signature and twin-kind claims of draft lines 841 and 845.
Draft line 841: "since setting the edited port would replace the whole component"
Reason: The simulation layer has one persistence component per thing, so under draft line 121 setting a later position or velocity would replace that whole component and drop its law at every other step, while the target's thing keeps moving; the faithfulness claim therefore needs the translation the amendment states, and the script shows (F1) failing under the setting and holding under the changed rule. The claim made "By Derivation 1" is the signature claim, which needs (F1) and the single-component reading, not hypothesis 3, so translating a port-setting edit into a rule change does not break it; and the exchange inside the simulation layer maps rule changes to rule changes, so the twin-kind claim keeps clauses 3 and 4. The words "from that step on" are loose (the law changes at the edited step and is kept after it), but I found no reading on which they give a wrong verdict. The amendment is marked wording and names A-13, as ruling 11 asks. Repaired.

### Open after the repair round

- Amendment 1.08: a masker that sets u′ and carries a changed rule is still admitted by draft line 140, and through it an independent port comes out downstream (`sk_b1r_masker_recheck.py`, claims M1 to M4). The correction that ruling 2 asks for (maskers are pure) is not in the text. With it, the roles item, the entry on changes without a recorded answer for 1.07 and 1.08, and the outcome of A-09 stay open.
- The edit of the second downstream condition (later line 140) is not required to be pure, so a changed rule riding on it can make a genuine downstream port come out not downstream (the repair agent's claim G). No ruling or recorded answer covers it; it needs a decision or a ruling before a later round can repair it.
- Derivation 11's prose at draft line 878 still names the model's solution set rather than its projection; ruling 6 leaves it, with the rest of Derivation 11, to batch 3.
- Four quotations in section 2 of this file (at its lines 105, 119, 131 and 153) quote words of the first sceptic's draft that the repair changed, not moved, so the quotation check now fails on them; they were left as written, since only a moved line may be corrected.

## 10. Re-check after the second correction

A third sceptic, a fresh research agent working LLM-assisted, made this re-check once. In this section "the draft" is the candidate draft I rebuilt from the amendments file as the correction left it, into `.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate_recheck2/` (forty-two amendments applied, 870 lines in, 873 lines out); it is identical to the correcting agent's `candidate_round2`, and against the draft of section 9 it differs only at its lines 138, 140, 144 and 150 and in the list of amendments. "The correcting agent" is the agent that made the second correction, recorded under "### Second correction" in section 11 of the amendments file. "Pure" and "masker" mean what they mean in section 9. What I did: I read Parts II and VII of the later text, the diff of the amendments file against commit 0ceb3d0 word by word, the role paragraphs of the draft (its lines 131 to 150), the difference between the two drafts, the changed and new amendments, the row for A-09, sections 9 and 11 of the amendments file, and the scripts named below. I re-ran `sceptic/sk_b1r_masker_recheck.py`, `b1r_roles_setting.py` and `b1r2_roles_pure_edits.py` (all exit 0) and wrote `semantics/spec/05_revision/batch_1/scripts/sceptic/sk_b1r2_composite.py`, which exits 0. What I did not do: I did not run the kernel, the harness or the test suite, I did not re-check any amendment other than 1.08, 1.09, 1.41 and 1.42, and my search, like the correcting agent's, is finite evidence, not a proof.

| Item | Verdict | Reason in one sentence |
|---|---|---|
| a. Fault (a), the masker | passes | Every masker that is an edit must be pure and set neither u nor w, the second sceptic's masker supplies no comparison, the edit on u is the pure edit of the first test, and no other sentence defines the masker. |
| b. Fault (b), the second condition | passes | The edit of the second condition must set w alone and be pure, so claim G's rule change is no part of it, and amendment 1.09 states the parts in the same words. |
| c. The class of fault | still fails | The composite of the masking comparison and the composites of the holding condition are required to be pure but not to set what their two edits set, so a pure composite that also sets w makes an independent w downstream, settled, and a composite that drops the setting of u makes a dependent w absent, settled. |
| d. The correcting agent's script | still fails | It encodes the words faithfully except that it reads every composite as the union of its two edits, which the words do not say, and the cases this leaves out break the words (item c). |
| e. R1.6 | passes | The drafted option is A and no more; its unstated consequences are recorded below as doubts for the owner. |
| f. Nothing else changed | passes | Every change in the diff is one of the two corrections, a sentence that restates them, or bookkeeping that keeps the file in step. |
| g. The decided content still holds | passes | R1.1, R1.2 and R1.3 read as before, and every other use of downstream, output, observation and masking in the draft still reads correctly. |
| h. The new text's manner | passes | The new clauses say nothing about history, use the later text's notation, and every new clause is used. |
| i. The record | still fails | The row for A-09 records it as amended, and point 6 of section 9 says no role comparison reads an edit that does more, although A-09's second half survives through the composite, which section 11 lists only as an unstated wording. |

### a. Fault (a), the masker

Checked: draft lines 140 and 144 against the second sceptic's case (claims M1 to M4), word by word, and my claim P1.
Draft line 140: "\(a_m\) sets the masking port \(u'\) and may set other ports but sets neither \(u\) nor \(w\)"
Draft line 140: "each of \(a_u\), \(a_m\) and the composite replaces only the components that assign the ports it sets"
Reason: The masker of M1 to M4 sets u′ and replaces the component of w by the rule w = u; that component assigns no port the masker sets, so the masker is not pure and supplies no comparison. The sentence that only permitted pure maskers is gone; draft line 144 keeps only the consequence that \(a_m\) may set any ports other than \(u\) and \(w\), which agrees with line 140, so there is one definition of \(a_m\). The edit on u is the pure edit of the first test: line 140 says it sets u alone, as in the first condition. The sentence of draft line 144 that masking requires a genuine port-setting intervention still reads more widely, but it states a requirement and admits nothing that line 140 excludes. The boundary that may play the masker is not an edit: with it the comparison is the first test at that boundary, which already reads every boundary, so it adds no verdict.

### b. Fault (b), the second condition

Checked: draft lines 138 and 150 against claim G of `b1r_roles_setting.py` and the correcting agent's claims G, U and O, which I re-ran.
Draft line 138: "\(C\) contains an edit that sets \(w\) alone, replacing only the components that assign the ports it sets"
Reason: The edit of claim G sets w and replaces the component of x, which assigns no port it sets, so it is not pure and is no part of the condition; with a pure edit setting w alone, w is downstream, settled. Draft line 150: "whose edit sets \(w\) alone, replacing only the components that assign the ports it sets, is a part"
These are the words of line 138.

### c. The class of fault

Checked: every edit the role paragraphs mention. The input edit (draft line 133) is read by no direction verdict. The edit on u in the first test is pure and sets u alone. The masker is pure (item a). The boundary masker adds no verdict (item a). The holding edits are pure. The edit of the second condition is pure and sets w alone (item b). The observation edit (draft line 148) is read only by the observation role, not by dependence, absence, unknown or downstream. That leaves the composites, of the masking comparison and of the holding condition.
Draft line 111: "closed under a partial associative composition with identity \(1\)"
Nothing in the draft relates the components a composite replaces, or its relations, to those of its two edits, and draft line 140 asks only that the composite be pure.
Reason: `sk_b1r2_composite.py` builds two cases on the words. K1: ports u, u′ and w, two-valued; u and u′ free; w's component is w = 0, so w is independent of u. The contract holds, at one boundary, the identity, the pure edit setting u to {1}, the pure masker setting u′ to {0}, their composite, and a pure edit setting w to {0}; the composite is a pure edit that sets u to {1}, u′ to {0} and w to {1}. The masking comparison shows w moving, the second condition holds, and w is downstream of u, settled: the defect of A-09's second half, now through the composite. K2: w is the exclusive-or of u and u′; the contract holds the identity, the pure settings of u and of u′, and composition gives a_u∘h = h and a_u∘a_u′ = a_u′. Every holding and its composite are present and pure, no comparison moves w, and the dependence is absent, settled, although w depends on u. Both tables are checked to be partial associative with identity (claim A1); read as unions, K1 is not shown and K2 is shown (claims K3). Exhaustively over the 19683 organizations and six ordered pairs of the correcting agent's universe, on small contracts whose composition tables are checked to be associative, a composite that also sets w turns an absent dependence into a shown one in 44850 cases, and the composition a_u∘h = h turns a shown dependence into an absent one in 11460 cases (claims S1). The fault is not new: before the correction the composite was not restricted at all.
What a correct amendment must do: in the masking paragraph and in the holding condition, require each composite to set exactly the ports its two edits set, to the same target sets, and to replace exactly the components they replace; for example, at draft line 140 "the composite sets exactly the ports that \(a_u\) and \(a_m\) set, to their target sets, and replaces only the components they replace", and at draft line 144 the same of "its composite". This carries out W1.2 and R1.2 and needs no new answer. Defining composition once for all edits in Part II would reach further and is a question for the owner.

### d. The correcting agent's script

Checked: `b1r2_roles_pure_edits.py` against draft lines 121 to 150, and its account in section 9, point 6, and section 11 of the amendments file.
Reason: Its dependence, masking, holding and second-condition functions follow the words, with three departures. It reads a composite as replacing what its two edits replace (its header says so), which is stricter than the words, and the cases it leaves out break the words (item c). It has one boundary and one assigning component a port, so it does not reach the boundary masker or a component that assigns two ports. It does not require the edit on u in the masking comparison to be in C, which is looser if the words require it, though with union composites the comparison it reads is a genuine one. Its universe and property are as its account says: 19683 organizations on three two-valued ports, base contracts F, F1 and F2, one added impure pair, six ordered pairs, 122940018 checks with no changed verdict under the words and 6821040 under the words before the correction, and 11484 cases where options A and B differ; I re-ran it and it exits 0 after about 22 minutes. Its inertness claim (claims I) is therefore evidence only under the union reading of composites.
What a correct amendment must do: nothing in the script; once the text says what a composite sets and replaces (item c), the union reading becomes the words.

### e. R1.6

Checked: amendment 1.41 against option A as section 9 of the amendments file states it, the correcting agent's claims U and O, Part VII (later lines 441 to 474), and the later text's own second condition.
Later text line 140: "\(C\) contains an edit that sets \(w\) without setting \(u\), and no such edit changes the values \(u\) takes."
Reason: Amendment 1.41 drafts option A and nothing more; 1.09 follows it. Part VII's production and direction sets s alone by replacing the shadow relation, so its verdicts stand. The consequences the correcting agent did not state are recorded under "Doubts for the owner".

### f. Nothing else changed

Checked: the diff of the amendments file against commit 0ceb3d0, word by word, and the difference between the draft of section 9 and the draft.
Reason: The changes are the front matter's method line; the rows and texts of 1.08 and 1.09; the new amendments 1.41 and 1.42; the rows for the roles, Part VII and A-09; the tables of section 7 and section 8; R1.6 and points 6 and 11 in section 9; the scripts paragraph and the open items of section 11; and the new "### Second correction". Each restates the corrections or keeps the file in step with them. The draft changes only at its lines 138, 140, 144 and 150.

### g. The decided content still holds

Checked: draft lines 135 to 150, and every other use of "downstream", "mask", "observation" and "output" in the draft (lines 87, 176, 201, 368, 445 and 534 among them).
Reason: Both pairs of each comparison must still be in C (R1.1); absence still needs the exhaustive pure holdings and is unknown otherwise (R1.2, though item c shows the composites can meet it falsely); unknown parts still combine by the rule of draft line 150 (R1.3). Draft line 445 sets h, θ and s each alone by replacing its own relation, so s is downstream of h and θ and is the output; draft line 368 and the kinds' list use the words informally and conflict with nothing.

### h. The new text's manner

Checked: draft lines 138, 140, 144 and 150.
Reason: No word speaks of versions, drafts, amendments or rulings, and there is no "now" or "no longer"; "pure" is not used in the text, which spells the condition out; every new clause is read by a role; the notation is the later text's.

### i. The record

Checked: the row for A-09 in section 5, R1.6 and points 6 and 11 in section 9, and "### Second correction" in section 11 of the amendments file, against the draft and the scripts' output.
Reason: R1.6 and point 11 say what the text says, and the numbers of point 6 and the scripts paragraph match the script's output. But A-09 is recorded as amended, and point 6 says that no role comparison reads an edit that does more, while the composite of K1, which sets w though neither of its edits does, is read by the masking comparison and makes an independent w downstream; section 11 lists the gap only as a wording left open.
What a correct amendment must do: record A-09 as open on the composites until item c is repaired, and say so in point 6.

### Open after the second correction

- The composites of the masking comparison (draft line 140) and of the holding condition (draft line 144) need not set what their two edits set, so an independent w can come out downstream and a dependent w absent, both settled (`sk_b1r2_composite.py`, claims K1, K2 and S1). With it, the outcome of A-09 and the record of item i stay open.
- Derivation 11's prose at draft line 878, left to batch 3 by ruling 6.

### Doubts for the owner

- Under R1.6 option A, a contract whose only edits that set w also set another port, or change a rule, makes w not downstream, settled (point 11 of section 9). That is a settled negative verdict reached because a comparison is missing, which R1.2 treats as unknown for the dependence. An option the correcting agent did not draft would make the second condition unknown where C has no part. The later text's own wording, that C contains an edit setting w, makes the condition fail when there is none, which supports the settled verdict, so this is a doubt, not a fault.
- What it is for a component to assign a port is not defined. If one component assigns both w and another port, an edit that sets w alone replaces it and frees that port, yet is pure by the words; the edit of the first test and of the second condition can then do more than set one port. The universes searched give each port its own component and do not reach this.
- The observation role (draft line 148) reads its edit in A, not in C, and does not require that edit to change only the reading, although the sentence glosses it as changing only the reading. No direction verdict reads it, so it is outside this correction, but it sits beside R1.1.
- The input role (draft line 133) still admits an edit that sets the port alone and replaces other components, as the correcting agent records.
