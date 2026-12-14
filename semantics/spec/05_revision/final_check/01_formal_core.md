---
title: "CFS revision, final check: the formal core (Parts II to VIII and the eleven derivations)"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent read the draft alone and in order, re-derived each of the eleven derivations from the draft's own definitions, sought a finite counterexample to each, and read Parts II to VIII for definitions that cannot be evaluated, clauses that disagree and stated results that do not follow. It consulted the record of the batches only afterwards. It did not read the whole of the difference file, ran no script of the batches, did not re-run the batches' searches of Derivation 10 and Derivation 11, and checked the fidelity of the transports of Derivation 10 by hand on a stated model rather than by a full search. A sceptic then judged what it rated serious (03_verdicts.md). The repository owner has not reviewed it."
checked: "semantics/spec/05_revision/draft/cfs_revision_draft.md (generated from the later text and the amendments of the batches)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, final check: the formal core (Parts II to VIII and the eleven derivations)

This report reads Parts II to VIII and Part XVI of the generated draft as one piece of mathematics and re-derives the eleven derivations on the draft as it stands; nothing in it is approved, and the owner has reviewed none of it.

Line numbers are lines of the draft, `semantics/spec/05_revision/draft/cfs_revision_draft.md`, unless a sentence says otherwise. A "case" is a small finite organization, contract and transport given in full. A script named here is in `semantics/spec/05_revision/final_check/scripts/` and exits 0 only if every claim it prints holds.

## 1. What was read and what was not

Read, in this order: the draft in full, in order, before anything else; then my own derivations and cases; then `semantics/spec/05_revision/00_index.md` in full; the ledger, `semantics/spec/04_decision_brief.md`, section 8 from "Decisions the owner has taken" to its end (the batch sections by search and by the passages on the points below); the design's sections 3 and 11; and, for each derivation or clause I found wrong or could not decide, the relevant parts of the batches' amendment and verdict files and the headers of three of their scripts (`batch_2/scripts/b2r_roles_repaired.py`, `batch_3/scripts/b3d_episode_transports.py`, `batch_4/scripts/b4r_inert_sufficient.py`).

Not read: the difference file in full (108,894 words). I located in it the amendments that wrote the clauses at issue (the paragraph of draft line 150, the Induced clause, the inertness paragraph and the closing paragraph of Derivation 10) and read no other amendment's old and new text. I did not read the stock-take, the research notes or the book, as the brief says. I ran no script of the batches. I did not re-run the batches' finite searches of the two transports of Derivation 10 or of Derivation 11.

Five scripts were written for this check. Each takes under a second.

- `fc_inert_composite.py`: the composite-edit counterexample to the sufficient condition for inert pairs (FC-11).
- `fc_roles_unread.py`: the case on which draft lines 133 and 150 give three different verdicts (FC-01).
- `fc_category_identity.py`: the identity law of the category (FC-16).
- `fc_episode_steps.py`: two steps of Derivation 10 (FC-14).
- `fc_small_results.py`: the example of draft line 382, the two theorems of Part VI over every upward-closed family on four commitments, the two balances, the time-indexed bound (T2), Derivation 9's wiring, and the odd-order skew-symmetric claim.

## 2. The eleven derivations

| Derivation | Result | Reason in one sentence | Script |
|---|---|---|---|
| 1 | holds | The display restates (F1) pair by pair, and the four conditions of the corollary supply every clause of the kind relation. | none |
| 2 | holds | The answers coincide by (A) and the matches hold by (F2); the kind conclusion follows from (F1) with model-side background making no difference and the stated bijections. | none |
| 3 | holds | The claim follows from its own hypothesis that a second survivor agrees on the history, although one step of the proof contradicts draft line 115 (FC-13). | none |
| 4 | holds | Surprise is defined as a violation at a pair of the declared contract outside the history, so such a pair must exist. | none |
| 5 | holds | The contract-content can be given ports, components and edits that make it an organization, and (G) then holds when its conjuncts hold; the proof's example of an inert renamed duplicate rests on a description that fails with composite edits (FC-11). | `fc_inert_composite.py` |
| 6 | holds only with a condition the text does not state | The dependence order does not trace Attempt, and several other predicates, to the base, so the proof "by the dependence order" is incomplete (FC-12). | none |
| 7 | holds | The two claims are at different indices, and nothing in Parts III or VIII makes them inconsistent. | none |
| 8 | holds | Each predicate is a condition on data and declared inputs that the bijection carries along, the three judgments included, so the sentence that draft line 362 adds is not needed. | none |
| 9 | holds | A function gives equal outputs on equal inputs, and the wiring example is correct. | `fc_small_results.py` |
| 10 | holds only with a condition the text does not state | The fidelity of the constructed transport needs P's edits to be read as rule changes and P's sensory field as a replaced readout, one step about selection needs an unstated limit on translations, and the closing claims of (G) and (EK) need conjuncts the paragraph does not state (FC-14, FC-15). | `fc_episode_steps.py` |
| 11 | holds only with a condition the text does not state | Composition, closure and associativity hold, but composing an arrow after an identity changes its exposed ports, so the identity law holds only if transports that differ only in exposed ports are one transport (FC-16). | `fc_category_identity.py` |

### Derivation 1: holds

Claims: if a transport satisfies (F1) on C, every set U of active components has, at the translated pairs, the joint signature its anchors have, translated by phi_U (draft line 752); for a single component on which declared background makes no difference, that is its signature (draft line 756); under four conditions an active component and its single anchor are of one kind across the translation (draft lines 760 to 767).

Derived from: (F1) (draft line 334); the background discipline (draft lines 127 and 129); "makes no difference" (draft line 342); the signature (K) (draft line 156); the kind relation and correspondences (draft lines 158 to 170). The display is (F1) written as an equality of sets of triples indexed by C. For a single component, Sol of a one-component subnetwork on its own ports is its relation (draft line 121), so with model-side background making no difference the left side is L_k at the translated pair. For the corollary: condition 1 gives the anchor relation as L_j once target-side background makes no difference (condition 4); condition 2 gives the footprint and value bijections; condition 3 gives a correspondence of contracts in the sense of draft line 158 with replacement and port-setting alignment; (F1) then gives clause 5.

Counterexample sought: a component k with a two-component anchor, and a many-to-one phi. Both are excluded by conditions 1 and 2, as the text says. With background that constrains k on the target side only, the signature equality fails, and condition 4 excludes it.

Reason: every step uses a stated definition or a stated condition. Condition 3 says "preserves ... component replacement", which a reader must take as clause 3 of draft line 164 for j and k; that reading is the only one that fits.

### Derivation 2: holds

Claims: two candidates for one question that both satisfy (F1), (F2) and (A) have the same answer profile and match the target under every change; with matched anchors, bijections that carry each phi_k onto its counterpart, a structure-respecting correspondence of the two translations, aligned replacement and port setting, and model-side background that makes no difference, corresponding components are of one kind (draft line 773).

