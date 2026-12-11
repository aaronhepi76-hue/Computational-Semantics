---
title: "CFS revision, batch 2 (the account): the sceptic's verdicts on the amendments"
created: 2026-12-11
status: draft
method: "LLM-assisted. One fresh research agent built the candidate draft from the amendments, tried to find a counterexample to every derivation and attack the batch touches, checked every changed clause against the unchanged text, and checked that each amendment does what its finding and the recorded answer say and no more. An amendment the sceptic could not confirm does not stand. It did not run the kernel, the harness or the test suite, did not re-run batch 1's long script, did not re-read Parts IX to XIII clause by clause, and its own scripts check single cases or small finite universes, so they are evidence and not proofs. No second sceptic checked a verdict, except in the re-check that the last section records if there was a repair round. The repository owner has not reviewed it. After one repair round a second sceptic re-checked the faulted amendments once; section 9 records the result."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
amendments: "semantics/spec/05_revision/batch_2/03_amendments.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 2 (the account): the sceptic's verdicts on the amendments

This file judges the thirty amendments 2.01 to 2.30 of batch 2 and the drafter's account of the derivations and attacks they touch; nothing in it is approved.

Terms. "The later text" is `semantics/claude_fable_semantics_later_text.md`. "The draft" is the candidate draft I built myself, `.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate_sceptic/cfs_revision_draft.md` (72 amendments applied, 870 lines in, 873 lines out); every amendment of batch 2 is a replacement, so its line numbers are those of the draft batch 1 left. "The drafter" is the agent that wrote `03_amendments.md`; "the analysis" is `01_analysis.md`. A paragraph no amendment has changed is cited by its later-text line, and a changed or inserted one by its draft line. "Faithful" means (F1) and (F2) at the pair. "Pure" means an edit that replaces only the components that assign the ports it sets. My scripts are in `semantics/spec/05_revision/batch_2/scripts/sceptic/`.

## 1. What was checked and what was not

Checked. I built the candidate draft with the command of the brief; the build succeeded and wrote its difference file and line map. I read the draft from Part 0 to the end of Part XVI, every amendment of `03_amendments.md` word for word against its old text, the analysis and its recorded questions, the code-runs file in outline, the findings of the batch in reports 01, 02 and 04 of audit 12 with the verdicts on A-03 and D-04, section 10 of batch 1's verdicts, sections 3, 7 and 8 of the design, and the ledger's table of questions R1.1 to R2.10. I re-ran the drafter's four scripts (all exit 0) and wrote four of my own, each of which exits 0:

- `sk_b2_two_port_component.py` (claims T1 to T4): a component that assigns two ports, under amendment 2.03 and draft line 150.
- `sk_b2_expectation_outside_gamma.py` (claims E1 to E4): a faithful transport with an induced query and a wrong expectation, against the new sentence of draft line 323.
- `sk_b2_block_witness_one_law.py` (claims W1 to W5): the block witness of amendment 2.19 on a one-law account whose input is assembly background, and on Derivation 10.
- `sk_b2_completion_readings.py` (claims M1 to M4): the missing scope under draft lines 219, 712 and 714, and an undeclared map class under draft line 248.

Each is a stated counterexample or a hand-sized exhaustive case, and runs in well under a second.

Not checked. I ran no kernel, harness or test code and not batch 1's long script. I did not check Parts IX to XIII clause by clause for every use of violation, representation or declared inputs; I searched them for the notions the amendments change. I did not check what a relabelling is (D-15), any relational criterion for restatement, or whether every query of Parts VIII to XIII has the reading-and-operation form.

## 2. Verdicts on the amendments

| Amendment | Verdict | Reason in one sentence |
|---|---|---|
| 2.01 | stands | It states the recorded answer to R2.8 and defines the word the role clauses and the block witness read. |
| 2.02 | stands | It confines the input edit to the assigning component, as the determined repair W2.5 says. |
| 2.03 | stands with correction | It goes beyond R2.8 by applying the rule to the input definition, and on draft line 150 it makes a port of a two-port component settled as not downstream, where the option as the analysis describes it gives unknown. |
| 2.04 | stands | It requires the masking composite to set and replace exactly what its two edits do, which closes the batch-1 cases K1 and K2. |
| 2.05 | stands | The same requirement for the composites of the condition for an absent dependence. |
| 2.06 | stands | It reads the observation edit in the contract and confines it to the reporting component, as W2.5 says. |
| 2.07 | stands | It makes a missing input unsettle an assessment exactly when its verdict depends on it. |
| 2.08 | stands | It defines a missing scope as unsupplied admitted changes and makes a silent exclusion fail non-vacuity, as R2.5 option A says; the conflict that reopens A-03 comes from amendment 2.26. |
| 2.09 | stands | It carries out R2.6 option A: the account is assessed at its stated scope and the appropriateness of the restriction is a separate, uncertified claim. |
| 2.10 | stands | Removing the restriction of the translation to the stated scope only makes the example of later line 382 well defined. |
| 2.11 | stands with correction | It carries out W2.3, but under the completion rule every true representation claim without a declared class becomes unsettled, which breaks the closing claim of Derivation 10 until that derivation declares its class. |
| 2.12 | stands | It requires the declared interpretation to agree with the transport's translation on the carrier contract, as R2.4 option B says. |
| 2.13 | stands | It writes that agreement into (R) as a conjunct. |
| 2.14 | stands | It defines a violation as a wrong expectation against the query of which the system's is the induced one, as R2.3 option A says. |
| 2.15 | does not stand | Its new sentence that a faithful transport with an induced query has the right expectation is false when the simulation organization has a component outside its active set and background, so a violation inside the history is not shown to be a failure of tracking. |
| 2.16 | stands | It reads the induced query through the map projected onto the assembled organization and confines the in-scope restriction to it, as W2.1 says. |
| 2.17 | stands | It states the reading-and-operation form of R2.2 option B, pair by pair. |
| 2.18 | stands | It reads the held-fixed query through the projected map. |
| 2.19 | stands with correction | It carries out R2.9 option A, but Derivation 10's closing claim then turns on data the derivation does not state, and the batch must state it. |
| 2.20 | stands with correction | It narrows draft line 362 as R2.10 option B says, but draft line 330 still says that each of the five conditions is a condition on supplied relations. |
| 2.21 | stands | It makes the standard decided class by class and the failing uncovered pairs reported, as R2.7 option A says. |
| 2.22 | stands | It carries the completion rule into Part VI, one joint completion for all candidates. |
| 2.23 | stands | It lists the map class of a claim ranging over transports among the declared inputs. |
| 2.24 | stands | It lists the interpretation of a representation claim among the declared inputs. |
| 2.25 | stands | It makes the reason for a restriction an input of the separate claim of appropriateness. |
| 2.26 | stands with correction | Its definition of a missing input makes an unstated scope a missing input whenever the admitted changes are supplied, which contradicts draft line 219 and reopens finding A-03. |
| 2.27 | stands | Derivation 4's claim now speaks of the declared contract; the claim follows. |
| 2.28 | stands | The proof reads surprise on the declared contract and is sound. |
| 2.29 | stands | The consequence speaks of a change of the declared contract outside the history. |
| 2.30 | stands | Derivation 10 declares the selected transport's contract, with the occlusions, and its query. |

