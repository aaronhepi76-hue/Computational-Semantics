---
title: "CFS revision, final check: the sceptic's verdicts on what the two readers rated serious"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent read the draft and the two readers' reports, tried to refute every finding the readers rated serious and every derivation they did not give the result that it holds, judged the moderate findings it held to be serious, and sought a counterexample once more to three derivations the readers held to follow. A finding the sceptic could not refute stands. It ran no script of the batches, read the difference file and the batches' files only at the amendments and passages the items turn on, and searched Derivation 10's transports and Derivation 11 only on single stated cases. No second sceptic checked a verdict. The repository owner has not reviewed it."
checked: "semantics/spec/05_revision/draft/cfs_revision_draft.md (generated from the later text and the amendments of the batches)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, final check: the sceptic's verdicts on what the two readers rated serious

This file judges the three findings the two readers rated serious, the three derivations the first reader did not find to hold, the moderate findings, and three derivations the first reader found to hold; nothing here is approved, and the owner has reviewed none of it.

Terms used throughout. "Draft line N" is a line of `semantics/spec/05_revision/draft/cfs_revision_draft.md`; "later text line N" is a line of `semantics/claude_fable_semantics_later_text.md`. The first reader's report is `final_check/01_formal_core.md`, whose findings are named FC-01 to FC-16; the second reader's report is `final_check/02_rest_and_bookkeeping.md`, whose findings are named FR-01 to FR-22. A question id such as R4.7 names a row of the ledger's table "Questions of the repair batches"; "the answer recorded for R4.7" is the answer left to the recommendation there, and it is not the owner's own answer. "Ruling N of batch K" is a ruling the ledger records under "Batch K: rulings made in the owner's place". A script named here is in `semantics/spec/05_revision/final_check/scripts/sceptic/` unless another folder is given.

Known and waiting for the closing batch (ruling 13 of batch 4), with no argument spent here:

- Draft line 612 calls the attribution of knowledge to an institution unsettled where a conjunct of (EK) depends on an unstated organization, where the completion rule of draft line 714 says where the verdict depends on it.
- Draft line 843 still writes the carrier's contract with the letter o, although the carrier is named q.

## 1. What was checked and what was not

Read, in this order: the draft in full; both readers' reports in full; the first reader's five scripts, each run once (all exit 0); the ledger, section 8, at the decisions of the owner, the table row for R2.8, and the rulings, findings and open points of batch 4; the index of the revision only where the readers cite it; the batch 4 record at its re-check section (section 9 of `batch_4/04_verdicts.md`), at the row for amendment 4.65 and at the header of `batch_4/scripts/b4r_inert_sufficient.py`; the difference file only at the row of amendment 4.65; and the later text at lines 574, 584 and 842, to see whether the faults at issue were the owner's own words.

Written: five scripts, each taking under two seconds, all exiting 0.

- `sk_inert_variants.py`: my own rebuild of the case of FC-11 and three further cases that widen it (FC-11; Derivation 5).
- `sk_role_clauses.py`: the case of FC-01, to judge whether that moderate finding is serious.
- `sk_identity_tuple.py`: the identity law of Derivation 11 under the two readings of what a transport is (FC-16).
- `sk_derivation2_search.py`: a search for a counterexample to Derivation 2 (section 4).
- `sk_corollary_composite.py`: a search for a counterexample to the composite clause of Derivation 3's corollary (section 4).

Not done: no script of the batches was run, and the 20-minute and 76-second scripts named in the brief were not run. Derivation 10's transports t1 and r were not searched; their fidelity was judged by hand on the reading the text supports. The stock-take, the research notes and the book were not read, as the brief says. The kernel and the tests were not run or read.

## 2. Verdicts