Derived from: (A) (draft line 350); (F2) (draft line 340); (F1) (draft line 334); the kind relation (draft lines 160 to 168). For corresponding k and k', the port bijection f with value maps g satisfies f_g after phi_k equals phi'_k', so f_g[L_k(tau a, sigma b)] = f_g[phi_k[X]] = phi'_k'[X] = L_k'(tau' a, sigma' b), where X is the common anchor's projected solution set. Target-side background need not make no difference, because X is the same on both sides.

Counterexample sought: two candidates whose translations send two pairs of C to one pair on one side and to two on the other. The hypothesis that the translations correspond one-to-one excludes it.

Reason: follows as worded.

### Derivation 3: holds

Claims: for a transport selected from a population on a finite history H strictly inside C, at every unseen pair at which another member, also retained on H and agreeing with t at every pair of H, has a different value, the value of t is underdetermined by H; the corollary says that a population that reads only an aspect, or composes by one rule, leaves room for a differing survivor only at pairs whose aspect or decomposition is new to H (draft lines 783 to 787).

Derived from: the Selected clause, whose retention condition acts on behaviour at the pairs of H (draft line 260); the population fixed before the claim (draft line 262). Both t and t' are survivors of H and agree on H, so retention does not tell them apart; the conclusion needs nothing more. The corollary: if every member's value at a pair depends only on r of the pair, a member that differs from t at p with r(p) = r(h), h in H, differs from t at h. The composite case holds if the common combining rule takes the values at all the factors at once; read as a binary rule applied step by step, it needs the intermediate composites to be pairs of C, which the text does not say, but the n-ary reading is available.

Counterexample sought: a population with two members that agree on H and on every aspect of H and differ at an unseen pair of a new aspect; it is what the corollary allows, not a counterexample.

Reason: the claim holds as worded. The proof's first sentence, that the component relations are supplied independently for each pair, contradicts draft line 115 for every component an edit does not replace, and the proof gives transports component relations, which a transport does not have (FC-13). The claim does not need that sentence.

### Derivation 4: holds

Claims: a system can be surprised only if it holds a transport selected, directly or by induction, on a history H that leaves out some pair of its declared contract C_t; where H is a subset of C_t it is then strictly smaller than C_t and than the admitted changes (draft line 793).

Derived from: the expectation, violation and surprise of draft lines 317 to 321; the history lies in C_t (draft line 323); a contract is a declared subset of the admitted changes (draft line 213). Surprise is a violation at a pair of C_t not in H, so such a pair exists.

Counterexample sought: a system surprised with no selected transport. Draft line 317 makes surprise defined only for a selected or induced transport, so none exists.

Reason: follows as worded. It does not use the claim of draft line 323 that a violation inside the history is designed error or malfunction.

### Derivation 5: holds

Claims: a contract with its query, coupling and obligations is an organization and can be the content in (G); an episode whose originative contribution is a new contract can satisfy (G) when the construction is substantive and the other conjuncts hold; a question whose constraints are open is not represented (draft line 801).

Derived from: organizations (draft line 109); (G) (draft line 576); the substantive test and inertness (draft lines 565 to 572); the requirement that a representation claim declares its class and interpretation (draft lines 248 and 299). The proof gives ports, components and edits. It leaves assignment, the boundaries and the replacement sets unstated, but they can be supplied, and the claim is one of possibility.

Counterexample sought: (a) a contract-content that no organization can carry. None: pairs as values of a port, closure relations as components. (b) The proof's examples of inert additions (draft line 803) against draft line 572. A renamed duplicate meets the sufficient condition, but in the case of `fc_inert_composite.py`, where a composite of the duplicate with another edit is already in the contract, it is not inert by the definition through candidates.

Reason: the claim holds. The last sentence of the proof calls a renamed duplicate an inert addition, which is true only where no composite with the duplicated edit lies in the contract (FC-11). The proof's second example ("a pair whose solutions and readings are those of the unedited pair") speaks of "solutions" where draft line 572 asks for the solutions of every set of components and of the whole; read as the latter, it meets the condition.

### Derivation 6: holds only with a condition the text does not state

Claims: every predicate in Parts II to XIII is defined from the physical module (with Org_l), where invoked the normative relation, the declared indices and the declared inputs (draft line 809), by the dependence order of Part XIV (draft line 811).

Derived from: the dependence order (draft line 718), the declared inputs (draft line 712) and each predicate's definition. Most chains close: roles, kinds, (F1), (F2), (A), (E), (S), (B), (D), (R), Deploy, Build, (New), (G), (P), (EK), (CT1), usability, Enable, (RC), (U1) to (U3).

Counterexample sought: a predicate that neither the order nor its own definition reaches the base from. Attempt, "the relation that c is actually used to address p" (draft line 574), is read by (G) (draft line 718) and has no entry: "used" is defined only for reasons (draft line 522), and Attempt is not a declared input. Expectation, violation and surprise (draft lines 317 to 321), reason use (draft line 522), owned capability Can (draft line 654), achievement CanAdv (draft line 656) and scrutinizability (draft line 675) are not in the order either; each of these reaches the base through its own definition, but the proof cites the order. The order says provenance depends on physical history alone, while constructed provenance reads an episode's construction witness and a represented target (draft line 264), and Build reads "a represented organization" (draft line 553); read as (R), that would be a loop through (R), which reads provenance. Read as the operational definition of draft line 264 (carried as input to another process), there is no loop.

Reason: the claim holds if Attempt is read as a fact about histories (an active route from c into the address of p) and "represented" in the construction clauses is read operationally. The text says neither (FC-12). The order is well founded on that reading: no entry depends on itself.

### Derivation 7: holds

Claims: an assessment with contract C and an episode in which C is replaced by C' with a construction witness are both representable without contradiction (draft line 817).

Derived from: the historical index (draft line 502); a narrowing after failure is a new claim (draft line 213); a contract-content is an organization (Derivation 5). "E is an account on C" and "E is not an account on C'" are claims at two indices.

Counterexample sought: a clause that makes a verdict at C depend on the contract in operative use later. None in Parts II to VIII: (E) reads only C (draft line 330). A concrete pair: C = {(1,b0)} and C' = C plus a pair at which (F2) fails; E is faithful on C and not on C'.

Reason: follows as worded.

### Derivation 8: holds

Claims: transporting all carriers, relations, transports, histories and contracts, with the declared inputs and indices a claim carries, along structure-preserving bijections preserves (E), (G), (P) and (EK) (draft line 825).

Derived from: each predicate's definition. Every conjunct is an equality, an inclusion or an existence claim over the transported data or over a declared input. The three judgments (draft lines 362, 549 and 584) are declared inputs. "Among them" marks the list as examples, so they are transported with the claim.

Counterexample sought: a judgment stated for a candidate and not for its recoded image. Then the recoded claim does not carry the transported judgment, which is not what the derivation transports. Draft line 362's further sentence, that a judgment which tells recoded candidates apart is not the judgment, constrains how the judgment may be given across candidates; Derivation 8 needs it for none of the three judgments, because the judgment travels with the claim.