### 2.01: stands

Checked: the new sentence of draft line 111 against R2.8 option A, every use of assigning in the draft (draft lines 121, 133, 135 to 150, 354), the organization tuple at later line 109, the kind relation (later lines 160 to 170) and Derivations 1, 8 and 10.
Reason: The sentence says what option A says and no more. The tuple displayed at later line 109 does not list the assignment, though the new sentence calls it part of the organization's data; a reader can take it as part of the components' data, and no condition reads the tuple's entries one by one, so I do not fault it. A port with no assigning component cannot be set under draft line 121; that is what at most one gives.

### 2.02: stands

Checked: draft line 133 against W2.5 and the drafter's claim I1.
Reason: An edit that sets the port and also replaces another component no longer makes the port an input. The input role still reads the admitted edits A and not the contract; W2.5 does not cover that, and it is listed in section 4 as a sibling left open.

### 2.03: stands with correction

Checked: the added sentence of draft line 133 against R2.8 option A as the ledger and the analysis state it, every role clause it reaches, and draft line 150; my script `sk_b2_two_port_component.py`.
Draft line 133: "is read by a role, in this definition or in a comparison below, only when it sets every port assigned by each component it replaces."
Draft line 150: "the condition fails where \(C\) has no such pair or one of its parts fails"
Reason: Two faults. First, the recorded answer speaks of role comparisons only, and the analysis's option A says the same; the words "in this definition" extend the rule to the input role, so that no port of a component that assigns another port is ever an input. That changes what the theory claims about inputs without a recorded answer. Second, the analysis describes the cost of option A as roles that are unknown where one component assigns several ports. On the draft's words the result is different for the second condition of downstream: the edit that sets w alone is not read, so C has no part, and the condition fails, settled. Claim T1: with w and x assigned by one component whose relation is w equal to u and x equal to 0, w is settled as not downstream of u; claim T3: an intervention on w alone that keeps x's assignment leaves u as it was, so the settled verdict is wrong rather than unknown. Every port of such a component is also settled as no output. The drafter's section 9, point 1, says these roles are unknown; they are not, and its option A (letting an edit set two ports of one component) would not restore them, because the role conditions ask for an edit that sets u alone or w alone (claim T4).
What a correct amendment must do: drop "in this definition or" (or put the input case to the owner as a question), and say that a condition whose only candidate edits in C are left unread by this rule is unknown rather than failed, for example by adding to the sentence: "where the only edits of \(C\) that a condition would read are left unread by this rule, the condition is unknown". The section 9 point must be restated: under R2.8 option A no role of a port whose assigning component assigns another port can be established, whatever the contract holds.

### 2.04: stands

Checked: draft line 140 against W2.4, the batch-1 cases K1 and K2, and the drafter's claims K1 and K2.
Reason: A composite that also sets w, or that drops the setting of u, is no longer read; with 2.03 the components a_u and a_m replace are disjoint, so exactly the components they replace is well defined. Replaces exactly adds nothing to pure and sets exactly, but it is harmless.

### 2.05: stands

Checked: draft line 144 against W2.4 and the drafter's claim K2.
Reason: The holding composites must now set exactly the holding ports and u, to their target sets, so the case of a composite equal to the holding edit is not read.

### 2.06: stands

Checked: draft line 148 against W2.5, draft line 135 (both pairs of a comparison in C) and the drafter's claims O1 and O2.
Reason: The edit is now one of C and replaces only the reporting component. The component reporting v is the later text's own phrase turned into a definite description; with 2.01 it can only be the component that assigns v, and the words the component that assigns v would say so plainly. I do not fault it.

### 2.07: stands

Checked: the first sentence of draft line 219 against R2.1 option A and the case of finding A-08 (an unstated target relation and a model admitting a value no target value maps to).
Reason: Under every completion (F2) fails, so the assessment is settled as failing and not unsettled, as the option says.

### 2.08: stands

Checked: draft line 219 against R2.5 option A and the case of finding A-03, and against later lines 65, 356 and 372.
Draft line 219: "A scope is missing when the target's admitted changes have not been supplied"
Reason: The amendment says what option A says. The overlap A-03 named is removed in this paragraph; it is reopened by amendment 2.26, which is faulted below.

### 2.09: stands

Checked: draft line 219 against R2.6 option A, draft line 712 as amendment 2.25 leaves it, and draft line 362.
Reason: The missing reason neither fails nor unsettles the account, and the appropriateness claim is separate and never certified. The rewording of the last sentence (of a broader question; no missing input chosen from the desired answer) is the reading the analysis gives as the cost of option A, made explicit; it changes no verdict.

### 2.10: stands

Checked: draft line 246 against W2.1 and finding A-06, every use of the translation in Parts IV, V, VIII and Derivation 11, and Part 0's scope conditions (draft line 31).
Reason: The maps are already total, since each port is computed by a map from ports of D; the deleted words could only be read as confining the maps, which would leave the example of later line 382 undefined. The scope conditions of Derivation 11 are its contract inclusion, which the amendment does not touch. The change is wording.

### 2.11: stands with correction

Checked: draft line 248 against W2.3 and finding B-12 as corrected, draft lines 712 and 714, later line 356, and every claim in the draft that ranges over transports; my claim M4.
Draft line 248: "an undeclared class is a missing input wherever the verdict depends on it (Part XIV)"
Reason: The amendment does what W2.3 says. Read with the completion rule of draft line 714, a true representation claim that declares no class is unsettled, since a class that excludes the produced transport's maps is a consistent completion (M4). Deployment (Part X) requires a representation by (R), and Derivation 10 concludes that (EK) holds without declaring any class.
Later text line 842: "since the account is adequate on its contract and deployable, (EK) holds."
On the amended text that conclusion is unsettled, not derived. The drafter checked Derivation 3 and not Derivation 10.
What a correct amendment must do: keep 2.11, and add to the batch a declaration of the map class for the transports of Derivation 10 (the unrestricted class is enough), in the paragraph of later line 842 or in the one amendment 2.30 already changes; and state in section 9 that every representation claim in the text that declares no class is unsettled where it was true.

