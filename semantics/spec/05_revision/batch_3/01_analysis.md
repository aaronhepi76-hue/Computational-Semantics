---
title: "CFS revision, batch 3 (transports): analysis"
created: 2026-12-11
status: draft
method: "LLM-assisted. One research agent read the later text in full, re-checked every finding of the batch that no sceptic had judged, trying first to refute it, sorted the standing findings into determined repairs and questions for the owner, and set out the options for each question with their consequences and a recommendation. It ran no kernel code and no test, since no kernel code covers this batch, and its finite checks are small hand-built cases, not proofs. It contains no amendment wording. No second agent has checked it, and the repository owner has not reviewed it. Nothing in it is approved."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 3 (transports): analysis

Nothing in this file edits the later text, the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read and what was not

Read in full: the later text (lines 1 to 882); the design of the revision; audit 12's index (sections 1 to 12), auditor B's report 02 (findings B-01 to B-16, its derivation table and its sections 5 to 9), the sceptic's verdict on B-02 in `verdicts_02.md`, auditor C's findings C-08, C-09 and C-15 with that report's register table and term table, and auditor D's finding D-14; audit 11's section 8, problems 7, 10 and 11; the register (audit 10) at G-01, G-05, T-13, T-14 and T-15; the decisions ledger at section 2, items X2, X8, X16, B1, B7 and B8, and section 8 with the answers recorded for R1.1 to R2.11, the rulings of batches 1 and 2 and what each batch left open; spec 01 at CFS-S09; batch 2's last verdicts (section 9).

In the draft that batches 1 and 2 produced, read at the paragraphs this batch touches: draft lines 28 to 62, 106 to 175, 215 to 254, 295 to 364, 392 to 416, 706 to 735 and 750 to 883, with the line map that ties draft lines to later lines. In this region the draft keeps the later text's numbering up to Part VI and runs one line ahead of it in Part XVI (later line 862 is draft line 863).

In the code I read, without running or importing anything, the IR's record of the (T2) bound (`TrajectoryBoundT2` in `src/fable_harness/ir/verdicts.py`), found by a search for the word Lipschitz. Not read: audit 12's reports beyond the findings named; specs 00, 02 and 03; the rest of the kernel, the IR and the tests (the ledger and the design record no code for composition, kinds of transport, (R), the map class or populations); the research witnesses behind CFS-S03 and CFS-S06. No literature was consulted or needed, and no outside service was used.

Four scripts were written for this analysis under `semantics/spec/05_revision/batch_3/scripts/`. Each encodes small finite cases and prints one line per claim; each exits 0 with every claim holding.

- `b3_composition_readings.py` (12 claims; B-02, B-03, B-04, D-14, R3.2, W3.1, W3.2, W3.3). It encodes organizations with a background partition, transports with port-by-port maps, (F1) with its projection, (F2), composition and the three conditions of Derivation 11, under the three readings of the restricted assembled source. A plain run enumerates 3,059 faithful first transports and about 340,000 pairs with a second transport in 46 seconds; `--full` enumerates 6,546 first transports and about 715,000 pairs in 1 minute 43 seconds. Both runs report no counterexample to Derivation 11 under any reading.
- `b3_occlusion_runs.py` (7 claims; Derivation 10, carried item 4, W3.7).
- `b3_population_bounds.py` (7 claims; B-05, W3.4; B-13, W3.6).
- `b3_relabel_class.py` (5 claims; B-10, W3.5).

I also re-ran auditor B's `cfs_b_checks.py` with `python3 -I`. Its check 3 (three readings of the assembled source in one diagonal case) and check 4 (the zero-Lipschitz case of (T2)) report what report 02 says they report.

## 2. Every finding of the batch

The batch's findings are B-02, B-03, B-04, B-10, B-15 and D-14 (group 3), B-05, B-11, B-13 and C-15 (group 12), and B-09, C-08 and C-09 (group 11). The seven items carried from batches 1 and 2 were re-checked like findings nobody had judged. Five of them stand and are numbered N3-01 to N3-05; two do not stand and are listed by their carried number.

| Id | Judged by a sceptic | Status | Kind | Question or repair | Reason in one sentence | Script |
|---|---|---|---|---|---|---|
| B-02 | yes | stands with correction | determined repair | W3.1 | The sceptic's correction holds: the composite and the identity law are undefined when the second transport anchors to background, and Derivation 11's own condition 3, read strictly, already confines the anchors to the active components. | `b3_composition_readings.py` |
| B-03 | no | stands | question for the owner | R3.2 | The restriction of the assembled source has three readings; the proof is valid on each, but condition 3 does its stated work only on one, and that one costs the identity at some objects. | `b3_composition_readings.py` |
| B-04 | no | stands | determined repair | W3.3 (its identity clause follows R3.2) | The objects and arrows of the category are not typed; closure and associativity follow once they are, and the identity depends on the reading R3.2 settles. | `b3_composition_readings.py` |
| B-10 | no | stands | determined repair | W3.5 | Derivation 8 transports carriers, relations, transports, histories and contracts but not the declared inputs a claim now carries, and a map class restricted by description is not preserved by relabelling. | `b3_relabel_class.py` |
| B-15 | no | stands with correction | determined repair | W3.8 | The two port sets are one set named twice, and "exposure-complete" is defined in substance but not by name; the placement of later line 282 is a matter of layout. | none (nothing to compute) |
| D-14 | no | stands | code only | none | No executable test covers Derivation 11's conditions; the finite checks of this batch are not a kernel test. | none |
| B-05 | no | stands | determined repair | W3.4 | The corollary of Derivation 3 holds when one combining rule is common to the population, as its aspect already is, and fails member by member. | `b3_population_bounds.py` |
| B-11 | no | stands | question for the owner | R3.3 | The population is fixed relative to the analyst's act, and the ban on changing it turns on a motive, unlike the text's own rule for scopes. | none (no case needs computing) |
| B-13 | no | stands | determined repair | W3.6 | The convention 0^0 = 1 is needed in the sum at every step, and the bound the text says is applied to a step-indexed history is the product-and-sum bound, which it does not state. | `b3_population_bounds.py` |
| C-15 | no | stands | determined repair | W3.9 | A lineage record gives pairs per variant, while Derivation 3 uses one history; the proof of Derivation 3 fixes which pairs that history holds. | none |
| B-09 | no | stands | question for the owner | R3.4 | A failure inside a transport's normal conditions and outside the physical operating conditions is classified both as a possible malfunction and as a limit. | none |
| C-08 | no | stands | question for the owner | R3.4 | The same conflict, found independently, with a regulator selected on a history including 50 °C and engineered for 0 to 40 °C. | none |
| C-09 | no | stands | question for the owner and determined repair | R3.1, W3.10 | The decomposition and the map class are both supplied by the physical module and listed among declared inputs; the test of an objective account is negative only and "controls" is used without a definition. | none |
| N3-01 | no (carried item 1) | stands | determined repair | W3.2 | Derivation 11's prose names the unprojected solution set, and its (F2) display uses a port set defined only for the first transport's target. | `b3_composition_readings.py` (encodes the projected form) |
| N3-02 | no (carried item 2) | stands | determined repair | W3.1 | Read with the disjointness that amendment 1.05 adds, an anchor that contains background is ill-typed, but no sentence says anchors lie among active components. | `b3_composition_readings.py` |
| N3-03 | no (carried item 3) | stands | determined repair | W3.2 | The composite translation applies the second map to the whole image of the first, while the second transport's source has only the ports of the assembled active organization. | `b3_composition_readings.py` |
| N3-04 | no (carried item 4) | stands | determined repair and question for the owner | W3.7, R3.7 | Derivation 10's closing claim is not derived: three of its four gaps are closed by the derivation's own words, and the direction of the transport (R) is applied to is not. | `b3_occlusion_runs.py` |
| N3-05 | no (carried item 6) | stands | question for the owner | R3.1 | Draft line 248 and draft line 712 make the map class declared, while later line 638 has the physical module supply it. | none |
| carried item 5 | no | does not stand | none | none | Within the parts this batch covers, every use of a composite edit is either a hypothesis or a stated effect, so nothing needs a definition of what a composite sets. | none |
| carried item 7 | no | does not stand | none | none | With the scope words removed, the translation is total on the source's values, which is what (F1) and the question-fidelity clause already assume. | none |