| Item | The reader's rating or result | Verdict | Rating after | Reason in one sentence |
|---|---|---|---|---|
| FC-11 | serious | stands with correction | serious | The sufficient condition for an inert pair fails whenever the homomorphism condition of (F2) ties the added edit to edits of the contract, a wider set of cases than the finding states, and Derivation 5's second example fails the same way. |
| FC-15 | serious | stands with correction | serious | Derivation 10's closing paragraph concludes (G) and (EK) without Attempt, newness up to recoding, the conjunct of a creative critical episode, and Deploy's use task and retained capability; the non-relay conjunct of Build and the order of states are not part of the defect. |
| FR-21 | serious | stands | serious | The paragraph gives a positive verdict on deployment without the declared use task that draft line 549 requires, so by draft line 549 the conclusion that (EK) holds is unsettled. |
| Derivation 6 | holds only with a condition the text does not state | stands with correction | moderate | The proof follows each definition as well as the order, and draft line 264 defines a represented target operationally, so only Attempt's words "used to address" lack a stated base. |
| Derivation 10 | holds only with a condition the text does not state | stands with correction | serious | The closing paragraph's conclusions do not follow (FC-15, FR-21); the readings of P's edits and of the selection step are moderate, and the reading of "the organization it targets" is fixed by the definition of a target. |
| Derivation 11 | holds only with a condition the text does not state | stands with correction | moderate | The transport is defined as a five-tuple whose maps are the port maps, and on that reading the identity law holds; the fault is that the composite also designates exposed ports, which gives a second reading. |

### FC-11: stands with correction

Checked: I rebuilt the first reader's case in my own script, `sk_inert_variants.py`, under both readings of the domain of tau, and tried to refute it from the text.

Draft line 572: "An added pair is inert when it has a matched pair in the contract at the same boundary"

Draft line 572: "every such candidate can translate the added pair as it translates the matched pair."

Draft line 111: "closed under a partial associative composition with identity"

Draft line 340: "\tau(a_2a_1)=\tau(a_2)\tau(a_1)"

Reason: The case is right, and nothing in the text answers it. Draft line 111 makes composition partial and does not fix the relations under a composite from those under its factors; draft line 191 does not require a contract to be closed under composition; and the homomorphism condition of (F2) at draft line 340 is required of tau without restriction. So a contract may hold a composite c.a2 without a2, a candidate may translate that composite in a way that forces its translation of a2, and the forced translation then fails (F1) at a2. The reason the sufficient condition gives for itself, that every such candidate can translate the added pair as it translates the matched pair, is then false. The batch 4 reading of inertness (the header of `batch_4/scripts/b4r_inert_sufficient.py`: every candidate on the smaller contract has a translation of the added pair that satisfies the conditions) gives the same verdict, and the batch's search used no composite edits, as its header says.

The finding needs correcting in its scope. My script shows three further failures. The added edit can itself be a composite c.d of edits of the contract, with no composite having it as a factor in the contract (case V2). The matched and the added edits can compose alike with every edit of the contract in the target, both c.a and c.a2 being in the contract (case V3), so the first reader's second proposed narrowing does not repair the condition. And Derivation 5's second example, a no-op whose solutions and readings are those of the unedited pair, is not inert when its composite with another edit is in the contract (case V4); the first reader said that example meets the condition, and it does, but it is not inert. The controls without such composites are inert. The second gap the first reader names, that "its active components" is said of the target although active components are defined only for a candidate, also stands, at the level of a moderate wording fault.

Corrected statement: the sufficient condition of draft line 572 fails wherever the homomorphism condition of (F2) ties the added edit to edits of the contract, through a composite of the added edit in the contract or through the added edit being a composite of edits that the contract translates; both examples that the proof of Derivation 5 gives (draft line 803) are then not inert. Rating: serious, because a result that Part X states has a counterexample, and Derivation 5's proof and Attack E (draft line 740) cite its examples. Against the rating: inertness stays defined through the candidates, so no verdict of the theory changes; only the description and the examples are wrong. The record calls the condition "not proved for composite edits" (ledger, batch 4, what is open), so the gap is known; the counterexamples are not.