### 2.12: stands

Checked: draft line 299 against R2.4 option B, tracking at later line 288 and the uses of (R) at later lines 303 to 313.
Reason: The agreement is required, and a mismatched claim fails for its transport. The words the transport it names are loose, since (R) names its transport only through Prod; the transport \(o\)'s provenance produced would be exact. A wording nit, not a fault.

### 2.13: stands

Checked: draft line 301; the conjunct is bound by the existential over t.
Reason: It is the agreement of 2.12, written into (R).

### 2.14: stands

Checked: draft line 320 against R2.3 option A, later lines 236, 317, 319 and 325, and Derivation 10.
Reason: A violation is a wrong expectation at an occurring pair of the declared contract, and later line 317 already places the pair in that contract. Two consequences the analysis did not state are in section 5: a violation is undefined where the system's query is not the query induced through t, and the expectation is read on S as a whole while fidelity is read on its assembled active organization.

### 2.15: does not stand

Checked: draft line 323 against R2.3 option A and finding B-14, later lines 288, 305 and 319, draft lines 320 and 330; my script `sk_b2_expectation_outside_gamma.py`.
Draft line 323: "A transport faithful at a pair, with its query induced through it, has the right expectation there (Part V)"
Reason: It writes a false inference into the text. The expectation is read on the whole simulation organization (later line 319), while fidelity and the induced query are read on the assembled active organization, and draft line 330 lets a part outside the active set and both background sets be wrong. Claim E2: D has one free port u; S has an active free component k and a second component fixing w at 0 that is neither active nor background; the identity transport meets (F1) and (F2) at the one pair of the history and the query is induced, yet the expectation is {0} against the target's {0,1}. The transport is faithful there, so tracking does not fail for want of its fidelity, and the violation is neither shown to be a failure of tracking nor designed error or malfunction. The recorded answer says the claim follows once the pairs of the history are coupled pairs; it follows only with a further condition. The drafter's script V1 reads the expectation on the assembled model only, which is stricter than the words.
What a correct amendment must do: keep the statement that the pairs of H are coupled pairs in \(C_t\), and either limit the inference to the case it covers, for example "A transport faithful at a pair, with its query induced through it, has the right expectation there when \(S\) has no component outside its active set and its background (Part V)", or read the expectation on the assembled active organization of S at later line 319; the second changes the definition of expectation and is a question for the owner.

### 2.16: stands

Checked: draft line 348 against W2.1, carried item 1, (F2) at draft line 340 and the example at later line 382.
Reason: The induced query reads through the projected map, as (F2) does, and the in-scope restriction is said to govern it alone.

### 2.17: stands

Checked: draft line 348 against R2.2 option B; the Part VII examples (later lines 445 to 471), later lines 191, 201 and 374.
Reason: The reading-and-operation form, the pair-by-pair condition and the exclusion of queries that read component structure are all in option B as the analysis describes it. The notation \(\nu_p[\operatorname{Sol}_D(a,b)]\) does not show the pair a reading may read; a nit.

### 2.18: stands

Checked: draft line 352.
Reason: It reads the held-fixed query through the projected map, as 2.16 defines it.

### 2.19: stands with correction

Checked: draft line 354 against R2.9 option A and N2-01; Attack A (later line 727), later line 370, draft line 127, Derivation 10 (draft line 841, later line 842); my script `sk_b2_block_witness_one_law.py`.
Draft line 354: "and that replaces no component assigning a port the query reads"
Reason: The amendment carries out the recorded answer, and "p because p" now fails the block witness (W2). Two consequences follow that neither the analysis nor the drafter states. First, a genuine account whose only active commitment is the law that assigns the answer, with its input component declared as assembly background, as draft line 127 allows, has no witness and fails non-circular dependence (W1); with the input component active instead, it passes (W4). The drafter's sentence that a component that genuinely does work under change keeps a witness is true only of the second arrangement; its script `b2d_block_witness_amended.py` makes every component active. Second, in Derivation 10 the active commitments of \(S_1\) are its persistence components, and setting a position or velocity replaces a whole persistence component (draft line 841), so they assign the position ports.
Draft line 841: "separate components for their contingent initial states, which \(S_1\) declares as assembly background, as inputs are (Part II)"
If \(S_1\)'s query reads those position ports, no block of its active set is a witness and the account, and with it (EK) at later line 842, fails; if the query reads occupancy ports assigned by a readout component of assembly background, a witness remains (W5). The derivation does not say which.
What a correct amendment must do: keep 2.19, and add to Derivation 10 what \(S_1\)'s query reads and which component assigns it (for example, occupancy ports assigned by a readout component of assembly background), so that the closing claim is derivable; and report the first consequence to the owner under R2.9.

### 2.20: stands with correction

Checked: draft line 362 against R2.10 option B and D-04 as corrected; every other sentence that calls the conditions relational; Derivations 6 and 8.
Draft line 330: "each a condition on supplied relations under the changes in \(C\)"
Reason: The recorded answer narrows the claim that every condition is relational. Draft line 362 is narrowed, but draft line 330 (batch 1's paragraph, which keeps the later text's words here) still says that each of the five conditions is such a condition, so the two lines now conflict; the answer covers both. The added clause that recoded candidates receive the same judgment states, as a fact, the invariance of a judgment the semantics says it does not supply; it is the content of None inspects a label applied to the judgment, which the later text already claimed of every conjunct, so I do not count it as a new claim, but it should be phrased as a requirement.
What a correct amendment must do: amend draft line 330 in the same way, for example "each, except structural non-restatement within non-circular dependence, a condition on supplied relations under the changes in \(C\)"; and phrase the last clause of draft line 362 as a requirement on the judgment, for example "a judgment that tells apart candidates differing only by a structure-preserving recoding inspects a label and is not this judgment".

### 2.21: stands

Checked: draft line 396 against R2.7 option A, (FS) at later line 388 and (FC).
Reason: The verdict is class by class, each failing uncovered pair is reported, and the claim is never cited as covering it.

### 2.22: stands

Checked: draft line 413 against R2.1 option A, (S), (B), (D) and the two theorems; the drafter's claims C2 and C6.
Reason: One joint completion for all candidates is what joint means in the option, and the theorems are applied under each completion where their assumptions hold.

### 2.23: stands

Checked: draft line 712.
Reason: It lists the class of any claim ranging over transports beside that of a mechanistic claim, as W2.3 says.