Reason: follows as worded. "Structure-preserving bijection" is not defined beyond "recoding" (draft line 559); the derivation reads it as a bijection that carries every relation, edit, assignment, background set and history order, and with that reading each step holds.

### Derivation 9: holds

Claims: if M0 and M1 have one input-output projection and differ on an account claim, no function of the projection agrees with the claim on both; parallel and priority wiring are an instance (draft line 831).

Derived from: the definition of a function. The wiring: parallel u1 = x1, u2 = x2; priority u1 = x1, u2 = x2 and not x1; y = u1 or u2 equals x1 or x2 for all four inputs; holding u1 at 0 with both inputs on gives 1 and 0.

Counterexample sought: checked the four inputs and the held edit by script.

Reason: follows as worded. The edit "holds u1 at 0" is a setting of u1 in the sense of draft line 121, which replaces the component assigning u1; under either wiring that component assigns u1 alone.

### Derivation 10: holds only with a condition the text does not state

Claims: in a stated primitive layer P and two simulation layers, S0's violation at re-emergence after an occlusion is surprise; re-tuning within a population of predictors from occupancy cannot survive the extended history; the constructed S1 with transport t1 is faithful on the extended contract, and its persistence components have the signature of things; the carrier q represents the content c directed at P, (G) holds, and, with stated hypotheses, (P), Result, ProducesVia and (EK) hold; the swap is invisible on sensory changes, and labels separate only on contracts with edits addressed to one thing (draft lines 835 to 845).

Derived from: setting a port (draft line 121); background (draft lines 127 and 129); transports (draft line 246); (F1), (F2), (A) and non-circular dependence (draft lines 334 to 354); surprise (draft lines 317 to 321); the provenance clauses and (R) (draft lines 260 to 301); Deploy, Build, (New), (G) (draft lines 549 to 576); (P), (EK), Result and ProducesVia (draft lines 591 to 608); the complete critical episode (draft line 584).

Steps that hold. The unedited occupancy {1,5},{2,5},{3,5} and the occlusion run {1,5},{5},{3,5}. The violation of S0 at the occlusion, outside H0, is surprise. If P's displacement and velocity edits after the first step change the continuity component's rule from that step on, a first-step edit changes P's initial-state component, and P's sensory field is a set of ports assigned by a readout component that an occlusion replaces, then S1 is a part-by-part copy of P. Then t1 is faithful: (F1) for each nonempty set of persistence components compares a continuity component with its copy, since S1 has no subnetwork background and P declares none; (F2) compares wholes. The persistence components then have their anchors' signatures by Derivation 1. The candidate of S1 has a block witness that respects R2.9: a velocity edit after the first step replaces a persistence component, which assigns no occupancy port, and changes the occupancy. The transport r is faithful, and its interpretation is its own translation, so (R)'s agreement condition holds. The content's candidate is an account by Derivation 8. No sentence composes t1 with r or claims a model of a model.

Steps that need a condition the text does not state:

- P's edits (FC-14). Draft line 835 lists "set a thing's velocity at a step", and "set" is defined at draft line 121. Read so, the edit replaces thing 1's whole continuity component, the last occupancy of the composite in draft line 841 takes five values rather than {5}, and t1, which translates the edit into a rule change, fails (F2). `fc_episode_steps.py` shows both runs. The reading that works is the one batch 3's script chose: an edit is "represented by its effect", an override of the continuity rule. The text does not state it for P.
- The selection step (FC-14). Draft line 841 infers "no rule that predicts occupancy from earlier occupancy fits both" from the two changes agreeing until the last step. A transport translates each change into an edit of the simulation, so the two changes can meet two different edited predictors. `fc_episode_steps.py` gives a predictor from two earlier occupancies, with the velocity edit translated into "copy the previous occupancy", that matches the target's occupancy under the baseline, the velocity edit, the occlusion and their composite. The step holds where the population's translations leave the last prediction a function of the earlier occupancies alone, which is presumably what "can only predict from occupancy" is meant to say. The check is at the level of answers: whether such a predictor can also satisfy (F1) depends on S0's components, which the text does not specify.
- The closing claims (FC-15). See the finding.
- Constructed provenance of r (FC-04). The hypothesis is that the subhistory "held P as a represented target". The Constructed clause asks that t, "or the organization it targets", be a represented target. That is met only if "the organization it targets" is read as P, the outside target, not as Q, the codomain of r.

Counterexample sought: the setting reading of P's edits and the translated predictor above. No counterexample was sought to the fidelity of t1 beyond the copy argument.

Reason: the derivation holds on the conditions listed and the hypotheses of FC-15. Known: the letter o in r's contract C_o, which the closing batch corrects (ruling 13 of batch 4); and the closing paragraph asserts deployability without naming the use task U that Deploy reads (draft line 549; ruling 14 of batch 4).

### Derivation 11: holds only with a condition the text does not state

Claims: under conditions 1 to 3, t' after t is faithful on C; the conditions are closed under composition and the two bracketings are one transport; organizations whose assembly background constrains none of their other components and whose every port lies in a footprint, with faithful transports onto all their non-background components as arrows, form a category (draft lines 851 to 863).

Derived from: the composite (draft line 252); (F1), (F2) (draft lines 334 and 340); the exposure rule (draft line 246); condition 3 (draft lines 855 to 861).