What a repair must do: narrow or withdraw the sufficient condition so that no candidate's translation of the added edit is constrained by the homomorphism condition through edits of the contract, and prove the narrowed condition, since the two narrowings the first reader proposes do not both suffice (case V3 refutes the second); narrow Derivation 5's two examples to match; say which components of the target "its active components" are.

Determined, or needs a choice: determined in what the theory claims, since inertness is defined through the candidates and the answer recorded for R4.7 is unchanged; the narrowed wording must be chosen and checked, which is drafting and not a choice of theory.

### FC-15: stands with correction

Checked: the closing paragraph of Derivation 10 against (G), (New), Build, (R), the episode clauses, Deploy and (EK), by hand.

Draft line 843: "and \(c\) is not in the prior repertoire, then \(q\) represents \(c\) directed at \(P\) by (R), and (G) holds."

Draft line 574: "the relation that \(c\) is actually used to address \(p\)"

Draft line 584: "A creative critical episode contains an instance of (G) connected to its inquiry."

Reason: (G) is Attempt and (New) and Build (draft line 576). The paragraph's first conditional states no hypothesis that c is used to address any question, and does not even name the question p of the instance of (G) it concludes; so Attempt is neither stated nor shown. (New) at draft line 561 excludes every prior content related to c by recoding, and the hypothesis says only that c itself is not in the prior repertoire; a recoded copy in the repertoire satisfies the hypothesis and defeats (New). So the first conclusion, that (G) holds, does not follow. The later text had the same gaps (later text line 842), so they are the owner's words carried forward, not an amendment's; the scale rates the text as it stands.

For (EK), the conjunct CreativeCriticalEpisode(s,Δ,h,e) (draft line 601) asks at least for an instance of (G) connected to the episode's inquiry (draft line 584), which the paragraph does not state, and its instance of (G) inherits the gaps above. Whether it also asks for the four parts of a complete critical episode is the question of FR-13 (section 3). Batch 4's record reads it that way (section 9 of `batch_4/04_verdicts.md`: the judgments are stated "so Deploy and the complete episode have what they read"), and on that reading the conjectural objection, the target available before its criticism and the content-sensitive response are not stated either. Deploy's use task and retained capability are missing (FR-21).

Two parts of the finding do not stand. The non-relay conjunct of Build (draft line 553) follows from the hypothesis that the subhistory contains a nontrivial binding construction, on the reading the text gives:

Draft line 555: "A small binding newly prepared inside received content is construction of that binding"

A subhistory that contains a construction is therefore not a composition of content-preserving transfers alone. And the order of the states that (EK) asks for is implicit in a repair produced by the subhistory's change within the episode; it is loose, not missing.

Corrected statement: the closing paragraph of Derivation 10 concludes (G) without Attempt or the recoding clause of (New), and concludes (EK) without those, without the connection of (G) to the episode's inquiry (and, on the reading batch 4 takes, the other three parts of a complete critical episode), and without Deploy's use task and retained capability. Rating: serious, because a derivation's stated conclusion does not follow, and the derivation is the text's relative-consistency witness for the class (draft line 847). Against the rating: the repair adds hypotheses and changes no definition.

What a repair must do: state each missing conjunct as a hypothesis of the paragraph, or show it from the episode, or weaken each conclusion to what the stated hypotheses give; which parts of a critical episode must be stated depends on the answer to FR-13.

Determined, or needs a choice: determined, except for the part that waits on FR-13, which needs a choice.

### FR-21: stands

Checked: draft lines 549, 604, 642, 648 and 843, and the record of ruling 14 of batch 4.

Draft line 843: "since the account is adequate on its contract and deployable, (EK) holds."

Draft line 549: "supporting the declared use task \(U\) as a retained capability (Part XII)"

Draft line 549: "where it has not been stated, the claim is unsettled wherever its verdict depends on it"