### 2.24: stands

Checked: draft line 712.
Reason: It lists the interpretation of a representation claim, as R2.4 option B says.

### 2.25: stands

Checked: draft line 712 against R2.6 option A.
Reason: The reason for a restriction is now an input of the separate claim, read by no condition of an account. The entry the scope of a contract stays, which 2.26 then reads; the fault is placed on 2.26.

### 2.26: stands with correction

Checked: draft line 714 against R2.1 option A, draft line 219, draft line 712 and later line 716; my script `sk_b2_completion_readings.py`.
Draft line 714: "An input is missing when it is one of these or of the inputs above and has not been stated"
Draft line 712: "the scope of a contract (Part III), and, for the separate claim"
Reason: The scope of a contract is one of the inputs above. Where the admitted changes are supplied and the claim states no scope, draft line 219 makes the omission a silent exclusion and the account fails non-vacuity (M1), while draft line 714 makes the unstated scope a missing input, one completion of which states the exclusion and lets the account hold, so the account is unsettled (M2). The two lines give two verdicts on the case of finding A-03 (M3), which R2.5 option A was recorded to settle. The drafter's claim C3 encodes draft line 219 alone.
What a correct amendment must do: say in draft line 714 that the scope is missing only as Part III says, for example by writing "has not been stated (the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III)", or say in draft line 219 that a claim stating no exclusion has stated its scope when the admitted changes are supplied.

### 2.27: stands

Checked: draft line 793 against W2.2 and B-08; draft lines 320 and 323.
Reason: Surprise needs an occurring pair of \(C_t\) outside H, so H leaves out a pair of \(C_t\); with H inside \(C_t\) it is strictly smaller, and \(C_t\) is a declared subset of the admitted changes. The conditional where \(H\subseteq C_t\) is idle once draft line 323 puts H in \(C_t\); a nit.

### 2.28: stands

Checked: draft line 795.
Reason: Each step reads only the definition of surprise and the contract being a declared subset of the admitted changes.

### 2.29: stands

Checked: draft line 797.
Reason: A change outside the declared contract cannot surprise, and the consequence now says so.

### 2.30: stands

Checked: draft line 837 against W2.2; later lines 835 to 840; the drafter's claim D10.
Reason: The contract of \(t_0\) is declared with the occlusions, the history lies in it without them, and the query is said to be read through \(t_0\). With the occupancy read as the sensory field (an occluded cell empty), the reading is a function of the image under a map onto occupancy, so the query is induced and the re-emergence is a violation outside the history. The drafter's D10 stipulates the expectation {5} and does not compute an induced query; the step is mine.

## 3. Derivations and attacks

| Derivation or attack | The drafter's status | Result | Counterexample or reason | Script |
|---|---|---|---|---|
| Derivation 4 | holds as stated | confirmed | A pair of \(C_t\) outside H is what surprise needs, and \(C_t\) is a declared part of the admitted changes; the proof reads no other clause. | drafter's D4 |
| Derivation 10 (declared contract, roles, surprise) | holds as stated | confirmed | The occlusion pair is in \(C_{t_0}\) and outside \(H_0\); with the occupancy read as the sensory field the query is induced and the expectation {5} is wrong at the last step; no role verdict is read. | drafter's D10, with the step of section 2.30 |
| Derivation 10 (closing claim that (G), (P) and (EK) hold) | not assessed (the drafter says no claim turns on assignment) | could not decide | (EK) needs Account of \(S_1\) and a representation by (R). Under 2.19 the account fails if its query reads the position ports its persistence components assign (W5); under 2.11 the representation is unsettled while no map class is declared (M4). | `sk_b2_block_witness_one_law.py` W5; `sk_b2_completion_readings.py` M4 |
| Attack A | holds as stated | confirmed | "p because p" and an answer that moves only when overwritten have no witness (W2); the drafter's side remark that genuine work keeps a witness fails for a one-law account with background input (W1), which bears on necessity, not sufficiency. | `sk_b2_block_witness_one_law.py`; drafter's BW1 to BW4 |
| Part VII examples read through the map | holds as stated | confirmed | Invertibility with none-is, the feature with collection on the fibre, and existence of a joining path all have the reading-and-operation form. | drafter's Q1, Q2 |
| Derivation 2 (agreement part) | holds as stated | confirmed | (A) for both candidates gives equal answer profiles; the form of the query is a precondition of (A). | none |
| Derivation 3 | holds as stated | confirmed | It ranges over a declared population whose members are given, so no map class changes its conclusion; draft line 248 names it as a claim that declares its class, which it does not, but its verdict does not depend on one. | none |
| Derivation 6 | could not be made to hold | confirmed | The restatement judgment is neither defined from the primitives nor a declared input; the same is true of the sentences listed in section 7. | none |
| Derivation 8 | holds with a hypothesis the amended text states | confirmed | The hypothesis is the invariance clause of draft line 362, which should be phrased as a requirement (section 2.20). | none |
| Derivation 11 | holds as stated | confirmed | It uses (F1) and (F2) only, and the translation is total. | none |
| Part VI theorems | holds with a hypothesis the amended text states | confirmed | Under each joint completion with upward closure and finiteness the proofs are unchanged. | drafter's C2, C6 |
| (FS) and (FC) | holds as stated | confirmed | Class by class; the uncovered pairs are reported. | drafter's C5 |
| Roles of Part II | holds as stated | refuted | With w and x assigned by one component and w equal to u, w is settled as not downstream of u, while an intervention on w alone shows it is (T1 to T3); the drafter's search S1 checks dependence only, not the second condition. | `sk_b2_two_port_component.py` |
| Non-vacuity, missing scope and stated exclusion | holds as stated | refuted | The case of A-03 fails non-vacuity on draft line 219 and is unsettled on draft line 714 (M1 to M3). | `sk_b2_completion_readings.py` |
| Part IV: a violation inside the history is designed error or malfunction (draft line 323) | holds (under Derivation 4) | refuted | A faithful transport with an induced query has a wrong expectation when S has a component outside its active set and background (E2). | `sk_b2_expectation_outside_gamma.py` |
| Derivation 1 | holds as stated | confirmed | It reads port-setting edits, which assignment leaves where draft line 121 puts them. | none |

The drafter's scripts encode the amended words with these departures. `b2d_block_witness_amended.py` makes every component active, which leaves out an input declared as background (my W1). `b2d_roles_amended.py` checks the dependence of w on u, not the second condition or output, which leaves out T1. `b2d_query_violation_amended.py` reads the expectation on the assembled model (V1) and stipulates S_0's expectation (D10). `b2d_completion_amended.py` reads the missing scope by draft line 219 alone (C3).