## 3. The re-checks

### B-03: the restricted assembled source

I tried first to refute the finding by showing that the text fixes one reading. Draft line 129 ends with a sentence that seems to settle it:

Draft line 129: "when an assembled source is intended, the notation explicitly contains \(D|\langle U\rangle\)."

That sentence fixes what Sol_{D|⟨U⟩} means, but not what Sol_{(E|⟨Γ⟩)|V} means. Part II defines restriction for an organization with a declared partition (draft line 129), and the assembled source E|⟨Γ⟩ is an organization whose partition no sentence states. Three readings are open: the assembled source counts both of E's background sets as background included in every check (reading R3 in the script), keeps E's partition (R1), or keeps no background in its restrictions (R2). The finding stands.

What the finite search adds. Derivation 11's proof is valid on all three readings, provided condition 3 is read the same way as the second transport's (F1). The script found no counterexample on any reading, over the reduced family (about 340,000 pairs with a second transport) and the full family (about 715,000). The readings differ in which second transports count as faithful and in whether condition 3 does any work:

- On R1, condition 3 compares a set with itself, so it always holds: every faithful second transport composes. The script confirms this on every pair.
- On R3, condition 3 fails for some faithful second transports, and their composite is not faithful (1,684 cases in the reduced run, 5,000 in the full run). This is the work the text gives condition 3:

Later text line 860: "No assembly background may introduce a constraint on \(\mathcal P(U)\) that is absent from the corresponding subnetwork relation."

- On R3, the identity fails at some objects. In the script's finite case, E has one port w, an active component k (w free) and assembly background g (w = 0). The identity at E, taken as a second transport from E|⟨Γ⟩ to E, is not faithful on R3, and condition 3 fails for it, because R3 reads g in the identity's own subnetwork check while E|{k} does not. On R1 the identity is faithful and condition 3 holds. On R3 the identity survives only at objects whose assembly background makes no difference to their active ports (checked in the script).

So the question is one of theory: on R1 the category sentence is unconditional on faithfulness, but the sentences about assembly background are idle. On R3 those sentences do their work, but the category has identities only at some objects. That is R3.2.

### B-04: typing, closure, associativity and identity