Reason: I looked for any clause that supplies the use task. The integration judgment names the activity of predicting where the things re-emerge, but draft line 549 keeps the activity and the use task apart (integrated into problem-directed activity, and supporting the declared use task U), so naming the activity does not declare U. The paragraph's opening sentence, that the episode deploys a representation, asserts deployment and states no U; batch 4's re-check read it as a description and not a verdict, and on either reading no U is stated. (EK) itself (draft line 604) carries the use task as U_c without binding it, so a claim of (EK) without a declared U_c is a claim with a missing input. A retained capability needs a retained realization (draft line 642), and a nontrivial capability claim needs an input domain:

Draft line 648: "Nontrivial capability claims therefore include a nonempty, independently specified input domain."

None of these is stated. By the completion rule (draft line 714) Deploy, and with it (EK), is unsettled where its verdict depends on the missing use task, and it does depend on it, since another use task could fail. The paragraph's "(EK) holds" and draft line 549's rule therefore give different verdicts on one case. The record (ruling 14 of batch 4) names the missing use task and sent it to this check; it does not name the retained capability.

What a repair must do: state, as hypotheses of the step to (EK), the declared use task and that q's representation of c supports it as a retained capability with a stated input domain, or weaken the conclusion to "unsettled until these are stated".

Determined, or needs a choice: determined.

### Derivation 6: stands with correction

Checked: the dependence order (draft line 718), the declared inputs (draft line 712), the definitions the first reader names, and the proof.

Draft line 811: "*Proof.* By the dependence order of Part XIV, following each definition to its base. ∎"

Draft line 264: "it is carried as input to some process of the episode other than the one that exploits it, in particular to a critic."

Reason: Two of the reader's three grounds are answered by the text. The proof does not cite the order alone: it follows "each definition to its base", so a predicate that the order does not list (expectation, violation, surprise, reason use, Can, CanAdv, scrutinizability) is reached through its own definition, which the first reader agrees each has. And the represented target of the Constructed clause is defined operationally at draft line 264, by a colon, so constructed provenance does not read (R) and there is no loop through it. What remains is Attempt: its definition rests on "used to address p", and "used" is defined only for reasons (draft line 522). On the natural reading, Attempt is a fact about the history (the content was actually put to the question), which the physical module's histories supply; on another reading, "addressing a question" is a judgment in ordinary words of the kind the text made a declared input for the problem words (draft line 549), and then Derivation 6 would need it listed. The text does not choose. "Represented organization" in Build (draft line 553) has the two senses FR-08 names; on the operational sense, which plainly works, Derivation 6 holds there too.

Corrected result: Derivation 6 holds on the natural reading of Attempt as a fact about the history; the fault is that neither Attempt's definition nor the dependence order says so. Rating: moderate, a clause that can be read two ways, one of which plainly works.

What a repair must do: give Attempt a base, in its definition or in the dependence order, or list it as a declared input; say which sense of "represented" Build uses (FR-08).

Determined, or needs a choice: a choice, if the owner means more by addressing a question than a fact of the history; otherwise determined.

### Derivation 10: stands with correction

Checked: the first reader's three conditions, against the text; my own reading of the selection step; and the first reader's script `fc_episode_steps.py`, which encodes the readings it names.

Reason, part by part.

- P's edits (FC-14, first part). The reader is right that "set" at draft line 121 is a defined word, and that P's velocity edit read in that sense replaces the whole continuity component and leaves the last occupancy undetermined; `fc_episode_steps.py` encodes line 121 exactly. But the text gives evidence for the other reading: the stated runs ({1,5},{5},{5} under the composite) hold only on it, and the same paragraph says of S1 that its translation changes a component's rule "since setting the edited port would replace the whole component". Two readings, one of which plainly works: moderate.

Draft line 835: "set a thing's velocity at a step"