## 4. Conflicts with the unchanged text

- Draft line 330 against draft line 362 (amendment 2.20): one says each condition is relational, the other excepts structural non-restatement. Created by the amendment; the recorded answer covers both lines.
- Draft line 714 against draft line 219 (amendment 2.26): an unstated scope with the admitted changes supplied is a missing input on one and a silent exclusion on the other.
- Draft line 323 against later line 319 and draft line 330 (amendment 2.15): the new inference reads the expectation as if on the assembled active organization, which line 319 does not.
- Draft line 133 against draft line 150 (amendment 2.03): edits left unread by the new rule leave the second condition failed, not unknown.
- Later line 842 against draft lines 248 and 354 (amendments 2.11 and 2.19): the closing claim of Derivation 10 is not derivable until the derivation declares its map class and says what its query reads.
- Pre-existing, not a fault of this batch: Part XII (later line 638) has the physical module supply the admissible map class, while draft line 248 has the claim declare it; the later text already had this tension at its line 712.

### Sibling clauses left open

- The input role (draft line 133) still reads the admitted edits A, while every comparison and now the observation read the contract C. W2.5 covers only what the input edit replaces.
- What a composite edit sets and replaces is fixed only for the composites read by role comparisons (draft lines 140 and 144). Correspondences (draft line 158), the port-setting clause of the kind relation (later line 165), the corollary of Derivation 3 and the compositions in Derivation 10 (draft line 837) read composites with nothing said of them.
- Roles have two indeterminate verdicts, unknown (draft lines 144 and 150) and unsettled (draft line 714), and no sentence says how a role unknown under one completion and settled under another is reported.
- The dependence order (draft line 718) does not list the map class for (R) or the restatement judgment for (E).

## 5. Changes in what the theory claims without a decision

- Amendment 2.03 makes no port of a component that assigns another port an input. R2.8 speaks of role comparisons only.
- Amendment 2.03, with draft line 150, settles the second condition of downstream as failed, not unknown, for such ports. The recorded option, as the analysis describes it, gives unknown.
- Amendment 2.15 asserts an inference that does not hold without a further condition (section 2.15).

### Answers left to the recommendation

- R2.1. The text of later line 712 makes the scope of a contract a declared input in its own right, and the completion rule then reaches it (section 2.26). Under the same rule and W2.3, every true claim that ranges over transports and declares no class is unsettled, which is broader than the analysis states (M4).
Later text line 712: "the scope of a contract and what makes a restriction appropriate (Part III);"
- R2.2. Later line 191 makes a query an operation on the target, its solutions and its component structure; option B leaves every query on component structure without an account. The analysis states this cost; the owner's own definition at line 191 is evidence that such queries were meant to be asked.
- R2.3. Two consequences not stated: a violation, and so surprise, is undefined wherever the system's query is not the query induced through its transport, so a selected transport whose map merges states the query distinguishes can never be surprised; and the expectation is read on S as a whole, so the claim about violations inside the history needs a further condition (E2).
- R2.4. With the conjunct of 2.13 the interpretation carries no information beyond the transport's translation; option B differs from option A only by listing it as an input and by failing a mismatched claim. Nothing found against the recommendation.
- R2.5. The analysis says the recommendation would be shown wrong by an owner's statement that a scope is a declared input in its own right. Later line 712, quoted above under R2.1, lists the scope of a contract as a declared input; that is evidence of the kind the analysis names, and the analysis does not weigh it.
- R2.6. Once a reason is supplied, the appropriateness claim gets no verdict from the semantics (it is never certified), so unsettled until a reason is supplied names no state that follows.
- R2.7. A standard may be met while every pair of the uncovered region fails. The analysis states this; nothing further found.
- R2.8. Under option A no role of a port whose assigning component assigns another port can be established, whatever the contract holds (T1, T4); Derivation 10's initial-state components, which assign position and velocity together (draft line 835), and its persistence components (draft line 841) are such components. The analysis says these roles are unknown unless the contract holds edits setting all the ports; the role conditions ask for edits that set one port alone, so no contract helps.
- R2.9. A one-law account whose input is declared as assembly background fails non-circular dependence, and passes if the same input is declared active (W1, W4); the verdict turns on that declaration. The bell beside the tide also fails the witness under option A when the bell does not move the tide's answer, so among the text's own examples the structural judgment of R2.10 decides no case the witness leaves open. Derivation 10's closing claim depends on unstated data (W5).
- R2.10. Besides Derivation 6, the sentences of later line 53 and later line 710 that everything else is derived, and the dependence order, now exclude a conjunct of (E); and where no judgment has been made, (E) has no verdict, since the judgment is not a declared input and the completion rule does not reach it.

## 6. The table of outcomes

Every finding of the batch (A-03, A-05, A-06, A-08, B-06, B-07, B-08, B-12, B-14, D-01, D-02, D-04, D-09, D-11, D-15) and the four new ones (N2-01 to N2-04) appear exactly once. Outcomes that are not right as the table gives them:

- A-03 is not closed while amendment 2.26 stands as drafted (section 2.26).
- B-14 is not closed while amendment 2.15 does not stand.
- N2-03 is amended only in part: amendment 2.03 needs the correction of section 2.03.
- D-04 is amended only in part until draft line 330 is narrowed (section 2.20).
- B-12 is amended, with the consequence for Derivation 10 not yet carried (section 2.11).

The reasons given for D-01 (does not stand), D-02 (does not stand), D-09 and D-15 (harness follow-up) hold.

## 7. The sentences that restate the batch

Missed by the drafter:

- Draft line 330 says each of the five conditions is relational (section 2.20).
- Later line 53 says that everything else is derived, in the order Part XIV states, and later line 710 begins with the same claim and derives Account from fidelity under change; under R2.10 option B one conjunct is a judgment. These sit in Part 0 and Part XIV, which batch 4 also re-checks, but they restate what amendment 2.20 changes.
- Draft line 718 lists what (R) and (E) depend on without the map class of 2.11 or the judgment of 2.20.

Checked and found to agree: Grievance 4 (later line 65), Attack A (later line 727), later lines 47, 716 and 453, the declared inputs at draft line 712 as amended, and Part VI at draft line 413.

On section 9 of the amendments file: point 1 misstates the consequence (the roles are not unknown but in part settled as failing, and its option A would not restore them; section 2.03); points 2 and 3 are rightly sent back. Missing from it: the scope conflict of 2.26; the map-class consequence for every representation claim and for Derivation 10; the one-law consequence of R2.9 and Derivation 10's closing claim; the false inference of 2.15; and the input case of 2.03.

