---
title: "CFS revision, batch 3 (transports): the sceptic's verdicts on the amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent built the candidate draft from the amendments, tried to find a counterexample to every derivation and attack the batch touches, checked every changed clause against the unchanged text, and checked that each amendment does what its finding and the recorded answer say and no more. An amendment the sceptic could not confirm does not stand. It ran no kernel, harness or test suite, re-derived graded composition and the episode's (G), (P) and (EK) steps by reading only, and searched for counterexamples to Derivation 11 only in small universes of binary ports. No second sceptic checked a verdict, except in the re-check that the last section records if there was a repair round. The repository owner has not reviewed it. After one repair round a second sceptic re-checked the faulted amendments once; section 9 records the result."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
amendments: "semantics/spec/05_revision/batch_3/03_amendments.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 3 (transports): the sceptic's verdicts on the amendments

This file judges the twenty-six amendments of batch 3 (3.01 to 3.26) and the drafter's account of the derivations they touch; nothing in it is approved, and nothing here is the owner's decision.

In this file "the draft" is the candidate draft the sceptic built, `.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate_sceptic/cfs_revision_draft.md`, and a "Draft line" is a line of it. A "Later text line" is a line of `semantics/claude_fable_semantics_later_text.md`. "The recorded answer" to a question R3.k is the option the ledger records for it as left to the recommendation; none of them is the owner's own choice.

## 1. What was checked and what was not

The build succeeded. The command of the brief, run with the amendments of batches 1, 2 and 3, applied 102 amendments to the 870 lines of the later text's body and wrote 873 lines (body SHA-256 bfd540c9d9e85b4ab6cc09b86510adfecdff9599de1c2565bb72a71ed9679c24). Every old text of batch 3 matched exactly once.

Read: the amendments file in full; in the draft, Parts 0 to VI (Draft lines 27 to 420), Part VIII (Draft lines 475 to 502), Part XI from (P) to the lineage clause (Draft lines 590 to 626), Parts XII to XV (Draft lines 630 to 744), and Part XVI in full (Draft lines 748 to 882); the analysis and the code-runs file of this batch; findings B-02 to B-05, B-09 to B-11, B-13 and B-15 in report 02, C-08, C-09 and C-15 in report 03, D-14 in report 04, and the audit sceptic's verdict on B-02 in `verdicts_02.md`; section 8 of the ledger, with the table of questions R3.1 to R3.7 and rulings 1 to 4 of batch 3; sections 3, 7 and 8 of the design. The difference file the build wrote was read at the 26 amendments of batch 3, not at batches 1 and 2, which were taken as they stand.

Run: the drafter's three scripts (`b3d_composition_amended.py`, about 37 seconds; `b3d_bounds_relabel_amended.py`, 2 seconds; `b3d_episode_transports.py`, about 68 seconds), each exiting 0 with every claim holding; and one script of this sceptic, `scripts/sceptic/sk_b3_compose_edits.py` (about 16 seconds), described in section 3.

Re-derived by hand from the draft: Derivation 11's (F1) and (F2) steps, closure, associativity and the identity laws; the step-indexed (T2) bound; the corollary of Derivation 3; the fidelity of the transport \(r\) of the episode; graded composition.

Not done: no kernel, harness or test suite was run; batch 1's long script was not run; the analysis scripts of this batch were not re-run; Parts II and III as batches 1 and 2 left them were not re-checked beyond the clauses this batch's amendments read (Draft lines 111 to 129, 213, 334 to 342, 549, 608 and 714).

## 2. Verdicts on the amendments

| Amendment | Verdict | Reason in one sentence |
|---|---|---|
| 3.01 | stands with correction | Part 0 claims a category for a larger class than Derivation 11 types, and that class has an object with no identity. |
| 3.02 | stands | Anchors outside the declared background and the name exposure-complete state what amendment 1.05's disjointness already implies. |
| 3.03 | stands with correction | Its first clause still makes every claim that ranges over transports declare its class, which includes the mechanistic claim that amendment 3.14 says declares neither. |
| 3.04 | stands with correction | The content is sound and carries the recorded answer to R3.2, but the definition of the port set is wedged into a list so that the sentence can be parsed wrongly, and it rebinds the letter of the active set. |
| 3.05 | stands | One port set and nonempty sets, as in condition 3; no claim changes. |
| 3.06 | stands | It carries the recorded answer to R3.3, option B, and nothing more. |
| 3.07 | stands | It names the subject of the tracking verdicts, as the recorded answer to R3.4 requires. |
| 3.08 | stands | Non-vacuity's last sentence agrees with the map-class clause. |
| 3.09 | stands | It carries the recorded answer to R3.5, option B. |
| 3.10 | stands | The convention is placed at every zero exponent and the stated step-indexed bound is correct. |
| 3.11 | stands with correction | The history for Derivation 3 is right, but the layer-by-layer sentence gives a designed variant that is retained by unrepresented comparisons two provenances, against Part IV's rule of exactly one. |
| 3.12 | stands | It states the negative test as what the requirement is and adds no test. |
| 3.13 | stands | It names the subject of the operating-condition verdicts. |
| 3.14 | stands with correction | Its last sentence still speaks of "the declared class", which the new first sentence says a mechanistic claim does not declare. |
| 3.15 | stands | The declared inputs list only the restriction a mechanistic claim declares. |
| 3.16 | stands | It adds the unsupplied decomposition or class to the missing inputs, as ruling 1 directs. |
| 3.17 | stands | The common combining rule is what the corollary's induction needs. |
| 3.18 | stands with correction | Its parenthetical list reads as exhaustive and leaves out the obligations of a repair, which (P) and (EK) read. |
| 3.19 | stands | An occlusion at every step is what the second stated run requires. |
| 3.20 | stands | The occlusion's translation is fixed by the fidelity claim; a sibling gap (edits at the first step) is left open. |
| 3.21 | stands | The transport the representation claim names is stated with everything (R) reads, and it is faithful; how little it adds is reported to the owner. |
| 3.22 | stands | One name for the ports condition 3 compares. |
| 3.23 | stands | It states the reading of the assembled source that the recorded answer to R3.2 chose. |
| 3.24 | stands | The types of objects and arrows make closure, associativity and the identity laws true; the proof's gap is assigned to 3.26. |
| 3.25 | stands | The projection makes the (F2) chain well typed. |
| 3.26 | stands with correction | The proof does not say that an arrow from an object is faithful from that object's assembled source, which Derivation 11's hypothesis needs, or that the composite of two arrows is an arrow. |

### 3.01: stands with correction

Checked: the old and new texts word by word; the body it summarizes (Draft lines 252, 863 and 878); my script's claim C3.