- The selection step (FC-14, second part). I agree with the reader and add a reason. S0 is said to be faithful on H0, which contains velocity changes; a predictor from earlier occupancy whose rule is fixed cannot be faithful on a velocity change made after the first step, because the earlier occupancies are the same with and without it. So S0's own transport must translate velocity changes into changes of its prediction rule, and such a translation also fits the composite with the occlusion, as the reader's predictor shows. The conclusion holds only if "can only predict from occupancy" forbids translations that change the rule, which the text does not say.

Draft line 841: "If the population's transports can only predict from occupancy, no member survives the extended history"

On the reading where the population's members compute the last occupancy by one fixed function of the earlier occupancies, the step follows. Rating: moderate.

- The organization a transport targets (FC-04). This does not stand. "Target" is defined for a carrier as an organization outside it, coupled to its inputs, and the content is not one:

Draft line 288: "A **target** of a carrier \(o\) at grain \(\ell\) is an organization \(D\) none of whose components belongs to the organization of \(o\) at \(\ell\)"

Read with that definition and with directed provenance (draft line 293), the organization r targets is P, which the hypothesis says the episode held as a represented target; Q is r's codomain, the content.

- The closing claims. FC-15 and FR-21 stand (above).

Corrected result: Derivation 10's fidelity and kind claims hold on the reading of P's edits that its own runs and its own remark on S1 support; its selection step needs a stated limit on the population's translations; its closing conclusions do not follow. Rating: serious, for the closing conclusions alone; the other two conditions are moderate.

What a repair must do: what FC-15 and FR-21 say; state that P's edits after the first step change the continuity rule from that step on and that the sensory field is a readout an occlusion replaces; state the limit on the population's translations, or weaken the selection conclusion.

Determined, or needs a choice: determined, except the part of FC-15 that waits on FR-13.

### Derivation 11: stands with correction

Checked: draft lines 244, 246, 252 and 878, the first reader's script `fc_category_identity.py`, and my script `sk_identity_tuple.py`.

Draft line 246: "\(\pi\) is \((\pi_w)_w\), and \(\phi_k\) is \((\pi_w)_{w\in V_k}\)"

Draft line 252: "it anchors each active component \(m\) of \(F\) to \(\lambda(\lambda'(m))\), with exposed ports \(\partial\lambda(\lambda'(m))\)"

Draft line 878: "composing it before or after an arrow leaves the arrow's anchors and maps unchanged"

Reason: A transport is the tuple of draft line 244, of five coordinates, and the exposed ports are not one of them; draft line 246 makes each phi_k the family of port maps, each of which reads a fixed set of ports. On that reading the composite of an arrow after an identity has the arrow's pi, tau, sigma, anchors and phi, so the left identity law holds, and draft line 878 says exactly that the anchors and maps are unchanged. `sk_identity_tuple.py` shows it on the reader's case. The reader's case is still real on the other reading the text allows: draft line 246 also says that phi_k translates values on the exposed ports, which makes their set the domain of phi_k, and draft line 252 gives the composite its own designation of exposed ports, so on that reading the law fails as an equality of tuples, though no fidelity verdict changes. The first reader's script encodes the second reading.

Corrected result: the identity law holds on the reading of a transport that draft lines 244 and 246 give; the text also allows a reading on which it holds only up to exposed ports. Rating: moderate, a clause that can be read two ways, one of which plainly works.

What a repair must do: say whether the set of exposed ports is a datum of a transport; if it is, define the composite's exposed ports so that an identity factor adds none, or count transports that differ only in exposed ports as one.

Determined, or needs a choice: determined, since the first option changes nothing the theory claims.

## 3. Moderate findings judged serious

I read the statements of all the moderate findings, FC-01, FC-03, FC-04, FC-06, FC-08, FC-09, FC-12, FC-13, FC-14, FC-16, FR-01, FR-03 to FR-06, FR-08 to FR-13, FR-15, and FR-17 to FR-20. I judge one serious.