## 8. What this check did not cover

- No proof was checked mechanically; my scripts encode single counterexamples or hand-sized cases.
- Kernel, harness and test-suite behaviour were not checked; batch 1's long script was not run.
- Parts IX to XIII were searched, not read clause by clause, for the notions the batch changes.
- Whether every query of Parts VIII to XIII has the reading-and-operation form, what a relabelling is, and any relational criterion for restatement were not examined.
- Derivation 10's sense of the target and of the coupling, against draft line 323, was not settled; my confirmation of its surprise rests on reading the occupancy as the sensory field.

## 9. Re-check after the repair round

A second sceptic, LLM-assisted, did this re-check once, after the repair round recorded in section 11 of `03_amendments.md`. In this section "the draft" means the candidate draft I built with the brief's command, `.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate_recheck/cfs_revision_draft.md` (76 amendments applied, 870 lines in, 873 lines out). Every amendment of batch 2 is still a replacement, so its line numbers match those above. "The rulings" are the ten rulings recorded with the batch on the choices the first sceptic left open. A paragraph that no amendment has changed is cited by its later-text line. I compared the two candidate drafts line by line: the repair round changed only draft lines 133, 323, 330, 362, 714, 718, 837 and 841. I re-ran the repair round's four scripts (`b2r_roles_repaired.py` takes about seventy seconds; the others take a second or less). All four exit 0. I read each one against the words it says it encodes. I wrote one script of my own, `scripts/sceptic/sk_b2r_recheck.py`, with claims R1, S1, E1, I1, D1 and W1. It runs in under a second and exits 0. Its cases are hand-sized or small exhaustive universes, so it gives evidence and not proofs.

| Item | First verdict | After the repair | Reason in one sentence |
|---|---|---|---|
| Amendment 2.03 | stands with correction | repaired | The input case is gone, the first sceptic's case T1 is now unknown rather than failed, and a port whose component assigns no other port is judged as before. |
| Amendment 2.11 | stands with correction | repaired | Its text is unchanged as ruling 3 says, Derivation 10 now declares the unrestricted class, and section 9 of the amendments file lists the other claims that declare no class. |
| Amendment 2.15 | does not stand | repaired | The inference and the claim about designed error or malfunction now hold only where they are true, the claim that such a violation is not surprise stays unconditional, and R2.11 is a fair new question. |
| Amendment 2.19 | stands with correction | repaired | The new amendment 2.33 says what the query of S_1 reads and which component assigns it, so the changed rule of a persistence component is a block witness. |
| Amendment 2.20 | stands with correction | repaired | Draft line 330 is narrowed in the same way by the new amendment 2.31, and the last clause of draft line 362 is now a requirement on the judgment. |
| Amendment 2.26 | stands with correction | repaired | The scope is now missing only when the admitted changes have not been supplied, so the case of finding A-03 gets one verdict, failure of non-vacuity. |
| Derivation 10, closing claim | could not decide | still fails | The map class and the query are now stated, but (R) also depends on a declared interpretation (amendments 2.13 and 2.24), which the derivation does not state, so under draft line 714 the representation that Deploy needs is still unsettled. |
| Roles of Part II | refuted | repaired | Every settled role verdict agrees with interventions on one port alone in the repair round's search, and my independent encoding of case T1 agrees. |
| Non-vacuity, missing scope and stated exclusion | refuted | repaired | Draft lines 219 and 714 now give the case of finding A-03 one verdict. |
| Part IV: a violation inside the history | refuted | repaired | The claim is limited to a simulation organization with no component outside its active set and its background, where it holds. |
| Conflict: draft line 330 against draft line 362 | conflict | repaired | Both lines now except structural non-restatement. |
| Conflict: draft line 714 against draft line 219 | conflict | repaired | Draft line 714 now defers to Part III on when a scope is missing. |
| Conflict: draft line 323 against later line 319 | conflict | repaired | Draft line 323 still reads the expectation on S as a whole, and its inference is limited to the case in which that reading is enough. |
| Conflict: draft line 133 against draft line 150 | conflict | repaired | A condition whose only edits the rule leaves unread is now unknown, not failed. |
| Conflict: later line 842 against draft lines 248 and 354 | conflict | repaired | The derivation now declares its map class and its query; what remains is the interpretation, which the Derivation 10 item above covers. |
| Pre-existing conflict: Part XII (later line 638) against draft line 248 | recorded | repaired | It is recorded and carried to batch 3, as ruling 9 says. |
| Sibling: the input role reads A | open | repaired | It is recorded and left as it is, as ruling 9 says. |
| Sibling: composites outside the role comparisons | open | repaired | It is recorded as open and carried to batch 3, as ruling 9 says. |
| Sibling: the two indeterminate verdicts of a role | open | repaired | Amendment 2.34 says that unknown is one of the verdicts compared; a wording nit remains. |
| Sibling: the dependence order | open | repaired | Amendment 2.32 adds the map class, and the restatement judgment is carried to batch 4, as ruling 6 says. |
| Change without an answer: 2.03 and the input role | fault | repaired | The words "in this definition or" are dropped. |
| Change without an answer: 2.03 with draft line 150 | fault | repaired | Such a condition is now unknown. |
| Change without an answer: 2.15's inference | fault | repaired | The inference is limited and recorded as R2.11. |
| Table of outcomes | five outcomes wrong | repaired | A-03, B-14, N2-03, D-04 and B-12 now get what the repair round leaves, but the outcome cells of D-04 and B-14 say only "amended", and the qualification appears only in the reason column. |
| Restating sentences | three missed | repaired | Draft lines 330 and 718 are amended, and later lines 53 and 710 are carried to batch 4. |
| Section 9 of the amendments file | wrong and incomplete | repaired | Point 1 is restated and the missing points are added; point 3 leaves out the interpretation, and one row of point 5's table rests on a choice of contract it does not state. |

### Amendment 2.03