I tried to find a counterexample to closure. None exists, given W3.1's anchor rule. Condition 3 for a composite t'∘t followed by t'' compares the restriction of F|⟨Γ'⟩ with the restriction of F, for t'''s anchors; condition 3 for t' followed by t'' compares the same two sets. The condition therefore concerns only the middle organization and the later transport, and is the same for both bracketings. Condition 3 for t followed by t''∘t' is condition 3 for t followed by t' at the set λ''(U), which lies inside Γ' by W3.1, so it holds when the pair (t, t') meets the condition. Condition 2 composes by inclusion, and condition 1 holds for the composite because a union of exposed sets, each containing every port its anchor shares with the rest of D, contains every port the union shares. Associativity holds, as later line 877 says, where both sides are defined.

The gap the finding names stands. An arrow t runs from D to E, and the next arrow runs from E|⟨Γ⟩, which differs from E when E has components that are neither active for t nor background. The objects and arrows are not stated, and the identity is asserted, not shown. The repair is determined (W3.3), except for the identity clause, which depends on R3.2. On R1 there is an identity at every object, with the non-background components as its active set. On R3 there is one only where assembly background makes no difference, and the category sentence then needs that limit.

Graded composition at later line 398 inherits the same conditions pair by pair. Audit 12 found that an uncountable contract needs measurable fidelity sets and a measurable pair translation. That is a further hypothesis of (FC), which no finding of this batch carries.

### B-10: Derivation 8 and the declared inputs

I tried to refute it by reading "transports" at later line 824 as including the class of admissible transports. That reading saves the case only if the class is carried along the bijection. The script checks auditor B's case. The identity map on values 0 to 3 is in the monotone class. Relabelling the target's values by a non-monotone bijection g moves the map outside the untransported class, and inside the class transported along g.

Later text line 824: "Transporting all carriers, relations, transports, histories, and contracts along structure-preserving bijections preserves (E), (G), (P), (EK)."

The finding stands. The repair adds the declared inputs and indices a claim carries to the data transported. It is determined, because the derivation's claim is that predicates defined over the transported data are preserved, and a claim's verdict now reads its map class, background partition, standard, interpretation, setting, boundary and resource contract, and population (draft line 712). The two other repairs report 02 lists would each change what the theory claims. Requiring every class to be stated invariantly would forbid the resource-defined classes that draft line 248 allows. Excluding resource-defined classes from the derivation would weaken its claim.

Later line 826 already keeps resource-indexed reason use outside equivariance. This is consistent with W3.5, because the resources are transported with the rest and the recodings they admit move with them.

### B-15: two port sets, one term and one placement

I tried first to show that the two port sets differ. The ports of E read by the second transport in its checks for U are the exposed ports of its anchors for U, ∂λ'(U), because (F1) for t' reads the anchors' relations only through their exposed ports (draft line 334), and its maps read only exposed ports (later line 246). Later line 254's "exposed anchor boundary" is the same set.

Later text line 254: "the source relations used by the second transport agree, on the exposed anchor boundary, with the relations used by the first transport at the corresponding subnetwork."

The finding therefore stands with a correction: there is no difference in content, only two names for one set. "Exposure-complete" (draft line 250 and Derivation 11's condition 1) is the property defined at later line 246, that the exposed ports include every port the anchor shares with the rest of D, and nothing ties the name to the definition.

Later text line 246: "The exposed ports include every port the anchor shares with the rest of \(D\), so no tie to the rest of \(D\) bypasses them."

Later line 282, the formal paragraph on normal conditions, sits under the heading of social and distributed production; moving it under the provenance definitions changes nothing the theory claims. W3.8 is determined.

### D-14: no executable test

The finding stands and is code only. This batch's script is a finite check of the derivation under three readings, not a kernel test, and W6-T12 remains pending. Section 13 says what a kernel test would need once R3.2 is answered.

### B-05: the corollary of Derivation 3

I tried to refute it by reading "is fixed by its values at the factors" as one dependence across the population. That reading is available, but the sentence does not force it, and the corollary's other case states its common dependence explicitly.

Later text line 786: "Suppose every member of \(\mathcal T\) depends on the pairs of \(C\) only through an **aspect** \(r:C\to R\), so that \(r(a,b)=r(a',b')\) gives every member the same value at both pairs."

The aspect is common to the population; the combining rule is not said to be. The script shows both sides. With one rule common to the population, over all 19,683 rules on values 0 to 2, members that agree on H agree at every composite of edits in H up to three factors, and can still differ at a composite whose decomposition is new to H, as the corollary says. With a rule per member, two members that agree on H differ at the composite of its two edits. The repair states that the rule is common, as the aspect already is (W3.4). It is determined: the corollary's conclusion and its proof by induction need the common rule, and the per-member reading makes the corollary false, which the text's clause on mathematical errors (later line 744) treats as an error, not as a choice.

### B-11: when the population is fixed

I tried to refute it by reading "fixed before Derivation 3 is applied" as "fixed before the unseen result is known". The sentence does not say so, and the next sentence mentions the unseen result as a separate time:

Later text line 262: "It may not be enlarged or restricted after an unseen result merely to make the result appear determined or surprising."

So a population first stated after the result and before the derivation is applied meets the first rule, and is caught by the second only if the change was made "merely" to obtain a verdict, which is a test of motive. The text's rule for scopes works by record, not by motive:

Later text line 65: "it is caught by the requirement that the exclusion be stated."

Later text line 213: "a narrowing adopted after a failure is a new claim at a new index."

The finding stands. Whether to keep a motive test, adopt the rule of record, or require fixing before the result changes what an underdetermination claim may assert, so it is a question (R3.3).

### B-13: the (T2) bound

Auditor B's check 4 and this batch's script agree. With Λ = 0 and a one-step defect of 1, the error after one step is 1; the bound gives 1 only with 0^0 = 1 in the first term of the sum at step 1. The text places the convention "at the initial step":

Later text line 496: "the Lipschitz constant is nonnegative, with \(0^0=1\) at the initial step."

Every term Λ^0 needs it, at every n ≥ 1, as does Λ^n at n = 0. Stating where it applies is determined.

For a reactive target the text indexes the constants by step and says the bound "is applied to that history". The argument of (T2), applied step by step, gives the bound with the product of the step constants and a sum of each step's defect times the later constants. The script checks this bound on 20,000 random step-indexed trajectories and finds that it is never larger than the single-constant bound with the suprema, and strictly smaller on some. The suprema bound is a consequence of the product-and-sum bound when the suprema are finite. Stating the product-and-sum bound states what the text says is applied, so I treat it as determined (W3.6). The other repair report 02 lists, saying that suprema are meant, would give no bound to a finite history with an unbounded step constant, which the text's own words do not suggest.

Spec 01's CFS-S09 also proposed a time index in graded composition. No finding of this batch asks for it, and the later text does not carry it. It stays with ledger item B1 (section 6).

### C-15: per-variant pairs and one history

I tried to refute it with C-15's own "against": the union of the pairs is the obvious H. Which union, though, is not obvious. Pairs at which displaced variants were compared only among themselves did not test the retained practice. The proof of Derivation 3 fixes what H is:

Later text line 784: "Retention on \(H\) depends only on the candidates' behaviour at the pairs of \(H\), so it constrains only \(\{L_j(a,b):(a,b)\in H\}\)."

For a lineage, then, H for the retained practice is the set of pairs at which retention read the behaviour of the retained variant: the union of the pairs under which that variant was retained, as the record identifies them (later line 610). The finding stands and the repair is determined (W3.9). It matches later line 282, which already lets a history be recorded component by component.

### B-09 and C-08: limit and malfunction

I tried to refute the conflict with later line 284, which says the two sets of conditions are supplied "separately", and with later line 636's "not the same field":

Later text line 636: "A failure under conditions the physical organization was not organized to meet is a limit; a failure under its normal operating conditions can be a malfunction"

Later text line 305: "A failure outside the normal conditions is a **limit**, not a malfunction."

Both sentences classify "a failure", and neither names its subject. C-08's regulator, selected on a history that includes 50 °C and engineered for 0 to 40 °C, fails at 50 °C. Under later line 305 the failure lies inside its transport's normal conditions, and since it tracked there as produced, it is a malfunction. Under later line 636 it lies outside the operating conditions, so it is a limit. B-09's correction holds: the conflict runs in one direction only, because later line 636 says only that a failure under the operating conditions "can be" a malfunction. Both findings stand, and which classification stands is a choice of theory (R3.4).

### C-09: supplied or declared

I tried to refute it with C-09's own "against": "declared before the verdict" may mean only that what the physical module supplies is recorded first. That reading makes later line 638 consistent with itself, but not with draft line 712. Draft line 712 lists the decomposition and the map class as inputs "that the semantics records and does not supply", besides the two primitives, so an item the physical module supplies is not, on the text's own terms, a declared input.

Later text line 638: "the physical module supplies the decomposition and the admissible map class."

Draft line 712: "the physical decomposition and admissible map class of a mechanistic claim, and the map class of any other claim that ranges over transports (Part IV)"

The double placement stands, and with carried item 6 it is R3.1.

The second half of C-09 also stands. "Objective account" (later line 634) has only a negative test, and "controls" (later line 638) is not defined. Saying that the requirement on the physical organization is the stated negative test, and that controls are the comparison systems a mechanistic claim names, describes what the text already does without adding a test. That is W3.10. A positive test of objectivity is ledger item X16 and stays open (section 6).

### N3-01 (carried item 1): Derivation 11 after the projections

Batch 1 put the projections into Derivation 11's three displays (draft lines 867, 872 and 876). The prose after them still reads the unprojected set:

Draft line 878: "Projecting the first equation onto those ports and applying \(\phi'_U\) therefore turns the right-hand side into \(\operatorname{Sol}_{F|U}\)."

The display at draft line 876 has the projection onto V_U on its right side, so the prose and the display say different things. The (F2) display uses V_⟨Γ'⟩ for F, while draft line 338 defines the symbol only for the target E of the first transport and its active set Γ:

Draft line 338: "The assembled active organization agrees on its own ports, written \(V_{\langle\Gamma\rangle}\), those of \(\Gamma\) and of both background sets:"

The chain at draft line 867 also applies π' to π[Sol_D] without first projecting onto V_⟨Γ⟩, which is carried item 3 (N3-03). The re-derivation goes through with the projections: (F2) for t gives the projection of π[Sol_D] onto V_⟨Γ⟩, π' applied to that set and projected onto V_⟨Γ'⟩ gives Sol_{F|⟨Γ'⟩} by (F2) for t', and π' reads only ports of its source. The repair defines V_⟨·⟩ for any organization and active set, inserts the projection in the prose and the chain, and changes no claim (W3.2).

### N3-02 (carried item 2): anchors and amendment 1.05

Amendment 1.05 made the background sets disjoint from the active components (draft line 127). Draft line 129 defines D|U only for a set U of active components. (F1) reads Sol_{λ(U)}, the restriction to the anchor. An anchor containing a background component therefore makes (F1) undefined, and the same holds for the second transport in Derivation 11, which is the sceptic's strict reading of condition 3. This does not reopen amendment 1.05, which holds; the gap is that no sentence draws the consequence. The repair states that anchors lie among the source's components outside its declared background, and gives the identity transport the non-background components as its active set (W3.1, with B-02). The script's finite case shows such a transport faithful and the background anchor excluded.

### N3-03 (carried item 3): the composite translation

Later line 252 has the composite translate "by π'π". The second transport's source is E|⟨Γ⟩, whose ports are V_⟨Γ⟩, while π maps X_D into all of X_E. Before π' can apply, π's value must be projected onto V_⟨Γ⟩; port by port this is automatic, because each port of F is computed from ports of the second transport's source. So the repair is notational (W3.2). Identity after t equals t up to that projection, which the script checks in its finite case.

### N3-04 (carried item 4): Derivation 10's closing claim

Batch 2 found that Derivation 10 does not derive (EK). Deployment needs a representation, (R) needs an interpretation that agrees with the transport's translation (the answer recorded for R2.4), and the derivation states none. Four points:

(a) The interpretation. Stating that the interpretation of the episode's representation claim is the translation of the transport that claim names, on that transport's contract, is determined. It is the only interpretation (R) accepts once the transport is fixed, and the derivation has no other. This is W3.7, part one.

(b) The direction. (R) reads a transport from the carrier's organization to the content:

Draft line 301: "\operatorname{Faithful}_{C_o}(t:\operatorname{Org}_\ell(o)\to c)"

Derivation 10's t_1 runs from P to S_1, anchoring S_1's persistence components in P's continuity subnetworks. The carrier is the constructed simulation, so t_1 runs into the carrier, not out of it. The derivation's words do not say which transport the representation claim names. Three answers are open, and they differ in what (R) claims or in what Derivation 10 must show. That is R3.7.

(c) The occlusion in t_1's translation. Draft line 841 has t_1's τ translate displacement and velocity edits, and says nothing of occlusions, although the extended contract contains them and S_1 now has a readout component for occupancy. The script shows that S_1's unedited readout disagrees with P's occupancy at both occlusion pairs, and that a readout edit showing the occluded cell as empty agrees with both. Since the derivation claims t_1 is faithful on the extended contract, and τ must preserve composition, the occlusion's translation is fixed: it is that readout edit at the steps the occlusion covers. This is determined (W3.7, part two).

(d) The steps an occlusion covers. The second stated run decides it:

Draft line 841: "Under the occlusion composed with setting the first thing's velocity to zero while it is hidden, it runs \(\{1,5\},\{5\},\{5\}\)."

If the occlusion hid cell 2 only at step 2, the stopped thing would show at step 3 and the run would be {1,5},{5},{2,5}. Only an occlusion that also covers step 3 gives the stated run, and an occlusion at every step gives both stated runs (checked in the script). That an occlusion hides its cell at every step is determined (W3.7, part three); P's admitted edit "occlude a cell" carries no step index, unlike "set a thing's velocity at a step", which agrees.

With (a), (c) and (d) repaired, the closing claim follows if the representation clause is applied to a transport that is faithful on its contract and directed at P. Which transport that is depends on R3.7. Batch 2's ruling 11 asked this batch to settle the direction; the derivation's words do not settle it, so it is put to the owner.

### N3-05 (carried item 6): who supplies the map class

Draft line 248 (amendment 2.11) has every claim that ranges over transports declare its class. Draft line 712 lists the map class of a mechanistic claim among the declared inputs. Later line 638 has the physical module supply it. The three cannot all stand as written. This is the same point as C-09's first half, and R3.1 carries both. Amendment 2.11 is not reopened: under every option of R3.1 a claim that ranges over transports still has a class on record before the verdict, and the options differ only in where a mechanistic claim's class comes from.

### Carried item 5: composites outside the role comparisons

This item does not stand within this batch's parts. The composite translation (later line 252) and the edit condition of (F2) read a composite only through τ(a_2a_1) = τ(a_2)τ(a_1), a condition on the translation, not on what the composite sets. Derivation 11 reads edits only through the relations supplied at each pair. The corollary of Derivation 3 makes "fixed by its values at the factors" a hypothesis, and W3.4 states that hypothesis for the population. Derivation 10 states the effect of each composite it uses, through its runs. Defining what every composite sets in Part II would constrain the organizations the theory admits, which no finding asks for. The correspondences and the port-setting clause of the kind relation lie in Parts that batch 1 repaired and are not re-checked here (section 14).

### Carried item 7: the scope words at later line 246

Amendment 2.10 removed "on the stated scope" from the translation clause, leaving the following:

Draft line 246: "where \(\pi:X_D\to X_E\), \(\tau\) translates edits, \(\sigma\) translates boundaries,"

The map is now total on the source's values. (F1) applies φ_U to every value of the anchor relations, and draft line 348 says so in as many words ("in scope or not"), while the induced query is assessed on the solutions in scope. Nothing in Parts IV, V or XVI reads π only on a scope. The item does not stand.

## 4. Questions for the owner

The questions are numbered in the order the theory depends on them: the map class enters every transport claim; composition rests on transports; the population, normal conditions and limits rest on provenance; the value tolerance and lineages rest on all of these; and Derivation 10 uses them all. None of them depends on another except where its "Depends on" paragraph says so.

### R3.1: Does the physical module supply the decomposition and map class of a mechanistic claim, or does the claim declare them?

**Question.** For a claim that attributes an algorithm or organization to a physical system, are the decomposition and the admissible map class supplied by the physical module, declared by the claim, or split between the two?

**Settles.** C-09 (its first half); N3-05 (carried item 6, expected question 4); ledger items X8 and X16 in part.

**Depends on.** Nothing. It does not reopen amendment 2.11: on every option a claim that ranges over transports has its class on record before the verdict.

**Evidence of the owner's intent.** For supply by the physical module: later line 638 says so in so many words; later line 313 says the one thing (R) takes from outside is the organization an occurrence instantiates, "supplied by the physical module, not by the semantics"; later line 707 lists mechanistic organization in the physical primitive; later line 634 requires the organization to come from an objective account and forbids a free mapping. For declaration: later line 712 (draft line 712) lists both among the declared inputs; later line 638 itself says that any restriction of the class "is declared before the verdict"; later line 742 makes Attack F a decomposition or map class that "cannot be stated independently of the desired verdict", which reads as a statement made by the claimant.

Later text line 313: "That is supplied by the physical module, not by the semantics."

**Option A.** Both are declared inputs of the claim. The physical module supplies only the physical facts that a declared restriction may cite (causal accessibility, measurement practice and the like). The first sentence of later line 638 changes so that the claim, not the physical module, is the source of both, and draft lines 248 and 712 stay. Consequence: a mechanistic claim with no declared decomposition is unsettled under the completion rule (draft line 714), like any claim with a missing input. The physical organization of later line 313 and the claim's decomposition become two things, one supplied and one declared, which the text must then keep apart.

**Option B.** Both are supplied by the physical module for a mechanistic claim. The claim may declare only a further restriction of the supplied class, before the verdict and equally for controls, which is how later line 638 already reads. Draft line 712's item for mechanistic claims changes so that only a declared restriction of the supplied class is listed there, and draft line 248's declaration is met for a mechanistic claim by recording the supplied class and any restriction. Consequence: where the physical module supplies no class, the claim rests on a primitive that has nothing to say; that is not a missing declared input, so the completion rule does not apply, and the text must say the claim then has no verdict.

**Option C.** Split. The decomposition is supplied, as part of the physical organization (later lines 313, 634 and 707). The map class is declared by the claim, as draft line 248 has it for every claim, and may cite only constraints the physical module supplies. Later line 638's first sentence and draft line 712's mechanistic item both change. Consequence: one source for each item. The class a mechanistic claim ranges over is then the claimant's, bounded by physical facts, and the control rule of later line 638 applies to the claimant's declaration.

**Recommendation.** Option B.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 313, 634, 638 and 707 consistently place the physical organization, and with it the decomposition, in the physical module, and later line 638 places the class there too, with only restrictions declared. Read with C-09's "against", "declared before the verdict" is the record of what is supplied and of any restriction, so B changes one item in draft line 712 and nothing in Part XII. Option C would split a sentence the owner wrote as one, and option A would turn the physical organization (R) takes from outside into something the claimant chooses.

**What would show the recommendation to be wrong.** If the owner means by "decomposition" the claimant's own partition of the physical organization into the parts an algorithm is mapped to, distinct from the organization the physical module supplies, then it is a declared input and option A or C fits. The same holds if the owner wants a mechanistic claim without a supplied class to be unsettled rather than without a verdict.

### R3.2: What background does the assembled source carry in the second transport's own checks?

**Question.** When a second transport starts from the assembled source E|⟨Γ⟩, do its subnetwork checks include E's assembly background, or does the assembled source keep E's partition?

**Settles.** B-03; the identity clause of W3.3 (B-04); what condition 3 of Derivation 11 does; the scope of the category sentence at later lines 33 and 862; audit 11's problem 10 (the undefined notation) and problem 11 (the identity).

**Depends on.** W3.1 (anchors lie among active components), which holds on both options.

**Evidence of the owner's intent.** For option A: later line 860 states condition 3's purpose as barring assembly constraints absent from the subnetwork relation, and later lines 254 and 879 say an assembly constraint "is not silently discarded" and that, if it changes the intermediate relation, "no composition claim is made". Draft line 129's last sentence makes an assembled source explicit wherever one is meant, and Derivation 11 names the second transport's source as assembled. For option B: draft lines 127 and 129 reserve assembly background for evaluating an assembled candidate, not for subnetwork checks, and later line 862 claims a category "with identity transports" without a limit.

Later text line 254: "An assembly constraint that appears in one but not the other is not silently discarded."

**Option A.** The second transport's checks on the assembled source include both of E's background sets: E|⟨Γ⟩, as a source, counts all of E's background as background included in every check. Consequences: Derivation 11's proof is valid; condition 3 does the work later line 860 gives it, rejecting the composites the script finds failing; the identity exists only at objects whose assembly background makes no difference to their active ports, so the category sentence needs that limit. The finite case is in the script: an active component with w free and an assembly background with w = 0.

**Option B.** The assembled source keeps E's partition. Consequences: condition 3 compares a set with itself and always holds, so every pair of faithful transports composes; the category has an identity at every object; but the sentences at later lines 254, 860 and 879 about assembly constraints become idle, and condition 3 could be dropped.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: four sentences (later lines 254, 860, 879 and draft line 129's last) give assembly background a role in composition that only option A lets it play. The cost falls on the identity, and the category sentence is already conditional ("under the exposure, background, and scope conditions of Derivation 11", later line 33). The limit to objects whose assembly background makes no difference is a further condition of the same kind, not a reversal.