**FR-13 (raised to serious).** (EK) has CreativeCriticalEpisode(s,Δ,h,e) as its first conjunct (draft line 601), and the text defines it by one sentence:

Draft line 584: "A creative critical episode contains an instance of (G) connected to its inquiry."

The text does not say whether a creative critical episode must be a complete critical episode, does not say what "connected to its inquiry" requires, and gives the four-place predicate no meaning for s and Δ. The two readings give different verdicts on one case, and the text's own witness is that case: an episode with an instance of (G), a repair through the account and every other conjunct of (EK), but with no conjectural objection. On the reading that a creative critical episode need not be complete, (EK) can hold of it; on the reading that it must, (EK) fails. Derivation 10's step to (EK) states no conjectural objection, so whether its (EK) can hold at all turns on the reading. The record takes the second reading (batch 4 re-check, and the row of amendment 4.65 in the difference file, which says a complete critical episode is read by the step to (EK)); the dependence order takes neither (draft line 718 does not list the episode under (EK)), and on the first reading the judgment of a recognized difficulty that amendment 4.59 made a declared input is read by no claim.

Draft line 718: "(EK) depends on (G), (P), (E), Deploy, \(\operatorname{Result}\) and \(\operatorname{ProducesVia}\)"

Rating: serious, because a conjunct of (EK) cannot be evaluated as worded and Derivation 10 depends on it. Against the rating: the sentence is the owner's own (later text line 584), and no recorded answer is contradicted outright; the answer recorded for R4.11, as ruling 3 of batch 4 reads it, is carried out only in part. What a repair must do: say whether created explanatory knowledge requires a complete critical episode, say what connects the instance of (G) to the inquiry, give the predicate its arguments, and make the dependence order and Derivation 10 agree. Needs a choice: whether (EK) requires a conjectural objection changes what the theory claims about created knowledge.

Moderate findings I considered and did not raise:

- **FC-01.** My script `sk_role_clauses.py` confirms the case: lines 138 and 150 as worded make the second condition of downstream hold, and line 133 makes it unknown. The scale names two clauses that give different verdicts as serious. I keep it moderate because line 133 announces its rule for every comparison "below", which includes the parts of line 150, and states the verdict for exactly this case, which is the answer recorded for R2.8 as rulings 1 and 2 of batch 2 correct it; read with that scope the clauses agree. A repair is still needed: line 150 must say that its parts are only the edits line 133 reads.

Draft line 133: "where the only edits of \(C\) that a condition below would read are left unread by this rule, the condition is unknown."

- **FC-08.** The two balances are called an account (draft line 451) with no stated contract or assignment, and on the assignment where each balance assigns its reading no block witness exists under the answer recorded for R2.9. On the assignment where the balances constrain without assigning, one can exist. It is recorded as open (index, open after batch 2) and stays moderate, but it is close to serious, and the closing batch should settle it.
- **FC-06 and FR-06.** Lines 366, 374 and 69 give positive verdicts on an account without all its conditions. Attack A's defence (draft line 727) survives, because a table that fails a condition is no counterexample either. Moderate.
- **FR-11.** "Nontrivial use respect" has a reading supplied by the text: draft line 648 says what makes a capability claim nontrivial. The cost, that every newness verdict reads integration judgments of prior contents, is a consequence of the answers recorded for R4.6 and R4.11 and a point for the owner. Moderate.
- **FR-17.** The last sentence of draft line 712 says that the completion rule reads every input another Part names, which supports the open reading of draft line 714. Moderate.
- **FC-03.** The Selected clause itself counts a hill-climber as a population retained one member at a time (draft line 260), which supports reading an internal learner's condition as the environment's. Moderate.
- **FR-01 and FR-03.** Each is the stated consequence of a recorded answer and of a ruling (rulings 3 and 11 of batch 4) that kept Part 0's sentences; they are points for the owner, not defects to repair, and the body does not contradict itself. Moderate.
- The rest (FC-04, which does not stand; FC-09, FC-12, FC-13, FC-14, FC-16, FR-04, FR-05, FR-08 to FR-10, FR-12, FR-15, FR-18 to FR-20) are faults of wording, scope or placement whose plain reading works; none changes what the theory claims.