Checked: draft line 133 word by word against the first sceptic's correction and rulings 1 and 2; every role condition the rule reaches (draft lines 137, 138, 140, 144, 146, 148 and 150); `b2r_roles_repaired.py` (claims R1 to R6, T1, T1b and I1), which I read against those lines; my claim R1.
Draft line 133: "where the only edits of \(C\) that a condition below would read are left unread by this rule, the condition is unknown."
Reason: Both objections are answered. The rule no longer reaches the input definition, so an edit that sets one port of a two-port component, replacing only that component, still makes the port an input (I1). In case T1 every edit of C that sets w alone replaces the one component that assigns both w and x. So either all such edits are read or none is, and the second condition is now unknown, not failed (T1, and my R1, encoded independently). R5 finds that every verdict the rule changes goes from settled to unknown and never the other way. R3 and R4 find that ports of one-port components are judged as before. In the search of R1, no condition comes out settled only because the rule left its edits unread. I checked the conditions by hand as well. The first condition and the second condition each read only edits that replace one fixed component, so all of their edits are read or none is. The masking comparison and the absence clause need their edits to be read before they can settle anything, so an unread edit leaves them unknown. Output and observation are conjunctions of these. The correction does not change draft line 121, as ruling 2 says.
Two nits, neither of them a fault. First, read literally, the new clause would also cover a condition that has no edits to read at all, which would make it unknown; draft line 150 says such a condition fails, and claim T1b encodes it so. The ordinary reading, that "the only edits" exist, agrees with draft line 150. Second, draft line 150 calls a "such pair" one whose edit replaces only components that assign the ports it sets, and that includes an unread edit. Draft line 133 then makes the edit unread, so it is the later and more specific clause that settles the verdict. Section 9, point 1 of the amendments file now states the cost of the answer recorded for R2.8 correctly. It also names the components of Derivation 10 that the rule reaches, and says that no claim of the derivation reads their roles.

### Amendment 2.11

Checked: draft line 248, unchanged; draft line 837 (amendment 2.30 as corrected); `b2r_completion_repaired.py`, claim M4; section 9, point 3 of the amendments file, and the search it reports.
Draft line 837: "The claims of this episode that range over transports declare the unrestricted class of maps (Part IV)."
Reason: The objection is answered. The one added sentence is placed where ruling 3 allows. Declaring the unrestricted class changes no equation of the derivation. Point 3 says plainly what draft lines 248 and 714 imply for a representation claim that declares no class, and it lists the places in Parts IX to XIII and in Derivations 5 and 10. The same reasoning reaches one more declared input that the list leaves out, the interpretation. It is reported under Derivation 10 below, because it is not a fault of 2.11's wording.

### Amendment 2.15

Checked: draft line 323 word by word; later line 319; draft lines 320, 330 and 340; `b2r_expectation_repaired.py`, which reads the expectation on S as a whole, as ruling 4 requires; my claim E1, which adds a port of S that lies in no footprint; the new question R2.11 in section 9, point 2 of the amendments file.
Draft line 323: "When \(S\) has no component outside its active set and its background (Part V), a transport faithful at a pair, with its query induced through it,"
Draft line 323: "A violation inside \(H\) is not surprise."
Reason: The objection is answered. Suppose every component of S is active or background. Then the solutions of S, projected onto the ports of the assembled organization, are the solutions of that organization, because a port in no footprint is unconstrained and its domain is nonempty. Under (F2) these are the projected images of the target's solutions. So when the induced reading is well defined, the operation gives the target's answer. X1 and my E1 find no counterexample on their universes. The first sceptic's case E2 is outside the limit (X3), and the paragraph claims nothing new about it. The statement that the pairs of H are coupled pairs is kept, and the claim that a violation inside H is not surprise is unconditional.
R2.11 is a real choice. The answer recorded for R2.3 said that the unlimited claim follows, and it does not; no ruling and no recorded answer settles which way the gap should close. Its options are fairly stated. The owner's own words point both ways, later line 319 one way and later line 323 the other, and the entry says so. The recommendation, option A, is the one that changes least, and the amendment carries out option A and no more. One cost is not stated beside option A: no case in the text meets the limit by a stated fact, because neither Derivation 4 nor Derivation 10 says whether S_0 or S_1 has a component outside its active set and its background. Section 10 of the amendments file does record this as unsettled.

### Amendment 2.19

Checked: draft line 354, unchanged; draft line 841 (the new amendment 2.33) word by word; draft line 127 (readout components may be assembly background); draft line 342 (background that makes no difference is defined with subnetwork background alone); `b2r_block_witness_wordings.py` (B1 to B8), read against its encoding; the search of ruling 5 (b) reported in section 9, point 5 of the amendments file; the corrected sentence on Attack A in section 4; my claims D1 and W1.
Draft line 841: "a readout component that assigns the occupancy of the cells from the things' positions"
Draft line 841: "The query of \(S_1\) is the occupancy of the cells at each step, read through \(t_1\)."
Reason: The objection is answered. The readout is assembly background, it assigns the ports the query reads, and the persistence components are the active set. So the translated velocity edit, a changed rule of a persistence component, replaces a block of the active set and no component that assigns a read port. It changes the occupancy, so it is a witness (B8). The derivation's own words support the reading: the sensory field is occupancy, and the query of S_0 is occupancy. The readout lies in assembly background, which the definition of background that makes no difference does not read, so the derivation's statement that declared background makes no difference to the persistence components still holds. The search of ruling 5 (b) covers the parts that ruling names, and it reports the two balances of later line 451 honestly as resting on data the text does not state. Section 4 no longer says that real work always keeps a witness.
Two nits remain, and neither is a fault of 2.19. First (D1): once S_1 has occupancy ports, (F2) checks them at the occlusion pair. The readout as worded, occupancy from positions, would show the hidden cell as filled. So "t_1 is faithful on the extended contract" holds only if the translation takes an occlusion to the matching edit of the readout, and the derivation states its translation only for displacement and velocity edits. One clause in 2.33 would state it. Second (W1): the table of section 9, point 5 gives the bell beside the tide "fails" under the narrower exception. That holds on the contract its script uses, which overwrites or deletes the restating component and holds no changed rule of it. With a changed rule, as in the row for later line 370, the bell passes under the narrower exception. The row should say which contract it uses.

### Amendment 2.20

Checked: draft lines 330 and 362 word by word; the new amendment 2.31; ruling 6; section 9, point 4 of the amendments file; Derivation 8 in section 4.
Draft line 330: "each, except structural non-restatement within non-circular dependence, a condition on supplied relations under the changes in \(C\)."
Draft line 362: "a judgment that tells such candidates apart inspects a label and is not this judgment."
Reason: The objection is answered. The two lines now agree, and the invariance is a requirement on the judgment, which carries Derivation 8 over the judged clause. Section 9, point 4 adds the first sceptic's two observations: where no judgment has been made, (E) has no verdict; and under option A of R2.9 the judgment decides none of the text's own cases. It carries the rest to batch 4. Amendment 2.31 changes only the inserted clause.

### Amendment 2.26