**What would show the recommendation to be wrong.** If the owner holds the unconditional identity, an identity transport at every organization, to be the point of the category sentence, then option B is meant. The sentences about assembly constraints would then be warnings about readings the theory does not adopt, and should say so. A finite case in which option A rejects a composite that the owner regards as a faithful model of a faithful model would also tell against it.

### R3.3: When must the population of an underdetermination claim be fixed?

**Question.** Is a population stated or changed after the unseen result barred only when the change is made to obtain a verdict, or does any such population make a new claim at a new index, or must the population be fixed before the result?

**Settles.** B-11; ledger item B8; the timing half of expected question 2.

**Depends on.** Nothing.

**Evidence of the owner's intent.** The text's rule for scopes is a rule of record, not of motive (later lines 65 and 213), and normal conditions are fixed "before any later failure" (later lines 215 and 282). Against this, later line 262 contains the word "merely", and both later lines 262 and 668 tie the fixing to the derivation or the claim, not to the result.

Later text line 668: "The population is the set of transports the physics and the stated construction admit, fixed before the underdetermination claim;"

**Option A.** Keep the rule as it stands and say what it is. The population is fixed when the claim is made, and the ban on enlarging or restricting it after the result turns on its purpose. Consequence: a population chosen after the result for a reason other than the verdict passes, and the test can only be applied by asking why the analyst chose it, which the rest of the text avoids.