## 4. Three derivations tried once more

Why these three: Derivation 2's background hypothesis was weakened by amendments 1.30 to 1.32 to the model side only, which is the riskiest change any amendment made to a theorem; Derivation 3's corollary gained a clause on composite edits (amendment 3.17) whose proof is an induction the text does not spell out; and Derivation 5 was rewritten by amendments 4.50 to 4.53 and rests on the inert description that FC-11 attacks. Derivation 1, though amended more often, restates (F1) pair by pair under four hypotheses that leave little room.

| Derivation | Why it was chosen | Result | Counterexample or reason | Script |
|---|---|---|---|---|
| 2 | Its background hypothesis is one-sided since amendments 1.30 to 1.32, so target-side background that makes a difference is allowed. | confirmed | No counterexample in 64 targets with target-side background, 1,600 candidates each, and 388,000 pairs meeting every hypothesis: the anchors' projected solutions are common to both candidates, so target-side background cancels. Evidence on this universe, not a proof. | `sk_derivation2_search.py` |
| 3 | The corollary's composite clause (amendment 3.17) is proved by an induction that needs values at intermediate composites. | confirmed | On the reading the induction uses, where a member has a value at every edit, no counterexample over every binary rule on words of length up to three. On a narrow reading where values exist only at the contract's pairs, two members agree on the history and differ at a composite; the text's induction, and tau's translating every edit, support the first reading. | `sk_corollary_composite.py` |
| 5 | Rewritten by batch 4; its proof cites two examples of inert additions. | confirmed | The claim, that a contract-content can be the content of (G) when the construction is substantive, holds: it is a claim of possibility, and an inert addition supplies no change by definition. Both examples its proof gives fail in contracts that hold a composite with the added edit (cases V1 and V4); that is FC-11, corrected above, and does not reach the claim. | `sk_inert_variants.py` |

## 5. What stands

- FC-11: the sufficient condition for an inert added pair (draft line 572), and with it both examples of Derivation 5's proof (draft line 803), fails wherever the homomorphism condition of (F2) ties the added edit to edits of the contract.
- FR-13: (EK)'s conjunct of a creative critical episode (draft lines 584 and 601) cannot be evaluated as worded, because the text does not say whether it must be a complete critical episode or what connects its instance of (G) to the inquiry, and Derivation 10's step to (EK) depends on which.
- Derivation 10: its closing conclusions do not follow from its stated hypotheses (draft line 843), as FC-15 and FR-21 state.
- FC-15: Derivation 10 concludes (G) without Attempt or the recoding clause of (New), and (EK) without those, without the creative critical episode's conjuncts, and without Deploy's use task and retained capability (draft line 843).
- FR-21: Derivation 10 asserts deployment and concludes that (EK) holds without the declared use task and retained capability that draft line 549 requires, so by draft line 549 its conclusion is unsettled (draft line 843).

## 6. What this check did not cover

- No script of the batches was run; the first reader's scripts were run once each and read only where an item turns on them.
- Derivation 10's transports t1 and r were not searched; their fidelity was judged by hand on the reading of P's edits that the text supports. Batch 3's search covers them.
- The narrowed sufficient condition that FC-11's repair needs was not sought or proved; case V3 shows that one obvious narrowing fails.
- Derivation 11 was checked only on the first reader's single case, under two readings.
- The searches of section 4 are evidence on small universes, not proofs.
- The moderate findings were judged on their statements and the lines they cite, without the full re-derivation the serious ones received.
- The stock-take, the research notes and the book were not read, as the brief says; the points the record takes from them were not weighed.
- The kernel and the tests were not run or read.