Checked: draft line 714 word by word; draft lines 219 and 712; `b2r_completion_repaired.py` (M1 to M3b), which encodes both lines together; my claim S1; section 9, point 6 of the amendments file.
Draft line 714: "the scope of a contract is missing only when the target's admitted changes have not been supplied, Part III"
Draft line 219: "it is a silent exclusion, and the account fails non-vacuity (Part V)."
Reason: The objection is answered. With the admitted changes supplied and no scope stated, the scope is not a missing input, the exclusion is silent, and the account fails non-vacuity, on both lines (M1, and my S1, which also shows that the first draft of 2.26 gave unsettled). Where the admitted changes are not supplied, an account that passes otherwise is unsettled (M2). The first sceptic's doubt, that later line 712 lists the scope among the declared inputs, is recorded under R2.5 for the owner, as ruling 7 says. The list now names the unsupplied admitted changes twice, once through the scope and once directly; that is harmless.

### Derivation 10, closing claim

Checked: draft lines 837 and 841 and later line 842 (draft line 843, the claim that (G), (P) and (EK) hold); (R) at draft line 301 with the agreement conjunct of amendment 2.13; draft line 712 (amendment 2.24); draft line 714; Deployment at later line 549; my claim I1.
Later text line 842: "since the account is adequate on its contract and deployable, (EK) holds."
Draft line 299: "A declared interpretation \(\iota_{o,c}\) maps each pair of \(C_o\) to the corresponding pair of \(C_c\)"
Draft line 712: "the interpretation of a representation claim (Part IV)"
Reason: Both of the first sceptic's grounds are answered: the derivation now states its map class and its query. The status the amendments file now gives, that the closing claim holds and that the representation Deploy needs "does not rest on a missing input", cannot be confirmed. Deploy needs a representation by (R). Under amendment 2.13, (R) holds only if the declared interpretation agrees with the transport's translation on the carrier's contract, and amendment 2.24 makes the interpretation a declared input. Derivation 10 states no interpretation, nor the carrier and content contracts it would map. One way of supplying it agrees with the translation of the produced transport, and (R) holds; another way, also consistent with what is supplied, does not agree, and (R) fails. So under draft line 714 the representation is unsettled (I1), for exactly the reason the map class made it unsettled before the repair. The closing claim is therefore not derived on the amended text. This is not a fault of the words of 2.30 or 2.33. It comes from amendments 2.13 and 2.24, which the first sceptic let stand, read with the completion rule, and the same applies to every representation claim that point 3 of the amendments file lists. A repair is determined: state in Derivation 10 that the interpretation of the episode's representation claim is the translation of t_1 on its contract, and add to point 3 that a representation claim that states no interpretation is unsettled wherever the verdict of (R) depends on it. One further point predates this batch: (R) reads a transport from the carrier's organization to the content, while t_1 runs from P to S_1, and the derivation does not say which transport (R) is applied to. I leave that to batch 3, which re-checks Part IV.

### Roles of Part II

Checked: as for amendment 2.03.
Reason: Repaired. The first sceptic's claims T1 to T3 now give unknown, and no settled verdict disagrees with the reference in the repair round's search: random contracts drawn with a fixed seed, so evidence and not a proof.

### Non-vacuity, missing scope and stated exclusion

Checked: as for amendment 2.26.
Reason: Repaired. Claims M1 to M3 of the first sceptic now have one verdict.

### Part IV: a violation inside the history

Checked: as for amendment 2.15.
Reason: Repaired, within the limit that R2.11 sets out for the owner.

### Conflicts with the unchanged text

Checked: each of the six conflicts against the draft lines named in the table.
Reason: The four conflicts created by this batch are gone. The conflict at later line 842 is gone as far as the map class and the query go, and what remains is the interpretation, given under Derivation 10. The conflict with Part XII predates this batch and is carried to batch 3, as ruling 9 says.

### Sibling clauses left open

Checked: section 9, points 1, 4 and 9 of the amendments file; draft lines 150, 714 and 718; the new amendments 2.32 and 2.34.
Draft line 714: "for a role, unknown is one of the verdicts compared."
Draft line 150: "is settled wherever every way of settling the unknown parts gives the same verdict, and is unknown otherwise."
Reason: Each sibling is either repaired or recorded as the rulings say. The words of draft line 714 do settle ruling 8, and 2.34 adds one clause, so it is rightly marked as wording. A wording nit remains. In draft line 150 "settled" means not unknown. In draft line 714 a role that is unknown under every way of supplying the inputs has a settled verdict, unknown. No verdict differs between the two lines, but the one word is used in two senses, and section 9, point 8 of the amendments file has to explain the second.

### Changes in what the theory claims without a decision

Checked: draft lines 133 and 323.
Reason: All three are repaired. The input case is gone, the unread case is unknown, and the inference is limited and put to the owner as R2.11.

### Table of outcomes, restating sentences and section 9

Checked: sections 5, 7, 9 and 11 of the amendments file against rulings 4, 6, 9 and 10.
Reason: The outcomes the first sceptic faulted now match what the repair round leaves. Section 4 now says exactly what each cited script encodes, and the scripts I read encode those words and nothing stricter. Two cells fall short of the rulings' wording. Ruling 6 gives D-04 as "amended in part", and ruling 4 gives B-14 as amended for the limited case, but the outcome column says only "amended", and the qualification appears only in the reason column. The restating sentences are repaired or carried. Section 9 of the amendments file now has every point that was missing, except the interpretation (Derivation 10 above) and the contract behind the bell row (amendment 2.19 above).

### Open after the repair round

- Derivation 10's closing claim is not derived: (R) depends on the interpretation, a declared input that the derivation does not state (amendments 2.13 and 2.24 with draft line 714; claim I1). The repair is determined: one clause stating the interpretation as the translation of t_1, and a sentence added to point 3 of the amendments file on every representation claim that states no interpretation. Until then section 4's status for the closing claim is not confirmed.
- Amendment 2.33 leaves unstated that the translation takes an occlusion to the matching edit of the readout, on which (F2) at the occlusion pair now depends (claim D1).
- In section 9, point 5 of the amendments file, the bell row under the narrower exception rests on a contract with no changed rule of the restating component, and the row does not say so (claim W1).
- In section 5 of the amendments file, the outcome cells of D-04 and B-14 should read "amended in part" and "amended for the limited case" respectively.
- For the owner, not faults of the repair: the new question R2.11; the cost of the answer recorded for R2.8 (section 9, point 1); the doubts on R2.1 to R2.10 listed in section 9 of the amendments file; what (R)'s direction of transport means for Derivation 10 (to batch 3); composites outside the role comparisons and the Part XII map class (to batch 3); and the judged clause, Derivation 6, and draft lines 51, 710 and 718 (to batch 4).