**Option B.** A rule of record. A population stated or changed after the unseen result makes a new claim at a new index, as a scope narrowed after a failure does (later line 213), and the record shows when it was fixed. The word "merely" and the motive clause go. Consequence: no population is barred, but a post hoc one cannot be presented as the population of the earlier claim; Derivation 3's verdict is indexed by the population and its time of fixing.

**Option C.** Fix before the result. An underdetermination claim whose population was not fixed before the unseen result is unsettled. Consequence: strongest protection, but it makes claims about past selection, whose populations are reconstructed afterwards, unsettled almost everywhere, including the lineages of later line 610.

**Recommendation.** Option B.

**Basis of the recommendation.** Evidence of the owner's intent: the text's own handling of scopes (later lines 65 and 213) and of normal conditions (later lines 215 and 282) works by record and index, not by motive. Option B carries that rule over, as ledger item B8's first option proposed (a proposal, not the owner's words), keeps the population part of the claim, and keeps every claim open to statement.

**What would show the recommendation to be wrong.** If the owner means "merely" as a real limit, so that a population may properly be revised after a result for an independent reason without changing the claim's index, option A is meant. If the owner wants post hoc populations to carry no weight at all, option C is.

### R3.4: Which classification stands when a transport's normal conditions and the physical operating conditions disagree?

**Question.** When a failure lies inside a transport's normal conditions but outside the operating conditions of the containing physical organization, is it a malfunction, a limit, or each relative to its own subject?

**Settles.** B-09, C-08; audit 11's problem 7; expected question 3.

**Depends on.** Nothing.

**Evidence of the owner's intent.** For indexing by subject: later line 284 says the physical module supplies the operating conditions "separately", and later line 636 says the two "are not the same field". For priority to the physical conditions: later line 636's second clause makes a malfunction under the operating conditions depend on production and history, which reads as if a malfunction requires both. For priority to the transport's conditions: later line 305 states the classification of tracking failures in full, and says "malfunction is relative to production and history".

Later text line 284: "The physical module separately supplies the normal operating conditions of the containing physical organization."

**Option A.** Index each verdict by its subject. Later line 305 classifies a failure of the carrier's tracking, relative to its transport's normal conditions; later line 636 classifies a failure of the physical organization, relative to its operating conditions. One event can carry both verdicts, each naming its subject. Consequence: C-08's regulator has a malfunctioning transport and is operating beyond the limit of the device. No verdict is lost, but a reader who wants one classification per failure must choose a subject.

**Option B.** The physical conditions take priority. A failure outside the operating conditions is a limit, whatever the transport's history, and later line 305 gains that exception. Consequence: a carrier that tracked at a pair as produced, and now fails there, is not malfunctioning if the device was not engineered for the pair; malfunction becomes partly a matter of design rating, not only of production and history.