Reason: The first half (faithful transports compose under Derivation 11's conditions) restates the body. The second half does not. It names the class of the category as organizations whose assembly background constrains none of their other components, "with the faithful transports between them":

Draft line 31: "organizations whose assembly background constrains none of their other components, with the faithful transports between them, form a category."

The body (amendment 3.24) types the category more narrowly: an object must also have every port in some component's footprint, and an arrow must have all the target's non-background components as its active set and translate the source's contract into the target's.

Draft line 863: "an object is an organization every port of which lies in some component's footprint"

Both restrictions do work, so Part 0's class is not a category. Counterexample (claim C3 of `sk_b3_compose_edits.py`): let \(D\) have free binary ports \(u_1,u_2\), each with a free component; let \(E\) have ports \(w\) and \(w_0\), one free component \(k\) on \(w\) and no component on \(w_0\), and no background. \(E\) is in Part 0's class. The transport \(t\) with \(\lambda(k)=\{a_1\}\), \(\pi_w=u_1\) and \(\pi_{w_0}=u_2\) is faithful, since (F2) reads only \(V_{\langle\Gamma\rangle}=\{w\}\). A second transport \(i\) after \(t\) runs from \(E|\langle\{k\}\rangle\), whose only port is \(w\), so \((i\circ t)_{w_0}\) is a function of \(u_1\) and never equals \(u_2\): no transport is a left unit for \(t\), and \(E\) has no identity. Equally, Part 0's "faithful transports between them" includes transports whose active set is a proper part of the target's components, and a transport from \(E\) cannot follow such a transport into \(E\), since Part IV composes only with a transport from \(E|\langle\Gamma\rangle\). Part 0 says of itself that it states nothing the body does not state more exactly (Later text line 57), so a summary that claims more than the body is a fault.

What a correct amendment must do: claim the category in Part 0 only for the objects and arrows Derivation 11 types, for example "organizations and faithful transports of the kinds Derivation 11 states form a category", or name both restrictions on objects and the restriction on arrows. The first half of the new sentence can stay.

### 3.02: stands

Checked: findings B-02 (as corrected by the audit's sceptic) and N3-02; Draft lines 127, 129, 246, 250, 334, 853 and 878; every transport the draft states (\(t_0\), \(t_1\), \(r\), \(t_Q\), the identity).

Reason: Amendment 1.05 makes the background sets disjoint from the active components (Draft line 127), and Draft line 129 defines restriction only for sets of active components, so (F1) was already undefined for an anchor that contains background. The amendment states that consequence. "Its declared background" refers to \(D\), the nearest antecedent and the only organization whose components anchors are. Naming exposure-complete ties Draft line 250 and condition 1 to the property the preceding sentence requires of every anchor, so no transport changes status. No transport stated in the draft anchors in background: \(P\) declares none, and \(r\) anchors in \(S_1\)'s persistence components, which \(S_1\) does not declare as background.

### 3.03: stands with correction

Checked: finding C-09 (first half) and N3-05; the recorded answer to R3.1 (option B) with ruling 1; Draft lines 248, 356, 638, 707, 712, 714 and 742.

Reason: The amendment carries option B and ruling 1 in its second and third sentences. But its first clause is universal and was not narrowed:

Draft line 248: "A claim that ranges over transports, such as a representation claim (R) or an underdetermination claim (Derivation 3), declares the class of maps it ranges over"

A mechanistic claim ranges over transports (the same sentence says it "ranges over the admissible map class the physical module supplies"). So the first clause still requires a mechanistic claim to declare its class, while amendment 3.14 says it declares neither:

Draft line 638: "the physical module supplies the decomposition and the admissible map class, and the claim declares neither;"

Dropping the mechanistic claim from the examples does not carry the restriction; the general words still admit it (check i). Read with the semicolon, a reader will probably take the second clause as an exception, which is why this is a correction and not a failure.

What a correct amendment must do: make the first clause exclude the mechanistic claim in its own words, for example "A claim that ranges over transports, other than a mechanistic claim, such as a representation claim (R) or an underdetermination claim (Derivation 3), declares the class of maps it ranges over".

### 3.04: stands with correction

Checked: findings N3-03, B-03, B-02 and N3-02; the recorded answer to R3.2 (option A); Draft lines 127, 129, 250, 338, 340, 716, 855 to 861, 867 and 878; my script's claims C1 and C2; the drafter's composition script.

Reason: The content is right. The composite \(\pi'\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi\) is well typed, because \(\pi'\) reads only ports of \(E|\langle\Gamma\rangle\). The sentence that gives \(E|\langle\Gamma\rangle\), as a source, both of \(E\)'s background sets as subnetwork background is exactly option A, and it makes the left side of condition 3 differ from the right side by the assembly background, so condition 3 does the work Draft line 861 gives it (my script: 1,056 rejected pairs, every one with a composite that is not faithful). With amendment 3.02, the second transport's anchors lie in \(\Gamma\), so \(\lambda(\lambda'(m))\) is defined. The identity transport's active set is the non-background components, as W3.1 asks. No sentence elsewhere admits another reading of the assembled source: Draft lines 129, 250 and 861 agree.

Two faults of manner (check f). First, the definition of the port set is inserted inside the list of the composite's three translations, so the sentence can be parsed as saying that the port set is "of both background sets, \(\tau'\tau\) and \(\sigma'\sigma\)":

Draft line 252: "is the set of ports of \(\Gamma\) and of both background sets, \(\tau'\tau\) and \(\sigma'\sigma\);"

Second, the definition rebinds \(\Gamma\) ("for any organization and set \(\Gamma\) of its active components") inside a sentence in which \(\Gamma\) is already the first transport's active set.

What a correct amendment must do: keep the content and finish the list before defining the port set, for example "translates by \(\pi'\operatorname{proj}_{V_{\langle\Gamma\rangle}}\pi\), \(\tau'\tau\) and \(\sigma'\sigma\), where, for any organization and set \(U\) of its active components, \(V_{\langle U\rangle}\) is the set of ports of \(U\) and of both background sets".

### 3.05: stands

Checked: finding B-15 and W3.8; Draft lines 254 and 855. Reason: The exposed anchor boundary and the ports the second transport reads are one set, \(\partial\lambda'(U)\), as the analysis showed and as I confirmed: (F1) for the second transport reads its anchors only through those ports and its maps read only exposed ports (Draft line 246). Ranging over nonempty sets matches condition 3. No verdict changes.

### 3.06: stands

Checked: finding B-11; the recorded answer to R3.3 (option B); Draft lines 213, 262, 668, 712, 735 and 787 to 789.

Reason: The motive clause is gone and the rule of record is stated with its model, the narrowing after a failure (Draft line 213). Nothing else in the paragraph changed. Draft lines 668 and 712 still tie the population to the claim and say nothing about motive, so they do not conflict. One small point that does not fault the amendment: "the unseen result" has no antecedent in the paragraph; the ledger's wording of option B uses the same article, and the reader can take it as the value at an unseen pair that Derivation 3 concerns.

### 3.07: stands

Checked: findings B-09 and C-08; the recorded answer to R3.4 (option A); Draft lines 282, 284, 305, 313, 323, 636, 710 and 718. Reason: C-08's regulator now receives two verdicts, a malfunction of its tracking by its transport's normal conditions and a limit of the device by its operating conditions, each naming its subject, and the new sentence requires that neither replace the other. "A failure of tracking" in the limit sentence names the subject that the old sentence left open. Draft line 323 classifies a violation inside the history as a failure of tracking, so it agrees. Section 7 notes that Draft lines 710 and 718 now restate only the tracking verdicts.

### 3.08: stands

Checked: finding C-09 and N3-05; Draft lines 248 and 356. Reason: A map class that is missing covers both an undeclared class for other claims and an unsupplied one for a mechanistic claim, as amendment 3.03 sets out; no other word changed.

### 3.09: stands

Checked: register entry G-01; the recorded answer to R3.5 (option B); Draft lines 386 to 402 and 714. Reason: The three items G-01 names are said to be declared with the standard, and no composite bound is claimed beyond a declared modulus. (FC) at Draft line 400 reads fidelity sets defined by exact equalities, so it is not a composition result for tolerant transports and does not conflict.

### 3.10: stands

Checked: finding B-13 and W3.6; Draft lines 490 to 498; the drafter's bounds script.

Reason: I re-derived the bound. With \(e_{n+1}\le d(\pi_{n+1}(S_nz_n),T_n(\pi_nz_n))+d(T_n(\pi_nz_n),T_n(y_n))\le\varepsilon_n+\Lambda_ne_n\), induction gives the stated product-and-sum form; at \(n=1\) it is \(\Lambda_0e_0+\varepsilon_0\), at \(n=2\) it is \(\Lambda_1\Lambda_0e_0+\Lambda_1\varepsilon_0+\varepsilon_1\), and with constant constants it is (T2). The convention is now at every zero exponent, which is where (T2) needs it (the \(k=0\) term of the sum at every \(n\ge1\), and \(\Lambda^0e_0\) at \(n=0\)). The step-indexed trajectories and errors are not written out (\(z_{n+1}=S_nz_n\), \(y_{n+1}=T_ny_n\), \(e_n=d(\pi_n(z_n),y_n)\)), but "the target, maps, and errors are indexed by the step" says so in words.

### 3.11: stands with correction

Checked: finding C-15 and register entry G-05; W3.9 and the recorded answer to R3.6 (option A); Draft lines 258 to 272, 557, 608 and 610.

Reason: The sentence for Derivation 3 closes C-15: the history is the pairs under which the retained variant was retained. The layer-by-layer sentence carries option A's three items. But its last clause, which comes from the analysis's description of option A and not from the ledger's wording of it, makes one transport carry two provenances. Take a variant that a member designs and that the lineage then retains by comparisons no member represents. It is "a designed variant", which has constructed provenance; and it is the retained practice, which "has the provenance of the layer that retained it", which is selection.

Draft line 610: "a designed variant has constructed provenance, owned by its designer;"

Draft line 610: "and the retained practice has the provenance of the layer that retained it."

Part IV gives a transport exactly one provenance, by the first clause that applies:

Later text line 258: "A transport \(t\) between organizations of a physical system has exactly one provenance, determined by the process that produced it in the physical module."

and Part X says that a selected transport has no represented target in its history, which a designed variant has:

Later text line 557: "A selected transport has no represented target in its history;"

The paragraph's first sentence already speaks of provenance "at the lineage", which suggests the intended reading: the selection is the lineage's provenance of the practice, and the construction is the designer's provenance of the variant. The amendment does not say so for the retained practice.

What a correct amendment must do: index the retained practice's provenance as the paragraph's first sentence does, for example "and the retained practice has, at the lineage, the provenance of the layer that retained it", so that it does not compete with the variant's constructed provenance. Whether Part IV's rule of exactly one provenance is meant per layer is then a point for the owner (section 4).

### 3.12: stands

Checked: finding C-09 (second half), W3.10 and ledger item X16; Draft lines 313 and 634. Reason: The sentence that was the negative test is now stated as what the requirement of objectivity is, and "the semantics states no further test of it" reports what the text does without denying that a further test could exist, so X16 stays open, as the analysis says.

### 3.13: stands

Checked: findings B-09 and C-08; the recorded answer to R3.4; Draft lines 284, 305 and 636. Reason: The two verdicts of the paragraph now name the physical organization, and the closing sentence matches amendment 3.07's. "Can be a malfunction of it when production and history support that attribution" keeps the later text's condition.

### 3.14: stands with correction

Checked: finding C-09 and N3-05; the recorded answer to R3.1 and ruling 1; Draft lines 248, 634, 707, 712, 714 and 742.

Reason: The first three sentences carry option B with ruling 1: supplied, not declared; an unsupplied decomposition or class is a missing input, with no new outcome; the claim declares only a further restriction; controls are the comparison systems the claim names (W3.10). But the last sentence, which the amendment kept, still says "the declared class":

Draft line 638: "A random or unstructured control that can be aligned only by maps outside the declared class is a useful contrast;"

After the new first sentence a mechanistic claim has no declared class, only a supplied class and perhaps a declared restriction of it, so the phrase either refers to nothing or to the restriction alone, which would let a control aligned within the supplied class but outside the restriction count as a "useful contrast" by maps the claim never ranged over. This is the same notion the amendment changes, in the same paragraph (check j).

What a correct amendment must do: write "outside the class the claim ranges over" (the supplied class narrowed by any declared restriction) in the last sentence.

### 3.15: stands

Checked: C-09, N3-05 and R3.1; Draft lines 707, 712 and 714; Derivation 6 (Draft line 809). Reason: Only the restriction is listed; the decomposition and the supplied class belong to \(\Theta\), which Draft line 707 lists ("mechanistic organization"), so Derivation 6 still reaches every predicate from the primitives, indices and declared inputs.

### 3.16: stands

Checked: ruling 1 of batch 3; Draft lines 413 and 714. Reason: The new item has the form of the two items ruling 1 cites (a component relation that has not been supplied, the target's admitted changes), and the completion rule then makes the verdict unsettled exactly where it depends on the missing item. Nothing else in the paragraph changed. As the drafter says, the owner reading batch 2's paragraph should read it in this form.

### 3.17: stands

Checked: finding B-05 and W3.4; Draft lines 61, 735, 787 and 789; the drafter's bounds script. Reason: The induction on factors needs one rule for every member; with a rule per member two members that agree on \(H\) differ at a composite of its edits (the analysis script's case), which the amended words exclude. Draft lines 61, 735 and 789 speak of populations that "compose" or "read aspects" and agree.

### 3.18: stands with correction

Checked: finding B-10 and W3.5; Draft lines 592 to 606 ((P) and (EK)), 712, 825 and 827; the drafter's relabelling claims.

Reason: Transporting the declared inputs closes B-10's case (a map class restricted by description). But the parenthetical names eight items with "its", which reads as the full list:

Draft line 825: "(its map class, background partition, standard, interpretation, setting, boundary, resource contract and population)"

The derivation claims that (P) and (EK) are preserved, and both read the obligations \(O\) and \(P\) (and \(O_{\mathrm{ep}}\subseteq O\)), which Draft line 712 lists as declared inputs and which Later text line 595 states as conditions over stated occasions. A relabelling of states that does not carry those conditions with it can change the verdict of (P), which is B-10's fault in another input (check j). The general words "the declared inputs and indices a claim carries" do cover them, which is why this is a correction.

What a correct amendment must do: either mark the list as examples ("among them its map class, ...") or add the obligations of a repair, and say nothing that reads as a closed list.

### 3.19: stands

Checked: N3-04 point (d) and W3.7; Draft lines 835, 839 and 841; the drafter's episode script. Reason: Only an occlusion that covers step 3 gives the second stated run \(\{1,5\},\{5\},\{5\}\), and an occlusion at every step gives both runs; P's edit "occlude a cell" carries no step index. Draft line 839 ("shows only \(\{5\}\) at the middle step") agrees.

### 3.20: stands

Checked: N3-04 point (c) and W3.7; Draft lines 835, 837, 841 and 845; the episode script, which also shows that a \(t_1\) leaving occlusions untranslated fails (F2).

Reason: Once the readout assigns occupancy, (F2) for \(t_1\) at an occlusion pair holds only if the occlusion translates into the readout edit blanking the cell, at every step by amendment 3.19; the translation preserves composition. The readout is assembly background, so (F1) for the persistence components is unaffected. A sibling is left open (section 4): the translation of a displacement or velocity edit at the first step, which the extended contract contains and which neither the later text nor the amendment states.

### 3.21: stands

Checked: N3-04 points (a) and (b); W3.7 and the recorded answer to R3.7 (option A) with ruling 2; (R) and its interpretation (Draft lines 297 to 303), Dir (Draft lines 290 to 293), Deploy (Draft line 549), Build (Draft line 553), (EK) (Draft lines 597 to 608), Derivation 8; the episode script.

Reason: The amendment names the carrier, the transport \(r\) from \(S_1\) to \(Q\), its anchors (in persistence components, outside \(S_1\)'s declared background, all ports exposed), its contract \(C_o\), its interpretation (its own translation on \(C_o\), so the agreement (R) requires after amendment 2.13 holds by definition), and the hypothesis of directed constructed provenance (the subhistory held \(P\) as a represented target and prepared \(r\) for use on \(P\)), which is what Dir's second case reads. I re-derived fidelity: \(r\) sends every port, edit, boundary and component of \(S_1\) to a counterpart, so at every pair both sides of (F1) and of (F2) are counterpart relations; this holds for any pair, not only the 1,464 the script checks. The content's candidate is an account by Derivation 8, read as a recoding of the model side with the target held fixed, which is a structure-preserving bijection of all the data. Replacing "\(S_1\) is not in the prior repertoire" by "\(c\) is not in the prior repertoire" is needed because (New) reads contents, and it changes nothing, since \(c\equiv_\ell\) the content of \(S_1\). The check ruling 2 required was made, and the closing claim is derived under the hypotheses the amended text states.

The point for the owner is real and the drafter reports it (its section 9, item 1): \(Q\) is a copy of \(S_1\) part by part, so \(r\) is an isomorphism and its fidelity is close to trivial. Section 5 adds what follows from that.

### 3.22: stands

Checked: B-15, W3.8; Draft lines 246, 334 and 855. Reason: The ports the second transport reads in its checks for \(U\) are \(\partial\lambda'(U)\); naming them so changes no instance of condition 3.

### 3.23: stands

Checked: B-03 and the recorded answer to R3.2; Draft lines 252 and 861. Reason: It states, at the condition, the partition amendment 3.04 gives the assembled source.

### 3.24: stands

Checked: findings B-04 and B-03; W3.3 and the recorded answer to R3.2; my script's claims C3 and C4; the drafter's composition script.

Reason: I re-derived closure, associativity and the identity laws for the objects and arrows it states. Closure: condition 3 for \(t'\circ t\) followed by \(t''\) compares the same two relations of \(F\) as for \(t'\) followed by \(t''\), at pairs that condition covers; condition 3 for \(t\) followed by \(t''\circ t'\) at \(U\) is condition 3 for \(t\) followed by \(t'\) at \(\lambda''(U)\subseteq\Gamma'\). Associativity: both bracketings translate by \(\pi''\operatorname{proj}\pi'\operatorname{proj}\pi\) and anchor by \(\lambda\lambda'\lambda''\). Identity: at an object, \(V_{\langle\Gamma\rangle}\) is every port (the footprint condition), so composing with the identity on either side leaves maps and anchors unchanged; the footprint condition is needed, as claim C3 shows. Both restrictions are typing that W3.3 asks for, not a new claim; section 5 reports them to the owner because the analysis did not foresee the footprint condition. The proof's gap is a fault of the proof's wording (amendment 3.26), not of this paragraph.

### 3.25: stands

Checked: N3-01, N3-03, W3.2; Draft lines 340 and 867. Reason: The first equality is (F2) for \(t\); the second is (F2) for \(t'\) on its source \(E|\langle\Gamma\rangle\). Both are now well typed.

### 3.26: stands with correction

Checked: N3-01, B-15, B-04, B-02; Draft lines 863 to 880; my script's claim C4.

Reason: The (F1) step is right, and I re-derived it with partly exposed anchors: since each \(\pi'_w\) for \(w\in V_U\) reads only \(\partial\lambda'(U)\subseteq V_{\lambda'(U)}\), the composite's \(\phi''_U\) is \(\phi'_U\circ\operatorname{proj}_{\partial\lambda'(U)}\circ\phi_{\lambda'(U)}\), and the chain (F1) for \(t\) at \(\lambda'(U)\), condition 3, (F1) for \(t'\) at \(U\) gives the composite's (F1). The closure argument is right. But the category paragraph composes arrows, and an arrow \(t'\) from \(E\) is faithful on \(E\)'s contract with \(E\)'s own partition, whereas Derivation 11 needs \(t'\) faithful from \(E|\langle\Gamma\rangle\), whose subnetwork background also holds \(E\)'s assembly background. The proof says only that condition 3 holds between objects. The missing step is true at objects (the two partitions give the same relations on every set of non-background components once projected onto its ports, and the exposed ports of an anchor are ports of its components; claim C4 finds no mismatch on 5,544 transports), and it is short, but it is not written. Nor does the proof say that the composite of two arrows is again an arrow (its active set is all of \(F\)'s non-background components and it translates \(D\)'s contract into \(F\)'s), though both follow at once.

What a correct amendment must do: add to the category part of the proof that, between objects, an arrow from \(E\) is faithful from \(E|\langle\Gamma\rangle\), because at an object joining the assembly background changes no set of non-background components on its ports and the second transport reads its anchors only on their ports, and that the composite of two arrows is an arrow.

## 3. Derivations and attacks

| Derivation or attack | The drafter's status | Result | Counterexample or reason | Script |
|---|---|---|---|---|
| Derivation 11 (faithful transports compose) | holds as stated | confirmed | Re-derived in general (section 2, 3.26); no counterexample on 74,972 pairs that meet the conditions with two-pair contracts, edits, proper active sets and two-port maps; condition 3 rejects 1,056 pairs whose composite is not faithful. | `sk_b3_compose_edits.py` (C1, C2); `b3d_composition_amended.py` |
| The category sentence (Draft lines 31 and 863) | holds with a hypothesis the amended text states | refuted (Draft line 31 only) | The body's category (Draft line 863) holds, with a gap in its proof (3.26). Part 0's restatement claims a category for a larger class, and that class has an object with no identity: a port in no footprint (claim C3). | `sk_b3_compose_edits.py` (C3, C4) |
| Graded composition (Draft line 398) | holds as stated | confirmed | The proof at each pair uses (F1) and (F2) at that pair and its translation and condition 3 at that pair, which "the composition conditions of Derivation 11" include. Measurability for an uncountable contract is presupposed, as the drafter says. | none (re-derived by reading) |
| Value tolerance under composition (Draft line 396) | not claimed | confirmed | No composite bound is claimed beyond a declared modulus, and (FC) reads exact fidelity sets. | none |
| (T2) (Draft lines 490 to 496) | holds as stated | confirmed | Re-derived; the bound is met with equality on a history, so it cannot be tightened in that form. | `b3d_bounds_relabel_amended.py` |
| Derivation 3 and its corollary (Draft lines 781 to 789) | holds with a hypothesis the amended text states | confirmed | The theorem is unchanged; the corollary's second case now states the common rule its induction needs. | `b3d_bounds_relabel_amended.py` |
| Derivation 8 (equivariance) | holds as stated | confirmed | Holds by its general words; the parenthetical list should not read as closed (3.18). | `b3d_bounds_relabel_amended.py` |
| Derivation 10 (the two-layer episode) | holds with a hypothesis the amended text states | confirmed | Under its stated hypotheses (\(t_1\) as described, an owned constructing subhistory directed at \(P\), (P)'s obligations, deployability), (R) holds for \(r\) and the closing claim follows; \(r\)'s fidelity is near trivial (section 5), and the translation of first-step edits is left unstated (section 4). | `b3d_episode_transports.py` |
| Derivation 1 within the episode (Draft line 841) | holds as stated | confirmed | \(S_1\) has no subnetwork background, so declared background makes no difference to the persistence components in the sense of Draft line 342. | `b3d_episode_transports.py` |
| Derivation 4 | holds as stated | confirmed | Its statement and proof read only the history and the declared contract. | none |
| Derivation 6 | holds as stated | confirmed | The decomposition and supplied class come from \(\Theta\) (Draft line 707), a declared restriction is a declared input. | none |
| Attack D (first item) | holds as stated | confirmed | The population is dated by the record; the corollary's qualification is stated. | none |
| Attack F (last sentence) | holds as stated | confirmed | The decomposition and class are supplied before the verdict and a restriction is declared before it; the stale "declared class" in Draft line 638 should be corrected (3.14). | none |

My script, `scripts/sceptic/sk_b3_compose_edits.py`, encodes Draft lines 111 to 129, 246, 252, 334, 338 to 340 and 855 to 861 as the amended text states them, and differs from the drafter's in three ways that the drafter's search leaves out: contracts of two pairs with an edit that replaces a component, translated edit to edit; first transports whose active set is a proper part of the non-background components; and maps that read two ports. It is not stricter than the words: anchors expose all their ports, which is one way of being exposure-complete, and that leaves out partly exposed anchors, which the general argument in section 2 (3.26) covers. A search, not a proof.

The drafter's scripts encode the amended definitions. Their limits are those the drafter states: the composition script has one-pair contracts and first transports onto all non-background components only; the episode script leaves out the swap and translates first-step edits by a choice the draft does not make. Each prints what its account says it tests.

## 4. Conflicts with the unchanged text

1. **One provenance per transport (Later text line 258, Later text line 557) against amendment 3.11.** As set out under 3.11, a designed variant retained by unrepresented comparisons receives constructed provenance as a designed variant and selected provenance as the retained practice. The conflict is created by the amendment's last clause. The correction under 3.11 removes the double assignment in the sentence; whether "exactly one provenance" is per layer is for the owner.
2. **Draft line 248 against Draft line 638.** Created by amendment 3.03 leaving its first clause universal; see 3.03.
3. **"the declared class" in Draft line 638.** Created by amendment 3.14's new first sentence; see 3.14.
4. **Part 0 (Draft line 31) against Derivation 11 (Draft line 863).** Created by amendment 3.01; see 3.01.

No conflict was found between the amendments on composition and Draft lines 127, 129, 250, 382, 398, 716, 880 and 882, or between the amendments on the physical module and Draft lines 313, 707, 718 and 742.

### Sibling clauses left open

- Draft line 841: the transport \(t_1\)'s edit translation is stated for a displacement or velocity edit "at any step after the first" and, by amendment 3.20, for an occlusion, but not for a displacement or velocity edit at the first step, which the extended contract contains (P admits "displace a thing" and "set a thing's velocity at a step" at every step). The case: displace the first thing at step 1; the derivation does not say what \(t_1\) translates it to, yet claims \(t_1\) faithful on the extended contract. The drafter's episode script translates it into the same change of \(S_1\)'s initial-state component, a choice its header states. W3.7 covers only the occlusion, so this is left open, not a fault of the amendment.

## 5. Changes in what the theory claims without a decision

None found. Every amendment marked "wording" was checked for a case on which a verdict, a condition or a derivation's statement comes out differently: 3.02 (anchors in background were already ill typed), 3.05 and 3.22 (one port set under two names), 3.10 (the convention and a bound the argument already gives), 3.12 (no test added or removed), 3.17 (the per-member reading is false, so the corollary as read could not be claimed), 3.18 (the derivation's proof already needs the inputs transported), 3.19 and 3.20 (fixed by the stated run and the fidelity claim), and 3.25 (a projection the display needed). The footprint condition on objects (3.24) is a restriction the analysis did not foresee; it is part of typing the category, which W3.3 orders, and claim C3 shows that the identity laws need it, so it is reported here for the owner and not counted as a change without a decision.

### Answers left to the recommendation

- **R3.1 (option B, with ruling 1).** Check h found one consequence the analysis did not state. A representation claim reads \(\operatorname{Org}_\ell(o)\), which the physical module supplies (Draft line 313), and its transport runs from that physical organization. If such a claim is also a claim that "attributes an algorithm or organization to a physical system" (Draft line 638), it is both a claim that declares its class (Draft line 248) and one that declares none; the text does not say which (R) is. This is not new with option B, but option B makes the two placements opposite. The evidence the analysis cited for B (Later text lines 313, 634, 638 and 707) stands; nothing found suggests the owner intends otherwise.
- **R3.2 (option A).** Three consequences beyond those the analysis stated. (a) The category needs a footprint condition on objects (claim C3), and its arrows are only the transports onto all of the target's non-background components, so a sketch transport with a proper active set is not an arrow. (b) Draft line 127 names inputs and readouts as assembly background, and every such component that constrains an active port removes its organization from the category; the episode's \(S_1\) is not an object, and the drafter's script finds condition 3 failing for \(t_1\) followed by \(r\). So the theory's own showcase pair of transports is not covered by "a faithful model of a faithful model is a faithful model". (c) Draft line 716 says that a sketch's transport from the target "factors under the composition conditions"; for a completion with a constraining readout, condition 3 can fail, so the factoring is claimed only where it holds. None of these shows the owner intends otherwise; (b) is the strongest sign that the owner, who built \(S_1\) with an assembly-background readout and calls the category unconditional at Later text line 862, may have meant option B.
- **R3.3 (option B).** Nothing found against it. One consequence: a lineage's population (Draft line 610) is almost always stated after the results it explains, so almost every underdetermination claim about a lineage is, under the rule of record, a claim made after the result; the rule bars none of them and dates all of them.
- **R3.4 (option A).** Nothing found against it. Draft lines 710 and 718 place "malfunction and limit" in the derivation order from tracking alone; the physical organization's verdicts are not placed there (section 7).
- **R3.5 (option B).** Nothing found.
- **R3.6 (option A).** Two consequences the analysis did not state. (a) The conflict with "exactly one provenance" (section 4, item 1). (b) "Retention by represented criticism is a construction owned by the critic", but Part IV's constructed clause needs a construction witness that prepares the transport (Later text line 264), and a critic who retains a variant does not prepare it. Either the critic's retention counts as preparing, which the text does not say, or the clause is satisfied only when the critic also rebuilds the variant. The analysis cited Later text lines 557 and 610 for the option; the first sentence of Draft line 610 ("has selected provenance at the lineage and no owner") is the evidence that a lineage-level provenance is meant, which supports option A read with the correction under 3.11.
- **R3.7 (option A, with ruling 2).** As drafted, \(Q\) is a part-by-part copy of \(S_1\) and \(r\) an isomorphism. By Derivation 8 the content \(c\) is then \(\equiv_\ell\) the content \(S_1\) itself would give, so option A as drafted differs from option C (the identity on \(S_1\)) only by a recoding: the analysis's stated cost of option C, that the fidelity condition of (R) becomes trivial for a constructed carrier, falls on option A as drafted too. The drafter reports this. The relation between the simulation and \(P\) is carried, as under option C, by \(t_Q\) (an account of \(P\)) and by Dir. Nothing in the owner's text was found that decides between A and C, and the drafted text is coherent.

## 6. The table of outcomes

Every finding of the batch appears exactly once in section 5 of the amendments file: B-02, B-03, B-04, B-05, B-09, B-10, B-11, B-13, B-15, C-08, C-09, C-15, D-14, N3-01 to N3-05, carried items 5 and 7, and register entries G-01 and G-05. The outcomes are right, with these qualifications.

- B-04 "amended": right for Derivation 11's paragraph, but Part 0's restatement (amendment 3.01) overclaims, so B-04 is not fully closed until 3.01 is corrected.
- C-09 "amended": its first half is closed only once 3.03 and 3.14 are corrected, since two sentences still speak of a mechanistic claim's declared class.
- B-10 "amended": closed for B-10's case; the list in 3.18 needs the correction for the obligations.
- G-05 "amended": closed with the correction to 3.11.
- B-15 "amended": right, with the move of the paragraph declined by ruling 4, which the row says.
- Carried items 5 and 7 "does not stand": the reasons hold within this batch's parts; carried item 5's Part II part is on the final check's watch list by ruling 3.

## 7. The sentences that restate the batch

- Part 0, Draft line 31: does not agree with Draft line 863 (3.01).
- Part 0, Draft line 51 (indices) and Draft line 61 (Derivation 3 and its corollary): agree.
- Part XIV, Draft line 707: agrees (mechanistic organization in \(\Theta\)).
- Part XIV, Draft line 710 ("Accuracy, designed error, malfunction and limit, from tracking and normal conditions") and Draft line 718 ("accuracy, designed error, malfunction and limit depend on (R) and normal conditions"): correct for the tracking verdicts, but after amendments 3.07 and 3.13 "malfunction" and "limit" also classify the physical organization by its operating conditions, which these two sentences do not mention. Neither the analysis's table of restating sentences nor the amendments name them. They are not false; they now restate one of two subjects without saying so.
- Part XIV, Draft lines 712 and 714: agree with 3.03 and 3.14, except for the faults of those two amendments.
- Part XIV, Draft line 716 (the sketch factoring under Derivation 11's conditions): agrees, with the consequence noted under R3.2.
- Part XIV, Draft line 718 (dependence order on composition and (R)): agrees.
- Part XV, Draft lines 735, 742 and 744: agree.
- Part VI: no sentence of Part VI restates this batch.

Section 9 of the amendments file sends back four items, rightly. It misses: the Part 0 overclaim (3.01); the conflict between the map-class clause and Part XII (3.03, 3.14); the double provenance in a mixed lineage (3.11); the unstated translation of first-step edits in Derivation 10 (section 4); and the restriction of arrows to transports onto all non-background components, which removes sketch transports with a proper active set from the category (section 5, R3.2).

## 8. What this check did not cover

- No proof of Derivation 11 or of the category was checked by machine. The searches cover binary ports, contracts of one or two pairs, small organizations and anchors that expose all their ports; the general argument for partly exposed anchors is by hand.
- Derivation 10 was re-derived by reading and by the drafter's script, whose modelling choices (velocities from \(-1\) to \(1\), the swap left out, first-step edits translated by choice) are its own; (G), (P), (EK) and Deploy were checked only for the steps the batch changed.
- Graded composition's measure-theoretic hypotheses were not checked.
- The kernel, the harness and the test suite were not run; batch 1's long script was not run; the analysis scripts of this batch were not re-run.
- Parts that batches 1 and 2 repaired were read only where this batch's amendments read them.

## 9. Re-check after the repair round

This section was written by a second sceptic, LLM-assisted, who had seen none of the earlier work, after the repair round recorded in section 11 of the amendments file. In this section "the draft" is the candidate draft built for the re-check, `.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate_recheck/cfs_revision_draft.md`, and a "Draft line" is a line of it; the sections above quote the draft the first sceptic judged. The build applied 104 amendments (batches 1 to 3, with the new amendments 3.27 and 3.28) to the 870 lines of the later text's body and wrote 873 lines; every old text matched exactly once. Each corrected amendment was judged against the ruling of batch 3 that covers it (rulings 5 to 16 in section 8 of the ledger); a ruling is not faulted here, and doubts about a ruling are listed for the owner at the end.

Scripts run: the first sceptic's `scripts/sceptic/sk_b3_compose_edits.py` (claims C1 to C4 hold, about 16 seconds); the repair round's `scripts/b3r_first_step_translation.py` (claims F1 to F4 hold, about 8 seconds); and this sceptic's `scripts/sceptic/sk_b3r_recheck_text.py`, which encodes no semantics and checks, line by line in the draft, that each faulted wording is gone and each correction is present (claims T1 to T11 hold, under a second). The semantic searches are evidence on small universes, not proofs; the arguments added to Derivation 11's proof were re-derived by hand.

| Item | First verdict | After the repair | Reason in one sentence |
|---|---|---|---|
| Amendment 3.01 | stands with correction | repaired | Part 0 now claims the category only for what Derivation 11 takes as objects and arrows, so it cannot claim more than the body. |
| Amendment 3.03 | stands with correction | repaired | The map-class clause now excludes the mechanistic claim in its own words and keeps (R) among the claims that declare their class. |
| Amendment 3.04 | stands with correction | repaired | The three translations are listed before the port set is defined, and the port set is defined with a new letter. |
| Amendment 3.11 | stands with correction | repaired | The practice's selected provenance is indexed at the lineage, and represented retention gets only what Part IV's clauses give. |
| Amendment 3.14 | stands with correction | repaired | The last sentence now speaks of the class the claim ranges over, which the paragraph defines. |
| Amendment 3.18 | stands with correction | repaired | The list is marked as examples and names the obligations of a repair. |
| Amendment 3.26 | stands with correction | repaired | The proof now states, with reasons that hold, that an arrow from an object is faithful from its assembled source and that two arrows compose to an arrow. |
| The category sentence (Draft lines 31 and 863) | refuted (Draft line 31) | repaired | Part 0 refers to Derivation 11's typing, and the body's category holds with its proof complete. |
| Conflict: 3.11 against later lines 258 and 557 | conflict | repaired | No sentence now gives one subject two provenances; whether "exactly one provenance" is meant layer by layer stays a point for the owner. |
| Conflict: Draft line 248 against Draft line 638 | conflict | repaired | Both lines now say that a mechanistic claim's class is supplied and that only a restriction is declared. |
| Conflict: "the declared class" at Draft line 638 | conflict | repaired | The phrase is gone from the whole draft. |
| Conflict: Draft line 31 against Draft line 863 | conflict | repaired | Draft line 31 now refers to the objects and arrows Draft line 863 types. |
| Sibling clause at Draft line 841 (first-step edits) | left open | repaired | The translation is stated, and a script shows the fidelity claim fixes it. |
| Table of outcomes | missing or wrong | repaired | The rows for B-04, C-09, B-10 and G-05 cite the corrected amendments, and B-09 and C-08 cite 3.27 and 3.28. |
| Restating sentences (Draft lines 710 and 718) | missing or wrong | repaired | New amendments 3.27 and 3.28 name the physical organization's malfunction and limit beside the tracking verdicts, as ruling 13 directs. |
| Section 9 of the amendments file | missing or wrong | repaired | It now sends back every item the first sceptic listed and the consequences rulings 6, 8, 14 and 16 ask it to state. |

### Amendment 3.01

Checked: the new sentence against Draft line 863 and ruling 5; claim C3 of `sk_b3_compose_edits.py`; claims T1 and T11 of `sk_b3r_recheck_text.py`.

Reason: The objection was that Part 0 named a wider class than Derivation 11 types, and claim C3 still finds an organization in that wider class with no identity. Part 0 no longer names that class:

Draft line 31: "the organizations and faithful transports that Derivation 11 takes as objects and arrows form a category."

So C3's organization, which has a port in no footprint, is not an object by Draft line 863, and Part 0 does not claim it is. The first half of the sentence (composition under Derivation 11's conditions) is unchanged, as ruling 5 says. Nothing in the sentence speaks of the text's history. Repaired.

### Amendment 3.03

Checked: Draft lines 248, 356, 638, 712 and 714; ruling 6; claim T2.

Reason: The first clause now excludes the mechanistic claim itself, in the words the first sceptic proposed:

Draft line 248: "A claim that ranges over transports, other than a mechanistic claim, such as a representation claim (R) or an underdetermination claim (Derivation 3), declares the class of maps"

With the semicolon clause that follows, the mechanistic claim ranges over the supplied class narrowed by any restriction it declares, which agrees with Draft line 638, and the missing-input sentence is split the same way, which agrees with Draft lines 356, 712 and 714. One weakness of manner, not a fault: "other than a mechanistic claim, such as (R)" could be misread as offering (R) as an example of a mechanistic claim; the commas, and the next sentence ("For a claim that is not mechanistic"), make the intended reading plain. As ruling 6 asks, section 9, item 4 of the amendments file says that a representation claim reads an organization the physical module supplies and still declares the class of its own transports, and that Part XII alone does not say which kind (R) is. Repaired.

### Amendment 3.04

Checked: Draft lines 129, 252, 338, 340, 863 and 867; ruling 7; claim T5.

Reason: The list of the composite's three translations is now closed before the port set is defined, and the port set takes a new bound letter:

Draft line 252: "where, for any organization and set \(U\) of its active components, \(V_{\langle U\rangle}\) is the set of ports of \(U\) and of both background sets"

The definition agrees with Draft line 338, which writes \(V_{\langle\Gamma\rangle}\) for the ports of \(\Gamma\) and of both background sets, and the letter \(U\) is bound inside the clause, as it is at Draft lines 246 and 254, so it captures no other name. The content the first sceptic accepted (option A of R3.2, anchors in \(\Gamma\), the identity transport on the non-background components) is unchanged word for word. Repaired.

### Amendment 3.11

Checked: Draft line 610 against later lines 258, 260, 264, 266 to 270 and 557; ruling 8; claim T6.

Reason: The first sceptic's case was a variant that a member designs and that the lineage retains by comparisons no member represents. Under the corrected text the variant has constructed provenance, owned by its designer, and the practice has selected provenance indexed at the lineage:

Draft line 610: "the retained practice has, at the lineage, selected provenance;"

So no sentence assigns two provenances to one unindexed subject; whether Part IV's "exactly one provenance" (Later text line 258) is meant layer by layer is reported to the owner in section 9, item 5 of the amendments file, as ruling 8 asks. Part (b) of ruling 8 is carried out exactly:

Draft line 610: "retention by represented criticism is not selection at the lineage, since a member of its history represents the practice;"

This follows from the selected clause, which admits no member of the history that represents the transport (Later text line 260). Constructed provenance is given only where an episode's construction witness prepares the retained variant and the practice is available there as a represented target, which is the constructed clause's own condition (Later text line 264), and otherwise nothing is assigned beyond Part IV's clauses. The words "owned by the critic" are gone. No new name is introduced. One doubt for the owner, which faults the ruling's first layer and not the repair: the designed layer still says, without condition,

Draft line 610: "a designed variant has constructed provenance, owned by its designer;"

whereas a critic's retention earns constructed provenance only with a construction witness that prepares the variant. If "design" is not read as an episode whose construction witness prepares the variant, the designer's layer asserts more than the constructed clause gives. Ruling 8 keeps option A for this layer, so this is listed below as a doubt, not a fault. Repaired.

### Amendment 3.14

Checked: Draft lines 248, 634, 638, 712 and 714; ruling 9; claims T3 and T4.

Reason: The last sentence now reads:

Draft line 638: "A random or unstructured control that can be aligned only by maps outside the class the claim ranges over is a useful contrast;"

and the paragraph defines that class: a claim that declares no restriction "ranges over the whole supplied class", and one that declares a restriction ranges over the supplied class so narrowed. The first sceptic's case (a control aligned within the supplied class but outside a declared restriction) now counts as a useful contrast only against the restricted class the claim actually ranges over, which is the reading ruling 9 sets. The phrase "the declared class" occurs nowhere in the draft (claim T4); "the declared map class" at Draft line 718 concerns (R), which declares its class. Repaired.

### Amendment 3.18

Checked: Draft lines 592 to 608, 712 and 825; ruling 10; claim T7.

Reason: The list is now introduced by "among them" and ends with the input that (P) and (EK) read:

Draft line 825: "among them its map class, background partition, standard, interpretation, setting, boundary, resource contract and population, and the obligations of a repair with the occasions each covers"

Both halves of ruling 10 are carried out, and the general words "the declared inputs and indices a claim carries" still govern, so a declared input not named (for example the scope of a contract, Draft line 712) is carried too. No condition of (E), (G), (P) or (EK) changes. Repaired.

### Amendment 3.26

Checked: Draft lines 127, 129, 246, 252, 334, 338, 340, 851 to 861, 863 and 878; ruling 11; claims C1, C2 and C4 of `sk_b3_compose_edits.py`; claim T9.

Reason: I re-derived the two added steps from the draft's definitions. First, for an arrow \(t'\) from an object \(E\) with \(\Gamma\) all of \(E\)'s non-background components, \(E|\langle\Gamma\rangle\) retains every component of \(E\) (Draft line 129), so (F2) reads the same relation from either source; for (F1) at \(U\), the assembled source's relation at \(\lambda'(U)\) holds both background sets, \(E\)'s own holds the subnetwork background only, and the object condition of Draft line 863 makes the two equal once projected onto \(V_{\lambda'(U)}\), which contains \(\partial\lambda'(U)\), the only ports \(\phi'_U\) reads (Draft line 246). Claim C4 confirms this on 5,544 transports between objects with no mismatch. Second, the composite of two arrows has \(F\)'s non-background components as its active set by the definition of composition (Draft line 252), its anchors \(\lambda(\lambda'(m))\) lie outside \(D\)'s declared background, and a union of exposure-complete anchors is exposure-complete, since any port the union shares with the rest of \(D\) is shared by one of its members with the rest of \(D\); faithfulness then comes from Derivation 11, whose conditions the proof has just shown to hold between arrows. The proof states both steps:

Draft line 878: "and the composite of two arrows is an arrow"

The step on condition 3 between objects is also right: its two sides at \(U\) are the relations at \(\lambda'(U)\) with and without \(E\)'s assembly background, projected onto \(\partial\lambda'(U)\). No part of the proof that the first sceptic accepted changed. Repaired.

### The category sentence (Draft lines 31 and 863)

Checked: as under 3.01 and 3.26.

Reason: The refutation concerned Part 0 only, by claim C3. Part 0 now refers to Derivation 11's objects and arrows, Draft line 863 types them as before, and the proof at Draft line 878 now contains the two steps it lacked. The category, as typed, holds; its smallness is reported to the owner (section 9, item 2 of the amendments file, and ruling 14). Repaired.

### Conflicts with the unchanged text

Checked: the four conflicts of section 4 against the draft; claims T2 to T4, T6 and T11.

Reason: (1) Amendment 3.11 against later lines 258 and 557: the practice's selected provenance is now at the lineage, and no designed variant is said to be selected, so Later text line 557 (a selected transport has no represented target in its history) is not contradicted by any sentence; the per-layer reading of Later text line 258 is an open point for the owner. (2) Draft line 248 against Draft line 638: both now say that a mechanistic claim's class is supplied and only a restriction is declared. (3) "the declared class" at Draft line 638: gone. (4) Draft line 31 against Draft line 863: Draft line 31 refers to Draft line 863's typing. Repaired, with point (1) left to the owner as ruling 8 directs.

### Sibling clause at Draft line 841 (first-step edits)

Checked: Draft lines 835, 839, 841 and 843; ruling 12; claims F1 to F4 of `b3r_first_step_translation.py`; claim T8.

Reason: The translation is now stated:

Draft line 841: "translates one at the first step into the same change of the component for that thing's initial state"

Under it \(t_1\) satisfies (F1) and (F2) at all 691 pairs of the script's universe with a first-step factor (F1); at each of the 10 on-line first-step edits that change an initial value, (F2) requires solutions of \(S_1\) none of which keeps that thing's unedited initial state (F2), and leaving such an edit untranslated, or moving it to the second step, fails (F2) (claims F3 and F4). So the fidelity claim fixes the translation, up to edits of \(S_1\) with the same solutions, and it is not a choice; ruling 12's fallback was not needed. "The same change" is slightly loose (the same displacement or setting of velocity), but read with the clause before it, it has one meaning. The universe is the episode script's (velocities from \(-1\) to \(1\), the swap left out, composites of at most two edits): evidence, not a proof for every admitted change. Repaired.

### Table of outcomes

Checked: section 5 of the amendments file against the corrected amendments.

Reason: B-04 now cites 3.01, 3.24 and 3.26; C-09 cites 3.03, 3.08, 3.12, 3.14, 3.15 and 3.16 with rulings 1, 6 and 9; B-10 cites 3.18 with ruling 10; G-05 cites 3.11 as ruling 8 limits it; B-09 and C-08 add 3.27 and 3.28. Each finding still appears exactly once, and each row's outcome matches what the corrected amendments do. Repaired.

### Restating sentences (Draft lines 710 and 718)

Checked: new amendments 3.27 and 3.28 word by word against their old texts; Draft lines 305, 323, 634 and 636; ruling 13; claim T10.

Reason: Each amendment adds one clause and changes nothing else:

Draft line 710: "the malfunction and limit of a physical organization, from its operating conditions, production and history (Part XII)."

Draft line 636 classifies the physical organization's failures by the conditions it was organized to meet and by production and history, and Draft line 634 places its normal operating conditions in the physical record, so both restatements say what Part XII says. In the dependence order, nothing the new clause depends on depends in turn on a malfunction verdict, so the order stays well founded. Both amendments carry the answer recorded for R3.4, option A, and change no verdict. No other sentence of the draft restates malfunction or limit for one subject only: Draft line 323 classifies a violation inside the history, which is a failure of tracking. Repaired.

### Section 9 of the amendments file

Checked: its items 1 to 9 against the first sceptic's list in section 7 and rulings 6, 8, 14, 15 and 16.

Reason: Item 2 sends back the narrower category, the footprint condition, the arrows' full active set, the episode's \(S_1\) not being an object and the sketch factoring (ruling 14); item 4 the map-class clause and Part XII, with the statement ruling 6 asks for; item 5 the provenance of a mixed lineage and the per-layer question (ruling 8); item 6 the rule of record's effect on lineages (ruling 16); item 7 the first-step translation; item 8 the restating sentences. Item 1 keeps the report on R3.7 that ruling 15 confirms. Repaired.

### Open after the repair round

- Whether Part IV's rule that a transport has exactly one provenance (Later text line 258) is meant layer by layer, so that a designer's constructed provenance of a variant and the lineage's selected provenance of the practice may both stand, and whether a designer whose episode precedes the comparisons is a member of the selection history (amendments file, section 9, item 5).
- Which clause of Part IV gives the provenance of a practice retained by represented criticism where no construction witness prepares the retained variant; the text assigns none beyond Part IV's clauses (section 9, item 5).
- A doubt about ruling 8, for the owner: the designed layer of Draft line 610 gives a designed variant constructed provenance without stating the construction-witness condition that the same sentence states for represented retention, so designers and critics are held to different conditions unless "design" is read as such an episode.
- Whether a representation claim is, for Part XII, a claim that attributes an organization to a physical system; Draft line 248 treats (R) as a claim that declares its class, and Part XII says nothing about it (section 9, item 4).
- The consequences of the answer recorded for R3.2 that ruling 14 keeps: the category is smaller than the later text's sentence claimed, the episode's \(S_1\) is not one of its objects, sketch transports with a proper active set are not arrows, and the sketch factoring holds only where background compatibility does (section 9, item 2).
- The points open before the repair round: a positive test of objectivity (X16), the time index in graded composition (the rest of B1), measurability of fidelity sets for an uncountable contract, and the Part II part of carried item 5, which is on the final check's watch list.