- (F2). The composite's map is pi' after the projection onto the assembled ports after pi. Then (F2) for t gives Sol of E's assembled organization at the translated pair, and (F2) for t' at that pair gives F's. The composite translation of edits keeps the identity and composition because each factor does.
- (F1). Let V = lambda'(U), a nonempty subset of Gamma; the anchors of t' lie in Gamma by draft line 252. The exposed ports of lambda'(U) are among the ports of V. Project (F1) for t at V onto those ports, then use condition 3 to replace Sol of E restricted to V by Sol of the assembled source restricted to V there, then apply phi'_U and (F1) for t'. The composite's phi reads the same ports, since each port of F is computed from ports exposed by every anchor that has it.
- Exposure. A union of exposure-complete anchors is exposure-complete: a port that the union shares with the rest of the organization belongs to one member anchor and is shared outside it.
- The two hand-argued steps. Closure under composition: condition 3 for t' after t, followed by t'', compares the same two relations of F as for t' followed by t''. Condition 3 for t, followed by t'' after t', at U is condition 3 for t, followed by t', at lambda''(U), because the composite's anchors and exposed ports are defined as lambda'(lambda''(U)) and the union of t''s exposed ports. Associativity: both bracketings give pi'' after the projection after pi' after the projection after pi, the anchors lambda(lambda'(lambda''(m))) and the same exposed ports. The category step: an arrow from an object E read from E with both background sets as subnetwork background satisfies (F1), because the object condition leaves joint solutions unchanged on the ports of the components compared, which contain the exposed ports. Condition 3 holds between objects for the same reason. A composite of arrows is an arrow.
- Identity. The identity transport on an object is faithful, and identity after an arrow is the arrow. An arrow after the identity is not, as a tuple (FC-16). The composite anchors m to lambda_id(lambda'(m)) = lambda'(m) with exposed ports the union of the identity's exposed ports, which is all the ports of lambda'(m). An arrow t' may expose fewer, since exposure-completeness asks only for shared ports. `fc_category_identity.py` gives a case: m1 is anchored to a component with ports x and y and exposes {y}, and t' after the identity exposes {x, y}. Every fidelity verdict is unchanged, because phi reads only the same ports.

Counterexample sought: the identity case above; a composite whose middle object's assembly background constrains an anchor (excluded by condition 3 and, for objects, by the object condition); a sketch's transport onto fewer components (not an arrow, but Derivation 11 still applies, as draft line 716 says).

Reason: the composition theorem, its closure and associativity hold as worded. The identity law holds only if a transport is identified with any transport that differs from it only by exposing more ports of its anchors, or if arrows expose every port of their anchors. The text says neither. The sentences on composition at draft lines 31, 254, 398 and 716 claim no more than the theorem gives. Draft line 716 is conditional on Derivation 11's conditions and on both transports being faithful ("because they are").

## 3. Findings

| Id | Rating | Draft lines | Finding in one sentence | Known |
|---|---|---|---|---|
| FC-01 | moderate | 133, 150 | Where the only edits that set w alone replace a component that also assigns another port, line 150 makes the second downstream condition hold or fail while line 133 makes it unknown. | new (the record encodes line 133's verdict) |
| FC-02 | minor | 121, 144 | An absent dependence can never be reached when another port is assigned by no component, shares its component with another port, or has a one-value domain, since no edit can set it. | consequence of the answers recorded for R1.2 and R2.8, not stated |
| FC-03 | moderate | 260, 266 | The Selected clause asks for a retention condition that the environment enacts, so the clauses read in order give a learner's internal retention the provenance draft line 266 states only if the learner counts as the environment. | new |
| FC-04 | moderate | 264, 293, 843 | "The organization it targets" in the Constructed clause can be the transport's codomain or the outside target, and Derivation 10's constructed provenance of r needs the second reading. | new |
| FC-05 | minor | 288, 386 | Tracking uses fidelity "at (a,b)", which is first defined as the fidelity set of Part V a hundred lines later, with no pointer. | new |
| FC-06 | moderate | 366 (and 727) | A table that encodes an organization's response is called an account once the restatement judgment is stated, but it also needs (F2), (A), non-vacuity and a block witness, which under R2.9 a one-law table lacks. | in part (the one-law case is recorded under R2.9; this sentence is not) |
| FC-07 | minor | 390 | A detector that never fires does not meet a standard with tolerance zero, however rare the case. | new |
| FC-08 | moderate | 451 | The two balances are called an account, but the block witness under R2.9 exists only if the balances do not assign the readings the identification query reads, which the text does not state. | recorded as open (index, open after batch 2, point 7) |
| FC-09 | moderate | 477 | Functional transport uses S_a and T_tau(a) without defining them, and the extension to compositions needs them to be actions of the edits, which is unstated. | new |
| FC-10 | minor | 488 | A bisimulation's projections need not map onto both systems. | new |
| FC-11 | serious | 572, 803 | The sufficient condition for an inert added pair fails when a composite of the added edit with another edit is already in the contract. | recorded as open (not searched); the counterexample is new |
| FC-12 | moderate | 718, 811 | Derivation 6 is proved "by the dependence order", which does not trace Attempt and several other predicates to the base and lists provenance as depending on physical history alone. | new |
| FC-13 | moderate | 785 | The proof of Derivation 3 says component relations are supplied independently for each pair, which draft line 115 contradicts, and gives transports component relations. | new |
| FC-14 | moderate | 835, 841 | Derivation 10's runs and the fidelity of t1 need P's edits read as rule changes rather than settings, and the selection step needs a limit on translations that the text does not state. | in part (batch 3's script states its modelling choices; the text does not) |
| FC-15 | serious | 843 | The closing paragraph concludes (G) and (EK) from hypotheses that omit Attempt, newness up to recoding, part of Build, three parts of a complete critical episode and Deploy's retained capability. | in part (the use task is recorded, ruling 14 of batch 4; the rest is new) |
| FC-16 | moderate | 252, 863, 878 | Composing an arrow after an identity changes its exposed ports, so the identity law of the category holds only up to exposed ports. | new |

Known and waiting for the closing batch, decided by ruling 13 of batch 4, with no argument spent here:

- Draft line 612 calls the attribution of knowledge to an institution unsettled where a conjunct of (EK) depends on an unstated organization, where the rule for a missing input (draft line 714) says where the verdict depends on it.
- In Derivation 10's closing paragraph (draft line 843) the carrier's contract is still written C_o although the carrier is q.

### FC-01: moderate

Text:

Draft line 133: "where the only edits of \(C\) that a condition below would read are left unread by this rule, the condition is unknown."

Draft line 150: "the condition fails where \(C\) has no such pair or one of its parts fails, holds where it has one and all of them hold, and is unknown otherwise."

Case: ports u, w, w2 in {0,1}. Component ju assigns u. Component j assigns w and w2, with w = u and w2 = u. The contract holds the identity, e_u0 (setting u to {0}) and e_w0 (replacing j by w in {0}). e_w0 sets w alone and replaces only the component that assigns w, so line 150 makes it a part, which holds (u is unmoved), and the condition holds. Line 133 leaves e_w0 unread, since it does not set w2, and calls the condition unknown. If line 150's parts are read as only the edits line 133 reads, C has no such pair and the condition fails. "w is downstream of u" is then holds, unknown or fails by the clause read (`fc_roles_unread.py`).

Why it matters: the answer recorded for R2.8, as corrected in batch 2's repair round, is that such a condition "is unknown, not failed". Line 133 carries that answer out. Line 150, as worded, gives a settled verdict on the same case. Batch 2's script `b2r_roles_repaired.py` encodes line 133 as overriding line 150. That is the intended reading, but the words of line 150 do not say it. No derivation reads a role of such a port, so no stated result changes.

Known: new as a disagreement of the two clauses. The record (ruling 2 of batch 2) states the verdict line 133 gives.

What a repair must do: make line 150's account of the second condition agree with line 133, so that the parts are only the edits line 133 reads and a condition whose candidate edits are all unread is unknown. Determined; it changes nothing the recorded answer claims.

### FC-02: minor

Text:

Draft line 144: "for every set of ports other than \(u\) and \(w\), the empty set included, every choice of a single value for each of them"

Draft line 121: "An edit **sets** a port \(v\) to a **target set**, a proper subset \(S_v\) of \(X_v\), when it replaces the component assigning \(v\)"

Case: ports u, w and a third port x that no component assigns (draft line 111 allows it), each in {0,1}, with w independent of u. Absence needs an edit that sets x to {0}, and no edit can set x, because setting replaces the component that assigns x. So the dependence is unknown whatever the contract holds. The same holds when x shares its component with another port: one replacing relation constrains one port, so no edit sets two ports of one component, and an edit that sets x alone is unread by line 133. It also holds when x has a one-value domain, since a target set must be a proper subset.

Why it matters: absence is unreachable in any organization with an exogenous port, a two-port component or a one-value port besides u and w. That covers the shadow example if U_h and U_theta are ports. No claim of the text uses an absent dependence: the shadow example's verdicts on h and theta fail through the second condition (draft line 445).

Known: the consequence of the answers recorded for R1.2 and R2.8. The record states the infinite-domain case and the R2.8 case for roles; I found no statement of the exogenous-port case.

What a repair must do: nothing in the text unless the owner wants absence reachable there; the record should state the consequence. A change would need a choice (what holding an unassigned port means).

### FC-03: moderate

Text:

Draft line 260: "a **retention condition** \(\rho\) that the environment enacts on the candidates' behaviour at the pairs of \(H\)."

Draft line 266: "A learner that retains among candidate transports by a condition, representing neither the candidates nor the condition, is a selection process, and what it retains is selected."

Case: a builder process N of the system keeps, among candidate transports, the one that scores best on the carrier's own history, by a condition it does not represent. If N's condition is not "enacted by the environment", the Selected clause does not apply. The Induced clause then does: N takes the carrier's history and returns a transport, so the transport is selected-induced or constructed-induced by N's kind. Line 266 calls it selected.

Why it matters: draft line 258 gives each transport exactly one provenance by clauses read in order. The verdict here depends on whether a learner inside the system is the environment of its candidates, which the text never says. Directedness (draft line 292) treats selected and selected-induced alike, so few verdicts change. The verdict changes where a clause asks for "selected" and not "induced", for example the normal conditions (draft line 282), which add the builder's history for an induced transport.

Known: new. Batch 4's sceptic tried learners against the clauses (`batch_4/04_verdicts.md`, section 3) and did not raise this.

What a repair must do: make the Selected clause's retention condition cover a condition enacted by a learner of the system that represents neither candidates nor condition, or make line 266 a clause of its own placed before the Induced clause. Determined: it states what line 266 already says.

### FC-04: moderate

Text:

Draft line 264: "in which \(t\), or the organization it targets, is available as a represented target"

Draft line 843: "which held \(P\) as a represented target and prepared \(r\) for use on \(P\)"

Case: in Derivation 10, r runs from S1 to Q. Read "the organization it targets" as Q, the codomain of r. Then the hypothesis that the subhistory held P as a represented target does not meet the Constructed clause, since nothing says r or Q was held. No clause before Accidental applies (the episode is not a selection, and no builder is named), so r would be accidental, and draft line 311 makes an accidental transport make nothing represent. Read it as P, the outside target, as directed provenance does (draft line 293: "prepared t for use on D, which the episode held as a represented target"), and the clause is met.

Why it matters: the representation claim of the episode, and with it (G) and (EK), turns on a reading the text does not fix. The word "targets" is defined for a carrier (draft line 288), not for a transport.

Known: new.

What a repair must do: say which organization a transport targets in the Constructed clause, or make Derivation 10's hypothesis meet both readings. Determined if the owner's intent is the outside target, as draft line 293 suggests.

### FC-05: minor

Text:

Draft line 288: "Through a content \(c\), \(o\) **tracks** \(D\) at \((a,b)\in K\) when some transport \(t_D:D\to c\) is faithful at \((a,b)\)"

Case: "faithful at a pair" is defined as membership of the fidelity set (draft line 386), which comes later in Part V; draft line 250 points to Part V for "faithful on C" but nothing points there for "faithful at a pair".

Why it matters: a reader of Part IV cannot evaluate tracking until Part V. The meaning is plain once read.

Known: new.

What a repair must do: point to the fidelity set where fidelity at a pair is first used. Determined.

### FC-06: moderate

Text:

Draft line 366: "with the judgment stated that none of its components merely restates the answer (Part V), it is an account."

Case: target D with u assigned by an input component and w = u assigned by a law component; the question is a production question whose query reads w; the contract holds a setting of u and a replacement of the law. A table E with one component k, the graph of w = u, assigning w, anchored to the law, with E's input component as assembly background. E encodes the response to every admitted change and satisfies (F1), (F2) and (A). Its only active component assigns the queried port, so under the answer recorded for R2.9 no edit can witness non-circular dependence, and E is not an account. The same holds of D's own forward organization.

Why it matters: the sentence, and Attack A's sentence that such a table "fails none and is an account" (draft line 727, which the second reader judges), state as unconditional a verdict that also needs (F2), (A), non-vacuity and a block witness. The intended reading, that a table is an account exactly when the decomposition it encodes is one, plainly works.

Known: in part. The ledger records under R2.9 that an account whose only active commitment is the law assigning the answer, with its input as assembly background, fails, and says that no example of the text has that form. This sentence was not considered.

What a repair must do: make the sentence claim no more than that such a table fares under (E) as the decomposition it encodes does, or state the conditions besides (F1) and the judgment. Determined.

### FC-07: minor

Text:

Draft line 390: "A detector that never fires meets any standard scored over \(C\) as a whole once the case it is meant to detect is rare enough"

Case: one class K = C with tolerance zero. If the case occurs at one pair of positive measure, the detector fails there, Err is positive, and so it exceeds the tolerance; the standard is not met however rare the case is.

Why it matters: the sentence illustrates why contrast classes are scored separately, and its point stands for every positive tolerance.

Known: new.

What a repair must do: restrict the sentence to standards with a positive tolerance. Determined.

### FC-08: moderate

Text:

Draft line 451: "With the judgment stated that no component, each a balance's linear relation, merely restates the answer, this is an account of a limitation."

Case: the identification query reads the readings y1 and y2 of each solution (draft line 348). If each balance's component assigns its reading, which is the usual reading of a measurement relation, then every edit that replaces a balance replaces a component that assigns a queried port. Under the answer recorded for R2.9 there is then no block witness, and non-circular dependence fails. If the balances assign the masses or nothing, a witness can exist. The contract is not stated either.

Why it matters: a stated verdict of Part VII depends on assignments and a contract the text does not state.

Known: recorded as open (index, open after batch 2, point 7; ledger, batch 1 doubts under R2.9).

What a repair must do: state the assignment and the contract under which the balances have a witness, or claim only what the readings identify. It needs a choice if the owner wants the example to remain an account under every assignment.

### FC-09: moderate

Text:

Draft line 477: "If \(\pi\circ S_a=T_{\tau(a)}\circ\pi\) for every generator \(a\), the same holds for every admitted finite composition with matching scopes."

Case: let S assign each edit an arbitrary map, not an action, with S_ba different from S_b after S_a. Then the hypothesis on generators can hold while the equation fails at ba. The proof's step from pi S_b S_a to the composite uses S_ba = S_b S_a and T_tau(ba) = T_tau(b) T_tau(a).

Why it matters: S_a and T are never defined in Part VIII. In (T2) S and T are next-step maps, which is a different use. The result holds where S and T are actions of the edit monoids and tau is a homomorphism. The last sentence says tau is a homomorphism but not that S and T are actions.

Known: new.

What a repair must do: define S_a and T_e as the actions of edits on states and state that they respect composition. Determined.

### FC-10: minor

Text:

Draft line 488: "viewed as a system of its own, the relation maps onto both systems"

Case: Z_D = {1, 2} and Z_E = {1}, with no steps on either side and the relation {(1,1)}. Both preservation conditions hold, and the relation's projection onto Z_D misses 2.

Why it matters: the bisimulation statement is right with "into"; "onto" holds only for a total and surjective relation.

Known: new.

What a repair must do: say "into", or add totality. Determined.

### FC-11: serious

Text:

Draft line 572: "An added pair is inert when it has a matched pair in the contract at the same boundary"

Draft line 803: "such as a renamed duplicate of a pair of the contract that the query reads as it reads that pair"

Case (`fc_inert_composite.py`): target with one port u in {0,1} and one component j assigning it. Edits: 1, a, a2 (a renamed duplicate of a), c, and the composites c.a and c.a2. Relations of j: all of {0,1} under 1; {0} under a and a2; {1} under c, c.a and c.a2. Draft line 111 makes composition a partial operation, and nothing fixes a composite's relations from its factors. Model with one port w and one component k. Edits: 1, e0 ({0}), e0x ({1}), e1 ({1}), and the composites e1.e0 and e1.e0x, both {1}. The smaller contract is {1, a, c, c.a2} at one boundary; the added pair is a2 at that boundary, matched to a. The sufficient condition holds: the target's solutions under a2 and a agree for every set of components and for the whole, and the query reads u alike. A candidate that translates c to e1 and c.a2 to e1.e0x satisfies (F1), (F2) and (A) on the smaller contract. The homomorphism condition of (F2) then forces a2 to e0x, at which (F1) fails, so no candidate on the larger contract restricts to it. Removing the added pair therefore changes which candidates satisfy, and the pair is not inert. The script finds this under both readings of the domain of tau: tau defined on every edit, or only on the edits of the contract. The control without c.a2 in the contract is inert, as the description says.

Why it matters: draft line 572 states the description as sufficient for inertness, and the proof of Derivation 5 (draft line 803) and Attack E (draft line 740) use its examples. A renamed duplicate is not inert in every contract, and the clause test of substantive question construction reads inertness. A second gap: "each set of its active components" speaks of the target's active components, and the text defines active components only for a candidate or a transport (Gamma). The sufficiency argument needs every set of target components outside its declared background, since those are what anchors may be (draft line 246).

Known: recorded as open. The index (open after batch 4, point 2) and the ledger (batch 4, what is open) say the sufficient condition "is not proved for composite edits". The counterexample is new.

What a repair must do: narrow the sufficient condition to contracts in which no composite with the added edit as a factor is already in the contract, or to the case where the matched and added edits compose alike with every edit of the contract, and state which components "its active components" are. Narrow Derivation 5's example to match. Determined: inertness stays defined through the candidates, so no verdict changes, only what the description claims.

### FC-12: moderate

Text:

Draft line 811: "*Proof.* By the dependence order of Part XIV, following each definition to its base. ∎"

Draft line 718: "(G) on Attempt, (New) and Build"

Case: Attempt (draft line 574) is "the relation that c is actually used to address p". The dependence order gives it no base. "Used" is defined only for reasons (draft line 522), and Attempt is not among the declared inputs (draft line 712). Expectation, violation and surprise, reason use, Can, CanAdv and scrutinizability are not in the order. The order says "Provenance depends on physical history", while constructed provenance reads a construction witness and a represented target (draft line 264), and Build reads "a represented organization" (draft line 553). If "represented" there meant (R), the order would loop: (R) depends on provenance.

Why it matters: Derivation 6 is the text's statement that everything else is derived, and its proof cites the order alone. The claim survives on two readings: Attempt as a fact about histories, an active route from c to the address of p; and "represented target" as draft line 264 defines it operationally. The text states neither in the order.

Known: new. Batch 4's re-check (`batch_4/04_verdicts.md`, section 9) found that Derivation 6 holds for Deploy, (New), (G) and (EK) and did not reach Attempt.

What a repair must do: give Attempt a base in the order, or define it, or list it as a declared input; add the omitted predicates or make the proof read definitions as well as the order; say that constructed provenance reads the episode's witness and an operationally represented target. Defining Attempt needs a choice if the owner has a meaning beyond an active route. The rest is determined.

### FC-13: moderate

Text:

Draft line 785: "*Proof.* The component relations \(L_j(a,b)\) are supplied independently for each \((a,b)\)."

Draft line 115: "a component that \(a\) does not replace keeps its baseline relation, \(L_j(a,b)=L_j(1,b)\)."

Case: an edit a outside H that replaces nothing, with (1,b) in H. Its relations are fixed by H's baseline, so no member can alter L_j(a,b) "for one (a,b) not in H" while keeping its behaviour on H. The proof also speaks of "a transport with L_j(a,b) altered". A transport is (pi, tau, sigma, lambda, phi) (draft line 244) and has no component relations, and "the value of t at (a,b)" is nowhere defined.

Why it matters: the claim holds from its own hypothesis that a second retained member agrees on H, so no result changes; the proof argues for more than is true. The undefined "value of a transport at a pair" is read by the claim, the corollary and Attack D. Its natural reading is the expectation at the translated pair (draft line 319).

Known: new.

What a repair must do: drop or correct the sentence on independent supply, speak of the members' organizations or translations rather than of a transport's component relations, and say what the value of a transport at a pair is. Determined.

### FC-14: moderate

Text:

Draft line 835: "admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions."

Draft line 841: "The two agree up to the last step and differ at it, so no rule that predicts occupancy from earlier occupancy fits both."

Case (`fc_episode_steps.py`): (1) If P's velocity edit "sets" the velocity in the sense of draft line 121, it replaces thing 1's continuity component, which assigns its later positions and velocities, and leaves only v(2) = 0. Under that edit composed with the occlusion, the last occupancy takes five values, not {5}, and t1, which translates the edit into a rule change, fails (F2). Read as a change of the continuity rule from that step on, the run is {1,5},{5},{5} as the text says. (2) A predictor that reads the two earlier occupancies, with the velocity edit translated into "copy the previous occupancy", matches the target's occupancy under the baseline, the velocity edit, the occlusion and the composite. So does one whose translation sets the last occupancy to {2,5} beneath the occlusion. The step holds only for translations that leave the last prediction a function of the earlier occupancies.

Why it matters: the fidelity of t1 and the stated runs hold on a reading of P's edits that the text states for S1 ("since setting the edited port would replace the whole component") but not for P, and against the defined meaning of "set". P's sensory field must also be ports assigned by a readout component that an occlusion replaces, or pi cannot carry the occlusion into S1's readout. The selection conclusion, "no member survives the extended history", is asserted on a ground that ignores translation.

Known: in part. Batch 3's script `b3d_episode_transports.py` states as modelling choices that an edit is "represented by its effect", an override of the continuity rule, and that P's sensory field is one component. The record calls the evidence a finite search. That the text's own word "set" gives the other reading, and the selection step, are new.

What a repair must do: state for P that its displacement and velocity edits after the first step change the continuity rule from that step on, that first-step edits change the initial-state component, and that the sensory field is a readout an occlusion replaces; state the limit on the population's translations under which no member survives. Determined, since it states the reading the batch checked.

### FC-15: serious

Text:

Draft line 843: "and \(c\) is not in the prior repertoire, then \(q\) represents \(c\) directed at \(P\) by (R), and (G) holds."

Draft line 843: "then, since the account is adequate on its contract and deployable, (EK) holds."

Draft line 584: "A complete critical episode contains a recognized difficulty, a target available before its criticism, a conjectural objection, and a content-sensitive response."

Case: take the hypotheses of the paragraph as stated and let c be used in no attempt to address the question (Attempt false), or let a recoded copy of c be in the prior repertoire (c itself is not). Then (G) fails, since (G) is Attempt and (New) and Build (draft line 576), and (New) excludes any c' related to c by recoding (draft line 561), while the hypothesis says only that c is not in the repertoire. Build also asks that the subhistory not be "a composition of content-preserving transfers" (draft line 553), which is not stated. For (EK) (draft lines 601 to 604), the paragraph states a recognized difficulty. It does not state the other three parts of a complete critical episode, whose judgment of difficulty it supplies because (EK) reads such an episode. Nor does it state the connection of (G) to the inquiry (draft line 584), Deploy's retained capability, the use task U, or the order of the states xi, xi' and e_c. An episode in which the repair came from a construction met by no conjectural objection satisfies every stated hypothesis and fails (EK).

Why it matters: Derivation 10 is the text's relative-consistency witness for the class (draft line 847), and its closing claims are conclusions from stated hypotheses. As worded, (G) and (EK) do not follow from them. The repair is to state hypotheses, not to change a definition, so the witness survives.

Known: in part. The missing use task is recorded (ruling 14 of batch 4). The letter o is recorded (ruling 13). Attempt, the recoding clause of (New), the non-relay conjunct of Build, the three parts of the critical episode, the retained capability and the order of states are new. Batch 4's sceptic called the paragraph's step "holds with a hypothesis the amended text states" (`batch_4/04_verdicts.md`, section 3) on the points it checked.

What a repair must do: state each missing conjunct as a hypothesis of the paragraph, or show it from the episode: that c is used to address the question, that no recoding of c is in the prior repertoire, that the subhistory is not a composition of content-preserving transfers, the three remaining parts of a complete critical episode and the connection of (G) to the inquiry, the use task and the retained capability, and the order of the states. Determined.

### FC-16: moderate

Text:

Draft line 252: "it anchors each active component \(m\) of \(F\) to \(\lambda(\lambda'(m))\), with exposed ports \(\partial\lambda(\lambda'(m))\)"

Draft line 878: "composing it before or after an arrow leaves the arrow's anchors and maps unchanged, since every port of the object lies in a component's footprint."

Case (`fc_category_identity.py`): object E with ports x, y and z, components k1 (x = y) and k2 (y = z), contract the baseline. Object F with components m1 (any y') and m2 (y' = z'). The arrow t' anchors m1 to {k1}, exposing {y}; this is exposure-complete, since x is shared with no other component. It anchors m2 to {k2}, exposing {y, z}. t' is faithful. t' after the identity on E anchors m1 to {k1} with exposed ports all the ports of k1, {x, y}, so it differs from t' in what phi_m1 is defined on. Every fidelity verdict is the same.

Why it matters: the category's left identity law holds only if two transports that differ only in exposed ports are one transport, which the text does not say. The tuple of draft line 244 carries the exposed ports as the domain of each phi_k. No fidelity verdict, and nothing the text claims about composition, depends on it.

Known: new. The record's searches covered anchors that expose all their ports (index, open after batch 3, point 5), where the law holds.

What a repair must do: either require arrows to expose every port of their anchors, or identify transports that differ only in exposing more ports of their anchors, or define the composite's exposed ports so that an identity factor adds none. The first two change what counts as an arrow or a transport and need a choice; the third is determined.

## 4. The points handed over to this check

1. **Roles where a comparison is missing.** No derivation or example claims an absent role. The shadow example of draft line 445 claims that s is downstream of h and of theta and is the output of the shadow relation, and that h and theta are not. The first follows from settings of h and theta that move s, and a setting of s that moves neither. "Not" follows because the second condition fails for h and theta (setting s does not move them, and setting h moves s), with no absence needed. The real-valued ports therefore do no harm. Related: FC-02 (absence is also unreachable where a port is exogenous) and FC-01.
2. **Roles of a port whose component assigns another port.** No claim of Parts II to VIII or of a derivation reads a role of such a port. Derivation 10's "as inputs and readouts are (Part II)" cites the description of assembly background (draft line 127), not the input role. The input role of such a port is established by draft line 133's first sentence; the answer recorded for R2.8 says the rule "does not reach the definition of an input", so that is as recorded. The second condition of downstream is where the text disagrees with itself (FC-01).
3. **The block witness.** The account of S1 in Derivation 10 has a witness that replaces no component assigning a queried port (a persistence component's rule change). The odd-order skew-symmetric account names its witnesses, and on the natural reading the removed constraint assigns no queried port. The two balances (FC-08) and the table of draft line 366 (FC-06) are the places where a verdict of "account" turns on unstated assignments. The shadow organization is called only faithful (draft line 445), which is right: under R2.9 a one-law organization has no witness.
4. **Violations inside the history.** Neither Derivation 4 nor Derivation 10 relies on the claim of draft line 323. Derivation 4 reads only the definition of surprise. Derivation 10's violation is at an occlusion outside H0. Neither states that the simulation organization has no component outside its active set and its background, and neither needs it.
5. **Claims over transports.** Draft lines 248, 356, 638, 712 and 714 say one thing: a non-mechanistic claim declares its class; a mechanistic claim ranges over the supplied class narrowed by any declared restriction; a missing class unsettles a verdict that depends on it. Derivation 3's claim is a schema whose instances declare a class (draft line 248). Derivation 5 says its representation declares class and interpretation (draft line 803). Derivation 10 declares the unrestricted class (draft line 837) and states its interpretation (draft line 843). Part XII (draft lines 634 to 638) speaks of an account that "attributes an algorithm or organization to a physical system". A representation claim takes Org_l(o) from the physical module (draft line 313) and attributes nothing, so no sentence places it on the mechanistic side.
6. **Derivation 10.** Re-derived in section 2. It holds on conditions the text does not state (FC-14) and on hypotheses the closing paragraph omits (FC-15); the reading of "the organization it targets" matters (FC-04). Known: the letter o, and deployability asserted without naming the use task. No sentence composes the episode's two transports or claims a model of a model for it.
7. **Composites of edits in Part II outside the role comparisons.** Neither the correspondences (draft line 158) nor the port-setting clause of the kind relation (draft line 165) reads what a composite sets as a function of its factors. Each reads every edit of the contract, a composite included, through that edit's own replacement set and relations, and draft line 121 fixes what any edit sets from what it replaces. So the text fixes it where it reads it. The one place where a composite's independence from its factors does harm is the inert description of Part X (FC-11).
8. **The category.** Closure, associativity and the two hand-argued steps hold (section 2). The left identity law holds only up to exposed ports (FC-16). Draft lines 31, 254, 398, 716 and 882 claim no more than Derivation 11 proves. Draft line 716 needs both transports faithful and the conditions of Derivation 11, and says so.
9. **Provenance.** Every case the lineage paragraph (draft line 610) names gets one provenance from the clauses. Constructed provenance is assigned only where a construction witness prepares the retained variant. A member's selection process that prepared the variant is not named, and the general rule of the paragraph gives the practice selected provenance at the lineage, so the case is covered. Attack D (draft lines 733 to 738) and Derivation 3 agree with the clauses. The learner sentence of draft line 266 gets its stated provenance from the ordered clauses only on a reading of "the environment" that the text does not state (FC-03).
10. **Populations and the two subjects of malfunction.** Derivation 3, its corollary and the lineage paragraph say nothing about when a population is fixed, and nothing in them conflicts with draft line 262. Draft lines 305, 636, 710 and 718 each name the subject of a verdict, and draft line 323 classifies a violation inside the history as a failure of tracking. No sentence gives one verdict for both subjects.
11. **Inert additions and Derivation 5.** The sufficient direction fails with a composite edit (FC-11). A partly exposed anchor does no harm: the condition equates the solution sets themselves, so their projections onto any exposed ports agree. Derivation 5's examples meet the condition as worded. The proof uses nothing the paragraph does not give, but its first example is not inert in a contract that holds a composite with the duplicated edit.
12. **Derivations 6 and 8 after batch 4.** Derivation 6 holds only on readings the order does not state (FC-12). The dependence order is well founded on those readings, and it names what each listed verdict depends on, Attempt and the predicates named in FC-12 excepted. Derivation 8 holds without the sentence of draft line 362 for the second and third judgments, because it transports the declared inputs with the claim.

## 5. Results stated in Parts II to VIII outside the derivations

| Result | Draft line | Holds, fails or could not decide | Reason |
|---|---|---|---|
| Kinds are an equivalence; a kind is an isomorphism class | 170 | holds | Identity, inverse and composed correspondences with value maps satisfy clauses 1 to 5. |
| A coarser contract identifies more components | 172 | holds | A correspondence of a smaller contract has fewer clauses to meet. |
| The roles of the shadow relation | 445 | holds | Settings of h and theta move s; a setting of s moves neither; the second condition fails for h and theta. |
| (F1) entails the anchor's signature where background makes no difference | 342 | holds | Derivation 1. |
| Grouping example: singletons and whole pass, a pair fails | 382 | holds | Checked by `fc_small_results.py`. |
| A table of observed answers fails (F1) | 366 | holds | No component's relation is replaced, while the anchor's is. |
| A table encoding every response is an account | 366 | holds only with a condition the text does not state | FC-06. |
| A reversed calculation fails (F2) under the production contract | 368 | holds | Setting h moves the target's s and not the calculation's. |
| Induced query has the right expectation where S has nothing outside its active set and background | 323 | holds | (F2) and the well-definedness of the induced reading. |
| Exact fidelity as a standard on a countable contract | 390 | holds | Singleton classes with positive weight and tolerance zero. |
| The detector that never fires meets any whole-contract standard | 390 | fails | FC-07: not at tolerance zero. |
| Graded composition and (FC) | 398, 400 | holds | Composition is pair by pair, and the pushed-forward class has the same total weight. |
| Finite monotone theorem | 427 | holds | Checked on all 166 upward-closed families over four commitments. |
| Block theorem | 429 | holds | Same check; it is blocker duality for a clutter. |
| Redundant routes, interference, infinitary support | 431 to 435 | holds | Direct from (S) and (B). |
| Hard-to-vary containment | 437 | holds | More jobs give a smaller intersection. |
| (I1) to (I4) | 449 | holds | Factorization through g; in the linear case, the kernel of the differences. |
| The two balances: readings identify b_B minus b_A, not x | 451 | holds | Kernel spanned by (1,-1,-1); checked on a grid. |
| The two balances are an account | 451 | could not decide | FC-08: turns on unstated assignments and contract. |
| (O1) and the 23 tokens | 457 | holds | An invariant is constant on reachable classes; 23 mod 3 is not 0. |
| Odd skew-symmetric matrices are singular; the witnesses | 467 | holds | det A = (-1)^n det A; checked on random cases. |
| The Leibniz expansion is an account | 467 | holds | On the natural reading of its components; its witnesses replace no queried port. |
| Functional transport | 477 | holds only with a condition the text does not state | FC-09: S and T must be actions. |
| (T1) makes a bisimulation | 488 | holds | With "into" for "onto" (FC-10). |
| Composition of relations preserves both directions | 488 | holds | Standard. |
| (T2) and its time-indexed form | 493, 496 | holds | Induction on the one-step inequality; checked numerically. |
| Composite of faithful transports is faithful | 252, 254 | holds | Derivation 11. |
| Recoding preserves content, not tractability | 500 | holds | A statement of what Derivation 8 covers. |

## 6. What this reading did not cover

- Parts 0, I and IX to XV, except where a clause of the core or a derivation reads them (Deploy, Build, (New), (G), (P), (EK), Result, ProducesVia, the complete critical episode, the declared inputs, the dependence order and the lineage paragraph). The second reader takes them.
- The difference file beyond the amendments that wrote the clauses at issue, and the batches' amendment and verdict files beyond the passages named in section 1.
- A full search of the fidelity of t1 and r in Derivation 10: I argued it by the copy construction on the reading of FC-14. Batch 3's search covers 1,464 pairs for each transport.
- Whether S0 of Derivation 10 can satisfy (F1) on H0 at all: the text does not specify its components.
- A machine search of Derivation 11 over organizations with partly exposed anchors beyond the one identity case.
- Measurability of the sets in (FS) and (FC) on an uncountable contract (recorded as open by batch 3).
- The kernel and the tests, which this check was told not to run.