**Option C.** The transport's conditions take priority for tracking failures. Later line 636 is confined to failures of physical tasks other than tracking. Consequence: one classification for each failure of tracking; later line 636 says less than it does now.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent, with counter-evidence noted: later lines 284 and 636 call the two sets of conditions separate fields, and option A is the least change that keeps both sentences true, by naming the subject each one classifies. The second clause of later line 636 is consistent with A, since it says only that a failure "can be" a malfunction.

**What would show the recommendation to be wrong.** If the owner wants malfunction attributions to carry one verdict per event, for example because a later clause on responsibility or repair reads "the" classification of a failure, then B or C is meant. B fits if engineered ratings are meant to bound malfunction, and C fits if Part XII is meant to speak only of physical tasks.

### R3.5: Does the value tolerance get a composition result?

**Question.** Should the theory state how a value tolerance measures closeness between relations and what bound a composite of tolerant transports meets, or treat the construction as part of a declared standard with no composition result beyond a declared modulus?

**Settles.** Register entry G-01.

**Depends on.** R3.2 only through Derivation 11, whose conditions any composition result would inherit.

**Evidence of the owner's intent.** Later line 396 already ties the value tolerance's accumulated bound to a declared modulus, as (T2) does, and treats a claim at a standard as a claim at a new index.

Later text line 396: "like (T2), it bounds accumulated error only with a declared modulus."

**Option A.** Develop it. Define a measure of closeness between relations on ports, say how the tolerance meets (F1)'s every-grouping clause, and state a bound for composites like (FC). Consequence: a new piece of theory that no finding of the later text demands and that would need its own audit; for an uncountable contract it inherits the measurability hypothesis that graded composition needs.

**Option B.** Declare it. The metric, the measure between relations and the rule across groupings are part of the declared standard; no composition result is claimed beyond what a declared modulus gives. The text says so. Consequence: tolerant transports compose only where a claim declares how; the gap is closed by statement, not by theory.

**Recommendation.** Option B.

**Basis of the recommendation.** Evidence of the owner's intent: later line 396 already states the modulus condition, and B completes it in the same terms. It is also the least change.

**What would show the recommendation to be wrong.** A use in the text, or a case the owner cares about (approximate magnitude representations, for instance), that needs tolerant transports to compose without a claim-specific modulus.

### R3.6: What provenance does a lineage's practice have when members design variants or retain them by represented criticism?

**Question.** Where the members of a lineage design some variants, or retain variants by criticism that holds the practice as a represented target, is the lineage's provenance recorded layer by layer, made constructed, or left outside the lineage clause?

**Settles.** Register entry G-05; the remainder of ledger item B7 after W3.9.

**Depends on.** W3.9 (which pairs form a lineage's history).

**Evidence of the owner's intent.** Later line 557 allows selection, induction and criticism in one history "without being assigned the same provenance"; later line 610 confines lineage selection to practices "which no member holds as a represented target" and assesses (G) and (EK) for any member who reconstructs the practice and its account.

Later text line 557: "Selection of a builder, developmental induction under that builder, and later criticism of its product may all occur in one history without being assigned the same provenance."

**Option A.** Layer by layer. A designed variant has constructed provenance at its designer; retention by comparisons no member represents is selection at the lineage; retention by represented criticism is a construction owned by the critic. The lineage's practice has the provenance of the layer that retained it, recorded as later line 557 allows. Consequence: no new kind of provenance; the record must say which layer retained each variant.

**Option B.** Represented critical retention makes the practice constructed. Wherever a member's represented criticism retained a variant, the practice as retained is constructed and owned. Consequence: a lineage with any represented retention has owners; selected provenance at the lineage survives only where no retention was represented.

**Option C.** Leave it. The lineage clause covers only lineages without designed variants or represented retention, and the text says so. Consequence: mixed lineages have no stated provenance at the lineage.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: later lines 557 and 610 already separate the layers and assess members who reconstruct the practice on their own; option A states that the separation applies within a lineage. Option B would assign one provenance to a mixed history, which later line 557 declines to do.

**What would show the recommendation to be wrong.** If the owner holds that a lineage's practice has one provenance at the lineage (as the clause "has selected provenance at the lineage and no owner" might suggest), then B or C is meant. B fits if represented retention is meant to dominate, and C fits if mixed lineages are meant to be left open.

### R3.7: In Derivation 10, which transport does the representation claim name?

**Question.** Does (R) apply in Derivation 10 to a transport from the constructed simulation's organization to its content, which the derivation must then state, or to t_1, which runs from the primitive layer to the simulation, with (R)'s arrow read the other way?

**Settles.** Point (b) of N3-04 (carried item 4); with W3.7, whether Derivation 10's closing claim is derived.

**Depends on.** The answer recorded for R2.4 (the interpretation is declared and must agree with the translation of the transport (R) names), which it does not reopen.

**Evidence of the owner's intent.** The arrow from the carrier's organization to the content is in the baseline and in the later text (baseline line 268, later line 301), and the answer recorded for R2.4 evaluates fidelity on the carrier's contract. Derivation 10 builds S_1 with "a represented target open to criticism" and reads its query through t_1, which suggests that t_1 is the transport the owner had in mind.

Baseline line 268: "\operatorname{Rep}_\ell(o,c;D)\iff\exists t\,[\operatorname{Prod}(o,t)\land\operatorname{Faithful}_C(t:\operatorname{Org}_\ell(o)\to c)\land\operatorname{Dir}(t,c,D)],"

**Option A.** Keep (R) as it is. Derivation 10 names a transport from S_1's organization to the content, an organization of the two things' positions, velocities and continuity, whose components are anchored in S_1's persistence components. Its contract is S_1's side of the extended contract, its interpretation is its own translation (W3.7, part one), and its provenance is directed at P because the construction prepared it for use on P. t_1 stays as the transport through which the query is read and accuracy is assessed. Consequence: no change to (R); Derivation 10 must state the second transport and show it faithful, a finite check this analysis did not make.

**Option B.** Read (R)'s transport from the represented organization to the carrier's, so that t_1 itself is the transport named, with content P. Consequence: (R) changes. Fidelity would be evaluated on a contract of the content, not of the carrier, contrary to later line 299 and the answer recorded for R2.4, and the change would reach every representation claim in the text.

**Option C.** Take the content to be S_1's own organization, with the identity transport, and let directedness at P come only through Dir. Consequence: the fidelity condition in (R) becomes trivial for every constructed carrier, and the work of relating the simulation to P falls wholly on Dir and on accuracy, which (EK)'s adequacy clause then has to carry.

**Recommendation.** Option A.

**Basis of the recommendation.** Evidence of the owner's intent: the arrow of (R) has stood since the baseline, and batch 2's recorded answer builds on the carrier's contract. Option A changes only Derivation 10, adding what it must state; option B changes (R) everywhere, and option C empties its fidelity condition.

**What would show the recommendation to be wrong.** If the owner meant Part IV's arrow, from target to model, and (R)'s arrow, from carrier to content, to coincide in the sense that the content is the target's side, then option B is meant and (R)'s arrow is the slip. A finite check showing that no transport from S_1 to a content organization of the things is faithful on S_1's side of the extended contract would also block option A.

## 5. Determined repairs

| Id | Findings | Later lines | Kind of change, in one line | Derivations touched | Why it does not change what the theory claims |
|---|---|---|---|---|---|
| W3.1 | B-02, N3-02 | 246, 252, 852, 877 (draft lines 246, 252, 853, 878) | State that anchors lie among the source's components outside its declared background, and that the identity transport's active set is the organization's non-background components. | 11; the category sentence | With amendment 1.05's disjointness, (F1) is already undefined for an anchor containing background, so the sentence states a consequence the text has; the sceptic found condition 3 already confines the anchors when read strictly. |
| W3.2 | N3-01, N3-03 | 252, 338, 866 to 877 (draft lines 252, 338, 867 to 878) | Define the port set of an assembled active organization for any organization and active set; insert the projection onto that set in the composite translation, in the (F2) chain and in the prose that follows the (F1) display. | 11 | The displays already carry the projections; the change brings the definition, the composite and the prose into line with them, and every claim reads the same sets. |
| W3.3 | B-04 | 33, 862, 877 (draft lines 33, 863, 878) | State the objects (organizations with a background partition and a contract) and the arrows (faithful transports meeting Derivation 11's conditions, composable when the second starts from the first's assembled active organization), add the closure argument, and state the identity as R3.2 answers it. | 11; the category sentence; (FC) at later line 398 | Closure and associativity follow from the conditions as they stand (section 3); the sentence already claims a category under those conditions, and the repair shows it rather than adds to it. |
| W3.4 | B-05 | 786 | State that the combining rule in the corollary's second case is common to the population, as the aspect in its first case is. | 3 (corollary) | The corollary's conclusion and its proof by induction need the common rule; read member by member it is false, and the text treats a false derivation as an error to correct (later line 744). |
| W3.5 | B-10 | 822, 824 (draft lines 823, 825) | List the declared inputs and indices a claim carries (map class, background partition, standard, interpretation, setting, boundary and resource contract, population) among the data Derivation 8 transports. | 8 | The derivation's claim is that predicates over the transported data are preserved; the verdicts now read these inputs, so transporting them is what the proof already needs. |
| W3.6 | B-13 | 490 to 496 | Say that the convention zero to the zero equals one applies to every zero exponent in (T2), and state the bound for a step-indexed target with the product of the step constants and the sum of each step's defect times the later constants. | (T2) | The text says the bound "is applied to that history"; the product-and-sum bound is what the same triangle-inequality argument gives step by step, and it reduces to (T2) when the constants do not vary. |
| W3.7 | N3-04 (points a, c, d) | 834, 840, 842 (draft lines 835, 841, 843) | State that the interpretation of the episode's representation claim is the translation of the transport that claim names, on that transport's contract; that t_1 translates an occlusion of a cell into the readout edit showing that cell as empty at the steps the occlusion covers; and that an occlusion hides its cell at every step. | 10 | Each point is fixed by the derivation's own words: (R) admits only that interpretation once the transport is named; the claim that t_1 is faithful at occlusion pairs fixes the translation; the second stated run fixes the steps. |
| W3.8 | B-15 | 246, 250, 254, 282, 854 (draft lines 246, 250, 254, 282, 855) | Use one name for the set of ports the second transport reads (the exposed ports of its anchors), tie the term "exposure-complete" to the property defined at later line 246, and, optionally, move the paragraph on normal conditions under the provenance definitions. | 11 | The two port sets are one set, the term names a property already defined, and moving a paragraph changes no statement. |
| W3.9 | C-15 | 610 | Say that, for Derivation 3, the history of a practice retained in a lineage is the set of pairs under which the retained variant was retained, as the record identifies them. | 3 | Derivation 3's proof defines its history as the pairs at which retention read the candidates' behaviour; the repair names those pairs for the lineage case. |
| W3.10 | C-09 (second half) | 634, 638 | Say that the requirement of an objective account is the stated negative test (the organization is not a mapping chosen because it makes the target computation pass), and that controls are the comparison systems a mechanistic claim names, to which the declared class applies equally. | none | Both statements describe what the two paragraphs already require; no positive test of objectivity is added (that is ledger item X16, left open). |

None of these repairs needs an answer to a question except W3.3, whose identity clause follows R3.2. W3.7 holds on every option of R3.7: whichever transport the representation claim names, its interpretation is its own translation.

## 6. The later text's positions on open ledger items

| Ledger item | Position | Kept, corrected or reversed | By which question or repair | Note |
|---|---|---|---|---|
| X2 | The category of organizations and faithful transports is claimed under Derivation 11's conditions, with identities. | corrected | W3.1, W3.3, R3.2 | Audit 11 called it settled another way; the objects and arrows need typing, anchors must avoid background, and the identity depends on the reading of the assembled source. |
| X8 | A map class is declared before fidelity is assessed. | depends on the owner's answer | R3.1, W3.5 | Batch 2 (amendment 2.11) made every claim that ranges over transports declare its class; this batch settles where a mechanistic claim's class comes from and that Derivation 8 transports it. |
| X16 | The physical module's organization comes from an objective account, tested negatively, with restrictions declared and applied equally to controls. | kept | W3.10, R3.1 | The negative test is stated as what it is; a positive test of objectivity is not added, since no finding asks for one, and the item stays open for the owner. |
| B7 | A lineage record identifies the edit and boundary pairs under which each variant was retained. | kept | W3.9, R3.6 | The caveat of C-15 is repaired by naming the history Derivation 3 uses; designed and critically retained variants are R3.6. |
| B8 | The population is part of the claim and fixed before Derivation 3 is applied and before the underdetermination claim. | depends on the owner's answer | R3.3 | The recommendation turns the motive clause into a rule of record, as the ledger's first option for B8 proposed. |
| B1 (the part on CFS-S09) | (T2) states its metric, a nonnegative Lipschitz constant and the convention for zero to the zero, and indexes a reactive target by step. | corrected | W3.6 | The step-indexed bound is stated and the convention placed; the time index in graded composition that CFS-S09 also proposed is not carried by the later text, and no finding asks for it, so it stays with B1 for the owner. |

## 7. Register entries

- **G-01 (the value tolerance has no composition bound and no rule across groupings).** Put to the owner as R3.5. The later text closes it in part by tying the accumulated bound to a declared modulus (later line 396). The recommendation is to state that the metric, the measure between relations and the rule across groupings belong to the declared standard, with no composition result claimed beyond a declared modulus.
- **G-05 (lineage provenance when members design variants and others retain them).** Put to the owner as R3.6. The later text closes it in part: later line 557 allows mixed provenances in one history, and later line 610 requires the record of pairs. W3.9 settles which pairs form the history. The recommendation is to record mixed lineages layer by layer.

## 8. Choices of theory

- **T-13 (whether trained learners are selected or induced is left to application).** Stays. Later line 262 names "an independently documented learning arrangement" as a way to specify a population but classes no learner, and no option of R3.3 classes one; the timing rule applies to whatever population is stated.
- **T-14 (what evidence establishes a construction witness is left to the physical module).** Stays. No finding of this batch touches the witness, and R3.1 concerns the decomposition and map class, not the evidence for a construction.
- **T-15 (representation needs a directed history as well as correspondence).** Stays. Every option of R3.7 keeps directed provenance in (R); option C would shift weight onto it but would not remove it.

## 9. The problems of audit 11

- **Problem 7 (two rules for limit and malfunction).** Taken up by B-09 and C-08 and put to the owner as R3.4. Audit 12 corrected the problem: the conflict runs in one direction only, for a failure inside the transport's normal conditions and outside the physical operating conditions. This analysis confirms the correction.
- **Problem 10 (Derivation 11's anchors, the undefined notation for the restricted assembled source, and "exposure-complete" undefined).** The anchors are W3.1 (B-02, N3-02). The notation is R3.2 (B-03). "Exposure-complete" is defined in substance at later line 246 and is tied to its name by W3.8 (B-15), as audit 12 corrected. The projections that batch 1 added leave the prose and one port set behind, which is W3.2 (N3-01, N3-03).
- **Problem 11 (the category not shown closed; graded composition invokes the conditions pairwise).** Closure and associativity hold (section 3, B-04) and are stated by W3.3; the identity is R3.2. Graded composition is sound pair by pair, as audit 12 found; its measurability hypothesis for an uncountable contract is recorded in section 14 as not taken up by any finding of this batch.

## 10. What the audit left unchecked

The audit left nothing unchecked for this batch. Audit 12's own section on what it did not check names no machine proof of Derivation 11. This batch's script is a finite search, not a proof, and the proof sketch in section 3 (B-03 and N3-01) is the argument the search tests.

## 11. Sentences elsewhere that restate what this batch may change

| Later line | What it restates | Follows which question or repair |
|---|---|---|
| 33 | Organizations and faithful transports form a category under Derivation 11's conditions; a faithful model of a faithful model is faithful. | R3.2, W3.3 |
| 248 (draft line 248) | A claim that ranges over transports declares its class, and mechanistic claims are among them. | R3.1 |
| 250 | Subnetwork checks use the background discipline; every anchor is nonempty and exposure-complete. | W3.1, W3.8, R3.2 |
| 254 | Background compatibility on the exposed anchor boundary; an assembly constraint is not silently discarded. | R3.2, W3.8 |
| 262 | The population is fixed before Derivation 3 is applied and may not be changed after an unseen result merely to obtain a verdict. | R3.3 |
| 282 | Normal conditions of a transport, fixed by the history before any later failure. | R3.4, W3.8 (placement) |
| 305 | Limit, designed error and malfunction, classified by the transport's normal conditions. | R3.4 |
| 313 | The physical organization is supplied by the physical module; value domains are read under the physically supplied operating conditions. | R3.1, R3.4 |
| 396 | A value tolerance bounds accumulated error only with a declared modulus. | R3.5 |
| 398 | Graded composition holds pair by pair when Derivation 11's conditions hold. | R3.2, W3.3 |
| 496 | The convention for zero to the zero and the step-indexed reactive target. | W3.6 |
| 557 | Selection, induction and criticism may occur in one history without one provenance. | R3.6 |
| 610 | The lineage record of edit and boundary pairs per variant. | W3.9, R3.6 |
| 634 | The physical organization comes from an objective account, not a free mapping. | W3.10, R3.1 |
| 636 | Operating conditions; a failure outside them is a limit. | R3.4 |
| 638 | The physical module supplies the decomposition and the admissible map class; restrictions are declared and applied equally to controls. | R3.1, W3.10 |
| 668 | The population is fixed before the underdetermination claim. | R3.3 |
| 707 | The physical primitive includes mechanistic organization and the organization an occurrence instantiates. | R3.1 |
| 712 (draft line 712) | The decomposition and map class of a mechanistic claim, and the population and its fixing, are declared inputs. | R3.1, R3.3 |
| 742 | Attack F: a decomposition or map class that cannot be stated independently of the desired verdict. | R3.1 |
| 788 | The consequence of Derivation 3: what the history leaves open lies at new kinds of change. | W3.4, W3.9 |
| 842 (draft line 843) | (G), (P) and (EK) hold in the episode. | W3.7, R3.7 |
| 879 | Pairwise composition; a changing assembly constraint voids the composition claim. | R3.2 |
| 881 | A faithful model of a faithful model is faithful; background and exposure are preserved under composition. | R3.2, W3.3 |

## 12. Hand-off for the code runs

No kernel code covers composition, the kinds of transport, (R), the map class or populations, as the design expects for batch 3, and every expected result in this analysis on those comes from the finite scripts in section 1. There is one small hand-off, on the (T2) bound, which the IR computes.

- **K3.1.** Construct the IR's `TrajectoryBoundT2` with Lipschitz constant 0, step defect 1, initial error 0 and one step, and call `compute_bound`. Expected, from reading the code: 1.0, because the method takes zero to the zero as one at every zero exponent in the sum, which is where W3.6 places the convention. A result of 0.0 would mean the IR places the convention as the later text's words do, and W3.6's first part would then be a harness item as well. Purpose: confirms that the IR agrees with W3.6's first part. No recommendation rests on it.

One finite check would strengthen R3.7's recommendation and is left for the drafting step, not for the kernel. It is whether a transport from S_1's organization to an organization of the two things, anchored in S_1's persistence components, is faithful on S_1's side of Derivation 10's extended contract.

## 13. Findings about the code

- **D-14 (code only).** Derivation 11's conditions have no executable test, and W6-T12 is pending. A kernel test needs R3.2's answer first, because the reading of the assembled source decides which second transports are faithful and whether condition 3 can fail. Once it is answered, `b3_composition_readings.py` gives the cases such a test would encode under either option. It gives the finite case in which the identity fails under option A, and the cases in which condition 3 rejects a composite that is not faithful. The test would run with and without each condition, as D-14's repair proposes. This is a harness item, not a change to the text.
- The kernel's two modes, `strengthened_v1` and `strict_baseline`, make no verdict on any finding of this batch. The ledger (item B1) records CFS-S09 as applied only in part, through the IR's time index, which every mode requires.
- **The IR's (T2) record carries one constant.** `TrajectoryBoundT2` holds one Lipschitz constant, one step defect and an optional reactive step index, and computes the single-constant bound (read, not run; K3.1 checks the convention). A step-indexed reactive target, whose bound W3.6 states with a constant and a defect per step, cannot be recorded in it. This is a harness item that follows W3.6; it is not a change to the text.

## 14. What this analysis did not check

- It gives no machine proof of Derivation 11. The search covers binary ports, a single unedited contract pair, one-port maps, at most two active components on the middle organization and one on the last, and anchors whose exposed ports are all their ports. A counterexample with edits, larger value domains or partially exposed anchors is not excluded by it.
- It did not check the finite claim R3.7's option A would need (section 12).
- It did not re-check the correspondences or the port-setting clause of the kind relation for composites (carried item 5), which lie in Parts that batch 1 repaired. If the owner wants them looked at, they go to batch 4.
- It did not take up graded composition's measurability hypothesis for an uncountable contract, which audit 12 recorded and no finding of this batch carries, nor the time index in graded composition that CFS-S09 proposed (ledger item B1).
- It did not read the research witnesses behind CFS-S03 and CFS-S06, or any part of the kernel, the IR or the tests other than the IR's record of the (T2) bound, and it ran none of them.
- It did not check that the 0^0 convention or the step-indexed bound is used consistently outside (T2). The register's G-01 and audit 12's term table suggest no other use.
- It made no judgement on whether the theory's choices in this batch are right about minds or machines; it tests the text against itself. The claims it checks are about what a faithful transport is and when transports compose [Marr:C]; none of them concerns the grain index ℓ, which this batch does not change.
